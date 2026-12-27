---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Retrieve and (with the Write API / Ascend scopes) manage patient demographics, contact details, household and responsible-party relationships, and patient status. On Dentrix Ascend this is a REST/JSON
  name: Dentrix Patients API
  provenance: modeled
  slug: dentrix-patients-api
- description: Read the schedule and book, reschedule, or cancel appointments. In the Dentrix Developer Program this maps to the commercial-only Scheduling API; on Dentrix Ascend it is a REST scheduling resource. En
  name: Dentrix Appointments & Scheduling API
  provenance: modeled
  slug: dentrix-appointments-api
- description: Look up providers, operatories, and practice/location metadata used to associate appointments, procedures, and production with the responsible dentist or hygienist. Read-oriented reference data expose
  name: Dentrix Providers API
  provenance: modeled
  slug: dentrix-providers-api
- description: Access clinical and treatment data - procedure codes (CDT), completed and planned procedures, treatment plans, and clinical notes. Surfaced through clinical table views and stored procedures on the De
  name: Dentrix Procedures & Treatment API
  provenance: modeled
  slug: dentrix-procedures-treatment-api
- description: Read insurance coverage and claim status and, on Ascend, submit claims. The Dentrix Developer Program exposes a dedicated Claims Summary API for practice-level claims reporting; Dentrix Ascend support
  name: Dentrix Insurance & Claims API
  provenance: modeled
  slug: dentrix-insurance-claims-api
- description: Access account ledgers, charges, payments, adjustments, and balances for patient and insurance financial reconciliation. Read via financial table views and stored procedures (desktop) or REST ledger r
  name: Dentrix Ledger & Billing API
  provenance: modeled
  slug: dentrix-ledger-billing-api
- description: 'Read prescription and medication history captured in the patient clinical record. Availability is subject to program category and partner agreement; exposed through clinical table views/DLL functions '
  name: Dentrix Prescriptions API
  provenance: modeled
  slug: dentrix-prescriptions-api
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/dentrix/security/dentrix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dentrix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dentrix.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/henry-schein-one
- group: docs
  title: ''
  type: Documentation
  url: https://ddp.dentrix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.henryscheinone.com/dental-solutions/api-exchange
- group: start
  title: ''
  type: SignUp
  url: https://ddp.dentrix.com/pages/faq
- group: commercial
  href: https://artifacts.apis.io/dentrix/plans/dentrix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dentrix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dentrix/rate-limits/dentrix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dentrix-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.henryscheinone.com/insights/blogs/
created: '2026-07-03'
description: 'Dentrix is a dental practice management platform from Henry Schein One, used by dental offices to manage patients, scheduling, clinical charting, treatment planning, insurance, and billing. Dentrix exposes third-party integration APIs through two distinct channels. The original Dentrix Developer Program (DDP, launched 2012) targets the on-premise Dentrix desktop application: integrations run locally against the office''s Dentrix database over password-protected ODBC connections, stored procedures, table views, and DLL functions (authenticated via a RegisterUser call) - it is NOT a public REST/cloud API, and cloud integrations require a locally installed desktop agent. The newer Dentrix Ascend API Exchange (launched July 2023) is a cloud, REST/JSON API over HTTPS secured with OAuth 2.0 on the SOC 2 Type II Dentrix Ascend platform, exposing patient, scheduling, claims, and inventory data. Both channels are partner-gated: access requires an application, a signed agreement, and
  paid developer fees. There is no public self-serve API key or published OpenAPI, so the APIs below are modeled from Henry Schein One''s public developer materials rather than an official machine-readable specification.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dentrix.png
layout: provider
modified: '2026-07-03'
name: Dentrix
nav: Providers
network: true
overview: 'Dentrix is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Dental, Practice Management, Healthcare, Dentistry, and Patient Data.


  Dentrix''s developer surface includes documentation, signup flow, engineering blog, and 6 more developer resources.'
plans:
- name: Dentrix Plans Pricing
  plan_count: 3
  slug: dentrix-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Dentrix Rate Limits
  slug: dentrix-rate-limits
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 9.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.31
  coverage:
    artifact_dirs: 7
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 62.5
    operational_transparency: 7.1
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dentrix/dentrix-2026-07-25T211726.png
security:
- kind: domain-security
  name: Dentrix Domain Security
  slug: dentrix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dentrix
tags:
- Dental
- Practice Management
- Healthcare
- Dentistry
- Patient Data
- Electronic Health Records
- Partner API
- Henry Schein One
website: https://www.dentrix.com/
---
