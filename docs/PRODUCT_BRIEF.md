# Product Brief

⚠️ IMPORTANT  
This document defines the **product’s purpose, users, and goals**.  
The infrastructure plan (`INFRASTRUCTURE_PLAN.md`) must always be aligned with this brief.

---

## 1. Product Name

## YieldScout AI — Real Estate Investment Finder  
---

## 2. Product Purpose

# real-estate-investment-finder

## 
**Tagline:** Find, underwrite, and close high alpha deals—faster and with evidence.  

---

## 1) Product Description / Presentation

### Executive Summary  
YieldScout AI is an AI native investment discovery and underwriting platform for residential and commercial real estate (SFR, STR, MF, mixed use, light industrial). It orchestrates deal sourcing → comp selection → underwriting → IC memo → LOI with explainable RAG, deterministic workflows, and geospatial intelligence. Built on **Next.js 14 + FastAPI + PostgreSQL/pgvector + Redis**, with **LangGraph** for orchestration and **LangChain** tools, YieldScout reduces time to decision from weeks to hours while improving consistency and auditability.  

⚠️ **Compliance note:** YieldScout provides decision support, not investment, tax, legal, or appraisal advice. Users must verify calculations and comply with licensing and data use terms.  

### Business Outcomes
- Deal screening throughput **5–10×** with automated comping and document extraction.  
- Underwriting cycle time **↓ 80%**; IC packages generated in minutes with citations.  
- Portfolio returns improved via disciplined scenario analysis and risk controls.  

---

### Core Capabilities
- **Multi Source Deal Sourcing:** MLS/RESO (where licensed), brokerage feeds, off market uploads, CSV imports, and scraping adapters (policy gated).  
- **Explainable AVM & Rent Estimator:** Hybrid AVM with comp RAG; rent comps (LTR/STR) with seasonality; confidence bands and adjustments.  
- **Underwriting Workbench:** Cap rate, DSCR, IRR, cash on cash, CoC breakeven; loan scenarios (LTV, interest only, bridge, DSCR loans); taxes/insurance/utilities; rehab/CapEx & ARV modeling.  
- **Document Intelligence:** Parse T12, rent rolls, OMs, inspection reports; extract KPIs and anomalies with line level citations.  
- **Geospatial & Risk Layers:** PostGIS map search, polygon draw, school/transit, walkability, FEMA flood, wildfire, heat risk, crime indices, zoning overlays.  
- **Short Term Rental Mode:** Dynamic pricing integrations, STR regulations library, occupancy forecasting.  
- **IC Memo & LOI Generator:** Investment committee memo (thesis, comps, risks, scenarios) + export to PDF/Notion; LOI draft with editable terms.  
- **Investor CRM & Pipeline:** Saved searches, alerts, team notes, tasks, data rooms, diligence checklists, vendor marketplace.  

---

### Functional Modules (User Journeys)
1. **Targeting** → choose markets, asset classes, yield targets; set compliance guardrails.  
2. **Source & Screen** → ingest listings/off market; filter by DSCR/CoC; AI highlights and red flags.  
3. **Comp & Value** → select comps; run AVM/rent models; view adjustments and confidence.  
4. **Underwrite** → debt/equity structure; expenses; CapEx; Monte Carlo + sensitivity (rates, rent, vacancy, exit cap).  
5. **Decide & Act** → generate IC memo; draft LOI; schedule tours; open diligence checklist; assign tasks.  
6. **Track & Optimize** → portfolio view; variance vs. pro forma; refinance/sell signals.  

---

### Non Functional Requirements
- **Performance:** p95 API < 300ms (cache hits); map/search TTFB < 500ms; streaming steps for long jobs.  
- **Scale:** 10k+ concurrent analysts; millions of properties/comps.  
- **Reliability:** 99.9% uptime; graceful degradation to cached AVM/search.  
- **Security:** SOC2/SOC1, GDPR/CCPA; PII tokenization; granular RBAC with row level security.  
- **Accessibility:** WCAG 2.1 AA; keyboard first; reduced motion mode.  


---

### Frontend (Next.js 14 + React 18 + TypeScript + Tailwind)

**Screens**
- **Deal Map & Filters:** polygon draw, layers (schools, climate, crime, zoning), affordability sliders, target DSCR/CoC.  
- **Comp Studio:** auto selected comps with adjustments table, confidence band, evidence hovercards.  
- **Underwriting Workbench:** inputs for debt, expenses, CapEx; outputs (IRR/DSCR/CoC); waterfall and Monte Carlo charts; scenario save/compare.  
- **Docs & Data:** T12/rent roll parser results with line citations.  
- **IC Memo Builder:** one click memo with editable sections, risks, mitigations, charts.  
- **Pipeline & Tasks:** Kanban for diligence; alerts; team notes.  

**UX**  
- WebSockets for streaming updates; autosave; diff/compare of scenarios; dark/light themes.  

**State**  
- React Query for server cache; Zustand/Context for UI; optimistic updates with rollback.  

---

### Backend (FastAPI + Python 3.11 + Async SQLAlchemy 2.0)

- **Auth:** JWT (access/refresh), optional SSO (SAML/OIDC), MFA; org/team/role scopes with RLS.  
- **Services:** sourcing, comps, valuations, rent models, underwriting, documents, scenarios, memos, alerts, tasks, portfolios.  
- **Geospatial:** Postgres with optional PostGIS; isochrones via adapter; tiled layers.  
- **Integrations:** MLS/RESO (licensed), property/tax assessors, payments (Stripe/Adyen), e-sign (DocuSign/Adobe), storage (S3/GCS), mapping (Mapbox/Google), STR pricing providers.  
- **Workers:** Redis queues for ingestion, embedding, parsing, simulations; rate limiting and backoff.  
- **Observability:** OpenTelemetry traces, Prometheus metrics, structured logs, cost ledger.  

