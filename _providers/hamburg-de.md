---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Freie und Hansestadt Hamburg Agentic Access
  operation_count: 140
  slug: hamburg-de-agentic-access
  summary_line: 140 operations
api_count: 6
apis:
- baseURL: https://api.hamburg.de/datasets/v1/badegewaesser
  baseurl_source: declared
  description: The Access data API from Freie und Hansestadt Hamburg — 40 operation(s) for access data.
  name: Freie und Hansestadt Hamburg Access data API
  slug: hamburg-de-access-data-api
- baseURL: https://api.hamburg.de/datasets/v1/badegewaesser
  baseurl_source: declared
  conformant_ops: 2
  description: The Capabilities API from Freie und Hansestadt Hamburg — 3 operation(s) for capabilities.
  name: Freie und Hansestadt Hamburg Capabilities API
  slug: hamburg-de-capabilities-api
- baseURL: https://api.hamburg.de/datasets/v1/badegewaesser
  baseurl_source: declared
  conformant_ops: 3
  description: The Discover data collections API from Freie und Hansestadt Hamburg — 81 operation(s) for discover data collections.
  name: Freie und Hansestadt Hamburg Discover data collections API
  slug: hamburg-de-discover-data-collections-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/hamburg-de/capabilities/hamburg-de-capability-edges.yml
  title: Freie und Hansestadt Hamburg Business Capability Map
  type: CapabilityMap
  url: capabilities/hamburg-de-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/hamburg-de/conventions/hamburg-de-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hamburg-de-conventions.yml
- group: agent
  href: https://artifacts.apis.io/hamburg-de/agentic-access/hamburg-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hamburg-de-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hamburg-de/rules/hamburg-de-rules.yml
  title: ''
  type: Spectral
  url: rules/hamburg-de-rules.yml
- group: design
  href: https://artifacts.apis.io/hamburg-de/json-ld/hamburg-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hamburg-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/hamburg-de/vocabulary/hamburg-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hamburg-de-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hamburg-de/data-model/hamburg-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hamburg-de-data-model.yml
- group: design
  href: https://artifacts.apis.io/hamburg-de/errors/hamburg-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hamburg-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hamburg-de/conformance/hamburg-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hamburg-de-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hamburg-de/well-known/hamburg-de-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hamburg-de-www-security.txt
- group: auth
  href: https://artifacts.apis.io/hamburg-de/well-known/hamburg-de-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hamburg-de-security.txt
- group: agent
  href: https://artifacts.apis.io/hamburg-de/well-known/hamburg-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hamburg-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/hamburg-de/hosts/hamburg-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hamburg-de-hosts.yml
- group: auth
  href: https://artifacts.apis.io/hamburg-de/authentication/hamburg-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hamburg-de-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hamburg-de/security/hamburg-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hamburg-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hamburg.de/
- group: docs
  title: ''
  type: APIReference
  url: https://api.hamburg.de/datasets/v1?f=html
- group: other
  title: ''
  type: APIsCatalog
  url: https://api.hamburg.de/datasets/v1?f=json
- group: docs
  title: ''
  type: Documentation
  url: https://www.urbandataplatform.hamburg/daten-finden/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hamburg.de/datenschutz-dsgvo-66302
- group: other
  title: ''
  type: Imprint
  url: https://www.hamburg.de/impressum-240706
created: '2026-11-10'
description: 'The Free and Hanseatic City of Hamburg (Freie und Hansestadt Hamburg), the German city-state, publishes the Urban Data Platform Hamburg datasets as open OGC API - Features services at api.hamburg.de: a catalog of 416 dataset APIs (environment, mobility, building plans, heritage, energy, social services) each with its own OpenAPI 3.0.3 definition, conformance declaration (OGC API Common/Features parts 1-3, 6, 8 and CQL2) and anonymous GeoJSON access. Five representative dataset contracts are captured here.'
json_schemas:
- name: Collection
  property_count: 9
  slug: hamburg-de-collection
- name: Collections
  property_count: 5
  slug: hamburg-de-collections
- name: ConformanceDeclaration
  property_count: 4
  slug: hamburg-de-conformance-declaration
- name: featureCollectionGeoJson_badegewaesser_proben
  property_count: 5
  slug: hamburg-de-feature-collection-geo-json-badegewaesser-proben
- name: featureCollectionGeoJson_badegewaesser
  property_count: 5
  slug: hamburg-de-feature-collection-geo-json-badegewaesser
