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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Normato Agentic Access
  operation_count: 59
  slug: normato-io-agentic-access
  summary_line: 59 operations · 28 acting
api_count: 1
apis:
- description: 'Remote MCP server (JSON-RPC 2.0 over Streamable HTTP) exposing Normato tools with REST parity: CNPJ lookup, Radar KYB dossier, CEP and radius search, Simples and tax reform simulation, laws and PNCP s'
  name: Normato MCP Server
  slug: normato-mcp-server
- baseURL: https://api.normato.io
  baseurl_source: declared
  description: The Account API from Normato, for account.
  name: Normato Account API
  slug: normato-io-account-api
- baseURL: https://api.normato.io
  baseurl_source: declared
  description: The Billing API from Normato, for billing.
  name: Normato Billing API
  slug: normato-io-billing-api
- baseURL: https://api.normato.io
  baseurl_source: declared
  description: The Catalog API from Normato, for catalog.
  name: Normato Catalog API
  slug: normato-io-catalog-api
- baseURL: https://api.normato.io
  baseurl_source: declared
  description: The Econ API from Normato, for econ.
  name: Normato Econ API
  slug: normato-io-econ-api
- baseURL: https://api.normato.io
  baseurl_source: declared
  description: The Fiscal API from Normato, for fiscal.
  name: Normato Fiscal API
  slug: normato-io-fiscal-api
- baseURL: https://api.normato.io
  baseurl_source: declared
  description: The Geo API from Normato, for geo.
  name: Normato Geo API
  slug: normato-io-geo-api
- baseURL: https://api.normato.io
  baseurl_source: declared
  description: The Leis API from Normato, for leis.
  name: Normato Leis API
  slug: normato-io-leis-api
- baseURL: https://api.normato.io
  baseurl_source: declared
  description: The mcp API from Normato, for mcp.
  name: Normato MCP API
  slug: normato-io-mcp-api
- baseURL: https://api.normato.io
  baseurl_source: declared
  description: The Mercado API from Normato, for mercado.
  name: Normato Mercado API
  slug: normato-io-mercado-api
- baseURL: https://api.normato.io
  baseurl_source: declared
  description: The Pj API from Normato, for pj.
  name: Normato Pj API
  slug: normato-io-pj-api
- baseURL: https://api.normato.io
  baseurl_source: declared
  description: The Privacidade API from Normato, for privacidade.
  name: Normato Privacidade API
  slug: normato-io-privacidade-api
- baseURL: https://api.normato.io
  baseurl_source: declared
  description: The Radar API from Normato, for radar.
  name: Normato Radar API
  slug: normato-io-radar-api
- baseURL: https://api.normato.io
  baseurl_source: declared
  description: The Sandbox API from Normato, for sandbox.
  name: Normato Sandbox API
  slug: normato-io-sandbox-api
- baseURL: https://api.normato.io
  baseurl_source: declared
  description: The Support API from Normato, for support.
  name: Normato Support API
  slug: normato-io-support-api
- baseURL: https://api.normato.io
  baseurl_source: declared
  description: The Sync API from Normato, for sync.
  name: Normato Sync API
  slug: normato-io-sync-api
artifact_total: 35
asyncapis:
- description: ''
  name: Normato Io Webhooks
  slug: normato-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/normato-io/agentic-access/normato-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/normato-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/normato-io/rate-limits/normato-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/normato-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/normato-io/plans/normato-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/normato-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/normato-io/rules/normato-io-rules.yml
  title: ''
  type: Spectral
  url: rules/normato-io-rules.yml
- group: design
  href: https://artifacts.apis.io/normato-io/json-ld/normato-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/normato-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/normato-io/vocabulary/normato-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/normato-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/normato-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/normato-io/asyncapi/normato-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/normato-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/normato-io/data-model/normato-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/normato-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/normato-io/conventions/normato-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/normato-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/normato-io/conventions/normato-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/normato-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/normato-io/sandbox/normato-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/normato-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/normato-io/lifecycle/normato-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/normato-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/normato-io/errors/normato-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/normato-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/normato-io/conformance/normato-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/normato-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/normato-io/llms/normato-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/normato-io-llms.txt
- group: build
  href: https://artifacts.apis.io/normato-io/mcp/normato-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/normato-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/normato-io/mcp/normato-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/normato-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/normato-io/hosts/normato-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/normato-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/normato-io/integrations/normato-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/normato-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/normato-io/vendors/normato-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/normato-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://normato.io/status
