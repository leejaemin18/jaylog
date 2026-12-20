# [398] 유니패스로 직구 통관 상태 직접 조회하는 법 — 운송장 번호만 있으면 끝

- status: publish / date: 2026-08-23T22:09:51 / link: https://jaylog.co.kr/%ec%9c%a0%eb%8b%88%ed%8c%a8%ec%8a%a4%eb%a1%9c-%ec%a7%81%ea%b5%ac-%ed%86%b5%ea%b4%80-%ec%83%81%ed%83%9c-%ec%a7%81%ec%a0%91-%ec%a1%b0%ed%9a%8c%ed%95%98%eb%8a%94-%eb%b2%95-%ec%9a%b4%ec%86%a1/
- 글자수(공백제외): 2772 / h2: 7 / 표: 3 / 리스트: 2
- 내부링크: 8 / 외부링크: 0 / 이미지: 4(alt 4)
- excerpt: 직구 물건이 통관에서 멈췄는지 답답할 때, 관세청 유니패스에서 직접 조회하면 지금 어느 단계인지 바로 보입니다. 운송장 번호로 보는 법과 개인통관고유부호로 내 전체 통관내역 확인하는 법까지 단계별로 정리했습니다.

---

<div class="geo-summary" style="margin:0 0 1.5em;padding:18px 20px;border-left:5px solid #c9a44a;background:#f7f4ec;border-radius:8px;font-size:17.5px;line-height:1.75;"><strong style="display:block;font-size:15px;color:#a9822f;letter-spacing:.02em;margin-bottom:4px;">📌 한눈 요약</strong>직구 통관 상태는 관세청 유니패스(unipass.customs.go.kr)에서 직접 조회할 수 있습니다. 운송장(B/L) 번호만 있으면 로그인 없이 '화물진행정보'에서 지금 어느 단계인지 보이고, 개인통관고유부호로는 본인인증 후 내 이름으로 통관된 전체 내역을 확인할 수 있습니다. '수입신고수리' 또는 '반출'이 뜨면 통관 완료입니다.</div>
<!--jl-toc--><nav class="jl-toc" aria-label="목차" style="margin:0 0 1.8em;padding:16px 20px;border:1px solid #e3e6ec;border-radius:12px;background:#fff;"><p style="margin:0 0 6px;font-size:15px;font-weight:800;color:#1f2a44;">이 글의 목차</p><ol style="margin:0;padding-left:20px;font-size:15px;line-height:1.8;"><li style="margin:2px 0;"><a href="#sec-1" style="color:#2c4a8a;text-decoration:none;">유니패스가 뭐고 왜 더 정확한가</a></li><li style="margin:2px 0;"><a href="#sec-2" style="color:#2c4a8a;text-decoration:none;">방법 1. 운송장 번호로 조회 (로그인 불필요)</a></li><li style="margin:2px 0;"><a href="#sec-3" style="color:#2c4a8a;text-decoration:none;">방법 2. 개인통관고유부호로 '내 전체 통관내역' 보기</a></li><li style="margin:2px 0;"><a href="#sec-4" style="color:#2c4a8a;text-decoration:none;">결과 화면 읽는 법 — 이 단어가 뜨면 끝</a></li><li style="margin:2px 0;"><a href="#sec-5" style="color:#2c4a8a;text-decoration:none;">조회가 안 될 때 — 원인은 대부분 이 세 가지</a></li><li style="margin:2px 0;"><a href="#sec-6" style="color:#2c4a8a;text-decoration:none;">모바일에서도 된다</a></li><li style="margin:2px 0;"><a href="#sec-7" style="color:#2c4a8a;text-decoration:none;">자주 묻는 질문</a></li></ol></nav><!--/jl-toc-->
<p>직구를 하면 꼭 한 번은 겪습니다. 배송조회는 "통관 진행 중"에서 며칠째 멈춰 있고, 물건이 세관에 잡힌 건지 그냥 순서를 기다리는 건지 알 수가 없죠. 이때 특송사 트래킹만 새로고침할 게 아니라, 관세청 <strong>유니패스</strong>에서 직접 보면 지금 정확히 어느 단계인지 나옵니다. 의외로 이걸 모르는 분이 많아 방법을 정리했습니다.</p>

