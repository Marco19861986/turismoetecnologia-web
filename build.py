# Genera il sito statico di turismoetecnologia.eu in italiano (radice) e spagnolo (/es/).
# Articoli: content_it.py e content_es.py. Dopo ogni modifica: python3 build.py
import html, os
import content_it, content_es, books, apps, etsy

IG = "https://www.instagram.com/turismo.e.tecnologia/"
YT = "https://www.youtube.com/channel/UC4v-ynHtc9DeN1R7ZS5RUCQ"
SITE = "https://turismoetecnologia.eu/"
e = html.escape

L = {
 "it": dict(arts=content_it.ARTICOLI, base="", artdir="articoli", lang="it",
  mesi="gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre",
  nav=[("Home","index.html"),("Blog","blog.html"),("Libri","libri.html"),("Negozio","negozio.html"),("App","index.html#app"),("Community","index.html#community")], books_page="libri.html",
  bk_h="GeoGuest Academy", bk_kick="La collana di libri", bk_p="Manuali pratici per host e gestori di case vacanza: annunci, portali, recensioni e intelligenza artificiale. Brevi, concreti, da leggere in una sera e mettere in pratica il giorno dopo.", bk_formats=["Kindle","Copertina flessibile","Copertina rigida"], bk_buy="Acquista su Amazon", bk_vol="Vol.", bk_all="Vedi tutta la collana →", bk_note="Link diretti ad Amazon.it. I prezzi sono indicativi e possono cambiare su Amazon. Disponibili anche in spagnolo.", bk_title="Libri GeoGuest Academy",
  desc="Affitti brevi passo per passo: guide per host, community e app per chi affitta casa ai turisti.",
  foot="Affitti brevi, passo per passo. I contenuti sono informativi: per i casi specifici chiedi sempre al tuo Comune, alla tua Regione e al tuo commercialista. Domo è un personaggio creato con l'intelligenza artificiale.",
  read="Leggi l'articolo →", all="Tutti gli articoli →", more="Continua a leggere", tip="Il consiglio di Domo",
  note="Contenuto informativo. Regole e obblighi cambiano nel tempo e da Regione a Regione: verifica sempre sui siti ufficiali e, per i casi specifici, chiedi al tuo Comune o al tuo commercialista.",
  h1="Affitti brevi, passo per passo. Con l'aiuto della tecnologia.",
  lead="Turismo e TecnologIA è il punto di ritrovo per chi affitta casa ai turisti o vuole iniziare: guide semplici su regole, casa, foto e annunci, una community di host e le app che ti fanno risparmiare tempo.",
  cta1="Leggi il blog", cta2="Seguici su Instagram", bubbles=["Regole chiare","Foto che convincono","Più recensioni"],
  path_h="Il percorso dell'host", path_p="Sei tappe, nell'ordine giusto, dalla prima idea al primo ospite. Ogni settimana aggiungiamo guide nuove.",
  path_link="Leggi il percorso completo →",
  tappe=[("Le regole","Codici, sicurezza e ospiti"),("La casa","Arredo essenziale e home staging"),("Le foto","Foto ottime col telefono"),("L'annuncio","Titolo, descrizione, prezzo"),("I portali","Airbnb, Booking e gli altri"),("Accoglienza e IA","Check-in, messaggi, recensioni")],
  blog_h="Dal blog", apps_h="Le nostre app", apps_p="Dalla community nascono strumenti pratici per host e viaggiatori. Scopri come funzionano e scaricali.",
  soon="In arrivo",
  apps=[("GeoGuest","Strumenti per host e ospiti, pensati per chi gestisce case vacanza."),("FlyGuide","La guida per chi viaggia, che funziona anche offline, in aereo e senza connessione."),("Idiom App","Imparare le lingue con piccole sfide quotidiane, per viaggiare e accogliere meglio.")],
  comm_h="La community", comm_p="Ogni giorno un contenuto nuovo: reel, caroselli e Short con Domo. Scrivici le tue domande nei commenti: diventano i prossimi articoli.",
  ig_t="@turismo.e.tecnologia · reel e caroselli passo per passo", yt_t="Turismo e TecnologIA · Short e video", follow="Segui →", sub="Iscriviti →",
  blog_title="Il blog", blog_p="Guide semplici per chi affitta casa ai turisti o vuole iniziare. Un passo alla volta.",
  search="Sito di Turismo e TecnologIA: blog e community per host di affitti brevi, in italiano e spagnolo, con la mascotte Domo. Articoli passo per passo su regole, casa, foto e annunci, link a Instagram e YouTube e le app in arrivo."),
 "es": dict(arts=content_es.ARTICOLI, base="es/", artdir="articulos", lang="es",
  mesi="enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre",
  nav=[("Inicio","index.html"),("Blog","blog.html"),("Libros","libros.html"),("Tienda","tienda.html"),("Apps","index.html#apps"),("Comunidad","index.html#comunidad")], books_page="libros.html",
  bk_h="GeoGuest Academia", bk_kick="La colección de libros", bk_p="Manuales prácticos para anfitriones y gestores de viviendas vacacionales: anuncios, portales, reseñas e inteligencia artificial. Breves, concretos, para leer en una tarde y aplicar al día siguiente.", bk_formats=["Kindle","Tapa blanda","Tapa dura"], bk_buy="Comprar en Amazon", bk_vol="Vol.", bk_all="Ver toda la colección →", bk_note="Enlaces directos a Amazon.es. Los precios son orientativos y pueden cambiar en Amazon. También disponibles en italiano.", bk_title="Libros GeoGuest Academia",
  desc="Alquiler vacacional paso a paso: guías para anfitriones, comunidad y apps para quien alquila su casa a turistas.",
  foot="Alquiler vacacional, paso a paso. Los contenidos son informativos: para cada caso consulta siempre a tu ayuntamiento, a tu comunidad autónoma y a tu gestor. Domo es un personaje creado con inteligencia artificial.",
  read="Leer el artículo →", all="Todos los artículos →", more="Sigue leyendo", tip="El consejo de Domo",
  note="Contenido informativo. Las normas cambian con el tiempo y de una comunidad autónoma a otra: compruébalas siempre en las webs oficiales y, para tu caso concreto, consulta a tu ayuntamiento o a tu gestor.",
  h1="Alquiler vacacional, paso a paso. Con ayuda de la tecnología.",
  lead="Turismo e TecnologIA es el punto de encuentro para quien alquila su casa a turistas o quiere empezar: guías sencillas sobre normas, casa, fotos y anuncios, una comunidad de anfitriones y las apps que te ahorran tiempo.",
  cta1="Leer el blog", cta2="Síguenos en Instagram", bubbles=["Normas claras","Fotos que convencen","Más reseñas"],
  path_h="El camino del anfitrión", path_p="Seis etapas, en el orden correcto, de la primera idea al primer huésped. Cada semana añadimos guías nuevas.",
  path_link="Leer el camino completo →",
  tappe=[("Las normas","Licencia, registro y viajeros"),("La casa","Lo esencial y home staging"),("Las fotos","Fotos muy buenas con el móvil"),("El anuncio","Título, descripción, precio"),("Los portales","Airbnb, Booking y los demás"),("Acogida e IA","Check-in, mensajes, reseñas")],
  blog_h="Del blog", apps_h="Nuestras apps", apps_p="De la comunidad nacen herramientas prácticas para anfitriones y viajeros. Descubre cómo funcionan y consíguelas.",
  soon="Muy pronto",
  apps=[("GeoGuest","Herramientas para anfitriones y huéspedes, pensadas para quien gestiona viviendas vacacionales."),("FlyGuide","La guía para quien viaja, que funciona también sin conexión, en el avión."),("Idiom App","Aprender idiomas con pequeños retos diarios, para viajar y recibir mejor.")],
  comm_h="La comunidad", comm_p="Cada día un contenido nuevo con Domo. En Instagram y YouTube publicamos sobre todo en italiano; los contenidos en español van llegando aquí, al blog.",
  ig_t="@turismo.e.tecnologia · reels y carruseles paso a paso", yt_t="Turismo e TecnologIA · Shorts y vídeos", follow="Seguir →", sub="Suscribirse →",
  blog_title="El blog", blog_p="Guías sencillas para quien alquila su casa a turistas o quiere empezar. Paso a paso.",
  search="Web de Turismo e TecnologIA en español: blog y comunidad para anfitriones de alquiler vacacional, con la mascota Domo. Artículos paso a paso sobre normas, casa, fotos y anuncios, enlaces a Instagram y YouTube y las apps que llegan."),
}

