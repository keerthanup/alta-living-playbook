#!/usr/bin/env python3
"""Build Alta Living process diagrams from one source.

Outputs (relative to outputs/sops/):
  bpmn/*.bpmn          BPMN 2.0 XML with layout, opens in bpmn.io / Camunda Modeler
  diagrams/*.svg       swimlane pictures
  alta-living-sops.md  Mermaid blocks refreshed between <!-- mermaid:pN:start/end --> markers
  docs/index.html      shareable page (GitHub Pages serves /docs) (SOP text + diagrams)

Edit the PROCESSES list below, then run:  python3 outputs/sops/tools/build.py
"""
import html, re, textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- process data
# node: (id, type, lane, col, row, label)   type: start | timer | task | xor | end
# flow: (source, target, label, route)      route: h (default) | b (bottom exit) | t (top exit) | loop
PROCESSES = [
    dict(id="p1", file="01-owner-home-to-live", title="SOP 1: Owner home to live flexi home",
         lanes=[("owner", "Owner"), ("founder", "Keerthan (Founder)"), ("cfo", "Shruti (CFO)"),
                ("hk", "Housekeeping"), ("dev", "Harshita (Dev)")],
         nodes=[("s", "start", "founder", 0, 0, "Home frees up or owner lead"),
                ("t1", "task", "founder", 1, 0, "Site visit, score vs home spec"),
                ("g1", "xor", "founder", 2, 0, "Meets spec?"),
                ("e0", "end", "founder", 2, 1, "Decline, keep long-term"),
                ("t2", "task", "cfo", 3, 0, "Forecast unit P&L"),
                ("g2", "xor", "cfo", 4, 0, "Margin above target?"),
                ("e1", "end", "cfo", 4, 1, "Decline or renegotiate"),
                ("t3", "task", "founder", 5, 0, "Sign management agreement"),
                ("t4", "task", "owner", 6, 0, "Fund setup (~₹2L per 1BHK)"),
                ("t5", "task", "hk", 7, 0, "Furnish to kit, deep clean, fit smart lock"),
                ("t6", "task", "founder", 8, 0, "QA inspection with photos"),
                ("g3", "xor", "founder", 9, 0, "Passes QA?"),
                ("t7", "task", "dev", 10, 0, "List as Ready in PMS and portal"),
                ("t8", "task", "cfo", 11, 0, "Open unit ledger and payout setup"),
                ("e", "end", "cfo", 12, 0, "Home live")],
         flows=[("s", "t1", "", "h"), ("t1", "g1", "", "h"), ("g1", "e0", "No", "b"),
                ("g1", "t2", "Yes", "h"), ("t2", "g2", "", "h"), ("g2", "e1", "No", "b"),
                ("g2", "t3", "Yes", "h"), ("t3", "t4", "", "h"), ("t4", "t5", "", "h"),
                ("t5", "t6", "", "h"), ("t6", "g3", "", "h"), ("g3", "t5", "No: fix list", "loop"),
                ("g3", "t7", "Yes", "h"), ("t7", "t8", "", "h"), ("t8", "e", "", "h")]),

    dict(id="p2", file="02-partner-homes", title="SOP 2: Partner serviced-apartment homes",
         lanes=[("partner", "Partner provider"), ("founder", "Keerthan (Founder)"), ("cfo", "Shruti (CFO)"),
                ("hk", "Housekeeping"), ("dev", "Harshita (Dev)")],
         nodes=[("s", "start", "founder", 0, 0, "Partner provider lead"),
                ("t1", "task", "founder", 1, 0, "Visit 3 sample homes vs spec"),
                ("g1", "xor", "founder", 2, 0, "Meets spec?"),
                ("e0", "end", "founder", 2, 1, "Not now, recheck in 6 months"),
                ("t2", "task", "cfo", 3, 0, "Set tier: 10% / 12.5%, check margin"),
                ("t3", "task", "founder", 4, 0, "Sign partner agreement"),
                ("g2", "xor", "founder", 5, 0, "Who runs ops?"),
                ("t4", "task", "partner", 6, 0, "Adopt Alta SOPs, clean twice a week"),
                ("t5", "task", "hk", 6, 0, "Add homes to Alta cleaning rota"),
                ("t6", "task", "dev", 7, 0, "Add to inventory, tag Partner"),
                ("t7", "task", "founder", 8, 0, "Monthly audit and guest feedback"),
                ("g3", "xor", "founder", 9, 0, "Audit passed?"),
                ("e1", "end", "founder", 10, 0, "Stay listed"),
                ("t8", "task", "partner", 10, 0, "Fix within 7 days"),
                ("e2", "end", "partner", 11, 0, "Second fail: delist or Alta runs ops")],
         flows=[("s", "t1", "", "h"), ("t1", "g1", "", "h"), ("g1", "e0", "No", "b"),
                ("g1", "t2", "Yes", "h"), ("t2", "t3", "", "h"), ("t3", "g2", "", "h"),
                ("g2", "t4", "Partner meets SOPs: 10% / 12.5%", "t"), ("g2", "t5", "Alta runs ops: 22%", "b"),
                ("t4", "t6", "", "h"), ("t5", "t6", "", "h"), ("t6", "t7", "", "h"),
                ("t7", "g3", "", "h"), ("g3", "e1", "Yes", "h"), ("g3", "t8", "No", "t"),
                ("t8", "e2", "", "h")]),

    dict(id="p3", file="03-corporate-sales", title="SOP 3: Corporate sales, lead to live company",
         lanes=[("hr", "Company HR"), ("sales", "Hitanshu (Sales)"), ("cfo", "Shruti (CFO)"),
                ("founder", "Keerthan (Founder)"), ("dev", "Harshita (Dev)")],
         nodes=[("s", "start", "sales", 0, 0, "Warm lead"),
                ("t1", "task", "sales", 1, 0, "Discovery call: joiners, budget, payer, GST"),
                ("g1", "xor", "sales", 2, 0, "2+ joiners a quarter?"),
                ("e0", "end", "sales", 2, 1, "Nurture monthly"),
                ("t2", "task", "sales", 3, 0, "Send proposal and rate card"),
                ("g2", "xor", "sales", 4, 0, "Discount above 5%?"),
                ("t3", "task", "cfo", 5, 0, "Margin check"),
                ("t4", "task", "founder", 6, 0, "Approve or revise"),
                ("t5", "task", "hr", 7, 0, "Review proposal"),
                ("g3", "xor", "hr", 8, 0, "Accept?"),
                ("e1", "end", "hr", 8, 1, "Lost: log reason"),
                ("t6", "task", "cfo", 9, 0, "Agreement and billing setup"),
                ("t7", "task", "hr", 10, 0, "Sign agreement"),
                ("t8", "task", "dev", 11, 0, "Company account and HR logins"),
                ("t9", "task", "sales", 12, 0, "Kickoff: how to request a home"),
                ("e", "end", "sales", 13, 0, "Company live")],
         flows=[("s", "t1", "", "h"), ("t1", "g1", "", "h"), ("g1", "e0", "No", "b"),
                ("g1", "t2", "Yes", "h"), ("t2", "g2", "", "h"), ("g2", "t3", "Yes", "b"),
                ("g2", "t5", "No", "h"), ("t3", "t4", "", "h"), ("t4", "t5", "", "h"),
                ("t5", "g3", "", "h"), ("g3", "e1", "No", "b"), ("g3", "t6", "Yes", "h"),
                ("t6", "t7", "", "h"), ("t7", "t8", "", "h"), ("t8", "t9", "", "h"),
                ("t9", "e", "", "h")]),

    dict(id="p4", file="04-corporate-stay", title="SOP 4: Corporate stay, request to move-out",
         lanes=[("guest", "Employee / HR"), ("dev", "Harshita (portal)"), ("founder", "Keerthan (ops)"),
                ("cfo", "Shruti (CFO)"), ("hk", "Housekeeping")],
         nodes=[("s", "start", "guest", 0, 0, "Home request"),
                ("t1", "task", "dev", 1, 0, "Log request: dates, area, payer"),
                ("g1", "xor", "founder", 2, 0, "Alta home ready in 48h?"),
                ("g2", "xor", "founder", 3, 1, "Partner home ready in 48h?"),
                ("t2", "task", "founder", 4, 1, "Quote move-in within 7 days"),
                ("t3", "task", "founder", 5, 0, "Allocate home, confirm in writing"),
                ("t4", "task", "cfo", 6, 0, "Invoice 1st month + deposit"),
                ("g3", "xor", "cfo", 7, 0, "Paid within 24h?"),
                ("e0", "end", "cfo", 7, 1, "Release the hold"),
                ("t5", "task", "hk", 8, 0, "Pre-arrival clean, photos"),
                ("t6", "task", "founder", 9, 0, "Send check-in details"),
                ("t7", "task", "guest", 10, 0, "Move in"),
                ("t8", "task", "hk", 11, 0, "Clean twice a week, log issues"),
                ("t9", "task", "cfo", 12, 0, "Monthly invoice in advance"),
                ("t10", "task", "founder", 13, 0, "Renewal check, 30 days out"),
                ("g4", "xor", "founder", 14, 0, "Extend?"),
                ("t11", "task", "hk", 15, 0, "Move-out inspection, photos"),
                ("t12", "task", "cfo", 16, 0, "Refund deposit minus damages"),
                ("t13", "task", "founder", 17, 0, "Review, HR referral, home Ready"),
                ("e", "end", "founder", 18, 0, "Stay closed")],
         flows=[("s", "t1", "", "h"), ("t1", "g1", "", "h"), ("g1", "t3", "Yes", "h"),
                ("g1", "g2", "No", "b"), ("g2", "t3", "Yes", "t"), ("g2", "t2", "No", "h"),
                ("t2", "t3", "", "h"), ("t3", "t4", "", "h"), ("t4", "g3", "", "h"),
                ("g3", "e0", "No", "b"), ("g3", "t5", "Yes", "h"), ("t5", "t6", "", "h"),
                ("t6", "t7", "", "h"), ("t7", "t8", "", "h"), ("t8", "t9", "", "h"),
                ("t9", "t10", "", "h"), ("t10", "g4", "", "h"), ("g4", "t9", "Yes", "loop"),
                ("g4", "t11", "No", "h"), ("t11", "t12", "", "h"), ("t12", "t13", "", "h"),
                ("t13", "e", "", "h")]),

    dict(id="p5", file="05-monthly-money", title="SOP 5: Monthly money cycle",
         lanes=[("payer", "Payer (company / employee)"), ("sales", "Hitanshu (Sales)"), ("cfo", "Shruti (CFO)"),
                ("founder", "Keerthan (Founder)"), ("owner", "Owners and partners")],
         nodes=[("s", "timer", "cfo", 0, 0, "25th: invoice run"),
                ("t1", "task", "cfo", 1, 0, "Raise next month's invoices"),
                ("t2", "task", "payer", 2, 0, "Pay by the 1st"),
                ("g1", "xor", "cfo", 3, 0, "Paid on time?"),
                ("t3", "task", "sales", 4, 0, "Escalate to HR contact"),
                ("t4", "task", "cfo", 5, 0, "5th: pay housekeeping salaries"),
                ("t5", "task", "cfo", 6, 0, "Unit P&L, ops cost 5–7% before split"),
                ("t6", "task", "founder", 7, 0, "Review statements"),
                ("g2", "xor", "founder", 8, 0, "Unit below target?"),
                ("t7", "task", "founder", 8, 1, "Fix plan: price, cost or exit"),
                ("t8", "task", "cfo", 9, 0, "10th: owner payouts, partner commission"),
                ("t9", "task", "owner", 10, 0, "Receive statement and payout"),
                ("t10", "task", "cfo", 11, 0, "Leased-unit rent, GST, close"),
                ("e", "end", "cfo", 12, 0, "Month closed")],
         flows=[("s", "t1", "", "h"), ("t1", "t2", "", "h"), ("t2", "g1", "", "h"),
                ("g1", "t4", "Yes", "h"), ("g1", "t3", "No", "t"), ("t3", "t4", "", "h"),
                ("t4", "t5", "", "h"), ("t5", "t6", "", "h"), ("t6", "g2", "", "h"),
                ("g2", "t7", "Yes", "b"), ("g2", "t8", "No", "h"), ("t7", "t8", "", "h"),
                ("t8", "t9", "", "h"), ("t9", "t10", "", "h"), ("t10", "e", "", "h")]),
]

