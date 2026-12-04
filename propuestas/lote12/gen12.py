# Lote 12 en estilo pop (US Letter): Search for Common Ground · ConnexUs Relaunch & 2027 Marketing Strategy.
# Uso: python3 gen12.py  -> escribe <slug>.html en esta carpeta.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../lote5/v2"))
import gen_us as G

PUBLIC = [("traza","TRAZA","Urban accessories"),("ayven","AYVEN","Performance apparel"),("atelier-lorenzo","Atelier Lorenzo","Leather atelier"),
          ("paleta-loca","Paleta Loca","Ice cream"),("el-taco-club","El Taco Club","Restaurant"),("serena-ritual","Serena Ritual","Spa and wellness")]

CNX_CONCEPT = '''<div style="display:grid;grid-template-columns:1.2fr 1fr 1fr;gap:16px;align-items:start">
<div class="card" style="padding:0;overflow:hidden">
<div style="background:linear-gradient(120deg,#0f2f4a,#147a7a);color:#fff;padding:14px 16px">
<div style="font:700 7pt IT;letter-spacing:.16em;color:#9fe3d9">CONNEXUS · MEMBER PREVIEW</div>
<div style="font:800 15pt/1.05 ID;margin-top:6px">Your community,<br>rebuilt to act.</div></div>
<div style="padding:10px 14px 12px;font-size:7.2pt;color:#3b4652">
<p style="margin:0 0 6px">Before anyone else, see the new ConnexUs: three ways to drive change, one place to do it.</p>
<div style="display:grid;gap:4px">
<div><b style="color:#147a7a">Shape</b> global conversations</div>
<div><b style="color:#147a7a">Find</b> each other and solve problems</div>
<div><b style="color:#147a7a">Share</b> impact and insights</div></div>
<div style="margin-top:8px;display:inline-block;background:#ef6c4d;color:#fff;border-radius:7px;padding:4px 10px;font-weight:700">Take the preview tour</div></div></div>
<div class="card" style="padding:12px 14px;font-size:7.2pt">
<div style="font:800 7.4pt IT;letter-spacing:.14em;color:#147a7a">LINKEDIN · PRIVATE SECTOR</div>
<div style="height:1.05in;border-radius:10px;background:linear-gradient(150deg,#147a7a,#0f2f4a);margin:8px 0;position:relative">
<div style="position:absolute;left:10px;bottom:10px;color:#fff;font:800 11pt/1.05 ID">Peace is<br>good business.</div></div>
<div style="color:#3b4652">Companies working in fragile markets: meet the practitioners who know them best. Join the new ConnexUs.</div></div>
<div class="card" style="padding:12px 14px;font-size:7.2pt">
<div style="font:800 7.4pt IT;letter-spacing:.14em;color:#ef6c4d">THURSDAY TALKS · LAUNCH EDITION</div>
<div style="font:800 12pt/1.1 ID;margin:8px 0">What local leaders know that policy misses</div>
<div style="display:flex;gap:6px;flex-wrap:wrap"><span class="chip">Local practitioner leads</span><span class="chip">Policymaker responds</span></div>
<div style="margin-top:8px;color:#3b4652">After the Talk: join the action community and add a resource.</div></div></div>'''

