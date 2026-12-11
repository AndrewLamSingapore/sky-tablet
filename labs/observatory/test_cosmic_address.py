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

    def test_decoder_exact_reference_parity(self):
        def original_phase(error, sigma):
            error=c.wrap(error)
            return c.logsumexp([-0.5*((error+k)/sigma)**2 for k in (-1,0,1)])-math.log(sigma*math.sqrt(2*math.pi))

        def original(observed, candidates, signatures, sigma):
            scores=[sum(original_phase(a-b,sigma) for a,b in zip(observed,s)) for s in signatures]
            z=c.logsumexp(scores)
            i=max(range(len(scores)),key=scores.__getitem__)
            return {"best":candidates[i],"candidate_probability":math.exp(scores[i]-z),
                    "log_bayes_factor":z-math.log(len(scores)),"candidate_count":len(scores)}

        days=tuple(range(400))
        grid=tuple(c.event_signature(d) for d in days)
        for sigma in (.0003,.003,.1):
            for observed in (grid[0],grid[199],(.999,.001,.5,.7)):
                with self.subTest(sigma=sigma,observed=observed):
                    actual=c.decode(observed,days,grid,sigma)
                    expected=original(observed,days,grid,sigma)
                    self.assertEqual(actual["best"],expected["best"])
                    self.assertEqual(actual["candidate_count"],expected["candidate_count"])
                    self.assertEqual(actual["log_bayes_factor"],expected["log_bayes_factor"])
                    self.assertTrue(math.isclose(actual["candidate_probability"],expected["candidate_probability"],rel_tol=1e-12,abs_tol=1e-15))
        for sigma in (0,-1,.11,float("nan")):
            with self.assertRaises(ValueError): c.decode(grid[0],days,grid,sigma)

    def test_reject_nonfinite_and_extreme_noise(self):
        for sigma in (1e-300, float("inf"), True):
            with self.subTest(sigma=sigma), self.assertRaises(ValueError):
                c.decode((.5,), ("a",), [(0.,)], sigma)
        for phase in (float("nan"), float("inf"), -0.1, 1.1):
            with self.subTest(phase=phase), self.assertRaises(ValueError):
                c.decode((phase,), ("a",), [(0.,)], .01)
            with self.assertRaises(ValueError):
                c.decode((.5,), ("a",), [(phase,)], .01)
        with self.assertRaises(ValueError):
            c.posterior(float("nan"))
        result = c.decode((.5,), ("a", "b"), [(.5,), (0.,)], c.MIN_PHASE_SIGMA)
        self.assertTrue(math.isfinite(result["log_bayes_factor"]))
        self.assertEqual(result["best"], "a")

    def test_equal_low_likelihood_candidates_share_posterior_mass(self):
        for count in (2, 3, 17):
            result=c.decode((.25,),tuple(range(count)),[(0.,)]*count,c.MIN_PHASE_SIGMA)
            self.assertEqual(result["best"],0)
            self.assertAlmostEqual(result["candidate_probability"],1/count)
            self.assertTrue(math.isfinite(result["log_bayes_factor"]))

    def test_unrepresentable_integer_is_rejected_cleanly(self):
        huge=10**1000
        with self.assertRaises(ValueError):
            c.decode((huge,),("a",),[(0.,)],.01)
        with self.assertRaises(ValueError):
            c.phase_logpdf(huge,.01)
        with self.assertRaises(ValueError):
            c.posterior(huge)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError): c.decode((.1,),[],[],.01)
        with self.assertRaises(ValueError): c.posterior(0,1)

if __name__=="__main__":
    unittest.main()
