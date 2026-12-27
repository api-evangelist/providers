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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Crypto data API and analytics platform offering on‑chain wallet data and market data.
  name: Vike Data API
  slug: vike-data-api
- baseURL: https://data.vike.io
  baseurl_source: declared
  description: Vike API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Vike API
  slug: vike-io-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/vike-io/plans/vike-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vike-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vike-io/rules/vike-io-rules.yml
  title: ''
  type: Spectral
  url: rules/vike-io-rules.yml
- group: design
  href: https://artifacts.apis.io/vike-io/json-ld/vike-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vike-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/vike-io/vocabulary/vike-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vike-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vike-io/data-model/vike-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vike-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vike-io/changelog/vike-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vike-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/vike-io/authentication/vike-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vike-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/vike-io/conformance/vike-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vike-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vike-io/llms/vike-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vike-io-llms.txt
- group: other
  href: https://artifacts.apis.io/vike-io/a2a/vike-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vike-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vike-io/mcp/vike-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vike-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vike-io/well-known/vike-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vike-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/vike-io/hosts/vike-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vike-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/vike-io/vendors/vike-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vike-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vike.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vike.io/privacy
- group: start
  title: ''
  type: Login
  url: https://vike.io/auth/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vike-io
- group: docs
  title: ''
  type: Documentation
  url: https://vike.io/trader/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://vike.io/trader/docs/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://vike.io/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://vike.io/trader/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://vike.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/vike-io/security/vike-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vike-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vike.io/
coverage:
  checked: '2026-12-25'
  detail: Documentation pages exist but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://vike.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Vike provides a crypto data API and analytics platform offering on‑chain wallet data across Ethereum, BNB Chain, Base, HyperEVM, as well as market data from Hyperliquid perps, HL Cohorts, Polymarket and Predict.fun. It supports REST, WebSocket, Parquet archives and an MCP server for AI agents, enabling developers and AI agents to access comprehensive crypto market and blockchain information.
image: https://vike.io/static/og/data/index.png
json_schemas:
- name: GetV1HyperliquidArchiveDatasetsResponse
  property_count: 1
  slug: vike-io-get-v1-hyperliquid-archive-datasets-response
- name: GetV1HyperliquidOhlcvLatestResponse
  property_count: 1
  slug: vike-io-get-v1-hyperliquid-ohlcv-latest-response
- name: GetV1HyperliquidStreamEventsResponse
  property_count: 1
  slug: vike-io-get-v1-hyperliquid-stream-events-response
- name: GetV1OnchainStreamEventsResponse
  property_count: 1
  slug: vike-io-get-v1-onchain-stream-events-response
- name: PostMcpRequest
  property_count: 3
  slug: vike-io-post-mcp-request
- name: PostV1AlertsRulesRequest
  property_count: 5
  slug: vike-io-post-v1-alerts-rules-request
jsonld:
- class_count: 12
  name: Vike Io Context
  property_count: 15
  slug: vike-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at data.vike.io.
  name: Vike MCP Server
  slug: vike-io-mcp-yml
modified: '2026-12-24'
name: Vike
nav: Providers
network: true
overview: 'Vike is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Crypto Data API, Market Data, On-Chain Analytics, Prediction Markets, and Trading Analytics.


  The Vike catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vike''s developer surface includes changelog, authentication, documentation, pricing, getting-started guide, API reference, and 19 more developer resources.'
plans:
- name: Vike Plans Pricing
  plan_count: 7
  slug: vike-io-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Vike API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 2
  slug: vike-io-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.6
      score: 25.1
      weight: 0.15
    base: 39.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.22
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 39.5
    discoverability: 66.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vike Authentication
  slug: vike-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Vike Domain Security
  slug: vike-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vike-io
tags:
- Crypto Data API
- Market Data
- On-Chain Analytics
- Prediction Markets
- Trading Analytics
website: https://vike.io/
---
