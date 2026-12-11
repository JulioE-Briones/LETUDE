# IACET-2026-MKT-01 · Marketing Strategy and Website Services (Phases 1 and 2), estilo pop (US Letter).
# Sigue el orden de la Sección 9 del RFP: carta, perfil, experiencia, enfoque, equipo, cronograma,
# precios, medición, visión multianual, referencias y excepciones. Uso: python3 gen_iacet.py
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../lote5/v2"))
sys.path.insert(0, os.path.join(HERE, "../lote6"))
import gen_us as G
from gen6 import TABLE

D = dict(slug="iacet-2026-mkt-01", foot="IACET · RFP IACET-2026-MKT-01", tex_light="paper", tex_grad="liquid-bw",
 vars="--bg:#f4f6fb;--ink:#121a33;--mut:#56607a;--p1:#1d3f8f;--p2:#e0a21b;--t1:#e3e9fa;--hl:#ffe08a;--hl2:#ffc23d;--b1:#d3ddf5;--b2:#ffeccc;--g1:#0e1f4d;--g2:#1d3f8f;--g3:#e0a21b;")
F = D["foot"]
G.CUR.clear(); G.CUR.update(D)
ic, sp, page, P = G.ic, G.spark, G.page, G.P

def kick(n, t): return f'<div class="kick">{n} · {t}</div>'
def tbl(head, rows, tot=None):
    r = "".join(f'<tr><td><b>{a}</b><small>{b}</small></td><td class="r">{c}</td></tr>' for a, b, c in rows)
    t = "".join(f'<tr class="tot"><td>{a}</td><td class="r">{c}</td></tr>' for a, c in (tot or []))
    return f'<table class="ft2"><tr><th>{head[0]}</th><th class="r">{head[1]}</th></tr>{r}{t}</table>'
def mini_list(items, cols=2):
    return G.minis([(h, p, c) for h, p, c in items], cols)

CONCEPT = '''<div style="display:grid;grid-template-columns:1.35fr 1fr;gap:20px;align-items:start">
<div class="browser"><div class="bar"><i></i><i></i><i></i><span>iacet.org · for training providers</span></div>
<div class="nav"><b style="color:#0e1f4d">IACET</b><div><span>Accreditation</span><span>Aligned Learning</span><span>Find providers</span><span>About</span><span class="pill" style="background:#e0a21b;color:#0e1f4d">Talk to us</span></div></div>
<div style="background:linear-gradient(120deg,#0e1f4d,#1d3f8f);color:#fff;padding:14px 16px">
<div style="font:700 7pt IT;letter-spacing:.16em;color:#ffd77a">FOR TRAINING PROVIDERS</div>
<div style="font:800 15.5pt/1.05 ID;margin-top:6px">Show that your training works.<br>Every course, every time.</div>
<p style="font-size:7.2pt;color:#d9e2fb;margin:6px 0 0">Accreditation looks at the system behind your learning, not one course at a time.</p></div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;padding:10px 12px 12px">
<div style="border:1px solid #e6e9f2;border-radius:9px;padding:8px;font-size:7pt"><b style="display:block;font:800 8.2pt ID;color:#1d3f8f">1 · Is it for us?</b>A 3-minute self-check</div>
<div style="border:1px solid #e6e9f2;border-radius:9px;padding:8px;font-size:7pt"><b style="display:block;font:800 8.2pt ID;color:#1d3f8f">2 · See the path</b>Steps, time and cost</div>
<div style="border:1px solid #e6e9f2;border-radius:9px;padding:8px;font-size:7pt"><b style="display:block;font:800 8.2pt ID;color:#1d3f8f">3 · Talk to us</b>Book a Discovery Session</div></div></div>
<div style="display:grid;gap:10px">
<div class="card" style="padding:12px 14px;font-size:7.2pt"><div style="font:800 7.4pt IT;letter-spacing:.14em;color:#1d3f8f">SELF-CHECK · RESULT</div>
<div style="font:800 11pt/1.1 ID;margin:6px 0">You look ready to start.</div>
<div style="height:6px;border-radius:4px;background:#e3e9fa;margin:6px 0"><div style="width:78%;height:6px;border-radius:4px;background:#e0a21b"></div></div>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:8px"><span>Next: a 35-minute Discovery Session</span><span style="background:#1d3f8f;color:#fff;border-radius:7px;padding:3px 9px;font-weight:700">Book</span></div></div>
<div class="card" style="padding:12px 14px;font-size:7.2pt"><div style="font:800 7.4pt IT;letter-spacing:.14em;color:#e0a21b">NOT READY YET?</div>
<div style="font:800 11pt/1.1 ID;margin:6px 0">Align with the Standard first.</div>
<div>Aligned Learning courses and contract training help you build the system before you apply.</div></div></div></div>'''

