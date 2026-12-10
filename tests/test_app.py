"""Programmatic Streamlit cold-UI startup check; does not replace human reviewer."""
import unittest
from pathlib import Path
from streamlit.testing.v1 import AppTest

class StreamlitSmokeTest(unittest.TestCase):
    def test_default_dashboard_and_hypothetical_cap_control(self):
        app=str(Path(__file__).resolve().parents[1]/"app.py")
        at=AppTest.from_file(app).run(timeout=30)
        self.assertEqual(len(at.exception),0,"Streamlit default page raised an exception")
        self.assertEqual(at.metric[2].value,"30%")
        at.sidebar.number_input[0].set_value(500.0).run(timeout=30)
        self.assertEqual(len(at.exception),0,"Changing reference price failed")
        self.assertEqual(at.metric[2].value,"70%")

if __name__=="__main__":
    unittest.main()
