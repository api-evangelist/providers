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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: Normatia Agentic Access
  operation_count: 25
  slug: normatia-com-agentic-access
  summary_line: 25 operations · 3 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.normatia.com
  baseurl_source: declared
  description: Las capas de afección con sus fuentes y licencias, y qué hay cargado en cada municipio.
  name: Normatia Capas y cobertura API
  slug: normatia-com-capas-y-cobertura-api
- baseURL: https://api.normatia.com
  baseurl_source: declared
  description: Si un valor técnico cumple el límite de la normativa aplicable. Gastan un crédito.
  name: Normatia Comprobaciones API
  slug: normatia-com-comprobaciones-api
- baseURL: https://api.normatia.com
  baseurl_source: declared
  description: Preguntas en lenguaje natural sobre un proyecto, con fuentes. Gastan un crédito.
  name: Normatia Consultas API
  slug: normatia-com-consultas-api
- baseURL: https://api.normatia.com
  baseurl_source: declared
  description: La clave, su organización, el consumo y las claves.
  name: Normatia Cuenta API
  slug: normatia-com-cuenta-api
- baseURL: https://api.normatia.com
  baseurl_source: declared
  description: 'Lo que responde una clave de prueba (sk-normatia-test-): las parcelas de prueba y el caso que cubre cada una.'
  name: Normatia Entorno de pruebas API
  slug: normatia-com-entorno-de-pruebas-api
- baseURL: https://api.normatia.com
  baseurl_source: declared
  description: Municipios, provincias y comunidades, con los datos técnicos de cada municipio y la norma de donde sale cada uno.
  name: Normatia Municipios API
  slug: normatia-com-municipios-api
- baseURL: https://api.normatia.com
  baseurl_source: declared
  description: 'El catálogo normativo: buscar normas y leer sus versiones y su estructura.'
  name: Normatia Normativa (anterior) API
  slug: normatia-com-normativa-anterior-api
- baseURL: https://api.normatia.com
  baseurl_source: declared
  description: 'La normativa como dato: el catálogo, sus versiones con su vigencia, el índice y el texto de cada sección.'
  name: Normatia Normativa API
  slug: normatia-com-normativa-api
- baseURL: https://api.normatia.com
  baseurl_source: declared
  description: 'La parcela por su referencia catastral, de la base territorial de Normatia: afecciones, planeamiento, edificación y geometría.'
  name: Normatia Parcelas API
  slug: normatia-com-parcelas-api
- baseURL: https://api.normatia.com
  baseurl_source: declared
  description: Los proyectos de la organización de la clave y su contexto.
  name: Normatia Proyectos API
  slug: normatia-com-proyectos-api
- baseURL: https://api.normatia.com
  baseurl_source: declared
  description: Municipios, provincias y comunidades, con sus datos técnicos y la normativa que les aplica.
  name: Normatia Territorio (anterior) API
  slug: normatia-com-territorio-anterior-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/normatia-com/capabilities/normatia-com-capability-edges.yml
  title: Normatia Business Capability Map
  type: CapabilityMap
  url: capabilities/normatia-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/normatia-com/agentic-access/normatia-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/normatia-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/normatia-com/rules/normatia-com-rules.yml
  title: ''
  type: Spectral
  url: rules/normatia-com-rules.yml
- group: design
  href: https://artifacts.apis.io/normatia-com/json-ld/normatia-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/normatia-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/normatia-com/vocabulary/normatia-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/normatia-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/normatia-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/normatia-com/data-model/normatia-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/normatia-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/normatia-com/authentication/normatia-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/normatia-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/normatia-com/errors/normatia-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/normatia-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/normatia-com/conformance/normatia-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/normatia-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/normatia-com/well-known/normatia-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/normatia-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/normatia-com/hosts/normatia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/normatia-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/normatia-com/vendors/normatia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/normatia-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://normatia.com/login
- group: company
  title: ''
  type: Blog
  url: https://normatia.com/es/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.normatia.com/api-reference/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.normatia.com/
- group: auth
  href: https://artifacts.apis.io/normatia-com/security/normatia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/normatia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://normatia.com/
created: '2026-11-19'
description: Normatia provides an AI-powered platform for architects and engineers to assess regulatory compliance of construction projects in Spain. It offers free access to consult technical building regulations such as the CTE, municipal and autonomous norms, and provides exact article references. The service includes a searchable database, reports, and an assistant tool to help users navigate complex normative requirements without needing a subscription.
image: https://normatia.com/og/normatia-og-inteligencia-normativa.jpg
json_schemas:
- name: CodeVersionDetailResponse
  property_count: 11
  slug: normatia-com-code-version-detail-response
- name: Parcel
  property_count: 15
  slug: normatia-com-parcel
- name: PlaceDetail
  property_count: 12
  slug: normatia-com-place-detail
- name: ProjectInfoResponse
  property_count: 14
  slug: normatia-com-project-info-response
- name: VerifyRequest
  property_count: 7
  slug: normatia-com-verify-request
- name: VerifyResponse
  property_count: 11
  slug: normatia-com-verify-response
jsonld:
- class_count: 99
  name: Normatia Com Context
  property_count: 242
  slug: normatia-com-context
layout: provider
modified: '2026-11-19'
name: Normatia
nav: Providers
network: true
overview: 'Normatia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Capas y cobertura API, Comprobaciones API, Consultas API, and 8 more. Tagged areas include Architecture, Engineering, Construction, Regulatory, and Artificial Intelligence.


  The Normatia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Normatia''s developer surface includes authentication, engineering blog, API reference, documentation, and 15 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Normatia API Rules
  rule_count: 65
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 7
  slug: normatia-com-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.5
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 76.9
    developer_ergonomics: 36.5
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Normatia Authentication
  slug: normatia-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Normatia Domain Security
  slug: normatia-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: normatia-com
tags:
- Architecture
- Engineering
- Construction
- Regulatory
- Artificial Intelligence
website: https://normatia.com/
---
