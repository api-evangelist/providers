---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Pred Agentic Access
  operation_count: 18
  slug: pred-agentic-access
  summary_line: 18 operations · 9 acting
api_count: 1
apis:
- baseURL: https://testnet.pred.app
  baseurl_source: declared
  description: 'Required headers, token refresh, and EIP-712 CreateProxy signature for login. For overview, getting started, and environment configuration, see **Overview**. ## Required headers - `Authorization: Bear'
  name: Pred Authentication API
  slug: pred-authentication-api
- baseURL: https://testnet.pred.app
  baseurl_source: declared
  description: 'Market information and discovery (public; no auth). Use this section to understand **parent_market_id** and **market_id** and to list all markets. ## What are parent_market_id and market_id? - **paren'
  name: Pred Market Discovery API
  slug: pred-market-discovery-api
- baseURL: https://testnet.pred.app
  baseurl_source: declared
  description: 'Order placement, cancellation, and management endpoints. ## EIP-712 order signature All orders must be signed using EIP-712. Format: `0x<r><s><v>` (132 hex characters), low-s normalized. **Domain (HAS'
  name: Pred Orders API
  slug: pred-orders-api
- baseURL: https://testnet.pred.app
  baseurl_source: declared
  description: '## About PRED PRED is a fully decentralized prediction market platform built on Base (Ethereum L2), enabling users to trade on real-world events with LONG and SHORT positions—similar to perpetual futu'
  name: Pred Overview API
  slug: pred-overview-api
- baseURL: https://testnet.pred.app
  baseurl_source: declared
  description: 'Portfolio, balance, positions, and open orders. **Endpoints:** - Balance: `GET /api/v1/portfolio/balance` - Positions: `GET /api/v1/portfolio/positions` - Earnings: `GET /api/v1/portfolio/earnings` - '
  name: Pred Portfolio API
  slug: pred-portfolio-api
- baseURL: https://testnet.pred.app
  baseurl_source: declared
  description: 'Safe approval endpoints for enabling trading on your proxy wallet. ## Safe approval signature — raw secp256k1 - Sign the `transactionHash` from prepare response **directly** (raw secp256k1) - **No EIP'
  name: Pred User API
  slug: pred-user-api
- baseURL: https://testnet.pred.app
  baseurl_source: declared
  description: 'PRED uses [Ably](https://ably.com/) for real-time WebSocket data. Use Ably''s token auth with `POST /api/v1/auth/ably` as your `authCallback`. ## Token auth Call `POST /api/v1/auth/ably` to get raw Abl'
  name: Pred WebSocket API
  slug: pred-websocket-api
arazzos:
- description: End-to-end signed-order trading flow on the Pred prediction exchange.
  name: PRED trading workflows
  slug: pred-trading
artifact_total: 22
asyncapis:
- description: Real-time market and order data for the Pred prediction exchange, delivered over Ably WebSocket. Obtain an Ably token via POST /api/v1/auth/ably (use it as Ably authCallback). The private user channel
  name: PRED Real-Time API (Ably WebSocket)
  slug: pred-realtime-asyncapi
collections:
- collection_type: open
  name: PRED Trading Platform Authentication API
  slug: open-pred-authentication-api
- collection_type: open
  name: PRED Trading Platform Authentication Market Discovery API
  slug: open-pred-market-discovery-api
- collection_type: open
  name: PRED Trading Platform Authentication Orders API
  slug: open-pred-orders-api
- collection_type: open
  name: PRED Trading Platform Authentication Overview API
  slug: open-pred-overview-api
- collection_type: open
  name: PRED Trading Platform Authentication Portfolio API
  slug: open-pred-portfolio-api
- collection_type: open
  name: PRED Trading Platform Authentication User API
  slug: open-pred-user-api
- collection_type: open
  name: PRED Trading Platform Authentication WebSocket API
  slug: open-pred-websocket-api
common:
- group: other
  href: https://artifacts.apis.io/pred/capabilities/pred-capability-edges.yml
  title: Pred Business Capability Map
  type: CapabilityMap
  url: capabilities/pred-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/pred/security/pred-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pred-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pred/agentic-access/pred-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pred-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pred/authentication/pred-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pred-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.pred.app/
- group: docs
  title: ''
  type: Documentation
  url: https://pred-1.gitbook.io/pred-docs
- group: docs
  title: ''
  type: APIReference
  url: https://pred-1.gitbook.io/pred-docs/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://pred-1.gitbook.io/pred-docs/getting-started/core-concepts
