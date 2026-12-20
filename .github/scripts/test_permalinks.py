import unittest
from permalinks import SITE, internal_count, resolve_links
from index_health import Page


class LinksTest(unittest.TestCase):
    def test_resolve(self):
        def wp(path):
            if path.startswith("/pages?"):
                return [{"id": 7, "link": SITE + "info/"}]
            return [{"id": 23, "link": SITE + "list/"}]

        raw = ('<a href="https://jaylog.co.kr/?p=23#part">글</a>'
               "<a href='/?page_id=7'>안내</a>"
               '<a href="https://other.org/?p=23">바깥</a>'
               '<img src="/?p=23"><a href="#part">항목</a>')
        expected = raw.replace("?p=23#", "list/#").replace("/?page_id=7", SITE + "info/")
        self.assertEqual(resolve_links(raw, wp), expected)
        self.assertEqual(internal_count(expected), 2)
        self.assertEqual(resolve_links('«a href="/?p=23"»', wp), f'«a href="{SITE}list/"»')
        self.assertEqual(resolve_links(expected, self.fail), expected)

    def test_unpublished_or_wrong_host(self):
        for rows in ([], [{"id": 10, "link": "https://other.org/"}]):
            with self.assertRaises(ValueError):
                resolve_links('<a href="/?p=10">글</a>', lambda path: rows)

    def test_public_tags(self):
        page = Page()
        page.feed('<meta content="noindex" name="googlebot"><h1>글</h1>'
                  '<link href="https://jaylog.co.kr/%EA%B8%80/" rel="canonical">')
        self.assertEqual(page.canonical, [SITE + "글/"])
        self.assertEqual(page.robots, ["noindex"])
        self.assertEqual(page.h1, 1)
