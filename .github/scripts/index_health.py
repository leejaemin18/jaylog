"""Compare public HTML, discovery paths and the post sitemap with published WP posts."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from urllib.parse import unquote, urljoin
from urllib.request import Request, urlopen
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree
import re

SITE = "https://jaylog.co.kr/"
INDEX = SITE + "sitemap_index.xml"


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.recent_links = []
        self.in_recent = False
        self.canonical = []
        self.robots = []
        self.h1 = 0

    def handle_endtag(self, tag):
        if tag == "aside":
            self.in_recent = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "aside":
            self.in_recent = "jl-recent" in (a.get("class") or "").split()
        if tag == "a" and a.get("href"):
            if self.in_recent:
                self.recent_links.append(a["href"])
            self.links.append(a["href"])
        if tag == "link" and "canonical" in (a.get("rel") or "").lower().split():
            self.canonical.append(unquote(a.get("href") or ""))
        if tag == "meta" and (a.get("name") or "").lower() in ("robots", "googlebot"):
            self.robots.append(a.get("content") or "")
        if tag == "h1":
            self.h1 += 1


def fetch(url):
    if not url.startswith(SITE):
        raise ValueError("외부 URL")
    req = Request(url, headers={"User-Agent": "Jaylog-Site-Check/1.0"})
    with urlopen(req, timeout=20) as r:
        return r.getcode(), unquote(r.geturl()), r.headers.get_all("X-Robots-Tag", []), r.read()


def inspect_page(url):
    try:
        code, final, headers, data = fetch(url)
        page = Page()
        page.feed(data.decode("utf-8", "replace"))
        problems = []
        if code != 200 or final != unquote(url):
            problems.append(f"{code} → {final[:160]}")
        if page.canonical != [unquote(url)]:
            problems.append(f"canonical={str(page.canonical)[:160]}")
        if re.search(r"\b(noindex|none)\b", " ".join(headers + page.robots), re.I):
            problems.append("noindex")
        if page.h1 != 1:
            problems.append(f"h1={page.h1}")
        return problems, [unquote(urljoin(final, link)) for link in page.links]
    except Exception as exc:
        return [f"조회 오류 {getattr(exc, 'code', type(exc).__name__)}"], []


def load_sitemaps():
    index = ElementTree.fromstring(fetch(INDEX)[3])
    maps = [e.text for e in index.findall("{*}sitemap/{*}loc")]
    # Rank Math can split post-sitemap.xml into post-sitemap1.xml, etc.
    parts = [u for u in maps if re.fullmatch(re.escape(SITE) + r"post-sitemap\d*\.xml", u)]
    if not parts:
        raise ValueError("사이트맵 색인에서 글 사이트맵을 찾지 못했습니다.")
    urls = []
    for part in parts:
        root = ElementTree.fromstring(fetch(part)[3])
        urls.extend(unquote(e.text) for e in root.findall("{*}url/{*}loc"))
    return maps, urls


def audit(posts, log):
    by_url = {unquote(p["link"]): p["id"] for p in posts}
    ids = set(by_url.values())
    if len(ids) != len(posts):
        raise ValueError("발행 글 주소 중복")
    maps, locs = load_sitemaps()
    log(f"사이트맵 색인 · 하위 {len(maps)}개 · 글 사이트맵 연결 확인")
    log(f"발행 {len(ids)}편 · 글 XML {len(locs)}개 · 중복 {len(locs)-len(set(locs))} · "
        f"누락 {sorted(ids - {by_url[u] for u in locs if u in by_url})} · 기타 {sorted(set(locs)-by_url.keys())}")
    _, _, _, raw = fetch(SITE + "robots.txt")
    robots = RobotFileParser()
    robots.parse(raw.decode("utf-8", "replace").splitlines())
    log(f"robots.txt Googlebot 차단 글 {sorted(p['id'] for p in posts if not robots.can_fetch('Googlebot',p['link']))}")
    paths = {"home": SITE, "sitemap": SITE + "sitemap/", "blog": SITE + "blog/"}
    paths.update({slug: SITE + slug + "/" for slug in ("customs-wizard", "gwanbuga-calculator")})
    paths.update({p["id"]: p["link"] for p in posts})
    short = Counter()
    inbound = Counter()
    body_inbound = Counter()
    for post in posts:
        content = Page()
        content.feed(post["content"]["rendered"])
        linked = {unquote(urljoin(post["link"], u)) for u in content.links if not u.startswith("#")}
        body_inbound.update({by_url[u] for u in linked if u in by_url} - {post["id"]})
    log(f"다른 글 본문에서 직접 연결되지 않은 글 번호 {sorted(ids - body_inbound.keys())}")
    errors = 0
    with ThreadPoolExecutor(max_workers=3) as pool:
        for key, (issues, links) in zip(paths, pool.map(inspect_page, paths.values())):
            if issues:
                log(f"{key} 점검 필요 · {' / '.join(issues)}")
                errors += isinstance(key, int)
            direct = {by_url[u] for u in links if u in by_url} - {key}
            nums = [int(m[1]) for u in links if (m := re.fullmatch(re.escape(SITE) + r"\?p=(\d+)", u))]
            short.update(nums)
            if key in ids:
                inbound.update(direct)
            else:
                log(f"{key} 글 직접 연결 {len(direct)}편 · 숫자 링크 {len(nums)}개")
    log(f"공개 글 HTTP·대표 주소·noindex·제목 점검 이상 {errors}/{len(posts)} · "
        f"다른 글 공개 HTML에서 직접 연결되지 않은 글 {sorted(ids-inbound.keys())}")
    log(f"공개 HTML 숫자 링크 {sum(short.values())}개")
    for pid in sorted(short.keys() - ids):
        issues, _ = inspect_page(SITE + f"?p={pid}")
        log(f"발행 목록 밖 ?p={pid} ({short[pid]}회) {issues}")
