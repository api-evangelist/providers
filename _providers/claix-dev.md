---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    mcp_server: documented
    mcp_tool_quality: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: Claix Agentic Access
  operation_count: 42
  slug: claix-dev-agentic-access
  summary_line: 42 operations · 38 acting
api_count: 2
apis:
- description: Hosted, remote Model Context Protocol server (Streamable HTTP and legacy SSE) exposing the REST contract as dot-named tools - claix.schemas.*, claix.extract.*, claix.agent.*, claix.convert.json_to_exc
  name: Claix MCP Server
  slug: claix-mcp-server
- description: Native Agent-to-Agent (A2A 0.3) JSON-RPC agent at /a2a with a public agent card at /.well-known/agent-card.json declaring 20 skills, each bound by the provider to its OpenAPI operation. message/send w
  name: Claix A2A Agent
  slug: claix-a2a-agent
- baseURL: https://claix.dev/api
  baseurl_source: declared
  description: Extracción de datos estructurados a partir de documentos de texto (.docx, .txt, .md, .rtf)
  name: Claix Documento a JSON API
  slug: claix-dev-documento-a-json-api
- baseURL: https://claix.dev/api
  baseurl_source: declared
  description: Creación y borrado de espacios de conocimiento, y preguntas cruzadas sobre todos los documentos vigentes agrupados en uno de ellos. El formato de entrada y salida de las preguntas es el mismo que en l
  name: Claix Espacios de Conocimiento API
  slug: claix-dev-espacios-de-conocimiento-api
- baseURL: https://claix.dev/api
  baseurl_source: declared
  description: Conversión de archivos Excel/CSV a JSON estructurado
  name: Claix Excel a JSON API
  slug: claix-dev-excel-a-json-api
- baseURL: https://claix.dev/api
  baseurl_source: declared
  description: Extracción de datos estructurados a partir de imágenes (.jpeg, .jpg, .png, .webp, .heic, .heif)
  name: Claix Imagen a JSON API
  slug: claix-dev-imagen-a-json-api
- baseURL: https://claix.dev/api
  baseurl_source: declared
  description: Conversión de datos JSON a archivos Excel binarios
  name: Claix JSON a Excel API
  slug: claix-dev-json-a-excel-api
- baseURL: https://claix.dev/api
  baseurl_source: declared
  description: 'Extracción estructurada más razonamiento semántico en una sola llamada. Requiere schema con is_agent_mode activado y agent_definition configurada. URLs públicas: POST /agent/excel-json, /agent/pdf-jso'
  name: Claix Modo Agente API
  slug: claix-dev-modo-agente-api
- baseURL: https://claix.dev/api
  baseurl_source: declared
  description: Extracción de datos estructurados a partir de archivos PDF
  name: Claix PDF a JSON API
  slug: claix-dev-pdf-a-json-api
- baseURL: https://claix.dev/api
  baseurl_source: declared
  description: Consulta de los schemas creados en la cuenta
  name: Claix Schemas API
  slug: claix-dev-schemas-api
- baseURL: https://claix.dev/api
  baseurl_source: declared
  description: Extracción de datos estructurados a partir de texto plano, HTML o XML ya procesado (campo content, sin archivo)
  name: Claix Texto a JSON API
  slug: claix-dev-texto-a-json-api
- baseURL: https://claix.dev/api
  baseurl_source: declared
  description: 'Consulta de contenido bruto, preguntas o borrado de un documento persistido (markdown_content) identificado por document_id. URLs públicas: GET https://claix.dev/get-document/{document_id}; POST https'
  name: Claix Ventana de Contexto API
  slug: claix-dev-ventana-de-contexto-api
- baseURL: https://www.claix.dev/mcp
  baseurl_source: declared
  description: Extracción de datos estructurados a partir de audio hablado (.mp3, .wav, .m4a, .ogg)
  name: Claix Audio a JSON API
  slug: claix-dev-audio-a-json-api
