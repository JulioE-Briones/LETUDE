# Lote 11 en estilo pop (US Letter): Brazosport College (propuesta técnica sin precios + propuesta de costos)
# y Pecos 4B EDC (Statement of Qualifications con carta de presentación).
# Uso: python3 gen11.py  -> escribe <slug>.html en esta carpeta.
import os, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../lote5/v2"))
sys.path.insert(0, os.path.join(HERE, "../lote6"))
import gen_us as G
import gen6

PUBLIC = [("traza","TRAZA","Urban accessories"),("ayven","AYVEN","Performance apparel"),("atelier-lorenzo","Atelier Lorenzo","Leather atelier"),
          ("paleta-loca","Paleta Loca","Ice cream"),("el-taco-club","El Taco Club","Restaurant"),("serena-ritual","Serena Ritual","Spa and wellness")]

# ---------------- Brazosport College ----------------
B = copy.deepcopy([c for c in G.CLIENTS if c["slug"] == "brazosport"][0])
B.update(slug="brazosport-technical", out=HERE, no_inv=True, foot="Brazosport College · RFP 2026.07",
 kick="Technical Proposal · RFP 2026.07 · Brand Identity Services")
B["asks"][0] = ("Institutional brand", "Modernize the College brand while keeping the Blue Gator and Brazosport light blue, PMS 550.", "Research, platform, system", False)
B["asks"][1] = ("Athletics identity", "Baseball and softball return for fall 2027: marks must be ready for uniforms and recruiting well before the first game.", "Ready before uniform orders", False)
B["stats"][2] = ("Fall 2027", "baseball and softball return; NJCAA Region 14 play expected from 2028–29")
B["scope"][0] = ("Research", "Audit, interviews, student sessions, survey and a Brand Intelligence Report.", "")
B["compliance"] = [("Institutional brand identity","Yes"),("Athletics identity","Yes"),("60th-anniversary identity and campaign","Yes"),("Guidelines, templates and brand library","Yes"),
                   ("Timeline and methodology","Yes"),("Cost Proposal","Separate file"),("Exhibit A and required forms","With submission"),("Insurance","As required")]
B["next"] = [("Submission","Through IonWave before December 9, 2:00 p.m. CT, with the Cost Proposal as a separate file."),("Presentation","A video presentation of the routes."),("Kickoff · mid-January","Research starts in week 1.")]

BC = dict(slug="brazosport-cost", htitle=B["htitle"], foot=B["foot"], vars=B.get("vars", ""), spark=B["spark"], **{"for": B["for"]}, date=B["date"],
 css=".pg:nth-of-type(2) .r2{display:none}",
 fin_kick="Cost Proposal · RFP 2026.07 · Brand Identity Services", fin_title='One brand family, <span class="mk">one fixed price.</span>',
 fin_sub="Fixed prices in U.S. dollars, itemized by deliverable. Printing, photography, video, paid media and event management are outside the base scope.",
 fin_h='One Brazosport, <span class="mk">itemized.</span>',
 fin_rows=[("Research","Audit, interviews, student sessions, survey, Brand Intelligence Report","2,400"),("Brand platform","Positioning, promise, pillars, voice and key messages","1,800"),
           ("Institutional identity","Symbol, wordmark, unit lockups, color, type and photo direction","3,600"),("Athletics identity","Primary and secondary marks, wordmarks, uniform and social uses","3,400"),
           ("60th anniversary","Signature, theme line, campaign guide, calendar and templates","2,400"),("Guidelines, templates and launch","Brand guidelines, source files, up to 25 editable templates, launch kit and training","3,200")],
 fin_tot=[("One Brazosport, fixed","16,800")],
 fin_opts=[("Foundation","$11,900","fixed","14 weeks",["Research and brand platform","Institutional identity","Athletics mark and 60th signature"],False),
           ("One Brazosport","$16,800","fixed","16 weeks",["Complete athletics identity","Full 60th campaign","25 templates and launch kit"],True),
           ("Rollout, optional","$1,000","/month","6 months · $6,000 total",["Up to 16 hours a month","New applications and merchandise art","Review before materials go out"],False)],
 terms_h='Clear terms, <span class="mk">no surprises.</span>',
 terms=[("Payments","30 / 40 / 30 on approved Milestones 1, 2 and 3.",""),("Rollout","Billed monthly, cancellable with 30 days' notice.",""),
        ("Third-party costs","Fonts, photos and printing, if any, at cost and with no markup.",""),("Validity","90 days from the response deadline.",""),
        ("Invoicing and tax forms","U.S. dollars; IRS Form W-8BEN-E as a foreign vendor.",""),("Insurance","Equivalent coverage from our insurer, subject to the College's approval.","")],
 guarantee=B["guarantee"])

