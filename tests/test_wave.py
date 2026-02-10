import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from nullsec_payload_waverider.core import SignalAnalyzer

class TestSignal(unittest.TestCase):
    def test_channels(self):
        s=SignalAnalyzer()
        r=s.scan_channels()
        self.assertGreater(len(r),0)
    def test_utilization(self):
        s=SignalAnalyzer()
        nets=[{"channel":1},{"channel":1},{"channel":6},{"channel":11},{"channel":11},{"channel":11}]
        r=s.channel_utilization(nets)
        self.assertEqual(r["busiest"],11)

if __name__=="__main__": unittest.main()
