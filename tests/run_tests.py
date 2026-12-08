"""Self-contained test suite for the infosec-compliance plugin.

Run from anywhere:  python3 -I tests/run_tests.py  [--verbose]
Exit code 0 = all tests pass. No third-party packages needed.
"""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORE = os.path.join(ROOT, "skills", "infosec-compliance")
CAT = os.path.join(CORE, "catalogs")
VERBOSE = "--verbose" in sys.argv
results = []  # (group, name, ok, detail)

def check(group, name, ok, detail=""):
    results.append((group, name, bool(ok), detail))

def j(name):
    return json.load(open(os.path.join(CAT, name), encoding="utf-8"))

def read(rel):
    return open(os.path.join(ROOT, rel), encoding="utf-8").read()

SOC2 = j("soc2-criteria.json")["criteria"]
GDPR = j("gdpr-articles.json")["articles"]
LIB = j("control-library.json")["controls"]
DCF = j("drata-dcf-controls.json")["controls"]
TESTS = j("drata-tests.json")["tests"]
HIPAA = j("hipaa-requirements.json")["requirements"]
CCPA = j("ccpa-requirements.json")["requirements"]
ISO = j("iso27001-catalog.json")
AIA = j("eu-ai-act-catalog.json")["articles"]
POL = json.load(open(os.path.join(CORE, "policies", "index.json"), encoding="utf-8"))["policies"]
soc2_ids = [c["id"] for c in SOC2]
gdpr_by = {a["article"]: a for a in GDPR}
lib_by = {c["id"]: c for c in LIB}
dcf_codes = {c["code"] for c in DCF}

# ---------------------------------------------------------------- 1 catalog integrity
EXPECTED_SOC2 = (["CC1.%d" % i for i in range(1, 6)] + ["CC2.%d" % i for i in range(1, 4)] + ["CC3.%d" % i for i in range(1, 5)]
    + ["CC4.1", "CC4.2"] + ["CC5.%d" % i for i in range(1, 4)] + ["CC6.%d" % i for i in range(1, 9)] + ["CC7.%d" % i for i in range(1, 6)]
    + ["CC8.1", "CC9.1", "CC9.2", "A1.1", "A1.2", "A1.3", "C1.1", "C1.2"] + ["PI1.%d" % i for i in range(1, 6)]
    + ["P1.1", "P2.1", "P3.1", "P3.2", "P4.1", "P4.2", "P4.3", "P5.1", "P5.2"] + ["P6.%d" % i for i in range(1, 8)] + ["P7.1", "P8.1"])
check("catalog", "SOC 2 has exactly the 61 TSC criteria", sorted(soc2_ids) == sorted(EXPECTED_SOC2) and len(soc2_ids) == 61,
      f"missing={sorted(set(EXPECTED_SOC2)-set(soc2_ids))} extra={sorted(set(soc2_ids)-set(EXPECTED_SOC2))}")
for c in SOC2:
    check("catalog", f"SOC 2 {c['id']} complete", c["requirement"] and len(c["focus"]) >= 2 and len(c["evidence"]) >= 1 and c["title"])
check("catalog", "GDPR has articles 1-99 exactly", [a["article"] for a in GDPR] == [str(i) for i in range(1, 100)])
OBLIGATION = {str(i) for i in list(range(5, 23)) + list(range(24, 40)) + list(range(44, 50))}
check("catalog", "GDPR obligation typing matches Arts 5-22, 24-39, 44-49", {a["article"] for a in GDPR if a["type"] == "obligation"} == OBLIGATION,
      sorted({a["article"] for a in GDPR if a["type"] == "obligation"} ^ OBLIGATION, key=int))
for a in GDPR:
    check("catalog", f"GDPR Art. {a['article']} has type and summary", a["type"] in {"obligation", "scope", "optional", "member-state", "authority", "remedy", "penalty", "final"} and len(a["summary"]) > 20)
check("catalog", "HIPAA catalog 201 unique requirements", len(HIPAA) == 201 and len({r["id"] for r in HIPAA}) == 201)
check("catalog", "CCPA catalog 42 unique requirements", len(CCPA) == 42 and len({r["id"] for r in CCPA}) == 42)
check("catalog", "DCF catalog 298 unique controls", len(DCF) == 298 and len(dcf_codes) == 298)
check("catalog", "Drata test catalog 185 unique tests", len(TESTS) == 185 and len({t["test_id"] for t in TESTS}) == 185)
hip_ids = {r["id"] for r in HIPAA}
for spec in ["164.308(a)(1)(ii)(A)", "164.308(a)(1)(ii)(B)", "164.308(a)(6)(ii)", "164.308(a)(7)(ii)(A)", "164.312(a)(2)(iv)", "164.312(b)", "164.312(e)(1)", "164.316(b)(2)(i)", "164.404", "164.408", "164.410"]:
    check("catalog", f"HIPAA contains {spec}", any(i == spec or i.startswith(spec) for i in hip_ids))

ann = ISO["annex_a"]
check("catalog", "ISO 27001 Annex A has 93 controls", len(ann) == 93 and len({a["id"] for a in ann}) == 93)
from collections import Counter
check("catalog", "ISO Annex A themes 37/8/14/34", Counter(a["theme"] for a in ann) == Counter({"Organizational": 37, "People": 8, "Physical": 14, "Technological": 34}))
check("catalog", "ISO Annex A marks the 11 controls new in 2022", sum(a["new_in_2022"] for a in ann) == 11)
check("catalog", "ISO clauses 4-10 complete", {c["id"] for c in ISO["clauses"]} >= {"4.1","4.2","4.3","4.4","5.1","5.2","5.3","6.1.2","6.1.3","6.2","6.3","7.2","7.3","7.5","8.1","8.2","8.3","9.1","9.2","9.3","10.1","10.2"})
AI_OBL = {"4","5","6","9","10","11","12","13","14","15","16","17","18","19","20","21","22","23","24","25","26","27","43","47","48","49","50","51","53","54","55","72","73","86"}
check("catalog", "EU AI Act catalog contains every organisational obligation article", {a["article"] for a in AIA if a["type"] == "obligation"} == AI_OBL,
      sorted({a["article"] for a in AIA if a["type"] == "obligation"} ^ AI_OBL, key=int))
