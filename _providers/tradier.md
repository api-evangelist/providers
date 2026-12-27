---
access_model:
  confidence: high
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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: quarter
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Tradier Agentic Access
  operation_count: 28
  slug: tradier-agentic-access
  summary_line: 28 operations · 8 acting
api_count: 1
apis:
- description: The Tradier Brokerage API provides REST endpoints for placing equity, option, and multileg orders, retrieving account balances, positions, orders, and history, and accessing market data including quot
  name: Tradier Brokerage API
  slug: brokerage-api
- baseURL: https://stream.tradier.com/v1
  baseurl_source: declared
  description: The Tradier Streaming API delivers real-time market and account events over HTTP and WebSocket. Quote, trade, summary, timesale, and order events are streamed; client first creates a session via the b
  name: Tradier Streaming API
  slug: streaming-api
- description: Tradier's official hosted MCP server (launched July 2026) connects AI assistants like ChatGPT, Claude, Gemini CLI, and Cursor directly to a Tradier brokerage account over Streamable HTTP. It exposes 2
  name: Tradier MCP Server
  slug: mcp-server
- baseURL: https://api.tradier.com/v1
  baseurl_source: declared
  description: The Accounts API from Tradier — 4 operation(s) for accounts.
  name: Tradier Accounts API
  phrasing_intents:
  - id: getAccountBalances
    intent: Get account balances
    question: What are my cash and margin balances?
  - id: getAccountPositions
    intent: Get account positions
    question: Which stocks and options do I hold?
  - id: getAccountHistory
    intent: Get account transaction history
    question: What trades have I made recently?
  - id: getAccountGainLoss
    intent: Get cost basis and gain/loss
    question: What is my cost basis and unrealized gain or loss?
  phrasing_ops: 4
  slug: tradier-accounts-api
- baseURL: https://api.tradier.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Market Data API from Tradier — 7 operation(s) for market data.
  name: Tradier Market Data API
  phrasing_intents:
  - id: getQuotes
    intent: Get real-time quotes for symbols
    question: What is the current price and volume for a stock?
  - id: postQuotes
    intent: Get quotes for a large list of symbols
    question: How do I fetch quotes for many symbols in one request?
  - id: getHistory
    intent: Get historical price bars for a symbol
    question: What were a stock's daily prices last month?
  - id: getTimeSales
    intent: Get time and sales for a symbol
    question: What were the last trades in a stock?
  - id: searchSecurities
    intent: Search securities by keyword
    question: How do I find a stock by name or ticker?
  - id: lookupSymbols
    intent: Look up symbols by keyword
    question: What ticker does a company name resolve to?
  - id: getClock
    intent: Get the current market clock
    question: Is the market open right now?
  - id: getCalendar
    intent: Get the market calendar
    question: When are the next market holidays?
  phrasing_ops: 8
  slug: tradier-market-data-api
- baseURL: https://api.tradier.com/v1
  baseurl_source: declared
  description: The Options API from Tradier — 3 operation(s) for options.
  name: Tradier Options API
  phrasing_intents:
  - id: getOptionChains
    intent: Get option chains for an expiration
    question: What call and put strikes and expirations exist for a stock?
  - id: getOptionExpirations
    intent: List option expiration dates
    question: When do options for a stock expire?
  - id: getOptionStrikes
    intent: Get strike prices for an expiration
    question: What strike prices are available for an option expiration?
  phrasing_ops: 3
  slug: tradier-options-api
- baseURL: https://api.tradier.com/v1
  baseurl_source: declared
  description: The Streaming API from Tradier — 2 operation(s) for streaming.
  name: Tradier Streaming API
  phrasing_intents:
  - id: createMarketStreamingSession
    intent: Create a market data streaming session
    question: How do I start a streaming session for market data?
  - id: createAccountStreamingSession
    intent: Create an account streaming session
    question: How do I stream account activity and positions?
  phrasing_ops: 2
  slug: tradier-streaming-api
