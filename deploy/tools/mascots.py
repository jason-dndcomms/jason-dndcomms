# 서비스별 캐릭터(SVG). 몸통 색은 서비스 색상(hue), 귀/머리 장식과 소품이 서비스마다 다르다.
INK='#2b2350'
def _ears(kind,h):
    c=f'hsl({h} 80% 62%)'
    if kind==0: return f'<path d="M52 70 L58 36 L82 58Z" fill="{c}"/><path d="M148 70 L142 36 L118 58Z" fill="{c}"/>'  # cat
    if kind==1: return f'<circle cx="56" cy="62" r="17" fill="{c}"/><circle cx="144" cy="62" r="17" fill="{c}"/>'  # bear
    if kind==2: return f'<rect x="62" y="22" width="18" height="46" rx="9" fill="{c}"/><rect x="120" y="22" width="18" height="46" rx="9" fill="{c}"/>'  # bunny
    if kind==3: return f'<path d="M100 60 V34" stroke="{c}" stroke-width="5" stroke-linecap="round"/><circle cx="100" cy="30" r="8" fill="#ffd45e"/>'  # antenna
    if kind==4: return f'<path d="M100 62 C100 44 88 36 76 38 C78 52 88 60 100 62Z M100 62 C100 44 112 36 124 38 C122 52 112 60 100 62Z" fill="#5fd38d"/>'  # sprout
    return ''
