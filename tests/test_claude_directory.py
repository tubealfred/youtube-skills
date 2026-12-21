"""Offline checks for the Claude skills package and its pinned tool contract."""

import json
import re
import unittest

from scripts.build_claude_directory import CATALOG, PACKAGE, ROOT, directory_skill


class ClaudeDirectoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        contract = json.loads((ROOT / "references/tubealfred-tools.json").read_text())
        cls.tools = {tool["mcp_tool"]: tool for tool in contract["tools"]}
        cls.skills = sorted((PACKAGE / "skills").glob("*/SKILL.md"))

    def test_only_the_declared_connection_is_used_for_lookups(self):
        config = json.loads((PACKAGE / ".mcp.json").read_text())
        self.assertEqual(
            config,
            {"mcpServers": {"tubealfred": {"type": "http", "url": "https://mcp.tubealfred.com/"}}},
        )
        manifest = json.loads((PACKAGE / ".claude-plugin/plugin.json").read_text())
        self.assertCountEqual(manifest["network"]["hosts"], ["tubealfred.com", "mcp.tubealfred.com"])
        for path in (PACKAGE / "skills").rglob("*.md"):
            with self.subTest(path=path):
                text = path.read_text()
                self.assertNotRegex(
                    text,
                    r"(?i)\b(?:OpenClaw|REST|TUBEALFRED_API_KEY|X-API-Key|api\.tubealfred\.com)\b|/v1/youtube/",
                )
                # The playlist output includes a calculated watch link, never a lookup.
                links = set(re.findall(r"https?://[^\s`]+", text, re.I))
                if path.parent.name == "youtube-playlist":
                    links.discard("https://www.youtube.com/watch?v={video_id}&list={playlist_id}")
                self.assertFalse(links)

    def test_each_skill_keeps_its_source_workflow_and_version(self):
        manifest = json.loads((PACKAGE / ".claude-plugin/plugin.json").read_text())
        self.assertEqual(len(self.skills), 15)
        for path in self.skills:
            with self.subTest(path=path):
                source = (ROOT / path.relative_to(PACKAGE)).read_text()
                self.assertEqual(directory_skill(source), path.read_bytes())
                header, body = path.read_text().split("---\n", 2)[1:]
                fields = dict(line.split(": ", 1) for line in header.splitlines())
                self.assertEqual(fields["name"], path.parent.name)
                self.assertEqual(json.loads(fields["version"]), manifest["version"])
                self.assertNotIn("metadata", fields)
                self.assertNotIn("allowed-tools", fields)
                # Changing the transport must not discard the requested artifact.
                for text in (source, body):
                    self.assertIn("## Output contract", text)
                self.assertEqual(
                    source.split("## Output contract")[1].split("## Errors")[0],
                    body.split("## Output contract")[1].split("## Errors")[0],
                )

    def test_unrecognized_access_instructions_require_review(self):
        source = (ROOT / "skills/youtube-video/SKILL.md").read_text()
        with self.assertRaisesRegex(ValueError, "safety and access"):
            directory_skill(source.replace("api.tubealfred.com", "other.example"))

    def test_signatures_and_prices_match_the_pinned_tools(self):
        prices = {
            "1 credit per call": "1",
            "1 credit per successfully resolved ID (up to 50 IDs per call)": "1 per resolved ID",
            "0 credits when captions are unavailable; otherwise 1 credit per call": "0 if unavailable, otherwise 1",
            "0 credits when empty; otherwise 1 credit per 20 comments (100 comment minimum, ≥ 5 credits per call)":
                "0 if empty, otherwise 5+",
        }
        seen = set()
        for path in self.skills:
            for row in path.read_text().splitlines():
                if not row.startswith("| ") or " | `youtube_" not in row:
                    continue
                with self.subTest(path=path, row=row):
                    _, signature, price = row[2:-2].split(" | ")
                    name, args = signature.strip("`").removesuffix(")").split("(")
                    spec = self.tools[name]
                    expected = [p["name"] + ("" if p["required"] else "?") for p in spec["parameters"]]
                    self.assertCountEqual(args.split(", ") if args else [], expected)
                    self.assertEqual(price, prices[spec["credit_cost"]])
                    seen.add(name)
        self.assertEqual(seen, set(self.tools))
        catalog = (PACKAGE / CATALOG).read_text()
        self.assertCountEqual(re.findall(r"^\| `(youtube_\w+)` \|", catalog, re.MULTILINE), self.tools.keys())

    def test_comment_and_reply_page_limits(self):
        for kind in ("comments", "replies"):
            for operation in ("list", "page"):
                name = f"youtube_{kind}_{operation}"
                count = next(p for p in self.tools[name]["parameters"] if p["name"] == "count")
                self.assertEqual((count["minimum"], count["maximum"]), (1, 100))
