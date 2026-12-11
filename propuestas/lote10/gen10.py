# Lote 10 en estilo pop (US Letter): Utility Safety Partners (DPPC, reenvío por adenda, en CAD),
# Housing Assistance Council (ruralhome.org) y Central District CPDA (Seattle).
# Uso: python3 gen10.py  -> escribe <slug>.html en esta carpeta.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../lote5/v2"))
import gen_us as G

PUBLIC = [("traza","TRAZA","Urban accessories"),("ayven","AYVEN","Performance apparel"),("atelier-lorenzo","Atelier Lorenzo","Leather atelier"),
          ("paleta-loca","Paleta Loca","Ice cream"),("el-taco-club","El Taco Club","Restaurant"),("serena-ritual","Serena Ritual","Spa and wellness")]
QA_PAY = G.COMMON_QA_PAY

# ---------------- mockups ----------------
CARD = 'border:1px solid #e6e8ee;border-radius:9px;padding:8px;font-size:7pt'
USP_CONCEPT = f'''<div style="display:grid;grid-template-columns:1.35fr 1fr;gap:20px;align-items:start">
<div class="browser"><div class="bar"><i></i><i></i><i></i><span>DPPC · public website</span></div>
<div style="background:linear-gradient(120deg,#13233a,#1f3a5f);color:#fff;padding:16px 16px 26px;position:relative;overflow:hidden">
<div style="position:absolute;left:0;right:0;bottom:12px;border-top:2px dashed #f26b21;opacity:.85"></div>
<div style="font:700 7pt IT;letter-spacing:.16em;color:#ffb38a">DAMAGE PREVENTION PROFESSIONAL CERTIFICATION</div>
<div style="font:800 18pt/1.02 ID;margin-top:6px">Know the line.<br>Prove it.</div>
<p style="font-size:7.4pt;color:#d3dcea;margin:6px 0 0">The credential for the people who keep what is underground safe.</p></div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;padding:10px 12px 12px">
<div style="{CARD}"><b style="display:block;font:800 8.2pt ID;color:#1f3a5f">Why certify</b>For you and your employer<br><span style="color:#f26b21;font-weight:700">Learn more →</span></div>
<div style="{CARD}"><b style="display:block;font:800 8.2pt ID;color:#1f3a5f">Who it is for</b>Locators, excavators, utilities<br><span style="color:#f26b21;font-weight:700">See roles →</span></div>
<div style="{CARD}"><b style="display:block;font:800 8.2pt ID;color:#1f3a5f">CORE competencies</b>The standard, explained<br><span style="color:#f26b21;font-weight:700">Explore →</span></div></div></div>
<div style="display:grid;gap:12px">
<div class="card" style="display:flex;gap:12px;align-items:center;padding:12px">
<div style="flex:none;width:0.95in;height:0.95in;border-radius:50%;background:#1f3a5f;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;border:4px solid #f26b21;font:800 12pt ID">DPPC<span style="font:700 5.4pt IT;letter-spacing:.12em;color:#ffb38a;margin-top:2px">CERTIFIED · CORE</span></div>
<div style="font-size:7.4pt"><b style="font:800 9pt ID;display:block">Digital badge</b>For LinkedIn and email signatures, with a verification link.</div></div>
<div style="background:#1f3a5f;border-radius:12px;padding:12px 14px;color:#fff;position:relative;overflow:hidden">
<div style="position:absolute;right:14px;top:14px;width:30px;height:30px;border-radius:50%;border:3px solid #f26b21"></div>
<div style="font:700 6.6pt IT;letter-spacing:.14em;color:#ffc23d">DPPC · CORE</div>
<div style="font:800 12pt ID;margin-top:16px">Jordan Taylor</div><div style="font-size:6.8pt;color:#cfd9e2">Wallet card · certification no. and renewal date</div></div>
<div class="card" style="padding:10px 12px;font-size:7.2pt"><b>Hard hat decal</b> · a one-colour mark that reads at a glance on site</div></div></div>'''

