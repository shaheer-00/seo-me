import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

import audit
import detect_stack
import gen_llms
import gen_robots
import gen_sitemap
import indexnow
import lint_article
import reconcile
import state

FIXTURES = {"static": "Static HTML", "next": "Next.js", "astro": "Astro", "php": "PHP", "wordpress": "WordPress"}

def cli(script, *args, root=ROOT):
    return subprocess.run([sys.executable, "-X", "utf8", str(SCRIPTS / script), *map(str, args)],
                          cwd=root, capture_output=True, text=True, encoding="utf-8",
                          env={**os.environ, "SEO_ME_ASCII": "0"})

class CoreTests(unittest.TestCase):
    def test_audit_scope_persists_across_separate_invocations(self):
        for level in ("Audit", "Growth"):
            with self.subTest(level=level), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                def run(script, *args):
                    result = cli(script, *args, root=root)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    return result.stdout

                run("state.py", "init", "example.com", "Static HTML", level)
                if level == "Growth":
                    run("state.py", "step", "Articles", "needs_you", "--note", "Review draft")
                    run("state.py", "scope", "audit")
                run("state.py", "step", "Technical audit", "needs_you", "--note", "Review broken-link fix")
                run("reconcile.py")
                resume = run("ui.py", "resume")
                checklist = (root / "seo-me/CHECKLIST.md").read_text(encoding="utf-8")
                self.assertIn("Scope: audit and repair only", resume)
                self.assertIn("Waiting on you: Technical audit", resume)
                self.assertNotIn("Articles", resume)
                self.assertIn("Review broken-link fix", checklist)
                self.assertNotIn("Articles", checklist)
                self.assertNotIn("Keyword data", checklist)
                if level == "Growth":
                    self.assertEqual(state.read(root)["steps"]["Articles"]["note"], "Review draft")
                    run("state.py", "scope", "default")
                    self.assertIn("Articles", run("ui.py", "resume"))

    def test_fixtures_fresh_resume_and_article_only(self):
        for fixture, stack in FIXTURES.items():
            for level in ("Basic", "Article"):
                with self.subTest(fixture=fixture, level=level), tempfile.TemporaryDirectory() as temp:
                    root = Path(temp)
                    shutil.copytree(ROOT / "fixtures" / fixture, root, dirs_exist_ok=True)
                    self.assertEqual(detect_stack.detect(root)[0], stack)
                    self.assertIn("first run", cli("ui.py", "banner", stack, "example.com", root=root).stdout)
                    init = cli("state.py", "init", "example.com", stack, level, root=root)
                    self.assertEqual(init.returncode, 0, init.stderr)
                    self.assertEqual(state.read(root)["steps"]["robots.txt"]["status"], "skipped" if level == "Article" else "pending")
                    if level == "Basic":
                        inventory = root / "seo-me/.local/site.json"
                        inventory.write_text(json.dumps({
                            "origin": "https://example.com", "title": "Fixture",
                            "summary": "A test site", "ai_policy": "allow",
                            "engines": ["google"], "pages": [{"url": "https://example.com", "title": "Home"}],
                        }), encoding="utf-8")
                        robots = root / detect_stack.detect(root)[1] / "robots.txt"
                        preview = cli("setup_index.py", inventory, root=root)
                        self.assertEqual(preview.returncode, 0, preview.stderr)
                        self.assertFalse(robots.exists())
                        apply = cli("setup_index.py", inventory, "--apply", root=root)
                        self.assertEqual(apply.returncode, 0, apply.stderr)
                        self.assertTrue(robots.exists())
                        self.assertEqual(state.read(root)["steps"]["robots.txt"]["status"], "done")
                        robots.unlink()
                    self.assertEqual(cli("reconcile.py", root=root).returncode, 0)
                    if level == "Basic":
                        self.assertEqual(state.read(root)["steps"]["robots.txt"]["status"], "pending")
                    self.assertIn("Welcome back", cli("ui.py", "resume", root=root).stdout)

    def test_hash_guard_reconcile_and_migration(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            data = state.initialize(root, "example.com", "Static HTML", "Basic")
            state.guarded_write(root, data, "robots.txt", "original\n", apply=True)
            state.set_step(root, data, "robots.txt", "done", files=["robots.txt"])
            (root / "robots.txt").write_text("hand edit", encoding="utf-8")
            diff, guarded = state.guarded_write(root, data, "robots.txt", "new\n", apply=True)
            self.assertTrue(guarded)
            self.assertIn("-hand edit", diff)
            self.assertEqual((root / "robots.txt").read_text(encoding="utf-8"), "hand edit")
            (root / "robots.txt").unlink()
            self.assertEqual(reconcile.reconcile(root)[0][0], "robots.txt")
            self.assertEqual(state.read(root)["steps"]["robots.txt"]["status"], "pending")
            data.pop("schema")
            state.dump(root / "seo-me/state.json", data)
            self.assertEqual(state.read(root)["schema"], 1)

    def test_generators(self):
        origin = "https://example.com"
        self.assertIn("ClaudeBot\nDisallow: /", gen_robots.generate(origin, ["google"], "block"))
        files = gen_sitemap.generate([{"url": origin + "/one"}, {"url": origin + "/two"}], origin, 1)
        self.assertEqual(set(files), {"sitemap.xml", "sitemap-1.xml", "sitemap-2.xml"})
        for xml in files.values():
            ElementTree.fromstring(xml)
        self.assertIn("[Home](https://example.com)", gen_llms.generate("Site", "Summary", [{"title": "Home", "url": origin}]))
        data = indexnow.payload(origin, "testkey123", [origin, origin])
        self.assertEqual(data["urlList"], [origin])
        with self.assertRaises(ValueError):
            indexnow.payload(origin, "testkey123", ["https://other.example/"])
        self.assertIn("Missing viewport", audit.audit(ROOT / "fixtures/static"))

    def test_assemble_status_and_lint_rejects_thin_articles(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "sections").mkdir()
            (root / "sections/01.html").write_text('<h1>Topic</h1><!--TOC--><h2 id="details">Details</h2>', encoding="utf-8")
            status = cli("assemble.py", root, "--status")
            self.assertIn("H2 sections so far: 1", status.stdout)
            self.assertFalse((root / "article.html").exists())
            self.assertEqual(cli("assemble.py", root).returncode, 0)
            for tier in lint_article.TIERS:
                lint = cli("lint_article.py", root / "article.html", "--keyword", "topic", "--tier", tier)
                self.assertEqual(lint.returncode, 1)
                self.assertIn("Word count", lint.stdout)
