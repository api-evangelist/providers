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
- description: Provides access to Dietagram's extensive food database and nutritional standards for integrating nutrition data into applications.
  name: Dietagram Nutrition API
  slug: dietagram
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/nutrition-exercise-api/plans/nutrition-exercise-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nutrition-exercise-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nutrition-exercise-api/rate-limits/nutrition-exercise-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nutrition-exercise-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nutrition-exercise-api/finops/nutrition-exercise-api-finops.yml
  title: ''
  type: FinOps
  url: finops/nutrition-exercise-api-finops.yml
- group: auth
  href: https://artifacts.apis.io/nutrition-exercise-api/security/nutrition-exercise-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nutrition-exercise-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://dietagram.com/
- group: build
  title: ''
  type: Integrations
  url: http://dietagram.com/apps
created: '2024-03-30'
description: The Dietagram Nutrition API is designed to simplify the integration of your application with Dietagram's extensive food database and nutritional standards. Rather than developing and maintaining your own nutrient database, you can rely on Dietagram for high-quality source data.
finops:
- has_sources: false
  method: generated
  name: Nutrition & Exercise API Finops
  primary_unit: request
  service_category: API
  slug: nutrition-exercise-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nutrition-exercise-api.png
layout: provider
modified: '2026-04-28'
name: Nutrition & Exercise API
nav: Providers
network: true
overview: Nutrition & Exercise API is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Exercise, Food, Health, and Nutrition.
plans:
- name: Nutrition & Exercise API Plans Pricing
  plan_count: 3
  slug: nutrition-exercise-api-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Nutrition & Exercise API Rate Limits
  slug: nutrition-exercise-api-rate-limits
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 8.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.07
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nutrition-exercise-api/nutrition-exercise-api-2026-06-20T190533.png
security:
- kind: domain-security
  name: Nutrition & Exercise API Domain Security
  slug: nutrition-exercise-api-domain-security
  summary_line: TLSv1.3
slug: nutrition-exercise-api
tags:
- Exercise
- Food
- Health
- Nutrition
website: http://dietagram.com/
---