- baseURL: https://api.tradier.com/v1
  baseurl_source: declared
  description: The Trading API from Tradier — 2 operation(s) for trading.
  name: Tradier Trading API
  phrasing_intents:
  - id: listOrders
    intent: List an account's orders
    question: What orders have I placed in my account?
  - id: placeOrder
    intent: Place an order
    question: How do I buy or sell a stock or option?
  - id: getOrder
    intent: Get one order
    question: What is the status of a single order?
  - id: modifyOrder
    intent: Modify an order
    question: Can I change the price or quantity of an order I already placed?
  - id: cancelOrder
    intent: Cancel an order
    question: How do I cancel an order I placed?
  phrasing_ops: 5
  slug: tradier-trading-api
- baseURL: https://api.tradier.com/v1
  baseurl_source: declared
  description: The User API from Tradier — 1 operation(s) for user.
  name: Tradier User API
  phrasing_intents:
  - id: getUserProfile
    intent: Get my brokerage user profile
    question: What personal and account details are on file for my brokerage account?
  phrasing_ops: 1
  slug: tradier-user-api
- baseURL: https://api.tradier.com/v1
  baseurl_source: declared
  description: The Watchlists API from Tradier — 2 operation(s) for watchlists.
  name: Tradier Watchlists API
  phrasing_intents:
  - id: listWatchlists
    intent: List my watchlists
    question: Which watchlists do I have saved?
  - id: createWatchlist
    intent: Create a watchlist
    question: How do I create a new watchlist?
  - id: getWatchlist
    intent: Get a watchlist
    question: What stocks are in a particular watchlist?
  - id: updateWatchlist
    intent: Update a watchlist
    question: How do I rename an existing watchlist?
  - id: deleteWatchlist
    intent: Delete a watchlist
    question: How do I delete a watchlist?
  phrasing_ops: 5
  slug: tradier-watchlists-api
artifact_total: 26
asyncapis:
- description: AsyncAPI 2.6 description of Tradier's WebSocket streaming for market events and account events. A streaming session must first be created via the brokerage REST endpoints (POST /v1/markets/events/sess
  name: Tradier Streaming WebSocket API
  slug: tradier-asyncapi
collections:
- collection_type: open
  name: Tradier Brokerage API
  slug: open-tradier
common:
- group: design
  href: https://artifacts.apis.io/tradier/rules/tradier-rules.yml
  title: ''
  type: Spectral
  url: rules/tradier-rules.yml
- group: design
  href: https://artifacts.apis.io/tradier/rules/tradier-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tradier-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tradier/vocabulary/tradier-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tradier-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/tradier/hosts/tradier-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tradier-hosts.yml
- group: other
  href: https://artifacts.apis.io/tradier/vendors/tradier-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tradier-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://tradier.com/company/press
- group: other
  href: https://artifacts.apis.io/tradier/capabilities/tradier-capability-edges.yml
  title: Tradier Business Capability Map
  type: CapabilityMap
  url: capabilities/tradier-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://tradier.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tradier/overview
- group: agent
  href: https://artifacts.apis.io/tradier/agentic-access/tradier-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tradier-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tradier/authentication/tradier-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tradier-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tradier/security/tradier-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tradier-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tradier/security/tradier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradier-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tradier
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tradier
- group: start
  title: ''
  type: Portal
  url: https://tradier.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tradier.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://tradier.com/individuals/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tradier.com/
- group: commercial
  href: https://artifacts.apis.io/tradier/plans/tradier-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradier-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tradier/rate-limits/tradier-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tradier-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tradier/finops/tradier-finops.yml
  title: ''
  type: FinOps
  url: finops/tradier-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.tradier.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://blog.tradier.com/blog/rss.xml
- group: auth
  title: ''
  type: Security
  url: https://tradier.com/legal/vulnerability-disclosure-policy
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tradier.com/reference/brokerage-api-user-get-profile
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tradier.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.tradier.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tradier.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tradier.com/legal/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://dash.tradier.com/sign-up
- group: agent
  href: https://artifacts.apis.io/tradier/mcp/tradier-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tradier-mcp.yml
- group: build
  href: https://artifacts.apis.io/tradier/mcp/tradier-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tradier-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tradier/llms/tradier-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradier-llms.txt
