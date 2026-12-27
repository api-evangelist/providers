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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 0
  name: Pagar.me Agentic Access
  operation_count: 80
  slug: pagar-me-agentic-access
  summary_line: 80 operations · 46 acting
api_count: 5
apis:
- description: Create, list, retrieve, and manage orders — the top-level payment object in the Pagar.me Core API v5. Each order can contain one or more charges paid via credit card, debit card, Pix, boleto, voucher,
  name: Pagar.me Orders API
  slug: pagarme-orders-api
- description: Manage individual charges (cobranças) — the unit of capture inside an order. Get a charge, edit its payment method or saved card, capture a pre-authorized amount, refund all or part of it, and inspect
  name: Pagar.me Charges API
  slug: pagarme-charges-api
- description: Create and manage end-customer (buyer) records — personal data, CPF/CNPJ, contact info, and addresses — so that orders, subscriptions, and saved cards can be tied to a stable customer identity. Underp
  name: Pagar.me Customers API
  slug: pagarme-customers-api
- description: Tokenize, save, and edit credit/debit cards inside a Pagar.me customer wallet, off-load PCI scope, and reuse cards for one-click buy and recurring charges. Supports network token (token de bandeira) i
  name: Pagar.me Cards API
  slug: pagarme-cards-api
- description: Define reusable recurring billing plans — pricing, billing cycle (days/weeks/months), trial period, installment count, accepted payment methods, and items — to back subscription products. Plans are th
  name: Pagar.me Plans API
  slug: pagarme-plans-api
- description: Create customer subscriptions either from a saved plan or as standalone (avulsa) subscriptions, renew billing cycles, edit payment method / card / discount / minimum price, change items, and inspect e
  name: Pagar.me Subscriptions API
  slug: pagarme-subscriptions-api
- description: Onboard and manage recipients (recebedores) — the sub-merchants that receive split payments in a marketplace. Create the recipient, run the KYC / prova de vida flow, attach bank accounts, configure au
  name: Pagar.me Recipients API
  slug: pagarme-recipients-api
- description: Create, cancel, list, and retrieve transfers from a recipient's Pagar.me balance to their registered bank account, plus pull the official transfer receipt (comprovante). Pair with the Withdrawals obje
  name: Pagar.me Transfers API
  slug: pagarme-transfers-api
- description: Inspect the per-recipient balance ledger — every credit, debit, fee, refund, chargeback, anticipation, transfer, and adjustment that moves money in or out of a Pagar.me account. The canonical source o
  name: Pagar.me Balance Operations API
  slug: pagarme-balance-operations-api
- description: List the merchant's future receivables — the installments of credit-card sales that will settle over the coming weeks and months. The basis for cash-flow forecasting and for any anticipation simulatio
  name: Pagar.me Receivables API
  slug: pagarme-receivables-api
- description: Anticipate receivables (antecipação) — Pagar.me's working-capital product that lets a merchant or marketplace recipient pull future credit-card installments to today's balance for a fee. Supports spot
  name: Pagar.me Anticipation API
  slug: pagarme-anticipation-api
- description: 'Retrieve settlements (pagamentos) — the actual money movements out of Pagar.me to recipients — individually, in bulk, or scoped to a specific recipient. Closes the loop between the Balance Operations '
  name: Pagar.me Settlements API
  slug: pagarme-settlements-api
- description: 'List and retrieve disputes (disputas) and chargebacks raised against the merchant''s transactions, including the new chargeback-specific charge status. Lets risk and finance teams reconcile losses and '
  name: Pagar.me Disputes & Chargebacks API
  slug: pagarme-disputes-api
- description: Generate, list, retrieve, activate, and cancel payment links — short URLs that wrap a Pagar.me Checkout for sale-by-link, WhatsApp commerce, Instagram bio links, and lightweight invoicing. Includes th
  name: Pagar.me Payment Links API
  slug: pagarme-payment-links-api
- description: Manage contract effects and Unidades de Recebíveis (URs) under the Brazilian Central Bank's Resoluções BCB 264 and 349 receivables-registry regime. List contract effects, contest a contract, list cont
  name: Pagar.me Contracts & URs API
  slug: pagarme-contracts-api
