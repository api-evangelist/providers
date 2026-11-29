---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.1
  scored_at: '2026-11-28'
api_count: 7
apis:
- description: REST and WebSocket endpoints for order book trading, algo orders, block trading, spread trading, and copy trading across spot, futures, options, and perpetual swap instruments.
  name: OKX Trading API
  slug: okx-trading-api
- description: Public REST and WebSocket endpoints delivering real-time and historical market data including order books, tickers, candlesticks, trades, funding rates, open interest, and trading statistics.
  name: OKX Market Data API
  slug: okx-market-data-api
- description: Private endpoints for managing trading accounts, viewing balances and positions, adjusting leverage, and configuring risk settings.
  name: OKX Account API
  slug: okx-account-api
- description: Endpoints for managing asset deposits, withdrawals, and internal transfers between trading and funding accounts.
  name: OKX Funding Account API
  slug: okx-funding-account-api
- description: Endpoints for creating and managing sub-accounts, transferring assets between sub-accounts, and viewing sub-account trading activity.
  name: OKX Sub-Account API
  slug: okx-sub-account-api
- description: Endpoints for on-chain earning, staking, simple earn, and lending products available through the OKX platform.
  name: OKX Financial Products API
  slug: okx-financial-products-api
- description: Developer APIs for OKX Web3 wallet integration, including multi-chain transaction signing, DEX aggregation across 500+ DEXs on 20+ networks, and on-chain account management.
  name: OKX Wallet API (Onchain OS)
  slug: okx-wallet-api-onchain-os
artifact_total: 12
common:
- group: auth
  href: https://artifacts.apis.io/okx/security/okx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/okx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.okx.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.okx.com/docs-v5/en/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/okx
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/okxofficial
- group: company
  title: ''
  type: Blog
  url: https://www.okx.com/learn
- group: commercial
  title: ''
  type: Pricing
  url: https://www.okx.com/fees
- group: operate
  title: ''
  type: StatusPage
  url: https://www.okx.com/status
- group: other
  title: ''
  type: X
  url: https://x.com/okx
- group: commercial
  href: https://artifacts.apis.io/okx/plans/okx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/okx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/okx/rate-limits/okx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/okx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/okx/finops/okx-finops.yml
  title: ''
  type: FinOps
  url: finops/okx-finops.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.okx.com/docs-v5/log_en/
- group: auth
  title: ''
  type: Authentication
  url: https://www.okx.com/docs-v5/en/#overview-api-key-creation
created: '2026-06-13'
description: Global cryptocurrency exchange providing a comprehensive REST and WebSocket API for spot and derivatives trading, account management, market data, funding, sub-account operations, block trading, and on-chain wallet services.
finops:
- has_sources: false
  method: generated
  name: OKX Finops
  primary_unit: ''
  service_category: ''
  slug: okx-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/okx.png
jsonld:
- class_count: 14
  name: Okx Context
  property_count: 40
  slug: okx-context
layout: provider
modified: '2026-06-13'
name: OKX
nav: Providers
network: true
overview: 'OKX is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Trading API, and 6 more. Tagged areas include Cryptocurrency, Exchange, Trading, Derivatives, and Spot Trading.


  The OKX catalog on APIs.io includes 1 JSON-LD context.


  OKX''s developer surface includes documentation, engineering blog, pricing, changelog, authentication, and 9 more developer resources.'
plans:
- name: OKX Plans Pricing
  plan_count: 6
  slug: okx-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 10
  name: OKX Rate Limits
  slug: okx-rate-limits
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 20.6
      score: 15.7
      weight: 0.15
    base: 31.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 46.0
    developer_ergonomics: 23.8
    discoverability: 69.6
    operational_transparency: 40.5
  previous_composite: 30.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/okx/okx-2026-06-20T190651.png
security:
- kind: domain-security
  name: OKX Domain Security
  slug: okx-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: okx
tags:
- Cryptocurrency
- Exchange
- Trading
- Derivatives
- Spot Trading
- Futures
- Options
- Market Data
- Web3
- Blockchain
- Wallets
website: https://www.okx.com
---
