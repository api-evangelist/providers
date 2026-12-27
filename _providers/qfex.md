---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: wss://mds.qfex.com
  baseurl_source: declared
  description: 'Multiplexed WebSocket gateway for all QFEX real-time market data streams: order book, trades, candles, BBO, mark price, funding rate, open interest, market stats and reference data. Documented as Asyn'
  name: QFEX Market Data WebSocket (MDS)
  slug: qfex-market-data-websocket-mds
- baseURL: wss://trade.qfex.com
  baseurl_source: declared
  description: 'Multiplexed WebSocket gateway for QFEX order entry and account streams: add / modify / cancel orders, stop orders, TWAPs, close position, leverage, balances, positions, fills and order responses. Requ'
  name: QFEX Trade WebSocket
  slug: qfex-trade-websocket
- baseURL: https://api.qfex.com
  baseurl_source: declared
  conformant_ops: 2
  description: The market-data API from Qfex — 9 operation(s) for market-data.
  name: Qfex Market Data API
  phrasing_intents:
  - id: read-candles
    intent: Get OHLC candles for a symbol
    question: Can I pull hourly candles for BTC-USD between two dates?
  - id: read-funding-historic
    intent: Get historic funding rates
    question: How have funding rates moved for a perp over time?
  - id: read-open-interest-historic
    intent: Get historic open interest
    question: What has open interest been for a perp over the last month?
  - id: read-refdata
    intent: Get symbol reference data
    question: What is the contract size and tick size for a symbol?
  - id: read-settlement-calendar
    intent: Resolve the active contract for a symbol
    question: Which dated future is currently active for CL-USD?
  - id: read-settlement-prices
    intent: Get settlement prices and ratios
    question: What are the current settlement prices for a symbol?
  - id: read-symbol-long-short-historic
    intent: Get historic long and short counts
    question: What has the long-short ratio been for a perp over time?
  - id: read-taker-volume-historic
    intent: Get historic taker volume
    question: How much taker volume has a perp had over time?
  phrasing_ops: 9
  slug: qfex-market-data-api
- baseURL: https://api.qfex.com
  baseurl_source: declared
  description: The pnl API from Qfex — 1 operation(s) for pnl.
  name: Qfex Pnl API
  phrasing_intents:
  - id: read-hourly-pnl
    intent: Get hourly PnL per symbol
    question: How much unrealised PnL did I have per hour on a symbol?
  phrasing_ops: 1
  slug: qfex-pnl-api
- baseURL: https://api.qfex.com
  baseurl_source: declared
  description: The user API from Qfex — 15 operation(s) for user.
  name: Qfex User API
  phrasing_intents:
  - id: read-historic-orders-csv
    intent: Download historic orders as CSV
    question: Can I export all my historic orders to a CSV file?
  - id: read-historic-twaps-csv
    intent: Download historic TWAPs as CSV
    question: Can I export my historic TWAPs to a CSV?
  - id: read-trades-csv
    intent: Download all trades as CSV
    question: Can I export every trade I've made to a CSV?
  - id: read-account-equity
    intent: Get account equity over time
    question: What has my account equity been over time?
  - id: read-user-fees
    intent: Get my fees
    question: What fees have I paid?
  - id: read-historic-orders
    intent: List historic orders
    question: Which of my orders have been filled or closed?
  - id: read-historic-user-pnl
    intent: Get historic PnL over time
    question: What has my PnL been over time?
  - id: read-historic-twaps
    intent: List historic TWAPs
    question: Which of my TWAPs have been completed or cancelled?
  phrasing_ops: 16
  slug: qfex-user-api
artifact_total: 19
asyncapis:
- description: Single WebSocket gateway for all QFEX real‑time streams. Clients publish subscription and order commands here, and receive all updates over the same endpoint.
  name: QFEX Multiplexed WebSocket API
  slug: qfex-combined-asyncapi
- description: Single WebSocket gateway for all QFEX real‑time streams. Clients publish subscription and order commands here, and receive all updates over the same endpoint.
  name: QFEX Multiplexed WebSocket API
  slug: qfex-mds-asyncapi
- description: Single WebSocket gateway for all QFEX real‑time streams. Clients publish subscription and order commands here, and receive all updates over the same endpoint.
  name: QFEX Multiplexed WebSocket API
  slug: qfex-trade-asyncapi
collections:
- collection_type: open
  name: QFEX REST market-data API
  slug: open-qfex-market-data-api
- collection_type: open
  name: QFEX REST market-data pnl API
  slug: open-qfex-pnl-api
- collection_type: open
  name: QFEX REST market-data user API
  slug: open-qfex-user-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://research.qfex.com/feed
- group: company
  title: ''
  type: Website
  url: https://www.qfex.com/
