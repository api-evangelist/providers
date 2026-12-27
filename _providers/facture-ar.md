---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Facturear Agentic Access
  operation_count: 52
  slug: facture-ar-agentic-access
  summary_line: 52 operations · 29 acting
api_count: 1
apis:
- baseURL: https://www.facture.ar/api
  baseurl_source: declared
  description: Facturas propuestas desde documentos, planillas o datos, para revisar y emitir
  name: Facturear Borradores API
  slug: facture-ar-borradores-api
- baseURL: https://www.facture.ar/api
  baseurl_source: declared
  description: CUITs emisores, sus defaults, puntos de venta y diseño
  name: Facturear CUITs API
  slug: facture-ar-cuits-api
- baseURL: https://www.facture.ar/api
  baseurl_source: declared
  description: Emitir, listar y consultar facturas, su PDF y XML, y enviarlas por email
  name: Facturear Facturas API
  slug: facture-ar-facturas-api
- baseURL: https://www.facture.ar/api
  baseurl_source: declared
  description: Traer a Facturear los comprobantes que ARCA ya autorizó
  name: Facturear Importar desde ARCA API
  slug: facture-ar-importar-desde-arca-api
- baseURL: https://www.facture.ar/api
  baseurl_source: declared
  description: 'El resultado de cada emisión: toda factura se procesa en un lote'
  name: Facturear Lotes API
  slug: facture-ar-lotes-api
- baseURL: https://www.facture.ar/api
  baseurl_source: declared
  description: Cómo se lee y se factura cada tipo de documento, y facturas recurrentes
  name: Facturear Plantillas API
  slug: facture-ar-plantillas-api
- baseURL: https://www.facture.ar/api
  baseurl_source: declared
  description: Libro IVA Ventas
  name: Facturear Reportes API
  slug: facture-ar-reportes-api
- baseURL: https://www.facture.ar/api
  baseurl_source: declared
  description: Parámetros de ARCA
  name: Facturear Utilidades API
  slug: facture-ar-utilidades-api
- baseURL: https://www.facture.ar/api
  baseurl_source: declared
  description: Notificaciones a tu sistema cuando pasa algo con tus facturas
  name: Facturear Webhooks API
  slug: facture-ar-webhooks-api
artifact_total: 26
asyncapis:
- description: ''
  name: Facture Ar Webhooks
  slug: facture-ar-webhooks
common:
- group: other
  href: https://artifacts.apis.io/facture-ar/capabilities/facture-ar-capability-edges.yml
  title: Facturear Business Capability Map
  type: CapabilityMap
  url: capabilities/facture-ar-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/facture-ar/agentic-access/facture-ar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/facture-ar-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/facture-ar/plans/facture-ar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/facture-ar-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/facture-ar/rules/facture-ar-rules.yml
  title: ''
  type: Spectral
  url: rules/facture-ar-rules.yml
- group: design
  href: https://artifacts.apis.io/facture-ar/json-ld/facture-ar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/facture-ar-context.jsonld
- group: design
  href: https://artifacts.apis.io/facture-ar/vocabulary/facture-ar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/facture-ar-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/facture-ar/asyncapi/facture-ar-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/facture-ar-webhooks.yml
- group: design
  href: https://artifacts.apis.io/facture-ar/data-model/facture-ar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/facture-ar-data-model.yml
- group: design
  href: https://artifacts.apis.io/facture-ar/conventions/facture-ar-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/facture-ar-conventions.yml
- group: design
  href: https://artifacts.apis.io/facture-ar/conventions/facture-ar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/facture-ar-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.facture.ar/seguridad
- group: auth
  href: https://artifacts.apis.io/facture-ar/authentication/facture-ar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/facture-ar-authentication.yml
- group: design
  href: https://artifacts.apis.io/facture-ar/errors/facture-ar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/facture-ar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/facture-ar/conformance/facture-ar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/facture-ar-conformance.yml
- group: agent
  href: https://artifacts.apis.io/facture-ar/llms/facture-ar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/facture-ar-llms.txt
- group: other
  href: https://artifacts.apis.io/facture-ar/a2a/facture-ar-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/facture-ar-a2a.yml
