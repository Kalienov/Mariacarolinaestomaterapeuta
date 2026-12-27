#!/usr/bin/env python3
"""
Gera as 5 versões do site (pt-BR, en-US, es, fr, de) a partir de um único
modelo. Para mudar um texto: edite o dicionário do idioma e rode
    python3 gerar_paginas.py
na pasta do site. Para mudar a estrutura: edite MODELO (vale para todas).
"""
import re
from pathlib import Path
from string import Template
from urllib.parse import quote

PASTA = Path(__file__).resolve().parent
VERSAO_CSS = "10"   # aumente sempre que mudar o styles.css

APPSTORE_BR = "https://apps.apple.com/br/app/nina-foot-care/id6757705256"
APPSTORE_INTL = "https://apps.apple.com/app/id6757705256"   # abre a loja do país de quem acessa
PLAYSTORE = "https://play.google.com/store/apps/details?id=com.meuapp2"

# ---------------------------------------------------------------------------
# Idiomas: código, arquivo, sigla do menu, bandeira, nome no menu
# ---------------------------------------------------------------------------
IDIOMAS = [
    dict(cod="pt", lang="pt-BR", arquivo="index.html", sigla="PT-BR", bandeira="br", nome="Português"),
    dict(cod="en", lang="en-US", arquivo="en.html",    sigla="US",    bandeira="us", nome="English"),
    dict(cod="es", lang="es",    arquivo="es.html",    sigla="ES",    bandeira="es", nome="Español"),
    dict(cod="fr", lang="fr",    arquivo="fr.html",    sigla="FR",    bandeira="fr", nome="Français"),
    dict(cod="de", lang="de",    arquivo="de.html",    sigla="DE",    bandeira="de", nome="Deutsch"),
]

