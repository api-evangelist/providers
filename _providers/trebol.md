---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Trébol Agentic Access
  operation_count: 62
  slug: trebol-agentic-access
  summary_line: 62 operations · 31 acting
api_count: 2
apis:
- baseURL: https://api.gotrebol.com
  baseurl_source: declared
  description: Endpoints para actualizar personas clave de verificaciones.
  name: Trébol Actualizar personas clave de una verificacion API
  slug: trebol-actualizar-personas-clave-de-una-verificacion-api
- baseURL: https://api.gotrebol.com
  baseurl_source: declared
  description: Endpoints para agregar items a verificaciones existentes.
  name: Trébol Agregar items a una verificacion API
  slug: trebol-agregar-items-a-una-verificacion-api
- baseURL: https://api.gotrebol.com
  baseurl_source: declared
  description: Endpoints para crear nuevas verificaciones.
  name: Trébol Creacion de Verificacion API
  slug: trebol-creacion-de-verificacion-api
- baseURL: https://api.gotrebol.com
  baseurl_source: declared
  description: Endpoints para obtener el estado de validación de documentos.
  name: Trébol Estado de validacion de documentos API
  slug: trebol-estado-de-validacion-de-documentos-api
- baseURL: https://api.gotrebol.com
  baseurl_source: declared
  description: Endpoints para exportar datos de verificaciones a documentos personalizados.
  name: Trébol Exportación de Verificaciones API
  slug: trebol-exportacion-de-verificaciones-api
- baseURL: https://api.gotrebol.com
  baseurl_source: declared
  description: Endpoints para crear, listar y eliminar API keys de la cuenta del usuario.
  name: Trébol Gestión de API Keys API
  slug: trebol-gestion-de-api-keys-api
- baseURL: https://api.gotrebol.com
  baseurl_source: declared
  description: The Gestión de Esquemas de Formularios API from Trébol, for gestión de esquemas de formularios.
  name: Trébol Gestión de Esquemas de Formularios API
  slug: trebol-gestion-de-esquemas-de-formularios-api
- baseURL: https://api.gotrebol.com
  baseurl_source: declared
  description: Endpoints para gestionar flujos de cuenta.
  name: Trébol Gestión de Flujos de Cuenta API
  slug: trebol-gestion-de-flujos-de-cuenta-api
- baseURL: https://api.gotrebol.com
  baseurl_source: declared
  description: Endpoints para gestionar la lista de IPs permitidas (whitelist) para la cuenta del cliente.
  name: Trébol Gestión de IPs Permitidas API
  slug: trebol-gestion-de-ips-permitidas-api
- baseURL: https://api.gotrebol.com
  baseurl_source: declared
  description: Endpoints para gestionar items de verificaciones.
  name: Trébol Gestion de item Ids API
  slug: trebol-gestion-de-item-ids-api
- baseURL: https://api.gotrebol.com
  baseurl_source: declared
  description: Endpoints para gestionar la política de retención de datos de la cuenta.
  name: Trébol Gestión de Política de Retención API
  slug: trebol-gestion-de-politica-de-retencion-api
- baseURL: https://api.gotrebol.com
  baseurl_source: declared
  description: Endpoints para crear, listar, actualizar y eliminar webhooks de la cuenta.
  name: Trébol Gestión de Webhooks API
  slug: trebol-gestion-de-webhooks-api
- baseURL: https://api.gotrebol.com
  baseurl_source: declared
  description: Endpoints para invalidar documentos de verificaciones.
  name: Trébol Invalidar un documento API
  slug: trebol-invalidar-un-documento-api
- baseURL: https://api.gotrebol.com
  baseurl_source: declared
  description: Endpoints para gestionar labels de verificaciones.
  name: Trébol Labels de Verificacion API
  slug: trebol-labels-de-verificacion-api
- baseURL: https://api.gotrebol.com
  baseurl_source: declared
  description: Endpoints v2 para obtener información detallada de empresas y verificaciones.
  name: Trébol Leer información de la empresa API
  slug: trebol-leer-informacion-de-la-empresa-api