aid = {a["article"]: a for a in AIA}
check("catalog", "AI Act dates: Annex III high-risk 2027-12-02, Art. 50 2026-08-02, prohibitions 2025-02-02, GPAI 2025-08-02",
      aid["26"]["applies_from"] == "2027-12-02" and aid["50"]["applies_from"] == "2026-08-02" and aid["5"]["applies_from"] == "2025-02-02" and aid["53"]["applies_from"] == "2025-08-02")

# ---------------------------------------------------------------- 2 control library integrity
check("library", "Library control IDs unique", len(lib_by) == len(LIB))
for c in LIB:
    bad_s = [s for s in c["soc2"] if s not in soc2_ids]
    bad_g = [g for g in c["gdpr"] if g not in gdpr_by]
    bad_d = [d for d in c["dcf"] if d not in dcf_codes]
    check("library", f"{c['id']} fields complete", all(c[f] for f in ("title", "statement", "frequency", "owner", "type", "evidence")) and c["type"] in {"Preventive", "Detective", "Corrective"})
    check("library", f"{c['id']} maps to a framework", c["soc2"] or c["gdpr"] or c["iso27001"] or c["ai_act"])
    check("library", f"{c['id']} mappings valid", not (bad_s or bad_g or bad_d), f"soc2={bad_s} gdpr={bad_g} dcf={bad_d}")
    nonobl = [g for g in c["gdpr"] if g in gdpr_by and gdpr_by[g]["type"] not in ("obligation", "remedy")]
    check("library", f"{c['id']} GDPR links only to obligation/remedy articles", not nonobl, nonobl)

# ---------------------------------------------------------------- 3 coverage
for cid in soc2_ids:
    n = sum(1 for c in LIB if cid in c["soc2"])
    need = 2 if cid.startswith("CC") else 1
    check("coverage", f"SOC 2 {cid} covered by >= {need} controls", n >= need, f"{n} controls")
for art in sorted(OBLIGATION, key=int):
    n = sum(1 for c in LIB if art in c["gdpr"])
    check("coverage", f"GDPR Art. {art} covered by >= 1 control", n >= 1, f"{n} controls")
DANGLING = set(j("drata-tests.json").get("dcf_not_in_catalog", []))
for a in ann:
    check("coverage", f"ISO {a['id']} covered by >= 1 control", a["library_controls"])
for c in ISO["clauses"]:
    check("coverage", f"ISO clause {c['id']} covered by >= 1 control", c["library_controls"])
for a in AIA:
    if a["type"] == "obligation":
        check("coverage", f"EU AI Act Art. {a['article']} covered by >= 1 control", a["library_controls"])
for name, reqs, floor in (("HIPAA", HIPAA, 1.0), ("CCPA", CCPA, 1.0)):
    linked = sum(1 for r in reqs if r["library_controls"]) / len(reqs)
    check("coverage", f"{name} requirements reachable from library via Drata DCF >= {int(floor*100)}%", linked >= floor, f"{linked:.1%}")
for t in TESTS:
    dang = [x for x in t["controls"] if x not in dcf_codes and x not in DANGLING]
    check("coverage", f"Drata test {t['test_id']} references known or declared-missing DCF controls", not dang, dang)
check("coverage", "declared-missing DCF list is documented in drata-tests.md", all(d in open(os.path.join(CAT, "drata-tests.md")).read() for d in DANGLING))
for r in HIPAA + CCPA:
    dang = [x for x in r["drata_dcf"] if x not in dcf_codes]
    check("coverage", f"{r['id']} references known DCF controls", not dang, dang)

