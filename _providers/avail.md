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
- description: Avail platform API providing programmatic access to rental property management capabilities including listings, applications, leases, payments, and maintenance requests. Avail does not publish an offi
  name: Avail API
  slug: avail-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/avail/security/avail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avail-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.avail.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.avail.com/education
- group: company
  title: ''
  type: Blog
  url: https://www.avail.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.avail.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.avail.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/helloavail
- group: other
  title: ''
  type: X
  url: https://twitter.com/helloavail
- group: commercial
  href: https://artifacts.apis.io/avail/plans/avail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/avail-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/avail/rate-limits/avail-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/avail-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/avail/finops/avail-finops.yml
  title: ''
  type: FinOps
  url: finops/avail-finops.yml
created: '2026-06-13'
description: Avail is a landlord-focused rental management platform offering tools for property listings, tenant applications, screening reports, lease agreements, rent payments, and maintenance requests. Designed for DIY independent landlords, Avail enables listing syndication across 19+ rental sites, state-specific digital lease signing, online rent collection, and maintenance request tracking through an all-in-one platform.
finops:
- has_sources: false
  method: generated
  name: Avail Finops
  primary_unit: ''
  service_category: ''
  slug: avail-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/avail.png
layout: provider
modified: '2026-06-13'
name: Avail
nav: Providers
network: true
overview: 'Avail is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Property Management, Rental Management, Landlord Software, Tenant Screening, and Lease Management.


  Avail''s developer surface includes documentation, engineering blog, pricing, support, and 7 more developer resources.'
plans:
- name: Avail Plans Pricing
  plan_count: 2
  slug: avail-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: Avail Rate Limits
  slug: avail-rate-limits
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 12.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.85
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avail/avail-2026-10-11T181456.png
security:
- kind: domain-security
  name: Avail Domain Security
  slug: avail-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: avail
tags:
- Property Management
- Rental Management
- Landlord Software
- Tenant Screening
- Lease Management
- Rent Collection
- Maintenance Requests
- Real Estate
website: https://www.avail.com/
---
