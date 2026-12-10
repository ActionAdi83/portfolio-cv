# -*- coding: utf-8 -*-
"""Generates the web-design services landing page: web/index.html (RO) and web/es/index.html (ES).
Run:  python tools/build_web.py"""
import json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = "https://adriandragota.com/"
EMAIL = "dragota.adrian@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/actionadi"
PRICES = (390, 690, 1490)
WA = "40724339349"
WA_HUMAN = "+40 724 339 349"

C = {}
C["ro"] = dict(
    lang="ro", locale="ro_RO", path="web/", label="RO",
    title="Creare site de prezentare pentru firme | Adrian Dragota — Web design",
    desc="Site-uri moderne pentru afaceri locale: design personalizat, SEO local, multilingv (română, spaniolă, catalană, engleză) și WhatsApp. Site de prezentare de la 390 €.",
    nav=["Proiecte", "Pachete", "Cum lucrez", "Întrebări"], cta="Cere ofertă",
    eyebrow="Web design · SEO local · Multilingv",
    h1='Site-uri care <em>aduc clienți</em> pentru afaceri locale',
    lead="Design modern, făcut de la zero pentru afacerea ta, optimizat pentru Google și pentru telefon, cu buton de WhatsApp și în limbile clienților tăi. Site de prezentare gata în 1–2 zile, pe domeniul tău.",
    cta2="Vezi proiectele", from_="de la",
    trust=["Inginer software senior", "Site-uri live în Spania", "Română · Español · Català · English"],
    why_k="De ce contează", why_h="Un site bun lucrează pentru tine 24/7.",
    why=[("search", "Te găsesc pe Google", "Pagini separate pe servicii și orașe, date structurate și sitemap, ca să apari când cineva caută exact ce oferi."),
         ("chat", "Te contactează imediat", "Buton de WhatsApp și apel pe fiecare pagină. Clientul îți scrie în 2 secunde, fără formulare lungi."),
         ("phone", "Arată impecabil pe mobil", "Majoritatea clienților te caută de pe telefon. Site-ul e gândit întâi pentru mobil, rapid și clar."),
         ("globe", "Vorbește limba clientului", "Română, spaniolă, catalană, engleză: fiecare limbă cu pagina ei, ca Google să te arate în toate.")],
    work_k="Proiecte", work_h="Site-uri reale, live acum.",
    cases=[dict(id="danielbota", url="https://danielbota.es", name="Frigo Dani & Inter-Car", tag="Climatizare și tractări · Barcelona",
                text="Site trilingv (ES/CA/EN) pentru un tehnician de aer condiționat cu serviciu de tractări: 34 de pagini, pagini dedicate pe servicii și pe orașele din Vallès, galerie cu filtre și formular care trimite cererea direct pe WhatsApp.",
                bullets=["34 de pagini în 3 limbi", "SEO local pe 7 orașe", "Domeniu .es + Cloudflare + HTTPS"]),
           dict(id="sacra", url="https://sacrabarcelona.com", name="Sacra Barcelona", tag="Studio de wellness · Barcelona",
                text="Site elegant pentru un studio de masaj și terapii în Barrio Gótico, în engleză, spaniolă și catalană, cu rezervări pe WhatsApp, program de lucru și date structurate pentru Google.",
                bullets=["Design de brand personalizat", "EN / ES / CA", "Rezervări pe WhatsApp"])],
    demos_h="Proiecte demonstrative, cu funcționalități avansate",
    demos=[("shop", "https://shop.adriandragota.com", "Magazin online", "Catalog administrabil, conturi de clienți, istoric comenzi și plăți online reale."),
           ("clinica", "https://clinica.adriandragota.com", "Programări online", "Programări pe intervale calculate din orarul clinicii și panou de administrare.")],
    visit="Vezi site-ul",
    pk_k="Pachete", pk_h="Prețuri clare, fără surprize.", pk_note="Prețurile sunt orientative, de pornire. Primești o ofertă fixă după o discuție de 15 minute. Termenele încep după ce primesc textele și pozele. Domeniul (aprox. 10 €/an) se plătește separat; găzduirea site-urilor de prezentare este gratuită, iar pentru magazine online și site-uri complexe costă 10–15 €/lună. Modificări după lansare: 100 €/oră.",
    packs=[("Site de prezentare", "Pentru meseriași, firme mici și profesioniști care vor să arate serios online.",
            ["Gata în 1–2 zile", "Design personalizat, o pagină completă", "Adaptat pentru mobil", "Buton WhatsApp și apel", "Galerie foto și formular", "SEO de bază (titluri, descrieri, sitemap)", "Publicare pe domeniul tău + HTTPS"], False),
           ("Multilingv + SEO local", "Pentru afaceri care vor clienți din Google în zona lor, în mai multe limbi.",
            ["Gata în 2–4 zile", "Tot din Site de prezentare", "Până la 3 limbi", "Pagini separate pentru fiecare serviciu", "Pagini locale pentru orașele tale", "Date structurate pentru Google", "Google Search Console + ghid Google Business"], True),
           ("Magazin online", "Pentru cine vrea să vândă online, cu plăți și comenzi.",
            ["Catalog de produse administrabil", "Coș, conturi de clienți și istoric", "Panou de comenzi", "Plăți online", "SEO pentru produse", "Găzduire: 10–15 €/lună"], False)],
    rec="Recomandat", choose="Alege pachetul",
    pr_k="Cum lucrez", pr_h="De la prima discuție la site live.",
    steps=[("Discuție gratuită", "15 minute pe telefon sau WhatsApp: ce faci, cine sunt clienții tăi, ce vrei să obții."),
           ("Ofertă fixă", "Primești prețul final și termenul, fără costuri ascunse."),
           ("Design și conținut", "Construiesc site-ul și îți trimit un link de previzualizare. Facem ajustările împreună."),
           ("Lansare și SEO", "Publicare pe domeniul tău, HTTPS, Google Search Console și sfaturi pentru Google Business."),
           ("După lansare", "Modificări la 100 €/oră sau, dacă preferi, îți predau site-ul și administrarea, ca să-l gestioneze altcineva.")],
    faq_k="Întrebări frecvente", faq_h="Ce mă întreabă clienții.",
    faq=[("Cât durează?", "Un site de prezentare este gata în 1–2 zile, iar un site multilingv cu SEO local în 2–4 zile, din momentul în care am textele și pozele. Pentru magazin online, termenul îl stabilim în ofertă."),
         ("Am nevoie deja de domeniu?", "Nu. Te ajut să alegi și să cumperi domeniul, apoi îl configurez eu."),
         ("Cine scrie textele?", "Pot porni de la informațiile tale și le scriu eu, optimizate pentru Google, în toate limbile site-ului."),
         ("Cât plătesc lunar?", "Pentru un site de prezentare, de obicei doar domeniul (aprox. 10 €/an). Găzduirea este gratuită. Pentru magazine online și site-uri complexe, găzduirea costă 10–15 €/lună."),
         ("Lucrezi și pentru firme din Spania?", "Da. Am site-uri live în Barcelona, în spaniolă și catalană, și vorbim în română."),
         ("Pot face modificări mai târziu?", "Da. Modificările după lansare costă 100 €/oră. Dacă preferi, îți predau codul, domeniul și accesul, ca să administreze site-ul altcineva."),
         ("Al cui este site-ul?", "Al tău. Domeniul este pe numele tău, iar la cerere îți predau tot: codul site-ului și accesele.")],
    c_k="Contact", c_h="Hai să-ți facem un site care aduce clienți.", c_lead="Scrie-mi pe WhatsApp sau spune-mi pe scurt ce afacere ai și ce ai nevoie. Îți răspund în cel mult 24 de ore.",
    wa_text="Bună, Adrian! Aș vrea un site pentru afacerea mea.", wa_btn="Scrie-mi pe WhatsApp", f_or="sau prin email",
    f_name="Nume", f_biz="Afacerea ta", f_biz_ph="Ex.: instalator în Barcelona", f_pack="Pachet", f_msg="Mesaj", f_msg_ph="Ce ai nevoie? Ai deja domeniu sau site?",
    f_btn="Trimite pe email", f_note="Se deschide aplicația ta de email cu mesajul gata completat.",
    mail_subject="Cerere ofertă site", back="← CV și experiență", foot="Web design și dezvoltare: de la idee la site live.",
)

