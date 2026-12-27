---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: Developer API for real-time and historical motorsports data across multiple racing series.
  name: Racing Data
  slug: racing-data
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/racing-data/plans/racing-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/racing-data-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/racing-data/rate-limits/racing-data-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/racing-data-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/racing-data/finops/racing-data-finops.yml
  title: ''
  type: FinOps
  url: finops/racing-data-finops.yml
- group: company
  title: ''
  type: Website
  url: https://racing-data.org
created: '2025-02-06'
description: Racing Data is a developer-focused API providing real-time updates and historical statistics across racing series, including Formula One, IndyCar, and others. It is intended for building custom data sets and analytics experiences on top of motorsports data.
finops:
- has_sources: false
  method: generated
  name: Racing Data Finops
  primary_unit: request
  service_category: API
  slug: racing-data-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/racing-data.png
layout: provider
modified: '2026-09-16'
name: Racing Data
nav: Providers
network: true
overview: Racing Data is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Motorsports, Formula One, Indy Car, Racing, and Statistics.
plans:
- name: Racing Data Plans Pricing
  plan_count: 3
  slug: racing-data-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Racing Data Rate Limits
  slug: racing-data-rate-limits
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 8.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.59
  coverage:
    artifact_dirs: 6
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: racing-data
tags:
- Motorsports
- Formula One
- Indy Car
- Racing
- Statistics
- Real-Time Data
website: https://racing-data.org
---
