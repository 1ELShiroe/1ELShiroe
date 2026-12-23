# -*- coding: utf-8 -*-
"""Gera assets/spec.svg: ficha tecnica completa, estilo catalogo automotivo.

Formato denso: cada categoria ocupa uma faixa com rotulo a esquerda e a lista
de tecnologias a direita, com quebra automatica de linha. Comporta a stack
inteira sem gastar uma linha por item.
"""
import io, re

W = 1200
RENDER_W = 650.0
K = W / RENDER_W
eff = lambda px: round(px * K)

RED, MUT, DIM, TXT = '#FF2800', '#8a9bb0', '#2b3542', '#e8eef6'
MONO = 'Consolas, Menlo, monospace'
BOLD = 'Arial Black, Arial, Helvetica, sans-serif'
FS_H, FS_SUB, FS_CAT, FS_ROW = eff(26), eff(10.5), eff(11), eff(12.5)
CW = FS_ROW * 0.55
SEP = ' \u00b7 '

CATS = [
 ('LANGUAGES',    ['C#', 'TypeScript', 'JavaScript', 'Python', 'Java', 'Dart']),
 ('BACKEND',      ['.NET Core', 'ASP.NET Core', 'Node.js', 'NestJS', 'Express', 'FastAPI', 'Bun']),
 ('FRONTEND',     ['React', 'Next.js', 'Blazor', '.NET MAUI', 'Flutter', 'HTML', 'CSS']),
 ('UI / STATE',   ['Tailwind CSS', 'Radix UI', 'TanStack Query', 'TanStack Table',
                   'React Hook Form', 'Zod', 'Recharts']),
 ('API',          ['REST', 'GraphQL', 'tRPC', 'OpenAPI / NSwag', 'Swagger', 'SignalR']),
 ('DATABASES',    ['PostgreSQL', 'SQL Server', 'MySQL', 'MariaDB', 'MongoDB', 'Redis', 'InfluxDB']),
 ('DATA ACCESS',  ['Entity Framework Core', 'Dapper', 'Prisma', 'Drizzle', 'Npgsql', 'PgBouncer']),
 ('MESSAGING',    ['RabbitMQ', 'MassTransit', 'Kafka', 'Redpanda', 'event-driven', 'Node-RED']),
 ('ARCHITECTURE', ['DDD', 'Clean Architecture', 'SOLID', 'CQRS', 'Microservices', 'Saga',
                   'Idempotency']),
 ('RESILIENCE',   ['Polly', 'Circuit Breaker', 'Retry policy', 'Health Checks', 'dead-letter']),
 ('CONTAINERS',   ['Docker', 'Docker Compose', 'Docker Swarm', 'Kubernetes', 'K9s',
                   'Testcontainers']),
 ('CLOUD',        ['AWS', 'Oracle Cloud', 'Azure', 'Linux VPS']),
 ('STORAGE',      ['Amazon S3', 'Cloudflare R2', 'MinIO', 'SFTP']),
 ('CI / CD',      ['Azure DevOps', 'Jenkins', 'GitHub Actions', 'Dokploy', 'Turborepo']),
 ('EDGE',         ['APISIX', 'Traefik', 'Nginx', 'Cloudflare']),
 ('IDENTITY',     ['Keycloak', 'IdentityServer4', 'OAuth 2.0', 'JWT', 'IdP pr\u00f3prio']),
 ('COMPLIANCE',   ['KYC', 'KYB', 'antifraude', 'concilia\u00e7\u00e3o']),
 ('PAYMENTS',     ['Stripe', 'Mercado Pago', 'Pagar.me', 'Celcoin', 'PayPal', 'AppDirect']),
 ('OBSERVABILITY',['Grafana', 'Prometheus', 'Loki', 'Promtail', 'Telegraf', 'Serilog',
                   'cAdvisor']),
 ('TESTING',      ['xUnit', 'Jest', 'Moq', 'FluentAssertions', 'Playwright', 'Selenium',
                   'Puppeteer', 'k6', 'Bogus']),
 ('AUTOMATION',   ['Quartz', 'FluentScheduler', 'web scraping', 'crawlers', 'bots', 'OCR']),
 ('LIBRARIES',    ['Autofac', 'AutoMapper', 'FluentValidation', 'Newtonsoft.Json', 'RestSharp',
                   'Flurl', 'SSH.NET']),
 ('AI / DATA',    ['MCP servers', 'Apache Superset']),
 ('WAYS OF WORK', ['Git', 'Scrum', 'code review', 'mentoring', 'tech leadership']),
]

