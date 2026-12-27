---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.patternsradar.com
  baseurl_source: declared
  description: 'PatternsRadar API as documented publicly: 38 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: PatternsRadar API
  slug: patternsradar-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/patternsradar-com/plans/patternsradar-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/patternsradar-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/patternsradar-com/rules/patternsradar-com-rules.yml
  title: ''
  type: Spectral
  url: rules/patternsradar-com-rules.yml
- group: design
  href: https://artifacts.apis.io/patternsradar-com/json-ld/patternsradar-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/patternsradar-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/patternsradar-com/vocabulary/patternsradar-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/patternsradar-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/patternsradar-com/data-model/patternsradar-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/patternsradar-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/patternsradar-com/conformance/patternsradar-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/patternsradar-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/patternsradar-com/llms/patternsradar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/patternsradar-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/patternsradar-com/well-known/patternsradar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/patternsradar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/patternsradar-com/hosts/patternsradar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/patternsradar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/patternsradar-com/vendors/patternsradar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/patternsradar-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://patternsradar.com/login
- group: company
  title: ''
  type: Blog
  url: https://patternsradar.com/blog
- group: auth
  href: https://artifacts.apis.io/patternsradar-com/security/patternsradar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patternsradar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://patternsradar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://patternsradar.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://patternsradar.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://patternsradar.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://patternsradar.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://patternsradar.com/privacy
coverage:
  checked: '2026-11-20'
  detail: API documentation is HTML without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec.
  evidence:
  - status: 200
    url: https://patternsradar.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: PatternsRadar provides a free NSE stock screener with backtesting, offering promoter and insider trade data, bulk and block deals, delivery statistics, and comprehensive market analytics for Indian equities. Users can explore scans, historical data, and custom queries via its API and Model Context Protocol, supporting free and paid plans without intraday data.
image: https://patternsradar.com/og/default.png
json_schemas:
- name: GetV1MetaResponse
  property_count: 7
  slug: patternsradar-com-get-v1-meta-response
- name: GetV1SymbolsSymbolExchangeResponse
  property_count: 13
  slug: patternsradar-com-get-v1-symbols-symbol-exchange-response
- name: GetV1SymbolsSymbolFundamentalsResponse
  property_count: 7
  slug: patternsradar-com-get-v1-symbols-symbol-fundamentals-response
- name: GetV1SymbolsSymbolPageResponse
  property_count: 15
  slug: patternsradar-com-get-v1-symbols-symbol-page-response
- name: GetV1SymbolsSymbolResponse
  property_count: 13
  slug: patternsradar-com-get-v1-symbols-symbol-response
- name: PostV1HitrateRequest
  property_count: 10
  slug: patternsradar-com-post-v1-hitrate-request
jsonld:
- class_count: 44
  name: Patternsradar Com Context
  property_count: 112
  slug: patternsradar-com-context
layout: provider
modified: '2026-11-20'
name: PatternsRadar
nav: Providers
network: true
overview: 'PatternsRadar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Stock Screener, NSE, and Data Analytics.


  The PatternsRadar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PatternsRadar''s developer surface includes engineering blog, documentation, API reference, pricing, and 15 more developer resources.'
plans:
- name: PatternsRadar Plans Pricing
  plan_count: 3
  slug: patternsradar-com-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: PatternsRadar API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: patternsradar-com-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 33.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.25
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.2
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PatternsRadar Authentication
  slug: patternsradar-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PatternsRadar Domain Security
  slug: patternsradar-com-domain-security
  summary_line: TLSv1.3
slug: patternsradar-com
tags:
- Company
- Finance
- Stock Screener
- NSE
- Data Analytics
website: https://patternsradar.com/
---
