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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.8
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: The BitMart Spot Trading REST API provides programmatic access to spot trading on the BitMart global cryptocurrency exchange. Developers can place and manage limit, market, and algorithmic orders, que
  name: BitMart Spot Trading API
  slug: spot-trading-api
- description: The BitMart Spot WebSocket API delivers real-time streaming market data and private account updates via persistent WebSocket connections. Public channels include ticker prices, order book depth, trade
  name: BitMart Spot WebSocket API
  slug: spot-websocket-api
- description: 'The BitMart Futures Trading REST API enables trading of perpetual futures contracts on the BitMart derivatives platform. Developers can submit and cancel orders including plan orders, take-profit and '
  name: BitMart Futures Trading API
  slug: futures-trading-api
- description: The BitMart Futures WebSocket API streams real-time derivatives market data and account updates through persistent WebSocket connections. Public channels include depth snapshots and incremental update
  name: BitMart Futures WebSocket API
  slug: futures-websocket-api
- description: The BitMart Margin Trading API provides access to isolated margin trading functionality. Developers can submit leveraged buy and sell orders, manage isolated margin accounts, transfer assets between s
  name: BitMart Margin Trading API
  slug: margin-trading-api
- description: The BitMart Account and Wallet API provides programmatic access to funding account management, including wallet balance queries, deposit address retrieval, withdrawal application submission, and depos
  name: BitMart Account and Wallet API
  slug: account-wallet-api
artifact_total: 30
common:
- group: commercial
  href: https://artifacts.apis.io/bitmart/plans/bitmart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bitmart-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bitmart/rate-limits/bitmart-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bitmart-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bitmart/finops/bitmart-finops.yml
  title: ''
  type: FinOps
  url: finops/bitmart-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.bitmart.com/news
- group: company
  title: ''
  type: Website
  url: https://bitmart.com/
- group: auth
  href: https://artifacts.apis.io/bitmart/security/bitmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitmart-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://developer-pro.bitmart.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer-pro.bitmart.com/en/spot/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer-pro.bitmart.com/en/quick/
- group: build
  title: ''
  type: SDKs
  url: https://developer-pro.bitmart.com/en/quick/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitmartexchange
- group: operate
  title: ''
  type: StatusPage
  url: https://developer-pro.bitmart.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bitmart.com/about/en-US/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bitmart.com/about/en-US/privacy-policy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bitmartexchange/bitmart-skills
created: '2026-06-13'
description: BitMart is a global cryptocurrency exchange providing REST and WebSocket APIs for spot trading, perpetual futures contracts, margin trading, real-time market data, and account and withdrawal management across 6 specialized API surfaces.
features:
- description: Buy and sell 1000+ cryptocurrency pairs with limit, market, and algo orders.
  name: Spot Trading
- description: Trade perpetual futures contracts with leverage on the BitMart derivatives platform.
  name: Futures Trading
- description: Trade on isolated margin with leveraged positions using borrowed assets.
  name: Margin Trading
- description: Place algorithmic orders including TWAP-style and conditional plan orders.
  name: Algo Orders
- description: Real-time market data and account event streams for spot and futures markets.
  name: WebSocket Streams
- description: Manage deposits, withdrawals, and asset transfers between accounts.
  name: Wallet Management
- description: Create and manage sub-accounts with inter-account asset transfer support.
  name: Sub-Account Management
- description: New API users receive 30-day VIP3 trial with reduced maker/taker fees.
  name: API VIP Program
finops:
- has_sources: true
  method: generated
  name: BitMart Finops
  primary_unit: ''
  service_category: Financial Services / Trading
  slug: bitmart-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bitmart.png
integrations:
- description: Official BitMart Python SDK installable via pip install bitmart-python-sdk-api.
  name: Python SDK
- description: Official BitMart Node.js SDK installable via npm install @bitmartexchange/bitmart-node-sdk-api.
  name: Node.js SDK
- description: Official BitMart Go SDK available via go get github.com/bitmartexchange/bitmart-go-sdk-api.
  name: Go SDK
- description: Official BitMart Java SDK available via Maven dependency io.github.bitmartexchange:bitmart-java-sdk-api.
  name: Java SDK
- description: Official BitMart PHP SDK installable via composer require bitmartexchange/bitmart-php-sdk-api.
  name: PHP SDK
- description: Postman collection available for testing and exploring BitMart API endpoints.
  name: Postman Collection
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
modified: '2026-10-06'
name: BitMart
nav: Providers
network: true
overview: 'BitMart is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Exchange, Trading, Blockchain, and Finance.


  The BitMart catalog on APIs.io includes 1 JSON-LD context.


  BitMart''s developer surface includes engineering blog, developer portal, documentation, getting-started guide, and 11 more developer resources.'
plans:
- name: BitMart Plans Pricing
  plan_count: 5
  slug: bitmart-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 15
  name: BitMart Rate Limits
  slug: bitmart-rate-limits
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 20.6
      score: 13.9
      weight: 0.15
    base: 21.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 45.8
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 20.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitmart/bitmart-2026-06-20T173312.png
security:
- kind: domain-security
  name: BitMart Domain Security
  slug: bitmart-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bitmart
tags:
- Cryptocurrency
- Exchange
- Trading
- Blockchain
- Finance
- Market Data
- Futures
use_cases:
- description: Build automated trading bots using BitMart REST and WebSocket APIs.
  name: Algorithmic Trading
- description: Track and rebalance cryptocurrency portfolios programmatically.
  name: Portfolio Management
- description: Aggregate real-time price and order book data for analytics or dashboards.
  name: Market Data Aggregation
- description: Execute leveraged perpetual futures strategies with plan orders and TP/SL.
  name: Futures Strategy Execution
- description: Exploit price differences across BitMart spot, margin, and futures markets.
  name: Arbitrage Trading
website: https://bitmart.com/
---
