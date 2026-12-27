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
- description: CKAN Action API for Open Data Schleswig-Holstein, a consistent JSON-over-HTTP interface over a catalog of 32,414 datasets. Standard actions include package_search, package_show, package_list, organiza
  name: Open Data Schleswig-Holstein CKAN Action API
  slug: catalog
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://opendata.schleswig-holstein.de/blog/
- group: auth
  href: https://artifacts.apis.io/opendata-schleswig-holstein-de/security/opendata-schleswig-holstein-de-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opendata-schleswig-holstein-de-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opendata-schleswig-holstein-de/security/opendata-schleswig-holstein-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opendata-schleswig-holstein-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opendata.schleswig-holstein.de
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ckan.org/en/latest/api/
- group: commercial
  href: https://artifacts.apis.io/opendata-schleswig-holstein-de/plans/opendata-schleswig-holstein-de-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opendata-schleswig-holstein-de-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opendata-schleswig-holstein-de/rate-limits/opendata-schleswig-holstein-de-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opendata-schleswig-holstein-de-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opendata-schleswig-holstein-de/finops/opendata-schleswig-holstein-de-finops.yml
  title: ''
  type: FinOps
  url: finops/opendata-schleswig-holstein-de-finops.yml
- group: other
  href: https://artifacts.apis.io/opendata-schleswig-holstein-de/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-04'
description: Open Data Schleswig-Holstein is a state government open-data portal for Germany running CKAN. It exposes the CKAN catalog API, a standardized machine-readable interface over approximately 32,414 datasets, supporting programmatic dataset search, metadata retrieval, and resource access. Because it runs CKAN, it shares a consistent API surface with every other CKAN portal, making it uniformly harvestable and integrable.
finops:
- has_sources: true
  method: generated
  name: Open Data Schleswig-Holstein Finops
  primary_unit: ''
  service_category: Open Data
  slug: opendata-schleswig-holstein-de-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opendata-schleswig-holstein-de.png
layout: provider
modified: '2026-10-06'
name: Open Data Schleswig-Holstein
nav: Providers
network: true
overview: 'Open Data Schleswig-Holstein is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, CKAN, Data Catalog, DCAT, and Government Data.


  Open Data Schleswig-Holstein''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
plans:
- name: Open Data Schleswig-Holstein Plans Pricing
  plan_count: 1
  slug: opendata-schleswig-holstein-de-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: Open Data Schleswig-Holstein Rate Limits
  slug: opendata-schleswig-holstein-de-rate-limits
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 13.3
      score: 16.7
      weight: 0.15
    base: 11.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.16
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opendata-schleswig-holstein-de/opendata-schleswig-holstein-de-2026-06-20T190946.png
security:
- kind: domain-security
  name: Open Data Schleswig-Holstein Domain Security
  slug: opendata-schleswig-holstein-de-domain-security
  summary_line: DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Open Data Schleswig-Holstein Vulnerability Disclosure
  slug: opendata-schleswig-holstein-de-vulnerability-disclosure
  summary_line: no policy recorded
slug: opendata-schleswig-holstein-de
tags:
- Open Data
- CKAN
- Data Catalog
- DCAT
- Government Data
- State Government
- Germany
website: https://opendata.schleswig-holstein.de
---