HAC_CONCEPT = f'''<div style="display:grid;grid-template-columns:1.3fr 1fr;gap:20px;align-items:start">
<div class="browser"><div class="bar"><i></i><i></i><i></i><span>ruralhome.org</span></div>
<div class="nav"><b style="color:#123826">HOUSING ASSISTANCE COUNCIL</b><div><span>Lending</span><span>Research &amp; Data</span><span>Training</span><span>Policy</span><span class="pill" style="background:#e07a2f">Donate</span></div></div>
<div style="background:linear-gradient(120deg,#123826,#1d5c3f);color:#fff;padding:14px 16px 16px">
<div style="font:700 7pt IT;letter-spacing:.16em;color:#ffd9a8">BUILDING HOMES AND COMMUNITIES IN RURAL AMERICA</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px">
<div style="background:#fff;color:#14261c;border-radius:10px;padding:10px"><b style="font:800 10pt/1.1 ID;display:block">Find financing and training</b><span style="font-size:7pt">For local housing organizations</span></div>
<div style="background:#ffd9a8;color:#14261c;border-radius:10px;padding:10px"><b style="font:800 10pt/1.1 ID;display:block">Explore research and data</b><span style="font-size:7pt">For policymakers, researchers and press</span></div></div></div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;padding:10px 12px 12px">
<div style="{CARD}"><b style="display:block;font:800 8.2pt ID;color:#1d5c3f">Loans</b>Financing for local groups</div>
<div style="{CARD}"><b style="display:block;font:800 8.2pt ID;color:#1d5c3f">Training</b>Courses and webinars</div>
<div style="{CARD}"><b style="display:block;font:800 8.2pt ID;color:#1d5c3f">Technical assistance</b>Help for your project</div></div></div>
<div class="browser"><div class="bar"><i></i><i></i><i></i><span>ruralhome.org/research</span></div>
<div style="padding:12px 14px;font-size:7.2pt">
<div style="border:1px solid #dfe3ea;border-radius:8px;padding:6px 8px;color:#6b7480">Search inside reports and data…</div>
<div style="display:flex;gap:5px;flex-wrap:wrap;margin:8px 0"><span class="chip">Topic</span><span class="chip">State or region</span><span class="chip">2020–2026</span><span class="chip">Report · Brief · Data</span></div>
<div style="border-top:1px solid #eceef2;padding:7px 0"><b style="font:800 8pt ID;color:#14261c">Report on rural rental housing</b><br><span style="color:#1d5c3f;font-weight:700">Summary · PDF · Cite</span></div>
<div style="border-top:1px solid #eceef2;padding:7px 0"><b style="font:800 8pt ID;color:#14261c">Brief: housing conditions by state</b><br><span style="color:#1d5c3f;font-weight:700">Summary · PDF · Cite</span></div>
<div style="border-top:1px solid #eceef2;padding:7px 0"><b style="font:800 8pt ID;color:#14261c">County data table</b><br><span style="color:#1d5c3f;font-weight:700">View · CSV</span></div></div></div></div>'''

DEC = "".join(f'<div style="text-align:center;font:800 7pt ID;color:#4a1a10"><div style="width:11px;height:11px;border-radius:50%;background:{c};margin:0 auto 4px;border:2px solid #fff;box-shadow:0 0 0 1px #e0a526"></div>{d}</div>'
              for d, c in [("1940s","#8a2f1d"),("1960s","#8a2f1d"),("1980s","#e0a526"),("2000s","#2f6b4f"),("Today","#2f6b4f")])
CD_CONCEPT = f'''<div style="display:grid;grid-template-columns:1.35fr 1fr;gap:20px;align-items:start">
<div class="browser"><div class="bar"><i></i><i></i><i></i><span>centraldistrictcpda.org</span></div>
<div style="background:linear-gradient(120deg,#4a1a10,#8a2f1d 60%,#e0a526);color:#fff;padding:20px 16px 16px">
<div style="font:700 7pt IT;letter-spacing:.16em;color:#ffe1a8">CENTRAL DISTRICT · SEATTLE</div>
<div style="font:800 17pt/1.03 ID;margin-top:6px">Our history. Our people.<br>Our future.</div>
<p style="font-size:7pt;color:#f6dccb;margin:6px 0 0">A full-width community photograph, shared with permission.</p></div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;padding:10px 12px 6px">
<div style="{CARD}"><b style="display:block;font:800 8.2pt ID;color:#8a2f1d">Explore the timeline</b>Decade by decade</div>
<div style="{CARD}"><b style="display:block;font:800 8.2pt ID;color:#8a2f1d">Read and share stories</b>Residents and alumni</div>
<div style="{CARD}"><b style="display:block;font:800 8.2pt ID;color:#8a2f1d">Our work today</b>Projects and meetings</div></div>
<div style="position:relative;margin:6px 16px 12px;padding-top:2px"><div style="position:absolute;left:4%;right:4%;top:7px;border-top:2px solid #e0a526"></div>
<div style="display:grid;grid-template-columns:repeat(5,1fr);position:relative">{DEC}</div></div></div>
<div class="card" style="padding:12px 14px;font-size:7.2pt">
<div style="font:800 7.4pt IT;letter-spacing:.14em;color:#2f6b4f">STORY ARCHIVE</div>
<div style="font:800 12pt/1.1 ID;margin:6px 0 8px">Share your Central District story</div>
<div style="border:1px solid #e3d6cc;border-radius:7px;padding:5px 8px;color:#8b7b70;margin-bottom:5px">Your name</div>
<div style="border:1px solid #e3d6cc;border-radius:7px;padding:5px 8px;color:#8b7b70;height:34px;margin-bottom:5px">Your story…</div>
<div style="border:1px dashed #d4c3b6;border-radius:7px;padding:5px 8px;color:#8b7b70;margin-bottom:6px">+ Add a photo or audio</div>
<div style="color:#6b5a50;margin-bottom:8px">☐ I agree to the CDCPDA's story terms</div>
<div style="display:flex;justify-content:space-between;align-items:center"><span style="color:#6b5a50">Staff review before publishing</span><span style="background:#8a2f1d;color:#fff;border-radius:7px;padding:4px 10px;font-weight:700">Submit</span></div></div></div>'''