C["es"] = dict(
    lang="es", locale="es_ES", path="web/es/", label="ES",
    title="Diseño web para negocios locales y autónomos | Adrian Dragota",
    desc="Páginas web modernas para negocios locales y autónomos: diseño a medida, SEO local, multilingüe (español, catalán, inglés, rumano) y WhatsApp. Web de presentación desde 390 €.",
    nav=["Proyectos", "Packs", "Cómo trabajo", "Preguntas"], cta="Pedir presupuesto",
    eyebrow="Diseño web · SEO local · Multilingüe",
    h1='Páginas web que <em>traen clientes</em> a negocios locales',
    lead="Diseño moderno hecho a medida para tu negocio, optimizado para Google y para el móvil, con botón de WhatsApp y en los idiomas de tus clientes. Web de presentación lista en 1–2 días, en tu dominio.",
    cta2="Ver proyectos", from_="desde",
    trust=["Ingeniero de software sénior", "Webs publicadas en Barcelona", "Español · Català · English · Română"],
    why_k="Por qué importa", why_h="Una buena web trabaja para ti 24/7.",
    why=[("search", "Te encuentran en Google", "Páginas por servicio y por localidad, datos estructurados y sitemap, para aparecer cuando buscan lo que ofreces."),
         ("chat", "Te contactan al momento", "Botón de WhatsApp y llamada en cada página. El cliente te escribe en 2 segundos, sin formularios largos."),
         ("phone", "Perfecta en el móvil", "La mayoría de clientes te buscan desde el móvil. La web está pensada primero para el móvil: rápida y clara."),
         ("globe", "Habla el idioma del cliente", "Español, catalán, inglés, rumano: cada idioma con su página, para que Google te muestre en todos.")],
    work_k="Proyectos", work_h="Webs reales, publicadas ahora.",
    cases=[dict(id="danielbota", url="https://danielbota.es", name="Frigo Dani & Inter-Car", tag="Climatización y grúa · Barcelona",
                text="Web trilingüe (ES/CA/EN) para un técnico de aire acondicionado con servicio de grúa: 34 páginas, páginas por servicio y por localidad del Vallès, galería con filtros y formulario que envía la solicitud por WhatsApp.",
                bullets=["34 páginas en 3 idiomas", "SEO local en 7 localidades", "Dominio .es + Cloudflare + HTTPS"]),
           dict(id="sacra", url="https://sacrabarcelona.com", name="Sacra Barcelona", tag="Estudio de bienestar · Barcelona",
                text="Web elegante para un estudio de masajes y terapias en el Barrio Gótico, en inglés, español y catalán, con reservas por WhatsApp, horario y datos estructurados para Google.",
                bullets=["Diseño de marca a medida", "EN / ES / CA", "Reservas por WhatsApp"])],
    demos_h="Proyectos de demostración con funciones avanzadas",
    demos=[("shop", "https://shop.adriandragota.com", "Tienda online", "Catálogo administrable, cuentas de cliente, historial de pedidos y pagos online reales."),
           ("clinica", "https://clinica.adriandragota.com", "Citas online", "Reservas por franjas calculadas a partir del horario de la clínica y panel de administración.")],
    visit="Ver la web",
    pk_k="Packs", pk_h="Precios claros, sin sorpresas.", pk_note="Precios orientativos de partida. Recibes un presupuesto cerrado tras una llamada de 15 minutos. Los plazos empiezan cuando tengo los textos y las fotos. El dominio (aprox. 10 €/año) se paga aparte; el alojamiento de las webs de presentación es gratuito; para tiendas online y webs complejas cuesta 10–15 €/mes. Cambios tras el lanzamiento: 100 €/hora.",
    packs=[("Web de presentación", "Para autónomos, profesionales y pequeños negocios que quieren una imagen seria online.",
            ["Lista en 1–2 días", "Diseño a medida, una página completa", "Adaptada al móvil", "Botón de WhatsApp y llamada", "Galería de fotos y formulario", "SEO básico (títulos, descripciones, sitemap)", "Publicación en tu dominio + HTTPS"], False),
           ("Multilingüe + SEO local", "Para negocios que quieren clientes desde Google en su zona, en varios idiomas.",
            ["Lista en 2–4 días", "Todo lo de la Web de presentación", "Hasta 3 idiomas", "Página propia para cada servicio", "Páginas locales para tus localidades", "Datos estructurados para Google", "Google Search Console + guía de Google Business"], True),
           ("Tienda online", "Para vender online, con pagos y pedidos.",
            ["Catálogo de productos administrable", "Carrito, cuentas de cliente e historial", "Panel de pedidos", "Pagos online", "SEO para productos", "Alojamiento: 10–15 €/mes"], False)],
    rec="Recomendado", choose="Elegir pack",
    pr_k="Cómo trabajo", pr_h="De la primera llamada a la web publicada.",
    steps=[("Llamada gratuita", "15 minutos por teléfono o WhatsApp: a qué te dedicas, quiénes son tus clientes, qué quieres conseguir."),
           ("Presupuesto cerrado", "Recibes el precio final y el plazo, sin costes ocultos."),
           ("Diseño y contenido", "Construyo la web y te envío un enlace de vista previa. Hacemos los ajustes juntos."),
           ("Lanzamiento y SEO", "Publicación en tu dominio, HTTPS, Google Search Console y consejos para Google Business."),
           ("Después del lanzamiento", "Cambios a 100 €/hora o, si lo prefieres, te entrego la web y su gestión para que la administre otra persona.")],
    faq_k="Preguntas frecuentes", faq_h="Lo que me preguntan los clientes.",
    faq=[("¿Cuánto se tarda?", "Una web de presentación está lista en 1–2 días y una web multilingüe con SEO local en 2–4 días, desde que tengo los textos y las fotos. Para una tienda online, el plazo se fija en el presupuesto."),
         ("¿Necesito tener ya un dominio?", "No. Te ayudo a elegirlo y comprarlo, y yo me encargo de configurarlo."),
         ("¿Quién escribe los textos?", "Puedo partir de tu información y redactarlos yo, optimizados para Google, en todos los idiomas de la web."),
         ("¿Cuánto pago al mes?", "En una web de presentación, normalmente solo el dominio (aprox. 10 €/año). El alojamiento es gratuito. Para tiendas online y webs complejas, el alojamiento cuesta 10–15 €/mes."),
         ("¿Trabajas con negocios en España?", "Sí. Tengo webs publicadas en Barcelona, en español y catalán."),
         ("¿Puedo hacer cambios más adelante?", "Sí. Los cambios tras el lanzamiento cuestan 100 €/hora. Si lo prefieres, te entrego el código, el dominio y los accesos para que gestione la web otra persona."),
         ("¿De quién es la web?", "Tuya. El dominio está a tu nombre y, si lo pides, te entrego todo: el código de la web y los accesos.")],
    c_k="Contacto", c_h="Hagamos una web que te traiga clientes.", c_lead="Escríbeme por WhatsApp o cuéntame brevemente qué negocio tienes y qué necesitas. Te respondo en menos de 24 horas.",
    wa_text="¡Hola, Adrian! Me gustaría una web para mi negocio.", wa_btn="Escríbeme por WhatsApp", f_or="o por email",
    f_name="Nombre", f_biz="Tu negocio", f_biz_ph="Ej.: fontanero en Barcelona", f_pack="Pack", f_msg="Mensaje", f_msg_ph="¿Qué necesitas? ¿Ya tienes dominio o web?",
    f_btn="Enviar por email", f_note="Se abrirá tu aplicación de email con el mensaje ya preparado.",
    mail_subject="Solicitud de presupuesto web", back="← CV y experiencia", foot="Diseño y desarrollo web: de la idea a la web publicada.",
)

