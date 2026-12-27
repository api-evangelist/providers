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
    pagination_ratio: paginated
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
  score: 34.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Generate chart images via a JSON API.
  name: Chart Image API
  slug: chart-image-api
- baseURL: https://szum.io
  baseurl_source: declared
  description: Szum API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Szum API
  slug: szum-io-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/szum-io/capabilities/szum-io-capability-edges.yml
  title: Szum Business Capability Map
  type: CapabilityMap
  url: capabilities/szum-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/szum-io/plans/szum-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/szum-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/szum-io/rules/szum-io-rules.yml
  title: ''
  type: Spectral
  url: rules/szum-io-rules.yml
- group: design
  href: https://artifacts.apis.io/szum-io/json-ld/szum-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/szum-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/szum-io/vocabulary/szum-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/szum-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/szum-io/data-model/szum-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/szum-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/szum-io/changelog/szum-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/szum-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/szum-io/authentication/szum-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/szum-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/szum-io/conformance/szum-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/szum-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/szum-io/llms/szum-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/szum-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/szum-io/well-known/szum-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/szum-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/szum-io/hosts/szum-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/szum-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/szum-io/vendors/szum-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/szum-io-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://szum.io/pricing
- group: start
  title: ''
  type: Login
  url: https://szum.io/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://szum.io/docs/changelog
- group: auth
  href: https://artifacts.apis.io/szum-io/security/szum-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/szum-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://szum.io/
- group: docs
  title: ''
  type: Documentation
  url: https://szum.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://szum.io/chart-image-api
- group: operate
  title: ''
  type: Support
  url: https://szum.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://szum.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://szum.io/terms-of-service
created: '2026-11-26'
description: Szum provides a chart design system that integrates with ChatGPT, Claude, Figma, and code environments. It offers a unified visual language for creating, styling, and exporting charts as PNG or SVG via an API and SDKs. The platform includes a web editor, team collaboration features, and extensive documentation for developers. Szum aims to simplify data visualization across AI agents, web apps, and design tools, ensuring consistent styling and easy embedding.
image: https://szum.io/opengraph-image?64789a9c732bfc55
json_schemas:
- name: GetApiChartRulesResponse
  property_count: 3
  slug: szum-io-get-api-chart-rules-response
- name: GetApiChartsIdResponse
  property_count: 6
  slug: szum-io-get-api-charts-id-response
- name: PostApiChartsIdVersionsNumberRestoreResponse
  property_count: 11
  slug: szum-io-post-api-charts-id-versions-number-restore-response
- name: PostApiChartsRequest
  property_count: 4
  slug: szum-io-post-api-charts-request
- name: PostApiChartsResponse
  property_count: 5
  slug: szum-io-post-api-charts-response
- name: PostValidateRequest
  property_count: 4
  slug: szum-io-post-validate-request
- name: PostValidateResponse
  property_count: 4
  slug: szum-io-post-validate-response
jsonld:
- class_count: 31
  name: Szum Io Context
  property_count: 42
  slug: szum-io-context
layout: provider
modified: '2026-11-26'
name: Szum
nav: Providers
network: true
overview: 'Szum is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Charting, Visualization, and Design Systems.


  The Szum catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Szum''s developer surface includes changelog, authentication, pricing, documentation, API reference, support, and 17 more developer resources.'
plans:
- name: Szum Plans Pricing
  plan_count: 4
  slug: szum-io-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Szum API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 1
  slug: szum-io-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 36.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.99
  coverage:
    artifact_dirs: 21
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 37.0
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Szum Authentication
  slug: szum-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Szum Domain Security
  slug: szum-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: szum-io
tags:
- Company
- Charting
- Visualization
- Design Systems
website: https://szum.io/
---
