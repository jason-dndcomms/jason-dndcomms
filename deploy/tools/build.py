import os
import os
OUT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # 저장소 루트
MARK='<svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="dbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d1b3e"/><stop offset="1" stop-color="#1f3f9e"/></linearGradient><linearGradient id="da" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6fa0ff"/><stop offset="1" stop-color="#2f6bff"/></linearGradient><linearGradient id="db" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#19d3c5"/><stop offset="1" stop-color="#2fe6a8"/></linearGradient></defs><rect width="64" height="64" rx="18" fill="url(#dbg)"/><path fill="url(#da)" fill-rule="evenodd" d="M14 16h10a16 16 0 0 1 0 32H14zM21 23v18h3a9 9 0 0 0 0-18z"/><path fill="url(#db)" fill-rule="evenodd" opacity=".92" d="M50 16H40a16 16 0 0 0 0 32h10zM43 23v18h-3a9 9 0 0 1 0-18z"/><circle cx="32" cy="32" r="3.2" fill="#fff"/></svg>'
ADDR='서울시 중랑구 동일로157길 19, 기영빌딩 3층 310호 (묵동)'
SITE='https://www.dndcomms.co.kr'
KEYWORDS='디앤디컴즈,D&D COMMS,프랜허브,FranHub,이심월드,eSIM,해외 eSIM,프랜차이즈 운영 플랫폼,SaaS,PaaS,소프트웨어 개발,맞춤 개발,시스템 통합,전자상거래'
import json
def ld(fname,title):
    url=SITE+('/' if fname=='index.html' else '/'+fname)
    org={"@type":"Organization","@id":SITE+"/#org","name":"디앤디컴즈 주식회사","alternateName":["디앤디컴즈","D&D COMMS"],"url":SITE+"/","logo":SITE+"/logo.png","foundingDate":"2017-10-19","founder":{"@type":"Person","name":"구자현"},"description":"프랜차이즈 운영 플랫폼 프랜허브, 글로벌 eSIM 서비스 이심월드, SaaS·PaaS와 맞춤 소프트웨어 개발을 제공하는 IT 기업","email":"jason@dndcomms.co.kr","telephone":"+82-70-8279-4231","address":{"@type":"PostalAddress","streetAddress":"동일로157길 19, 기영빌딩 3층 310호 (묵동)","addressLocality":"중랑구","addressRegion":"서울특별시","addressCountry":"KR"},"contactPoint":[{"@type":"ContactPoint","contactType":"customer service","telephone":"+82-70-8279-4231","email":"jason@dndcomms.co.kr","availableLanguage":["ko"],"hoursAvailable":{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"09:00","closes":"18:00"}}],"sameAs":["https://franhub.kr","https://esimworld.kr"]}
    g=[org]
    if fname=='index.html':
        g.append({"@type":"WebSite","@id":SITE+"/#web","url":SITE+"/","name":"디앤디컴즈 D&D COMMS","inLanguage":"ko-KR","publisher":{"@id":SITE+"/#org"}})
        g.append({"@type":"ItemList","name":"사업분야","itemListElement":[
            {"@type":"ListItem","position":1,"name":"프랜허브 FranHub","url":"https://franhub.kr"},
            {"@type":"ListItem","position":2,"name":"이심월드 eSIM World","url":"https://esimworld.kr"},
            {"@type":"ListItem","position":3,"name":"SaaS·PaaS·맞춤 개발","url":SITE+"/products.html"}]})
    else:
        g.append({"@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":1,"name":"홈","item":SITE+"/"},
            {"@type":"ListItem","position":2,"name":title.split(' | ')[0],"item":url}]})
        g.append({"@type":"WebPage","url":url,"name":title,"inLanguage":"ko-KR","isPartOf":{"@id":SITE+"/#web"}})
    return json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False,separators=(',',':'))
def page(fname,title,desc,body,cls=''):
    url=SITE+('/' if fname=='index.html' else '/'+fname); jsonld=ld(fname,title)
    nav=lambda h,t:f'<a href="{h}">{t}</a>'
    html=f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{KEYWORDS}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#0d1b3e">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="디앤디컴즈 D&amp;D COMMS">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}/og-image.png">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-48.png" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<script type="application/ld+json">{jsonld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;700;900&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body class="{cls}">
<header class="header" id="header">
  <div class="container nav">
    <a href="index.html" class="logo"><img src="logo.svg" alt="D&amp;D Comms" height="48"></a>
    <nav id="menu">
      <div class="dd"><a href="products.html" class="top">사업분야</a><div class="sub">{nav('products.html#franhub','프랜허브 FranHub')}{nav('products.html#esim','이심월드 eSIM')}{nav('products.html#suite','SaaS 서비스 모음')}{nav('products.html#custom','SaaS·PaaS 구축')}</div></div>
      <div class="dd"><a href="support.html" class="top">고객지원</a><div class="sub">{nav('support.html#notice','공지사항')}{nav('support.html#inquiry','견적 및 상담요청')}</div></div>
      <div class="dd"><a href="about.html" class="top">회사소개</a><div class="sub">{nav('about.html#intro','회사소개')}{nav('about.html#history','회사연혁')}{nav('about.html#clients','고객사')}{nav('about.html#careers','인재채용')}{nav('about.html#location','찾아오시는 길')}</div></div>
      <a href="support.html#inquiry" class="btn-sm">견적·상담 요청</a>
    </nav>
    <button class="burger" id="burger" aria-label="메뉴 열기"><i></i><i></i><i></i></button>
  </div>
