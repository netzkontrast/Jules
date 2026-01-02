import unittest
from src.arc_core.engine import ARCEngine

class TestARCEngine(unittest.TestCase):
    def setUp(self):
        self.engine = ARCEngine()

    def test_xml_parsing(self):
        sample_response = """
        Here is the plan:
        <plan>
          <step>
            <agent>backend</agent>
            <instruction>Setup DB</instruction>
            <expected_output>Schema created</expected_output>
          </step>
          <step>
            <agent>frontend</agent>
            <instruction>Init React</instruction>
            <expected_output>App running</expected_output>
          </step>
        </plan>
        """
        parsed = self.engine.parse_xml_instructions(sample_response)

        self.assertIn("plan", parsed)
        self.assertEqual(len(parsed["plan"]), 2)
        self.assertEqual(parsed["plan"][0]["agent"], "backend")
        self.assertEqual(parsed["plan"][0]["instruction"], "Setup DB")
        self.assertEqual(parsed["plan"][1]["agent"], "frontend")

    def test_token_awareness_check(self):
        # Create a huge string to trigger the warning
        # 8000 tokens * 4 chars/token * 0.40 threshold = 12800 chars
        huge_prompt = "a" * 13000

        # We capture stdout to verify the print statement
        from io import StringIO
        import sys

        captured_output = StringIO()
        sys.stdout = captured_output

        self.engine._check_context_economy(huge_prompt)

        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()

        self.assertIn("[A.R.C. WARNING] Context Economy Alert", output)

if __name__ == '__main__':
    unittest.main()