LANE_TINT = {  # light, dark
    "founder": ("#e3efe9", "#1d3a31"), "cfo": ("#e8ecf8", "#232c45"), "sales": ("#fdf1d2", "#3e3418"),
    "dev": ("#f0e6f6", "#352640"), "hk": ("#e6f2f4", "#1d3539"),
}
EXTERNAL = ("#f4f2ee", "#2a2925")

# ---------------------------------------------------------------- layout
COLW, ROWH = 160, 112
TW, TH, GH, ER = 128, 62, 23, 17
POOLW, LANEW = 30, 34
X0 = POOLW + LANEW + 8


def layout(p):
    rows = {lid: 1 for lid, _ in p["lanes"]}
    for _, _, lane, _, row, _ in p["nodes"]:
        rows[lane] = max(rows[lane], row + 1)
    tops, y = {}, 0
    for lid, _ in p["lanes"]:
        tops[lid] = (y, rows[lid] * ROWH)
        y += rows[lid] * ROWH
    ncols = max(n[3] for n in p["nodes"]) + 1
    W, H = X0 + ncols * COLW + 10, y
    pos = {}
    for nid, typ, lane, col, row, label in p["nodes"]:
        cx = X0 + col * COLW + COLW / 2
        cy = tops[lane][0] + ROWH / 2 + row * ROWH
        hw, hh = {"task": (TW / 2, TH / 2), "xor": (GH, GH)}.get(typ, (ER, ER))
        pos[nid] = dict(cx=cx, cy=cy, hw=hw, hh=hh, typ=typ, lane=lane, col=col, label=label)
    return tops, W, H, pos


