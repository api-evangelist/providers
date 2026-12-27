---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Finnhub Agentic Access
  operation_count: 117
  slug: finnhub-agentic-access
  summary_line: 117 operations · 2 acting
api_count: 3
apis:
- baseURL: https://finnhub.io/api/v1
  baseurl_source: declared
  description: The Default API from Finnhub — 118 operation(s) for default.
  name: Finnhub Default API
  slug: finnhub-default-api
artifact_total: 30
asyncapis:
- description: AsyncAPI specification for Finnhub's real-time streaming WebSocket APIs. A single WebSocket endpoint (wss://ws.finnhub.io) multiplexes three documented streams selected by the envelope `type` field on
  name: Finnhub WebSocket API
  slug: finnhub-asyncapi
collections:
- collection_type: open
  name: Finnhub Company News API
  slug: open-finnhub-company-news-api
- collection_type: open
  name: Finnhub Company News Crypto API
  slug: open-finnhub-crypto-api
- collection_type: open
  name: Finnhub Company News Forex API
  slug: open-finnhub-forex-api
- collection_type: open
  name: Finnhub Company News API
  slug: open-finnhub-news-api
- collection_type: open
  name: Finnhub Company News Quote API
  slug: open-finnhub-quote-api
- collection_type: open
  name: Finnhub Company News Search API
  slug: open-finnhub-search-api
- collection_type: open
  name: Finnhub Company News Stock API
  slug: open-finnhub-stock-api
- collection_type: open
  name: Finnhub API
  slug: open-finnhub-swagger-original
- collection_type: open
  name: Finnhub API
  slug: open-finnhub
common:
- group: design
  href: https://artifacts.apis.io/finnhub/rules/finnhub-rules.yml
  title: ''
  type: Spectral
  url: rules/finnhub-rules.yml
- group: design
  href: https://artifacts.apis.io/finnhub/rules/finnhub-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/finnhub-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/finnhub/json-ld/finnhub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finnhub-context.jsonld
- group: design
  href: https://artifacts.apis.io/finnhub/vocabulary/finnhub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finnhub-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/finnhub/asyncapi/finnhub-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/finnhub-asyncapi.yml
- group: other
  href: https://artifacts.apis.io/finnhub/hosts/finnhub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finnhub-hosts.yml
- group: build
  href: https://artifacts.apis.io/finnhub/integrations/finnhub-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/finnhub-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/finnhub/vendors/finnhub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finnhub-vendors.yml
- group: agent
  href: https://artifacts.apis.io/finnhub/agentic-access/finnhub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finnhub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/finnhub/security/finnhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finnhub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/finnhub/authentication/finnhub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finnhub-authentication.yml
- group: docs
  href: https://artifacts.apis.io/finnhub/openapi/_original/finnhub-swagger-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/finnhub-swagger-original.json
- group: build
  href: https://artifacts.apis.io/finnhub/packages/finnhub-packages.yml
  title: ''
  type: Packages
  url: packages/finnhub-packages.yml
- group: build
  href: https://artifacts.apis.io/finnhub/packages/finnhub-packages.yml
  title: ''
  type: SDKs
  url: packages/finnhub-packages.yml
- group: agent
  href: https://artifacts.apis.io/finnhub/mcp/finnhub-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/finnhub-mcp.yml
- group: other
  href: https://artifacts.apis.io/finnhub/overlays/finnhub-swagger-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/finnhub-swagger-overlay.yaml
- group: design
  href: https://artifacts.apis.io/finnhub/conformance/finnhub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finnhub-conformance.yml
- group: design
  href: https://artifacts.apis.io/finnhub/errors/finnhub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finnhub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finnhub/lifecycle/finnhub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/finnhub-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/finnhub/conventions/finnhub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finnhub-conventions.yml
- group: design
  href: https://artifacts.apis.io/finnhub/data-model/finnhub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finnhub-data-model.yml
- group: agent
  href: https://artifacts.apis.io/finnhub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/finnhub/rate-limits/finnhub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/finnhub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/finnhub/plans/finnhub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finnhub-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/finnhub/finops/finnhub-finops.yml
  title: ''
  type: FinOps
  url: finops/finnhub-finops.yml
