# -*- coding: utf-8 -*-
"""Gera assets/footer.svg: painel de chegada com cronometragem de volta.

Nao toca em banner.svg. Mesmas restricoes: SMIL puro, fontes de sistema.
"""
import io

W, H = 1200, 200
CYCLE = 3.6
RED, PURPLE, GREEN, YEL = '#FF2800', '#B14CFF', '#2ecc71', '#f1c40f'
DIM, MUT = '#2b3542', '#7d8da1'
out = []; A = out.append

def drum(x, y, dur, fs, fill, w, lh, begin=0):
    """Tambor de um digito: 0-9 trocando em passo seco, como display digital."""
    cid = 'c%d' % (int(x*7+y*3+fs*11+dur*100) % 100000)
    A('<clipPath id="%s"><rect x="%s" y="%s" width="%s" height="%s"/></clipPath>'
      % (cid, -w/2.0, -lh*0.78, w, lh))
    A('<g transform="translate(%s,%s)" clip-path="url(#%s)">' % (x, y, cid))
    A(' <g font-family="Consolas, Menlo, monospace" font-size="%s" font-weight="700"'
      ' fill="%s" text-anchor="middle">' % (fs, fill))
    vals = ';'.join('0 %s' % (-lh*k) for k in range(11))
    A('  <animateTransform attributeName="transform" type="translate" values="%s"'
      ' dur="%ss" begin="%ss" calcMode="discrete" repeatCount="indefinite"/>' % (vals, dur, begin))
    for k in list(range(10)) + [0]:
        A('  <text y="%s">%d</text>' % (lh*k, k))
    A(' </g></g>')

A('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d"'
  ' role="img" aria-label="lap timing board">' % (W,H,W,H))
A('''<defs>
 <linearGradient id="deck" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#0f141b"/><stop offset="100%" stop-color="#05070a"/></linearGradient>
 <linearGradient id="scr" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#131a23"/><stop offset="100%" stop-color="#0a0e14"/></linearGradient>
 <linearGradient id="rl" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#FF2800" stop-opacity=".05"/><stop offset="50%" stop-color="#FF2800"/><stop offset="100%" stop-color="#FF2800" stop-opacity=".05"/></linearGradient>
 <linearGradient id="flagfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#fff" stop-opacity=".95"/><stop offset="100%" stop-color="#fff" stop-opacity=".30"/></linearGradient>
 <pattern id="chk" width="36" height="36" patternUnits="userSpaceOnUse">
  <rect width="36" height="36" fill="#e9eff6"/><rect width="18" height="18" fill="#0d1117"/><rect x="18" y="18" width="18" height="18" fill="#0d1117"/>
 </pattern>
 <mask id="flagmask"><rect width="1200" height="52" fill="url(#flagfade)"/></mask>
</defs>''')
A('<rect width="%d" height="%d" fill="url(#deck)"/>' % (W,H))

# bandeira quadriculada correndo
A('<g mask="url(#flagmask)"><rect x="-72" y="0" width="1320" height="52" fill="url(#chk)" opacity=".92">'
  '<animateTransform attributeName="transform" type="translate" values="0 0;-36 0" dur="0.95s"'
  ' repeatCount="indefinite"/></rect></g>')
A('<rect y="52" width="1200" height="3" fill="url(#rl)"/>')

# ---------- LAP TIME ----------
A('<text x="62" y="84" font-family="Consolas, Menlo, monospace" font-size="11" fill="%s" letter-spacing="3.5">LAP TIME</text>' % MUT)
A('<rect x="58" y="92" width="300" height="60" rx="6" fill="url(#scr)" stroke="%s" stroke-width="1.5"/>' % DIM)
# Consolas avanca ~0.55em: com 34px, cada caractere ocupa ~19px.
ADV = 19
A('<text x="86" y="135" font-family="Consolas, Menlo, monospace" font-size="34" font-weight="700" fill="#eaf2fb">1:2</text>')
drum(86 + ADV*3 + ADV/2.0, 135, 1.9, 34, '#eaf2fb', ADV, 40)      # unidade de segundo
A('<text x="%s" y="135" font-family="Consolas, Menlo, monospace" font-size="34" font-weight="700" fill="%s">.</text>' % (86 + ADV*4, RED))
drum(86 + ADV*5 + ADV/2.0, 135, 0.62,  34, '#eaf2fb', ADV, 40)    # decimos
drum(86 + ADV*6 + ADV/2.0, 135, 0.17,  34, '#eaf2fb', ADV, 40)    # centesimos
drum(86 + ADV*7 + ADV/2.0, 135, 0.055, 34, '#eaf2fb', ADV, 40)    # milesimos: corre rapido
A('<text x="256" y="135" font-family="Consolas, Menlo, monospace" font-size="13" fill="%s">LAP 12</text>' % MUT)

