# -*- coding: utf-8 -*-
import os
import tempfile
import unittest
import subtitle_converter as sc


class TestSubtitleConverter(unittest.TestCase):
    def test_srt_vtt_ass_roundtrip_and_shift(self):
        here = os.path.dirname(os.path.abspath(__file__))
        srt_path = os.path.join(here, "test_srt.srt")
        entries, fmt, _ = sc.parse_subtitle(srt_path)
        self.assertEqual(fmt, "srt")
        self.assertGreater(len(entries), 0)

        with tempfile.TemporaryDirectory() as td:
            vtt_out = os.path.join(td, "out.vtt")
            rc = sc.run_cli(["-i", srt_path, "-o", vtt_out, "--to", "vtt", "--offset", "1.5", "--overwrite"])
            self.assertEqual(rc, 0)
            vtt_entries, vtt_fmt, _ = sc.parse_subtitle(vtt_out)
            self.assertEqual(vtt_fmt, "vtt")
            self.assertEqual(len(vtt_entries), len(entries))

            ass_out = os.path.join(td, "out.ass")
            rc2 = sc.run_cli(["-i", vtt_out, "-o", ass_out, "--to", "ass", "--overwrite"])
            self.assertEqual(rc2, 0)
            ass_entries, ass_fmt, _ = sc.parse_subtitle(ass_out)
            self.assertEqual(ass_fmt, "ass")
            self.assertEqual(len(ass_entries), len(entries))

    def test_cli_info_and_easter(self):
        here = os.path.dirname(os.path.abspath(__file__))
        self.assertEqual(sc.run_cli(["--easter"]), 0)
        self.assertEqual(sc.run_cli(["-i", os.path.join(here, "test_vtt.vtt"), "--info"]), 0)
        self.assertEqual(sc.run_cli(["-i", os.path.join(here, "test_ass.ass"), "--info"]), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
