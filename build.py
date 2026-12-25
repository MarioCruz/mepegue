#!/usr/bin/env python3
"""Writes the four pages (home and privacy, in English and Spanish), robots.txt and
sitemap.xml. Edit the text in this file, then run:  python3 build.py

BASE is the public address of the site. Change it here if the site moves to its own
domain; all links between pages are relative and keep working either way.
"""
import os

BASE = "https://mepegueapp.com/"
EFFECTIVE = {"en": "25 December 2026", "es": "25 de diciembre de 2026"}
MAIL = '<a class="em" href="#" data-u="mario" data-d="mariothemaker.com">mario [at] mariothemaker [dot] com</a>'

T = {
 "en": dict(
  lang="en", other="es", other_label="Español", root="", up="es/",
  home="Home", how="How it works", help="Help", privacy="Privacy",
  title="Domino Score Keeper App — Me Pegué counts the dots",
  kw="Domino score keeper",
  desc="Me Pegué is a domino score keeper for iPhone and iPad. This dominoes scorekeeper counts the dots from a photo, double-six or double-nine, with no internet.",
  tag="The dominoes scorekeeper that counts the dots for you.",
  sub="Who won the round? Pick the team, then photograph the losing hand or enter the points yourself. Check the count before you add it to the winner’s score.",
  chips=["iPhone and iPad", "English and Español", "No account", "Works with no internet"],
  soon="Download on the App Store",
  how_h="How it works",
  steps=[("Set up the game", "Choose double-six or double-nine, then choose a winning score of 100 or 150. Shuffle, draw your hands, and tap <strong>Open scorecard</strong>."),
         ("Choose who won the round", "When the hand ends, tap <strong>End round</strong> on the scorecard. Under “Who won this round?”, tap the winning team’s name."),
         ("Count the losing hand", "Lay the remaining tiles face up and photograph them from straight above. The app circles each dot it counts. Or tap <strong>Enter points manually</strong> to enter a number or tap out the tiles."),
         ("Confirm the points", "Check the count and the team name, then tap the button to give that team the points. If the winner reaches the target, you’ll see the final score. Otherwise, you’ll return to the scorecard for the next round.")],
  shots_h="A look at the app",
  shots=[("02_board", "The End round button below the scorecard: Nosotros 67, Ellos 23"),
         ("winner", "Who won this round? The two choices are Nosotros and Ellos"),
         ("01_review", "The losing hand with the counted dots circled and a button to give the points to Nosotros"),
         ("03_tiles", "Manual entry: three tiles total 36 points for Nosotros"),
         ("04_win", "The game-over screen calling a pollona, with buttons to keep playing to 150 or 200"),
         ("05_share", "The share menu, coming in version 1.2: Share this game or Follow a game"),
         ("05_follow", "A second phone following the game: Nosotros 67, Ellos 23")],
  feat_h="Made for the domino table",
  feats=[("Counts from a photo", "Automatic dot counting with computer vision that runs on your phone."),
         ("You stay in charge", "Correct any count as a number, or by tapping out the tiles left in the hand."),
         ("Cuban-style scoring", "The teams start as Nosotros and Ellos. To use your own names, open settings on the scorecard."),
         ("Double-nine and double-six", "Works with both sets."),
         ("Rounds you can undo", "Every round is listed, and the last one can be undone."),
         ("Pollona", "The app calls it when the other side never scores."),
         ("The whole table can follow", "Coming in version 1.2: one iPhone or iPad keeps score and shares it over Bluetooth, and others nearby watch it update."),
         ("Keep playing", "Coming in version 1.2: after a win, add 50 or 100 to the target and carry on.")],
  help_h="Help and support",
  help_lead="Answers to the common questions. If yours isn't here, write to us.",
  faq=[("Is there an app to keep score in dominoes?",
        "<p>Yes. Me Pegué is a domino score keeper app for iPhone and iPad. It keeps score for two teams in double-six or double-nine dominoes, including the Cuban game, and can count the dots on the losing hand from a photo.</p>"),
       ("The count is wrong. What do I do?",
        "<p>In Number, tap minus or plus to correct the count. Or switch to Tiles and tap out the hand. Nothing is scored until you confirm the points for the team you picked.</p><p>For a clearer photo, lay the tiles face up in good light and shoot from straight above.</p>"),
       ("Which domino sets does it work with?", "<p>Double-nine and double-six sets with dots.</p>"),
       ("Can everyone at the table see the score?",
        "<p>Starting with version 1.2, yes, on iPhone and iPad. The scorekeeper taps the button with two people on the scorecard, then <strong>Share this game</strong>. The others tap the same button, then <strong>Follow a game</strong>. Allow Bluetooth when asked, and keep the phones near each other.</p><p>Only the scorekeeper can change the score. Anyone nearby who has the app can follow while you are sharing; tap <strong>Stop sharing</strong> to end it.</p>"),
       ("How do I change the language?", "<p>Open settings with the sliders button on the scoreboard and choose English, Español, or the same language as your phone.</p>"),
       ("I gave the points to the wrong team. How do I fix it?", "<p>Tap <strong>Undo last</strong> on the scorecard, or <strong>Undo the last round</strong> on the win screen. Tap End round again, pick the correct winner, and enter the points. To adjust just a team’s total, tap its score on the scorecard.</p>"),
       ("Where are my scores kept?", "<p>Only on your phone. There is no account and nothing is uploaded. Deleting the app deletes the scores.</p>"),
       ("Does it need the internet?", "<p>No. Everything, including counting the dots, happens on your phone.</p>"),
       ("What does \"me pegué\" mean?", "<p>It is what a Cuban player says on playing the last tile and winning the hand.</p>")],
  contact_h="Contact",
  contact="Questions, a photo it counted wrong, or an idea? Email " + MAIL + ".",
  made="Me Pegué · Made by Mario The Maker",
  p_title="Me Pegué — Privacy Policy",
  p_desc="Me Pegué privacy policy: no data collected, no accounts, no tracking, no servers. Photos are counted on your phone and never uploaded.",
  p_h1="Privacy Policy",
  p_meta="Effective {date} · Applies to the Me Pegué app for iPhone, iPad and Android.",
  p_short="<b>Short version:</b> Me Pegué does not collect your data. There are no accounts, no servers, no analytics and no tracking. The app never connects to the internet.",
  p_sections=[
   ("What Me Pegué accesses, and why",
    "<p>Me Pegué touches the camera and your photos only when you ask it to:</p><ul><li><b>Camera on iPhone and iPad.</b> If you tap Take a photo, the app asks for the Camera permission so you can photograph the dominoes. From version 1.2, the only other permission is Bluetooth, for sharing the score (below). You can decline, or turn it off later in Settings, and still use the app by choosing a photo or typing the count.</li><li><b>Camera on Android.</b> The camera needs no permission. If you tap Take a photo, your phone's own camera app opens, takes the picture, and hands that one picture back to Me Pegué.</li></ul><p>If you tap Choose a photo, you pick one picture through the photo picker built into your phone (Apple's on iPhone and iPad, Android's on Android). The app receives only that picture and has no access to the rest of your library.</p>"),
   ("What happens to your photos",
    "<p>A photo is used for one thing: counting the dots. The counting runs on your phone. The photo is not uploaded, not shared, and not saved by the app; it is discarded when you finish or close the round. On Android, a picture from the camera sits in the app's temporary storage only long enough to be counted, and is then deleted.</p>"),
   ("Sharing the score",
    "<p><b>Starting with version 1.2.</b> If you tap Share this game, your phone sends the score to phones near it over Bluetooth: the team names, the scores, the target, the domino set, games won and the last round's points. Nothing goes through the internet or any server, and photos are never sent. Anyone nearby who has the app can follow while you are sharing. It stops when you tap Stop sharing.</p><p>The app asks for Bluetooth (on Android, \"Nearby devices\") only when you tap Share or Follow.</p>"),
   ("What is stored",
    "<p>The app stores your games on your phone: team names, the points of each round, the target score, and your language choice. The app sends nothing from it anywhere, except the score to nearby phones while you are sharing.</p><p>If you have turned on your phone's own backup (iCloud on iPhone and iPad, Google backup on Android), that backup may include this saved game data, as it does for most apps. Backups are run by Apple or Google under your own account; the developer has no access to them.</p>"),
   ("What Me Pegué does not do",
    "<ul><li>It does <b>not</b> collect, sell or share personal data.</li><li>It does <b>not</b> use analytics, advertising or tracking tools.</li><li>It does <b>not</b> track you across apps or websites.</li><li>It has <b>no</b> accounts and needs no sign-in.</li><li>It makes <b>no</b> internet connections.</li></ul>"),
   ("Third parties",
    "<p>Me Pegué uses no third-party services or software kits and sends no data to the developer or any company.</p>"),
   ("This website",
    "<p>This site is hosted by GitHub Pages. Like any web server, GitHub's servers see the network address a visit comes from. The site has no analytics, no cookies and no forms, and the developer does not receive those server logs.</p>"),
   ("Children",
    "<p>Me Pegué is not directed at children and collects no personal information from anyone, of any age.</p>"),
   ("Your control and deleting data",
    "<p>You can turn off camera access (iPhone and iPad) or Bluetooth access in your phone's Settings at any time, and stop sharing inside the app. You can undo rounds or start a new game inside the app, and remove everything by deleting the app. The app keeps its data only on your phone, so deleting the app removes it. A copy in your own iCloud or Google backup, if you use one, is managed in your Apple or Google account.</p>"),
   ("Changes to this policy",
    "<p>If this policy changes, the new version will be posted on this page with a new effective date.</p>"),
   ("Contact", "<p>Questions about privacy in Me Pegué? Email " + MAIL + ".</p>"),
  ]),
 "es": dict(
  lang="es", other="en", other_label="English", root="../", up="../",
  home="Inicio", how="Cómo funciona", help="Ayuda", privacy="Privacidad",
  title="Anotador de dominó — Me Pegué cuenta los puntos",
  kw="Anotador de dominó",
  desc="Me Pegué es un anotador de dominó para iPhone y iPad. Cuenta los puntos de las fichas con una foto, en doble seis o doble nueve, y funciona sin internet.",
  tag="El anotador de dominó que cuenta los puntos por ti.",
  sub="¿Quién ganó la data? Elige al equipo y luego toma una foto de las fichas que le quedaron al equipo perdedor o ingresa los puntos a mano. Revisa la cuenta antes de sumarle los puntos al ganador.",
  chips=["iPhone y iPad", "Español e inglés", "Sin cuenta", "Funciona sin internet"],
  soon="Descárgalo en el App Store",
  how_h="Cómo funciona",
  steps=[("Prepara la partida", "Elige doble seis o doble nueve y una meta de 100 o 150 puntos. Cuando hayan mezclado y repartido las fichas, toca <strong>Abrir el marcador</strong>."),
         ("Elige quién ganó la data", "Al terminar la mano, toca <strong>Terminar ronda</strong> en el marcador. Cuando la app pregunte «¿Quién ganó esta ronda?», toca el nombre del equipo ganador."),
         ("Cuenta las fichas del equipo perdedor", "Pon las fichas que quedaron boca arriba y tómales una foto desde arriba. La app marca con un círculo cada punto que cuenta. También puedes tocar <strong>Ingresar puntos a mano</strong> para indicar el total o introducir las fichas una por una."),
         ("Confirma los puntos", "Revisa la cuenta y el nombre del equipo. Toca el botón para darle los puntos al ganador. Si llegó a la meta, verás el resultado final. Si no, volverás al marcador para la próxima data.")],
  shots_h="Un vistazo a la app",
  shots=[("02_board", "El botón Terminar ronda debajo del marcador: Nosotros 67, Ellos 23"),
         ("winner", "¿Quién ganó esta ronda? Las opciones son Nosotros y Ellos"),
         ("01_review", "Las fichas del equipo perdedor con los puntos marcados y un botón para darle los puntos a Nosotros"),
         ("03_tiles", "Ingreso manual: tres fichas suman 36 puntos para Nosotros"),
         ("04_win", "La pantalla de fin de partida cantando una pollona, con botones para seguir jugando a 150 o 200"),
         ("05_share", "El menú para compartir, en la versión 1.2: Compartir esta partida o Seguir una partida"),
         ("05_follow", "Otro teléfono siguiendo la partida: Nosotros 67, Ellos 23")],
  feat_h="Hecho para la mesa de dominó",
  feats=[("Cuenta con una foto", "Cuenta los puntos automáticamente con visión por computadora que corre en tu teléfono."),
         ("Tú mandas", "Corrige cualquier cuenta con un número o tocando las fichas que quedaron."),
         ("Se anota a lo cubano", "Los equipos empiezan como Nosotros y Ellos. Para cambiarles el nombre, abre los ajustes del marcador."),
         ("Doble nueve y doble seis", "Funciona con los dos juegos de fichas."),
         ("Datas que se pueden deshacer", "Cada data queda en la lista y la última se puede deshacer."),
         ("Toda la mesa puede seguirla", "Llega en la versión 1.2: un iPhone o iPad anota y comparte el marcador por Bluetooth, y los demás cercanos ven cómo cambia."),
         ("Sigan jugando", "Llega en la versión 1.2: después de ganar, súmale 50 o 100 a la meta y sigan.")],
  help_h="Ayuda y soporte",
  help_lead="Respuestas a las preguntas más comunes. Si la tuya no está, escríbenos.",
  faq=[("¿Hay una app para anotar los puntos del dominó?",
        "<p>Sí. Me Pegué es un anotador de dominó para iPhone y iPad. Lleva la puntuación de dos equipos en dominó doble seis o doble nueve, incluido el dominó cubano, y puede contar con una foto los puntos de las fichas del equipo perdedor.</p>"),
       ("La cuenta salió mal. ¿Qué hago?",
        "<p>En Número, toca menos o más para corregir la cuenta. También puedes cambiar a Fichas e introducir las fichas una por una. No se anota nada hasta que confirmas los puntos para el equipo que elegiste.</p><p>Para que la foto salga clara, pon las fichas boca arriba en un lugar con buena luz y tómales la foto desde arriba.</p>"),
       ("¿Con qué fichas funciona?", "<p>Con juegos doble nueve y doble seis de puntos.</p>"),
       ("¿Pueden todos en la mesa ver el marcador?",
        "<p>A partir de la versión 1.2, sí, en iPhone y iPad. El anotador toca el botón con dos personas en el marcador y luego <strong>Compartir esta partida</strong>. Los demás tocan el mismo botón y luego <strong>Seguir una partida</strong>. Permitan Bluetooth cuando lo pida y mantengan los teléfonos cerca.</p><p>Solo el anotador puede cambiar los puntos. Cualquier persona cerca que tenga la app puede seguir mientras compartes; toca <strong>Dejar de compartir</strong> para terminar.</p>"),
       ("¿Cómo cambio el idioma?", "<p>Abre los ajustes con el botón de controles del marcador y elige English, Español o el mismo idioma del teléfono.</p>"),
       ("Le di los puntos al otro equipo. ¿Cómo lo corrijo?", "<p>Toca <strong>Deshacer</strong> en el marcador o <strong>Deshacer la última data</strong> en la pantalla de fin de partida. Vuelve a tocar Terminar ronda, elige al equipo que ganó e ingresa los puntos. Si solo quieres ajustar el total de un equipo, toca su puntuación en el marcador.</p>"),
       ("¿Dónde se guardan mis puntos?", "<p>Solo en tu teléfono. No hay cuenta y no se sube nada. Si borras la app, se borran los puntos.</p>"),
       ("¿Necesita internet?", "<p>No. Todo, incluso contar los puntos, pasa en tu teléfono.</p>"),
       ("¿Qué quiere decir \"me pegué\"?", "<p>Es lo que dice un jugador cubano al poner su última ficha y ganar la data.</p>")],
  contact_h="Contacto",
  contact="¿Preguntas, una foto que contó mal, o una idea? Escribe a " + MAIL + ".",
  made="Me Pegué · Hecho por Mario The Maker",
  p_title="Me Pegué — Política de privacidad",
  p_desc="Política de privacidad de Me Pegué: no se recopilan datos, sin cuentas, sin rastreo, sin servidores. Las fotos se cuentan en tu teléfono y nunca se suben.",
  p_h1="Política de privacidad",
  p_meta="Vigente desde el {date} · Aplica a la app Me Pegué para iPhone, iPad y Android.",
  p_short="<b>En corto:</b> Me Pegué no recopila tus datos. No hay cuentas, ni servidores, ni analíticas, ni rastreo. La app nunca se conecta a internet.",
  p_sections=[
   ("A qué accede Me Pegué y por qué",
    "<p>Me Pegué toca la cámara y tus fotos solo cuando tú se lo pides:</p><ul><li><b>Cámara en iPhone y iPad.</b> Si tocas Tomar foto, la app pide el permiso de Cámara para que fotografíes las fichas. A partir de la versión 1.2, el único otro permiso es Bluetooth, para compartir el marcador (abajo). Puedes decir que no, o quitarlo después en Ajustes, y seguir usando la app eligiendo una foto o escribiendo la cuenta.</li><li><b>Cámara en Android.</b> La cámara no necesita ningún permiso. Si tocas Tomar foto, se abre la app de cámara de tu teléfono, toma la foto y le entrega esa sola foto a Me Pegué.</li></ul><p>Si tocas Elegir una foto, escoges una imagen con el selector de fotos de tu teléfono (el de Apple en iPhone y iPad, el de Android en Android). La app recibe solo esa imagen y no tiene acceso al resto de tu fototeca.</p>"),
   ("Qué pasa con tus fotos",
    "<p>Una foto se usa para una sola cosa: contar los puntos. La cuenta se hace en tu teléfono. La foto no se sube, no se comparte y la app no la guarda; se descarta cuando terminas o cierras la data. En Android, la foto de la cámara queda en el almacenamiento temporal de la app solo el tiempo necesario para contarla, y después se borra.</p>"),
   ("Compartir el marcador",
    "<p><b>A partir de la versión 1.2.</b> Si tocas Compartir esta partida, tu teléfono envía el marcador por Bluetooth a los teléfonos cercanos: los nombres de los equipos, los puntos, la meta, el juego de fichas, las partidas ganadas y los puntos de la última data. Nada pasa por internet ni por ningún servidor, y las fotos nunca se envían. Cualquier persona cerca que tenga la app puede seguir la partida mientras compartes. Se detiene cuando tocas Dejar de compartir.</p><p>La app pide Bluetooth (en Android, \"Dispositivos cercanos\") solo cuando tocas Compartir o Seguir.</p>"),
   ("Qué se guarda",
    "<p>La app guarda tus partidas en tu teléfono: los nombres de los equipos, los puntos de cada data, la meta de puntos y el idioma que elegiste. La app no envía nada de eso a ningún lado, salvo el marcador a los teléfonos cercanos mientras compartes.</p><p>Si tienes activada la copia de seguridad de tu teléfono (iCloud en iPhone y iPad, la copia de Google en Android), esa copia puede incluir estos datos de tus partidas, como pasa con casi todas las apps. Las copias las manejan Apple o Google en tu propia cuenta; el desarrollador no tiene acceso a ellas.</p>"),
   ("Lo que Me Pegué no hace",
    "<ul><li><b>No</b> recopila, vende ni comparte datos personales.</li><li><b>No</b> usa herramientas de analíticas, publicidad ni rastreo.</li><li><b>No</b> te rastrea en otras apps ni en sitios web.</li><li><b>No</b> tiene cuentas ni pide iniciar sesión.</li><li><b>No</b> hace conexiones a internet.</li></ul>"),
   ("Terceros",
    "<p>Me Pegué no usa servicios ni componentes de terceros y no envía datos al desarrollador ni a ninguna empresa.</p>"),
   ("Este sitio web",
    "<p>Este sitio está alojado en GitHub Pages. Como cualquier servidor web, los servidores de GitHub ven la dirección de red desde la que llega una visita. El sitio no tiene analíticas, ni cookies, ni formularios, y el desarrollador no recibe esos registros.</p>"),
   ("Menores",
    "<p>Me Pegué no está dirigida a menores y no recopila información personal de nadie, de ninguna edad.</p>"),
   ("Tu control y cómo borrar los datos",
    "<p>Puedes quitar el acceso a la cámara (iPhone y iPad) o a Bluetooth en los Ajustes de tu teléfono cuando quieras, y dejar de compartir dentro de la app. Puedes deshacer datas o empezar otra partida dentro de la app, y borrarlo todo eliminando la app. La app guarda sus datos solo en tu teléfono, así que al borrarla se borran. Una copia en tu propia copia de seguridad de iCloud o de Google, si la usas, se maneja desde tu cuenta de Apple o de Google.</p>"),
   ("Cambios a esta política",
    "<p>Si esta política cambia, la nueva versión se publicará en esta página con una nueva fecha de vigencia.</p>"),
   ("Contacto", "<p>¿Preguntas sobre la privacidad en Me Pegué? Escribe a " + MAIL + ".</p>"),
  ]),
}


