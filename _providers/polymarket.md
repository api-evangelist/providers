---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Polymarket Agentic Access
  operation_count: 5
  slug: polymarket-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 3
apis:
- description: Central-limit order book REST API for Polymarket - place, cancel, and query orders, list markets and tokens, fetch order books and trades, and look up user positions. Used by traders and bots interact
  name: Polymarket CLOB API
  slug: clob-api
- description: Read-only metadata API for markets, events, tags, and categories - the surface that powers polymarket.com's listings and search. Useful for discovery and for stitching multiple binary markets into the
  name: Polymarket Gamma API
  slug: gamma-api
- description: Historical and analytical data API exposing trades, prices, volumes, holders, and time-series aggregates across Polymarket markets, intended for research, dashboards, and quantitative use.
  name: Polymarket Data API
  slug: data-api
- description: Real-time streaming feed for order book updates, trades, and market events on the Polymarket CLOB - used by trading clients to maintain a live view of the book without polling.
  name: Polymarket WebSocket
  slug: websocket
- description: Official Python SDK for the Polymarket CLOB API - wallet signing, EIP-712 order construction, place / cancel / query, and market data helpers.
  name: py-clob-client (Python SDK)
  slug: py-clob-client
- description: Official TypeScript / JavaScript SDK for the Polymarket CLOB API - typed clients, wallet integration (viem), order construction, and market data helpers.
  name: clob-client (TypeScript SDK)
  slug: clob-client-ts
- description: Official Rust SDK for the Polymarket CLOB API.
  name: clob-client (Rust SDK)
  slug: clob-client-rust
- baseURL: https://clob.polymarket.com
  baseurl_source: declared
  description: Public CLOB market data.
  name: Polymarket CLOB Market Data API
  slug: polymarket-clob-market-data-api
- baseURL: https://clob.polymarket.com
  baseurl_source: declared
  description: Order placement and management on the central-limit order book.
  name: Polymarket CLOB Trade API
  slug: polymarket-clob-trade-api
- baseURL: https://clob.polymarket.com
  baseurl_source: declared
  description: Read-only event metadata.
  name: Polymarket Gamma Events API
  slug: polymarket-gamma-events-api
- baseURL: https://clob.polymarket.com
  baseurl_source: declared
  description: Read-only market metadata.
  name: Polymarket Gamma Markets API
  slug: polymarket-gamma-markets-api
- baseURL: https://api.perpetuals.polymarket.com
  baseurl_source: declared
  description: The Blp API from Polymarket, for blp.
  name: Polymarket Blp API
  slug: polymarket-blp-api
- baseURL: https://clob.polymarket.com
  baseurl_source: declared
  description: The Data API from Polymarket, for data.
  name: Polymarket Data API
  slug: polymarket-data-api
- baseURL: https://api.perpetuals.polymarket.com
  baseurl_source: declared
  description: The Info API from Polymarket, for info.
  name: Polymarket Info API
  slug: polymarket-info-api
- baseURL: https://clob.polymarket.com
  baseurl_source: declared
  description: The Market Data API from Polymarket, for market data.
  name: Polymarket Market Data API
  slug: polymarket-market-data-api
- baseURL: https://clob.polymarket.com
  baseurl_source: declared
  description: Market data endpoints
  name: Polymarket Markets API
  slug: polymarket-markets-api
- baseURL: https://clob.polymarket.com
  baseurl_source: declared
  description: User notification endpoints
  name: Polymarket Notifications API
  slug: polymarket-notifications-api
- baseURL: https://clob.polymarket.com
  baseurl_source: declared
  description: Maker rebate endpoints
  name: Polymarket Rebates API
  slug: polymarket-rebates-api
- baseURL: https://clob.polymarket.com
  baseurl_source: declared
  description: Rewards and earnings endpoints
  name: Polymarket Rewards API
  slug: polymarket-rewards-api
- baseURL: https://clob.polymarket.com
  baseurl_source: declared
  description: Account and authentication endpoints
  name: Polymarket Account API
  slug: polymarket-account-api
