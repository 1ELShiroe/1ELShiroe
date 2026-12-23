# -*- coding: utf-8 -*-
"""Gera assets/banner.svg: painel de instrumentos animado (SMIL puro).

Nada de webfont: SVG em README do GitHub nao carrega fonte externa.
Nada de CSS @keyframes: SMIL e o que anima de forma confiavel em <img>.
"""
import io, math

CYCLE = 4.2
W, H = 1200, 340
RED, DIM, MUT = '#FF2800', '#2b3542', '#9fb0c4'
out = []; A = out.append

SPEED = [0, 18, 42, 76, 118, 157, 193, 226, 254, 278, 296, 311, 318, 305, 241, 148, 63]
GEARS = ['N', '1', '1', '2', '2', '3', '3', '4', '4', '5', '5', '6', '6', '6', '4', '3', '2']

def slice_anim(i, n, attr='opacity', on='1', off='0', cycle=CYCLE):
    a, b = i/float(n), (i+1)/float(n)
    e = 0.0008
    kt = [0, max(0.0, a-e), a, min(1.0, b-e), min(1.0, b), 1]
    return ('<animate attributeName="%s" values="%s" keyTimes="%s" dur="%ss"'
            ' calcMode="discrete" repeatCount="indefinite"/>'
            % (attr, ';'.join([off,off,on,on,off,off]),
               ';'.join(str(round(k,5)) for k in kt), cycle))

A('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d"'
  ' role="img" aria-label="Jacson Silva - software engineer">' % (W,H,W,H))
A('''<defs>
 <linearGradient id="carbon" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#171b21"/><stop offset="55%" stop-color="#0d1117"/><stop offset="100%" stop-color="#04060a"/></linearGradient>
 <linearGradient id="stripe" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#FF2800" stop-opacity="0"/><stop offset="40%" stop-color="#FF2800" stop-opacity=".9"/><stop offset="100%" stop-color="#6d0e00" stop-opacity=".85"/></linearGradient>
 <linearGradient id="speedline" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#FF2800" stop-opacity="0"/><stop offset="100%" stop-color="#FF2800" stop-opacity=".5"/></linearGradient>
 <linearGradient id="screen" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#121820"/><stop offset="100%" stop-color="#0a0e14"/></linearGradient>
 <radialGradient id="glow"><stop offset="0%" stop-color="#FF2800" stop-opacity=".2"/><stop offset="100%" stop-color="#FF2800" stop-opacity="0"/></radialGradient>
 <pattern id="grid" width="26" height="26" patternUnits="userSpaceOnUse"><path d="M26 0H0V26" fill="none" stroke="#243043" stroke-width="1" stroke-opacity=".4"/></pattern>
 <clipPath id="drum"><rect x="-8" y="-13" width="17" height="21"/></clipPath>
</defs>''')
A('<rect width="%d" height="%d" fill="url(#carbon)"/>' % (W,H))
A('<rect width="%d" height="%d" fill="url(#grid)"/>' % (W,H))
A('<circle cx="800" cy="165" r="250" fill="url(#glow)"/>')
A('<polygon points="0,286 1200,254 1200,280 0,312" fill="url(#stripe)"/>')
A('<polygon points="0,316 1200,284 1200,292 0,324" fill="%s" fill-opacity=".3"/>' % RED)

# linhas de velocidade
for y, wid, dur, beg in ((108,210,2.0,0),(150,150,2.7,0.6),(208,120,3.2,1.2)):
    A('<rect x="-260" y="%d" width="%d" height="2.5" rx="1.2" fill="url(#speedline)">'
      '<animateTransform attributeName="transform" type="translate" from="0 0" to="1620 0"'
      ' dur="%ss" begin="%ss" repeatCount="indefinite"/></rect>' % (y, wid, dur, beg))

# shift lights
cols = ['#2ecc71','#2ecc71','#f1c40f','#f1c40f',RED,RED]
for i, c in enumerate(cols):
    on_at = 0.07 + i*0.075
    A('<circle cx="%d" cy="52" r="7.5" fill="%s" opacity=".14">'
      '<animate attributeName="opacity" values=".14;.14;1;1;.14" keyTimes="0;%s;%s;0.74;1"'
      ' dur="%ss" repeatCount="indefinite"/></circle>'
      % (68+i*27, c, round(on_at,4), round(on_at+0.05,4), CYCLE))