def url(lang, page):
    return BASE + ("" if lang == "en" else "es/") + ("" if page == "index.html" else page)


def head(t, page, title, desc):
    a = t["root"] + "assets/"
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{url(l, page)}">\n' for l in ("en", "es"))
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url(t['lang'], page)}">
{alts}<link rel="alternate" hreflang="x-default" href="{url('en', page)}">
<link rel="icon" href="{a}icon.png">
<link rel="stylesheet" href="{a}style.css">
<meta property="og:title" content="{title}">
<meta property="og:site_name" content="Me Pegué">
<meta property="og:description" content="{t['tag']}">
<meta property="og:url" content="{url(t['lang'], page)}">
<meta property="og:image" content="{BASE}assets/og.png">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
"""


def chrome(t, page):
    a = t["root"] + "assets/"
    other = t["up"] + page
    top = f"""<header class="site">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="{a}icon.png" alt=""><span>Me Pegué</span></a>
    <nav>
      <a href="index.html#how">{t['how']}</a>
      <a href="index.html#help">{t['help']}</a>
      <a href="privacy.html">{t['privacy']}</a>
      <a class="lang" href="{other}" hreflang="{t['other']}" lang="{t['other']}">{t['other_label']}</a>
    </nav>
  </div>
</header>
"""
    foot = f"""<footer class="site">
  <div class="wrap">
    <p>{t['made']} · {MAIL}</p>
    <p><a href="index.html">{t['home']}</a> · <a href="index.html#help">{t['help']}</a> · <a href="privacy.html">{t['privacy']}</a> · <a href="{other}" hreflang="{t['other']}" lang="{t['other']}">{t['other_label']}</a></p>
  </div>
