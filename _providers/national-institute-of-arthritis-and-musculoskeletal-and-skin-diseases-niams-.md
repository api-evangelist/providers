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
- description: The National Institute of Arthritis and Musculoskeletal and Skin Diseases (NIAMS) supports research into the causes, treatment, and prevention of arthritis and musculoskeletal and skin diseases.
  name: National Institute of Arthritis and Musculoskeletal and Skin Diseases (NIAMS)
  slug: niams
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams-/plans/national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams--plans-pricing.yml
  title: ''
  type: Plans
  url: plans/national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams--plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams-/rate-limits/national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams--rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams--rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams-/finops/national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams--finops.yml
  title: ''
  type: FinOps
  url: finops/national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams--finops.yml
- group: auth
  href: https://artifacts.apis.io/national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams-/security/national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams--domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams--domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-institute-of-arthritis-and-musculoskeletal-and-skin-disease-niams
- group: company
  title: ''
  type: Website
  url: https://www.niams.nih.gov/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.niams.nih.gov/contact
created: '2024-11-21'
description: The National Institute of Arthritis and Musculoskeletal and Skin Diseases (NIAMS) is part of the U.S. National Institutes of Health and supports research into the causes, treatment, and prevention of arthritis and musculoskeletal and skin diseases. NIAMS publishes health information, research resources, and grant data via its website.
finops:
- has_sources: false
  method: generated
  name: National Institute of Arthritis and Musculoskeletal and Skin Diseases (NIAMS) Finops
  primary_unit: request
  service_category: API
  slug: national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams--finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams-.png
layout: provider
modified: '2026-04-28'
name: National Institute of Arthritis and Musculoskeletal and Skin Diseases (NIAMS)
nav: Providers
network: true
overview: National Institute of Arthritis and Musculoskeletal and Skin Diseases (NIAMS) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Health, NIH, and Research.
plans:
- name: National Institute of Arthritis and Musculoskeletal and Skin Diseases (NIAMS) Plans Pricing
  plan_count: 3
  slug: national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams--plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: National Institute of Arthritis and Musculoskeletal and Skin Diseases (NIAMS) Rate Limits
  slug: national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams--rate-limits
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 8.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.47
  coverage:
    artifact_dirs: 8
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams-/national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams--2026-06-20T190024.png
security:
- kind: domain-security
  name: National Institute of Arthritis and Musculoskeletal and Skin Diseases (NIAMS) Domain Security
  slug: national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams--domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: national-institute-of-arthritis-and-musculoskeletal-and-skin-diseases-niams-
tags:
- Federal Government
- Health
- NIH
- Research
website: https://www.niams.nih.gov/
---