LETTER = f'''<div class="card" style="padding:20px 26px;font-size:9.6pt;line-height:1.5;max-width:8.8in">
<p style="margin:0 0 9px">Dear Mr. Bowman and the IACET team,</p>
<p style="margin:0 0 9px">TWO&amp;HUMAN is pleased to submit this proposal for RFP IACET-2026-MKT-01. <b>We are bidding on both phases</b>: Phase 1, Strategy and Brand Foundation, and Phase 2, Website, priced separately so IACET can award them together or apart.</p>
<p style="margin:0 0 9px">Our proposal starts where your RFP does: the gap between the 800+ organizations that registered for the introduction to accreditation webinar in 2025 and the roughly 150 that went on to buy the standard and application. Phase 1 finds out, with evidence, who IACET should pursue first and what they need to hear. Phase 2 turns that into a website your staff can run on their own, built to WCAG 2.1 AA and to be read correctly by people and by AI answer engines.</p>
<p style="margin:0 0 9px">We deliver work, not just recommendations: messaging your staff can apply, templates, a designed follow-up path and a site that does not need a developer for every change. We work remotely from Argentina, two hours ahead of US Eastern Time in winter, and live in English with your team.</p>
<p style="margin:0 0 9px">Primary contact: <b>Julio Briones</b>, Co-founder · julio@twoandhuman.com · +54 381 509 8972.</p>
<p style="margin:0">Sincerely,<br><span style="font:italic 700 16pt Georgia,serif;color:#1d3f8f">Julio Briones</span><br>Julio Briones · Co-founder, TWO&amp;HUMAN · electronic signature</p></div>'''

h = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Professional Credit, Clearly Told — TWO&amp;HUMAN × IACET</title>'
     f'<link rel="stylesheet" href="../../assets/pop.css"><link rel="stylesheet" href="../../assets/pop-us.css">'
     f'<style>body{{{D["vars"]}}}{TABLE}.ft2 td{{padding:6px 12px;font-size:9.2pt}}.ft2 td small{{font-size:7.8pt}}</style></head><body>\n')

# Portada
h += page(ic("medal", "width:2.9in;right:0.6in;top:1.0in") + ic("computer", "width:1.5in;right:0.8in;top:5.1in") +
          sp("sh00", "#ffffff", "0.7in", "left:5.6in;top:0.75in;opacity:.85") + sp("sh29", "#e0a21b", "0.45in", "left:0.45in;top:6.9in;opacity:.9") +
          '<div class="kick">Proposal · RFP IACET-2026-MKT-01 · Phase 1 and Phase 2</div>'
          '<h1 style="max-width:6.4in">Fifty years of quality. <span class="mk">Now make it easy to choose.</span></h1>'
          '<p class="sub" style="max-width:5in">A research-based marketing strategy and brand foundation, then a website your staff can run on their own: built for the people IACET should reach first.</p>'
          '<div class="meta"><div><b>Prepared for</b>International Accreditors for Continuing Education and Training (IACET)<br>Attn. Randy Bowman, President &amp; CEO</div><div><b>Prepared by</b>TWO&amp;HUMAN<br>Julio Briones · Mariam Neme</div><div><b>Date</b>December 2026</div></div>', F, "pg grad")
