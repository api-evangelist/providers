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
  - rate-limits
  - security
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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: resolvedmarkets-com Agentic Access
  operation_count: 49
  slug: resolvedmarkets-com-agentic-access
  summary_line: 49 operations · 12 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.resolvedmarkets.com
  baseurl_source: declared
  description: API key management and tier information (Clerk session required).
  name: resolvedmarkets-com Account API
  phrasing_intents:
  - id: validateApiKey
    intent: Check that an API key is active
    question: Is my API key still active?
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys have I generated?
  - id: createApiKey
    intent: Generate a new API key
    question: How do I get a new API key?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I permanently disable an API key?
  - id: getUserTier
    intent: Check my account tier and credits
    question: What tier am I on and how many credits do I have?
  phrasing_ops: 5
  slug: resolvedmarkets-com-account-api
- baseURL: https://api.resolvedmarkets.com
  baseurl_source: declared
  description: Owner-only chat operator endpoints.
  name: resolvedmarkets-com Admin API
  phrasing_intents:
  - id: getChatOwnerStatus
    intent: Check whether I am a chat operator
    question: Am I a chat operator on the platform?
  - id: issueChatWsTicket
    intent: Issue a chat WebSocket ticket
    question: How do I get a WebSocket ticket to connect to the chat server?
  - id: listChatSessions
    intent: List live chat sessions
    question: Which chat sessions are currently live?
  - id: getChatSessionMessages
    intent: Get the message history of a chat session
    question: What has been said in a particular chat session?
  phrasing_ops: 4
  slug: resolvedmarkets-com-admin-api
- baseURL: https://api.resolvedmarkets.com
  baseurl_source: declared
  description: Event-driven backtesting engine and natural-language strategy agent. Pro / Enterprise only.
  name: resolvedmarkets-com Backtest API
  phrasing_intents:
  - id: listBacktestTemplates
    intent: List pre-built backtest templates
    question: What strategy templates can I backtest from?
  - id: runBacktest
    intent: Backtest a strategy from a spec
    question: How do I backtest a strategy from my own strategy spec?
  - id: runBacktestAgent
    intent: Backtest a strategy from a prompt
    question: Can I describe a backtest strategy in plain English and have it compiled?
  - id: getBacktestRun
    intent: Check a backtest run's status
    question: Has my backtest finished yet?
  - id: streamBacktestRun
    intent: Stream a backtest run's progress
    question: Can I stream progress for a backtest as it runs?
  - id: listBacktestHistory
    intent: List recent backtest runs
    question: What backtests have I run recently?
  - id: listAgentChats
    intent: List recent backtest agent chats
    question: What backtest agent chat threads have I had?
  phrasing_ops: 7
  slug: resolvedmarkets-com-backtest-api
- baseURL: https://api.resolvedmarkets.com
  baseurl_source: declared
  description: Hyperliquid perpetual futures L2 book.
  name: resolvedmarkets-com Exchange API
  phrasing_intents:
  - id: getExchangeOrderbook
    intent: Get the live Hyperliquid L2 book
    question: What is the current bid and ask book for a Hyperliquid perpetual?
  - id: listExchangeSnapshots
    intent: List Hyperliquid book snapshots
    question: Can I see Hyperliquid book snapshots from the last 24 hours?
  phrasing_ops: 2
  slug: resolvedmarkets-com-exchange-api
- baseURL: https://api.resolvedmarkets.com
  baseurl_source: declared
  description: Polymarket prediction market data.
  name: resolvedmarkets-com Markets API
  phrasing_intents:
  - id: listCategories
    intent: List enabled market categories
    question: Which categories are enabled on Polymarket?
  - id: listLiveMarkets
    intent: List markets currently being tracked
    question: Which markets are currently being tracked?
  - id: getMarketBySlug
    intent: Look up a market by slug
    question: How do I look up a market when I only have its slug?
  - id: getOrderbookBySlug
    intent: Get the live orderbook for a market by slug
    question: What are the current bids and asks for a market I know by slug?
  - id: getOrderbook
    intent: Get the live orderbook for a conditionId
    question: How do I get the live orderbook for a market by its conditionId?
  - id: getMarketSummary
    intent: Get 7-day stats for a market
    question: What has been the spread, depth and price range for a market over the last 7 days?
  - id: listRecentMarkets
    intent: List tracked markets, most recent first
    question: Which markets have been tracked most recently?
  - id: listMarketHistory
    intent: List all tracked markets
    question: What is the full history of all tracked markets?
  phrasing_ops: 8
  slug: resolvedmarkets-com-markets-api