- group: auth
  href: https://artifacts.apis.io/facture-ar/well-known/facture-ar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/facture-ar-security.txt
- group: auth
  href: https://artifacts.apis.io/facture-ar/well-known/facture-ar-facture-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/facture-ar-facture-security.txt
- group: agent
  href: https://artifacts.apis.io/facture-ar/well-known/facture-ar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/facture-ar-well-known.yml
- group: other
  href: https://artifacts.apis.io/facture-ar/hosts/facture-ar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/facture-ar-hosts.yml
- group: other
  href: https://artifacts.apis.io/facture-ar/vendors/facture-ar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/facture-ar-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.facture.ar/api/v1/sandbox
- group: start
  title: ''
  type: Login
  url: https://www.facture.ar/auth/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.facture.ar/es/getting-started/index
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.facture.ar\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.facture.ar/es/api-reference
- group: auth
  href: https://artifacts.apis.io/facture-ar/security/facture-ar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/facture-ar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/facture-ar/security/facture-ar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facture-ar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://facture.ar/
- group: docs
  title: ''
  type: Documentation
  url: https://www.facture.ar/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.facture.ar/precios
- group: operate
  title: ''
  type: Contact
  url: https://www.facture.ar/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.facture.ar/privacy-policy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.facture.ar/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.facture.ar/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://facture.ar/openapi.json
  - status: null
    url: https://docs.facture.ar/openapi.json
  - status: null
    url: https://docs.facture.ar/mcp
  - status: null
    url: https://www.facture.ar/openapi.json
  - status: 401
    url: https://www.facture.ar/api/mcp
  - status: 200
    url: https://facture.ar/
  reason: partner-login
  state: gated
created: '2026-11-07'
description: Facturear provides electronic invoicing (Facturación electrónica) powered by ARCA, offering web, Excel, WhatsApp, Tiendanube, MercadoLibre, Mercado Pago, Shopify, bank integrations, and AI agents. Users can create invoices with CAE, choose free or paid plans, and access a REST API and MCP sandbox for automation.
image: https://www.facture.ar/opengraph-image-xg4ifa?ff576f71185191b6
json_schemas:
- name: ArcaImport
  property_count: 16
  slug: facture-ar-arca-import
- name: Cuit
  property_count: 26
  slug: facture-ar-cuit
- name: Draft
  property_count: 24
  slug: facture-ar-draft
- name: InvoiceRequest
  property_count: 34
  slug: facture-ar-invoice-request
- name: Invoice
  property_count: 19
  slug: facture-ar-invoice
- name: TemplateInput
  property_count: 22
  slug: facture-ar-template-input
- name: Template
  property_count: 28
  slug: facture-ar-template
- name: WebhookEvent
  property_count: 0
  slug: facture-ar-webhook-event
- name: Webhook
  property_count: 8
  slug: facture-ar-webhook
jsonld:
- class_count: 20
  name: Facture Ar Context
  property_count: 170
  slug: facture-ar-context
layout: provider
modified: '2026-11-07'
name: Facturear
nav: Providers
network: true
overview: 'Facturear publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Borradores API, CUITs API, Facturas API, and 6 more. Tagged areas include Billing, Invoicing, Argentina, and Software-as-a-Service.


  The Facturear catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Facturear''s developer surface includes authentication, sandbox, getting-started guide, API reference, documentation, pricing, and 29 more developer resources.'
plans:
- name: Facturear Plans Pricing
  plan_count: 2
  slug: facture-ar-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Facturear API Rules
  rule_count: 66
  severity_counts:
    error: 55
    hint: 0
    info: 5
    warn: 6
  slug: facture-ar-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 51.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.03
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 76.3
    developer_ergonomics: 57.4
    discoverability: 75.0
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: Facturear Authentication
  slug: facture-ar-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Facturear Domain Security
  slug: facture-ar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Facturear Vulnerability Disclosure
  slug: facture-ar-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: facture-ar
tags:
- Billing
- Invoicing
- Argentina
- Software-as-a-Service
website: https://facture.ar/
---