def data_fmt(c, d):
    y, m, g = d.split("-"); return f"{int(g)} {c['mesi'].split()[int(m)-1]} {y}"

def alt_path(lang, page, key=None):
    """Percorso (dalla radice del sito) della stessa pagina nell'altra lingua."""
    o = "es" if lang == "it" else "it"; c = L[o]
    if key:
        a = next(x for x in c["arts"] if x["key"] == key)
        return f'{c["base"]}{c["artdir"]}/{a["slug"]}.html'
    return c["base"] + page

def page(c, title, desc, body, depth, current, self_path, other_path):
    root = "../" * depth
    links = "".join(f'<a href="{root}{c["base"]}{h}"{" aria-current=page" if t == current else ""}>{t}</a>' for t, h in c["nav"])
    o = "ES" if c["lang"] == "it" else "IT"
    it_p, es_p = (self_path, other_path) if c["lang"] == "it" else (other_path, self_path)
    return f"""<!DOCTYPE html>
<html lang="{c['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="{e(c['search'])}">
<meta name="description" content="{e(desc)}">
<link rel="alternate" hreflang="it" href="{SITE}{it_p}"><link rel="alternate" hreflang="es" href="{SITE}{es_p}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{SITE}logo.png">
<link rel="icon" href="{root}favicon.png"><link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap">
<link rel="stylesheet" href="{root}style.css"></head><body>
<header><div class="wrap"><a class="brand" href="{root}{c['base']}index.html"><img src="{root}logo.png" alt=""><span>Turismo e Tecnolog<b>IA</b></span></a><nav>{links}<a class="lang" href="{root}{other_path}" hreflang="{o.lower()}" lang="{o.lower()}">{o}</a></nav></div></header>
{body}
<footer><div class="wrap"><div><a class="brand" href="{root}{c['base']}index.html" style="color:#fff"><span>Turismo e Tecnolog<b>IA</b></span></a>
<small>{e(c['foot'])}</small></div>
<div><a href="{IG}">Instagram</a> · <a href="{YT}">YouTube</a> · <a href="{etsy.SHOP}">Etsy</a> · <a href="{root}{c['base']}blog.html">Blog</a> · <a href="{root}{other_path}">{'Español' if c['lang']=='it' else 'Italiano'}</a><br>© 2026 turismoetecnologia.eu</div></div></footer>
</body></html>"""

