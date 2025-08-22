# THE PROJECT BRIEF #

real-estate-investment-finder

# Project Name #

# Product Description / Presentation #


real-estate-investment-finder

YieldScout AI — Real Estate Investment Finder
Tagline: Find, underwrite, and close high alpha deals—faster and with evidence.
________________________________________
1) Product Description / Presentation
Executive Summary
YieldScout AI is an AI native investment discovery and underwriting platform for residential and commercial real estate (SFR, STR, MF, mixed use, light industrial). It orchestrates deal sourcing → comp selection → underwriting → IC memo → LOI with explainable RAG, deterministic workflows, and geospatial intelligence. Built on Next.js 14 + FastAPI + PostgreSQL/pgvector + Redis, with LangGraph for orchestration and LangChain tools, YieldScout reduces time to decision from weeks to hours while improving consistency and auditability.
Compliance note: YieldScout provides decision support, not investment, tax, legal, or appraisal advice. Users must verify calculations and comply with licensing and data use terms.
Business Outcomes
•	Deal screening throughput 5–10× with automated comping and document extraction.
•	Underwriting cycle time ↓ 80%; IC packages generated in minutes with citations.
•	Portfolio returns improved via disciplined scenario analysis and risk controls.
________________________________________
Core Capabilities
•	Multi Source Deal Sourcing: MLS/RESO (where licensed), brokerage feeds, off market uploads, CSV imports, and scraping adapters (policy gated).
•	Explainable AVM & Rent Estimator: Hybrid AVM with comp RAG; rent comps (LTR/STR) with seasonality; confidence bands and adjustments.
•	Underwriting Workbench: Cap rate, DSCR, IRR, cash on cash, CoC breakeven; loan scenarios (LTV, interest only, bridge, DSCR loans); taxes/insurance/utilities; rehab/CapEx & ARV modeling.
•	Document Intelligence: Parse T 12, rent rolls, OMs, inspection reports; extract KPIs and anomalies with line level citations.
•	Geospatial & Risk Layers: PostGIS map search, polygon draw, school/transit, walkability, FEMA flood, wildfire, heat risk, crime indices, zoning overlays.
•	Short Term Rental Mode: Dynamic pricing integrations, STR regulations library, occupancy forecasting.
•	IC Memo & LOI Generator: Investment committee memo (thesis, comps, risks, scenarios) + export to PDF/Notion; LOI draft with editable terms.
•	Investor CRM & Pipeline: Saved searches, alerts, team notes, tasks, data rooms, diligence checklists, vendor marketplace.
________________________________________
Functional Modules (User Journeys)
1.	Targeting → choose markets, asset classes, yield targets; set compliance guardrails.
2.	Source & Screen → ingest listings/off market; filter by DSCR/CoC; AI highlights and red flags.
3.	Comp & Value → select comps; run AVM/rent models; view adjustments and confidence.
4.	Underwrite → debt/equity structure; expenses; CapEx; Monte Carlo + sensitivity (rates, rent, vacancy, exit cap).
5.	Decide & Act → generate IC memo; draft LOI; schedule tours; open diligence checklist; assign tasks.
6.	Track & Optimize → portfolio view; variance vs. pro forma; refinance/sell signals.
________________________________________
Non Functional Requirements
•	Performance: p95 API < 300ms (cache hits); map/search TTFB < 500ms; streaming steps for long jobs.
•	Scale: 10k+ concurrent analysts; millions of properties/comps.
•	Reliability: 99.9% uptime; graceful degradation to cached AVM/search.
•	Security: SOC2/SOC1, GDPR/CCPA; PII tokenization; granular RBAC with row level security.
•	Accessibility: WCAG 2.1 AA; keyboard first; reduced motion mode.
________________________________________
Frontend (Next.js 14 + React 18 + TypeScript + Tailwind)
•	Screens
o	Deal Map & Filters: polygon draw, layers (schools, climate, crime, zoning), affordability sliders, target DSCR/CoC.
o	Comp Studio: auto selected comps with adjustments table, confidence band, evidence hovercards.
o	Underwriting Workbench: inputs for debt, expenses, CapEx; outputs (IRR/DSCR/CoC); waterfall and Monte Carlo charts; scenario save/compare.
o	Docs & Data: T 12/rent roll parser results with line citations.
o	IC Memo Builder: one click memo with editable sections, risks, mitigations, charts.
o	Pipeline & Tasks: Kanban for diligence; alerts; team notes.
•	UX: WebSockets for streaming updates; autosave; diff/compare of scenarios; dark/light themes.
•	State: React Query for server cache; Zustand/Context for UI; optimistic updates with rollback.
________________________________________
Backend (FastAPI + Python 3.11 + Async SQLAlchemy 2.0)
•	Auth: JWT (access/refresh), optional SSO (SAML/OIDC), MFA; org/team/role scopes with RLS.
•	Services: sourcing, comps, valuations, rent models, underwriting, documents, scenarios, memos, alerts, tasks, portfolios.
•	Geospatial: Postgres with optional PostGIS; isochrones via adapter; tiled layers.
•	Integrations: MLS/RESO (licensed), property/tax assessors, payments (Stripe/Adyen for vendors), e sign (DocuSign/Adobe), storage (S3/GCS), mapping (Mapbox/Google), STR pricing providers.
•	Workers: Redis queues for ingestion, embedding, parsing, simulations; rate limiting and backoff.
•	Observability: OpenTelemetry traces, Prometheus metrics, structured logs, cost ledger.
________________________________________
AI Orchestration & Retrieval
•	Framework Choice: LangGraph for deterministic pipelines (ingest → comp → underwrite → memo → LOI) with retries/timeouts; LangChain tools and retrievers; RAG over property docs and market reports.
•	Models: GPT 4 family for drafting/analysis; Claude for long context reasoning and safety review.
•	RAG Sources: T 12, rent rolls, OMs, public records, market reports, STR regs; citations mandatory.
•	Guardrails: cite or refuse, fair housing/housing ad restriction filters, licensing/policy packs, uncertainty bands, human reviewer gates for public or investor facing text.
________________________________________
Data Model (selected)
•	users, organizations, teams, roles
•	properties(id, address, geo_point, attrs_json, status, vector)
•	comps(property_id, comp_id, distance_m, adjustments_json, similarity, evidence)
•	valuations(property_id, avm_price, band_low/high, confidence, method)
•	rents(property_id, ltr_estimate, str_estimate, seasonality_json)
•	documents(property_id, type[t12/rent_roll/om/inspection], url, vector, meta)
•	underwrites(property_id, inputs_json, outputs_json, assumptions_json)
•	scenarios(underwrite_id, name, params_json, metrics_json)
•	memos(property_id, version, pdf_url, sections_json, citations_json)
•	lois(property_id, terms_json, pdf_url, status)
•	alerts(user_id, query_json, last_sent)
________________________________________
API Surface (sample)
REST
•	GET /properties/search (geo + filters)
•	POST /properties/{id}/comps → comps + adjustments + confidence
•	POST /properties/{id}/underwrite → metrics (IRR/DSCR/CoC) + charts
•	POST /documents/ingest → parse T 12/rent roll → structured KPIs
•	POST /memos/{id} → IC memo draft (with citations)
•	POST /loi/{id} → LOI draft
•	POST /alerts → save search; GET /alerts
WebSockets
•	/ws/run/{property_id} → pipeline progress and streaming insights
________________________________________
Security, Privacy & Compliance
•	Licensing & Data Use: MLS/RESO access only with agreements; attribution and term enforcement.
•	PII & Payments: tokenization; least privilege; full audit trails.
•	Fair Housing & Ad Rules: remove discriminatory filters/phrases; bias checks on generated text.
•	Governance: retention schedules; data residency options; DPIAs as needed.
________________________________________
Deployment & Scaling
•	Frontend: Vercel (ISR, edge cache).
•	Backend: Render autoscaling; workers for ingestion/embedding/simulations.
•	DB: Postgres + pgvector (and optional PostGIS); PITR; nightly backups.
•	Cache/Queue: Redis for sessions, rate limits, job queues.
Env Vars (excerpt)
OPENAI_API_KEY=
ANTHROPIC_API_KEY=
DATABASE_URL=
REDIS_URL=
JWT_SECRET=
STORAGE_BUCKET=
SMTP_URL=
MAPS_API_KEY=
RESO_CLIENT_ID= / RESO_CLIENT_SECRET=
PAYMENTS_PROVIDER_KEY=
ALLOWED_ORIGINS=
________________________________________
Success Metrics
•	Screening to IC memo < 30 minutes median per deal.
•	Comp confidence within ±5–8% of verified sale price (market dependent).
•	Portfolio level variance reporting within ±2% of pro forma monthly.
•	Uptime 99.9%; Lighthouse ≥ 95; test coverage >90%.
________________________________________
2) Framework Choice (Why LangGraph + LangChain + RAG)
•	LangGraph: deterministic, inspectable state machines for high stakes underwriting flows with retries and timeouts.
•	LangChain: mature loaders/retrievers/parsers for documents and vector search.
•	RAG: ensures valuations, comps, and memos are grounded in uploaded docs and market evidence with citations.
________________________________________
3) Dev Team Brief
Goals
Ship a Fortune 500 ready investment finder that automates sourcing, comping, underwriting, and memo/LOI generation with explainability and compliance.
Deliverables
1.	Next.js 14 frontend (Deal Map, Comp Studio, Underwriting Workbench, IC Memo, Pipeline/Tasks).
2.	FastAPI backend (auth, sourcing, comps/AVM, underwriting, docs, memos/LOI) with WebSockets.
3.	Postgres schema with pgvector (+ PostGIS optional); Redis queues.
4.	LangGraph pipelines + LangChain retrievers; RAG + guardrails.
5.	Integrations: MLS/RESO, storage, mapping, payments, e sign, STR pricing.
6.	CI/CD, tests (unit/integration/e2e), OpenAPI docs; Vercel + Render deploy configs.
Milestones
•	M1 (Weeks 1–2): Repos, auth, map + search MVP, property ingest, media/docs upload.
•	M2 (Weeks 3–4): Comp/AVM v1, rent models, underwriting workbench, alerts.
•	M3 (Weeks 5–6): Doc intelligence (T 12/rent rolls), IC memo + LOI, STR mode.
•	M4 (Weeks 7–8): Hardening, load tests, compliance review, GA.
Definition of Done
•	All generated outputs include citations + uncertainty bands; reviewer sign off where required.
•	API documented; tests >90%; p95 < 2s; audit logs proven.
•	A11y (WCAG 2.1 AA) and performance (Lighthouse ≥ 95) pass.
Coding Standards
•	Ruff/Black/mypy; eslint/prettier; pre commit; conventional commits; feature flags for risky changes.
Repo Structure
/apps
  /web (Next.js 14)
  /api (FastAPI)
