"""Generate the original, theme-aware artwork used by the profile README."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
THEMES = {
    "dark": {"bg": "#0C111B", "panel": "#111B29", "text": "#F1F6FC", "muted": "#A4B3C9", "line": "#263B55", "blue": "#62B5FF", "cyan": "#47E0D3", "soft": "#142D43", "grid": "#1C3048"},
    "light": {"bg": "#F6F9FC", "panel": "#FFFFFF", "text": "#14243A", "muted": "#53657A", "line": "#C8D9E7", "blue": "#125BAC", "cyan": "#087F83", "soft": "#E3EFF9", "grid": "#E1E9F1"},
}


def txt(x, y, value, fill, size=16, weight=400, spacing=0, font="system-ui, -apple-system, Segoe UI, sans-serif"):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" letter-spacing="{spacing}" fill="{fill}">{escape(str(value))}</text>'


def svg(w, h, body, title, desc):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>{body}</svg>\n'


def panel(w, h, t, radius=18):
    return f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{radius}" fill="{t["bg"]}" stroke="{t["line"]}"/>'


def hero(t):
    w, h = 896, 278
    b = panel(w, h, t, 22)
    b += f'''<defs>
      <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{t['grid']}" stroke-width=".8"/></pattern>
      <linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="{t['blue']}"/><stop offset="1" stop-color="{t['cyan']}"/></linearGradient>
      <radialGradient id="wash"><stop stop-color="{t['blue']}" stop-opacity=".14"/><stop offset="1" stop-color="{t['blue']}" stop-opacity="0"/></radialGradient>
      <clipPath id="clip"><rect x="1" y="1" width="894" height="276" rx="21"/></clipPath>
      <style>@media(prefers-reduced-motion:reduce){{.orbiter,.pulse{{animation:none!important}}}} .orbiter{{transform-origin:716px 139px;animation:orbit 18s linear infinite}} .pulse{{animation:pulse 3.2s ease-in-out infinite}} @keyframes orbit{{to{{transform:rotate(360deg)}}}} @keyframes pulse{{0%,100%{{opacity:.4}}50%{{opacity:1}}}}</style>
    </defs>
    <g clip-path="url(#clip)">
      <rect x="540" y="0" width="356" height="278" fill="url(#grid)"/>
      <circle cx="716" cy="139" r="180" fill="url(#wash)"/>
      <path d="M540 278V0" stroke="{t['line']}" stroke-dasharray="3 7"/>
      <path d="M25 25H90" fill="none" stroke="url(#beam)" stroke-width="3" stroke-linecap="round"/>
      <path d="M545 229H588L620 197H653M783 53H816L851 88H895M548 77H580L614 111H645M780 186H816L853 223H896" fill="none" stroke="{t['line']}" stroke-width="1.5"/>
      <g fill="{t['blue']}"><circle cx="588" cy="229" r="3"/><circle cx="816" cy="53" r="3"/><circle cx="580" cy="77" r="3"/><circle cx="853" cy="223" r="3"/></g>
      <g transform="translate(716 139)"><circle r="108" fill="none" stroke="{t['line']}" stroke-width="1" stroke-dasharray="2 7"/><circle r="83" fill="none" stroke="{t['blue']}" stroke-opacity=".56" stroke-width="1.25"/><circle r="54" fill="{t['soft']}" stroke="{t['line']}" stroke-width="1.5"/><path d="M-24 13L0 -29 24 13 0 29Z" fill="none" stroke="url(#beam)" stroke-width="2.5" stroke-linejoin="round"/><path d="M-24 13L0 0 24 13M0 -29V0V29" fill="none" stroke="url(#beam)" stroke-opacity=".72" stroke-width="1.5"/><circle r="5" fill="{t['cyan']}" class="pulse"/></g>
      <g class="orbiter"><path d="M716 56A83 83 0 0 1 799 139" fill="none" stroke="url(#beam)" stroke-width="2.8" stroke-linecap="round"/><circle cx="799" cy="139" r="4" fill="{t['cyan']}"/></g>
      <g stroke="{t['blue']}" stroke-width="1.5" fill="{t['bg']}"><rect x="564" y="56" width="58" height="26" rx="7"/><rect x="805" y="36" width="58" height="26" rx="7"/><rect x="564" y="216" width="58" height="26" rx="7"/><rect x="805" y="216" width="58" height="26" rx="7"/></g>
      {txt(581,74,'UI',t['text'],12,650,1)}{txt(821,54,'AI',t['text'],12,650,1)}{txt(578,234,'API',t['text'],12,650,1)}{txt(822,234,'DB',t['text'],12,650,1)}
    </g>'''
    b += txt(32, 63, "LISBON, PORTUGAL", t['muted'], 12, 650, 1.65)
    b += txt(30, 128, "Luca Cappello", t['text'], 53, 740, -1.9)
    b += txt(33, 161, "Software Engineer  ·  Technical Co-Founder", t['blue'], 18, 660, -.2)
    b += txt(33, 205, "Building intelligent software and automation", t['text'], 18, 470)
    b += txt(33, 229, "for real business problems.", t['text'], 18, 470)
    b += f'<circle cx="38" cy="253" r="4" fill="{t["cyan"]}"/>' + txt(50,257,"NEXTA  /  PRODUCTS • SYSTEMS • AI",t['muted'],11,680,1.3)
    return svg(w,h,b,"Luca Cappello","Software Engineer and Technical Co-Founder in Lisbon, Portugal. Building intelligent software and automation for real business problems. Original abstract circuit graphic.")


def capabilities(t):
    w,h=896,174
    b=panel(w,h,t)
    sections=[('Product engineering','Next.js · React · TypeScript','Tailwind CSS · REST APIs'),('Data & automation','Node.js · PostgreSQL · Supabase','n8n · AI agents · Integrations'),('Infrastructure','Docker · Traefik · Vercel','CI/CD · VPS · Git')]
    for i,(title,l1,l2) in enumerate(sections):
        x=24+i*292
        if i: b+=f'<path d="M{x-13} 22V152" stroke="{t["line"]}"/>'
        b+=f'<rect x="{x}" y="26" width="32" height="3" rx="1.5" fill="{t["blue"]}"/>'
        b+=txt(x,67,title,t['text'],20,700,-.35)
        b+=txt(x,102,l1,t['muted'],14,500)
        b+=txt(x,125,l2,t['muted'],14,500)
    return svg(w,h,b,"Core capabilities","Product engineering with Next.js, React, TypeScript, Tailwind and REST; data and automation with Node.js, PostgreSQL, Supabase, n8n and AI agents; infrastructure with Docker, Traefik, Vercel, CI/CD, VPS and Git.")


CARDS=[
    ('nexta','NEXTA AGENCY','Business systems','Product architecture, CRM and','intelligent workflow automation.','NEXT.JS / SUPABASE / N8N','nodes'),
    ('zillion','ZILLION BUSINESS','Web engineering','Commercial web experiences,','integrations and backend services.','JAVASCRIPT / NODE.JS / REST','browser'),
    ('automation','ENGINEERING FOCUS','AI automation','Connect software, data and agents','to streamline repeatable workflows.','LLM WORKFLOWS / N8N / APIS','flow'),
    ('hackathons','COMMUNITY','Build under pressure','Bytes4Future hackathon winner;','Web Summit hackathon participant.','PROTOTYPING / COLLABORATION','spark'),
]


def card(t,item):
    key,kicker,title,l1,l2,stack,icon=item
    w,h=438,188
    b=panel(w,h,t,16)
    b+=f'<rect x="18" y="18" width="56" height="56" rx="13" fill="{t["soft"]}"/><g transform="translate(46 46)" fill="none" stroke="{t["blue"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    if icon=='nodes': b+='<circle cx="-13" cy="0" r="5"/><circle cx="12" cy="-12" r="5"/><circle cx="12" cy="12" r="5"/><path d="M-8 -2L7 -10M-8 2L7 10M12 -7V7"/>'
    elif icon=='browser': b+='<rect x="-17" y="-14" width="34" height="28" rx="3"/><path d="M-17 -6H17M-8 2L-12 6 -8 10M8 2L12 6 8 10M2 0L-2 12"/>'
    elif icon=='flow': b+='<rect x="-16" y="-15" width="12" height="12" rx="2"/><rect x="4" y="3" width="12" height="12" rx="2"/><path d="M-4 -9H10V-2M6 -5L10 -1 14 -5M4 9H-10V2M-6 5L-10 1 -14 5"/>'
    else: b+='<path d="M0 -18L5 -5 18 0 5 5 0 18 -5 5 -18 0 -5 -5Z"/><path d="M14 -15V-7M10 -11H18"/>'
    b+='</g>'
    b+=txt(89,35,kicker,t['blue'],11,680,1.25)
    b+=txt(89,63,title,t['text'],24,720,-.7)
    b+=txt(19,104,l1,t['muted'],16,440)+txt(19,125,l2,t['muted'],16,440)
    b+=f'<path d="M19 141H419" stroke="{t["line"]}"/>'+txt(19,165,stack,t['blue'],10.5,700,.65)
    return svg(w,h,b,title,f'{kicker}. {l1} {l2} {stack}')


def generate():
    ASSETS.mkdir(exist_ok=True)
    for name,t in THEMES.items():
        files={'hero':hero(t),'capabilities':capabilities(t)}
        files.update({c[0]:card(t,c) for c in CARDS})
        for key,data in files.items(): (ASSETS/f'{key}-{name}.svg').write_text(data,encoding='utf-8')


if __name__=='__main__': generate()
