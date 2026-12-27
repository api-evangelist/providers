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
- description: CKAN Action API for open NRW, a consistent JSON-over-HTTP interface over a catalog of 10,579 datasets. Standard actions include package_search, package_show, package_list, organization_list, group_lis
  name: open NRW CKAN Action API
  slug: catalog
artifact_total: 6
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://open.nrw/Nutzungsbedingungen
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://open.nrw/datenschutzerklaerung
- group: company
  title: ''
  type: Newsroom
  url: https://open.nrw/system/files/media/document/file/praxisleitfaden_datensouveraenitaet_im_kontext_von_open_data.pdf
- group: auth
  href: https://artifacts.apis.io/open-nrw/security/open-nrw-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/open-nrw-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/open-nrw/security/open-nrw-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-nrw-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://open.nrw
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ckan.org/en/latest/api/
- group: commercial
  href: https://artifacts.apis.io/open-nrw/plans/open-nrw-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-nrw-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/open-nrw/rate-limits/open-nrw-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-nrw-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/open-nrw/finops/open-nrw-finops.yml
  title: ''
  type: FinOps
  url: finops/open-nrw-finops.yml
- group: other
  href: https://artifacts.apis.io/open-nrw/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-04'
description: open NRW is a open data portal open-data portal for Germany running CKAN. It exposes the CKAN catalog API, a standardized machine-readable interface over approximately 10,579 datasets, supporting programmatic dataset search, metadata retrieval, and resource access. Because it runs CKAN, it shares a consistent API surface with every other CKAN portal, making it uniformly harvestable and integrable.
finops:
- has_sources: true
  method: generated
  name: open NRW Finops
  primary_unit: ''
  service_category: Open Data
  slug: open-nrw-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-nrw.png
layout: provider
modified: '2026-06-04'
name: open NRW
nav: Providers
network: true
overview: 'open NRW is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, CKAN, Data Catalog, DCAT, and Government Data.


  open NRW''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: open NRW Plans Pricing
  plan_count: 1
  slug: open-nrw-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: open NRW Rate Limits
  slug: open-nrw-rate-limits
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 13.3
      score: 19.6
      weight: 0.15
    base: 14.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.71
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 67.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 15.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/open-nrw/open-nrw-2026-06-20T190846.png
security:
- kind: domain-security
  name: open NRW Domain Security
  slug: open-nrw-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: open NRW Vulnerability Disclosure
  slug: open-nrw-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: open-nrw
tags:
- Open Data
- CKAN
- Data Catalog
- DCAT
- Government Data
- Open Data Portal
- Germany
website: https://open.nrw
---