/packages
  /ui (tailwind components)
  /workflows (LangGraph graphs)
  /retrievers (LangChain tools)
  /lib (shared clients/types)
/infra (IaC, deploy configs)
/tests (backend, frontend, e2e)
________________________________________
Critical Prompts for Claude (Real Estate Investment)
Prompt 1 — Project Setup & Architecture
"Create the complete project structure and architecture for YieldScout AI. Set up Next.js 14 + TypeScript + Tailwind, FastAPI with async SQLAlchemy + JWT/SSO/MFA, PostgreSQL with pgvector (and optional PostGIS), Redis, deploy configs for Vercel (frontend) and Render (backend), CI workflows, env templates, and scaffolding for LangGraph pipelines with LangChain tools and a comps/market RAG layer."
Prompt 2 — Core Backend Implementation
"Implement the FastAPI backend: properties/comps/valuations/rents/underwrites/scenarios/memos/lois/documents/alerts models; geo search (polygon/lasso); embeddings into pgvector; hybrid retrieval (BM25 + dense); AVM + rent + underwriting endpoints with evidence and uncertainty bands; JWT + RBAC + RLS; WebSockets for pipeline progress; logging/OTel; audit trails; integrations for RESO/MLS, STR pricing, maps, storage, e sign, and payments."
Prompt 3 — Frontend Components & UI
"Build the Next.js UI: Deal Map & Filters, Comp Studio with adjustments, Underwriting Workbench (IRR/DSCR/CoC, Monte Carlo, scenarios), Docs parser views with citations, IC Memo builder, Pipeline/Tasks. Ensure dark/light themes and WCAG 2.1 AA compliance."
Prompt 4 — AI Integration & Features
"Wire LangGraph pipelines (ingest → comp → underwrite → memo → LOI) with LangChain retrievers over T 12/rent rolls/OMs and market reports. Enforce cite or refuse, fair housing filters, policy packs, uncertainty bands, STR mode with dynamic pricing, and reviewer gates for investor facing content."
Prompt 5 — Deployment & Optimization
"Prepare for production: Vercel + Render configs, pgvector/PostGIS tuning, Redis rate limits/queues, Playwright e2e tests, load/cost tests, OpenAPI docs, monitoring/alerts (Prometheus/Grafana), backups/PITR, a11y/perf audits, and SLO dashboards for p95 latency and investment KPIs (screen to IC time, variance vs. pro forma, comp accuracy)."
________________________________________
Roadmap (90 Days)
•	Day 30: Map/search GA, comps/AVM v1, underwriting workbench v1, alerts.
•	Day 60: Doc intelligence, IC memo + LOI, STR mode, team pipelines.
•	Day 90: Enterprise SSO/SAML, multi region policy packs, bulk portfolio ingest, lender marketplace.
________________________________________
One Slide Pitch
What: An AI native platform that discovers, underwrites, and advances the best deals—backed by evidence.
Why it wins: Deterministic workflows + geospatial intelligence + RAG grounded comps and documents.
Who: Investors, funds, wholesalers, brokerages, and proptech operators.
CTA: “Point YieldScout at a market. Get bankable deals today.”





