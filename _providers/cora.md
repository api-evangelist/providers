---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Cora Agentic Access
  operation_count: 20
  slug: cora-agentic-access
  summary_line: 20 operations · 9 acting
api_count: 16
apis:
- description: 'Cora''s transactional banking API for Direct Integration: registered boleto and carnê (installment) issuance, Pix QR codes, account data, balance and statement queries, payment and transfer initiation '
  name: Cora API
  slug: cora-api
- baseURL: https://matls-clients.api.cora.com.br
  baseurl_source: declared
  description: The Balance API from Cora — 1 operation(s) for balance.
  name: Cora Balance API
  phrasing_intents:
  - id: saldo-de-conta
    intent: Visualize o saldo da conta
    question: Qual é o saldo da minha conta?
  phrasing_ops: 1
  slug: cora-balance-api
- baseURL: https://matls-clients.api.cora.com.br
  baseurl_source: declared
  conformant_ops: 1
  description: The Banks API from Cora — 1 operation(s) for banks.
  name: Cora Banks API
  phrasing_intents:
  - id: lista-de-bancos
    intent: List banks for transfers
    question: Which banks can I send transfers to?
  phrasing_ops: 1
  slug: cora-banks-api
- baseURL: https://matls-clients.api.cora.com.br
  baseurl_source: declared
  description: The Boletos V2 API from Cora — 3 operation(s) for boletos v2.
  name: Cora Boletos V2 API
  phrasing_intents:
  - id: consultar-boletos-v2
    intent: List boleto records
    question: Which boleto records have been generated in a date range?
  - id: emissão-de-boleto-registrado-v2
    intent: Issue a registered boleto
    question: How do I generate a registered boleto for a customer?
  - id: qr-code-pix-v2
    intent: Generate a Pix QR code
    question: Can I generate a Pix QR code for a customer instead of a boleto?
  - id: consultar-detalhes-de-um-boleto-v2
    intent: Get a boleto's details
    question: What are the details of a specific boleto?
  - id: cancelamento-de-boleto-v2
    intent: Cancel an unpaid boleto
    question: How do I cancel a boleto that hasn't been paid yet?
  phrasing_ops: 5
  slug: cora-boletos-v2-api
- baseURL: https://matls-clients.api.cora.com.br
  baseurl_source: declared
  description: The Businesses API from Cora — 3 operation(s) for businesses.
  name: Cora Businesses API
  phrasing_intents:
  - id: disponibilidade-da-nota-fiscal-por-cliente
    intent: Check if a client can issue a service invoice
    question: Is a service invoice available for a given client?
  - id: consulta-de-cnae
    intent: List a client's CNAE codes
    question: What primary and secondary CNAE codes does a client have?
  - id: consulta-de-codigo-de-servico
    intent: List a client's service codes
    question: Which service codes are registered for a client?
  phrasing_ops: 3
  slug: cora-businesses-api
- baseURL: https://matls-clients.api.cora.com.br
  baseurl_source: declared
  description: The Credentials API from Cora — 1 operation(s) for credentials.
  name: Cora Credentials API
  phrasing_intents:
  - id: upload-certificado-a1-e-credenciais-nfse
    intent: Upload A1 certificate and NFSe credentials
    question: How do I register my digital certificate and credentials with the city hall for NFSe?
  phrasing_ops: 1
  slug: cora-credentials-api
- baseURL: https://matls-clients.api.cora.com.br
  baseurl_source: declared
  description: The Dados De Conta API from Cora — 1 operation(s) for dados de conta.
  name: Cora Dados De Conta API
  phrasing_intents:
  - id: dados-de-conta
    intent: View the account data
    question: What account data does the API return?
  phrasing_ops: 1
  slug: cora-dados-de-conta-api