<h2 id="sec-1" class="wp-block-heading">유니패스가 뭐고 왜 더 정확한가</h2>
<p>유니패스는 관세청이 운영하는 전자통관시스템(<strong>unipass.customs.go.kr</strong>)입니다. 특송사 배송조회가 "통관 중"이라고만 뭉뚱그려 보여줄 때, 유니패스는 <strong>반입 → 수입신고 → 수리 → 반출</strong>까지 세관 기준 단계를 그대로 보여줍니다. 즉 "지금 검사에 걸린 건지, 신고만 하면 되는 건지"를 원본에서 확인하는 셈입니다.</p>

<figure class="wp-block-image size-large"><img src="https://jaylog.co.kr/wp-content/uploads/2026/09/unipass-customs-tracking-guide-body.jpg" alt="노트북과 스마트폰으로 직구 통관 상태를 조회하는 모습"/></figure>

<h2 id="sec-2" class="wp-block-heading">방법 1. 운송장 번호로 조회 (로그인 불필요)</h2>
<p>가장 빠른 방법입니다. 로그인 없이 됩니다.</p>
<ul>
<li><strong>① </strong>유니패스(unipass.customs.go.kr)에 접속합니다.</li>
<li><strong>② </strong>'화물진행정보' 조회 메뉴로 들어갑니다.</li>
<li><strong>③ </strong>조회 구분에서 <strong>B/L번호(운송장 번호)</strong> 또는 화물관리번호를 고릅니다. 직구는 보통 B/L번호(특송 송장번호)를 씁니다.</li>
<li><strong>④ </strong>번호와 해당 연도를 넣고 조회하면 진행 단계가 뜹니다.</li>
</ul>
<p>운송장 번호는 구매 경로에 따라 찾는 곳이 조금씩 다릅니다.</p>
<figure class="wp-block-table"><table>
<thead><tr><th>구매 경로</th><th>운송장 번호(B/L) 찾는 곳</th></tr></thead>
<tbody>
<tr><td>직배송(알리·아마존 등)</td><td>주문내역의 배송추적 번호가 그대로 B/L인 경우가 많음</td></tr>
<tr><td>배송대행지 이용</td><td>배대지 사이트의 '국내 송장' 또는 '통관 번호'</td></tr>
<tr><td>특송업체 문자</td><td>통관 안내 문자에 적힌 번호</td></tr>
</tbody>
</table></figure>

<figure class="wp-block-image size-large"><img src="https://jaylog.co.kr/wp-content/uploads/2026/09/unipass-customs-tracking-guide-body2.jpg" alt="노트북과 스마트폰으로 직구 통관 상태를 조회하는 모습"/></figure>

<h2 id="sec-3" class="wp-block-heading">방법 2. 개인통관고유부호로 '내 전체 통관내역' 보기</h2>
<p>이건 아는 사람이 드문데 유용합니다. 운송장 번호를 몰라도, <strong>개인통관고유부호</strong>로 본인인증을 하면 내 이름으로 통관된 <strong>전체 내역</strong>을 볼 수 있습니다. 여러 건을 한 번에 확인할 수 있고, 무엇보다 <strong>내가 산 적 없는 통관 건(명의 도용)</strong>이 있는지 점검하는 데도 씁니다. 이 조회는 본인인증(로그인)이 필요합니다. 개인통관고유부호 자체가 없거나 갱신이 필요하면 <a href="https://jaylog.co.kr/%ea%b0%9c%ec%9d%b8%ed%86%b5%ea%b4%80%ea%b3%a0%ec%9c%a0%eb%b6%80%ed%98%b8-%ec%99%84%ec%a0%84%ec%a0%95%eb%b3%b5-%eb%b0%9c%ea%b8%89%eb%b6%80%ed%84%b0-2026%eb%85%84-%eb%a7%a4%eb%85%84-%ea%b0%b1/">개인통관고유부호 발급·도용 확인</a>을 먼저 보세요.</p>