- group: build
  href: https://artifacts.apis.io/finnhub/collections/finnhub.postman_collection.json
  title: ''
  type: Postman
  url: collections/finnhub.postman_collection.json
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/finnhub
- group: company
  title: ''
  type: Website
  url: https://finnhub.io/
- group: docs
  title: ''
  type: Documentation
  url: https://finnhub.io/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://finnhub.io/docs/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Finnhub-Stock-API
- group: operate
  title: ''
  type: Support
  url: mailto:support@finnhub.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finnhub.io/terms-of-service
- group: commercial
  title: ''
  type: Pricing
  url: https://finnhub.io/pricing
- group: start
  title: ''
  type: Signup
  url: https://finnhub.io/register
- group: commercial
  href: https://artifacts.apis.io/finnhub/terms/finnhub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finnhub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finnhub/eligibility/finnhub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/finnhub-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/finnhub/data-license/finnhub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/finnhub-data-license.yml
created: '2025-02-08'
description: Finnhub provides a free real‑time stock API delivering market data, global company fundamentals, economic indicators, and alternative data. Their platform offers access to stocks, forex, cryptocurrency, and news via simple HTTP endpoints, supporting both REST and WebSocket streams. Designed to democratize financial data, Finnhub enables developers to build applications with up‑to‑date financial information without cost barriers.
finops:
- has_sources: true
  method: derived
  name: Finnhub Finops
  primary_unit: subscription
  service_category: ''
  slug: finnhub-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/finnhub.png
json_schemas:
- name: BondProfile
  property_count: 21
  slug: finnhub-bond-profile
- name: BondTickData
  property_count: 12
  slug: finnhub-bond-tick-data
- name: CompanyProfile
  property_count: 33
  slug: finnhub-company-profile
- name: HistoricalNBBO
  property_count: 12
  slug: finnhub-historical-nbbo
- name: SearchBody
  property_count: 22
  slug: finnhub-search-body
- name: TickData
  property_count: 9
  slug: finnhub-tick-data
jsonld:
- class_count: 120
  name: Finnhub Context
  property_count: 334
  slug: finnhub-context
layout: provider
modified: '2026-09-16'
name: Finnhub
nav: Providers
network: true
overview: 'Finnhub publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Default API. Tagged areas include Finance, Market Data, Stocks, Foreign Exchange, and Cryptocurrency.


  The Finnhub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Finnhub''s developer surface includes authentication, documentation, API reference, support, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Finnhub Plans Pricing
  plan_count: 2
  slug: finnhub-plans-pricing
- name: Finnhub Price Estimates
  plan_count: 0
  slug: finnhub-price-estimates
random_paper: 26
rate_limits:
- limit_count: 6
  name: Finnhub Rate Limits
  slug: finnhub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Finnhub — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: finnhub-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Finnhub API Rules
  rule_count: 54
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 10
  slug: finnhub-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.17
      facet: regulatory
      mean: 20.6
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.41
  coverage:
    artifact_dirs: 40
    catalog_earned: 79.8
    catalog_earned_first_party: 8.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 66.2
    developer_ergonomics: 42.4
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/finnhub/finnhub-2026-06-20T181219.png
security:
- kind: authentication
  name: Finnhub Authentication
  slug: finnhub-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Finnhub Domain Security
  slug: finnhub-domain-security
  summary_line: TLSv1.2
skill_count: 3
skills:
- name: research-a-public-company
  slug: finnhub-company-research
  url: https://artifacts.apis.io/finnhub/skills/finnhub-company-research.md
- name: fetch-ohlcv-candles-across-stocks-forex-and-crypto
  slug: finnhub-market-candles
  url: https://artifacts.apis.io/finnhub/skills/finnhub-market-candles.md
- name: get-a-real-time-stock-quote
  slug: finnhub-realtime-quote
  url: https://artifacts.apis.io/finnhub/skills/finnhub-realtime-quote.md
slug: finnhub
tags:
- Finance
- Market Data
- Stocks
- Foreign Exchange
- Cryptocurrency
- Fundamentals
- News
- WebSocket
- Real-Time
- Financial Data
website: https://finnhub.io/
---