- baseURL: https://api.perpetuals.polymarket.com
  baseurl_source: declared
  description: Trade endpoints
  name: Polymarket Trade API
  slug: polymarket-trade-api
artifact_total: 80
asyncapis:
- description: 'Real-time streaming feed for Polymarket''s central-limit order book (CLOB). Two channels are exposed: a public market channel that streams order book snapshots, price level updates, tick size changes, '
  name: Polymarket CLOB WebSocket API
  slug: polymarket-asyncapi
- description: ''
  name: Polymarket Webhooks
  slug: polymarket-webhooks
collections:
- collection_type: open
  name: Polymarket APIs (CLOB and Gamma) CLOB Market Data API
  slug: open-polymarket-clob-market-data-api
- collection_type: open
  name: Polymarket APIs (CLOB and Gamma) CLOB Market Data CLOB Trade API
  slug: open-polymarket-clob-trade-api
- collection_type: open
  name: Polymarket APIs (CLOB and Gamma) CLOB Market Data Gamma Events API
  slug: open-polymarket-gamma-events-api
- collection_type: open
  name: Polymarket APIs (CLOB and Gamma) CLOB Market Data Gamma Markets API
  slug: open-polymarket-gamma-markets-api
- collection_type: open
  name: Polymarket APIs (CLOB and Gamma)
  slug: open-polymarket
common:
- group: design
  href: https://artifacts.apis.io/polymarket/conventions/polymarket-conventions.yml
  title: ''
  type: Conventions
  url: conventions/polymarket-conventions.yml
- group: build
  href: https://artifacts.apis.io/polymarket/packages/polymarket-packages.yml
  title: ''
  type: SDKs
  url: packages/polymarket-packages.yml
- group: build
  href: https://artifacts.apis.io/polymarket/packages/polymarket-packages.yml
  title: ''
  type: Packages
  url: packages/polymarket-packages.yml
- group: design
  href: https://artifacts.apis.io/polymarket/rules/polymarket-rules.yml
  title: ''
  type: Spectral
  url: rules/polymarket-rules.yml
- group: design
  href: https://artifacts.apis.io/polymarket/rules/polymarket-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/polymarket-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/polymarket/json-ld/polymarket-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/polymarket-context.jsonld
- group: design
  href: https://artifacts.apis.io/polymarket/vocabulary/polymarket-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/polymarket-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/polymarket/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/polymarket/asyncapi/polymarket-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/polymarket-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/polymarket/asyncapi/polymarket-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/polymarket-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/polymarket/data-model/polymarket-data-model.yml
  title: ''
  type: DataModel
  url: data-model/polymarket-data-model.yml
- group: design
  href: https://artifacts.apis.io/polymarket/errors/polymarket-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/polymarket-problem-types.yml
- group: design
  href: https://artifacts.apis.io/polymarket/conformance/polymarket-conformance.yml
  title: ''
  type: Conformance
  url: conformance/polymarket-conformance.yml
- group: agent
  href: https://artifacts.apis.io/polymarket/llms/polymarket-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polymarket-llms.txt
- group: other
  href: https://artifacts.apis.io/polymarket/a2a/polymarket-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/polymarket-a2a.yml
- group: agent
  href: https://artifacts.apis.io/polymarket/well-known/polymarket-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/polymarket-well-known.yml
- group: other
  href: https://artifacts.apis.io/polymarket/hosts/polymarket-hosts.yml
  title: ''
  type: Hosts
  url: hosts/polymarket-hosts.yml
- group: build
  href: https://artifacts.apis.io/polymarket/integrations/polymarket-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/polymarket-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/polymarket/vendors/polymarket-vendors.yml
  title: ''
  type: Vendors
  url: vendors/polymarket-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://polymarket.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://polymarket.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://polymarket.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.polymarket.com/getting-started/sdks-apis
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.polymarket.us
- group: docs
  title: ''
  type: APIReference
  url: https://docs.polymarket.com/api-reference/predictions/overview
