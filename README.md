# Alta Living: Corporate Operating Playbook

SOPs and BPMN process diagrams for running Alta Living's corporate flexi-housing business: supply (owner and partner homes), corporate sales, stays and the monthly money cycle.

**Read it:** start with `alta-living-sops.md` (GitHub shows the diagrams inline). For the full visual page, download `docs/index.html` and open it in a browser.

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
3. Commit and push.

Team: Keerthan (Founder) · Hitanshu (Sales) · Shruti (CFO) · Harshita (Developer)