---

### AI Orchestration & Retrieval

- **Framework Choice:** LangGraph for deterministic pipelines with retries/timeouts; LangChain tools and retrievers; RAG over property docs and market reports.  
- **Models:** GPT-4 family for drafting/analysis; Claude for long context reasoning and safety review.  
- **RAG Sources:** T12, rent rolls, OMs, public records, market reports, STR regs; **citations mandatory**.  
- **Guardrails:** cite or refuse, fair housing filters, licensing/policy packs, uncertainty bands, human reviewer gates.  

---

### Data Model (selected)

- **users, organizations, teams, roles**  
- **properties** (id, address, geo_point, attrs_json, status, vector)  
- **comps** (property_id, comp_id, distance_m, adjustments_json, similarity, evidence)  
- **valuations** (property_id, avm_price, band_low/high, confidence, method)  
- **rents** (property_id, ltr_estimate, str_estimate, seasonality_json)  
- **documents** (property_id, type[t12/rent_roll/om/inspection], url, vector, meta)  
- **underwrites** (property_id, inputs_json, outputs_json, assumptions_json)  
- **scenarios** (underwrite_id, name, params_json, metrics_json)  
- **memos** (property_id, version, pdf_url, sections_json, citations_json)  
- **lois** (property_id, terms_json, pdf_url, status)  
- **alerts** (user_id, query_json, last_sent)  

---

### API Surface (sample)

**REST**
- `GET /properties/search` (geo + filters)  
- `POST /properties/{id}/comps` → comps + adjustments + confidence  
- `POST /properties/{id}/underwrite` → metrics (IRR/DSCR/CoC) + charts  
- `POST /documents/ingest` → parse T12/rent roll → structured KPIs  
- `POST /memos/{id}` → IC memo draft (with citations)  
- `POST /loi/{id}` → LOI draft  
- `POST /alerts` → save search; `GET /alerts`  

**WebSockets**
- `/ws/run/{property_id}` → pipeline progress and streaming insights  

---

### Security, Privacy & Compliance

- **Licensing & Data Use:** MLS/RESO access only with agreements; attribution and enforcement.  
- **PII & Payments:** tokenization; least privilege; audit trails.  
- **Fair Housing Rules:** remove discriminatory filters/phrases; bias checks on generated text.  
- **Governance:** retention schedules; data residency options; DPIAs as needed.  

---

### Deployment & Scaling

- **Frontend:** Vercel (ISR, edge cache).  
- **Backend:** Render autoscaling; workers for ingestion/embedding/simulations.  
- **DB:** Postgres + pgvector (+ PostGIS optional); PITR; nightly backups.  
- **Cache/Queue:** Redis for sessions, rate limits, job queues.  

**Env Vars (excerpt)**  
```env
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

---

---

### Success Metrics

- **Deal Screening Efficiency:** Median time from screening to IC memo under **30 minutes per deal**.  
- **Comp Accuracy:** Confidence within **±5–8%** of verified sale price (market dependent).  
- **Portfolio Reporting:** Variance reporting within **±2%** of pro forma monthly targets.  
- **Reliability & Quality:**  
  - Uptime **≥ 99.9%**  
  - Lighthouse performance score **≥ 95**  
  - Automated test coverage **> 90%**  


---

### Security, Privacy & Compliance

- **Licensing & Data Use:** MLS/RESO access only with agreements; attribution and enforcement.  
- **PII & Payments:** tokenization; least privilege; audit trails.  
- **Fair Housing Rules:** remove discriminatory filters/phrases; bias checks on generated text.  
- **Governance:** retention schedules; data residency options; DPIAs as needed.  

---

---

## 2) Framework Choice (Why LangGraph + LangChain + RAG)

- **LangGraph:** deterministic, inspectable state machines for underwriting flows.  
- **LangChain:** mature loaders/retrievers/parsers.  
- **RAG:** valuations, comps, and memos grounded in docs + evidence with citations.  

---

## 3) Dev Team Brief

### Goals
Ship a Fortune 500 ready investment finder that automates sourcing, comping, underwriting, and memo/LOI generation with explainability and compliance.  

### Deliverables
1. **Next.js 14 frontend** (Deal Map, Comp Studio, Underwriting Workbench, IC Memo, Pipeline/Tasks).  
2. **FastAPI backend** (auth, sourcing, comps/AVM, underwriting, docs, memos/LOI) with WebSockets.  
3. **Postgres schema** with pgvector (+ PostGIS optional); Redis queues.  
4. **LangGraph pipelines + LangChain retrievers;** RAG + guardrails.  
5. **Integrations:** MLS/RESO, storage, mapping, payments, e-sign, STR pricing.  
6. **CI/CD, tests** (unit/integration/e2e), OpenAPI docs; Vercel + Render deploy configs.  

### Milestones
- **M1 (Weeks 1–2):** Repos, auth, map + search MVP, property ingest, media/docs upload.  
- **M2 (Weeks 3–4):** Comp/AVM v1, rent models, underwriting workbench, alerts.  
- **M3 (Weeks 5–6):** Doc intelligence, IC memo + LOI, STR mode.  
- **M4 (Weeks 7–8):** Hardening, load tests, compliance review, GA.  

### Definition of Done
- All outputs include citations + uncertainty bands; reviewer sign-off.  
- API documented; tests >90%; p95 < 2s; audit logs.  
- Accessibility (WCAG 2.1 AA) and performance (Lighthouse ≥95).  

### Coding Standards
- Ruff/Black/mypy  
- eslint/prettier  
- pre-commit hooks  
- conventional commits  
- feature flags for risky changes  

### Repo Structure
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

