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
- group: auth
  href: https://artifacts.apis.io/prana-health/security/prana-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prana-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prana.health/
created: '2026-07-17'
description: 'Prana (prana.health) is a research-driven body-enhancement company building a system to engineer more muscle and less fat through three integrated steps: performance testing to measure a user''s biology, predictive body-composition models that adapt training and nutrition protocols in real time, and personalized enhancement medicine to accelerate results safely. The platform centers on proprietary body-modeling technology, including its MUSCLE-1 hypertrophy prediction model, and is currently offered to users through a beta program. As of this profile Prana publishes a consumer marketing and research site only and exposes no public developer API, documentation, or SDKs.'
image: https://prana.health/images/logo_big.svg
layout: provider
modified: '2026-07-20'
name: Prana Health
nav: Providers
network: true
overview: Prana Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Fitness, Longevity, and Body Composition.
random_paper: 5
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 12.1
      score: 0.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.13
  coverage:
    artifact_dirs: 3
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
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prana-health/prana-health-2026-09-02T151856.png
security:
- kind: domain-security
  name: Prana Health Domain Security
  slug: prana-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prana-health
tags:
- Company
- Health
- Fitness
- Longevity
- Body Composition
- Personalized Medicine
- Consumer Health
- Machine Learning
website: https://prana.health/
---
