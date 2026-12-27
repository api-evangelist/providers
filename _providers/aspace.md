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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://spectral.aspace.company
  baseurl_source: declared
  description: 'ASPACE Soil API (spectral.aspace.company/v1): soil properties at any coordinate as a point, profile or field-wide raster, management-zone maps, daily water, nitrogen and carbon balances with forecasts'
  name: ASPACE API
  slug: aspace-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/aspace/rules/aspace-rules.yml
  title: ''
  type: Spectral
  url: rules/aspace-rules.yml
- group: design
  href: https://artifacts.apis.io/aspace/json-ld/aspace-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aspace-context.jsonld
- group: design
  href: https://artifacts.apis.io/aspace/vocabulary/aspace-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aspace-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aspace/data-model/aspace-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aspace-data-model.yml
- group: design
  href: https://artifacts.apis.io/aspace/conventions/aspace-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aspace-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aspace/authentication/aspace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aspace-authentication.yml
- group: other
  href: https://artifacts.apis.io/aspace/vendors/aspace-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aspace-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/aspace/plans/aspace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aspace-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aspace/conformance/aspace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aspace-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aspace/llms/aspace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aspace-llms.txt
- group: other
  href: https://artifacts.apis.io/aspace/hosts/aspace-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aspace-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.aspace.company/dashboard/register/?next=%2Fdashboard%2Fadd%2F
- group: company
  title: ''
  type: Newsroom
  url: https://www.aspace.company/news/
- group: auth
  href: https://artifacts.apis.io/aspace/security/aspace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aspace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aspace.company/
- group: docs
  title: ''
  type: Documentation
  url: https://www.aspace.company/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aspace.company/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.aspace.company/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aspace.company/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aspace.company/terms-of-service/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.aspace.company/developers/console/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.aspace.company/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: ASPACE provides soil intelligence solutions that help farmers and agronomists optimize fertilisation and irrigation. Their platform delivers field‑by‑field soil maps, nitrogen and water balance analyses, and variable‑rate prescription maps across Europe, the Middle East, Africa and the US corn belt. The first field is free, supporting up to 10 ha, with scalable plans for larger operations.
image: https://www.aspace.company/assets/img/og-image.jpg
json_schemas:
- name: DeleteV1SoilCalibrateLabsResponse
  property_count: 1
  slug: aspace-delete-v1-soil-calibrate-labs-response
- name: PostV1SoilCalibrateRequest
  property_count: 1
  slug: aspace-post-v1-soil-calibrate-request
- name: PostV1SoilCalibrateResponse
  property_count: 1
  slug: aspace-post-v1-soil-calibrate-response
- name: PostV1SoilGroupsResponse
  property_count: 7
  slug: aspace-post-v1-soil-groups-response
- name: PostV1SoilPixelRequest
  property_count: 3
  slug: aspace-post-v1-soil-pixel-request
jsonld:
- class_count: 5
  name: Aspace Context
  property_count: 13
  slug: aspace-context
layout: provider
modified: '2026-12-21'
name: ASPACE
nav: Providers
network: true
overview: 'ASPACE is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Soil, Farming, Data Analytics, and Platform.


  The ASPACE catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ASPACE''s developer surface includes authentication, signup flow, documentation, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: ASPACE Plans Pricing
  plan_count: 6
  slug: aspace-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: ASPACE Rate Limits
  slug: aspace-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: ASPACE API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: aspace-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 37.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.56
  coverage:
    artifact_dirs: 19
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 16.1
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ASPACE Authentication
  slug: aspace-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ASPACE Domain Security
  slug: aspace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aspace
tags:
- Agriculture
- Soil
- Farming
- Data Analytics
- Platform
- Company
website: https://www.aspace.company/
---