<h2 id="sec-4" class="wp-block-heading">결과 화면 읽는 법 — 이 단어가 뜨면 끝</h2>
<p>단계 이름이 낯설어서 헷갈리는데, 핵심만 보면 됩니다.</p>
<table>
<thead><tr><th>표시 단계</th><th>의미</th></tr></thead>
<tbody>
<tr><td>반입신고</td><td>물건이 국내 보세창고에 들어옴 (통관 대기 시작)</td></tr>
<tr><td>수입(신고)</td><td>수입신고가 접수됨 — 여기서 오래 멈추면 검사·서류 보완 가능성</td></tr>
<tr><td><strong>수입신고수리</strong></td><td><strong>통관 완료</strong> — 세금 문제 없이 통과됨</td></tr>
<tr><td>반출</td><td>창고에서 나가 국내 배송 시작</td></tr>
</tbody>
</table>
<p>특송으로 온 소액물품은 단계가 더 단순해서 <strong>'목록통관 수리'</strong>가 뜨면 완료입니다. 반대로 '수입신고' 상태에서 여러 날 멈춰 있으면 검사 대상이거나 서류 보완이 필요한 경우가 많습니다(<a href="https://jaylog.co.kr/%ec%a7%81%ea%b5%ac-%eb%ac%bc%ea%b1%b4%ec%9d%b4-%ed%86%b5%ea%b4%80%ec%a4%91%ec%97%90%ec%84%9c-%eb%a9%88%ec%b7%84%ec%9d%84-%eb%95%8c-%ec%a7%80%ec%97%b0-%ec%9b%90%ec%9d%b8-5%ea%b0%80/">통관이 멈췄을 때 원인과 대처</a>).</p>

<div style="border:2px solid #c9a44a;border-radius:8px;padding:14px 18px;margin:1.6em 0;background:#fbfaf6;font-size:16px;">
<strong>핵심 한 줄</strong> — 관세청 <strong>유니패스 → 화물진행정보</strong>에 운송장 번호만 넣으면 지금 단계가 보입니다. <strong>'수입신고수리'나 '반출'</strong>이면 통관 끝. 개인통관고유부호로는 내 전체 통관내역·도용까지 확인 가능.
</div>

<h2 id="sec-5" class="wp-block-heading">조회가 안 될 때 — 원인은 대부분 이 세 가지</h2>
<figure class="wp-block-image size-large"><img src="https://jaylog.co.kr/wp-content/uploads/2026/09/unipass-customs-tracking-guide-body3.jpg" alt="노트북과 스마트폰으로 직구 통관 상태를 조회하는 모습"/></figure>
<p>"조회 결과가 없습니다"가 떠도 당황할 것 없습니다. 원인과 해결이 정해져 있습니다.</p>
<figure class="wp-block-table"><table>
<thead><tr><th>증상</th><th>원인</th><th>해결</th></tr></thead>
<tbody>
<tr><td>결과 없음</td><td>연도를 잘못 선택</td><td>작년 말 발송분이면 연도를 바꿔 조회</td></tr>
<tr><td>결과 없음</td><td>번호 종류 혼동</td><td>쇼핑몰 추적번호 말고 특송사 B/L 입력</td></tr>
<tr><td>아직 안 뜸</td><td>창고 반입 전</td><td>항공편 도착 후 하루쯤 뒤 재조회</td></tr>
</tbody>
</table></figure>

<h2 id="sec-6" class="wp-block-heading">모바일에서도 된다</h2>
<figure class="wp-block-image size-large"><img src="https://jaylog.co.kr/wp-content/uploads/2026/09/unipass-customs-tracking-guide-body4.jpg" alt="노트북과 스마트폰으로 직구 통관 상태를 조회하는 모습"/></figure>
<p>PC뿐 아니라 모바일 웹, '모바일 관세청' 앱으로도 같은 방식으로 조회됩니다. 스마트폰으로 배송조회하다 막혔을 때 바로 유니패스로 넘어가 확인하면 됩니다. 특송사 안내보다 한발 앞서 상황을 알 수 있어, 세금 고지나 서류 요청이 있으면 더 빨리 대응할 수 있습니다. 오래 멈춰 있을 때의 원인별 대처는 <a href="https://jaylog.co.kr/%ec%a7%81%ea%b5%ac-%eb%ac%bc%ea%b1%b4%ec%9d%b4-%ed%86%b5%ea%b4%80%ec%a4%91%ec%97%90%ec%84%9c-%eb%a9%88%ec%b7%84%ec%9d%84-%eb%95%8c-%ec%a7%80%ec%97%b0-%ec%9b%90%ec%9d%b8-5%ea%b0%80/">통관 지연 대처법</a>에, 보류 통지를 받았다면 <a href="https://jaylog.co.kr/%ed%86%b5%ea%b4%80-%eb%b3%b4%eb%a5%98-%ed%86%b5%ec%a7%80%eb%a5%bc-%eb%b0%9b%ec%95%98%ec%9d%84-%eb%95%8c-%ec%82%ac%ec%9c%a0-%ed%99%95%ec%9d%b8%eb%b6%80%ed%84%b0-%ed%95%b4%ea%b2%b0-%eb%b0%98/">통관 보류 해결법</a>에 정리해 뒀습니다.</p>