# 1 Carta
h += page(kick("1", "Cover letter") + '<h2>Bidding on <span class="mk">Phase 1 and Phase 2.</span></h2>' + LETTER, F)
# 2 Perfil
h += page(ic("cube", "width:1.4in;right:0.75in;top:0.45in", "i3 r1") + kick("2", "Firm profile") +
          '<h2>A founder-led studio for <span class="mk">strategy, brand and web.</span></h2>' +
          G.stats([("2026","founded in San Miguel de Tucumán, Argentina"),("2","co-founders who do the work: strategy and engineering"),("EN · ES","working languages, live and in writing"),("+2 h","ahead of US Eastern Time in winter")]) +
          '<div style="margin-top:14px">' + mini_list([
            ("Organization","TWO&amp;HUMAN is a marketing and software studio owned and run by its co-founders, Julio Briones and Mariam Neme. It works remotely for organizations in the Americas.",""),
            ("Contracting and payment","We contract under US law, accept Virginia as governing law, invoice in US dollars and provide IRS Form W-8BEN-E.","Q35 · Q41"),
            ("Sanctions","Neither TWO&amp;HUMAN nor any party in this proposal is located in a sanctioned country or listed by OFAC. Argentina is not subject to US sanctions.","Q7"),
            ("Insurance","Certificates before work begins at IACET's minimums: general liability $1M / $2M, professional liability $1M and, for Phase 2, cyber liability $1M.","Q36")], 2) + '</div>', F)
# 3 Experiencia
h += page(ic("file-text", "width:1.4in;right:0.75in;top:0.45in", "i3 r2") + kick("3", "Relevant experience") +
          '<h2>What we can show, <span class="mk">stated plainly.</span></h2>' +
          '<div class="card tint" style="padding:14px 20px;margin-bottom:14px"><p style="font-size:10pt">Section 9 asks for at least two case studies with measurable outcomes and three references from comparable engagements. We cannot meet that in full. As Q3 and Q8 allow, we say so and offer the closest alternatives below, so the panel can judge our approach and our work directly.</p></div>' +
          mini_list([
            ("Work prepared for IACET","A concept for the journey reviewers asked to see in Q29: a training provider exploring accreditation for the first time. See the work sample on page 9.","Work sample"),
            ("Brand systems","Concept brands created by TWO&amp;HUMAN show how we build a complete identity: palette, type, templates and applications. Fictional brands, labeled as such.","Work sample"),
            ("The people who do the work","Julio has coordinated marketing deliverables, revisions and quality control for international B2B and B2C clients. Mariam builds websites, integrations and analytics.","Team"),
            ("A finalist interview","We would welcome walking the panel through the research plan, the prioritization model and the site architecture, live in English.","Week of Jan 11")], 2), F)
# 4 Lo que entendimos
h += page(ic("chat-bubble", "width:1.7in;right:0.7in;top:0.5in") + kick("4", "Approach · what we understood") +
          '<h2>Conversion, not traffic, <span class="mk">is the central problem.</span></h2>' +
          G.stats([("800+","organizations registered for the 2025 introduction webinar"),("~150","went on to buy the standard and application"),("650","accredited providers, out of about 3 million US training organizations"),("1,000+","website pages, about 150 of them core content")]) +
          '<div class="row c2" style="margin-top:14px"><div class="card tint"><h3>What IACET needs</h3><p>Evidence on where to aim first (audiences, sectors, countries and products), a story that explains accreditation to organizations without a regulatory driver, and a site that guides each audience to the next step.</p></div>'
          '<div class="card solid"><h3>What success looks like</h3><p>The Board approves priorities it can defend on data, staff apply the messaging without consultants, more webinar registrants become applicants, and the new site launches in the 50th-anniversary year without losing search equity.</p></div></div>'
          '<p class="small" style="margin-top:10px">Sources: RFP IACET-2026-MKT-01 (Nov 16, 2026) and IACET\'s consolidated answers to respondent questions (Dec 3, 2026).</p>', F)
