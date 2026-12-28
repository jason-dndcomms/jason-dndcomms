#!/usr/bin/env python3
"""index.html(KO) · en.html · vn.html 생성. 문구·프로젝트를 고친 뒤 `python3 build.py`."""
import os
from html import escape as e

OUT = os.path.dirname(os.path.abspath(__file__))

# 상시채용 배너의 사람인 링크 — 새 공고나 기업 페이지가 생기면 여기만 바꾸세요
SARAMIN = "https://www.saramin.co.kr/zf_user/jobs/relay/view?rec_idx=53658746&view_type=search"

# (고객사 키, 기간, 국문 프로젝트명, 영문 프로젝트명) — 최신순은 시작월 기준
PROJECTS = [
    ("aia", "26.03 ~ 26.08", "POM Operating Model Shift Project", "POM Operating Model Shift Project"),
    ("aia", "25.08 ~ 26.04", "녹취통합시스템 재 구축", "VRBS Project"),
    ("aia", "25.07 ~ 26.07", "차세대 프로젝트 NGSP(One Sales SmartScript) 개발", "NGSP(One Sales SmartScript) Project"),
    ("aia", "25.07 ~ 25.08", "말하는 TM 구축 (스마트스크립트 TTS연동)", "Speak TM Project (Smart Script TTS)"),
    ("shinhan", "25.04 ~ 25.06", "TM센터 법인폰 기능 확장", "TM SmartPhone Project"),
    ("shinhan", "25.04 ~ 26.04", "TM센터 모바일발신 구축 (법인폰)", "TM SmartPhone Calling Project"),
    ("shinhan", "25.01 ~ 26.04", "TM 차세대 시스템 고도화 구축", "TM Next Generation Enhancement Project"),
    ("aia", "24.07 ~ 24.11", "TM 어플리케이션 전용 메신저 구축", "TM Application Messenger Project"),
    ("aia", "24.08 ~ 24.12", "Sales QA 시스템 고도화 구축", "Sales QA Enhancement Project"),
    ("dongyang", "24.07 ~ 24.10", "DM영업지원시스템 스마트스크립트 고도화 구축", "DM Sales System Smart Script Project"),
    ("shinhan", "23.10 ~ 24.04", "TM 전용시스템 Web전환 (COCO시스템) 구축", "TM Web Conversion Project"),
    ("ez", "23.06 ~ 23.08", "웹 SFA 구축 : 대면 SFA 어플리케이션 구축 2차", "Web SFA Project : Sales Force Automation"),
    ("aia", "22.02 ~ 22.11", "NB-Reporting 시스템 구축 : 출력물문구관리/문서발송 어플리케이션 구축", "NB-Reporting Project"),
]
CLIENT_NAMES = {
    "aia": ("AIA생명", "AIA"), "shinhan": ("신한라이프", "Shinhan Life"),
    "dongyang": ("동양생명", "DongYang Life"), "ez": ("신한EZ손해보험", "Shinhan EZ"),
}
LOGOS = [("shinhanlife", "신한라이프"), ("aia", "AIA"), ("shinhanez", "신한EZ손해보험"), ("shinhands", "신한DS"),
         ("dongyang", "동양생명"), ("kyobo", "교보생명"), ("lgcns", "LG CNS")]
SERVICES = ["System Integration", "System Operation", "Solution", "Consulting"]
ICONS = [
    '<path d="M4 4h6v6H4zM14 14h6v6h-6zM14 4h6v6h-6zM10 7h4M17 10v4M7 10v7h7"/>',
    '<path d="M3 12h4l2-7 4 14 2-7h6"/>',
    '<path d="M12 3l9 5-9 5-9-5zM3 13l9 5 9-5"/>',
    '<path d="M4 5h16v11H9l-5 4zM8 9h8M8 12h5"/>',
]