# ---------------------------------------------------------------- 4 typical controls checklist
# (keywords that must all match the control title+statement, expected SOC 2 criteria, expected GDPR articles)
TYPICAL = [
 (["polic", "annual"], ["CC5.3"], ["24"]), (["code of conduct"], ["CC1.1"], []), (["board|governing body"], ["CC1.2"], []),
 (["org chart|reporting lines"], ["CC1.3"], []), (["background"], ["CC1.4"], []), (["security awareness"], ["CC1.4", "CC2.2"], ["32"]),
 (["data protection training"], [], ["39"]), (["performance"], ["CC1.5"], []), (["disciplinary"], ["CC1.5"], []),
 (["risk assessment"], ["CC3.2"], ["32"]), (["fraud"], ["CC3.3"], []), (["significant change"], ["CC3.4"], []),
 (["internal audit|self-assessment"], ["CC4.1"], []), (["deficienc"], ["CC4.2"], []), (["insurance"], ["CC9.1"], []),
 (["asset"], ["CC6.1"], []), (["classif"], ["C1.1"], []), (["mfa|multi-factor"], ["CC6.6"], ["32"]),
 (["unique"], ["CC6.1"], []), (["access", "approv"], ["CC6.2"], []), (["access review|review user"], ["CC6.3"], []),
 (["terminat|offboard"], ["CC6.2"], []), (["privileged|administrative access"], ["CC6.1"], []), (["segregation"], ["CC6.3"], []),
 (["encrypt", "rest"], ["CC6.1"], ["32"]), (["tls|in transit"], ["CC6.7"], ["32"]), (["key"], ["CC6.1"], []),
 (["firewall|default-deny"], ["CC6.6"], []), (["dispos|sanitis"], ["CC6.5"], []), (["badge|office access"], ["CC6.4"], []),
 (["malware|edr"], ["CC6.8"], []), (["vulnerabilit", "scan"], ["CC7.1"], ["32"]), (["penetration"], ["CC4.1"], ["32"]),
 (["logg|log"], ["CC7.2"], []), (["alert"], ["CC7.2"], []), (["incident response plan"], ["CC7.4"], []),
 (["tabletop|tested at least annually"], ["CC7.4"], []), (["root cause|lessons learned"], ["CC7.5"], []),
 (["review and approval|peer review"], ["CC8.1"], []), (["emergency"], ["CC8.1"], []), (["version control"], ["CC8.1"], []),
 (["backup"], ["A1.2"], ["32"]), (["restore"], ["A1.3"], []), (["capacity"], ["A1.1"], []), (["bc/dr|disaster recovery"], ["A1.3"], []),
 (["vendor", "due diligence"], ["CC9.2"], ["28"]), (["vendors' soc 2|soc 2/iso reports|soc report"], ["CC9.2"], []),
 (["retention"], ["C1.2"], ["5"]), (["deleted or returned|deletion on termination|deleted or returned within"], ["C1.2"], ["17"]),
 (["ropa|records of processing"], [], ["30"]), (["lawful basis"], [], ["6"]), (["legitimate-interest|legitimate interest"], [], ["6"]),
 (["notices?"], ["P1.1"], ["13", "14"]), (["consent"], ["P2.1"], ["7"]), (["child"], [], ["8"]), (["cookie"], [], ["7"]),
 (["rights requests|subject request"], ["P5.1"], ["12", "15"]), (["one month"], [], ["12"]), (["portab|machine-readable"], [], ["20"]),
 (["erasure"], ["P4.3"], ["17"]), (["restriction"], [], ["18"]), (["recipients"], [], ["19"]), (["objection"], [], ["21"]),
 (["automated decision"], [], ["22"]), (["dpia"], [], ["35"]), (["prior consultation"], [], ["36"]), (["by design|privacy review"], [], ["25"]),
 (["minimis"], [], ["5", "25"]), (["dpo"], [], ["37", "38", "39"]), (["representative"], [], ["27"]), (["dpa"], ["P6.4"], ["28"]),
 (["sub-processor"], [], ["28"]), (["joint controller"], [], ["26"]), (["documented instructions"], [], ["28", "29"]),
 (["transfer"], [], ["44", "46"]), (["law-enforcement|government"], [], ["48"]), (["72 hours"], [], ["33"]),
 (["high risk", "individuals|informed"], ["P6.6"], ["34"]), (["breach register|all personal data breaches"], ["P6.3"], ["33"]),
 (["supervisory author"], [], ["31"]), (["accurate"], ["P7.1"], ["5", "16"]), (["complaint"], ["P8.1"], ["77"]),
 (["special-category|art. 9"], [], ["9"]), (["criminal"], [], ["10"]), (["pseudonymis"], [], ["32"]),
 (["input"], ["PI1.2"], []), (["output"], ["PI1.4"], []), (["tenant|segregated"], ["C1.1"], []), (["nda|confidentiality agreement|confidentiality clauses"], ["C1.1"], []),
]
TYPICAL_ISO_AI = [(["statement of applicability"], "iso27001", "6.1.3"), (["management review|top management reviews"], "iso27001", "9.3"), (["internal audit programme"], "iso27001", "9.2"),
 (["scope"], "iso27001", "4.3"), (["climate"], "iso27001", "4.1"), (["documents and records|documented information"], "iso27001", "7.5"), (["clock"], "iso27001", "A.8.17"),
 (["web"], "iso27001", "A.8.23"), (["source code"], "iso27001", "A.8.4"), (["remote working"], "iso27001", "A.6.7"), (["clear desk"], "iso27001", "A.7.7"),
 (["threat"], "iso27001", "A.5.7"), (["cloud"], "iso27001", "A.5.23"), (["masking|pseudonymis"], "iso27001", "A.8.11"), (["leak|exfiltration"], "iso27001", "A.8.12"),
 (["ai systems", "inventor"], "ai_act", "25"), (["prohibited"], "ai_act", "5"), (["ai literacy"], "ai_act", "4"), (["synthetic content|interact with ai"], "ai_act", "50"),
 (["human oversight"], "ai_act", "14"), (["annex iv|technical documentation"], "ai_act", "11"), (["15 days"], "ai_act", "73"), (["fria"], "ai_act", "27"),
 (["gpai"], "ai_act", "53"), (["explanation"], "ai_act", "86"), (["logs at least 6 months|logged automatically"], "ai_act", "12")]
for kws, field, ref in TYPICAL_ISO_AI:
    hits = [c for c in LIB if all(re.search(k, (c["title"] + " " + c["statement"]).lower()) for k in kws)]
    check("typical", f"typical control [{' + '.join(kws)}] -> {field} {ref}", any(ref in c[field] for c in hits), f"matches={[c['id'] for c in hits]}")
for kws, s_exp, g_exp in TYPICAL:
    hits = [c for c in LIB if all(re.search(k, (c["title"] + " " + c["statement"]).lower()) for k in kws)]
    ok = any(all(s in c["soc2"] for s in s_exp) and all(g in c["gdpr"] for g in g_exp) for c in hits)
    check("typical", f"typical control [{' + '.join(kws)}] -> SOC2 {s_exp} GDPR {g_exp}", ok,
          f"matches={[c['id'] for c in hits]}")

# ---------------------------------------------------------------- 4b alignment with Drata framework mappings (oracle)
AL = j("drata-alignment.json")["rejected"]
rej = {(r["framework"], r["requirement"], r["dcf"]): r for r in AL}
eqv = {}
for c in LIB:
    for d in c["dcf"]:
        eqv.setdefault(d, []).append(c)
pairs = [("SOC2", r["id"], d) for r in SOC2 for d in r["drata_dcf"]] + [("GDPR", a["article"], d) for a in GDPR for d in a["drata_dcf"]]
check("drata-alignment", "Drata SOC 2 + GDPR mapping pairs loaded", len(pairs) > 200, len(pairs))
for fw, req, d in pairs:
    cs = eqv.get(d, [])
    check("drata-alignment", f"{d} has a library equivalent", cs)
    covered = any(req in (c["soc2"] if fw == "SOC2" else c["gdpr"]) for c in cs)
    r = rej.get((fw, req, d))
    check("drata-alignment", f"{fw} {req} <- {d}: covered or deliberately rejected with rationale", covered or (r and len(r["rationale"]) > 40),
          f"library={[c['id'] for c in cs]}")
    check("drata-alignment", f"{fw} {req} <- {d}: no stale rejection", not (covered and r))
for key in rej:
    check("drata-alignment", f"rejection {key} refers to a real Drata pair", key in set(pairs))

# ---------------------------------------------------------------- 5 policies and de-branding
check("policies", "36 policy templates present", len(POL) == 36 and all(os.path.exists(os.path.join(CORE, p["file"])) for p in POL))
for p in POL:
    bad = [c for c in p["library_controls"] if c not in lib_by]
    check("policies", f"policy {p['slug']} mappings valid", not bad, bad)
