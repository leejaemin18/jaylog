# [27] 관부가세 계산법 완벽 정리 (실제 예시 3가지)

- status: publish / date: 2026-07-30T20:08:16 / link: https://jaylog.co.kr/%ea%b4%80%eb%b6%80%ea%b0%80%ec%84%b8-%ea%b3%84%ec%82%b0%eb%b2%95-%ec%99%84%eb%b2%bd-%ec%a0%95%eb%a6%ac-%ec%8b%a4%ec%a0%9c-%ec%98%88%ec%8b%9c-3%ea%b0%80%ec%a7%80/
- 글자수(공백제외): 3731 / h2: 5 / 표: 1 / 리스트: 4
- 내부링크: 11 / 외부링크: 1 / 이미지: 1(alt 1)
- excerpt: 관세 = 과세가격 × 관세율, 부가세 = (과세가격 + 관세) × 10%. 의류·전자제품·가방 실제 계산 예시 3가지로 관부가세 계산법을 한 번에 정리했습니다.

---

<div class="geo-summary" style="margin:0 0 1.4em;padding:14px 18px;border-left:4px solid #c9a44a;background:#f7f4ec;border-radius:6px;font-size:15.5px;line-height:1.7;"><strong>한눈 요약</strong><br>관부가세는 두 줄 공식으로 계산합니다. 관세는 과세가격(CIF, 물품가격+국제운임+보험료) 곱하기 관세율, 부가세는 과세가격에 관세를 더한 금액의 10%입니다. 관세율이 0%여도 부가세 10%는 그대로 붙고, 세금 규모를 좌우하는 것은 물건값보다 품목별 관세율입니다. 환율은 결제 환율이 아니라 관세청이 주간 단위로 고시하는 과세환율을 적용합니다.</div>
<!--jl-toc--><nav class="jl-toc" aria-label="목차" style="margin:0 0 1.8em;padding:16px 20px;border:1px solid #e3e6ec;border-radius:12px;background:#fff;"><p style="margin:0 0 6px;font-size:15px;font-weight:800;color:#1f2a44;">이 글의 목차</p><ol style="margin:0;padding-left:20px;font-size:15px;line-height:1.8;"><li style="margin:2px 0;"><a href="#sec-1" style="color:#2c4a8a;text-decoration:none;">계산이 어긋나는 건 대부분 과세가격 때문입니다</a></li><li style="margin:2px 0;"><a href="#sec-2" style="color:#2c4a8a;text-decoration:none;">공식은 딱 두 줄, 관세 위에 부가세가 또 붙는다</a></li><li style="margin:2px 0;"><a href="#sec-3" style="color:#2c4a8a;text-decoration:none;">관세율이 다른 세 품목으로 직접 계산해 봅니다</a></li><li style="margin:2px 0;"><a href="#sec-4" style="color:#2c4a8a;text-decoration:none;">많이들 착각하는 3가지</a></li><li style="margin:2px 0;"><a href="#sec-5" style="color:#2c4a8a;text-decoration:none;">자주 묻는 질문</a></li></ol></nav><!--/jl-toc-->
<p>유럽 쇼핑몰에서 200달러짜리 재킷을 배송비 20달러에 주문했다고 해봅시다. 세금이 얼마 나올지 지금 손으로 끝까지 계산해 보겠습니다. 먼저 물품값 200달러에 배송비 20달러를 더한 220달러가 과세가격의 바탕이 됩니다. 여기에 환율 1,350원을 곱하면 297,000원. 의류 관세율 13%를 매기면 관세는 38,610원, 여기에 관세를 더한 335,610원의 10%인 33,560원이 부가세입니다. 합쳐서 약 <strong>72,000원</strong>. 물건값의 3분의 1이 넘는 세금이 붙은 셈이죠. 이 계산이 어디서 나온 숫자인지, 공식부터 품목별 차이까지 한 번에 풀어 드립니다.</p>

