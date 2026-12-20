# [317] ‘관부가세 포함’이라 샀는데 세금이 또 나왔다 — DDP 표기의 함정

- status: publish / date: 2026-08-11T12:28:41 / link: https://jaylog.co.kr/%ea%b4%80%eb%b6%80%ea%b0%80%ec%84%b8-%ed%8f%ac%ed%95%a8%ec%9d%b4%eb%9d%bc-%ec%83%80%eb%8a%94%eb%8d%b0-%ec%84%b8%ea%b8%88%ec%9d%b4-%eb%98%90-%eb%82%98%ec%99%94%eb%8b%a4-ddp/
- 글자수(공백제외): 3334 / h2: 6 / 표: 1 / 리스트: 2
- 내부링크: 8 / 외부링크: 1 / 이미지: 1(alt 1)
- excerpt: 상품 페이지엔 ‘관부가세 포함’인데 통관 때 세금 문자가 또 오는 이유와, 결제 전에 진짜 포함인지 확인하는 법을 정리했다.

---

<div class="geo-summary" style="margin:0 0 1.4em;padding:14px 18px;border-left:4px solid #c9a44a;background:#f7f4ec;border-radius:6px;font-size:15.5px;line-height:1.7;"><strong>한눈 요약</strong><br>‘관부가세 포함’ 표기는 판매자가 관세를 대신 낸다는 DDP 조건을 뜻하지만, 표기만 있고 실제로는 그렇게 처리되지 않는 경우가 많아 통관 때 세금이 또 부과됩니다. 결제 전 상품페이지·인보이스의 조건(DDP인지 DAP인지)을 확인하고, 애매하면 관세청 유니패스에서 예상세액을 조회해 두는 것이 가장 확실합니다. 이미 이중으로 냈다면 관세청이 아니라 그 세금을 부담하기로 한 판매자에게 돌려받아야 합니다.</div>
<!--jl-toc--><nav class="jl-toc" aria-label="목차" style="margin:0 0 1.8em;padding:16px 20px;border:1px solid #e3e6ec;border-radius:12px;background:#fff;"><p style="margin:0 0 6px;font-size:15px;font-weight:800;color:#1f2a44;">이 글의 목차</p><ol style="margin:0;padding-left:20px;font-size:15px;line-height:1.8;"><li style="margin:2px 0;"><a href="#sec-1" style="color:#2c4a8a;text-decoration:none;">‘관부가세 포함’은 사실 판매자가 대신 낸다는 약속이다</a></li><li style="margin:2px 0;"><a href="#sec-2" style="color:#2c4a8a;text-decoration:none;">포함이라 했는데 세금이 또 붙는 흔한 경우</a></li><li style="margin:2px 0;"><a href="#sec-3" style="color:#2c4a8a;text-decoration:none;">DDP와 DAP, 뭐가 어떻게 다른가</a></li><li style="margin:2px 0;"><a href="#sec-4" style="color:#2c4a8a;text-decoration:none;">결제 전에 진짜 포함인지 확인하는 법</a></li><li style="margin:2px 0;"><a href="#sec-5" style="color:#2c4a8a;text-decoration:none;">이미 이중으로 낸 것 같다면</a></li><li style="margin:2px 0;"><a href="#sec-6" style="color:#2c4a8a;text-decoration:none;">자주 묻는 질문</a></li></ol></nav><!--/jl-toc-->
<p>해외 사이트에서 물건을 고르다 ‘관부가세 포함’이라는 문구를 보면 마음이 놓입니다. 세금 걱정 없이 적힌 값만 내면 끝이라는 뜻으로 읽히니까요. 그런데 며칠 뒤, 물건은 아직 도착도 안 했는데 세금을 내라는 문자가 옵니다. 분명 포함이라고 했는데 왜 또 내라는 걸까요. 이 어긋남의 정체는 대부분 ‘DDP’라는 배송 조건에 있습니다.</p>