</header>
<main>
{body}
</main>
<footer class="footer">
  <div class="container">
    <div class="fl">
      <a href="index.html" class="logo"><img src="logo-dark.svg" alt="D&amp;D Comms" height="48"></a>
      <p>디앤디컴즈 주식회사 · 대표자 구자현 · 사업자등록번호 572-86-00829 · 통신판매업 신고번호 2025-서울중랑-0379<br>{ADDR}<br>전화 070-8279-4231 · 이메일 jason@dndcomms.co.kr</p>
      <small>© 2026 D&amp;D COMMS Co., Ltd. All rights reserved.</small>
    </div>
    <div class="fr"><a href="https://franhub.kr" target="_blank" rel="noopener">FRANHUB</a><a href="https://esimworld.kr" target="_blank" rel="noopener">ESIM WORLD</a></div>
  </div>
</footer>
<a href="#header" class="totop" aria-label="맨 위로">▲</a>
<script src="main.js"></script>
</body>
</html>
'''
    open(f'{OUT}/{fname}','w',encoding='utf8').write(html)

def sub(eyebrow,title,crumb):
    return f'<section class="subhero"><div class="container"><p class="eyebrow">{eyebrow}</p><h1>{title}</h1><p class="crumb">HOME &gt; {crumb}</p></div></section>'

FORM='''<form class="form" id="form" action="send_mail.php" method="POST">
  <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
  <div class="row2"><label><span>회사/성함 <em>*</em></span><input name="name" required></label><label>연락처<input name="tel" placeholder="010-0000-0000"></label></div>
  <label><span>이메일 <em>*</em></span><input type="email" name="email" required></label>
  <label>문의 유형<select name="type"><option>프랜허브 도입 문의</option><option>이심월드 문의</option><option>SaaS·PaaS 구축 문의</option><option>개발 의뢰 · 견적</option><option>제휴 · 기타</option></select></label>
  <label><span>문의 내용 <em>*</em></span><textarea name="msg" rows="6" required placeholder="필요한 기능, 일정, 규모 등을 자유롭게 적어 주세요."></textarea></label>
  <label class="chk"><input type="checkbox" required> 개인정보 수집·이용에 동의합니다. (문의 응대 목적, 처리 후 파기)</label>
  <button class="btn primary" type="submit">문의 보내기</button>
  <p class="ok" id="ok" hidden></p>