def route(p, tops, pos, f):
    s, t = pos[f[0]], pos[f[1]]
    r = f[3]
    R, L = (s["cx"] + s["hw"], s["cy"]), (t["cx"] - t["hw"], t["cy"])
    B, T = (s["cx"], s["cy"] + s["hh"]), (s["cx"], s["cy"] - s["hh"])
    if r == "loop":
        yb = tops[t["lane"]][0] + tops[t["lane"]][1] - 12
        return [B, (s["cx"], yb), (t["cx"], yb), (t["cx"], t["cy"] + t["hh"])]
    if r in ("b", "t"):
        start = B if r == "b" else T
        if s["col"] == t["col"]:
            ty = t["cy"] - t["hh"] if r == "b" else t["cy"] + t["hh"]
            return [start, (s["cx"], ty)]
        return [start, (s["cx"], t["cy"]), L]
    if abs(s["cy"] - t["cy"]) < 1:
        return [R, L]
    mx = t["cx"] - COLW / 2
    return [R, (mx, s["cy"]), (mx, t["cy"]), L]


# ---------------------------------------------------------------- SVG
def wrap(text, width):
    return textwrap.wrap(text, width) or [""]


def esc(s):
    return html.escape(str(s), quote=True)


def svg_text_lines(x, y, lines, size=11.5, anchor="middle", weight=None, lh=14):
    w = f' font-weight="{weight}"' if weight else ""
    return "".join(f'<text x="{x:.0f}" y="{y + i * lh:.1f}" font-size="{size}" text-anchor="{anchor}"{w} fill="currentColor">{esc(l)}</text>' for i, l in enumerate(lines))