- description: Subscribe to and receive signed webhook events for every meaningful state change on Pagar.me — order.paid, charge.captured, charge.refunded, subscription.created, recipient.kyc_updated, dispute.opened
  name: Pagar.me Webhooks API
  slug: pagarme-webhooks-api
- description: Pagar.me's drop-in hosted Checkout. Embed Pagar.me's PCI-compliant payment form to take credit card, Pix, and boleto for one-off orders and subscriptions, with first-class AI/agent integration pattern
  name: Pagar.me Hosted Checkout
  slug: pagarme-checkout-pagarme
- baseURL: https://api.pagar.me/register/v5
  baseurl_source: contract
  description: The Contestations API from Pagar.me — 1 operation(s) for contestations.
  name: Pagar.me Contestations API
  phrasing_intents:
  - id: retornando-contestacoes
    intent: List chargeback contestations
    question: Which chargeback contestations have I opened?
  - id: contestando-um-contrato-v5
    intent: Open a chargeback contestation
    question: How do I contest a chargeback?
  phrasing_ops: 2
  slug: pagar-me-contestations-api
- baseURL: https://api.pagar.me/core/v5
  baseurl_source: declared
  description: The Customers API from Pagar.me — 2 operation(s) for customers.
  name: Pagar.me Customers API
  phrasing_intents:
  - id: criar-cliente-1
    intent: Create a customer
    question: How do I add a new customer to my store?
  - id: listar-clientes-1
    intent: List my store's customers
    question: Who are my customers, and which are companies versus individuals?
  - id: obter-cliente-1
    intent: Get a customer
    question: What details are stored for one customer?
  - id: editar-cliente-1
    intent: Update a customer
    question: Can I change a customer's email or phone number?
  phrasing_ops: 4
  slug: pagar-me-customers-api
- baseURL: https://api.stone.com.br
  baseurl_source: contract
  description: Operações relacionadas à busca de disputas de chargeback. Aqui é possível ver o estado atual da disputa, histórico de eventos daquela disputa, dentre outras informações relevantes.
  name: Pagar.me Disputas API
  phrasing_intents:
  - id: getV1Disputes
    intent: List chargeback disputes
    question: Which chargeback disputes have I opened recently?
  - id: getV1DisputesByDisputeId
    intent: Get one chargeback dispute
    question: What are the details of a specific chargeback dispute?
  - id: postV1DisputesByDisputeIdEvidences
    intent: Submit evidence for a chargeback dispute
    question: How do I submit proof documents to fight a chargeback?
  phrasing_ops: 3
  slug: pagar-me-disputas-api
- baseURL: https://api.pagar.me/core/v5
  baseurl_source: declared
  description: The Hooks API from Pagar.me — 3 operation(s) for hooks.
  name: Pagar.me Hooks API
  phrasing_intents:
  - id: listar-webhooks
    intent: List webhooks
    question: Which webhooks have failed to deliver?
  - id: obter-webhook
    intent: Get a webhook
    question: What URL and events does a given webhook listen to?
  - id: enviar-webhook
    intent: Retry a failed webhook
    question: How do I resend a webhook that failed?
  phrasing_ops: 3
  slug: pagar-me-hooks-api
- baseURL: https://api.pagar.me/core/v5
  baseurl_source: declared
  description: The Invoices API from Pagar.me — 3 operation(s) for invoices.
  name: Pagar.me Invoices API
  phrasing_intents:
  - id: listar-faturas-1
    intent: List invoices
    question: Which of a customer's invoices are still pending payment?
  - id: obter-fatura-1
    intent: Get an invoice
    question: How do I look up one invoice by its ID?
  - id: cancelar-fatura-1
    intent: Cancel an invoice
    question: How do I cancel an invoice that hasn't been paid yet?
  - id: editar-metadados-da-fatura-1
    intent: Update an invoice's metadata
    question: Can I attach custom metadata to an invoice?
  phrasing_ops: 4
  slug: pagar-me-invoices-api
