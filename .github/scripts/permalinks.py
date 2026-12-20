"""Resolve WP shortlinks in anchors (including «a ...» templates in the customs wizard)."""
import html
import re
from urllib.parse import urlsplit

SITE = "https://jaylog.co.kr/"
SHORT = re.compile(
    r"""([<«]a\b[^>»]*?\shref\s*=\s*)(["'])(?:https://jaylog\.co\.kr)?/\?(p|page_id)=(\d+)(#[^"'<>]*)?\2""",
    re.I,
)


def resolve_links(body, wp):
    links = {}
    for kind, route in (("p", "posts"), ("page_id", "pages")):
        ids = sorted({int(m[4]) for m in SHORT.finditer(body) if m[3] == kind})
        for start in range(0, len(ids), 100):
            include = ",".join(map(str, ids[start:start + 100]))
            rows = wp(f"/{route}?status=publish&per_page=100&include={include}&_fields=id,link")
            for row in rows:
                url = row["link"]
                parts = urlsplit(url)
                if url.startswith(SITE) and not parts.query and not parts.fragment:
                    links[kind, row["id"]] = url
        missing = [pid for pid in ids if (kind, pid) not in links]
        if missing:
            raise ValueError(f"공개 고유주소 없음: {kind}={missing}")

    def replace(m):
        url = html.escape(links[m[3], int(m[4])], quote=True)
        return m[1] + m[2] + url + (m[5] or "") + m[2]

    return SHORT.sub(replace, body)


def internal_count(body):
    return len(re.findall(r"""<a\b[^>]*?\shref\s*=\s*["'](?:https://jaylog\.co\.kr)?/(?!/)""", body, re.I))
