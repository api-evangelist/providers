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
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides free real‑time spot prices for various metals via a public API.
  name: MetalCharts API
  slug: metalcharts-api
- baseURL: https://api.metalcharts.org
  baseurl_source: declared
  description: 'MetalCharts API as documented publicly: 51 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MetalCharts API
  slug: metalcharts-org-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/metalcharts-org/capabilities/metalcharts-org-capability-edges.yml
  title: MetalCharts Business Capability Map
  type: CapabilityMap
  url: capabilities/metalcharts-org-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/metalcharts-org/plans/metalcharts-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metalcharts-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/metalcharts-org/rules/metalcharts-org-rules.yml
  title: ''
  type: Spectral
  url: rules/metalcharts-org-rules.yml
- group: design
  href: https://artifacts.apis.io/metalcharts-org/json-ld/metalcharts-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/metalcharts-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/metalcharts-org/vocabulary/metalcharts-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/metalcharts-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/metalcharts-org/data-model/metalcharts-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/metalcharts-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/metalcharts-org/conformance/metalcharts-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metalcharts-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/metalcharts-org/llms/metalcharts-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metalcharts-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/metalcharts-org/well-known/metalcharts-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/metalcharts-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/metalcharts-org/hosts/metalcharts-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metalcharts-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/metalcharts-org/vendors/metalcharts-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/metalcharts-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://metalcharts.org/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://metalcharts.org/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://metalcharts.org/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://metalcharts.org/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://metalcharts.org/news
- group: other
  title: ''
  type: Leadership
  url: https://metalcharts.org/team/editorial
- group: docs
  title: ''
  type: Documentation
  url: https://metalcharts.org/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://metalcharts.org/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.metalcharts.org</code
- group: auth
  href: https://artifacts.apis.io/metalcharts-org/security/metalcharts-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metalcharts-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metalcharts.org/
coverage:
  checked: '2026-11-18'
  detail: MetalCharts provides API documentation pages but no published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://metalcharts.org/api/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MetalCharts provides free, real‑time spot prices and interactive charts for gold, silver, platinum, palladium, copper and other base metals. It offers market data from exchanges such as COMEX, LBMA, Shanghai Gold Exchange and more, along with calculators, portfolio tracking and premium subscription features. The platform also supplies an API with a free tier of 200 requests per month for live price data.
image: https://metalcharts.org/opengraph-image-f94cjx?d537834ec61852a9
json_schemas:
- name: GetV1IndiaHistoryResponse
  property_count: 17
  slug: metalcharts-org-get-v1-india-history-response
- name: GetV1IndiaResponse
  property_count: 19
  slug: metalcharts-org-get-v1-india-response
- name: GetV1MetalsResponse
  property_count: 14
  slug: metalcharts-org-get-v1-metals-response
- name: GetV1ShanghaiGoldHistoryResponse
  property_count: 19
  slug: metalcharts-org-get-v1-shanghai-gold-history-response
- name: GetV1ShanghaiHistoryResponse
  property_count: 19
  slug: metalcharts-org-get-v1-shanghai-history-response
- name: GetV1ShanghaiResponse
  property_count: 18
  slug: metalcharts-org-get-v1-shanghai-response
jsonld:
- class_count: 44
  name: Metalcharts Org Context
  property_count: 51
  slug: metalcharts-org-context
layout: provider
modified: '2026-11-18'
name: MetalCharts
nav: Providers
network: true
overview: 'MetalCharts is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Metals, Finance, Data, and Charts.


  The MetalCharts catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MetalCharts'' developer surface includes pricing, documentation, changelog, and 19 more developer resources.'
plans:
- name: MetalCharts Plans Pricing
  plan_count: 2
  slug: metalcharts-org-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: MetalCharts API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 4
  slug: metalcharts-org-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 31.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.8
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 14.0
    discoverability: 58.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.8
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metalcharts-org/metalcharts-org-2026-12-08T230901.png
security:
- kind: domain-security
  name: MetalCharts Domain Security
  slug: metalcharts-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: metalcharts-org
tags:
- Metals
- Finance
- Data
- Charts
website: https://metalcharts.org/
---