C["en"] = dict(
    lang="en", locale="en_GB", path="web/en/", label="EN",
    title="Website design for small and local businesses | Adrian Dragota",
    desc="Modern websites for local businesses and freelancers: custom design, local SEO, multilingual (English, Spanish, Catalan, Romanian) and WhatsApp. Business websites from €390.",
    nav=["Projects", "Packages", "How I work", "FAQ"], cta="Get a quote",
    eyebrow="Web design · Local SEO · Multilingual",
    h1='Websites that <em>bring customers</em> to local businesses',
    lead="Modern design built from scratch for your business, optimised for Google and for mobile, with a WhatsApp button and in your customers' languages. A business website ready in 1–2 days, on your own domain.",
    cta2="See projects", from_="from",
    trust=["Senior software engineer", "Live websites in Barcelona", "English · Español · Català · Română"],
    why_k="Why it matters", why_h="A good website works for you 24/7.",
    why=[("search", "Found on Google", "Separate pages per service and per town, structured data and a sitemap, so you show up when people search for what you offer."),
         ("chat", "Contacted instantly", "WhatsApp and call buttons on every page. Customers reach you in 2 seconds, with no long forms."),
         ("phone", "Flawless on mobile", "Most customers look for you on their phone. The site is designed mobile-first: fast and clear."),
         ("globe", "Speaks your customers' language", "English, Spanish, Catalan, Romanian: each language gets its own pages, so Google shows you in all of them.")],
    work_k="Projects", work_h="Real websites, live right now.",
    cases=[dict(id="danielbota", url="https://danielbota.es", name="Frigo Dani & Inter-Car", tag="Air conditioning & towing · Barcelona",
                text="A trilingual (ES/CA/EN) site for an air-conditioning technician who also runs a tow-truck service: 34 pages, dedicated pages per service and per town in the Vallès area, a filterable gallery and a form that sends the request straight to WhatsApp.",
                bullets=["34 pages in 3 languages", "Local SEO for 7 towns", ".es domain + Cloudflare + HTTPS"]),
           dict(id="sacra", url="https://sacrabarcelona.com", name="Sacra Barcelona", tag="Wellness studio · Barcelona",
                text="An elegant site for a massage and therapy studio in the Gothic Quarter, in English, Spanish and Catalan, with WhatsApp bookings, opening hours and structured data for Google.",
                bullets=["Custom brand design", "EN / ES / CA", "WhatsApp bookings"])],
    demos_h="Demo projects with advanced features",
    demos=[("shop", "https://shop.adriandragota.com", "Online shop", "Editable catalogue, customer accounts, order history and real online payments."),
           ("clinica", "https://clinica.adriandragota.com", "Online booking", "Appointment slots computed from the clinic's schedule, plus an admin dashboard.")],
    visit="Visit the site",
    pk_k="Packages", pk_h="Clear prices, no surprises.", pk_note="Starting prices. You get a fixed quote after a 15-minute call. Timelines start once I have your texts and photos. The domain (approx. €10/year) is paid separately; hosting for business websites is free, while online shops and complex sites cost €10–15/month. Changes after launch: €100/hour.",
    packs=[("Business website", "For tradespeople, freelancers and small businesses that want to look professional online.",
            ["Ready in 1–2 days", "Custom design, one complete page", "Mobile-friendly", "WhatsApp and call buttons", "Photo gallery and contact form", "Basic SEO (titles, descriptions, sitemap)", "Published on your domain + HTTPS"], False),
           ("Multilingual + local SEO", "For businesses that want customers from Google in their area, in several languages.",
            ["Ready in 2–4 days", "Everything in Business website", "Up to 3 languages", "A dedicated page for each service", "Local pages for your towns", "Structured data for Google", "Google Search Console + Google Business guide"], True),
           ("Online shop", "For selling online, with payments and orders.",
            ["Editable product catalogue", "Cart, customer accounts and order history", "Orders dashboard", "Online payments", "Product SEO", "Hosting: €10–15/month"], False)],
    rec="Recommended", choose="Choose package",
    pr_k="How I work", pr_h="From the first call to a live website.",
    steps=[("Free call", "15 minutes by phone or WhatsApp: what you do, who your customers are, what you want to achieve."),
           ("Fixed quote", "You get the final price and timeline, with no hidden costs."),
           ("Design and content", "I build the site and send you a preview link. We make adjustments together."),
           ("Launch and SEO", "Published on your domain, HTTPS, Google Search Console and tips for Google Business."),
           ("After launch", "Changes at €100/hour or, if you prefer, I hand over the site and its management to someone else.")],
    faq_k="FAQ", faq_h="What clients ask me.",
    faq=[("How long does it take?", "A business website is ready in 1–2 days and a multilingual site with local SEO in 2–4 days, once I have the texts and photos. For an online shop, the timeline is set in the quote."),
         ("Do I need a domain already?", "No. I'll help you choose and buy one, then I set it up."),
         ("Who writes the texts?", "I can start from your information and write them myself, optimised for Google, in every language of the site."),
         ("How much do I pay per month?", "For a business website, usually just the domain (approx. €10/year). Hosting is free. For online shops and complex sites, hosting costs €10–15/month."),
         ("Do you work with businesses in Spain?", "Yes. I have live websites in Barcelona, in Spanish, Catalan and English."),
         ("Can I make changes later?", "Yes. Changes after launch cost €100/hour. If you prefer, I hand over the code, domain and access so someone else can manage the site."),
         ("Who owns the website?", "You do. The domain is in your name and, on request, I hand everything over: the site's code and all access.")],
    c_k="Contact", c_h="Let's build a website that brings you customers.", c_lead="Message me on WhatsApp or tell me briefly about your business and what you need. I reply within 24 hours.",
    wa_text="Hi Adrian! I would like a website for my business.", wa_btn="Message me on WhatsApp", f_or="or by email",
    f_name="Name", f_biz="Your business", f_biz_ph="E.g. plumber in Barcelona", f_pack="Package", f_msg="Message", f_msg_ph="What do you need? Do you already have a domain or website?",
    f_btn="Send by email", f_note="Your email app will open with the message ready to send.",
    mail_subject="Website quote request", back="← CV and experience", foot="Web design and development: from idea to live website.",
)

