# [42] HS코드란 무엇인가 — 같은 물건도 관세가 달라지는 이유

- status: publish / date: 2026-07-30T20:42:02 / link: https://jaylog.co.kr/hs%ec%bd%94%eb%93%9c%eb%9e%80-%eb%ac%b4%ec%97%87%ec%9d%b8%ea%b0%80-%ea%b0%99%ec%9d%80-%eb%ac%bc%ea%b1%b4%eb%8f%84-%ea%b4%80%ec%84%b8%ea%b0%80-%eb%8b%ac%eb%9d%bc%ec%a7%80%eb%8a%94-%ec%9d%b4/
- 글자수(공백제외): 3900 / h2: 7 / 표: 2 / 리스트: 2
- 내부링크: 9 / 외부링크: 1 / 이미지: 1(alt 1)
- excerpt: HS코드(HSK 10자리)의 개념과 구조부터, 같은 물건도 재질·용도에 따라 관세율이 달라지는 이유, 관세청·유니패스 조회법과 오분류 리스크까지 직구·수입 관점에서 정리했습니다.

---

<div class="geo-summary" style="margin:0 0 1.4em;padding:14px 18px;border-left:4px solid #c9a44a;background:#f7f4ec;border-radius:6px;font-size:15.5px;line-height:1.7;"><strong>한눈 요약</strong><br>HS코드는 세계관세기구(WCO)가 만든 국제 통일 상품분류 번호로, 이 열 자리 숫자에 따라 관세율·부가세·FTA 혜택·수입요건이 전부 결정됩니다. 앞 6자리는 전 세계 공통이고 한국은 뒤에 4자리를 더 붙여 총 10자리(HSK)를 씁니다. 같은 물건이라도 재질·용도·가공 정도·구성 방식에 따라 코드가 갈려 세율이 달라지므로, 예를 들어 운동화는 갑피 소재에 따라 기본세율이 8%에서 13%까지 벌어질 수 있습니다.</div>
<!--jl-toc--><nav class="jl-toc" aria-label="목차" style="margin:0 0 1.8em;padding:16px 20px;border:1px solid #e3e6ec;border-radius:12px;background:#fff;"><p style="margin:0 0 6px;font-size:15px;font-weight:800;color:#1f2a44;">이 글의 목차</p><ol style="margin:0;padding-left:20px;font-size:15px;line-height:1.8;"><li style="margin:2px 0;"><a href="#sec-1" style="color:#2c4a8a;text-decoration:none;">HS코드란 무엇인가 — 전 세계가 공유하는 상품 번호</a></li><li style="margin:2px 0;"><a href="#sec-2" style="color:#2c4a8a;text-decoration:none;">국제 6자리 + 한국 4자리 = HSK 10자리</a></li><li style="margin:2px 0;"><a href="#sec-3" style="color:#2c4a8a;text-decoration:none;">왜 같은 물건도 관세가 달라질까 — 실제 예시</a></li><li style="margin:2px 0;"><a href="#sec-4" style="color:#2c4a8a;text-decoration:none;">HS코드 조회 방법 — 관세율표와 유니패스</a></li><li style="margin:2px 0;"><a href="#sec-5" style="color:#2c4a8a;text-decoration:none;">잘못 분류하면 생기는 리스크 — 추징과 지연</a></li><li style="margin:2px 0;"><a href="#sec-6" style="color:#2c4a8a;text-decoration:none;">HS코드, 결국 알아두면 손해 볼 일이 없다</a></li><li style="margin:2px 0;"><a href="#sec-7" style="color:#2c4a8a;text-decoration:none;">자주 묻는 질문</a></li></ol></nav><!--/jl-toc-->
<p>해외직구를 하다 보면 이상한 일을 겪습니다. 분명 비슷하게 생긴 물건인데, 어떤 건 세금이 붙고 어떤 건 한 푼도 안 붙습니다. 가격 탓, 배송사 탓이라고 넘기기 쉽지만 그 갈림길에는 대개 <strong>HS코드</strong>라는 열 자리 숫자가 놓여 있습니다. 세관 입장에서 물건은 '운동화'나 '영양제' 같은 이름이 아니라 이 번호로 인식됩니다. 이름표가 아니라 주민등록번호에 가까운 셈인데, 이 번호가 어떻게 매겨지느냐에 따라 관세율과 통관 규제가 사실상 전부 정해집니다. 같은 물건인데 세금이 달라지는 진짜 이유가 여기에 있습니다.</p>

