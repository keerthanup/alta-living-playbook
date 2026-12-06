# Alta Living: Corporate Operating Playbook

Draft v0.1 · 6 Dec 2026 · Owner: Keerthan

Five processes take Alta from "every monthly guest pays for themselves" to "companies pay for their people." Each has an owner, a trigger, a finish line and a diagram. Values marked **(proposed)** are my defaults. Confirm or change them in the Open decisions list at the end.

## Team and roles

| Person | Role | Owns in this playbook |
|---|---|---|
| Keerthan | Founder | Supply (owners and partners), day-to-day ops until the ops manager joins, final approvals |
| Hitanshu | Sales Head | Corporate pipeline, proposals, discounts up to 5%, HR relationships, payment escalations |
| Shruti | CFO | Unit P&L, margin checks, agreements and billing setup, invoices, deposits, payouts, GST |
| Harshita | Developer | Corporate portal, PMS and inventory data, company accounts, request logging |
| Aditya Khurana | Growth (product manager at SAP) | Growth and LinkedIn: cost per direct booking, direct-booking offers, past-guest referrals, LinkedIn content, cohort intros that bring corporate leads to Hitanshu |
| Housekeeping team | Ops staff | Setup, cleaning twice a week, inspections, move-out checks |

## House rules

These apply to every corporate stay, whoever pays.

- **Deposit:** 1 month for stays of 1 or 2 months. 2 months for stays of 3 months or more.
- **Payment:** monthly in advance, plus the deposit before move-in.
- **Who pays:** set per company when the deal is signed.
  - *Company-pay:* the company signs with Alta. Alta invoices the company monthly with GST.
  - *Employee-pay:* the company refers. The employee signs with Alta and pays, and the company may reimburse them.
- **Move-in promise:** 48 hours when a ready Alta or partner home exists. Otherwise quote a date within 7 days.
- **Housekeeping:** twice a week for corporate guests.
- **Price:** all-in monthly rate covering bills, Wi-Fi, housekeeping and maintenance. Electricity is included up to a cap (1BHK ₹1,000 non-AC / ₹1,500 AC; 2BHK ₹1,500 / ₹2,000; 3BHK ₹2,000 / ₹3,000).
- **Partner homes:** Alta earns a commission on rent.
  - 10% base fee when the partner runs ops
  - 12.5% for premium buildings when the partner runs ops, set in negotiation with each partner
  - 22% when Alta runs ops
  - The partner runs ops only if it passes Alta's standard audit. Otherwise Alta runs ops at 22%.
- **Supply:** Alta runs ops in every Alta home. One unit at a time, converted as long-term tenants leave.

## Approval matrix

| Decision | Proposes | Checks | Approves |
|---|---|---|---|
| Corporate discount up to 5% | Hitanshu | Nobody | Hitanshu |
| Corporate discount above 5% | Hitanshu | Shruti (margin stays above target) | Keerthan |
| New owner home | Keerthan | Shruti (unit P&L forecast) | Keerthan |
| New partner provider | Keerthan | Shruti (commission and margin) | Keerthan |
| Partner runs its own ops | Keerthan | Keerthan's audit | Keerthan |
| Deposit deduction | Housekeeping (photos) | Shruti | Keerthan if above ₹5,000 **(proposed)** |
| Unit below margin target | Shruti | Keerthan | Keerthan (fix price or cost, or exit the unit) |

## Monthly calendar

| Date | What | Owner |
|---|---|---|
| 25th | Raise rent invoices for the next month | Shruti |
| 1st | Rent due from payers | Shruti |
| 5th | Pay housekeeping salaries | Shruti |
| 7th | Chase unpaid invoices. Escalate to HR | Hitanshu |
| 10th | Owner payout statements and transfers. Settle partner commissions | Shruti, Keerthan reviews |
| 19th and 26th | Rent on leased units (515 F2, NC 254) | Shruti |
| Last working day | Unit P&L, GST filing, month closed | Shruti |
| Every Monday | Pipeline review: homes ready, requests, deals | Keerthan, Hitanshu, Shruti, Harshita |

---

## SOP 1: Owner home to live flexi home