FOLLOW THIS 8 STEP PLAN TO PREPARE THE INFRASTRUCTURE
-----------------------------------------------------

# 🚀 Claude Fullstack Repo Prep – Optimized 8 Step Plan

  
The goal: build an extensive frontend + backend scaffold so Claude Code only has to finish ~20% of the work.  
Each step must be **completed ** before advancing  (this is important).
IMPORTANT: YOU ARE BUILDING ONLY THE INFRASTRUCTURE OF THE APPLICATION NOT THE APPLICATION ITSELF !!!. FOLLOW THE STEPS IN NUMERICAL ORDER !!! starting from step 1.
You are doing the groundwork for the application, including setting up the folder structure, configuration files, and any necessary boilerplate code.
IMPORTANT: the checklist in each step has to be checked off 100% before moving to the next step. And always provide comments to your code blocks so that even a non-tech person can understand what you have done.

---

## STEP 1 — Build the Rich Infrastructure
Create a **deep scaffold** for both frontend and backend so Claude code can recognize the architecture immediately.

- Build a **frontend app shell** with routing, placeholder pages, components, and styling setup.  
- Build a **backend app shell** with API structure, health endpoint, and config in place.  
- Include `REPO_MAP.md`, `API_SPEC.md`, and a draft `CLAUDE.md` in the `docs/` folder.  (create the docs folder if it does not  already exist)
- Add **TODO markers and folder-level `_INSTRUCTIONS.md`** files so Claude knows exactly where to add logic.

