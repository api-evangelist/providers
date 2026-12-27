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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 0
  name: Fiscalbase Agentic Access
  operation_count: 106
  slug: fiscalbase-io-agentic-access
  summary_line: 106 operations · 50 acting
api_count: 1
apis:
- description: Hosted remote MCP server that lets Claude, Cursor and other AI agents look up taxpayers, search, preview, issue and correct SRI documents and call the rest of the Fiscalbase API as the person who auth
  name: Fiscalbase MCP Server
  slug: fiscalbase-mcp-server
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: 'Who is calling: the key''s environment and permission, its organization and the business it acts for, with what its plan covers and how much of the month is used.'
  name: Fiscalbase Account API
  slug: fiscalbase-io-account-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: The Anexo Transaccional Simplificado of a period, built from what your business issued and received, for you to upload at the SRI.
  name: Fiscalbase ATS API
  slug: fiscalbase-io-ats-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: Your business's establishments, each with its name, its address and its own trade name or the business's. Read your RUC and issuing status at `GET /v1/me`.
  name: Fiscalbase Business API
  slug: fiscalbase-io-business-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: 'What your invoices are still owed: an invoice with a payment term, or issued with `collect_later`, carries a `receivable`, and each collection you record lowers its balance.'
  name: Fiscalbase Collections API
  slug: fiscalbase-io-collections-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: 'The people and companies your business deals with: they are added on their own when a document names them, or saved before.'
  name: Fiscalbase Contacts API
  slug: fiscalbase-io-contacts-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: Returns, discounts and partial cancellations of an invoice.
  name: Fiscalbase Credit notes API
  slug: fiscalbase-io-credit-notes-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: 'Charges added to an invoice: interest, expenses.'
  name: Fiscalbase Debit notes API
  slug: fiscalbase-io-debit-notes-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: The transport of goods.
  name: Fiscalbase Delivery notes API
  slug: fiscalbase-io-delivery-notes-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: 'All six types together: one list, each document''s files, timeline and actions. New requests at the monthly quota are refused without recording a sale. Issuing, previewing and resubmitting are per type'
  name: Fiscalbase Documents API
  slug: fiscalbase-io-documents-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: 'Documents not issued yet: a type''s body, complete or not, to finish in the console or here and issue later.'
  name: Fiscalbase Drafts API
  slug: fiscalbase-io-drafts-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: Your history of authorized documents, brought over from another system.
  name: Fiscalbase Imports API
  slug: fiscalbase-io-imports-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: What each establishment holds of the products that track their stock, moved by every sale, return and annulment, and by what you count and adjust, each change traced in its movements.
  name: Fiscalbase Inventory API
  slug: fiscalbase-io-inventory-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: Sales to your customers.
  name: Fiscalbase Invoices API
  slug: fiscalbase-io-invoices-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: 'Where your documents are numbered: every emission point of an establishment, its series by document type, and the numbers missing.'
  name: Fiscalbase Numbering API
  slug: fiscalbase-io-numbering-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: 'What you sell, kept on purpose: each product''s price, barcode, codes, taxes and photo, so a sale copies them into its line.'
  name: Fiscalbase Products API
  slug: fiscalbase-io-products-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: Purchases from someone who cannot issue you an invoice.
  name: Fiscalbase Purchase settlements API
  slug: fiscalbase-io-purchase-settlements-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: 'Quotes for a customer, with no tax validity: numbered by your business, emailed as a PDF, and turned into an invoice once accepted.'
  name: Fiscalbase Quotes API
  slug: fiscalbase-io-quotes-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: The documents addressed to your business, brought in by uploading their XML or the SRI's report.
  name: Fiscalbase Received documents API
  slug: fiscalbase-io-received-documents-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: 'What the SRI publishes: a taxpayer by their RUC or `cedula` number, and its code tables, with what each code means and, for its messages, what to do.'
  name: Fiscalbase Reference data API
  slug: fiscalbase-io-reference-data-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: Notifications of what happens to your documents, imports, received documents and series, with a log of each delivery; and the same events on a stream your key holds open, for a system that can't recei
  name: Fiscalbase Webhooks and events API
  slug: fiscalbase-io-webhooks-and-events-api