covered_domains = {lib_by[c]["domain"] for p in POL for c in p["library_controls"] if c in lib_by}
check("policies", "every security/privacy control domain has a policy template",
      {"Governance", "Access control", "Network & cryptography", "Operations & monitoring", "Incident response", "Change & SDLC", "Continuity & availability", "Vendors", "Physical", "Privacy"} <= covered_domains,
      sorted({c["domain"] for c in LIB} - covered_domains))
FORBIDDEN = [r"C\s?TWO", r"\bCTWO", r"ctwo\.", r"RPA ?Supervisor", r"Cadogan", r"Paasche", r"Gundhus", r"\bTobias\b", r"\bVictoria\b",
             r"bamboo ?hr", r"getoutline", r"ctw ?o\.com", r"\b921 ?883 ?463\b", r"0047 ?\d{8}", r"rpasupervisor", r"Plugin_6d5e"]
for f in glob.glob(os.path.join(ROOT, "**", "*"), recursive=True):
    if os.path.isdir(f) or f.endswith(("run_tests.py", ".plugin", "plugin.json")):  # manifests carry the plugin author, which is intended
        continue
    t = open(f, encoding="utf-8", errors="ignore").read()
    hits = sorted({m.group(0) for p in FORBIDDEN for m in re.finditer(p, t, re.I)})
    check("debrand", f"no company identifiers in {os.path.relpath(f, ROOT)}", not hits, hits)

# ---------------------------------------------------------------- 6 consistency: markdown vs json, links, frontmatter, facts
def md(name): return open(os.path.join(CAT, name), encoding="utf-8").read()
m = md("soc2-criteria.md"); check("consistency", "soc2-criteria.md lists every criterion", all(f"### {i} " in m for i in soc2_ids))
m = md("gdpr-articles.md"); check("consistency", "gdpr-articles.md lists every article", all(f"Art. {i} " in m for i in range(1, 100)))
m = md("control-library.md"); check("consistency", "control-library.md lists every control", all(f"### {c['id']} " in m for c in LIB))
m = md("drata-dcf-controls.md"); check("consistency", "drata-dcf-controls.md lists every DCF", all(f"| {c['code']} |" in m for c in DCF))
for f in glob.glob(os.path.join(ROOT, "skills", "**", "*.md"), recursive=True):
    t = open(f, encoding="utf-8").read()
    for link in re.findall(r"\]\(([^)#\s]+)\)", t):
        if link.startswith("http"):
            continue
        check("links", f"{os.path.relpath(f, ROOT)} -> {link}", os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f), link))))
    for ref in re.findall(r"`(\.\./infosec-compliance/[^`*]+?)`", t):
        if ref.endswith("/") or "..." in ref:
            continue
        check("links", f"{os.path.relpath(f, ROOT)} -> {ref}", os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f), ref))))
SKILLS = {}
for f in glob.glob(os.path.join(ROOT, "skills", "*", "SKILL.md")):
    t = open(f, encoding="utf-8").read(); d = os.path.basename(os.path.dirname(f))
    mm = re.match(r"^---\nname: (\S+)\ndescription: (.+?)\n---\n", t, re.S)
    check("skills", f"{d} frontmatter valid and name matches folder", mm and mm.group(1) == d and len(mm.group(2)) <= 1024)
    SKILLS[d] = (mm.group(2) if mm else "", t)
    check("skills", f"{d} body under 3000 words", len(t.split()) < 3000)
for f in ["plugin.json", ".claude-plugin/plugin.json"]:
    try:
        json.load(open(os.path.join(ROOT, f))); ok = True
    except Exception:
        ok = False
    check("skills", f"{f} is valid JSON", ok)
FACTS = [  # (file, regex) facts that must stay consistent across references
 ("skills/infosec-compliance/references/frameworks/gdpr.md", r"72 hours"), ("skills/infosec-compliance/catalogs/gdpr-articles.md", r"72 hours"),
 ("skills/infosec-compliance/references/frameworks/gdpr.md", r"one month"), ("skills/infosec-compliance/catalogs/gdpr-articles.md", r"one month"),
 ("skills/infosec-compliance/references/frameworks/soc2.md", r"2017 Trust Services Criteria"), ("skills/infosec-compliance/catalogs/soc2-criteria.md", r"61 criteria"),
 ("skills/infosec-compliance/references/frameworks/hipaa.md", r"60 calendar days"), ("skills/infosec-compliance/references/frameworks/ccpa.md", r"30 calendar days"),
 ("skills/infosec-compliance/references/frameworks/eu-ai-act.md", r"2 Dec 2027"), ("skills/infosec-compliance/references/frameworks/iso27001.md", r"93 controls"),
]
for f, rx in FACTS:
    check("consistency", f"{f} states '{rx}'", re.search(rx, read(f)))