<h2 id="sec-1" class="wp-block-heading">계산이 어긋나는 건 대부분 과세가격 때문입니다</h2>
<p>관부가세 계산의 출발점은 <strong>과세가격</strong>입니다. 과세가격은 물품가격에 국제 운임과 보험료를 더한 CIF 기준으로 잡습니다. 즉 "물건값만" 넣고 계산하면 실제보다 세금이 적게 나옵니다. 관세청 예상세액 조회 결과가 내가 손으로 계산한 값보다 크게 나오는 이유가 대개 여기에 있습니다.</p>
<p>이 부분에서 계산이 가장 많이 어긋납니다. 면세 여부를 판단하는 기준(미화 150달러, 미국은 200달러)은 운임·보험을 뺀 <strong>물품가격</strong>만 봅니다. 반면 세액을 계산할 때 쓰는 과세가격은 운임·보험까지 포함한 CIF입니다. 하나는 물건값만, 다른 하나는 배송비까지 — 두 기준이 다르다는 점을 놓치면 계산이 통째로 어긋납니다. 면세 한도에 대한 자세한 내용은 <a href="https://jaylog.co.kr/jikgu-customs-exemption-150-200/">해외직구 관세 면제 기준 150달러, 미국만 200달러인 이유</a> 글에서 확인할 수 있습니다.</p>
<p>또 하나, 달러로 결제했다면 원화로 환산해야 하는데 이때는 결제일 환율이 아니라 <strong>관세청이 주간 단위로 고시하는 과세환율</strong>을 적용합니다. 그래서 카드 명세서에 찍힌 환율과 세금 계산에 쓰인 환율이 몇 원씩 차이가 나는 게 정상입니다. 아래 예시는 이해를 돕기 위해 1달러=1,350원으로 가정했습니다.</p>

<figure class="wp-block-image size-large"><img src="https://jaylog.co.kr/wp-content/uploads/2026/08/post27-body.jpg" alt="관부가세 계산을 상징하는 계산기와 택배상자"/></figure>

<h2 id="sec-2" class="wp-block-heading">공식은 딱 두 줄, 관세 위에 부가세가 또 붙는다</h2>
<p>복잡해 보이지만 핵심 공식은 두 줄로 끝납니다. 순서대로 관세를 먼저 구하고, 그 관세를 포함한 금액에 부가세를 매깁니다.</p>
<ul>
<li><strong>관세 = 과세가격(CIF) × 관세율</strong></li>
<li><strong>부가세 = (과세가격 + 관세) × 10%</strong></li>
</ul>
<p>부가세는 물품값이 아니라 "과세가격에 관세를 더한 금액"에 10%를 매긴다는 점이 포인트입니다. 관세 위에 부가세가 또 얹히는 구조죠. 앞의 재킷 예시에서 부가세를 297,000원이 아니라 335,610원 기준으로 계산한 것도 이 때문입니다. 여기에 가방·시계·보석·모피 같은 고가 사치품은 <strong>개별소비세</strong>가 추가되는데, 기준가격(품목별 200만 원 등)을 초과하는 부분에만 20%가 붙습니다. 일반적인 직구 품목은 개별소비세와 무관합니다. 참고로 계산된 세액은 세목별로 10원 미만을 절사합니다.</p>

<p style="text-align:center;margin:1.6em 0;"><a href="https://jaylog.co.kr/gwanbuga-calculator/" style="display:inline-block;padding:12px 26px;background:#16233f;color:#e8c56f;border:1px solid #c9a44a;border-radius:8px;font-weight:700;text-decoration:none;">💰 계산기로 직접 넣어보기 →</a></p>

<h2 id="sec-3" class="wp-block-heading">관세율이 다른 세 품목으로 직접 계산해 봅니다</h2>
<p>관세율은 품목에 따라 0%부터 13%까지 다양합니다. 서로 다른 관세율의 대표 품목 3가지로 직접 계산해 보겠습니다. 도입에서 본 유럽 의류(13%)에, 관세가 아예 0%인 이어폰, 그 중간쯤인 가죽가방(8%)을 나란히 놓고 비교하면 관세율이 세금을 어떻게 흔드는지 한눈에 보입니다.</p>

