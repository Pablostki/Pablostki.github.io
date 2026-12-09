#!/usr/bin/env python3
"""Genera el sitio estático del portafolio (index + una página por proyecto)."""
import json, os, html
OUT = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'projects.json'), encoding='utf-8'))
S = P['site']

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">')

def head(title, desc, root):
    return f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="claude:search" content="Portafolio web personal de un ingeniero electrónico y diseñador: proyectos de sistemas embebidos, visión artificial y fabricación digital, servicios freelance, trayectoria y contacto. Sitio oscuro de estilo editorial con tarjetas de proyectos y páginas de caso."><meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{S['url']}/img/header-bg.jpg"><meta name="theme-color" content="#11100e">
{FONTS}<link rel="stylesheet" href="{root}style.css"></head><body>
<nav class="nav"><a class="brand" href="{root}index.html">Pablo Gutiérrez<span>.</span></a>
<div class="links"><a href="{root}index.html#proyectos">Proyectos</a><a href="{root}index.html#servicios">Servicios</a><a href="{root}index.html#trayectoria">Trayectoria</a><a class="cta" href="{root}index.html#contacto">Contacto</a></div></nav>
'''

def foot(root):
    return f'''<footer class="foot"><div>© 2026 Pablo Gutiérrez Jiménez · Ingeniería electrónica &amp; diseño · Santiago, Chile</div>
<div><a href="mailto:{S['email']}">{S['email']}</a> · <a href="{S['linkedin']}" target="_blank" rel="noopener">LinkedIn</a> · <a href="{S['github']}" target="_blank" rel="noopener">GitHub</a></div></footer>
<script>document.querySelectorAll('[data-reveal]').forEach(e=>new IntersectionObserver((en,o)=>en.forEach(x=>{{if(x.isIntersecting){{x.target.classList.add('in');o.disconnect()}}}}),{{threshold:.12}}).observe(e));</script>
</body></html>'''

def media(m, root, cls=''):
    if not m:
        return ''
    if m.get('video'):
        poster = f' poster="{root}{m["poster"]}"' if m.get('poster') else ''
        return f'<figure class="{cls}"><video src="{root}{m["video"]}"{poster} autoplay muted loop playsinline preload="metadata"></video>{cap(m)}</figure>'
    if m.get('placeholder'):
        return f'<figure class="{cls} ph"><div class="phbox"><span>{html.escape(m["placeholder"])}</span></div>{cap(m)}</figure>'
    return f'<figure class="{cls}"><img src="{root}{m["src"]}" alt="{html.escape(m.get("alt",""))}" loading="lazy">{cap(m)}</figure>'

def cap(m):
    return f'<figcaption>{html.escape(m["caption"])}</figcaption>' if m.get('caption') else ''

def cover(p, root):
    c = p.get('cover')
    if c and (c.get('src') or c.get('video')):
        return media(c, root, 'cover')
    return f'<figure class="cover gen" style="--h:{p.get("hue",28)}"><div class="genart"><span class="gnum">{p["num"]}</span><span class="gtitle">{html.escape(p["short"])}</span></div></figure>'

def tags(t):
    return '<ul class="tags">' + ''.join(f'<li>{html.escape(x)}</li>' for x in t) + '</ul>'

# ---------- index ----------
def index():
    h = head('Pablo Gutiérrez — Ingeniería electrónica, sistemas embebidos y diseño', S['meta'], '')
    h += f'''<header class="hero"><div class="herobg"><img src="img/header-bg.jpg" alt="Maqueta interactiva de Santiago iluminada"></div>
<div class="heroin"><p class="eyebrow">Portafolio 2026 · Santiago, Chile</p>
<h1>Pablo<br><em>Gutiérrez</em></h1>
<p class="lead">{S['hero']}</p>
<div class="btns"><a class="btn" href="#proyectos">Ver proyectos</a><a class="btn ghost" href="#contacto">Trabajemos juntos</a></div>
<ul class="facts">''' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in S['facts']) + '''</ul></div></header>
<section class="about wrap" id="sobre" data-reveal><p class="kicker">Sobre mí</p><div class="cols">''' + f'''<h2>{S['about_title']}</h2><div>''' + ''.join(f'<p>{x}</p>' for x in S['about']) + '''</div></div>
<div class="skills">''' + ''.join(f'<div><h4>{k}</h4><p>{v}</p></div>' for k, v in S['skills']) + '''</div></section>
<section class="wrap" id="proyectos"><div class="sechead" data-reveal><p class="kicker">Proyectos seleccionados</p><h2>Del circuito a la pieza terminada</h2></div>
<div class="grid">'''
    for p in P['projects']:
        h += f'''<a class="card{' wide' if p.get('wide') else ''}" href="proyectos/{p['slug']}.html" data-reveal>{cover(p, '')}