| Owner | Trigger | Done when | Target time |
|---|---|---|---|
| Keerthan | A managed long-term home frees up, or a new owner lead comes in | Home is listed as Ready in the PMS and portal, and its unit ledger is open | 15–30 days from signing |

<!-- mermaid:p1:start -->
```mermaid
flowchart LR
  subgraph owner["Owner"]
    direction LR
    t4_owner["Fund setup (~₹2L per 1BHK)"]
  end
  subgraph founder["Keerthan (Founder)"]
    direction LR
    s_founder(("Home frees up or owner lead"))
    t1_founder["Site visit, score vs home spec"]
    g1_founder{"Meets spec?"}
    e0_founder((("Decline, keep long-term")))
    t3_founder["Sign management agreement"]
    t6_founder["QA inspection with photos"]
    g3_founder{"Passes QA?"}
  end
  subgraph cfo["Shruti (CFO)"]
    direction LR
    t2_cfo["Forecast unit P&L"]
    g2_cfo{"Margin above target?"}
    e1_cfo((("Decline or renegotiate")))
    t8_cfo["Open unit ledger and payout setup"]
    e_cfo((("Home live")))
  end
  subgraph hk["Housekeeping"]
    direction LR
    t5_hk["Furnish to kit, deep clean, fit smart lock"]
  end
  subgraph dev["Harshita (Dev)"]
    direction LR
    t7_dev["List as Ready in PMS and portal"]
  end
  s_founder --> t1_founder
  t1_founder --> g1_founder
  g1_founder -->|No| e0_founder
  g1_founder -->|Yes| t2_cfo
  t2_cfo --> g2_cfo
  g2_cfo -->|No| e1_cfo
  g2_cfo -->|Yes| t3_founder
  t3_founder --> t4_owner
  t4_owner --> t5_hk
  t5_hk --> t6_founder
  t6_founder --> g3_founder
  g3_founder -->|No: fix list| t5_hk
  g3_founder -->|Yes| t7_dev
  t7_dev --> t8_cfo
  t8_cfo --> e_cfo
```
<!-- mermaid:p1:end -->

| # | Who | Step | Output |
|---|---|---|---|
| 1 | Keerthan | Visit the home and score it against the Home standard spec below | Spec score, photos |
| 2 | Keerthan | If it fails the spec, decline and keep it long-term | Reason logged |
| 3 | Shruti | Forecast unit P&L: rent, setup cost, running cost, owner return, Alta share | One-page forecast |
| 4 | Shruti | If margin is below target, decline or send it back to Keerthan to renegotiate | Go / no-go |
| 5 | Keerthan | Sign the management agreement: 3 years in renewing 11-month terms, 6-month lock-in, 30-day exit after that | Signed agreement |
| 6 | Owner | Fund setup: about ₹2L for a 1BHK, +₹50k per extra bedroom | Funds received |
| 7 | Housekeeping | Furnish to the standard kit, deep clean, fit the smart lock | Home set up |
| 8 | Keerthan | QA inspection against the checklist, with photos | Pass or fix list |
| 9 | Harshita | List as Ready in the PMS and corporate portal: photos, price, available-from date | Live listing |
| 10 | Shruti | Open the unit ledger and owner payout setup | Ledger ready |

**Track:** days from signing to Ready, setup cost against budget, spec pass rate on first inspection.

## SOP 2: Partner serviced-apartment homes

| Owner | Trigger | Done when | Target time |
|---|---|---|---|
| Keerthan | A serviced-apartment provider wants to list homes with Alta | Partner homes are in inventory tagged Partner, with a monthly audit scheduled | 2 weeks **(proposed)** |