</footer>

<script src="{a}em.js" defer></script>
</body>
</html>
"""
    return top, foot


def home(t):
    a = t["root"] + "assets/"
    top, foot = chrome(t, "index.html")
    ld = f"""<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"SoftwareApplication","name":"Me Pegué","operatingSystem":"iOS","applicationCategory":"UtilitiesApplication","inLanguage":["en","es"],"description":"{t['desc']}","url":"{url(t['lang'], 'index.html')}","downloadUrl":"https://apps.apple.com/app/id6835237272","image":"{BASE}assets/icon.png","author":{{"@type":"Person","name":"Mario Cruz"}}}}
</script>
</head>
<body>
"""
    chips = "".join(f"<li>{c}</li>" for c in t["chips"])
    steps = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in t["steps"])
    shots = "".join(f'<div class="shot"><img src="{a}shots/{t["lang"]}_{n}.jpg" width="660" height="1434" loading="lazy" alt="{alt}"></div>' for n, alt in t["shots"])
    feats = "".join(f'<div class="feat"><h3>{h}</h3><p>{p}</p></div>' for h, p in t["feats"])
    faq = "".join(f'<details><summary>{q}</summary><div class="a">{ans}</div></details>' for q, ans in t["faq"])
    body = f"""<main>
<div class="wrap hero">
  <img class="app" src="{a}icon.png" width="120" height="120" alt="">
  <h1>Me Pegué <span class="kw">{t['kw']}</span></h1>
  <p class="tag">{t['tag']}</p>
  <p class="sub">{t['sub']}</p>
  <ul class="chips">{chips}</ul>
  <a class="soon" href="https://apps.apple.com/app/id6835237272">{t['soon']}</a>
