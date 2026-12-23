# -*- coding: utf-8 -*-
"""Gera assets/career.svg: trajetoria como grafico de stints de corrida.

Modela engajamentos SIMULTANEOS: cada stint ocupa sua propria faixa, entao
periodos que se sobrepoem no tempo aparecem empilhados, como a estrategia de
varios carros numa prova. Editar STINTS e rodar o script.
"""
import io

W = 1200
RENDER_W = 650.0
K = W / RENDER_W
eff = lambda px: round(px * K)

RED, MUT, DIM, TXT = '#FF2800', '#8a9bb0', '#2b3542', '#e8eef6'
CYAN, AMBER, GREEN = '#4cc9f0', '#f1c40f', '#2ecc71'
MONO = 'Consolas, Menlo, monospace'
BOLD = 'Arial Black, Arial, Helvetica, sans-serif'
FS_H, FS_SUB, FS_LANE, FS_SM = eff(26), eff(10.5), eff(11.5), eff(9.5)

Y0, Y1 = 2022, 2027          # janela do eixo

# (rotulo, inicio, fim, tipo, cargo, periodo)   fracao do ano: 2023.25 = abr/2023
# Fontes: 99freelas (registro 20/09/2022, 21 projetos, nota 4.85), cargo informado
# na GWCloud (abr/2023 - dez/2026), orgs no GitHub (Mutual criada 16/12/2025 e
# ativa ate 18/12/2026 = 1 ano como Tech Leader; Synkestra criada 03/08/2026).
STINTS = [
    ('FREELANCE',      2022.00, 2027.00, 'freela',   'Freelancer',          '2022 &#8211; hoje'),
    ('GWCLOUD',        2023.25, 2026.95, 'fulltime', 'Software Developer',  'abr/23 &#8211; dez/26'),
    ('MUTUAL CAPITAL', 2025.96, 2026.96, 'lead',     'Tech Leader',         'dez/25 &#8211; dez/26'),
    ('SYNKESTRA',      2026.59, 2027.00, 'lead',     'Tech Leader',         'ago/26 &#8211; hoje'),
]
DETAILS = [
    ('FREELANCE', ['automa&#231;&#245;es sob demanda', 'software sob medida',
                   'crawlers e integra&#231;&#245;es', 'web apps React / Next',
                   'entrega ponta a ponta']),
    ('GWCLOUD', ['microsservi&#231;os .NET/Node', 'APIs tamb&#233;m em Java',
                 'conectores SAP e CRM', 'pagamentos e cobran&#231;a',
                 'Kubernetes e Azure DevOps']),
    ('MUTUAL CAPITAL', ['core do financeiro', 'motor de pagamento',
                        'onboarding KYC e KYB', 'adquir&#234;ncia e split',
                        'infra AWS e lideran&#231;a']),
    ('SYNKESTRA', ['motor de pagamento', 'IdP pr&#243;prio (OAuth)',
                   'onboarding KYC e KYB', 'servidores MCP',
                   'Oracle Cloud e Swarm']),
]

COLORS = {'freela': CYAN, 'fulltime': RED, 'lead': AMBER}
LEGEND = [('freela', 'FREELANCE'), ('fulltime', 'TEMPO INTEGRAL'), ('lead', 'TECH LEAD')]

M = 56
LANE_W = eff(124)                       # coluna dos rotulos
GX = M + LANE_W
GW = W - M - GX
LH = eff(46)                           # altura de cada faixa (nome + cargo + periodo)
BAR = eff(15)

out = []; A = out.append
A('''<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#151a21"/><stop offset="60%" stop-color="#0d1117"/><stop offset="100%" stop-color="#05070a"/></linearGradient>
 <pattern id="grid" width="42" height="42" patternUnits="userSpaceOnUse"><path d="M42 0H0V42" fill="none" stroke="#212c3c" stroke-width="1" stroke-opacity=".5"/></pattern>
</defs>''')
BG = len(out)

A('<text x="%d" y="%d" font-family="%s" font-size="%d" font-weight="900" fill="%s"'
  ' letter-spacing="1">RACE STRATEGY</text>' % (M, eff(42), BOLD, FS_H, TXT))
A('<rect x="%d" y="%d" width="%d" height="4" fill="%s"/>' % (M, eff(52), eff(48), RED))
A('<text x="%d" y="%d" font-family="%s" font-size="%d" fill="%s" letter-spacing="2.5">'
  'HIST&#211;RICO DE ATUA&#199;&#195;O &#183; 2022 &#8594; HOJE</text>' % (M, eff(72), MONO, FS_SUB, MUT))

top = eff(104)
x_of = lambda yr: GX + GW*(yr-Y0)/float(Y1-Y0)

# grade de anos
for yr in range(Y0, Y1+1):
    gx = x_of(yr)
    A('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1" stroke-opacity=".5"/>'
      % (gx, top-eff(8), gx, top+len(STINTS)*LH, DIM))
    A('<text x="%.1f" y="%d" font-family="%s" font-size="%d" fill="%s" text-anchor="middle">%d</text>'
      % (gx, top+len(STINTS)*LH+eff(20), MONO, FS_SM, MUT, yr))

