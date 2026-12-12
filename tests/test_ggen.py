"""Offline tests. All device I/O is replaced before running the CLI."""
import base64
import importlib.machinery
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
loader = importlib.machinery.SourceFileLoader("ggen", str(ROOT / "scripts/ggen"))
g = importlib.util.module_from_spec(importlib.util.spec_from_loader("ggen", loader))
loader.exec_module(g)
from ggen_ui import advance, loading, materials, prompt, similar


def word(text, x, y, score=1):
    return dict(text=text, x=x, y=y, score=score)


def scene(shade, width=1920):
    return dict(width=width, height=1080, pixels=base64.b64encode(bytes([shade])*5184).decode())


def counts(n):
    return [word("LVアップ", 960, 95), word("LVアップ素材を使用してユニットを強化します。", 955, 177),
            word("キャンセル", 773, 996), word("LVアップ", 1146, 995),
            word("0/61284", 580, 400), word("0/82122", 770, 400), word(f"{n}/37", 960, 400)]


DIALOG = [word("スキップ", 1770, 70), word("ホーム", 196, 1035),
          word("グエル", 590, 750), word("久しぶり", 732, 836)]
DONE = [word("報告完了", 958, 382), word("リクエストRANK", 816, 625)]
RECEIPT = [word("受取結果", 960, 94), word("以下の報酬を受け取りました。", 956, 181),
           word("OK", 959, 996)]


class HelperTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.tmp = Path(folder.name)
        self.calls = []
        self.pages = []
        self.words = []

        def fake_run(*args, **options):
            self.calls.append(args)
            return b""

        def fake_capture(path):
            frame, self.words = self.pages.pop(0)
            path.write_bytes(b"fixture")
            return frame

        patches = (mock.patch.object(g, "DATA", self.tmp), mock.patch.object(g, "run", fake_run),
                   mock.patch.object(g, "verify_device"), mock.patch.object(g, "native", return_value={"match": True}),
                   mock.patch.object(g, "screenshot", fake_capture),
                   mock.patch.object(g, "recognize", lambda _, fast=False: self.words),
                   mock.patch.object(g.time, "sleep"))
        for patch in patches:
            patch.start()
            self.addCleanup(patch.stop)

    def cli(self, *args):
        with mock.patch.object(sys, "argv", ["ggen", *args]):
            return g.execute(g.parse(), self.tmp)

    def start(self, skill="gundam-task-clear"):
        self.pages = [(scene(0), [])] * 2
        return self.cli("see", skill)["frame"]

    def test_separate_video_progress_no_device(self):
        self.cli("mark", g.VIDEO, "GameID turn 2")
        self.assertEqual(self.cli("status", g.VIDEO)["note"], "GameID turn 2")
        self.assertFalse(self.cli("status", "gundam-task-clear"))
        g.verify_device.assert_not_called()
        self.assertFalse(self.calls)

    def test_changed_screen_or_wrong_id_never_taps(self):
        token = self.start()
        self.pages = [(scene(70), [])]
        result = self.cli("tap", token, "570", "580", "--strict")
        self.assertEqual(result["actions"], [])
        with self.assertRaises(RuntimeError):
            self.cli("tap", token, "570", "580")
        self.assertFalse(self.calls)
        self.assertFalse(similar(scene(50), scene(50, 1080)))

    def test_bad_coordinates_and_failed_capture_do_not_replay(self):
        token = self.start()
        self.pages = [(scene(0), [])] * 2
        with self.assertRaises(ValueError):
            self.cli("tap", token, "1920", "500")
        self.assertFalse(self.calls)
        with self.assertRaises(IndexError):
            self.cli("tap", token, "500", "500")
        with self.assertRaises(RuntimeError):
            self.cli("tap", token, "500", "500")
        self.assertEqual(len(self.calls), 1)

    def test_button_changed_without_page_transition(self):
        token = self.start()
        self.pages = [(scene(0), [])]
        g.native.return_value = {"match": False}
        result = self.cli("tap", token, "1620", "860", "--strict")
        self.assertEqual(result["actions"], [])
        self.assertFalse(self.calls)

    def test_dialogue_finishes_at_reward(self):
        token = self.start()
        self.pages = [(scene(0), [])]
        for shade, labels in ((60, DIALOG), (100, DONE), (150, RECEIPT)):
            self.pages.extend([(scene(shade), labels)] * 2)
        result = self.cli("tap", token, "1620", "860", "--dialog")
        self.assertEqual(result["actions"], ["tap", "dialog", "報告完了"])
        self.assertEqual(len(self.calls), 3)
        self.assertTrue(all(c[:5] == (g.ADB, "-s", "127.0.0.1:5555", "shell", "input")
                            for c in self.calls))
        self.assertTrue(advance(RECEIPT, "receipt"))

    def test_no_generic_skip_ok_or_commit(self):
        for labels in ([], [DIALOG[0]], [RECEIPT[-1]], DIALOG + [word("納品確認", 958, 94)],
                       RECEIPT + [word("ダイヤ購入", 400, 400)], DONE + [word("キャンセル", 774, 996)]):
            for mode in ("dialog", "receipt", "next"):
                self.assertIsNone(advance(labels, mode))
        labels = [word("TAP TO NEXT", 963, 1028), word("61式戦車", 987, 948)]
        self.assertIsNone(advance(labels, "next", "別機"))
        self.assertTrue(advance(labels, "next", "61式戦車"))

    def test_ocr_timeout_never_advances(self):
        token = self.start()
        self.pages = [(scene(0), DIALOG)]
        with mock.patch.object(g, "recognize", return_value=None):
            result = self.cli("flow", token, "dialog")
        self.assertFalse(self.calls)
        self.assertEqual(result["result"], "inspect-ocr-unavailable")

    def test_background_animation_and_price_changes(self):
        still = scene(0)
        sample = scene(0)
        sample["pixels"] = base64.b64encode(bytes([40])*500 + bytes(4684)).decode()
        self.assertTrue(similar(still, sample, (1650, 450)))
        self.assertFalse(similar(still, sample, (1650, 450), strict=True))
        self.assertFalse(similar(still, sample, (180, 45)))

    def test_select_five_stops_before_confirmation(self):
        token = self.start()
        self.pages = [(scene(0), counts(1))]
        for n in range(2, 6):
            self.pages.extend([(scene(n*20), counts(n))] * 2)
        result = self.cli("five", token)
        self.assertEqual(result["result"], "five-selected-verify-before-confirming")
        self.assertEqual([c[-3:] for c in self.calls], [("tap", "960", "350")]*4)

    def test_bad_or_stalled_count_stops(self):
        token = self.start()
        self.pages = [(scene(0), counts(1))] * 3
        self.assertEqual(self.cli("five", token)["result"], "inspect-materials")
        self.assertEqual(len(self.calls), 1)
        mixed = counts(1)
        mixed[-2]["text"] = "3/82122"
        self.assertIsNone(materials(mixed))
        self.assertIsNone(materials(counts(4)[:-1] + [word("4737", 961, 400)]))

    def test_manual_battle_rejects_helpers(self):
        token = self.start("gundam-youtube-follow")
        for args in (("watch", token), ("flow", token, "receipt"), ("five", token),
                     ("tap", token, "20", "20", "--dialog")):
            with self.assertRaises(ValueError):
                self.cli(*args)
        self.assertFalse(self.calls)

    def test_wait_through_loading_and_watch_without_taps(self):
        spin = [word("NOW LOADING...", 1550, 990)]
        self.assertTrue(loading(spin))
        self.assertTrue(prompt([word("FAILED", 960, 450)]))
        self.pages = [(scene(0), spin)] * 2 + [(scene(50), [])] * 2
        result = self.cli("see", "gundam-event-new")
        self.assertEqual(result["samples"], 4)
        self.pages = [(scene(25), [word("AUTO", 1500, 100)]),
                      (scene(125), [word("BATTLE CLEAR", 960, 450)])]
        self.assertEqual(self.cli("watch", result["frame"])["samples"], 2)
        self.assertFalse(self.calls)

    def test_mirrors_and_shared_rules(self):
        rules = set()
        for name in g.SKILLS:
            path = Path("skills", name, "SKILL.md")
            text = (ROOT / path).read_text()
            rules.add(text.split("## 基本規則\n")[1].split("\n## ")[0])
            mirror = ROOT / ".agents" / path
            if (ROOT / ".agents/skills").is_dir():
                self.assertEqual(text, mirror.read_text(), name)
        self.assertEqual(len(rules), 1)
        record = Path("skills/gundam-youtube-record/SKILL.md")
        if (ROOT / ".agents/skills").is_dir():
            self.assertEqual((ROOT / record).read_text(), (ROOT / ".agents" / record).read_text())


if __name__ == "__main__":
    unittest.main()
