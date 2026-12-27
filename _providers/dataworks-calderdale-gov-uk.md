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
- description: CKAN Action API for Calderdale Data Works, a consistent JSON-over-HTTP interface over a catalog of an open datasets. Standard actions include package_search, package_show, package_list, organization_l
  name: Calderdale Data Works CKAN Action API
  slug: catalog
artifact_total: 6
common:
- group: build
  title: ''
  type: SDKs
  url: https://dataworks.calderdale.gov.uk/dashboards/libraries
- group: company
  title: ''
  type: Blog
  url: https://dataworks.calderdale.gov.uk/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://dataworks.calderdale.gov.uk/feed
- group: auth
  href: https://artifacts.apis.io/dataworks-calderdale-gov-uk/security/dataworks-calderdale-gov-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dataworks-calderdale-gov-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dataworks-calderdale-gov-uk/security/dataworks-calderdale-gov-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dataworks-calderdale-gov-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dataworks.calderdale.gov.uk
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ckan.org/en/latest/api/
- group: commercial
  href: https://artifacts.apis.io/dataworks-calderdale-gov-uk/plans/dataworks-calderdale-gov-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dataworks-calderdale-gov-uk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dataworks-calderdale-gov-uk/rate-limits/dataworks-calderdale-gov-uk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dataworks-calderdale-gov-uk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dataworks-calderdale-gov-uk/finops/dataworks-calderdale-gov-uk-finops.yml
  title: ''
  type: FinOps
  url: finops/dataworks-calderdale-gov-uk-finops.yml
- group: other
  href: https://artifacts.apis.io/dataworks-calderdale-gov-uk/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-04'
description: Calderdale Data Works is a local council open-data portal for United Kingdom running CKAN. It exposes the CKAN catalog API, a standardized machine-readable interface over approximately an open datasets, supporting programmatic dataset search, metadata retrieval, and resource access. Because it runs CKAN, it shares a consistent API surface with every other CKAN portal, making it uniformly harvestable and integrable.
finops:
- has_sources: true
  method: generated
  name: Calderdale Data Works Finops
  primary_unit: ''
  service_category: Open Data
  slug: dataworks-calderdale-gov-uk-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dataworks-calderdale-gov-uk.png
layout: provider
modified: '2026-10-06'
name: Calderdale Data Works
nav: Providers
network: true
overview: 'Calderdale Data Works is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, CKAN, Data Catalog, DCAT, and Government Data.


  Calderdale Data Works'' developer surface includes engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Calderdale Data Works Plans Pricing
  plan_count: 1
  slug: dataworks-calderdale-gov-uk-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Calderdale Data Works Rate Limits
  slug: dataworks-calderdale-gov-uk-rate-limits
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 13.3
      score: 14.4
      weight: 0.15
    base: 13.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dataworks-calderdale-gov-uk/dataworks-calderdale-gov-uk-2026-06-20T175653.png
security:
- kind: domain-security
  name: Calderdale Data Works Domain Security
  slug: dataworks-calderdale-gov-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Calderdale Data Works Vulnerability Disclosure
  slug: dataworks-calderdale-gov-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dataworks-calderdale-gov-uk
tags:
- Open Data
- CKAN
- Data Catalog
- DCAT
- Government Data
- Local Council
- United Kingdom
website: https://dataworks.calderdale.gov.uk
---
