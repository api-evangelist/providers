---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Slay Money Agentic Access
  operation_count: 69
  slug: slay-money-agentic-access
  summary_line: 69 operations · 27 acting
api_count: 1
apis:
- baseURL: https://api.slay.money/api/predict
  baseurl_source: declared
  description: 'The signed-in user: account, Slay ID, Points.'
  name: Slay Money Account API
  slug: slay-money-account-api
- baseURL: https://api.slay.money/api/predict
  baseurl_source: declared
  description: Bring money in from other networks or by card, and see every deposit.
  name: Slay Money Deposits API
  slug: slay-money-deposits-api
- baseURL: https://api.slay.money/api/predict
  baseurl_source: declared
  description: OpenID Connect discovery for Magic (Slay as Magic's identity provider).
  name: Slay Money Identity provider API
  slug: slay-money-identity-provider-api
- baseURL: https://api.slay.money/api/predict
  baseurl_source: declared
  description: Every live market on Hyperliquid HIP-4 and Polymarket in one list, with each market on both venues linked option by option; any side's order book and price history. Public, no session, CORS open. Serv
  name: Slay Money Market data API
  slug: slay-money-market-data-api
- baseURL: https://api.slay.money/api/predict
  baseurl_source: declared
  description: Market data Hyperliquid no longer serves, such as settled markets.
  name: Slay Money Markets API
  slug: slay-money-markets-api
- baseURL: https://api.slay.money/api/predict
  baseurl_source: declared
  description: Endpoints browsers and payment providers call on their own.
  name: Slay Money Platform API
  slug: slay-money-platform-api
- baseURL: https://api.slay.money/api/predict
  baseurl_source: declared
  description: 'Polymarket''s markets in Slay''s market shape: the catalog the app lists, search across every live event, a category''s next page, one event by id, and the price to beat of a timed Up or Down market. Pub'
  name: Slay Money Polymarket API
  slug: slay-money-polymarket-api
- baseURL: https://api.slay.money/api/predict
  baseurl_source: declared
  description: 'Get a session: email or Slay ID with a one-time code, or Google / Telegram through Magic.'
  name: Slay Money Sign In API
  slug: slay-money-sign-in-api
- baseURL: https://api.slay.money/api/predict
  baseurl_source: declared
  description: Public profiles, the follow graph and the leaderboard.
  name: Slay Money Social API
  slug: slay-money-social-api
- baseURL: https://api.slay.money/api/predict
  baseurl_source: declared
  description: 'Bet on Hyperliquid and Polymarket from your own scripts: `POST /trade/buy` with a market in plain words (`btc 5m`) and an outcome (`up`). Slay finds the market, picks the venue that pays more and plac'
  name: Slay Money Trading API
  slug: slay-money-trading-api
- baseURL: https://api.slay.money/api/predict
  baseurl_source: declared
  description: Map the user's Magic wallet to their Slay ID, and Magic's identity bridge.
  name: Slay Money Wallet API
  slug: slay-money-wallet-api
- baseURL: https://api.slay.money/api/predict
  baseurl_source: declared
  description: Move Cash out to any network, signed by the user's own wallet.
  name: Slay Money Withdrawals API
  slug: slay-money-withdrawals-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/slay-money/agentic-access/slay-money-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/slay-money-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/slay-money/rate-limits/slay-money-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/slay-money-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/slay-money/rules/slay-money-rules.yml
  title: ''
  type: Spectral
  url: rules/slay-money-rules.yml
- group: design
  href: https://artifacts.apis.io/slay-money/json-ld/slay-money-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/slay-money-context.jsonld
- group: design
  href: https://artifacts.apis.io/slay-money/vocabulary/slay-money-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slay-money-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/slay-money/data-model/slay-money-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slay-money-data-model.yml
- group: design
  href: https://artifacts.apis.io/slay-money/errors/slay-money-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/slay-money-problem-types.yml
- group: design
  href: https://artifacts.apis.io/slay-money/conformance/slay-money-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slay-money-conformance.yml
- group: agent
  href: https://artifacts.apis.io/slay-money/llms/slay-money-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slay-money-llms.txt
- group: build
  href: https://artifacts.apis.io/slay-money/mcp/slay-money-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/slay-money-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/slay-money/mcp/slay-money-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/slay-money-mcp.yml
- group: other
  href: https://artifacts.apis.io/slay-money/hosts/slay-money-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slay-money-hosts.yml
- group: other
  href: https://artifacts.apis.io/slay-money/vendors/slay-money-vendors.yml
  title: ''
  type: Vendors
  url: vendors/slay-money-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.slay.money/support
- group: auth
  title: ''
  type: Security
  url: https://www.slay.money/api/security
- group: start
  title: ''
  type: Login
  url: https://www.slay.money/api/sign-in
- group: auth
  href: https://artifacts.apis.io/slay-money/authentication/slay-money-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slay-money-authentication.yml
- group: auth
  href: https://artifacts.apis.io/slay-money/security/slay-money-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slay-money-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.slay.money
- group: docs
  title: ''
  type: Documentation
  url: https://www.slay.money/api
created: '2026-12-12'
description: Slay Money provides a unified platform for prediction markets, aggregating Polymarket and Hyperliquid HIP‑4. Users can search markets, obtain quotes across both order books, and place trades using $1,000 of practice money for bots and AI experimentation. The service routes orders to the best price, keeping funds in the user’s wallet, and offers API access for developers to integrate market data and trading functionality.
image: https://www.slay.money/opengraph-image?ce77e26a938e5891
json_schemas:
- name: Deposit
  property_count: 7
  slug: slay-money-deposit
- name: LeaderboardRow
  property_count: 5
  slug: slay-money-leaderboard-row
- name: Me
  property_count: 9
  slug: slay-money-me
- name: PmMarket
  property_count: 17
  slug: slay-money-pm-market
- name: Points
  property_count: 3
  slug: slay-money-points
- name: PublicProfile
  property_count: 8
  slug: slay-money-public-profile
jsonld:
- class_count: 11
  name: Slay Money Context
  property_count: 56
  slug: slay-money-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.slay.money requiring an API key.
  name: Slay Money MCP Server
  slug: slay-money-mcp-yml
modified: '2026-12-12'
name: Slay Money
nav: Providers
network: true
overview: 'Slay Money publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Deposits API, Identity provider API, and 9 more. Tagged areas include Company, Prediction-Market, Cryptocurrency, and Trading.


  The Slay Money catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Slay Money''s developer surface includes support, authentication, documentation, and 17 more developer resources.'
random_paper: 38
rate_limits:
- limit_count: 22
  name: Slay Money Rate Limits
  slug: slay-money-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Slay Money API Rules
  rule_count: 51
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 7
  slug: slay-money-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.26
      facet: regulatory
      mean: 20.6
      score: 18.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.04
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 25.6
    discoverability: 66.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Slay Money Authentication
  slug: slay-money-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Slay Money Domain Security
  slug: slay-money-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: slay-money
tags:
- Company
- Prediction-Market
- Cryptocurrency
- Trading
website: https://www.slay.money
---
