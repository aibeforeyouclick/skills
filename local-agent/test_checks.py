import json, unittest
from pathlib import Path
import sys; sys.path.insert(0, str(Path(__file__).resolve().parent))
import checks as C

def story(**kw):
    s = {"slug": "lost-and-found", "scenes": [{"id": i, "vo": "The last train leaves at nine every single day.", "still": "a wide empty railway platform at night with warm yellow lamps and thin fog over the wet rails",
         "motion": "fog drifts slowly over the rails while the lamps glow"} for i in ("one", "two", "three", "four", "five", "six", "seven")]}
    s.update(kw); return s

class T(unittest.TestCase):
    def test_numbers(self):
        self.assertEqual(C.numbers("$29 a month, 600 credits, thirty-one a minute, eighty two million, one hundred and sixty."), {29, 600, 31, 82, 160})
    def test_story_ok(self): self.assertEqual(C.check_film_story(story(), {"shots": 7}), [])
    def test_story_bad(self):
        s = story(); s["scenes"][0]["still"] += " and a sign"; s["scenes"].pop()
        self.assertEqual(len(C.check_film_story(s, {"shots": 7})), 2 )
    def test_pack(self):
        inp = {"script": ["The plan gives six hundred credits for twenty-nine dollars."], "ai_line": "AI-generated voice and visuals.", "privacy": ""}
        o = {"youtube_title": "The $29 plan is not unlimited", "youtube_description": "word " * 30 + inp["ai_line"], "instagram_caption": "word " * 10 + inp["ai_line"],
             "facebook_caption": inp["ai_line"], "hashtags": ["#A1", "#B", "#C"], "pinned_question": "Do you count?"}
        self.assertEqual(C.check_publish_pack(o, inp), [])
        o["youtube_title"] = "The $49 plan is not unlimited"
        self.assertTrue(any("49" in x for x in C.check_publish_pack(o, inp)))

if __name__ == "__main__": unittest.main()