<h3 class="wp-block-heading">예시 1. 유럽 의류 200달러 (관세율 13%)</h3>
<p>물품가격 200달러, 해외 배송비 20달러인 의류를 유럽에서 구매한 경우입니다. 유럽은 면세 기준이 150달러라 물품가 200달러는 과세 대상이 됩니다. 도입에서 끝까지 계산해 본 그 재킷이 바로 이 경우입니다.</p>

<h3 class="wp-block-heading">예시 2. 미국 무선이어폰 500달러 (관세율 0%)</h3>
<p>물품가격 500달러, 배송비 25달러인 전자제품입니다. 상당수 전자제품은 관세율이 0%지만, 미국 면세 한도 200달러를 넘었기 때문에 <strong>부가세는 반드시 납부</strong>해야 합니다.</p>

<h3 class="wp-block-heading">예시 3. 유럽 가죽가방 300달러 (관세율 8%)</h3>
<p>물품가격 300달러, 배송비 30달러인 가죽가방입니다. 가격이 200만 원 이하라 개별소비세는 붙지 않습니다.</p>

<figure class="wp-block-table"><table><thead><tr><th>구분</th><th>예시 1 의류(13%)</th><th>예시 2 이어폰(0%)</th><th>예시 3 가방(8%)</th></tr></thead><tbody>
<tr><td>물품가+배송비(CIF)</td><td>$220</td><td>$525</td><td>$330</td></tr>
<tr><td>과세가격(×1,350원)</td><td>297,000원</td><td>708,750원</td><td>445,500원</td></tr>
<tr><td>관세</td><td>38,610원</td><td>0원</td><td>35,640원</td></tr>
<tr><td>부가세</td><td>33,560원</td><td>70,870원</td><td>48,110원</td></tr>
<tr><td><strong>총 세액</strong></td><td><strong>72,170원</strong></td><td><strong>70,870원</strong></td><td><strong>83,750원</strong></td></tr>
</tbody></table></figure>
<p>같은 500달러대 물건이라도 관세율이 0%인 이어폰은 부가세만, 관세율이 붙는 가방은 관세와 부가세가 겹쳐 세금이 더 나옵니다. 결국 세금 규모를 좌우하는 건 물건값보다 <strong>품목별 관세율</strong>입니다. 그래서 주문 전에 내 물건의 관세율부터 확인하는 습관이 세금 예측의 8할입니다.</p>

<h2 id="sec-4" class="wp-block-heading">많이들 착각하는 3가지</h2>
<ul>
<li><strong>관세율 0% = 세금 0원이 아니다.</strong> 예시 2처럼 관세가 없어도 부가세 10%는 그대로 부과됩니다. 가장 흔한 오해가 바로 이겁니다.</li>
<li><strong>초과분에만 세금이 붙는 게 아니다.</strong> 면세 한도를 넘으면 초과한 금액이 아니라 물품가격 전체가 과세 대상이 됩니다.</li>
<li><strong>내가 결제한 환율이 아니다.</strong> 세금 계산은 관세청 고시 과세환율로 하므로, 결제 시점 환율과 몇 원 차이가 날 수 있습니다.</li>
</ul>
<p>참고로 목록통관으로 처리되는 150달러 이하 물품은 관세·부가세가 면제되지만, 일반통관 대상이 되면 위 공식대로 세금이 부과됩니다. 두 통관 방식의 차이는 <a href="https://jaylog.co.kr/list-vs-general-customs/">목록통관 vs 일반통관 차이 — 내 직구는 어느 쪽일까</a> 글에서 정리했습니다.</p>

<p>정확한 금액은 관세청 '해외직구 물품 예상세액 조회'에서 HS코드별 관세율로 확인하는 것이 가장 안전합니다. 공식 두 줄과 품목별 관세율, 이 두 가지만 손에 쥐고 있으면 주문 버튼을 누르기 전에 세금이 얼마 나올지 스스로 가늠할 수 있습니다.</p>


