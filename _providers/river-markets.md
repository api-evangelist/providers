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
  band: agent-aware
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: River Markets Agentic Access
  operation_count: 48
  slug: river-markets-agentic-access
  summary_line: 48 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.rivermarkets.com
  baseurl_source: declared
  description: The balance API from River Markets — 1 operation(s) for balance.
  name: River Markets Balance API
  slug: river-markets-balance-api
- baseURL: https://api.rivermarkets.com
  baseurl_source: declared
  description: 'Manage complex orders: conditional orders (take-profit and stop-loss), TWAP, and other advanced order types.'
  name: River Markets Complex Orders API
  slug: river-markets-complex-orders-api
- baseURL: https://api.rivermarkets.com
  baseurl_source: declared
  description: The fair-values API from River Markets — 2 operation(s) for fair-values.
  name: River Markets Fair Values API
  slug: river-markets-fair-values-api
- baseURL: https://api.rivermarkets.com
  baseurl_source: declared
  description: Retrieve trade execution history and fill details.
  name: River Markets Fills API
  slug: river-markets-fills-api
- baseURL: https://api.rivermarkets.com
  baseurl_source: declared
  description: The generic-assets API from River Markets — 3 operation(s) for generic-assets.
  name: River Markets Generic Assets API
  slug: river-markets-generic-assets-api
- baseURL: https://api.rivermarkets.com
  baseurl_source: declared
  description: Search and discover prediction markets across Kalshi and Polymarket.
  name: River Markets API
  slug: river-markets-markets-api
- baseURL: https://api.rivermarkets.com
  baseurl_source: declared
  description: Place and manage orders on prediction market exchanges.
  name: River Markets Orders API
  slug: river-markets-orders-api
- baseURL: https://api.rivermarkets.com
  baseurl_source: declared
  description: View current portfolio positions across all connected exchanges.
  name: River Markets Positions API
  slug: river-markets-positions-api
- baseURL: https://api.rivermarkets.com
  baseurl_source: declared
  description: Get historical price data and candlesticks from exchanges.
  name: River Markets Prices API
  slug: river-markets-prices-api
- baseURL: https://api.rivermarkets.com
  baseurl_source: declared
  description: Manage trading subaccounts. Each subaccount can have its own exchange credentials and positions.
  name: River Markets Subaccounts API
  slug: river-markets-subaccounts-api
- baseURL: https://api.rivermarkets.com
  baseurl_source: declared
  description: Recent trades for a market. Pairs with the /v1/ws/tradeprints WebSocket for live updates.
  name: River Markets Tradeprints API
  slug: river-markets-tradeprints-api
- baseURL: https://api.rivermarkets.com
  baseurl_source: declared
  description: The watchlists API from River Markets — 4 operation(s) for watchlists.
  name: River Markets Watchlists API
  slug: river-markets-watchlists-api
- baseURL: https://api.rivermarkets.com
  baseurl_source: declared
  description: The Order Books API from River Markets — 2 operation(s) for order books.
  name: River Markets Order Books API
  slug: river-markets-order-books-api
artifact_total: 33
asyncapis:
- description: 'Real-time WebSocket streams over wss://api.rivermarkets.com. Client frames are JSON text; server frames are orjson-serialized UTF-8 bytes. Handshake auth uses the Ed25519 signed-request flow moved to '
  name: River Markets Streaming API
  slug: river-markets-streaming-asyncapi
collections:
- collection_type: open
  name: River Markets balance API
  slug: open-river-markets-balance-api
- collection_type: open
  name: River Markets balance complex-orders API
  slug: open-river-markets-complex-orders-api
- collection_type: open
  name: River Markets balance fair-values API
  slug: open-river-markets-fair-values-api
- collection_type: open
  name: River Markets balance fills API
  slug: open-river-markets-fills-api
- collection_type: open
  name: River Markets balance generic-assets API
  slug: open-river-markets-generic-assets-api
- collection_type: open
  name: River balance markets API
  slug: open-river-markets-markets-api
- collection_type: open
  name: River Markets balance orderbooks API
  slug: open-river-markets-orderbooks-api
- collection_type: open
  name: River Markets balance orders API
  slug: open-river-markets-orders-api
- collection_type: open
  name: River Markets balance positions API
  slug: open-river-markets-positions-api
- collection_type: open
  name: River Markets balance prices API
  slug: open-river-markets-prices-api
- collection_type: open
  name: River Markets balance subaccounts API
  slug: open-river-markets-subaccounts-api
- collection_type: open
  name: River Markets balance tradeprints API
  slug: open-river-markets-tradeprints-api
