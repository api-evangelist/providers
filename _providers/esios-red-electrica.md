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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The Archives API from Red Electrica (e-sios) — 2 operation(s) for archives.
  name: Red Electrica (e-sios) Archives API
  phrasing_intents:
  - id: get_archives
    intent: List data archives
    question: What archives of electricity data are available?
  - id: get_archives_archiveId_archiveIdId
    intent: Download an archive
    question: How do I download a specific archive?
  phrasing_ops: 2
  slug: esios-red-electrica-archives-api
- description: The Calculator Data API from Red Electrica (e-sios) — 1 operation(s) for calculator data.
  name: Red Electrica (e-sios) Calculator Data API
  phrasing_intents:
  - id: get_calculator_data_72
    intent: Get calculation data for archive 72
    question: Can I pull the calculation data for archive 72 for a date range?
  phrasing_ops: 1
  slug: esios-red-electrica-calculator-data-api
- description: The Contents API from Red Electrica (e-sios) — 1 operation(s) for contents.
  name: Red Electrica (e-sios) Contents API
  phrasing_intents:
  - id: get_contents_contentId
    intent: Get a static page by ID
    question: How do I fetch a static page by its ID?
  phrasing_ops: 1
  slug: esios-red-electrica-contents-api
- description: The Es API from Red Electrica (e-sios) — 2 operation(s) for es.
  name: Red Electrica (e-sios) Es API
  phrasing_intents:
  - id: get_es_eId
    intent: List the documentation pages of an eId
    question: What documentation pages are published under an eId?
  - id: get_es_eId_content_3
    intent: Get a specific documentation page
    question: How do I fetch the content of a documentation page by its slug?
  phrasing_ops: 2
  slug: esios-red-electrica-es-api
artifact_total: 25
common:
- group: company
  title: ''
  type: Blog
  url: https://www.esios.ree.es/blog/
- group: design
  href: https://artifacts.apis.io/esios-red-electrica/rules/esios-red-electrica-rules.yml
  title: ''
  type: Spectral
  url: rules/esios-red-electrica-rules.yml
- group: design
  href: https://artifacts.apis.io/esios-red-electrica/json-ld/esios-red-electrica-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/esios-red-electrica-context.jsonld
- group: design
  href: https://artifacts.apis.io/esios-red-electrica/vocabulary/esios-red-electrica-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/esios-red-electrica-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/esios-red-electrica/data-model/esios-red-electrica-data-model.yml
  title: ''
  type: DataModel
  url: data-model/esios-red-electrica-data-model.yml
- group: design
  href: https://artifacts.apis.io/esios-red-electrica/conformance/esios-red-electrica-conformance.yml
  title: ''
  type: Conformance
  url: conformance/esios-red-electrica-conformance.yml
- group: docs
  title: ''
  type: APIReference
  url: https://api.esios.ree.es
- group: start
  title: ''
  type: GettingStarted
  url: https://www.esios.ree.es/es/token
- group: docs
  title: ''
  type: APIReference
  url: https://api.esios.ree.es
- group: start
  title: ''
  type: GettingStarted
  url: https://www.esios.ree.es/es/token
- group: auth
  href: https://artifacts.apis.io/esios-red-electrica/security/esios-red-electrica-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/esios-red-electrica-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/esios-red-electrica/well-known/esios-red-electrica-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/esios-red-electrica-security.txt
- group: agent
  href: https://artifacts.apis.io/esios-red-electrica/well-known/esios-red-electrica-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/esios-red-electrica-well-known.yml
- group: other
  href: https://artifacts.apis.io/esios-red-electrica/vendors/esios-red-electrica-vendors.yml
  title: ''
  type: Vendors
  url: vendors/esios-red-electrica-vendors.yml
- group: auth
  href: https://artifacts.apis.io/esios-red-electrica/security/esios-red-electrica-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/esios-red-electrica-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/esios-red-electrica/security/esios-red-electrica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esios-red-electrica-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.esios.ree.es/
- group: docs
  title: ''
  type: Documentation
  url: https://www.esios.ree.es/es/documentacion
- group: company
  title: ''
  type: About
  url: https://www.esios.ree.es/es/acerca-de-esios
- group: operate
  title: ''
  type: Support
  url: https://www.esios.ree.es/es/ayuda-preguntas-frecuentes
