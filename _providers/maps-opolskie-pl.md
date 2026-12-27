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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: DKAN API for Opolskie Open Data.
  name: Opolskie Open Data DKAN API
  slug: catalog
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/maps-opolskie-pl/security/maps-opolskie-pl-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/maps-opolskie-pl-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/maps-opolskie-pl/hosts/maps-opolskie-pl-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/maps-opolskie-pl-hosts.yml
- group: other
  href: https://artifacts.apis.io/maps-opolskie-pl/vendors/maps-opolskie-pl-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/maps-opolskie-pl-vendors.yml
- group: auth
  href: https://artifacts.apis.io/maps-opolskie-pl/security/maps-opolskie-pl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maps-opolskie-pl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maps-opolskie-pl/security/maps-opolskie-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maps-opolskie-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maps.opolskie.pl
- group: docs
  title: ''
  type: Documentation
  url: https://dkan.readthedocs.io/en/latest/
- group: commercial
  href: https://artifacts.apis.io/maps-opolskie-pl/finops/maps-opolskie-pl-finops.yml
  title: ''
  type: FinOps
  url: finops/maps-opolskie-pl-finops.yml
- group: other
  href: https://artifacts.apis.io/maps-opolskie-pl/review.yml
  title: ''
  type: Review
  url: review.yml
coverage:
  checked: '2026-12-19'
  detail: Documentation is a web-based geoportal with no machine-readable OpenAPI or other contract discovered.
  evidence:
  - status: 302
    url: https://maps.opolskie.pl/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-07'
description: Opolskie Open Data is a regional government open-data portal for the Opole Voivodeship in Poland. It provides public access to a wide range of geospatial and statistical datasets through a DKAN-based catalog. Users can explore maps, land parcel information, infrastructure data, and environmental resources via an interactive geoportal. The service supports open data standards such as DCAT and offers JSON APIs for developers to retrieve dataset metadata and content programmatically.
finops:
- has_sources: false
  method: generated
  name: Opolskie Open Data Finops
  primary_unit: ''
  service_category: ''
  slug: maps-opolskie-pl-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maps-opolskie-pl.png
layout: provider
modified: '2026-06-07'
name: Opolskie Open Data
nav: Providers
network: true
overview: 'Opolskie Open Data is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, DKAN, Data Catalog, DCAT, and Government Data.


  Opolskie Open Data''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: Opolskie Open Data Plans Pricing
  plan_count: 0
  slug: maps-opolskie-pl-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Opolskie Open Data Rate Limits
  slug: maps-opolskie-pl-rate-limits
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 13.3
      score: 14.4
      weight: 0.15
    base: 9.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.87
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 9.9
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/maps-opolskie-pl/maps-opolskie-pl-2026-06-20T184952.png
security:
- kind: domain-security
  name: Opolskie Open Data Domain Security
  slug: maps-opolskie-pl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Opolskie Open Data Vulnerability Disclosure
  slug: maps-opolskie-pl-vulnerability-disclosure
  summary_line: no policy recorded
slug: maps-opolskie-pl
tags:
- Open Data
- DKAN
- Data Catalog
- DCAT
- Government Data
- Regional Government
- Poland
website: https://maps.opolskie.pl
---