# luz de cronometragem
A('<circle cx="330" cy="107" r="5" fill="%s"><animate attributeName="opacity" values="1;.15;1"'
  ' dur="1s" repeatCount="indefinite"/></circle>' % RED)

# ---------- SETORES ----------
A('<text x="406" y="84" font-family="Consolas, Menlo, monospace" font-size="11" fill="%s" letter-spacing="3.5">SECTORS</text>' % MUT)
sectors = [('S1', '28.114', GREEN), ('S2', '31.902', PURPLE), ('S3', '23.440', GREEN)]
for i, (nm, val, col) in enumerate(sectors):
    x = 402 + i*126
    A('<rect x="%d" y="92" width="114" height="60" rx="6" fill="url(#scr)" stroke="%s" stroke-width="1.5"/>' % (x, DIM))
    A('<text x="%d" y="114" font-family="Consolas, Menlo, monospace" font-size="12" fill="%s" letter-spacing="2">%s</text>' % (x+14, MUT, nm))
    A('<text x="%d" y="140" font-family="Consolas, Menlo, monospace" font-size="20" font-weight="700" fill="%s">%s</text>' % (x+14, col, val))
    # barrinha do setor acende em sequencia
    a, b = i/3.0, (i+1)/3.0
    A('<rect x="%d" y="146" width="114" height="4" rx="2" fill="%s" opacity="0">'
      '<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;%s;%s;%s;%s;1"'
      ' dur="%ss" calcMode="discrete" repeatCount="indefinite"/></rect>'
      % (x, col, round(a,4), round(a+0.001,4), round(b-0.001,4), round(b,4), CYCLE))

# ---------- BEST LAP + DELTA ----------
A('<text x="800" y="84" font-family="Consolas, Menlo, monospace" font-size="11" fill="%s" letter-spacing="3.5">BEST LAP</text>' % MUT)
A('<rect x="796" y="92" width="196" height="60" rx="6" fill="url(#scr)" stroke="%s" stroke-width="1.5"/>' % PURPLE)
A('<text x="812" y="135" font-family="Consolas, Menlo, monospace" font-size="30" font-weight="700" fill="%s">1:22.918</text>' % PURPLE)

A('<text x="1026" y="84" font-family="Consolas, Menlo, monospace" font-size="11" fill="%s" letter-spacing="3.5">DELTA</text>' % MUT)
A('<rect x="1022" y="92" width="120" height="60" rx="6" fill="url(#scr)" stroke="%s" stroke-width="1.5"/>' % DIM)
for i, (txt, col) in enumerate([('-0.538', GREEN), ('+0.214', RED), ('-0.091', GREEN)]):
    a, b = i/3.0, (i+1)/3.0
    A('<text x="1082" y="131" font-family="Consolas, Menlo, monospace" font-size="22" font-weight="700"'
      ' fill="%s" text-anchor="middle" opacity="0">%s'
      '<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;%s;%s;%s;%s;1"'
      ' dur="%ss" calcMode="discrete" repeatCount="indefinite"/></text>'
      % (col, txt, round(a,4), round(a+0.001,4), round(b-0.001,4), round(b,4), CYCLE))

# ---------- rodape ----------
A('<rect y="170" width="1200" height="2" fill="url(#rl)"/>')
A('<text x="600" y="190" font-family="Consolas, Menlo, monospace" font-size="12" fill="%s"'
  ' text-anchor="middle" letter-spacing="3.5">FINISH LINE &#183; THANKS FOR THE RIDE &#183; LET&#39;S TALK</text>' % MUT)
A('</svg>')

io.open('assets/footer.svg','w',encoding='utf-8',newline='\n').write('\n'.join(out))
