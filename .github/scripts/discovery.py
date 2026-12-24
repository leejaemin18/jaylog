"""Check actual public discovery paths. No WordPress changes or indexing requests."""
import os
import time
from urllib.parse import unquote, urljoin
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree as ET

from index_health import INDEX, SITE, Page, fetch, inspect_page, load_sitemaps

# Published articles with a server-rendered Latest Posts block.
GUIDES = (284, 409)


def check(posts, log=print):
    """Full inventory for XML/robots/archive; sample recent releases for HTTP and feed."""
    if not posts:
        raise ValueError("공개 글 목록이 비었습니다.")
    by_id = {p["id"]: p["link"] for p in posts}
    order = sorted(posts, key=lambda p: (p["date_gmt"], p["id"]), reverse=True)
    recent = [p["id"] for p in order[:4]]
    problems = []
    log(f"발행 {len(posts)}편 · 최신 글 번호 {recent}")

    def covers(label, expected, found):
        found = set(found)
        missing = [pid for pid in expected if unquote(by_id[pid]) not in found]
        log(f"{label} 연결 {len(expected)-len(missing)}/{len(expected)}")
        if missing:
            problems.append(f"{label} 누락 글 번호 {missing}")

    robots = RobotFileParser()
    robots.parse(fetch(SITE + "robots.txt")[3].decode("utf-8-sig").splitlines())
    if INDEX not in (robots.site_maps() or []):
        problems.append("robots.txt에 사이트맵 색인 주소 누락")
    blocked = [i for i, u in by_id.items() if not robots.can_fetch("Googlebot", u)]
    if blocked:
        problems.append(f"robots.txt 차단 글 번호 {blocked}")
    maps, locs = load_sitemaps()
    log(f"robots.txt 확인 · 하위 사이트맵 {len(maps)}개")
    covers("글 XML", by_id, locs)
    feed = ET.fromstring(fetch(SITE + "feed/")[3])
    covers("RSS", recent, (unquote(e.text) for e in feed.findall("./channel/item/link") if e.text))

    for label, url, expected in [("홈", SITE, recent), ("전체 글", SITE + "sitemap/", by_id)]:
        issues, links = inspect_page(url)
        problems.extend(f"{label} {issue}" for issue in issues)
        covers(label, expected, links)

    for pid in GUIDES:
        if pid not in by_id:
            problems.append(f"최신 글 안내를 넣은 글 {pid} 비공개 또는 삭제됨")
            continue
        url = by_id[pid]
        page = Page()
        page.feed(fetch(url)[3].decode("utf-8", "replace"))
        covers(f"{pid}번 최신 글 영역", recent,
               (unquote(urljoin(url, u)) for u in page.recent_links))

    for pid in recent:
        issues, _ = inspect_page(by_id[pid])
        problems.extend(f"{pid}번 글 {issue}" for issue in issues)
    log(f"최신 {len(recent)}편 HTTP 응답·대표 주소·색인 지시·H1 검사 완료")
    return problems


def main():
    from site_structure import all_posts

    # Give the public page cache time to catch up after publishing.
    for attempt in range(2):
        lines = []
        try:
            issues = check(all_posts("id,link,date_gmt"), lines.append)
        except Exception as exc:
            issues = [f"공개 경로 확인 실패 · {type(exc).__name__} {exc}"]
        if not issues or attempt:
            break
        print("일시 오류 또는 반영 지연 가능성으로 60초 후 다시 확인합니다.")
        time.sleep(60)
    for line in lines:
        print(line)
    for issue in issues:
        print("::error::" + issue.replace("\n", " ").replace("\r", " "))
    if summary := os.getenv("GITHUB_STEP_SUMMARY"):
        with open(summary, "a", encoding="utf-8") as out:
            out.write("## 제이로그 새 글 발견 경로 점검\n\n")
            out.writelines(f"- {line}\n" for line in lines + issues)
            out.write("\n이 검사는 공개 링크와 수집 가능 여부를 확인합니다. 실제 색인 여부는 Search Console에서 확인하세요.\n")
    if issues:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
