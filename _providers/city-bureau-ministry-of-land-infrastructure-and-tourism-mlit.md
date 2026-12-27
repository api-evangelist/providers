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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/city-bureau-ministry-of-land-infrastructure-and-tourism-mlit/hosts/city-bureau-ministry-of-land-infrastructure-and-tourism-mlit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/city-bureau-ministry-of-land-infrastructure-and-tourism-mlit-hosts.yml
- group: other
  href: https://artifacts.apis.io/city-bureau-ministry-of-land-infrastructure-and-tourism-mlit/vendors/city-bureau-ministry-of-land-infrastructure-and-tourism-mlit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/city-bureau-ministry-of-land-infrastructure-and-tourism-mlit-vendors.yml
- group: auth
  href: https://artifacts.apis.io/city-bureau-ministry-of-land-infrastructure-and-tourism-mlit/security/city-bureau-ministry-of-land-infrastructure-and-tourism-mlit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/city-bureau-ministry-of-land-infrastructure-and-tourism-mlit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mlit.go.jp/plateau/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mlit.go.jp/plateau/
- group: docs
  title: ''
  type: APIReference
  url: https://www.mlit.go.jp/plateau/open-data/
- group: operate
  title: ''
  type: Support
  url: https://www.mlit.go.jp/plateau/contact/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Project-PLATEAU
coverage:
  checked: '2026-10-26'
  detail: The open-data documentation page renders via JavaScript, providing no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://www.mlit.go.jp/plateau/open-data/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-26'
description: The Ministry of Land, Infrastructure, Transport and Tourism (MLIT) of Japan operates the PLATEAU project, a nationwide initiative to develop and open 3D city models. It provides extensive geospatial data, APIs, and tools for urban planning, disaster prevention, and tourism, supporting developers, researchers, and public agencies with open data and services.
image: https://www.mlit.go.jp/plateau/assets/img/ogp.png
layout: provider
modified: '2026-10-26'
name: City Bureau, Ministry of Land, Infrastructure and Tourism (MLIT)
nav: Providers
network: true
overview: 'City Bureau, Ministry of Land, Infrastructure and Tourism (MLIT) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Geospatial, Open Data, Urban Planning, and Japan.


  City Bureau, Ministry of Land, Infrastructure and Tourism (MLIT)''s developer surface includes documentation, API reference, support, GitHub presence, and 4 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 13.3
      score: 1.1
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/city-bureau-ministry-of-land-infrastructure-and-tourism-mlit/city-bureau-ministry-of-land-infrastructure-and-tourism-mlit-2026-11-03T124240.png
security:
- kind: domain-security
  name: City Bureau, Ministry of Land, Infrastructure and Tourism (MLIT) Domain Security
  slug: city-bureau-ministry-of-land-infrastructure-and-tourism-mlit-domain-security
  summary_line: TLSv1.3
slug: city-bureau-ministry-of-land-infrastructure-and-tourism-mlit
tags:
- Government
- Geospatial
- Open Data
- Urban Planning
- Japan
website: https://www.mlit.go.jp/plateau/
---
