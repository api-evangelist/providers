---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Historical market data download API providing Parquet files for Polymarket, Predict.fun, Chainlink.
  name: PMData API
  slug: pmdata-api
artifact_total: 4
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://pmdata.dev/docs
- group: commercial
  href: https://artifacts.apis.io/pmdata/plans/pmdata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pmdata-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/pmdata/authentication/pmdata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pmdata-authentication.yml
- group: other
  href: https://artifacts.apis.io/pmdata/hosts/pmdata-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pmdata-hosts.yml
- group: other
  href: https://artifacts.apis.io/pmdata/vendors/pmdata-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pmdata-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pmdata.dev/privacy
- group: auth
  href: https://artifacts.apis.io/pmdata/security/pmdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pmdata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pmdata.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://pmdata.dev/docs/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://pmdata.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pmdata.dev/terms
coverage:
  checked: '2026-12-02'
  detail: Documentation provides API details but no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://pmdata.dev/docs/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: PMData provides granular historical market data from Polymarket, Predict.fun, and Chainlink, offering tick‑level order book snapshots, trade records, and on‑chain fills in downloadable Parquet files. The platform supports backtesting and research across multiple prediction‑market ecosystems, delivering comprehensive datasets through a developer‑friendly API with free tier access and clear pricing. Users can explore datasets, compare markets, and integrate data into analytics pipelines via REST endpoints.
layout: provider
modified: '2026-12-02'
name: PMData
nav: Providers
network: true
overview: 'PMData is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Prediction-Market, Historical Data, Order Book, Trade, and Chainlink.


  PMData''s developer surface includes getting-started guide, authentication, documentation, pricing, and 7 more developer resources.'
plans:
- name: PMData Plans Pricing
  plan_count: 3
  slug: pmdata-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 20.6
      score: 19.6
      weight: 0.15
    base: 22.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PMData Authentication
  slug: pmdata-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PMData Domain Security
  slug: pmdata-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pmdata
tags:
- Prediction-Market
- Historical Data
- Order Book
- Trade
- Chainlink
- Backtesting
website: https://pmdata.dev/
---
