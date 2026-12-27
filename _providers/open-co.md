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
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 143
  human_in_the_loop: 3
  name: Open Co Agentic Access
  operation_count: 223
  slug: open-co-agentic-access
  summary_line: 223 operations · 143 acting · 3 human-in-the-loop
api_count: 6
apis:
- description: BNPL loan application and related services as documented in Open Co's API reference.
  name: Open Co API
  slug: open-co-api
- baseURL: https://api-bnpl.production.geru.com.br
  baseurl_source: declared
  description: 'Ciclo de vida da aplicação de crédito — desde a criação, seleção de oferta, assinatura com OTP, aprovação antifraude até o desembolso. Veja também: [Quick Start](https://api-docs.open-co.com/docs/quic'
  name: Open Co Application API
  slug: open-co-application-api
- baseURL: https://staging-api.bizcap.com.br/external-api/
  baseurl_source: spec
  description: The AugmentedLoanInformation API from Open Co, for augmentedloaninformation.
  name: Open Co Augmented Loan Information API
  slug: open-co-augmentedloaninformation-api
- baseURL: http://localhost:5183/
  baseurl_source: spec
  description: The Auth API from Open Co, for auth.
  name: Open Co Auth API
  slug: open-co-auth-api
- baseURL: https://api-bnpl.production.geru.com.br
  baseurl_source: declared
  description: Obtenha tokens de acesso para autenticação na API. Todos os endpoints protegidos exigem um token Bearer válido obtido no endpoint de login. Os tokens possuem tempo de vida limitado e podem ser renovad
  name: Open Co Authentication API
  slug: open-co-authentication-api
- baseURL: https://api.gerupay.com.br
  baseurl_source: declared
  description: Operations related to transaction cancellation
  name: Open Co Cancellation API
  slug: open-co-cancellation-api
- baseURL: https://api-bnpl.production.geru.com.br
  baseurl_source: declared
  description: Cobrança de empréstimos BNPL — faturas, planos de pagamento, cobranças e saldo devedor. > **Fatura vs Plano de Pagamento:** Um Plano de Pagamento acompanha o reembolso de um *único empréstimo*. Uma Fa
  name: Open Co Collection API
  slug: open-co-collection-api
- baseURL: https://staging-api.bizcap.com.br/external-api/
  baseurl_source: spec
  description: The CollectionBar API from Open Co, for collectionbar.
  name: Open Co Collection Bar API
  slug: open-co-collectionbar-api
- baseURL: https://staging-api.bizcap.com.br/external-api/
  baseurl_source: spec
  description: The Company API from Open Co, for company.
  name: Open Co Company API
  slug: open-co-company-api
- baseURL: http://localhost:5183/
  baseurl_source: spec
  description: The CreditOperations API from Open Co, for creditoperations.
  name: Open Co Credit Operations API
  slug: open-co-creditoperations-api
- baseURL: http://localhost:5183/
  baseurl_source: spec
  description: The CreditSimulations API from Open Co, for creditsimulations.
  name: Open Co Credit Simulations API
  slug: open-co-creditsimulations-api
- baseURL: http://localhost:5183/
  baseurl_source: spec
  description: The Documents API from Open Co, for documents.
  name: Open Co Documents API
  slug: open-co-documents-api
- baseURL: http://localhost:5183/
  baseurl_source: spec
  description: The EscrowAccounts API from Open Co, for escrowaccounts.
  name: Open Co Escrow Accounts API
  slug: open-co-escrowaccounts-api
- baseURL: https://api-bnpl.production.geru.com.br
  baseurl_source: declared
  description: Listagem e gerenciamento de empréstimos. Um Empréstimo é uma aplicação com status FUNDED — uma compra BNPL aprovada e desembolsada. Cada empréstimo inclui um plano de pagamento aninhado com detalhes d
  name: Open Co Loan API
  slug: open-co-loan-api
- baseURL: https://staging-api.bizcap.com.br/external-api/
  baseurl_source: spec
  description: The LoanApplication API from Open Co, for loanapplication.
  name: Open Co Loan Application API
  slug: open-co-loanapplication-api
- baseURL: https://staging-api.bizcap.com.br/external-api/
  baseurl_source: spec
  description: The LoanInformation API from Open Co, for loaninformation.
  name: Open Co Loan Information API
  slug: open-co-loaninformation-api
- baseURL: https://api.gerupay.com.br
  baseurl_source: declared
  description: Operations for checking order status
  name: Open Co Order Status API
  slug: open-co-order-status-api
- baseURL: https://staging-api.bizcap.com.br/external-api/
  baseurl_source: spec
  description: The PaymentPlan API from Open Co, for paymentplan.
  name: Open Co Payment Plan API
  slug: open-co-paymentplan-api
- baseURL: https://api-bnpl.production.geru.com.br
  baseurl_source: declared
  description: The Person API from Open Co, for person.
  name: Open Co Person API
  slug: open-co-person-api
- baseURL: https://api-bnpl.production.geru.com.br
  baseurl_source: declared
  description: Endpoints de plataforma para metadados e diagnósticos da API. Inclui o endpoint de changelog que retorna as alterações recentes da API relevantes para parceiros de integração.
  name: Open Co Platform API
  slug: open-co-platform-api
- baseURL: https://api.gerupay.com.br
  baseurl_source: declared
  description: Operations related to client pre-qualification
  name: Open Co Pre Qualification API
  slug: open-co-pre-qualification-api