</form>'''

# ---------- DATA (연혁/고객사/공지) ----------
from html import escape as E
HISTORY={
2026:[('2026.12','서비스','(SaaS) 프랜차이즈 운영, 이제 프랜허브에서 한 번에 — 프랜허브(FranHub) 런칭'),
 ('2026.01','서비스','(PaaS) 이심판매 시스템 이심월드(eSimWorld) 런칭'),
 ('2026.01','프로젝트','두산디지털이노베이션 디지털 Workplace(AD/O365/Email) 유지보수'),
 ('2026.01','프로젝트','두산디지털이노베이션 그룹포탈 정비 유지보수')],
2025:[('2025.02','인증·특허','통신판매업 신고 제2025-서울중랑-0379호'),
 ('2025.01','프로젝트','두산디지털이노베이션 디지털 Workplace(AD/O365/Email) 유지보수'),
 ('2025.01','프로젝트','두산디지털이노베이션 그룹포탈 정비 유지보수')],
2024:[('2024.05','회사','본점 이전 (서울 노원구 → 서울 중랑구 동일로157길)'),
 ('2024.01','프로젝트','두산디지털이노베이션 디지털 Workplace(AD/O365/Email) 유지보수'),
 ('2024.01','프로젝트','두산디지털이노베이션 그룹포탈 정비 유지보수')],
2023:[('2023.03','인증·특허','벤처기업 확인 (혁신성장유형)'),
 ('2023.01','프로젝트','두산디지털이노베이션 디지털 Workplace(AD/O365/Email) 유지보수'),
 ('2023.01','프로젝트','두산디지털이노베이션 그룹포탈 정비 유지보수'),
 ('2023.01','프로젝트','두산공작기계(DN솔루션즈) 전자결재 모바일 유지보수'),
 ('2023.01','프로젝트','Hyper K 금융사 사이트 구축 및 운영')],
2022:[('2022.08','프로젝트','신한EZ손해보험 SFA(교차판매 설계사용) 구축'),
 ('2022.08','프로젝트','두산 IT시스템 물리분리 구축 – HDI 모바일포탈'),
 ('2022.05','프로젝트','DMT IT PAI 전사포탈·결재 모바일 서비스 구축'),
 ('2022.01','인증·특허','창업기업 확인 (중소벤처기업부)'),
 ('2022.01','프로젝트','두산 디지털Workplace(두산연락처) 및 그룹포탈 정비 유지보수'),
 ('2022.01','프로젝트','두산공작기계 전자결재 모바일 서비스 유지보수'),
 ('2022.01','프로젝트','두산그룹 모바일앱 통합 유지보수')],
2021:[('2021.08','인증·특허','특허 취득 제10-1635103호 「다이나믹한 이미지 효과 구현 장치 및 방법」 (삼성전자 기술나눔)'),
 ('2021.07','인증·특허','산업통상자원부–삼성전자 기술나눔 사업 참여, 개방특허 양수 계약 체결'),
 ('2021.06','회사','관계사 케이데이터솔루션(주) 설립'),
 ('2021.01','프로젝트','IBL ERP 유지보수'),
 ('2021.01','프로젝트','스테이커스 자사 쇼핑몰 플랫폼 구축 및 운영')],
2020:[('2020.03','프로젝트',"NH투자증권 브랜드체험공간 '문화다방' 캠페인사이트 구축"),
 ('2020.02','프로젝트','아이비엘 ERP 시스템 유지운영'),
 ('2020.01','프로젝트','미트박스 앱 운영 및 수정')],
2019:[('2019.02','프로젝트','우머나이저(Womanizer) 쇼핑몰 및 시스템 구축'),
 ('2019.01','프로젝트','(주)아이비엘 쇼핑몰 ERP 시스템 구축')],
2018:[('2018.01','프로젝트','두산그룹 지문·안면인식 적용 프로젝트 구축')],
2017:[('2017.10','회사','디앤디컴즈 주식회사 설립 (개인사업자 얼리라운지에서 법인 전환)'),
 ('2017.01','프로젝트','두산그룹 모바일 통합 유지보수'),
 ('2017.01','프로젝트','두산공작기계 모바일 포탈 및 모바일 결제 구축')],
}
CLIENTS=['두산디지털이노베이션','DN솔루션즈 (구 두산공작기계)','신한EZ손해보험','NH투자증권','아이비엘(IBL)','그린쉘프 (Womanizer)','스테이커스','미트박스','Hyper K','서울상공회의소 노원구상공회']
PARTNERS=['코스모스소프트','케이에스아이디어']
# 공지: (년-월, 분류, 제목, 본문) — 연혁 기반, 최신순
NOTICES=[
('2026-12','서비스','[프랜허브] SaaS 프랜차이즈 운영 플랫폼 프랜허브(FranHub) 런칭','프랜차이즈 운영, 이제 프랜허브에서 한 번에. 홈페이지, 가맹 계약, 발주, 정산, SV 점검까지 하나의 계정으로 관리하는 구독형 플랫폼 프랜허브를 런칭했습니다. 도입 문의는 견적 및 상담요청으로 남겨 주세요.'),
('2026-12','회사','디앤디컴즈 홈페이지가 새롭게 오픈했습니다','프랜허브, 이심월드를 비롯한 서비스와 회사 소식을 한눈에 확인하실 수 있도록 홈페이지를 새롭게 열었습니다. 앞으로 서비스 소식과 안내를 이곳에서 전해 드리겠습니다.'),
('2026-01','서비스','[이심월드] PaaS 이심판매 시스템 이심월드(eSimWorld) 런칭','이심판매 시스템 이심월드(eSimWorld)를 런칭했습니다. 서비스 이용은 esimworld.kr에서 확인하실 수 있습니다.'),
('2026-01','프로젝트','두산디지털이노베이션 디지털 Workplace · 그룹포탈 유지보수 수행 (2026)','두산디지털이노베이션의 디지털 Workplace(AD/O365/Email) 유지보수와 그룹포탈 정비 유지보수를 수행하고 있습니다.'),
('2025-02','인증·특허','통신판매업 신고 완료 (제2025-서울중랑-0379호)','통신판매업 신고를 마쳤습니다. (제2025-서울중랑-0379호)'),
('2025-01','프로젝트','두산디지털이노베이션 디지털 Workplace · 그룹포탈 유지보수 수행 (2025)','두산디지털이노베이션의 디지털 Workplace(AD/O365/Email) 유지보수와 그룹포탈 정비 유지보수를 수행했습니다.'),
('2024-05','회사','본점 이전 안내','본점을 서울 노원구에서 서울 중랑구 동일로157길로 이전했습니다. 현재 주소는 서울특별시 중랑구 동일로157길 19, 기영빌딩 3층 310호입니다.'),
('2024-01','프로젝트','두산디지털이노베이션 디지털 Workplace · 그룹포탈 유지보수 수행 (2024)','두산디지털이노베이션의 디지털 Workplace(AD/O365/Email) 유지보수와 그룹포탈 정비 유지보수를 수행했습니다.'),
('2023-03','인증·특허','벤처기업 확인 (혁신성장유형)','벤처기업(혁신성장유형) 확인을 받았습니다.'),
('2023-01','프로젝트','Hyper K 금융사 사이트 구축 및 운영','Hyper K 금융사 사이트를 구축하고 운영을 시작했습니다.'),
('2023-01','프로젝트','두산공작기계(DN솔루션즈) 전자결재 모바일 유지보수','두산공작기계(DN솔루션즈)의 전자결재 모바일 서비스 유지보수를 수행했습니다.'),
('2023-01','프로젝트','두산디지털이노베이션 디지털 Workplace · 그룹포탈 유지보수 수행 (2023)','두산디지털이노베이션의 디지털 Workplace(AD/O365/Email) 유지보수와 그룹포탈 정비 유지보수를 수행했습니다.'),
('2022-08','프로젝트','신한EZ손해보험 SFA(교차판매 설계사용) 구축','신한EZ손해보험의 SFA(교차판매 설계사용) 시스템을 구축했습니다.'),
('2022-08','프로젝트','두산 IT시스템 물리분리 구축 – HDI 모바일포탈','두산 IT시스템 물리분리 구축 사업의 일환으로 HDI 모바일포탈을 구축했습니다.'),
('2022-05','프로젝트','DMT IT PAI 전사포탈 · 결재 모바일 서비스 구축','DMT IT PAI 전사포탈과 결재 모바일 서비스를 구축했습니다.'),
('2022-01','인증·특허','창업기업 확인 (중소벤처기업부)','중소벤처기업부 창업기업 확인을 받았습니다.'),
('2022-01','프로젝트','두산그룹 포탈 · 모바일 유지보수 수행 (2022)','두산 디지털Workplace(두산연락처) 및 그룹포탈 정비, 두산공작기계 전자결재 모바일 서비스, 두산그룹 모바일앱 통합 유지보수를 수행했습니다.'),
('2021-08','인증·특허','특허 취득 제10-1635103호 「다이나믹한 이미지 효과 구현 장치 및 방법」','삼성전자 기술나눔을 통해 특허 제10-1635103호 「다이나믹한 이미지 효과 구현 장치 및 방법」을 취득했습니다.'),
('2021-07','인증·특허','산업통상자원부–삼성전자 기술나눔 사업 참여, 개방특허 양수 계약 체결','산업통상자원부와 삼성전자의 기술나눔 사업에 참여하여 개방특허 양수 계약을 체결했습니다.'),
('2021-06','회사','관계사 케이데이터솔루션(주) 설립','관계사 케이데이터솔루션 주식회사를 설립했습니다.'),
('2021-01','프로젝트','스테이커스 자사 쇼핑몰 플랫폼 구축 및 운영','스테이커스의 자사 쇼핑몰 플랫폼을 구축하고 운영을 시작했습니다.'),
('2021-01','프로젝트','IBL ERP 유지보수','IBL ERP 유지보수를 수행했습니다.'),
('2020-03','프로젝트',"NH투자증권 브랜드체험공간 '문화다방' 캠페인사이트 구축","NH투자증권 브랜드체험공간 '문화다방' 캠페인사이트를 구축했습니다."),
('2020-02','프로젝트','아이비엘 ERP 시스템 유지운영','아이비엘 ERP 시스템의 유지운영을 수행했습니다.'),
('2020-01','프로젝트','미트박스 앱 운영 및 수정','미트박스 앱의 운영 및 수정 업무를 수행했습니다.'),
('2019-02','프로젝트','우머나이저(Womanizer) 쇼핑몰 및 시스템 구축','우머나이저(Womanizer) 쇼핑몰과 시스템을 구축했습니다.'),
('2019-01','프로젝트','(주)아이비엘 쇼핑몰 ERP 시스템 구축','(주)아이비엘의 쇼핑몰 ERP 시스템을 구축했습니다.'),
('2018-01','프로젝트','두산그룹 지문 · 안면인식 적용 프로젝트 구축','두산그룹 지문·안면인식 적용 프로젝트를 구축했습니다.'),
('2017-10','회사','디앤디컴즈 주식회사 설립','개인사업자 얼리라운지에서 법인으로 전환하여 2017년 10월 19일 디앤디컴즈 주식회사를 설립했습니다.'),
('2017-01','프로젝트','두산공작기계 모바일 포탈 및 모바일 결제 구축','두산공작기계 모바일 포탈과 모바일 결제를 구축했습니다.'),
('2017-01','프로젝트','두산그룹 모바일 통합 유지보수','두산그룹 모바일 통합 유지보수를 수행했습니다.'),
]
CATS=['서비스','프로젝트','인증·특허','회사']
def notice_li(n,open_=False):
    d,c,t,b=n
    return f'<li data-c="{c}"><span class="bt c-{CATS.index(c)}">{c}</span><details><summary>{E(t)}</summary><p>{E(b)}</p></details><time>{d}</time></li>'
HOME_NOTICES='<ul class="board">'+''.join(f'<li><span class="bt c-{CATS.index(c)}">{c}</span><a href="support.html#notice">{E(t)}</a><time>{d}</time></li>' for d,c,t,b in NOTICES[:5])+'</ul>'
NOTICE_SECTION=f'''<section class="section" id="notice">
  <div class="container">
    <div class="head reveal"><p class="eyebrow">NOTICE</p><h2>공지사항</h2><p class="note">총 {len(NOTICES)}건 · 제목을 누르면 내용이 펼쳐집니다.</p></div>
    <div class="filters" id="nfilters"><button class="on" data-f="all">전체</button>{''.join(f'<button data-f="{c}">{c}</button>' for c in CATS)}<button class="exp" id="expand">전체 펼치기</button></div>
    <ul class="board big" id="notices">{''.join(notice_li(n) for n in NOTICES)}</ul>
  </div>