- baseURL: https://api.resolvedmarkets.com
  baseurl_source: declared
  conformant_ops: 1
  description: Subscription status, credit-pack pricing, and checkout flows.
  name: resolvedmarkets-com Payments API
  phrasing_intents:
  - id: listCreditPacks
    intent: List credit pack pricing
    question: How much do the prepaid credit packs cost?
  - id: listSupportedCurrencies
    intent: List crypto currencies for payments
    question: Which cryptocurrencies does NOWPayments accept for credit packs?
  - id: estimateInvoice
    intent: Estimate the crypto amount for a pack
    question: How many USDC will a credit pack cost me?
  - id: createInvoice
    intent: Create a crypto invoice for a pack
    question: How do I buy a credit pack with crypto?
  - id: createStripeSession
    intent: Start a Stripe checkout for a pack
    question: How do I buy a credit pack with a card?
  - id: getSubscription
    intent: Check my subscription status
    question: Is my subscription active?
  phrasing_ops: 6
  slug: resolvedmarkets-com-payments-api
- baseURL: https://api.resolvedmarkets.com
  baseurl_source: declared
  conformant_ops: 0
  description: No authentication required.
  name: resolvedmarkets-com Public API
  phrasing_intents:
  - id: getHealth
    intent: Check service health
    question: Is the platform up right now?
  - id: getPublicStats
    intent: Get public platform statistics
    question: How many markets are active on the platform?
  - id: getDatasetSchema
    intent: Get the public stats dataset schema
    question: What does the public snapshot dataset schema look like?
  - id: listCreditPacks
    intent: List subscription tiers and credit packs
    question: What subscription tiers and prepaid credit packs are available?
  phrasing_ops: 4
  slug: resolvedmarkets-com-public-api
- baseURL: https://api.resolvedmarkets.com
  baseurl_source: declared
  description: Point-in-time and time-series orderbook snapshots.
  name: resolvedmarkets-com Snapshots API
  phrasing_intents:
  - id: listMarketSnapshots
    intent: List a market's historical snapshots
    question: Can I pull every orderbook snapshot for a market over a date range?
  - id: getSnapshotAtTime
    intent: Get a point-in-time book snapshot
    question: Can I get the closest order book snapshot to a timestamp?
  - id: getLatestSnapshots
    intent: Get the latest snapshots
    question: What's the most recent snapshot for a crypto?
  phrasing_ops: 3
  slug: resolvedmarkets-com-snapshots-api
- baseURL: https://api.resolvedmarkets.com
  baseurl_source: declared
  description: Saved strategy specs.
  name: resolvedmarkets-com Strategies API
  phrasing_intents:
  - id: listStrategies
    intent: List my saved strategies
    question: Which backtest strategies have I saved?
  - id: saveStrategy
    intent: Save or update a backtest strategy
    question: How do I save a backtest strategy?
  - id: deleteStrategy
    intent: Soft-delete a saved strategy
    question: How do I delete a strategy I no longer need?
  phrasing_ops: 3
  slug: resolvedmarkets-com-strategies-api
- baseURL: https://api.resolvedmarkets.com
  baseurl_source: declared
  description: Platform-wide stats and diagnostics.
  name: resolvedmarkets-com System API
  phrasing_intents:
  - id: getSystemStats
    intent: Get platform-wide statistics
    question: What are the platform totals and crypto breakdowns right now?
  - id: getDebugStats
    intent: Get pipeline diagnostics
    question: How many events are in the pipeline buffers right now?
  - id: getR2Diagnostics
    intent: Diagnose ClickHouse storage and R2 tiers
    question: How many parts does each ClickHouse partition hold across storage tiers?
  phrasing_ops: 3
  slug: resolvedmarkets-com-system-api
