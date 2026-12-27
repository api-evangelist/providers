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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Render a chart image (PNG) from a GET request using the legacy Google Image Charts parameter set (cht, chs, chd, chxt, chco and related parameters). Successful renders return image/png with a one-year
  name: UrlChart Chart Image API
  slug: urlchart-chart-image-api
- description: 'UrlChart API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: UrlChart API
  slug: urlchart-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/urlchart/plans/urlchart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/urlchart-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/urlchart/rules/urlchart-rules.yml
  title: ''
  type: Spectral
  url: rules/urlchart-rules.yml
- group: design
  href: https://artifacts.apis.io/urlchart/json-ld/urlchart-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/urlchart-context.jsonld
- group: design
  href: https://artifacts.apis.io/urlchart/vocabulary/urlchart-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/urlchart-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/urlchart/data-model/urlchart-data-model.yml
  title: ''
  type: DataModel
  url: data-model/urlchart-data-model.yml
- group: design
  href: https://artifacts.apis.io/urlchart/conformance/urlchart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/urlchart-conformance.yml
- group: other
  href: https://artifacts.apis.io/urlchart/hosts/urlchart-hosts.yml
  title: ''
  type: Hosts
  url: hosts/urlchart-hosts.yml
- group: other
  href: https://artifacts.apis.io/urlchart/vendors/urlchart-vendors.yml
  title: ''
  type: Vendors
  url: vendors/urlchart-vendors.yml
- group: auth
  href: https://artifacts.apis.io/urlchart/security/urlchart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urlchart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://urlchart.com
- group: docs
  title: ''
  type: Documentation
  url: https://urlchart.com/apis.json
- group: docs
  title: ''
  type: Documentation
  url: https://urlchart.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://urlchart.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://urlchart.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://urlchart.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://urlchart.com/terms
coverage:
  checked: '2026-11-25'
  detail: The provider's documentation pages are HTML rendered with JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://urlchart.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: UrlChart provides a Chart Image API compatible with Google Image Charts URLs. It renders legacy chart URLs into PNG images via a simple GET request, supporting multi‑axis charts, thousand‑separator formatting, gradient fills and detailed compatibility reports. The service offers a free tier with 1,000 unique renders per month and paid plans for higher limits, all without requiring an API key for basic use. It aims to help developers migrate away from deprecated Google Image Charts by offering a drop‑in replacement that preserves existing URL parameters.
image: https://urlchart.com/chart?cht=bvs&chs=1000x525&chd=t:18,32,45,28,52&chxt=x,y&chco=2f5fe0&chf=bg,s,F6F8FC&chtt=UrlChart
json_schemas:
- name: GetApiMeResponse
  property_count: 1
  slug: urlchart-get-api-me-response
- name: GetApiUsageResponse
  property_count: 7
  slug: urlchart-get-api-usage-response
- name: PostChartRequest
  property_count: 1
  slug: urlchart-post-chart-request
- name: PostChartResponse
  property_count: 1
  slug: urlchart-post-chart-response
- name: PostGchartResponse
  property_count: 1
  slug: urlchart-post-gchart-response
jsonld:
- class_count: 5
  name: Urlchart Context
  property_count: 11
  slug: urlchart-context
layout: provider
modified: '2026-11-25'
name: UrlChart
nav: Providers
network: true
overview: 'UrlChart is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Charts, Image Generation, png, and Legacy Migration.


  The UrlChart catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UrlChart''s developer surface includes documentation, pricing, support, and 13 more developer resources.'
plans:
- name: UrlChart Plans Pricing
  plan_count: 1
  slug: urlchart-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: UrlChart API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: urlchart-rules
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 17.9
      score: 14.3
      weight: 0.15
    base: 26.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.81
  coverage:
    artifact_dirs: 17
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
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
  name: UrlChart Domain Security
  slug: urlchart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: urlchart
tags:
- Charts
- Image Generation
- png
- Legacy Migration
website: https://urlchart.com
---