</section>'''
def hist_html():
    out=''
    for y in sorted(HISTORY,reverse=True):
        items=''.join(f'<li><time>{d[5:]}</time><span class="bt c-{CATS.index(c)}">{c}</span><p>{E(t)}</p></li>' for d,c,t in HISTORY[y])
        out+=f'<div class="yr reveal"><h3>{y}</h3><ul>{items}</ul></div>'
    return out
HIST_SECTION=f'''<section class="section tint" id="history">
  <div class="container">
    <div class="head reveal"><p class="eyebrow">HISTORY</p><h2>회사연혁</h2><p class="note">2017년 10월 19일 법인 설립(개인사업자 얼리라운지에서 전환) 이후의 주요 이력입니다.</p></div>
    <div class="hist">{hist_html()}</div>
  </div>
</section>'''
CLIENT_SECTION=f'''<section class="section" id="clients">
  <div class="container">
    <div class="head reveal"><p class="eyebrow">CLIENTS</p><h2>고객사</h2></div>
    <h3 class="sh">주요 고객사 <small>(2017~)</small></h3>
    <ul class="cl reveal">{''.join(f'<li>{E(c)}</li>' for c in CLIENTS)}</ul>
    <h3 class="sh">협력사</h3>
    <ul class="cl pt reveal">{''.join(f'<li>{E(c)}</li>' for c in PARTNERS)}</ul>
    <h3 class="sh">인증 · 지식재산</h3>
    <div class="certs reveal">
      <div><b>특허</b><span>제10-1635103호 「다이나믹한 이미지 효과 구현 장치 및 방법」 (2021.08)</span></div>
      <div><b>창업기업 확인</b><span>중소벤처기업부 (2022.01)</span></div>
      <div><b>벤처기업 확인</b><span>혁신성장유형 (2023.03)</span></div>
      <div><b>통신판매업 신고</b><span>제2025-서울중랑-0379호 (2025.02)</span></div>
    </div>
  </div>