<!-- mermaid:p2:start -->
```mermaid
flowchart LR
  subgraph partner["Partner provider"]
    direction LR
    t4_partner["Adopt Alta SOPs, clean twice a week"]
    t8_partner["Fix within 7 days"]
    e2_partner((("Second fail: delist or Alta runs ops")))
  end
  subgraph founder["Keerthan (Founder)"]
    direction LR
    s_founder(("Partner provider lead"))
    t1_founder["Visit 3 sample homes vs spec"]
    g1_founder{"Meets spec?"}
    e0_founder((("Not now, recheck in 6 months")))
    t3_founder["Sign partner agreement"]
    g2_founder{"Who runs ops?"}
    t7_founder["Monthly audit and guest feedback"]
    g3_founder{"Audit passed?"}
    e1_founder((("Stay listed")))
  end
  subgraph cfo["Shruti (CFO)"]
    direction LR
    t2_cfo["Set tier: 10% / 12.5%, check margin"]
  end
  subgraph hk["Housekeeping"]
    direction LR
    t5_hk["Add homes to Alta cleaning rota"]
  end
  subgraph dev["Harshita (Dev)"]
    direction LR
    t6_dev["Add to inventory, tag Partner"]
  end
  s_founder --> t1_founder
  t1_founder --> g1_founder
  g1_founder -->|No| e0_founder
  g1_founder -->|Yes| t2_cfo
  t2_cfo --> t3_founder
  t3_founder --> g2_founder
  g2_founder -->|Partner meets SOPs: 10% / 12.5%| t4_partner
  g2_founder -->|Alta runs ops: 22%| t5_hk
  t4_partner --> t6_dev
  t5_hk --> t6_dev
  t6_dev --> t7_founder
  t7_founder --> g3_founder
  g3_founder -->|Yes| e1_founder
  g3_founder -->|No| t8_partner
  t8_partner --> e2_partner
```
<!-- mermaid:p2:end -->

| # | Who | Step | Output |
|---|---|---|---|
| 1 | Keerthan | Visit 3 sample homes and score them against the Home standard spec | Spec scores |
| 2 | Keerthan | If they fail, say not now and recheck in 6 months | Reason logged |
| 3 | Shruti | Set the commission tier (10% base, 12.5% for premium buildings, 22% if Alta runs ops) and check margin at Alta's corporate price | Commission terms |
| 4 | Keerthan | Sign the partner agreement: commission, 48-hour availability updates, quality clauses, exit terms | Signed agreement |
| 5 | Keerthan | Decide who runs ops. The partner can if it meets Alta's SOPs (10% or 12.5%). Otherwise Alta does (22%) | Ops model and tier chosen |
| 6a | Partner | Adopt Alta's cleaning SOP (twice a week), check-in standard and issue response time | SOP sign-off |
| 6b | Housekeeping | Take the homes onto Alta's cleaning rota | Rota updated |
| 7 | Harshita | Add homes to inventory tagged Partner, with live availability | Listed |
| 8 | Keerthan | Monthly audit plus guest feedback | Audit score |
| 9 | Partner | If the audit fails, fix it within 7 days. A second failure means delisting, or Alta takes over ops | Fixed or delisted |

**Track:** partner homes available within 48 hours, audit pass rate, guest rating in partner homes against Alta homes.

## SOP 3: Corporate sales, lead to live company

| Owner | Trigger | Done when | Target time |
|---|---|---|---|
| Hitanshu | Warm lead: past guest, cohort contact, HR intro (for example Yashaswini at Bosch) | Company account is live on the portal and HR knows how to request a home | 3–6 weeks **(proposed)** |

<!-- mermaid:p3:start -->
```mermaid
flowchart LR
  subgraph hr["Company HR"]
    direction LR
    t5_hr["Review proposal"]
    g3_hr{"Accept?"}
    e1_hr((("Lost: log reason")))
    t7_hr["Sign agreement"]
  end
  subgraph sales["Hitanshu (Sales)"]
    direction LR
    s_sales(("Warm lead"))
    t1_sales["Discovery call: joiners, budget, payer, GST"]
    g1_sales{"Qualified?"}
    e0_sales((("Nurture monthly")))
    t2_sales["Send proposal and rate card"]
    g2_sales{"Discount above 5%?"}
    t9_sales["Kickoff: how to request a home"]
    e_sales((("Company live")))
  end
  subgraph cfo["Shruti (CFO)"]
    direction LR
    t3_cfo["Margin check"]
    t6_cfo["Agreement and billing setup"]
  end
  subgraph founder["Keerthan (Founder)"]
    direction LR
    t4_founder["Approve or revise"]
  end
  subgraph dev["Harshita (Dev)"]
    direction LR
    t8_dev["Company account and HR logins"]
  end
  s_sales --> t1_sales
  t1_sales --> g1_sales
  g1_sales -->|No| e0_sales
  g1_sales -->|Yes| t2_sales
  t2_sales --> g2_sales
  g2_sales -->|Yes| t3_cfo
  g2_sales -->|No| t5_hr
  t3_cfo --> t4_founder
  t4_founder --> t5_hr
  t5_hr --> g3_hr
  g3_hr -->|No| e1_hr
  g3_hr -->|Yes| t6_cfo
  t6_cfo --> t7_hr
  t7_hr --> t8_dev
  t8_dev --> t9_sales
  t9_sales --> e_sales
```
<!-- mermaid:p3:end -->

