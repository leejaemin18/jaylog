# drafts/ 폴더의 초안을 워드프레스에 등록하는 클라우드 스크립트.
# 초안 형식은 CLAUDE.md의 "drafts/ 초안 형식" 참고.
from permalinks import resolve_links
import os, re, json, base64, glob, shutil, datetime, urllib.request, io

import yaml
from PIL import Image

from geo_render import render_geo
from jl_furniture import add_furniture

WP_USER = "claude"
WP_PW = os.environ["WP_APP_PASSWORD"]
API = "https://jaylog.co.kr/wp-json/wp/v2"
AUTH = base64.b64encode(f"{WP_USER}:{WP_PW}".encode()).decode()
KST = datetime.timezone(datetime.timedelta(hours=9))
PUBLISH_TIMES = ["08:40", "12:25", "20:35", "17:10", "09:55", "21:20", "14:05"]


def wp(path, method="GET", data=None, raw=None, ctype="application/json", extra=None):
    headers = {"Authorization": "Basic " + AUTH, "Content-Type": ctype}
    if extra:
        headers.update(extra)
    body = raw if raw is not None else (json.dumps(data).encode() if data else None)
    req = urllib.request.Request(API + path, method=method, headers=headers, data=body)
    with urllib.request.urlopen(req, timeout=120) as res:
        return json.load(res)



def resolve_category(cat):
    """category: 숫자 id 또는 slug(customs-basics/duty-and-tax/country-and-shop/by-item/trouble-shooting).
    slug를 못 찾으면 기본 6(통관 기초·조회)."""
    c = str(cat).strip()
    if c.isdigit():
        return int(c)
    try:
        found = wp(f"/categories?slug={c}&_fields=id")
        if found:
            return found[0]["id"]
    except Exception as e:
        print(f"::warning::카테고리 조회 실패({c}) — {e}")
    print(f"::warning::카테고리 '{c}' 없음 → 6으로 등록")
    return 6

def make_tag_ids(names):
    ids = []
    for name in names:
        try:
            ids.append(wp("/tags", "POST", {"name": name})["id"])
        except urllib.error.HTTPError as e:
            info = json.load(e)
            if info.get("code") == "term_exists":
                ids.append(info["data"]["term_id"])
            else:
                raise
    return ids


def next_slot():
    """내일부터 예약이 없는 첫 날을 찾아 배정 (하루 1개, 빈 날짜 우선 채움)."""
    future = wp("/posts?status=future&per_page=100&_fields=date")
    taken = {datetime.datetime.fromisoformat(p["date"]).date() for p in future}
    d = datetime.datetime.now(KST).date() + datetime.timedelta(days=1)
    while d in taken:
        d += datetime.timedelta(days=1)
    hh, mm = PUBLISH_TIMES[d.toordinal() % len(PUBLISH_TIMES)].split(":")
    return f"{d.isoformat()}T{hh}:{mm}:00"


