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
  band: agent-aware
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-20'
api_count: 1
apis:
- baseURL: https://homads.com
  baseurl_source: spec
  description: The Homads marketplace surface for searching and browsing mid-term (30+ day) furnished rental listings by location, dates, and neighborhood. As of the catalog date this is a consumer-facing web produc
  name: Homads Rental Market Data
  slug: rental-market-data
- baseURL: https://homads.com
  baseurl_source: spec
  description: The neighborhood-matching and side-by-side rental comparison experience Homads provides to help guests compare furnished mid-term rentals across neighborhoods during a relocation. This is delivered th
  name: Homads Rent Comparison
  slug: rent-comparison
artifact_total: 7
collections:
- collection_type: open
  name: Homads API
  slug: open-homads
common:
- group: auth
  href: https://artifacts.apis.io/homads/security/homads-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homads-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/homads
- group: company
  title: ''
  type: Website
  url: https://homads.com/
- group: docs
  title: ''
  type: Documentation
  url: https://homads.com/
- group: commercial
  href: https://artifacts.apis.io/homads/plans/homads-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/homads-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/homads/rate-limits/homads-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/homads-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/homads/finops/homads-finops.yml
  title: ''
  type: FinOps
  url: finops/homads-finops.yml
created: '2026-06-21'
description: Homads is an Austin-based mid-term rental marketplace connecting hosts and guests for furnished stays of 30 days or longer. The platform pairs rental listings with neighborhood-matching technology to help relocating professionals, travelers, and people in transition find a place to live. Homads is primarily a consumer and host web application; it does not publish a public developer API. Its rental inventory is exposed to property managers through channel-manager partners (for example Hostfully) via private connectivity, not a documented public API.
finops:
- has_sources: true
  method: generated
  name: Homads Finops
  primary_unit: ''
  service_category: Real Estate and Rental Marketplace
  slug: homads-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/homads.png
layout: provider
modified: '2026-06-21'
name: Homads
nav: Providers
network: true
overview: 'Homads publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Rental Market Data and Rent Comparison. Tagged areas include Rentals, Mid-Term Rental, Real Estate, Marketplace, and Neighborhood Data.


  Homads'' developer surface includes documentation and 6 more developer resources.'
plans:
- name: Homads Plans Pricing
  plan_count: 2
  slug: homads-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: Homads Rate Limits
  slug: homads-rate-limits
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 18.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.07
  coverage:
    artifact_dirs: 9
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/homads/homads-2026-07-25T221327.png
security:
- kind: domain-security
  name: Homads Domain Security
  slug: homads-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: homads
tags:
- Rentals
- Mid-Term Rental
- Real Estate
- Marketplace
- Neighborhood Data
website: https://homads.com/
---
