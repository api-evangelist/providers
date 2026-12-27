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
  href: https://artifacts.apis.io/goodme/security/goodme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodme-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gumingnc.com
created: '2026-07-17'
description: 'Goodme (brand "Good me", Chinese: 古茗; legal entity Guming Holdings Limited) is one of China''s largest freshly-made tea-beverage franchise chains, founded in 2010 by Wang Yun''an and headquartered in Hangzhou, Zhejiang. It sells fruit tea, milk tea, and coffee through a franchise model concentrated in China''s lower-tier cities, and had grown to roughly 9,800 outlets nationwide by late 2024. The company listed on the Hong Kong Stock Exchange (SEHK: 1364) in February 2025, raising about US$233 million. It is a consumer-sector portfolio company of HongShan and was added to the API Evangelist network as a company profile. As a food-and-beverage retail franchise, Goodme publishes no public developer API, OpenAPI, SDK, or agent-facing surface at this time.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/goodme.png
layout: provider
modified: '2026-07-19'
name: Goodme
nav: Providers
network: true
overview: Goodme is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Food and Beverage, Bubble Tea, and Franchise.
random_paper: 35
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goodme/goodme-2026-07-25T220057.png
security:
- kind: domain-security
  name: Goodme Domain Security
  slug: goodme-domain-security
  summary_line: no transport/DNS hardening detected
slug: goodme
tags:
- Company
- Consumer
- Food and Beverage
- Bubble Tea
- Franchise
- Retail
- China
website: https://www.gumingnc.com
---