- baseURL: https://api.gotrebol.com
  baseurl_source: declared
  description: Endpoints v1 (legacy) para obtener información detallada de empresas y verificaciones. Te recomendamos migrar a los endpoints v2.
  name: Trébol Leer información de la empresa v1 API
  slug: trebol-leer-informacion-de-la-empresa-v1-api
- baseURL: https://api.gotrebol.com
  baseurl_source: declared
  description: Endpoints para ejecutar bajo demanda la Síntesis de Dictamen (`findings`) de una verificación.
  name: Trébol Síntesis de Dictamen API
  slug: trebol-sintesis-de-dictamen-api
- baseURL: https://api.gotrebol.com
  baseurl_source: declared
  description: Endpoints para crear y gestionar tipos de ítem personalizados con procesos configurables de clasificación, validación y extracción.
  name: Trébol Tipos de Ítem Personalizados API
  slug: trebol-tipos-de-item-personalizados-api
artifact_total: 37
asyncapis:
- description: ''
  name: Trebol Webhooks
  slug: trebol-webhooks
common:
- group: other
  href: https://artifacts.apis.io/trebol/overlays/trebol-operationids-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trebol-operationids-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/trebol/agentic-access/trebol-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trebol-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trebol/plans/trebol-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trebol-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trebol/rules/trebol-rules.yml
  title: ''
  type: Spectral
  url: rules/trebol-rules.yml
- group: design
  href: https://artifacts.apis.io/trebol/json-ld/trebol-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trebol-context.jsonld
- group: design
  href: https://artifacts.apis.io/trebol/vocabulary/trebol-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trebol-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trebol/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trebol/asyncapi/trebol-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trebol-webhooks.yml
- group: design
  href: https://artifacts.apis.io/trebol/data-model/trebol-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trebol-data-model.yml
- group: design
  href: https://artifacts.apis.io/trebol/components/trebol-components.yml
  title: ''
  type: Components
  url: components/trebol-components.yml
- group: operate
  href: https://artifacts.apis.io/trebol/changelog/trebol-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trebol-changelog.yml
- group: design
  href: https://artifacts.apis.io/trebol/conventions/trebol-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trebol-conventions.yml
- group: start
  href: https://artifacts.apis.io/trebol/sandbox/trebol-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/trebol-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.gotrebol.com/
- group: auth
  href: https://artifacts.apis.io/trebol/security/trebol-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trebol-trust-center.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.gotrebol.com/docs/api-reference/leer-información-de-la-empresa/obtener-sección-por-etiqueta-de-empresa
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gotrebol.com/
- group: design
  href: https://artifacts.apis.io/trebol/lifecycle/trebol-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trebol-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trebol/errors/trebol-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/trebol-error-codes.yml
- group: design
  href: https://artifacts.apis.io/trebol/errors/trebol-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trebol-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trebol/conformance/trebol-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trebol-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trebol/llms/trebol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trebol-llms.txt
- group: other
  href: https://artifacts.apis.io/trebol/a2a/trebol-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trebol-a2a.yml
- group: agent
  href: https://artifacts.apis.io/trebol/well-known/trebol-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trebol-well-known.yml
- group: other
  href: https://artifacts.apis.io/trebol/hosts/trebol-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trebol-hosts.yml
- group: build
  href: https://artifacts.apis.io/trebol/integrations/trebol-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trebol-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trebol/vendors/trebol-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trebol-vendors.yml
- group: build
  href: https://artifacts.apis.io/trebol/packages/trebol-packages.yml
  title: ''
  type: SDKs
  url: packages/trebol-packages.yml
- group: build
  href: https://artifacts.apis.io/trebol/packages/trebol-packages.yml
  title: ''
  type: Packages
  url: packages/trebol-packages.yml
- group: auth
  href: https://artifacts.apis.io/trebol/authentication/trebol-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trebol-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trebol/security/trebol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trebol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gotrebol.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gotrebol.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gotrebol.com/docs/guia-devs/conectarse