<p>정리하면 직구 통관은 '유니패스 접속 → 화물진행정보 → 운송장 번호 입력'이면 누구나 직접 확인됩니다. 배송이 답답할 때 콜센터 기다리지 말고 여기부터 열어 보세요.</p>

<p><em>화면 구성·메뉴 명칭은 2026년 기준이며 관세청 사정에 따라 달라질 수 있습니다. 구체적인 통관 문의는 관세청(국번 없이 125)으로 확인하세요.</em></p>
<h2 id="sec-7" class="wp-block-heading">자주 묻는 질문</h2>
<p><strong>Q. 유니패스는 로그인해야 조회할 수 있나요?</strong><br>운송장(B/L) 번호나 화물관리번호로 하는 '화물진행정보' 조회는 로그인 없이 됩니다. 다만 개인통관고유부호로 내 전체 통관내역을 보려면 본인인증(로그인)이 필요합니다.</p>
<p><strong>Q. 통관이 어느 단계면 다 끝난 건가요?</strong><br>'수입신고수리' 또는 '반출'이 표시되면 통관이 완료돼 국내 배송 단계로 넘어간 것입니다. 특송 목록통관은 '목록통관 수리'가 뜨면 완료입니다.</p>
<p><strong>Q. 운송장 번호는 어디서 찾나요?</strong><br>주문한 쇼핑몰이나 배송대행지 마이페이지, 또는 특송업체(페덱스·DHL 등) 배송조회 화면에서 확인할 수 있습니다. 보통 B/L번호나 송장번호로 표기됩니다.</p>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"유니패스는 로그인해야 조회할 수 있나요?","acceptedAnswer":{"@type":"Answer","text":"운송장(B/L) 번호나 화물관리번호로 하는 '화물진행정보' 조회는 로그인 없이 됩니다. 다만 개인통관고유부호로 내 전체 통관내역을 보려면 본인인증(로그인)이 필요합니다."}},{"@type":"Question","name":"통관이 어느 단계면 다 끝난 건가요?","acceptedAnswer":{"@type":"Answer","text":"'수입신고수리' 또는 '반출'이 표시되면 통관이 완료돼 국내 배송 단계로 넘어간 것입니다. 특송 목록통관은 '목록통관 수리'가 뜨면 완료입니다."}},{"@type":"Question","name":"운송장 번호는 어디서 찾나요?","acceptedAnswer":{"@type":"Answer","text":"주문한 쇼핑몰이나 배송대행지 마이페이지, 또는 특송업체(페덱스·DHL 등) 배송조회 화면에서 확인할 수 있습니다. 보통 B/L번호나 송장번호로 표기됩니다."}}]}</script>
<!--jl-editor--><aside class="jl-editor" style="margin:2.4em 0 0;padding:20px 22px;border:1px solid #e3e6ec;border-radius:14px;background:#f8f9fb;line-height:1.75;"><p style="margin:0 0 6px;font-size:13px;font-weight:700;letter-spacing:.04em;color:#6b7385;">이 글을 정리한 사람</p><p style="margin:0 0 8px;font-size:17px;font-weight:800;color:#1f2a44;"><a href="https://jaylog.co.kr/editor/" style="color:#1f2a44;text-decoration:none;">제이</a> <span style="font-size:14px;font-weight:600;color:#6b7385;">· 제이로그 운영자</span></p><p style="margin:0 0 10px;font-size:15px;color:#3a4150;">해외직구·통관 규정을 처음 직구하는 분도 따라올 수 있게 풀어 씁니다. 관세율·면세 기준 같은 수치는 관세청과 법령 등 공식 자료로 확인하고, 글 안에 출처를 함께 적습니다.</p><p style="margin:0 0 10px;font-size:14px;"><a href="https://jaylog.co.kr/editor/" style="color:#2c4a8a;font-weight:700;">운영자 소개</a> · <a href="https://jaylog.co.kr/editorial-policy/" style="color:#2c4a8a;font-weight:700;">편집 원칙</a> · <a href="https://jaylog.co.kr/contact/" style="color:#2c4a8a;font-weight:700;">틀린 내용 제보하기</a></p><p style="margin:0;font-size:13px;color:#7a8191;">규정이 바뀌거나 오류가 확인되면 본문을 고치고 수정일을 갱신합니다.</p></aside><!--/jl-editor-->
