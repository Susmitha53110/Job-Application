# Follow-up after Builtin JD recovery — 2026-12-18

Daily hunt stored empty Builtin descriptions, so those jobs scored 0.0 and were skipped. Company JDs were recovered and rechecked against the 8.5 gate, location, pay, age, title, and ATS rules.

## Company ATS recovered
| Company | Role | Score (b) | Result |
|---|---|---|---|
| Motive | Senior Data Engineer | 8.8 | Needs me — required Motive questions not in FORM_ANSWERS |
| Zeta Global | Senior Data Engineer | 10.0 scorer / honest skip | JD qualification requires AdTech/MarTech, identity resolution, audience, segmentation, or campaign reporting — not on resume |
| Commerce | Senior Data Engineer | 9.0 | Skip — posted pay $111,000–$138,000 starts below $120k; Workday |
| HPE | Senior Data Engineer - Data & AI | 8.5 | Needs me — Workday sign-in |
| Jackson Family Wines | Sr. Data Engineer | 10.0 scorer | Skip — posted pay $98,290–$135,000 starts below $120k; SSIS/SSDT; Jobvite. Builtin listed this as Vinlux Transport |
| Zoom | Senior Data Engineer (Online Data) | 8.4 | Skip score + Seattle |
| Wellth | Senior Data Engineer | 7.4 | Skip score |
| Unstonco | Senior Data Engineer | 8.4 | Skip score |
| Parsons | Senior Data Engineer | 7.7 | Skip clearance |
| Takeda | Data Engineer | 9.5 | Skip — Lexington/Cambridge on-site; MS + 6 years |
| FyerX | Senior Data Engineer | 9.2 | Skip — CA hybrid 4 days onsite; 7–13 years; pay max $130k |
| Magnite | Senior Data Engineer | 8.4 | Skip — NYC hybrid |
| PwC | Data Governance & Data Engineer | 9.6 | Skip — Denver / consulting governance title |
| Optum / Citi | DE / Senior DE | high | Skip — excluded companies |

## Parser
`agent/ats_hunt.py` now reads JobPosting from schema.org `@graph` scripts, so Builtin descriptions are no longer empty.