<h2 id="sec-1" class="wp-block-heading">HS코드란 무엇인가 — 전 세계가 공유하는 상품 번호</h2>
<p>HS코드(Harmonized System Code)는 세계관세기구(WCO)가 만든 국제 통일 상품분류체계입니다. 무역으로 오가는 모든 물품에 번호를 매겨, 나라가 달라도 같은 물건은 같은 앞자리로 알아보도록 만든 약속입니다. 커피든 스마트폰이든 골프채든, 세상의 모든 상품은 이 체계 안 어딘가에 자기 번호를 하나씩 가지고 있습니다.</p>
<p>이 번호가 중요한 이유는 단순히 물건을 정리하는 데 그치지 않기 때문입니다. 수입할 때 <strong>적용되는 관세율, 부가세, FTA 협정관세 혜택, 수입 요건(인증·검역) 여부</strong>가 모두 이 번호를 기준으로 결정됩니다. HS코드가 정해지는 순간, 그 물건에 세금이 얼마 붙고 어떤 서류가 필요한지가 함께 확정되는 것입니다.</p>

<figure class="wp-block-image size-large"><img src="https://jaylog.co.kr/wp-content/uploads/2026/08/post42-body.jpg" alt="HS코드에 따라 관세가 달라지는 물건"/></figure>

<h2 id="sec-2" class="wp-block-heading">국제 6자리 + 한국 4자리 = HSK 10자리</h2>
<p>HS코드는 앞에서 뒤로 갈수록 상품을 잘게 쪼개는 계단식 구조입니다. 앞 <strong>6자리는 전 세계 공통</strong>이고, 그 뒤는 나라마다 필요에 따라 더 세분화합니다. 한국은 6자리 뒤에 4자리를 더 붙여 총 10자리를 쓰며, 이를 관세·통계통합품목분류표, 줄여서 <strong>HSK(HS of Korea)</strong>라고 부릅니다.</p>
<figure class="wp-block-table"><table>
<thead><tr><th>자릿수</th><th>명칭</th><th>의미</th><th>결정 주체</th></tr></thead>
<tbody>
<tr><td>1~2자리</td><td>류(Chapter)</td><td>큰 분류 (예: 커피·차)</td><td>국제 공통</td></tr>
<tr><td>3~4자리</td><td>호(Heading)</td><td>중간 분류</td><td>국제 공통</td></tr>
<tr><td>5~6자리</td><td>소호(Sub-heading)</td><td>세부 분류</td><td>국제 공통</td></tr>
<tr><td>7~10자리</td><td>통계부호(HSK)</td><td>한국이 추가 세분</td><td>한국(관세청)</td></tr>
</tbody>
</table></figure>
<p>예를 들어 볶은 원두커피는 '0901.21'까지가 전 세계 공통이고, 여기에 한국이 뒤 4자리를 붙여 카페인 함유 여부 등으로 더 나눕니다. 앞 6자리가 같으면 어느 나라에서든 '같은 종류의 물건'으로 통하지만, 실제 세율은 10자리까지 확정돼야 정확히 나옵니다. 그러니 '앞자리만 같으면 세금도 같겠지'라는 짐작은 절반만 맞는 이야기입니다.</p>