# ---------------------------------------------------------------------------
# Textos de cada idioma
# ---------------------------------------------------------------------------
TEXTOS = {
    "pt": dict(
        titulo="Maria Carolina | Estomaterapeuta em Franca-SP",
        descricao="Maria Carolina, estomaterapeuta em Franca-SP (Coren-SP 283678), criadora do app gratuito Nina Foot Care: pé diabético, colostomias, tratamento de feridas complexas, laserterapia e ozonioterapia.",
        menu_rotulo="Selecionar idioma",
        menu_atual="Idioma atual: Português (Brasil). Clique para trocar o idioma",
        logo="logo-maria-carolina.svg",
        h1="Maria Carolina – Estomaterapeuta",
        foto_alt="Foto de Maria Carolina",
        criadora="Criadora do aplicativo",
        itens=["Avaliação do pé diabético", "100% gratuito", "Funciona off-line",
               "Interface intuitiva com guias e vídeos", "Permite exportar relatórios",
               "Calculadoras ITB/SINBAD/WIfI/IDSA", "Atualizado com as diretrizes da IWGDF",
               "Disponível para Android e iOS em cinco idiomas"],
        video_titulo="Vídeo demonstrativo",
        video_aria="Vídeo demonstrativo do aplicativo Nina Foot Care",
        video_sem_suporte="Seu navegador não reproduz vídeos.",
        video_link="Clique aqui para assistir.",
        baixe="Baixe agora",
        appstore=APPSTORE_BR, qr_apple="qr-appstore.svg",
        playstore=PLAYSTORE, qr_google="qr-playstore.svg",
        qr_apple_alt="QR code para baixar o Nina Foot Care na App Store",
        qr_google_alt="QR code para baixar o Nina Foot Care no Google Play",
        selo_apple="Appstore.png", selo_google="Playstore.png",
        selo_apple_alt="Baixar o Nina Foot Care na App Store",
        selo_google_alt="Baixar o Nina Foot Care no Google Play",
        contato="Contato",
        whats_titulo="Agende seu atendimento",
        whats_linha="(17) 99717-7395 · Franca-SP",
        whats_msg="Olá, tenho interesse em agendar uma consulta",
        whats_aria="Agende seu atendimento pelo WhatsApp: (17) 99717-7395, Franca-SP",
        insta="Me siga no Instagram",
        email_texto="Enviar e-mail para",
        especialidades="Especialidades",
        servicos=["Pé diabético", "Colostomias", "Tratamento de feridas complexas", "Laserterapia", "Ozonioterapia"],
        depoimentos="Depoimentos",
        depoimento_alt="Depoimento da cliente",
        rodape="Desenvolvido por André Luís (2023)",
    ),
    "en": dict(
        titulo="Maria Carolina | Stomatherapist in Franca, SP – Brazil",
        descricao="Maria Carolina, stomatherapist in Franca, SP, Brazil (Coren-SP 283678), creator of the free Nina Foot Care app: diabetic foot, colostomies, complex wound care, laser therapy and ozone therapy.",
        menu_rotulo="Select language",
        menu_atual="Current language: English (US). Click to change the language",
        logo="logo-maria-carolina-en.svg",
        h1="Maria Carolina – Stomatherapist",
        foto_alt="Photo of Maria Carolina",
        criadora="Creator of the app",
        itens=["Diabetic foot assessment", "100% free", "Works offline",
               "Intuitive interface with guides and videos", "Exportable reports",
               "ABI/SINBAD/WIfI/IDSA calculators", "Updated with the IWGDF guidelines",
               "Available for Android and iOS in five languages"],
        video_titulo="Demo video",
        video_aria="Demo video of the Nina Foot Care app",
        video_sem_suporte="Your browser does not support video playback.",
        video_link="Click here to watch.",
        baixe="Download now",
        appstore=APPSTORE_INTL, qr_apple="qr-appstore-intl.svg",
        playstore=PLAYSTORE + "&hl=en_US", qr_google="qr-playstore-en.svg",
        qr_apple_alt="QR code to download Nina Foot Care on the App Store",
        qr_google_alt="QR code to download Nina Foot Care on Google Play",
        selo_apple="Appstore.png", selo_google="Playstore.png",
        selo_apple_alt="Download Nina Foot Care on the App Store",
        selo_google_alt="Get Nina Foot Care on Google Play",
        contato="Contact",
        whats_titulo="Book an appointment",
        whats_linha="+55 (17) 99717-7395 · Franca, SP – Brazil",
        whats_msg="Hello, I would like to book an appointment",
        whats_aria="Book an appointment on WhatsApp: +55 (17) 99717-7395, Franca, SP, Brazil",
        insta="Follow me on Instagram",
        email_texto="Send an email to",
        especialidades="Specialties",
        servicos=["Diabetic foot", "Colostomies", "Complex wound care", "Laser therapy", "Ozone therapy"],
        depoimentos="Testimonials",
        depoimento_alt="Testimonial from client",
        rodape="Developed by André Luís (2023)",
    ),
    "es": dict(
        titulo="Maria Carolina | Estomaterapeuta en Franca, SP – Brasil",
        descricao="Maria Carolina, estomaterapeuta en Franca, SP, Brasil (Coren-SP 283678), creadora de la aplicación gratuita Nina Foot Care: pie diabético, colostomías, tratamiento de heridas complejas, laserterapia y ozonoterapia.",
        menu_rotulo="Seleccionar idioma",
        menu_atual="Idioma actual: español. Haz clic para cambiar el idioma",
        logo="logo-maria-carolina.svg",   # "Estomaterapeuta" é igual em espanhol
        h1="Maria Carolina – Estomaterapeuta",
        foto_alt="Foto de Maria Carolina",
        criadora="Creadora de la aplicación",
        itens=["Evaluación del pie diabético", "100 % gratuita", "Funciona sin conexión",
               "Interfaz intuitiva con guías y vídeos", "Permite exportar informes",
               "Calculadoras ITB/SINBAD/WIfI/IDSA", "Actualizada según las guías del IWGDF",
               "Disponible para Android e iOS en cinco idiomas"],
        video_titulo="Vídeo de demostración",
        video_aria="Vídeo de demostración de la aplicación Nina Foot Care",
        video_sem_suporte="Tu navegador no puede reproducir vídeos.",
        video_link="Haz clic aquí para verlo.",
        baixe="Descárgala ahora",
        appstore=APPSTORE_INTL, qr_apple="qr-appstore-intl.svg",
        playstore=PLAYSTORE + "&hl=es", qr_google="qr-playstore-es.svg",
        qr_apple_alt="Código QR para descargar Nina Foot Care en la App Store",
        qr_google_alt="Código QR para descargar Nina Foot Care en Google Play",
        selo_apple="Appstore.png", selo_google="Playstore.png",
        selo_apple_alt="Descargar Nina Foot Care en la App Store",
        selo_google_alt="Disponible en Google Play: Nina Foot Care",
        contato="Contacto",
        whats_titulo="Agenda tu cita",
        whats_linha="+55 (17) 99717-7395 · Franca, SP – Brasil",
        whats_msg="Hola, me gustaría agendar una consulta",
        whats_aria="Agenda tu cita por WhatsApp: +55 (17) 99717-7395, Franca, SP, Brasil",
        insta="Sígueme en Instagram",
        email_texto="Enviar un correo a",
        especialidades="Especialidades",
        servicos=["Pie diabético", "Colostomías", "Tratamiento de heridas complejas", "Laserterapia", "Ozonoterapia"],
        depoimentos="Testimonios",
        depoimento_alt="Testimonio de la clienta",
        rodape="Desarrollado por André Luís (2023)",
    ),
    "fr": dict(
        titulo="Maria Carolina | Stomathérapeute à Franca, SP – Brésil",
        descricao="Maria Carolina, stomathérapeute à Franca, SP, Brésil (Coren-SP 283678), créatrice de l’application gratuite Nina Foot Care : pied diabétique, colostomies, traitement des plaies complexes, laserthérapie et ozonothérapie.",
        menu_rotulo="Choisir la langue",
        menu_atual="Langue actuelle : français. Cliquez pour changer de langue",
        logo="logo-maria-carolina-fr.svg",
        h1="Maria Carolina – Stomathérapeute",
        foto_alt="Photo de Maria Carolina",
        criadora="Créatrice de l’application",
        itens=["Évaluation du pied diabétique", "100 % gratuite", "Fonctionne hors ligne",
               "Interface intuitive avec guides et vidéos", "Export de rapports",
               "Calculateurs IPS/SINBAD/WIfI/IDSA", "Conforme aux recommandations de l’IWGDF",
               "Disponible sur Android et iOS en cinq langues"],
        video_titulo="Vidéo de démonstration",
        video_aria="Vidéo de démonstration de l’application Nina Foot Care",
        video_sem_suporte="Votre navigateur ne peut pas lire les vidéos.",
        video_link="Cliquez ici pour la regarder.",
        baixe="Téléchargez-la",
        appstore=APPSTORE_INTL, qr_apple="qr-appstore-intl.svg",
        playstore=PLAYSTORE + "&hl=fr", qr_google="qr-playstore-fr.svg",
        qr_apple_alt="Code QR pour télécharger Nina Foot Care dans l’App Store",
        qr_google_alt="Code QR pour télécharger Nina Foot Care sur Google Play",
        selo_apple="Appstore.png", selo_google="Playstore.png",
        selo_apple_alt="Télécharger Nina Foot Care dans l’App Store",
        selo_google_alt="Disponible sur Google Play : Nina Foot Care",
        contato="Contact",
        whats_titulo="Prenez rendez-vous",
        whats_linha="+55 (17) 99717-7395 · Franca, SP – Brésil",
        whats_msg="Bonjour, je souhaiterais prendre rendez-vous",
        whats_aria="Prenez rendez-vous sur WhatsApp : +55 (17) 99717-7395, Franca, SP, Brésil",
        insta="Suivez-moi sur Instagram",
        email_texto="Envoyer un e-mail à",
        especialidades="Spécialités",
        servicos=["Pied diabétique", "Colostomies", "Traitement des plaies complexes", "Laserthérapie", "Ozonothérapie"],
        depoimentos="Témoignages",
        depoimento_alt="Témoignage de la patiente",
        rodape="Développé par André Luís (2023)",
    ),
    "de": dict(
        titulo="Maria Carolina | Stomatherapeutin in Franca, SP – Brasilien",
        descricao="Maria Carolina, Stomatherapeutin in Franca, SP, Brasilien (Coren-SP 283678), Entwicklerin der kostenlosen App Nina Foot Care: diabetischer Fuß, Kolostomien, Behandlung komplexer Wunden, Lasertherapie und Ozontherapie.",
        menu_rotulo="Sprache wählen",
        menu_atual="Aktuelle Sprache: Deutsch. Klicken, um die Sprache zu ändern",
        logo="logo-maria-carolina-de.svg",
        h1="Maria Carolina – Stomatherapeutin",
        foto_alt="Foto von Maria Carolina",
        criadora="Entwicklerin der App",
        itens=["Beurteilung des diabetischen Fußes", "100 % kostenlos", "Funktioniert offline",
               "Intuitive Oberfläche mit Anleitungen und Videos", "Export von Berichten",
               "ABI-, SINBAD-, WIfI- und IDSA-Rechner", "Aktualisiert nach den IWGDF-Leitlinien",
               "Für Android und iOS in fünf Sprachen verfügbar"],
        video_titulo="Demovideo",
        video_aria="Demovideo der App Nina Foot Care",
        video_sem_suporte="Ihr Browser kann keine Videos abspielen.",
        video_link="Hier klicken, um es anzusehen.",
        baixe="Jetzt herunterladen",
        appstore=APPSTORE_INTL, qr_apple="qr-appstore-intl.svg",
        playstore=PLAYSTORE + "&hl=de", qr_google="qr-playstore-de.svg",
        qr_apple_alt="QR-Code zum Herunterladen von Nina Foot Care im App Store",
        qr_google_alt="QR-Code zum Herunterladen von Nina Foot Care bei Google Play",
        selo_apple="Appstore.png", selo_google="Playstore.png",
        selo_apple_alt="Nina Foot Care im App Store laden",
        selo_google_alt="Nina Foot Care bei Google Play herunterladen",
        contato="Kontakt",
        whats_titulo="Termin vereinbaren",
        whats_linha="+55 (17) 99717-7395 · Franca, SP – Brasilien",
        whats_msg="Hallo, ich möchte gerne einen Termin vereinbaren",
        whats_aria="Termin per WhatsApp vereinbaren: +55 (17) 99717-7395, Franca, SP, Brasilien",
        insta="Folgen Sie mir auf Instagram",
        email_texto="E-Mail senden an",
        especialidades="Fachgebiete",
        servicos=["Diabetischer Fuß", "Kolostomien", "Behandlung komplexer Wunden", "Lasertherapie", "Ozontherapie"],
        depoimentos="Erfahrungsberichte",
        depoimento_alt="Erfahrungsbericht der Patientin",
        rodape="Entwickelt von André Luís (2023)",
    ),
}