- baseURL: https://api.pagar.me/core/v5
  baseurl_source: declared
  description: The Orders API from Pagar.me — 5 operation(s) for orders.
  name: Pagar.me Orders API
  phrasing_intents:
  - id: criar-pedido-com-split-1
    intent: Create an order with split payments
    question: How do I create an order that splits payments between several recipients?
  - id: listar-pedidos
    intent: List orders
    question: Which of my orders have been paid or failed?
  - id: obter-pedido
    intent: Get an order
    question: What are the details of a specific order?
  - id: fechar-um-pedido
    intent: Close an open order
    question: How do I close an order so no more charges can be added?
  - id: incluir-item
    intent: Add an item to an open order
    question: How do I add a new item to an order that hasn't been closed yet?
  - id: remover-todos-os-itens
    intent: Remove all items from an open order
    question: How do I clear every item from an open order?
  - id: editar-item-do-pedido
    intent: Edit an item in an open order
    question: How do I change the quantity of an item already in an open order?
  - id: deletar-item
    intent: Delete an item from an open order
    question: How do I remove one item from an open order?
  phrasing_ops: 9
  slug: pagar-me-orders-api
- baseURL: https://api.pagar.me/core/v5
  baseurl_source: declared
  description: The Paymentlinks API from Pagar.me — 4 operation(s) for paymentlinks.
  name: Pagar.me Paymentlinks API
  phrasing_intents:
  - id: criar-link
    intent: Create a payment link
    question: How do I create a payment link for a customer?
  - id: obter-links
    intent: List payment links
    question: Which payment links have I created?
  - id: obter-link
    intent: Get a payment link
    question: What are the settings of one payment link?
  - id: cancelar-um-link-de-pagamento
    intent: Cancel a payment link
    question: How do I cancel a payment link so no more payments go through?
  - id: create-link
    intent: Create a payment link (legacy endpoint)
    question: Is there an older create-link endpoint for payment links?
  phrasing_ops: 5
  slug: pagar-me-paymentlinks-api
- baseURL: https://api.pagar.me/core/v5
  baseurl_source: declared
  description: The Plans API from Pagar.me — 5 operation(s) for plans.
  name: Pagar.me Plans API
  phrasing_intents:
  - id: criar-plano-1
    intent: Criar um plano de assinatura
    question: Como crio um plano de assinatura para minhas assinaturas?
  - id: listar-planos-1
    intent: Listar planos de assinatura
    question: Quais planos de assinatura eu tenho cadastrados?
  - id: editar-plano-1
    intent: Editar um plano de assinatura
    question: Como altero o nome, intervalo ou status de um plano existente?
  - id: obter-plano-1
    intent: Obter um plano de assinatura
    question: Quais detalhes estão cadastrados para um plano de assinatura?
  - id: excluir-plano-1
    intent: Excluir um plano de assinatura
    question: Como elimino um plano de assinatura que não uso mais?
  - id: incluir-item-2
    intent: Adicionar um item a um plano
    question: Como adiciono um produto ou serviço como item dentro de um plano de assinatura?
  - id: editar-item-1
    intent: Editar um item de um plano
    question: Como altero o nome ou status de um item já dentro de um plano?
  - id: remover-item-1
    intent: Remover um item de um plano
    question: Como removo um produto ou serviço de um plano de assinatura?
  phrasing_ops: 9
  slug: pagar-me-plans-api
- baseURL: https://api.pagar.me/core/v5
  baseurl_source: declared
  description: The Recipients API from Pagar.me — 7 operation(s) for recipients.
  name: Pagar.me Recipients API
  phrasing_intents:
  - id: criar-recebedor-1
    intent: Create a recipient
    question: How do I set up a recipient with a bank account for payouts?
  - id: listar-recebedores-1
    intent: List recipients
    question: Which recipients have I set up to receive payouts?
  - id: retornando-pagamentos-por-recebedor
    intent: List a recipient's settlements
    question: Which payments has a recipient received?
  - id: retornando-urs-de-um-recebedor-v5
    intent: List a recipient's receivable units
    question: Which receivable units (URs) does a recipient have in a given period?
  - id: editar-recebedor-1
    intent: Update a recipient
    question: How do I change a recipient's bank account?
  - id: obter-recebedor-1
    intent: Get a recipient
    question: What are the details of one recipient?
  - id: obter-saldo
    intent: Get a recipient's balance
    question: How much money is in a recipient's account?
  - id: atualizar-code-de-recebedor
    intent: Rename a recipient
    question: Can I change a recipient's reference code?
  phrasing_ops: 9
  slug: pagar-me-recipients-api