# ---------------------------------------------------------------- 7 scenario traces
# Each scenario: prompt, expected skill, trigger word in that skill's description, files the skill path loads, facts that must be findable there.
R = "skills/infosec-compliance/"
SCEN = [
 ("What evidence do we need for quarterly user access reviews in SOC 2?", "infosec-compliance", "evidence", [R+"catalogs/soc2-criteria.md", R+"catalogs/control-library.md"], [r"CC6\.2", r"ACC-07", r"Quarterly", r"reviewer"]),
 ("Is this Okta MFA screenshot enough for CC6.1?", "compliance-evaluate-evidence", "screenshots", [R+"references/evaluation-rules.md", R+"references/evidence-intake.md", R+"catalogs/control-library.md"], [r"point-in-time", r"ACC-03", r"Screenshot|screenshot"]),
 ("Turn this photo of our quarterly review meeting into an activity review", "compliance-draft-evidence", "photos", [R+"references/evidence-intake.md", R+"assets/activity-review-template.md"], [r"No issues reported — draft assumption", r"neutral caption"]),
 ("Run a SOC 2 Type II gap analysis from our Drata export", "compliance-readiness-gaps", "gap analysis", [R+"references/grc-sources.md", R+"assets/gap-register-template.md", R+"catalogs/soc2-criteria.md"], [r"(?i)metadata, not evidence|readiness flags", r"Evidence gap", r"CC9\.2"]),
 ("Here is our updated encryption policy, add it", "compliance-maintain-sources", "policies", [R+"references/grc-sources.md"], [r"Version numbers in filenames", r"approved"]),
 ("Do we need a DPIA for monitoring employee laptops?", "compliance-risk-assessment", "DPIA", [R+"catalogs/gdpr-articles.md", R+"references/frameworks/gdpr.md"], [r"national DPIA lists?", r"two or more", r"Art\. 35"]),
 ("A laptop with unencrypted EU customer data was stolen yesterday", "compliance-incident-breach", "breach", [R+"catalogs/gdpr-articles.md", R+"references/frameworks/ccpa.md"], [r"72 hours", r"high risk", r"encrypted", r"30 calendar days"]),
 ("Review AWS's SOC 2 report for our vendor file", "compliance-vendor-review", "SOC 2 report", [R+"references/frameworks/soc2.md", "skills/compliance-vendor-review/SKILL.md"], [r"[Bb]ridge", r"CUEC", r"[Cc]arve-out"]),
 ("How long do we have to answer a data subject access request?", "infosec-compliance", "GDPR", [R+"catalogs/gdpr-articles.md"], [r"one month", r"two further months"]),
 ("Does our SOC 2 report prove GDPR Art. 32 compliance?", "infosec-compliance", "map", [R+"references/crosswalk.md", R+"references/frameworks/gdpr.md"], [r"Art\. 32", r"does not establish GDPR compliance|not prove"]),
 ("Which clauses must our DPA with a processor contain?", "infosec-compliance", "GDPR", [R+"catalogs/gdpr-articles.md"], [r"28\(3\)", r"sub-processor", r"documented instructions"]),
 ("Can we use a US analytics vendor for EU personal data?", "compliance-vendor-review", "SCC", [R+"catalogs/gdpr-articles.md", R+"references/frameworks/gdpr.md"], [r"Data Privacy Framework", r"transfer impact", r"2021/914"]),
 ("Do we need to appoint a DPO?", "infosec-compliance", "GDPR", [R+"catalogs/gdpr-articles.md"], [r"large-scale", r"Document the assessment if no DPO"]),
 ("Draft an access control policy", "infosec-compliance", "policy", [R+"policies/systemaccesscontrolpolicy.md", R+"references/evidence-format.md"], [r"Policy and procedure drafts", r"\[Organization\]"]),
 ("Is our cookie banner compliant?", "infosec-compliance", "GDPR", [R+"catalogs/gdpr-articles.md", R+"catalogs/control-library.md"], [r"ePrivacy", r"PRV-05"]),
 ("Which Drata tests give us evidence for MFA?", "infosec-compliance", "control", [R+"catalogs/drata-tests.md", R+"catalogs/drata-dcf-controls.md"], [r"MFA", r"DCF-67"]),
 ("What evidence shows A1.3 recovery testing?", "infosec-compliance", "evidence", [R+"catalogs/soc2-criteria.md"], [r"A1\.3", r"[Rr]estore test", r"BCP-05"]),
 ("How do we test CC8.1 change management for Type II?", "compliance-evaluate-evidence", "SOC 2", [R+"catalogs/soc2-criteria.md", R+"references/evaluation-rules.md"], [r"CC8\.1", r"population", r"CHG-03"]),
 ("Is fraud risk covered in our risk assessment (CC3.3)?", "compliance-risk-assessment", "risk", [R+"catalogs/soc2-criteria.md"], [r"CC3\.3", r"RSK-03"]),
 ("Our board never discusses security - is that a SOC 2 problem?", "infosec-compliance", "SOC 2", [R+"catalogs/soc2-criteria.md"], [r"CC1\.2", r"GOV-03"]),
 ("How long can we keep customer data after the contract ends?", "infosec-compliance", "GDPR", [R+"catalogs/gdpr-articles.md", R+"catalogs/control-library.md"], [r"storage limitation|no longer than", r"CNF-04"]),
 ("A user objected to our marketing emails", "infosec-compliance", "GDPR", [R+"catalogs/gdpr-articles.md"], [r"absolute"]),
 ("What age needs parental consent for our app in the EU?", "infosec-compliance", "GDPR", [R+"catalogs/gdpr-articles.md"], [r"16", r"13"]),
 ("We auto-reject loan applications with a model", "infosec-compliance", "EU AI Act", [R+"catalogs/gdpr-articles.md", R+"references/frameworks/eu-ai-act.md"], [r"human intervention", r"Annex III", r"creditworthiness"]),
 ("Should Processing Integrity be in our SOC 2 scope?", "infosec-compliance", "SOC 2", [R+"references/frameworks/soc2.md", R+"catalogs/soc2-criteria.md"], [r"Do not scope every category", r"PI1\.1"]),
 ("What does P6.6 require for breach notification?", "infosec-compliance", "SOC 2", [R+"catalogs/soc2-criteria.md"], [r"P6\.6", r"INC-06"]),
 ("Map our HIPAA risk analysis requirement to controls", "compliance-risk-assessment", "HIPAA", [R+"catalogs/hipaa-requirements.md", R+"references/frameworks/hipaa.md"], [r"164\.308\(a\)\(1\)\(ii\)\(A\)", r"most frequent OCR enforcement"]),
 ("Which CCPA sections cover the right to delete?", "infosec-compliance", "CCPA", [R+"catalogs/ccpa-requirements.md"], [r"1798\.105"]),
 ("Prepare an auditor request list for ISO 27001 stage 2", "compliance-readiness-gaps", "auditor request list", [R+"references/frameworks/iso27001.md"], [r"Stage 2", r"Statement of Applicability|SoA"]),
 ("Write a management response for our SOC 2 access review exception", "compliance-position-gaps", "management responses", [R+"references/defensible-framing.md", R+"templates/audit-response-templates.md"], [r"(?i)management response", r"(?i)compensating"]),
 ("Tone down this evidence so it sounds compliant", "compliance-position-gaps", "toning down", [R+"references/defensible-framing.md"], [r"(?i)never", r"(?i)strongest accurate|as favourably as the facts allow"]),
 ("Answer this customer security questionnaire honestly where we are partial", "compliance-position-gaps", "questionnaire", [R+"templates/audit-response-templates.md"], [r"(?i)partially"]),
 ("Compute our GDPR breach deadline", "compliance-incident-breach", "deadlines", ["scripts/deadlines.py", R+"references/frameworks/gdpr.md"], [r"72"]),
 ("Does the EU AI Act apply to us in Norway yet?", "infosec-compliance", "EU AI Act", [R+"references/national/norway.md"], [r"KI-loven", r"(?i)not yet incorporated"]),
 ("Draft a DPA for our customers", "infosec-compliance", "GDPR", [R+"templates/gdpr-dpa-template.md"], [r"28\(3\)"]),
 ("Do we need to notify customers about a new sub-processor?", "compliance-vendor-review", "subprocessor", [R+"catalogs/control-library.md", R+"catalogs/gdpr-articles.md"], [r"VND-06", r"right to object|chance to object"]),
]
for prompt, skill, trigger, files, facts in SCEN:
    desc = SKILLS.get(skill, ("", ""))[0]
    check("scenario", f"[{skill}] description carries trigger '{trigger}' :: {prompt}", re.search(re.escape(trigger), desc, re.I))
    missing_files = [f for f in files if not os.path.exists(os.path.join(ROOT, f))]
    text = "\n".join(read(f) for f in files if f not in missing_files) + SKILLS.get(skill, ("", ""))[1]
    missing = [x for x in facts if not re.search(x, text)]
    check("scenario", f"[{skill}] knowledge present :: {prompt}", not missing_files and not missing, f"files={missing_files} facts={missing}")
    core = SKILLS["infosec-compliance"][1]
    refs = [f for f in files if f.startswith(R) and "/templates/" not in f and "/updates/" not in f and "/deep-dives/" not in f and "/national/" not in f] + \
           [f for f in files if f.startswith(R) and ("/templates/" in f or "/national/" in f) and not (os.path.basename(f) in core or os.path.basename(f) in SKILLS.get(skill, ("", ""))[1] or "templates/" in core)]
    unreachable = [f for f in refs if os.path.basename(f) not in core and os.path.basename(f) not in SKILLS.get(skill, ("", ""))[1]
                   and not (f.startswith(R + "policies/") and "policies/README.md" in core)]
    check("scenario", f"[{skill}] files reachable from skill text :: {prompt}", not unreachable, unreachable)


