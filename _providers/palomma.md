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
  - sandbox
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Palomma Agentic Access
  operation_count: 4
  slug: palomma-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 2
apis:
- baseURL: https://api.palomma.com/v1
  baseurl_source: declared
  description: Crear, obtener y listar facturas.
  name: Palomma Facturas API
  slug: palomma-facturas-api
- baseURL: https://api.palomma.com/v1
  baseurl_source: declared
  description: Create, retrieve, and list invoices.
  name: Palomma Invoices API
  slug: palomma-invoices-api
- baseURL: https://api.palomma.com/v1
  baseurl_source: declared
  description: Obtener liquidaciones por fecha y ciclo.
  name: Palomma Liquidaciones API
  slug: palomma-liquidaciones-api
- baseURL: https://api.palomma.com/v1
  baseurl_source: declared
  description: Retrieve settlements by date and cycle.
  name: Palomma Settlements API
  slug: palomma-settlements-api
artifact_total: 19
asyncapis:
- description: ''
  name: Palomma Webhooks
  slug: palomma-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/palomma/agentic-access/palomma-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/palomma-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/palomma/rules/palomma-rules.yml
  title: ''
  type: Spectral
  url: rules/palomma-rules.yml
- group: design
  href: https://artifacts.apis.io/palomma/json-ld/palomma-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/palomma-context.jsonld
- group: design
  href: https://artifacts.apis.io/palomma/vocabulary/palomma-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/palomma-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/palomma/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/palomma/asyncapi/palomma-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/palomma-webhooks.yml
- group: design
  href: https://artifacts.apis.io/palomma/data-model/palomma-data-model.yml
  title: ''
  type: DataModel
  url: data-model/palomma-data-model.yml
- group: design
  href: https://artifacts.apis.io/palomma/conventions/palomma-conventions.yml
  title: ''
  type: Conventions
  url: conventions/palomma-conventions.yml
- group: start
  href: https://artifacts.apis.io/palomma/sandbox/palomma-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/palomma-sandbox.yml
- group: design
  href: https://artifacts.apis.io/palomma/lifecycle/palomma-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/palomma-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/palomma/errors/palomma-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/palomma-problem-types.yml
- group: design
  href: https://artifacts.apis.io/palomma/conformance/palomma-conformance.yml
  title: ''
  type: Conformance
  url: conformance/palomma-conformance.yml
- group: agent
  href: https://artifacts.apis.io/palomma/llms/palomma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/palomma-llms.txt
- group: other
  href: https://artifacts.apis.io/palomma/a2a/palomma-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/palomma-a2a.yml
- group: build
  href: https://artifacts.apis.io/palomma/mcp/palomma-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/palomma-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/palomma/mcp/palomma-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/palomma-mcp.yml
- group: agent
  href: https://artifacts.apis.io/palomma/well-known/palomma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/palomma-well-known.yml
- group: other
  href: https://artifacts.apis.io/palomma/hosts/palomma-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/palomma-hosts.yml
- group: other
  href: https://artifacts.apis.io/palomma/vendors/palomma-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/palomma-vendors.yml
- group: auth
  href: https://artifacts.apis.io/palomma/authentication/palomma-authentication.yml
  title: ''
  type: Authentication
  url: authentication/palomma-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://palomma.com/
- group: auth
  href: https://artifacts.apis.io/palomma/security/palomma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/palomma-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.palomma.com/es/introduction/about
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.palomma.com/es/introduction/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.palomma.com/api-reference/facturas/listar-facturas
- group: company
  title: ''
  type: Blog
  url: https://palomma.com/blog
- group: operate
  title: ''
  type: Support
  url: https://palomma.com/soporte
- group: commercial
  title: ''
  type: TermsOfService
  url: https://palomma.com/legal/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://palomma.com/legal/privacidad
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/palomma/
- group: start
  title: ''
  type: Portal
  url: https://portal.palomma.com/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://palomma.com/legal/privacidad
created: '2026-12-23'
description: 'Palomma (Palomma S.A.S., Medellin, Colombia) builds AI and financial services for the real-estate sector in Latin America: Palomma Pay for rent collection, disbursement and treasury, Palomma AI agents for property managers, Palomma Plus rewards, and Palomma Protect rent guarantees. Its Palomma Rentals API lets merchants create rent payment invoices that return a hosted payment URL, list and retrieve invoices, and read settlement summaries per date and cycle, with webhooks on final invoice and settlement states.'
image: https://palomma.com/favicon.ico
json_schemas:
- name: CreateInvoiceRequest
  property_count: 8
  slug: palomma-create-invoice-request
- name: Invoice
  property_count: 18
  slug: palomma-invoice
- name: ListInvoicesResponse
  property_count: 3
  slug: palomma-list-invoices-response
- name: Settlement
  property_count: 10
  slug: palomma-settlement
jsonld:
- class_count: 5
  name: Palomma Context
  property_count: 32
  slug: palomma-context
layout: provider
mcp_servers:
- description: Palomma's documentation site (Mintlify-hosted docs.palomma.com) serves a remote MCP server that searches and retrieves Palomma docs content. It is a docs-search server, not a server that invokes the P
  name: Palomma MCP
  slug: palomma-mcp
modified: '2026-12-23'
name: Palomma
nav: Providers
network: true
overview: 'Palomma publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Facturas API, Invoices API, Liquidaciones API, and 1 more. Tagged areas include Company, Payments, Real Estate, Rent Collection, and Invoices.


  The Palomma catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Palomma''s developer surface includes sandbox, authentication, documentation, getting-started guide, API reference, engineering blog, support, and 25 more developer resources.'
plans:
- name: Palomma Plans Pricing
  plan_count: 0
  slug: palomma-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Palomma Rate Limits
  slug: palomma-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Palomma API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: palomma-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.31
  coverage:
    artifact_dirs: 28
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 7.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Palomma Authentication
  slug: palomma-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Palomma Domain Security
  slug: palomma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: collect-rent-invoice
  slug: palomma-collect-rent-invoice
  url: https://artifacts.apis.io/palomma/skills/palomma-collect-rent-invoice.md
- name: reconcile-settlements
  slug: palomma-reconcile-settlements
  url: https://artifacts.apis.io/palomma/skills/palomma-reconcile-settlements.md
slug: palomma
tags:
- Company
- Payments
- Real Estate
- Rent Collection
- Invoices
- Settlement
- Colombia
- Fintech
- Webhook
website: https://palomma.com/
---
