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
    pagination_ratio: false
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
  score: 31.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.stepmetrics.co
  baseurl_source: declared
  description: StepMetrics API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: StepMetrics API
  slug: stepmetrics-co-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/stepmetrics-co/plans/stepmetrics-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stepmetrics-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stepmetrics-co/rules/stepmetrics-co-rules.yml
  title: ''
  type: Spectral
  url: rules/stepmetrics-co-rules.yml
- group: design
  href: https://artifacts.apis.io/stepmetrics-co/json-ld/stepmetrics-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stepmetrics-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/stepmetrics-co/vocabulary/stepmetrics-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stepmetrics-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stepmetrics-co/data-model/stepmetrics-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stepmetrics-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/stepmetrics-co/conformance/stepmetrics-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stepmetrics-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stepmetrics-co/llms/stepmetrics-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stepmetrics-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/stepmetrics-co/well-known/stepmetrics-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stepmetrics-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/stepmetrics-co/hosts/stepmetrics-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stepmetrics-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/stepmetrics-co/vendors/stepmetrics-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stepmetrics-co-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://stepmetrics.co/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://stepmetrics.co/docs/install
- group: auth
  href: https://artifacts.apis.io/stepmetrics-co/security/stepmetrics-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stepmetrics-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stepmetrics.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://stepmetrics.co/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://stepmetrics.co/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stepmetrics.co/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stepmetrics.co/privacy/
coverage:
  checked: '2026-11-26'
  detail: The provider's documentation lists API endpoints but does not publish an OpenAPI, AsyncAPI, GraphQL SDL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://stepmetrics.co/docs/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: StepMetrics provides web analytics that integrates Google Search Console data with visitor behavior tracking, offering insights into which pages drive traffic, conversion funnels, bot filtering, and SEO performance. Their platform supports custom events, mobile SDK‑less tracking, and an MCP server for AI agents, aiming to help website owners increase visitor numbers and understand user actions across web and app environments.
image: https://stepmetrics.co/og/home.png
json_schemas:
- name: GetV1DashboardChartsResponse
  property_count: 6
  slug: stepmetrics-co-get-v1-dashboard-charts-response
- name: GetV1DashboardResponse
  property_count: 2
  slug: stepmetrics-co-get-v1-dashboard-response
- name: GetV1RatioMetricsResponse
  property_count: 8
  slug: stepmetrics-co-get-v1-ratio-metrics-response
- name: PatchV1OrgsOrgidRequest
  property_count: 1
  slug: stepmetrics-co-patch-v1-orgs-orgid-request
- name: PutV1DashboardChartsRequest
  property_count: 1
  slug: stepmetrics-co-put-v1-dashboard-charts-request
- name: PutV1RatioMetricsRequest
  property_count: 1
  slug: stepmetrics-co-put-v1-ratio-metrics-request
jsonld:
- class_count: 6
  name: Stepmetrics Co Context
  property_count: 16
  slug: stepmetrics-co-context
layout: provider
modified: '2026-11-26'
name: StepMetrics
nav: Providers
network: true
overview: 'StepMetrics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Web, SEO, Marketing, and Artificial Intelligence.


  The StepMetrics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StepMetrics'' developer surface includes documentation, getting-started guide, pricing, and 15 more developer resources.'
plans:
- name: StepMetrics Plans Pricing
  plan_count: 4
  slug: stepmetrics-co-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: StepMetrics API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: stepmetrics-co-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    base: 33.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.32
  coverage:
    artifact_dirs: 17
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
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
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StepMetrics Domain Security
  slug: stepmetrics-co-domain-security
  summary_line: TLSv1.3 · HSTS
slug: stepmetrics-co
tags:
- Analytics
- Web
- SEO
- Marketing
- Artificial Intelligence
website: https://stepmetrics.co/
---