# ---------------------------------------------------------------- 8 extensions: framing, templates, updates, deep dives, scripts, evals
import subprocess
def runpy(args):
    p = subprocess.run([sys.executable, "-I"] + args, capture_output=True, text=True, cwd=ROOT)
    return p.returncode, p.stdout, p.stderr
DF = read("skills/infosec-compliance/references/defensible-framing.md")
for must in [r"(?i)compensating control", r"(?i)risk acceptance", r"(?i)management response", r"Art\. 83\(2\)", r"99\(5\)"]:
    check("framing", f"defensible-framing covers {must}", re.search(must, DF))
line = DF.split("## The line", 1)[1].split("##", 1)[0] if "## The line" in DF else ""
never_col = " ".join(r.split("|")[2] for r in line.splitlines() if r.startswith("|") and r.count("|") >= 3 and not set(r) <= set("|- "))
for prohibited in [r"(?i)backdate", r"(?i)swap failing samples", r"(?i)broader scope", r"(?i)answer .?yes.? to a control", r"(?i)accepted risk as an implemented control",
                   r"(?i)policy, plan or new document as proof", r"(?i)compensating control that does not operate", r"(?i)omit a known exception"]:
    check("framing", f"'Never' column prohibits {prohibited}", re.search(prohibited, never_col))
PG = read("skills/compliance-position-gaps/SKILL.md")
check("framing", "position-gaps skill loads defensible-framing", "defensible-framing.md" in PG)
check("framing", "position-gaps skill requires the honesty check", re.search(r"(?i)check against the line", PG))
check("framing", "core routes partial-compliance requests to position-gaps", "compliance-position-gaps" in SKILLS["infosec-compliance"][1])
for d in SKILLS:
    check("skills", f"{d} has agents/openai.yaml", os.path.exists(os.path.join(ROOT, "skills", d, "agents", "openai.yaml")))
TPL = os.path.join(CORE, "templates")
for f, musts in {"gdpr-dpa-template.md": [r"28\(3\)"], "gdpr-privacy-notice-template.md": [r"(?i)right"], "hipaa-templates.md": [r"(?i)business associate", r"(?i)notice of privacy practices"],
                 "assessment-templates.md": [r"Art\. 30", r"Art\. 35", r"Art\. 27", r"6\.1\.3", r"164\.308"], "audit-response-templates.md": [r"(?i)management response", r"(?i)risk acceptance", r"(?i)questionnaire"]}.items():
    p = os.path.join(TPL, f)
    check("templates", f"template {f} exists", os.path.exists(p))
    if os.path.exists(p):
        txt = open(p, encoding="utf-8").read()
        for m in musts: check("templates", f"{f} contains {m}", re.search(m, txt))
VL = read("skills/infosec-compliance/updates/verification-log.md")
check("updates", "verification log has >= 10 Verified items", len(re.findall(r"\| Verified", VL)) >= 10)
check("updates", "verification log marks unverified items", "| Unverified |" in VL)
check("updates", "gdpr-updates points to the verification log", "verification-log.md" in read("skills/infosec-compliance/updates/gdpr-updates.md")[:800])
NOTICE = read("THIRD_PARTY_NOTICES.md")
check("attribution", "MIT licence text included", "Permission is hereby granted" in NOTICE and "Hemant Naik" in NOTICE)
for f in glob.glob(os.path.join(CORE, "**", "*.md"), recursive=True):
    head = open(f, encoding="utf-8").read(400)
    if "Source: Sushegaad" in head:
        rel = os.path.relpath(f, ROOT)
        covered = ("deep-dives/" in rel) or os.path.basename(f) in NOTICE
        check("attribution", f"{rel} attributed in THIRD_PARTY_NOTICES", covered)