- baseURL: https://matls-clients.api.cora.com.br
  baseurl_source: declared
  description: The Initiate API from Cora — 1 operation(s) for initiate.
  name: Cora Initiate API
  phrasing_intents:
  - id: cancelamento-de-pagamento
    intent: Cancel a payment initiation
    question: How do I cancel a payment I started through the API?
  phrasing_ops: 1
  slug: cora-initiate-api
- baseURL: https://matls-clients.api.cora.com.br
  baseurl_source: declared
  description: The Issuer API from Cora — 1 operation(s) for issuer.
  name: Cora Issuer API
  phrasing_intents:
  - id: cadastro-do-emissor-de-nota-fiscal
    intent: Register a service invoice issuer
    question: How do I register my company to issue service invoices?
  phrasing_ops: 1
  slug: cora-issuer-api
- baseURL: https://matls-clients.api.cora.com.br
  baseurl_source: declared
  description: The Notifications API from Cora — 1 operation(s) for notifications.
  name: Cora Notifications API
  phrasing_intents:
  - id: cancelamento-de-boleto-copy
    intent: Cancel a boleto's scheduled notifications
    question: How do I stop the reminder notifications for a boleto?
  phrasing_ops: 1
  slug: cora-notifications-api
- baseURL: https://matls-clients.api.cora.com.br
  baseurl_source: declared
  description: The Pagamento De Impostos API from Cora — 1 operation(s) for pagamento de impostos.
  name: Cora Pagamento De Impostos API
  phrasing_intents:
  - id: lista-de-pagamentos
    intent: List tax payments
    question: Which tax payments have I made through the API?
  phrasing_ops: 1
  slug: cora-pagamento-de-impostos-api
- baseURL: https://matls-clients.api.cora.com.br
  baseurl_source: declared
  description: The Pay API from Cora — 1 operation(s) for pay.
  name: Cora Pay API
  phrasing_intents:
  - id: pagar-boleto-em-stage
    intent: Pay a boleto or QR code in stage
    question: Can I pay a boleto or QR code in the stage environment?
  phrasing_ops: 1
  slug: cora-pay-api
- baseURL: https://matls-clients.api.cora.com.br
  baseurl_source: declared
  description: The Service Receipt API from Cora — 1 operation(s) for service receipt.
  name: Cora Service Receipt API
  phrasing_intents:
  - id: cancelamento-de-nfse
    intent: Cancel an issued service invoice
    question: How do I cancel a service invoice that was already issued?
  phrasing_ops: 1
  slug: cora-service-receipt-api
- baseURL: https://matls-clients.api.cora.com.br
  baseurl_source: declared
  description: The Statement API from Cora — 1 operation(s) for statement.
  name: Cora Statement API
  phrasing_intents:
  - id: consulta-de-extrato
    intent: Get a statement of credits and debits
    question: How do I see my account's transaction history?
  phrasing_ops: 1
  slug: cora-statement-api
artifact_total: 23
asyncapis:
- description: ''
  name: Cora Webhooks
  slug: cora-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cora/overlays/cora-balance-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cora-balance-api-phrasing-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/cora/finops/cora-finops.yml
  title: ''
  type: FinOps
  url: finops/cora-finops.yml
- group: design
  href: https://artifacts.apis.io/cora/vocabulary/cora-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cora-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cora/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/cora/capabilities/cora-capability-edges.yml
  title: Cora Business Capability Map
  type: CapabilityMap
  url: capabilities/cora-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/cora/plans/cora-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cora-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cora/agentic-access/cora-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cora-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cora/rules/cora-rules.yml
  title: ''
  type: Spectral
  url: rules/cora-rules.yml
- group: design
  href: https://artifacts.apis.io/cora/errors/cora-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cora-problem-types.yml
- group: other
  href: https://artifacts.apis.io/cora/hosts/cora-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cora-hosts.yml
- group: build
  href: https://artifacts.apis.io/cora/integrations/cora-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cora-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cora/vendors/cora-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cora-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.cora.com.br/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cora.com.br/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.cora.com.br/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.cora.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cora.com.br/docs/instrucoes-iniciais
