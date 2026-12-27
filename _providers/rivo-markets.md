---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: RivoMarkets Agentic Access
  operation_count: 22
  slug: rivo-markets-agentic-access
  summary_line: 22 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.rivo.markets
  baseurl_source: declared
  description: The backtest API from RivoMarkets — 1 operation(s) for backtest.
  name: RivoMarkets Backtest API
  slug: rivo-markets-backtest-api
- baseURL: https://api.rivo.markets
  baseurl_source: declared
  description: The create-bot API from RivoMarkets — 1 operation(s) for create-bot.
  name: RivoMarkets Create Bot API
  slug: rivo-markets-create-bot-api
- baseURL: https://api.rivo.markets
  baseurl_source: declared
  description: The delete-bot API from RivoMarkets — 1 operation(s) for delete-bot.
  name: RivoMarkets Delete Bot API
  slug: rivo-markets-delete-bot-api
- baseURL: https://api.rivo.markets
  baseurl_source: declared
  description: The download-bot-trades API from RivoMarkets — 1 operation(s) for download-bot-trades.
  name: RivoMarkets Download Bot Trades API
  slug: rivo-markets-download-bot-trades-api
- baseURL: https://api.rivo.markets
  baseurl_source: declared
  description: The get-bot API from RivoMarkets — 1 operation(s) for get-bot.
  name: RivoMarkets Get Bot API
  slug: rivo-markets-get-bot-api
- baseURL: https://api.rivo.markets
  baseurl_source: declared
  description: The get-market API from RivoMarkets — 1 operation(s) for get-market.
  name: RivoMarkets Get Market API
  slug: rivo-markets-get-market-api
- baseURL: https://api.rivo.markets
  baseurl_source: declared
  description: The get-paper-account API from RivoMarkets — 1 operation(s) for get-paper-account.
  name: RivoMarkets Get Paper Account API
  slug: rivo-markets-get-paper-account-api
- baseURL: https://api.rivo.markets
  baseurl_source: declared
  description: The get-trader API from RivoMarkets — 1 operation(s) for get-trader.
  name: RivoMarkets Get Trader API
  slug: rivo-markets-get-trader-api
- baseURL: https://api.rivo.markets
  baseurl_source: declared
  description: The list-bots API from RivoMarkets — 1 operation(s) for list-bots.
  name: RivoMarkets List Bots API
  slug: rivo-markets-list-bots-api
- baseURL: https://api.rivo.markets
  baseurl_source: declared
  description: The list-markets API from RivoMarkets — 1 operation(s) for list-markets.
  name: RivoMarkets List Markets API
  slug: rivo-markets-list-markets-api
- baseURL: https://api.rivo.markets
  baseurl_source: declared
  description: The list-moves API from RivoMarkets — 1 operation(s) for list-moves.
  name: RivoMarkets List Moves API
  slug: rivo-markets-list-moves-api
- baseURL: https://api.rivo.markets
  baseurl_source: declared
  description: The list-positions API from RivoMarkets — 1 operation(s) for list-positions.
  name: RivoMarkets List Positions API
  slug: rivo-markets-list-positions-api
- baseURL: https://api.rivo.markets
  baseurl_source: declared
  description: The list-traders API from RivoMarkets — 1 operation(s) for list-traders.
  name: RivoMarkets List Traders API
  slug: rivo-markets-list-traders-api
- baseURL: https://api.rivo.markets
  baseurl_source: declared
  description: The list-trades API from RivoMarkets — 1 operation(s) for list-trades.
  name: RivoMarkets List Trades API
  slug: rivo-markets-list-trades-api
- baseURL: https://api.rivo.markets
  baseurl_source: declared
  description: The place-paper-order API from RivoMarkets — 1 operation(s) for place-paper-order.
  name: RivoMarkets Place Paper Order API
  slug: rivo-markets-place-paper-order-api
- baseURL: https://api.rivo.markets
  baseurl_source: declared
  description: The preview API from RivoMarkets — 5 operation(s) for preview.
  name: RivoMarkets Preview API
  slug: rivo-markets-preview-api
- baseURL: https://api.rivo.markets
  baseurl_source: declared
  description: The stream API from RivoMarkets — 1 operation(s) for stream.
  name: RivoMarkets Stream API
  slug: rivo-markets-stream-api
