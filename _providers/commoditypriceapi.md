---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Provides real‑time commodity price data via REST endpoints such as gold-price and silver-price.
  name: CommodityPriceAPI
  slug: commoditypriceapi
- baseURL: https://api.commoditypriceapi.com
  baseurl_source: declared
  description: The CommodityPriceAPI API API from CommodityPriceAPI — 3 operation(s) for commoditypriceapi api.
  name: CommodityPriceAPI CommodityPriceAPI API
  slug: commoditypriceapi-commoditypriceapi-api-api
- baseURL: https://api.commoditypriceapi.com
  baseurl_source: declared
  description: The Rates API from CommodityPriceAPI — 3 operation(s) for rates.
  name: CommodityPriceAPI Rates API
  slug: commoditypriceapi-rates-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/commoditypriceapi/plans/commoditypriceapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commoditypriceapi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/commoditypriceapi/rules/commoditypriceapi-rules.yml
  title: ''
  type: Spectral
  url: rules/commoditypriceapi-rules.yml
- group: design
  href: https://artifacts.apis.io/commoditypriceapi/json-ld/commoditypriceapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/commoditypriceapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/commoditypriceapi/vocabulary/commoditypriceapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/commoditypriceapi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/commoditypriceapi/data-model/commoditypriceapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/commoditypriceapi-data-model.yml
- group: design
  href: https://artifacts.apis.io/commoditypriceapi/conformance/commoditypriceapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commoditypriceapi-conformance.yml
- group: other
  href: https://artifacts.apis.io/commoditypriceapi/hosts/commoditypriceapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commoditypriceapi-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commoditypriceapi.com/terms
- group: operate
  title: ''
  type: Support
  url: https://commoditypriceapi.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://commoditypriceapi.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://commoditypriceapi.com/pricing
- group: start
  title: ''
  type: Login
  url: https://commoditypriceapi.com/auth/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Commodity-Price-API
- group: company
  title: ''
  type: Blog
  url: https://commoditypriceapi.com/blog
- group: auth
  href: https://artifacts.apis.io/commoditypriceapi/security/commoditypriceapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commoditypriceapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://commoditypriceapi.com/
- group: commercial
  href: https://artifacts.apis.io/commoditypriceapi/terms/commoditypriceapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commoditypriceapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commoditypriceapi/privacy/commoditypriceapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commoditypriceapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commoditypriceapi/eligibility/commoditypriceapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commoditypriceapi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/commoditypriceapi/ai-preferences/commoditypriceapi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/commoditypriceapi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/commoditypriceapi/data-license/commoditypriceapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/commoditypriceapi-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/commodity-price-api/CPA-Claude-Plugin
coverage:
  checked: '2026-10-16'
  detail: The provider's website offers API documentation pages but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://commoditypriceapi.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-16'
description: Commodity Price API provides real-time market data for over 520 commodities, including precious metals, oil, and natural gas. Developers can retrieve live price quotes via a simple REST endpoint, enabling integration of up-to-date commodity pricing into applications, dashboards, and trading platforms. The service offers a free trial, no credit card required, and flexible pricing plans for various usage levels.
image: https://commoditypriceapi.com/images/pages/home.png
json_schemas:
- name: GetV2RatesLatestResponse
  property_count: 1
  slug: commoditypriceapi-get-v2-rates-latest-response
- name: GetV3RatesLatestSymbolResponse
  property_count: 4
  slug: commoditypriceapi-get-v3-rates-latest-symbol-response
- name: GetV3RatesRateidResponse
  property_count: 5
  slug: commoditypriceapi-get-v3-rates-rateid-response
- name: GetV3Response
  property_count: 3
  slug: commoditypriceapi-get-v3-response
- name: GetV3V3IdResponse
  property_count: 2
  slug: commoditypriceapi-get-v3-v3-id-response
jsonld:
- class_count: 5
  name: Commoditypriceapi Context
  property_count: 11
  slug: commoditypriceapi-context
layout: provider
modified: '2026-10-16'
name: CommodityPriceAPI
nav: Providers
network: true
overview: 'CommodityPriceAPI is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including CommodityPriceAPI API, Rates API, and 1 more. Tagged areas include Company, Commodities, Finance, and Real-Time.


  The CommodityPriceAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CommodityPriceAPI''s developer surface includes support, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: CommodityPriceAPI Plans Pricing
  plan_count: 4
  slug: commoditypriceapi-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: CommodityPriceAPI API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: commoditypriceapi-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 34.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.52
  coverage:
    artifact_dirs: 24
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 29.3
    developer_ergonomics: 13.3
    discoverability: 60.7
    operational_transparency: 4.8
  previous_composite: 34.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/commoditypriceapi/commoditypriceapi-2026-11-03T124932.png
security:
- kind: domain-security
  name: CommodityPriceAPI Domain Security
  slug: commoditypriceapi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: commoditypriceapi
tags:
- Company
- Commodities
- Finance
- Real-Time
website: https://commoditypriceapi.com/
---