- baseURL: https://api.pagar.me/register/v5
  baseurl_source: contract
  description: The Settlement Obligations API from Pagar.me — 2 operation(s) for settlement obligations.
  name: Pagar.me Settlement Obligations API
  phrasing_intents:
  - id: retornando-efeitos-de-contratos-v5
    intent: List settlement obligations
    question: Which settlement obligations are expected between two dates?
  - id: retornando-efeitos-de-contratos-copy
    intent: List settlement contracts
    question: What settlement contracts are expected between two dates?
  phrasing_ops: 2
  slug: pagar-me-settlement-obligations-api
- baseURL: https://api.pagar.me/core/v5
  baseurl_source: declared
  description: The Settlements API from Pagar.me — 2 operation(s) for settlements.
  name: Pagar.me Settlements API
  phrasing_intents:
  - id: retornando-pagamentos
    intent: List a merchant's settlements
    question: Which settlements did my merchant receive in a given date range?
  - id: retornando-um-pagamento
    intent: Get a settlement
    question: What details are included in one settlement?
  phrasing_ops: 2
  slug: pagar-me-settlements-api
- baseURL: https://api.pagar.me/core/v5
  baseurl_source: declared
  description: The Subscriptions API from Pagar.me — 17 operation(s) for subscriptions.
  name: Pagar.me Subscriptions API
  phrasing_intents:
  - id: criar-assinatura-de-plano-1
    intent: Criar uma assinatura de plano
    question: Como inscrever um cliente em um plano recorrente com cartão de crédito?
  - id: listar-assinaturas-1
    intent: Listar assinaturas de plano
    question: Quais assinaturas de plano estão ativas, canceladas ou futuras?
  - id: obter-assinatura-split
    intent: Obter uma assinatura com Split
    question: Como vejo os detalhes de uma assinatura com Split?
  - id: cancelar-assinatura-1
    intent: Cancelar uma assinatura
    question: Como cancelo uma assinatura recorrente?
  - id: renovar-ciclo-1
    intent: Renovar o próximo ciclo de uma assinatura
    question: Como forço a cobrança do próximo ciclo de uma assinatura?
  - id: listar-ciclos-1
    intent: Listar ciclos de uma assinatura
    question: Quais ciclos de cobrança já foram cobrados ou ainda não foram cobrados?
  - id: obter-ciclo-1
    intent: Obter um ciclo de uma assinatura
    question: Como vejo os detalhes de um ciclo específico de uma assinatura?
  - id: criar-fatura-1
    intent: Criar uma fatura para um ciclo
    question: Como gero uma fatura manualmente para um ciclo de assinatura?
  phrasing_ops: 27
  slug: pagar-me-subscriptions-api
- baseURL: https://api.pagar.me/core/v5
  baseurl_source: declared
  description: The Tokens API from Pagar.me — 1 operation(s) for tokens.
  name: Pagar.me Tokens API
  phrasing_intents:
  - id: criar-token-cartão-1
    intent: Create a card token
    question: How do I tokenize a card number so I can charge it later?
  phrasing_ops: 1
  slug: pagar-me-tokens-api
artifact_total: 81
asyncapis:
- description: ''
  name: Pagar Me Webhooks
  slug: pagar-me-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/pagar-me/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pagar-me/asyncapi/pagar-me-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pagar-me-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/pagar-me/rate-limits/pagar-me-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pagar-me-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/pagar-me/overlays/pagar-me-disputas-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pagar-me-disputas-api-certification-overlay.yaml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pagar.me/documentos/termos-de-uso.pdf
- group: other
  href: https://artifacts.apis.io/pagar-me/capabilities/pagar-me-capability-edges.yml
  title: Pagar.me Business Capability Map
  type: CapabilityMap
  url: capabilities/pagar-me-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/pagar-me/rules/pagar-me-rules.yml
  title: ''
  type: Spectral
  url: rules/pagar-me-rules.yml
