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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Mi Basket Agentic Access
  operation_count: 3
  slug: mibasket-app-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://broadcast.mibasket.app
  baseurl_source: declared
  description: 'Cada partido jugado con su planilla: el partido, los parciales, la línea de cada equipo y la de cada jugador. Sirve la FUBB, la Selección uruguaya y la Liga de Montevideo, de a una liga por pedido (ve'
  name: Mi Basket Estadísticas de partidos API
  slug: mibasket-app-estad-sticas-de-partidos-api
- baseURL: https://broadcast.mibasket.app
  baseurl_source: declared
  description: 'El estado de un partido mientras se juega: marcador, cuartos, faltas, tiempos muertos, técnicos y jugadores con sus puntos, tiros y segundos en cancha. **Qué partido.** En la app Mi Basket, abrí el pa'
  name: Mi Basket Partidos API
  slug: mibasket-app-partidos-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/mibasket-app/capabilities/mibasket-app-capability-edges.yml
  title: Mi Basket Business Capability Map
  type: CapabilityMap
  url: capabilities/mibasket-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mibasket-app/agentic-access/mibasket-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mibasket-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mibasket-app/rules/mibasket-app-rules.yml
  title: ''
  type: Spectral
  url: rules/mibasket-app-rules.yml
- group: design
  href: https://artifacts.apis.io/mibasket-app/json-ld/mibasket-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mibasket-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/mibasket-app/vocabulary/mibasket-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mibasket-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mibasket-app/data-model/mibasket-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mibasket-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/mibasket-app/errors/mibasket-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mibasket-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mibasket-app/conformance/mibasket-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mibasket-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mibasket-app/llms/mibasket-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mibasket-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/mibasket-app/well-known/mibasket-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mibasket-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/mibasket-app/hosts/mibasket-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mibasket-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/mibasket-app/vendors/mibasket-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mibasket-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mibasket.app/terminos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mibasket.app/privacidad/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.mibasket.app/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.mibasket.app/openapi.json
- group: auth
  href: https://artifacts.apis.io/mibasket-app/authentication/mibasket-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mibasket-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mibasket-app/security/mibasket-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mibasket-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mibasket.app/
created: '2026-11-18'
description: Mi Basket is an independent, non‑profit project providing live basketball data for Uruguay’s leagues, including FUBB, LBM and the national team. It aggregates publicly released results, tables and player statistics, offering a free, ad‑free app for fans, coaches, players and families to follow games, view video highlights, and access detailed stats. The service is maintained by a family‑run team and does not sell user data.
image: https://mibasket.app/img/og-image-r9.jpg
json_schemas:
- name: BoxscorePage
  property_count: 4
  slug: mibasket-app-boxscore-page
- name: Catalog
  property_count: 7
  slug: mibasket-app-catalog
- name: Match
  property_count: 11
  slug: mibasket-app-match
jsonld:
- class_count: 20
  name: Mibasket App Context
  property_count: 81
  slug: mibasket-app-context
layout: provider
modified: '2026-11-18'
name: Mi Basket
nav: Providers
network: true
overview: 'Mi Basket publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Estadísticas de partidos API and Partidos API. Tagged areas include Sports, Basketball, Uruguay, Live Data, and Non-Profit.


  The Mi Basket catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mi Basket''s developer surface includes documentation, API reference, authentication, and 16 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Mi Basket API Rules
  rule_count: 68
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 1
  slug: mibasket-app-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 38.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.43
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 27.9
    discoverability: 83.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - uruguay
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Mi Basket Authentication
  slug: mibasket-app-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Mi Basket Domain Security
  slug: mibasket-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: mibasket-app
tags:
- Sports
- Basketball
- Uruguay
- Live Data
- Non-Profit
website: https://mibasket.app/
---