<h2 id="sec-1" class="wp-block-heading">‘관부가세 포함’은 사실 판매자가 대신 낸다는 약속이다</h2>
<p>무역에는 누가 관세를 부담하느냐를 정하는 조건이 있습니다. 판매자가 관세까지 책임지고 문 앞까지 보내주는 방식을 DDP(Delivered Duty Paid), 물건값과 배송비만 판매자가 받고 관세는 받는 사람이 내는 방식을 DAP(예전 DDU)라고 부릅니다. 쇼핑몰에 적힌 ‘관부가세 포함’은 “우리가 DDP로 보낼게요”라는 약속인 셈입니다.</p>
<p>문제는 이 약속이 늘 지켜지지는 않는다는 데 있습니다. 상품 설명에는 포함이라고 크게 써놓고, 정작 발송할 때는 관세 미포함으로 처리해 버리는 판매자가 적지 않습니다. 그러면 세관은 원칙대로 받는 사람에게 세금을 매기고, 소비자는 “포함이라며 왜 또?” 하는 상황을 맞습니다.</p>

<figure class="wp-block-image size-large"><img src="https://jaylog.co.kr/wp-content/uploads/2026/08/ddp-customs-included-trap-body.jpg" alt="택배 상자 앞에 놓인 관세 고지서와 신용카드, 계산기"/></figure>

<h2 id="sec-2" class="wp-block-heading">포함이라 했는데 세금이 또 붙는 흔한 경우</h2>
<p>같은 ‘포함’ 표기라도 세금이 다시 나오는 상황은 몇 갈래로 나뉩니다.</p>
<ul>
<li><strong>표기만 포함, 실제 발송은 미포함</strong> — 가장 흔합니다. 판매 페이지 문구와 실제 통관 서류(인보이스)의 조건이 다른 경우입니다.</li>
<li><strong>면세 한도를 잘못 계산</strong> — 판매자가 물건값만 보고 ‘150달러 이하라 면세’라고 판단했지만, 배송비나 같은 날 들어온 다른 주문이 합쳐지면서 한도를 넘겨 과세되는 경우입니다.</li>
<li><strong>오픈마켓·구매대행의 임의 표기</strong> — 실제 통관을 책임지지 않는 중간 판매자가 홍보용으로 ‘포함’을 붙여둔 경우입니다.</li>
</ul>
<p>면세 한도는 물건값 기준 미화 150달러(미국발 특송은 200달러)까지이고, 이 선을 넘기면 초과분이 아니라 전체 금액에 세금이 붙습니다(<a href="https://jaylog.co.kr/jikgu-customs-exemption-150-200/">해외직구 관세 면제 기준</a>). 이 기준을 알아두면 판매자의 ‘포함’ 계산이 맞는지 스스로 가늠할 수 있습니다.</p>
<p>예를 들어 145달러짜리 영양제를 같은 곳에서 이틀에 걸쳐 두 병 주문했다고 해봅시다. 낱개로는 둘 다 150달러 아래라 판매자는 ‘관부가세 포함(면세)’이라 적어 팔았는데, 두 상자가 같은 날 함께 통관되면 합산 290달러가 되어 한도를 넘깁니다. 그 순간 면세는 사라지고 290달러 전체에 세금이 붙습니다. 판매자는 한 건씩만 봤고, 세관은 그날 들어온 걸 합쳐서 본 결과입니다. 표기가 틀렸다기보다, 보는 기준이 서로 달랐던 셈이지요.</p>

<h2 id="sec-3" class="wp-block-heading">DDP와 DAP, 뭐가 어떻게 다른가</h2>
<figure class="wp-block-table"><table>
<thead><tr><th>구분</th><th>관세 부담</th><th>흔한 표기</th><th>또 낼 위험</th></tr></thead>
<tbody>
<tr><td>DDP</td><td>판매자</td><td>관부가세 포함, tax included, DDP</td><td>표기와 실제가 다르면 위험</td></tr>
<tr><td>DAP(DDU)</td><td>구매자(받는 사람)</td><td>관세 별도, taxes not included</td><td>애초에 내가 내는 조건</td></tr>
</tbody>
</table></figure>
<p>표기 문구보다 중요한 건 결제창과 인보이스에 실제로 어떤 조건이 찍히는지입니다. 이 둘이 어긋나 생긴 다툼이 유난히 많은데, 대부분 결제 전 한 줄만 확인했으면 피할 수 있는 것들입니다.</p>