T = {
 "ko": dict(file="index.html", html="ko", c=0,
  title="코스모스소프트(주) | Creative & Innovative Finance Sales",
  desc="코스모스소프트는 보험·금융 TM/영업 시스템의 통합, 운영, 솔루션, 콜센터 컨설팅을 제공하는 전문가 집단입니다.",
  tagline="혁신적인 디지털 파트너!", cta="포트폴리오 보기", cta2="회사 소개",
  intro_h="세상의 변화를 이끌<br><em>위대한 여정</em>",
  intro=["코스모스소프트는 최고의 전문가 집단입니다.",
         "계속된 연구개발과 고객 우선의 소통으로 끊임없이 발전해 나아가고 있습니다.",
         "세상의 변화를 이끌 위대한 여정을 훌륭한 고객들과 훌륭한 동료들이 함께 합니다."],
  biz_h="주요사업영역",
  biz=["코스모스소프트는 전직원이 엔지니어로 구성된 전문가그룹입니다. 고객의 요구사항에 부합하는 최고의 시스템을 제공합니다.",
       "시스템 통합 이후 안정적인 운영을 위해 구축부터 함께 한 인력들이 시스템을 안정적으로 운영합니다.",
       "자사 연구소에서 개발한 솔루션을 공급하여 빠르고 퀄리티 있는 시스템을 구축할 수 있도록 합니다.",
       "Call Center 기획부터 구축/운영까지 코스모스소프트의 컨설팅과 함께 하세요."],
  pf_h="포트폴리오", all="전체",
  wf_h="복리후생", wf_p="코스모스소프트(주)의 다채로운 혜택과 복리후생을 누려보세요.",
  wf=[("복지카드","행복한 LIFE를 위한 복지카드 지급"),("주택자금","주거안정을 위한 혜택 제공"),
      ("건강검진","충분한 휴식을 위한 건강검진 및 휴가 제공"),("명절 · 기념일 · 경조사","각종 기념일, 경조사 지원"),
      ("퇴직연금","임직원을 위한 퇴직연금 가입 지원"),("장기근속 포상","장기근속자 포상 제공")],
  cl_h="고객사", cl_p="코스모스소프트(주)의 고객이 되어보세요.",
  contact_h="프로젝트를 함께 시작하세요", call="전화하기",
  company="코스모스소프트 주식회사",
  hire=("상시채용","코스모스소프트(주)와 함께할 훌륭한 동료를 기다립니다.","채용지원하러가기"), ceo="대표이사 최우근",
  addr="서울특별시 종로구 종로 88, 8층", tel="대표전화", fax="팩스", tel_no="02-723-8881", fax_no="02-723-8882"),
 "en": dict(file="en.html", html="en", c=1,
  title="Cosmossoft Inc. | Creative & Innovative Finance Sales",
  desc="Cosmossoft provides system integration, operation, solutions and call center consulting for finance sales.",
  tagline="Innovative digital partner!", cta="View portfolio", cta2="About us",
  intro_h="A <em>great journey</em><br>that changes the world",
  intro=["Cosmossoft is the best professional group.",
         "We are constantly developing through continuous R&amp;D and customer-first communication.",
         "Great customers and great colleagues join us on a great journey that will lead to change in the world."],
  biz_h="What we do",
  biz=["Every member of Cosmossoft is a software engineer. We provide the best systems that our customers want.",
       "The people who built your system keep operating it, for stable service after integration.",
       "We supply solutions developed by our research institute so that you can build fast, high-quality systems.",
       "From call center planning to build and operation, join Cosmossoft's consulting."],
  pf_h="Portfolio", all="All",
  wf_h="Welfare", wf_p="Enjoy a variety of benefits at Cosmossoft Inc.",
  wf=[("Welfare card","Welfare card issued for a happy life"),("Housing funds","Benefits for stable housing"),
      ("Health checkup","Health check-ups and vacations for relaxation"),("Holidays & celebrations","Support for anniversaries and family events"),
      ("Retirement pension","Retirement pension support for all employees"),("Long-service award","Awards for long-serving employees")],
  cl_h="Client", cl_p="Become a customer of Cosmossoft.",
  contact_h="Start your project with us", call="Call us",
  company="Cosmossoft Inc.", ceo="CEO Wookeun Choi",
  hire=("We are always hiring","Cosmossoft is looking for great colleagues.","Apply now"),
  addr="8F, 88, Jong-ro, Jongno-gu, Seoul, Republic of Korea", tel="Phone", fax="Fax", tel_no="+82-2-723-8881", fax_no="+82-2-723-8882"),
 "vn": dict(file="vn.html", html="vi", c=1,
  title="Cosmossoft Inc. | Creative & Innovative Finance Sales",
  desc="Cosmossoft cung cấp tích hợp, vận hành hệ thống, giải pháp và tư vấn trung tâm cuộc gọi.",
  tagline="Đối tác kỹ thuật số sáng tạo", cta="Xem danh mục đầu tư", cta2="Giới thiệu",
  intro_h="Một <em>hành trình tuyệt vời</em><br>thay đổi thế giới",
  intro=["Cosmossoft là nhóm chuyên nghiệp hàng đầu.",
         "Chúng tôi đang liên tục phát triển thông qua R&amp;D liên tục và giao tiếp ưu tiên khách hàng.",
         "Những khách hàng và đồng nghiệp tuyệt vời tham gia cùng chúng tôi trong một cuộc hành trình tuyệt vời sẽ dẫn đến sự thay đổi trên thế giới."],
  biz_h="Kinh doanh",
  biz=["Cosmossoft là một nhóm các chuyên gia có toàn bộ nhân viên được tạo thành từ các kỹ sư phần mềm. Chúng tôi cung cấp hệ thống tốt nhất mà khách hàng của chúng tôi muốn.",
       "Để vận hành ổn định sau khi tích hợp hệ thống, các nhân viên đã làm việc cùng nhau kể từ khi thành lập vận hành hệ thống ổn định.",
       "Chúng tôi cung cấp các giải pháp được phát triển bởi viện nghiên cứu của chúng tôi để chúng tôi có thể xây dựng các hệ thống nhanh và chất lượng cao.",
       "Tham gia tư vấn của Cosmossoft từ kế hoạch xây dựng/hoạt động của Trung tâm cuộc gọi."],
  pf_h="Danh mục đầu tư", all="Tất cả",
  wf_h="Phúc lợi", wf_p="Tận hưởng nhiều lợi ích khác nhau tại Cosmossoft Inc.",
  wf=[("Thẻ phúc lợi","Phát hành thẻ phúc lợi cho cuộc sống hạnh phúc"),("Quỹ nhà ở","Cung cấp lợi ích cho nhà ở ổn định"),
      ("Kiểm tra sức khỏe","Kiểm tra sức khỏe và các kỳ nghỉ để thư giãn"),("Ngày lễ / kỷ niệm","Hỗ trợ các ngày kỷ niệm và sự kiện chúc mừng khác nhau"),
      ("Lương hưu","Hỗ trợ đăng ký lương hưu cho nhân viên"),("Thâm niên","Khen thưởng nhân viên gắn bó lâu năm")],
  cl_h="Khách hàng", cl_p="Trở thành khách hàng của Cosmossoft.",
  contact_h="Bắt đầu dự án cùng chúng tôi", call="Gọi điện",
  company="Cosmossoft Inc.", ceo="CEO Wookeun Choi",
  hire=("Tuyển dụng thường xuyên","Cosmossoft đang tìm kiếm những đồng nghiệp tuyệt vời.","Ứng tuyển ngay"),
  addr="8F, 88, Jong-ro, Jongno-gu, Seoul, Republic of Korea", tel="Điện thoại", fax="Fax", tel_no="+82-2-723-8881", fax_no="+82-2-723-8882"),
}

