#!/usr/bin/env python3
"""Portable source guards, not independent-review behavior trials."""
from pathlib import Path
import unittest

PACKAGE = Path(__file__).resolve().parents[1]


class ReviewContract(unittest.TestCase):
    def test_project_and_retention_boundaries(self):
        entry = (PACKAGE / "SKILL.md").read_text()
        for clause in ("meaningful project agreement", "regardless of filenames",
                       "specific reconciliation recommendation", "Same-session evidence may remain in conversation",
                       "active owners, uncertain effects and spent allowances"):
            self.assertIn(clause, entry)
        scope = (PACKAGE / "references/scope.md").read_text()
        self.assertIn("not a mandatory ledger, durable report or state service", scope)

    def test_delegation_does_not_load_delivery_for_policy(self):
        handoff = (PACKAGE / "references/handoff.md").read_text()
        for clause in ("conditional library pointer", "not the unrelated delivery procedure or universal policy contract",
                       "old universal-contract-only package", "ticket workers request reviewer assignments",
                       "No delivery companion or new ledger is needed for plain direct inspection"):
            self.assertIn(clause, handoff)
        self.assertNotIn("Read its complete entry and execution/handoff contract", handoff)

    def test_roster_and_verdict_contract(self):
        report = (PACKAGE / 'references/report.md').read_text()
        # Ignore cell padding and stop at the end of the roster table.
        cells = [[cell.strip() for cell in line.strip().removeprefix('|').removesuffix('|').split('|')]
                 for line in report.splitlines()]
        start = cells.index(['Axis', 'Required when', 'Guide']) + 2  # Skip header and separator.
        rows = []
        for row in cells[start:]:
            if len(row) == 1:
                break
            axis, condition, guide = row
            self.assertIn(f'](reviewers/{axis.lower()}.md)', guide)
            rows.append((axis, condition))
        self.assertEqual(rows, [('Standards', 'Always'),
                                ('Spec', 'Always'),
                                ('Security', 'Always'),
                                ('QA', 'Requested for this scope')])
        security = (PACKAGE / 'references/reviewers/security.md').read_text()
        for clause in ('existing check results', 'Missing material policy or evidence'):
            self.assertIn(clause, security)
        for clause in ('complete changed files', 'same cause and correction', 'every source ID',
                       'unresolved material disagreement', 'all required reports are independent'):
            self.assertIn(clause, report)
        verdicts = ['**Blocked**', '**Changes required**', '**Clear**']
        positions = [report.index(label) for label in verdicts]
        self.assertEqual(positions, sorted(positions))

    def test_complete_read_for_each_assignment(self):
        entry = (PACKAGE / 'SKILL.md').read_text()
        report = (PACKAGE / 'references/report.md').read_text()
        self.assertIn('complete-read rule', entry)
        for role in ('standards', 'spec', 'security', 'qa'):
            guide = f'reviewers/{role}.md'
            text = (PACKAGE / 'references' / guide).read_text()
            self.assertIn('Read this entire guide before inspecting the change', text)
            self.assertIn('../report.md#complete-read-rule', text)
        for clause in ('first line through the end', 'consecutive ranges without gaps',
                       'stop that assignment', 'every section and listed area',
                       'retained reports too', 'changed guide', 'Return **Blocked**'):
            self.assertIn(clause, report)

    def test_qa_request_survives_without_expanding_authority(self):
        handoff = (PACKAGE / 'references/handoff.md').read_text()
        standalone, delivery = handoff.split('**Delivery handoff:**')
        self.assertIn('Establish independent review permission', standalone)
        self.assertIn('A QA request is not launch permission', handoff)
        for clause in ('original delivery grant', 'including Security and any requested QA',
                       'do not launch an uncovered assignment',
                       'same scope through repairs, resume and re-review'):
            self.assertIn(clause, delivery)
        self.assertNotIn('portable delivery grant covers Standards and Spec only', delivery)

    def test_reviews_are_not_repair_attempts(self):
        handoff = (PACKAGE / 'references/handoff.md').read_text()
        for clause in ('no review-round limit', 'even when corrective writes have stopped',
                       'neither counts as a repair nor overrides a repair stop', 'individual assignments finite'):
            self.assertIn(clause, handoff)

    def test_standalone_and_renewal(self):
        handoff = (PACKAGE / 'references/handoff.md').read_text()
        standalone, delivery = handoff.split('**Delivery handoff:**')
        for clause in ('No selector:', 'Commit:', 'Branch:', 'PR number or URL:',
                       'No delivery companion is required', 'finite timeout', 'safely isolated'):
            self.assertIn(clause, standalone)
        for clause in ('fixed-roster grant cannot cover extra assignments',
                       'Renew all assignments', 'Compare the current roster', 'Recompute the verdict'):
            self.assertIn(clause, delivery)

    def test_independence_neutrality_and_freshness_remain(self):
        report = (PACKAGE / "references/report.md").read_text()
        scope = (PACKAGE / "references/scope.md").read_text()
        entry = (PACKAGE / "SKILL.md").read_text()
        for clause in ("No reviewer receives another's conclusions", "prior reviewer verdicts",
                       "ineligible", "blocking", "original axis report"):
            self.assertIn(clause.lower(), report.lower())
        self.assertIn("Newly relevant files", scope)
        self.assertIn("index/staged/unstaged fingerprints", scope)
        self.assertIn("relevant untracked files", scope)
        self.assertIn("lead self-review", entry.lower())
        self.assertIn("Material unresolved findings block delivery acceptance", entry)


if __name__ == "__main__":
    unittest.main(verbosity=2)
