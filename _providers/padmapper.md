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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PadMapper provides a web-based rental listing search service covering apartments, houses, condos, and rooms for rent across major US and Canadian cities. The platform is powered by Zumper and aggregat
  name: PadMapper Rental Listings
  slug: padmapper-rental-listings
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://padmapper.com
- group: auth
  href: https://artifacts.apis.io/padmapper/security/padmapper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/padmapper-domain-security.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/padmapper/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/padmapper/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/padmapper/refs/heads/main/finops/finops.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.padmapper.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.padmapper.com/privacy
- group: operate
  title: ''
  type: ContactEmail
  url: mailto:hello@padmapper.com
- group: other
  title: ''
  type: X
  url: https://x.com/padmapper
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/padmapper/
- group: commercial
  href: https://artifacts.apis.io/padmapper/terms/padmapper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/padmapper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/padmapper/privacy/padmapper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/padmapper-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/padmapper/eligibility/padmapper-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/padmapper-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/padmapper/ai-preferences/padmapper-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/padmapper-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/padmapper/data-license/padmapper-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/padmapper-data-license.yml
created: '2026-06-13'
description: PadMapper is a location-based apartment and rental search platform that plots rental listings on an interactive map, enabling renters to search, filter, and discover rental properties across the US and Canada. Powered by Zumper, the platform aggregates over one million active listings with real-time filtering by price, bedrooms, bathrooms, amenities, and neighborhood. PadMapper does not offer a formal public API; programmatic access to listing data is not officially supported and is prohibited by its Terms of Service.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/padmapper.png
layout: provider
modified: '2026-09-16'
name: PadMapper
nav: Providers
network: true
overview: PadMapper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Rental Listings, Apartment Search, Map-Based Search, and Housing.
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 34
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 13.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.89
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/padmapper/padmapper-2026-06-20T191318.png
security:
- kind: domain-security
  name: PadMapper Domain Security
  slug: padmapper-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: padmapper
tags:
- Real Estate
- Rental Listings
- Apartment Search
- Map-Based Search
- Housing
- Property Discovery
- Rental Market Data
website: https://padmapper.com
---