**Deliverables**
- Frontend app shell with routing, placeholder pages, components, and styling setup  
- Backend app shell with API structure, health endpoint, and config  
- `docs/REPO_MAP.md`, `docs/API_SPEC.md` (stub), and draft `docs/CLAUDE.md`  
- TODO markers + folder-level `_INSTRUCTIONS.md` files  

**Checklist**
- [ ] Frontend scaffold built  
- [ ] Backend scaffold built 
- [ ] Docs folder created with drafts (`REPO_MAP.md`, `API_SPEC.md`, `CLAUDE.md`)  
- [ ] TODO markers and `_INSTRUCTIONS.md` stubs in place  

---

## STEP 2 — Enrich the Scaffold
If the repo looks shallow, enrich it so Claude needs fewer leaps of imagination.  

Add:
- Sample frontend routes and components (`/`, `/about`, `/dashboard`)  
- Domain model stubs and types/interfaces  
- Mock data + fixtures for UI flows  
- README files with quick run instructions for both frontend and backend  
- Instructions embedded in folders (e.g. `CLAUDE_TASK: …`)

**Deliverables**
- Sample routes and pages (`/`, `/about`, `/dashboard`)  
- Domain model stubs and type definitions  
- Mock data and fixtures for UI flows  
- README files for frontend and backend with run instructions  
- Folder-level instructions (`_INSTRUCTIONS.md`)  