- group: docs
  title: ''
  type: APIReference
  url: https://developers.cora.com.br/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.cora.com.br/docs/instrucoes-iniciais
- group: auth
  href: https://artifacts.apis.io/cora/authentication/cora-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cora-authentication.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.cora.com.br/changelog/welcome-to-cora-api
- group: company
  title: ''
  type: Blog
  url: https://www.cora.com.br/blog/
- group: operate
  title: ''
  type: Support
  url: https://meajuda.cora.com.br/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cora.com.br/integracoes/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cora.com.br/termos-e-condicoes-de-apis/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/corabank/cora-s-public-workspace/documentation/ppi1okk/api-cora
- group: agent
  href: https://artifacts.apis.io/cora/llms/cora-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cora-llms.txt
- group: start
  href: https://artifacts.apis.io/cora/sandbox/cora-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cora-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cora/conventions/cora-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cora-conventions.yml
- group: design
  href: https://artifacts.apis.io/cora/conventions/cora-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cora-conventions.yml
- group: design
  href: https://artifacts.apis.io/cora/asyncapi/cora-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cora-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cora/lifecycle/cora-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cora-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cora/changelog/cora-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cora-changelog.yml
- group: design
  href: https://artifacts.apis.io/cora/conformance/cora-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cora-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cora/security/cora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cora-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cora/terms/cora-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cora-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cora/eligibility/cora-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cora-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cora/data-license/cora-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cora-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: Developer portal provides HTML docs but no OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL files were found.
  evidence:
  - status: 200
    url: https://developers.cora.com.br/reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Cora is a Brazilian digital bank (conta PJ) for small and medium businesses, offering fee-free business checking, Pix, boletos, transfers, payment initiation and financial management. Its developer platform exposes REST APIs for registered boleto and carnê issuance, Pix QR code generation, account data, balance and statement queries, payment and transfer initiation (including DARF and GPS tax payments), webhook notifications, and municipal service invoice (NFS-e) issuance. Cora offers two integration modalities — Direct Integration (mutual-TLS certificate plus OAuth2 client-credentials) and Cora Partnership — with a Stage sandbox for testing. Backed by QED Investors and Ribbit Capital.
finops:
- has_sources: true
  method: derived
  name: Cora Finops
  primary_unit: por transação compensada
  service_category: ''
  slug: cora-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cora.png
layout: provider
modified: '2026-10-06'
name: Cora
nav: Providers
network: true
overview: 'Cora publishes 16 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Balance API, Banks API, Boletos V2 API, and 11 more. Tagged areas include Company, Banking, Brazil, Payments, and Pix.


  The Cora catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cora''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, engineering blog, support, and 31 more developer resources.'
plans:
- name: Cora Plans Pricing
  plan_count: 5
  slug: cora-plans-pricing
- name: Cora Price Estimates
  plan_count: 0
  slug: cora-price-estimates
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Cora API Rules
  rule_count: 44
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 6
  slug: cora-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 20.4
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.79
  coverage:
    artifact_dirs: 41
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 63.6
    developer_ergonomics: 62.2
    discoverability: 80.4
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 53.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cora/cora-2026-07-25T210413.png
security:
- kind: authentication
  name: Cora Authentication
  slug: cora-authentication
  summary_line: oauth2/mutualTLS · 2 schemes
- kind: domain-security
  name: Cora Domain Security
  slug: cora-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: cora-issue-and-manage-boleto-v2
  slug: cora-issue-and-manage-boleto-v2
  url: https://artifacts.apis.io/cora/skills/cora-issue-and-manage-boleto-v2.md
slug: cora
tags:
- Company
- Banking
- Brazil
- Payments
- Pix
- Boleto
- Invoicing
- Small Business
- Fintech
- Banking as a Service
website: https://www.cora.com.br/
---
