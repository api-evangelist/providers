---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
- description: CKAN Action API for Tusla Child & Family Agency Open Data, ~1,492 datasets. Base URL https://datacatalog.tusla.ie/api/3/action/.
  name: Tusla Child & Family Agency Open Data CKAN Action API
  slug: catalog
artifact_total: 5
common:
- group: start
  title: ''
  type: Login
  url: https://datacatalog.tusla.ie/user/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.tusla.ie/
- group: auth
  href: https://artifacts.apis.io/datacatalog-tusla-ie/security/datacatalog-tusla-ie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datacatalog-tusla-ie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datacatalog.tusla.ie
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ckan.org/en/latest/api/
- group: commercial
  href: https://artifacts.apis.io/datacatalog-tusla-ie/plans/datacatalog-tusla-ie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datacatalog-tusla-ie-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/datacatalog-tusla-ie/rate-limits/datacatalog-tusla-ie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datacatalog-tusla-ie-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/datacatalog-tusla-ie/finops/datacatalog-tusla-ie-finops.yml
  title: ''
  type: FinOps
  url: finops/datacatalog-tusla-ie-finops.yml
- group: other
  href: https://artifacts.apis.io/datacatalog-tusla-ie/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-07'
description: Tusla Child & Family Agency Open Data is a government agency open-data portal for Ireland running CKAN. It exposes the CKAN catalog API over approximately 1,492 datasets.
finops:
- has_sources: false
  method: generated
  name: Tusla Child & Family Agency Open Data Finops
  primary_unit: ''
  service_category: ''
  slug: datacatalog-tusla-ie-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/datacatalog-tusla-ie.png
layout: provider
modified: '2026-06-07'
name: Tusla Child & Family Agency Open Data
nav: Providers
network: true
overview: 'Tusla Child & Family Agency Open Data is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, CKAN, Data Catalog, DCAT, and Government Data.


  Tusla Child & Family Agency Open Data''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: Tusla Child & Family Agency Open Data Plans Pricing
  plan_count: 0
  slug: datacatalog-tusla-ie-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Tusla Child & Family Agency Open Data Rate Limits
  slug: datacatalog-tusla-ie-rate-limits
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 9.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.93
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datacatalog-tusla-ie/datacatalog-tusla-ie-2026-06-20T175633.png
security:
- kind: domain-security
  name: Tusla Child & Family Agency Open Data Domain Security
  slug: datacatalog-tusla-ie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datacatalog-tusla-ie
tags:
- Open Data
- CKAN
- Data Catalog
- DCAT
- Government Data
- Government Agency
- Ireland
website: https://datacatalog.tusla.ie
---