</section>'''

# ---------- HOME ----------
home=f'''
<section class="hero" id="hero">
  <h1 class="sr">디앤디컴즈 D&amp;D COMMS – 프랜허브, 이심월드, SaaS·PaaS 서비스 기업</h1>
  <div class="slides">
    <div class="slide on s1"><div class="container sl">
      <div class="txt"><p class="eyebrow">FRANCHISE PLATFORM · SaaS / PaaS</p><h2>프랜차이즈 운영,<br><em>이제 한 번에.</em></h2><p>홈페이지, 가맹 계약, 발주, 정산, SV 점검까지<br>하나의 계정으로 관리하는 구독형 올인원 플랫폼 <b>프랜허브</b></p><a class="btn primary" href="products.html#franhub">자세히 보기</a></div>
      <div class="vis"><div class="mock"><div class="mh"><i></i><i></i><i></i><span>FranHub</span></div><div class="kpi"><div><small>이번 달 발주</small><b>128건</b></div><div><small>정산 대기</small><b>7곳</b></div><div><small>개선 조치</small><b>3건</b></div></div><div class="bars"><i style="height:40%"></i><i style="height:65%"></i><i style="height:50%"></i><i style="height:82%"></i><i style="height:60%"></i><i style="height:95%"></i></div><p class="cap">화면 예시이며 가상의 데이터입니다.</p></div></div>
    </div></div>
    <div class="slide s2"><div class="container sl">
      <div class="txt"><p class="eyebrow">GLOBAL eSIM SERVICE</p><h2>전세계 어디서나<br><em>끊김없는 eSIM.</em></h2><p>유심 교체 없이 간편하게 개통하는<br>글로벌 해외 데이터 서비스 <b>이심월드</b></p><a class="btn primary" href="products.html#esim">자세히 보기</a></div>
      <div class="vis"><div class="globe"><span></span><span></span><span></span><b>eSIM</b></div></div>
    </div></div>
    <div class="slide s3"><div class="container sl">
      <div class="txt"><p class="eyebrow">SaaS · PaaS · CUSTOM DEVELOPMENT</p><h2>비즈니스에 맞는<br><em>소프트웨어를 함께.</em></h2><p>기획부터 개발, 클라우드 운영까지<br>서비스를 만들고 책임지고 운영합니다.</p><a class="btn primary" href="products.html#custom">자세히 보기</a></div>
      <div class="vis"><div class="stack"><i>SaaS</i><i>PaaS</i><i>API</i><i>CLOUD</i></div></div>
    </div></div>
  </div>
  <button class="arr prev" aria-label="이전">‹</button><button class="arr next" aria-label="다음">›</button>
  <div class="dots"><i class="on"></i><i></i><i></i></div>
</section>

<section class="section">
  <div class="container">
    <div class="head c reveal"><p class="eyebrow">BUSINESS AREAS</p><h2>사업분야</h2><p class="sub">프랜차이즈 운영 플랫폼부터 글로벌 eSIM, 맞춤 개발까지 디앤디컴즈의 사업입니다.</p></div>
    <div class="sol">
      <a class="scard reveal" href="products.html#franhub"><span class="tg">SaaS · PaaS</span><h3>프랜허브</h3><p>프랜차이즈 본사·가맹점 통합 운영 플랫폼</p><b>VIEW MORE →</b></a>
      <a class="scard reveal" href="products.html#esim"><span class="tg">GLOBAL eSIM</span><h3>이심월드</h3><p>전 세계 어디서나 끊김없이 쓰는 글로벌 데이터 eSIM 서비스</p><b>VIEW MORE →</b></a>
      <a class="scard reveal" href="products.html#suite"><span class="tg">SaaS · COMING SOON</span><h3>SaaS 서비스 모음</h3><p>창업부터 성장까지, 작고 선명한 B2B 서비스를 차례로 선보입니다</p><b>VIEW MORE →</b></a>
      <a class="scard reveal" href="products.html#custom"><span class="tg">CUSTOM</span><h3>맞춤 개발 · 운영</h3><p>웹·앱·시스템 개발과 클라우드 운영</p><b>VIEW MORE →</b></a>
    </div>
  </div>
</section>

<section class="section tint">
  <div class="container">
    <div class="head c reveal"><p class="eyebrow">OUR COMPETITIVENESS</p><h2>고객사의 성공 비즈니스를 약속드립니다</h2></div>
    <div class="comp">
      <div class="cp reveal"><span>01</span><h3>고객 중심 파트너</h3><p>현장의 업무를 이해하고, 실제로 쓰이는 기능부터 만듭니다.</p></div>
      <div class="cp reveal"><span>02</span><h3>자체 개발 솔루션</h3><p>플랫폼과 서비스를 직접 개발·운영하며 빠르게 개선합니다.</p></div>
      <div class="cp reveal"><span>03</span><h3>원스톱 서비스</h3><p>도입 상담부터 세팅, 운영, 사후 지원까지 한 곳에서 책임집니다.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container two">
    <div class="reveal">
      <div class="head"><p class="eyebrow">D&amp;D COMMS NEWS</p><h2>공지사항</h2></div>
      {HOME_NOTICES}
      <a href="support.html#notice" class="more">더보기 +</a>
    </div>
    <div class="cta-box reveal">
      <p class="eyebrow">CONTACT</p><h3>견적 및 상담요청</h3>
      <p>도입 상담, 견적, 제휴 문의를 남겨 주세요.<br>담당자가 확인 후 연락드립니다.</p>
      <ul><li><b>TEL</b> 070-8279-4231</li><li><b>MAIL</b> jason@dndcomms.co.kr</li><li><b>TIME</b> 평일 09:00 – 18:00</li></ul>
      <a class="btn primary" href="support.html#inquiry">상담 요청하기</a>
    </div>
  </div>
