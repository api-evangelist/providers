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
- description: OGC Web Map Service 1.3.0 serving the CartoWeb.be topographic base map of Belgium (TOPO, TOPO-GREY, OVERLAY, CROSSBORDER, CROSSBORDER-GREY renderings). A beta endpoint carries upcoming versions.
  name: CartoWeb.be WMS
  slug: cartoweb-wms
- description: OGC Web Map Tile Service 1.0.0 serving cached tiles of the CartoWeb.be topographic base map in Tile Matrix Sets 3812 (Lambert 2008) and 3857. Version v2026.03 changes tile matrix origins and CROSSBORD
  name: CartoWeb.be WMTS
  slug: cartoweb-wmts
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/ngi-be/changelog/ngi-be-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ngi-be-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://ngi.be/nieuwe-versie-van-cartoweb-be-v2026-03-wmts-actie-vereist-voor-1-december-2026/
- group: design
  href: https://artifacts.apis.io/ngi-be/lifecycle/ngi-be-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ngi-be-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ngi-be/conformance/ngi-be-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ngi-be-conformance.yml
- group: other
  href: https://artifacts.apis.io/ngi-be/hosts/ngi-be-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ngi-be-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ngi-be/security/ngi-be-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ngi-be-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ngi.be
- group: docs
  title: ''
  type: Documentation
  url: https://ngi.be/aanbod/digitale-geodata/
- group: operate
  title: ''
  type: Support
  url: https://ngi.be/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ngi.be/privacy-policy-2/
- group: company
  title: ''
  type: Blog
  url: https://ngi.be/nieuws/
- group: commercial
  title: ''
  type: DataLicense
  url: https://ngi.be/beleid-rond-openheid-en-hergebruik-van-geografische-gegevens-van-het-ngi/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nationaal-geografisch-instituut
created: '2026-11-11'
description: The National Geographic Institute (Nationaal Geografisch Instituut / Institut géographique national, NGI-IGN) is Belgium's federal mapping agency, producing topographic maps, orthophotos, digital terrain models and vector reference data. It publishes CartoWeb.be, a multi-scale topographic base map served as OGC Web Map Service (WMS 1.3.0) and Web Map Tile Service (WMTS 1.0.0), and makes high-value geodata freely available under EU Implementing Regulation 2023/138.
image: https://ngi.be/app/uploads/2026/05/Visu-website.png
layout: provider
modified: '2026-11-11'
name: National Geographic Institute (NGI)
nav: Providers
network: true
overview: 'National Geographic Institute (NGI) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Geospatial, Mapping, and Open Data.


  National Geographic Institute (NGI)''s developer surface includes changelog, documentation, support, engineering blog, and 9 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 13.3
      score: 12.8
      weight: 0.15
    base: 16.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: National Geographic Institute (NGI) Domain Security
  slug: ngi-be-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ngi-be
tags:
- Company
- Government
- Geospatial
- Mapping
- Open Data
- OGC
- Belgium
website: https://www.ngi.be
---
