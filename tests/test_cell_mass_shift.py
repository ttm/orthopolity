"""Synthetic fixtures for the prospective cell-mass test."""
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import numpy as np

from experiments import run_cell_mass_shift as shift


class MassShiftTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.edges = np.array([1., 2., 4., 8.])

    def sample(self, name, groups, column="mass_pg"):
        path = self.root / (name + ".csv")
        rows = [f"replicate_id,cell_id,{column}"]
        for replicate, masses in groups.items():
            rows.extend(f"{replicate},c{i},{mass}" for i, mass in enumerate(masses))
        path.write_text("\n".join(rows) + "\n")
        return path

    def test_continuous_birth_kernel_and_tail_shares(self):
        # sqrt(2) puts half its mass in each neighboring doubling.
        b = np.array([0.25, np.sqrt(2), 2., 16.])
        np.testing.assert_allclose(shift.birth_shares(b, self.edges),
                                   [.25, .125, .375, 0., .25], atol=1e-15)
        # An extended grid captures both tails and distinguishes a full-bin shift.
        edges = 2. ** np.arange(-3, 8)
        before = shift.birth_shares(b, edges)
        after = shift.birth_shares(2 * b, edges)
        np.testing.assert_allclose(after, [0., *before[:-1]], atol=1e-15)

    def test_snapshot_weights_mass_and_assigns_boundary_to_upper_interval(self):
        x = np.array([0.5, 1., 2., 4., 8., 16.])
        result = shift.snapshot_shares(x, self.edges)
        np.testing.assert_allclose(result, np.array([0.5, 1., 2., 4., 24.]) / x.sum())

    def test_birth_distribution_gate_uses_equal_replicate_weights(self):
        a = {"a1": np.ones(20), "a2": np.array([4.])}
        b = {"b1": np.array([2.]), "b2": np.repeat(8., 17)}
        self.assertAlmostEqual(shift.birth_doubling_distance(a, b), 0)
        b["b2"] *= 2
        self.assertAlmostEqual(shift.birth_doubling_distance(a, b), .5)

    def test_baseline_scores_equal_culture_mean_against_published_profile(self):
        path = self.sample("wildtype", {"a": [16., 16., 32.] * 10, "b": [16., 32., 32.]})
        result = shift.score_yeast_baseline(path)
        self.assertEqual(result["snapshot_a"]["cells_per_replicate"], {"a": 30, "b": 3})
        np.testing.assert_allclose(result["mean_observed"][5:7], [.35, .65])
        self.assertAlmostEqual(result["baseline_prediction_tv"], .65 - .6336908474847225)
        self.assertTrue(result["baseline_within_tolerance"])
        self.assertTrue(all(r["tv"] > .10 for r in result["replicates"].values()))
        changed = self.root / "changed.json"
        changed.write_bytes(shift.YEAST_FORECAST.read_bytes() + b"\n")
        with patch.object(shift, "YEAST_FORECAST", changed), self.assertRaisesRegex(ValueError, "published calibration"):
            shift.score_yeast_baseline(path)

    def test_baseline_cli_accepts_a_single_culture_and_protects_existing_output(self):
        snapshot = self.sample("wildtype", {"only": [256.]})
        output = self.root / "baseline.json"
        cmd = [sys.executable, shift.__file__, "score-yeast-baseline",
               "--snapshot-a", snapshot, "--output", output]
        subprocess.run(cmd, check=True, capture_output=True)
        report = json.loads(output.read_bytes())
        self.assertEqual(report["baseline_prediction_tv"], 1.)
        self.assertFalse(report["baseline_within_tolerance"])
        self.assertEqual(report["mean_observed"][-1], 1.)
        self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)

    @unittest.skipUnless(importlib.util.find_spec("openpyxl"), "published workbook needs openpyxl")
    def test_published_yeast_bins_and_terminal_frame(self):
        baseline = shift.yeast_calibration(shift.PILOT_DESIGN)
        terminal = shift.yeast_terminal_check(shift.PILOT_DESIGN)
        self.assertEqual(baseline["births"], terminal["complete_cycles"])
        self.assertEqual(baseline["births"], 78)
        shares = baseline["baseline_predicted_mass_shares_including_tails"]
        self.assertAlmostEqual(sum(shares), 1)
        self.assertAlmostEqual(shares[6], .6336908475)
        self.assertAlmostEqual(terminal["median_terminal_mass_pg"], 50.2844103630)
        self.assertAlmostEqual(terminal["terminal_vs_twice_birth_wasserstein_octaves"], .0308077860)

    def test_replication_persistence_and_scaling_with_tails(self):
        a = self.sample("birtha", {"a1": [1.] * 10, "a2": [2.]})
        b = self.sample("birthb", {"b1": [2.], "b2": [4.]})
        baseline = self.sample("popa", {"p1": [.25, .75, 2.], "p2": [4.]})
        forecast = shift.freeze(self.edges, a, b, baseline)
        np.testing.assert_array_equal(forecast["birth_prediction_a"], [0., .5, .5, 0., 0.])
        np.testing.assert_array_equal(forecast["forecasts_b"]["birth_prediction"], [0., 0., .5, .5, 0.])
        expected = (shift.snapshot_shares(np.array([.5, 1.5, 4.]), self.edges)
                    + shift.snapshot_shares(np.array([8.]), self.edges)) / 2
        np.testing.assert_allclose(forecast["forecasts_b"]["baseline_doubled"], expected)
        self.assertGreater(expected[1], 0)  # Only part of the old lower tail moved.

        naive = self.sample("naive", {"t1": [1., 1.], "t2": [2.]})
        forecast = shift.freeze(self.edges, a, b, naive)
        outcomes = self.sample("popb", {"u1": [2., 4., 2.], "u2": [1.] * 20})
        result = shift.score(forecast, outcomes)
        self.assertEqual(result["replicates"]["u1"]["tv"]["birth_prediction"], 0.)
        self.assertEqual(result["replicates"]["u2"]["tv"]["birth_prediction"], 1.)
        self.assertEqual(result["mean_replicate_tv"]["birth_prediction"], .5)
        self.assertEqual(result["replicates"]["u1"]["tv_gain_over_persistence"]["birth_prediction"], .5)

    def test_enforces_physical_edges_cells_and_independence(self):
        for edges in ([1.], [1., 3.], [2., 1.], [0, 1.], [1., np.inf]):
            with self.subTest(edges=edges), self.assertRaises(ValueError):
                shift.check_edges(edges)
        for column, masses in (("volume_um3", [1.]), ("length_um", [1.]),
                               ("mass_pg", [0.]), ("mass_pg", [np.nan]), ("mass_pg", [])):
            with self.subTest(column=column, masses=masses), self.assertRaises(ValueError):
                shift.read_masses(self.sample("bad", {"a": masses}, column))
        duplicate = self.root / "duplicate.csv"
        duplicate.write_text("replicate_id,cell_id,mass_pg\na,1,2\na,1,2\n")
        with self.assertRaises(ValueError):
            shift.read_masses(duplicate)
        a = self.sample("birtha", {"a": [1.]})
        b = self.sample("birthb", {"b": [2.]})
        baseline = self.sample("popa", {"p": [1.]})
        with self.assertRaises(ValueError):
            shift.freeze(self.edges, a, a, baseline)
        with self.assertRaises(ValueError):
            shift.score(shift.freeze(self.edges, a, b, baseline), baseline)

    def test_cli_freeze_before_target_and_reject_changed_digest(self):
        paths = [self.sample(k, {k: [mass]}) for k, mass in (("a", 1), ("b", 2), ("p", 1))]
        command = [sys.executable, shift.__file__]
        forecast = self.root / "forecast.json"
        freeze = [*command, "freeze", "--edges-pg", "1", "2", "4",
                  "--births-a", paths[0], "--births-b", paths[1], "--snapshot-a", paths[2],
                  "--output", forecast]
        subprocess.run(freeze, check=True, capture_output=True)
        digest = hashlib.sha256(forecast.read_bytes()).hexdigest()
        self.assertNotEqual(subprocess.run(freeze, capture_output=True).returncode, 0)
        target = self.sample("t", {"target": [2]})
        output = self.root / "result.json"
        score = [*command, "score", "--forecast", forecast, "--forecast-sha256", digest,
                 "--snapshot-b", target, "--output", output]
        subprocess.run(score, check=True, capture_output=True)
        self.assertEqual(json.loads(output.read_text())["mean_replicate_tv"],
                         {"birth_prediction": 0., "baseline_doubled": 0., "persistence": 1.})
        forecast.write_text(forecast.read_text() + "\n")
        output = self.root / "invalid.json"
        run = subprocess.run([*score[:-1], output], capture_output=True)
        self.assertIn(b"Forecast digest differs", run.stderr)
        self.assertFalse(output.exists())

    def test_planned_score_counts_cultures_and_carries_forward_eligibility(self):
        a = self.sample("birtha", {"a": [1.]})
        b = self.sample("birthb", {"b": [2.]})
        pop = self.sample("popa", {"pop": [1.5]})
        forecast = shift.freeze(self.edges, a, b, pop)
        self.assertTrue(forecast["planned_numerical_gates_met"])
        cultures = {f"test{i}": [3.] for i in range(7)}
        self.assertFalse(shift.score(forecast, self.sample("target", cultures))["planned_numerical_criterion_met"])
        cultures["test7"] = [1.]
        target = self.sample("target", cultures)
        self.assertTrue(shift.score(forecast, target)["planned_numerical_criterion_met"])
        ineligible = shift.freeze(self.edges, a, self.sample("miss", {"b": [2.25]}), pop)
        self.assertFalse(shift.score(ineligible, target)["planned_numerical_criterion_met"])
        cultures["test6"] = [1.]
        self.assertFalse(shift.score(forecast, self.sample("target", cultures))["planned_numerical_criterion_met"])