</section>
'''
page('index.html','디앤디컴즈 | D&D COMMS – 프랜허브 · 이심월드 · SaaS/PaaS','디앤디컴즈는 프랜차이즈 운영 플랫폼 프랜허브, 글로벌 eSIM 서비스 이심월드, SaaS·PaaS와 맞춤 개발을 제공하는 IT 기업입니다.',home,'home')

# ---------- PRODUCTS ----------
feats=[('🌐','브랜드 홈페이지','브랜드 소개, 매장 찾기, 가맹 문의 접수, 소식을 검색에 잘 잡히는 형태로 제공합니다.'),('📝','가맹 계약 파이프라인','문의에서 상담, 계약, 교육, 오픈까지 단계별로 관리하고 계약 만료를 놓치지 않습니다.'),('👥','가맹점 · 계정 관리','본사와 가맹점의 역할별 권한, 매장 정보와 영업시간, 계정 발급을 한곳에서 관리합니다.'),('📦','발주 · 물류','품목표와 단가를 본사가 정하고, 발주부터 출고, 입고 확인, 차이 확인까지 이어집니다.'),('💳','매출 · 정산','매장 매출 입력과 본사 확인, 로열티·광고분담금 정산서, 납부와 미수금을 다룹니다.'),('📢','공지 · 교육','전체 또는 선택한 매장에 공지와 교육 자료를 보내고 확인 여부를 봅니다.'),('✅','SV 점검 · 개선 조치','점검표로 매장을 점검하고 부적합 항목은 개선 조치로 이어 처리·확인합니다.'),('🧾','감사 로그','누가 언제 무엇을 바꿨는지 남겨 정산과 분쟁에 대비합니다.')]
fh=''.join(f'<div class="fc reveal"><i>{a}</i><h3>{b}</h3><p>{c}</p></div>' for a,b,c in feats)
products=sub('BUSINESS AREAS','사업분야','사업분야')+f'''
<section class="section" id="franhub">
  <div class="container">
    <div class="prow">
      <div class="reveal"><span class="tg">SaaS · PaaS</span><h2>프랜허브 <small>FranHub</small></h2><p class="big">프랜차이즈 운영, 이제 프랜허브에서 한 번에.</p><p>홈페이지, 가맹 계약, 발주, 정산, SV 점검까지 하나의 계정으로. 가맹점 10~50개 본사를 위한 구독형 올인원 운영 플랫폼입니다. 설치 없이 브라우저로 휴대폰·태블릿·PC에서 사용하고, 본사와 가맹점이 같은 데이터를 함께 봅니다. 가입 후 30일 체험과 무료 요금제를 제공합니다.</p><a class="btn primary" href="https://franhub.kr" target="_blank" rel="noopener">franhub.kr 바로가기</a> <a class="btn line" href="support.html#inquiry">도입 문의</a></div>
      <div class="reveal flow"><div><b>본사</b><span>품목·단가·점검표·정산 규칙, 공지</span></div><i>↓</i><div><b>가맹점</b><span>발주 · 입고 확인 · 매출 입력 · 개선 조치</span></div><i>↓</i><div><b>정산 · 기록</b><span>정산서 생성, 모든 변경은 감사 로그</span></div></div>
    </div>
    <h3 class="sh">주요 기능</h3>
    <div class="fgrid">{fh}</div>
    <h3 class="sh">요금제 (가맹점 수 기준)</h3>
    <div class="plans">
      <div class="plan reveal"><h4>스타터</h4><p>가맹점 10개까지</p><b>도입 상담 후 안내</b></div>
      <div class="plan hot reveal"><em>추천</em><h4>그로스</h4><p>가맹점 30개까지</p><b>도입 상담 후 안내</b></div>
      <div class="plan reveal"><h4>프로</h4><p>가맹점 50개까지</p><b>도입 상담 후 안내</b></div>
    </div>
    <p class="note">※ 요금과 세부 조건은 프랜허브 공식 사이트 및 상담 시 안내를 기준으로 합니다.</p>
  </div>
</section>

<section class="section tint" id="esim">
  <div class="container prow">
    <div class="reveal"><span class="tg">GLOBAL eSIM</span><h2>이심월드 <small>eSIM World</small></h2><p class="big">전세계 어디서나 끊김없는 eSIM.</p><p>유심을 교체할 필요 없이 QR 코드로 간편하게 개통하는 글로벌 해외 데이터 eSIM 서비스입니다. 여행·출장 전 미리 준비하고, 현지에 도착하면 바로 연결하세요.</p><ul class="check"><li>전 세계 다양한 국가·지역 커버리지</li><li>QR 코드 간편 개통, 유심 교체 불필요</li><li>기존 번호 유지 · 데이터 전용 이용</li></ul><a class="btn primary" href="https://esimworld.kr" target="_blank" rel="noopener">esimworld.kr 바로가기</a></div>
    <div class="reveal vis2"><div class="globe light"><span></span><span></span><span></span><b>eSIM</b></div></div>
  </div>
</section>

