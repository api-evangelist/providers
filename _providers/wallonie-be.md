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
api_count: 4
apis:
- description: OGC Catalogue Service for the Web (CSW 2.0.2) exposing Metawal, the catalogue of metadata about Walloon geographic resources, used by the Géoportail catalogues and the European INSPIRE portal.
  name: Metawal CSW Catalogue Service
  slug: metawal-csw
- description: ESRI ArcGIS Server REST map services and OGC WMS endpoints of the Service public de Wallonie on geoservices.wallonie.be, listed on the Géoportail web services page.
  name: SPW Geoservices (ArcGIS REST and WMS)
  slug: geoservices-arcgis-rest
- description: OGC API - Features services (SIGEC agricultural parcels, inland navigation, noise, protected sites) listed on the Géoportail web services page under geoservices.test.wallonie.be/geoserver; the host di
  name: High Value Datasets OGC API - Features
  slug: ogc-api-features
- description: JavaScript library from the SPW for embedding Walloon interactive maps in third-party web pages.
  name: API Geoviewer du SPW
  slug: api-geoviewer
artifact_total: 5
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://geoportail.wallonie.be/home/communaute-geomatique/actualites/a-la-une-main/geoportail-de-la-wallonie---actualites/plans-de-gestion-des-risques-dinondation--enquete-publique-du-03-mai-au03-novembre-2021.html
- group: other
  href: https://artifacts.apis.io/wallonie-be/hosts/wallonie-be-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wallonie-be-hosts.yml
- group: auth
  href: https://artifacts.apis.io/wallonie-be/security/wallonie-be-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wallonie-be-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geoportail.wallonie.be
- group: docs
  title: ''
  type: Documentation
  url: https://geoportail.wallonie.be/home/cartes-et-donnees/webservices.html
- group: operate
  title: ''
  type: Support
  url: https://geoportail.wallonie.be/contact
- group: operate
  title: ''
  type: FAQ
  url: https://geoportail.wallonie.be/FAQ
- group: start
  title: ''
  type: SignUp
  url: https://geoportail.wallonie.be/inscription.html
- group: company
  title: ''
  type: Blog
  url: https://geoportail.wallonie.be/news
- group: other
  title: ''
  type: Accessibility
  url: https://geoportail.wallonie.be/accessibilite.html
created: '2026-11-10'
description: 'The Géoportail de la Wallonie is the Service public de Wallonie (SPW) site for Walloon geographic information: it runs the WalOnMap viewer, the Metawal metadata catalogue (exposed as an OGC CSW 2.0.2 service), a published list of 889 web services (OGC WMS, ESRI ArcGIS REST and OGC API - Features endpoints, several on geoservices.wallonie.be), the API Geoviewer JavaScript embedding library, and the regional INSPIRE implementation.'
layout: provider
modified: '2026-11-10'
name: Géoportail de la Wallonie
nav: Providers
network: true
overview: 'Géoportail de la Wallonie is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Geospatial, OGC, and INSPIRE.


  Géoportail de la Wallonie''s developer surface includes pricing, documentation, support, FAQ, signup flow, engineering blog, and 4 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.67
      facet: regulatory
      mean: 13.3
      score: 2.2
      weight: 0.15
    base: 13.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.21
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 0.0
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
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Géoportail de la Wallonie Domain Security
  slug: wallonie-be-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wallonie-be
tags:
- Company
- Government
- Geospatial
- OGC
- INSPIRE
- Open Data
- Belgium
- Maps
website: https://geoportail.wallonie.be
---
