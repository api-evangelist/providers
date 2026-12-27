---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.shelfengine.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.gocrisp.com/ — a different registrable domain (shelfengine.com -> gocrisp.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/shelf-engine/security/shelf-engine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shelf-engine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shelfengine.com/
created: '2026-07-17'
description: 'Shelf Engine was a Seattle-based technology company that used machine learning and AI-driven demand forecasting to help grocery retailers reduce food waste and optimize ordering of perishable and fresh food items. It offered a guaranteed-order model where its forecasting engine predicted demand and absorbed the risk of unsold inventory. Shelf Engine was acquired by / merged into Crisp (gocrisp.com), the retail data platform, and its independent brand is now defunct: shelfengine.com 301-redirects to gocrisp.com. No independent public API, developer portal, SDKs, or OpenAPI surface is published under the Shelf Engine brand.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shelf-engine.png
layout: provider
modified: '2026-07-21'
name: Shelf Engine
nav: Providers
network: true
overview: Shelf Engine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Grocery, Retail, Food Waste, and Demand Forecasting.
random_paper: 5
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.71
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
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shelf-engine/shelf-engine-2026-09-02T155133.png
security:
- kind: domain-security
  name: Shelf Engine Domain Security
  slug: shelf-engine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shelf-engine
tags:
- Company
- Grocery
- Retail
- Food Waste
- Demand Forecasting
- Inventory
- Supply Chain
- Artificial Intelligence
- Machine Learning
website: https://www.shelfengine.com/
---
