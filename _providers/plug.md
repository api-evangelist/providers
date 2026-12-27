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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 0
  name: Malga Agentic Access
  operation_count: 84
  slug: plug-agentic-access
  summary_line: 84 operations · 46 acting
api_count: 1
apis:
- description: GraphQL API for querying processed payment data (charges, cards, authorization rates).
  name: Malga Analytics API
  slug: malga-analytics-api
- baseURL: https://api.malga.io
  baseurl_source: declared
  description: The 3DS2 Malga API from Malga — 1 operation(s) for 3ds2 malga.
  name: Malga 3DS2 Malga API
  phrasing_intents:
  - id: create_setup
    intent: Set up a 3D Secure charge
    question: How do I start 3D Secure authentication for a card charge?
  phrasing_ops: 1
  slug: plug-3ds2-malga-api
- baseURL: https://api.malga.io
  baseurl_source: declared
  description: '**Dados básicos de um objeto cartão** <SchemaDefinition schemaRef="#/components/schemas/Card" />'
  name: Malga Cards API
  phrasing_intents:
  - id: saveCard
    intent: Salvar um cartão a partir de um token
    question: Como associar um cartão a um token de cliente?
  - id: getCards
    intent: Listar cartões
    question: Quais cartões estão associados à minha conta?
  - id: getCardById
    intent: Ver detalhes de um cartão
    question: Quais detalhes estão associados a um cartão específico?
  phrasing_ops: 3
  slug: plug-cards-api
- baseURL: https://api.malga.io
  baseurl_source: declared
  description: Para realizar uma cobrança deve criar um objeto `charge`. É possível recuperar detalhes de transações individuais ou listar todas as cobranças realizadas em um determinado `merchant`. Os `charges` são
  name: Malga Charges API
  phrasing_intents:
  - id: charge
    intent: Charge a customer
    question: How do I charge a customer for an amount in a currency?
  - id: getCharges
    intent: List charges
    question: Which charges did a customer pay in a given period?
  - id: getChargesByid
    intent: Get a charge
    question: What are the details of one charge?
  - id: changeStatusTransaction
    intent: Change a charge's status in sandbox
    question: Can I change a charge's status in sandbox for testing?
  - id: changeAntifraudStatusTransaction
    intent: Change a charge's fraud status in sandbox
    question: Can I mark a charge as fraudulent or not in sandbox?
  - id: captureCharge
    intent: Capture a pre-authorized charge
    question: How do I capture a charge I pre-authorized?
  - id: refundCharge
    intent: Refund an approved charge
    question: How do I refund a customer's approved charge?
  phrasing_ops: 7
  slug: plug-charges-api
- baseURL: https://api.malga.io
  baseurl_source: declared
  description: É possível criar chaves públicas de acesso temporária a API com escopo e tempo de expiração limitados. Recomendamos o uso deste tipo de chave quando você tiver que expor a chave em uma aplicação clien
  name: Malga Client-token API
  phrasing_intents:
  - id: create_auth_token
    intent: Create a client-side public key
    question: How do I get a public key for client-side API access?
  phrasing_ops: 1
  slug: plug-client-token-api
- baseURL: https://api.malga.io
  baseurl_source: declared
  description: Através da API de `customers` é possível realizar a criação, edição, listagem e exclusão de dados de compradores para uso nos serviços de tokenização de cartões, cobrança por PIX, Boleto, uso em análi
  name: Malga Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to be charged?
  - id: ListCustomers
    intent: List customers
    question: Which customers are registered in Malga?
  - id: getCustomer
    intent: Get a customer
    question: What are the details of a customer?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I remove a customer?
  - id: updateCustomer
    intent: Update a customer
    question: Can I change a customer's phone number?
  - id: linkCard
    intent: Link a card to a customer
    question: How do I add a card to a customer?
  - id: getCustomerCards
    intent: List a customer's cards
    question: Which cards are linked to a customer?
  phrasing_ops: 7
  slug: plug-customers-api
- baseURL: https://api.malga.io
  baseurl_source: declared
  description: Através da API de `flows` é possível recuperar detalhes de um Fluxo ou listar todas os Fluxos cadastrados em determinado `clientId`. Os fluxos inteligentes são um recurso disponibilizado pela Malga pa
  name: Malga Flows API
  phrasing_intents:
  - id: getAllFlows
    intent: List payment flows
    question: Which payment flows are set up for a merchant?
  - id: getFlowById
    intent: Get a payment flow
    question: How do I look up one payment flow by id?
  phrasing_ops: 2
  slug: plug-flows-api