- name: featureCollectionGeoJson_baustelle
  property_count: 5
  slug: hamburg-de-feature-collection-geo-json-baustelle
- name: featureCollectionGeoJson_denkmalobjekte_symbolhaft
  property_count: 5
  slug: hamburg-de-feature-collection-geo-json-denkmalobjekte-symbolhaft
- name: featureCollectionGeoJson_flaechen_gartendenkmale
  property_count: 5
  slug: hamburg-de-feature-collection-geo-json-flaechen-gartendenkmale
- name: featureCollectionGeoJson_hh_hh_festgestellt
  property_count: 5
  slug: hamburg-de-feature-collection-geo-json-hh-hh-festgestellt
- name: featureCollectionGeoJson_juedischer_friedhof_altona_grabmal
  property_count: 5
  slug: hamburg-de-feature-collection-geo-json-juedischer-friedhof-altona-grabmal
- name: featureCollectionGeoJson_kd_flaechen_aussenanlagen
  property_count: 5
  slug: hamburg-de-feature-collection-geo-json-kd-flaechen-aussenanlagen
- name: featureCollectionGeoJson_kd_juedischer_friedhof_altona_quadrant
  property_count: 5
  slug: hamburg-de-feature-collection-geo-json-kd-juedischer-friedhof-altona-quadrant
- name: featureCollectionGeoJson_prosin_imverfahren
  property_count: 5
  slug: hamburg-de-feature-collection-geo-json-prosin-imverfahren
- name: featureCollectionGeoJson_stromnetz_emobility
  property_count: 5
  slug: hamburg-de-feature-collection-geo-json-stromnetz-emobility
- name: featureCollectionGeoJson_tns_steckbrief_visualisierung
  property_count: 5
  slug: hamburg-de-feature-collection-geo-json-tns-steckbrief-visualisierung
- name: badegewaesser_proben
  property_count: 5
  slug: hamburg-de-feature-geo-json-badegewaesser-proben
- name: Badegewässer in Hamburg
  property_count: 5
  slug: hamburg-de-feature-geo-json-badegewaesser
- name: Baustellen
  property_count: 5
  slug: hamburg-de-feature-geo-json-baustelle
- name: Festgestellte Bebauungspläne
  property_count: 5
  slug: hamburg-de-feature-geo-json-hh-hh-festgestellt
- name: juedischer_friedhof_altona_grabmal
  property_count: 5
  slug: hamburg-de-feature-geo-json-juedischer-friedhof-altona-grabmal
- name: prosin_imverfahren
  property_count: 5
  slug: hamburg-de-feature-geo-json-prosin-imverfahren
- name: Elektro Ladestandorte Hamburg
  property_count: 5
  slug: hamburg-de-feature-geo-json-stromnetz-emobility
- name: tns_steckbrief_visualisierung
  property_count: 5
  slug: hamburg-de-feature-geo-json-tns-steckbrief-visualisierung
- name: LandingPage
  property_count: 3
  slug: hamburg-de-landing-page
jsonld:
- class_count: 48
  name: Hamburg De Context
  property_count: 24
  slug: hamburg-de-context
layout: provider
modified: '2026-11-10'
name: Freie und Hansestadt Hamburg
nav: Providers
network: true
overview: 'Freie und Hansestadt Hamburg publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Access data API, Capabilities API, and Discover data collections API. Tagged areas include Government, Open Data, Geospatial, OGC API Features, and Smart City.


  The Freie und Hansestadt Hamburg catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Freie und Hansestadt Hamburg''s developer surface includes authentication, API reference, documentation, and 18 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Freie und Hansestadt Hamburg API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 2
  slug: hamburg-de-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 13.3
      score: 22.8
      weight: 0.15
    base: 36.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.82
  coverage:
    artifact_dirs: 21
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 27.9
    discoverability: 78.6
    operational_transparency: 9.5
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
  previous_composite: 37.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/hamburg-de/hamburg-de-2026-12-08T213807.png
security:
- kind: authentication
  name: Freie und Hansestadt Hamburg Authentication
  slug: hamburg-de-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Freie und Hansestadt Hamburg Domain Security
  slug: hamburg-de-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: hamburg-de
tags:
- Government
- Open Data
- Geospatial
- OGC API Features
- Smart City
- Germany
- Urban Data Platform
website: https://www.hamburg.de/
---
