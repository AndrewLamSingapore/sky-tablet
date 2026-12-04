import math
import unittest
import cosmic_address as c

class CosmicAddressTests(unittest.TestCase):
    def test_probability(self):
        self.assertAlmostEqual(c.posterior(0,.01),.01)
        self.assertGreater(c.posterior(20,.01),.99)
        self.assertLess(c.posterior(-20,.01),.001)

    def test_exact_pulse_candidate(self):
        target=c.STATES[13]
        result=c.decode(c.pulse_signature(target),c.STATES,
                        [c.pulse_signature(s) for s in c.STATES],.0003)
        self.assertEqual(result["best"],target)

    def test_exact_event_candidate(self):
        days=tuple(range(1000))
        result=c.decode(c.event_signature(713),days,[c.event_signature(d) for d in days],.003)
        self.assertEqual(result["best"],713)

    def test_rotation_ambiguity(self):
        self.assertIsNone(c.longitude(101.8372))
        self.assertAlmostEqual(c.longitude(101.8372,70.703),31.1342)
        self.assertAlmostEqual(c.longitude(161.8372,130.703),31.1342)

    def test_finite_candidate_normalization(self):
        r=c.decode((.5,),("a","b"),[(.5,),(.5,)],.01)
        self.assertAlmostEqual(r["candidate_probability"],.5)
        self.assertEqual(r["candidate_count"],2)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError): c.decode((.1,),[],[],.01)
        with self.assertRaises(ValueError): c.posterior(0,1)

if __name__=="__main__":
    unittest.main()
