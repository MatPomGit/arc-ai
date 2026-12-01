"""Basic integrity tests for ARC agent workflow and separation of research records."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class AgentGovernanceTests(unittest.TestCase):
    def test_contract_and_workflow_present(self):
        for name in ("AGENTS.md", ".github/AGENT_WORKFLOW.md"):
            self.assertTrue((ROOT / name).is_file())
            self.assertTrue((ROOT / name).read_text(encoding="utf-8").strip())

    def test_no_contribution_guide_and_no_public_agent_docs(self):
        self.assertFalse((ROOT / "CONTRIBUTING.md").exists())
        self.assertFalse((ROOT / "site/AGENTS.md").exists())
        self.assertFalse((ROOT / "site/CONTRIBUTING.md").exists())

    def test_canonical_research_registries_preserved(self):
        for name in ("config/projects.json", "config/papers-v2.json",
                     "config/dependencies-v2.json", "config/research-lines.json"):
            with self.subTest(name=name):
                self.assertTrue((ROOT / name).is_file())


if __name__ == "__main__":
    unittest.main()