- group: design
  href: https://artifacts.apis.io/pagar-me/json-ld/pagar-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pagar-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/pagar-me/vocabulary/pagar-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pagar-me-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pagar-me/data-model/pagar-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pagar-me-data-model.yml
- group: design
  href: https://artifacts.apis.io/pagar-me/errors/pagar-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pagar-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pagar-me/conformance/pagar-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pagar-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pagar-me/llms/pagar-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pagar-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/pagar-me/well-known/pagar-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pagar-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/pagar-me/hosts/pagar-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pagar-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/pagar-me/vendors/pagar-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pagar-me-vendors.yml
- group: build
  href: https://artifacts.apis.io/pagar-me/packages/pagar-me-packages.yml
  title: ''
  type: Packages
  url: packages/pagar-me-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pagar.me/
- group: auth
  href: https://artifacts.apis.io/pagar-me/authentication/pagar-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pagar-me-authentication.yml
- group: agent
  href: https://artifacts.apis.io/pagar-me/agentic-access/pagar-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pagar-me-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://pagar.me
- group: commercial
  href: https://artifacts.apis.io/pagar-me/plans/pagar-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pagar-me-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/pagar-me/finops/pagar-me-finops.yml
  title: ''
  type: FinOps
  url: finops/pagar-me-finops.yml
- group: auth
  href: https://artifacts.apis.io/pagar-me/security/pagar-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagar-me-domain-security.yml
- group: start
  title: Pagar.me
  type: Portal
  url: https://pagar.me
- group: docs
  title: Pagar.me Documentation
  type: Documentation
  url: https://docs.pagar.me
- group: docs
  title: Pagar.me API Reference
  type: APIReference
  url: https://docs.pagar.me/reference
- group: start
  title: Pagar.me Getting Started
  type: GettingStarted
  url: https://docs.pagar.me/reference/getting-started-with-your-api
- group: start
  title: Pagar.me Quickstart
  type: GettingStarted
  url: https://docs.pagar.me/reference/getting-started-with-your-api
- group: auth
  title: Pagar.me Access Keys
  type: Authentication
  url: https://docs.pagar.me/docs/chaves-de-acesso
- group: operate
  title: Pagar.me Rate Limits
  type: RateLimits
  url: https://docs.pagar.me/reference/rate-limit
- group: docs
  title: Pagar.me Security and PCI
  type: Documentation
  url: https://docs.pagar.me/reference/segurança-1
- group: docs
  title: Pagar.me IP Allowlist
  type: Documentation
  url: https://docs.pagar.me/docs/ip-allowlist
- group: docs
  title: Pagar.me llms.txt (AI Agent Index)
  type: Documentation
  url: https://docs.pagar.me/llms.txt
- group: start
  title: Pagar.me Sign In
  type: Console
  url: https://id.pagar.me/signin
- group: start
  title: Pagar.me Sign Up
  type: Signup
  url: https://www.pagar.me/ofertas
- group: commercial
  title: Pagar.me Pricing and Offers
  type: Pricing
  url: https://www.pagar.me/ofertas
- group: operate
  title: Pagar.me Help Center
  type: Support
  url: https://pagarme.helpjuice.com/
- group: company
  title: Pagar.me Blog
  type: Blog
  url: https://pagar.me/blog
- group: build
  title: pagarme on GitHub
  type: GitHubOrganization
  url: https://github.com/pagarme
- group: build
  title: pagarme-nodejs-sdk (Node.js / TypeScript)
  type: SDKs
  url: https://github.com/pagarme/pagarme-nodejs-sdk
- group: build
  title: pagarme-python-sdk (Python)
  type: SDKs
  url: https://github.com/pagarme/pagarme-python-sdk
- group: build
  title: pagarme-php-sdk (PHP)
  type: SDKs
  url: https://github.com/pagarme/pagarme-php-sdk
- group: build
  title: pagarme-ruby-sdk (Ruby)
  type: SDKs
  url: https://github.com/pagarme/pagarme-ruby-sdk