C = dict(slug="sfcg-connexus-relaunch", out=HERE, htitle="Relaunch ConnexUs — TWO&HUMAN × Search for Common Ground", foot="Search for Common Ground · ConnexUs Relaunch & 2027 Marketing Strategy",
 vars="--bg:#f3f8f8;--ink:#10232f;--mut:#566673;--p1:#147a7a;--p2:#ef6c4d;--t1:#dff2ef;--hl:#ffd6c8;--hl2:#ffc23d;--b1:#cde9e4;--b2:#ffe0d6;--g1:#0f2f4a;--g2:#147a7a;--g3:#ef6c4d;",
 icons={"heard":"chat-bubble","asks":"file-text","scope":"cube","time":"calender","inv":"money-bag","close":"heart"}, spark=("#ef6c4d","#147a7a"), tex_light="paper", tex_grad="halftone-teal", tapes=[3,6,1],
 kick="Proposal · Relaunch & Marketing Strategy Consultant · ConnexUs",
 cover_icons=[("megaphone","width:3in;right:0.6in;top:1.0in"),("chat-bubble","width:1.5in;right:2.9in;top:5.0in"),("rocket","width:1.4in;right:0.8in;top:5.2in")],
 title='Welcome back. <span class="mk">Welcome in.</span>',
 sub="A relaunch that brings existing members back to the refreshed ConnexUs, opens it to the private sector, policymakers and donors, and leaves your team a 2027 plan and a kit it can keep using.",
 **{"for": "Search for Common Ground<br>Attn. Kaila Dorsey, Global Programs &amp; USA"}, date="December 2026",
 heard_h='A community that drives change, <span class="mk">ready for its next chapter.</span>',
 stats=[("40+","years of Search for Common Ground's peacebuilding work"),("29","countries where Search is active today"),("3","purposes: shape conversations, find each other, share impact"),("Dec 14","tentative start, for about three months")],
 asked="A consultant or agency to plan and support the relaunch of the refreshed ConnexUs website, develop its 2027 marketing strategy, and deliver ready-to-use materials Search staff can keep using.",
 success="Existing members come back and act, new members join from the private sector, policymakers and donors, local practitioners stay at the center, and the team runs 2027 from a clear plan.",
 sources="Sources: Search for Common Ground, Request for Proposals: Relaunch & Marketing Strategy Consultant, ConnexUs (posted Dec 2, 2026); Search for Common Ground organization profile.",
 asks_h='What the relaunch <span class="mk">has to get right.</span>',
 asks=[("Make the new purpose obvious","Visitors understand in seconds what they can do on ConnexUs, and why now.","Messaging by audience",False),
       ("Bring members back first","A preview for existing members before the public launch, so they arrive as hosts.","Member preview",False),
       ("Open new doors","Private sector, policymakers, donors and academics, with local practitioners as lead experts.","Sector outreach kits",False),
       ("A distinct brand","ConnexUs stands on its own, with clear connection points to Search.","Brand-true materials",True)],
 confirm="launch window and feature release order · membership and analytics data available · approval flow with the branding and web team",
 sol_h='Listen, frame, launch, <span class="mk">then keep them active.</span>',
 steps=[("zoom","Discover","Stakeholders, data, channels and who is missing."),("target","Frame","Audiences and messages tied to the three purposes."),
        ("rocket","Relaunch","Member preview, public launch and feature spotlights."),("chart","Sustain","2027 plan, member journey and KPIs.")],
 sol_chips=["Plain language, easy to translate","Accessible materials","US Eastern Time overlap","Search owns every file"],
 concept_h='One relaunch, <span class="mk">a message for each audience.</span>', concept=CNX_CONCEPT,
 concept_note="Preliminary concepts prepared for this proposal. Final materials follow the new ConnexUs brand guidelines and are approved by Search before publication.",
 brands=PUBLIC, brand_h='Every launch needs <span class="mk">a brand world behind it.</span>',
 brand_side="We design every touchpoint a brand needs. For ConnexUs, that standard keeps emails, social posts, the pitch deck and the Talks speaking with one voice.",
 scope_h='Everything in the Terms of Reference, <span class="mk">in about three months.</span>',
 scope=[("Discovery and alignment","Stakeholder sessions, review of site, analytics, members, channels and past campaigns.","Inception note"),
        ("Audience and messaging","Priority segments, messaging framework, feedback on mockups and brand materials.","Messaging framework"),
        ("Relaunch strategy and campaign","Member preview, public launch, feature spotlights, partners and launch support.","Relaunch plan"),
        ("Social media strategy","Channels by audience, content pillars, tone, community engagement, calendar to June 2027.","Strategy and calendar"),
        ("Thursday Talks and live formats","2027 marketing plan, line-up of themes and speakers, Labstorms and communities.","Talks plan"),
        ("2027 strategy and materials","Quarterly plan, member journey, onboarding emails, KPIs, launch kit and handover.","Strategy and kit")],
 assume="final list of materials agreed at inception · Search approves all materials before publication · translations by Search or a provider it chooses · paid media budget, if any, set and paid by Search · two revision rounds per deliverable.",
 time_h='Three months, <span class="mk">built around the launch.</span>',
 phases=[("Dec 14 – Jan 8","Discover and frame",["Stakeholder sessions","Data and channel review","Messaging framework"]),
         ("January","Prepare the relaunch",["Relaunch plan","Launch kit and emails","Member preview"]),
         ("February","Launch",["Public launch","Launch edition of Thursday Talks","Feature spotlights"]),
         ("March","Sustain and hand over",["Early results review","2027 strategy and KPIs","Training and handover"])],
 time_note="Start on December 14, with light activity over the holidays. Launch dates follow the website release. Washington is 2 hours behind us, so our day covers US Eastern Time business hours.",
 kpis=["New members by sector and region","Active users and returning members","Action communities and resources added","Thursday Talks attendance and follow-up"],
 team_h='Founder-led, <span class="mk">and ready for hard questions.</span>',
 julio_role="Strategy, messaging and campaign lead", julio_bio="Single point of contact. Leads discovery, messaging, the relaunch campaign, the Talks plan and the 2027 strategy; writes and edits all copy.",
 mariam_bio="Leads analytics and the KPI tracker, onboarding email sequences, social scheduling and the video walkthrough storyboards.",
 qa=[("Can you work our hours?","Yes. Washington is 2 hours behind us, so our working day covers the US Eastern Time business day, with live meetings at your convenience."),
     ("How will you work with the branding and web team?","As one team: we review their mockups and guidelines from a marketing view and build every material on their templates."),
     ("Will the materials work across languages?","Yes. We write in plain English and Spanish, avoid jargon and idioms, and build every template so it translates easily."), G.COMMON_QA_PAY],
 inv_h='A fixed budget, <span class="mk">by phase and deliverable.</span>',
 opts=[("Strategy","$12,600","fixed","Strategy and plans, no materials",["Discovery and messaging","Relaunch and social strategy","Talks plan and 2027 strategy"],False),
       ("Strategy + relaunch kit","$21,000","fixed","about 3 months · recommended",["Everything in Strategy","Launch, outreach and social kit","Onboarding emails and video scripts","Launch support and handover"],True),
       ("Extra work","$60","/hour","only on request",["Quoted in writing first","Same team and standards"],False)],
 guarantee="<b>Message guarantee.</b> If the messaging framework does not work for Search after the agreed revisions, we rework it at no extra cost before the launch materials are built.",
 inv_note="Strategy + relaunch kit: discovery and alignment 1,800 · audience and messaging 2,100 · relaunch strategy and launch support 3,600 · social strategy and calendar 2,700 · Thursday Talks plan 1,500 · 2027 strategy, member journey and KPIs 2,100 · materials suite 5,400 · project management 1,800. Payments by phase on approval · valid 90 days · no travel billed.",
 close_h='Ready to help ConnexUs <span class="mk">bring every voice to the table.</span>',
 compliance=[("Discovery and alignment","Yes"),("Audience and messaging","Yes"),("Relaunch strategy and campaign","Yes"),("Social media strategy and calendar","Yes"),
             ("Thursday Talks and live formats","Yes"),("2027 strategy, member journey and KPIs","Yes"),("Ready-to-use materials and handover","Yes"),("Budget by phase and deliverable","Yes")],
 next=[("Submission","By December 11, as the Terms of Reference ask."),("Inception call","Agree the final list of materials."),("Start · December 14","Discovery starts in week 1.")])

if __name__ == "__main__":
    G.build(C)
    fp = os.path.join(HERE, C["slug"] + ".html")
    t = open(fp).read().replace("../../assets/", "../assets/")   # lote12 está un nivel más arriba que lote5/v2
    open(fp, "w").write(t)
    print("ok", C["slug"])
