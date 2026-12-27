---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.8
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Create new patients, update and synchronize patient demographics and medical history, and upload patient documents into Denticon. Access is partner approved and scoped by practice group (PGID) and off
  name: Denticon Patient API
  provenance: modeled
  slug: denticon-patient-api
- description: Read appointments on the schedule, query open scheduling availability, and book, confirm, reschedule, or cancel appointments to increase chair utilization. Appointment status writebacks update Dentico
  name: Denticon Appointments API
  provenance: modeled
  slug: denticon-appointments-api
- description: Retrieve insurance eligibility and claims data and post writebacks that automate insurance verification and revenue cycle workflows. Part of the July 2024 Revenue Cycle Management API set. Endpoints m
  name: Denticon Revenue Cycle Management API
  provenance: modeled
  slug: denticon-revenue-cycle-management-api
- description: Access patient ledger, account balance, and transaction data for analytics, patient billing, and payment reconciliation, with ledger writebacks into Denticon. Endpoints modeled from the published Fina
  name: Denticon Financial Ledger API
  provenance: modeled
  slug: denticon-financial-ledger-api
- description: Read clinical data including medical history, treatment plans, and clinical notes, and write back updates to patient medical history and documents. Part of the Clinical Tools API set. Endpoints modele
  name: Denticon Clinical API
  provenance: modeled
  slug: denticon-clinical-api
- description: Retrieve practice configuration - office locations (OIDs), providers, and setup data - so that every query can be scoped to the correct location in Denticon's multi-location single-database model. Cor
  name: Denticon Practice API
  provenance: modeled
  slug: denticon-practice-api
- description: Event-driven architecture that pushes synchronized patient and appointment updates to partner-registered webhook endpoints when records are created, modified, or cancelled - removing the need for poll
  name: Denticon Events and Webhooks API
  provenance: modeled
  slug: denticon-events-webhooks-api
artifact_total: 9
common:
- group: company
  title: ''
  type: Blog
  url: https://www.planetdds.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.planetdds.com/blog/feed/
- group: auth
  href: https://artifacts.apis.io/denticon/security/denticon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/denticon-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/denticon/security/denticon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/denticon-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/planet-dds
- group: company
  title: ''
  type: Website
  url: https://www.planetdds.com/denticon/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.planetdds.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.denticon.com/Home/GettingStarted
- group: start
  title: ''
  type: SignUp
  url: https://developer.planetdds.com/
- group: company
  title: ''
  type: Partners
  url: https://www.planetdds.com/integrations/
- group: other
  href: https://artifacts.apis.io/denticon/compliance/denticon-compliance.yml
  title: ''
  type: Attestations
  url: compliance/denticon-compliance.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.planetdds.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://planetdds.com/.well-known/agent-skills/index.json
created: '2026-07-04'
description: Denticon is a cloud-based dental practice management platform built for dental service organizations (DSOs) and multi-location group practices, owned and operated by Planet DDS (which also owns Cloud 9 Ortho and Apteryx imaging). The Denticon API program - relaunched in July 2024 on a new developer portal powered by Azure API Management - exposes RESTful APIs, webhooks, and batch data extracts covering patient, appointment, financial/ledger, insurance and claims (Revenue Cycle Management), clinical, and practice/office data, with OAuth 2.0 auth, an event-driven architecture for synchronized updates, and writebacks into Denticon. API access is partner-gated - Planet DDS must approve vendors and each client practice authorizes vendor access to specific office locations (OIDs). Public documentation exists, but keys and interactive access require program enrollment, so the endpoint surface below is modeled from the published API categories rather than a downloadable OpenAPI specification.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/denticon.png
layout: provider
modified: '2026-10-06'
name: Denticon
nav: Providers
network: true
overview: 'Denticon is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Dental, Practice Management, Healthcare, DSO, and Electronic Health Records.


  Denticon''s developer surface includes engineering blog, documentation, signup flow, and 10 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 12.1
      score: 5.5
      weight: 0.15
    base: 17.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.11
  coverage:
    artifact_dirs: 7
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 78.6
    operational_transparency: 0.0
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/denticon/denticon-2026-07-25T211726.png
security:
- kind: domain-security
  name: Denticon Domain Security
  slug: denticon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Denticon Trust Center
  slug: denticon-trust-center
  summary_line: HIPAA, GDPR
slug: denticon
tags:
- Dental
- Practice Management
- Healthcare
- DSO
- Electronic Health Records
- Patient Data
- Revenue Cycle Management
- Partner API
website: https://www.planetdds.com/denticon/
---