- collection_type: open
  name: River Markets balance watchlists API
  slug: open-river-markets-watchlists-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.rivermarkets.com/
- group: other
  href: https://artifacts.apis.io/river-markets/capabilities/river-markets-capability-edges.yml
  title: River Markets Business Capability Map
  type: CapabilityMap
  url: capabilities/river-markets-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rivermarkets.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rivermarkets.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rivermarkets.com/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rivermarkets.com/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://app.rivermarkets.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rivermarkets
- group: docs
  href: https://artifacts.apis.io/river-markets/openapi/_original/river-markets-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/river-markets-openapi-original.json
- group: auth
  href: https://artifacts.apis.io/river-markets/authentication/river-markets-authentication.yml
  title: ''
  type: Authentication
  url: authentication/river-markets-authentication.yml
- group: auth
  href: https://artifacts.apis.io/river-markets/security/river-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/river-markets-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/river-markets/llms/river-markets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/river-markets-llms.txt
- group: build
  href: https://artifacts.apis.io/river-markets/packages/river-markets-packages.yml
  title: ''
  type: Packages
  url: packages/river-markets-packages.yml
- group: build
  href: https://artifacts.apis.io/river-markets/packages/river-markets-packages.yml
  title: ''
  type: SDKs
  url: packages/river-markets-packages.yml
- group: design
  href: https://artifacts.apis.io/river-markets/conventions/river-markets-conventions.yml
  title: ''
  type: Conventions
  url: conventions/river-markets-conventions.yml
- group: design
  href: https://artifacts.apis.io/river-markets/errors/river-markets-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/river-markets-problem-types.yml
- group: design
  href: https://artifacts.apis.io/river-markets/lifecycle/river-markets-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/river-markets-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/river-markets/conformance/river-markets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/river-markets-conformance.yml
- group: design
  href: https://artifacts.apis.io/river-markets/data-model/river-markets-data-model.yml
  title: ''
  type: DataModel
  url: data-model/river-markets-data-model.yml
- group: agent
  href: https://artifacts.apis.io/river-markets/mcp/river-markets-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/river-markets-mcp.yml
- group: other
  href: https://artifacts.apis.io/river-markets/overlays/river-markets-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/river-markets-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/river-markets/agentic-access/river-markets-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/river-markets-agentic-access.yml
- group: docs
  href: https://artifacts.apis.io/river-markets/asyncapi/river-markets-streaming-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/river-markets-streaming-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/river-markets/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: River Markets is a unified prime brokerage for prediction markets, consolidating multiple exchanges — Kalshi, Polymarket, and Polymarket US (with Novig and Rothera planned) — behind a single account, order-management system, and REST + WebSocket API. Every contract across all venues is assigned a unified River ID, so professional and institutional traders can search markets, place and route orders (including icebergs, pegs, stop-losses, and take-profits with smart order routing), track positions and P&L across isolated subaccounts, and stream live fills, orderbooks, orders, and trade prints from one integration. Requests are Ed25519-signed so the private key never leaves the client process. Founded by ex-BlackRock and high-frequency trading quants and backed by Y Combinator (Spring 2026).
image: https://rivermarkets.com/favicon.ico
layout: provider
modified: '2026-09-16'
name: River Markets
nav: Providers
network: true
overview: 'River Markets publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Balance API, Complex Orders API, Fair Values API, and 10 more. Tagged areas include Company, Prediction Markets, Trading, Prime Brokerage, and Financial Services.


  The River Markets catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  River Markets'' developer surface includes documentation, API reference, getting-started guide, signup flow, authentication, and 19 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: River Markets API Rules
  rule_count: 63
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 6
  slug: river-markets-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.6
      score: 11.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.25
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 65.4
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 32.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/river-markets/river-markets-2026-09-02T153922.png
security:
- kind: authentication
  name: River Markets Authentication
  slug: river-markets-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: River Markets Domain Security
  slug: river-markets-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Search a market and place an order
  slug: river-markets-search-and-trade
  url: https://artifacts.apis.io/river-markets/skills/river-markets-search-and-trade.md
- name: Set up a subaccount and track positions
  slug: river-markets-subaccount-and-positions
  url: https://artifacts.apis.io/river-markets/skills/river-markets-subaccount-and-positions.md
slug: river-markets
tags:
- Company
- Prediction Markets
- Trading
- Prime Brokerage
- Financial Services
- Order Management
- Market Data
- WebSocket
- Fintech
- Real-Time
website: https://www.rivermarkets.com/
---
