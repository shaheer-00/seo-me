import json
import tempfile
import unittest
from pathlib import Path
from test_core import cli, lint_article

def synthetic_article(tier):
    minimum, _, h2_count, images, links, _ = lint_article.TIERS[tier]
    answer = " ".join(["fixture"] * 40)
    paragraph = " ".join(["sample"] * (minimum // (h2_count - 1) + 1))
    questions = [(f"Test question {index}?", answer) for index in range(1, 6)]
    nodes = [
        {"@type": "Article", "headline": "Fixture topic", "author": {"name": "Fixture"},
         "datePublished": "2026-01-01", "description": "Test fixture"},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": question, "acceptedAnswer": {"@type": "Answer", "text": text}}
            for question, text in questions
        ]},
    ]
    fragments = ["<h1>Fixture topic</h1>", f"<p>{answer}</p>", "<!--TOC-->"]
    for index in range(1, h2_count):
        fragments.append(f'<h2 id="section-{index}">Section {index}</h2><p>{paragraph}</p>')
    for index in range(images):
        lazy = ' loading="lazy"' if index else ""
        fragments.append(f'<img src="/assets/test-{index}.webp" alt="Test diagram" width="1200" height="630"{lazy}>')
    for index in range(links):
        fragments.append(f'<a href="/section-{index}">Section reference {index}</a>')
    fragments.append('<h2 id="faq">Frequently asked questions</h2>')
    fragments.extend(f"<h3>{question}</h3><p>{text}</p>" for question, text in questions)
    fragments.append(f'<script type="application/ld+json">{json.dumps({"@graph": nodes})}</script>')
    return "\n".join(fragments)

class ArticleTiers(unittest.TestCase):
    def test_each_tier_can_pass_quality_gate(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            sections = root / "sections"
            sections.mkdir()
            for tier in lint_article.TIERS:
                with self.subTest(tier=tier):
                    (sections / "01.html").write_text(synthetic_article(tier), encoding="utf-8")
                    assembly = cli("assemble.py", root, "--tier", tier)
                    self.assertEqual(assembly.returncode, 0, assembly.stderr)
                    result = cli("lint_article.py", root / "article.html", "--keyword", "fixture topic", "--tier", tier)
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