- baseURL: https://api.malga.io
  baseurl_source: declared
  description: Através das APIs de `merchants` é possível realizar a criação e configuração de sub contas na Malga. Uma sub conta, ou um `merchant`, é um cadastro de estabelecimento comercial que você tenha junto há
  name: Malga Merchants API
  phrasing_intents:
  - id: createMerchant
    intent: Create a merchant for payments
    question: How do I onboard a new merchant to accept payments?
  - id: listMerchants
    intent: List merchants
    question: Which merchants have I registered for payment processing?
  - id: getMerchantById
    intent: Get a merchant
    question: What details are stored for one merchant?
  - id: updateMerchant
    intent: Update a merchant's settings
    question: Can I change the MCC or display name of an existing merchant?
  - id: deleteMerchant
    intent: Delete a merchant
    question: Can I remove a merchant I no longer accept payments for?
  - id: togglePlatformFeeEnabled
    intent: Turn a merchant's platform fee on or off
    question: Can I switch off the platform fee for a merchant?
  - id: createPlatformFeeRules
    intent: Add platform fee rules to a merchant
    question: Can I add a new platform fee rule to a merchant?
  - id: listPlatformFeeRules
    intent: List a merchant's platform fee rules
    question: What platform fee rules apply to a merchant?
  phrasing_ops: 10
  slug: plug-merchants-api
- baseURL: https://api.malga.io
  baseurl_source: declared
  description: 'Através das APIs de `payouts` é possível consultar o saldo disponível, listar repasses e visualizar as ordens de pagamento liquidadas para um cliente. Esses endpoints são read-only e atendem a fluxos '
  name: Malga Payouts API
  phrasing_intents:
  - id: getPayoutBalance
    intent: Check payout balance
    question: How much money do I have available and pending for payouts?
  - id: listPayoutPaymentBatches
    intent: List payout payment batches
    question: Which payout batches have been sent?
  - id: getPayoutPaymentBatch
    intent: Get a payout payment batch
    question: What are the details of one payout batch?
  - id: listPayoutPaymentBatchOrders
    intent: List orders in a payout batch
    question: Which orders made up a particular payout batch?
  - id: listPayoutOrders
    intent: List payout orders
    question: Which payment orders have been sent for payout?
  - id: getPayoutOrder
    intent: Get a payout order
    question: What are the details of one payout order?
  phrasing_ops: 6
  slug: plug-payouts-api
- baseURL: https://api.malga.io
  baseurl_source: declared
  description: '> **🚧 Beta** — esta API está em fase Beta. Já está disponível para clientes habilitados, mas detalhes do contrato e do fluxo podem evoluir nas próximas versões. **Antecipação avulsa de recebíveis.** P'
  name: Malga Prepayment API
  phrasing_intents:
  - id: listPrepaymentReceivables
    intent: List receivables eligible for prepayment
    question: Which receivables can I prepay?
  - id: simulatePrepayment
    intent: Simulate a prepayment for a period
    question: How much would I get if I prepay all receivables up to a certain date?
  - id: getPrepayment
    intent: Get a prepayment simulation or prepayment
    question: Has my prepayment simulation expired?
  - id: commitPrepayment
    intent: Confirm a prepayment simulation
    question: How do I accept a prepayment simulation so I get paid early?
  phrasing_ops: 4
  slug: plug-prepayment-api
- baseURL: https://api.malga.io
  baseurl_source: declared
  description: Através das APIs de Providers você pode realizar a edição e atualização dos provedores vinculados a um merchant já cadastrado na Malga. Essas operações permitem que você mantenha seus dados sempre atu
  name: Malga Providers API
  phrasing_intents:
  - id: updateProviders
    intent: Update a merchant's payment provider
    question: How do I change the credentials a merchant uses to pay out?
  phrasing_ops: 1
  slug: plug-providers-api
- baseURL: https://api.malga.io
  baseurl_source: declared
  description: The Seller Documents API from Malga — 2 operation(s) for seller documents.
  name: Malga Seller Documents API
  phrasing_intents:
  - id: uploadSellerDocument
    intent: Upload a document for a seller
    question: How do I upload a selfie or ID for a seller?
  - id: listSellerDocuments
    intent: List a seller's uploaded documents
    question: Which documents has my seller uploaded?
  - id: getSellerDocument
    intent: Get a seller document
    question: What are the details of one document?
  - id: deleteSellerDocument
    intent: Delete an uploaded seller document
    question: Can I delete a document that's already attached to a seller?
  phrasing_ops: 4
  slug: plug-seller-documents-api