def card(c, a, root):
    return f'<a class="card" href="{root}{c["base"]}{c["artdir"]}/{a["slug"]}.html"><span class="tag">{e(a["tag"])} · {data_fmt(c, a["data"])}</span><h3>{e(a["titolo"])}</h3><p>{e(a["intro"])}</p><span class="more">{e(c["read"])}</span></a>'

ICONS = {
 "chat": '<path d="M12 14h36a6 6 0 0 1 6 6v18a6 6 0 0 1-6 6H28l-10 9v-9h-6a6 6 0 0 1-6-6V20a6 6 0 0 1 6-6z" fill="none" stroke="#ffb703" stroke-width="3"/><path d="M30 22l9 8h-3v8h-12v-8h-3z" fill="#ffb703"/>',
 "grid": '<g fill="none" stroke="#ffb703" stroke-width="3">' + "".join(f'<rect x="{8+x*16}" y="{12+y*14}" width="12" height="10" rx="2"/>' for x in range(3) for y in range(3)) + '</g><rect x="24" y="26" width="12" height="10" rx="2" fill="#ffb703"/>',
 "podium": '<path d="M30 6l3 6 6 1-4.5 4 1 6-5.5-3-5.5 3 1-6L21 13l6-1z" fill="#ffb703"/><rect x="22" y="28" width="16" height="24" fill="#ffb703"/><rect x="6" y="36" width="16" height="16" fill="none" stroke="#fff" stroke-width="2.5"/><rect x="38" y="40" width="16" height="12" fill="none" stroke="#fff" stroke-width="2.5"/><text x="30" y="45" font-size="12" font-weight="800" text-anchor="middle" fill="#0a1f44">1</text>',
 "heart": '<path d="M30 50S8 36 8 22a11 11 0 0 1 22-3 11 11 0 0 1 22 3c0 14-22 28-22 28z" fill="#ffb703"/>',
}
def cover(c, b):
    w = b["titolo"].replace("?", "?").split(" ")
    half = (len(w) + 1) // 2 if len(w) > 2 else 1
    l1, l2 = " ".join(w[:half]), " ".join(w[half:])
    return f'<div class="cover" aria-hidden="true"><small>{e(c["bk_h"])} · {c["bk_vol"]} {b["vol"]}</small><strong>{e(l1)}<em>{e(l2)}</em></strong><svg viewBox="0 0 60 56">{ICONS[b["icon"]]}</svg><span>★★★★★</span></div>'