<section class="section tint" id="suite">
  <div class="container">
    <div class="head c reveal"><span class="tg">SaaS · COMING SOON</span><h2>SaaS 서비스 모음</h2><p class="sub">프랜허브에 이어, 사업을 하며 마주치는 일을 덜어 주는 작은 서비스들을 하나씩 선보입니다.</p></div>
    <div class="fgrid g3">
      <div class="fc reveal"><i>🧩</i><h3>서비스마다 독립된 브랜드</h3><p>각 서비스는 고유한 이름과 컨셉으로 출시되어, 필요한 것만 골라 부담 없이 시작할 수 있습니다.</p></div>
      <div class="fc reveal"><i>🧭</i><h3>창업에서 성장까지</h3><p>창업, 브랜딩, 마케팅, 영업, 운영, 재무·세무, 인사 등 기업 활동 전반의 업무를 다룹니다. (모두 기업 대상)</p></div>
      <div class="fc reveal"><i>🔗</i><h3>함께 쓰면 더 편하게</h3><p>서비스들은 같은 기반 위에서 만들어져, 여러 서비스를 함께 써도 일관된 방식으로 이용할 수 있습니다.</p></div>
    </div>
    <h3 class="sh">준비 중인 서비스</h3>
    <div class="fgrid g3">
      <div class="fc reveal"><span class="tg">준비 중</span><h3>소상공인 스탬프 · 쿠폰</h3><p>포스 장비 없이 QR로 시작하는 단골 적립과 쿠폰 서비스</p></div>
      <div class="fc reveal"><span class="tg">준비 중</span><h3>학원 · 공부방 관리</h3><p>반, 수강생, 출결, 수강료 납부와 미납을 한 화면에서 관리</p></div>
      <div class="fc reveal"><span class="tg">준비 중</span><h3>근태 · 연차 관리</h3><p>출퇴근 기록, 휴가 신청·승인, 연차 잔여 계산</p></div>
      <div class="fc reveal"><span class="tg">준비 중</span><h3>개인사업자 장부</h3><p>매출·매입 장부를 쉽게</p></div>
      <div class="fc reveal"><span class="tg">준비 중</span><h3>견적 · 청구 관리</h3><p>한국식 양식의 견적서·거래명세서·청구서를 만들고, 발송부터 수주·입금까지 관리</p></div>
      <div class="fc reveal"><span class="tg">준비 중</span><h3>스튜디오 예약 · 회원권</h3><p>요가·필라테스·PT 스튜디오의 횟수제·기간제 회원권과 수업 예약을 한 화면에서 관리</p></div>
    </div>
    <p class="note">※ 위 서비스는 모두 준비 중이며, 서비스 이름과 기능, 요금, 출시 일정은 확정되는 대로 안내합니다.</p>
    <h3 class="sh">모든 서비스가 공유하는 기반</h3>
    <div class="fgrid">
      <div class="fc reveal"><i>🔒</i><h3>고객사별 데이터 분리</h3><p>고객사마다 데이터를 나누어 보관합니다.</p></div>
      <div class="fc reveal"><i>💬</i><h3>카카오 알림톡</h3><p>고객에게 보내는 안내를 알림톡으로 발송합니다.</p></div>
      <div class="fc reveal"><i>💳</i><h3>카드 정기결제</h3><p>구독형 서비스를 카드 정기결제로 이용합니다.</p></div>
      <div class="fc reveal"><i>🧾</i><h3>변경 기록</h3><p>누가 언제 무엇을 바꿨는지 기록으로 남깁니다.</p></div>
    </div>
    
    <div class="cta-band reveal"><div><h3>출시 소식이 궁금하신가요?</h3><p>관심 있는 서비스나 필요한 기능을 남겨 주시면 참고하겠습니다.</p></div><a class="btn primary" href="support.html#inquiry">문의 남기기</a></div>
  </div>
</section>

<section class="section" id="custom">
  <div class="container">
    <div class="head c reveal"><span class="tg">SaaS · PaaS · CUSTOM</span><h2>SaaS · PaaS 구축 및 맞춤 개발</h2><p class="sub">자체 서비스 운영 경험을 바탕으로 고객사의 플랫폼을 함께 만듭니다.</p></div>
    <div class="fgrid g3">
      <div class="fc reveal"><i>☁️</i><h3>SaaS 구축</h3><p>구독형 소프트웨어 서비스의 기획, 개발, 결제·계정 체계까지 구축합니다.</p></div>
      <div class="fc reveal"><i>🧩</i><h3>PaaS · 전용 인스턴스</h3><p>고객사 전용 환경과 API 기반 플랫폼을 구축하고 운영합니다.</p></div>
      <div class="fc reveal"><i>🛠️</i><h3>웹 · 앱 · 시스템 개발</h3><p>웹 서비스, 모바일 앱, 업무 시스템을 맞춤 개발하고 유지보수합니다.</p></div>
    </div>
    <div class="cta-band reveal"><div><h3>만들고 싶은 서비스가 있으신가요?</h3><p>아이디어 단계도 괜찮습니다. 먼저 이야기해 보세요.</p></div><a class="btn primary" href="support.html#inquiry">견적 및 상담요청</a></div>
  </div>
