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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://godays.co
- group: auth
  href: https://artifacts.apis.io/godays/security/godays-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/godays-domain-security.yml
created: '2026-07-17'
description: GoDays is an AI-powered workforce analytics platform for enterprises that predicts and helps prevent employee burnout. It analyzes internal company data — keyboard usage behaviors, employee sentiment, interactions, performance, and feedback — to measure and forecast burnout risk, then surfaces recommendations to improve workflow, productivity, and employee wellbeing. Founded in 2021 and based in Seoul (Gangnam), South Korea, the company was co-founded by CEO Yelnur Kai and Adiar Bopov, and raised a seed round in 2024 with participation from 500 Global and Domino VC. GoDays was added to the API Evangelist network as a 500 Global portfolio company; as of this enrichment pass it publishes a marketing site only, with no public API, developer portal, or specification surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/godays.png
layout: provider
modified: '2026-07-19'
name: GoDays
nav: Providers
network: true
overview: GoDays is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workforce Analytics, People Analytics, Employee Experience, and Burnout Prevention.
random_paper: 7
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 18.8
      score: 1.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.2
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/godays/godays-2026-07-25T220008.png
security:
- kind: domain-security
  name: GoDays Domain Security
  slug: godays-domain-security
  summary_line: no transport/DNS hardening detected
slug: godays
tags:
- Company
- Workforce Analytics
- People Analytics
- Employee Experience
- Burnout Prevention
- Human Resources
- Artificial Intelligence
website: https://godays.co
---