- baseURL: https://api.malga.io
  baseurl_source: declared
  description: Para realizar uma cobrança com Split, antes é necessário criar um `seller`. Os `sellers` são identificados a partir de um id único. Através das APIs de `sellers` é possível realizar a criação e config
  name: Malga Sellers API
  phrasing_intents:
  - id: postSeller
    intent: Create a seller
    question: How do I onboard a new merchant as a seller?
  - id: getSellerPaginate
    intent: List sellers
    question: How do I find a seller by email or business name?
  - id: updateSellerById
    intent: Update a seller
    question: How do I change a seller's bank account?
  - id: deleteSellerById
    intent: Delete a seller
    question: How do I delete a seller?
  - id: getSellerById
    intent: Get a seller
    question: How do I look up one seller's details by ID?
  phrasing_ops: 5
  slug: plug-sellers-api
- baseURL: https://api.malga.io
  baseurl_source: declared
  description: 'Através da API de sessões é possível criar um pedido, composto por itens, métodos de pagamento e outros atributos, que pode ser pago através de um endpoint ou integrado ao MalgaCheckout. # Fluxo de cr'
  name: Malga Sessions API
  phrasing_intents:
  - id: listSessions
    intent: List my payment sessions
    question: Which payment sessions have I created?
  - id: createSession
    intent: Create a payment session
    question: How do I create a payment session for a customer?
  - id: getSession
    intent: Get a payment session
    question: What is the current status of one payment session?
  - id: patchSession
    intent: Reactivate or extend a payment session
    question: Can I reactivate a payment session that was already paid?
  - id: paySession
    intent: Pay a payment session
    question: How do I collect a payment from a customer's session?
  - id: cancelSession
    intent: Cancel a payment session
    question: How do I cancel a payment session before it's paid?
  - id: getSessionHistory
    intent: Get a session's audit history
    question: What changes have been made to a payment session over time?
  - id: getSessionWithSettings
    intent: Get a session with its link settings
    question: What settings does a session's payment link use?
  phrasing_ops: 8
  slug: plug-sessions-api
- baseURL: https://api.malga.io
  baseurl_source: declared
  description: Através da API de `settings` é possível recuperar, criar e atualizar configurações de personalização de link de pagamento de um determinado `clientId`. É possível também configurar branding específico
  name: Malga Settings API
  phrasing_intents:
  - id: createSettings
    intent: Set payment link branding for a merchant
    question: How do I set my company's logo and colors on the payment link?
  - id: updateSettings
    intent: Update payment link branding
    question: Can I change just the payment link colors without uploading a logo?
  - id: getSetting
    intent: Get the payment link branding settings
    question: What colors and logo are set on my payment link?
  phrasing_ops: 3
  slug: plug-settings-api
- baseURL: https://api.malga.io
  baseurl_source: declared
  description: Através da API de `subscriptions` é possível realizar a criação, edição, listagem e exclusão de assinaturas. **Dados básicos de um objeto do tipo subscription** <SchemaDefinition schemaRef="#/componen
  name: Malga Subscriptions API
  phrasing_intents:
  - id: createSubscription
    intent: Criar uma assinatura
    question: Como crio uma assinatura recorrente para um cliente?
  - id: getSubscriptions
    intent: Listar assinaturas
    question: Quais assinaturas estão ativas no meu sistema?
  - id: getSubscription
    intent: Recuperar uma assinatura
    question: Quais detalhes estão associados a uma assinatura?
  - id: updateSubscription
    intent: Atualizar uma assinatura
    question: Como altero os itens ou a recorrência de uma assinatura existente?
  - id: cancelSubscription
    intent: Cancelar uma assinatura
    question: Como cancelo uma assinatura antes do fim do período?
  - id: pauseSubscription
    intent: Pausar uma assinatura
    question: Como pauso temporariamente uma assinatura?
  - id: resumeSubscription
    intent: Reativar uma assinatura
    question: Como reativar uma assinatura que foi pausada?
  - id: listSubscriptionCycles
    intent: Listar ciclos de uma assinatura
    question: Quais ciclos de cobrança já passaram para uma assinatura?
  phrasing_ops: 11
  slug: plug-subscriptions-api