# 5 Fase 1: investigación y priorización
h += page(ic("zoom", "width:1.4in;right:0.75in;top:0.45in", "i3 r1") + kick("4", "Approach · Phase 1 research and prioritization") +
          '<h2>A prioritization the Board <span class="mk">can defend on data.</span></h2>' +
          mini_list([
            ("4.1 Who we will hear from","Two staff workshops; a short Board survey; interviews with 8 current providers, 6 lapsed providers and 10 organizations that engaged and did not convert, recruited by IACET from webinar and Discovery Session records.","24 interviews · $100 incentives included"),
            ("4.1 Data sources","AMS records by industry, country and tenure; email engagement; Google Analytics and Search Console; HubSpot as it fills; the 2026 provider survey, built on rather than repeated; a competitive and category review.","Data in, not opinions"),
            ("4.1 AI visibility baseline","40 questions a prospect would really ask, run in four AI assistants before any content changes, scored for presence, accuracy and source. Re-measured after launch.","Baseline before changes"),
            ("4.2 and 4.5 How we prioritize","Each audience, sector and country is scored on size, accessibility, propensity and expected return, using AMS data and public sources such as US Census County Business Patterns. The weights are agreed with the CEO before scoring.","Transparent scoring model")], 2) +
          '<p class="small" style="margin-top:10px">Deliverable: research findings report with an executive summary for the Board (Q2 2027), and a defended first, second and third audience recommendation.</p>', F)
# 6 Fase 1: mensaje, marca, estrategia y activación
h += page(ic("target", "width:1.4in;right:0.75in;top:0.45in", "i3 r2") + kick("4", "Approach · Phase 1 messaging, brand and strategy") +
          '<h2>From a hard story <span class="mk">to words staff can use.</span></h2>' +
          G.minis([
            ("4.3 Messaging","Positioning, messages by priority audience, plain-language guidance and a tested view of the CEU and the 'professional credit' idea, checked with interview participants.","Messaging platform"),
            ("4.4 Brand, bounded","An assessment of the Brand &amp; Style Guide first. The base price covers refinement: voice, color, type, imagery and accessible contrast. A new logo is a separate option, used only if research supports it.","Refinement by default"),
            ("4.5 Products and markets","What to lead with, sector and country opportunity, and a route to market for Aligned Learning, including the path for prospects not ready to apply.","Go-to-market"),
            ("4.6 Strategy and KPIs","Channel roadmap with an explicit social media view, use of analytics, FY2028 activation and geofencing at events, budget guidance by level, KPIs and what to insource or automate.","Board-ready KPIs"),
            ("4.7 Activation","Messaging applied to email, social and thought leadership; Discovery Session materials; the designed follow-up path built by IACET's HubSpot partner; staff training.","Deliverables, not advice"),
            ("Briefing Phase 2","User journeys, sitemap direction, content strategy and conversion paths, so the website is built on the strategy.","Phase 2 brief")], 3), F)
# 7 Fase 2
h += page(ic("computer", "width:1.4in;right:0.75in;top:0.45in", "i3 r1") + kick("4", "Approach · Phase 2 website") +
          '<h2>A site staff can run, <span class="mk">and AI can read correctly.</span></h2>' +
          G.minis([
            ("Platform: WordPress","Open source, block editor with locked patterns and roles, hosted in an IACET-owned account with a managed WordPress host. IACET can move it to any host or provider.","No lock-in"),
            ("Journeys and search","Guided paths for each priority audience, global search across content types and a maintainable FAQ, plus cookie consent for international visitors.","From Phase 1"),
            ("Accessibility method","Contrast and structure set in design, automated checks on every template, manual keyboard and screen-reader tests, and a WCAG 2.1 AA conformance report at launch.","WCAG 2.1 AA"),
            ("Migration and SEO","Inventory of every page: keep, rewrite or retire. About 150 core pages rebuilt; the archive kept as a searchable archive with a tested 301 redirect map. Search Console watched after launch.","Search equity protected"),
            ("AMS and HubSpot","Read-only AMS feeds for the provider directory, CEU acceptance and calendar, cached so the site stays up if a feed pauses; native HubSpot forms.","What we need: REST, JSON, token"),
            ("AI discoverability","Answer-first pages, schema.org markup, clean HTML and consistent facts, measured against the Phase 1 AI baseline.","Measured, not assumed")], 3), F)
