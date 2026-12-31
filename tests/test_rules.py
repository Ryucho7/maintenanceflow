"""MaintenanceFlow의 정상 결과와 격리·재처리 경계를 합성 데이터로 검증한다."""
import sys,pathlib,unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"src"))
from maintenance import *


class Cases(unittest.TestCase):
    def test_reference(self):
        for row,score in zip([[62,2,.2],[64,1.9,0],[98,8,4],[97,9,5]],forest()["reference"]):
            self.assertAlmostEqual(anomaly(row),score,delta=.00001)
        self.assertTrue(diagnose([[62,2],[65,3],[79,6],[98,9]])["stop"])
        self.assertFalse(diagnose([[62,2]]*4)["stop"])

    def test_gap(self):
        with self.assertRaises(ValueError):
            diagnose([[62,2]]*3)
