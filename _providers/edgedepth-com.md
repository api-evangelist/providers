---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: EdgeDepth provides market data APIs as described on the developer portal. No machine‑readable contract was found.
  name: EdgeDepth API
  slug: edgedepth-api
- baseURL: https://app.edgedepth.com
  baseurl_source: declared
  description: 'EdgeDepth API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: EdgeDepth API
  slug: edgedepth-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/edgedepth-com/plans/edgedepth-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/edgedepth-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/edgedepth-com/rules/edgedepth-com-rules.yml
  title: ''
  type: Spectral
  url: rules/edgedepth-com-rules.yml
- group: design
  href: https://artifacts.apis.io/edgedepth-com/json-ld/edgedepth-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/edgedepth-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/edgedepth-com/vocabulary/edgedepth-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/edgedepth-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/edgedepth-com/data-model/edgedepth-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/edgedepth-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/edgedepth-com/conformance/edgedepth-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edgedepth-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/edgedepth-com/llms/edgedepth-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edgedepth-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/edgedepth-com/well-known/edgedepth-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/edgedepth-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/edgedepth-com/hosts/edgedepth-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edgedepth-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/edgedepth-com/vendors/edgedepth-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edgedepth-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://edgedepth.com/legal/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.edgedepth.com/register?redirect=%2Fterminal%2Fbinancef%2Fbtcusdt%3Frealtime%3D1
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edgedepth.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/edgedepth-com/security/edgedepth-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edgedepth-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edgedepth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://edgedepth.com/developers
- group: company
  title: ''
  type: Blog
  url: https://edgedepth.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://edgedepth.com/pricing
- group: operate
  title: ''
  type: Roadmap
  url: https://edgedepth.com/roadmap
- group: operate
  title: ''
  type: Changelog
  url: https://edgedepth.com/changelog
coverage:
  checked: '2026-11-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was discoverable on any host.
  evidence:
  - status: 404
    url: https://edgedepth.com/openapi.json
  - status: 404
    url: https://app.edgedepth.com/openapi.json
  - status: 404
    url: https://media.edgedepth.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: EdgeDepth provides an order‑flow terminal for crypto perpetual futures, offering live depth, trade data, and liquidation maps across Binance Futures, Hyperliquid, and Bybit. Users can replay market activity tick‑by‑tick, with free tier access to recent data and paid plans for extended history and advanced features. The platform runs in‑browser via WebAssembly, requiring no installation.
image: https://edgedepth.com/og/og-default.png
json_schemas:
- name: GetApiV1ResearchRegistryResponse
  property_count: 5
  slug: edgedepth-com-get-api-v1-research-registry-response
- name: PostApiV1ResearchQueryRequest
  property_count: 8
  slug: edgedepth-com-post-api-v1-research-query-request
- name: PostApiV1ResearchRegistryRequest
  property_count: 7
  slug: edgedepth-com-post-api-v1-research-registry-request
- name: PostApiV1ResearchStrategiesEstimateResponse
  property_count: 4
  slug: edgedepth-com-post-api-v1-research-strategies-estimate-response
- name: PostApiV1ResearchStrategiesRunRequest
  property_count: 5
  slug: edgedepth-com-post-api-v1-research-strategies-run-request
- name: PostApiV1ResearchStrategiesRunResponse
  property_count: 2
  slug: edgedepth-com-post-api-v1-research-strategies-run-response
jsonld:
- class_count: 10
  name: Edgedepth Com Context
  property_count: 28
  slug: edgedepth-com-context
layout: provider
modified: '2026-11-06'
name: EdgeDepth
nav: Providers
network: true
overview: 'EdgeDepth is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Cryptocurrency, Market Data, Web App, and Edge Depth.


  The EdgeDepth catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EdgeDepth''s developer surface includes signup flow, engineering blog, pricing, changelog, and 16 more developer resources.'
plans:
- name: EdgeDepth Plans Pricing
  plan_count: 2
  slug: edgedepth-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: EdgeDepth API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: edgedepth-com-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    base: 29.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.39
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edgedepth-com/edgedepth-com-2026-12-08T203242.png
security:
- kind: domain-security
  name: EdgeDepth Domain Security
  slug: edgedepth-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: edgedepth-com
tags:
- Finance
- Cryptocurrency
- Market Data
- Web App
- Edge Depth
website: https://edgedepth.com/
---