# 8 Concepto (muestra de trabajo)
h += page(kick("4", "Work sample · preliminary concept") + '<h2>A training provider\'s first visit, <span class="mk">to a Discovery Session.</span></h2>'
          '<div class="zm">' + CONCEPT + '</div><p class="concept">Preliminary concept prepared for this proposal, the journey reviewers asked to see in Q29. Not an official IACET design: final work follows the Phase 1 strategy and the IACET brand.</p>', F)
# 9 Presencia de marca (muestra)
PUBLIC = [("traza","TRAZA","Urban accessories"),("ayven","AYVEN","Performance apparel"),("atelier-lorenzo","Atelier Lorenzo","Leather atelier"),
          ("paleta-loca","Paleta Loca","Ice cream"),("el-taco-clubs" if False else "el-taco-club","El Taco Club","Restaurant"),("serena-ritual","Serena Ritual","Spa and wellness")]
bp = G.brands_page(dict(brands=PUBLIC, tapes=[2,5,1], brand_h='Brand systems <span class="mk">built to be used.</span>',
        brand_side="We design every touchpoint a brand needs. For IACET, that standard applies to the refreshed guidelines, templates and the website design system."), F)
h += bp.replace('<div class="kick">05 · Brand presence</div>', kick("4", "Work sample · brand systems"))
# 10 Equipo
h += page(kick("5", "Project team") + '<h2>The two people <span class="mk">who will do the work.</span></h2>'
          '<div class="row c2" style="gap:14px">'
          '<div class="card who"><div class="face" style="background-image:url(../../assets/img5/julio.jpg)"></div><div><h3 style="margin:0">Julio Briones</h3><p style="font-size:9pt;color:var(--p1);font-weight:700;margin:2px 0 4px">Co-founder · Strategy, research and brand lead</p><p style="font-size:9pt">Primary contact. Leads interviews, prioritization, messaging, brand refinement and the strategy. Phase 1: 70% of his time. Phase 2: 40% (content, journeys, migration decisions).</p></div></div>'
          '<div class="card who"><div class="face" style="background-image:url(../../assets/img5/mariam.jpg)"></div><div><h3 style="margin:0">Mariam Neme</h3><p style="font-size:9pt;color:var(--p1);font-weight:700;margin:2px 0 4px">Co-founder · Software engineer</p><p style="font-size:9pt">Leads data analysis and the AI baseline in Phase 1 (30% of her time), then the WordPress build, integrations, accessibility and launch in Phase 2 (80%).</p></div></div></div>'
          '<div style="margin-top:14px">' + G.qas([
            ("Subcontractors?","None. If IACET wants translation or a third-party accessibility audit later, we would name the provider for approval first."),
            ("How do we stay in touch?","A weekly written update, a call every two weeks, and live meetings in English at times that suit US Eastern Time.")]) + '</div>', F)
# 11 Cronograma
h += page(ic("calender", "width:1.4in;right:0.75in;top:0.45in", "i3 r1") + kick("6", "Project schedule") +
          '<h2>Strategy for the May Board, <span class="mk">a site in the anniversary year.</span></h2>' +
          G.phases([("Feb – Mar 2027","Phase 1 · discover",["Kickoff, week of Feb 1","Interviews and data","AI visibility baseline"]),
                    ("Apr – May 2027","Phase 1 · decide",["Prioritization and messaging","Brand and strategy","Board, May 20–21"]),
                    ("Jun – Jul 2027","Phase 1 close · Phase 2 start",["Activation and training","Scope confirmation","Journeys and design"]),
                    ("Aug – Dec 2027","Phase 2 · build and launch",["Build and migration","Testing and training","Launch, December 2027"])]) +
          '<div class="card tint" style="margin-top:14px;padding:12px 18px"><p style="font-size:9.6pt"><b style="color:var(--ink)">IACET staff time, realistic:</b> about 45 hours in Phase 1 (CEO approvals, two staff in workshops, data access, recruiting invitations) and about 60 hours in Phase 2 (reviews, AMS feeds, content decisions, training). Five business days per review, as Q23 suggests.</p></div>', F)