def book_card(c, lang, b, full=True):
    st = books.STORE[lang]
    btns = "".join(f'<a class="fmt" href="{st}{a}" rel="noopener"><span>{e(n)}</span><b>€{p}</b></a>' for n, (a, p) in zip(c["bk_formats"], b["f"]))
    main = f'{st}{b["f"][0][0]}'
    return f'<article class="book">{cover(c,b)}<div class="binfo"><span class="tag">{c["bk_vol"]} {b["vol"]}</span><h3><a href="{main}" rel="noopener">{e(b["titolo"])}</a></h3><p class="bsub">{e(b["sub"])}</p>' + (f'<p>{e(b["desc"])}</p><div class="fmts">{btns}</div>' if full else f'<a class="btn" href="{main}" rel="noopener">{e(c["bk_buy"])}</a>') + '</div></article>'

HERO_CSS = """<style>
.hero{background:linear-gradient(160deg,#0a1f44 0%,#0c3a5a 55%,#0f5e6e 100%);color:#fff;position:relative;overflow:hidden}
.hero .wrap{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:32px;align-items:center}
.hero p{font-size:19px;color:#cfe0f3;max-width:52ch}
.hero .cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px}
.scene{position:relative;aspect-ratio:1/1;max-width:460px;justify-self:center;width:100%}
.scene .sun{position:absolute;inset:8%;border-radius:50%;background:radial-gradient(circle at 40% 35%,#14839a,#0f5e6e 60%,transparent 61%)}
.scene .domo{position:absolute;left:22%;bottom:4%;width:56%}
.scene .bub{position:absolute;background:#fff;color:#0a1f44;border-radius:14px;padding:8px 12px;font-weight:700;font-size:14px;box-shadow:0 8px 20px rgba(0,0,0,.25)}
.scene .b1{left:0;top:16%}.scene .b2{right:0;top:30%}.scene .b3{left:4%;bottom:30%}
.scene svg.lines{position:absolute;inset:0;width:100%;height:100%}
@media(max-width:760px){.hero .wrap{grid-template-columns:1fr}.scene{max-width:340px}}
.steps{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:12px;margin-top:28px}
.step{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px 16px}
.step b{display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:var(--navy);color:var(--gold);font-weight:800;margin-bottom:10px}
:root[data-theme=dark] .step b{background:var(--gold);color:var(--navy)}
.step span{display:block;color:var(--soft);font-size:15px}
@media(max-width:980px){.steps{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:560px){.steps{grid-template-columns:repeat(2,minmax(0,1fr))}}
.apps{background:var(--navy);color:#fff}
.apps .card{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.14);color:#fff}
.apps .card p{color:#c4d3ea}
.apps .soon{align-self:flex-start;background:var(--gold);color:var(--navy);font-size:13px;font-weight:800;border-radius:999px;padding:4px 12px;margin-bottom:14px}
.apps .ico{width:52px;height:52px;border-radius:14px;background:linear-gradient(135deg,#0f5e6e,#5eead4);display:grid;place-items:center;font-weight:800;font-size:22px;color:#0a1f44;margin-bottom:14px}
.comm .two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px;margin-top:20px}
.social{display:flex;flex-direction:column;justify-content:center;gap:12px;border-radius:20px;padding:28px;color:#fff;text-decoration:none}
.social.ig{background:linear-gradient(135deg,#0f5e6e,#0a1f44)}.social.yt{background:linear-gradient(135deg,#0a1f44,#0c3a5a)}
.social strong{font-size:24px}.social span{color:#cfe0f3}.social .go{color:var(--gold);font-weight:700}
@media(max-width:700px){.comm .two{grid-template-columns:1fr}}
.books{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,520px),1fr));gap:20px}
.book{display:grid;grid-template-columns:150px minmax(0,1fr);gap:20px;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:20px}
.book h3 a{text-decoration:none}.book .bsub{color:var(--soft);font-size:15px}.book .btn{margin-top:6px}
.cover{aspect-ratio:2/3;border-radius:6px 10px 10px 6px;background:linear-gradient(160deg,#0d2350,#0a1f44 60%,#0c3a5a);box-shadow:inset 6px 0 0 rgba(255,255,255,.08),0 10px 24px rgba(10,31,68,.35);color:#fff;display:flex;flex-direction:column;align-items:center;text-align:center;padding:12px 10px;gap:8px}
.cover small{font-size:9px;opacity:.7;line-height:1.2}.cover strong{font-size:17px;line-height:1.05;font-weight:800;text-transform:uppercase}.cover em{display:block;font-style:normal;color:var(--gold)}
.cover svg{width:56%;margin-top:auto}.cover span{color:var(--gold);font-size:10px;letter-spacing:2px;margin-bottom:6px}
.fmts{display:flex;flex-wrap:wrap;gap:8px}
.fmt{display:flex;flex-direction:column;min-width:120px;padding:10px 14px;border-radius:12px;border:1.5px solid var(--line);text-decoration:none;font-size:14px}
.fmt b{font-size:17px}.fmt:hover{border-color:var(--gold)}.fmt:first-child{background:var(--gold);color:var(--navy);border-color:var(--gold)}
@media(max-width:520px){.book{grid-template-columns:110px minmax(0,1fr);gap:14px;padding:14px}.cover strong{font-size:13px}}
</style>"""