</section>
'''
page('products.html','사업분야 | 디앤디컴즈','프랜차이즈 운영 플랫폼 프랜허브, 글로벌 eSIM 이심월드, SaaS 서비스 모음, SaaS·PaaS 구축 및 맞춤 개발',products)

# ---------- ABOUT ----------
about=sub('ABOUT US','회사소개','회사소개')+f'''
<section class="section" id="intro">
  <div class="container two">
    <div class="reveal"><p class="eyebrow">COMPANY</p><h2>기술로 연결하고,<br>가치로 완성합니다</h2></div>
    <div class="reveal"><p class="lead2">디앤디컴즈는 2017년 설립 이래 SaaS·PaaS 서비스와 맞춤 소프트웨어를 개발·운영하는 IT 기업입니다. 프랜차이즈 운영 플랫폼 <b>프랜허브</b>와 글로벌 eSIM 서비스 <b>이심월드</b>를 직접 만들어 운영하며, 그 경험을 고객사의 서비스 구축에 담아냅니다.</p>
      <ul class="values"><li><b>Quality</b><span>검증된 프로세스와 코드 품질 관리</span></li><li><b>Communication</b><span>투명한 일정·진행 공유</span></li><li><b>Partnership</b><span>오픈 이후까지 책임지는 운영 지원</span></li></ul>
      <table class="info-t"><tr><th>상호</th><td>디앤디컴즈 주식회사 (D&amp;D COMMS Co., Ltd.)</td></tr><tr><th>대표자</th><td>구자현</td></tr><tr><th>설립일</th><td>2017년 10월 19일 (개인사업자 얼리라운지에서 법인 전환)</td></tr><tr><th>사업분야</th><td>소프트웨어 개발, 컴퓨터시스템 통합 자문 및 구축, 전자상거래</td></tr><tr><th>사업자등록번호</th><td>572-86-00829</td></tr><tr><th>주소</th><td>{ADDR}</td></tr><tr><th>대표 전화</th><td>070-8279-4231</td></tr><tr><th>이메일</th><td>jason@dndcomms.co.kr</td></tr></table>
    </div>
  </div>
</section>

{HIST_SECTION}

{CLIENT_SECTION}

<section class="section tint" id="careers">
  <div class="container two">
    <div class="reveal"><p class="eyebrow">CAREERS</p><h2>인재채용</h2><p class="lead2">디앤디컴즈와 함께 서비스를 만들어 갈 분을 기다립니다. 웹·서버 개발, 기획, 디자인 등 함께하고 싶은 분야와 간단한 이력을 이메일로 보내 주세요.</p></div>
    <div class="reveal cta-box light"><h3>입사 지원 · 문의</h3><p>현재 공개된 채용 공고는 없습니다. (공고 등록 시 이곳에 안내합니다.)</p><ul><li><b>MAIL</b> jason@dndcomms.co.kr</li></ul><a class="btn primary" href="mailto:jason@dndcomms.co.kr?subject=[입사지원]">이메일로 지원하기</a></div>
  </div>
</section>

<section class="section" id="location">
  <div class="container">
    <div class="head reveal"><p class="eyebrow">LOCATION</p><h2>찾아오시는 길</h2></div>
    <div class="two">
      <div class="map reveal"><iframe title="디앤디컴즈 위치" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=%EC%84%9C%EC%9A%B8%20%EC%A4%91%EB%9E%91%EA%B5%AC%20%EB%8F%99%EC%9D%BC%EB%A1%9C157%EA%B8%B8%2019&amp;hl=ko&amp;z=16&amp;output=embed"></iframe></div>
      <div class="reveal"><table class="info-t"><tr><th>주소</th><td>{ADDR}</td></tr><tr><th>전화</th><td>070-8279-4231</td></tr><tr><th>이메일</th><td>jason@dndcomms.co.kr</td></tr><tr><th>운영시간</th><td>평일 09:00 – 18:00</td></tr></table>
      <p class="maplinks"><a target="_blank" rel="noopener" href="https://map.naver.com/p/search/%EC%84%9C%EC%9A%B8%20%EC%A4%91%EB%9E%91%EA%B5%AC%20%EB%8F%99%EC%9D%BC%EB%A1%9C157%EA%B8%B8%2019">네이버지도 →</a><a target="_blank" rel="noopener" href="https://map.kakao.com/?q=%EC%84%9C%EC%9A%B8%20%EC%A4%91%EB%9E%91%EA%B5%AC%20%EB%8F%99%EC%9D%BC%EB%A1%9C157%EA%B8%B8%2019">카카오맵 →</a></p></div>
    </div>
  </div>
</section>
'''
page('about.html','회사소개 | 디앤디컴즈','디앤디컴즈는 2017년 설립된 소프트웨어 개발·시스템 통합·전자상거래 IT 기업입니다. 회사 소개, 연혁, 고객사, 인재채용, 서울 중랑구 찾아오시는 길을 안내합니다.',about)

# ---------- SUPPORT ----------
support=sub('SUPPORT','고객지원','고객지원')+f'''
{NOTICE_SECTION}

<section class="section tint" id="inquiry">
  <div class="container two">
    <div class="reveal"><p class="eyebrow">INQUIRY</p><h2>견적 및 상담요청</h2><p class="lead2">도입 상담, 견적, 제휴 등 무엇이든 남겨 주세요. 담당자가 확인 후 영업일 기준 1~2일 내에 연락드립니다.</p>
      <ul class="cinfo"><li><b>TEL</b>070-8279-4231</li><li><b>MAIL</b>jason@dndcomms.co.kr</li><li><b>TIME</b>평일 09:00 – 18:00 (주말·공휴일 휴무)</li><li><b>ADDR</b>{ADDR}</li></ul></div>
    <div class="reveal">{FORM}</div>
  </div>
</section>
'''
page('support.html','고객지원 | 디앤디컴즈','디앤디컴즈 공지사항과 견적·도입 상담 문의. 프랜허브, 이심월드, SaaS·PaaS 및 맞춤 소프트웨어 개발 상담을 평일 09:00–18:00에 받습니다.',support)
import datetime
today=datetime.date.today().isoformat()
pages=[('/',1.0,'weekly'),('/products.html',0.9,'monthly'),('/about.html',0.7,'monthly'),('/support.html',0.7,'weekly')]
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod><changefreq>{c}</changefreq><priority>{pr}</priority></url>\n' for u,pr,c in pages)+'</urlset>\n'
open(os.path.join(OUT,'sitemap.xml'),'w').write(sm)
open(os.path.join(OUT,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\nDisallow: /send_mail.php\nDisallow: /deploy/\n\nSitemap: {SITE}/sitemap.xml\n')
print('ok')