def tint(lane):
    lt, dk = LANE_TINT.get(lane, EXTERNAL)
    return f"fill:var(--lane-{lane if lane in LANE_TINT else 'ext'},{lt})"


def build_svg(p):
    tops, W, H, pos = layout(p)
    pid = p["id"]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" role="img" aria-label="{esc(p["title"])}: swimlane process diagram" font-family="Inter, system-ui, sans-serif" color="#14211c">',
           f'<defs><marker id="arr-{pid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"/></marker></defs>']
    out.append(f'<rect x="0.5" y="0.5" width="{W - 1:.0f}" height="{H - 1:.0f}" style="fill:var(--card,#ffffff)" stroke="currentColor" stroke-opacity=".5"/>')
    out.append(f'<text transform="translate({POOLW / 2 + 4:.0f},{H / 2:.0f}) rotate(-90)" font-size="12" font-weight="700" text-anchor="middle" fill="currentColor">Alta Living</text>')
    for lid, name in p["lanes"]:
        y, h = tops[lid]
        out.append(f'<rect x="{POOLW}" y="{y + .5:.1f}" width="{LANEW}" height="{h - 1:.0f}" style="{tint(lid)}"/>')
        out.append(f'<rect x="{POOLW + LANEW}" y="{y + .5:.1f}" width="{W - POOLW - LANEW - .5:.0f}" height="{h - 1:.0f}" style="{tint(lid)}" fill-opacity=".35"/>')
        out.append(f'<line x1="{POOLW}" y1="{y + h:.1f}" x2="{W}" y2="{y + h:.1f}" stroke="currentColor" stroke-opacity=".35"/>')
        out.append(f'<text transform="translate({POOLW + LANEW / 2 + 4:.0f},{y + h / 2:.0f}) rotate(-90)" font-size="11" font-weight="600" text-anchor="middle" fill="currentColor">{esc(name)}</text>')
    out.append(f'<line x1="{POOLW}" y1="0" x2="{POOLW}" y2="{H}" stroke="currentColor" stroke-opacity=".5"/>')
    # flows under nodes
    for f in p["flows"]:
        pts = route(p, tops, pos, f)
        d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        out.append(f'<polyline points="{d}" fill="none" stroke="currentColor" stroke-width="1.4" marker-end="url(#arr-{pid})"/>')
        if f[2]:
            (x0, y0), (x1, y1) = pts[0], pts[1]
            if abs(y0 - y1) < 1:
                lx, ly, anc = x0 + 6, y0 - 7, "start"
            else:
                lx, ly, anc = x0 + 6, y0 + (14 if y1 > y0 else -6), "start"
            out.append(f'<text x="{lx:.0f}" y="{ly:.0f}" font-size="10.5" font-weight="600" text-anchor="{anc}" style="fill:var(--flowlabel,#7a5200);stroke:var(--card,#ffffff)" paint-order="stroke" stroke-width="4" stroke-linejoin="round">{esc(f[2])}</text>')
    outflows = {}
    for f in p["flows"]:
        outflows.setdefault(f[0], []).append(f[3])
    for nid, n in pos.items():
        cx, cy, typ = n["cx"], n["cy"], n["typ"]
        if typ == "task":
            out.append(f'<rect x="{cx - TW / 2:.0f}" y="{cy - TH / 2:.0f}" width="{TW}" height="{TH}" rx="9" style="fill:var(--card,#ffffff)" stroke="currentColor" stroke-width="1.4"/>')
            lines = wrap(n["label"], 19)[:4]
            out.append(svg_text_lines(cx, cy - (len(lines) - 1) * 7 + 4, lines))
        elif typ == "xor":
            out.append(f'<polygon points="{cx},{cy - GH} {cx + GH},{cy} {cx},{cy + GH} {cx - GH},{cy}" style="fill:var(--gate,#ffd84a)" stroke="currentColor" stroke-width="1.4"/>')
            out.append(f'<path d="M{cx - 6},{cy - 6} L{cx + 6},{cy + 6} M{cx + 6},{cy - 6} L{cx - 6},{cy + 6}" stroke="#14211c" stroke-width="2.4"/>')
            lines = wrap(n["label"], 18)
            ro = outflows.get(nid, [])
            if "t" in ro and ("b" in ro or "loop" in ro):
                out.append(svg_text_lines(cx - GH - 4, cy - GH - 6 - (len(lines) - 1) * 13, lines, size=11, anchor="end", weight="600", lh=13))
            elif "t" in ro:
                out.append(svg_text_lines(cx, cy + GH + 15, lines, size=11, weight="600", lh=13))
            else:
                out.append(svg_text_lines(cx, cy - GH - 8 - (len(lines) - 1) * 13, lines, size=11, weight="600", lh=13))
        else:
            sw = 3.2 if typ == "end" else 1.6
            out.append(f'<circle cx="{cx}" cy="{cy}" r="{ER}" style="fill:var(--card,#ffffff)" stroke="currentColor" stroke-width="{sw}"/>')
            if typ == "timer":
                out.append(f'<circle cx="{cx}" cy="{cy}" r="{ER - 4}" fill="none" stroke="currentColor"/><path d="M{cx},{cy - 8} L{cx},{cy} L{cx + 6},{cy}" fill="none" stroke="currentColor" stroke-width="1.4"/>')
            out.append(svg_text_lines(cx, cy + ER + 15, wrap(n["label"], 20), size=11, lh=13))
    out.append("</svg>")
    return "".join(out)