- baseURL: https://api.fiscalbase.io
  baseurl_source: declared
  description: What you withhold from your suppliers when you pay them.
  name: Fiscalbase Withholdings API
  slug: fiscalbase-io-withholdings-api
artifact_total: 43
asyncapis:
- description: ''
  name: Fiscalbase Io Webhooks
  slug: fiscalbase-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/fiscalbase-io/agentic-access/fiscalbase-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fiscalbase-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fiscalbase-io/rate-limits/fiscalbase-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fiscalbase-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fiscalbase-io/plans/fiscalbase-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fiscalbase-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fiscalbase-io/rules/fiscalbase-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fiscalbase-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fiscalbase-io/json-ld/fiscalbase-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fiscalbase-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fiscalbase-io/vocabulary/fiscalbase-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fiscalbase-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fiscalbase-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fiscalbase-io/asyncapi/fiscalbase-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fiscalbase-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fiscalbase-io/data-model/fiscalbase-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fiscalbase-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/fiscalbase-io/conventions/fiscalbase-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fiscalbase-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fiscalbase-io/conventions/fiscalbase-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fiscalbase-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fiscalbase-io/scopes/fiscalbase-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fiscalbase-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/fiscalbase-io/lifecycle/fiscalbase-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fiscalbase-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fiscalbase-io/errors/fiscalbase-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fiscalbase-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/fiscalbase-io/errors/fiscalbase-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fiscalbase-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fiscalbase-io/conformance/fiscalbase-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fiscalbase-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/fiscalbase-io/overlays/fiscalbase-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fiscalbase-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fiscalbase-io/llms/fiscalbase-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fiscalbase-io-llms.txt
- group: build
  href: https://artifacts.apis.io/fiscalbase-io/mcp/fiscalbase-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fiscalbase-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fiscalbase-io/mcp/fiscalbase-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fiscalbase-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fiscalbase-io/well-known/fiscalbase-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fiscalbase-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fiscalbase-io/hosts/fiscalbase-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fiscalbase-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fiscalbase-io/integrations/fiscalbase-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fiscalbase-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fiscalbase-io/vendors/fiscalbase-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fiscalbase-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/fiscalbase-io/packages/fiscalbase-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fiscalbase-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fiscalbase-io/packages/fiscalbase-io-packages.yml
  title: ''
  type: Packages
  url: packages/fiscalbase-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/fiscalbase-io/authentication/fiscalbase-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fiscalbase-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fiscalbase-io/security/fiscalbase-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiscalbase-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fiscalbase.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fiscalbase.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fiscalbase.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fiscalbase.io/reference/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://fiscalbase.io/precios
- group: start
  title: ''
  type: SignUp
  url: https://platform.fiscalbase.io/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fiscalbase.io/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fiscalbase.io/privacidad
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fiscalbase
- group: design
  title: ''
  type: Webhooks
  url: https://fiscalbase.io/webhooks-sri
- group: company
  title: ''
  type: About
  url: https://fiscalbase.io/acerca-de-fiscalbase
- group: start
  title: ''
  type: Console
  url: https://platform.fiscalbase.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fiscalbase.io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fiscalbase.io/privacidad
- group: other
  title: ''
  type: Subprocessors
  url: https://fiscalbase.io/privacidad
- group: operate
  title: ''
  type: IncidentNotification
  url: https://fiscalbase.io/privacidad
- group: other
  title: ''
  type: ExitAssistance
  url: https://fiscalbase.io/privacidad
