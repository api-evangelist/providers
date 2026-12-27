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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.apptrendkit.com
  baseurl_source: declared
  description: AppTrendKit API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: AppTrendKit API
  slug: apptrendkit-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/apptrendkit-com/plans/apptrendkit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apptrendkit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apptrendkit-com/rules/apptrendkit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/apptrendkit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/apptrendkit-com/json-ld/apptrendkit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apptrendkit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/apptrendkit-com/vocabulary/apptrendkit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apptrendkit-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/apptrendkit-com/data-model/apptrendkit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apptrendkit-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/apptrendkit-com/conformance/apptrendkit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apptrendkit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apptrendkit-com/llms/apptrendkit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apptrendkit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/apptrendkit-com/mcp/apptrendkit-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apptrendkit-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/apptrendkit-com/well-known/apptrendkit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apptrendkit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/apptrendkit-com/hosts/apptrendkit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apptrendkit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/apptrendkit-com/vendors/apptrendkit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apptrendkit-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.apptrendkit.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.apptrendkit.com/blog
- group: auth
  href: https://artifacts.apis.io/apptrendkit-com/security/apptrendkit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apptrendkit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.apptrendkit.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.apptrendkit.com/docs/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apptrendkit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apptrendkit.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.apptrendkit.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.apptrendkit.com/support
coverage:
  checked: '2026-12-08'
  detail: Provider documentation is HTML only and does not publish an OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.apptrendkit.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-08'
description: AppTrendKit provides iOS app market research tools for small teams, offering data on app downloads, revenue estimates, keyword rankings, and top charts. The platform delivers daily updated App Store intelligence through a JSON REST API, enabling developers and marketers to make data‑driven decisions without needing a signup to browse basic insights.
image: https://www.apptrendkit.com/opengraph-image
json_schemas:
- name: GetApiV1AppsIosIoidHistoryResponse
  property_count: 6
  slug: apptrendkit-com-get-api-v1-apps-ios-ioid-history-response
- name: GetApiV1AppsIosIoidKeywordRanksResponse
  property_count: 4
  slug: apptrendkit-com-get-api-v1-apps-ios-ioid-keyword-ranks-response
- name: GetApiV1AppsIosIoidMetricsResponse
  property_count: 5
  slug: apptrendkit-com-get-api-v1-apps-ios-ioid-metrics-response
- name: GetApiV1AppsIosIoidReviewsResponse
  property_count: 5
  slug: apptrendkit-com-get-api-v1-apps-ios-ioid-reviews-response
- name: GetApiV1CategoriesResponse
  property_count: 2
  slug: apptrendkit-com-get-api-v1-categories-response
- name: GetApiV1MarketsResponse
  property_count: 3
  slug: apptrendkit-com-get-api-v1-markets-response
jsonld:
- class_count: 9
  name: Apptrendkit Com Context
  property_count: 21
  slug: apptrendkit-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.apptrendkit.com.
  name: AppTrendKit MCP Server
  slug: apptrendkit-com-mcp-yml
modified: '2026-12-08'
name: AppTrendKit
nav: Providers
network: true
overview: 'AppTrendKit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include App Trend Kit, iOS, App Store, Market Research, and Analytics.


  The AppTrendKit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AppTrendKit''s developer surface includes engineering blog, documentation, pricing, support, and 16 more developer resources.'
plans:
- name: AppTrendKit Plans Pricing
  plan_count: 3
  slug: apptrendkit-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: AppTrendKit API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: apptrendkit-com-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 32.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.85
  coverage:
    artifact_dirs: 19
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 32.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AppTrendKit Domain Security
  slug: apptrendkit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apptrendkit-com
tags:
- App Trend Kit
- iOS
- App Store
- Market Research
- Analytics
website: https://www.apptrendkit.com
---
