import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import unittest
from soc_alert_triage.core import analyze, score_alert, priority_for

class TestTriage(unittest.TestCase):
    def test_priority_bands(self):
        self.assertEqual(priority_for(90), "P1")
        self.assertEqual(priority_for(10), "P4")
    def test_critical_beats_low(self):
        r = analyze({"alerts":[
            {"id":"low","severity":"low","confidence":50,"asset_criticality":1,"age_minutes":0},
            {"id":"crit","severity":"critical","confidence":90,"asset_criticality":5,"age_minutes":30}]})
        self.assertEqual(r["work_first"], "crit")
        self.assertEqual(r["queue"][0]["priority"], "P1")
    def test_score_bounds(self):
        s = score_alert({"id":"x","severity":"critical","confidence":100,"asset_criticality":5,"age_minutes":99999})
        self.assertLessEqual(s["score"], 100)
if __name__ == "__main__":
    unittest.main()
