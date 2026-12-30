import unittest
from datetime import datetime, timezone

import hbmx_news_brief as b

NOW = datetime(2026, 12, 30, 12, tzinfo=timezone.utc)
RSS = b"""<rss><channel>
<item><title>Star A joins new K-drama</title><link>https://a.test/1</link><pubDate>Wed, 30 Dec 2026 08:00:00 +0000</pubDate></item>
<item><title>Old K-drama story</title><link>https://a.test/2</link><pubDate>Tue, 01 Dec 2026 08:00:00 +0000</pubDate></item>
<item><title>Weather today</title><link>https://a.test/3</link></item>
</channel></rss>"""
ATOM = b"""<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>Star A joins K-drama</title>
<link href="https://b.test/1"/><updated>2026-12-30T09:00:00Z</updated></entry></feed>"""


class BriefTest(unittest.TestCase):
    def test_filter_group_and_render(self):
        stories = b.parse_feed(RSS, "A") + b.parse_feed(ATOM, "B")
        groups = b.group(b.select(stories, ["K-drama"], 24, NOW))
        self.assertEqual(len(groups), 1)
        self.assertEqual({s["source"] for s in groups[0]}, {"A", "B"})
        self.assertIn("Status: 2 sumber", b.render(groups, NOW))

    def test_single_source_is_flagged(self):
        self.assertIn("perlu dicek lagi", b.render([b.parse_feed(ATOM, "B")], NOW))

    def test_keyword_matches_whole_words(self):
        story = dict(title="Treasured memories", text="", date=NOW, link="https://x.test", source="A")
        self.assertEqual(b.select([story], ["TREASURE"], 24, NOW), [])

    def test_entities_rejected(self):
        with self.assertRaises(ValueError):
            b.parse_feed(b'<!DOCTYPE x [<!ENTITY a "b">]><rss/>', "A")

    def test_empty(self):
        self.assertIn("Tidak ada berita", b.render([], NOW))


if __name__ == "__main__":
    unittest.main()