# ---------------- Pecos 4B EDC ----------------
PECOS_CONCEPT = '''<div style="display:grid;grid-template-columns:1.75in 1fr 1.9in;gap:20px;align-items:start">
<div class="phone"><div class="scr" style="padding:10px">
<div style="font:800 7.6pt ID;margin-bottom:6px">@pecosedc</div>
<div style="height:1.6in;border-radius:10px;background:linear-gradient(160deg,#3b1d0e,#c2410c 55%,#f59e0b);position:relative">
<div style="position:absolute;left:10px;bottom:10px;color:#fff;font:800 13pt/1.05 ID">Built<br>in Pecos.</div>
<div style="position:absolute;right:10px;top:10px;background:#fff;color:#c2410c;border-radius:8px;font:800 6.6pt IT;padding:2px 6px">REEL</div></div>
<div style="font-size:7pt;color:#555;margin-top:8px">Meet the local business owners growing with Pecos. Episode 1.</div>
<div style="font-size:7pt;color:#555;margin-top:4px">Conoce a los emprendedores que crecen con Pecos.</div></div></div>
<div class="browser"><div class="bar"><i></i><i></i><i></i><span>Why Pecos · for site selectors</span></div>
<div style="background:linear-gradient(120deg,#1e4f7a,#3b1d0e);color:#fff;padding:14px 16px">
<div style="font:700 7pt IT;letter-spacing:.16em;color:#ffd27a">PECOS, TEXAS · PERMIAN BASIN</div>
<div style="font:800 16pt/1.04 ID;margin-top:6px">Be part of the movement.</div>
<p style="font-size:7.2pt;color:#e3ecf5;margin:6px 0 0">Sites, incentives and people, in one place.</p></div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;padding:10px 12px 12px">
<div style="border:1px solid #eee;border-radius:9px;padding:8px;font-size:7pt"><b style="display:block;font:800 8.2pt ID;color:#c2410c">Sites</b>Available land and buildings</div>
<div style="border:1px solid #eee;border-radius:9px;padding:8px;font-size:7pt"><b style="display:block;font:800 8.2pt ID;color:#c2410c">Incentives</b>Type 4B tools, case by case</div>
<div style="border:1px solid #eee;border-radius:9px;padding:8px;font-size:7pt"><b style="display:block;font:800 8.2pt ID;color:#c2410c">Workforce</b>Training and local talent</div></div></div>
<div class="card" style="padding:14px 14px"><div style="font:800 7.4pt IT;letter-spacing:.14em;color:var(--p1)">MONTHLY REPORT TO THE BOARD</div>
<div style="font:800 12pt/1.1 ID;margin-top:8px">November at a glance</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:10px;font-size:7pt">
<div style="background:#fde4cf;border-radius:8px;padding:6px"><b style="font:800 11pt ID;display:block">24</b>posts published</div>
<div style="background:#d4e3f1;border-radius:8px;padding:6px"><b style="font:800 11pt ID;display:block">3</b>business inquiries</div>
<div style="background:#d4e3f1;border-radius:8px;padding:6px"><b style="font:800 11pt ID;display:block">1</b>campaign live</div>
<div style="background:#fde4cf;border-radius:8px;padding:6px"><b style="font:800 11pt ID;display:block">Next</b>3 priorities</div></div>
<div style="font-size:6.6pt;color:#6d5a4c;margin-top:8px">Illustrative figures</div></div></div>'''