def esc(t):
    return (t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
             .replace('\u00f3', '&#243;').replace('\u00e7', '&#231;').replace('\u00e3', '&#227;').replace('\u00b7', '&#183;'))

M = 56
CATW = eff(96)
LX = M + CATW
LW = W - M - LX
CW2 = CW
MAXCH = int(LW / CW2)
LH = eff(18)

def wrap(items):
    lines, cur = [], ''
    for it in items:
        cand = it if not cur else cur + SEP + it
        if len(cand) <= MAXCH:
            cur = cand
        else:
            lines.append(cur); cur = it
    if cur: lines.append(cur)
    return lines

out = []; A = out.append
A('''<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#151a21"/><stop offset="60%" stop-color="#0d1117"/><stop offset="100%" stop-color="#05070a"/></linearGradient>
 <pattern id="grid" width="42" height="42" patternUnits="userSpaceOnUse"><path d="M42 0H0V42" fill="none" stroke="#212c3c" stroke-width="1" stroke-opacity=".5"/></pattern>
</defs>''')
BG = len(out)

A('<text x="%d" y="%d" font-family="%s" font-size="%d" font-weight="900" fill="%s"'
  ' letter-spacing="1">TECHNICAL SPECIFICATION</text>' % (M, eff(42), BOLD, FS_H, TXT))
A('<rect x="%d" y="%d" width="%d" height="4" fill="%s"/>' % (M, eff(52), eff(48), RED))
A('<text x="%d" y="%d" font-family="%s" font-size="%d" fill="%s" letter-spacing="2.5">'
  'MODEL JS&#8211;2020 &#183; CHASSIS ELSHIROE &#183; CLASS SOFTWARE ENGINEER</text>'
  % (M, eff(72), MONO, FS_SUB, MUT))
A('<text x="%d" y="%d" font-family="%s" font-size="%d" fill="%s" text-anchor="end"'
  ' letter-spacing="2">SHEET 01 / 01</text>' % (W-M, eff(42), MONO, FS_SUB, MUT))

y = eff(98)
for ci, (cat, items) in enumerate(CATS):
    lines = wrap(items)
    blk = len(lines)*LH + eff(9)
    if ci % 2 == 0:
        A('<rect x="%d" y="%d" width="%d" height="%d" fill="#ffffff" fill-opacity=".022"/>'
          % (M-eff(8), y-eff(12), W-M*2+eff(16), blk))
    A('<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (M, y-eff(7), eff(5), eff(5), RED))
    A('<text x="%d" y="%d" font-family="%s" font-size="%d" font-weight="700" fill="%s"'
      ' letter-spacing="1.5">%s</text>' % (M+eff(10), y, MONO, FS_CAT, RED, cat))
    for li, ln in enumerate(lines):
        A('<text x="%d" y="%d" font-family="%s" font-size="%d" fill="%s">%s</text>'
          % (LX, y + li*LH, MONO, FS_ROW, TXT if li == 0 else MUT, esc(ln)))
    y += blk

H = int(y + eff(8))
out.insert(0, '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d"'
              ' role="img" aria-label="technical specification">' % (W,H,W,H))
out[BG+1:BG+1] = ['<rect width="%d" height="%d" fill="url(#bg)"/>' % (W,H),
                  '<rect width="%d" height="%d" fill="url(#grid)"/>' % (W,H)]
out.append('</svg>')
io.open('assets/spec.svg','w',encoding='utf-8',newline='\n').write('\n'.join(out))

tot = sum(len(i) for _, i in CATS)
print('%d tecnologias em %d categorias | %d chars por linha' % (tot, len(CATS), MAXCH))
print('SVG %dx%d | no README: 830 x %d px' % (W, H, int(H*830/1200.0)))
