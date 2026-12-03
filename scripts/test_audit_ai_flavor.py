#!/usr/bin/env python3
"""Unit and regression tests for audit_ai_flavor.py and im-human skill integrity."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
sys.path.insert(0, str(SCRIPT_DIR))

import audit_ai_flavor  # noqa: E402


class AuditTextRulesTests(unittest.TestCase):
    def test_clean_taiwan_prose_passes(self) -> None:
        text = (
            "把快取換成 Redis 之後，首頁查詢的 P99 延遲從 820ms 降到 95ms。\n\n"
            "不過這一步只會減輕讀取壓力；如果遇到秒殺活動那種瞬間大量寫入，資料庫還是會鎖死，"
            "那部分下週要另外接 Kafka 佇列來緩衝。\n"
        )
        res = audit_ai_flavor.audit_text(text)
        self.assertEqual(res["status"], "pass")
        self.assertEqual(res["findings"], [])

    def test_clean_english_prose_passes(self) -> None:
        text = (
            "Redis cuts read latency right away. If you hit write spikes during peak traffic, "
            "pair it with a write queue.\n"
        )
        res = audit_ai_flavor.audit_text(text)
        self.assertEqual(res["status"], "pass")
        self.assertEqual(res["findings"], [])

    def test_detects_second_gen_autopsy_and_defensive_slop(self) -> None:
        text = (
            "提交組的重量未另報。在 02:14 處，畫面左側綠圈標出示範者肩部位置，箭頭指向槓鈴。\n"
            "這只回答了讀取問題，沒有解決寫入鎖死。不能拿分數直接判定實際效果。\n"
            "先記下延遲作為比較基準，再把命中率分開記錄。\n"
        )
        res = audit_ai_flavor.audit_text(text)
        rules = {f["rule"] for f in res["findings"]}
        self.assertEqual(res["status"], "review")
        self.assertIn("clinical_autopsy_register", rules)
        self.assertIn("pixel_caption_reporting", rules)
        self.assertIn("defensive_scope_policing", rules)
        self.assertIn("bookkeeper_verbalization", rules)

    def test_detects_meme_defensive_negation_cluster(self) -> None:
        text = (
            "這只能說明快取有命中，不足以證明整體架構穩定，也不等同於寫入問題已解決。\n"
            "我們不能僅憑單次壓測就斷定系統沒問題，更準確地說，這尚不能視為最終結論。\n"
        )
        res = audit_ai_flavor.audit_text(text)
        rules = {f["rule"] for f in res["findings"]}
        self.assertEqual(res["status"], "review")
        self.assertIn("defensive_scope_policing", rules)
        self.assertIn("defensive_negation_cluster", rules)

    def test_isolated_negations_in_operational_instructions_pass(self) -> None:
        text = (
            "預覽連結不等同於正式發布。\n\n"
            "連線後不能只看預設清單，請到「全部」選擇專案。\n\n"
            "備份目前還不能確認是否成功，請檢查執行紀錄。\n\n"
            "目前無法說明原因，但可以先回滾。\n"
        )
        self.assertEqual(audit_ai_flavor.audit_text(text)["findings"], [])

    def test_detects_academic_defensive_disclaimers_zh_and_en(self) -> None:
        zh_text = (
            "我們並不聲稱本樣本能代表所有情境，本文僅在兩個資料集上做了初步嘗試，只能提供有限參考。\n"
            "遺憾的是，本方法仍明顯落後既有基線。\n"
        )
        zh_res = audit_ai_flavor.audit_text(zh_text)
        zh_rules = {f["rule"] for f in zh_res["findings"]}
        self.assertEqual(zh_res["status"], "review")
        self.assertIn("defensive_scope_policing", zh_rules)

        en_text = (
            "Although this modest preliminary inquiry has limits, we do not claim that our classifier "
            "covers all domains, and it might cautiously be suggested that it merely attempts to help.\n"
        )
        en_res = audit_ai_flavor.audit_text(en_text)
        en_rules = {f["rule"] for f in en_res["findings"]}
        self.assertEqual(en_res["status"], "review")
        self.assertIn("en_defensive_disclaimer", en_rules)

    def test_detects_first_gen_marketing_slop_and_english_slop(self) -> None:
        text = (
            "在當今瞬息萬變的時代，這個方案全面賦能團隊，打造價值閉環。\n"
            "It's worth noting that we can leverage this seamless platform.\n"
            "希望這對你有幫助！\n"
        )
        res = audit_ai_flavor.audit_text(text)
        rules = {f["rule"] for f in res["findings"]}
        self.assertIn("trend_opener", rules)
        self.assertIn("inflated_abstract_words", rules)
        self.assertIn("assistant_route_marker", rules)
        self.assertIn("en_throat_clearing", rules)
        self.assertIn("en_banned_words", rules)

    def test_detects_simplified_residue_and_mainland_terms(self) -> None:
        text = "這段代碼在內存裡有錯誤，禁助理開場与客套收尾，還要再標注一下視頻連結。\n"
        res = audit_ai_flavor.audit_text(text)
        rules = {f["rule"] for f in res["findings"]}
        self.assertIn("simplified_chinese_residue", rules)
        self.assertIn("mainland_terms", rules)

    def test_detects_tool_artifacts_even_inside_backticks_and_links(self) -> None:
        text = "報名看這裡：`https://example.com/signup?utm_source=chatgpt.com`。\n"
        res = audit_ai_flavor.audit_text(text)
        rules = {f["rule"] for f in res["findings"]}
        self.assertIn("tool_artifacts", rules)

    def test_no_cross_sentence_binary_contrast_false_positive(self) -> None:
        safe_text = "這不是快取失效造成的。不過從監控圖來看，問題反而是連線池太小。\n"
        res = audit_ai_flavor.audit_text(safe_text)
        rules = {f["rule"] for f in res["findings"]}
        self.assertNotIn("binary_contrast", rules)

    def test_masks_programming_code_fences_but_scans_plain_prompt_fences(self) -> None:
        code_doc = (
            "設定檔說明如下：\n\n"
            "```python\n"
            "def empower_client(robust=True):\n"
            "    return 'seamless'\n"
            "```\n"
        )
        self.assertEqual(audit_ai_flavor.audit_text(code_doc)["findings"], [])

        prompt_doc = "```\n這個方案將賦能所有團隊。\n```\n"
        rules = {f["rule"] for f in audit_ai_flavor.audit_text(prompt_doc)["findings"]}
        self.assertIn("inflated_abstract_words", rules)

    def test_masks_negative_examples(self) -> None:
        doc = (
            "**改寫前**\n\n"
            "> 在當今時代，這賦能了團隊，希望這對你有幫助！\n\n"
            "**改寫後**\n\n"
            "> 這套流程幫團隊每週省下兩小時。\n"
        )
        res = audit_ai_flavor.audit_text(doc)
        self.assertEqual(res["status"], "pass")
        self.assertEqual(res["findings"], [])

    def test_table_masks_only_negative_example_cells(self) -> None:
        doc = (
            "| 問題 | 改寫前 | 改寫後 |\n"
            "| --- | --- | --- |\n"
            "| 防禦性草稿 | ❌ 這只回答了讀取問題，沒有解決寫入鎖死。 | "
            "✅ 「這只回答了讀取問題，沒有解決寫入鎖死。」 |\n"
            "| 狀態 | ❌ 未完成 | 這只回答了讀取問題，沒有解決寫入鎖死。 |\n"
            "| 連結 | ❌ draft | `https://example.com/?utm_source=chatgpt.com` |\n"
        )
        for table in (doc, "\n".join(line.strip("| ") for line in doc.splitlines())):
            with self.subTest(table=table):
                res = audit_ai_flavor.audit_text(table)
                self.assertEqual(res["status"], "review")
                defensive = [f for f in res["findings"] if f["rule"] == "defensive_scope_policing"]
                self.assertEqual([f["line"] for f in defensive], [3, 4])
                artifacts = [f for f in res["findings"] if f["rule"] == "tool_artifacts"]
                self.assertEqual([f["line"] for f in artifacts], [5])

    def test_table_negative_example_with_escaped_pipe_passes(self) -> None:
        doc = (
            "| 改寫前 | 改寫後 |\n"
            "| --- | --- |\n"
            "| ❌ 原稿 \\| 這只回答了讀取問題，沒有解決寫入鎖死。 | "
            "✅ 首頁查詢延遲降到 95ms。 |\n"
        )
        for table in (doc, "\n".join(line.strip("| ") for line in doc.splitlines())):
            with self.subTest(table=table):
                self.assertEqual(audit_ai_flavor.audit_text(table)["findings"], [])

    def test_table_without_outer_pipes_scans_after_first_negative_cell(self) -> None:
        doc = (
            "改寫前 | 改寫後\n"
            "--- | ---\n"
            "❌ 無法證明 | ✅ 這只回答了讀取問題，沒有解決寫入鎖死。\n"
        )
        res = audit_ai_flavor.audit_text(doc)
        self.assertEqual(res["status"], "review")
        defensive = [f for f in res["findings"] if f["rule"] == "defensive_scope_policing"]
        self.assertEqual([f["line"] for f in defensive], [3])


class AuditShapeAndCrlfTests(unittest.TestCase):
    def test_crlf_paragraph_uniformity_and_real_line_numbers(self) -> None:
        para = "這是一段長度刻意湊得剛剛好差不多的測試文字，用來驗證機器切吐司式的段落長度偵測有沒有正常運作。"
        text = "\r\n\r\n" + "\r\n\r\n".join([para] * 5) + "\r\n\r\n概念：一\r\n問題：二\r\n結論：三\r\n"
        res = audit_ai_flavor.audit_text(text)
        rules = {f["rule"]: f for f in res["findings"]}
        self.assertIn("over_even_paragraph_distribution", rules)
        self.assertIn("template_colon", rules)
        # Check exact 1-based line number (2 leading blank lines + 5 paras separated by blank lines -> line 13)
        self.assertEqual(rules["template_colon"]["line"], 13)

    def test_bold_colon_bullets_and_punctuation_rules(self) -> None:
        text = (
            "- **設計**：重做介面\n"
            "- **速度**：載入變快\n"
            "- **安全**：補上驗證\n"
            "- **成本**：少花一半\n\n"
            "我後來發現,這是“測試”句子——第一處——第二處——第三處。\n"
        )
        res = audit_ai_flavor.audit_text(text)
        rules = {f["rule"] for f in res["findings"]}
        self.assertIn("cookie_cutter_bold_bullets", rules)
        self.assertIn("halfwidth_punct_in_zh", rules)
        self.assertIn("curly_quotes_in_zh", rules)
        self.assertIn("cookie_cutter_em_dash", rules)



class HTMLAuditTests(unittest.TestCase):
    def test_markup_entities_and_source_lines(self) -> None:
        doc = (
            "<!doctype html>\n"
            "<html><head><title>課程</title></head><body>\n"
            "<p>在這裡學習。</p>\n"
            "<p>真正的<strong>核心在於</strong>練習。&#x8CE6;能</p>\n"
            "<p>這只回答了<em>讀取問題</em>，沒有解決寫入鎖死。</p>\n"
            '<img alt="希望這能幫到你" src="photo.png">\n'
            '<a href="https://example.com/?a=1&amp;utm_source=chatgpt.com">來源</a>\n'
            "</body></html>"
        )
        res = audit_ai_flavor.audit_html(doc)
        matches = {(f["rule"], f["line"]) for f in res["findings"]}
        self.assertIn(("essence_claim", 4), matches)
        self.assertIn(("inflated_abstract_words", 4), matches)
        self.assertIn(("defensive_scope_policing", 5), matches)
        self.assertIn(("assistant_route_marker", 6), matches)
        self.assertIn(("tool_artifacts", 7), matches)
        self.assertEqual(res["status"], "review")

    def test_clean_copy_ignores_programming_and_comments(self) -> None:
        doc = (
            "<style>.robust{content:'賦能'}</style>\n"
            "<!-- 希望這能幫到你 -->\n"
            '<script>const robust = "核心在於"; function delve(){}</script>\n'
            "<pre><code>let robust = '賦能';</code></pre>\n"
            '<p>執行 <code>robust</code> 指令，首頁延遲降到 95ms。</p>\n'
            '<p class="comprehensive" data-value="賦能">完成。</p>'
        )
        self.assertEqual(audit_ai_flavor.audit_html(doc)["findings"], [])

    def test_inline_continuity_and_wrapped_source_location(self) -> None:
        doc = (
            "<p>前文。\n"
            "  這只回答了<strong>讀取問題</strong>，沒有解決寫入鎖死。</p>\n"
            "<p>It's worth\n"
            "<em>noting</em> that latency fell.</p>"
        )
        res = audit_ai_flavor.audit_html(doc)
        matches = {(f["rule"], f["line"]) for f in res["findings"]}
        self.assertIn(("defensive_scope_policing", 2), matches)
        self.assertIn(("en_throat_clearing", 3), matches)

    def test_embedded_lesson_json_and_html_fragments(self) -> None:
        doc = (
            '<script type="application/json">\n'
            '{"title":"核心在於練習",\n'
            ' "body":"<p>希望這能幫到你</p><pre>賦能</pre>",\n'
            ' "searchText":"希望這能幫到你",\n'
            ' "url":"https://example.com/?utm_source=chatgpt.com"}\n'
            '</script>\n'
            '<script>\n'
            'const DATA = [{"body":"<p>這只回答了讀取問題，沒有解決寫入鎖死。</p>",'
            '"searchText":"這只回答了讀取問題，沒有解決寫入鎖死。"}],'
            'MODULES=[{"title":"It is vital. Hope you finish."}],'
            'QUIZ={"feedback":"Great question"};\n'
            'window.MORE = {"label":"下面我們來測試"};\n'
            'const variable = "希望這能幫到你";\n'
            '</script>'
        )
        res = audit_ai_flavor.audit_html(doc)
        matches = [(f["rule"], f["line"]) for f in res["findings"]]
        self.assertIn(("essence_claim", 2), matches)
        self.assertEqual(matches.count(("assistant_route_marker", 3)), 1)
        self.assertIn(("tool_artifacts", 5), matches)
        self.assertEqual(matches.count(("defensive_scope_policing", 8)), 1)
        self.assertIn(("en_throat_clearing", 8), matches)
        self.assertIn(("assistant_route_marker", 9), matches)
        self.assertNotIn(("assistant_route_marker", 10), matches)
        self.assertNotIn("inflated_abstract_words", [rule for rule, _ in matches])

    def test_directory_glob_explicit_and_case_insensitive_extensions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            nested = root / "lessons"
            nested.mkdir()
            clean = root / "clean.HTM"
            dirty = nested / "dirty.HTML"
            clean.write_text("<p>延遲降到 95ms。</p>", encoding="utf-8-sig")
            dirty.write_text("<p>核心在於賦能。</p>", encoding="utf-8")
            (root / "code.js").write_text("賦能", encoding="utf-8")
            ignored = root / "node_modules"
            ignored.mkdir()
            (ignored / "skip.html").write_text("<p>賦能</p>", encoding="utf-8")
            paths = audit_ai_flavor.expand_input_paths([str(root), str(dirty)])
            self.assertEqual(set(paths), {clean, dirty})
            for inputs in ([str(root)], [str(nested / "*.HTML")], [str(dirty)]):
                with self.subTest(inputs=inputs):
                    proc = subprocess.run(
                        [sys.executable, str(SCRIPT_DIR / "audit_ai_flavor.py"),
                         *inputs, "--json", "--fail-on-review"],
                        capture_output=True, text=True, encoding="utf-8",
                    )
                    self.assertEqual(proc.returncode, 1, msg=proc.stderr)
                    result = json.loads(proc.stdout)
                    self.assertEqual(result[str(dirty)]["status"], "review")
                    if str(clean) in result:
                        self.assertEqual(result[str(clean)]["status"], "pass")


class CliAndRepoIntegrityTests(unittest.TestCase):
    def test_cli_glob_and_fail_on_review_exit_codes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            clean_file = tmp_dir / "clean.md"
            dirty_file = tmp_dir / "dirty.md"
            clean_file.write_text("這裡只改了連線池設定，延遲降到 90ms。\n", encoding="utf-8")
            dirty_file.write_text("在當今時代，這賦能了系統。\n", encoding="utf-8")

            ok = subprocess.run(
                [sys.executable, str(SCRIPT_DIR / "audit_ai_flavor.py"), str(clean_file), "--fail-on-review", "--json"],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(ok.returncode, 0)
            parsed = json.loads(ok.stdout)
            self.assertEqual(parsed[str(clean_file)]["status"], "pass")

            bad = subprocess.run(
                [sys.executable, str(SCRIPT_DIR / "audit_ai_flavor.py"), str(tmp_dir / "*.md"), "--fail-on-review"],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(bad.returncode, 1)

            missing = subprocess.run(
                [sys.executable, str(SCRIPT_DIR / "audit_ai_flavor.py"), str(tmp_dir / "nonexistent.md")],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(missing.returncode, 2)

    def test_repo_readme_passes_and_links_exist(self) -> None:
        for name in ("README.md", "README.en.md"):
            with self.subTest(readme=name):
                readme = (REPO_ROOT / name).read_text(encoding="utf-8")
                res = audit_ai_flavor.audit_text(readme)
                self.assertEqual(res["status"], "pass", msg=f"{name} findings: {res['findings']}")

        # Check custom instructions prompt body fits <= 1500 chars
        ci_text = (REPO_ROOT / "prompts" / "chatgpt-custom-instructions.md").read_text(encoding="utf-8")
        body = ci_text.split("```\n", 1)[1].rsplit("\n```", 1)[0]
        self.assertLessEqual(len(body), 1500)

        # Check every relative markdown link in all markdown files resolves cleanly
        import re

        for md_file in REPO_ROOT.rglob("*.md"):
            content = md_file.read_text(encoding="utf-8")
            for m in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", content):
                target = m.group(1)
                if target.startswith(("http://", "https://")):
                    continue
                target_path = target.split("#")[0]
                if not target_path:
                    continue
                resolved = (md_file.parent / target_path).resolve()
                self.assertTrue(
                    resolved.exists(),
                    msg=f"Broken link in {md_file.relative_to(REPO_ROOT)}: {target}",
                )


if __name__ == "__main__":
    unittest.main()