def process(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        print(f"::warning::{path}: frontmatter(---) 형식이 아님 — 건너뜀")
        return False
    meta, body = yaml.safe_load(m.group(1)), m.group(2).strip()
    title = meta["title"]
    print(f"처리 중: {title}")
    slug = re.sub(r"[^a-z0-9]+", "-", meta.get("slug", os.path.basename(path)[:-3]).lower()).strip("-") or "post"
    if not meta.get("answer_summary") or not meta.get("faq"):
        print(f"::warning::{title}: answer_summary/faq 누락 — GEO(요약·FAQ) 미적용. 규칙상 글마다 채워야 함")

    # ⛔ 중복 등록 방지 (2026-09-19): 초안을 여러 번 푸시하면 publish-draft 실행이 겹쳐
    #   같은 글이 두 번 등록될 수 있다. 등록 전에 같은 슬러그 글이 이미 있으면 재등록하지 않고
    #   초안만 published/로 옮겨 파이프라인이 두 번 돌아도 중복이 생기지 않게 한다.
    try:
        existing = wp(f"/posts?slug={slug}&status=publish,future,draft,private&_fields=id")
    except Exception as e:
        print(f"::warning::슬러그 중복 확인 실패(계속 진행) — {e}")
        existing = []
    if existing:
        eid = existing[0]["id"]
        print(f"::warning::이미 등록된 글 발견(slug={slug} → post {eid}) — 중복 등록 건너뜀, 초안만 published/로 이동")
        os.makedirs("published", exist_ok=True)
        dest = os.path.join("published", os.path.basename(path))
        shutil.move(path, dest)
        with open(dest, "a", encoding="utf-8") as f:
            f.write(f"\n\n<!-- 중복감지: 기존 post {eid}(slug {slug}) 있어 재등록 안 함 / "
                    f"{datetime.datetime.now(KST).isoformat()} -->\n")
        return True

    body = resolve_links(body, wp)

    def upload_image(brief, suffix):
        """이미지 업로드. 우선순위: drafts/img/<슬러그>-<suffix>.(png|jpg…) 로컬 파일이 있으면
        그걸 쓰고(OpenAI Plus→드라이브→저장소 경유, API 비용 0), 없으면 OpenAI API로 생성.
        실패하면 None을 돌려주고 글은 텍스트로 계속 진행. 사용한 로컬 파일은 처리 후 삭제."""
        local = None
        for ext in ("png", "jpg", "jpeg", "webp"):
            p = f"drafts/img/{slug}-{suffix}.{ext}"
            if os.path.exists(p):
                local = p
                break
        if not local:
            # 사용자 지시(2026-08-20): 허락 없이 OpenAI 이미지 API를 호출하지 않는다.
            # 로컬 드라이브 이미지가 없으면 이미지 없이 텍스트로 등록하고 '필요' 표시만 남긴다.
            print(f"::warning::{suffix} 로컬 이미지 없음 → API 미호출(정책). 텍스트로 등록, '{suffix} 필요' 표시")
            return None
        try:
            im = Image.open(local).convert("RGB")
            print(f"  로컬 이미지 사용(API 미호출): {local}")
            b = io.BytesIO()
            im.save(b, "JPEG", quality=88, optimize=True)
            media = wp("/media", "POST", raw=b.getvalue(), ctype="image/jpeg",
                       extra={"Content-Disposition": f'attachment; filename="{slug}-{suffix}.jpg"'})
            if local:
                try:
                    os.remove(local)
                except OSError:
                    pass
            return media
        except Exception as e:
            print(f"::warning::{suffix} 이미지 처리 실패(글은 텍스트로 등록) — {e}")
            return None

    # 1) 썸네일 (실패해도 텍스트로 등록, '썸네일 필요' 표시)
    media = upload_image(meta["thumbnail_brief"], "thumb")
    need_thumb = media is None
    need_body = False
    if media:
        print(f"  썸네일 업로드: media {media['id']}")

    # 1-b) 본문 이미지 — 여러 장 지원(2026-08-23 승인 스타일: 썸네일1+본문 최대 3장).
    #   drafts/img/<슬러그>-body(.2/.3) 로컬 파일이 있으면 각각 올려 마커 위치에 삽입.
    #   마커: 첫 장 <!--본문이미지-->, 둘째 <!--본문이미지2-->, 셋째 <!--본문이미지3-->.
    #   승인 스타일대로 둥근 모서리+옅은 그림자 적용.
    IMG_STYLE = "border-radius:16px;box-shadow:0 4px 16px rgba(0,0,0,.08);"
    alt = meta.get("body_image_alt", title)
    # 2026-09-12 지시: 본문 이미지 최소 4장 → body4 슬롯까지 지원.
    body_slots = [("body", "<!--본문이미지-->"), ("body2", "<!--본문이미지2-->"),
                  ("body3", "<!--본문이미지3-->"), ("body4", "<!--본문이미지4-->")]
    first_ok = None
    for i, (suffix, marker) in enumerate(body_slots):
        # 첫 장은 body_image_brief가 있을 때만(하위호환), 2·3장은 로컬 파일 있으면
        if suffix == "body" and not meta.get("body_image_brief"):
            continue
        media_b = upload_image(meta.get(f"{suffix}_image_brief", meta.get("body_image_brief", "")), suffix)
        if media_b:
            print(f"  본문 이미지({suffix}) 업로드: media {media_b['id']}")
            fig = (f'<figure class="wp-block-image size-large">'
                   f'<img src="{media_b["source_url"]}" alt="{alt}" style="{IMG_STYLE}"/></figure>')
            if marker in body:
                body = body.replace(marker, fig, 1)
            elif i == 0:  # 첫 장 마커 없으면 두 번째 h2 앞에 삽입
                parts = re.split(r"(?=<h2)", body)
                body = (parts[0] + parts[1] + fig + "".join(parts[2:])) if len(parts) >= 3 else body + fig
            else:
                body += fig
            first_ok = first_ok or True
        elif suffix == "body":
            need_body = True
    # 남은 빈 마커 제거
    for _, marker in body_slots:
        body = body.replace(marker, "")

    # 1-c) 관부가세 계산기 — 세금 계산과 관련된 글이면 계산기 전용 페이지로 가는 버튼 링크를 넣는다.
    # (예전엔 계산기 위젯 HTML을 글마다 인라인 복붙했으나, 애드센스가 '복붙 중복'으로 감점 →
    #  독립 페이지 1개로 분리하고 링크만 넣는 방식으로 변경. calculator 필드는 '세금 관련 글인가' 표시로만 사용.)
    CALC_KEYS = {"일반", "의류", "가방", "건기식", "화장품", "전자0", "전자8"}
    calc_key = str(meta.get("calculator", "none")).strip()
    CALC_URL = "https://jaylog.co.kr/gwanbuga-calculator/"
    if calc_key in CALC_KEYS and CALC_URL not in body:
        btn = ('<p style="text-align:center;margin:1.6em 0;">'
               f'<a href="{CALC_URL}" style="display:inline-block;padding:12px 26px;'
               'background:#16233f;color:#e8c56f;border:1px solid #c9a44a;border-radius:8px;'
               'font-weight:700;text-decoration:none;">💰 관부가세 계산기로 내 예상 세금 계산하기 →</a></p>')
        notice = "<p><em>본 글은 일반 정보"
        if notice in body:
            body = body.replace(notice, btn + "\n" + notice, 1)
        else:
            body += "\n" + btn

    # 1-d) GEO(답변엔진 인용 대응): 상단 '한눈 요약' + 하단 'FAQ' + FAQPage JSON-LD
    body = render_geo(body, meta)
    body = add_furniture(body)  # 목차 + 하단 편집자 박스 (2026-10-05 사이트 구조 개편)

    # 2) 글 등록 (예약 큐 맨 뒤)
    mode = meta.get("schedule", "now")  # 사용자 지시(2026-08-22): 예약 금지, 기본 즉시 발행
    post = {
        "title": title, "content": body, "categories": [resolve_category(meta.get("category", 6))],
        "tags": make_tag_ids(meta.get("tags", [])),
        "excerpt": meta.get("excerpt", ""),
    }
    if media:
        post["featured_media"] = media["id"]
    if mode == "now":
        post["status"] = "publish"
    elif mode == "draft":
        post["status"] = "draft"
    else:  # auto → 하루 1개 예약 큐 / 'YYYY-MM-DDTHH:MM(:SS)' 명시 시 그 시각(KST)으로 예약
        post["status"] = "future"
        if re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}", str(mode)):
            post["date"] = mode
        else:
            post["date"] = next_slot()
    created = wp("/posts", "POST", post)
    when = created.get("date", "")
    flags = []
    if need_thumb:
        flags.append("썸네일필요")
    if need_body:
        flags.append("본문이미지필요")
    tag = (" ⚠️" + "·".join(flags)) if flags else ""
    mid = media["id"] if media else "없음(썸네일필요)"
    print(f"  등록 완료: post {created['id']} | {created['status']} | {when}{tag}")

    # 3) 초안 파일을 published/로 이동 + 기록
    os.makedirs("published", exist_ok=True)
    dest = os.path.join("published", os.path.basename(path))
    shutil.move(path, dest)
    with open(dest, "a", encoding="utf-8") as f:
        f.write(f"\n\n<!-- 등록됨: post {created['id']} / {created['status']} / {when} / media {mid} -->\n")
    with open("작성현황.md", "a", encoding="utf-8") as f:
        f.write(f"\n- [클라우드 자동] {title} → post {created['id']} ({created['status']} {when}){tag}")
    return True


def main():
    drafts = sorted(glob.glob("drafts/*.md"))
    drafts = [d for d in drafts if not d.endswith(".gitkeep")]
    if not drafts:
        print("처리할 초안 없음")
        return
    done, failed = 0, []
    for d in drafts:
        try:
            if process(d):
                done += 1
        except Exception as e:  # 한 글이 실패해도 나머지는 계속 처리
            failed.append(d)
            print(f"::error::{d} 처리 실패 — {e}")
    print(f"완료: {done}/{len(drafts)}개 등록" + (f", 실패 {len(failed)}건: {failed}" if failed else ""))
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