- group: build
  title: pagarme-java-sdk (Java)
  type: SDKs
  url: https://github.com/pagarme/pagarme-java-sdk
- group: build
  title: pagarme-net-standard-sdk (.NET Standard)
  type: SDKs
  url: https://github.com/pagarme/pagarme-net-standard-sdk
- group: build
  title: pagarme-core-api-go (Go)
  type: SDKs
  url: https://github.com/pagarme/pagarme-core-api-go
- group: build
  title: WooCommerce Module for Pagar.me
  type: Integrations
  url: https://github.com/pagarme/woocommerce
- group: build
  title: Magento 2 / Adobe Commerce Module for Pagar.me
  type: Integrations
  url: https://github.com/pagarme/magento2
- group: build
  title: Pagar.me E-commerce Module Core (PHP)
  type: Integrations
  url: https://github.com/pagarme/ecommerce-module-core
- group: build
  title: node-boleto (Boleto generator in Node.js)
  type: SDKs
  url: https://github.com/pagarme/node-boleto
- group: start
  title: Pagar.me Integration Guides
  type: GettingStarted
  url: https://docs.pagar.me/page/guias-pagarme
- group: docs
  title: 3DS 2.0 Authentication Manual
  type: Documentation
  url: https://docs.pagar.me/docs/autenticação-via-3ds
created: '2026-05-25'
description: Pagar.me is the API-first online payments platform from Stone Co., one of Brazil's largest financial technology companies. Often called "the Stripe of Brazil," Pagar.me provides Brazilian e-commerce merchants, marketplaces, SaaS companies, and subscription businesses with a single REST API and a set of official SDKs to accept credit and debit cards, Pix instant payments, boletos, vouchers, and digital wallets, with built-in 3DS 2.0 anti-fraud, payment splitting and recipient management for marketplaces, recurring billing through plans and subscriptions, anticipation of receivables, payment links, an embedded Checkout, and signed webhooks. The Pagar.me Core API v5 (2021-09-01) is the current stable surface, exposed at https://api.pagar.me/core/v5 with HTTP Basic authentication, and is backed by SDKs in Node.js, Python, PHP, Ruby, Java, .NET, and Go. Pagar.me is PCI DSS Level 1 certified and powers payments for Brazilian brands including Leroy Merlin, Casa & Vídeo, Polishop, Usaflex,
  and Catarse.
features:
- description: Credit and debit cards across all major Brazilian brands, Pix (instant), boleto bancário (including DDA), private label cards, vouchers, and digital wallets — all behind a single Orders/Charges API.
  name: Brazilian payment methods, first-class
- description: First-class recipients (recebedores), KYC / prova de vida, sub-merchant management, and configurable split rules per charge or order — the backbone of every Brazilian marketplace built on Pagar.me.
  name: Marketplace split payments and recipients
- description: Plans + Subscriptions API for SaaS, streaming, education, and club-of-the-month businesses, including standalone (avulsa) subscriptions, cycle renewal, plan editing, and one-click-buy via the customer wallet.
  name: Recurring billing
- description: Built-in fraud screening and 3DS 2.0 challenge flows (including a HUB integration manual and v1-to-v2 migration guide) to reduce chargebacks and meet card-network mandates.
  name: Anti-fraud with 3DS 2.0
- description: Working-capital product that lets the merchant pull tomorrow's credit-card installments to today's balance via the Anticipation API, with limits inspection and spot simulation.
  name: Anticipation of receivables
- description: PCI-scoped tokenization, network tokens (token de bandeira), and the Card Updater service that automatically refreshes cards on file when issuers re-issue them — keeping subscription cohorts alive.
  name: Tokenization and Card Updater
- description: Drop-in PCI-compliant payment form plus shareable payment links for sale-by-link, WhatsApp commerce, and Instagram-bio commerce. Documented "Checkout Skills" for AI-assisted integration.
  name: Hosted Checkout and Payment Links
- description: First-party modules for Magento 2 / Adobe Commerce, WooCommerce, VTEX, Nuvemshop, and Shopify that wrap the Core API behind a click-to-install plugin.
  name: E-commerce platform modules