**Checklist**
- [ ] At least 2–3 sample routes/pages exist  
- [ ] Domain types/interfaces stubbed out  
- [ ] Mock data + fixtures included  
- [ ] README_FRONTEND.md and README_BACKEND.md added  
- [ ] Each folder has `_INSTRUCTIONS.md` where relevant 

---

## STEP 3 — Audit for Alignment
Check that the scaffold actually matches the product brief, tech specs, and UX /UI goals.
Add additional UI/UX elements (if needed) to make the application visually appealing (and update the design requirements after that)

- Do navigation and pages reflect the product’s main flows?  
- Do API endpoints match the UI needs?  
- Is the chosen tech stack consistent (no unused or conflicting libraries)?  
- Is the UX direction reflected (design tokens, layout, component stubs)?

**Deliverables**
- Alignment review across Product ↔ UI/UX ↔ Tech  
- Identify any missing flows, mismatched libraries, or conflicting instructions  

**Checklist**
- [ ] Navigation structure matches product journeys  
- [ ] Components/pages map to required features  
- [ ] API endpoints cover MVP needs  
- [ ] No contradictory or unused technologies  

---

## STEP 4 — Document the Architecture
Now make the docs **Claude-ready**:

- **REPO_MAP.md**: Full repo breakdown with roles of each folder  
- **API_SPEC.md**: Endpoints, payloads, error handling  
- **CLAUDE.md**: Editing rules, coding conventions, AI collaboration guidelines  

These three files are the **context backbone** Claude will use to understand the repo.

**Deliverables**
- `REPO_MAP.md`: full repo breakdown with folder purposes  
- `API_SPEC.md`: endpoints, models, error conventions  
- `CLAUDE.md`: collaboration rules, editing boundaries  

**Checklist**
- [ ] REPO_MAP.md fully describes structure  
- [ ] API_SPEC.md covers all MVP endpoints and schemas  
- [ ] CLAUDE.md includes project overview, editing rules, examples  

---

## STEP 5 — Improve the Prompt
Enhance the prompt (in `docs/PROMPT_DECLARATION.md`) with details Claude needs:

- FE/BE boundaries and data contracts  
- UX guidelines (states, accessibility, interaction patterns)  
- Performance budgets (bundle size, API latency)  
- Security constraints (auth, rate limits, PII handling)  
- Testing expectations (unit, integration, end-to-end)

**Deliverables**
- FE/BE boundaries and contracts  
- UX guidelines (states, accessibility, patterns)  
- Performance budgets (bundle size, latency targets)  
- Security constraints (auth, PII, rate limits)  
- Testing expectations  

**Checklist**
- [ ] Prompt includes FE/BE division of responsibility  
- [ ] UX principles and design tokens specified  
- [ ] Performance/security/testing requirements added  
- [ ] Prompt is concrete and actionable for Claude  