# ---------------------------------------------------------------- BPMN XML
BPMN_TAG = {"start": "startEvent", "timer": "startEvent", "task": "task", "xor": "exclusiveGateway", "end": "endEvent"}


def build_bpmn(p):
    tops, W, H, pos = layout(p)
    pid = p["id"]
    nid = lambda n: f"{pid}_{n}"
    fid = lambda i: f"{pid}_f{i}"
    inc, outg = {}, {}
    for i, f in enumerate(p["flows"]):
        outg.setdefault(f[0], []).append(fid(i))
        inc.setdefault(f[1], []).append(fid(i))
    x = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL" '
         'xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI" xmlns:dc="http://www.omg.org/spec/DD/20100524/DC" '
         'xmlns:di="http://www.omg.org/spec/DD/20100524/DI" id="defs_' + pid + '" targetNamespace="https://altaliving.in/bpmn" '
         'exporter="Alta Living playbook builder" exporterVersion="0.1">',
         f'  <bpmn:collaboration id="{pid}_collab">',
         f'    <bpmn:participant id="{pid}_pool" name="{esc(p["title"])}" processRef="{pid}_process" />',
         '  </bpmn:collaboration>',
         f'  <bpmn:process id="{pid}_process" name="{esc(p["title"])}" isExecutable="false">',
         f'    <bpmn:laneSet id="{pid}_lanes">']
    for lid, name in p["lanes"]:
        x.append(f'      <bpmn:lane id="{pid}_lane_{lid}" name="{esc(name)}">')
        x += [f'        <bpmn:flowNodeRef>{nid(n[0])}</bpmn:flowNodeRef>' for n in p["nodes"] if n[2] == lid]
        x.append('      </bpmn:lane>')
    x.append('    </bpmn:laneSet>')
    for n in p["nodes"]:
        tag = BPMN_TAG[n[1]]
        x.append(f'    <bpmn:{tag} id="{nid(n[0])}" name="{esc(n[5])}">')
        x += [f'      <bpmn:incoming>{i}</bpmn:incoming>' for i in inc.get(n[0], [])]
        x += [f'      <bpmn:outgoing>{o}</bpmn:outgoing>' for o in outg.get(n[0], [])]
        if n[1] == "timer":
            x.append(f'      <bpmn:timerEventDefinition id="{nid(n[0])}_timer"><bpmn:timeCycle xsi:type="bpmn:tFormalExpression" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">R/P1M</bpmn:timeCycle></bpmn:timerEventDefinition>')
        x.append(f'    </bpmn:{tag}>')
    for i, f in enumerate(p["flows"]):
        name = f' name="{esc(f[2])}"' if f[2] else ""
        x.append(f'    <bpmn:sequenceFlow id="{fid(i)}"{name} sourceRef="{nid(f[0])}" targetRef="{nid(f[1])}" />')
    x.append('  </bpmn:process>')
    x.append(f'  <bpmndi:BPMNDiagram id="{pid}_diagram"><bpmndi:BPMNPlane id="{pid}_plane" bpmnElement="{pid}_collab">')
    x.append(f'    <bpmndi:BPMNShape id="{pid}_pool_di" bpmnElement="{pid}_pool" isHorizontal="true"><dc:Bounds x="0" y="0" width="{W:.0f}" height="{H:.0f}" /></bpmndi:BPMNShape>')
    for lid, _ in p["lanes"]:
        y, h = tops[lid]
        x.append(f'    <bpmndi:BPMNShape id="{pid}_lane_{lid}_di" bpmnElement="{pid}_lane_{lid}" isHorizontal="true"><dc:Bounds x="{POOLW}" y="{y:.0f}" width="{W - POOLW:.0f}" height="{h:.0f}" /></bpmndi:BPMNShape>')
    for k, n in pos.items():
        extra = ' isMarkerVisible="true"' if n["typ"] == "xor" else ""
        x.append(f'    <bpmndi:BPMNShape id="{nid(k)}_di" bpmnElement="{nid(k)}"{extra}><dc:Bounds x="{n["cx"] - n["hw"]:.0f}" y="{n["cy"] - n["hh"]:.0f}" width="{2 * n["hw"]:.0f}" height="{2 * n["hh"]:.0f}" /></bpmndi:BPMNShape>')
    for i, f in enumerate(p["flows"]):
        pts = route(p, tops, pos, f)
        wps = "".join(f'<di:waypoint x="{a:.0f}" y="{b:.0f}" />' for a, b in pts)
        x.append(f'    <bpmndi:BPMNEdge id="{fid(i)}_di" bpmnElement="{fid(i)}">{wps}</bpmndi:BPMNEdge>')
    x.append('  </bpmndi:BPMNPlane></bpmndi:BPMNDiagram>')
    x.append('</bpmn:definitions>')
    return "\n".join(x) + "\n"