ICONS = {
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "chat": '<path d="M21 12a8 8 0 0 1-11.8 7L4 20l1.1-4.6A8 8 0 1 1 21 12z"/>',
    "phone": '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    "check": '<path d="m5 12 5 5 9-10"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "ext": '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
    "wa": '<path d="M3.5 20.5 4.8 16.3A8.5 8.5 0 1 1 8 19.4z"/><path d="M9 8.6c0 3.4 3 6.4 6.4 6.4l1.1-1.5-2-1.1-1 .9c-1-.4-2.4-1.8-2.8-2.8l.9-1-1.1-2z"/>',
    "in": '<rect x="2" y="2" width="20" height="20" rx="4"/><path d="M7 10v7M7 7v.01M11 17v-4a2 2 0 0 1 4 0v4M11 10v7"/>',
}


def ic(n):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[n]}</svg>'


def eur(n, k):
    return f"€{n:,}" if k == "en" else f"{n:,}".replace(",", ".") + " €"


def render(k):
    t = C[k]
    p = "../" * t["path"].count("/")  # to site root
    url = SITE + t["path"]
    wa = f"https://wa.me/{WA}?text=" + t["wa_text"].replace(" ", "%20").replace("!", "%21").replace(",", "%2C")
    alt = "\n".join(f'<link rel="alternate" hreflang="{C[x]["lang"]}" href="{SITE + C[x]["path"]}">' for x in C)
    langs = "".join(f'<a href="{p}{C[x]["path"]}" aria-current="{"true" if x == k else "false"}" lang="{C[x]["lang"]}">{C[x]["label"]}</a>' for x in C)
    ld = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Adrian Dragota — Web design",
          "url": url, "email": EMAIL, "telephone": "+" + WA, "image": SITE + "assets/img/work/danielbota.webp", "description": t["desc"],
          "founder": {"@type": "Person", "name": "Adrian Dragota", "sameAs": [LINKEDIN]},
          "areaServed": [{"@type": "Country", "name": "Romania"}, {"@type": "Country", "name": "Spain"}],
          "makesOffer": [{"@type": "Offer", "name": n, "price": str(pr), "priceCurrency": "EUR"} for (n, *_), pr in zip(t["packs"], PRICES)]}
    why = "".join(f'<article class="w-card rv"><i>{ic(i)}</i><h3>{h}</h3><p>{d}</p></article>' for i, h, d in t["why"])
    cases = "".join(f"""
      <article class="case rv">
        <div class="case__media">
          <a href="{c['url']}" target="_blank" rel="noopener" class="case__desk"><img src="{p}assets/img/work/{c['id']}.webp" alt="{c['name']} — desktop" width="1200" height="750" loading="lazy"></a>
          <img class="case__mob" src="{p}assets/img/work/{c['id']}-m.webp" alt="{c['name']} — mobile" width="390" height="844" loading="lazy">
        </div>
        <div class="case__txt">
          <span class="tag">{c['tag']}</span>
          <h3>{c['name']}</h3>
          <p>{c['text']}</p>
          <ul>{''.join(f'<li>{ic("check")}{b}</li>' for b in c['bullets'])}</ul>
          <a class="link" href="{c['url']}" target="_blank" rel="noopener">{t['visit']}: {c['url'].replace('https://', '')} {ic('ext')}</a>
        </div>
      </article>""" for c in t["cases"])
    demos = "".join(f"""
        <a class="demo rv" href="{u}" target="_blank" rel="noopener"><img src="{p}assets/img/work/{i}-sm.webp" alt="{h}" width="640" height="400" loading="lazy"><div><h4>{h} {ic('ext')}</h4><p>{d}</p></div></a>"""
                    for i, u, h, d in t["demos"])
    packs = "".join(f"""
        <article class="pack rv{' pack--rec' if rec else ''}">
          {f'<span class="pack__badge">{t["rec"]}</span>' if rec else ''}
          <h3>{n}</h3><p class="pack__for">{d}</p>
          <div class="pack__price"><small>{t['from_']}</small><b>{eur(pr, k)}</b></div>
          <ul>{''.join(f'<li>{ic("check")}{f}</li>' for f in feats)}</ul>
          <a class="btn {'btn--light' if rec else 'btn--dark'}" href="#contact" data-pack="{n}">{t['choose']}{ic('arrow')}</a>
        </article>""" for (n, d, feats, rec), pr in zip(t["packs"], PRICES))
    steps = "".join(f'<li class="rv"><b>{i + 1}</b><h4>{h}</h4><p>{d}</p></li>' for i, (h, d) in enumerate(t["steps"]))
    faq = "".join(f'<details class="rv"{" open" if i == 0 else ""}><summary>{q}<i>{ic("plus")}</i></summary><p>{a}</p></details>' for i, (q, a) in enumerate(t["faq"]))
    pack_opts = "".join(f"<option>{n}</option>" for n, *_ in t["packs"])
    trust = "".join(f"<span>{x}</span>" for x in t["trust"])
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{url}">
{alt}
<link rel="alternate" hreflang="x-default" href="{SITE}web/en/">
<meta property="og:type" content="website"><meta property="og:locale" content="{t['locale']}">
<meta property="og:title" content="{t['title']}"><meta property="og:description" content="{t['desc']}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}assets/img/work/danielbota.webp">
<meta name="theme-color" content="#0c1220">
<link rel="icon" href="data:,">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}web/web.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header class="hd">
  <div class="wrap hd__in">
    <a class="logo" href="{p}{t['path']}">Adrian<span>Dragota</span><em>web</em></a>
    <nav class="hd__nav"><a href="#work">{t['nav'][0]}</a><a href="#packs">{t['nav'][1]}</a><a href="#process">{t['nav'][2]}</a><a href="#faq">{t['nav'][3]}</a></nav>
    <div class="langs">{langs}</div>
    <a class="btn btn--accent btn--sm" href="{wa}" target="_blank" rel="noopener">{ic('wa')}WhatsApp</a>
  </div>
