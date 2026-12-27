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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: uData REST API for data.gov.rs, a consistent JSON-over-HTTP interface over a catalog of roughly 3,452 datasets. Standard endpoints under /api/1/ include /datasets/ (search and listing), /organizations
  name: data.gov.rs uData REST API
  slug: catalog
- description: Paginated dataset search and listing endpoint returning dataset metadata, organizations, and resource references as JSON.
  name: data.gov.rs Datasets endpoint
  slug: datasets
artifact_total: 3
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://data.gov.rs/terms
- group: start
  title: ''
  type: Login
  url: https://data.gov.rs/sr/login/?next=%2Fsr%2F
- group: docs
  title: ''
  type: APIReference
  url: https://data.gov.rs/rs/apidoc
- group: company
  title: ''
  type: Blog
  url: https://data.gov.rs/sr/
- group: company
  title: ''
  type: BlogRSS
  url: https://data.gov.rs/sr/datasets/recent.atom
- group: auth
  href: https://artifacts.apis.io/data-gov-rs/security/data-gov-rs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/data-gov-rs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://data.gov.rs/en/
- group: docs
  title: ''
  type: Documentation
  url: https://udata.readthedocs.io/en/stable/api/
- group: other
  href: https://artifacts.apis.io/data-gov-rs/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-23'
description: data.gov.rs is the national government open-data portal for the Republic of Serbia, operated by the Office for IT and eGovernment. It runs the uData platform and exposes the uData REST API over approximately 3,452 datasets, supporting programmatic dataset search, metadata retrieval, organization listings, and resource access. The API provides a consistent JSON-over-HTTP interface and is harvested into the EU data portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/data-gov-rs.png
layout: provider
modified: '2026-10-06'
name: data.gov.rs
nav: Providers
network: true
overview: 'data.gov.rs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, U Data, Data Catalog, DCAT, and Government Data.


  data.gov.rs'' developer surface includes API reference, engineering blog, documentation, and 6 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 13.3
      score: 4.8
      weight: 0.15
    base: 12.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.01
  coverage:
    artifact_dirs: 5
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - serbia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/data-gov-rs/data-gov-rs-2026-07-25T211244.png
security:
- kind: domain-security
  name: data.gov.rs Domain Security
  slug: data-gov-rs-domain-security
  summary_line: TLSv1.2
slug: data-gov-rs
tags:
- Open Data
- U Data
- Data Catalog
- DCAT
- Government Data
- National Government
- Serbia
- Europe
website: https://data.gov.rs/en/
---