- group: docs
  title: ''
  type: APIReference
  url: https://www.gotrebol.com/docs/api-reference/intro
- group: company
  title: ''
  type: Blog
  url: https://www.gotrebol.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gotrebol.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gotrebol.com/legal/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gotrebol.com/legal/aviso-de-privacidad
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gotrebol
- group: start
  title: ''
  type: Login
  url: https://app.gotrebol.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.gotrebol.com/docs/actualizaciones/novedades
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.gotrebol.com/legal/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://www.gotrebol.com/legal/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.gotrebol.com/legal/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.gotrebol.com/legal/aviso-de-privacidad
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.gotrebol.com/subprocessors
created: '2026-12-24'
description: 'Trébol (gotrebol.com) is a Y Combinator-backed platform that automates back-office document verification for financial institutions in Latin America: it extracts data from legal documents such as notarial deeds (actas constitutivas), powers of attorney, tax certificates and IDs with AI, checks them against official sources (SAT, SIGER, RENAPO, INE, RUES, DIAN), and delivers KYB, mortgage and payroll-credit verifications through a web app, an embeddable onboarding widget and a REST API with signed webhooks.'
json_schemas:
- name: CreateCustomItemTypeProcessRequest
  property_count: 6
  slug: trebol-create-custom-item-type-process-request
- name: PublicVerificationItem
  property_count: 18
  slug: trebol-public-verification-item
- name: PublicVerification
  property_count: 29
  slug: trebol-public-verification
- name: UISchemaField
  property_count: 6
  slug: trebol-uischema-field
- name: Con Flow ID
  property_count: 8
  slug: trebol-verification-with-flow-id
- name: Con items predefinidos por el usuario
  property_count: 9
  slug: trebol-verification-with-items
jsonld:
- class_count: 119
  name: Trebol Context
  property_count: 430
  slug: trebol-context
layout: provider
modified: '2026-12-24'
name: Trébol
nav: Providers
network: true
overview: 'Trébol publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Actualizar personas clave de una verificacion API, Agregar items a una verificacion API, Creacion de Verificacion API, and 15 more. Tagged areas include Company, KYB, Document Verification, Identity Verification, and Compliance.


  The Trébol catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Trébol''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, API reference, engineering blog, and 40 more developer resources.'
plans:
- name: Trébol Plans Pricing
  plan_count: 3
  slug: trebol-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Trébol Rate Limits
  slug: trebol-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Trébol API Rules
  rule_count: 52
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 12
  slug: trebol-rules
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.52
      facet: regulatory
      mean: 15.1
      score: 45.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.12
  coverage:
    artifact_dirs: 31
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 80.4
    developer_ergonomics: 57.6
    discoverability: 69.6
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Trébol Authentication
  slug: trebol-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Trébol Domain Security
  slug: trebol-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Trébol Trust Center
  slug: trebol-trust-center
  summary_line: ISO 27001:2022
skill_count: 4
skills:
- name: trebol-create-and-retrieve-custom-item-type
  slug: trebol-create-and-retrieve-custom-item-type
  url: https://artifacts.apis.io/trebol/skills/trebol-create-and-retrieve-custom-item-type.md
- name: trebol-findings-synthesis
  slug: trebol-findings-synthesis
  url: https://artifacts.apis.io/trebol/skills/trebol-findings-synthesis.md
- name: trebol-kyb-mexico-verification
  slug: trebol-kyb-mexico-verification
  url: https://artifacts.apis.io/trebol/skills/trebol-kyb-mexico-verification.md
- name: trebol-read-company-by-tag
  slug: trebol-read-company-by-tag
  url: https://artifacts.apis.io/trebol/skills/trebol-read-company-by-tag.md
slug: trebol
tags:
- Company
- KYB
- Document Verification
- Identity Verification
- Compliance
- Fintech
- Mexico
- Colombia
- Document AI
website: https://www.gotrebol.com/
---
