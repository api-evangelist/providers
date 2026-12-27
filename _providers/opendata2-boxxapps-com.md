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
    markdown_negotiation: true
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: CKAN API for BoxxApps Open Data, ~719 datasets.
  name: BoxxApps Open Data CKAN Action API
  slug: catalog
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/opendata2-boxxapps-com/security/opendata2-boxxapps-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opendata2-boxxapps-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opendata2.boxxapps.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ckan.org/en/latest/api/
- group: commercial
  href: https://artifacts.apis.io/opendata2-boxxapps-com/plans/opendata2-boxxapps-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opendata2-boxxapps-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opendata2-boxxapps-com/rate-limits/opendata2-boxxapps-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opendata2-boxxapps-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opendata2-boxxapps-com/finops/opendata2-boxxapps-com-finops.yml
  title: ''
  type: FinOps
  url: finops/opendata2-boxxapps-com-finops.yml
- group: other
  href: https://artifacts.apis.io/opendata2-boxxapps-com/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-07'
description: BoxxApps Open Data is a organization open-data portal running CKAN. It exposes the CKAN catalog API over approximately 719 datasets.
finops:
- has_sources: false
  method: generated
  name: BoxxApps Open Data Finops
  primary_unit: ''
  service_category: ''
  slug: opendata2-boxxapps-com-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opendata2-boxxapps-com.png
layout: provider
modified: '2026-06-07'
name: BoxxApps Open Data
nav: Providers
network: true
overview: 'BoxxApps Open Data is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, CKAN, Data Catalog, DCAT, and Organization.


  BoxxApps Open Data''s developer surface includes documentation and 6 more developer resources.'
plans:
- name: BoxxApps Open Data Plans Pricing
  plan_count: 0
  slug: opendata2-boxxapps-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: BoxxApps Open Data Rate Limits
  slug: opendata2-boxxapps-com-rate-limits
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.79
      facet: regulatory
      mean: 13.3
      score: 1.4
      weight: 0.15
    base: 7.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.79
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
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opendata2-boxxapps-com/opendata2-boxxapps-com-2026-06-20T190953.png
security:
- kind: domain-security
  name: BoxxApps Open Data Domain Security
  slug: opendata2-boxxapps-com-domain-security
  summary_line: DMARC
slug: opendata2-boxxapps-com
tags:
- Open Data
- CKAN
- Data Catalog
- DCAT
- Organization
- Europe
website: https://opendata2.boxxapps.com
---