<h2 id="sec-4" class="wp-block-heading">결제 전에 진짜 포함인지 확인하는 법</h2>
<p>가장 확실한 방법은 사기 전에 조건을 못 박아 두는 것입니다. 상품페이지나 결제창에서 DDP 또는 tax included 문구와 배송 조건을 확인하고, 애매하면 판매자에게 “관세는 누가 부담하느냐”를 직접 물어 답을 남겨두세요. 그 답이 나중에 환불을 요구할 근거가 됩니다.</p>
<p>확인할 자리는 세 군데입니다. 상품 상세페이지의 배송·세금 안내, 주문을 확정하기 직전의 결제창, 그리고 물건에 동봉되거나 메일로 오는 인보이스입니다. 이 셋에 적힌 조건이 서로 같은지만 봐도 표기와 실제가 어긋난 상품을 상당수 걸러낼 수 있습니다. ‘무료 배송’과 ‘관세 포함’을 뭉뚱그려 적어둔 곳일수록 한 번 더 물어보는 편이 안전합니다.</p>
<p>내 물건에 세금이 얼마나 나올지는 관세청 유니패스의 예상세액 조회로 미리 계산할 수 있습니다. 숫자를 알고 있으면 판매자의 ‘포함’이 진짜인지, 나중에 온 세금 문자가 정상인지 바로 판단이 섭니다.</p>

<h2 id="sec-5" class="wp-block-heading">이미 이중으로 낸 것 같다면</h2>
<p>통관 때 부과된 세금 자체는 규정대로 매겨진 것이라 관세청에 돌려달라고 할 수 없습니다. ‘포함’으로 판 판매자가 약속을 어긴 것이니, 세금 낸 영수증을 갖춰 그 판매자에게 차액을 청구하는 게 순서입니다. 판매자가 응하지 않으면 카드로 결제한 경우 카드사에 이의제기(차지백)를 걸 수 있습니다. ‘포함’이라는 표기 자체가 판매자의 약속이므로, 그 약속을 지키라고 요구할 근거는 소비자에게 있습니다.</p>
<p>사기 전 딱 한 줄, 관세를 누가 내는 조건인지만 확인해 두면 이 골치 아픈 상황은 대부분 생기지 않습니다.</p>


