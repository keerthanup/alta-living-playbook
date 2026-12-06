# Alta Living: Corporate Operating Playbook

SOPs and BPMN process diagrams for running Alta Living's corporate flexi-housing business: supply (owner and partner homes), corporate sales, stays and the monthly money cycle.

**Read it:** https://keerthanup.github.io/alta-living-playbook/ (GitHub Pages, served from `docs/`). The text version with Mermaid diagrams is `alta-living-sops.md`.

## What's here

| Path | What |
|---|---|
| `alta-living-sops.md` | The playbook: rules, approvals, calendar, 5 SOPs with Mermaid diagrams, open decisions |
| `bpmn/*.bpmn` | BPMN 2.0 files. Open and edit in [bpmn.io](https://demo.bpmn.io) or Camunda Modeler |
| `diagrams/*.svg` | Swimlane images |
| `docs/index.html` | The website |
| `tools/build.py` | Rebuilds the BPMN files, images, Mermaid blocks and website from one source |

## Updating

1. Edit the text in `alta-living-sops.md`, or the process steps in `tools/build.py` (`PROCESSES`).
2. Run `python3 tools/build.py`.
3. Commit and push. The site updates in a minute or two.

Team: Keerthan (Founder) · Hitanshu (Sales) · Shruti (CFO) · Harshita (Developer) · Aditya Khurana (Growth)