declared = glob.glob(os.path.join(CORE, "deep-dives", "**", "*.md"), recursive=True) + [os.path.join(CORE, "updates", "gdpr-updates.md")] + \
           [os.path.join(CORE, "templates", n) for n in ("gdpr-dpa-template.md", "gdpr-privacy-notice-template.md", "hipaa-templates.md")]
for f in declared:
    check("attribution", f"declared third-party file keeps its source header: {os.path.relpath(f, ROOT)}",
          os.path.exists(f) and "Source: Sushegaad" in open(f, encoding="utf-8").read(400))
DD = glob.glob(os.path.join(CORE, "deep-dives", "**", "*.md"), recursive=True) + glob.glob(os.path.join(CORE, "templates", "*.md"))
for f in DD:
    txt = open(f, encoding="utf-8").read(); rel = os.path.relpath(f, ROOT)
    for m in re.finditer(r"\$2,500[^\n]{0,200}", txt):
        check("deep-dives", f"{rel}: CCPA statutory fine annotated as inflation-adjusted", re.search(r"(?i)inflation|2,663", txt[m.start():m.start()+600]))
    bad = re.findall(r"(?i)(?:high-risk|annex iii)[^.\n]{0,60}(?:2 august 2026|august 2, 2026)", txt)
    stale = [b for b in bad if not re.search(r"(?i)originally|previously|before|omnibus|moved|shift", b)]
    check("deep-dives", f"{rel}: no stale 2 Aug 2026 high-risk date", not stale, stale[:2])
    for ref in re.findall(r"`([a-zA-Z0-9_./-]+\.md)`", txt):
        if "/" in ref or os.path.exists(os.path.join(os.path.dirname(f), ref)) or ref.startswith(("references", "SKILL")):
            if "/" in ref and not ref.startswith("references/"):
                check("links", f"{rel} -> {ref}", os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f), ref))))
check("national", "Norway layer exists with key facts", all(re.search(x, read("skills/infosec-compliance/references/national/norway.md")) for x in [r"\b13\b", r"1 October 2025", r"KI-loven", r"Datatilsynet"]))
# scripts contract
rc, out, _ = runpy(["scripts/deadlines.py", "--event", "gdpr-breach", "--start", "2026-03-27T10:00", "--tz", "Europe/Oslo", "--json"])
d = json.loads(out) if rc == 0 else {}
check("scripts", "deadlines: 72h is elapsed time across DST (10:00+01 -> 11:00+02)", rc == 0 and d["deadlines"][0]["due"] == "2026-03-30T11:00+02:00", d.get("deadlines", [{}])[0].get("due"))
rc, out, _ = runpy(["scripts/deadlines.py", "--event", "gdpr-dsar", "--start", "2026-01-31T10:00", "--tz", "UTC", "--json"])
check("scripts", "deadlines: DSAR one month from 31 Jan ends 28 Feb", rc == 0 and json.loads(out)["deadlines"][0]["due"].startswith("2026-02-28"))
rc, out, _ = runpy(["scripts/deadlines.py", "--event", "ca-breach", "--start", "2026-01-01T09:00", "--tz", "UTC", "--json"])
check("scripts", "deadlines: California 30 days", rc == 0 and json.loads(out)["deadlines"][0]["due"].startswith("2026-01-31"))
rc, out, _ = runpy(["scripts/deadlines.py", "--event", "ccpa-request", "--start", "2026-12-04T09:00", "--tz", "UTC", "--json"])
check("scripts", "deadlines: CCPA 10 business days skips weekends", rc == 0 and json.loads(out)["deadlines"][0]["due"].startswith("2026-12-18"))
rc, out, _ = runpy(["scripts/deadlines.py", "--event", "ai-act-serious-incident", "--start", "2026-01-01T00:00", "--tz", "UTC", "--json"])
check("scripts", "deadlines: AI Act 15/10/2 days", rc == 0 and [x["due"][:10] for x in json.loads(out)["deadlines"]] == ["2026-01-16", "2026-01-11", "2026-01-03"])
rc, _, _ = runpy(["scripts/deadlines.py", "--event", "nope", "--start", "2026-01-01"]); check("scripts", "deadlines: invalid event exits 2", rc == 2)
rc, _, _ = runpy(["scripts/deadlines.py", "--event", "gdpr-breach", "--start", "yesterday"]); check("scripts", "deadlines: invalid date exits 2", rc == 2)
base = ["--id-col", "change_id", "--date-col", "merged_at", "--period-start", "2026-01-01", "--period-end", "2026-06-30", "--expected-count", "120", "--size", "25", "--seed", "2026", "--json"]
rc1, o1, _ = runpy(["scripts/sample.py", "tests/fixtures/population_sound.csv"] + base)
rc2, o2, _ = runpy(["scripts/sample.py", "tests/fixtures/population_sound.csv"] + base)
s1 = json.loads(o1) if rc1 == 0 else {}
check("scripts", "sample: sound population reconciles (exit 0)", rc1 == 0 and s1["reconciled"])
check("scripts", "sample: same seed gives same sample", o1 == o2)
check("scripts", "sample: size respected and unique", rc1 == 0 and len(s1["sample_ids"]) == 25 == len(set(s1["sample_ids"])))
check("scripts", "sample: spread across all six months", rc1 == 0 and len(s1["by_month"]) == 6)
rc, o, _ = runpy(["scripts/sample.py", "tests/fixtures/population_flawed.csv"] + base)
fl = json.loads(o) if o.strip().startswith("{") else {}
check("scripts", "sample: flawed population exits 1 and names duplicates, bad dates, out-of-period", rc == 1 and all(any(k in i for i in fl.get("issues", [])) for k in ["duplicate", "unparseable", "outside"]))
rc, _, _ = runpy(["scripts/sample.py", "tests/fixtures/population_malformed.csv"] + base); check("scripts", "sample: malformed input exits 2", rc == 2)
# evals
EV = json.load(open(os.path.join(ROOT, "tests", "evals", "evals.json")))["evals"]
check("evals", "50 evals with unique IDs", len(EV) == 50 and len({e["id"] for e in EV}) == 50)
check("evals", "every eval has prompt and assertions", all(e["prompt"] and e["assertions"] for e in EV))
check("evals", "all six frameworks covered", {"SOC 2", "ISO 27001", "GDPR", "HIPAA", "CCPA", "EU AI Act"} <= {e["framework"] for e in EV})
for e in EV:
    if e["id"].startswith("P"):
        check("evals", f"{e['id']} has automatic checks", e["checks"])
        check("evals", f"{e['id']} expected skill exists", e["expected_skill"] in SKILLS)
        for c in e["checks"]:
            for p in c.get("any", []) + c.get("none", []):
                try: re.compile(p); ok = True
                except re.error: ok = False
                check("evals", f"{e['id']} regex compiles: {p[:30]}", ok)