- baseURL: https://www.claix.dev/mcp
  baseurl_source: declared
  description: Conversión de archivos a Markdown, sin schema. Mismos formatos que los endpoints de extracción a JSON. space_id es opcional. PDF digital, Excel, documentos de texto y txt/HTML/XML se convierten en loc
  name: Claix Markdown API
  slug: claix-dev-markdown-api
- baseURL: https://claix.dev
  baseurl_source: declared
  description: Create, edit and pause Retrieve agents (response mode, call limits, scope).
  name: Claix Agents API
  slug: claix-dev-agents-api
- baseURL: https://claix.dev
  baseurl_source: declared
  description: 'Check a proposed SQL write before your app runs it. URL: POST /check-sql. Response includes allowed, needs_approval and verdict (allow | deny | needs_approval). Claix does not execute SQL.'
  name: Claix Guards API
  slug: claix-dev-guards-api
- baseURL: https://claix.dev
  baseurl_source: declared
  description: 'Ask a Claix Retrieve agent. URL: POST /retrieve/{agent_name}.'
  name: Claix Retrieve API
  slug: claix-dev-retrieve-api
- baseURL: https://claix.dev
  baseurl_source: declared
  description: CRUD for Retrieve routes (tables/columns + rules, or fixed SELECT).
  name: Claix Routes API
  slug: claix-dev-routes-api
artifact_total: 76
asyncapis:
- description: ''
  name: Claix Dev Webhooks
  slug: claix-dev-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/claix-dev/agentic-access/claix-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/claix-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/claix-dev/finops/claix-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/claix-dev-finops.yml
- group: design
  href: https://artifacts.apis.io/claix-dev/rules/claix-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/claix-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/claix-dev/json-ld/claix-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/claix-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/claix-dev/vocabulary/claix-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/claix-dev-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/claix-dev/hosts/claix-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/claix-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/claix-dev/integrations/claix-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/claix-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/claix-dev/vendors/claix-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/claix-dev-vendors.yml
- group: other
  href: https://artifacts.apis.io/claix-dev/capabilities/claix-dev-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/claix-dev-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/claix-dev/plans/claix-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/claix-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/claix-dev/rate-limits/claix-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/claix-dev-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/claix-dev/overlays/claix-dev-servers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/claix-dev-servers-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/claix-dev/security/claix-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/claix-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.claix.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://www.claix.dev/documentation/excel-to-json
- group: docs
  title: ''
  type: APIReference
  url: https://www.claix.dev/documentation/excel-to-json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.claix.dev/documentation/sdks
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.claix.dev/dashboard
- group: start
  title: ''
  type: SignUp
  url: https://www.claix.dev/register
- group: start
  title: ''
  type: Login
  url: https://www.claix.dev/login
- group: company
  title: ''
  type: Blog
  url: https://www.claix.dev/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.claix.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.claix.dev/privacy
- group: agent
  href: https://artifacts.apis.io/claix-dev/llms/claix-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/claix-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/claix-dev/well-known/claix-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/claix-dev-well-known.yml
- group: build
  href: https://artifacts.apis.io/claix-dev/packages/claix-dev-packages.yml
  title: ''
  type: Packages
  url: packages/claix-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/claix-dev/packages/claix-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/claix-dev-packages.yml
- group: design
  href: https://artifacts.apis.io/claix-dev/conformance/claix-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/claix-dev-conformance.yml
- group: design
  href: https://artifacts.apis.io/claix-dev/lifecycle/claix-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/claix-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/claix-dev/components/claix-dev-components.yml
  title: ''
  type: Components
  url: components/claix-dev-components.yml
- group: agent
  href: https://artifacts.apis.io/claix-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/claix-dev/regulatory/claix-dev-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/claix-dev-regulatory-posture.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://www.claix.dev/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.claix.dev/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.claix.dev/privacy