<div class="cbody"><div class="cmeta"><span>{p['num']}</span><span>{html.escape(p['context'])}</span></div>
<h3>{p['title']}</h3><p>{html.escape(p['summary'])}</p>{tags(p['tags'])}<span class="more">Ver caso →</span></div></a>'''
    h += '''</div></section>
<section class="wrap" id="exploraciones" data-reveal><div class="sechead"><p class="kicker">Laboratorio personal</p><h2>Exploraciones técnicas</h2></div><ul class="explore">'''
    h += ''.join(f'<li><h4>{a}</h4><p>{b}</p></li>' for a, b in S['explore'])
    h += '''</ul></section>
<section class="services" id="servicios"><div class="wrap" data-reveal><div class="sechead"><p class="kicker">Servicios freelance</p><h2>¿Tienes un proyecto? Lo diseño, lo programo y lo fabrico.</h2></div><div class="svc">'''
    h += ''.join(f'<div class="s"><span class="sn">{i+1:02d}</span><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(S['services']))
    h += f'''</div><p class="svcnote">{S['services_note']}</p></div></section>
<section class="wrap" id="trayectoria" data-reveal><div class="sechead"><p class="kicker">Trayectoria</p><h2>Experiencia y formación</h2></div><div class="tl2"><div><h4 class="colh">Experiencia</h4><ol class="tl">'''
    h += ''.join(f'<li><span class="when">{a}</span><div><h4>{b}</h4><p class="org">{c}</p><p>{d}</p></div></li>' for a, b, c, d in S['experience'])
    h += '</ol></div><div><h4 class="colh">Formación</h4><ol class="tl">'
    h += ''.join(f'<li><span class="when">{a}</span><div><h4>{b}</h4><p class="org">{c}</p><p>{d}</p></div></li>' for a, b, c, d in S['education'])
    h += f'''</ol></div></div></section>
<section class="contact" id="contacto"><div class="wrap" data-reveal><p class="kicker">Contacto</p><h2>Hablemos de tu <em>proyecto</em></h2>
<p class="lead">Disponible para cargos en ingeniería de hardware, sistemas embebidos, I+D y fabricación digital, y para proyectos freelance.</p>
<div class="clinks"><a href="mailto:{S['email']}">{S['email']}</a><a href="{S['linkedin']}" target="_blank" rel="noopener">LinkedIn ↗</a><a href="{S['github']}" target="_blank" rel="noopener">GitHub ↗</a></div></div></section>'''
    h += foot('')
    open(f'{OUT}/index.html', 'w', encoding='utf-8').write(h)

# ---------- project pages ----------
def page(i, p):
    root = '../'
    h = head(f"{html.unescape(p['title_plain'])} — Pablo Gutiérrez", p['summary'], root)
    h += f'''<article class="case"><header class="chead wrap"><a class="back" href="../index.html#proyectos">← Proyectos</a>
<p class="eyebrow">{p['num']} · {html.escape(p['context'])}</p><h1>{p['title']}</h1><p class="lead">{html.escape(p['summary'])}</p>
<dl class="specs">''' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in p['facts']) + f'''</dl></header>
<div class="wrap">{cover(p, root)}</div><div class="wrap cbodyx">'''
    for sec in p['sections']:
        h += f'<section data-reveal><h2>{sec["h"]}</h2>'
        for para in sec.get('p', []):
            h += f'<p>{para}</p>'
        if sec.get('list'):
            h += '<ul class="bul">' + ''.join(f'<li>{x}</li>' for x in sec['list']) + '</ul>'
        h += '</section>'
    if p.get('gallery'):
        h += '<section data-reveal><h2>Galería</h2><div class="gal">' + ''.join(media(m, root) for m in p['gallery']) + '</div></section>'
    if p.get('links'):
        h += '<section data-reveal><h2>Enlaces</h2><ul class="bul">' + ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t} ↗</a></li>' for t, u in p['links']) + '</ul></section>'
    h += '<section>' + tags(p['tags']) + '</section></div>'
    nx = P['projects'][(i + 1) % len(P['projects'])]
    h += f'<a class="next wrap" href="{nx["slug"]}.html"><span>Siguiente proyecto</span><b>{nx["title"]} →</b></a></article>'
    h += foot(root)
    open(f'{OUT}/proyectos/{p["slug"]}.html', 'w', encoding='utf-8').write(h)

os.makedirs(f'{OUT}/proyectos', exist_ok=True)
index()
for i, p in enumerate(P['projects']):
    page(i, p)
print('ok', len(P['projects']))
