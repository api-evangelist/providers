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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: QuickPay Agentic Access
  operation_count: 24
  slug: pagaconquickpay-com-agentic-access
  summary_line: 24 operations · 15 acting
api_count: 1
apis:
- baseURL: https://pay.pagaconquickpay.com
  baseurl_source: declared
  description: Debitar al pagador (débito inmediato con OTP)
  name: QuickPay Cobros API
  slug: pagaconquickpay-com-cobros-api
- baseURL: https://pay.pagaconquickpay.com
  baseurl_source: declared
  description: Configuración del comercio (lectura). La edición de la config money-critical es solo-admin.
  name: QuickPay Configuración API
  slug: pagaconquickpay-com-configuraci-n-api
- baseURL: https://pay.pagaconquickpay.com
  baseurl_source: declared
  description: Estado de una operación y catálogos
  name: QuickPay Consultas API
  slug: pagaconquickpay-com-consultas-api
- baseURL: https://pay.pagaconquickpay.com
  baseurl_source: declared
  description: Enlaces de pago alojados (hosted checkout); el link se paga exactamente una vez
  name: QuickPay Links de cobro API
  slug: pagaconquickpay-com-links-de-cobro-api
- baseURL: https://pay.pagaconquickpay.com
  baseurl_source: declared
  description: Alta del comercio (self-signup público) y activación (KYC + aprobación, operada por el administrador de QuickPay).
  name: QuickPay Onboarding API
  slug: pagaconquickpay-com-onboarding-api
- baseURL: https://pay.pagaconquickpay.com
  baseurl_source: declared
  description: Enviar dinero a un beneficiario
  name: QuickPay Pagos API
  slug: pagaconquickpay-com-pagos-api
- baseURL: https://pay.pagaconquickpay.com
  baseurl_source: declared
  description: 'Suscripciones a eventos del comercio (entrega firmada HMAC-SHA256). Aislado por tenant: cada comercio gestiona solo los suyos.'
  name: QuickPay Webhooks API
  slug: pagaconquickpay-com-webhooks-api
- baseURL: https://pay.pagaconquickpay.com
  baseurl_source: declared
  description: 'Endpoint data-exchange: tu propio WABA/Flow delega el paso de pago a QuickPay.'
  name: QuickPay WhatsApp Flows (Kit T2) API
  slug: pagaconquickpay-com-whatsapp-flows-kit-t2-api
artifact_total: 21
asyncapis:
- description: ''
  name: Pagaconquickpay Com Webhooks
  slug: pagaconquickpay-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/pagaconquickpay-com/capabilities/pagaconquickpay-com-capability-edges.yml
  title: QuickPay Business Capability Map
  type: CapabilityMap
  url: capabilities/pagaconquickpay-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pagaconquickpay-com/agentic-access/pagaconquickpay-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pagaconquickpay-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pagaconquickpay-com/rules/pagaconquickpay-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pagaconquickpay-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pagaconquickpay-com/json-ld/pagaconquickpay-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pagaconquickpay-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pagaconquickpay-com/vocabulary/pagaconquickpay-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pagaconquickpay-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pagaconquickpay-com/asyncapi/pagaconquickpay-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pagaconquickpay-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pagaconquickpay-com/data-model/pagaconquickpay-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pagaconquickpay-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pagaconquickpay-com/changelog/pagaconquickpay-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pagaconquickpay-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/pagaconquickpay-com/conventions/pagaconquickpay-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pagaconquickpay-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/pagaconquickpay-com/conventions/pagaconquickpay-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pagaconquickpay-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pagaconquickpay-com/authentication/pagaconquickpay-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pagaconquickpay-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pagaconquickpay-com/errors/pagaconquickpay-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pagaconquickpay-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pagaconquickpay-com/conformance/pagaconquickpay-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pagaconquickpay-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pagaconquickpay-com/llms/pagaconquickpay-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pagaconquickpay-com-llms.txt
- group: build
  href: https://artifacts.apis.io/pagaconquickpay-com/mcp/pagaconquickpay-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pagaconquickpay-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pagaconquickpay-com/mcp/pagaconquickpay-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pagaconquickpay-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pagaconquickpay-com/well-known/pagaconquickpay-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pagaconquickpay-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pagaconquickpay-com/hosts/pagaconquickpay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pagaconquickpay-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pagaconquickpay-com/vendors/pagaconquickpay-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pagaconquickpay-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.pagaconquickpay.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pagaconquickpay.com/developers/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pagaconquickpay.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pagaconquickpay.com/docs
- group: auth
  href: https://artifacts.apis.io/pagaconquickpay-com/security/pagaconquickpay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagaconquickpay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pagaconquickpay.com/
created: '2026-11-20'
description: QuickPay is a Venezuelan payment platform that enables businesses to collect payments via WhatsApp, QR codes, links, and recurring billing. It supports various sectors such as restaurants, gyms, clinics, and e‑commerce, offering a portal for merchants to manage transactions, view webhooks, and integrate through its API. QuickPay provides test credentials for sandbox integration and aims to simplify digital payments across Venezuelan banks.
image: https://pagaconquickpay.com/assets/og-empresas.jpg?v=1
json_schemas:
- name: CobrarRequest
  property_count: 10
  slug: pagaconquickpay-com-cobrar-request
- name: LinkCobroRequest
  property_count: 8
  slug: pagaconquickpay-com-link-cobro-request
- name: Link
  property_count: 15
  slug: pagaconquickpay-com-link
- name: PagarRequest
  property_count: 10
  slug: pagaconquickpay-com-pagar-request
- name: Resultado
  property_count: 7
  slug: pagaconquickpay-com-resultado
- name: TokenRequest
  property_count: 9
  slug: pagaconquickpay-com-token-request
jsonld:
- class_count: 16
  name: Pagaconquickpay Com Context
  property_count: 55
  slug: pagaconquickpay-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pagaconquickpay.com.
  name: QuickPay MCP Server
  slug: pagaconquickpay-com-mcp-yml
modified: '2026-11-20'
name: QuickPay
nav: Providers
network: true
overview: 'QuickPay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Cobros API, Configuración API, Consultas API, and 5 more. Tagged areas include Payments, Fintech, Venezuela, WhatsApp, and QR.


  The QuickPay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  QuickPay''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, and 20 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: QuickPay API Rules
  rule_count: 52
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 10
  slug: pagaconquickpay-com-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 19.5
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.41
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 73.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - venezuela
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: QuickPay Authentication
  slug: pagaconquickpay-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: QuickPay Domain Security
  slug: pagaconquickpay-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pagaconquickpay-com
tags:
- Payments
- Fintech
- Venezuela
- WhatsApp
- QR
website: https://pagaconquickpay.com/
---
