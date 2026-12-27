---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 3
  name: Chord Agentic Access
  operation_count: 141
  slug: getchord-xyz-agentic-access
  summary_line: 141 operations · 20 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: Your key, and the service's own health.
  name: Chord Account and health API
  slug: getchord-xyz-account-and-health-api
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: 'What an agent starts from: the chain directory (which capability lives on which route, per chain), the hosted MCP server, per-chain health, the public status history, and how much agent traffic each c'
  name: Chord Agents and status API
  slug: getchord-xyz-agents-and-status-api
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: 'Arc (chain 5042): chain totals, every token traded, launches, launchers, holders — from Chord''s own rollup and index tables.'
  name: Chord Arc data API
  slug: getchord-xyz-arc-data-api
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: The analyst agent over the Arc index, its picks and research notes.
  name: Chord Ask agent API
  slug: getchord-xyz-ask-agent-api
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: 'Avalanche C-Chain (43114), Base (8453), BNB Chain (56), Arbitrum One (42161) and Ethereum (1): chain totals, the 24-hour token board, prints, one token''s tape, venue share and a wallet''s PnL, from Cho'
  name: Chord Avalanche, Base, BNB Chain API
  slug: getchord-xyz-avalanche-base-bnb-chain-api
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: 'Bar-close strategy backtests over Chord''s stored candles: any Hyperliquid perp, 13 FX pairs and metals. Simulated, nothing is traded.'
  name: Chord Backtests API
  slug: getchord-xyz-backtests-api
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: Circle CCTP fast transfer to Arc, and LI.FI routes from 60+ chains.
  name: Chord Bridge API
  slug: getchord-xyz-bridge-api
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: 'Liquidity: events, pools ranked for providers, positions valued live, LP leaderboard, range planning and backtests, alerts.'
  name: Chord Liquidity API
  slug: getchord-xyz-liquidity-api
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: One quote and one unsigned transaction on any Chord chain, for agents. Chord's own router answers first; a third-party aggregator (KyberSwap, Monorail, LI.FI, Relay) only when Chord fails, never for a
  name: Chord Meta aggregator API
  slug: getchord-xyz-meta-aggregator-api
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: The Chord points program on Arc.
  name: Chord Points API
  slug: getchord-xyz-points-api
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: One wallet's holdings and 24h / 7d / 30d PnL on every chain and Solana by one rule, its swaps across chains, and the older per-chain average-cost PnL, trade history and daily calendar.
  name: Chord Portfolio API
  slug: getchord-xyz-portfolio-api
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: Best-route quotes across every venue on the chain, and the unsigned transaction to execute them.
  name: Chord Quote and swap API
  slug: getchord-xyz-quote-and-swap-api
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: 'Robinhood Chain (chain 4663): chain totals, tokens and tokenized stocks from the rollup tables.'
  name: Chord Robinhood Chain data API
  slug: getchord-xyz-robinhood-chain-data-api
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: 'Solana, read-only: chain totals, the 24-hour token board, search, one token''s stats, prints, candles and traders, the day''s trader board, a wallet''s PnL, and liquidity (LP pools, positions, events, LP'
  name: Chord Solana data API
  slug: getchord-xyz-solana-data-api
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: 'Solana swaps, open to everyone: every quote builds Chord''s own route (Raydium, Orca, Meteora, pump.fun, PumpSwap) and Jupiter''s for the wallet, simulates them, and returns the one that leaves the wall'
  name: Chord Solana swaps API
  slug: getchord-xyz-solana-swaps-api
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: Server-sent events and the public WebSocket.
  name: Chord Streaming API
  slug: getchord-xyz-streaming-api
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: 'Chord''s safety report for one token on its eight EVM chains or Solana: its own contract scan and buy-then-sell simulation, GoPlus (Powered by Go+ Security), Sourcify, RugCheck and Chord''s tape, one ve'
  name: Chord Token safety API
  slug: getchord-xyz-token-safety-api
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: Curated lists, candles, trade tapes, windowed stats and logos. Address-keyed routes serve both chains.
  name: Chord Tokens and charts API
  slug: getchord-xyz-tokens-and-charts-api
- baseURL: https://api.getchord.xyz/v1
  baseurl_source: declared
  description: Wallets ranked from the tape by a skill-adjusted score, with routers and bots removed.
  name: Chord Top wallets API
  slug: getchord-xyz-top-wallets-api
artifact_total: 59
common:
- group: other
  href: https://artifacts.apis.io/getchord-xyz/capabilities/getchord-xyz-capability-edges.yml
  title: Chord Business Capability Map
  type: CapabilityMap
  url: capabilities/getchord-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/getchord-xyz/agentic-access/getchord-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getchord-xyz-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/getchord-xyz/rate-limits/getchord-xyz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getchord-xyz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getchord-xyz/plans/getchord-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getchord-xyz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getchord-xyz/rules/getchord-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/getchord-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/getchord-xyz/json-ld/getchord-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getchord-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/getchord-xyz/vocabulary/getchord-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getchord-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getchord-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getchord-xyz/data-model/getchord-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getchord-xyz-data-model.yml
- group: operate
  href: https://artifacts.apis.io/getchord-xyz/changelog/getchord-xyz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getchord-xyz-changelog.yml
- group: auth
  href: https://artifacts.apis.io/getchord-xyz/authentication/getchord-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getchord-xyz-authentication.yml
- group: design
  href: https://artifacts.apis.io/getchord-xyz/errors/getchord-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getchord-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getchord-xyz/conformance/getchord-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getchord-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getchord-xyz/llms/getchord-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getchord-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/getchord-xyz/well-known/getchord-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getchord-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/getchord-xyz/hosts/getchord-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getchord-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/getchord-xyz/vendors/getchord-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getchord-xyz-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://getchord.xyz/docs/get-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://getchord.xyz/docs/resources/changelog/