- description: Signed webhook events for every order, charge, subscription, recipient, and dispute state change — the asynchronous spine of any production integration.
  name: Webhooks with signature verification
- description: Native support for the Brazilian Central Bank's receivables-registry regime — contract effects, contests, and Unidades de Recebíveis (URs) per recipient.
  name: Receivables registry compliance (Res 264/349)
- description: Pagar.me holds the highest PCI DSS Level 1 certification, so merchants can tokenize and store cards through Pagar.me and stay out of full PCI scope themselves.
  name: PCI DSS Level 1
- description: Maintained Node.js/TypeScript, Python, PHP, Ruby, Java, .NET Standard, and Go SDKs generated from the Core API v5 spec, all published from the pagarme GitHub org.
  name: Official SDKs in seven languages
- description: A documented llms.txt index, OpenAPI-formatted reference, and "Checkout Skills" patterns explicitly aimed at Claude Code, Codex, Cursor, and Copilot users wiring Pagar.me into agents and coding assistants.
  name: AI-assistant-friendly docs
finops:
- has_sources: true
  method: derived
  name: Pagar.me Finops
  primary_unit: à vista
  service_category: ''
  slug: pagar-me-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pagar-me.png
integrations:
- description: Pagar.me is Stone Co.'s API-driven online payments brand; the two share regulatory infrastructure, anti-fraud rails, and the Stone API migration path documented in Pagar.me's release notes.
  name: Stone Co.
- description: Official Magento 2 module (github.com/pagarme/magento2) with full installation, configuration, and feature-activation documentation.
  name: Magento 2 / Adobe Commerce
- description: Official WooCommerce plugin (github.com/pagarme/woocommerce) with dashboard, payment methods, and feature-activation documentation.
  name: WooCommerce
- description: Pagar.me connector for VTEX, including marketplace seller flows, private-label card registration, and feature activation.
  name: VTEX
- description: Pagar.me Nuvemshop app for Brazilian SMB merchants — install via the Nuvemshop app store and configure from the Pagar.me dashboard.
  name: Nuvemshop
- description: Integration guide and feature-activation flow for using Pagar.me as a payment provider inside Shopify stores serving Brazilian buyers.
  name: Shopify
- description: Accept Google Pay payments on Brazilian Android devices through the same Orders / Charges surface, documented as a first-class payment method.
  name: Google Pay
- description: Native integration with Pix, Brazil's central-bank-run instant payment system, including a Pix simulator for testing.
  name: Pix (Brazilian Central Bank)
- description: Documented brand-specific behavior — Amex business model identifiers, Visa/Elo recurring IDs for external subscriptions, Visa capture deadlines, MCC validation rules, and brand retry programs.
  name: Card networks (Visa, Mastercard, Elo, Amex, Hipercard)
- description: Pagar.me HUB and direct 3DS 2.0 integration manuals for card-not-present authentication.
  name: 3DS 2.0
- description: First-class docs for integrating Pagar.me with Claude Code, Codex, Cursor, and Copilot via the llms.txt index and Checkout Skills.
  name: AI coding assistants
json_schemas:
- name: Dispute
  property_count: 17
  slug: pagar-me-dispute
jsonld:
- class_count: 6
  name: Pagar Me Context
  property_count: 29
  slug: pagar-me-context
layout: provider
modified: '2026-05-25'
name: Pagar.me
nav: Providers
network: true
overview: 'Pagar.me publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Contestations API, Customers API, Disputas API, and 27 more. Tagged areas include Payments, Financial Services, Fintech, Brazil, and Latin America.


  The Pagar.me catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Pagar.me''s developer surface includes authentication, developer portal, documentation, API reference, getting-started guide, developer console, signup flow, and 46 more developer resources.'
plans:
- name: Pagar.me Plans Pricing
  plan_count: 5
  slug: pagar-me-plans-pricing
- name: Pagar.me Price Estimates
  plan_count: 0
  slug: pagar-me-price-estimates