- baseURL: http://localhost:5183/
  baseurl_source: spec
  description: The Products API from Open Co, for products.
  name: Open Co Products API
  slug: open-co-products-api
- baseURL: https://api-bnpl.production.geru.com.br
  baseurl_source: declared
  description: Operações de verificação de elegibilidade do cliente. Realiza uma pré-qualificação rápida baseada no CPF antes do cadastro completo.
  name: Open Co Qualification API
  slug: open-co-qualification-api
- baseURL: https://api-bnpl.production.geru.com.br
  baseurl_source: declared
  description: 'Operações de estorno total e parcial para aplicações cobradas. Suporta códigos de motivo tipados (PRODUCT_RETURN, FRAUD, etc.) e dados de conta bancária para processamento do estorno. Veja também: [Re'
  name: Open Co Refund API
  slug: open-co-refund-api
- baseURL: https://api-bnpl.production.geru.com.br
  baseurl_source: declared
  description: 'Quitação de atraso com desconto: o cliente paga todas as parcelas vencidas em **um único PIX**, com desconto sobre multa e juros de mora, e as faturas em atraso são quitadas. ## Como funciona - **As o'
  name: Open Co Renegotiation API
  slug: open-co-renegotiation-api
- baseURL: http://localhost:5183/
  baseurl_source: spec
  description: The Servicing API from Open Co, for servicing.
  name: Open Co Servicing API
  slug: open-co-servicing-api
- baseURL: https://api-bnpl.production.geru.com.br
  baseurl_source: declared
  description: Endpoints exclusivos para dev/sandbox — testes de integração. Estes endpoints são controlados por `mock-mode` e retornam **404 em produção**. Use-os para disparar webhooks de teste, forçar atualização
  name: Open Co Test API
  slug: open-co-test-api
- baseURL: https://api.gerupay.com.br
  baseurl_source: declared
  description: Operations for creating new transactions
  name: Open Co Transaction Creation API
  slug: open-co-transaction-creation-api
- baseURL: https://api.gerupay.com.br
  baseurl_source: declared
  description: Operations for managing existing transactions
  name: Open Co Transaction Management API
  slug: open-co-transaction-management-api
- baseURL: https://api.gerupay.com.br
  baseurl_source: declared
  description: Operations for checking transaction status
  name: Open Co Transaction Status API
  slug: open-co-transaction-status-api
- baseURL: https://staging-api.bizcap.com.br/external-api/
  baseurl_source: spec
  description: The User API from Open Co, for user.
  name: Open Co User API
  slug: open-co-user-api
- baseURL: https://api-bnpl.production.geru.com.br
  baseurl_source: declared
  description: Todos os endpoints webhook para recebimento de notificações assíncronas. Estes endpoints são chamados pela infraestrutura de pagamento (QI Tech) para notificar o sistema BNPL sobre mudanças de status.
  name: Open Co Webhook API
  slug: open-co-webhook-api
artifact_total: 38
asyncapis:
- description: ''
  name: Open Co Webhooks
  slug: open-co-webhooks
common:
- group: other
  href: https://artifacts.apis.io/open-co/vendors/open-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/open-co-vendors.yml
- group: agent
  href: https://artifacts.apis.io/open-co/agentic-access/open-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-co-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/open-co/rules/open-co-rules.yml
  title: ''
  type: Spectral
  url: rules/open-co-rules.yml
- group: design
  href: https://artifacts.apis.io/open-co/json-ld/open-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/open-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/open-co/vocabulary/open-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/open-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/open-co/asyncapi/open-co-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/open-co-webhooks.yml
- group: design
  href: https://artifacts.apis.io/open-co/data-model/open-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/open-co-data-model.yml
- group: start
  href: https://artifacts.apis.io/open-co/sandbox/open-co-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/open-co-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/open-co/authentication/open-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/open-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/open-co/errors/open-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/open-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/open-co/conformance/open-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/open-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/open-co/llms/open-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/open-co-llms.txt
- group: other
  href: https://artifacts.apis.io/open-co/hosts/open-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/open-co-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.open-co.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.open-co.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.open-co.com/
- group: auth
  href: https://artifacts.apis.io/open-co/security/open-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://open-co.com
created: '2026-12-14'
description: 'Open Co is a company surfaced via the API Evangelist harvest backlog (source: secondary-market-caplight) and added to the network as a stub for full-pipeline profiling.'
jsonld:
- class_count: 120
  name: Open Co Context
  property_count: 185
  slug: open-co-context
layout: provider
modified: '2026-12-14'
name: Open Co
nav: Providers
network: true
overview: 'Open Co publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Application API, Augmented Loan Information API, Auth API, and 29 more. Tagged areas include Company.


  The Open Co catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Open Co''s developer surface includes sandbox, authentication, API reference, getting-started guide, documentation, and 13 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Open Co API Rules
  rule_count: 62
  severity_counts:
    error: 37
    hint: 0
    info: 15
    warn: 10
  slug: open-co-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.67
  coverage:
    artifact_dirs: 20
    catalog_earned: 39.8
    catalog_earned_first_party: 0.0
    catalog_gap: 75.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 71.2
    developer_ergonomics: 46.5
    discoverability: 48.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 31
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Open Co Authentication
  slug: open-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Open Co Domain Security
  slug: open-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: open-co
tags:
- Company
website: https://open-co.com
---