- group: commercial
  href: https://artifacts.apis.io/polymarket/plans/polymarket-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polymarket-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/polymarket/rate-limits/polymarket-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/polymarket-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/polymarket/finops/polymarket-finops.yml
  title: ''
  type: FinOps
  url: finops/polymarket-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://news.polymarket.com/feed
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Polymarket/py-clob-client/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Polymarket/py-clob-client/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/Polymarket/py-clob-client/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Polymarket/py-clob-client/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Polymarket/py-clob-client/blob/main/.github/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Polymarket/py-clob-client/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/polymarket/agentic-access/polymarket-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/polymarket-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/polymarket/security/polymarket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polymarket-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/polymarket/authentication/polymarket-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polymarket-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://polymarket.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.polymarket.com/
- group: docs
  title: ''
  type: US Documentation
  url: https://docs.polymarket.us/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Polymarket
- group: other
  title: ''
  type: Builders Program
  url: https://builders.polymarket.com/
- group: operate
  title: ''
  type: Support
  url: https://help.polymarket.com/
- group: operate
  title: ''
  type: Status
  url: https://status.polymarket.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/polymarket/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.polymarket.us/llms.txt
- group: commercial
  href: https://artifacts.apis.io/polymarket/terms/polymarket-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/polymarket-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/polymarket/data-license/polymarket-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/polymarket-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/polymarket/agent-skills
coverage:
  checked: '2026-12-11'
  detail: Provider's public documentation contains no retrievable OpenAPI, AsyncAPI, or GraphQL spec.
  evidence:
  - status: 0
    url: https://api.polymarket.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-23'
description: Polymarket is a decentralized prediction‑market platform built on Polygon that enables users to buy and sell binary outcome shares for real‑world events. The platform settles outcomes on‑chain using the UMA optimistic oracle and matches orders through a hybrid central‑limit order book (CLOB). Its developer surface includes a RESTful CLOB API for order placement and market data, a Gamma API for market and event metadata, a Data API for historical and analytical reads, a WebSocket stream for real‑time updates, and official client SDKs in TypeScript, Python, and Rust. Polymarket aims to provide transparent, trustless market mechanisms for forecasting and speculation across a wide range of topics, leveraging blockchain security and decentralized governance.
finops:
- has_sources: false
  method: generated
  name: Polymarket Finops
  primary_unit: ''
  service_category: API
  slug: polymarket-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/polymarket.png
json_schemas:
- name: AccountLimits
  property_count: 8
  slug: polymarket-account-limits
- name: BlpEnrollRequest
  property_count: 2
  slug: polymarket-blp-enroll-request
- name: BlpEnrollment
  property_count: 2
  slug: polymarket-blp-enrollment
- name: BlpLiquidations
  property_count: 2
  slug: polymarket-blp-liquidations
- name: BookRequest
  property_count: 2
  slug: polymarket-book-request
- name: BuilderEarningsSummary
  property_count: 6
  slug: polymarket-builder-earnings-summary
- name: BuilderTradesResponse
  property_count: 4
  slug: polymarket-builder-trades-response
- name: ClobMarketDetails
  property_count: 12
  slug: polymarket-clob-market-details
- name: CompetitionAccount
  property_count: 25
  slug: polymarket-competition-account
- name: CompetitionDetail
  property_count: 24
  slug: polymarket-competition-detail
- name: Event
  property_count: 15
  slug: polymarket-event
- name: FeeRate
  property_count: 1
  slug: polymarket-fee-rate
- name: GenericAccepted
  property_count: 1
  slug: polymarket-generic-accepted
- name: Instrument
  property_count: 22
  slug: polymarket-instrument
- name: LiveActivityMarket
  property_count: 9
  slug: polymarket-live-activity-market
- name: MarketByTokenResponse
  property_count: 3
  slug: polymarket-market-by-token-response
- name: Market
  property_count: 16
  slug: polymarket-market
- name: NegRisk
  property_count: 1
  slug: polymarket-neg-risk
- name: Notification
  property_count: 5
  slug: polymarket-notification
- name: OpenOrder
  property_count: 15
  slug: polymarket-open-order
- name: OrderBookSummary
  property_count: 10
  slug: polymarket-order-book-summary
- name: OrderData
  property_count: 16
  slug: polymarket-order-data