CLIENTS = [
# ---------------- Utility Safety Partners · DPPC ----------------
dict(slug="usp-dppc-brand-cad", out=HERE, htitle="Know the Line — TWO&HUMAN × DPPC", foot="Utility Safety Partners · DPPC Brand Development RFP",
 vars="--bg:#f5f7fa;--ink:#13233a;--mut:#56657a;--p1:#1f3a5f;--p2:#f26b21;--t1:#e4ebf4;--hl:#ffd2b8;--hl2:#ffc23d;--b1:#d4deea;--b2:#ffe0cc;--g1:#13233a;--g2:#1f3a5f;--g3:#f26b21;",
 icons={"heard":"chat-bubble","asks":"file-text","scope":"cube","time":"calender","inv":"money-bag","close":"medal"}, spark=("#f26b21","#2e8b57"), tex_light="concrete", tex_grad="halftone-orange", tapes=[2,4,6],
 kick="Revised proposal · DPPC Brand Development RFP · Addendum of November 25, 2026",
 cover_icons=[("medal","width:3in;right:0.6in;top:1.0in"),("sheild","width:1.5in;right:2.9in;top:5.0in"),("map-pin","width:1.4in;right:0.8in;top:5.2in")],
 title='Know the line. <span class="mk">Prove it.</span>',
 sub="A brand for the Damage Prevention Professional Certification that a field crew, an employer and a regulator trust on sight: five phases, a public website and a governance manual, priced in Canadian dollars.",
 **{"for": "Utility Safety Partners · DPPC<br>Attn. Michael Sullivan and Coral Lukaniuk"}, date="December 2026",
 heard_h='A new profession <span class="mk">needs a brand worth earning.</span>',
 stats=[("5","phases, as revised by the Addendum of November 25"),("CA · US","launch markets, with the UK, Australia and Mexico ahead"),("CORE","one certification across damage prevention roles"),("CEUs","continuing education keeps the credential current")],
 asked="Brand development for the DPPC in five phases: discovery, strategy, naming and identity, development, and brand governance and management, including a public website that builds awareness of the program.",
 success="Holding the DPPC means something to an employer or a regulator in Canada and the U.S., the brand reads on a hard hat and a phone, and USP governs it without depending on an agency.",
 sources="Sources: DPPC Brand Development RFP and Addendum (Nov 25, 2026); utilitysafety.ca: DPPC Learning Centre, Damage Prevention Professional Backgrounder (June 2026), Advisory Council page (July 2026).",
 asks_h='What the Addendum <span class="mk">makes clear.</span>',
 asks=[("Naming in Phase 3","DPPC is today's descriptor; naming and brand strategy are part of the work.","Name options, screened",False),
       ("A purpose-built website","Public awareness and information first; certification systems can plug in later.","WordPress, ready to grow",False),
       ("French and Spanish","English first, with translation priced in or a phased plan stated clearly.","Spanish in-house · French phased",False),
       ("Governance and trademarks","Phase 5 covers standards, mark usage and trademark considerations.","Governance manual",True)],
 confirm="stakeholders USP will introduce · certification framework details · timing of the first public announcement",
 sol_h='Five phases, <span class="mk">each closed by your approval.</span>',
 steps=[("zoom","Discover","Interviews across field, utility, municipal and regulatory roles."),("target","Position","Strategy, audiences and brand architecture with USP."),
        ("paint-kit","Name and design","Name options, then three identity routes in week 6."),("sheild","Govern","Standards, mark usage rules and trademark guidance.")],
 sol_chips=["Canada and U.S. first","Ready for three languages","WCAG 2.1 AA","USP owns everything"],
 concept_h='One line, <span class="mk">from the dig site to the badge.</span>', concept=USP_CONCEPT,
 concept_note="Preliminary route prepared for this proposal, not a final design. It echoes USP's own question, \"Where's the line?\". The name on the card is illustrative.",
 brands=PUBLIC, brand_h='A credential is a brand <span class="mk">people wear.</span>',
 brand_side="We design every touchpoint a brand needs. For the DPPC, that standard covers the certificate, the badge, the wallet card, the hard hat and the website.",
 scope_h='Five phases, <span class="mk">one launch-ready brand.</span>',
 scope=[("1 · Discovery","Kickoff workshop, 8–10 interviews across field, utility, municipal and regulatory roles, review of comparable certifications.","Discovery report"),
        ("2 · Strategy","Positioning, audiences, value proposition and brand architecture with USP, for Canada and the U.S.","Strategy approved"),
        ("3 · Naming and identity","Naming and brand strategy, name and descriptor options with screening, three identity routes, one refined over two rounds.","Identity approved"),
        ("4 · Launch kit","Certificate, digital badge, wallet card, email and social templates, launch messaging.","Launch kit"),
        ("4 · Website","Public WordPress site for awareness and information, accessible and ready for future integrations.","Website live"),
        ("5 · Governance","Brand standards, mark usage rules for holders and employers, trademark considerations, staff training.","Governance manual")],
 assume="trademark searches and filings handled by USP's counsel · stock photos, paid fonts and hosting paid by USP at cost · French translation in a later phase, see the investment page · two revision rounds per deliverable.",
 time_h='Sixteen weeks, <span class="mk">launch-ready.</span>',
 phases=[("Weeks 1–3","Discovery",["Kickoff workshop","Stakeholder interviews","Discovery report"]),
         ("Weeks 4–5","Strategy",["Positioning and audiences","Brand architecture","USP approval"]),
         ("Weeks 6–9","Naming and identity",["Name options","Three routes, week 6","Final identity"]),
         ("Weeks 10–16","Development and governance",["Launch kit and website","Governance manual","Training and handover"])],
 time_note="Sixteen weeks from kickoff. With no fixed launch date yet, the plan lets USP announce the brand as soon as the foundation is approved. Alberta is 4 hours behind us, so we meet in the Calgary morning.",
 kpis=["Stakeholders recognize and trust the mark","One name and identity approved","Launch kit ready before the announcement","Clear rules for using the Certified mark"],
 team_h='Founder-led, <span class="mk">and ready for hard questions.</span>',
 julio_role="Strategy, naming and identity lead", julio_bio="Single point of contact. Leads discovery, strategy, naming, the identity routes and the governance manual.",
 mariam_bio="Leads the website, the digital badge and certificate system, templates and accessibility checks.",
 qa=[("How will you learn damage prevention?","From the people who do it: interviews across field crews, locators, utilities, municipalities and regulators, plus USP's certification framework, before any design."),
     ("Who does the work? Any subcontractors?","The two founders do all the work. French translation, when USP is ready, would go to a professional translator that USP approves in advance."),
     ("How do we choose a name safely?","Name options are screened for meaning in English, French and Spanish and for obvious conflicts; final trademark searches go through USP's counsel."),
     ("Contracts and payments?","Prices in Canadian dollars, invoiced by approved phase, with insurance as USP requires.")],
 inv_h='Five phases, <span class="mk">priced in Canadian dollars.</span>',
 opts=[("Brand system","$19,900","CAD","Phases 1–5, website by others",["Discovery and strategy","Naming and identity","Launch kit","Governance manual"],False),
       ("Brand system + website","$26,100","CAD","Phases 1–5 · 16 weeks",["Everything in Brand system","Public WordPress website","Spanish versions of key assets","Staff training"],True),
       ("Brand stewardship","$850","CAD/month","optional, after launch",["Website care and updates","New templates as needed","Mark usage reviews"],False)],
 guarantee="<b>Route guarantee.</b> If none of the three identity routes works for USP after the agreed revisions, we develop a fourth at no extra cost.",
 inv_note="Brand system + website: discovery 3,300 · strategy 3,000 · naming and identity 6,300 · launch kit 4,500 · website 6,200 · governance and management 2,800. French translation, phased: quoted per word through a USP-approved translator before Phase 4 ends. Canadian dollars · guaranteed for 6 months · paid by approved phase · third-party costs at cost, no markup.",
 close_h='Ready to help the DPPC <span class="mk">earn its place on every job site.</span>',
 compliance=[("Five phases, as revised by the Addendum","Yes"),("Naming and brand strategy in Phase 3","Yes"),("Public website, WordPress","Yes"),("French and Spanish","Spanish included · French phased"),
             ("Governance and trademark considerations","Yes"),("Budget by phase, in CAD","Yes"),("Prices guaranteed 6 months","Yes"),("Subcontractors","None at award")],
 next=[("Submission","To both addresses in the Addendum, before December 11, 11:59 pm Alberta time."),("Interview","A walk-through of the routes and the plan."),("Kickoff","Discovery starts in week 1.")]),

# ---------------- Housing Assistance Council ----------------
dict(slug="hac-ruralhome-redesign", out=HERE, htitle="Rural Research, Easy to Find — TWO&HUMAN × HAC", foot="Housing Assistance Council · ruralhome.org Website Redesign RFP",
 vars="--bg:#f4f7f2;--ink:#14261c;--mut:#566458;--p1:#1d5c3f;--p2:#e07a2f;--t1:#e2efe4;--hl:#ffd9a8;--hl2:#ffc23d;--b1:#cfe3d4;--b2:#ffe2c9;--g1:#123826;--g2:#1d5c3f;--g3:#e07a2f;",
 icons={"heard":"chat-bubble","asks":"file-text","scope":"cube","time":"calender","inv":"money-bag","close":"flag"}, spark=("#ffc23d","#1d5c3f"), tex_light="paper", tex_grad="halftone-orange", tapes=[3,5,1],
 kick="Proposal · ruralhome.org Website Redesign RFP",
 cover_icons=[("map-pin","width:3in;right:0.6in;top:1.0in"),("notebook","width:1.5in;right:2.9in;top:5.0in"),("zoom","width:1.4in;right:0.8in;top:5.2in")],
 title='Rural research, <span class="mk">easy to find.</span>',
 sub="A ruralhome.org built around HAC's research, lending and training: a filterable publications library, a full content audit and migration, WCAG 2.1 AA and a CMS your staff can publish on without code.",
 **{"for": "Housing Assistance Council<br>ruralhome.org Website Redesign RFP"}, date="December 2026",
 heard_h='For many visitors, <span class="mk">ruralhome.org is HAC\'s library.</span>',
 stats=[("1971","HAC has supported affordable housing in rural America since then"),("4","audiences: local organizations, researchers, press and funders"),("$50–75k","budget range published in the RFP"),("Dec 15","proposals due, 11:59 pm Eastern")],
 asked="Redesign ruralhome.org: navigation that follows visitors' tasks, accessibility, mobile performance, research that is searchable beyond PDFs, and a CMS staff can publish on without a developer.",
 success="A local housing organization finds financing in two clicks, a researcher filters reports by topic, state and year, and HAC staff publish a new report without calling a developer.",
 sources="Sources: HAC ruralhome.org Website Redesign RFP (posted Nov 3, 2026); ruralhome.org news and publications, including HAC News of Nov 19, 2026.",
 asks_h='What the RFP <span class="mk">really asks.</span>',
 asks=[("Navigation by task","Today the menu mirrors HAC's internal structure, not what visitors come to do.","Tested with 5 users",False),
       ("Research out of the PDF drawer","Reports need records, filters, summaries and full-text search.","Publications library",False),
       ("Accessible and fast","WCAG 2.1 AA and pages that load well on rural connections.","Mobile-first",False),
       ("Staff publish alone","A CMS with locked patterns, so no developer is needed.","WordPress block editor",True)],
 confirm="platforms for newsletter, donations and training registration · number of pages and publications · analytics access",
 sol_h='One hub for <span class="mk">research, lending and training.</span>',
 steps=[("zoom","Audit","Every page and publication, with a recommended action."),("puzzle","Structure","Navigation by audience and task, tested with users."),
        ("computer","Build","WordPress, the publications library and integrations."),("chart","Improve","Analytics and accessibility reports after launch.")],
 sol_chips=["WCAG 2.1 AA","Full-text search","No page-builder lock-in","HAC owns everything"],
 concept_h='Two doors at the top, <span class="mk">the library one click away.</span>', concept=HAC_CONCEPT,
 concept_note="Preliminary concept prepared for this proposal, not an official HAC design. The final site uses HAC's logo, colors, photos and content; titles shown are illustrative.",
 brands=PUBLIC, brand_h='Mission-driven brands <span class="mk">deserve real craft.</span>',
 brand_side="We design every touchpoint a brand needs. For HAC, that standard shapes the design system, report summary pages, report covers and the newsletter.",
 scope_h='Everything in the RFP, <span class="mk">in 24 weeks.</span>',
 scope=[("Discovery and strategy","Workshop, staff interviews, analytics review and an audience map.","Weeks 1–3"),("Content audit","Every page and publication: keep, update, merge or archive.","Findings, week 3"),
        ("Architecture and UX","Navigation by task, wireframes and a clickable prototype.","Prototype, week 6"),("Design and development","Design system, WordPress build, publications library, integrations.","Weeks 7–18"),
        ("Migration","Approved content, publication metadata and a tested 301 redirect map.","Weeks 16–20"),("Quality, training, support","WCAG 2.1 AA testing, two trainings, editor's guide, 3 months of support.","Launch, week 23")],
 assume="hosting, domain and premium plugins paid by HAC at cost · integrations with the platforms HAC already uses, confirmed in discovery · two revision rounds per design deliverable · work outside scope quoted in writing first.",
 time_h='Twenty-four weeks, <span class="mk">with margin built in.</span>',
 phases=[("Weeks 1–6","Discover and structure",["Interviews and analytics","Audit findings, week 3","Prototype, week 6"]),
         ("Weeks 7–10","Design",["Design system","Page templates","Design approval"]),
         ("Weeks 11–20","Build and migrate",["WordPress and library","Integrations","Content and redirects"]),
         ("Weeks 21–24","Test and launch",["Accessibility and QA","Staff training","Launch and support"])],
 time_note="Twenty-four weeks from kickoff, with one week of margin before launch. Eastern Time is 2 hours behind us, so our working day covers HAC's.",
 kpis=["Top tasks in two clicks or fewer","Every publication findable by topic, state and year","Zero critical accessibility errors at launch","Staff publishing without a developer"],
 team_h='Founder-led, <span class="mk">and ready for hard questions.</span>',
 julio_role="Strategy, content and UX lead", julio_bio="Single point of contact. Leads discovery, the content audit, information architecture and project management.",
 mariam_bio="Leads WordPress development, the publications library, integrations, accessibility and post-launch support.",
 qa=[("Can a remote team run a six-month project?","Yes: a written update every Friday, a call at each milestone and a shared project board. Eastern Time is only 2 hours behind us."),
     ("What do we see before we commit?","Audit findings in week 3 and a clickable prototype in week 6, before the design is approved. Payments follow approved milestones."),
     ("Will we be locked in?","No. Standard WordPress, code and content in HAC's accounts, and documentation any developer can follow."), QA_PAY],
 inv_h='One fixed price, <span class="mk">inside the published range.</span>',
 opts=[("Care plan","$150","/month","after the support period",["Updates and backups","Security monitoring","Up to 1 hour of changes"],False),
       ("Website redesign","$58,000","fixed","24 weeks · 3 months of support",["Audit, strategy and UX","Design and WordPress build","Publications library","Migration, testing and training"],True),
       ("Extra work","$60","/hour","only on HAC's request",["Quoted in writing first","Same team and standards"],False)],
 guarantee="<b>Accessibility guarantee.</b> Zero critical errors in automated WCAG 2.1 AA scans at launch, and anything flagged during the support period is fixed at no cost.",
 inv_note="Discovery and strategy 6,500 · content audit and IA 6,000 · UX and visual design 11,000 · development and publications library 18,000 · integrations 3,500 · migration and redirects 6,000 · accessibility and QA 4,000 · training, launch and 3 months of support 3,000. Payments 25 / 25 / 30 / 20 at prototype, design approval, end of development and launch · valid 90 days · hosting and plugins at cost.",
 close_h='Ready to put HAC\'s research <span class="mk">in front of rural America.</span>',
 compliance=[("Company information","Yes"),("Approach and methodology","Yes"),("Timeline","Yes · 24 weeks"),("Detailed budget, $50–75k range","Yes · $58,000"),
             ("Alignment with HAC's mission","Yes"),("WCAG 2.1 AA","Yes"),("Offer valid 90 days","Yes"),("Insurance","As required")],
 next=[("Submission","By email to HAC before December 15, 11:59 pm Eastern."),("Interview","A walk-through of the concept and plan."),("Kickoff","Discovery starts in week 1.")]),

# ---------------- Central District CPDA ----------------
dict(slug="cdcpda-website", out=HERE, htitle="Told by Its People — TWO&HUMAN × CDCPDA", foot="Central District CPDA · Website Redesign RFP",
 vars="--bg:#faf5ef;--ink:#2a1712;--mut:#6b5a50;--p1:#8a2f1d;--p2:#2f6b4f;--t1:#f5e4d6;--hl:#ffd98a;--hl2:#ffc23d;--b1:#f0d6c4;--b2:#d6eadf;--g1:#4a1a10;--g2:#8a2f1d;--g3:#e0a526;",
 icons={"heard":"chat-bubble","asks":"file-text","scope":"cube","time":"calender","inv":"money-bag","close":"heart"}, spark=("#e0a526","#2f6b4f"), tex_light="paper", tex_grad="halftone-orange", tapes=[4,6,2],
 kick="Proposal · Website Redesign, Content Audit and Usability RFP",
 cover_icons=[("map-pin","width:3in;right:0.6in;top:1.0in"),("camera","width:1.5in;right:2.9in;top:5.0in"),("mic","width:1.3in;right:0.8in;top:5.2in")],
 title='The Central District, <span class="mk">told by its people.</span>',
 sub="A content audit, a lighter WordPress site and room for the community's history: an interactive timeline, a story archive with a submission form and alumni stories, accessible to WCAG 2.1 AA.",
 **{"for": "Central District Community Preservation<br>and Development Authority (CDCPDA)"}, date="December 2026",
 heard_h='Heritage and development, <span class="mk">in the community\'s own words.</span>',
 stats=[("2019","the CDCPDA was chartered by the Washington State Legislature"),("4","phases in the RFP, February to May 2027"),("2.1 AA","WCAG level the new site must meet"),("2","pricing options requested: redesign and full rebuild")],
 asked="Redesign the website with a content audit and usability update, an interactive historical timeline, a story archive, alumni stories and multimedia, in four phases from February to May 2027, priced as a redesign and as a full rebuild.",
 success="Residents and alumni find and add their stories, the CDCPDA's projects are clear in a few clicks, and staff update the site without breaking it.",
 sources="Sources: CDCPDA Website Redesign RFP (Nov 10, 2026); centraldistrictcpda.org, including its current WordPress build.",
 asks_h='What the RFP <span class="mk">really asks.</span>',
 asks=[("Audit first","Know what to keep, rewrite, merge or archive before building anything.","Audit report",False),
       ("History with dignity","An interactive timeline and multimedia that honor the Central District.","Decade by decade",False),
       ("Stories from the community","A story archive with a submission form and alumni stories, moderated by staff.","Consent built in",False),
       ("Lighter and accessible","Elementor and Slider Revolution make pages heavy and harder to keep accessible.","Redesign or rebuild",True)],
 confirm="photos and archives the CDCPDA can share · consent terms for submitted stories · who approves stories before publishing",
 sol_h='Audit, design, migrate, hand over: <span class="mk">the RFP\'s four phases.</span>',
 steps=[("zoom","Discover and audit","Interviews, content audit, usability, speed and accessibility check."),("paint-kit","Design and build","Structure, design system, timeline and story archive."),
        ("pencil","Migrate and rewrite","Approved content, plain-language rewrites and redirects."),("tick","Train and hand over","Recorded training, editor's guide and 30 days of support.")],
 sol_chips=["Plain language","WCAG 2.1 AA","Stories moderated by staff","CDCPDA owns everything"],
 concept_h='A timeline to walk through, <span class="mk">stories to add.</span>', concept=CD_CONCEPT,
 concept_note="Preliminary concept prepared for this proposal, not an official CDCPDA design. Photos come from the CDCPDA and the community, with permission; decades and texts shown are illustrative.",
 brands=PUBLIC, brand_h='Community brands <span class="mk">deserve real craft.</span>',
 brand_side="We design every touchpoint a brand needs. For the CDCPDA, that standard shapes the timeline, the story pages and the templates staff use every week.",
 scope_h='Four phases, <span class="mk">February to May 2027.</span>',
 scope=[("Discovery and audit","Stakeholder interviews, content audit, usability review, speed and accessibility check.","Audit report"),("Information architecture","New structure and navigation, tested with residents and staff.","Approved sitemap"),
        ("Design and development","Design system, interactive timeline, story archive with submission form, alumni stories, multimedia.","Staging site"),
        ("Migration and rewriting","Approved content moved, key pages rewritten in plain language, redirects.","Content complete"),
        ("Accessibility and quality","WCAG 2.1 AA testing with keyboard and screen readers, device testing.","Test report"),
        ("Training and handover","Recorded training, editor's guide, all accounts handed over, 30 days of support.","Live site")],
 assume="photos and archival material provided or approved by the CDCPDA · story consent terms set by the CDCPDA · hosting, domain and licences paid by the CDCPDA at cost · two revision rounds per design deliverable.",
 time_h='February to May, <span class="mk">one phase a month.</span>',
 phases=[("February","Discovery and audit",["Interviews","Content audit","Audit report, week 3"]),("March","Architecture and design",["Sitemap","Design system","Clickable prototype"]),
         ("April","Development and migration",["Timeline and story archive","Content migration","Plain-language rewrites"]),("May","Test, train, launch",["Accessibility testing","Staff training","Launch and 30 days of support"])],
 time_note="Kickoff in early February 2027 and launch in May 2027, as the RFP asks. Seattle is 5 hours behind us, so we meet in the Pacific morning.",
 kpis=["Every page audited with a decision","Stories submitted by the community","Zero critical accessibility errors at launch","Staff updating the site on their own"],
 team_h='Founder-led, <span class="mk">and ready for hard questions.</span>',
 julio_role="Content, storytelling and UX lead", julio_bio="Single point of contact. Leads the content audit, information architecture, storytelling and plain-language rewriting.",
 mariam_bio="Leads WordPress development, the timeline and story archive, accessibility, training and support.",
 qa=[("You are not from the Central District. How will you get it right?","By listening first: interviews with staff, residents and alumni in discovery, and a story archive that lets the community tell its own history."),
     ("Redesign or rebuild?","Option A improves the current WordPress setup. Option B rebuilds it without Elementor and Slider Revolution, so it is lighter, faster and easier to keep accessible. We recommend B."),
     ("Who owns the stories?","The CDCPDA owns the site and every account; submitted stories follow the consent terms the CDCPDA sets."), QA_PAY],
 inv_h='Two options, <span class="mk">as the RFP requests.</span>',
 opts=[("Option A · Redesign","$12,500","fixed","Current WordPress setup, improved",["Audit and usability review","New design and structure","Timeline and story archive","Migration, training, 30 days of support"],False),
       ("Option B · Full rebuild","$17,800","fixed","Native WordPress, no page builder",["Everything in Option A","No Elementor or Slider Revolution","Faster, easier to keep accessible","Fewer plugins to maintain"],True),
       ("Care after launch","$120","/month","optional",["Updates and backups","Security monitoring","Small changes"],False)],
 guarantee="<b>Accessibility guarantee.</b> Zero critical errors in automated WCAG 2.1 AA scans at launch, and anything flagged in the first 30 days is fixed at no cost.",
 inv_note="Option A / B: discovery and audit 2,200 / 2,200 · architecture and design 3,300 / 4,200 · development 4,300 / 7,400 · migration and rewriting 1,600 / 2,500 · accessibility, training and support 1,100 / 1,500. Payments on approved phases · valid 90 days · hosting and licences at cost.",
 close_h='Ready to give the Central District <span class="mk">the home online it deserves.</span>',
 compliance=[("Four phases, February to May 2027","Yes"),("Content audit and usability","Yes"),("Interactive historical timeline","Yes"),("Story archive and alumni stories","Yes"),
             ("Multimedia","Yes"),("Pricing: redesign and rebuild","Yes"),("CDCPDA owns everything","Yes"),("WCAG 2.1 AA","Yes")],
 next=[("Submission","By email to info@cdcpda.org before December 18."),("Interview","A walk-through of the concept and plan."),("Kickoff · February 2027","Audit report in week 3.")]),
]

if __name__ == "__main__":
    for c in CLIENTS:
        G.build(c)
        fp = os.path.join(HERE, c["slug"] + ".html")
        t = open(fp).read().replace("../../assets/", "../assets/")   # lote10 está un nivel más arriba que lote5/v2
        if c["slug"].startswith("usp"):
            t = t.replace("Investment (USD)", "Investment (CAD)")
        open(fp, "w").write(t)
        print("ok", c["slug"])
