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
- description: Retrieve key information about schools across the United States based on proximity to a location or filtered by name, type, and more. Returns school names, addresses, grades offered, type, and website
  name: GreatSchools School Essentials API
  slug: school-essentials
- description: Builds on School Essentials by adding GreatSchools School Rating Bands (below average, average, above average) to assess school quality.
  name: GreatSchools School Quality API
  slug: school-quality
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/greatschools/plans/greatschools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/greatschools-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/greatschools/rate-limits/greatschools-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/greatschools-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/greatschools/finops/greatschools-finops.yml
  title: ''
  type: FinOps
  url: finops/greatschools-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.greatschools.org/feed/
- group: auth
  href: https://artifacts.apis.io/greatschools/security/greatschools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greatschools-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/greatschools
- group: company
  title: ''
  type: Website
  url: https://www.greatschools.org
- group: other
  title: ''
  type: Developer Hub
  url: https://www.greatschools.org/api
created: '2026-03-16'
description: GreatSchools provides school information, ratings, and quality data via its Developer Hub APIs, including the School Essentials API for school details and the School Quality API for GreatSchools rating bands.
finops:
- has_sources: false
  method: generated
  name: GreatSchools Finops
  primary_unit: request
  service_category: API
  slug: greatschools-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/greatschools.png
layout: provider
modified: '2026-10-06'
name: GreatSchools
nav: Providers
network: true
overview: GreatSchools is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Schools, Education, Ratings, and Geolocation.
plans:
- name: GreatSchools Plans Pricing
  plan_count: 3
  slug: greatschools-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: GreatSchools Rate Limits
  slug: greatschools-rate-limits
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 8.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.13
  coverage:
    artifact_dirs: 8
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greatschools/greatschools-2026-06-20T182349.png
security:
- kind: domain-security
  name: GreatSchools Domain Security
  slug: greatschools-domain-security
  summary_line: TLSv1.2 · DMARC
slug: greatschools
tags:
- Schools
- Education
- Ratings
- Geolocation
website: https://www.greatschools.org
---