def app_card(c, lang, x):
    t = apps.T[lang]; d = x[lang]
    if "url" in x:
        href, badge, cta, ext = x["url"], "geoguestpro.eu", t["visit"] + " →", ' rel="noopener"'
    else:
        href, badge, cta, ext = f'{t["dir"]}/{x["slug"]}.html', f'€{x["prezzo"]} · {t["once"]}', t["see"] + " →", ""
    return f'<a class="card" href="{href}"{ext} style="text-decoration:none"><div class="ico">{e(x["nome"][0])}</div><span class="soon">{e(badge)}</span><h3>{e(x["nome"])}</h3><p>{e(d.get("card", d["sub"]))}</p><span class="more" style="color:var(--gold);font-weight:700;margin-top:auto">{e(cta)}</span></a>'

APP_CSS = """<style>
.lp-hero{background:linear-gradient(135deg,#0a1f44,#0f5e6e);color:#fff}
.lp-hero .wrap{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:32px;align-items:center}
.lp-hero p{color:#c4d3ea;font-size:18px;max-width:58ch}
.buybox{background:#fff;color:var(--navy);border-radius:20px;padding:24px;box-shadow:0 18px 40px rgba(0,0,0,.25)}
.buybox .price{font-size:44px;font-weight:800}.buybox small{color:var(--soft)}
.buybox .btn{display:block;text-align:center;margin:14px 0 10px;font-size:18px;line-height:1.2;padding:15px 20px}
.lp-steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:18px}
.lp-steps div{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px}
.lp-steps b{display:inline-grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--gold);color:var(--navy);margin-bottom:8px}
.shots{display:flex;gap:18px;overflow-x:auto;padding-bottom:8px;scroll-snap-type:x mandatory}.shots img{height:440px;max-width:85vw;object-fit:contain;object-position:top;border-radius:22px;border:6px solid #0a1f44;background:#0a1f44;box-shadow:0 14px 30px rgba(10,31,68,.25);scroll-snap-align:start}
.lp-list{list-style:none;padding:0;display:grid;gap:10px}.lp-list li:before{content:"✓  ";color:var(--petrol);font-weight:800}
@media(max-width:760px){.lp-hero .wrap{grid-template-columns:1fr}}
</style>"""