# ---------------------------------------------------------------- Mermaid
def build_mermaid(p):
    q = lambda s: s.replace('"', "'")
    m = ["flowchart LR"]
    for lid, name in p["lanes"]:
        m.append(f'  subgraph {lid}["{q(name)}"]')
        m.append("    direction LR")
        for n in p["nodes"]:
            if n[2] != lid:
                continue
            lab = q(n[5])
            shape = {"task": f'["{lab}"]', "xor": f'{{"{lab}"}}', "end": f'((("{lab}")))'}.get(n[1], f'(("{lab}"))')
            m.append(f"    {n[0]}_{lid}{shape}")
        m.append("  end")
    ref = {n[0]: f"{n[0]}_{n[2]}" for n in p["nodes"]}
    for f in p["flows"]:
        lab = f"|{q(f[2])}|" if f[2] else ""
        m.append(f"  {ref[f[0]]} -->{lab} {ref[f[1]]}")
    return "\n".join(m)


# ---------------------------------------------------------------- overview picture
def overview_svg():
    box = lambda x, y, t, s, hi=False: (
        f'<rect x="{x}" y="{y}" width="170" height="74" rx="12" style="fill:{"var(--gate,#ffd84a)" if hi else "var(--card,#ffffff)"}" stroke="currentColor" stroke-width="1.5"/>'
        f'<text x="{x + 14}" y="{y + 30}" font-size="15" font-weight="700" fill="{"#14211c" if hi else "currentColor"}">{esc(t)}</text>'
        f'<text x="{x + 14}" y="{y + 52}" font-size="12" fill="{"#14211c" if hi else "currentColor"}">{esc(s)}</text>')
    lab = lambda x, y, t, a="middle": f'<text x="{x}" y="{y}" font-size="12" text-anchor="{a}" fill="currentColor" font-style="italic">{esc(t)}</text>'
    pl = lambda pts: f'<polyline points="{pts}" fill="none" stroke="currentColor" stroke-width="1.6" marker-end="url(#arr-ov)"/>'
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 340" role="img" aria-label="How the five SOPs connect: owner and partner homes become Ready inventory, signed companies request homes, stays generate rent, and rent flows back as owner payouts and partner commission." font-family="Inter, system-ui, sans-serif">'
            '<defs><marker id="arr-ov" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"/></marker></defs>'
            + box(10, 40, "Owner homes", "SOP 1 · Keerthan")
            + box(10, 200, "Partner homes", "SOP 2 · Keerthan")
            + box(250, 120, "Ready homes", "PMS + portal · Harshita")
            + box(490, 10, "Signed companies", "SOP 3 · Hitanshu")
            + box(490, 150, "Corporate stays", "SOP 4 · 48h move-in", hi=True)
            + box(720, 150, "Money cycle", "SOP 5 · Shruti")
            + pl("180,77 215,77 215,157 245,157") + pl("180,237 215,237 215,157 245,157")
            + lab(110, 175, "set up and list")
            + pl("420,157 455,157 455,187 485,187") + lab(453, 140, "allocate")
            + pl("575,84 575,145") + lab(582, 120, "request a home", "start")
            + pl("660,187 715,187") + lab(688, 178, "rent")
            + pl("805,224 805,312 95,312 95,279") + lab(450, 330, "owner payouts on the 10th, partner commission")
            + "</svg>")