LETTER = '''<section class="pg">{tx}<div class="kick">Cover letter</div>
<h2>Dear Ms. Gonzalez and <span class="mk">the PEDC Board,</span></h2>
<div class="card" style="padding:20px 26px;font-size:9.8pt;line-height:1.55;max-width:8.6in">
<p style="margin:0 0 10px">Thank you for the opportunity to submit our qualifications for PEDC's Media-Marketing Specialist RFQ.</p>
<p style="margin:0 0 10px">TWO&amp;HUMAN is a marketing and software studio founded in 2026 by Julio Briones and Mariam Neme, working remotely in English and Spanish. Julio leads strategy, content and campaigns and has coordinated marketing deliverables, revisions and quality control for international B2B and B2C clients. Mariam is a software engineer who builds websites, analytics and reporting.</p>
<p style="margin:0 0 10px">For PEDC, we propose to plan, create and publish the content that keeps Pecos visible to businesses, site selectors and future residents, and to report the results to staff and the board every month. The concepts on the following pages were prepared for this submission, and we would welcome the chance to walk the board through them at an interview, in person or by video.</p>
<p style="margin:0 0 10px">As the RFQ asks, we are ready to discuss compensation for the agreed scope at that time.</p>
<p style="margin:0">Sincerely,<br><b>Julio Briones</b> · Co-founder, TWO&amp;HUMAN<br>julio@twoandhuman.com · +54 381 509 8972</p></div>
<div class="foot"><span><b>TWO&amp;HUMAN</b> · {foot}</span><span class="pgn"></span></div></section>
'''

