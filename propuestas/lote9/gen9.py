# Lote 9 en estilo pop (US Letter): propuestas técnicas sin precios y archivo de costo aparte
# para City of Laguna Beach (CM-26-013) y RTD Denver (RFQ 026MB004).
# Uso: python3 gen9.py  -> escribe <slug>.html en esta carpeta.
import os, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../lote5/v2"))
sys.path.insert(0, os.path.join(HERE, "../lote6"))
sys.path.insert(0, os.path.join(HERE, "../lote7"))
import gen_us as G
import gen6, gen7

def base(mod, slug):
    return copy.deepcopy([c for c in mod.CLIENTS if c["slug"] == slug][0])

# ---------------- City of Laguna Beach ----------------
L = base(G, "laguna")
L.update(slug="laguna-beach-technical", out=HERE, no_inv=True, foot="City of Laguna Beach · CM-26-013",
 kick="Technical proposal · RFP CM-26-013 · Website Redesign and Replacement",
 confirm="current platform and hosting · number of pages and documents to migrate · how each integration connects: OneMeeting, Citibot, Comcate, Constant Contact")
L["scope"][3] = ("Build", "WordPress with roles, approvals, search, emergency alerts, Spanish translation and the accessibility checker; OneMeeting, Citibot, Comcate and Constant Contact connected.", "Milestone 2")
L["qa"][2] = ("What if the City prefers another CMS?", "We recommend open-source WordPress: no license fees and no lock-in. If the City prefers another platform, we build on it and agree any change in writing before work starts.")
L["compliance"] = [("Website redesign and replacement","Yes"),("Decentralized departmental editing","Yes"),("WCAG 2.1 AA","Yes"),("Integrations and Spanish translation","Yes"),
                   ("Launch before April 30, 2027","Yes · Apr 16"),("Training and documentation","Included"),("Cost File","Separate file"),("Insurance","As required")]
L["next"] = [("Submission","Through PlanetBids, with the Cost File as a separate file."),("Working session","A video walk-through of the concepts and plan."),("Kickoff · January 11","Prototype in week 4.")]

LC = dict(slug="laguna-beach-cost-file", htitle=L["htitle"], foot=L["foot"], vars=L.get("vars", ""), spark=L["spark"], **{"for": L["for"]}, date=L["date"],
 css=".pg:nth-of-type(2) .r2{display:none}", fin_kick="Cost File · RFP CM-26-013 · Website Redesign and Replacement", fin_title='One fixed build, <span class="mk">optional care.</span>',
 fin_sub="Fixed prices in U.S. dollars. Third-party costs, if the City chooses any, are paid at cost with no markup.",
 fin_h='The build, <span class="mk">itemized.</span>',
 fin_rows=[("Discovery","Kickoff, department interviews, analytics review and content inventory","2,200"),("Architecture","Task-first sitemap, navigation, content model and department roles","1,800"),
           ("Design","Clickable prototype in week 4, design system and page templates","4,200"),("Build","WordPress, roles and approvals, search, alerts, translation, integrations, accessibility checker","5,400"),
           ("Migration","Approved pages and documents, tested 301 redirect map","2,600"),("Quality, training and launch","WCAG 2.1 AA report, device testing, training by role, 60-day stabilization","2,300")],
 fin_tot=[("Fixed build price","18,500")],
 fin_opts=[("Launch","$18,500","one time","City-provided hosting",["Design, build and migration","WCAG 2.1 AA test report","60-day stabilization"],False),
           ("Launch + Care","$300","/month","+ $18,500 fixed build",["Managed U.S. hosting","Updates, backups, security","Monthly scan · 3 hours of changes"],True),
           ("Launch + Care + Evolve","$650","/month","+ $18,500 fixed build",["Everything in Care","Quarterly UX and content review","Up to 8 hours of changes"],False)],
 terms_h='Clear terms, <span class="mk">no surprises.</span>',
 terms=[("Payments","30 / 40 / 30 on approved Milestones 1, 2 and 3.",""),("Three-year cost","Launch: $18,500 plus City hosting · Care: $29,300 · Evolve: $41,900.",""),
        ("Care plans","Monthly, billed in arrears, cancellable with 60 days' notice.",""),("Third-party costs","Anything the City chooses to add, at cost and with no markup.",""),
        ("Validity and invoicing","Valid 90 days. Invoices in U.S. dollars; IRS Form W-8BEN-E as a foreign vendor.",""),("Changes","Anything outside scope is quoted in writing before work starts.","")],
 guarantee=L["guarantee"])