# ---------------------------------------------------------------- tiny markdown to HTML
def inline(s):
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)\*(?!\w)", r"<em>\1</em>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return s.replace("(proposed)", '<span class="prop">proposed</span>')


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:40]


def md_to_html(md, figures):
    out, lines, i, para = [], md.split("\n"), 0, []

    def flush():
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para.clear()
    while i < len(lines):
        ln = lines[i]
        m = re.match(r"<!-- mermaid:(p\d):start -->", ln)
        if m:
            flush()
            out.append(figures[m.group(1)])
            while not lines[i].startswith(f"<!-- mermaid:{m.group(1)}:end"):
                i += 1
            i += 1
            continue
        if ln.startswith("# "):
            flush(); i += 1; continue
        if ln.startswith("## "):
            flush(); t = ln[3:]
            out.append(f'</section><section class="band" id="{slug(t)}"><h2>{inline(t)}</h2>')
        elif ln.strip() == "---":
            flush()
        elif ln.startswith("|"):
            flush(); rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            head, body = rows[0], rows[2:]
            num = lambda c: ' class="n"' if re.fullmatch(r"[\d.a-z]{1,3}", c) else ""
            t = '<div class="scroll"><table class="stack"><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td{num(c)}>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(t + "</tbody></table></div>")
            continue
        elif re.match(r"\s*(- |\d+\. )", ln):
            flush(); ordered = bool(re.match(r"\d+\. ", ln)); tag = "ol" if ordered else "ul"
            items = []
            while i < len(lines) and re.match(r"\s*(- |\d+\. )", lines[i]):
                l2 = lines[i]
                txt = re.sub(r"^\s*(- |\d+\. )", "", l2)
                if l2.startswith("  ") and items:
                    items[-1][1].append(txt)
                else:
                    items.append([txt, []])
                i += 1
            li = "".join(f"<li>{inline(a)}" + (f"<ul>{''.join(f'<li>{inline(s)}</li>' for s in b)}</ul>" if b else "") + "</li>" for a, b in items)
            out.append(f"<{tag}>{li}</{tag}>")
            continue
        elif ln.strip() == "" or ln.startswith("<!--"):
            flush()
        else:
            para.append(ln.strip())
        i += 1
    flush()
    return "\n".join(out)


