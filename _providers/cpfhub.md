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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: CPFHub Agentic Access
  operation_count: 24
  slug: cpfhub-agentic-access
  summary_line: 24 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.cpfhub.io
  baseurl_source: declared
  description: Envio de PDFs para assinatura por e-mail, com níveis Básico e Verificado
  name: CPFHub Assinatura Eletrônica API
  slug: cpfhub-assinatura-eletronica-api
- baseURL: https://api.cpfhub.io
  baseurl_source: declared
  description: Consulta de CNPJ, individual e em lote
  name: CPFHub CNPJ API
  slug: cpfhub-cnpj-api
- baseURL: https://api.cpfhub.io
  baseurl_source: declared
  description: Consulta assíncrona de CPFs em lote
  name: CPFHub Consulta em Lote API
  slug: cpfhub-consulta-em-lote-api
- baseURL: https://api.cpfhub.io
  baseurl_source: declared
  description: Consulta na Receita Federal na hora, com CPF e data de nascimento
  name: CPFHub Consulta em Tempo Real API
  slug: cpfhub-consulta-em-tempo-real-api
- baseURL: https://api.cpfhub.io
  baseurl_source: declared
  description: Consulta Simples de dados cadastrais por CPF
  name: CPFHub CPF API
  slug: cpfhub-cpf-api
- baseURL: https://api.cpfhub.io
  baseurl_source: declared
  description: Saldo de créditos e plano da conta
  name: CPFHub Quota API
  slug: cpfhub-quota-api
- baseURL: https://api.cpfhub.io
  baseurl_source: declared
  description: Links de verificação com selfie, prova de vida e documento
  name: CPFHub Verificação de Identidade API
  slug: cpfhub-verificacao-de-identidade-api
artifact_total: 30
asyncapis:
- description: ''
  name: Cpfhub Webhooks
  slug: cpfhub-webhooks
common:
- group: design
  href: https://artifacts.apis.io/cpfhub/components/cpfhub-components.yml
  title: ''
  type: Components
  url: components/cpfhub-components.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.cpfhub.io/documentacao/inicio
- group: agent
  href: https://artifacts.apis.io/cpfhub/agentic-access/cpfhub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cpfhub-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cpfhub/rate-limits/cpfhub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cpfhub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cpfhub/plans/cpfhub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cpfhub-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cpfhub/rules/cpfhub-rules.yml
  title: ''
  type: Spectral
  url: rules/cpfhub-rules.yml
- group: design
  href: https://artifacts.apis.io/cpfhub/json-ld/cpfhub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cpfhub-context.jsonld
- group: design
  href: https://artifacts.apis.io/cpfhub/vocabulary/cpfhub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cpfhub-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cpfhub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cpfhub/asyncapi/cpfhub-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cpfhub-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cpfhub/data-model/cpfhub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cpfhub-data-model.yml
- group: design
  href: https://artifacts.apis.io/cpfhub/conventions/cpfhub-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cpfhub-conventions.yml
- group: design
  href: https://artifacts.apis.io/cpfhub/conventions/cpfhub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cpfhub-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.cpfhub.io/termos-de-uso
- group: design
  href: https://artifacts.apis.io/cpfhub/lifecycle/cpfhub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cpfhub-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cpfhub/errors/cpfhub-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cpfhub-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cpfhub/errors/cpfhub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cpfhub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cpfhub/conformance/cpfhub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cpfhub-conformance.yml
- group: other
  href: https://artifacts.apis.io/cpfhub/overlays/cpfhub-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cpfhub-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cpfhub/llms/cpfhub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cpfhub-llms.txt
- group: build
  href: https://artifacts.apis.io/cpfhub/mcp/cpfhub-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cpfhub-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cpfhub/mcp/cpfhub-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cpfhub-mcp.yml
- group: other
  href: https://artifacts.apis.io/cpfhub/hosts/cpfhub-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cpfhub-hosts.yml
- group: build
  href: https://artifacts.apis.io/cpfhub/integrations/cpfhub-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cpfhub-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cpfhub/vendors/cpfhub-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cpfhub-vendors.yml
- group: build
  href: https://artifacts.apis.io/cpfhub/packages/cpfhub-packages.yml
  title: ''
  type: Packages
  url: packages/cpfhub-packages.yml
- group: auth
  href: https://artifacts.apis.io/cpfhub/authentication/cpfhub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cpfhub-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.cpfhub.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.cpfhub.io/documentacao/inicio
- group: docs
  title: ''
  type: APIReference
  url: https://www.cpfhub.io/en/documentation/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cpfhub.io/documentacao/introducao
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cpfhub.io/precos
- group: start
  title: ''
  type: SignUp
  url: https://app.cpfhub.io/auth/register
- group: start
  title: ''
  type: Login
  url: https://app.cpfhub.io/auth/login
- group: other
  title: ''
  type: Playground
  url: https://www.cpfhub.io/en/documentation/playground
- group: build
  title: ''
  type: SDKs
  url: https://www.cpfhub.io/documentacao/sdks
