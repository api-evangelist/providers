---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Clinicasim health services platform, enabling appointment booking and patient data access.
  name: Clinicasim API
  slug: clinicasim-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/clinicasim/llms/clinicasim-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clinicasim-llms.txt
- group: other
  href: https://artifacts.apis.io/clinicasim/hosts/clinicasim-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clinicasim-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.clinicasim.com/area-paciente/login/
- group: company
  title: ''
  type: Blog
  url: https://www.clinicasim.com/blog/
- group: auth
  href: https://artifacts.apis.io/clinicasim/security/clinicasim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clinicasim-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clinicasim.com
coverage:
  checked: '2026-10-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on discovered hosts.
  evidence:
  - status: 404
    url: https://api.clinicasim.com/openapi.json
  - status: 404
    url: https://api.clinicasim.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-08'
description: Clínica SiM is a Brazilian health services provider offering in‑person and tele‑medicine consultations, diagnostic exams, dental care and subscription‑based health plans across Fortaleza, Recife and Salvador. Patients can book appointments online, access medical records, and receive virtual urgent care through its web portal and mobile apps.
image: https://www.clinicasim.com/logo.png
layout: provider
modified: '2026-10-08'
name: Clinicasim
nav: Providers
network: true
overview: 'Clinicasim is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Brazil, Telehealth, and Clinics.


  Clinicasim''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 9.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.6
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 7.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clinicasim/clinicasim-2026-11-03T124437.png
security:
- kind: domain-security
  name: Clinicasim Domain Security
  slug: clinicasim-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clinicasim
tags:
- Company
- Health
- Brazil
- Telehealth
- Clinics
website: https://www.clinicasim.com
---