# 12 Precios
P1 = [("4.1 Discovery and research","Workshops, 24 interviews with incentives, data review, AI visibility baseline, findings report","12,800"),
      ("4.2 Audience identification and prioritization","Segmentation, scoring model, defended recommendation","7,600"),
      ("4.3 Messaging by audience","Positioning, messaging architecture, language guidance, CEU framing","6,400"),
      ("4.4 Brand identity, refinement","Guide assessment, refined identity, accessible guidelines","8,200"),
      ("4.5 Products, services, industries and geographies","Opportunity assessment, Aligned Learning route to market","5,600"),
      ("4.6 Strategy, channel roadmap and KPIs","Social media view, budget guidance, KPI framework, Phase 2 brief","6,800"),
      ("4.7 Initial activation and enablement","Messaging applied, templates, follow-up path design, training","7,400")]
P2 = [("Journeys, UX and design system","Audience journeys, wireframes, design concepts, design system","9,800"),
      ("CMS build","WordPress, roles and patterns, search and FAQ, cookie consent","14,200"),
      ("Accessibility","WCAG 2.1 AA in design and testing, conformance report","3,600"),
      ("AMS and HubSpot integration","Read-only AMS feeds with caching, native HubSpot forms","5,400"),
      ("Content migration and archive","Inventory, core pages moved, searchable archive","6,200"),
      ("SEO preservation, redirects and AI discoverability","Redirect map, structured data, monitoring","3,800"),
      ("Analytics and integrations audit","GA4 and KPI dashboard; rebuild, replace or retire","3,600"),
      ("Training, documentation and launch","Governance model, editor training, launch support","3,200"),
      ("First-year support and maintenance","12 months after launch: updates, security, backups, fixes","4,200")]
h += page(ic("money-bag", "width:1.3in;right:0.7in;top:0.35in", "i3 r2") + kick("7", "Pricing (USD)") +
          '<h2>$108,800 for both phases, <span class="mk">by deliverable area.</span></h2>'
          '<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:start">' +
          tbl(("Phase 1 · fixed", "USD"), P1, [("Phase 1 total", "54,800")]) +
          tbl(("Phase 2 · fixed", "USD"), P2, [("Phase 2 total", "54,000")]) + '</div>', F)
h += page(ic("calculator", "width:1.2in;right:0.75in;top:0.4in", "i3 r1") + kick("7", "Pricing · options, rates and terms") +
          '<h2>Clear options, <span class="mk">nothing hidden.</span></h2>' +
          G.minis([
            ("Combined award","If both phases are awarded to TWO&amp;HUMAN, Phase 2 is reduced by $2,800, for a combined total of $106,000.","Q45"),
            ("Hosting, at cost","Managed WordPress hosting in IACET's account, estimated at $600 for the first year, shown apart from the build fee.","Q91"),
            ("Optional lines","Core-page copywriting, about 40 pages: $7,500 · New logo mark, if research supports it: $4,500 · Pre-launch security test: $1,200 · 50th-anniversary mark: $2,400.","Separately priced"),
            ("Out of scope and later years","$60 per hour, quoted in writing first. Support after year one: $350 per month, renewable yearly, cancellable with 60 days' notice.","Q47 · Q99"),
            ("Payments","Phase 1: 20% at signature, 40% at the Board presentation, 40% on acceptance. Phase 2: by milestone after scope confirmation, then monthly support.","Q38"),
            ("Included and excluded","Included: research incentives, our software and tools, no travel. Excluded: paid media, stock imagery beyond what we include, HubSpot and AMS development.","Q46 · Q50")], 3) +
          '<p class="small" style="margin-top:10px">Phase 1 prices valid 90 days; Phase 2 prices valid through December 31, 2027 (Q39). If the scope cannot be delivered within budget, we would say so at the scope-confirmation point, not after.</p>', F)
