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
    operation_distinctiveness: mostly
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The HVAC Builder API provides REST endpoints for managing projects, retrieving system configurations, and accessing simulation results. Documentation is available at the reference page.
  name: HVAC Builder API
  slug: hvac-builder-api
- description: 'HVAC Builder API as documented publicly: 36 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: HVAC Builder API
  slug: hvacbuilder-app-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/hvacbuilder-app/plans/hvacbuilder-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hvacbuilder-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hvacbuilder-app/rules/hvacbuilder-app-rules.yml
  title: ''
  type: Spectral
  url: rules/hvacbuilder-app-rules.yml
- group: design
  href: https://artifacts.apis.io/hvacbuilder-app/json-ld/hvacbuilder-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hvacbuilder-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/hvacbuilder-app/vocabulary/hvacbuilder-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hvacbuilder-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hvacbuilder-app/data-model/hvacbuilder-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hvacbuilder-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/hvacbuilder-app/conformance/hvacbuilder-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hvacbuilder-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hvacbuilder-app/well-known/hvacbuilder-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hvacbuilder-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/hvacbuilder-app/hosts/hvacbuilder-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hvacbuilder-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hvacbuilder.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hvacbuilder.app/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://hvacbuilder.app/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://hvacbuilder.app/reference
- group: auth
  href: https://artifacts.apis.io/hvacbuilder-app/security/hvacbuilder-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hvacbuilder-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hvacbuilder.app/
- group: docs
  title: ''
  type: Documentation
  url: https://hvacbuilder.app/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://hvacbuilder.app/pricing
coverage:
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://hvacbuilder.app/reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: HVAC Builder provides a web‑based platform to design, solve, and simulate custom HVAC systems. Users can build 3‑D models, run thermodynamic calculations, and simulate a full year of operation against real weather data. The service offers a free tier and paid plans with additional compute tokens, saved projects, and advanced features. It targets engineers, architects, and building managers seeking accessible HVAC analysis without installing desktop software.
image: https://hvacbuilder.app/shots/og/home.jpg
json_schemas:
- name: GetApiMeResponse
  property_count: 4
  slug: hvacbuilder-app-get-api-me-response
- name: PostApiRateIeerRequest
  property_count: 4
  slug: hvacbuilder-app-post-api-rate-ieer-request
- name: PostApiRateIeerResponse
  property_count: 4
  slug: hvacbuilder-app-post-api-rate-ieer-response
- name: PostApiReportChartRequest
  property_count: 4
  slug: hvacbuilder-app-post-api-report-chart-request
- name: PostApiReportRequest
  property_count: 6
  slug: hvacbuilder-app-post-api-report-request
- name: PostApiWeatherGenerateRequest
  property_count: 4
  slug: hvacbuilder-app-post-api-weather-generate-request
jsonld:
- class_count: 19
  name: Hvacbuilder App Context
  property_count: 40
  slug: hvacbuilder-app-context
layout: provider
modified: '2026-11-11'
name: HVAC Builder
nav: Providers
network: true
overview: 'HVAC Builder is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include HVAC, Engineering, Simulation, Web App, and Free Tier.


  The HVAC Builder catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HVAC Builder''s developer surface includes changelog, API reference, documentation, pricing, and 12 more developer resources.'
plans:
- name: HVAC Builder Plans Pricing
  plan_count: 5
  slug: hvacbuilder-app-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: HVAC Builder API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: hvacbuilder-app-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 30.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.08
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 31.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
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
screenshot: https://apis.io/screenshots/hvacbuilder-app/hvacbuilder-app-2026-12-08T215529.png
security:
- kind: domain-security
  name: HVAC Builder Domain Security
  slug: hvacbuilder-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hvacbuilder-app
tags:
- HVAC
- Engineering
- Simulation
- Web App
- Free Tier
website: https://hvacbuilder.app/
---