</header>
<main>
  <section class="hero">
    <div class="wrap hero__grid">
      <div>
        <span class="eyebrow">{t['eyebrow']}</span>
        <h1>{t['h1']}</h1>
        <p class="lead">{t['lead']}</p>
        <div class="ctas"><a class="btn btn--wa" href="{wa}" target="_blank" rel="noopener">{ic('wa')}{t['wa_btn']}</a><a class="btn btn--ghost" href="#contact">{t['cta']}</a><a class="btn btn--ghost" href="#work">{t['cta2']}</a></div>
        <div class="trust">{trust}</div>
      </div>
      <div class="hero__art" aria-hidden="true">
        <div class="frame frame--a"><img src="{p}assets/img/work/danielbota.webp" alt=""></div>
        <div class="frame frame--b"><img src="{p}assets/img/work/sacra.webp" alt=""></div>
        <div class="frame frame--m"><img src="{p}assets/img/work/danielbota-m.webp" alt=""></div>
        <div class="price-chip"><small>{t['from_']}</small><b>{eur(PRICES[0], k)}</b></div>
      </div>
    </div>
  </section>

  <section class="sec">
    <div class="wrap">
      <div class="head rv"><span class="k">{t['why_k']}</span><h2>{t['why_h']}</h2></div>
      <div class="w-grid">{why}</div>
    </div>
  </section>

  <section class="sec sec--dark" id="work">
    <div class="wrap">
      <div class="head rv"><span class="k">{t['work_k']}</span><h2>{t['work_h']}</h2></div>
      {cases}
      <h3 class="demos__h rv">{t['demos_h']}</h3>
      <div class="demos">{demos}</div>
    </div>
  </section>

  <section class="sec" id="packs">
    <div class="wrap">
      <div class="head rv"><span class="k">{t['pk_k']}</span><h2>{t['pk_h']}</h2></div>
      <div class="packs">{packs}</div>
      <p class="pk-note rv">{t['pk_note']}</p>
    </div>
  </section>

  <section class="sec sec--soft" id="process">
    <div class="wrap">
      <div class="head rv"><span class="k">{t['pr_k']}</span><h2>{t['pr_h']}</h2></div>
      <ol class="steps">{steps}</ol>
    </div>
  </section>

  <section class="sec" id="faq">
    <div class="wrap faq">
      <div class="head rv"><span class="k">{t['faq_k']}</span><h2>{t['faq_h']}</h2></div>
      <div>{faq}</div>
    </div>
  </section>

  <section class="sec" id="contact">
    <div class="wrap">
      <div class="cbox rv">
        <div>
          <span class="k">{t['c_k']}</span>
          <h2>{t['c_h']}</h2>
          <p class="lead">{t['c_lead']}</p>
          <div class="cch">
            <a class="cch__wa" href="{wa}" target="_blank" rel="noopener">{ic('wa')}{t['wa_btn']} · {WA_HUMAN}</a>
            <a href="mailto:{EMAIL}">{ic('mail')}{EMAIL}</a>
            <a href="{LINKEDIN}" target="_blank" rel="noopener">{ic('in')}LinkedIn</a>
          </div>
        </div>
        <form id="lead" class="form" data-to="{EMAIL}" data-subject="{t['mail_subject']}" data-lname="{t['f_name']}" data-lbiz="{t['f_biz']}" data-lpack="{t['f_pack']}">
          <label>{t['f_name']}<input name="name" autocomplete="name"></label>
          <label>{t['f_biz']}<input name="biz" placeholder="{t['f_biz_ph']}"></label>
          <label>{t['f_pack']}<select name="pack">{pack_opts}</select></label>
          <label>{t['f_msg']}<textarea name="msg" placeholder="{t['f_msg_ph']}"></textarea></label>
          <button class="btn btn--accent" type="submit">{t['f_btn']}{ic('arrow')}</button>
          <small>{t['f_note']}</small>
        </form>
      </div>
    </div>
  </section>
</main>
<footer class="ft"><div class="wrap ft__in"><span>© <span data-y>2026</span> Adrian Dragota · {t['foot']}</span><a href="{p}">{t['back']}</a></div></footer>
<a class="fab" href="{wa}" target="_blank" rel="noopener" aria-label="WhatsApp">{ic('wa')}</a>
<script src="{p}web/web.js" defer></script>
</body>
</html>
"""


if __name__ == "__main__":
    for k in C:
        d = os.path.join(ROOT, C[k]["path"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(render(k))
        print("built", C[k]["path"])