| # | Who | Step | Output |
|---|---|---|---|
| 1 | Hitanshu | Discovery call: relocating joiners a month, cities they come from, budget, who pays, GST and invoicing needs | Call notes in CRM |
| 2 | Hitanshu | Qualify. If it's not a fit, nurture monthly | Qualified / nurture |
| 3 | Hitanshu | Send the proposal: rate card, payment model, deposit rule, 48-hour / 7-day promise, twice-weekly cleaning | Proposal |
| 4 | Hitanshu | If the discount is above 5%, Shruti checks margin and Keerthan approves | Approved price |
| 5 | Company HR | Review the proposal. If it's lost, log the reason | Accept / lost |
| 6 | Shruti | Draft the agreement and set up billing for company-pay or employee-pay, with GST details | Agreement draft |
| 7 | Company HR | Sign the agreement | Signed agreement |
| 8 | Harshita | Create the company account and HR logins on the portal | Portal access |
| 9 | Hitanshu | Kickoff with HR: how to request a home, contacts, first joiners | Company live |

**Track:** leads to qualified to signed, days to sign, homes booked per company in the first 90 days. **Goal for this cycle:** 3 signed companies.

## SOP 4: Corporate stay, request to move-out

| Owner | Trigger | Done when | Target time |
|---|---|---|---|
| Keerthan (until the ops manager joins) | Employee or HR requests a home through the portal or WhatsApp | Deposit refunded, review and referral asked for, home back to Ready | Move-in within 48 hours when inventory exists |

<!-- mermaid:p4:start -->
```mermaid
flowchart LR
  subgraph guest["Employee / HR"]
    direction LR
    s_guest(("Home request"))
    t7_guest["Move in"]
  end
  subgraph dev["Harshita (portal)"]
    direction LR
    t1_dev["Log request: dates, area, payer"]
  end
  subgraph founder["Keerthan (ops)"]
    direction LR
    g1_founder{"Alta home ready in 48h?"}
    g2_founder{"Partner home ready in 48h?"}
    t2_founder["Quote move-in within 7 days"]
    t3_founder["Allocate home, confirm in writing"]
    t6_founder["Send check-in details"]
    t10_founder["Renewal check, 30 days out"]
    g4_founder{"Extend?"}
    t13_founder["Review, HR referral, home Ready"]
    e_founder((("Stay closed")))
  end
  subgraph cfo["Shruti (CFO)"]
    direction LR
    t4_cfo["Invoice 1st month + deposit"]
    g3_cfo{"Paid within 24h?"}
    e0_cfo((("Release the hold")))
    t9_cfo["Monthly invoice in advance"]
    t12_cfo["Refund deposit minus damages"]
  end
  subgraph hk["Housekeeping"]
    direction LR
    t5_hk["Pre-arrival clean, photos"]
    t8_hk["Clean twice a week, log issues"]
    t11_hk["Move-out inspection, photos"]
  end
  s_guest --> t1_dev
  t1_dev --> g1_founder
  g1_founder -->|Yes| t3_founder
  g1_founder -->|No| g2_founder
  g2_founder -->|Yes| t3_founder
  g2_founder -->|No| t2_founder
  t2_founder --> t3_founder
  t3_founder --> t4_cfo
  t4_cfo --> g3_cfo
  g3_cfo -->|No| e0_cfo
  g3_cfo -->|Yes| t5_hk
  t5_hk --> t6_founder
  t6_founder --> t7_guest
  t7_guest --> t8_hk
  t8_hk --> t9_cfo
  t9_cfo --> t10_founder
  t10_founder --> g4_founder
  g4_founder -->|Yes| t9_cfo
  g4_founder -->|No| t11_hk
  t11_hk --> t12_cfo
  t12_cfo --> t13_founder
  t13_founder --> e_founder
```
<!-- mermaid:p4:end -->