- baseURL: https://api.malga.io
  baseurl_source: declared
  description: '**Dados básicos de uma requisição de criação de card token** <SchemaDefinition schemaRef="#/components/schemas/TokenRequest" />'
  name: Malga Tokens API
  phrasing_intents:
  - id: create_token
    intent: Tokenize a card or CVV
    question: How do I tokenize a card number so I can charge it later?
  phrasing_ops: 1
  slug: plug-tokens-api
- baseURL: https://api.malga.io
  baseurl_source: declared
  description: The Vendors API from Malga — 2 operation(s) for vendors.
  name: Malga Vendors API
  phrasing_intents:
  - id: getVendorPaginate
    intent: List vendors
    question: Which vendors have I onboarded?
  - id: postVendors
    intent: Onboard a new vendor
    question: How do I onboard a new vendor?
  - id: getVendor
    intent: Get a vendor
    question: What details are on file for a vendor?
  - id: updateVendor
    intent: Update a vendor
    question: Can I change a vendor's email or phone?
  - id: deleteVendor
    intent: Delete a vendor
    question: How do I remove a vendor?
  phrasing_ops: 5
  slug: plug-vendors-api
- baseURL: https://api.malga.io
  baseurl_source: declared
  description: A Malga utiliza o serviço de webhooks para notificar o seu sistema sobre os eventos ocorridos na nossa plataforma. Através de webhooks você consegue atualizar seu sistema sempre que um evento importan
  name: Malga Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register a webhook for events
    question: How do I get notified when a payment is captured by registering a webhook?
  - id: ListWebhooks
    intent: List webhooks
    question: Which webhooks have I registered for event notifications?
  - id: getWebhook
    intent: Get a webhook's details
    question: What endpoint and status does a particular webhook have?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop receiving notifications by deleting a webhook?
  - id: updateWebhook
    intent: Update a webhook
    question: Can I change the endpoint of an existing webhook?
  phrasing_ops: 5
  slug: plug-webhooks-api
artifact_total: 44
asyncapis:
- description: ''
  name: Plug Webhooks
  slug: plug-webhooks
collections:
- collection_type: open
  name: Documentação Malga 3DS2 Malga API
  slug: open-plug-3ds2-malga-api
- collection_type: open
  name: Documentação Malga 3DS2 Malga Cards API
  slug: open-plug-cards-api
- collection_type: open
  name: Documentação Malga 3DS2 Malga Charges API
  slug: open-plug-charges-api
- collection_type: open
  name: Documentação Malga 3DS2 Malga Client-token API
  slug: open-plug-client-token-api
- collection_type: open
  name: Documentação Malga 3DS2 Malga Customers API
  slug: open-plug-customers-api
- collection_type: open
  name: Documentação Malga 3DS2 Malga Flows API
  slug: open-plug-flows-api
- collection_type: open
  name: Documentação Malga 3DS2 Malga Merchants API
  slug: open-plug-merchants-api
- collection_type: open
  name: Documentação Malga 3DS2 Malga Payouts API
  slug: open-plug-payouts-api
- collection_type: open
  name: Documentação Malga 3DS2 Malga Prepayment API
  slug: open-plug-prepayment-api
- collection_type: open
  name: Documentação Malga 3DS2 Malga Providers API
  slug: open-plug-providers-api
- collection_type: open
  name: Documentação Malga 3DS2 Malga Seller Documents API
  slug: open-plug-seller-documents-api
- collection_type: open
  name: Documentação Malga 3DS2 Malga Sellers API
  slug: open-plug-sellers-api
- collection_type: open
  name: Documentação Malga 3DS2 Malga Sessions API
  slug: open-plug-sessions-api
- collection_type: open
  name: Documentação Malga 3DS2 Malga Settings API
  slug: open-plug-settings-api
- collection_type: open
  name: Documentação Malga 3DS2 Malga Subscriptions API
  slug: open-plug-subscriptions-api
- collection_type: open
  name: Documentação Malga 3DS2 Malga Tokens API
  slug: open-plug-tokens-api
- collection_type: open
  name: Documentação Malga 3DS2 Malga Vendors API
  slug: open-plug-vendors-api
- collection_type: open
  name: Documentação Malga 3DS2 Malga Webhooks API
  slug: open-plug-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/plug/capabilities/plug-capability-edges.yml
  title: Malga Business Capability Map
  type: CapabilityMap
  url: capabilities/plug-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://malga.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.malga.io/documentations/welcome/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.malga.io/documentations/welcome/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.malga.io/api-reference/about-apis
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.malga.io/documentations/welcome/introduction
- group: company
  title: ''
  type: Blog
  url: https://malga.io/blog/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.malga.io/
