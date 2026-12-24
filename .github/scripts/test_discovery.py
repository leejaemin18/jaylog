import unittest
from unittest.mock import patch

import discovery
from index_health import INDEX, SITE


def response(data):
    return (200, "", [], data.encode())


class DiscoveryTest(unittest.TestCase):
    def test_split_sitemap(self):
        parts = ["post-sitemap1.xml", "post-sitemap2.xml", "page-sitemap.xml"]
        index = "<sitemapindex>" + "".join(
            f"<sitemap><loc>{SITE}{key}</loc></sitemap>" for key in parts) + "</sitemapindex>"
        part = '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{}</loc></url></urlset>'
        with patch("index_health.fetch", side_effect=[response(index), response(part.format(SITE + "1/")),
                                                       response(part.format(SITE + "%EA%B8%80/"))]):
            maps, urls = discovery.load_sitemaps()
        self.assertEqual(len(maps), 3)
        self.assertEqual(urls, [SITE + "1/", SITE + "글/"])

    def check(self, broken=False):
        posts = [dict(id=i, link=f"{SITE}{i}/", date_gmt=f"2026-11-0{n}") for n, i in
                 enumerate([284, 409, 111, 112, 113, 114], 1)]
        urls = [post["link"] for post in posts]
        recent = urls[-4:]
        anchors = "".join(f'<a href="{u}">글</a>' for u in recent)
        rss = "<rss><channel>" + "".join(f'<item><link>{u}</link></item>' for u in recent) + "</channel></rss>"

        def get(url):
            if url == SITE + "robots.txt":
                return response(f"User-agent: *\nDisallow: /wp-admin/\nSitemap: {INDEX}")
            if url == SITE + "feed/":
                return response(rss)
            if broken and url == urls[0]:
                return response(anchors)  # Outside the block, e.g. previous/next links
            return response(f'<aside class="jl-recent">{anchors}</aside>')

        with patch("discovery.load_sitemaps", return_value=([INDEX], urls[:-1] if broken else urls)), \
             patch("discovery.fetch", side_effect=get), \
             patch("discovery.inspect_page", return_value=([], urls)):
            return discovery.check(posts, lambda line: None)

    def test_all_public_paths(self):
        self.assertEqual(self.check(), [])

    def test_missing_newest_and_stale_block(self):
        issues = self.check(True)
        self.assertEqual(len(issues), 2)
        self.assertIn("114", issues[0])
        self.assertIn("284", issues[1])
