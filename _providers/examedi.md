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
- description: Live authenticated application backend for Examedi's consumer apps (Django REST Framework). Requires authorization; no public developer documentation or OpenAPI definition is published. Discovered via
  name: Examedi Application API
  slug: examedi-application-api
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.examedi.com/rss/
- group: auth
  href: https://artifacts.apis.io/examedi/security/examedi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/examedi-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/examedi/llms/examedi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/examedi-llms.txt
- group: company
  title: ''
  type: Website
  url: https://examedi.com
created: '2026-07-17'
description: Examedi is a Latin American healthtech company providing at-home medical and laboratory testing. Patients book online and a healthcare professional visits their home to collect samples (blood, urine, PCR and more), with results delivered digitally through the company's app and website. Examedi operates in Chile (examedi.cl) and Mexico (examedi.mx) and runs a live authenticated application backend at api.examedi.com. The company is backed by General Catalyst. No public developer program, API documentation, or OpenAPI definition is published at this time; this profile records the company's identity and discovered surfaces for the API Evangelist network.
image: https://examedi.com/images/apple-touch-icon.png
layout: provider
modified: '2026-10-06'
name: Examedi
nav: Providers
network: true
overview: Examedi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Health Tech, and Diagnostics.
random_paper: 13
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 7.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.64
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/examedi/examedi-2026-07-25T213839.png
security:
- kind: domain-security
  name: Examedi Domain Security
  slug: examedi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: examedi
tags:
- Company
- Health
- Healthcare
- Health Tech
- Diagnostics
- Laboratory
- Medical Testing
- At-Home Care
- Latin America
website: https://examedi.com
---