- group: operate
  title: ''
  type: Contact
  url: https://www.esios.ree.es/es/contacto
- group: docs
  title: ''
  type: APIReference
  url: https://api.esios.ree.es
- group: start
  title: ''
  type: GettingStarted
  url: https://www.esios.ree.es/es/token
- group: docs
  title: ''
  type: APIReference
  url: https://api.esios.ree.es
- group: start
  title: ''
  type: GettingStarted
  url: https://www.esios.ree.es/es/token
coverage:
  checked: 2026-09-22
  detail: The developer portal returns HTML pages and a 403 for /openapi.json, providing no machine‑readable specification.
  evidence:
  - status: 200
    url: https://www.esios.ree.es/developer/api
  - status: 403
    url: https://api.esios.ree.es/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-22'
description: Red Electrica (e-sios) operates the Spanish electricity market data platform ESIOS, providing transparent access to generation, consumption, market prices, demand forecasts, and system operation metrics. The service offers extensive datasets through a public API, supporting developers, analysts, and energy stakeholders in building applications, visualizations, and research tools. It emphasizes open data, regulatory compliance, and real‑time updates, fostering innovation in the energy sector.
json_schemas:
- name: GetArchivesArchiveidArchiveididResponse
  property_count: 3
  slug: esios-red-electrica-get-archives-archiveid-archiveidid-response
- name: GetArchivesJsonResponse
  property_count: 2
  slug: esios-red-electrica-get-archives-json-response
- name: GetArchivesResponse
  property_count: 2
  slug: esios-red-electrica-get-archives-response
- name: GetArchives3179Response
  property_count: 1
  slug: esios-red-electrica-get-archives3179-response
- name: GetArchives3183DownloadJsonResponse
  property_count: 3
  slug: esios-red-electrica-get-archives3183-download-json-response
- name: GetArchives3186Response
  property_count: 1
  slug: esios-red-electrica-get-archives3186-response
- name: GetCalculatorData72Response
  property_count: 1
  slug: esios-red-electrica-get-calculator-data72-response
- name: GetContentsContentidResponse
  property_count: 2
  slug: esios-red-electrica-get-contents-contentid-response
- name: GetEsDocumentationsResponse
  property_count: 2
  slug: esios-red-electrica-get-es-documentations-response
- name: GetEsEidContent3Response
  property_count: 2
  slug: esios-red-electrica-get-es-eid-content3-response
- name: GetEsEidResponse
  property_count: 2
  slug: esios-red-electrica-get-es-eid-response
- name: GetEsGlossariesResponse
  property_count: 2
  slug: esios-red-electrica-get-es-glossaries-response
- name: GetEsMapsResponse
  property_count: 2
  slug: esios-red-electrica-get-es-maps-response
- name: GetEsNewsResponse
  property_count: 2
  slug: esios-red-electrica-get-es-news-response
- name: GetEsStaticPagesResponse
  property_count: 2
  slug: esios-red-electrica-get-es-static-pages-response
- name: GetEsUmmsResponse
  property_count: 2
  slug: esios-red-electrica-get-es-umms-response
- name: GetIdResponse
  property_count: 2
  slug: esios-red-electrica-get-id-response
jsonld:
- class_count: 18
  name: Esios Red Electrica Context
  property_count: 3
  slug: esios-red-electrica-context
layout: provider
modified: '2026-10-06'
name: Red Electrica (e-sios)
nav: Providers
network: true
overview: 'Red Electrica (e-sios) is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Archives API, Calculator Data API, Contents API, and 1 more. Tagged areas include Company, Energy, Data, and Spain.


  The Red Electrica (e-sios) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Red Electrica (e-sios)''s developer surface includes engineering blog, API reference, getting-started guide, documentation, support, and 20 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Red Electrica (e-sios) API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: esios-red-electrica-rules
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 13.2
      score: 14.2
      weight: 0.15
    base: 17.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.48
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 26.4
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 17.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/esios-red-electrica/esios-red-electrica-2026-10-11T104258.png
security:
- kind: domain-security
  name: Red Electrica (e-sios) Domain Security
  slug: esios-red-electrica-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Red Electrica (e-sios) Vulnerability Disclosure
  slug: esios-red-electrica-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: esios-red-electrica
tags:
- Company
- Energy
- Data
- Spain
website: https://www.esios.ree.es/
---