- group: start
  title: ''
  type: Login
  url: https://dashboard.malga.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.malga.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.malga.io/release-notes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plughacker
- group: docs
  href: https://artifacts.apis.io/plug/openapi/_original/plug-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/plug-openapi-original.yml
- group: auth
  href: https://artifacts.apis.io/plug/authentication/plug-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plug-authentication.yml
- group: agent
  href: https://artifacts.apis.io/plug/agentic-access/plug-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plug-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/plug/security/plug-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plug-domain-security.yml
- group: build
  href: https://artifacts.apis.io/plug/packages/plug-packages.yml
  title: ''
  type: Packages
  url: packages/plug-packages.yml
- group: build
  href: https://artifacts.apis.io/plug/packages/plug-packages.yml
  title: ''
  type: SDKs
  url: packages/plug-packages.yml
- group: build
  href: https://artifacts.apis.io/plug/cli/plug-cli.yml
  title: ''
  type: CLI
  url: cli/plug-cli.yml
- group: design
  href: https://artifacts.apis.io/plug/components/plug-components.yml
  title: ''
  type: Components
  url: components/plug-components.yml
- group: start
  href: https://artifacts.apis.io/plug/sandbox/plug-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/plug-sandbox.yml
- group: design
  href: https://artifacts.apis.io/plug/conventions/plug-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plug-conventions.yml
- group: design
  href: https://artifacts.apis.io/plug/conventions/plug-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/plug-conventions.yml
- group: design
  href: https://artifacts.apis.io/plug/errors/plug-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plug-problem-types.yml
- group: build
  href: https://artifacts.apis.io/plug/errors/plug-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/plug-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/plug/lifecycle/plug-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plug-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/plug/lifecycle/plug-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/plug-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/plug/conformance/plug-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plug-conformance.yml
- group: auth
  href: https://artifacts.apis.io/plug/conformance/plug-conformance.yml
  title: ''
  type: Compliance
  url: conformance/plug-conformance.yml
- group: design
  href: https://artifacts.apis.io/plug/asyncapi/plug-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/plug-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/plug/well-known/plug-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plug-well-known.yml
- group: agent
  href: https://artifacts.apis.io/plug/mcp/plug-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/plug-mcp.yml
- group: design
  href: https://artifacts.apis.io/plug/data-model/plug-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plug-data-model.yml
- group: other
  href: https://artifacts.apis.io/plug/overlays/plug-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/plug-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/plug/llms/plug-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plug-llms.txt
- group: agent
  href: https://artifacts.apis.io/plug/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/plug/changelog/plug-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/plug-changelog.yml
created: '2026-07-17'
description: Malga (formerly Plug / plugpagamentos.com) is a Brazilian intelligent payment infrastructure and orchestration platform. It lets companies route transactions across multiple acquirers, payment providers, methods (card, Pix, boleto, wallets such as PicPay and Apple Pay) and anti-fraud engines from a single API, with smart routing/retry flows, tokenization, 3D Secure 2, subscriptions/recurrence, split payments, sellers/payouts and a GraphQL analytics API. Malga is PCI DSS Level 1 compliant and backed by Lightspeed Venture Partners and QED Investors.
image: https://malga.io/images/malga-announcement.webp
layout: provider
modified: '2026-07-20'
name: Malga
nav: Providers
network: true
overview: 'Malga publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including 3DS2 Malga API, Cards API, Charges API, and 16 more. Tagged areas include Company, Payments, Payment Orchestration, Payment Gateway, and Fintech.


  The Malga catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Malga''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, changelog, authentication, and 30 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Malga API Rules
  rule_count: 57
  severity_counts:
    error: 38
    hint: 0
    info: 4
    warn: 15
  slug: plug-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.03
      facet: regulatory
      mean: 19.5
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.14
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 61.8
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/plug/plug-2026-08-17T081311.png
security:
- kind: authentication
  name: Malga Authentication
  slug: plug-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Malga Domain Security
  slug: plug-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Create a customer and charge a card with Malga
  slug: plug-create-and-charge
  url: https://artifacts.apis.io/plug/skills/plug-create-and-charge.md
- name: Set up recurring billing with Malga subscriptions
  slug: plug-subscription-billing
  url: https://artifacts.apis.io/plug/skills/plug-subscription-billing.md
slug: plug
tags:
- Company
- Payments
- Payment Orchestration
- Payment Gateway
- Fintech
- Pix
- Tokenization
- Subscription
- Brazil
website: https://malga.io/
---