EMAIL = "ninafootcare@carolestoma.com.br"
SERVICOS_IMG = ["pediabetico.jpg", "Colostomia.png", "ferida.png", "Laser.png", "ozonio.png"]
CLIENTES = ["Carine", "Carol", "Viviane"]

MODELO = Template("""<!DOCTYPE html>
<html lang="$lang">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">

    <!-- Segurança: só permite carregar arquivos do próprio site e as fontes do Google.
         Nenhum script é permitido, o que bloqueia a maior parte dos ataques de injeção (XSS). -->
    <meta http-equiv="Content-Security-Policy"
          content="default-src 'self'; img-src 'self' data:; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; script-src 'none'; object-src 'none'; base-uri 'self'; form-action 'none'; upgrade-insecure-requests">
    <meta name="referrer" content="strict-origin-when-cross-origin">

    <title>$titulo</title>
    <meta name="description" content="$descricao">
    <meta name="theme-color" content="#e1306c">

    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Castoro+Titling&family=Nunito+Sans:wght@400;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="styles.css?v=$versao_css">
</head>
<body>
    <!-- Menu de idiomas (canto superior direito) -->
    <nav class="idiomas" aria-label="$menu_rotulo">
        <details class="idiomas__menu">
            <summary class="idiomas__atual" aria-label="$menu_atual">
                <span>$sigla</span>
                <img src="./Midia/Bandeiras/$bandeira.svg" alt="" width="30" height="21">
                <svg class="idiomas__seta" viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1.5 6 6.5 11 1.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
            </summary>
            <ul class="idiomas__lista">
$menu_itens
            </ul>
        </details>
    </nav>

    <main>
        <!-- Apresentação -->
        <header class="hero">
            <h1 class="sr-only">$h1</h1>
            <div class="hero__marca">
                <img class="hero__logo" src="./Midia/Logos/$logo" alt="$h1" width="$logo_w" height="$logo_h">
            </div>
            <p class="hero__coren">Coren-SP 283678</p>
            <img class="hero__foto" src="./Midia/Fotos/3.png" alt="$foto_alt">
        </header>

        <!-- Aplicativo Nina Foot Care (destaque) -->
        <section class="card app-destaque" aria-labelledby="titulo-app">
            <h2 id="titulo-app" class="app-destaque__titulo">
                <span class="app-destaque__criadora">$criadora</span>
                <img class="app-destaque__logo" src="./Midia/Logos/logo-nina-foot-care.png"
                     width="640" height="620" alt="Nina Foot Care">
            </h2>
            <ul class="app-destaque__lista">
$itens
            </ul>

            <!-- Vídeo demonstrativo (formato vertical de celular) -->
            <p class="app-destaque__chamada">$video_titulo</p>
            <div class="app-destaque__video">
                <video controls playsinline preload="metadata" aria-label="$video_aria">
                    <source src="./Midia/Videos/VideodemonstrativoPT.mp4#t=0.1" type="video/mp4">
                    $video_sem_suporte
                    <a href="./Midia/Videos/VideodemonstrativoPT.mp4">$video_link</a>
                </video>
            </div>

            <p class="app-destaque__chamada app-destaque__chamada--baixar">$baixe</p>
            <div class="lojas">
                <div class="loja-coluna">
                    <a class="qr" href="$appstore" target="_blank" rel="noopener noreferrer">
                        <img src="./Midia/QRCodes/$qr_apple" width="132" height="132" alt="$qr_apple_alt">
                    </a>
                    <a class="loja" href="$appstore" target="_blank" rel="noopener noreferrer">
                        <img class="loja__selo loja__selo--apple" src="./Midia/Logos/$selo_apple?v=2" alt="$selo_apple_alt">
                    </a>
                </div>
                <div class="loja-coluna">
                    <a class="qr" href="$playstore" target="_blank" rel="noopener noreferrer">
                        <img src="./Midia/QRCodes/$qr_google" width="132" height="132" alt="$qr_google_alt">
                    </a>
                    <a class="loja" href="$playstore" target="_blank" rel="noopener noreferrer">
                        <img class="loja__selo loja__selo--google" src="./Midia/Logos/$selo_google?v=2" alt="$selo_google_alt">
                    </a>
                </div>
            </div>
        </section>

        <!-- Contato -->
        <section class="card contato" aria-labelledby="titulo-contato">
            <h2 id="titulo-contato" class="titulo-secao">$contato</h2>
            <div class="botoes botoes--coluna">
                <a class="btn btn--whats btn--grande"
                   href="https://wa.me/5517997177395?text=$whats_msg_url"
                   target="_blank" rel="noopener noreferrer"
                   aria-label="$whats_aria">
                    <img src="./Midia/Logos/whatsapp.svg" alt="" width="34" height="34">
                    <span class="btn__texto-duplo">
                        <strong>$whats_titulo</strong>
                        <small>$whats_linha</small>
                    </span>
                </a>
                <a class="btn btn--insta"
                   href="https://www.instagram.com/mariacarolinaestomaterapeuta/"
                   target="_blank" rel="noopener noreferrer">
                    <img src="./Midia/Logos/instagram-seeklogo.com.svg" alt="" width="34" height="34">
                    <span>$insta</span>
                </a>
                <a class="btn btn--email btn--grande" href="mailto:$email">
                    <svg class="btn__icone-email" viewBox="0 0 24 24" aria-hidden="true">
                        <rect x="2.5" y="5" width="19" height="14" rx="2.5" fill="none" stroke="currentColor" stroke-width="2"/>
                        <path d="m3.5 6.5 8.5 6.5 8.5-6.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                    </svg>
                    <span class="btn__texto-duplo">
                        <strong>$email_texto</strong>
                        <small class="btn__email">$email_quebra</small>
                    </span>
                </a>
            </div>
        </section>

        <!-- Especialidades -->
        <section class="servicos" aria-labelledby="titulo-servicos">
            <h2 id="titulo-servicos" class="titulo-secao">$especialidades</h2>
            <ul class="servicos__grade">
$servicos
            </ul>
        </section>

        <!-- Depoimentos -->
        <section class="depoimentos" aria-labelledby="titulo-depoimentos">
            <h2 id="titulo-depoimentos" class="titulo-secao">$depoimentos</h2>
            <div class="depoimentos__grade">
$clientes
            </div>
        </section>
    </main>

    <footer class="rodape">
        <p>$rodape</p>
    </footer>
</body>
</html>
""")


