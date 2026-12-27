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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 28.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://liquidmap.io/api
  baseurl_source: declared
  description: 'Free public JSON API (and CSV twin) returning the largest buy and sell order book walls for BTC, ETH, SOL, XRP, BNB and DOGE summed across order books from ten exchanges, with price, size in coin and '
  name: liquidmap Free Order Book Walls API
  slug: order-book-walls-api
- description: Remote Streamable HTTP MCP server exposing read-only crypto order flow tools (market snapshot, order book walls, big trades, candles with footprint, CVD and futures) to Claude, ChatGPT, Cursor and Cla
  name: liquidmap MCP Server
  slug: mcp-server
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/liquidmap-io/rate-limits/liquidmap-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/liquidmap-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/liquidmap-io/plans/liquidmap-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liquidmap-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/liquidmap-io/rules/liquidmap-io-rules.yml
  title: ''
  type: Spectral
  url: rules/liquidmap-io-rules.yml
- group: design
  href: https://artifacts.apis.io/liquidmap-io/json-ld/liquidmap-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/liquidmap-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/liquidmap-io/vocabulary/liquidmap-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/liquidmap-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/liquidmap-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/liquidmap-io/data-model/liquidmap-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/liquidmap-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/liquidmap-io/components/liquidmap-io-components.yml
  title: ''
  type: Components
  url: components/liquidmap-io-components.yml
- group: design
  href: https://artifacts.apis.io/liquidmap-io/conventions/liquidmap-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/liquidmap-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/liquidmap-io/authentication/liquidmap-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liquidmap-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/liquidmap-io/errors/liquidmap-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/liquidmap-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/liquidmap-io/conformance/liquidmap-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liquidmap-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/liquidmap-io/overlays/liquidmap-io-order-book-walls-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/liquidmap-io-order-book-walls-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/liquidmap-io/llms/liquidmap-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liquidmap-io-llms.txt
- group: build
  href: https://artifacts.apis.io/liquidmap-io/mcp/liquidmap-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/liquidmap-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/liquidmap-io/mcp/liquidmap-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/liquidmap-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/liquidmap-io/well-known/liquidmap-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liquidmap-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/liquidmap-io/hosts/liquidmap-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/liquidmap-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/liquidmap-io/integrations/liquidmap-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/liquidmap-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/liquidmap-io/vendors/liquidmap-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/liquidmap-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/liquidmap-io/security/liquidmap-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liquidmap-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liquidmap.io/
- group: docs
  title: ''
  type: Documentation
  url: https://liquidmap.io/en/free-crypto-order-book-api
- group: commercial
  title: ''
  type: Pricing
  url: https://liquidmap.io/pase
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liquidmap.io/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liquidmap.io/privacidad
- group: company
  title: ''
  type: Newsroom
  url: https://liquidmap.io/en/press
- group: other
  title: Big BTC trades RSS feed
  type: DataFeed
  url: https://liquidmap.io/big-trades.xml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://liquidmap.io/privacidad
- group: other
  title: ''
  type: Subprocessors
  url: https://liquidmap.io/privacidad
created: '2026-12-25'
description: 'liquidmap is a browser-based crypto order flow terminal: an order book heatmap that sums order books from Binance, OKX, Bybit, Kraken, Bitfinex, Coinbase, Bitstamp, Gemini, Deribit and Gate, big-trade bursts with absorption verdicts, footprint candles, spot and perpetual CVD, open interest, funding and liquidations for BTC, ETH, SOL, XRP, BNB, DOGE, ZEC and NEAR against USDT. It reads only public market data and never connects to a user''s exchange account. Developers get a free, keyless JSON/CSV order book walls API with open CORS, a Pine script feed for TradingView, an RSS feed of big trades, an embeddable widget, and a remote read-only MCP server (OAuth with a liquidmap account) for Claude, ChatGPT and Cursor.'
image: https://liquidmap.io/api/og/home-en?v=2996990
json_schemas:
- name: GetApiMurosPublicosResponse
  property_count: 11
  slug: liquidmap-io-get-api-muros-publicos-response
jsonld:
- class_count: 1
  name: Liquidmap Io Context
  property_count: 11
  slug: liquidmap-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at liquidmap.io over streamable HTTP requiring OAuth; 6 tools listed.
  name: liquidmap MCP Server
  slug: liquidmap
modified: '2026-12-25'
name: liquidmap
nav: Providers
network: true
overview: 'liquidmap is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Free Order Book Walls API, and 1 more. Tagged areas include Company, Cryptocurrency, Market Data, Order Book, and Trading.


  The liquidmap catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  liquidmap''s developer surface includes authentication, documentation, pricing, and 27 more developer resources.'
plans:
- name: liquidmap Plans Pricing
  plan_count: 4
  slug: liquidmap-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: liquidmap Rate Limits
  slug: liquidmap-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: liquidmap API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: liquidmap-io-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 20.6
      score: 31.1
      weight: 0.15
    base: 35.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.96
  coverage:
    artifact_dirs: 24
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 22.1
    developer_ergonomics: 34.3
    discoverability: 76.7
    operational_transparency: 19.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: liquidmap Authentication
  slug: liquidmap-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: liquidmap Domain Security
  slug: liquidmap-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: read-order-book-walls
  slug: liquidmap-io-read-order-book-walls
  url: https://artifacts.apis.io/liquidmap-io/skills/liquidmap-io-read-order-book-walls.md
slug: liquidmap-io
tags:
- Company
- Cryptocurrency
- Market Data
- Order Book
- Trading
- MCP
- Orderflow
- Bitcoin
website: https://liquidmap.io/
---