- baseURL: https://api.rivo.markets
  baseurl_source: declared
  description: The update-bot API from RivoMarkets — 1 operation(s) for update-bot.
  name: RivoMarkets Update Bot API
  slug: rivo-markets-update-bot-api
artifact_total: 25
asyncapis:
- description: ''
  name: Rivo Markets Webhooks
  slug: rivo-markets-webhooks
common:
- group: other
  href: https://artifacts.apis.io/rivo-markets/capabilities/rivo-markets-capability-edges.yml
  title: RivoMarkets Business Capability Map
  type: CapabilityMap
  url: capabilities/rivo-markets-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rivo-markets/agentic-access/rivo-markets-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rivo-markets-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/rivo-markets/rate-limits/rivo-markets-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rivo-markets-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rivo-markets/plans/rivo-markets-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rivo-markets-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rivo-markets/rules/rivo-markets-rules.yml
  title: ''
  type: Spectral
  url: rules/rivo-markets-rules.yml
- group: design
  href: https://artifacts.apis.io/rivo-markets/vocabulary/rivo-markets-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rivo-markets-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rivo-markets/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rivo-markets/asyncapi/rivo-markets-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rivo-markets-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rivo-markets/conventions/rivo-markets-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rivo-markets-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rivo-markets/authentication/rivo-markets-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rivo-markets-authentication.yml
- group: design
  href: https://artifacts.apis.io/rivo-markets/errors/rivo-markets-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rivo-markets-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rivo-markets/conformance/rivo-markets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rivo-markets-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rivo-markets/llms/rivo-markets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rivo-markets-llms.txt
- group: agent
  href: https://artifacts.apis.io/rivo-markets/well-known/rivo-markets-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rivo-markets-well-known.yml
- group: other
  href: https://artifacts.apis.io/rivo-markets/hosts/rivo-markets-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rivo-markets-hosts.yml
- group: other
  href: https://artifacts.apis.io/rivo-markets/vendors/rivo-markets-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rivo-markets-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://rivo.markets/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.rivo.markets\
- group: docs
  title: ''
  type: APIReference
  url: https://rivo.markets/llms.txt
- group: auth
  href: https://artifacts.apis.io/rivo-markets/security/rivo-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rivo-markets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rivo.markets/
- group: docs
  title: ''
  type: Documentation
  url: https://rivo.markets/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://rivo.markets/pricing
- group: start
  title: ''
  type: SignUp
  url: https://rivo.markets/sign-up
- group: operate
  title: ''
  type: Roadmap
  url: https://rivo.markets/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rivo.markets/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rivo.markets/terms
created: '2026-11-23'
description: RivoMarkets provides a prediction market terminal and trading bots that allow users to copy top traders on platforms like Kalshi and Polymarket. It offers market data, bot automation, and a developer API for integrating third‑party prediction market information. The service includes tools for backtesting, live trading, and portfolio management, targeting crypto, sports, and financial event markets.
image: https://rivo.markets/opengraph-image?f71f634df7af426b
layout: provider
modified: '2026-11-23'
name: RivoMarkets
nav: Providers
network: true
overview: 'RivoMarkets publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Backtest API, Create Bot API, Delete Bot API, and 15 more. Tagged areas include Prediction Markets, Trading Terminal, Copy Trading, Bots, and Backtesting.


  The RivoMarkets catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  RivoMarkets'' developer surface includes authentication, getting-started guide, API reference, documentation, pricing, signup flow, and 21 more developer resources.'
plans:
- name: RivoMarkets Plans Pricing
  plan_count: 2
  slug: rivo-markets-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 4
  name: RivoMarkets Rate Limits
  slug: rivo-markets-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: RivoMarkets API Rules
  rule_count: 48
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 6
  slug: rivo-markets-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.14
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 61.2
    developer_ergonomics: 50.5
    discoverability: 83.9
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RivoMarkets Authentication
  slug: rivo-markets-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RivoMarkets Domain Security
  slug: rivo-markets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rivo-markets
tags:
- Prediction Markets
- Trading Terminal
- Copy Trading
- Bots
- Backtesting
- Market Data
website: https://rivo.markets/
---