# identidade
A('<text x="64" y="126" font-family="Arial Black, Arial Bold, Arial, Helvetica, sans-serif"'
  ' font-size="54" font-weight="900" fill="#FFFFFF" letter-spacing="2">J&#193;CSON SILVA</text>')
A('<text x="68" y="162" font-family="Consolas, Menlo, monospace" font-size="19" fill="%s"'
  ' letter-spacing="7">SOFTWARE ENGINEER</text>' % MUT)
A('<rect x="68" y="182" width="56" height="3" fill="%s"/>' % RED)
A('<text x="68" y="212" font-family="Consolas, Menlo, monospace" font-size="16" font-weight="700"'
  ' fill="%s" letter-spacing="2.5">ZERO TO PRODUCTION &#183; NO DOWNTIME</text>' % RED)

# ---------------- ODOMETRO: tambores mecanicos ----------------
A('<text x="68" y="236" font-family="Consolas, Menlo, monospace" font-size="11" fill="#6d7d91" letter-spacing="3">ODOMETER</text>')
A('<rect x="66" y="242" width="150" height="26" rx="3" fill="url(#screen)" stroke="%s" stroke-width="1"/>' % DIM)
for d in range(6):
    x = 78 + d*24
    is_units = (d == 5)              # tambor das unidades: unico que gira sem parar
    dur_d = 1.6 if is_units else round(3.2 + (5-d)*2.6, 1)
    A('<g transform="translate(%d,260)" clip-path="url(#drum)">' % x)
    A(' <g font-family="Consolas, Menlo, monospace" font-size="16" fill="#d7e2ee" text-anchor="middle">')
    if is_units:
        A('  <animateTransform attributeName="transform" type="translate" values="0 0;0 -210"'
          ' dur="%ss" repeatCount="indefinite"/>' % dur_d)
    else:
        steps = ';'.join('0 %d' % (-21*k) for k in range(11))
        A('  <animateTransform attributeName="transform" type="translate" values="%s"'
          ' dur="%ss" calcMode="discrete" repeatCount="indefinite"/>' % (steps, dur_d))
    for k in list(range(10)) + [0]:
        A('  <text y="%d">%d</text>' % (k*21, k))
    A(' </g>')
    A('</g>')
A('<text x="224" y="261" font-family="Consolas, Menlo, monospace" font-size="11" fill="#6d7d91">km</text>')

# ---------------- TACOMETRO analogico ----------------
A('<g transform="translate(658,168)">')
A(' <circle r="88" fill="#0a0d12" stroke="%s" stroke-width="2"/>' % DIM)
A(' <path d="M -56.6 56.6 A 80 80 0 1 1 56.6 56.6" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round"/>' % DIM)
A(' <path d="M 41 -68.7 A 80 80 0 0 1 56.6 56.6" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round" stroke-opacity=".85"/>' % RED)
ticks = []
for v in range(0, 11, 2):
    th = math.radians(-135 + (v/10.0)*270)
    tx, ty = 58*math.sin(th), -58*math.cos(th) + 4
    ticks.append('<text x="%.1f" y="%.1f">%d</text>' % (tx, ty, v))
A(' <g font-family="Consolas, Menlo, monospace" font-size="11" fill="#7d8da1" text-anchor="middle">'
  + ''.join(ticks) + '</g>')
A(' <text y="40" font-family="Consolas, Menlo, monospace" font-size="9" fill="#5d6b7d" text-anchor="middle" letter-spacing="1">RPM x1000</text>')
A(' <g><animateTransform attributeName="transform" type="rotate"'
  ' values="-135;-128;-96;-58;-20;6;28;40;20;-30;-88;-135"'
  ' keyTimes="0;.05;.16;.28;.40;.52;.62;.70;.76;.84;.92;1" dur="%ss" repeatCount="indefinite"/>' % CYCLE)
A('  <polygon points="-3,7 3,7 1.6,-72 -1.6,-72" fill="%s"/>' % RED)
A('  <circle r="8.5" fill="#1b222c" stroke="%s" stroke-width="2"/></g>' % RED)
A('</g>')

