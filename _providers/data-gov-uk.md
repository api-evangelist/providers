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
- description: CKAN Action API for UK Government Open Data, a consistent JSON-over-HTTP interface over a catalog of 57,791 datasets. Standard actions include package_search, package_show, package_list, organization_
  name: UK Government Open Data CKAN Action API
  slug: catalog
artifact_total: 6
common:
- group: operate
  title: ''
  type: Support
  url: https://www.data.gov.uk/help/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.data.gov.uk/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.data.gov.uk/privacy-and-terms/
- group: other
  title: ''
  type: Leadership
  url: https://www.data.gov.uk/team/
- group: auth
  href: https://artifacts.apis.io/data-gov-uk/security/data-gov-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/data-gov-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/data-gov-uk/security/data-gov-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/data-gov-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.data.gov.uk
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ckan.org/en/latest/api/
- group: commercial
  href: https://artifacts.apis.io/data-gov-uk/plans/data-gov-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/data-gov-uk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/data-gov-uk/rate-limits/data-gov-uk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/data-gov-uk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/data-gov-uk/finops/data-gov-uk-finops.yml
  title: ''
  type: FinOps
  url: finops/data-gov-uk-finops.yml
- group: other
  href: https://artifacts.apis.io/data-gov-uk/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-07'
description: UK Government Open Data is a national government open-data portal for United Kingdom running CKAN. It exposes the CKAN catalog API, a standardized machine-readable interface over approximately 57,791 datasets, supporting programmatic dataset search, metadata retrieval, and resource access. Because it runs CKAN, it shares a consistent API surface with every other CKAN portal, making it uniformly harvestable and integrable.
finops:
- has_sources: true
  method: generated
  name: UK Government Open Data Finops
  primary_unit: ''
  service_category: Open Data
  slug: data-gov-uk-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/data-gov-uk.png
layout: provider
modified: '2026-06-07'
name: UK Government Open Data
nav: Providers
network: true
overview: 'UK Government Open Data is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, CKAN, Data Catalog, DCAT, and Government Data.


  UK Government Open Data''s developer surface includes support, documentation, and 10 more developer resources.'
plans:
- name: UK Government Open Data Plans Pricing
  plan_count: 1
  slug: data-gov-uk-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: UK Government Open Data Rate Limits
  slug: data-gov-uk-rate-limits
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 13.3
      score: 17.0
      weight: 0.15
    base: 14.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.18
  coverage:
    artifact_dirs: 7
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 67.9
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/data-gov-uk/data-gov-uk-2026-06-20T175540.png
security:
- kind: domain-security
  name: UK Government Open Data Domain Security
  slug: data-gov-uk-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: UK Government Open Data Vulnerability Disclosure
  slug: data-gov-uk-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: data-gov-uk
tags:
- Open Data
- CKAN
- Data Catalog
- DCAT
- Government Data
- National Government
- United Kingdom
website: https://www.data.gov.uk
---
