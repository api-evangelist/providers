---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST and MCP API for fuel, vehicle and journey calculations
  name: Road User Tools API
  slug: road-user-tools-api
- description: 'Road User Tools API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Road User Tools API
  slug: roaduser-tools-api
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/roaduser-tools/rate-limits/roaduser-tools-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/roaduser-tools-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/roaduser-tools/rules/roaduser-tools-rules.yml
  title: ''
  type: Spectral
  url: rules/roaduser-tools-rules.yml
- group: design
  href: https://artifacts.apis.io/roaduser-tools/json-ld/roaduser-tools-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roaduser-tools-context.jsonld
- group: design
  href: https://artifacts.apis.io/roaduser-tools/vocabulary/roaduser-tools-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roaduser-tools-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/roaduser-tools/data-model/roaduser-tools-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roaduser-tools-data-model.yml
- group: auth
  href: https://artifacts.apis.io/roaduser-tools/authentication/roaduser-tools-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roaduser-tools-authentication.yml
- group: design
  href: https://artifacts.apis.io/roaduser-tools/conformance/roaduser-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roaduser-tools-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roaduser-tools/well-known/roaduser-tools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roaduser-tools-well-known.yml
- group: other
  href: https://artifacts.apis.io/roaduser-tools/hosts/roaduser-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roaduser-tools-hosts.yml
- group: other
  href: https://artifacts.apis.io/roaduser-tools/vendors/roaduser-tools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roaduser-tools-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://roaduser.tools/api/docs
- group: auth
  href: https://artifacts.apis.io/roaduser-tools/security/roaduser-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roaduser-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roaduser.tools/
- group: docs
  title: ''
  type: Documentation
  url: https://roaduser.tools/api/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://roaduser.tools/api-mcp/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roaduser.tools/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roaduser.tools/terms/
created: '2026-11-23'
description: Road User Tools provides a suite of fuel, vehicle and journey calculators for drivers, riders and cyclists. Their web‑based tools convert fuel economy, tyre pressure, power, torque, speed and distance, and calculate fuel costs and journey times using the same calculation engine as Watch & Navy products. The service is privacy‑friendly, multilingual, and offers a JSON REST API and Model Context Protocol for integration with AI agents and other applications.
image: https://roaduser.tools/roadusertools-preview.webp
json_schemas:
- name: PostApiV1JourneyTimeRequest
  property_count: 2
  slug: roaduser-tools-post-api-v1-journey-time-request
- name: PostApiV1JourneyTimeResponse
  property_count: 2
  slug: roaduser-tools-post-api-v1-journey-time-response
jsonld:
- class_count: 2
  name: Roaduser Tools Context
  property_count: 4
  slug: roaduser-tools-context
layout: provider
modified: '2026-11-23'
name: Road User Tools
nav: Providers
network: true
overview: 'Road User Tools is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tools, Calculators, Fuel, and Vehicles.


  The Road User Tools catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Road User Tools'' developer surface includes authentication, getting-started guide, documentation, API reference, and 13 more developer resources.'
random_paper: 35
rate_limits:
- limit_count: 2
  name: Road User Tools Rate Limits
  slug: roaduser-tools-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Road User Tools API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: roaduser-tools-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 27.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.26
  coverage:
    artifact_dirs: 17
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Road User Tools Authentication
  slug: roaduser-tools-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Road User Tools Domain Security
  slug: roaduser-tools-domain-security
  summary_line: TLSv1.3 · HSTS
slug: roaduser-tools
tags:
- Company
- Tools
- Calculators
- Fuel
- Vehicles
- Journey
website: https://roaduser.tools/
---