# ---------------- RTD Denver ----------------
R = base(gen7, "rtd-brand-reputation")
R.update(slug="rtd-026mb004-technical", out=HERE, no_inv=True,
 kick="Technical quotation · RFQ 026MB004 · Brand Reputation Campaign",
 asked="A brand marketing agency to research and develop a campaign concept: strategic assessment, a positioning and messaging framework and creative campaign development, presented to RTD leadership.",
 success="RTD knows exactly why perception lags performance, has one positioning the whole agency can use, and a campaign toolkit ready to produce.",
 kpis=["Clear drivers of trust and distrust","One approved positioning","Creative direction approved by leadership","Baseline metrics for the campaign"],
 sub="Research first, then positioning, then a campaign built to close the gap between how RTD performs and how the region feels about it.",
 asks_h='Five lines, 560 hours, <span class="mk">in the right order.</span>',
 asks=[("Research and strategic assessment","Data and stakeholder review, peer agencies, brand sentiment and personas.","150 hours",False),
       ("Positioning and messaging","The Big Idea, messages by segment and value propositions.","100 hours",False),
       ("Creative campaign development","Style guide and tone, radio scripts, OOH, print, direct mail and social templates, copy library, taglines.","225 hours",False),
       ("Presentation and management","Concept presentation to RTD leadership and agency coordination throughout.","85 hours",True)],
 scope_h='Everything in the RFQ, <span class="mk">inside 120 days.</span>',
 scope=[("Research and assessment","RTD data and surveys, stakeholder interviews, peer agencies, brand sentiment and personas.","150 h · Weeks 1–4"),
        ("Focus groups","Riders and non-riders across the district, in English and Spanish.","Within Phase I"),
        ("Positioning and messaging","Big Idea concept, messages by segment and value propositions.","100 h · Weeks 5–7"),
        ("Creative development","Style guide and tone, radio scripts, OOH, print, direct mail and social templates.","225 h · Weeks 8–13"),
        ("Copy library and taglines","Ready-to-use copy for RTD's channels and tested tagline options.","Within Phase III"),
        ("Presentation and management","Concept presentation to RTD leadership (10 h) and project management (75 h).","85 h · Throughout")],
 assume="focus groups run online with residents of the RTD district; recruitment is part of Phase I · two revision rounds per deliverable · media buying and final production are outside the RFQ scope.",
 time_h='Fourteen weeks, <span class="mk">inside the 120 days.</span>',
 phases=[("Weeks 1–4","Research and assessment",["Data and sentiment review","Focus groups and personas","Findings workshop"]),
         ("Weeks 5–7","Positioning and messaging",["Big Idea options","Messages by segment","RTD approval"]),
         ("Weeks 8–13","Creative development",["Style guide and tone","Templates and radio scripts","Copy library and taglines"]),
         ("Week 14","Concept presentation",["Presentation to RTD leadership","Final files","Handover"])],
 time_note="Fourteen weeks from kickoff, inside the 120-day period of performance, with room for RTD's reviews. Mountain Time is 4 hours behind us, so we cover RTD's full morning.",
 compliance=[("Research and strategic assessment · 150 h","Yes"),("Positioning and messaging · 100 h","Yes"),("Creative campaign development · 225 h","Yes"),("Concept presentation · 10 h","Yes"),
             ("Project management · 75 h","Yes"),("Period of performance, 120 days","Yes · 14 weeks"),("Price","In the cost form only"),("Insurance","As required")],
 next=[("Submission","Through RTD's OpenGov portal, with the cost form."),("Presentation","A walk-through of the research plan."),("Kickoff","Research starts in week 1.")])
R["qa"][1] = ("Can focus groups run remotely?", "Yes, online with district residents, which also reaches people who rarely attend in person. In-person sessions can be arranged if RTD prefers.")
R["qa"][2] = ("What do we get at the end?", "A findings report, an approved positioning and messaging framework, a style guide, templates, radio scripts and a copy library, presented to RTD leadership.")

RC = dict(slug="rtd-026mb004-cost", htitle=R["htitle"], foot=R["foot"], vars=R["vars"], spark=R["spark"], **{"for": R["for"]}, date=R["date"],
 fin_kick="Cost quotation · RFQ 026MB004 · Brand Reputation Campaign", fin_title='Five lines, 560 hours, <span class="mk">one fixed price.</span>',
 fin_sub="Fixed price in U.S. dollars, built on the RFQ's hours at $60 per hour. The same figures are entered in RTD's cost form.",
 fin_h='The RFQ\'s five lines, <span class="mk">priced.</span>',
 fin_rows=[("Phase I · Research and strategic assessment","150 hours","9,000"),("Phase II · Strategic positioning and messaging framework","100 hours","6,000"),
           ("Phase III · Creative campaign development","225 hours","13,500"),("Concept presentation to RTD leadership","10 hours","600"),
           ("Project management and agency coordination","75 hours","4,500")],
 fin_tot=[("Total fixed price · 560 hours","33,600")],
 terms_h='Clear terms, <span class="mk">no surprises.</span>',
 terms=[("Price basis","560 hours at $60 per hour, fixed for the RFQ scope.",""),("Invoicing","Against completed phases, per RTD's purchase order terms.",""),
        ("Validity","90 days from the submission deadline.",""),("Currency and tax forms","U.S. dollars; IRS Form W-8BEN-E as a foreign vendor.",""),
        ("Expenses","No travel or expenses billed: the work is remote.",""),("Extra work","Only on RTD's written request, at $60 per hour.","")],
 guarantee="<b>Concept guarantee.</b> If RTD does not approve the creative direction after the agreed revisions, we develop a new one at no extra cost.")

if __name__ == "__main__":
    gen6.HERE = HERE   # build_fin escribe en esta carpeta
    for d in (L, R):
        G.build(d); print("ok", d["slug"])
    fp = os.path.join(HERE, R["slug"] + ".html"); t = open(fp).read().replace("What the RFP really asks", "What the RFQ really asks"); open(fp, "w").write(t)
    for d in (LC, RC):
        gen6.build_fin(d); print("ok", d["slug"])
    for s in ("laguna-beach-technical", "rtd-026mb004-technical", "laguna-beach-cost-file-financial", "rtd-026mb004-cost-financial"):
        fp = os.path.join(HERE, s + ".html")
        t = open(fp).read().replace("../../assets/", "../assets/")   # lote9 está un nivel más arriba que lote5/v2
        open(fp, "w").write(t)