- group: auth
  href: https://artifacts.apis.io/getchord-xyz/security/getchord-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getchord-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getchord.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://getchord.xyz/developer
- group: docs
  title: ''
  type: APIReference
  url: https://getchord.xyz/developer
- group: commercial
  title: ''
  type: Pricing
  url: https://getchord.xyz/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getchord.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getchord.xyz/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://getchord.xyz/status
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getchord.xyz/.well-known/agent-skills/index.json
created: '2026-11-09'
description: Chord is an AI-powered trading desk offering a non-custodial trading API. Users can ask about any token, stock, perpetual contract, or gold, and receive natural‑language answers based on on‑chain swaps, order books, and news. The platform aims to make trading one tap away in a user's wallet, providing market data and execution via a simple API.
image: https://getchord.xyz/chord/og.png?v=20261019
json_schemas:
- name: AgentCounts
  property_count: 6
  slug: getchord-xyz-agent-counts
- name: ArcGraduatedRow
  property_count: 28
  slug: getchord-xyz-arc-graduated-row
- name: ArcTokenRow
  property_count: 23
  slug: getchord-xyz-arc-token-row
- name: ArcTrendingRow
  property_count: 28
  slug: getchord-xyz-arc-trending-row
- name: Candle
  property_count: 6
  slug: getchord-xyz-candle
- name: ChainCoverage
  property_count: 2
  slug: getchord-xyz-chain-coverage
- name: ChainTokenRow
  property_count: 16
  slug: getchord-xyz-chain-token-row
- name: ChainVenueShare
  property_count: 5
  slug: getchord-xyz-chain-venue-share
- name: Coverage
  property_count: 5
  slug: getchord-xyz-coverage
- name: IngestFloor
  property_count: 2
  slug: getchord-xyz-ingest-floor
- name: LauncherStat
  property_count: 15
  slug: getchord-xyz-launcher-stat
- name: LpLeaderRow
  property_count: 18
  slug: getchord-xyz-lp-leader-row
- name: MetaQuote
  property_count: 23
  slug: getchord-xyz-meta-quote
- name: PnlToken
  property_count: 13
  slug: getchord-xyz-pnl-token
- name: PoolListRow
  property_count: 30
  slug: getchord-xyz-pool-list-row
- name: PortfolioActivityItem
  property_count: 10
  slug: getchord-xyz-portfolio-activity-item
- name: Portfolio
  property_count: 5
  slug: getchord-xyz-portfolio
- name: PositionsAnswer
  property_count: 7
  slug: getchord-xyz-positions-answer
- name: QuoteResponse
  property_count: 18
  slug: getchord-xyz-quote-response
- name: RhStockRow
  property_count: 22
  slug: getchord-xyz-rh-stock-row
- name: RhTokenRow
  property_count: 19
  slug: getchord-xyz-rh-token-row
- name: SmartWallet
  property_count: 18
  slug: getchord-xyz-smart-wallet
- name: SolTokenRow
  property_count: 18
  slug: getchord-xyz-sol-token-row
- name: SolTradeQuote
  property_count: 28
  slug: getchord-xyz-sol-trade-quote
- name: StatsWindow
  property_count: 9
  slug: getchord-xyz-stats-window
- name: SwapTx
  property_count: 5
  slug: getchord-xyz-swap-tx
- name: TokenRiskReport
  property_count: 12
  slug: getchord-xyz-token-risk-report
- name: TradeRow
  property_count: 9
  slug: getchord-xyz-trade-row
jsonld:
- class_count: 42
  name: Getchord Xyz Context
  property_count: 345
  slug: getchord-xyz-context
layout: provider
modified: '2026-11-09'
name: Chord
nav: Providers
network: true
overview: 'Chord publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account and health API, Agents and status API, Arc data API, and 16 more. Tagged areas include Finance, Trading, Artificial Intelligence, and Cryptocurrency.


  The Chord catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Chord''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, pricing, and 22 more developer resources.'
plans:
- name: Chord Plans Pricing
  plan_count: 3
  slug: getchord-xyz-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Chord Rate Limits
  slug: getchord-xyz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Chord API Rules
  rule_count: 60
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 10
  slug: getchord-xyz-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 20.6
      score: 22.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.07
  coverage:
    artifact_dirs: 25
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 73.8
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getchord-xyz/getchord-xyz-2026-12-08T212021.png
security:
- kind: authentication
  name: Chord Authentication
  slug: getchord-xyz-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Chord Domain Security
  slug: getchord-xyz-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: getchord-xyz-bridge2-relay
  slug: getchord-xyz-bridge2-relay
  url: https://artifacts.apis.io/getchord-xyz/skills/getchord-xyz-bridge2-relay.md
- name: getchord-xyz-meta-trade
  slug: getchord-xyz-meta-trade
  url: https://artifacts.apis.io/getchord-xyz/skills/getchord-xyz-meta-trade.md
- name: getchord-xyz-quote-and-swap
  slug: getchord-xyz-quote-and-swap
  url: https://artifacts.apis.io/getchord-xyz/skills/getchord-xyz-quote-and-swap.md
- name: getchord-xyz-solana-swaps
  slug: getchord-xyz-solana-swaps
  url: https://artifacts.apis.io/getchord-xyz/skills/getchord-xyz-solana-swaps.md
- name: getchord-xyz-watch-wallet-positions
  slug: getchord-xyz-watch-wallet-positions
  url: https://artifacts.apis.io/getchord-xyz/skills/getchord-xyz-watch-wallet-positions.md
slug: getchord-xyz
tags:
- Finance
- Trading
- Artificial Intelligence
- Cryptocurrency
website: https://getchord.xyz/
---