- group: agent
  href: https://artifacts.apis.io/tradier/well-known/tradier-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tradier-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tradier/well-known/tradier-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tradier-security.txt
- group: build
  href: https://artifacts.apis.io/tradier/packages/tradier-packages.yml
  title: ''
  type: Packages
  url: packages/tradier-packages.yml
- group: build
  href: https://artifacts.apis.io/tradier/packages/tradier-packages.yml
  title: ''
  type: SDKs
  url: packages/tradier-packages.yml
- group: auth
  href: https://artifacts.apis.io/tradier/scopes/tradier-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tradier-scopes.yml
- group: design
  href: https://artifacts.apis.io/tradier/conformance/tradier-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tradier-conformance.yml
- group: design
  href: https://artifacts.apis.io/tradier/errors/tradier-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tradier-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tradier/errors/tradier-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tradier-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tradier/lifecycle/tradier-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tradier-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/tradier/sandbox/tradier-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tradier-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tradier/conventions/tradier-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tradier-conventions.yml
- group: operate
  href: https://artifacts.apis.io/tradier/changelog/tradier-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tradier-changelog.yml
- group: design
  href: https://artifacts.apis.io/tradier/data-model/tradier-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tradier-data-model.yml
- group: other
  href: https://artifacts.apis.io/tradier/overlays/tradier-brokerage-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tradier-brokerage-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tradier/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/tradier/privacy/tradier-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tradier-privacy-policy.yml
coverage:
  checked: '2026-12-12'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.tradier.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-08'
description: Tradier is a brokerage platform that provides developers with REST and WebSocket APIs for trading U.S. equities, options, futures, crypto, and forex, as well as market data, account management, and watchlist services. The platform offers a sandbox environment, real‑time streaming, and tools for building automated trading systems, while also delivering pricing, documentation, and support for both live and paper trading.
finops:
- has_sources: true
  method: generated
  name: Tradier Finops
  primary_unit: ''
  service_category: Fintech
  slug: tradier-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tradier.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tradier.com over HTTP; 21 tools listed.
  name: Tradier MCP Server
  slug: tradier
modified: '2026-07-22'
name: Tradier
nav: Providers
network: true
overview: 'Tradier publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Streaming API, Accounts API, Market Data API, and 7 more. Tagged areas include Fintech, Trading, Stocks, Options, and Brokerage.


  The Tradier catalog on APIs.io includes 1 event-driven AsyncAPI specification and 2 Spectral governance rulesets.


  Tradier''s developer surface includes authentication, developer portal, documentation, pricing, engineering blog, API reference, getting-started guide, and 43 more developer resources.'
plans:
- name: Tradier Plans Pricing
  plan_count: 3
  slug: tradier-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 4
  name: Tradier Rate Limits
  slug: tradier-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Tradier — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: tradier-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Tradier API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: tradier-rules
scopes:
- name: Tradier Scopes
  scope_count: 5
  slug: tradier-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 20.6
      score: 44.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.01
  coverage:
    artifact_dirs: 40
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 56.0
    developer_ergonomics: 50.5
    discoverability: 76.7
    operational_transparency: 50.0
  previous_composite: 51.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 44.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tradier/tradier-2026-06-20T195526.png
security:
- kind: authentication
  name: Tradier Authentication
  slug: tradier-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Tradier Domain Security
  slug: tradier-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tradier Vulnerability Disclosure
  slug: tradier-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: place-and-track-an-equity-order
  slug: tradier-place-and-track-equity-order
  url: https://artifacts.apis.io/tradier/skills/tradier-place-and-track-equity-order.md
- name: look-up-quotes-and-option-chains
  slug: tradier-quote-and-option-chain
  url: https://artifacts.apis.io/tradier/skills/tradier-quote-and-option-chain.md
- name: stream-real-time-market-data
  slug: tradier-stream-market-data
  url: https://artifacts.apis.io/tradier/skills/tradier-stream-market-data.md
slug: tradier
tags:
- Fintech
- Trading
- Stocks
- Options
- Brokerage
- Streaming
- Real-Time
- Investing
- Financial Services
website: https://tradier.com/
---