---

## STEP 6 — Expert Audit of the Prompt
Now do a **meticulous audit** of the one-page prompt declaration.

- Add Frontend Architecture, Backend Architecture, Design requirements, Core Integrations, Success Criteria, Implementation Guidelines and Security & Compliance categories from this Project Brief to the prompt declaration.
- Remove inconsistencies, duplicates, or unused technologies  
- Ensure Tech Stack → Product → Scaffold alignment (no mismatches)  
- Add UI/UX details that make the product visually appealing and usable  
- Double-check frontend and backend folders are ready  
- Confirm editing boundaries are clear (what Claude can/can’t touch)  
- Make the declaration **battle-tested and handoff-ready**

**Deliverables**
- Remove inconsistencies/duplicates  
- Ensure stack ↔ product ↔ scaffold alignment  
- Add UI/UX and accessibility details  
- Clarify file boundaries (editable vs do-not-touch)  
- Confirm prompt uses Claude-friendly syntax  

**Checklist**
- [ ] No unused or contradictory tech remains  
- [ ] UI/UX directives are product-specific and sufficient  
- [ ] Editing boundaries explicitly defined  
- [ ] Prompt syntax uses clear, imperative instructions  

---

## STEP 7 — Bird’s-Eye Repo Review
Do a quick top-level scan for missing pieces:

- All folders contain either code or `_INSTRUCTIONS.md`  
- `.env.example` files exist for both frontend and backend  
- CI/CD config is present and not trivially broken  
- Run scripts (`npm run dev`, `uvicorn …`) work end-to-end  
- No orphan TODOs without clear ownership

**Deliverables**
- Verify all core files exist  
- Confirm environment, CI, and scripts work end-to-end  

**Checklist**
- [ ] Every folder has code or `_INSTRUCTIONS.md`  
- [ ] `.env.example` present for both frontend and backend  
- [ ] CI pipeline triggers and passes basic checks  
- [ ] Dev script (`scripts/dev.sh`) runs both FE and BE  

---

## STEP 8 — Finalize CLAUDE.md
This is where Claude gets its **onboarding pack**. Make sure `CLAUDE.md` includes:

- **Project Overview**: one-paragraph purpose, stack, goals, target users  
- **Folder & File Structure**: what’s editable vs do-not-touch  
- **Coding Conventions**: style guides, naming rules, commenting expectations  
- **AI Collaboration Rules**: response format, edit rules, ambiguity handling  
- **Editing Rules**: full-file vs patches, locked files  
- **Dependencies & Setup**: frameworks, services, env vars  
- **Workflow & Tools**: how to run locally, FE/BE boundary, deployment notes  
- **Contextual Knowledge**: product quirks, domain rules, business logic caveats  
- **Examples**: good vs bad AI answer

**Deliverables**
- Project overview (purpose, stack, goals, users)  
- Folder & file structure with editable vs do-not-touch  
- Coding conventions (style, naming, commenting)  
- AI collaboration rules (response style, edit rules, ambiguity handling)  
- Dependencies and setup instructions  
- Workflow, deployment notes, contextual knowledge  
- Good vs bad answer examples  
- Fill out all the missing information in the CLAUDE.md file

**Checklist**
- [ ] Project overview section filled in  
- [ ] File boundaries clearly defined  
- [ ] Coding/style conventions included  
- [ ] AI collaboration & editing rules written  
- [ ] Dependencies & env notes covered  
- [ ] Workflow & deployment info added  
- [ ] Contextual knowledge documented  
- [ ] Good vs bad examples included  
- [ ] CLAUDE.md file does not miss any important information

---

# ✅ Outcome
When this 8-step plan is followed:
- The repo is a **rich, opinionated scaffold** (80% done).  
- Docs give Claude **clear boundaries + context**.  
- The one-page prompt is **battle-tested** and aligned.  
- Claude Code can safely and efficiently generate the missing 20%.  