- group: commercial
  href: https://artifacts.apis.io/claix-dev/terms/claix-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/claix-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/claix-dev/privacy/claix-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/claix-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/claix-dev/eligibility/claix-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/claix-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/claix-dev/ai-preferences/claix-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/claix-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/claix-dev/data-license/claix-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/claix-dev-data-license.yml
created: '2026-09-19'
description: 'Claix is a Madrid-based B2B company whose home product, Claix Retrieve, is a controlled data retrieval layer for AI agents: it connects read-only to a customer''s relational database, lets each agent query only the tables and columns its routes allow, and returns typed answers (POST /retrieve/{agent_name}) with every query traced. Claix Guard checks a proposed INSERT, UPDATE or DELETE against active permissions and returns allow, deny or needs_approval without executing it. Both are exposed via REST (OpenAPI 3.0.3), a hosted MCP server and a native A2A agent. The separate, older product Claix Ingest converts PDF, Excel, Word, image and audio documents into schema-validated JSON. Pay-as-you-go in euros, with a BYOK mode.'
finops:
- has_sources: true
  method: derived
  name: Claix Finops
  primary_unit: ''
  service_category: ''
  slug: claix-dev-finops
  template: true
image: https://www.claix.dev/claix-logo.png
json_schemas:
- name: AddSpaceRequest
  property_count: 2
  slug: claix-dev-add-space-request
- name: AddSpaceSuccessResponse
  property_count: 7
  slug: claix-dev-add-space-success-response
- name: AgentRequest
  property_count: 9
  slug: claix-dev-agent-request
- name: AgentSuccessResponse
  property_count: 2
  slug: claix-dev-agent-success-response
- name: AudioJsonRequest
  property_count: 3
  slug: claix-dev-audio-json-request
- name: AudioJsonSuccessResponse
  property_count: 5
  slug: claix-dev-audio-json-success-response
- name: CheckSqlRequest
  property_count: 3
  slug: claix-dev-check-sql-request
- name: CheckSqlSuccessResponse
  property_count: 13
  slug: claix-dev-check-sql-success-response
- name: CreateSchemaRequest
  property_count: 9
  slug: claix-dev-create-schema-request
- name: CreateSchemaResponse
  property_count: 2
  slug: claix-dev-create-schema-response
- name: CreateSpaceSuccessResponse
  property_count: 2
  slug: claix-dev-create-space-success-response
- name: DeleteSchemaRequest
  property_count: 1
  slug: claix-dev-delete-schema-request
- name: DeleteSchemaResponse
  property_count: 3
  slug: claix-dev-delete-schema-response
- name: DocJsonRequest
  property_count: 3
  slug: claix-dev-doc-json-request
- name: DocJsonSuccessResponse
  property_count: 5
  slug: claix-dev-doc-json-success-response
- name: ExcelJsonRequest
  property_count: 3
  slug: claix-dev-excel-json-request
- name: ExcelJsonSuccessResponse
  property_count: 6
  slug: claix-dev-excel-json-success-response
- name: GetDocumentSuccessResponse
  property_count: 6
  slug: claix-dev-get-document-success-response
- name: ImgJsonRequest
  property_count: 3
  slug: claix-dev-img-json-request
- name: ImgJsonSuccessResponse
  property_count: 5
  slug: claix-dev-img-json-success-response
- name: JsonExcelArrayRequest
  property_count: 0
  slug: claix-dev-json-excel-array-request
- name: JsonExcelEnvelopeRequest
  property_count: 3
  slug: claix-dev-json-excel-envelope-request
- name: JsonExcelMultipartRequest
  property_count: 2
  slug: claix-dev-json-excel-multipart-request
- name: JsonExcelSingleObjectRequest
  property_count: 0
  slug: claix-dev-json-excel-single-object-request
- name: MarkdownContentRequest
  property_count: 2
  slug: claix-dev-markdown-content-request
- name: MarkdownFileRequest
  property_count: 2
  slug: claix-dev-markdown-file-request