| # | Who | Step | Output |
|---|---|---|---|
| 1 | Harshita (portal) | Log the request: dates, budget, area, company, payer | Request ID |
| 2 | Keerthan | Check Alta homes ready within 48 hours. If none, check partner homes | Match |
| 3 | Keerthan | If nothing is ready, quote a move-in date within 7 days from the pipeline | Date offered |
| 4 | Keerthan | Allocate the home and confirm in writing to the guest and HR | Booking confirmed |
| 5 | Shruti | Invoice the first month plus deposit (1 month for 1–2 month stays, 2 months for 3+ month stays) to the payer | Invoice |
| 6 | Shruti | If unpaid within 24 hours, release the hold | Paid / released |
| 7 | Housekeeping | Pre-arrival clean, checklist and photos | Ready photos |
| 8 | Keerthan | Send check-in details: lock code, house guide, ID form | Check-in sent |
| 9 | Guest | Move in | Stay starts |
| 10 | Housekeeping | Clean twice a week. Log any issue the same day | Cleaning log |
| 11 | Shruti | Invoice monthly in advance | Invoice |
| 12 | Keerthan | Renewal check 30 days before the end date. If they extend, issue a new term and invoice | Extend / exit |
| 13 | Housekeeping | Move-out inspection with photos against move-in photos | Damage list |
| 14 | Shruti | Refund the deposit minus documented damages within 7 days | Refund |
| 15 | Keerthan | Ask for a review and an HR referral. Set the home back to Ready | Home Ready |

**Issue response (proposed):** urgent (no water, no power, lock failure) is acknowledged in 30 minutes and fixed in 4 hours. Everything else is fixed in 48 hours.

**Track:** request to move-in time, share of requests met within 48 hours, vacancy days between stays, extension rate, issues per stay.

## SOP 5: Monthly money cycle

| Owner | Trigger | Done when | Target time |
|---|---|---|---|
| Shruti | 25th of every month (invoice run) | Every unit has a P&L, owners and partners are paid, and GST is filed | Last working day |

<!-- mermaid:p5:start -->
```mermaid
flowchart LR
  subgraph payer["Payer (company / employee)"]
    direction LR
    t2_payer["Pay by the 1st"]
  end
  subgraph sales["Hitanshu (Sales)"]
    direction LR
    t3_sales["Escalate to HR contact"]
  end
  subgraph cfo["Shruti (CFO)"]
    direction LR
    s_cfo(("25th: invoice run"))
    t1_cfo["Raise next month's invoices"]
    g1_cfo{"Paid on time?"}
    t4_cfo["5th: pay housekeeping salaries"]
    t5_cfo["Unit P&L, ops cost 5–7% before split"]
    t8_cfo["10th: owner payouts, partner commission"]
    t10_cfo["Leased-unit rent, GST, close"]
    e_cfo((("Month closed")))
  end
  subgraph founder["Keerthan (Founder)"]
    direction LR
    t6_founder["Review statements"]
    g2_founder{"Unit below target?"}
    t7_founder["Fix plan: price, cost or exit"]
  end
  subgraph owner["Owners and partners"]
    direction LR
    t9_owner["Receive statement and payout"]
  end
  s_cfo --> t1_cfo
  t1_cfo --> t2_payer
  t2_payer --> g1_cfo
  g1_cfo -->|Yes| t4_cfo
  g1_cfo -->|No| t3_sales
  t3_sales --> t4_cfo
  t4_cfo --> t5_cfo
  t5_cfo --> t6_founder
  t6_founder --> g2_founder
  g2_founder -->|Yes| t7_founder
  g2_founder -->|No| t8_cfo
  t7_founder --> t8_cfo
  t8_cfo --> t9_owner
  t9_owner --> t10_cfo
  t10_cfo --> e_cfo
```
<!-- mermaid:p5:end -->

