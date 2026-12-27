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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: REST API for spot trading on Bitget including market data, order management, account queries, wallet operations, and sub-account management.
  name: Bitget Spot Trading API
  slug: bitget-spot-trading-api
- description: REST API for USDT-M, USDC-M, and Coin-M perpetual futures contracts including market data, position management, order execution, trigger orders, and VIP fee rate queries.
  name: Bitget Futures Trading API
  slug: bitget-futures-trading-api
- description: REST API for copy trading functionality covering futures copy trade and spot copy trade, including trader order tracking and profit summary endpoints for both leaders and followers.
  name: Bitget Copy Trading API
  slug: bitget-copy-trading-api
- description: REST API for non-disclosed brokers to build independent trading platforms on top of Bitget infrastructure, including sub-account creation, API key management, commission tracking, and permission contr
  name: Bitget Broker API
  slug: bitget-broker-api
- description: Real-time WebSocket API providing public and private channels for market data (tickers, candles, order book depth, trades) and private account events (orders, positions, balances) for spot and futures
  name: Bitget WebSocket API
  slug: bitget-websocket-api
- description: REST API for Bitget Earn products including staking, savings, and other yield-generating products available on the platform.
  name: Bitget Earn API
  slug: bitget-earn-api
- description: REST API for cross and isolated margin trading on Bitget, enabling leveraged spot trading with account management, borrowing, and order execution endpoints.
  name: Bitget Margin Trading API
  slug: bitget-margin-trading-api
artifact_total: 8
common:
- group: company
  title: ''
  type: Blog
  url: https://www.bitget.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.bitget.com/
- group: auth
  href: https://artifacts.apis.io/bitget/security/bitget-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitget-domain-security.yml
- group: auth
  title: ''
  type: Authentication
  url: https://www.bitget.com/api-doc/common/intro
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.bitget.com/api-doc/common/changelog
- group: operate
  title: ''
  type: Support
  url: https://www.bitget.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bitget.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bitget.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bitget.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bitget.com/api-doc/common/intro
- group: build
  title: ''
  type: SDKs
  url: https://github.com/BitgetLimited
- group: other
  title: ''
  type: Telegram
  url: https://t.me/bitgetOpenapi
- group: other
  href: https://artifacts.apis.io/bitget/eligibility/bitget-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bitget-eligibility.yml
created: '2026-06-13'
description: Bitget is a cryptocurrency exchange and copy trading platform offering REST and WebSocket APIs for spot trading, futures (USDT-M, USDC-M, and Coin-M perpetual contracts), margin trading, copy trading, broker services, and earn products. Developers can access real-time market data, execute trades, manage accounts and sub-accounts, and integrate copy trading leader and follower workflows.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bitget.png
layout: provider
modified: '2026-10-06'
name: Bitget
nav: Providers
network: true
overview: 'Bitget is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Spot Trading API, and 6 more. Tagged areas include Cryptocurrency, Exchange, Spot Trading, Futures, and Perpetual Contracts.


  Bitget''s developer surface includes engineering blog, authentication, changelog, support, getting-started guide, and 8 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 20.6
      score: 7.4
      weight: 0.15
    base: 27.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.53
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 2.1
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 46.5
    discoverability: 78.6
    operational_transparency: 21.4
  previous_composite: 25.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitget/bitget-2026-06-20T173307.png
security:
- kind: domain-security
  name: Bitget Domain Security
  slug: bitget-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bitget
tags:
- Cryptocurrency
- Exchange
- Spot Trading
- Futures
- Perpetual Contracts
- Copy Trading
- WebSocket
- Finance
website: https://www.bitget.com/
---