- name: MarkdownSuccessResponse
  property_count: 5
  slug: claix-dev-markdown-success-response
- name: MultiDocumentRequest
  property_count: 5
  slug: claix-dev-multi-document-request
- name: MultiDocumentSuccessResponse
  property_count: 4
  slug: claix-dev-multi-document-success-response
- name: PdfJsonRequest
  property_count: 3
  slug: claix-dev-pdf-json-request
- name: PdfJsonSuccessResponse
  property_count: 5
  slug: claix-dev-pdf-json-success-response
- name: RemoveDocumentFromSpaceSuccessResponse
  property_count: 7
  slug: claix-dev-remove-document-from-space-success-response
- name: ReplaceDocumentSuccessResponse
  property_count: 8
  slug: claix-dev-replace-document-success-response
- name: RouteRequest
  property_count: 8
  slug: claix-dev-route-request
- name: RouteSuccessResponse
  property_count: 3
  slug: claix-dev-route-success-response
- name: SchemasListResponse
  property_count: 3
  slug: claix-dev-schemas-list-response
- name: SpaceContextRequest
  property_count: 1
  slug: claix-dev-space-context-request
- name: SpaceContextSuccessResponse
  property_count: 3
  slug: claix-dev-space-context-success-response
- name: TxtJsonRequest
  property_count: 3
  slug: claix-dev-txt-json-request
- name: WindowContextRequest
  property_count: 1
  slug: claix-dev-window-context-request
- name: WindowContextSuccessResponse
  property_count: 3
  slug: claix-dev-window-context-success-response
jsonld:
- class_count: 57
  name: Claix Dev Context
  property_count: 90
  slug: claix-dev-context
layout: provider
mcp_servers:
- description: 'Claix ships a hosted, remote MCP server on its own domain. The documented URL is https://claix.dev/mcp; the apex answers 308 to https://www.claix.dev/mcp, which is the URL an MCP client actually ends '
  name: Claix MCP Server
  slug: claix
modified: '2026-12-02'
name: Claix
nav: Providers
network: true
overview: 'Claix publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Documento a JSON API, Espacios de Conocimiento API, Excel a JSON API, and 15 more. Tagged areas include Document Processing, Data Extraction, Document Intelligence, PDF, and Excel.


  The Claix catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Claix''s developer surface includes documentation, API reference, getting-started guide, signup flow, engineering blog, and 35 more developer resources.'
plans:
- name: Claix Plans Pricing
  plan_count: 4
  slug: claix-dev-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Claix Rate Limits
  slug: claix-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Claix API Rules
  rule_count: 69
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 7
  slug: claix-dev-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.59
  coverage:
    artifact_dirs: 45
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 76.9
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 61.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 75.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/claix-dev/claix-dev-2026-10-11T103026.png
security:
- kind: authentication
  name: Claix Authentication
  slug: claix-dev-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Claix Domain Security
  slug: claix-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 7
skills:
- name: Extract with Agent mode reasoning
  slug: claix-dev-agent-mode-extraction
- name: persist-a-document-and-ask-it-questions
  slug: claix-dev-ask-a-persisted-document
- name: create-a-schema-and-extract-a-document
  slug: claix-dev-create-schema-and-extract
- name: export-json-records-to-an-excel-file
  slug: claix-dev-export-json-to-excel
- name: claix-dev-guard-check-sql
  slug: claix-dev-guard-check-sql
- name: group-documents-in-a-knowledge-space-and-query-them-together
  slug: claix-dev-knowledge-space-qa
- name: claix-dev-retrieve-ask-agent
  slug: claix-dev-retrieve-ask-agent
slug: claix-dev
tags:
- Document Processing
- Data Extraction
- Document Intelligence
- PDF
- Excel
- OCR
- Structured Data
- AI Agents
- MCP
- A2A
- Spain
- Company
website: https://www.claix.dev/
---