<!--jaylog-tools-->
<div style="margin:2.2em 0;padding:18px 20px;border:1px solid #e6ddc7;border-left:4px solid #c9a44a;border-radius:12px;background:#fbf8f1;"><div style="font-weight:800;color:#16233f;font-size:16px;margin-bottom:7px;">💰 내 물건 세금, 바로 계산해 보세요</div><p style="margin:0 0 13px;font-size:14.5px;color:#4a4a4a;line-height:1.7;">이 글에서 다룬 세금, 내 물건 기준으로 직접 계산할 수 있어요. 면세인지 과세인지, 고가품이면 개별소비세까지 확인하세요.</p><div style="display:flex;flex-wrap:wrap;gap:10px;"><a href="https://jaylog.co.kr/gwanbuga-calculator/" style="display:inline-block;padding:11px 20px;border-radius:10px;background:#fff;border:1px solid #c9a44a;color:#16233f;font-weight:700;font-size:14.5px;text-decoration:none;">💰 관부가세 계산기</a><a href="https://jaylog.co.kr/customs-wizard/" style="display:inline-block;padding:11px 20px;border-radius:10px;background:linear-gradient(135deg,#c9a44a,#e8c56f);color:#16233f;font-weight:700;font-size:14.5px;text-decoration:none;">🧭 통관 진단</a></div></div>
<p><em>실제 과세 여부와 금액은 물품·시점에 따라 달라지니, 개별 사안은 <a href="https://www.customs.go.kr" target="_blank" rel="noopener">관세청</a>(국번없이 125)이나 관세사에게 확인해 보세요.</em></p>
<p style="text-align:center;margin:1.6em 0;"><a href="https://jaylog.co.kr/gwanbuga-calculator/" style="display:inline-block;padding:12px 26px;background:#16233f;color:#e8c56f;border:1px solid #c9a44a;border-radius:8px;font-weight:700;text-decoration:none;">💰 내 물건 세금이 얼마 나올지 계산하기 →</a></p>
<h2 id="sec-6" class="wp-block-heading">자주 묻는 질문</h2>
<p><strong>Q. ‘관부가세 포함’이면 세금을 진짜 안 내나요?</strong><br>판매자가 관세를 대신 내는 DDP 조건이면 추가 세금이 없습니다. 다만 표기만 그렇게 해두고 실제로는 관세 미포함(DAP)으로 발송하는 판매자가 있어, 표기를 믿기 전에 결제창이나 인보이스의 실제 조건을 확인해야 합니다.</p>
<p><strong>Q. 세금이 또 나왔는데 관세청에 환급 신청하면 되나요?</strong><br>아닙니다. 통관 때 부과된 세금은 규정대로 정당하게 매겨진 것이라 과오납 환급 대상이 아닙니다. ‘관부가세 포함’으로 팔았다면 그 차액은 관세청이 아니라 세금을 부담하기로 한 판매자에게 청구해 돌려받아야 합니다.</p>
<p><strong>Q. 결제 전에 진짜 포함인지 어떻게 확인하나요?</strong><br>상품페이지·결제창에서 DDP(또는 tax included) 문구와 배송 조건을 확인하고, 애매하면 판매자에게 관세 부담 주체를 물어보세요. 관세청 유니패스의 예상세액 조회로 내 물건에 세금이 얼마 나올지 미리 계산해 두면 나중에 다투지 않습니다.</p>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"‘관부가세 포함’이면 세금을 진짜 안 내나요?","acceptedAnswer":{"@type":"Answer","text":"판매자가 관세를 대신 내는 DDP 조건이면 추가 세금이 없습니다. 다만 표기만 그렇게 해두고 실제로는 관세 미포함(DAP)으로 발송하는 판매자가 있어, 표기를 믿기 전에 결제창이나 인보이스의 실제 조건을 확인해야 합니다."}},{"@type":"Question","name":"세금이 또 나왔는데 관세청에 환급 신청하면 되나요?","acceptedAnswer":{"@type":"Answer","text":"아닙니다. 통관 때 부과된 세금은 규정대로 정당하게 매겨진 것이라 과오납 환급 대상이 아닙니다. ‘관부가세 포함’으로 팔았다면 그 차액은 관세청이 아니라 세금을 부담하기로 한 판매자에게 청구해 돌려받아야 합니다."}},{"@type":"Question","name":"결제 전에 진짜 포함인지 어떻게 확인하나요?","acceptedAnswer":{"@type":"Answer","text":"상품페이지·결제창에서 DDP(또는 tax included) 문구와 배송 조건을 확인하고, 애매하면 판매자에게 관세 부담 주체를 물어보세요. 관세청 유니패스의 예상세액 조회로 내 물건에 세금이 얼마 나올지 미리 계산해 두면 나중에 다투지 않습니다."}}]}</script>
<!--jl-editor--><aside class="jl-editor" style="margin:2.4em 0 0;padding:20px 22px;border:1px solid #e3e6ec;border-radius:14px;background:#f8f9fb;line-height:1.75;"><p style="margin:0 0 6px;font-size:13px;font-weight:700;letter-spacing:.04em;color:#6b7385;">이 글을 정리한 사람</p><p style="margin:0 0 8px;font-size:17px;font-weight:800;color:#1f2a44;"><a href="https://jaylog.co.kr/editor/" style="color:#1f2a44;text-decoration:none;">제이</a> <span style="font-size:14px;font-weight:600;color:#6b7385;">· 제이로그 운영자</span></p><p style="margin:0 0 10px;font-size:15px;color:#3a4150;">해외직구·통관 규정을 처음 직구하는 분도 따라올 수 있게 풀어 씁니다. 관세율·면세 기준 같은 수치는 관세청과 법령 등 공식 자료로 확인하고, 글 안에 출처를 함께 적습니다.</p><p style="margin:0 0 10px;font-size:14px;"><a href="https://jaylog.co.kr/editor/" style="color:#2c4a8a;font-weight:700;">운영자 소개</a> · <a href="https://jaylog.co.kr/editorial-policy/" style="color:#2c4a8a;font-weight:700;">편집 원칙</a> · <a href="https://jaylog.co.kr/contact/" style="color:#2c4a8a;font-weight:700;">틀린 내용 제보하기</a></p><p style="margin:0;font-size:13px;color:#7a8191;">규정이 바뀌거나 오류가 확인되면 본문을 고치고 수정일을 갱신합니다.</p></aside><!--/jl-editor-->
