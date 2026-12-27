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
  band_gated_from: agent-native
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Quote.Trade Agentic Access
  operation_count: 6
  slug: quote-trade-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://app.quote.trade/api
  baseurl_source: declared
  description: Signed regular MARKET and LIMIT order placement.
  name: Quote.Trade Authenticated Trading API
  slug: quote-trade-authenticated-trading-api
- baseURL: https://app.quote.trade/api
  baseurl_source: declared
  description: Unauthenticated platform status, instrument and market-data endpoints.
  name: Quote.Trade Public Market Data API
  slug: quote-trade-public-market-data-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/quote-trade/capabilities/quote-trade-capability-edges.yml
  title: Quote.Trade Business Capability Map
  type: CapabilityMap
  url: capabilities/quote-trade-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/quote-trade/agentic-access/quote-trade-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quote-trade-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/quote-trade/rules/quote-trade-rules.yml
  title: ''
  type: Spectral
  url: rules/quote-trade-rules.yml
- group: design
  href: https://artifacts.apis.io/quote-trade/json-ld/quote-trade-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quote-trade-context.jsonld
- group: design
  href: https://artifacts.apis.io/quote-trade/vocabulary/quote-trade-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quote-trade-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/quote-trade/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/quote-trade/data-model/quote-trade-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quote-trade-data-model.yml
- group: design
  href: https://artifacts.apis.io/quote-trade/errors/quote-trade-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quote-trade-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quote-trade/conformance/quote-trade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quote-trade-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quote-trade/llms/quote-trade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quote-trade-llms.txt
- group: agent
  href: https://artifacts.apis.io/quote-trade/mcp/quote-trade-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/quote-trade-mcp.yml
- group: other
  href: https://artifacts.apis.io/quote-trade/hosts/quote-trade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quote-trade-hosts.yml
- group: other
  href: https://artifacts.apis.io/quote-trade/vendors/quote-trade-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quote-trade-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quote.trade/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://quote.trade/tutorials/security/
- group: company
  title: ''
  type: Blog
  url: https://blog.quote.trade/
- group: auth
  href: https://artifacts.apis.io/quote-trade/authentication/quote-trade-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quote-trade-authentication.yml
- group: auth
  href: https://artifacts.apis.io/quote-trade/security/quote-trade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quote-trade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quote.trade/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.quote.trade/
- group: docs
  title: ''
  type: APIReference
  url: https://doc.quote.trade/
- group: start
  title: ''
  type: GettingStarted
  url: https://quote.trade/for-agents/
created: '2026-11-22'
description: Quote.Trade is an AI‑native crypto dark‑pool DEX that provides fully non‑custodial, on‑chain verified asset protection and high‑liquidity execution for large orders. It streams executable quotes by size, supports leverage up to 20×, and offers agents and AI bots first‑class access via a public OpenAPI spec. The platform combines off‑chain matching with on‑chain funding and position contracts, delivering private, strategy‑blind trading across 1,500+ markets.
image: https://quote.trade/assets/og-v2.png
json_schemas:
- name: OrderBook
  property_count: 4
  slug: quote-trade-order-book
- name: OrderResponse
  property_count: 18
  slug: quote-trade-order-response
- name: PlatformStatus
  property_count: 4
  slug: quote-trade-platform-status
- name: RegularOrderRequest
  property_count: 16
  slug: quote-trade-regular-order-request
- name: Symbol
  property_count: 16
  slug: quote-trade-symbol
- name: Ticker
  property_count: 5
  slug: quote-trade-ticker
jsonld:
- class_count: 9
  name: Quote Trade Context
  property_count: 56
  slug: quote-trade-context
layout: provider
mcp_servers:
- description: Remote MCP server at quote.trade.
  name: Quote.Trade MCP Server
  slug: quote-trade-mcp-yml
modified: '2026-11-22'
name: Quote.Trade
nav: Providers
network: true
overview: 'Quote.Trade publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Authenticated Trading API and Public Market Data API. Tagged areas include Cryptocurrency, Trading, Dark pool, Artificial Intelligence, and DeFi.


  The Quote.Trade catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Quote.Trade''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, and 17 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Quote.Trade API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: quote-trade-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 20.6
      score: 18.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.33
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 48.1
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Quote.Trade Authentication
  slug: quote-trade-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Quote.Trade Domain Security
  slug: quote-trade-domain-security
  summary_line: TLSv1.3 · HSTS
slug: quote-trade
tags:
- Cryptocurrency
- Trading
- Dark pool
- Artificial Intelligence
- DeFi
website: https://quote.trade/
---