</div>

<section id="how"><div class="wrap">
  <h2>{t['how_h']}</h2>
  <ol class="steps">{steps}</ol>
</div></section>

<section><div class="wrap">
  <h2>{t['shots_h']}</h2>
  <div class="shots">{shots}</div>
</div></section>

<section><div class="wrap">
  <h2>{t['feat_h']}</h2>
  <div class="grid">{feats}</div>
</div></section>

<section id="help"><div class="wrap">
  <h2>{t['help_h']}</h2>
  <p class="lead">{t['help_lead']}</p>
  <div class="faq">{faq}</div>
  <h2 style="margin-top:34px">{t['contact_h']}</h2>
  <p>{t['contact']}</p>
</div></section>
</main>

"""
    return head(t, "index.html", t["title"], t["desc"]) + ld + top + body + foot


def privacy(t):
    top, foot = chrome(t, "privacy.html")
    sections = "".join(f"<h2>{h}</h2>\n{b}\n" for h, b in t["p_sections"])
    body = f"""<main class="wrap prose" style="padding-top:44px;padding-bottom:30px">
  <h1>{t['p_h1']}</h1>
  <p class="meta">{t['p_meta'].format(date=EFFECTIVE[t['lang']])}</p>
  <div class="callout"><p>{t['p_short']}</p></div>
{sections}</main>

"""
    return head(t, "privacy.html", t["p_title"], t["p_desc"]) + "</head>\n<body>\n" + top + body + foot


here = os.path.dirname(os.path.abspath(__file__))
for lang, t in T.items():
    folder = here if lang == "en" else os.path.join(here, "es")
    os.makedirs(folder, exist_ok=True)
    open(os.path.join(folder, "index.html"), "w").write(home(t))
    open(os.path.join(folder, "privacy.html"), "w").write(privacy(t))

pages = [url(l, p) for p in ("index.html", "privacy.html") for l in ("en", "es")]
open(os.path.join(here, "sitemap.xml"), "w").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{p}</loc></url>\n" for p in pages) + "</urlset>\n")
bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-Web", "PerplexityBot",
        "Google-Extended", "Applebot", "Applebot-Extended", "Bingbot"]
open(os.path.join(here, "robots.txt"), "w").write(
    "User-agent: *\nAllow: /\n\n# AI and answer-engine crawlers are welcome\n"
    + "".join(f"User-agent: {b}\nAllow: /\n" for b in bots) + f"\nSitemap: {BASE}sitemap.xml\n")
print("wrote", len(pages), "pages for", BASE)