def tamanho_svg(nome):
    """Lê largura e altura do viewBox do logo (para reservar o espaço certo)."""
    texto = (PASTA / "Midia" / "Logos" / nome).read_text(encoding="utf-8")
    _, _, w, h = re.search(r'viewBox="([^"]+)"', texto).group(1).split()
    return w, h


def gerar():
    for idioma in IDIOMAS:
        t = dict(TEXTOS[idioma["cod"]])
        outros = [i for i in IDIOMAS if i is not idioma]
        t["menu_itens"] = "\n".join(
            f'                <li><a href="{o["arquivo"]}" hreflang="{o["lang"]}" lang="{o["lang"]}">'
            f'<span class="idiomas__sigla">{o["sigla"]}</span>'
            f'<img src="./Midia/Bandeiras/{o["bandeira"]}.svg" alt="" width="30" height="21">'
            f'<span class="idiomas__nome">{o["nome"]}</span></a></li>'
            for o in outros)
        t["itens"] = "\n".join(f"                <li>{i}</li>" for i in t.pop("itens"))
        t["servicos"] = "\n".join(
            f'                <li class="servico">\n'
            f'                    <img src="./Midia/Servicos/{img}" alt="">\n'
            f'                    <h3>{nome}</h3>\n'
            f'                </li>'
            for img, nome in zip(SERVICOS_IMG, t.pop("servicos")))
        t["clientes"] = "\n".join(
            f'                <img src="./Midia/Clientes/{c}.png" alt="{t["depoimento_alt"]} {c}" loading="lazy">'
            for c in CLIENTES)
        t["logo_w"], t["logo_h"] = tamanho_svg(t["logo"])
        t["whats_msg_url"] = quote(t["whats_msg"])
        t.update(lang=idioma["lang"], sigla=idioma["sigla"], bandeira=idioma["bandeira"],
                 email=EMAIL, email_quebra=EMAIL.replace("@", "@<wbr>"), versao_css=VERSAO_CSS)
        (PASTA / idioma["arquivo"]).write_text(MODELO.substitute(t), encoding="utf-8")
        print("gerado:", idioma["arquivo"])


if __name__ == "__main__":
    gerar()
