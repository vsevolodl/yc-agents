"""Regression tests for YC agent Markdown YAML frontmatter.

Claude Code loads custom subagents from Markdown files whose leading
frontmatter must be valid YAML. A previous revision used unquoted
``description`` scalars that ended with ``Examples:``. YAML treats that
trailing colon as a mapping indicator, so parsers raise
``mapping values are not allowed here`` and the routing examples never
load.

These tests lock in the literal-block form (``description: |``) required
by docs/contributing.md and reject the removed ``MultiEdit`` tool name.
"""

from __future__ import annotations

import unittest
from pathlib import Path

import yaml


REPO_ROOT = Path(__file__).resolve().parents[1]
AGENT_FILES = sorted(REPO_ROOT.glob("yc-*/*.md"))
REQUIRED_FIELDS = ("name", "description", "color", "tools")
VALID_TOOL_NAMES = {
    "Read",
    "Write",
    "Edit",
    "Bash",
    "WebSearch",
    "WebFetch",
    "Grep",
    "Glob",
}

# Minimal reproduction of the historical frontmatter bug.
INVALID_UNQUOTED_DESCRIPTION = """
name: startup-evaluator
description: Use this agent when evaluating founder readiness. Examples:

<example>
Context: Engineer considering leaving a job
user: "Am I ready?"
</example>
color: "#FF6B35"
tools: [Write, Read, Edit, WebSearch, WebFetch]
"""


def load_frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise AssertionError(f"{path} is missing YAML frontmatter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise AssertionError(f"{path} has an incomplete frontmatter block")
    data = yaml.safe_load(parts[1])
    if not isinstance(data, dict):
        raise AssertionError(f"{path} frontmatter did not parse as a mapping")
    return data


class AgentFrontmatterTests(unittest.TestCase):
    def test_expected_agent_count(self) -> None:
        self.assertEqual(
            len(AGENT_FILES),
            27,
            "expected 27 agents across yc-* categories",
        )

    def test_unquoted_examples_colon_is_invalid_yaml(self) -> None:
        """Guardrail: the original description shape must keep failing."""
        with self.assertRaises(yaml.YAMLError) as raised:
            yaml.safe_load(INVALID_UNQUOTED_DESCRIPTION)
        self.assertIn("mapping values are not allowed here", str(raised.exception))

    def test_every_agent_has_valid_yaml_frontmatter(self) -> None:
        failures: list[str] = []
        for path in AGENT_FILES:
            try:
                load_frontmatter(path)
            except yaml.YAMLError as exc:
                failures.append(f"{path.relative_to(REPO_ROOT)}: {exc}")
        self.assertEqual(failures, [], "invalid YAML frontmatter:\n" + "\n".join(failures))

    def test_required_fields_and_routing_examples(self) -> None:
        names: list[str] = []
        for path in AGENT_FILES:
            with self.subTest(agent=str(path.relative_to(REPO_ROOT))):
                data = load_frontmatter(path)
                for field in REQUIRED_FIELDS:
                    self.assertIn(field, data, f"{path.name} missing {field}")

                self.assertEqual(data["name"], path.stem)
                names.append(data["name"])

                description = data["description"]
                self.assertIsInstance(description, str)
                self.assertGreaterEqual(
                    description.count("<example>"),
                    3,
                    f"{path.name} description dropped routing examples",
                )
                self.assertIn("<commentary>", description)

                tools = data["tools"]
                self.assertIsInstance(tools, list)
                self.assertNotIn(
                    "MultiEdit",
                    tools,
                    f"{path.name} still lists removed MultiEdit tool",
                )
                unknown = [tool for tool in tools if tool not in VALID_TOOL_NAMES]
                self.assertEqual(unknown, [], f"{path.name} has unknown tools: {unknown}")

        self.assertEqual(len(names), len(set(names)), "duplicate agent names")


if __name__ == "__main__":
    unittest.main()
