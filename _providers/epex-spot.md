---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 4
apis:
- description: 'Read-only API subscription (Day-Ahead and pan-EU Intraday API Read-only, EUR 1,040.00/month for internal usage) delivering day-ahead and intraday auction results - prices and volumes - for all market '
  name: EPEX SPOT Day-Ahead and Intraday Auction Market Data API
  slug: epex-spot-day-ahead-intraday-auction-market-data-api
- description: Read-only API subscription (Continuous API Read-only, EUR 3,360.00/month for internal usage) giving real-time access to production data - all trades and orders - on the continuous intraday market oper
  name: EPEX SPOT Continuous Intraday Market Data API
  slug: epex-spot-continuous-intraday-market-data-api
- description: Member trading API for the Multiple Auction Trading System (MATS), the platform that replaced the legacy ETS system for all EPEX SPOT auction markets. Supports submission of linear, block, scalable co
  name: EPEX SPOT MATS Auction Trading API
  slug: epex-spot-mats-auction-trading-api
- description: Member trading API for the M7 trading system that runs all EPEX SPOT continuous intraday markets. Clients exchange standardized messages with M7 over an AMQP (Advanced Message Queuing Protocol) server
  name: EPEX SPOT M7 Intraday Trading API
  slug: epex-spot-m7-intraday-trading-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/epex-spot/security/epex-spot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epex-spot-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/epex-spot
- group: company
  title: ''
  type: Website
  url: https://www.epexspot.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.epexspot.com/en/marketdataservices
- group: other
  title: ''
  type: Downloads
  url: https://www.epexspot.com/en/downloads
- group: other
  title: ''
  type: MarketResults
  url: https://www.epexspot.com/en/market-results
- group: commercial
  title: ''
  type: Pricing
  url: https://webshop.eex-group.com/epex-spot-public-market-data
- group: commercial
  href: https://artifacts.apis.io/epex-spot/plans/epex-spot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epex-spot-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.epexspot.com/en/news
created: '2026-07-11'
description: EPEX SPOT SE, the European Power Exchange, operates the organised short-term electricity markets across thirteen European countries - day-ahead and intraday auctions on the MATS trading system and continuous intraday trading on the M7 trading system. Day-ahead prices set on EPEX SPOT are the reference for much of the European power sector. EPEX SPOT exposes real machine-readable interfaces, but none of them are open self-serve APIs - trading APIs (MATS, M7) require exchange membership, and read-only market data APIs and SFTP file feeds require a paid Market Data Services subscription ordered through the EEX Group Webshop.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/epex-spot.png
layout: provider
modified: '2026-07-11'
name: EPEX SPOT
nav: Providers
network: true
overview: 'EPEX SPOT is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Day-Ahead Prices, Electricity, Energy Markets, Power Exchange, and Intraday Trading.


  EPEX SPOT''s developer surface includes documentation, pricing, engineering blog, and 6 more developer resources.'
plans:
- name: EPEX SPOT Plans Pricing
  plan_count: 10
  slug: epex-spot-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 12.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.26
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 62.5
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/epex-spot/epex-spot-2026-10-11T104238.png
security:
- kind: domain-security
  name: EPEX SPOT Domain Security
  slug: epex-spot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: epex-spot
tags:
- Day-Ahead Prices
- Electricity
- Energy Markets
- Power Exchange
- Intraday Trading
- Market Data
- Auctions
- Europe
website: https://www.epexspot.com
---