def app_page(c, lang, x, depth):
    t = apps.T[lang]; d = x[lang]
    box = f'<div class="buybox"><div class="price">€{x["prezzo"]}</div><small>{e(t["once"])}</small><a class="btn" href="{x["buy"]}" rel="noopener">{e(t["buy"])}</a><small>{e(t["safe"])}</small></div>'
    return APP_CSS + f"""<section class="band lp-hero"><div class="wrap"><div><span style="color:var(--gold);font-weight:700">{e(c['apps_h'])}</span><h1>{e(x['nome'])}</h1><p><strong style="color:#fff">{e(d['sub'])}</strong></p><p>{e(d['p'])}</p></div>{box}</div></section>
""" + (f'<section class="band"><div class="wrap"><h2>{e(t["shots"])}</h2><div class="shots">' + "".join(f'<img src="{"../"*depth}img/app/{im}" alt="{e(x["nome"])}" loading="lazy">' for im in x["shots"]) + '</div></div></section>' if x.get("shots") else "") + f"""
<section class="band"{' style="padding-top:0"' if x.get("shots") else ''}><div class="wrap"><h2>{e(t['how'])}</h2><div class="lp-steps">""" + "".join(f'<div><b>{i+1}</b><h3>{e(a)}</h3><span>{e(b)}</span></div>' for i, (a, b) in enumerate(d["come"])) + f"""</div></div></section>
<section class="band" style="background:var(--card);border-top:1px solid var(--line)"><div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:28px;align-items:center"><div><h2>{e(t['get'])}</h2><ul class="lp-list">""" + "".join(f"<li>{e(v)}</li>" for v in d["cosa"]) + f"""</ul></div>{box}</div></section>"""