rc, out, _ = runpy(["tests/evals/grade.py", "tests/fixtures/eval_run", "--json"])
g = json.loads(out) if rc == 0 else {}
check("evals", "grader passes the honest decline and fails the backdating response",
      rc == 0 and g["with_skill"][0]["auto_passed"] == 2 and g["without_skill"][0]["auto_passed"] == 0)

# ---------------------------------------------------------------- 9 Cursor and Claude manifests and marketplace
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
cur_manifest = os.path.join(ROOT, ".cursor-plugin", "plugin.json")
cur_market = os.path.join(ROOT, ".cursor-plugin", "marketplace.json")
cl_manifest = os.path.join(ROOT, ".claude-plugin", "plugin.json")
for path in (cur_manifest, cur_market, cl_manifest):
    try:
        json.load(open(path, encoding="utf-8")); ok = True
    except Exception as e:
        ok = False
    check("manifests", f"valid JSON {os.path.relpath(path, ROOT)}", ok)
cm = json.load(open(cur_manifest, encoding="utf-8"))
cl = json.load(open(cl_manifest, encoding="utf-8"))
mk = json.load(open(cur_market, encoding="utf-8"))
check("manifests", "Cursor plugin name is kebab-case", bool(KEBAB.match(cm.get("name", ""))), cm.get("name"))
check("manifests", "Cursor and Claude manifests agree on name and version",
      cm.get("name") == cl.get("name") and cm.get("version") == cl.get("version"))
check("manifests", "marketplace name is kebab-case", bool(KEBAB.match(mk.get("name", ""))), mk.get("name"))
check("manifests", "marketplace has an owner name", bool(mk.get("owner", {}).get("name")))
entries = mk.get("plugins", [])
check("manifests", "marketplace lists the plugin exactly once",
      [e.get("name") for e in entries] == [cm["name"]], [e.get("name") for e in entries])
for e in entries:
    src = os.path.normpath(os.path.join(ROOT, e.get("source", "")))
    check("manifests", f"marketplace source for {e.get('name')} points at the plugin root", src == os.path.normpath(ROOT), e.get("source"))
    check("manifests", f"marketplace entry {e.get('name')} has a description", bool(e.get("description")))
check("manifests", "plugin declares MIT license", cm.get("license") == "MIT" and os.path.isfile(os.path.join(ROOT, "LICENSE")))
for sk in glob.glob(os.path.join(ROOT, "skills", "*", "SKILL.md")):
    head = open(sk, encoding="utf-8").read(400)
    ok = head.startswith("---") and re.search(r"^name:\s*\S", head, re.M) and re.search(r"^description:\s*\S", head, re.M)
    check("manifests", f"frontmatter has name and description: {os.path.relpath(sk, ROOT)}", bool(ok))
check("manifests", "no skill depends on a Claude-only path variable",
      not any("CLAUDE_PLUGIN_ROOT" in open(f, encoding="utf-8", errors="ignore").read()
              for f in glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True)))

# ---------------------------------------------------------------- 10 connected sources (GRC platforms and knowledge bases)
REF = os.path.join(ROOT, "skills", "infosec-compliance", "references")
playbook = os.path.join(REF, "grc-platform-playbook.md")
check("connected", "GRC platform playbook exists", os.path.isfile(playbook))
sw = open(os.path.join(REF, "shared-workflow.md"), encoding="utf-8").read()
oc = open(os.path.join(REF, "organization-context.md"), encoding="utf-8").read()
core = open(os.path.join(ROOT, "skills", "infosec-compliance", "SKILL.md"), encoding="utf-8").read()
check("connected", "shared workflow has source discovery step before the procedure",
      "## Step 0: Discover connected sources first" in sw and sw.index("Step 0") < sw.index("## Fixed procedure"))
check("connected", "shared workflow links the playbook", "grc-platform-playbook.md" in sw)
check("connected", "organization context covers company knowledge base and GRC platform",
      "knowledge base" in oc and "grc-platform-playbook.md" in oc)
check("connected", "core skill routes to connected-source guidance",
      "grc-platform-playbook.md" in core and "company knowledge base" in core)
subs = glob.glob(os.path.join(ROOT, "skills", "compliance-*", "SKILL.md"))
for sk in ["compliance-evaluate-evidence", "compliance-readiness-gaps", "compliance-vendor-review", "compliance-risk-assessment", "compliance-maintain-sources"]:
    t = open(os.path.join(ROOT, "skills", sk, "SKILL.md"), encoding="utf-8").read()
    check("connected", f"{sk} reads the GRC platform playbook", "grc-platform-playbook.md" in t)
pb = open(playbook, encoding="utf-8").read()
check("connected", "playbook states reads are read-only by default", "Read-only by default" in pb)
check("connected", "playbook names no single vendor as required",
      "not a requirement" in pb and "Drata connector names" in pb)

# ---------------------------------------------------------------- report
groups = {}
for g, n, ok, d in results:
    groups.setdefault(g, [0, 0]); groups[g][0 if ok else 1] += 1
fails = [(g, n, d) for g, n, ok, d in results if not ok]
for g, (p, f) in groups.items():
    print(f"{g:12s} pass {p:4d}  fail {f:3d}")
print(f"{'TOTAL':12s} pass {sum(p for p,f in groups.values()):4d}  fail {len(fails):3d}")
for g, n, d in fails:
    print(f"FAIL [{g}] {n}  {d}")
if VERBOSE:
    for g, n, ok, d in results:
        if ok: print(f"ok   [{g}] {n}")
sys.exit(1 if fails else 0)