def head(no, en, title, sub=""):
    sub = f'<p class="lead">{sub}</p>' if sub else ""
    return f'<header class="shead reveal"><p class="eyebrow"><span>{no}</span>{en}</p><h2>{title}</h2>{sub}</header>'

def page(lang):
    t = T[lang]; c = t["c"]
    langs = "".join(f'<a href="{v["file"]}"{" class=on" if k == lang else ""}>{k.upper()}</a>' for k, v in T.items())
    nav = "".join(f'<a href="#{i}">{n}</a>' for i, n in
                  [("intro","Introduction"),("business","Business"),("portfolio","Portfolio"),("welfare","Welfare"),("client","Client")])
    biz = "".join(f'<article class="card reveal"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[i]}</svg>'
                  f'<small>0{i+1}</small><h3>{n}</h3><p>{t["biz"][i]}</p></article>' for i, n in enumerate(SERVICES))
    used = list(dict.fromkeys(p[0] for p in PROJECTS))
    filters = f'<button class="on" data-f="all">{t["all"]} <i>{len(PROJECTS)}</i></button>' + "".join(
        f'<button data-f="{k}">{CLIENT_NAMES[k][c]} <i>{sum(p[0]==k for p in PROJECTS)}</i></button>' for k in used)
    pj = "".join(f'<li class="pj" data-c="{k}"><time>{d}</time><span class="tag t-{k}">{CLIENT_NAMES[k][c]}</span><h3>{e((ko, en)[c])}</h3></li>'
                 for k, d, ko, en in PROJECTS)
    wf = "".join(f'<li class="reveal"><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in t["wf"])
    logos = "".join(f'<li><img src="img/c-{f}.png" alt="{n}" width="250" height="100" loading="lazy"></li>' for f, n in LOGOS)
    intro = "".join(f"<p>{x}</p>" for x in t["intro"])
    tel = "+82" + "27238881"
    return f'''<!doctype html>
<html lang="{t["html"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<meta name="theme-color" content="#05060f">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:image" content="http://www.cosmossoft.co.kr/new/img/office.jpg">
<link rel="icon" href="img/icon.png">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&display=swap">
<link rel="stylesheet" href="style.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<header class="top" id="top">
  <div class="wrap bar">
    <a href="#top" class="logo"><img src="img/logo.png" alt="Cosmossoft" width="600" height="115"></a>
    <nav id="nav">{nav}</nav>
    <div class="lang">{langs}</div>
    <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><i></i><i></i></button>
  </div>
</header>
<main>
<section class="hero">
  <canvas id="sky" aria-hidden="true"></canvas>
  <div class="orb o1"></div><div class="orb o2"></div>
  <div class="wrap">
    <p class="pill">{t["tagline"]}</p>
    <h1>Creative &amp; Innovative<br><em>Finance Sales</em></h1>
    <p class="sub">System Integration · Operation · Solution · Consulting</p>
    <div class="btns"><a class="btn fill" href="#portfolio">{t["cta"]}</a><a class="btn" href="#intro">{t["cta2"]}</a></div>
  </div>
  <a href="#intro" class="scroll" aria-label="Scroll"><i></i></a>
</section>

<section class="sec" id="intro">
  <div class="wrap split">
    <div>{head("01", "INTRODUCTION", t["intro_h"])}<div class="copy reveal">{intro}</div></div>
    <figure class="shot reveal"><img src="img/code.jpg" alt="" width="1200" height="769" loading="lazy"><figcaption>a better way to think</figcaption></figure>
  </div>
</section>

<aside class="hire" id="careers">
  <div class="wrap"><div class="hbox reveal">
    <div><p class="eyebrow">CAREERS</p><h2>{t["hire"][0]}</h2><p>{t["hire"][1]}</p></div>
    <a class="btn fill" href="{e(SARAMIN)}" target="_blank" rel="noopener">{t["hire"][2]} →</a>
  </div></div>
</aside>

<section class="sec alt" id="business">
  <div class="wrap">{head("02", "BUSINESS", t["biz_h"])}<div class="cards">{biz}</div></div>
</section>

<section class="sec" id="portfolio">
  <div class="wrap">{head("03", "PORTFOLIO", t["pf_h"])}
    <div class="filters">{filters}</div>
    <ol class="pjs">{pj}</ol>
  </div>
</section>

<section class="sec alt" id="welfare">
  <div class="wrap">{head("04", "WELFARE", t["wf_h"], t["wf_p"])}<ul class="wf">{wf}</ul></div>
</section>

<section class="sec" id="client">
  <div class="wrap">{head("05", "CLIENT", t["cl_h"], t["cl_p"])}</div>
  <div class="marquee"><ul>{logos}</ul><ul aria-hidden="true">{logos}</ul></div>
  <div class="wrap">
    <div class="cta reveal"><h2>{t["contact_h"]}</h2><a class="btn fill" href="tel:{tel}">{t["call"]} · {t["tel_no"]}</a></div>
  </div>
</section>
</main>
<footer>
  <div class="wrap foot">
    <img src="img/logo.png" alt="Cosmossoft" width="600" height="115">
    <address><b>{t["company"]}</b> · {t["ceo"]}<br>{t["addr"]}<br>{t["tel"]} {t["tel_no"]} · {t["fax"]} {t["fax_no"]}</address>
    <small>COPYRIGHT © Cosmossoft All Rights Reserved</small>
  </div>
</footer>
<script src="main.js"></script>
</body>
</html>
'''

for k, v in T.items():
    with open(os.path.join(OUT, v["file"]), "w", encoding="utf-8") as f:
        f.write(page(k))
    print(v["file"])
