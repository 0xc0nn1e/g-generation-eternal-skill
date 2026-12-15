"""Offline tests for scripts/ggen-video. No network, yt-dlp or ffmpeg runs."""
import contextlib
import importlib.machinery
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
loader = importlib.machinery.SourceFileLoader("ggen_video", str(ROOT / "scripts/ggen-video"))
v = importlib.util.module_from_spec(importlib.util.spec_from_loader("ggen_video", loader))
loader.exec_module(v)
GID = "fU6Fb2CSQnI"


class VideoTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.tmp = Path(folder.name)
        self.calls = []
        for patch in (mock.patch.object(v, "VIDEO", self.tmp),
                      mock.patch.object(v, "FFMPEG", self.tmp / "ffmpeg")):
            patch.start()
            self.addCleanup(patch.stop)

    def fake_ffmpeg(self, *args):
        self.calls.append(args)
        for i in (1, 2):
            (Path(args[-1]).parent / f"{i:04d}.jpg").touch()

    def test_only_a_strict_id_reaches_paths_and_yt_dlp(self):
        for link in (f"https://www.youtube.com/watch?v={GID}&t=12s&list=PLx",
                     f"https://youtu.be/{GID}?t=3", f"https://m.youtube.com/shorts/{GID}", GID):
            self.assertEqual(v.game_id(link), GID)
        for bad in ("https://www.youtube.com/playlist?list=PLx", f"https://example.com/watch?v={GID}",
                    "https://youtu.be/../../etc", "../../etc/x"):
            with self.assertRaises(ValueError):
                v.game_id(bad)
        self.assertEqual(v.seconds("00:01:42.250"), 102.25)
        with self.assertRaises(ValueError):
            v.seconds("-3")
        with contextlib.redirect_stderr(io.StringIO()):
            for argv in (["sheet", GID, "20", "10"], ["sheet", GID, "0", "--every", "0"],
                         ["frame", GID, "5", "--crop", "0", "0", "0", "9"]):
                with self.assertRaises(SystemExit):
                    v.parse(argv)

        (self.tmp / "ffmpeg").touch()
        answers = [json.dumps(dict(id=GID, title="t", duration=970))]

        def fake_run(*args):
            self.calls.append(args)
            (self.tmp / GID / "source.mp4").touch()
            return answers.pop()

        with mock.patch.object(v, "run", fake_run):
            result = v.get(GID)[0]
        self.assertEqual(self.calls[0][-1], "https://www.youtube.com/watch?v=" + GID)
        self.assertEqual((result["duration"], json.loads((self.tmp / GID / "info.json").read_text())["title"]),
                         (970, "t"))

    def test_sheets_and_frames_named_by_video_time(self):
        folder = self.tmp / GID
        folder.mkdir()
        (folder / "source.mp4.part").touch()
        with mock.patch.object(v, "ffmpeg", self.fake_ffmpeg), self.assertRaises(RuntimeError):
            v.sheet(GID, 96.0, 120.0, 1.0)
        (folder / "source.mp4").touch()
        with mock.patch.object(v, "ffmpeg", self.fake_ffmpeg):
            made = v.sheet(GID, 96.0, 120.0, 1.0)
            shot = v.frame(GID, 108.5, [1260, 0, 660, 300])[0]
        self.assertEqual([(Path(m["sheet"]).name, m["end"]) for m in made],
                         [("1s-0096.00.jpg", 112.0), ("1s-0112.00.jpg", 120.0)])
        self.assertTrue(all(Path(m["sheet"]).exists() for m in made))
        self.assertTrue(str(self.calls[0][6]).endswith("source.mp4"))
        self.assertIn("fps=1/1.0:start_time=96.0", self.calls[0][8])
        self.assertEqual(Path(shot["frame"]).name, "0108.50-1260-0-660-300.png")
        self.assertIn("crop=660:300:1260:0", self.calls[1])


if __name__ == "__main__":
    unittest.main()