P = dict(slug="pecos-edc-media-marketing", out=HERE, htitle="Pecos Is Moving — TWO&HUMAN × Pecos EDC", foot="Pecos 4B EDC · Media-Marketing Specialist RFQ",
 vars="--bg:#fbf6ef;--ink:#2a1a10;--mut:#6d5a4c;--p1:#c2410c;--p2:#1e4f7a;--t1:#fde4cf;--hl:#ffd27a;--hl2:#ffc23d;--b1:#f8d3b5;--b2:#d4e3f1;--g1:#3b1d0e;--g2:#c2410c;--g3:#f59e0b;",
 icons={"heard":"chat-bubble","asks":"file-text","scope":"cube","time":"calender","inv":"money-bag","close":"star"}, spark=("#f59e0b","#1e4f7a"), tex_light="paper", tex_grad="halftone-orange", tapes=[5,1,3],
 no_inv=True, kick="Statement of Qualifications · Media-Marketing Specialist RFQ",
 cover_icons=[("megaphone","width:3in;right:0.6in;top:1.0in"),("map-pin","width:1.5in;right:2.9in;top:5.0in"),("camera","width:1.4in;right:0.8in;top:5.2in")],
 title='Pecos is moving. <span class="mk">Let\'s show it.</span>',
 sub="A founder-led media-marketing team to tell Pecos's story to businesses, investors and future residents: content, social media, campaigns and the web, with results reported to the board every month.",
 **{"for": "Pecos 4B Economic Development Corporation<br>Attn. Lyla Gonzalez, Assistant and Office Manager"}, date="December 2026",
 heard_h='A West Texas town <span class="mk">with a story to sell.</span>',
 stats=[("11,956","residents in Reeves County, U.S. Census estimate for July 2024"),("Permian","Basin energy is the region's main economic driver"),("4B","EDC tools for jobs, projects and quality of life"),("Dec 4","qualifications due, 12:00 p.m. CST")],
 asked="A Media-Marketing Specialist with media-marketing experience who can oversee the development of PEDC's media and marketing projects, in line with PEDC's purpose.",
 success="Businesses, site selectors and future residents find a clear, current case for Pecos online, and the board sees every month what the marketing delivered.",
 sources="Sources: PEDC Media-Marketing Specialist RFQ (Nov 5, 2026); PEDC website: About PEDC, Why Pecos, Economic Drivers, Pecos365; U.S. Census Bureau QuickFacts, Reeves County (July 2024).",
 asks_h='What a media-marketing partner <span class="mk">must deliver.</span>',
 asks=[("Tell the Pecos story","Why Pecos, in a few seconds, for a business or a site selector.","Messages by audience",False),
       ("Show up every week","Social media and content that keep Pecos visible between big announcements.","Monthly content plan",False),
       ("Support every project","Campaigns for PEDC projects, incentives, events and recruitment.","Campaign kits",False),
       ("Prove the value","A simple monthly report the board can read in five minutes.","Board-ready reporting",True)],
 confirm="PEDC's priority projects for 2027 · current accounts and channels · approvals with staff and the board",
 sol_h='Plan, create, publish, <span class="mk">report to the board.</span>',
 steps=[("target","Plan","Audiences, messages and a 12-month calendar tied to PEDC projects."),("camera","Create","Posts, short videos, graphics and copy, in English and Spanish."),
        ("megaphone","Publish","Social media, newsletter and website updates, on schedule."),("chart","Report","Monthly results and next steps for staff and the board.")],
 sol_chips=["English and Spanish","Board-ready reports","One consistent brand","PEDC owns all content"],
 concept_h='Pecos, ready for <span class="mk">investors and new neighbors.</span>', concept=PECOS_CONCEPT,
 concept_note="Preliminary concepts prepared for this submission, not official PEDC material. Final content uses PEDC's brand, photos and approved data; report figures are illustrative.",
 brands=PUBLIC, brand_h='Every client gets <span class="mk">a brand world, not just posts.</span>',
 brand_side="We design every touchpoint a brand needs. For Pecos, that standard keeps social posts, ads, flyers and the website speaking with one voice.",
 scope_h='What the specialist <span class="mk">takes care of.</span>',
 scope=[("Strategy and calendar","Audiences, messages and a 12-month content calendar.","Month 1"),("Social media","Planning, design, copy, scheduling and community replies.","Weekly"),
        ("Content","Short videos from local footage, graphics, articles and business stories.","Monthly"),("Campaigns","Kits for projects, incentives, events and recruitment.","As needed"),
        ("Website and newsletter","Updates to PEDC pages and an email newsletter.","Monthly"),("Reporting","Monthly dashboard and a quarterly review with the board.","Monthly")],
 assume="photos and video recorded locally by PEDC or local providers; we edit and publish them · any paid advertising budget set by PEDC and billed at cost · scope and compensation agreed at the interview · two revision rounds per piece.",
 time_h='From kickoff to a steady rhythm <span class="mk">in 30 days.</span>',
 phases=[("Week 1","Kickoff",["Meet staff","Channel and content audit","Priorities for 2027"]),("Weeks 2–3","Plan",["Messages by audience","12-month calendar","Templates"]),
         ("Week 4","Launch",["First posts and campaign","Reporting setup","Board check-in"]),("Every month","Rhythm",["Weekly content","Monthly report","Quarterly board review"])],
 time_note="Pecos runs on Central Time, 3 hours behind us, so our day covers PEDC's full business day. Interviews and board presentations by video or in person.",
 kpis=["Reach and followers growing month over month","Inquiries from businesses and site selectors","Content published on schedule","A board-ready report every month"],
 team_h='Founder-led, <span class="mk">and ready for hard questions.</span>',
 julio_role="Strategy, content and campaigns lead", julio_bio="Single point of contact. Plans the calendar, writes and designs content and campaigns, and presents results to staff and the board.",
 mariam_bio="Leads the website, analytics and reporting, scheduling tools and accessibility.",
 qa=[("Can a team outside Texas tell the Pecos story?","By working from Pecos's own people, photos and data: we plan with staff, use local footage and publish in English and Spanish."),
     ("What will we see first?","A channel audit and a 12-month calendar in the first month, with the first campaign live by week 4."),
     ("How will compensation work?","As the RFQ asks, we will discuss it at the interview: a fixed monthly fee for the agreed scope, with no long-term lock-in."), G.COMMON_QA_PAY],
 inv_h="", opts=[], guarantee="", inv_note="",
 close_h='Ready to help Pecos <span class="mk">be part of the movement.</span>',
 compliance=[("Cover letter outlining experience","Included"),("Background and relevant experience","Included"),("Media-marketing approach","Included"),("Compensation","At the interview"),("Interview","In person or by video")],
 next=[("Submission","By email to lyla.g@pecosedctx.com before December 4, 12:00 p.m. CST."),("Interview","With staff and board members, in person or by video."),("Kickoff","Channel audit in week 1.")])

def fix(slug, extra=None):
    fp = os.path.join(HERE, slug + ".html")
    t = open(fp).read()
    if extra:
        t = extra(t)
    open(fp, "w").write(t.replace("../../assets/", "../assets/"))   # lote11 está un nivel más arriba que lote5/v2

def add_letter(t):
    tx = f'<img class="tx l" src="../../assets/tex/{P["tex_light"]}.jpg">'
    marker = '<div class="kick">01 · What we heard</div>'
    i = t.index(marker); j = t.rfind("<section", 0, i)
    return t[:j] + LETTER.format(tx=tx, foot=P["foot"]) + t[j:]

if __name__ == "__main__":
    gen6.HERE = HERE   # build_fin escribe en esta carpeta
    G.build(B); fix(B["slug"]); print("ok", B["slug"])
    gen6.build_fin(BC); fix(BC["slug"] + "-financial"); print("ok", BC["slug"])
    G.build(P); fix(P["slug"], add_letter); print("ok", P["slug"])
