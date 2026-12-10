import unittest
from datetime import date
from integration import analyze
from ai_review import guard,prompt
class CapstoneFinanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base=analyze(run_date=date(2026,12,9))
    def test_reused_financial_models(self):
        self.assertAlmostEqual(self.base["corporate"]["dcf_per_share"],754.19,delta=1.)
        self.assertAlmostEqual(self.base["portfolio"]["original"]["weights"]["SGOV"],.55)
        self.assertAlmostEqual(self.base["portfolio"]["original"]["weights"]["VT"],.45)
    def test_actual_cross_component_link(self):
        self.assertEqual(self.base["interface"]["applied_cap"],.30)
        self.assertIsNone(self.base["portfolio"]["integrated"])
        self.assertTrue(self.base["interface"]["portfolio_changed"])
    def test_synthetic_price_shock_runs_across_both_engines(self):
        # Previously run AI-assisted scenario; NOT a locked human prediction.
        changed=analyze(reference_price=500,run_date=date(2026,12,9))
        self.assertTrue(changed["corporate"]["hypothetical_reference_override"])
        self.assertEqual(changed["interface"]["applied_cap"],.70)
        self.assertIsNotNone(changed["portfolio"]["integrated"])
        self.assertAlmostEqual(changed["portfolio"]["integrated"]["weights"]["VT"],.45)
    def test_invalid_market_input_rejected(self):
        with self.assertRaises(ValueError):analyze(reference_price=0)
    def test_stale_data_and_zero_live_authorization(self):
        self.assertTrue(self.base["risk"]["stale"])
        self.assertEqual(self.base["committee"]["live_allocation_usd"],0)
    def test_AI_invented_number_rejected(self):
        self.assertTrue(any("9999" in err for err in guard("Reject live adoption. LLY value is $9999.",self.base)))
    def test_AI_trading_claim_rejected(self):
        self.assertTrue(guard("Approve live trades, buy now.",self.base))
    def test_prompt_is_grounded_in_model_facts(self):
        self.assertIn("LLY_DCF",prompt(self.base))
if __name__=="__main__":unittest.main()