<!--jaylog-tools-->
<div style="margin:2.2em 0;padding:18px 20px;border:1px solid #e6ddc7;border-left:4px solid #c9a44a;border-radius:12px;background:#fbf8f1;"><div style="font-weight:800;color:#16233f;font-size:16px;margin-bottom:7px;">💰 내 물건 세금, 바로 계산해 보세요</div><p style="margin:0 0 13px;font-size:14.5px;color:#4a4a4a;line-height:1.7;">이 글에서 다룬 세금, 내 물건 기준으로 직접 계산할 수 있어요. 면세인지 과세인지, 고가품이면 개별소비세까지 확인하세요.</p><div style="display:flex;flex-wrap:wrap;gap:10px;"><a href="https://jaylog.co.kr/gwanbuga-calculator/" style="display:inline-block;padding:11px 20px;border-radius:10px;background:#fff;border:1px solid #c9a44a;color:#16233f;font-weight:700;font-size:14.5px;text-decoration:none;">💰 관부가세 계산기</a><a href="https://jaylog.co.kr/customs-wizard/" style="display:inline-block;padding:11px 20px;border-radius:10px;background:linear-gradient(135deg,#c9a44a,#e8c56f);color:#16233f;font-weight:700;font-size:14.5px;text-decoration:none;">🧭 통관 진단</a></div></div>
<p><em>위 계산은 2026년 대표 세율로 설명한 참고용이며 HS코드 분류나 과세환율에 따라 실제 세액은 달라지니, 확정 금액은 <a href="https://www.customs.go.kr" target="_blank" rel="noopener">관세청</a> 홈페이지나 국번 없이 125로 확인하시기 바랍니다.</em></p>
<div style="margin:24px 0;padding:15px 18px;border:1px solid #dce7e7;border-radius:10px;background:#f5f9f9;font-size:16px;line-height:1.7;"><strong style="color:#205551;">함께 보면 좋은 글</strong><ul style="margin:6px 0 0;padding-left:20px;"><li style="margin:5px 0;"><a href="https://jaylog.co.kr/%ea%b4%80%eb%b6%80%ea%b0%80%ec%84%b8-%ed%8f%ac%ed%95%a8%ec%9d%b4%eb%9d%bc-%ec%83%80%eb%8a%94%eb%8d%b0-%ec%84%b8%ea%b8%88%ec%9d%b4-%eb%98%90-%eb%82%98%ec%99%94%eb%8b%a4-ddp/">관부가세 포함으로 샀는데 세금이 또 청구됐다면</a></li><li style="margin:5px 0;"><a href="https://jaylog.co.kr/%ec%a4%91%ea%b3%a0-%ec%a7%81%ea%b5%ac%eb%8f%84-%ec%84%b8%ea%b8%88-%eb%82%bc%ea%b9%8c-%ed%95%b4%ec%99%b8-%ec%a4%91%ea%b3%a0%ed%92%88-%ea%b4%80%ec%84%b8-%ea%b8%b0%ec%a4%80-%ea%b0%80%ea%b2%a9/">중고로 샀을 때 실제 구매가를 증명하는 방법</a></li></ul></div>
<h2 id="sec-5" class="wp-block-heading">자주 묻는 질문</h2>
<p><strong>Q. 관부가세 계산 공식이 어떻게 되나요?</strong><br>관세는 과세가격(CIF) 곱하기 관세율이고, 부가세는 과세가격에 관세를 더한 금액의 10%입니다. 과세가격은 물품가격에 국제 운임과 보험료를 더한 CIF 기준으로 잡으며, 부가세는 물품값이 아니라 관세까지 포함한 금액에 매긴다는 점이 핵심입니다. 세목별로 10원 미만은 절사합니다.</p>
<p><strong>Q. 관세율이 0%면 세금을 안 내나요?</strong><br>아닙니다. 상당수 전자제품처럼 관세율이 0%여도 면세 한도를 넘으면 부가세 10%는 반드시 납부해야 합니다. 예를 들어 500달러 무선이어폰은 관세는 0원이지만 부가세가 약 7만 원 부과됩니다.</p>
<p><strong>Q. 세금 계산에 쓰는 환율은 어떤 환율인가요?</strong><br>카드 결제일 환율이 아니라 관세청이 주간 단위로 고시하는 과세환율을 적용합니다. 그래서 카드 명세서에 찍힌 환율과 세금 계산에 쓰인 환율이 몇 원씩 차이 나는 것이 정상입니다. 확정 금액은 관세청 예상세액 조회로 확인하는 것이 가장 정확합니다.</p>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"관부가세 계산 공식이 어떻게 되나요?","acceptedAnswer":{"@type":"Answer","text":"관세는 과세가격(CIF) 곱하기 관세율이고, 부가세는 과세가격에 관세를 더한 금액의 10%입니다. 과세가격은 물품가격에 국제 운임과 보험료를 더한 CIF 기준으로 잡으며, 부가세는 물품값이 아니라 관세까지 포함한 금액에 매긴다는 점이 핵심입니다. 세목별로 10원 미만은 절사합니다."}},{"@type":"Question","name":"관세율이 0%면 세금을 안 내나요?","acceptedAnswer":{"@type":"Answer","text":"아닙니다. 상당수 전자제품처럼 관세율이 0%여도 면세 한도를 넘으면 부가세 10%는 반드시 납부해야 합니다. 예를 들어 500달러 무선이어폰은 관세는 0원이지만 부가세가 약 7만 원 부과됩니다."}},{"@type":"Question","name":"세금 계산에 쓰는 환율은 어떤 환율인가요?","acceptedAnswer":{"@type":"Answer","text":"카드 결제일 환율이 아니라 관세청이 주간 단위로 고시하는 과세환율을 적용합니다. 그래서 카드 명세서에 찍힌 환율과 세금 계산에 쓰인 환율이 몇 원씩 차이 나는 것이 정상입니다. 확정 금액은 관세청 예상세액 조회로 확인하는 것이 가장 정확합니다."}}]}</script>
<!--jl-editor--><aside class="jl-editor" style="margin:2.4em 0 0;padding:20px 22px;border:1px solid #e3e6ec;border-radius:14px;background:#f8f9fb;line-height:1.75;"><p style="margin:0 0 6px;font-size:13px;font-weight:700;letter-spacing:.04em;color:#6b7385;">이 글을 정리한 사람</p><p style="margin:0 0 8px;font-size:17px;font-weight:800;color:#1f2a44;"><a href="https://jaylog.co.kr/editor/" style="color:#1f2a44;text-decoration:none;">제이</a> <span style="font-size:14px;font-weight:600;color:#6b7385;">· 제이로그 운영자</span></p><p style="margin:0 0 10px;font-size:15px;color:#3a4150;">해외직구·통관 규정을 처음 직구하는 분도 따라올 수 있게 풀어 씁니다. 관세율·면세 기준 같은 수치는 관세청과 법령 등 공식 자료로 확인하고, 글 안에 출처를 함께 적습니다.</p><p style="margin:0 0 10px;font-size:14px;"><a href="https://jaylog.co.kr/editor/" style="color:#2c4a8a;font-weight:700;">운영자 소개</a> · <a href="https://jaylog.co.kr/editorial-policy/" style="color:#2c4a8a;font-weight:700;">편집 원칙</a> · <a href="https://jaylog.co.kr/contact/" style="color:#2c4a8a;font-weight:700;">틀린 내용 제보하기</a></p><p style="margin:0;font-size:13px;color:#7a8191;">규정이 바뀌거나 오류가 확인되면 본문을 고치고 수정일을 갱신합니다.</p></aside><!--/jl-editor-->