- baseURL: https://api.resolvedmarkets.com
  baseurl_source: declared
  description: Executed-trade tape (last_trade_price fills), joinable to snapshots.
  name: resolvedmarkets-com Trades API
  phrasing_intents:
  - id: listMarketTrades
    intent: List executed trades for a market
    question: What trades have executed on a Polymarket condition?
  phrasing_ops: 1
  slug: resolvedmarkets-com-trades-api
- baseURL: https://api.resolvedmarkets.com
  baseurl_source: declared
  description: The Wallets API from resolvedmarkets-com — 1 operation(s) for wallets.
  name: resolvedmarkets-com Wallets API
  phrasing_intents:
  - id: getV1WalletsByAddressFills
    intent: List a wallet's settled fills
    question: Which Polymarket trades has a wallet settled?
  phrasing_ops: 1
  slug: resolvedmarkets-com-wallets-api
- baseURL: https://api.resolvedmarkets.com
  baseurl_source: declared
  description: Inbound webhooks from Stripe, NOWPayments, and Clerk.
  name: resolvedmarkets-com Webhooks API
  phrasing_intents:
  - id: nowpaymentsWebhook
    intent: Handle a NOWPayments invoice webhook
    question: How does the platform receive payment status updates from NOWPayments?
  - id: stripeWebhook
    intent: Handle a Stripe payment webhook
    question: How does the platform receive payment events from Stripe?
  - id: clerkWebhook
    intent: Sync Clerk billing plan changes
    question: How does the platform sync Clerk billing plan changes into its tier system?
  phrasing_ops: 3
  slug: resolvedmarkets-com-webhooks-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/resolvedmarkets-com/capabilities/resolvedmarkets-com-capability-edges.yml
  title: resolvedmarkets-com Business Capability Map
  type: CapabilityMap
  url: capabilities/resolvedmarkets-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/resolvedmarkets-com/agentic-access/resolvedmarkets-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/resolvedmarkets-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/resolvedmarkets-com/rate-limits/resolvedmarkets-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/resolvedmarkets-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/resolvedmarkets-com/plans/resolvedmarkets-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/resolvedmarkets-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/resolvedmarkets-com/rules/resolvedmarkets-com-rules.yml
  title: ''
  type: Spectral
  url: rules/resolvedmarkets-com-rules.yml
- group: design
  href: https://artifacts.apis.io/resolvedmarkets-com/json-ld/resolvedmarkets-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/resolvedmarkets-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/resolvedmarkets-com/vocabulary/resolvedmarkets-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/resolvedmarkets-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/resolvedmarkets-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/resolvedmarkets-com/data-model/resolvedmarkets-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/resolvedmarkets-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/resolvedmarkets-com/cli/resolvedmarkets-com-cli.yml
  title: ''
  type: CLI
  url: cli/resolvedmarkets-com-cli.yml
- group: design
  href: https://artifacts.apis.io/resolvedmarkets-com/conventions/resolvedmarkets-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/resolvedmarkets-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/resolvedmarkets-com/authentication/resolvedmarkets-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/resolvedmarkets-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/resolvedmarkets-com/errors/resolvedmarkets-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/resolvedmarkets-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/resolvedmarkets-com/conformance/resolvedmarkets-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/resolvedmarkets-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/resolvedmarkets-com/llms/resolvedmarkets-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resolvedmarkets-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/resolvedmarkets-com/well-known/resolvedmarkets-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/resolvedmarkets-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/resolvedmarkets-com/hosts/resolvedmarkets-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resolvedmarkets-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/resolvedmarkets-com/vendors/resolvedmarkets-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/resolvedmarkets-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://resolvedmarkets.com/docs/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.resolvedmarkets.com`
- group: auth
  href: https://artifacts.apis.io/resolvedmarkets-com/security/resolvedmarkets-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resolvedmarkets-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resolvedmarkets.com/