| # | Who | Step | Output |
|---|---|---|---|
| 1 | Shruti | 25th: raise next month's invoices for each payer (company or employee) | Invoices sent |
| 2 | Payer | Pay by the 1st | Payment |
| 3 | Hitanshu | If late, escalate to the HR contact | Payment chased |
| 4 | Shruti | 5th: pay housekeeping salaries | Salaries paid |
| 5 | Shruti | Unit P&L: revenue minus costs, with ops manager cost (5–7%) taken before the split | P&L per unit |
| 6 | Keerthan | Review statements. If a unit is below target, set a fix plan: price, cost or exit | Fix plan |
| 7 | Shruti | 10th: owner payouts with statements. Settle partner commissions | Payouts done |
| 8 | Owner / Partner | Receive the statement and payout | Statement |
| 9 | Shruti | 19th and 26th: rent on leased units. Month end: GST filing and close | Month closed |

**Rule:** every rupee lands in the Alta business account. No guest payments go to personal accounts.

**Track:** days to collect, margin per unit, monthly vs nightly margin (Shruti's Dhandha School metric), payouts on time.

---

## Home standard spec

A home has to pass this checklist before it's listed, whether it's an Alta home or a partner home.

- Newer, well-designed building. Lift if the home is above the 2nd floor
- 1BHK or 2BHK, whole home, no overcrowding
- Bed, mattress protector, 3 linen sets per bedroom, wardrobe
- Couch, TV, work desk and chair
- Fridge, washing machine, cooktop, basic kitchen kit
- Wi-Fi (100 Mbps+ **(proposed)**), power backup
- Smart lock or lockbox, with self check-in
- AC if priced as AC
- Photos of every room at setup, kept for move-out comparison

## 0 to 1: the first 4 weeks

| Week | Keerthan | Hitanshu | Shruti | Harshita | Aditya |
|---|---|---|---|---|---|
| 1 | Confirm which homes are Ready for Dec and Jan. Write the spec checklist | Build the lead list: past guests, cohort contacts, Yashaswini | Rate card and margin floor. Draft the corporate agreement | Portal v0: request form, inventory list | Lead-source tracker. Cohort intro emails (Uber, ANZ, Cisco, manufacturing) and SAP intro. LinkedIn plan |
| 2 | Visit 2 partner providers | 10 discovery calls | Invoice and deposit templates, GST answer from the CA | Company accounts and HR logins | Direct-booking offer to every 28+ night Airbnb guest. Past-guest referral ask. First LinkedIn posts. Joins 2 discovery calls |
| 3 | Sign 1 partner, 2 owner homes | 3 proposals out | Unit P&L template for every live home | Link the portal to PMS availability | First cost per direct booking by channel. Cut the worst channel, double the best |
| 4 | Run the first corporate move-in end to end | First company signed | First monthly close | First company using the portal | Growth report at the Monday review: leads, cost per direct booking, direct share |

**Goals for this cycle:** 10 flexi homes filled, 5 owner partnerships, 3 corporate partnerships.

**Growth targets (Aditya, 5–8 hours a week):**
- Cost per direct booking tracked by channel from week 2. Ceiling: Airbnb's fee on a monthly stay (about ₹6,000 on a ₹40k month, verify the actual fee)
- About 10 qualified long-stay leads a week from direct channels and LinkedIn
- Direct share of flexi bookings from about 9% to 30%+ **(proposed)**
- 5 corporate intros handed to Hitanshu (SAP plus 4 cohort companies). Hitanshu owns SAP pricing and the contract

## Open decisions

Answer these and I'll update the playbook and diagrams.

1. **Issue response times:** 30 minutes to acknowledge, 4 hours to fix urgent issues, 48 hours for the rest?
2. **Qualified company:** what's the minimum? For example, 2+ relocating joiners a quarter.
3. **Corporate rate card:** same as individuals, or a volume rate for 3+ homes?
4. **Margin target:** what floor triggers a fix plan?
5. **GST:** structure for company-pay invoices. Needs a CA.
6. **Backup:** who runs ops when Keerthan is away?