- group: auth
  href: https://artifacts.apis.io/normato-io/authentication/normato-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/normato-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/normato-io/security/normato-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/normato-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://normato.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.normato.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.normato.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.normato.io/precos
- group: operate
  title: ''
  type: Support
  url: https://www.normato.io/suporte
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.normato.io/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.normato.io/privacidade
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/montinegrocorp
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/montinegrocorp/normato-quickstart
- group: start
  title: ''
  type: GettingStarted
  url: https://www.normato.io/para-agentes-ia
- group: other
  title: ''
  type: Subprocessors
  url: https://www.normato.io/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.normato.io/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.normato.io/privacidade
created: '2026-12-25'
description: 'Normato (Normato by Montinegro, normato.io) is a Brazilian official-data infrastructure platform that exposes public government datasets through a REST API (OpenAPI 3.1) and a remote MCP Streamable HTTP server: the Receita Federal public company register (Ficha PJ by CNPJ, with MEI privacy sanitisation), a Radar KYB dossier that crosses RFB, CGU sanctions and PNCP procurement, Simples Nacional and Tax Reform LC 214/2025 (CBS/IBS/IS) calculation engines, IBGE CNEFE postcode (CEP) lookup, IBGE economic maps, and federal law and sanctions search. Access is prepaid with credits, keys are prefixed live_ for production and sbx_ for a free sandbox.'
image: https://www.normato.io/favicon.svg
json_schemas:
- name: LeisConferirContratoRequestRequest
  property_count: 5
  slug: normato-io-leis-conferir-contrato-request-request
- name: LeisCruzarPerfilRequestRequest
  property_count: 10
  slug: normato-io-leis-cruzar-perfil-request-request
- name: ReformaSimularRequestRequest
  property_count: 16
  slug: normato-io-reforma-simular-request-request
- name: RegisterAccountRequestRequest
  property_count: 6
  slug: normato-io-register-account-request-request
- name: SimplesCalcularRequestRequest
  property_count: 6
  slug: normato-io-simples-calcular-request-request
- name: SupportTicketCreateRequestRequest
  property_count: 6
  slug: normato-io-support-ticket-create-request-request
jsonld:
- class_count: 120
  name: Normato Io Context
  property_count: 291
  slug: normato-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.normato.io over streamable HTTP requiring an API key; 16 tools listed.
  name: Normato MCP Server
  slug: io-normato-normato-mcp
modified: '2026-12-25'
name: Normato
nav: Providers
network: true
overview: 'Normato publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Billing API, Catalog API, and 13 more. Tagged areas include Company, Brazil, Public Data, Company Data, and KYB.


  The Normato catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Normato''s developer surface includes sandbox, authentication, documentation, API reference, pricing, support, getting-started guide, and 30 more developer resources.'
plans:
- name: Normato Plans Pricing
  plan_count: 4
  slug: normato-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 4
  name: Normato Rate Limits
  slug: normato-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Normato API Rules
  rule_count: 50
  severity_counts:
    error: 37
    hint: 0
    info: 5
    warn: 8
  slug: normato-io-rules
score:
  band: strong
  composite: 60.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.48
      facet: regulatory
      mean: 13.3
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.27
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 75.2
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: BR
      standard: lgpd
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Normato Authentication
  slug: normato-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Normato Domain Security
  slug: normato-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: normato-io-cep-geo-lookup
  slug: normato-io-cep-geo-lookup
  url: https://artifacts.apis.io/normato-io/skills/normato-io-cep-geo-lookup.md
- name: normato-io-cnpj-kyb-check
  slug: normato-io-cnpj-kyb-check
  url: https://artifacts.apis.io/normato-io/skills/normato-io-cnpj-kyb-check.md
- name: normato-io-pncp-supplier-check
  slug: normato-io-pncp-supplier-check
  url: https://artifacts.apis.io/normato-io/skills/normato-io-pncp-supplier-check.md
- name: normato-io-tax-reform-simulation
  slug: normato-io-tax-reform-simulation
  url: https://artifacts.apis.io/normato-io/skills/normato-io-tax-reform-simulation.md
slug: normato-io
tags:
- Company
- Brazil
- Public Data
- Company Data
- KYB
- Tax
- Compliance
- Geolocation
- MCP
- Government Data
website: https://normato.io/
---
