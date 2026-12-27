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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Bearer-authenticated REST API for crypto payments: cheques, transfers, invoices, withdrawals, mass transfers, app-info, currencies and rates. Endpoints served under /api/v1/.'
  name: xRocket Pay REST API
  slug: xrocket-pay-rest-api
- description: REST API for creating/canceling market/limit orders, retrieving order books, tracking pair rates, executing trades and querying conversion rates, plus a documented WebSocket stream for real-time marke
  name: xRocket Exchange API
  slug: xrocket-exchange-api
- description: REST API (v2) to manage cheques, transfers, invoices, withdrawal links, withdrawals, mass transfers and query rates and currencies.
  name: xRocket Pay API
  slug: xrocket-pay-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/xrocket-pay-api/security/xrocket-pay-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xrocket-pay-api-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://xrocket.exchange/blog
- group: company
  title: ''
  type: Website
  url: https://xrocket.exchange
created: '2026-08-25'
description: Telegram-native centralized crypto exchange (CEX) developer program exposing a REST Exchange API for trading and market data (with a WebSocket stream) and a REST Pay API for payments, cheques, invoices, transfers and withdrawals. Bearer-token authenticated with public read endpoints and Swagger/OpenAPI contracts.
layout: provider
modified: '2026-10-06'
name: xRocket Exchange API
nav: Providers
network: true
overview: 'xRocket Exchange API is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including xRocket Exchange API, xRocket Pay API, and 1 more. Tagged areas include Cryptocurrency, Payments, Crypto payment gateway, Telegram bots, and Digital Wallet.


  xRocket Exchange API''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 19.5
      score: 3.1
      weight: 0.15
    base: 15.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.26
  coverage:
    artifact_dirs: 4
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xrocket-pay-api/xrocket-pay-api-2026-09-02T171149.png
security:
- kind: domain-security
  name: xRocket Exchange API Domain Security
  slug: xrocket-pay-api-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: xrocket-pay-api
tags:
- Cryptocurrency
- Payments
- Crypto payment gateway
- Telegram bots
- Digital Wallet
- Fintech
- Blockchain
- TON
- Cryptocurrency Exchange
- CEX
- Crypto Payments
- Trading
- Market Data
- Wallets
- Web3
- Ethereum
- Bitcoin
- Solana
- BNB Chain
- TRON
- Telegram-native
- bot platform
- P2P trading
website: https://xrocket.exchange
---
