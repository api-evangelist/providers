---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Skydropx Agentic Access
  operation_count: 32
  slug: skydropx-agentic-access
  summary_line: 32 operations · 13 acting
api_count: 2
apis:
- baseURL: https://pro.skydropx.com/api/v1
  baseurl_source: declared
  description: Reusable saved addresses and carrier validation.
  name: Skydropx Address Templates API
  slug: skydropx-address-templates-api
- baseURL: https://pro.skydropx.com/api/v1
  baseurl_source: declared
  description: OAuth2 client-credentials token issuance.
  name: Skydropx Authentication API
  slug: skydropx-authentication-api
- baseURL: https://pro.skydropx.com/api/v1
  baseurl_source: declared
  description: Carrier services, packagings, and consignment-note codes.
  name: Skydropx Catalog API
  slug: skydropx-catalog-api
- baseURL: https://pro.skydropx.com/api/v1
  baseurl_source: declared
  description: Prepaid credit balance and extra charges.
  name: Skydropx Finance API
  slug: skydropx-finance-api
- baseURL: https://pro.skydropx.com/api/v1
  baseurl_source: declared
  description: Orders and their generated shipping label URLs.
  name: Skydropx Orders and Labels API
  slug: skydropx-orders-and-labels-api
- baseURL: https://pro.skydropx.com/api/v1
  baseurl_source: declared
  description: Schedule and manage carrier pickups (recolecciones).
  name: Skydropx Pickups API
  slug: skydropx-pickups-api
- baseURL: https://pro.skydropx.com/api/v1
  baseurl_source: declared
  description: Multi-carrier rate quotations for a parcel.
  name: Skydropx Quotations API
  slug: skydropx-quotations-api
- baseURL: https://pro.skydropx.com/api/v1
  baseurl_source: declared
  description: Create, list, retrieve, cancel, and protect shipments.
  name: Skydropx Shipments API
  slug: skydropx-shipments-api
- baseURL: https://pro.skydropx.com/api/v1
  baseurl_source: declared
  description: Track shipments and report tracking events.
  name: Skydropx Tracking API
  slug: skydropx-tracking-api
