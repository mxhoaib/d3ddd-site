# Page content for English and Arabic. Used by build.py.
from contact_config import whatsapp_html, mail_link, IG_URL, LI_URL, area_served
from illustrations import svg_design, svg_draft, svg_estimate, svg_hero, svg_marble, svg_uae, svg_viz
from longform import home_bundle, marble_bundle
def build_pages(g):
    shell, img, cta, page_hero, faq_html, faq_ld = g["shell"], g["img"], g["cta"], g["page_hero"], g["faq_html"], g["faq_ld"]
    # Homepage hero visual. Inline line drawing; shell() adds assets/hero.js on index.html only.
    ROOM = svg_hero()
    crumbs_ld, service_ld, url, T, WA = g["crumbs_ld"], g["service_ld"], g["url"], g["T"], None
    out = {}
    THEMES=[('carpentry-joinery', 'Carpentry & Joinery', 'النجارة والأعمال الخشبية'), ('marble-stone', 'Marble & Stone', 'الرخام والحجر'), ('fitout-interiors', 'Fit-out & Interiors', 'التشطيبات الداخلية'), ('contracting-construction', 'Contracting & Construction', 'المقاولات والبناء'), ('engineering-consultants', 'Engineering Consultants', 'الاستشارات الهندسية'), ('trading', 'Trading', 'التجارة'), ('interior-designers', 'Interior Designers', 'مصممو الديكور الداخلي')]
    PP='https://paypal.me/imshoi'
    def demos(lang):
        en=lang=="en"
        cards="".join(f'<a class="card" href="https://mxhoaib.github.io/d3ddd-demos/{k}/" target="_blank" rel="noopener"><div class="b"><span class="num">{"DEMO" if en else "نموذج"} {i+1:02d}</span><h3>{e if en else a}</h3><p>{"View live demo theme ↗" if en else "شاهد النموذج المباشر ↗"}</p></div></a>' for i,(k,e,a) in enumerate(THEMES))
        h=("Demo themes","Website demo themes for UAE contractors","Live sample websites by trade — pick a theme and we tailor it to your brand.") if en else ("نماذج التصاميم","نماذج مواقع للمقاولين في الإمارات","مواقع تجريبية مباشرة حسب التخصص — اختر النموذج ونخصصه لعلامتك التجارية.")
        return f'<section class="section" id="demos" aria-labelledby="demos-h"><div class="wrap"><p class="eyebrow">{h[0]}</p><h2 id="demos-h">{h[1]}</h2><p class="intro-gap">{h[2]}</p><div class="grid g4">{cards}</div></div></section>'
    def packages(lang):
        en=lang=="en"; cur_default="aed"
        tiers=[("Starter","البداية","599","1,200",["1-page website","Mobile-friendly","Contact form","SEO basics"],["موقع من صفحة واحدة","متوافق مع الجوال","نموذج تواصل","أساسيات SEO"],False),
               ("Business","الأعمال","999","2,000",["Up to 5 pages","Mobile-friendly","Contact form","SEO basics"],["حتى 5 صفحات","متوافق مع الجوال","نموذج تواصل","أساسيات SEO"],True),
               ("Premium","المميزة","1,799+","3,500+",["More pages & custom features","Mobile-friendly","Contact form","SEO basics"],["صفحات إضافية وميزات مخصصة","متوافق مع الجوال","نموذج تواصل","أساسيات SEO"],False)]
        cards=""
        for ne,na,cad,aed,fe,fa,pop in tiers:
            badge=f'<span class="pop">{"Popular" if en else "الأكثر طلباً"}</span>' if pop else ""
            li="".join(f"<li>{x}</li>" for x in (fe if en else fa))
            cards+=f'<div class="card tier{" featured" if pop else ""}"><div class="b"><p class="eyebrow">{ne if en else na} {badge}</p><p class="price"><span class="p-cad" dir="ltr">CAD {cad}</span><span class="p-aed" dir="ltr">AED {aed}</span></p><ul class="check">{li}</ul></div></div>'
        t=dict(eye="Packages" if en else "الباقات",h="Website packages, shop drawings &amp; 3D renders" if en else "باقات المواقع والرسومات التنفيذية والتصميم ثلاثي الأبعاد",
               lab="Currency" if en else "العملة",cad="CAD (Canada)" if en else "CAD (كندا)",aed="AED (UAE)" if en else "AED (الإمارات)",
               dep="50% deposit upfront, balance on completion." if en else "دفعة مقدمة 50%، والباقي عند التسليم.",
               pay="Pay deposit via PayPal" if en else "ادفع العربون عبر PayPal",
               sd="Shop drawings &amp; 3D renders" if en else "الرسومات التنفيذية والتصميم ثلاثي الأبعاد",q='<span dir="ltr">AED 650</span> · single 3D render' if en else 'صورة ثلاثية الأبعاد واحدة · <span dir="ltr">650 AED</span>',
               sdp="One 3D still render is AED 650, with 50% upfront. Marble &amp; stone shop drawings, AutoCAD drafting, fit-out drawings and further 3D views are priced on scope." if en else "صورة ثابتة واحدة ثلاثية الأبعاد بـ650 درهم، مع 50% مقدماً. رسومات الرخام والحجر التنفيذية ومخططات أوتوكاد ورسومات التشطيبات والصور الإضافية بسعر حسب نطاق العمل.",
               rq="Request a quote" if en else "اطلب عرض سعر",
               note="Payments are processed by PayPal. Please put your name or invoice reference in the PayPal note." if en else "تتم المدفوعات عبر PayPal. يرجى كتابة اسمك أو رقم الفاتورة في ملاحظة الدفع.")
        return f'''<section class="section alt" id="packages" aria-labelledby="pkg-h" data-cur="{cur_default}"><div class="wrap"><p class="eyebrow">{t["eye"]}</p><h2 id="pkg-h">{t["h"]}</h2>
<div class="cur-toggle" role="group" aria-label="{t["lab"]}"><button type="button" data-set-cur="aed">{t["aed"]}</button><button type="button" data-set-cur="cad">{t["cad"]}</button></div>
<div class="grid g3 mt-24">{cards}</div>
<div class="actions actions-center"><a class="btn" href="{PP}" target="_blank" rel="noopener">{t["pay"]}</a><span class="muted">{t["dep"]}</span></div>
<div class="card mt-28"><div class="b"><p class="eyebrow">{t["sd"]}</p><p class="price price-md">{t["q"]}</p><p>{t["sdp"]}</p><div class="actions mt-14"><a class="btn ghost" href="contact.html">{t["rq"]}</a></div></div></div>
<p class="fine-print">{t["note"]}</p></div></section>'''
    def bc(lang, fn, name): return crumbs_ld(lang, [(T[lang]["home"], url(lang, "index.html")), (name, url(lang, fn))])
    WEB_OFFER = {"@type": "Offer", "price": "2000", "priceCurrency": "AED", "description": "Contractor Website – 5 pages, 50% upfront"}
    # Homepage OfferCatalog of the main services; build.py attaches it to the one business node via hasOfferCatalog.
    HOME_SERVICES = [
        ("marble.html", "Marble and stone shop drawings", "رسومات تنفيذية للرخام والحجر",
         "Fabrication and installation shop drawings, cutting lists, slab layouts and BOQ for marble and stone works.",
         "رسومات تصنيع وتركيب وقوائم قص وتوزيع ألواح وجداول كميات لأعمال الرخام والحجر."),
        ("services/architectural-drafting/", "Architectural drafting", "الرسم المعماري التنفيذي",
         "AutoCAD shop drawings, CAD detailing, as-built, joinery and fit-out drawing sets.",
         "رسومات تنفيذية وتفاصيل أوتوكاد ومخططات كما بُني ونجارة وتشطيبات."),
        ("services/architectural-designing/", "Architectural designing", "التصميم المعماري",
         "Concept layouts, space planning, elevations and design development.",
         "مخططات مفهومية وتخطيط مساحات وواجهات وتطوير التصميم."),
        ("services/architectural-estimation/", "Architectural estimation", "حساب الكميات",
         "BOQ, quantity take-offs, material schedules and tender packages.",
         "جداول كميات وحصر ومواد وباقات طرح."),
        ("services/3d-rendering-modeling-visualization/", "3D rendering and visualization", "التصميم ثلاثي الأبعاد",
         "Interior and exterior 3D renders, modeling and walkthroughs.",
         "صور ثلاثية الأبعاد للمساحات الداخلية والخارجية ونمذجة ومشاهد تجوّل."),
        ("services/website-development-designing/", "Website development", "تطوير المواقع",
         "Business websites and landing pages for contractors, with enquiry forms.",
         "مواقع أعمال وصفحات هبوط للمقاولين مع نماذج استفسار."),
    ]
    HOME_AREAS = area_served()
    for _lang in ("en", "ar"):
        _en = _lang == "en"
        g["HOME_CATALOG"][_lang] = {"@type": "OfferCatalog", "name": "D3DDD services" if _en else "خدمات D3DDD",
            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": ne if _en else na, "serviceType": ne,
                "description": de if _en else da, "url": url(_lang, u), "provider": {"@id": g["ORG_ID"]}, "areaServed": HOME_AREAS}}
                for u, ne, na, de, da in HOME_SERVICES]}

    # =============================== ENGLISH ===============================
    L = "en"; P = ""
    faq_en = [
     ("What are marble shop drawings?", "Marble shop drawings are detailed fabrication and installation drawings for stone works — plans, elevations, sections, joint layouts, edge profiles, cut-outs, thickness and finish — prepared so fabricators and site teams in Dubai and the UAE can cut and install accurately."),
     ("Which areas of the UAE do you serve?", "We work with contractors, fabricators, consultants and designers in Dubai, Abu Dhabi, Sharjah, Ajman, Ras Al Khaimah and across the UAE. Most work is delivered digitally, so location is not a barrier."),
     ("What file formats do you deliver?", "AutoCAD DWG and PDF drawing sets as standard. 3D renderings are delivered as high-resolution images. Other formats can be discussed when you request a quote."),
     ("What do I need to send for a quote?", "Architectural or interior drawings, sketches, site dimensions, photos or a short description of the scope and deadline. Send them through the enquiry form on the contact page."),
     ("Do you provide drawings in Arabic?", "Yes. We communicate in English and Arabic, and drawing notes can be prepared in English, Arabic or both."),
     ("How much does a contractor website cost?", "Our Contractor Website package is AED 2,000 for a 5-page, mobile-friendly website with an enquiry form. 50% is paid upfront and the balance on completion."),
     ("How does the shop drawing process work?", "Send your drawings, dimensions or sketches by email or through the enquiry form. We review the scope and confirm the price and delivery date in writing, then draft the set, send it for your review and comments, and deliver the approved drawings as DWG and PDF."),
     ("Do you prepare BOQs and quantity take-offs?", "Yes. Our architectural estimation service covers BOQs, quantity take-offs, material schedules and tender packages, including stone quantities and slab layouts for marble works."),
     ("Can I see examples of your work?", "Yes. The projects page shows marble and stone shop drawings, slab layouts and tiling details from villa and bathroom projects in Dubai. Open d3ddd.com/projects/ or ask for a sample through the enquiry form."),
    ]
    def _here(fn):
        return lambda target: g["href"](L, fn, target)
    def _root(fn):
        return lambda target: g["en_href"](L, fn, target)
    home_html, home_faqs = home_bundle(L, _here("index.html"), _root("index.html"))
    faq_en = faq_en + home_faqs
    body = f'''
<section class="hero" aria-labelledby="h1"><div class="hero-copy"><p class="eyebrow">🇦🇪 Dubai • Abu Dhabi • Sharjah • UAE</p>
<h1 id="h1">Marble Shop Drawings, Fit-Out Drafting &amp; 3D Visualization in Dubai and the UAE</h1><span class="ar-touch" lang="ar">رسومات تنفيذية وتصميم ثلاثي الأبعاد في دبي</span>
<p class="kicker">Architectural Design | Technical Drafting | Marble &amp; Stone | Estimation | 3D Visualization</p>
<p class="lead">Your Technical Design Partner for Construction, Architecture and Interior Projects in the UAE. D3DDD prepares marble and stone shop drawings, architectural drafting, fit-out detailing, construction estimation and 3D visualization for contractors, fabricators, consultants and designers in Dubai and across the Emirates.</p>
<div class="actions"><a class="btn" href="contact.html">Request a quote →</a><a class="btn ghost" href="services/">Explore services</a></div></div>
{ROOM}</section>
<section class="section" aria-labelledby="svc-h"><div class="wrap"><div class="split"><div><p class="eyebrow">Design • Detail • Deliver</p><h2 id="svc-h">Marble shop drawings, AutoCAD drafting &amp; 3D rendering — one <em>UAE studio.</em></h2></div>
<div><p>D3DDD combines technical drafting with visual design and real-world marble and fit-out knowledge. The result is documentation that looks refined and works on site — from a single vanity detail to a complete interior visualization package.</p></div></div>
<div class="grid g3 mt-50">
<div class="card"><figure class="illu">{svg_design()}</figure><div class="b"><span class="num">01</span><h3><a href="services/architectural-designing/">Architectural design</a></h3><ul class="check"><li>Concept layouts and space planning</li><li>Elevations, sections and design development</li><li>Material notes that can move into shop drawings</li></ul></div></div>
<div class="card"><figure class="illu">{svg_draft()}</figure><div class="b"><span class="num">02</span><h3><a href="services/architectural-drafting/">Technical drafting</a></h3><ul class="check"><li>Shop drawings, CAD detailing and as-built sets</li><li><a href="fitout-shop-drawings/">Fit-out and joinery shop drawings</a> for ceilings, partitions, kitchens and wardrobes</li><li>Permit-oriented sheets only from the checklist you supply</li></ul></div></div>
<div class="card"><figure class="illu">{svg_marble()}</figure><div class="b"><span class="num">03</span><h3><a href="marble.html">Marble and stone</a></h3><ul class="check"><li>Fabrication drawings, cutting lists and slab layouts</li><li>Edge profiles, joints, mitres and cut-outs</li><li>Stone quantities when they are part of the quote</li></ul></div></div>
<div class="card"><figure class="illu">{svg_estimate()}</figure><div class="b"><span class="num">04</span><h3><a href="services/architectural-estimation/">Estimation</a></h3><ul class="check"><li>Bills of quantities and quantity take-offs</li><li>Material schedules for stone, joinery and finishes</li><li>Tender packages measured from the drawings</li></ul></div></div>
<div class="card"><figure class="illu">{svg_viz()}</figure><div class="b"><span class="num">05</span><h3><a href="services/3d-rendering-modeling-visualization/">3D visualization</a></h3><ul class="check"><li>Interior and exterior still renders</li><li>Material studies for stone and joinery</li><li>Presentation images for design reviews</li></ul></div></div>
</div></div></section>
<section class="section alt" id="get-started" aria-labelledby="inbound-h"><div class="wrap"><p class="eyebrow">Clear paths to a quote</p>
<h2 class="mb-12" id="inbound-h">Marble shop drawings, AutoCAD drafting &amp; shop drawing <em>approval</em></h2>
<p class="lede">Coming from a blog post or a live UAE project? Choose the path that matches your scope, then send drawings by email — no phone number required on this site.</p>
<div class="grid g3 mt-28">
<div class="card"><div class="b"><span class="num">STONE</span><h3>Marble shop drawings</h3><p>Fabrication drawings, cutting lists, slab layouts and BOQ for stone works in Dubai &amp; the UAE.</p><div class="actions mt-14"><a class="btn" href="contact.html?service=marble">Request marble quote</a><a class="btn ghost" href="marble.html">Marble shop drawing details</a></div></div></div>
<div class="card"><div class="b"><span class="num">CAD</span><h3>AutoCAD drafting</h3><p>Shop drawings, CAD detailing, joinery and fit-out sets ready for contractor coordination.</p><div class="actions mt-14"><a class="btn" href="contact.html?service=drafting">Request drafting quote</a><a class="btn ghost" href="services/architectural-drafting/">Drafting service details</a></div></div></div>
<div class="card"><div class="b"><span class="num">3D</span><h3>Shop drawing approval / 3D</h3><p>Still renders and visualization that help clients and consultants approve the look before fabrication.</p><div class="actions mt-14"><a class="btn" href="contact.html?service=3d">Request 3D quote</a><a class="btn ghost" href="services/3d-rendering-modeling-visualization/">3D rendering details</a></div></div></div>
</div></div></section>
<section class="section" aria-labelledby="how-h"><div class="wrap"><p class="eyebrow">How we work</p><h2 class="mb-40" id="how-h">Send. Review. Draft. <em>Deliver.</em></h2>
<ol class="steps"><li>Send drawings</li><li>We review</li><li>Draft</li><li>You approve</li><li>Deliver DWG / PDF</li></ol>
<div class="tags"><span>COUNTERTOPS</span><span>VANITIES</span><span>STAIRCASES</span><span>WALL CLADDING</span><span>FLOORING</span><span>KITCHEN ISLANDS</span><span>FIREPLACES</span><span>WATERJET INLAYS</span></div></div></section>
<section class="section" aria-labelledby="why-h"><div class="wrap"><h2 class="mb-30" id="why-h">Why Work With D3DDD</h2><div class="grid g3">
<div class="card"><div class="b"><h3>📐 UAE coordination</h3><p>Drawing sets structured for contractor, consultant and fabricator review in the UAE. A shop drawing is not a permit.</p></div></div>
<div class="card"><div class="b"><h3>🌐 English &amp; Arabic</h3><p>We communicate and annotate in English and Arabic. <span lang="ar">نتواصل بالعربية والإنجليزية.</span></p></div></div>
<div class="card"><div class="b"><h3>✍️ Written before drafting</h3><p>Scope, price and delivery date are confirmed in writing before drafting starts. Comment rounds are later issues.</p></div></div></div>
<p class="areas mt-30"><strong>Process:</strong> send your drawings through the <a href="contact.html">enquiry form</a>. The form opens your email app so you can attach the files. <a href="projects/">See shop drawing projects</a>.</p></div></section>
<section class="section alt" id="industries" aria-labelledby="ind-h"><div class="wrap"><p class="eyebrow">Industries We Serve</p><h2 class="mb-24" id="ind-h">Support for the firms that build and present the work</h2>
<p class="lede">D3DDD draws for the companies that need the sheets, not for a published client list. Choose the page that matches how you use the drawings.</p>
<div class="grid g4 mt-28">
<a class="card" href="construction-companies-uae/"><div class="b"><span class="num">01</span><h3>Construction companies</h3><p>Outsourced architectural, stone, fit-out and estimation support for contractors.</p></div></a>
<a class="card" href="real-estate-developers-uae/"><div class="b"><span class="num">02</span><h3>Real estate developers</h3><p>Visualization, presentation stills and design coordination for project teams.</p></div></a>
<a class="card" href="interior-design-companies-uae/"><div class="b"><span class="num">03</span><h3>Interior design firms</h3><p>Interior renders, joinery drawings and material coordination.</p></div></a>
<a class="card" href="marble-contractors-uae/"><div class="b"><span class="num">04</span><h3>Marble contractors</h3><p>Shop drawings, slab layouts, cutting lists and stone quantities.</p></div></a>
</div></div></section>
<section class="section" id="emirates" aria-labelledby="emi-h"><div class="wrap split uae-split"><div><p class="eyebrow">Serving Clients Across the UAE</p><h2 class="mb-20" id="emi-h">All seven emirates</h2>
<p class="lede">Project teams in every emirate can send drawings digitally. The set does not depend on which city the site is in, and the studio does not publish a street address or a phone number.</p>
<div class="tags" aria-label="Emirates served"><span>Dubai</span><span>Abu Dhabi</span><span>Sharjah</span><span>Ajman</span><span>Ras Al Khaimah</span><span>Umm Al Quwain</span><span>Fujairah</span></div></div><figure class="illu uae-map">{svg_uae()}</figure></div></section>
{home_html}{packages("en")}{faq_html(faq_en,"Frequently asked questions","FAQ")}<section class="cta-band" id="quote"><p class="eyebrow">Have a Project</p><h2>Request a Project Quotation</h2><p>Send the drawings, sketches or scope you already have. The quotation confirms the price and the delivery date in writing before drafting starts.</p><div class="actions"><a class="btn" href="contact.html">Request a Project Quotation</a>{whatsapp_html("en")}</div></section>'''
    out[(L,"index.html")] = shell(L,"index.html","D3DDD – Architectural Drafting &amp; Marble Shop Drawings UAE",
        "Architectural drafting, marble shop drawings, fit-out details, estimation and 3D visualization for Dubai and the UAE. Request a quote from D3DDD.",
        body,[faq_ld(faq_en),{"@type":"WebSite","@id":url(L,"index.html")+"#website","url":url(L,"index.html"),"name":"D3DDD","inLanguage":"en-AE","publisher":{"@id":g["ORG_ID"]}}])

    name="Services"
    body = page_hero(L,"Services — Dubai &amp; UAE","Shop drawings, AutoCAD drafting, 3D rendering &amp; <em>website design</em> in the UAE","Practical documentation and visuals for interiors, fit-outs and premium spaces in Dubai, Abu Dhabi, Sharjah and across the Emirates. <span lang=\"ar\" class=\"ar-touch\">خدماتنا في جميع أنحاء الإمارات</span>",name) + f'''
<section class="section" id="marble"><div class="wrap split"><figure>{img(P,"marble-shop-drawing","Marble vanity top shop drawing with joint, sink cut-out and section A–A")}</figure><div><span class="num">01</span><h2>Marble &amp; Stone Shop Drawings</h2><p>Build-ready shop drawings with dimensions, sections, elevations, material specifications and coordinated details, plus cutting lists, fabrication drawings and estimation.</p><ul class="check"><li>Shop &amp; fabrication drawings</li><li>Cutting lists &amp; slab layouts</li><li>Quantity takeoffs &amp; BOQ</li></ul><p><a class="btn" href="marble.html">Marble shop drawings in detail →</a></p></div></div></section>
<section class="section alt" id="drafting"><div class="wrap split"><div><span class="num">02</span><h2>AutoCAD Drafting &amp; Fit-out Drawings</h2><p>Plans, elevations, sections, details and construction-ready AutoCAD (DWG) documentation for residential and commercial interiors and fit-out projects.</p><ul class="check"><li>Space planning &amp; furniture layouts</li><li>Joinery &amp; fit-out details</li><li>Ceiling, flooring &amp; wall elevations</li><li>DWG and PDF deliverables</li></ul></div><figure>{img(P,"elevation","AutoCAD-style wall elevation drawing with joinery units and niche")}</figure></div></section>
<section class="section" id="3d"><div class="wrap split"><figure>{img(P,"kitchen","Kitchen cabinet elevation line drawing for 3D visualization")}</figure><div><span class="num">03</span><h2>3D Rendering &amp; Visualization</h2><p>Realistic interior and exterior 3D renderings that help clients and approvers see the finished space before work starts.</p><ul class="check"><li>Interior 3D renders</li><li>Material &amp; finish options</li><li>Marble feature concepts</li><li>Presentation visuals</li></ul></div></div></section>
<section class="section alt" id="web"><div class="wrap split"><div><span class="num">04</span><h2>Website Design for Contractors</h2><p>Fast, mobile-friendly websites for contractors and fit-out companies in the UAE, with WhatsApp enquiries built in.</p><p class="price mt-16">AED 2,000 <small>Contractor Website · 50% upfront</small></p><p><a class="btn" href="website-design.html">See the package →</a></p></div><figure>{img(P,"web-wireframe","Browser and mobile wireframe drawing with HTML code for a contractor website")}</figure></div></section>{cta(L)}'''
    out[(L,"services.html")] = shell(L,"services.html","Services | Shop Drawings, AutoCAD Drafting, 3D Rendering & Websites in Dubai – D3DDD",
        "Marble shop drawings, AutoCAD drafting, fit-out drawings, 3D rendering and contractor website design for Dubai, Abu Dhabi, Sharjah and the UAE.",body,
        [bc(L,"services.html",name),service_ld("Marble and stone shop drawings","Marble and stone shop drawings, cutting lists and fabrication drawings.",url(L,"marble.html")),
         service_ld("AutoCAD drafting and fit-out drawings","Construction-ready AutoCAD drawings for interiors and fit-out.",url(L,"services.html")+"#drafting"),
         service_ld("3D rendering","Interior and exterior 3D visualization.",url(L,"services.html")+"#3d"),
         service_ld("Contractor website design","5-page contractor website with WhatsApp button.",url(L,"website-design.html"),WEB_OFFER)])

    name="Marble Shop Drawings"
    marble_html, marble_faqs = marble_bundle(L, _here("marble.html"), _root("marble.html"))
    body = page_hero(L,"🇦🇪 Complete marble documentation","Marble &amp; stone shop drawings in Dubai &amp; the <em>UAE</em>","Shop drawings, cutting lists, fabrication drawings, designing and BOQ for marble and stone works — for contractors and fabricators in Dubai, Abu Dhabi and Sharjah. <span lang=\"ar\" class=\"ar-touch\">رسومات الرخام والحجر التنفيذية</span>",name) + f'''
<section class="section"><div class="wrap"><div class="split mb-50"><figure>{img(P,"marble-shop-drawing","Marble countertop shop drawing: plan, joint, sink cut-out, dimensions and edge profile section")}</figure><div><h2>One partner. <em>Every detail.</em></h2><p>Everything your marble project needs between design, quantity, fabrication and execution, prepared as clean AutoCAD drawing sets.</p></div></div>
<div class="grid g3">
<div class="card"><div class="b"><h3>📐 Shop Drawings</h3><p>Plans, elevations, sections and enlarged details with dimensions, stone type, thickness, edge profile and finish.</p></div></div>
<div class="card"><div class="b"><h3>📋 Cutting Lists</h3><p>Piece schedules and slab layouts planned to reduce waste and simplify fabrication.</p></div></div>
<div class="card"><div class="b"><h3>⚙️ Fabrication Drawings</h3><p>Tolerances, profiles, joints, mitres and CNC / waterjet information for manufacturing and installation.</p></div></div>
<div class="card"><div class="b"><h3>✨ Marble Designing</h3><p>2D layouts and 3D concepts, material selection and bookmatching or pattern guidance.</p></div></div>
<div class="card"><div class="b"><h3>🧮 Estimation &amp; BOQ</h3><p>Quantity takeoffs, rate analysis and Excel-ready cost summaries.</p></div></div>
<div class="card"><div class="b"><h3>🤝 Project Support</h3><p>Coordination with contractors, consultants and fabricators from concept to execution.</p></div></div></div>
<div class="actions mt-28"><a class="btn" href="contact.html?service=marble">Request marble shop drawing quote →</a>{mail_link("contact.html", "Email drawings", "btn ghost mail-link")}</div>
</div></section>
<section class="section alt"><div class="wrap split"><figure>{img(P,"cladding","Bookmatched marble wall cladding elevation drawing with veining")}</figure><div><p class="eyebrow">Every cut starts with a clear drawing</p><h2>Applications</h2><div class="tags"><span>COUNTERTOPS</span><span>VANITIES</span><span>STAIRCASES</span><span>WALL CLADDING</span><span>FLOORING</span><span>KITCHEN ISLANDS</span><span>FIREPLACES</span><span>WATERJET INLAYS</span></div>
<h3 class="mt-36">Process</h3><ol class="steps mt-14"><li>Send</li><li>Review</li><li>Draft</li><li>Approve</li><li>Fabricate</li><li>Install</li></ol></div></div></section>
<section class="section" id="related"><div class="wrap"><p class="eyebrow">Related</p><h2 class="mb-24">Where stone drawings meet the rest of the set</h2>
<div class="grid g3">
<a class="card" href="fitout-shop-drawings/"><div class="b"><span class="num">01</span><h3>Fit-out and joinery</h3><p>Ceiling, partition, kitchen and wardrobe drawings that meet the stone.</p></div></a>
<a class="card" href="services/architectural-drafting/"><div class="b"><span class="num">02</span><h3>Architectural drafting</h3><p>The wider AutoCAD set around the stone package.</p></div></a>
<a class="card" href="services/architectural-estimation/"><div class="b"><span class="num">03</span><h3>Estimation and BOQ</h3><p>Stone quantities and tender schedules measured from the sheets.</p></div></a>
<a class="card" href="marble-contractors-uae/"><div class="b"><span class="num">04</span><h3>Marble contractors</h3><p>Slab layouts, cutting lists and shop drawings for stone yards.</p></div></a>
<a class="card" href="construction-companies-uae/"><div class="b"><span class="num">05</span><h3>Construction companies</h3><p>Outsourced drawing support for UAE contractors.</p></div></a>
<a class="card" href="projects/marble-slab-cutting-layout-bathroom-cladding/"><div class="b"><span class="num">06</span><h3>Slab nesting project</h3><p>Numbered bathroom panels nested on slab photos.</p></div></a>
</div>
<p class="mt-28">See the full set on <a href="projects/">projects</a>, including the <a href="projects/entrance-lobby-waterjet-marble-medallion-flooring/">Villa Entrance Lobby Waterjet Marble Medallion &amp; Flooring Layout</a>, the <a href="projects/luxury-bathroom-marble-cladding-shop-drawings/">Luxury Bathroom Marble Wall &amp; Floor Cladding Shop Drawings</a> and the <a href="projects/venatino-marble-bath-vanity-shop-drawing/">Venatino Marble Freestanding Bath Vanity Shop Drawing</a>.</p>
</div></section>{marble_html}{faq_html(marble_faqs,"Frequently asked questions","FAQ")}{cta(L)}'''
    out[(L,"marble.html")] = shell(L,"marble.html","Marble Shop Drawings Dubai | D3DDD",
        "Shop drawings for marble in Dubai: fabrication plans, slab layouts, cutting lists and stone quantities for UAE yards, issued as DWG and PDF.",body,
        [bc(L,"marble.html",name),service_ld("Marble and stone shop drawings","Shop drawings, cutting lists, fabrication drawings and BOQ for marble and stone works in the UAE.",url(L,"marble.html")), faq_ld(marble_faqs)])

    name="Website Design"
    body = page_hero(L,"Website design for contractors — UAE","Contractor website design in Dubai — <em>AED 2,000</em>","A professional 5-page website that turns visitors into enquiries. <span lang=\"ar\" class=\"ar-touch\">تصميم مواقع للمقاولين</span>",name) + f'''
<section class="section"><div class="wrap split"><div><h3 class="mt-24">How it works</h3><ol class="steps mt-14"><li>50% deposit</li><li>Send content</li><li>We build</li><li>You review</li><li>Balance &amp; go live</li></ol><p class="notice mt-24">Domain registration, hosting fees and paid stock imagery, if needed, are not included unless agreed in writing.</p></div><figure>{img(P,"web-wireframe","Website wireframe: desktop browser layout, mobile screen and HTML code")}</figure></div></section>'''
    body += packages(L) + demos(L)
    out[(L,"website-design.html")] = shell(L,"website-design.html","Contractor Website Design, AED 2,000 | D3DDD",
        "Website design for contractors in Dubai & the UAE: 5 pages, WhatsApp button, enquiry form and SEO basics for AED 2,000 (50% upfront).",body,
        [bc(L,"website-design.html",name),service_ld("Contractor website design","5-page mobile-friendly contractor website with WhatsApp button and enquiry form.",url(L,"website-design.html"),WEB_OFFER)])

    name="About"
    about_faqs = [
        ("What services does D3DDD provide in Dubai and the UAE?",
         'D3DDD prepares marble shop drawings and stone shop drawings, architectural drafting, fit-out and joinery drawings, architectural designing, quantity estimation and BOQ, 3D visualization, and contractor websites. The main technical offer is documented on the <a href="marble.html">marble shop drawings</a> and <a href="services/architectural-drafting/">architectural drafting</a> pages.'),
        ("Who founded D3DDD, and where is the studio based?",
         "D3DDD – Dubai 3D Design &amp; Draft was founded by Shoaib Hussan. The studio is in Dubai, United Arab Emirates. Work is delivered digitally across the emirates listed above. No street address is published."),
        ("What file formats and languages do you work in?",
         "Sets are issued as AutoCAD DWG and PDF. Enquiries and drawing notes can be prepared in English, Arabic, or both."),
        ("How do I request a quote for shop drawings or drafting?",
         'Use the <a href="contact.html">contact form</a> or email info@d3ddd.com with your drawings or requirements. Shop-drawing and render fees are quoted per project. Do not send a public phone number request as a requirement; the studio does not publish a phone number.'),
    ]
    about_faq_ld = [
        ("What services does D3DDD provide in Dubai and the UAE?",
         "D3DDD prepares marble shop drawings and stone shop drawings, architectural drafting, fit-out and joinery drawings, architectural designing, quantity estimation and BOQ, 3D visualization, and contractor websites."),
        ("Who founded D3DDD, and where is the studio based?",
         "D3DDD – Dubai 3D Design & Draft was founded by Shoaib Hussan. The studio is in Dubai, United Arab Emirates. Work is delivered digitally across Dubai, Abu Dhabi, Sharjah, Ajman, Ras Al Khaimah, Umm Al Quwain and Fujairah. No street address is published."),
        ("What file formats and languages do you work in?",
         "Drawing sets are issued as AutoCAD DWG and PDF. Enquiries and drawing notes can be prepared in English, Arabic, or both."),
        ("How do I request a quote for shop drawings or drafting?",
         "Use the contact form at https://d3ddd.com/contact.html or email info@d3ddd.com with your drawings or requirements. Shop-drawing and render fees are quoted per project."),
    ]
    body = page_hero(L,"About D3DDD","A Dubai studio for marble shop drawings and architectural drafting","D3DDD – Dubai 3D Design &amp; Draft is a Dubai studio that prepares marble shop drawings, stone shop drawings, architectural drafting, quantity estimation and 3D visualization for work in Dubai and across the United Arab Emirates.",name) + f'''
<section class="section"><div class="wrap copy">
<p>The studio was founded by Shoaib Hussan. It combines technical drafting with visual design and hands-on marble and fit-out knowledge. The aim is straightforward: documentation that is accurate, clearly organized and practical to use on site, in the workshop and in consultant review.</p>
<h2>Who the work is for</h2>
<p>D3DDD works with contractors, fabricators, consultants, interior designers and project teams. Typical requests include a marble or stone package that needs fabrication and installation drawings, a fit-out set that has to be coordinated before joinery is made, a quantity take-off before material is ordered, or 3D views that help a client read a design before stone is cut.</p>
<p>Enquiries and drawing notes can be handled in English, Arabic, or both.</p>
<h2>Marble shop drawings and stone shop drawings</h2>
<p>A large part of the studio’s published work is <a href="marble.html">marble and stone shop drawings</a> for villas and residences in Dubai. That work covers fabrication drawings, slab layouts, cutting lists and stone quantities. Sets are prepared so a yard can review piece sizes, joints, edges, vein direction and cutting before any slab is cut.</p>
<p>Selected examples are collected on the <a href="projects/">projects</a> page. They include waterjet medallion and flooring layouts, bathroom wall and floor cladding, vanity tops, slab-by-slab cutting plans, door-frame and skirting nesting, and external pool and terrace tiling details. Client names and identifying details have been removed from every sheet.</p>
<p>If you need stone shop drawings for a yard or marble contractor, the same service is described for that audience on <a href="marble-contractors-uae/">shop drawings for UAE marble contractors</a>.</p>
<h2>Architectural drafting, designing and fit-out</h2>
<p><a href="services/architectural-drafting/">Architectural drafting</a> covers shop drawings, CAD detailing, as-built work, joinery and fit-out sets for Gulf construction and interior work. <a href="fitout-shop-drawings/">Fit-out and joinery shop drawings</a> are used for ceilings, partitions, kitchens, wardrobes and interior elevations.</p>
<p>Where a project still needs design development rather than fabrication drawings, <a href="services/architectural-designing/">architectural designing</a> covers concept layouts, space planning, elevations and design development. One published example is a colour-zoned villa ground-floor flooring layout prepared as a design option for client approval, before detailed marble shop drawings.</p>
<h2>Quantity estimation, 3D visualization and contractor websites</h2>
<p><a href="services/architectural-estimation/">Architectural estimation</a> covers bills of quantities (BOQ), quantity take-offs, material schedules and tender packages measured from project drawings. This sits beside marble shop drawings when a stone order has to be quantified before cutting.</p>
<p><a href="services/3d-rendering-modeling-visualization/">3D rendering, modeling and visualization</a> is used for still renders, material studies and presentation views — useful when a client or consultant needs to see stone, joinery or a space before fabrication. The studio also builds <a href="website-design.html">contractor and business websites</a> for Gulf firms; published package prices for websites are listed on that page. Shop-drawing and render fees for drafting work are quoted per project.</p>
<h2>How drawings are issued</h2>
<p>Drawing sets are issued as AutoCAD DWG and PDF. Notes can be written in English, Arabic, or both. The studio’s published approach on this page is precision (accurate dimensions and annotations), clarity (organized sheets that are easier to coordinate) and responsiveness (timely replies by email in English and Arabic).</p>
<p>Work is delivered digitally. D3DDD is based in Dubai, United Arab Emirates. There is no published street address and no public phone number. Areas served, as listed on the site, are Dubai, Abu Dhabi, Sharjah, Ajman, Ras Al Khaimah, Umm Al Quwain and Fujairah.</p>
<p>To ask for a quote, send drawings, sketches, dimensions or a short project description through the <a href="contact.html">contact form</a>. Say whether you need marble shop drawings, architectural drafting, quantity estimation, 3D visualization, or a mix.</p>
</div></section>{faq_html(about_faqs,"Frequently asked questions","FAQ")}{cta(L)}'''
    out[(L,"about.html")] = shell(L,"about.html","About D3DDD | Drafting Studio in Dubai, UAE",
        "D3DDD is a Dubai studio, founded by Shoaib Hussan, for marble shop drawings, architectural drafting, quantity estimation and 3D visualization in the UAE.",body,[bc(L,"about.html",name), faq_ld(about_faq_ld)])

    name="Contact"
    body = page_hero(L,"Get a quote — Dubai &amp; UAE","Contact D3DDD for shop drawings, drafting &amp; <em>3D rendering</em>","Send drawings, sketches, dimensions or requirements. We reply by email, in English or Arabic. <span lang=\"ar\" class=\"ar-touch\">تواصل معنا للحصول على عرض سعر</span>",name) + f'''
<section class="section"><div class="wrap split split-start"><div>
<form class="enquiry card card-pad" id="enquiry" data-u="info" data-d="d3ddd.com" name="enquiry" method="post" action="#enquiry" enctype="multipart/form-data" novalidate>
<p class="hp" aria-hidden="true"><label>Leave empty <input name="company_website" tabindex="-1" autocomplete="off"></label></p>
<div class="row"><div><label for="n">Name *</label><input id="n" name="name" required maxlength="120" autocomplete="name"></div><div><label for="co">Company</label><input id="co" name="company" maxlength="160" autocomplete="organization"></div></div>
<div class="row"><div><label for="e">Email *</label><input id="e" name="email" type="email" required maxlength="200" autocomplete="email"></div><div><label for="wa">WhatsApp (optional)</label><input id="wa" name="whatsapp" type="text" maxlength="60" autocomplete="off" placeholder="Your WhatsApp, if you want a reply there"></div></div>
<div class="row"><div><label for="s">Required service *</label><select id="s" name="service" required><option value="" selected disabled>Select a service</option><option>Marble &amp; Stone Shop Drawings</option><option>Architectural Drafting</option><option>Fit-Out &amp; Joinery Drawings</option><option>3D Visualization</option><option>Estimation &amp; BOQ</option><option>Other</option></select></div><div><label for="loc">Project location *</label><select id="loc" name="location" required><option value="" selected disabled>Select an emirate</option><option>Dubai</option><option>Abu Dhabi</option><option>Sharjah</option><option>Ajman</option><option>Ras Al Khaimah</option><option>Umm Al Quwain</option><option>Fujairah</option></select></div></div>
<label for="m">Project description *</label><textarea id="m" name="message" required maxlength="5000" placeholder="Scope, drawings you can send, and the deadline if you have one"></textarea>
<div class="attach" data-mode="direct" hidden><label for="f">Drawings or photos (optional)</label><input id="f" name="files" type="file" multiple accept=".pdf,.dwg,.jpg,.jpeg,.png,.webp,application/pdf,image/jpeg,image/png,image/webp"><p class="hint">PDF, DWG, JPG, PNG or WEBP. Up to 5 files, 10 MB each, 15 MB in total. For bigger sets, send a download link in the description.</p><ul class="file-list" aria-live="polite"></ul></div>
<p class="notice mt-14" data-mode="mailto">This form does not upload files yet. Email drawings to {mail_link("#enquiry")}. Sending opens your email app with the enquiry filled in, and you can attach the PDF or DWG there.</p>
<div class="form-status" role="status" aria-live="polite" tabindex="-1" hidden></div>
<div class="actions mt-18"><button class="btn" type="submit"><span data-mode="mailto">Send enquiry by email</span><span data-mode="direct" hidden>Send enquiry</span></button></div></form></div>
<div><h2 class="h-contact">Direct contact</h2><ul class="check"><li>{mail_link("contact.html")}</li><li>{whatsapp_html("en")}</li><li><address class="postal">Dubai, United Arab Emirates</address></li></ul>
<p class="social-line mt-14">D3DDD on <a href="{IG_URL}" rel="me noopener" target="_blank">Instagram</a> (@dubai3ddd). Shoaib Hussan on <a href="{LI_URL}" rel="me noopener" target="_blank">LinkedIn</a>.</p>
</div></div></section>'''
    out[(L,"contact.html")] = shell(L,"contact.html","Contact D3DDD | Shop Drawings Quote in Dubai",
        "Get a quote for marble shop drawings, AutoCAD drafting, fit-out drawings, 3D rendering or a contractor website in Dubai and the UAE.",body,[bc(L,"contact.html",name),{"@type":"ContactPage","url":url(L,"contact.html"),"about":{"@id":g["ORG_ID"]}}])
    out[(L,"thank-you.html")] = shell(L,"thank-you.html","Thank you | D3DDD","Your enquiry has been received.",
        '<section class="page-hero hero-short"><p class="eyebrow">Received</p><h1>Thank you.</h1><p>We’ll reply shortly. If you still need to send drawings, use the <a href="contact.html">enquiry form</a>.</p><p class="mt-14">' + mail_link("contact.html") + '</p><p class="mt-24"><a class="btn" href="./">Back to home</a></p></section>',(),True,False)

    # =============================== ARABIC ===============================
    L = "ar"; P = "../"
    faq_ar = [
     ("ما هي الرسومات التنفيذية للرخام؟", "الرسومات التنفيذية للرخام (Shop Drawings) هي مخططات تفصيلية للتصنيع والتركيب تشمل المساقط والواجهات والقطاعات وتوزيع الفواصل وتشطيب الحواف والفتحات والسماكات، ليتمكن المصنع وفريق الموقع في دبي والإمارات من القص والتركيب بدقة."),
     ("ما هي المناطق التي تخدمونها في الإمارات؟", "نعمل مع المقاولين ومصانع الرخام والاستشاريين والمصممين في دبي وأبوظبي والشارقة وعجمان ورأس الخيمة وجميع أنحاء الإمارات، ومعظم الأعمال تُسلَّم إلكترونياً."),
     ("ما صيغ الملفات التي تسلمونها؟", "نسلّم مخططات أوتوكاد بصيغة DWG وملفات PDF بشكل أساسي، والتصاميم ثلاثية الأبعاد كصور عالية الدقة. يمكن مناقشة صيغ أخرى عند طلب عرض السعر."),
     ("ماذا أرسل للحصول على عرض سعر؟", "أرسل المخططات المعمارية أو الداخلية أو الرسومات الأولية أو مقاسات الموقع أو الصور مع وصف مختصر للمطلوب والموعد النهائي، عبر نموذج الاستفسار في صفحة التواصل."),
     ("هل تقدمون الرسومات باللغة العربية؟", "نعم، نتواصل بالعربية والإنجليزية، ويمكن كتابة ملاحظات المخططات بالعربية أو الإنجليزية أو باللغتين."),
     ("كم تكلفة موقع إلكتروني للمقاول؟", "باقة موقع المقاولين بسعر 2,000 درهم إماراتي لموقع من 5 صفحات متوافق مع الجوال مع نموذج استفسار، تُدفع 50% مقدماً والباقي عند التسليم."),
     ("كيف تتم عملية إعداد الرسومات التنفيذية؟", "أرسل المخططات أو المقاسات أو الرسومات الأولية عبر البريد الإلكتروني أو نموذج الاستفسار. نراجع نطاق العمل ونؤكد السعر وموعد التسليم كتابياً، ثم نعد الرسومات ونرسلها لمراجعتك وملاحظاتك، ونسلّم الرسومات المعتمدة بصيغة DWG و PDF."),
     ("هل تعدّون جداول الكميات (BOQ) وحصر الكميات؟", "نعم. تشمل خدمة حساب الكميات جداول BOQ وحصر الكميات وجداول المواد وباقات الطرح، بما في ذلك كميات الحجر وتوزيع الألواح لأعمال الرخام."),
     ("هل يمكنني رؤية نماذج من أعمالكم؟", "نعم. تعرض صفحة المشاريع رسومات تنفيذية للرخام والحجر وتوزيع ألواح وتفاصيل تبليط من مشاريع فلل وحمّامات في دبي. زر d3ddd.com/projects/ أو اطلب نماذج عبر نموذج الاستفسار."),
    ]
    home_html, home_faqs = home_bundle(L, _here("index.html"), _root("index.html"))
    faq_ar = faq_ar + home_faqs
    body = f'''
<section class="hero" aria-labelledby="h1"><div class="hero-copy"><p class="eyebrow">🇦🇪 دبي • أبوظبي • الشارقة • الإمارات</p>
<h1 id="h1">رسومات تنفيذية وتصميم ثلاثي الأبعاد في دبي — نحوّل الأفكار إلى مساحات <em>دقيقة</em>.</h1>
<p class="lead">يقدّم D3DDD (دبي للتصميم والرسم ثلاثي الأبعاد) رسومات تنفيذية للرخام والحجر ومخططات معمارية بالأوتوكاد وتصميماً ثلاثي الأبعاد وحساب كميات للمقاولين ومصانع الرخام والاستشاريين والمصممين في دبي وأبوظبي والشارقة وجميع أنحاء الإمارات.</p>
<div class="actions"><a class="btn" href="contact.html">اطلب عرض سعر ←</a><a class="btn ghost" href="services/">تعرّف على خدماتنا</a></div></div>
{ROOM}</section>
<section class="section" aria-labelledby="svc-h"><div class="wrap"><div class="split"><div><p class="eyebrow">تصميم • تفاصيل • تسليم</p><h2 id="svc-h">رسومات الرخام ومخططات أوتوكاد والتصميم ثلاثي الأبعاد — استوديو <em>واحد</em> في الإمارات.</h2></div>
<div><p>يجمع D3DDD بين الرسم الهندسي الفني والتصميم البصري والخبرة العملية في أعمال الرخام والتشطيبات، لنقدّم مخططات أنيقة وعملية في الموقع — من تفصيلة مغسلة واحدة إلى مشروع تصميم داخلي متكامل.</p></div></div>
<div class="grid g3 mt-50">
<a class="card" href="services/architectural-drafting/"><figure>{img(P,"svc-drafting","رسومات تنفيذية ولوحة عنوان أوتوكاد")}</figure><div class="b"><span class="num">01</span><h3>الرسم المعماري التنفيذي</h3><p>رسومات تنفيذية وتفاصيل أوتوكاد وكما بُني ونجارة.</p></div></a>
<a class="card" href="services/architectural-designing/"><figure>{img(P,"svc-designing","مخطط مفهومي وواجهات")}</figure><div class="b"><span class="num">02</span><h3>التصميم المعماري</h3><p>مخططات مفهومية وتخطيط مساحات وتطوير تصميم.</p></div></a>
<a class="card" href="services/architectural-estimation/"><figure>{img(P,"svc-estimation","جدول كميات وحصر")}</figure><div class="b"><span class="num">03</span><h3>حساب الكميات</h3><p>جداول كميات وحصر وباقات طرح.</p></div></a>
<a class="card" href="services/3d-rendering-modeling-visualization/"><figure>{img(P,"svc-3d","غرفة أيزومترية وكاميرا للتصور")}</figure><div class="b"><span class="num">04</span><h3>تصميم ثلاثي الأبعاد</h3><p>صور ثابتة ونمذجة ومشاهد تجوّل.</p></div></a>
<a class="card" href="services/website-development-designing/"><figure>{img(P,"svc-web","تخطيط موقع مع زر استفسار")}</figure><div class="b"><span class="num">05</span><h3>تطوير المواقع</h3><p>مواقع أعمال وصفحات هبوط وأزرار استفسار.</p></div></a>
</div></div></section>
<section class="section alt" id="get-started" aria-labelledby="inbound-h"><div class="wrap"><p class="eyebrow">مسارات واضحة لعرض السعر</p>
<h2 class="mb-12" id="inbound-h">رسومات الرخام، مخططات أوتوكاد واعتماد الرسومات <em>التنفيذية</em></h2>
<p class="lede">قادم من مقال أو مشروع قائم؟ اختر المسار المناسب ثم أرسل المخططات عبر البريد — دون رقم هاتف على هذا الموقع.</p>
<div class="grid g3 mt-28">
<div class="card"><div class="b"><span class="num">حجر</span><h3>رسومات الرخام</h3><p>رسومات تصنيع وقوائم قص وتوزيع ألواح وجداول كميات لأعمال الحجر في دبي والإمارات.</p><div class="actions mt-14"><a class="btn" href="contact.html?service=marble">اطلب عرض رخام</a><a class="btn ghost" href="./marble.html">تفاصيل رسومات الرخام</a></div></div></div>
<div class="card"><div class="b"><span class="num">أوتوكاد</span><h3>مخططات أوتوكاد</h3><p>رسومات تنفيذية وتفاصيل CAD ونجارة وفيت آوت جاهزة للتنسيق مع المقاول.</p><div class="actions mt-14"><a class="btn" href="contact.html?service=drafting">اطلب عرض رسم</a><a class="btn ghost" href="services/architectural-drafting/">تفاصيل خدمة الرسم</a></div></div></div>
<div class="card"><div class="b"><span class="num">3D</span><h3>اعتماد الرسومات / 3D</h3><p>صور وتصميم ثلاثي الأبعاد يساعد العملاء والاستشاريين على اعتماد الشكل قبل التصنيع.</p><div class="actions mt-14"><a class="btn" href="contact.html?service=3d">اطلب عرض 3D</a><a class="btn ghost" href="services/3d-rendering-modeling-visualization/">تفاصيل التصميم ثلاثي الأبعاد</a></div></div></div>
</div></div></section>
<section class="section" aria-labelledby="how-h"><div class="wrap"><p class="eyebrow">طريقة العمل</p><h2 class="mb-40" id="how-h">أرسل. نراجع. نرسم. <em>نسلّم.</em></h2>
<ol class="steps"><li>أرسل المخططات</li><li>نراجعها</li><li>نرسم</li><li>توافق عليها</li><li>نسلّم DWG / PDF</li></ol>
<div class="tags"><span>أسطح المطابخ</span><span>المغاسل</span><span>الدرج</span><span>تكسية الجدران</span><span>الأرضيات</span><span>جزر المطبخ</span><span>المدافئ</span><span>تطعيم الووترجت</span></div></div></section>
<section class="section" aria-labelledby="why-h"><div class="wrap"><h2 class="mb-30" id="why-h">لماذا يختار المقاولون في الإمارات D3DDD</h2><div class="grid g3">
<div class="card"><div class="b"><h3>📐 منهجية عمل وفق معايير الإمارات</h3><p>مجموعات مخططات منظمة للتنسيق بين المقاول والاستشاري والمصنع.</p></div></div>
<div class="card"><div class="b"><h3>🌐 العربية والإنجليزية</h3><p>نتواصل ونكتب ملاحظات المخططات بالعربية والإنجليزية.</p></div></div>
<div class="card"><div class="b"><h3>💳 دفع سهل عبر PayPal</h3><p>ادفع عربون الموقع أو فواتير المشاريع بأمان عبر PayPal.</p></div></div></div>
<p class="areas mt-30"><strong>المناطق التي نخدمها:</strong> دبي، أبوظبي، الشارقة، عجمان، رأس الخيمة، أم القيوين، الفجيرة — في جميع أنحاء الإمارات.</p>
<p class="areas mt-12"><strong>الخدمات المشمولة:</strong> رسومات الرخام والحجر التنفيذية، الرسم المعماري، التصميم المعماري، حساب الكميات وجداول BOQ، التصميم ثلاثي الأبعاد، ومواقع المقاولين.</p>
<p class="areas mt-12"><strong>طريقة العمل ومدة التسليم:</strong> أرسل مخططاتك عبر <a href="contact.html">نموذج الاستفسار</a>. يفتح النموذج تطبيق البريد حتى ترفق الملفات. نؤكد نطاق العمل والسعر وموعد التسليم كتابياً قبل بدء الرسم. <a href="projects/">شاهد مشاريع الرسومات التنفيذية</a>.</p></div></section>
{home_html}{packages("ar")}{faq_html(faq_ar,"الأسئلة الشائعة","أسئلة وأجوبة")}{cta(L)}'''
    out[(L,"index.html")] = shell(L,"index.html","رسومات تنفيذية للرخام وتصميم ثلاثي الأبعاد في دبي | D3DDD",
        "يقدّم D3DDD رسومات تنفيذية للرخام والحجر ومخططات معمارية وتصميماً ثلاثي الأبعاد وحساب كميات للمقاولين والمصممين في دبي وأبوظبي والشارقة وجميع أنحاء الإمارات.",
        body,[faq_ld(faq_ar),{"@type":"WebSite","@id":url(L,"index.html")+"#website","url":url(L,"index.html"),"name":"D3DDD","inLanguage":"ar-AE","publisher":{"@id":g["ORG_ID"]}}])

    name="الخدمات"
    body = page_hero(L,"الخدمات — دبي والإمارات","رسومات تنفيذية ومخططات أوتوكاد وتصميم ثلاثي الأبعاد و<em>تصميم مواقع</em> في الإمارات","مخططات عملية وتصاميم بصرية للمساحات الداخلية وأعمال التشطيبات في دبي وأبوظبي والشارقة وجميع الإمارات.",name) + f'''
<section class="section" id="marble"><div class="wrap split"><figure>{img(P,"marble-shop-drawing","رسم تنفيذي لسطح مغسلة رخام مع فاصل وفتحة مغسلة وقطاع")}</figure><div><span class="num">01</span><h2>رسومات الرخام والحجر التنفيذية</h2><p>رسومات تنفيذية جاهزة للتصنيع تتضمن الأبعاد والقطاعات والواجهات ومواصفات المواد والتفاصيل المنسّقة، بالإضافة إلى قوائم القص ورسومات التصنيع وحساب الكميات.</p><ul class="check"><li>رسومات تنفيذية ورسومات تصنيع</li><li>قوائم القص وتوزيع الألواح</li><li>حصر الكميات وجداول BOQ</li></ul><p><a class="btn" href="marble.html">تفاصيل رسومات الرخام ←</a></p></div></div></section>
<section class="section alt" id="drafting"><div class="wrap split"><div><span class="num">02</span><h2>مخططات أوتوكاد ورسومات التشطيبات الداخلية</h2><p>مساقط وواجهات وقطاعات وتفاصيل ومخططات أوتوكاد (DWG) جاهزة للتنفيذ للمشاريع السكنية والتجارية وأعمال الفيت آوت.</p><ul class="check"><li>تخطيط المساحات وتوزيع الأثاث</li><li>تفاصيل النجارة والتشطيبات</li><li>مخططات الأسقف والأرضيات والواجهات</li><li>تسليم بصيغة DWG و PDF</li></ul></div><figure>{img(P,"elevation","رسم واجهة جدار بأسلوب أوتوكاد مع وحدات نجارة")}</figure></div></section>
<section class="section" id="3d"><div class="wrap split"><figure>{img(P,"kitchen","رسم واجهة خزائن مطبخ للتصميم ثلاثي الأبعاد")}</figure><div><span class="num">03</span><h2>تصميم ثلاثي الأبعاد في دبي</h2><p>تصاميم ثلاثية الأبعاد واقعية للمساحات الداخلية والخارجية تساعد العميل وجهات الاعتماد على رؤية النتيجة قبل التنفيذ.</p><ul class="check"><li>تصاميم داخلية 3D</li><li>خيارات المواد والتشطيبات</li><li>تصاميم مميزة بالرخام</li><li>صور للعرض والتقديم</li></ul></div></div></section>
<section class="section alt" id="web"><div class="wrap split"><div><span class="num">04</span><h2>تصميم مواقع للمقاولين</h2><p>مواقع سريعة ومتوافقة مع الجوال لشركات المقاولات والتشطيبات في الإمارات مع استفسارات واتساب مباشرة.</p><p class="price mt-16">2,000 درهم <small>باقة موقع المقاولين · 50% مقدماً</small></p><p><a class="btn" href="website-design.html">تفاصيل الباقة ←</a></p></div><figure>{img(P,"web-wireframe","رسم تخطيطي لمتصفح وجوال مع كود HTML لموقع مقاول")}</figure></div></section>{cta(L)}'''
    out[(L,"services.html")] = shell(L,"services.html","الخدمات | رسومات تنفيذية، مخططات أوتوكاد، تصميم ثلاثي الأبعاد ومواقع في دبي – D3DDD",
        "رسومات الرخام التنفيذية، مخططات أوتوكاد، رسومات التشطيبات، تصميم ثلاثي الأبعاد وتصميم مواقع للمقاولين في دبي وأبوظبي والشارقة.",body,
        [bc(L,"services.html",name),service_ld("رسومات الرخام والحجر التنفيذية","رسومات تنفيذية وقوائم قص ورسومات تصنيع للرخام.",url(L,"marble.html")),
         service_ld("مخططات أوتوكاد ورسومات التشطيبات","مخططات أوتوكاد جاهزة للتنفيذ.",url(L,"services.html")+"#drafting"),
         service_ld("تصميم ثلاثي الأبعاد","تصاميم ثلاثية الأبعاد داخلية وخارجية.",url(L,"services.html")+"#3d"),
         service_ld("تصميم مواقع للمقاولين","موقع من 5 صفحات مع زر واتساب.",url(L,"website-design.html"),WEB_OFFER)])

    name="رسومات الرخام"
    marble_html, marble_faqs = marble_bundle(L, _here("marble.html"), _root("marble.html"))
    body = page_hero(L,"🇦🇪 توثيق متكامل لأعمال الرخام","رسومات الرخام والحجر التنفيذية في دبي و<em>الإمارات</em>","رسومات تنفيذية وقوائم قص ورسومات تصنيع وتصميم وجداول كميات لأعمال الرخام والحجر — للمقاولين والمصانع في دبي وأبوظبي والشارقة.",name) + f'''
<section class="section"><div class="wrap"><div class="split mb-50"><figure>{img(P,"marble-shop-drawing","رسم تنفيذي لسطح رخام: مسقط وفاصل وفتحة مغسلة وأبعاد وقطاع الحافة")}</figure><div><h2>شريك واحد. <em>كل التفاصيل.</em></h2><p>كل ما يحتاجه مشروع الرخام بين التصميم والكميات والتصنيع والتنفيذ، في مجموعات مخططات أوتوكاد واضحة ومنظمة.</p></div></div>
<div class="grid g3">
<div class="card"><div class="b"><h3>📐 الرسومات التنفيذية</h3><p>مساقط وواجهات وقطاعات وتفاصيل مكبّرة مع الأبعاد ونوع الحجر والسماكة وشكل الحافة والتشطيب.</p></div></div>
<div class="card"><div class="b"><h3>📋 قوائم القص</h3><p>جداول القطع وتوزيع الألواح لتقليل الهدر وتسهيل التصنيع.</p></div></div>
<div class="card"><div class="b"><h3>⚙️ رسومات التصنيع</h3><p>التفاوتات والحواف والفواصل والزوايا ومعلومات CNC والووترجت للتصنيع والتركيب.</p></div></div>
<div class="card"><div class="b"><h3>✨ تصميم الرخام</h3><p>مخططات ثنائية الأبعاد وتصاميم ثلاثية الأبعاد واختيار المواد وتطابق العروق (بوك ماتش).</p></div></div>
<div class="card"><div class="b"><h3>🧮 حساب الكميات والتكاليف</h3><p>حصر الكميات وتحليل الأسعار وملخصات تكلفة جاهزة لبرنامج Excel.</p></div></div>
<div class="card"><div class="b"><h3>🤝 دعم المشروع</h3><p>التنسيق مع المقاولين والاستشاريين والمصانع من الفكرة حتى التنفيذ.</p></div></div></div>
<div class="actions mt-28"><a class="btn" href="contact.html?service=marble">اطلب عرض رسومات الرخام ←</a>{mail_link("contact.html", "أرسل بالبريد", "btn ghost mail-link")}</div>
</div></section>
<section class="section alt"><div class="wrap split"><figure>{img(P,"cladding","رسم واجهة تكسية جدار رخام بعروق متطابقة")}</figure><div><p class="eyebrow">كل قصّة تبدأ برسم واضح</p><h2>مجالات التطبيق</h2><div class="tags"><span>أسطح المطابخ</span><span>المغاسل</span><span>الدرج</span><span>تكسية الجدران</span><span>الأرضيات</span><span>جزر المطبخ</span><span>المدافئ</span><span>تطعيم الووترجت</span></div>
<h3 class="mt-36">مراحل العمل</h3><ol class="steps mt-14"><li>الإرسال</li><li>المراجعة</li><li>الرسم</li><li>الاعتماد</li><li>التصنيع</li><li>التركيب</li></ol></div></div></section>{marble_html}{faq_html(marble_faqs,"الأسئلة الشائعة","أسئلة وأجوبة")}{cta(L)}'''
    out[(L,"marble.html")] = shell(L,"marble.html","رسومات الرخام التنفيذية دبي | رسومات الحجر وقوائم القص وجداول الكميات – D3DDD",
        "رسومات تنفيذية للرخام والحجر في دبي وأبوظبي والشارقة: رسومات تصنيع، قوائم قص، توزيع الألواح وجداول كميات بصيغة أوتوكاد DWG و PDF.",body,
        [bc(L,"marble.html",name),service_ld("رسومات الرخام والحجر التنفيذية","رسومات تنفيذية وقوائم قص ورسومات تصنيع وجداول كميات للرخام في الإمارات.",url(L,"marble.html")), faq_ld(marble_faqs)])

    name="تصميم المواقع"
    body = page_hero(L,"تصميم مواقع للمقاولين — الإمارات","تصميم مواقع للمقاولين في دبي — <em>2,000 درهم</em>","موقع احترافي من 5 صفحات يحوّل الزوار إلى استفسارات.",name) + f'''
<section class="section"><div class="wrap split"><div><h3 class="mt-24">كيف نعمل</h3><ol class="steps mt-14"><li>دفعة 50%</li><li>أرسل المحتوى</li><li>نبني الموقع</li><li>تراجعه</li><li>الدفعة الثانية والإطلاق</li></ol><p class="notice mt-24">لا تشمل الباقة تسجيل النطاق ورسوم الاستضافة والصور المدفوعة إن لزمت، إلا إذا تم الاتفاق على ذلك كتابياً.</p></div><figure>{img(P,"web-wireframe","رسم تخطيطي لموقع: متصفح وشاشة جوال وكود HTML")}</figure></div></section>'''
    body += packages(L) + demos(L)
    out[(L,"website-design.html")] = shell(L,"website-design.html","تصميم مواقع للمقاولين دبي | موقع 5 صفحات بسعر 2,000 درهم – D3DDD",
        "تصميم مواقع للمقاولين في دبي والإمارات: 5 صفحات، زر واتساب، نموذج استفسار وأساسيات SEO بسعر 2,000 درهم (50% مقدماً).",body,
        [bc(L,"website-design.html",name),service_ld("تصميم مواقع للمقاولين","موقع من 5 صفحات متوافق مع الجوال مع زر واتساب ونموذج استفسار.",url(L,"website-design.html"),WEB_OFFER)])

    name="من نحن"
    body = page_hero(L,"عن D3DDD","استوديو تصميم ورسم هندسي في دبي لـ<em>مشاريع حقيقية.</em>","دبي للتصميم والرسم ثلاثي الأبعاد — رسم هندسي وتصميم ثلاثي الأبعاد وخبرة في الرخام تحت سقف واحد.",name) + f'''
<section class="section"><div class="wrap split"><figure>{img(P,"table","رسم خطي أيزومتري لطاولة طعام")}</figure><div><h2>منهجيتنا</h2><p>يجمع D3DDD — دبي للتصميم والرسم ثلاثي الأبعاد — بين الرسم الهندسي الفني والتصميم البصري والخبرة العملية في الرخام وأعمال التشطيبات.</p><p>نعمل مع المقاولين ومصانع الرخام والاستشاريين ومصممي الديكور الداخلي وفرق المشاريع في جميع أنحاء الإمارات، ونقدّم مخططات واضحة ومنظمة وعملية في الموقع.</p><ul class="check"><li>الدقة: أبعاد وملاحظات صحيحة</li><li>الوضوح: لوحات منظمة لتسهيل التنسيق</li><li>سرعة التواصل: ردود سريعة عبر البريد بالعربية والإنجليزية</li></ul></div></div></section>{cta(L)}'''
    out[(L,"about.html")] = shell(L,"about.html","من نحن | D3DDD دبي للتصميم والرسم – استوديو رسومات تنفيذية في الإمارات",
        "D3DDD استوديو رسم هندسي وتصميم في دبي متخصص في رسومات الرخام التنفيذية ومخططات أوتوكاد والتصميم ثلاثي الأبعاد للمقاولين في الإمارات.",body,[bc(L,"about.html",name)])

    name="تواصل معنا"
    body = page_hero(L,"اطلب عرض سعر — دبي والإمارات","تواصل مع D3DDD للرسومات التنفيذية ومخططات أوتوكاد و<em>التصميم ثلاثي الأبعاد</em>","أرسل المخططات أو الرسومات الأولية أو المقاسات أو المتطلبات، وسنرد عبر البريد بالعربية أو الإنجليزية.",name) + f'''
<section class="section"><div class="wrap split split-start"><div>
<form class="enquiry card card-pad" id="enquiry" data-u="info" data-d="d3ddd.com" name="enquiry-ar" method="post" action="#enquiry" enctype="multipart/form-data" novalidate>
<p class="hp" aria-hidden="true"><label>اتركه فارغاً <input name="company_website" tabindex="-1" autocomplete="off"></label></p>
<div class="row"><div><label for="n">الاسم *</label><input id="n" name="name" required maxlength="120" autocomplete="name"></div><div><label for="co">الشركة</label><input id="co" name="company" maxlength="160" autocomplete="organization"></div></div>
<div class="row"><div><label for="e">البريد الإلكتروني *</label><input id="e" name="email" type="email" required maxlength="200" autocomplete="email" dir="ltr"></div><div><label for="wa">واتساب (اختياري)</label><input id="wa" name="whatsapp" type="text" maxlength="60" autocomplete="off" dir="ltr" placeholder="إن أردت الرد عبر واتساب"></div></div>
<div class="row"><div><label for="s">الخدمة المطلوبة *</label><select id="s" name="service" required><option value="" selected disabled>اختر الخدمة</option><option value="Marble &amp; Stone Shop Drawings">رسومات الرخام والحجر التنفيذية</option><option value="Architectural Drafting">الرسم المعماري التنفيذي</option><option value="Fit-Out &amp; Joinery Drawings">رسومات الفيت آوت والنجارة</option><option value="Architectural Design">التصميم المعماري</option><option value="Estimation &amp; BOQ">حساب الكميات والتقدير</option><option value="3D Visualization">تصميم ثلاثي الأبعاد / نمذجة</option><option value="Website">تطوير وتصميم المواقع</option><option value="Other">أخرى</option></select></div><div><label for="loc">موقع المشروع *</label><select id="loc" name="location" required><option value="" selected disabled>اختر الإمارة</option><option value="Dubai">دبي</option><option value="Abu Dhabi">أبوظبي</option><option value="Sharjah">الشارقة</option><option value="Ajman">عجمان</option><option value="Ras Al Khaimah">رأس الخيمة</option><option value="Umm Al Quwain">أم القيوين</option><option value="Fujairah">الفجيرة</option></select></div></div>
<label for="m">تفاصيل المشروع *</label><textarea id="m" name="message" required maxlength="5000" placeholder="نطاق العمل، المخططات المتوفرة، الموعد النهائي…"></textarea>
<div class="attach" data-mode="direct" hidden><label for="f">مخططات أو صور (اختياري)</label><input id="f" name="files" type="file" multiple accept=".pdf,.dwg,.jpg,.jpeg,.png,.webp,application/pdf,image/jpeg,image/png,image/webp"><p class="hint">PDF أو DWG أو JPG أو PNG أو WEBP. حتى 5 ملفات، 10 ميغابايت لكل ملف و15 ميغابايت إجمالاً. للمجموعات الأكبر أضف رابط تنزيل في التفاصيل.</p><ul class="file-list" aria-live="polite"></ul></div>
<p class="notice mt-14" data-mode="mailto">استخدم هذا النموذج. عند الإرسال يفتح تطبيق البريد مع التفاصيل حتى ترفق المخططات قبل خروج الرسالة. يمكنك أيضاً الكتابة إلى {mail_link("#enquiry")}.</p>
<div class="form-status" role="status" aria-live="polite" tabindex="-1" hidden></div>
<div class="actions mt-18"><button class="btn" type="submit"><span data-mode="mailto">أرسل الاستفسار عبر البريد</span><span data-mode="direct" hidden>أرسل الاستفسار</span></button></div></form></div>
<div><h2 class="h-contact">تواصل مباشر</h2><ul class="check"><li>{mail_link("contact.html")}</li><li>{whatsapp_html("ar")}</li><li><address class="postal">Dubai, United Arab Emirates</address></li></ul>
<p class="mt-12">العنوان: دبي، الإمارات العربية المتحدة. نخدم دبي وأبوظبي والشارقة وبقية الإمارات، دون عنوان شارع وبدون رقم هاتف.</p>
<p class="social-line mt-14">D3DDD على <a href="{IG_URL}" rel="me noopener" target="_blank">إنستغرام</a> (@dubai3ddd). شعيب حسين على <a href="{LI_URL}" rel="me noopener" target="_blank">لينكدإن</a>.</p>
</div></div></section>'''
    out[(L,"contact.html")] = shell(L,"contact.html","تواصل مع D3DDD | عرض سعر رسومات تنفيذية وتصميم ثلاثي الأبعاد دبي والإمارات",
        "اطلب عرض سعر لرسومات الرخام التنفيذية أو مخططات أوتوكاد أو رسومات التشطيبات أو التصميم ثلاثي الأبعاد أو موقع للمقاولين في دبي والإمارات.",body,[bc(L,"contact.html",name),{"@type":"ContactPage","url":url(L,"contact.html"),"about":{"@id":g["ORG_ID"]}}])
    out[(L,"thank-you.html")] = shell(L,"thank-you.html","شكراً لك | D3DDD","تم استلام استفسارك.",
        '<section class="page-hero hero-short"><p class="eyebrow">تم الاستلام</p><h1>شكراً لك.</h1><p>سنرد عليك قريباً. إذا بقيت بحاجة لإرسال مخططات فاستخدم <a href="contact.html">نموذج الاستفسار</a>.</p><p class="mt-14">' + mail_link("contact.html") + '</p><p class="mt-24"><a class="btn" href="./">العودة للرئيسية</a></p></section>',(),True,False)
    return out
