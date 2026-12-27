---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/syrup/security/syrup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syrup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://syrup.tech/
created: '2026-07-17'
description: Syrup (Syrup Tech) is an AI-powered inventory optimization and demand-forecasting platform for retail and apparel brands. Its machine-learning decision-support engine combines transactional, marketing, and inventory data with external signals such as social trends and weather to recommend how brands produce, buy, and allocate inventory across omnichannel commerce, reducing stockouts and overproduction. Founded in 2021 by James Theuerkauf and Ferdinand Stockmann, Syrup raised a $17.5M Series A led by Accel and was acquired by Anaplan in September 2025; syrup.tech now redirects to anaplan.com. Syrup exposes no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/syrup.png
layout: provider
modified: '2026-07-21'
name: Syrup
nav: Providers
network: true
overview: Syrup is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Retail, Inventory, and Demand Forecasting.
random_paper: 19
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.17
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
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/syrup/syrup-2026-09-02T161643.png
security:
- kind: domain-security
  name: Syrup Domain Security
  slug: syrup-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: syrup
tags:
- Company
- Artificial Intelligence
- Retail
- Inventory
- Demand Forecasting
- Machine Learning
- Apparel
- Supply Chain
- E-Commerce
website: https://syrup.tech/
---
