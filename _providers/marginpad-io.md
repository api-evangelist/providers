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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 31.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 3
  name: MarginPad Agentic Access
  operation_count: 66
  slug: marginpad-io-agentic-access
  summary_line: 66 operations · 13 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://marginpad.io
  baseurl_source: declared
  description: Liquidation price, position size, PnL, risk/reward, take-profit
  name: MarginPad Calculators API
  slug: marginpad-io-calculators-api
- baseURL: https://marginpad.io
  baseurl_source: declared
  description: Funding, open interest, long/short, liquidations (measured from exchange public feeds and MarginPad's own twelve-exchange liquidation collector)
  name: MarginPad Derivatives API
  slug: marginpad-io-derivatives-api
- baseURL: https://marginpad.io
  baseurl_source: declared
  description: Economic calendar, Fear & Greed, global stats, DeFi TVL
  name: MarginPad Macro API
  slug: marginpad-io-macro-api
- baseURL: https://marginpad.io
  baseurl_source: declared
  description: Live prices, candles, symbols
  name: MarginPad Market data API
  slug: marginpad-io-market-data-api
- baseURL: https://marginpad.io
  baseurl_source: declared
  description: Status & version
  name: MarginPad Meta API
  slug: marginpad-io-meta-api
- baseURL: https://marginpad.io
  baseurl_source: declared
  description: 'Live consolidated order book and trade tape, reconstructed by MarginPad from exchange websockets: resting depth at bp distances, a measured slippage curve, and the trade tape with the aggressor side. '
  name: MarginPad Order book API
  slug: marginpad-io-order-book-api
- baseURL: https://marginpad.io
  baseurl_source: declared
  description: Free simulated trading REST API (test your bot with no real money). Auth via X-API-Key.
  name: MarginPad Paper trading API
  slug: marginpad-io-paper-trading-api
- baseURL: https://marginpad.io
  baseurl_source: declared
  description: The Plans API from MarginPad — 1 operation(s) for plans.
  name: MarginPad Plans API
  slug: marginpad-io-plans-api
- baseURL: https://marginpad.io
  baseurl_source: declared
  description: 'Argentina (dólar cripto: USDT in pesos per exchange) and Brazil (Bitcoin and USDT in reais per exchange, ágio over the commercial dollar). Plain JSON, keyless.'
  name: MarginPad Regional quotes API
  slug: marginpad-io-regional-quotes-api
- baseURL: https://marginpad.io
  baseurl_source: declared
  description: Technically scored USDT-perp screener
  name: MarginPad Screener API
  slug: marginpad-io-screener-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/marginpad-io/capabilities/marginpad-io-capability-edges.yml
  title: MarginPad Business Capability Map
  type: CapabilityMap
  url: capabilities/marginpad-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/marginpad-io/agentic-access/marginpad-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marginpad-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/marginpad-io/rules/marginpad-io-rules.yml
  title: ''
  type: Spectral
  url: rules/marginpad-io-rules.yml
- group: design
  href: https://artifacts.apis.io/marginpad-io/json-ld/marginpad-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marginpad-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/marginpad-io/vocabulary/marginpad-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marginpad-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/marginpad-io/data-model/marginpad-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marginpad-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/marginpad-io/errors/marginpad-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/marginpad-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/marginpad-io/conformance/marginpad-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marginpad-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/marginpad-io/llms/marginpad-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marginpad-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/marginpad-io/mcp/marginpad-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/marginpad-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/marginpad-io/well-known/marginpad-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marginpad-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/marginpad-io/hosts/marginpad-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marginpad-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/marginpad-io/vendors/marginpad-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marginpad-io-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://marginpad.io/news/
- group: docs
  title: ''
  type: Documentation
  url: https://marginpad.io/guides/
- group: company
  title: ''
  type: Blog
  url: https://marginpad.io/blog/
- group: auth
  href: https://artifacts.apis.io/marginpad-io/authentication/marginpad-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marginpad-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/marginpad-io/security/marginpad-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marginpad-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marginpad.io/
- group: docs
  title: ''
  type: APIReference
  url: https://marginpad.io/trading-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://marginpad.io/paper-trade/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marginpad.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marginpad.io/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://marginpad.io/status/
- group: operate
  title: ''
  type: Support
  url: https://marginpad.io/contact/
created: '2026-11-17'
description: MarginPad provides a free crypto futures terminal that enables paper trading, live liquidation feeds, and a suite of calculators and bots without requiring deposit or KYC. Users can practice trading up to 120 crypto perpetual contracts, access real‑time market data, and earn rewards through seasonal challenges. The platform also offers educational guides, a community chat, and integrates with popular exchanges via referral links, positioning itself as a comprehensive, risk‑free learning environment for crypto traders.
image: https://marginpad.io/assets/og/home.jpg
json_schemas:
- name: Account
  property_count: 15
  slug: marginpad-io-account
- name: Balance
  property_count: 7
  slug: marginpad-io-balance
- name: CloseRequest
  property_count: 3
  slug: marginpad-io-close-request
- name: OpenRequest
  property_count: 10
  slug: marginpad-io-open-request
- name: Position
  property_count: 21
  slug: marginpad-io-position
- name: SimProfile
  property_count: 20
  slug: marginpad-io-sim-profile
jsonld:
- class_count: 21
  name: Marginpad Io Context
  property_count: 107
  slug: marginpad-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at marginpad.io.
  name: MarginPad MCP Server
  slug: marginpad-io-mcp-yml
modified: '2026-11-17'
name: MarginPad
nav: Providers
network: true
overview: 'MarginPad publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Calculators API, Derivatives API, Macro API, and 7 more. Tagged areas include Cryptocurrency, Trading, Education, and Paper Trading.


  The MarginPad catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MarginPad''s developer surface includes documentation, engineering blog, authentication, API reference, getting-started guide, support, and 19 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: MarginPad API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 7
  slug: marginpad-io-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 18.4
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.98
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 46.5
    discoverability: 68.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/marginpad-io/marginpad-io-2026-12-08T230112.png
security:
- kind: authentication
  name: MarginPad Authentication
  slug: marginpad-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MarginPad Domain Security
  slug: marginpad-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marginpad-io
tags:
- Cryptocurrency
- Trading
- Education
- Paper Trading
website: https://marginpad.io/
---
