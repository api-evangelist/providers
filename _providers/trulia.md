---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
- description: 'The Trulia API was a suite of public XML/JSON endpoints that exposed listings, property details, location lookups, neighborhood statistics, and school data. The full suite was deprecated after Trulia '
  name: Trulia API (Historical / Sunset)
  slug: trulia-api-historical
- description: 'Programmatic access to data that historically lived behind the Trulia API is now delivered through Zillow Group''s Bridge Interactive RESO-compliant data platform for MLSs and brokers, the Zillow Tech '
  name: Zillow Group APIs (Successor)
  slug: zillow-group-successor
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/trulia/plans/trulia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trulia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trulia/rate-limits/trulia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trulia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trulia/finops/trulia-finops.yml
  title: ''
  type: FinOps
  url: finops/trulia-finops.yml
- group: auth
  href: https://artifacts.apis.io/trulia/security/trulia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trulia-domain-security.yml
- group: company
  title: Trulia Website
  type: Website
  url: https://www.trulia.com
- group: company
  title: About Trulia
  type: About
  url: https://www.trulia.com/about/
- group: other
  title: Zillow Group (Parent)
  type: ParentCompany
  url: https://www.zillowgroup.com
- group: start
  title: Zillow Group Developers
  type: Portal
  url: https://www.zillowgroup.com/developers
- group: other
  title: Bridge Interactive (Successor)
  type: Successor
  url: https://bridgedataoutput.com
- group: other
  title: Trulia Research
  type: Research
  url: https://www.trulia.com/research/
- group: company
  title: Trulia Blog
  type: Blog
  url: https://www.trulia.com/blog/
- group: operate
  title: Trulia Help Center
  type: Support
  url: https://www.trulia.com/help/
- group: commercial
  title: Trulia Terms of Service
  type: TermsOfService
  url: https://www.trulia.com/legal/terms/
- group: commercial
  title: Trulia Privacy Policy
  type: PrivacyPolicy
  url: https://www.trulia.com/legal/privacy/
- group: other
  title: Trulia on X
  type: X
  url: https://x.com/trulia
- group: company
  title: Trulia on Facebook
  type: Facebook
  url: https://www.facebook.com/trulia
- group: company
  title: Trulia on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/trulia
- group: company
  title: Trulia on Instagram
  type: Instagram
  url: https://www.instagram.com/trulia
created: '2024-01-01'
description: Trulia is a U.S. home and rental search portal owned by Zillow Group since the 2015 acquisition. Trulia is best known for its neighborhood data layer, combining listings with crime, school, commute, transit, noise, flood, and resident sentiment information overlaid on the map. After the Zillow Group consolidation, Trulia's historical public APIs (the Trulia Hotpads / Property / Stats / Schools / Locations APIs) were deprecated and shut down. Trulia listings, agent, and rental data are now distributed through Zillow Group programs (Bridge Interactive, Zillow Tech Connect, HotPads). This profile is maintained as an honest historical record and pointer to the successor Zillow Group developer surfaces.
finops:
- has_sources: false
  method: generated
  name: Trulia Finops
  primary_unit: ''
  service_category: API
  slug: trulia-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trulia.png
layout: provider
modified: '2026-05-23'
name: Trulia
nav: Providers
network: true
overview: 'Trulia is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Acquired, Historical, Listings, Neighborhoods, and Real Estate.


  Trulia''s developer surface includes developer portal, engineering blog, support, and 15 more developer resources.'
plans:
- name: Trulia Plans Pricing
  plan_count: 1
  slug: trulia-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: Trulia Rate Limits
  slug: trulia-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trulia/trulia-2026-06-20T195757.png
security:
- kind: domain-security
  name: Trulia Domain Security
  slug: trulia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trulia
tags:
- Acquired
- Historical
- Listings
- Neighborhoods
- Real Estate
- Rentals
- Schools
- Zillow Group
website: https://www.trulia.com
---
