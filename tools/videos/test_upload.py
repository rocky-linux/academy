"""Checks that need neither the network nor the Google libraries: python3 -m unittest discover tools/videos"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import upload as up

TEXT = "Search\nRocky Linux Academy · Admin Guide\n\nChapters:\n0:00 Welcome\n"


class UploadTest(unittest.TestCase):
    def test_declarations(self):
        body = up.metadata(TEXT, "private")
        self.assertEqual(body["snippet"]["title"], "Search | Rocky Linux Academy · Admin Guide")
        self.assertEqual(body["snippet"]["description"], TEXT)
        self.assertEqual(body["snippet"]["defaultAudioLanguage"], "en")
        self.assertEqual(body["status"], {"privacyStatus": "private", "selfDeclaredMadeForKids": False,
                                          "containsSyntheticMedia": False})
        self.assertIs(body["paidProductPlacementDetails"]["hasPaidProductPlacement"], False)

    def test_text_refused_by_youtube(self):
        for text in ("x" * 100 + "\nC\n", "T\nC\n" + "x" * 5000, "T\nC\na > b\n"):
            with self.subTest(text=text[:10]), self.assertRaises(up.UploadError):
                up.metadata(text, "private")

    def test_only_complete_videos_are_found(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(up, "BUILD", Path(folder).resolve()):
            for name in ("guide/b.mp4", "guide/b.txt", "guide/b.srt", "guide/a-scene4.mp4", "venv/requirements.txt", "cache/b.txt"):
                (up.BUILD / name).parent.mkdir(exist_ok=True)
                (up.BUILD / name).touch()
            self.assertEqual(up.find_videos([]), [up.BUILD / "guide" / "b.mp4"])

    def test_a_failure_of_the_subtitles_does_not_send_the_video_again(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(up, "UPLOADS", Path(folder) / "uploads.json"), \
                mock.patch.object(up, "send_video", return_value={"id": "abc", "status": {"privacyStatus": "private"}}) as video, \
                mock.patch.object(up, "send_subtitles", side_effect=[OSError, None]) as subtitles, mock.patch("builtins.print"):
            uploads = {}
            with self.assertRaises(OSError):
                up.upload(None, up.BUILD / "guide" / "a.mp4", {}, uploads)
            uploads = up.json.loads(up.UPLOADS.read_text())
            up.upload(None, up.BUILD / "guide" / "a.mp4", {}, uploads)
            self.assertEqual((video.call_count, subtitles.call_count), (1, 2))
            self.assertEqual(up.json.loads(up.UPLOADS.read_text()), {"guide/a": {"id": "abc", "subtitles": True}})

    def test_a_video_already_sent_is_only_added_to_the_playlist(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(up, "UPLOADS", Path(folder) / "uploads.json"), \
                mock.patch.object(up, "send_video") as video, mock.patch.object(up, "send_subtitles") as subtitles, \
                mock.patch.object(up, "add_to_playlist") as add, mock.patch("builtins.print"):
            uploads = {"guide/a": {"id": "abc", "subtitles": True}}
            for _ in range(2):
                up.upload(None, up.BUILD / "guide" / "a.mp4", {}, uploads, "Guide", "PL1")
            video.assert_not_called()
            subtitles.assert_not_called()
            add.assert_called_once_with(None, "PL1", "abc")
            self.assertTrue(up.complete(uploads["guide/a"], "Guide"))
            self.assertFalse(up.complete(uploads["guide/a"], "Other"))

    def test_the_upload_limit_is_explained(self):
        self.assertIn("24 hours", up.refusal("<HttpError 400 ... 'reason': 'uploadLimitExceeded'>"))
        self.assertIn("quota", up.refusal("quota"))


if __name__ == "__main__":
    unittest.main()