# ---------------- VELOCIMETRO digital ----------------
A('<g transform="translate(770,96)">')
A(' <rect width="210" height="112" rx="8" fill="url(#screen)" stroke="%s" stroke-width="1.5"/>' % DIM)
A(' <text x="16" y="24" font-family="Consolas, Menlo, monospace" font-size="11" fill="#6d7d91" letter-spacing="3">SPEED</text>')
A(' <text x="194" y="24" font-family="Consolas, Menlo, monospace" font-size="11" fill="%s" letter-spacing="2" text-anchor="end">km/h</text>' % RED)
for i, v in enumerate(SPEED):
    col = RED if v > 280 else '#eaf2fb'
    A(' <text x="105" y="84" font-family="Arial Black, Arial, Helvetica, sans-serif" font-size="56"'
      ' font-weight="900" fill="%s" text-anchor="middle" opacity="0">%03d%s</text>'
      % (col, v, slice_anim(i, len(SPEED))))
A(' <rect x="16" y="94" width="178" height="4" rx="2" fill="#1a222c"/>')
for i, v in enumerate(SPEED):
    A(' <rect x="16" y="94" width="%s" height="4" rx="2" fill="%s" opacity="0">%s</rect>'
      % (round(178*v/320.0, 1), RED, slice_anim(i, len(SPEED))))
A('</g>')

# ---------------- MARCHA ----------------
A('<g transform="translate(770,222)">')
A(' <text x="0" y="12" font-family="Consolas, Menlo, monospace" font-size="11" fill="#6d7d91" letter-spacing="3">GEAR</text>')
for g_i, g in enumerate(['1','2','3','4','5','6']):
    x = 46 + g_i*27
    A(' <rect x="%d" y="0" width="22" height="22" rx="3" fill="#0e131a" stroke="%s" stroke-width="1"/>' % (x, DIM))
    A(' <text x="%d" y="16" font-family="Consolas, Menlo, monospace" font-size="13" fill="#56657a"'
      ' text-anchor="middle">%s</text>' % (x+11, g))
    for i, cur in enumerate(GEARS):
        if cur == g:
            A(' <rect x="%d" y="0" width="22" height="22" rx="3" fill="%s" opacity="0">%s</rect>'
              % (x, RED, slice_anim(i, len(GEARS))))
            A(' <text x="%d" y="16" font-family="Consolas, Menlo, monospace" font-size="13"'
              ' font-weight="700" fill="#0d1117" text-anchor="middle" opacity="0">%s%s</text>'
              % (x+11, g, slice_anim(i, len(GEARS))))
A('</g>')

# ---------------- FUEL / TEMP ----------------
for idx, (label, frac, color) in enumerate([('FUEL', .72, '#2ecc71'), ('TEMP', .55, '#f1c40f')]):
    y = 110 + idx*62
    A('<g transform="translate(1016,%d)">' % y)
    A(' <text x="0" y="0" font-family="Consolas, Menlo, monospace" font-size="10" fill="#6d7d91" letter-spacing="2">%s</text>' % label)
    A(' <rect x="0" y="8" width="132" height="9" rx="4.5" fill="#121820" stroke="%s" stroke-width="1"/>' % DIM)
    A(' <rect x="2" y="10" width="0" height="5" rx="2.5" fill="%s">'
      '<animate attributeName="width" values="0;%d;%d" keyTimes="0;.18;1" dur="%ss" repeatCount="indefinite"/></rect>'
      % (color, int(128*frac), int(128*frac), CYCLE))
    A('</g>')

# telemetria lateral
A('<g font-family="Consolas, Menlo, monospace" font-size="10" fill="#54637a" letter-spacing="1.5">')
for i, line in enumerate(['UPTIME  99.9%', 'QUEUE   STABLE', 'DEPLOY  GREEN']):
    A(' <text x="1016" y="%d">%s</text>' % (214 + i*15, line))
A('</g>')

A('</svg>')

svg = '\n'.join(out)
io.open('assets/banner.svg', 'w', encoding='utf-8', newline='\n').write(svg)