- name: OrderRequest
  property_count: 5
  slug: polymarket-order-request
- name: OrderResponse
  property_count: 5
  slug: polymarket-order-response
- name: OrdersResponse
  property_count: 4
  slug: polymarket-orders-response
- name: PaginatedCurrentReward
  property_count: 4
  slug: polymarket-paginated-current-reward
- name: PaginatedMarketReward
  property_count: 4
  slug: polymarket-paginated-market-reward
- name: PaginatedMarkets
  property_count: 4
  slug: polymarket-paginated-markets
- name: PaginatedMultiMarketInfo
  property_count: 4
  slug: polymarket-paginated-multi-market-info
- name: PaginatedSimplifiedMarkets
  property_count: 4
  slug: polymarket-paginated-simplified-markets
- name: PaginatedUserEarnings
  property_count: 4
  slug: polymarket-paginated-user-earnings
- name: PaginatedUserRewardsMarkets
  property_count: 5
  slug: polymarket-paginated-user-rewards-markets
- name: RebatedFees
  property_count: 5
  slug: polymarket-rebated-fees
- name: SendOrderResponse
  property_count: 8
  slug: polymarket-send-order-response
- name: SendOrder
  property_count: 5
  slug: polymarket-send-order
- name: TickSize
  property_count: 1
  slug: polymarket-tick-size
- name: TotalUserEarning
  property_count: 7
  slug: polymarket-total-user-earning
- name: TradesResponse
  property_count: 4
  slug: polymarket-trades-response
jsonld:
- class_count: 120
  name: Polymarket Context
  property_count: 287
  slug: polymarket-context
layout: provider
modified: '2026-10-06'
name: Polymarket
nav: Providers
network: true
overview: 'Polymarket publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including WebSocket, CLOB Market Data API, CLOB Trade API, and 18 more. Tagged areas include Prediction Markets, DeFi, Polygon, Order Book, and Cryptocurrency.


  The Polymarket catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Polymarket''s developer surface includes getting-started guide, API reference, authentication, documentation, GitHub presence, support, status page, and 43 more developer resources.'
plans:
- name: Polymarket Plans Pricing
  plan_count: 1
  slug: polymarket-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: Polymarket Rate Limits
  slug: polymarket-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Polymarket — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: polymarket-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Polymarket API Rules
  rule_count: 66
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 15
  slug: polymarket-rules
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 20.6
      score: 36.8
      weight: 0.15
    - against: base
      contribution: 3.34
      facet: open_source
      score: 87.5
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.2
  coverage:
    artifact_dirs: 38
    catalog_earned: 69.8
    catalog_earned_first_party: 0.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 62.2
    discoverability: 78.6
    operational_transparency: 45.2
  open_source:
    applies: true
    score: 87.5
  previous_composite: 58.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 78.6
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 36.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/polymarket/polymarket-2026-06-20T191927.png
security:
- kind: authentication
  name: Polymarket Authentication
  slug: polymarket-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Polymarket Domain Security
  slug: polymarket-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: polymarket-create-and-cancel-orders
  slug: polymarket-create-and-cancel-orders
  url: https://artifacts.apis.io/polymarket/skills/polymarket-create-and-cancel-orders.md
- name: polymarket-get-live-activity-markets
  slug: polymarket-get-live-activity-markets
  url: https://artifacts.apis.io/polymarket/skills/polymarket-get-live-activity-markets.md
- name: polymarket-get-market-data
  slug: polymarket-get-market-data
  url: https://artifacts.apis.io/polymarket/skills/polymarket-get-market-data.md
- name: polymarket-manage-api-keys
  slug: polymarket-manage-api-keys
  url: https://artifacts.apis.io/polymarket/skills/polymarket-manage-api-keys.md
- name: polymarket-trade-order
  slug: polymarket-trade-order
  url: https://artifacts.apis.io/polymarket/skills/polymarket-trade-order.md
slug: polymarket
tags:
- Prediction Markets
- DeFi
- Polygon
- Order Book
- Cryptocurrency
- Markets
- Polymarket
- Real-Time
website: https://polymarket.com/
---
