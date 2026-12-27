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
api_count: 2
apis:
- description: Honda's customer satisfaction API includes roadside assistance, maintenance programs, and vehicle-service contracts for customers and dealers.
  name: Honda Customer Satisfaction API
  slug: honda-customer-satisfaction-api
- description: Honda Rating Services Web API for vehicle rating and pricing data.
  name: Honda Rating Service API
  slug: honda-rating-service-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/honda/plans/honda-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/honda-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/honda/rate-limits/honda-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/honda-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/honda/finops/honda-finops.yml
  title: ''
  type: FinOps
  url: finops/honda-finops.yml
- group: auth
  href: https://artifacts.apis.io/honda/security/honda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honda-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/honda
- group: company
  title: ''
  type: Website
  url: https://www.honda.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.honda.com/
created: '2025-02-25'
description: Honda Motor Co., Ltd. is a Japanese multinational manufacturer known for automobiles, motorcycles, and power equipment. Honda provides APIs for customer satisfaction programs, roadside assistance, vehicle services, and dealer integration.
finops:
- has_sources: false
  method: generated
  name: Honda Finops
  primary_unit: request
  service_category: API
  slug: honda-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/honda.png
layout: provider
modified: '2026-04-28'
name: Honda
nav: Providers
network: true
overview: Honda is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automobiles, Automotive, Cars, and Vehicles.
plans:
- name: Honda Plans Pricing
  plan_count: 3
  slug: honda-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Honda Rate Limits
  slug: honda-rate-limits
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 9.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.72
  coverage:
    artifact_dirs: 7
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/honda/honda-2026-06-20T182819.png
security:
- kind: domain-security
  name: Honda Domain Security
  slug: honda-domain-security
  summary_line: TLSv1.3
slug: honda
tags:
- Automobiles
- Automotive
- Cars
- Vehicles
website: https://www.honda.com/
---