- group: docs
  title: ''
  type: Documentation
  url: https://resolvedmarkets.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://resolvedmarkets.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://resolvedmarkets.com/docs
- group: company
  title: ''
  type: Blog
  url: https://resolvedmarkets.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/resolvedmarkets
- group: commercial
  title: ''
  type: Pricing
  url: https://resolvedmarkets.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://resolvedmarkets.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resolvedmarkets.com/privacy
- group: commercial
  href: https://artifacts.apis.io/resolvedmarkets-com/terms/resolvedmarkets-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/resolvedmarkets-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/resolvedmarkets-com/privacy/resolvedmarkets-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/resolvedmarkets-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/resolvedmarkets-com/eligibility/resolvedmarkets-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/resolvedmarkets-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/resolvedmarkets-com/ai-preferences/resolvedmarkets-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/resolvedmarkets-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/resolvedmarkets-com/data-license/resolvedmarkets-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/resolvedmarkets-com-data-license.yml
created: '2026-10-31'
description: Resolved Markets provides an independent high‑frequency data platform delivering over 4.2 billion historical order‑book snapshots from Polymarket prediction markets and Hyperliquid perpetual futures. The service offers REST, WebSocket, and MCP APIs plus a backtester, with a free tier and paid plans for deeper access.
finops:
- has_sources: true
  method: derived
  name: resolvedmarkets-com Finops
  primary_unit: ''
  service_category: ''
  slug: resolvedmarkets-com-finops
  template: true
image: https://resolvedmarkets.com/images/green.png
json_schemas:
- name: BacktestRunStatus
  property_count: 9
  slug: resolvedmarkets-com-backtest-run-status
- name: MarketAtTime
  property_count: 7
  slug: resolvedmarkets-com-market-at-time
- name: Market
  property_count: 14
  slug: resolvedmarkets-com-market
- name: RecentMarketRow
  property_count: 12
  slug: resolvedmarkets-com-recent-market-row
- name: SavedStrategy
  property_count: 6
  slug: resolvedmarkets-com-saved-strategy
- name: Snapshot
  property_count: 19
  slug: resolvedmarkets-com-snapshot
- name: StrategySpec
  property_count: 0
  slug: resolvedmarkets-com-strategy-spec
- name: Trade
  property_count: 9
  slug: resolvedmarkets-com-trade
jsonld:
- class_count: 11
  name: Resolvedmarkets Com Context
  property_count: 62
  slug: resolvedmarkets-com-context
layout: provider
modified: '2026-10-31'
name: resolvedmarkets-com
nav: Providers
network: true
overview: 'resolvedmarkets-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Admin API, Backtest API, and 10 more. Tagged areas include Data, Finance, Prediction Markets, and Backtesting.


  The resolvedmarkets-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  resolvedmarkets-com''s developer surface includes CLI, authentication, changelog, documentation, API reference, getting-started guide, engineering blog, and 28 more developer resources.'
plans:
- name: resolvedmarkets-com Plans Pricing
  plan_count: 4
  slug: resolvedmarkets-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: resolvedmarkets-com Rate Limits
  slug: resolvedmarkets-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: resolvedmarkets-com API Rules
  rule_count: 16
  severity_counts:
    error: 9
    hint: 0
    info: 3
    warn: 4
  slug: resolvedmarkets-com-rules
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 60.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.84
  coverage:
    artifact_dirs: 45
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 72.0
    developer_ergonomics: 62.1
    discoverability: 64.3
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/resolvedmarkets-com/resolvedmarkets-com-2026-11-03T142215.png
security:
- kind: authentication
  name: resolvedmarkets-com Authentication
  slug: resolvedmarkets-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: resolvedmarkets-com Domain Security
  slug: resolvedmarkets-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-data-skill
  slug: resolvedmarkets-com-get-data-skill
  url: https://artifacts.apis.io/resolvedmarkets-com/skills/resolvedmarkets-com-get-data-skill.md
slug: resolvedmarkets-com
tags:
- Data
- Finance
- Prediction Markets
- Backtesting
website: https://resolvedmarkets.com/
---