# ---------------------------------------------------------------- page
def build_page(md, svgs, bpmns, mermaids):
    figs = {}
    for p in PROCESSES:
        k = p["id"]
        figs[k] = (f'<figure class="proc"><div class="scroll diag">{svgs[k]}</div>'
                   f'<figcaption>{esc(p["title"])}. Swimlanes show who does each step; yellow diamonds are decisions. Scroll sideways on small screens.'
                   f'<span class="copies"><button type="button" data-copy="bpmn-{k}">Copy BPMN XML</button>'
                   f'<button type="button" data-copy="mmd-{k}">Copy Mermaid</button></span></figcaption></figure>'
                   f'<script type="text/plain" id="bpmn-{k}">{esc(bpmns[k])}</script>'
                   f'<script type="text/plain" id="mmd-{k}">{esc(mermaids[k])}</script>')
    body = md_to_html(md, figs)
    nav = [("house-rules", "Rules"), ("approval-matrix", "Approvals"), ("monthly-calendar", "Calendar"),
           ("sop-1-owner-home-to-live-flexi-home", "SOP 1 Owner homes"), ("sop-2-partner-serviced-apartment-homes", "SOP 2 Partners"),
           ("sop-3-corporate-sales-lead-to-live-company", "SOP 3 Sales"), ("sop-4-corporate-stay-request-to-move-out", "SOP 4 Stays"),
           ("sop-5-monthly-money-cycle", "SOP 5 Money"), ("home-standard-spec", "Home spec"), ("0-to-1-the-first-4-weeks", "First 4 weeks"),
           ("open-decisions", "Open decisions")]
    navh = "".join(f'<a href="#{a}">{b}</a>' for a, b in nav)
    tpl = (ROOT / "tools" / "page.html").read_text()
    return tpl.replace("{{OVERVIEW}}", overview_svg()).replace("{{NAV}}", navh).replace("{{BODY}}", body)


def main():
    md_path = ROOT / "alta-living-sops.md"
    md = md_path.read_text()
    (ROOT / "bpmn").mkdir(exist_ok=True)
    (ROOT / "diagrams").mkdir(exist_ok=True)
    (ROOT / "docs").mkdir(exist_ok=True)
    svgs, bpmns, mermaids = {}, {}, {}
    for p in PROCESSES:
        k = p["id"]
        svgs[k], bpmns[k], mermaids[k] = build_svg(p), build_bpmn(p), build_mermaid(p)
        (ROOT / "bpmn" / f"{p['file']}.bpmn").write_text(bpmns[k])
        (ROOT / "diagrams" / f"{p['file']}.svg").write_text(svgs[k])
        md = re.sub(rf"<!-- mermaid:{k}:start -->.*?<!-- mermaid:{k}:end -->",
                    lambda _m: f"<!-- mermaid:{k}:start -->\n```mermaid\n{mermaids[k]}\n```\n<!-- mermaid:{k}:end -->",
                    md, flags=re.S)
    md_path.write_text(md)
    (ROOT / "docs" / "index.html").write_text(build_page(md, svgs, bpmns, mermaids))
    print("built", len(PROCESSES), "processes")


if __name__ == "__main__":
    main()
