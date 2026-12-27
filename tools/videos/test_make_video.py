"""Checks that need neither the voice model nor a browser: python3 -m unittest discover tools/videos"""
import tempfile
import unittest
from pathlib import Path

import make_video as mv

HEADER = "---\ntitle: T\ncourse: C\n---\n\n# T\n\n"


def read(body):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "s.md"
        path.write_text(HEADER + body, encoding="utf-8")
        return mv.read_scenario(path)


class ScenarioTest(unittest.TestCase):
    def test_every_scenario_is_valid(self):
        paths = [path for path in mv.SCENARIOS.rglob("*.md") if path.name != "README.md"]
        self.assertTrue(paths)
        for path in paths:
            with self.subTest(path=path.name):
                mv.read_scenario(path)

    def test_items_follow_the_paragraph_above(self):
        _, [scene] = read("## A\n\nlayout: cards\n\n- fa-x | Zero\n\n> One\n> more.\n\n- 1969 | First\n\n> Two.\n\n- | Second | t\n")
        self.assertEqual(scene["narration"], ["One more.", "Two."])
        self.assertEqual([item["beat"] for item in scene["items"]], [-1, 0, 1])
        self.assertEqual(scene["items"][2]["tag"], "")

    def test_errors_give_the_line(self):
        for body, message in (("## A\nlayout: cards\nwhat\n", ":10: line not understood"),
                              ("## A\nlayout: nope\n> Hi.\n", "'layout:' must be"),
                              ("## A\nlayout: cards\n", "no narration"),
                              ("## A\n![x](missing.png)\n", "image not found")):
            with self.subTest(message=message), self.assertRaisesRegex(mv.ScenarioError, message):
                read(body)

    def test_page_escapes_and_times_items(self):
        header, [scene] = read("## A & B\n\nlayout: list\n\n> One.\n\n- x | a < **b**\n\n> Two.\n\n- fa-x | c\n")
        scene.update(beats=[0.7, 3.0], duration=5.0)
        page = mv.page(scene, header, 1, 1)
        self.assertIn("A &amp; B", page)
        self.assertIn("--at:0.700s;--until:3.000s", page)
        self.assertIn("--at:3.000s;--until:5.000s", page)
        self.assertIn("a &lt; <strong>b</strong>", page)


    def test_terminal_types_commands_then_shows_the_output(self):
        header, [scene] = read("## A\n\nlayout: terminal\n\n> One.\n\n```bash\n$ ls \\| wc\n  <3>\n```\n")
        scene.update(beats=[1.0], duration=5.0)
        (prompt, text, start, typing), (no_prompt, output, shown, _) = mv.terminal_lines(scene)
        self.assertEqual((prompt, start, no_prompt, output), ("$ ", 1.0, "", "  <3>"))
        self.assertGreater(shown, start + typing)
        self.assertIn("  &lt;3&gt;", mv.page(scene, header, 1, 1))

    def test_terminal_and_quiz_errors(self):
        for body, message in (("## A\nlayout: list\n> Hi.\n```\n$ ls\n```\n", "go together"),
                              ("## A\nlayout: terminal\n> Hi.\n```\n" + "x\n" * 15 + "```\n", "at most 14 lines"),
                              ("## A\nlayout: terminal\n> Hi.\n```\n$ ls\n", "not closed"),
                              ("## A\nlayout: quiz\n> Q?\n- [x] | True\n", "a quiz needs")):
            with self.subTest(message=message), self.assertRaisesRegex(mv.ScenarioError, message):
                read(body)

    def test_escaped_pipe_stays_in_an_item(self):
        _, [scene] = read("## A\n\nlayout: options\n\n> One.\n\n- a \\| b | Both\n")
        self.assertEqual((scene["items"][0]["tag"], scene["items"][0]["title"]), ("a | b", "Both"))


class TextTest(unittest.TestCase):
    def test_pronounce_replaces_whole_words(self):
        self.assertEqual(mv.pronounce("GNU GNUs", {"pronounce": "GNU = guh-noo"}), "guh-noo GNUs")

    def test_years_are_said_in_two_parts(self):
        self.assertEqual(mv.pronounce("In 1969, 2004 and 1900", {}), "In 19 69, 2004 and 1900")

    def test_sentences(self):
        self.assertEqual(mv.sentences("In 1.0 days. Then! 1969 came."), ["In 1.0 days.", "Then!", "1969 came."])

    def test_subtitles_cut_long_sentences_and_stay_in_order(self):
        scene = {"cues": [(0.5, 10.5, "word " * 40)], "duration": 11.0}
        blocks = mv.subtitles([scene, scene]).split("\n\n")
        self.assertEqual(len(blocks), 6)
        self.assertIn("00:00:00,500 -->", blocks[0])
        self.assertIn("--> 00:00:10,500", blocks[2])
        self.assertIn("00:00:11,500 -->", blocks[3])
        self.assertTrue(all(len(line) <= 60 for block in blocks for line in block.splitlines()))


if __name__ == "__main__":
    unittest.main()
