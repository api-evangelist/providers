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
- description: OGC WMS 1.1.1 serving the 20 cm digital orthophotos (RGB, grey, CIR) of Bavaria as open data.
  name: Bayern Open Data WMS (DOP20 orthophotos)
  slug: bayern-open-data-wms-dop20-orthophotos
- description: OGC WMS 1.1.1 serving the digital topographic map 1:25,000 (DTK25) of Bavaria as open data.
  name: Bayern Open Data WMS (DTK25 topographic map)
  slug: bayern-open-data-wms-dtk25-topographic-map
- description: OGC WFS serving the ATKIS Basis-DLM landscape model feature types (81 AdV feature types) for Bavaria.
  name: Bayern WFS ATKIS Basis-DLM
  slug: bayern-wfs-atkis-basis-dlm
- description: OGC WFS of official house coordinates (HK-BY); fee-based, the GetCapabilities request answers 401 without credentials.
  name: Bayern WFS Hauskoordinaten
  slug: bayern-wfs-hauskoordinaten
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/bayern-de/hosts/bayern-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bayern-de-hosts.yml
- group: auth
  href: https://artifacts.apis.io/bayern-de/security/bayern-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bayern-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geodaten.bayern.de
- group: docs
  title: ''
  type: Documentation
  url: https://www.ldbv.bayern.de/produkte/dienste/geodatendienste.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://geodaten.bayern.de/opengeodata/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ldbv.bayern.de/produkte/nutzungsrechte_kosten/kosten.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ldbv.bayern.de/produkte/nutzungsrechte_kosten/nutzungsrechte.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.geodaten.bayern.de/odd/m/3/html/nutzungsbedingungen.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ldbv.bayern.de/service/datenschutz.html
- group: operate
  title: ''
  type: Support
  url: https://www.ldbv.bayern.de/service/kontakt/
- group: operate
  title: ''
  type: FAQ
  url: https://www.geodaten.bayern.de/odd/m/3/html/faq.html
- group: company
  title: ''
  type: Blog
  url: https://www.ldbv.bayern.de/presse/pressemitteilungen/
- group: start
  title: ''
  type: Portal
  url: https://geodatenonline.bayern.de/geodatenonline
created: '2026-11-10'
description: Geodata of the Free State of Bavaria (Freistaat Bayern), published by the Bayerische Vermessungsverwaltung through the Landesamt fuer Digitalisierung, Breitband und Vermessung (LDBV), Munich. The LDBV operates OGC geodata services (WMS, WFS, WMTS) on geoservices.bayern.de - open-data services such as the DOP20 orthophoto and DTK25 topographic map WMS and the ATKIS Basis-DLM WFS, alongside fee-based, login-protected services such as the Hauskoordinaten WFS sold through GeodatenOnline - plus an OpenData download portal and the BayernAtlas.
layout: provider
modified: '2026-11-10'
name: Freistaat Bayern (geodata)
nav: Providers
network: true
overview: 'Freistaat Bayern (geodata) is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Geospatial, Open Data, and OGC.


  Freistaat Bayern (geodata)''s developer surface includes documentation, pricing, support, FAQ, engineering blog, developer portal, and 7 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 13.3
      score: 13.0
      weight: 0.15
    base: 17.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.97
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 67.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bayern-de/bayern-de-2026-12-08T193833.png
security:
- kind: domain-security
  name: Freistaat Bayern (geodata) Domain Security
  slug: bayern-de-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bayern-de
tags:
- Company
- Government
- Geospatial
- Open Data
- OGC
- WMS
- WFS
- Germany
- Mapping
website: https://geodaten.bayern.de
---
