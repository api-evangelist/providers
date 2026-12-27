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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Keyless REST API at danepubliczne.imgw.pl returning current synoptic, hydrological and meteorological station data, meteorological and hydrological warnings and the list of file products, in JSON (def
  name: IMGW-PIB Public Data API
  slug: public-data-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/imgw-pl/conventions/imgw-pl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/imgw-pl-conventions.yml
- group: other
  href: https://artifacts.apis.io/imgw-pl/hosts/imgw-pl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imgw-pl-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://danepubliczne.imgw.pl
- group: docs
  title: ''
  type: Documentation
  url: https://danepubliczne.imgw.pl/pl/apiinfo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://danepubliczne.imgw.pl/docs/regulamin_udostepniania_danych.pdf
- group: auth
  href: https://artifacts.apis.io/imgw-pl/security/imgw-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imgw-pl-domain-security.yml
coverage:
  checked: '2026-11-11'
  detail: IMGW-PIB documents a live keyless JSON/XML/CSV data API on danepubliczne.imgw.pl/pl/apiinfo only as example URLs in Polish prose, and publishes no OpenAPI (openapi.json and swagger.json 404).
  evidence:
  - status: 200
    url: https://danepubliczne.imgw.pl/pl/apiinfo
  - status: 200
    url: https://danepubliczne.imgw.pl/api/data/synop
  - status: 404
    url: https://danepubliczne.imgw.pl/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Instytut Meteorologii i Gospodarki Wodnej - Panstwowy Instytut Badawczy (IMGW-PIB) is Poland's national meteorological and hydrological service. Through danepubliczne.imgw.pl it publishes a free, keyless public data API returning current synoptic, meteorological and hydrological station observations, meteorological and hydrological warnings and a file-product catalog in JSON, XML, CSV or HTML, under its data-sharing regulations based on the Polish open-data act and EU high-value datasets regulation 2023/138.
layout: provider
modified: '2026-11-11'
name: IMGW-PIB
nav: Providers
network: true
overview: 'IMGW-PIB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Weather, Meteorology, Hydrology, and Open Data.


  IMGW-PIB''s developer surface includes documentation and 5 more developer resources.'
plans:
- name: IMGW-PIB Plans Pricing
  plan_count: 0
  slug: imgw-pl-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: IMGW-PIB Rate Limits
  slug: imgw-pl-rate-limits
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 13.3
      score: 7.0
      weight: 0.15
    base: 9.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.86
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imgw-pl/imgw-pl-2026-12-08T220120.png
security:
- kind: domain-security
  name: IMGW-PIB Domain Security
  slug: imgw-pl-domain-security
  summary_line: TLSv1.3 · DMARC
slug: imgw-pl
tags:
- Company
- Weather
- Meteorology
- Hydrology
- Open Data
- Government
- Poland
- Warnings
website: https://danepubliczne.imgw.pl
---