- group: operate
  title: ''
  type: FAQ
  url: https://www.cpfhub.io/en/documentation/faq
- group: operate
  title: ''
  type: Support
  url: https://wa.me/551132300861
- group: operate
  title: ''
  type: StatusPage
  url: https://app.cpfhub.io/status
- group: company
  title: ''
  type: Blog
  url: https://www.cpfhub.io/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.cpfhub.io/imprensa
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cpfhub.io/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cpfhub.io/privacidade
- group: auth
  title: ''
  type: Security
  url: https://www.cpfhub.io/seguranca-compliance
- group: auth
  title: ''
  type: Compliance
  url: https://www.cpfhub.io/compliance
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.cpfhub.io/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.cpfhub.io/privacidade
- group: other
  title: ''
  type: DataResidency
  url: https://www.cpfhub.io/privacidade
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.cpfhub.io/privacidade
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cpfhub-io
- group: other
  title: ''
  type: X
  url: https://x.com/cpfhub
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/cpfhub.io/
- group: auth
  href: https://artifacts.apis.io/cpfhub/security/cpfhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cpfhub-domain-security.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: CPFHub.io is a Brazilian identity data platform operated by LIGLU Desenvolvimento de Sistemas Ltda. Its REST API looks up people by CPF and companies by CNPJ, one at a time or in batches, and can confirm a CPF's registration status with Receita Federal in real time. The same API key and credit balance cover identity verification with selfie, liveness and document, and electronic signature of PDFs. A hosted MCP server exposes the lookup, batch and verification tools to AI agents. The free plan includes 50 credits a month without a credit card.
image: https://www.cpfhub.io/og-image.png
json_schemas:
- name: BulkStatusResponse
  property_count: 2
  slug: cpfhub-bulk-status-response
- name: CnpjBulkStatusResponse
  property_count: 2
  slug: cpfhub-cnpj-bulk-status-response
- name: CPFResponse
  property_count: 2
  slug: cpfhub-cpfresponse
- name: KycLinkStatus
  property_count: 10
  slug: cpfhub-kyc-link-status
- name: QuotaResponse
  property_count: 2
  slug: cpfhub-quota-response
- name: RealtimeBulkStatusResponse
  property_count: 2
  slug: cpfhub-realtime-bulk-status-response
- name: RealtimeRequest
  property_count: 2
  slug: cpfhub-realtime-request
- name: RealtimeResponse
  property_count: 2
  slug: cpfhub-realtime-response
- name: SignCreateFields
  property_count: 10
  slug: cpfhub-sign-create-fields
- name: SignDocument
  property_count: 14
  slug: cpfhub-sign-document
jsonld:
- class_count: 42
  name: Cpfhub Context
  property_count: 149
  slug: cpfhub-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.cpfhub.io over streamable HTTP requiring an API key; 9 tools listed.
  name: CPFHub MCP Server
  slug: cpfhub
modified: '2026-12-24'
name: CPFHub
nav: Providers
network: true
overview: 'CPFHub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Assinatura Eletrônica API, CNPJ API, Consulta em Lote API, and 4 more. Tagged areas include Identity Verification, CPF, CNPJ, Brazil, and KYC.


  The CPFHub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CPFHub''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, FAQ, and 47 more developer resources.'
plans:
- name: CPFHub Plans Pricing
  plan_count: 6
  slug: cpfhub-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: CPFHub Rate Limits
  slug: cpfhub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: CPFHub API Rules
  rule_count: 75
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 8
  slug: cpfhub-rules
score:
  band: exemplar
  composite: 72.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.9
      facet: regulatory
      mean: 15.1
      score: 41.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.9
  coverage:
    artifact_dirs: 34
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 67.1
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 84.7
    developer_ergonomics: 71.5
    discoverability: 76.7
    operational_transparency: 66.7
  previous_composite: 5.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: BR
      standard: lgpd
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cpfhub/cpfhub-2026-06-20T175156.png
security:
- kind: authentication
  name: CPFHub Authentication
  slug: cpfhub-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CPFHub Domain Security
  slug: cpfhub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: lookup-cpf-and-cnpj
  slug: cpfhub-lookup-cpf-and-cnpj
  url: https://artifacts.apis.io/cpfhub/skills/cpfhub-lookup-cpf-and-cnpj.md
- name: run-bulk-lookup
  slug: cpfhub-run-bulk-lookup
  url: https://artifacts.apis.io/cpfhub/skills/cpfhub-run-bulk-lookup.md
- name: send-document-for-signature
  slug: cpfhub-send-document-for-signature
  url: https://artifacts.apis.io/cpfhub/skills/cpfhub-send-document-for-signature.md
- name: verify-identity
  slug: cpfhub-verify-identity
  url: https://artifacts.apis.io/cpfhub/skills/cpfhub-verify-identity.md
slug: cpfhub
tags:
- Identity Verification
- CPF
- CNPJ
- Brazil
- KYC
- Fraud Prevention
- E-Signature
- Age Verification
- DATA LOOKUP
- MCP
- Public APIs
website: https://www.cpfhub.io
---
