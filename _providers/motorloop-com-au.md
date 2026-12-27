---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    operation_distinctiveness: false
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.motorloop.com.au
  baseurl_source: declared
  description: 'MotorLoop API as documented publicly: 32 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MotorLoop API
  slug: motorloop-com-au-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/motorloop-com-au/capabilities/motorloop-com-au-capability-edges.yml
  title: MotorLoop Business Capability Map
  type: CapabilityMap
  url: capabilities/motorloop-com-au-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/motorloop-com-au/rules/motorloop-com-au-rules.yml
  title: ''
  type: Spectral
  url: rules/motorloop-com-au-rules.yml
- group: design
  href: https://artifacts.apis.io/motorloop-com-au/json-ld/motorloop-com-au-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/motorloop-com-au-context.jsonld
- group: design
  href: https://artifacts.apis.io/motorloop-com-au/vocabulary/motorloop-com-au-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/motorloop-com-au-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/motorloop-com-au/data-model/motorloop-com-au-data-model.yml
  title: ''
  type: DataModel
  url: data-model/motorloop-com-au-data-model.yml
- group: design
  href: https://artifacts.apis.io/motorloop-com-au/conformance/motorloop-com-au-conformance.yml
  title: ''
  type: Conformance
  url: conformance/motorloop-com-au-conformance.yml
- group: other
  href: https://artifacts.apis.io/motorloop-com-au/hosts/motorloop-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/motorloop-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/motorloop-com-au/vendors/motorloop-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/motorloop-com-au-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://motorloop.com.au/terms
- group: operate
  title: ''
  type: Support
  url: https://motorloop.com.au/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://motorloop.com.au/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://motorloop.com.au/news
- group: start
  title: ''
  type: Login
  url: https://motorloop.com.au/login
- group: docs
  title: ''
  type: Documentation
  url: https://motorloop.com.au/cars/guides
- group: docs
  title: ''
  type: APIReference
  url: https://motorloop.com.au/developers
- group: auth
  href: https://artifacts.apis.io/motorloop-com-au/security/motorloop-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motorloop-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://motorloop.com.au/
created: '2026-11-18'
description: MotorLoop is an Australian car marketplace that enables users to buy, sell and showcase used cars. It offers AI‑generated ads, market‑based pricing, and a searchable showroom across Australia, providing tools for dealers and private sellers alike.
image: https://motorloop.com.au/opengraph-image
json_schemas:
- name: PostApiVehiclesIdFlagsRequest
  property_count: 3
  slug: motorloop-com-au-post-api-vehicles-id-flags-request
- name: PostApiVehiclesIdImagesRequest
  property_count: 2
  slug: motorloop-com-au-post-api-vehicles-id-images-request
- name: PostApiVehiclesIdPriceRequest
  property_count: 2
  slug: motorloop-com-au-post-api-vehicles-id-price-request
- name: PostApiVehiclesIdStatusRequest
  property_count: 1
  slug: motorloop-com-au-post-api-vehicles-id-status-request
- name: PostApiVehiclesRequest
  property_count: 13
  slug: motorloop-com-au-post-api-vehicles-request
- name: PutApiVehiclesIdRequest
  property_count: 7
  slug: motorloop-com-au-put-api-vehicles-id-request
jsonld:
- class_count: 8
  name: Motorloop Com Au Context
  property_count: 18
  slug: motorloop-com-au-context
layout: provider
modified: '2026-11-18'
name: MotorLoop
nav: Providers
network: true
overview: 'MotorLoop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Marketplace, Australia, and Used Cars.


  The MotorLoop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MotorLoop''s developer surface includes support, documentation, API reference, and 14 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: MotorLoop API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: motorloop-com-au-rules
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 26.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.94
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 20.9
    discoverability: 67.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.9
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
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MotorLoop Domain Security
  slug: motorloop-com-au-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: motorloop-com-au
tags:
- Company
- Automotive
- Marketplace
- Australia
- Used Cars
- Artificial Intelligence
website: https://motorloop.com.au/
---
