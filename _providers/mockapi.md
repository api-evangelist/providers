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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: mockAPI is a hosted platform for generating REST mock APIs. Users define resources, fields, and relationships through a web UI and mockAPI exposes auto-generated CRUD endpoints with optional custom re
  name: mockAPI
  slug: mockapi
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/mockapi/plans/mockapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mockapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mockapi/rate-limits/mockapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mockapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mockapi/finops/mockapi-finops.yml
  title: ''
  type: FinOps
  url: finops/mockapi-finops.yml
- group: auth
  href: https://artifacts.apis.io/mockapi/security/mockapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mockapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mockapi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/mockapi-io/docs/wiki
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/mockapi-io/docs/wiki/Getting-Started
- group: build
  title: ''
  type: GitHub
  url: https://github.com/mockapi-io
- group: start
  title: ''
  type: Login
  url: https://mockapi.io/
- group: design
  href: https://artifacts.apis.io/mockapi/json-ld/mockapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mockapi-context.jsonld
- group: docs
  href: https://artifacts.apis.io/mockapi/json-schema/mockapi-resource-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/mockapi-resource-schema.json
- group: agent
  title: ''
  type: LlmsText
  url: https://mockapi.io/llms.txt
created: '2025-01-08'
description: mockAPI.io is a hosted mock API service that lets developers create custom REST endpoints, define resource schemas, and generate fake data for testing and prototyping web and mobile applications. Users define resources in a web UI and mockAPI provisions a fully working REST endpoint with CRUD semantics, custom response codes, and seed data so teams can prototype against realistic API behavior without standing up a backend.
finops:
- has_sources: false
  method: generated
  name: mockAPI Finops
  primary_unit: request
  service_category: API
  slug: mockapi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mockapi.png
json_schemas:
- name: mockAPI Resource
  property_count: 7
  slug: mockapi-resource
jsonld:
- class_count: 3
  name: Mockapi Context
  property_count: 0
  slug: mockapi-context
layout: provider
modified: '2026-04-28'
name: mockAPI
nav: Providers
network: true
overview: 'mockAPI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Mocking, CRUD, Mock Servers, Mocking, and Platform.


  The mockAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  mockAPI''s developer surface includes documentation, getting-started guide, GitHub presence, and 9 more developer resources.'
plans:
- name: mockAPI Plans Pricing
  plan_count: 3
  slug: mockapi-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: mockAPI Rate Limits
  slug: mockapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: mockAPI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: mockapi-jsonschema-spectral-rules
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 18.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.3
  coverage:
    artifact_dirs: 11
    catalog_earned: 46.3
    catalog_earned_first_party: 0.0
    catalog_gap: 68.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 9.8
    contract_quality: 7.9
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 17.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mockapi/mockapi-2026-06-20T185632.png
security:
- kind: domain-security
  name: mockAPI Domain Security
  slug: mockapi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mockapi
tags:
- API Mocking
- CRUD
- Mock Servers
- Mocking
- Platform
- Prototyping
- REST
- Testing
website: https://mockapi.io/
---
