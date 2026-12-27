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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/ice/plans/ice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ice-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ice/rate-limits/ice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ice-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ice/finops/ice-finops.yml
  title: ''
  type: FinOps
  url: finops/ice-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.ice.gov/newsroom
- group: auth
  href: https://artifacts.apis.io/ice/security/ice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ice-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/u-s-immigration-and-customs-enforcement-ice
- group: company
  title: ''
  type: Website
  url: https://www.ice.gov/
- group: company
  title: ''
  type: News
  url: https://www.ice.gov/news/all
- group: other
  title: ''
  type: Statistics
  url: https://www.ice.gov/statistics
- group: other
  title: ''
  type: FOIA
  url: https://www.ice.gov/foia
- group: other
  title: ''
  type: Detainee Locator
  url: https://locator.ice.gov/
- group: operate
  title: ''
  type: Contact
  url: https://www.ice.gov/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ice.gov/about/privacy
- group: other
  title: ''
  type: Open Data
  url: https://www.dhs.gov/data
created: '2025-03-01'
description: U.S. Immigration and Customs Enforcement (ICE) is a federal law enforcement agency under the U.S. Department of Homeland Security responsible for enforcing federal immigration and customs laws. ICE does not publish a general-purpose developer API portal, but provides public-facing systems, open data, statistics, and FOIA resources used by researchers, attorneys, journalists, and the public.
finops:
- has_sources: false
  method: generated
  name: U.S. Immigration and Customs Enforcement (ICE) Finops
  primary_unit: request
  service_category: API
  slug: ice-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ice.png
layout: provider
modified: '2026-10-06'
name: U.S. Immigration and Customs Enforcement (ICE)
nav: Providers
network: true
overview: 'U.S. Immigration and Customs Enforcement (ICE) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Customs Enforcement, DHS, Federal Government, Government, and Immigration.


  U.S. Immigration and Customs Enforcement (ICE)''s developer surface includes engineering blog, product news, and 12 more developer resources.'
plans:
- name: U.S. Immigration and Customs Enforcement (ICE) Plans Pricing
  plan_count: 3
  slug: ice-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: U.S. Immigration and Customs Enforcement (ICE) Rate Limits
  slug: ice-rate-limits
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 13.3
      score: 4.4
      weight: 0.15
    base: 7.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.33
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ice/ice-2026-06-20T183202.png
security:
- kind: domain-security
  name: U.S. Immigration and Customs Enforcement (ICE) Domain Security
  slug: ice-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ice
tags:
- Customs Enforcement
- DHS
- Federal Government
- Government
- Immigration
- Law Enforcement
- Open Data
website: https://www.ice.gov/
---