# 13 Medición
h += page(ic("chart", "width:1.4in;right:0.75in;top:0.45in", "i3 r1") + kick("8", "Measurement") +
          '<h2>How we will know <span class="mk">it is working.</span></h2>' +
          G.minis([
            ("Our own work","Deliverables accepted on time, the Board adopting the priorities in May, staff applying the messaging without us, and site launch with no loss of organic traffic to core pages.","Our scorecard"),
            ("Conversion KPIs","Webinar registrant to standard and application purchase (2025: about 150 of 800+), Discovery Session to application, and time from first contact to application.","Central KPI"),
            ("Retention KPIs","First-cycle renewal rate and the share of small providers at risk, the attrition signals in the 2026 survey.","Retention"),
            ("Visibility KPIs","Organic sessions to core pages, AI answer presence and accuracy against the Phase 1 baseline, and LinkedIn engagement by audience.","Reach"),
            ("Staff KPIs","Pages published by staff without a developer, and time from draft to published.","Independence"),
            ("Cadence","A monthly dashboard and a quarterly Board summary, set up in Phase 1 and fed by the new site in Phase 2.","Board-ready")], 3), F)
# 14 Multianual
h += page(ic("rocket", "width:1.4in;right:0.75in;top:0.45in", "i3 r2") + kick("9", "Multi-year perspective") +
          '<h2>By year three, <span class="mk">IACET runs the engine.</span></h2>' +
          G.phases([("FY2027","Foundation",["Strategy and brand","New website","Staff trained"]),
                    ("FY2028","Activation",["Campaigns by priority audience","Nurture and geofencing","KPIs reported monthly"]),
                    ("FY2029+","Scale",["What the data proves","Secondary audiences","Automation"])]) +
          '<div class="card tint" style="margin-top:14px;padding:12px 18px"><p style="font-size:9.6pt"><b style="color:var(--ink)">What IACET does for itself by year three:</b> publishes and updates the site, runs the email and nurture program in HubSpot, produces routine content from the templates and reports the KPIs. Our role narrows to quarterly strategy, campaign creative and technical care, priced as an annual retainer approved with each year\'s budget.</p></div>', F)
# 15 Referencias y excepciones
h += page(kick("10 · 11", "References and exceptions") + '<h2>References and exceptions, <span class="mk">in plain words.</span></h2>' +
          G.minis([
            ("References","We do not list three client references from comparable engagements. As Q3 allows, the closest alternatives are on page 4, and we would welcome a finalist interview to show our method in depth.","Section 9, item 10"),
            ("Exceptions","None to the RFP terms in Section 12. We accept a fixed-price contract, Virginia governing law and IACET ownership of all work product.","Section 9, item 11"),
            ("Pre-existing tools and IP","Open-source WordPress and plugins under the GPL; fonts either IACET's or open-licensed; no stock assets without IACET approval. IACET can use, modify and move everything.","Q48"),
            ("Conflicts of interest","No personal, family or financial relationship with any IACET Board or staff member, and no current client that is an IACET accredited provider.","Q24")], 2), F)
# Cierre
rows = [("1 · Cover letter, both phases","Included"),("2 · Firm profile","Included"),("3 · Relevant experience","Alternatives, Q3"),("4 · Approach and methodology","Included"),
        ("5 · Project team","Included"),("6 · Schedule and staff time","Included"),("7 · Pricing by phase and area","Included"),("8 · Measurement","Included"),
        ("9 · Multi-year perspective","Included"),("10 · References","See page 17"),("11 · Exceptions","None")]
rr = "".join(f'<div class="cl"><span>{r}</span><b>{s}</b></div>' for r, s in rows)
h += page(ic("medal", "width:1.4in;right:0.8in;top:0.5in", "i3 r2") + sp("sh30", "#ffffff", "0.55in", "right:2.6in;top:0.7in;opacity:.8") +
          '<div class="kick">Section 9 checklist</div><h2 style="color:#fff">Ready for IACET\'s <span class="mk">next fifty years.</span></h2>'
          f'<div style="max-width:7.6in">{rr}</div>'
          '<p style="margin-top:14px;font-size:9.6pt;opacity:.92">Julio Briones · julio@twoandhuman.com · +54 381 509 8972 · twoandhuman.com</p>', F, "pg grad")
h += "<script>var p=document.querySelectorAll('.pg');p.forEach(function(e,i){var n=e.querySelector('.pgn');if(n)n.textContent=(i+1)+' / '+p.length;});</script></body></html>"
open(os.path.join(HERE, D["slug"] + ".html"), "w").write(G.clean(h).replace("../../assets/", "../assets/"))
print("ok", D["slug"])
