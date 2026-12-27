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
  href: https://artifacts.apis.io/alluva/security/alluva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alluva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alluva.com
- group: start
  title: ''
  type: SignUp
  url: https://app.alluva.com/signup
- group: operate
  title: ''
  type: Support
  url: mailto:hello@alluva.com
created: '2026-07-17'
description: Alluva operates a global analyst marketplace centered on cryptocurrency and digital-asset price predictions. Users forecast the future price of assets such as Bitcoin and Ethereum across timeframes from 24 hours to six months, follow leading analysts, and earn redeemable rewards for accurate forecasts with no upfront investment. Asset pages surface detailed analysis and Buy/Hold/Sell recommendations. Alluva also packages its predictive market data for B2B customers - data providers, media houses, and financial institutions - with named clients including 500 Global, Refinitiv, Thomson Reuters, Economic Times, and Times of India. The company is a 500 Global portfolio company. No public API, developer portal, or SDK is published at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alluva.png
layout: provider
modified: '2026-07-17'
name: Alluva
nav: Providers
network: true
overview: 'Alluva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Predictions, Market Data, and Analytics.


  Alluva''s developer surface includes signup flow, support, and 2 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 20.6
      score: 1.1
      weight: 0.15
    base: 7.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.96
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alluva/alluva-2026-07-25T195725.png
security:
- kind: domain-security
  name: Alluva Domain Security
  slug: alluva-domain-security
  summary_line: TLSv1.3
slug: alluva
tags:
- Company
- Cryptocurrency
- Predictions
- Market Data
- Analytics
- Financial Data
- Blockchain
website: https://alluva.com
---