- group: start
  title: ''
  type: SignUp
  url: https://pred-1.gitbook.io/pred-docs/getting-started/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://pred-1.gitbook.io/pred-docs/trading/fees
- group: company
  title: ''
  type: Blog
  url: https://game.pred.app/
- group: company
  title: ''
  type: BlogRSS
  url: https://game.pred.app/rss/
- group: operate
  title: ''
  type: Support
  url: https://pred-1.gitbook.io/pred-docs/support/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pred.app/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pred.app/privacy-policy
- group: agent
  href: https://artifacts.apis.io/pred/llms/pred-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pred-llms.txt
- group: design
  href: https://artifacts.apis.io/pred/conventions/pred-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pred-conventions.yml
- group: design
  href: https://artifacts.apis.io/pred/errors/pred-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pred-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pred/lifecycle/pred-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pred-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pred/conformance/pred-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pred-conformance.yml
- group: design
  href: https://artifacts.apis.io/pred/data-model/pred-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pred-data-model.yml
- group: agent
  href: https://artifacts.apis.io/pred/mcp/pred-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/pred-mcp.yml
- group: other
  href: https://artifacts.apis.io/pred/overlays/pred-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pred-openapi-overlay.yaml
- group: start
  href: https://artifacts.apis.io/pred/sandbox/pred-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pred-sandbox.yml
- group: docs
  href: https://artifacts.apis.io/pred/asyncapi/pred-realtime-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/pred-realtime-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/pred/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pred/arazzo/pred-trading.yml
  title: PRED trading workflow
  type: Arazzo
  url: arazzo/pred-trading.yml
- group: other
  title: ''
  type: X
  url: https://x.com/predofficial
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/3gwsAAzEsp
- group: other
  title: ''
  type: Telegram
  url: https://t.me/+eZ8oAUDwn7Q3Zjg9
- group: commercial
  href: https://artifacts.apis.io/pred/terms/pred-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pred-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pred/privacy/pred-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pred-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pred/eligibility/pred-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pred-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pred/ai-preferences/pred-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pred-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pred/data-license/pred-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pred-data-license.yml
created: '2026-07-17'
description: Pred (PRED) is a fully decentralized, peer-to-peer sports prediction exchange built on Base, Coinbase's Ethereum Layer 2 network. Rather than a traditional sportsbook, Pred runs a real-time central limit order book where traders take LONG (YES) and SHORT (NO) positions on sporting outcomes priced between 0.00 and 1.00 USDC, and prices emerge from live supply and demand. Users keep full self-custody of collateral through per-user Gnosis Safe proxy wallets and authorize every order with EIP-712 signatures, with on-chain settlement of USDC on Base. Winning traders are welcome with no account limits, sub-200ms order execution and spreads under 2%. Pred publishes a documented HTTP trading API (login-with-signature auth, market discovery, order placement/cancellation, portfolio) plus an Ably WebSocket stream for real-time orderbook and order events. Initial markets cover the English Premier League and NBA. The company has raised $2.5M backed by Accel, Coinbase Ventures and Reverie.
image: https://public-assets.pred.app/banners/image.png
layout: provider
modified: '2026-07-20'
name: Pred
nav: Providers
network: true
overview: 'Pred publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authentication API, Market Discovery API, Orders API, and 4 more. Tagged areas include Company, Fintech, Prediction Markets, Sports, and Trading.


  The Pred catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Pred''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, and 28 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Pred API Rules
  rule_count: 63
  severity_counts:
    error: 56
    hint: 0
    info: 6
    warn: 1
  slug: pred-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.6
      score: 25.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.06
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 57.3
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pred/pred-2026-08-17T081353.png
security:
- kind: authentication
  name: Pred Authentication
  slug: pred-authentication
  summary_line: http/apiKey/signature · 4 schemes
- kind: domain-security
  name: Pred Domain Security
  slug: pred-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Place a trade on PRED
  slug: pred-place-a-trade
  url: https://artifacts.apis.io/pred/skills/pred-place-a-trade.md
- name: Stream PRED real-time order and market data
  slug: pred-stream-realtime
  url: https://artifacts.apis.io/pred/skills/pred-stream-realtime.md
slug: pred
tags:
- Company
- Fintech
- Prediction Markets
- Sports
- Trading
- Exchange
- Web3
- Blockchain
- Base
- USDC
- Real-Time
website: https://www.pred.app/
---