created: '2026-12-24'
description: Fiscalbase is an electronic invoicing, point-of-sale, inventory and API platform for small businesses and developers in Ecuador, based in Quito and registered with the SRI (Servicio de Rentas Internas) as an electronic invoicing systems provider. Its REST API issues and tracks the six SRI electronic documents (factura, nota de crédito, nota de débito, comprobante de retención, guía de remisión and liquidación de compra), looks up taxpayers by RUC or cédula, manages received documents, ATS, collections, quotes, catalog, inventory and contacts, and delivers signed Standard Webhooks and an SSE event stream. A free Sandbox with a simulated SRI, official SDKs for TypeScript, Python, Go and Rust, and a hosted remote MCP server for AI agents round out the developer surface.
image: https://fiscalbase.io/og.png
json_schemas:
- name: CreateInvoice
  property_count: 23
  slug: fiscalbase-io-create-invoice
- name: CreatePurchaseSettlement
  property_count: 13
  slug: fiscalbase-io-create-purchase-settlement
- name: CreateWithholding
  property_count: 12
  slug: fiscalbase-io-create-withholding
- name: ResubmitInvoice
  property_count: 21
  slug: fiscalbase-io-resubmit-invoice
- name: ResubmitWithholding
  property_count: 10
  slug: fiscalbase-io-resubmit-withholding
- name: WithholdingSuggestion
  property_count: 9
  slug: fiscalbase-io-withholding-suggestion
jsonld:
- class_count: 120
  name: Fiscalbase Io Context
  property_count: 308
  slug: fiscalbase-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fiscalbase.io requiring OAuth; 13 tools listed.
  name: Fiscalbase MCP server
  slug: fiscalbase
modified: '2026-12-24'
name: Fiscalbase
nav: Providers
network: true
overview: 'Fiscalbase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Account API, ATS API, Business API, and 19 more. Tagged areas include Company, E-Invoicing, Tax Compliance, Ecuador, and SRI.


  The Fiscalbase catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fiscalbase''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, developer console, and 38 more developer resources.'
plans:
- name: Fiscalbase Plans Pricing
  plan_count: 4
  slug: fiscalbase-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 7
  name: Fiscalbase Rate Limits
  slug: fiscalbase-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Fiscalbase API Rules
  rule_count: 63
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 10
  slug: fiscalbase-io-rules
scopes:
- name: Fiscalbase Scopes
  scope_count: 3
  slug: fiscalbase-io-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 69.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.32
      facet: regulatory
      mean: 15.1
      score: 43.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 62.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.75
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 86.4
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Fiscalbase Authentication
  slug: fiscalbase-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Fiscalbase Domain Security
  slug: fiscalbase-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: fiscalbase-io-annul-or-credit-an-invoice
  slug: fiscalbase-io-annul-or-credit-an-invoice
  url: https://artifacts.apis.io/fiscalbase-io/skills/fiscalbase-io-annul-or-credit-an-invoice.md
- name: fiscalbase-io-correct-returned-document
  slug: fiscalbase-io-correct-returned-document
  url: https://artifacts.apis.io/fiscalbase-io/skills/fiscalbase-io-correct-returned-document.md
- name: fiscalbase-io-issue-sri-invoice
  slug: fiscalbase-io-issue-sri-invoice
  url: https://artifacts.apis.io/fiscalbase-io/skills/fiscalbase-io-issue-sri-invoice.md
- name: fiscalbase-io-receive-webhooks
  slug: fiscalbase-io-receive-webhooks
  url: https://artifacts.apis.io/fiscalbase-io/skills/fiscalbase-io-receive-webhooks.md
- name: fiscalbase-io-track-receivables
  slug: fiscalbase-io-track-receivables
  url: https://artifacts.apis.io/fiscalbase-io/skills/fiscalbase-io-track-receivables.md
slug: fiscalbase-io
tags:
- Company
- E-Invoicing
- Tax Compliance
- Ecuador
- SRI
- Point-of-Sale
- Inventory
- Webhook
- MCP
- Fintech
website: https://fiscalbase.io/
---
