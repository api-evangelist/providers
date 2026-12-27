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
- description: CKAN Action API for Greece National Data Portal, a consistent JSON-over-HTTP interface over a catalog of 21,931 datasets. Standard actions include package_search, package_show, package_list, organizat
  name: Greece National Data Portal CKAN Action API
  slug: catalog
artifact_total: 5
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://data.gov.gr/pages/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://data.gov.gr/pages/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://data.gov.gr/user/login
- group: company
  title: ''
  type: Blog
  url: https://data.gov.gr/blog
- group: auth
  href: https://artifacts.apis.io/data-gov-gr/security/data-gov-gr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/data-gov-gr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://data.gov.gr
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ckan.org/en/latest/api/
- group: commercial
  href: https://artifacts.apis.io/data-gov-gr/plans/data-gov-gr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/data-gov-gr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/data-gov-gr/rate-limits/data-gov-gr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/data-gov-gr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/data-gov-gr/finops/data-gov-gr-finops.yml
  title: ''
  type: FinOps
  url: finops/data-gov-gr-finops.yml
- group: other
  href: https://artifacts.apis.io/data-gov-gr/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-04'
description: Greece National Data Portal is a open data portal open-data portal for gr running CKAN. It exposes the CKAN catalog API, a standardized machine-readable interface over approximately 21,931 datasets, supporting programmatic dataset search, metadata retrieval, and resource access. Because it runs CKAN, it shares a consistent API surface with every other CKAN portal, making it uniformly harvestable and integrable.
finops:
- has_sources: true
  method: generated
  name: Greece National Data Portal Finops
  primary_unit: ''
  service_category: Open Data
  slug: data-gov-gr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/data-gov-gr.png
layout: provider
modified: '2026-10-06'
name: Greece National Data Portal
nav: Providers
network: true
overview: 'Greece National Data Portal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, CKAN, Data Catalog, DCAT, and Government Data.


  Greece National Data Portal''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Greece National Data Portal Plans Pricing
  plan_count: 1
  slug: data-gov-gr-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Greece National Data Portal Rate Limits
  slug: data-gov-gr-rate-limits
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.89
      facet: regulatory
      mean: 13.3
      score: 7.4
      weight: 0.15
    base: 13.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.93
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/data-gov-gr/data-gov-gr-2026-06-20T175532.png
security:
- kind: domain-security
  name: Greece National Data Portal Domain Security
  slug: data-gov-gr-domain-security
  summary_line: TLSv1.2 · DMARC
slug: data-gov-gr
tags:
- Open Data
- CKAN
- Data Catalog
- DCAT
- Government Data
- Open Data Portal
- gr
website: https://data.gov.gr
---