<h2 id="sec-3" class="wp-block-heading">왜 같은 물건도 관세가 달라질까 — 실제 예시</h2>
<p>여기서 많은 분이 헷갈려하십니다. "물건이 똑같으면 세율도 똑같지 않느냐"고요. 하지만 <strong>재질, 용도, 가공 정도, 구성 방식</strong>에 따라 HS코드가 갈라지고, 그 순간 관세율도 함께 달라집니다.</p>
<p><strong>예시 1. 신발.</strong> 겉모습이 비슷한 운동화라도 갑피(윗부분)가 가죽이냐, 고무·플라스틱이냐, 섬유냐에 따라 서로 다른 호로 분류됩니다. 소재가 바뀌면 기본세율이 8%에서 13%까지 벌어질 수 있어, 신고서에 적힌 소재 한 줄로 세금이 달라집니다. 겉으로는 구별이 안 되는 두 켤레가 서류상으로는 전혀 다른 물건이 되는 것입니다.</p>
<p><strong>예시 2. 세트 구성품.</strong> 화장품과 파우치를 함께 담은 세트는 '주된 물품'이 무엇이냐에 따라 세트 전체의 HS코드가 정해집니다. 파우치를 사은품으로 볼지, 별도 품목으로 볼지에 따라 적용 세율과 요건이 바뀝니다. 같은 구성이라도 어떻게 판단하느냐가 관건인 셈입니다.</p>
<p>결국 HS코드는 '물건의 이름'이 아니라 '분류 규칙에 따른 판정 결과'입니다. 그래서 판매자마다, 통관 담당자마다 같은 물건에 다른 코드를 붙이는 일이 실제로 벌어집니다.</p>

<h2 id="sec-4" class="wp-block-heading">HS코드 조회 방법 — 관세율표와 유니패스</h2>
<p>내 물건의 HS코드와 세율이 궁금하다면 공식 창구에서 직접 확인할 수 있습니다. 2026년 기준으로 가장 정확한 방법은 다음과 같습니다.</p>
<ul>
<li><strong>관세법령정보포털(CLIP)</strong>: 관세율표에서 품목명·키워드로 검색해 HS코드와 기본·WTO 세율을 조회.</li>
<li><strong>유니패스(UNI-PASS, 관세청 전자통관시스템)</strong>: 실제 통관 신고에 쓰이는 시스템으로, 품목분류와 세율·요건을 확인.</li>
<li><strong>관세평가분류원 품목분류 사전심사</strong>: 애매한 물품은 미리 정식으로 분류를 확정받는 제도.</li>
</ul>
<p>솔직히 말하면, 직구족 대부분은 여기까지 파고들 필요가 없습니다. 개인 직구는 목록통관으로 간이 처리되는 경우가 많아 HS코드를 직접 입력할 일이 드물기 때문입니다. 다만 세율을 확인했다면 그 다음 궁금증은 하나로 모입니다. "그래서 내가 실제로 낼 돈은 얼마냐"는 것이죠. 세율을 실제 금액으로 환산하는 방법은 <a href="https://jaylog.co.kr/%ea%b4%80%eb%b6%80%ea%b0%80%ec%84%b8-%ea%b3%84%ec%82%b0%eb%b2%95-%ec%99%84%eb%b2%bd-%ec%a0%95%eb%a6%ac-%ec%8b%a4%ec%a0%9c-%ec%98%88%ec%8b%9c-3%ea%b0%80%ec%a7%80/">관부가세 계산법 완벽 정리</a> 글에 예시로 정리해 두었고, 아래 버튼으로 바로 계산해 볼 수도 있습니다.</p>

<p style="text-align:center;margin:1.6em 0;"><a href="https://jaylog.co.kr/gwanbuga-calculator/" style="display:inline-block;padding:12px 26px;background:#16233f;color:#e8c56f;border:1px solid #c9a44a;border-radius:8px;font-weight:700;text-decoration:none;">💰 내 물건 예상 세금 계산해 보기 →</a></p>