PROPS={
'franhub':'<rect x="0" y="16" width="46" height="30" rx="3" fill="#fff"/><path d="M-3 16 L6 2 H40 L49 16Z" fill="#ff7a59"/><rect x="18" y="26" width="12" height="20" rx="2" fill="#6fa0ff"/>',
'esim':'<circle cx="24" cy="26" r="22" fill="#4fb3ff"/><path d="M6 20 Q16 12 24 22 T42 18 M8 34 Q20 30 28 38" stroke="#7be0a4" stroke-width="5" fill="none" stroke-linecap="round"/><rect x="30" y="-4" width="20" height="26" rx="4" fill="#fff" stroke="%s" stroke-width="2.5"/>'%INK,
'ledger':'<rect x="2" y="2" width="42" height="48" rx="5" fill="#fff"/><path d="M10 16 H36 M10 26 H36 M10 36 H28" stroke="#9aa8d6" stroke-width="3" stroke-linecap="round"/><circle cx="40" cy="44" r="11" fill="#ffd45e" stroke="#e0a800" stroke-width="2.5"/><text x="40" y="49" font-size="13" font-weight="700" text-anchor="middle" fill="#a87400">₩</text>',
'academy':'<path d="M100 24 L152 44 L100 62 L48 44Z" fill="#2b2350" transform="translate(-100 4) translate(100 0)"/>',
'attend':'<circle cx="26" cy="28" r="24" fill="#fff" stroke="%s" stroke-width="3"/><path d="M26 12 V28 L38 34" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="26" cy="28" r="2.5" fill="%s"/>'%(INK,INK,INK),
'quotes':'<rect x="2" y="0" width="38" height="50" rx="4" fill="#fff"/><path d="M9 12 H32 M9 22 H32 M9 32 H22" stroke="#9aa8d6" stroke-width="3" stroke-linecap="round"/><circle cx="36" cy="42" r="12" fill="#ff6f6f"/><path d="M30 42 l5 5 l8 -10" stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
'studio':'<rect x="0" y="22" width="10" height="22" rx="3" fill="%s"/><rect x="40" y="22" width="10" height="22" rx="3" fill="%s"/><rect x="8" y="30" width="34" height="6" rx="3" fill="#c9d1ee"/><rect x="-6" y="26" width="8" height="14" rx="3" fill="%s"/><rect x="48" y="26" width="8" height="14" rx="3" fill="%s"/>'%(INK,INK,INK,INK),
'stamp':'<path d="M0 8 H50 V20 a6 6 0 0 0 0 12 V44 H0 V32 a6 6 0 0 0 0 -12Z" fill="#ffd45e"/><path d="M25 14 l4 9 l9 1 l-7 6 l2 9 l-8 -5 l-8 5 l2 -9 l-7 -6 l9 -1Z" fill="#fff"/>',
'as':'<g transform="rotate(35 25 25)"><rect x="21" y="14" width="9" height="42" rx="4" fill="#c9d1ee"/><circle cx="25.5" cy="12" r="12" fill="#c9d1ee"/><rect x="21" y="-2" width="9" height="14" fill="%s"/></g>'%'#fff0',
'stock':'<path d="M2 14 L26 4 L50 14 V42 L26 52 L2 42Z" fill="#e9b872"/><path d="M2 14 L26 24 L50 14 M26 24 V52" stroke="#b98245" stroke-width="3" fill="none" stroke-linejoin="round"/><rect x="16" y="9" width="20" height="6" rx="2" fill="#fff8" transform="rotate(-24 26 12)"/>',
'crm':'<path d="M4 6 H46 a6 6 0 0 1 6 6 V32 a6 6 0 0 1 -6 6 H22 L10 50 V38 H4 a6 6 0 0 1 -6 -6 V12 a6 6 0 0 1 6 -6Z" fill="#fff" transform="translate(0 -2)"/><path d="M25 32 C10 22 16 10 25 18 C34 10 40 22 25 32Z" fill="#ff6f8f" transform="translate(0 -3)"/>',
'purchase':'<path d="M0 4 H10 L18 34 H44 L50 12 H12" stroke="%s" stroke-width="4" fill="#fff" stroke-linejoin="round" stroke-linecap="round"/><circle cx="22" cy="44" r="5" fill="%s"/><circle cx="40" cy="44" r="5" fill="%s"/>'%(INK,INK,INK),
'groupware':'<rect x="0" y="14" width="52" height="34" rx="6" fill="#b98245"/><rect x="17" y="6" width="18" height="12" rx="4" fill="none" stroke="#b98245" stroke-width="4"/><rect x="0" y="28" width="52" height="5" fill="#8d6234"/><rect x="22" y="25" width="8" height="11" rx="2" fill="#ffd45e"/>',
'carlog':'<path d="M2 32 L10 16 Q12 12 17 12 H35 Q40 12 43 16 L52 30 V40 H2Z" fill="#ff7a59"/><path d="M14 17 H24 V29 H8Z M28 17 H37 L46 29 H28Z" fill="#cfeeff"/><circle cx="14" cy="42" r="7" fill="%s"/><circle cx="40" cy="42" r="7" fill="%s"/><circle cx="14" cy="42" r="3" fill="#fff"/><circle cx="40" cy="42" r="3" fill="#fff"/>'%(INK,INK),
'safety':'<rect x="2" y="2" width="42" height="52" rx="5" fill="#fff"/><rect x="14" y="-4" width="18" height="10" rx="4" fill="#c9d1ee"/><path d="M9 18 l4 4 l7 -8 M9 33 l4 4 l7 -8" stroke="#34c77b" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M26 19 H38 M26 35 H38" stroke="#9aa8d6" stroke-width="3" stroke-linecap="round"/>',
'shift':'<rect x="0" y="6" width="50" height="46" rx="6" fill="#fff"/><rect x="0" y="6" width="50" height="14" rx="6" fill="#ff6f8f"/><path d="M12 0 V12 M38 0 V12" stroke="%s" stroke-width="4" stroke-linecap="round"/><g fill="#9aa8d6"><circle cx="12" cy="30" r="3"/><circle cx="25" cy="30" r="3"/><circle cx="38" cy="30" r="3"/><circle cx="12" cy="42" r="3"/></g><circle cx="25" cy="42" r="4.5" fill="#34c77b"/>'%INK,
'rental':'<path d="M2 24 L26 4 L50 24 V50 H2Z" fill="#fff"/><path d="M-3 26 L26 0 L55 26" stroke="#ff7a59" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="20" y="30" width="12" height="20" rx="2" fill="#6fa0ff"/><circle cx="29" cy="41" r="1.4" fill="#fff"/>',
'reviews':'<path d="M26 0 l8 17 l19 2 l-14 13 l4 19 l-17 -10 l-17 10 l4 -19 l-14 -13 l19 -2Z" fill="#ffd45e" stroke="#e0a800" stroke-width="3" stroke-linejoin="round"/>',
}
EARS={'franhub':1,'esim':3,'ledger':0,'academy':2,'attend':3,'quotes':1,'studio':4,'stamp':0,'as':1,'stock':2,'crm':0,'purchase':4,'groupware':1,'carlog':3,'safety':2,'shift':0,'rental':4,'reviews':1}
_N=[0]
def mascot(k,h,idn=''):
    _N[0]+=1
    gid=f'g{k}{_N[0]}'
    body=f'<defs><radialGradient id="{gid}" cx="35%" cy="28%" r="80%"><stop offset="0" stop-color="hsl({h} 90% 82%)"/><stop offset="1" stop-color="hsl({h} 80% 62%)"/></radialGradient></defs>'
    ears=_ears(EARS.get(k,0),h)
    feet=f'<ellipse cx="72" cy="172" rx="16" ry="9" fill="hsl({h} 75% 55%)"/><ellipse cx="128" cy="172" rx="16" ry="9" fill="hsl({h} 75% 55%)"/>'
    torso=f'<ellipse cx="100" cy="118" rx="66" ry="60" fill="url(#{gid})"/>'
    face=(f'<ellipse cx="78" cy="112" rx="7.5" ry="9" fill="{INK}"/><ellipse cx="122" cy="112" rx="7.5" ry="9" fill="{INK}"/>'
          '<circle cx="80.5" cy="108" r="2.6" fill="#fff"/><circle cx="124.5" cy="108" r="2.6" fill="#fff"/>'
          '<ellipse cx="62" cy="130" rx="9" ry="5.5" fill="#ff9db5" opacity=".75"/><ellipse cx="138" cy="130" rx="9" ry="5.5" fill="#ff9db5" opacity=".75"/>'
          f'<path d="M91 128 Q100 138 109 128" stroke="{INK}" stroke-width="3.6" fill="none" stroke-linecap="round"/>')
    arm=f'<ellipse cx="36" cy="132" rx="11" ry="14" fill="hsl({h} 78% 58%)" transform="rotate(20 36 132)"/>'
    prop=PROPS.get(k,'')
    if k=='academy':
        extra=f'<path d="M100 28 L154 50 L100 72 L46 50Z" fill="{INK}"/><path d="M72 62 V80 Q100 92 128 80 V62 L100 74Z" fill="#3b3478"/><path d="M148 52 V74" stroke="#ffd45e" stroke-width="3.5" stroke-linecap="round"/><circle cx="148" cy="78" r="5" fill="#ffd45e"/>'
        return f'<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{body}{feet}{torso}{face}{arm}{extra}</svg>'
    if k=='as':
        extra='<path d="M52 72 Q100 20 148 72Z" fill="#ffd45e"/><rect x="46" y="70" width="108" height="9" rx="4.5" fill="#f0b400"/><rect x="94" y="38" width="12" height="32" rx="6" fill="#f0b400"/>'
        wrench='<g transform="translate(138 120) rotate(30)"><rect x="-5" y="-2" width="10" height="46" rx="5" fill="#c9d1ee"/><circle cx="0" cy="-4" r="13" fill="#c9d1ee"/><rect x="-5" y="-22" width="10" height="16" fill="#0000"/><rect x="-4.5" y="-20" width="9" height="13" fill="'+'hsl(%s 80%% 62%%)'%h+'"/></g>'
        return f'<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{body}{feet}{torso}{face}{arm}{extra}{wrench}</svg>'
    return f'<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{body}{ears}{feet}{torso}{face}{arm}<g transform="translate(128 112)">{prop}</g></svg>'