# faixas
for i, (name, a, b, kind, cargo, periodo) in enumerate(STINTS):
    y = top + i*LH
    col = COLORS[kind]
    if i % 2 == 0:
        A('<rect x="%d" y="%d" width="%d" height="%d" fill="#ffffff" fill-opacity=".018"/>'
          % (M, y, W-M*2, LH))
    # bloco de identificacao, alinhado a esquerda
    A('<text x="%d" y="%d" font-family="%s" font-size="%d" font-weight="700" fill="%s">%s</text>'
      % (M, y+eff(15), MONO, FS_LANE, TXT, name))
    A('<text x="%d" y="%d" font-family="%s" font-size="%d" fill="%s">%s</text>'
      % (M, y+eff(28), MONO, FS_SM, col, cargo))
    A('<text x="%d" y="%d" font-family="%s" font-size="%d" fill="%s">%s</text>'
      % (M, y+eff(40), MONO, FS_SM, MUT, periodo))
    # barra, sem texto solto por cima ou ao lado
    bx, bw = x_of(a), x_of(b)-x_of(a)
    by = y + eff(24) - BAR/2.0        # centro do bloco de texto, nao da faixa
    A('<rect x="%.1f" y="%.1f" width="%.1f" height="%d" rx="%d" fill="%s" fill-opacity=".20"/>'
      % (bx, by, bw, BAR, BAR//2, col))
    A('<rect x="%.1f" y="%.1f" width="0" height="%d" rx="%d" fill="%s" fill-opacity=".95">'
      '<animate attributeName="width" values="0;%.1f;%.1f" keyTimes="0;0.6;1" dur="2.4s"'
      ' begin="%ss" fill="freeze" repeatCount="1"/></rect>'
      % (bx, by, BAR, BAR//2, col, bw, bw, round(i*0.18, 2)))

base = top + len(STINTS)*LH + eff(34)
A('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>' % (M, base, W-M, base, DIM))

# legenda
lx = M
for kind, label in LEGEND:
    A('<rect x="%d" y="%d" width="%d" height="%d" rx="%d" fill="%s"/>'
      % (lx, base+eff(16), eff(16), eff(9), eff(4), COLORS[kind]))
    A('<text x="%d" y="%d" font-family="%s" font-size="%d" fill="%s" letter-spacing="1.5">%s</text>'
      % (lx+eff(22), base+eff(24), MONO, FS_SM, MUT, label))
    lx += eff(22) + len(label)*FS_SM*0.55 + eff(34)


# ---------- relatorio por stint ----------
ry = base + eff(50)
A('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>' % (M, ry, W-M, ry, DIM))
A('<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (M, ry+eff(16), eff(7), eff(7), RED))
A('<text x="%d" y="%d" font-family="%s" font-size="%d" font-weight="700" fill="%s"'
  ' letter-spacing="3">STINT REPORT</text>' % (M+eff(14), ry+eff(23), MONO, FS_SM, RED))

cw = (W - M*2) // len(DETAILS)
over = []
for ci, (name, items) in enumerate(DETAILS):
    cx = M + ci*cw
    kind = dict((n, k) for n, _, _, k, _, _ in STINTS).get(name, 'fulltime')
    A('<text x="%d" y="%d" font-family="%s" font-size="%d" font-weight="700" fill="%s"'
      ' letter-spacing="1.5">%s</text>' % (cx, ry+eff(46), MONO, FS_SM, COLORS[kind], name))
    for k, it in enumerate(items):
        import re as _re
        vis = len(_re.sub(r'&#\d+;', '.', it))
        if vis*FS_SM*0.55 + eff(12) > cw:
            over.append('%s: %s' % (name, it))
        A('<circle cx="%d" cy="%d" r="2.5" fill="%s"/>'
          % (cx+eff(3), ry+eff(62)+k*eff(15)-eff(3), DIM))
        A('<text x="%d" y="%d" font-family="%s" font-size="%d" fill="%s">%s</text>'
          % (cx+eff(11), ry+eff(62)+k*eff(15), MONO, FS_SM, MUT, it))
if over:
    print('ESTOURA a coluna do relatorio:'); [print('  -', o) for o in over]
else:
    print('relatorio: todos os itens cabem')

H = int(ry + eff(62) + 5*eff(15) + eff(20))
out.insert(0, '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d"'
              ' role="img" aria-label="race strategy: parallel stints">' % (W,H,W,H))
out[BG+1:BG+1] = ['<rect width="%d" height="%d" fill="url(#bg)"/>' % (W,H),
                  '<rect width="%d" height="%d" fill="url(#grid)"/>' % (W,H)]
out.append('</svg>')
io.open('assets/career.svg','w',encoding='utf-8',newline='\n').write('\n'.join(out))
print('SVG %dx%d | no README: 830 x %d px' % (W, H, int(H*830/1200.0)))