- baseURL: https://api-pro.skydropx.com
  baseurl_source: declared
  description: Accede y gestiona cotizaciones dentro del sistema. - [Códigos de paquetería (ID)](https://help.skydropx.com/subcategorias-cda/api)
  name: Skydropx Cotizaciones API
  slug: skydropx-cotizaciones-api
- baseURL: https://api-pro.skydropx.com
  baseurl_source: declared
  description: Gestiona direcciones y verificaciones de paqueterías.
  name: Skydropx Direcciones API
  slug: skydropx-direcciones-api
- baseURL: https://api-pro.skydropx.com
  baseurl_source: declared
  description: Accede y gestiona envíos dentro del sistema. - [Códigos de Carta Porte](https://help.skydropx.com/articulos-cda/codigos-carta-porte) - [Códigos de empaque](https://help.skydropx.com/articulos-cda/codi
  name: Skydropx Envíos API
  slug: skydropx-envios-api
- baseURL: https://api-pro.skydropx.com
  baseurl_source: declared
  description: Registra y rastrea envíos creados fuera de la app.
  name: Skydropx Envíos Externos API
  slug: skydropx-envios-externos-api
- baseURL: https://api-pro.skydropx.com
  baseurl_source: declared
  description: Endpoints de finanzas.
  name: Skydropx Finanzas API
  slug: skydropx-finanzas-api
- baseURL: https://api-pro.skydropx.com
  baseurl_source: declared
  description: Consulta de movimientos y estadísticas de transacciones.
  name: Skydropx Movimientos API
  slug: skydropx-movimientos-api
- baseURL: https://api-pro.skydropx.com
  baseurl_source: declared
  description: Gestiona la autenticación y autorización de usuarios utilizando el protocolo OAuth.
  name: Skydropx OAuth API
  slug: skydropx-oauth-api
- baseURL: https://api-pro.skydropx.com
  baseurl_source: declared
  description: Modifica el formato de impresión
  name: Skydropx Opciones de impresión API
  slug: skydropx-opciones-de-impresion-api
- baseURL: https://api-pro.skydropx.com
  baseurl_source: declared
  description: Accede y gestiona órdenes dentro del sistema.
  name: Skydropx Ordenes API
  slug: skydropx-ordenes-api
- baseURL: https://api-pro.skydropx.com
  baseurl_source: declared
  description: Acceso y gestión de productos dentro del sistema.
  name: Skydropx Productos API
  slug: skydropx-productos-api
- baseURL: https://api-pro.skydropx.com
  baseurl_source: declared
  description: Puntos de oficina del paquetero (sucursales) para envíos Ocurre, donde el destinatario recoge el paquete (delivery) o el remitente lo entrega (pickup).
  name: Skydropx Puntos de oficina API
  slug: skydropx-puntos-de-oficina-api
- baseURL: https://api-pro.skydropx.com
  baseurl_source: declared
  description: Programa las recolecciones de tus paquetes
  name: Skydropx Recolecciones API
  slug: skydropx-recolecciones-api
artifact_total: 58
asyncapis:
- description: ''
  name: Skydropx Webhooks
  slug: skydropx-webhooks
collections:
- collection_type: open
  name: Skydropx Pro Address Templates API
  slug: open-skydropx-address-templates-api
- collection_type: open
  name: Skydropx Pro Address Templates Authentication API
  slug: open-skydropx-authentication-api
- collection_type: open
  name: Skydropx Pro Address Templates Catalog API
  slug: open-skydropx-catalog-api
- collection_type: open
  name: Skydropx Pro Address Templates Finance API
  slug: open-skydropx-finance-api
- collection_type: open
  name: Skydropx Pro Address Templates Orders and Labels API
  slug: open-skydropx-orders-and-labels-api
- collection_type: open
  name: Skydropx Pro Address Templates Pickups API
  slug: open-skydropx-pickups-api
- collection_type: open
  name: Skydropx Pro Address Templates Quotations API
  slug: open-skydropx-quotations-api
- collection_type: open
  name: Skydropx Pro Address Templates Shipments API
  slug: open-skydropx-shipments-api
- collection_type: open
  name: Skydropx Pro Address Templates Tracking API
  slug: open-skydropx-tracking-api
- collection_type: open
  name: Skydropx Pro API
  slug: open-skydropx
common:
- group: design
  href: https://artifacts.apis.io/skydropx/asyncapi/skydropx-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/skydropx-webhooks.yml
- group: design
  href: https://artifacts.apis.io/skydropx/rules/skydropx-rules.yml
  title: ''
  type: Spectral
  url: rules/skydropx-rules.yml
- group: design
  href: https://artifacts.apis.io/skydropx/json-ld/skydropx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skydropx-context.jsonld
- group: design
  href: https://artifacts.apis.io/skydropx/vocabulary/skydropx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skydropx-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/skydropx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skydropx/data-model/skydropx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skydropx-data-model.yml
- group: design
  href: https://artifacts.apis.io/skydropx/errors/skydropx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skydropx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skydropx/conformance/skydropx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skydropx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skydropx/llms/skydropx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skydropx-llms.txt
- group: agent
  href: https://artifacts.apis.io/skydropx/mcp/skydropx-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skydropx-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skydropx/well-known/skydropx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skydropx-well-known.yml
- group: other
  href: https://artifacts.apis.io/skydropx/hosts/skydropx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skydropx-hosts.yml
- group: build
  href: https://artifacts.apis.io/skydropx/integrations/skydropx-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skydropx-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skydropx/vendors/skydropx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skydropx-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skydropx.com/terminos-y-condiciones
- group: operate
  title: ''
  type: Support
  url: https://help.skydropx.com/
- group: company
  href: https://blog.skydropx.com/
  title: ''
  type: Blog
  url: https://blog.skydropx.com/?_gl=1*1vynib3*_gcl_au*NTA0NjMxOTQuMTc0NTMzOTU5Mg..
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Skydropx
- group: other
  href: https://artifacts.apis.io/skydropx/capabilities/skydropx-capability-edges.yml
  title: Skydropx Business Capability Map
  type: CapabilityMap
  url: capabilities/skydropx-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/skydropx/agentic-access/skydropx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skydropx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/skydropx/security/skydropx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skydropx-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/skydropx/authentication/skydropx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skydropx-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/skydropx
- group: company
  title: ''
  type: Website
  url: https://www.skydropx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.skydropx.com/
- group: commercial
  href: https://artifacts.apis.io/skydropx/plans/skydropx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skydropx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/skydropx/rate-limits/skydropx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skydropx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skydropx/finops/skydropx-finops.yml
  title: ''
  type: FinOps
  url: finops/skydropx-finops.yml
created: '2026-07-12'
description: Skydropx is a Mexican multi-carrier shipping and logistics platform that lets e-commerce sellers and businesses compare rates, generate labels, schedule pickups, and track parcels across national and international carriers from a single API. Its modern Skydropx Pro API (base https://pro.skydropx.com/api/v1) is a REST interface secured with OAuth2 client-credentials Bearer tokens and covers quotations, shipments, labels/orders, pickups, address templates, tracking, and account credit balances. A separate classic Skydropx API (https://api.skydropx.com/v1, authenticated with an API key Token header) and a Radar tracking API also exist. Billing is prepaid - the platform is free to use and you pay per label from a wallet balance.
finops:
- has_sources: true
  method: generated
  name: Skydropx Finops
  primary_unit: ''
  service_category: Shipping and Logistics
  slug: skydropx-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skydropx.png
json_schemas:
- name: AccessToken
  property_count: 4
  slug: skydropx-access-token
- name: Address
  property_count: 12
  slug: skydropx-address
- name: Credits
  property_count: 2
  slug: skydropx-credits
- name: Label
  property_count: 4
  slug: skydropx-label
- name: OrderInput
  property_count: 3
  slug: skydropx-order-input
- name: Order
  property_count: 6
  slug: skydropx-order
- name: PickupInput
  property_count: 4
  slug: skydropx-pickup-input
- name: Pickup
  property_count: 7
  slug: skydropx-pickup
- name: QuotationInput
  property_count: 4
  slug: skydropx-quotation-input
- name: Quotation
  property_count: 5
  slug: skydropx-quotation
- name: ShipmentInput
  property_count: 7
  slug: skydropx-shipment-input
- name: Shipment
  property_count: 8
  slug: skydropx-shipment
- name: Tracking
  property_count: 3
  slug: skydropx-tracking
jsonld:
- class_count: 14
  name: Skydropx Context
  property_count: 50
  slug: skydropx-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.skydropx.com over HTTP.
  name: Skydropx MCP Server
  slug: skydropx
modified: '2026-07-12'
name: Skydropx
nav: Providers
network: true
overview: 'Skydropx publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Address Templates API, Authentication API, Catalog API, and 18 more. Tagged areas include Shipping, Logistics, Multi-Carrier, Mexico, and Latin America.


  The Skydropx catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Skydropx''s developer surface includes support, engineering blog, authentication, documentation, and 24 more developer resources.'
plans:
- name: Skydropx Plans Pricing
  plan_count: 2
  slug: skydropx-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: Skydropx Rate Limits
  slug: skydropx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Skydropx API Rules
  rule_count: 63
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 18
  slug: skydropx-rules
scopes:
- name: Skydropx Scopes
  scope_count: 0
  slug: skydropx-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.3
  coverage:
    artifact_dirs: 33
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 73.7
    developer_ergonomics: 27.3
    discoverability: 68.3
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 57.1
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/skydropx/skydropx-2026-09-02T155757.png
security:
- kind: authentication
  name: Skydropx Authentication
  slug: skydropx-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Skydropx Domain Security
  slug: skydropx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: skydropx-create-order-and-get-label
  slug: skydropx-create-order-and-get-label
  url: https://artifacts.apis.io/skydropx/skills/skydropx-create-order-and-get-label.md
- name: skydropx-quotations-create-and-retrieve
  slug: skydropx-quotations-create-and-retrieve
  url: https://artifacts.apis.io/skydropx/skills/skydropx-quotations-create-and-retrieve.md
- name: skydropx-tracking-workflow
  slug: skydropx-tracking-workflow
  url: https://artifacts.apis.io/skydropx/skills/skydropx-tracking-workflow.md
slug: skydropx
tags:
- Shipping
- Logistics
- Multi-Carrier
- Mexico
- Latin America
- Labels
- Rates
- Parcel
- Tracking
- Fulfillment
- Software-as-a-Service
website: https://www.skydropx.com/
---