<h2 id="sec-5" class="wp-block-heading">잘못 분류하면 생기는 리스크 — 추징과 지연</h2>
<p>HS코드는 단순 참고 번호가 아니라 세금 부과의 법적 근거입니다. 그래서 잘못 쓰면 실제 불이익으로 이어집니다.</p>
<figure class="wp-block-table"><table>
<thead><tr><th>상황</th><th>발생 가능한 결과</th></tr></thead>
<tbody>
<tr><td>낮은 세율 코드로 잘못 신고</td><td>세관 심사 후 관세 추징 + 가산세</td></tr>
<tr><td>요건(인증·검역) 있는 코드를 누락</td><td>통관 보류·반송, 폐기</td></tr>
<tr><td>분류가 애매해 심사 대상</td><td>통관 지연, 추가 서류 요구</td></tr>
</tbody>
</table></figure>
<p>앞서 말한 대로 개인 직구는 대부분 간이하게 넘어가지만, <strong>고가·요건 대상 물품이나 일반통관</strong>으로 넘어가면 HS코드가 전면에 등장합니다. 이때 면세 기준을 넘겼는지 여부도 함께 따지게 되는데, 그 기준은 <a href="https://jaylog.co.kr/jikgu-customs-exemption-150-200/">해외직구 관세 면제 기준 150달러</a> 글에서 자세히 다뤘습니다.</p>

<h2 id="sec-6" class="wp-block-heading">HS코드, 결국 알아두면 손해 볼 일이 없다</h2>
<p>HS코드는 이름만 어렵지, 알고 나면 직구할 때 세금이 어디서 갈리는지 보이게 해주는 나침반 같은 번호입니다. 앞 6자리는 전 세계 공통이고 한국은 10자리(HSK)까지 쓴다는 것, 같은 물건도 재질·용도·구성에 따라 코드가 갈려 세율이 달라진다는 것, 그리고 궁금할 땐 관세법령정보포털과 유니패스에서 직접 확인하고 애매하면 사전심사로 못 박을 수 있다는 것 — 이 세 가지만 기억해 두어도 통관 안내문이 훨씬 덜 낯설게 느껴질 겁니다.</p>


