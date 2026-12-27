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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Próceres Agentic Access
  operation_count: 27
  slug: proceres-es-agentic-access
  summary_line: 27 operations · 5 acting
api_count: 1
apis:
- baseURL: https://proceres.es
  baseurl_source: declared
  description: Valoración de los daños y perjuicios causados a las personas con el sistema legal del baremo del automóvil (arts. 32 y siguientes y anexo del texto refundido de la Ley sobre responsabilidad civil y se
  name: Próceres Accidentes API
  slug: proceres-es-accidentes-api
- baseURL: https://proceres.es
  baseurl_source: declared
  description: 'Gestor de expedientes y taller de escritos de la aplicación Denuncias (Expedientes): catálogo cerrado de materias, tipos, estados, FASES del procedimiento, plazos, incidencias (las irregularidades rea'
  name: Próceres Casos API
  slug: proceres-es-casos-api
- baseURL: https://proceres.es
  baseurl_source: declared
  description: 'Directorio de sedes: los órganos judiciales del buscador oficial del Ministerio y los colegios de la abogacía del Consejo General de la Abogacía Española, con su dirección, su código postal, su teléfo'
  name: Próceres Directorio API
  slug: proceres-es-directorio-api
- baseURL: https://proceres.es
  baseurl_source: declared
  description: 'Generador de estatutos de veinticuatro formas jurídicas: asociaciones (y federaciones), fundaciones, sociedades de capital (S.L., S.L. unipersonal, S.A., S.A. unipersonal y comanditaria por acciones),'
  name: Próceres Estatutos API
  slug: proceres-es-estatutos-api
- baseURL: https://proceres.es
  baseurl_source: declared
  description: 'Catálogo del fondo doctrinal del CGPJ: las publicaciones que el Consejo tiene en su base —Cuadernos de Derecho Judicial, Cuadernos Digitales, Estudios, Manuales, Formación a Distancia, Revista, Conclu'
  name: Próceres Formacion API
  slug: proceres-es-formacion-api
- baseURL: https://proceres.es
  baseurl_source: declared
  description: 'La incapacidad permanente y sus alrededores: los cuatro grados con su artículo y su prestación, el concepto y los requisitos de cotización, la base reguladora, la calificación y la revisión, el cuadro'
  name: Próceres Incapacidad API
  slug: proceres-es-incapacidad-api
- baseURL: https://proceres.es
  baseurl_source: declared
  description: 'El mapa jurisprudencial: las preguntas jurídicas con las corrientes que han competido por responderlas, el hito que abre cada una y el que la cierra, y qué resoluciones se apoyan en ella. Solo es juri'
  name: Próceres Jurisprudencia API
  slug: proceres-es-jurisprudencia-api
- baseURL: https://proceres.es
  baseurl_source: declared
  description: Umbrales y catálogo de la asistencia jurídica gratuita.
  name: Próceres Justicia Gratuita API
  slug: proceres-es-justicia-gratuita-api
- baseURL: https://proceres.es
  baseurl_source: declared
  description: 'El servidor MCP: las herramientas que componen un escrito YA REDACTADO —recurso, alegaciones, reclamación, papeleta de conciliación, demanda— con los preceptos copiados del BOE. Se llaman por JSON-RPC'
  name: Próceres MCP API
  slug: proceres-es-mcp-api
- baseURL: https://proceres.es
  baseurl_source: declared
  description: 'Precedentes por empresa: las sentencias descargadas y cotejadas en que una sociedad es parte, buscada por su nombre de hoy o uno anterior, separando las que declaran una infracción suya de las demás, '
  name: Próceres Precedentes API
  slug: proceres-es-precedentes-api
- baseURL: https://proceres.es
  baseurl_source: declared
  description: 'El suelo del salario: las tablas salariales de los convenios colectivos, con el enlace al documento oficial del que salen, y el árbol de sectores que lleva hasta el convenio del trabajador (sector → n'
  name: Próceres Vida Laboral API
  slug: proceres-es-vida-laboral-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/proceres-es/capabilities/proceres-es-capability-edges.yml
  title: Próceres Business Capability Map
  type: CapabilityMap
  url: capabilities/proceres-es-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/proceres-es/agentic-access/proceres-es-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/proceres-es-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/proceres-es/rules/proceres-es-rules.yml
  title: ''
  type: Spectral
  url: rules/proceres-es-rules.yml
- group: design
  href: https://artifacts.apis.io/proceres-es/json-ld/proceres-es-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/proceres-es-context.jsonld
- group: design
  href: https://artifacts.apis.io/proceres-es/vocabulary/proceres-es-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/proceres-es-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/proceres-es/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/proceres-es/data-model/proceres-es-data-model.yml
  title: ''
  type: DataModel
  url: data-model/proceres-es-data-model.yml
- group: design
  href: https://artifacts.apis.io/proceres-es/errors/proceres-es-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/proceres-es-problem-types.yml
- group: design
  href: https://artifacts.apis.io/proceres-es/conformance/proceres-es-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proceres-es-conformance.yml
- group: agent
  href: https://artifacts.apis.io/proceres-es/llms/proceres-es-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proceres-es-llms.txt
- group: agent
  href: https://artifacts.apis.io/proceres-es/well-known/proceres-es-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proceres-es-well-known.yml
- group: other
  href: https://artifacts.apis.io/proceres-es/hosts/proceres-es-hosts.yml
  title: ''
  type: Hosts
  url: hosts/proceres-es-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proceres.es/privacidad
- group: auth
  href: https://artifacts.apis.io/proceres-es/security/proceres-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proceres-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proceres.es/
created: '2026-11-21'
description: Próceres is a Spanish civic‑tech platform that provides free, open‑source tools for citizens to generate legal documents such as unemployment claims, fines, and labor disputes. The service runs entirely in the browser, storing no personal data on servers, and aims to make public administration paperwork accessible and auditable. It offers guidance, templates, and step‑by‑step assistance without requiring registration, emphasizing privacy and transparency.
image: https://proceres.es/opengraph-image?b333a29f6fa84740
jsonld:
- class_count: 1
  name: Proceres Es Context
  property_count: 4
  slug: proceres-es-context
layout: provider
modified: '2026-11-21'
name: Próceres
nav: Providers
network: true
overview: 'Próceres publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Accidentes API, Casos API, Directorio API, and 8 more. Tagged areas include Civic Tech, Legal Tech, Spain, Open Source, and Privacy.


  The Próceres catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Próceres API Rules
  rule_count: 51
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 7
  slug: proceres-es-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 13.3
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.58
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 59.5
    developer_ergonomics: 1.7
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Próceres Domain Security
  slug: proceres-es-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: proceres-es-accidentes-evaluation
  slug: proceres-es-accidentes-evaluation
  url: https://artifacts.apis.io/proceres-es/skills/proceres-es-accidentes-evaluation.md
- name: proceres-es-audit-formacion
  slug: proceres-es-audit-formacion
  url: https://artifacts.apis.io/proceres-es/skills/proceres-es-audit-formacion.md
- name: proceres-es-classify-and-normalize
  slug: proceres-es-classify-and-normalize
  url: https://artifacts.apis.io/proceres-es/skills/proceres-es-classify-and-normalize.md
- name: proceres-es-estatutos-compose
  slug: proceres-es-estatutos-compose
  url: https://artifacts.apis.io/proceres-es/skills/proceres-es-estatutos-compose.md
slug: proceres-es
tags:
- Civic Tech
- Legal Tech
- Spain
- Open Source
- Privacy
website: https://proceres.es/
---