- group: other
  href: https://artifacts.apis.io/qfex/capabilities/qfex-capability-edges.yml
  title: Qfex Business Capability Map
  type: CapabilityMap
  url: capabilities/qfex-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/qfex/overlays/qfex-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/qfex-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.qfex.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.qfex.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.qfex.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.qfex.com/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/qfex/authentication/qfex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qfex-authentication.yml
- group: build
  href: https://artifacts.apis.io/qfex/cli/qfex-cli.yml
  title: ''
  type: CLI
  url: cli/qfex-cli.yml
- group: build
  href: https://artifacts.apis.io/qfex/packages/qfex-packages.yml
  title: ''
  type: Packages
  url: packages/qfex-packages.yml
- group: start
  href: https://artifacts.apis.io/qfex/sandbox/qfex-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/qfex-sandbox.yml
- group: design
  href: https://artifacts.apis.io/qfex/conventions/qfex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qfex-conventions.yml
- group: design
  href: https://artifacts.apis.io/qfex/conventions/qfex-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/qfex-conventions.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.qfex.com/websocket/rate
- group: operate
  href: https://artifacts.apis.io/qfex/changelog/qfex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qfex-changelog.yml
- group: design
  href: https://artifacts.apis.io/qfex/lifecycle/qfex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qfex-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qfex.com
- group: agent
  href: https://artifacts.apis.io/qfex/mcp/qfex-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/qfex-mcp.yml
- group: agent
  href: https://artifacts.apis.io/qfex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/qfex/llms/qfex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qfex-llms.txt
- group: design
  href: https://artifacts.apis.io/qfex/conformance/qfex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qfex-conformance.yml
- group: design
  href: https://artifacts.apis.io/qfex/errors/qfex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qfex-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/qfex/security/qfex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qfex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/qfex/security/qfex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/qfex-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.qfex.com/legal/bug-bounty
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/QFEX-org
- group: company
  title: ''
  type: Blog
  url: https://blog.qfex.com
- group: operate
  title: ''
  type: Support
  url: mailto:support@qfex.com
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.qfex.com/qfex/fees
- group: start
  title: ''
  type: SignUp
  url: https://www.qfex.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.qfex.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.qfex.com/legal/client-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.qfex.com/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/qfex/terms/qfex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qfex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qfex/privacy/qfex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qfex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qfex/eligibility/qfex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qfex-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/qfex/ai-preferences/qfex-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/qfex-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/qfex/data-license/qfex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qfex-data-license.yml
created: '2026-07-17'
description: QFEX is the first 24/7 exchange built exclusively for US equities, commodities, and FX, offering high-leverage perpetual futures on traditional assets without a broker. Founded by former Tower Research and Citadel engineers who met studying mathematics at Cambridge, QFEX gives retail and institutional traders direct, high-frequency access to markets around the clock. Its developer platform exposes a REST API for historic market data and account operations, two multiplexed WebSocket gateways (market data and trading) documented with AsyncAPI 3.0, and a JSON-native CLI purpose-built for agentic trading workflows. Authentication uses HMAC-SHA256 request signing with public/secret API key pairs.
image: https://qfex.com/qfex-logo-with-text-for-metadata.png
layout: provider
modified: '2026-10-06'
name: Qfex
nav: Providers
network: true
overview: 'Qfex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Market Data WebSocket (MDS), Trade WebSocket, Market Data API, and 2 more. Tagged areas include Company, Trading, Exchange, Perpetual Futures, and Market Data.


  The Qfex catalog on APIs.io includes 3 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Qfex''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, sandbox, changelog, and 32 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Qfex API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 3
  slug: qfex-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 20.6
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.34
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 63.5
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 55.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qfex/qfex-2026-08-17T081412.png
security:
- kind: authentication
  name: Qfex Authentication
  slug: qfex-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Qfex Domain Security
  slug: qfex-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Qfex Vulnerability Disclosure
  slug: qfex-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: Read QFEX account state and trading history
  slug: qfex-account-and-history
  url: https://artifacts.apis.io/qfex/skills/qfex-account-and-history.md
- name: Create QFEX subaccounts and transfer balance
  slug: qfex-manage-subaccounts
  url: https://artifacts.apis.io/qfex/skills/qfex-manage-subaccounts.md
- name: Place and manage an order on the QFEX trade WebSocket
  slug: qfex-place-and-manage-order
  url: https://artifacts.apis.io/qfex/skills/qfex-place-and-manage-order.md
- name: Stream real-time QFEX market data
  slug: qfex-stream-market-data
  url: https://artifacts.apis.io/qfex/skills/qfex-stream-market-data.md
slug: qfex
tags:
- Company
- Trading
- Exchange
- Perpetual Futures
- Market Data
- WebSocket
- Foreign Exchange
- Commodities
- Stocks
- Financial Services
- CLI
- Fintech
- Real-Time
website: https://www.qfex.com/
---