random_paper: 18
rate_limits:
- limit_count: 2
  name: Pagar.me Rate Limits
  slug: pagar-me-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Pagar.me API Rules
  rule_count: 51
  severity_counts:
    error: 31
    hint: 0
    info: 4
    warn: 16
  slug: pagar-me-rules
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 19.5
      score: 15.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.95
  coverage:
    artifact_dirs: 37
    catalog_earned: 85.2
    catalog_earned_first_party: 20.0
    catalog_gap: 29.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 75.3
    developer_ergonomics: 80.8
    discoverability: 78.6
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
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
    regime: Payments
    regime_id: payments
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pagar-me/pagar-me-2026-06-20T191321.png
security:
- kind: authentication
  name: Pagar.me Authentication
  slug: pagar-me-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pagar.me Domain Security
  slug: pagar-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: pagar-me-create-and-retrieve-customer
  slug: pagar-me-create-and-retrieve-customer
  url: https://artifacts.apis.io/pagar-me/skills/pagar-me-create-and-retrieve-customer.md
- name: pagar-me-create-and-retrieve-paymentlink
  slug: pagar-me-create-and-retrieve-paymentlink
  url: https://artifacts.apis.io/pagar-me/skills/pagar-me-create-and-retrieve-paymentlink.md
- name: pagar-me-manage-webhooks
  slug: pagar-me-manage-webhooks
  url: https://artifacts.apis.io/pagar-me/skills/pagar-me-manage-webhooks.md
- name: pagar-me-recipients-create-and-manage
  slug: pagar-me-recipients-create-and-manage
  url: https://artifacts.apis.io/pagar-me/skills/pagar-me-recipients-create-and-manage.md
slug: pagar-me
solutions:
- description: Hosted Checkout, Payment Links, and pre-built platform modules for merchants who want to accept Brazilian payments without writing API code.
  name: Pronto para usar (Ready-made)
- description: Direct Core API v5 + official SDK integration for marketplaces, SaaS billing, and high-volume merchants that need full control over the order, charge, split, and recurring lifecycles.
  name: Customizado (Custom)
- description: Complete checkout-to-settlement stack — Orders, Charges, Customers, Cards, anti-fraud, and hosted Checkout — for Brazilian online stores.
  name: E-commerce
- description: Recurring billing for SaaS, streaming, education, and club-of-the-month businesses on top of Plans, Subscriptions, the customer wallet, and the Card Updater.
  name: Subscriptions
- description: Recipients, KYC, split rules, transfers, and Res 264/349 receivables-registry support for multi-vendor Brazilian marketplaces.
  name: Marketplace
tags:
- Payments
- Financial Services
- Fintech
- Brazil
- Latin America
- Stone Co
- Pix
- Boleto
- Credit Cards
- Marketplace
- Split Payments
- Subscription
- Recurring Billing
- Fraud Prevention
- 3D
- Checkout
- Payment Links
- Webhook
- E-Commerce
- Anticipation
use_cases:
- description: Accept credit card, Pix, and boleto on a Brazilian online store via the Orders API, the hosted Checkout, or one of the platform modules (Magento, WooCommerce, VTEX, Nuvemshop, Shopify).
  name: Brazilian e-commerce checkout
- description: Onboard sellers as recipients, run KYC, configure split rules, and have Pagar.me settle each sub-merchant's share into their own bank account.
  name: Marketplace with payment splitting
- description: Charge recurring credit-card or Pix subscriptions through Plans and Subscriptions, with automatic retry, card updating, and chargeback handling.
  name: Subscription and SaaS billing
- description: Generate Pagar.me Payment Links and share them on WhatsApp, Instagram, or email for no-website-needed sales.
  name: Sale-by-link / social commerce
- description: Used by Brazilian crowdfunding platforms (e.g. Catarse) to collect pledges across multiple payment methods and split funds among project recipients.
  name: Crowdfunding and donations
- description: Anticipate receivables to convert credit-card installments into immediate cash to fund inventory, payroll, or marketing.
  name: Working-capital advance
- description: Wire Pagar.me into AI coding assistants and agents (Claude Code, Codex, Cursor, Copilot) using the documented llms.txt index and the Checkout Skills for orders and subscriptions.
  name: AI agents that take payments
website: https://pagar.me
---