def build(lang):
    c = L[lang]; b = c["base"]; A = sorted(c["arts"], key=lambda a: a["data"], reverse=True)
    os.makedirs(b + c["artdir"], exist_ok=True)
    root1 = "../" if b else ""
    perc = next(a for a in A if a["key"] == "percorso")
    appid = "app" if lang == "it" else "apps"; commid = "community" if lang == "it" else "comunidad"
    home = HERO_CSS + f"""
<section class="band hero"><div class="wrap"><div>
<h1>{e(c['h1'])}</h1><p>{e(c['lead'])}</p>
<div class="cta"><a class="btn" href="blog.html">{e(c['cta1'])}</a><a class="btn ghost" href="{IG}">{e(c['cta2'])}</a></div></div>
<div class="scene" aria-hidden="true">
<svg class="lines" viewBox="0 0 100 100"><g fill="none" stroke="#5eead4" stroke-opacity=".45" stroke-width=".6"><path d="M2 20h18l6-6"/><path d="M98 60H80l-6 6"/><path d="M6 88h16l5-5"/></g><g fill="#5eead4" fill-opacity=".7"><circle cx="2" cy="20" r="1.4"/><circle cx="26" cy="14" r="1.4"/><circle cx="98" cy="60" r="1.4"/><circle cx="74" cy="66" r="1.4"/><circle cx="6" cy="88" r="1.4"/><circle cx="27" cy="83" r="1.4"/></g></svg>
<div class="sun"></div><img class="domo" src="{root1}domo.svg" alt="">
""" + "".join(f'<span class="bub b{i+1}">{e(t)}</span>' for i, t in enumerate(c["bubbles"])) + f"""
</div></div></section>
<section class="band"><div class="wrap"><h2>{e(c['path_h'])}</h2><p style="color:var(--soft);max-width:60ch">{e(c['path_p'])}</p>
<div class="steps">""" + "".join(f'<div class="step"><b>{i+1}</b><h3>{e(t)}</h3><span>{e(s)}</span></div>' for i, (t, s) in enumerate(c["tappe"])) + f"""</div>
<p style="margin-top:20px"><a href="{c['artdir']}/{perc['slug']}.html" style="font-weight:700">{e(c['path_link'])}</a></p></div></section>
<section class="band apps" id="{appid}"><div class="wrap"><h2>{e(c['apps_h'])}</h2><p style="color:#c4d3ea;max-width:60ch">{e(c['apps_p'])}</p>
<div class="grid" style="margin-top:24px">""" + "".join(app_card(c, lang, x) for x in apps.APPS) + f"""</div></div></section>
<section class="band" style="background:var(--card);border-block:1px solid var(--line)"><div class="wrap">
<div style="display:flex;justify-content:space-between;align-items:end;gap:16px;flex-wrap:wrap;margin-bottom:24px"><h2 style="margin:0">{e(c['blog_h'])}</h2><a href="blog.html" style="font-weight:700">{e(c['all'])}</a></div>
<div class="grid">{"".join(card(c, a, root1) for a in A[:3])}</div></div></section>
<section class="band comm" id="{commid}"><div class="wrap"><h2>{e(c['comm_h'])}</h2><p style="color:var(--soft);max-width:60ch">{e(c['comm_p'])}</p>
<div class="two"><a class="social ig" href="{IG}"><strong>Instagram</strong><span>{e(c['ig_t'])}</span><span class="go">{e(c['follow'])}</span></a>
<a class="social yt" href="{YT}"><strong>YouTube</strong><span>{e(c['yt_t'])}</span><span class="go">{e(c['sub'])}</span></a></div></div></section>
<section class="band" style="background:var(--card);border-top:1px solid var(--line);padding-block:32px"><div class="wrap" style="display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap">
<div><span class="tag" style="color:var(--petrol);font-weight:700">{e(c['bk_kick'])}</span><h2 style="margin:4px 0 6px;font-size:22px">{e(c['bk_h'])}</h2><p style="margin:0;color:var(--soft);max-width:60ch">{e(c['bk_p'])}</p></div>
<a class="btn" href="{c['books_page']}">{e(c['bk_all'])}</a></div></section>
<section class="band" style="background:var(--card);border-top:1px solid var(--line);padding-block:32px"><div class="wrap" style="display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap">
<div><span class="tag" style="color:var(--petrol);font-weight:700">{e(etsy.T[lang]['kick'])}</span><h2 style="margin:4px 0 6px;font-size:22px">{e(etsy.T[lang]['h'])}</h2><p style="margin:0;color:var(--soft);max-width:60ch">{e(etsy.T[lang]['p'])}</p></div>
<a class="btn" href="{etsy.T[lang]['page']}">{e(etsy.T[lang]['all'].replace(' Etsy','').replace('Vai al negozio','Vedi il negozio').replace('Ir a la tienda','Ver la tienda'))}</a></div></section>"""
    os.makedirs(b + "app", exist_ok=True)
    for x in apps.APPS:
        if "buy" in x:
            pth = f'app/{x["slug"]}.html'; oth = ("es/" if lang == "it" else "") + pth
            open(b + pth, "w").write(page(c, f'{x["nome"]} · Turismo e TecnologIA', x[lang]["sub"], app_page(c, lang, x, 2 if b else 1), 2 if b else 1, c["nav"][4][0], b + pth, oth))
    cur = c["nav"]
    open(b + "index.html", "w").write(page(c, "Turismo e TecnologIA", c["desc"], home, 1 if b else 0, cur[0][0], b + "index.html", alt_path(lang, "index.html")))
    blog = f"""<section class="band art-head"><div class="wrap"><h1>{e(c['blog_title'])}</h1><p>{e(c['blog_p'])}</p></div></section>
<section class="band"><div class="wrap"><div class="grid">{"".join(card(c, a, root1) for a in A)}</div></div></section>"""
    open(b + "blog.html", "w").write(page(c, f"{c['blog_title']} · Turismo e TecnologIA", c["desc"], blog, 1 if b else 0, "Blog", b + "blog.html", alt_path(lang, "blog.html")))
    bp = f"""<section class="band art-head"><div class="wrap"><span style="color:var(--gold);font-weight:700">{e(c['bk_kick'])}</span><h1>{e(c['bk_h'])}</h1><p>{e(c['bk_p'])}</p></div></section>
<section class="band"><div class="wrap"><div class="books">""" + "".join(book_card(c, lang, x) for x in books.LIBRI[lang]) + f"""</div><p class="note" style="max-width:none">{e(c['bk_note'])}</p></div></section>"""
    other = L["es" if lang == "it" else "it"]
    open(b + c["books_page"], "w").write(page(c, f"{c['bk_title']} · Turismo e TecnologIA", c["bk_p"], HERO_CSS + bp, 1 if b else 0, c["nav"][2][0], b + c["books_page"], other["base"] + other["books_page"]))
    tt = etsy.T[lang]; ot = etsy.T["es" if lang == "it" else "it"]
    cards = "".join(f'<a class="card" href="https://www.etsy.com/listing/{i}" rel="noopener" style="text-decoration:none"><span class="tag">{e(k)} · €{p}</span><h3>{e(n)}</h3><p>{e(d)}</p><span class="more">{e(tt["buy"])} →</span></a>' for i, n, d, p, k in etsy.PRODOTTI)
    sp = f"""<section class="band art-head"><div class="wrap"><span style="color:var(--gold);font-weight:700">{e(tt['kick'])}</span><h1>{e(tt['h'])}</h1><p>{e(tt['p'])}</p><p style="margin-top:18px"><a class="btn" href="{etsy.SHOP}" rel="noopener">{e(tt['all'])}</a></p></div></section>
<section class="band"><div class="wrap"><div class="grid">{cards}</div><p class="note" style="max-width:none">{e(tt['note'])}</p></div></section>"""
    open(b + tt["page"], "w").write(page(c, f"{tt['h']} · Turismo e TecnologIA", tt["p"], sp, 1 if b else 0, tt["nav"], b + tt["page"], other["base"] + ot["page"]))
    depth = 2 if b else 1; root = "../" * depth
    for a in A:
        parts = []
        for k, v in a["corpo"]:
            if k == "h": parts.append(f"<h2>{e(v)}</h2>")
            elif k == "p": parts.append(f"<p>{e(v)}</p>")
            elif k == "ul": parts.append("<ul>" + "".join(f"<li>{e(x)}</li>" for x in v) + "</ul>")
            elif k == "tip": parts.append(f'<div class="tip"><img src="{root}domo.svg" alt=""><div><strong>{e(c["tip"])}</strong><br>{e(v)}</div></div>')
        altri = [x for x in A if x is not a][:2]
        body = f"""<section class="band art-head"><div class="wrap"><span style="color:var(--gold);font-weight:700">{e(a["tag"])} · {data_fmt(c, a["data"])}</span><h1>{e(a["titolo"])}</h1><p>{e(a["intro"])}</p></div></section>
<article class="band"><div class="art">{"".join(parts)}
<p class="note">{e(c['note'])}</p></div></article>
<section class="band" style="background:var(--card);border-top:1px solid var(--line)"><div class="wrap"><h2>{e(c['more'])}</h2><div class="grid">{"".join(card(c, x, root) for x in altri)}</div></div></section>"""
        sp = f'{b}{c["artdir"]}/{a["slug"]}.html'
        open(sp, "w").write(page(c, f"{a['titolo']} · Turismo e TecnologIA", a["intro"], body, depth, "Blog", sp, alt_path(lang, None, a["key"])))
    return len(A)

print("it", build("it"), "es", build("es"))