<!--jaylog-tools-->
<div style="margin:2.2em 0;padding:18px 20px;border:1px solid #e6ddc7;border-left:4px solid #c9a44a;border-radius:12px;background:#fbf8f1;"><div style="font-weight:800;color:#16233f;font-size:16px;margin-bottom:7px;">💰 내 물건 세금, 바로 계산해 보세요</div><p style="margin:0 0 13px;font-size:14.5px;color:#4a4a4a;line-height:1.7;">이 글에서 다룬 세금, 내 물건 기준으로 직접 계산할 수 있어요. 면세인지 과세인지, 고가품이면 개별소비세까지 확인하세요.</p><div style="display:flex;flex-wrap:wrap;gap:10px;"><a href="https://jaylog.co.kr/gwanbuga-calculator/" style="display:inline-block;padding:11px 20px;border-radius:10px;background:#fff;border:1px solid #c9a44a;color:#16233f;font-weight:700;font-size:14.5px;text-decoration:none;">💰 관부가세 계산기</a><a href="https://jaylog.co.kr/customs-wizard/" style="display:inline-block;padding:11px 20px;border-radius:10px;background:linear-gradient(135deg,#c9a44a,#e8c56f);color:#16233f;font-weight:700;font-size:14.5px;text-decoration:none;">🧭 통관 진단</a></div></div>
<p><em>직구·통관 이해를 돕는 일반 안내로 품목 분류나 세액은 물건마다 다르니, 실제 건은 <a href="https://www.customs.go.kr" target="_blank" rel="noopener">관세청</a> 예상세액 조회나 상담(국번없이 125)으로 확인하세요.</em></p>
<h2 id="sec-7" class="wp-block-heading">자주 묻는 질문</h2>
<p><strong>Q. HS코드가 뭔가요</strong><br>세계관세기구(WCO)가 만든 국제 통일 상품분류 번호로, 무역으로 오가는 모든 물품에 매겨지는 일종의 상품 주민등록번호입니다. 이 번호에 따라 적용 관세율, 부가세, FTA 협정관세 혜택, 수입요건(인증·검역) 여부가 모두 결정됩니다.</p>
<p><strong>Q. HS코드는 몇 자리인가요</strong><br>앞 6자리는 전 세계가 공통으로 쓰고, 그 뒤는 나라마다 세분화합니다. 한국은 6자리 뒤에 4자리를 더 붙여 총 10자리를 쓰며 이를 HSK(관세·통계통합품목분류표)라고 부릅니다. 앞 6자리가 같으면 같은 종류로 통하지만 정확한 세율은 10자리까지 확정돼야 나옵니다.</p>
<p><strong>Q. 같은 물건인데 왜 관세가 다른가요</strong><br>재질·용도·가공 정도·구성 방식에 따라 HS코드가 갈라지고 그 순간 관세율도 함께 달라지기 때문입니다. 예를 들어 겉모습이 비슷한 운동화도 갑피가 가죽이냐 고무·플라스틱이냐 섬유냐에 따라 기본세율이 8%에서 13%까지 벌어질 수 있어, 신고서에 적힌 소재 한 줄로 세금이 달라집니다.</p>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"HS코드가 뭔가요","acceptedAnswer":{"@type":"Answer","text":"세계관세기구(WCO)가 만든 국제 통일 상품분류 번호로, 무역으로 오가는 모든 물품에 매겨지는 일종의 상품 주민등록번호입니다. 이 번호에 따라 적용 관세율, 부가세, FTA 협정관세 혜택, 수입요건(인증·검역) 여부가 모두 결정됩니다."}},{"@type":"Question","name":"HS코드는 몇 자리인가요","acceptedAnswer":{"@type":"Answer","text":"앞 6자리는 전 세계가 공통으로 쓰고, 그 뒤는 나라마다 세분화합니다. 한국은 6자리 뒤에 4자리를 더 붙여 총 10자리를 쓰며 이를 HSK(관세·통계통합품목분류표)라고 부릅니다. 앞 6자리가 같으면 같은 종류로 통하지만 정확한 세율은 10자리까지 확정돼야 나옵니다."}},{"@type":"Question","name":"같은 물건인데 왜 관세가 다른가요","acceptedAnswer":{"@type":"Answer","text":"재질·용도·가공 정도·구성 방식에 따라 HS코드가 갈라지고 그 순간 관세율도 함께 달라지기 때문입니다. 예를 들어 겉모습이 비슷한 운동화도 갑피가 가죽이냐 고무·플라스틱이냐 섬유냐에 따라 기본세율이 8%에서 13%까지 벌어질 수 있어, 신고서에 적힌 소재 한 줄로 세금이 달라집니다."}}]}</script>
<!--jl-editor--><aside class="jl-editor" style="margin:2.4em 0 0;padding:20px 22px;border:1px solid #e3e6ec;border-radius:14px;background:#f8f9fb;line-height:1.75;"><p style="margin:0 0 6px;font-size:13px;font-weight:700;letter-spacing:.04em;color:#6b7385;">이 글을 정리한 사람</p><p style="margin:0 0 8px;font-size:17px;font-weight:800;color:#1f2a44;"><a href="https://jaylog.co.kr/editor/" style="color:#1f2a44;text-decoration:none;">제이</a> <span style="font-size:14px;font-weight:600;color:#6b7385;">· 제이로그 운영자</span></p><p style="margin:0 0 10px;font-size:15px;color:#3a4150;">해외직구·통관 규정을 처음 직구하는 분도 따라올 수 있게 풀어 씁니다. 관세율·면세 기준 같은 수치는 관세청과 법령 등 공식 자료로 확인하고, 글 안에 출처를 함께 적습니다.</p><p style="margin:0 0 10px;font-size:14px;"><a href="https://jaylog.co.kr/editor/" style="color:#2c4a8a;font-weight:700;">운영자 소개</a> · <a href="https://jaylog.co.kr/editorial-policy/" style="color:#2c4a8a;font-weight:700;">편집 원칙</a> · <a href="https://jaylog.co.kr/contact/" style="color:#2c4a8a;font-weight:700;">틀린 내용 제보하기</a></p><p style="margin:0;font-size:13px;color:#7a8191;">규정이 바뀌거나 오류가 확인되면 본문을 고치고 수정일을 갱신합니다.</p></aside><!--/jl-editor-->
