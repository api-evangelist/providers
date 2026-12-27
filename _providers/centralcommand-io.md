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
  - sandbox
  trial: false
  try_now: true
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Central Command Agentic Access
  operation_count: 26
  slug: centralcommand-io-agentic-access
  summary_line: 26 operations · 26 acting
api_count: 1
apis:
- description: Sends trade signals from TradingView alerts, scripts or webhooks into a member's signal bots, which execute them on the connected BloFin account; the bot_id in the JSON body routes and authenticates t
  name: Central Command Signal API
  slug: signal-api
- baseURL: https://rtcelwjnrbmfmrywacky.supabase.co/functions/v1/x402-gateway
  baseurl_source: declared
  description: AI-powered autonomous trading agents with analysis and execution
  name: Central Command AI API
  slug: centralcommand-io-ai-api
- baseURL: https://rtcelwjnrbmfmrywacky.supabase.co/functions/v1/x402-gateway
  baseurl_source: declared
  description: 'Trade execution infrastructure: smart orders, exchange proxies'
  name: Central Command Execution API
  slug: centralcommand-io-execution-api
- baseURL: https://rtcelwjnrbmfmrywacky.supabase.co/functions/v1/x402-gateway
  baseurl_source: declared
  description: 'Real-time market data feeds: derivatives, sentiment, macro, orderflow'
  name: Central Command Market Data API
  slug: centralcommand-io-market-data-api
- baseURL: https://rtcelwjnrbmfmrywacky.supabase.co/functions/v1/x402-gateway
  baseurl_source: declared
  description: Proprietary trading signals and counter-trade alpha intelligence
  name: Central Command Signals API
  slug: centralcommand-io-signals-api
- baseURL: https://rtcelwjnrbmfmrywacky.supabase.co/functions/v1/x402-gateway
  baseurl_source: declared
  description: 'Strategy development tools: backtesting, parsing, indicator generation'
  name: Central Command Strategy API
  slug: centralcommand-io-strategy-api
- baseURL: https://rtcelwjnrbmfmrywacky.supabase.co/functions/v1/x402-gateway
  baseurl_source: declared
  description: Multi-chain blockchain RPC access (Solana + EVM)
  name: Central Command Web3 API
  slug: centralcommand-io-web3-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/centralcommand-io/agentic-access/centralcommand-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/centralcommand-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/centralcommand-io/rate-limits/centralcommand-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/centralcommand-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/centralcommand-io/plans/centralcommand-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/centralcommand-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/centralcommand-io/rules/centralcommand-io-rules.yml
  title: ''
  type: Spectral
  url: rules/centralcommand-io-rules.yml
- group: design
  href: https://artifacts.apis.io/centralcommand-io/vocabulary/centralcommand-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/centralcommand-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/centralcommand-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/centralcommand-io/conventions/centralcommand-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/centralcommand-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/centralcommand-io/sandbox/centralcommand-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/centralcommand-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/centralcommand-io/errors/centralcommand-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/centralcommand-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/centralcommand-io/errors/centralcommand-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/centralcommand-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/centralcommand-io/conformance/centralcommand-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/centralcommand-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/centralcommand-io/overlays/centralcommand-io-x402-agent-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/centralcommand-io-x402-agent-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/centralcommand-io/llms/centralcommand-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/centralcommand-io-llms.txt
- group: build
  href: https://artifacts.apis.io/centralcommand-io/mcp/centralcommand-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/centralcommand-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/centralcommand-io/mcp/centralcommand-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/centralcommand-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/centralcommand-io/well-known/centralcommand-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/centralcommand-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/centralcommand-io/hosts/centralcommand-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/centralcommand-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/centralcommand-io/integrations/centralcommand-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/centralcommand-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/centralcommand-io/vendors/centralcommand-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/centralcommand-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/centralcommand-io/authentication/centralcommand-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/centralcommand-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/centralcommand-io/security/centralcommand-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/centralcommand-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://centralcommand.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://centralcommand.io/api
- group: docs
  title: ''
  type: Documentation
  url: https://centralcommand.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://centralcommand.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://centralcommand.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://centralcommand.io/blog
- group: operate
  title: ''
  type: Support
  url: https://centralcommand.io/feedback
- group: start
  title: ''
  type: SignUp
  url: https://centralcommand.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://centralcommand.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://centralcommand.io/privacy-policy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/tlefko/central-command-mcp
created: '2026-12-24'
description: Central Command is a free crypto trading terminal and AI trading agent platform that runs on a user's own BloFin account. It offers charts, a live order book and risk-based orders (market, limit, TWAP, grid and EZ sizing) for BloFin perpetual futures, plus agents that trade rules written in plain English after backtesting and paper trading. Market data (funding, open interest, positioning, liquidations, ETF flows) is exposed to AI clients over MCP and through an x402 pay-per-call API marketplace.
image: https://centralcommand.io/og-card.png?v=2
layout: provider
mcp_servers:
- description: 'Pay-per-use crypto trading MCP: market-intel packs, sanitized fade signals, funding/liquidations, backtests, AI agent strategy console, and position sizing via x402 micropayments on Base USDC. Free ti'
  name: Central Command MCP Server
  slug: central-command-x402
modified: '2026-12-24'
name: Central Command
nav: Providers
network: true
overview: 'Central Command publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including AI API, Execution API, Market Data API, and 4 more. Tagged areas include Company, Cryptocurrency, Trading, AI Agents, and MCP.


  The Central Command catalog on APIs.io includes 1 Spectral governance ruleset.


  Central Command''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, support, and 25 more developer resources.'
plans:
- name: Central Command Plans Pricing
  plan_count: 4
  slug: centralcommand-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 30
  name: Central Command Rate Limits
  slug: centralcommand-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Central Command API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: centralcommand-io-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.64
  coverage:
    artifact_dirs: 24
    catalog_earned: 61.8
    catalog_earned_first_party: 24.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 60.7
    developer_ergonomics: 64.5
    discoverability: 66.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Central Command Authentication
  slug: centralcommand-io-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Central Command Domain Security
  slug: centralcommand-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: backtest-strategy
  slug: centralcommand-io-backtest-strategy
  url: https://artifacts.apis.io/centralcommand-io/skills/centralcommand-io-backtest-strategy.md
- name: execute-trade
  slug: centralcommand-io-execute-trade
  url: https://artifacts.apis.io/centralcommand-io/skills/centralcommand-io-execute-trade.md
- name: market-context
  slug: centralcommand-io-market-context
  url: https://artifacts.apis.io/centralcommand-io/skills/centralcommand-io-market-context.md
slug: centralcommand-io
tags:
- Company
- Cryptocurrency
- Trading
- AI Agents
- MCP
- Market Data
- x402
website: https://centralcommand.io/
---
