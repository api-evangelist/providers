---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 53.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 114
  human_in_the_loop: 0
  name: Asaas Agentic Access
  operation_count: 213
  slug: asaas-agentic-access
  summary_line: 213 operations · 114 acting
api_count: 2
apis:
- description: Create, retrieve, update, list, and delete customers ("clientes"). The Customer object holds personal/business identifiers (CPF/CNPJ), contact details, address, default notification preferences, and S
  name: Asaas Customers API
  slug: customers
- description: Core billing endpoint for creating individual charges payable by Boleto, Pix, Credit Card, Debit Card, or "undefined" (let the payer choose). Supports capture, refund, partial refund, anticipation, fi
  name: Asaas Charges (Cobranças) API
  slug: charges
- description: Recurring-billing subscriptions with weekly, biweekly, monthly, bimonthly, quarterly, semiannual, and annual cycles. Supports end-date or open-ended schedules, automatic charge generation per cycle, v
  name: Asaas Subscriptions API
  slug: subscriptions
- description: Generate a fixed series of installment charges from a single installment plan - typical for splitting a total amount across N monthly boletos or credit-card charges.
  name: Asaas Installments (Parcelamentos) API
  slug: installments
- description: Endpoints for Pix instant payments - static and dynamic QR codes, Pix keys (CPF/CNPJ/email/phone/random), QR code decoding, transfer via Pix, and the new Pix Automático (recurring authorized Pix debit
  name: Asaas Pix API
  slug: pix
- description: Issue, retrieve, and reconcile Brazilian boleto bancário (bank slip) charges, with configurable fines, interest, discounts, and due-date updates. Includes a webhook event for cancellation of expired s
  name: Asaas Boleto API
  slug: boleto
- description: Tokenize credit cards client-side and process card charges server-side, including pre-authorization (capture later), capture, refund, and 3DS challenge handling. Supports recurring use of tokenized ca
  name: Asaas Credit Card API
  slug: credit-card
- description: Hosted checkout sessions that bundle one or more products / charges into a shareable payment URL. Supports multiple billing types, tax-document collection, and post-payment redirection.
  name: Asaas Checkout API
  slug: checkout
- description: Generate reusable payment links ("links de pagamento") for one-off or recurring collection over WhatsApp, SMS, email, or social. Each link can carry a fixed or buyer-defined amount.
  name: Asaas Payment Links API
  slug: payment-links
- description: Configure split rules on a charge so that the net amount is automatically distributed across one or more wallet IDs at settlement time - the basis for marketplaces and platforms built on Asaas.
  name: Asaas Split Payments API
  slug: split-payments
- description: 'Move funds out of the Asaas digital account: TED to external banks, Pix transfers to keys or banking details, and internal transfers between Asaas accounts, with optional scheduling.'
  name: Asaas Transfers API
  slug: transfers
- description: Pay external bills (boletos, concessionárias, GPS, DARF) from the Asaas digital account, with barcode-line lookup and scheduled execution.
  name: Asaas Bill Payments API
  slug: bill-payments
- description: Anticipate future receivables - boleto, card, and Pix - to receive funds before the original settlement date in exchange for a discount fee. Endpoints simulate, request, and list anticipations.
  name: Asaas Anticipations (Antecipação) API
  slug: anticipations
- description: Create and manage subaccounts under a master account for white-label and BaaS use cases. Supports KYC document submission, activation links, per-subaccount API keys, and consolidated reporting.
  name: Asaas Subaccounts / White-Label API
  slug: subaccounts
- description: Schedule, issue, and retrieve Brazilian electronic invoices (NFS-e) automatically tied to a charge or subscription, including municipal configuration and tax retention setup.
  name: Asaas Invoices (Nota Fiscal) API
  slug: invoices
- description: Hold funds in escrow ("contas de garantia") until a release condition is met, with API-driven release or refund. Common in marketplaces where buyer-protection windows are required.
  name: Asaas Escrow Accounts API
  slug: escrow
- description: Retrieve and dispute credit-card chargebacks, including evidence upload and status retrieval.
  name: Asaas Chargebacks API
  slug: chargebacks
- description: Retrieve the current account balance and the financial statement (extrato) of credits and debits for the Asaas digital account.
  name: Asaas Account Balance & Statement API
  slug: account-balance
- description: Top up Brazilian prepaid mobile lines by carrier and amount, debiting the Asaas account balance.
  name: Asaas Cell Phone Recharge API
  slug: cell-phone-recharge
- description: Event-driven HTTP callbacks for payment, subscription, transfer, anticipation, chargeback, account, and invoice events. Webhooks require a token (auto-generated as of Feb 2026) and Asaas signs request
  name: Asaas Webhooks API
  slug: webhooks
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Anticipation API from Asaas — 1 operation(s) for anticipation.
  name: Asaas Anticipation API
  phrasing_intents:
  - id: simulate-anticipation
    intent: Simulate a payment anticipation
    question: How much will I receive if I anticipate a payment?
  phrasing_ops: 1
  slug: asaas-anticipation-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Assinaturas API from Asaas — 8 operation(s) for assinaturas.
  name: Asaas Assinaturas API
  phrasing_intents:
  - id: criar-nova-assinatura
    intent: Criar uma assinatura recorrente
    question: Como criar uma assinatura mensal para um cliente?
  - id: listar-assinaturas
    intent: Listar assinaturas
    question: Quais assinaturas existem no meu sistema?
  - id: criar-assinatura-com-cartao-de-credito
    intent: Criar uma assinatura com cartão de crédito
    question: Como criar uma assinatura recorrente pagando com cartão de crédito?
  - id: recuperar-uma-unica-assinatura
    intent: Buscar uma assinatura
    question: Como ver os detalhes de uma assinatura?
  - id: atualizar-assinatura-existente
    intent: Update a subscription
    question: Can I change a subscription's cycle or next due date?
  - id: remover-assinatura
    intent: Cancelar uma assinatura
    question: Como cancelar uma assinatura de um cliente?
  - id: criar-configuracao-para-emissao-de-notas-fiscais
    intent: Criar configuração de notas fiscais para uma assinatura
    question: Como configurar emissão de notas fiscais para uma assinatura?
  - id: recuperar-configuracao-para-emissao-de-notas-fiscais
    intent: Ver configuração de notas fiscais da assinatura
    question: Como vejo como as notas fiscais são emitidas para uma assinatura?
  phrasing_ops: 14
  slug: asaas-assinaturas-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Chargeback API from Asaas — 3 operation(s) for chargeback.
  name: Asaas Chargeback API
  phrasing_intents:
  - id: listar-chargebacks
    intent: List chargebacks
    question: Which chargebacks have I opened recently?
  - id: criar-disputa-de-chargeback
    intent: Open a dispute on a chargeback
    question: How do I fight a chargeback by uploading evidence?
  - id: recuperar-um-unico-chargeback
    intent: Get a chargeback on a payment
    question: What is the status of the chargeback on a specific payment?
  phrasing_ops: 3
  slug: asaas-chargeback-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Checkout API from Asaas — 2 operation(s) for checkout.
  name: Asaas Checkout API
  phrasing_intents:
  - id: criar-novo-checkout
    intent: Create a checkout
    question: How do I generate a checkout link for a customer to pay?
  - id: cancelar-um-checkout
    intent: Cancel a checkout
    question: Can I cancel a checkout that hasn't been paid yet?
  phrasing_ops: 2
  slug: asaas-checkout-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Clientes API from Asaas — 4 operation(s) for clientes.
  name: Asaas Clientes API
  phrasing_intents:
  - id: criar-novo-cliente
    intent: Create a customer
    question: How do I add a new customer with their CPF and email?
  - id: listar-clientes
    intent: List customers
    question: How do I find customers by name or email?
  - id: recuperar-um-unico-cliente
    intent: Get a customer
    question: How do I look up one customer by ID?
  - id: atualizar-cliente-existente
    intent: Update a customer
    question: How do I change an existing customer's email or phone?
  - id: remover-cliente
    intent: Delete a customer
    question: How do I permanently remove a customer?
  - id: recuperar-notificacoes-de-um-cliente
    intent: List a customer's notifications
    question: What notifications have been sent to a customer?
  - id: restaurar-cliente-removido
    intent: Restore a deleted customer
    question: How do I bring back a customer I deleted by mistake?
  phrasing_ops: 7
  slug: asaas-clientes-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Consulta Serasa API from Asaas — 2 operation(s) for consulta serasa.
  name: Asaas Consulta Serasa API
  phrasing_intents:
  - id: realizar-consulta
    intent: Run a credit bureau report
    question: How do I check a customer's credit history with Serasa?
  - id: listar-consultas
    intent: List credit bureau reports
    question: Which Serasa credit reports have I requested?
  - id: recuperar-uma-consulta
    intent: Get a credit bureau report
    question: What were the results of a credit bureau report I requested?
  phrasing_ops: 3
  slug: asaas-consulta-serasa-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Conta Escrow API from Asaas — 4 operation(s) for conta escrow.
  name: Asaas Conta Escrow API
  phrasing_intents:
  - id: criar-configuracao-padrao-da-conta-escrow-para-todas-as-subcontas
    intent: Set default escrow settings for all sub-accounts
    question: How do I set the same escrow days-to-expire for every sub-account?
  - id: recuperar-configuracao-padrao-da-conta-escrow
    intent: Get the escrow account default settings
    question: What are the default escrow settings for all sub-accounts?
  - id: salvar-ou-atualizar-configuracao-da-conta-escrow-para-a-subconta
    intent: Save or update a sub-account's escrow settings
    question: How do I change the escrow days-to-expire for one sub-account?
  - id: recuperar-configuracao-da-conta-escrow-para-a-subconta
    intent: Get a sub-account's escrow settings
    question: Is escrow enabled for a particular sub-account?
  - id: encerrar-garantia-da-cobranca-na-conta-escrow
    intent: Close an escrowed guarantee
    question: How do I release the escrowed funds for a guarantee?
  - id: recuperar-garantia-da-cobranca-na-conta-escrow
    intent: Get an escrowed guarantee for a payment
    question: Is a specific payment's guarantee still in escrow?
  phrasing_ops: 6
  slug: asaas-conta-escrow-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Envio de documentos White Label API from Asaas — 3 operation(s) for envio de documentos white label.
  name: Asaas Envio de documentos White Label API
  phrasing_intents:
  - id: verificar-documentos-pendentes
    intent: List my pending documents
    question: Which documents do I still need to send out?
  - id: visualizar-documento-enviado
    intent: View a sent document
    question: How do I open a document I already sent?
  - id: atualizar-documento-enviado
    intent: Replace a sent document
    question: Can I upload a new file for a document I already sent?
  - id: remover-documento-enviado
    intent: Delete a sent document
    question: Can I remove a document I sent by mistake?
  - id: enviar-documentos
    intent: Send a document
    question: How do I send a document to a customer?
  phrasing_ops: 5
  slug: asaas-envio-de-documentos-white-label-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Estornos API from Asaas — 2 operation(s) for estornos.
  name: Asaas Estornos API
  phrasing_intents:
  - id: estornar-boleto
    intent: Refund a bank slip payment
    question: How do I refund a customer's bank slip?
  - id: listar-estornos-de-uma-cobranca
    intent: List refunds on a payment
    question: Which refunds were issued on a payment?
  phrasing_ops: 2
  slug: asaas-estornos-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Extrato API from Asaas — 1 operation(s) for extrato.
  name: Asaas Extrato API
  phrasing_intents:
  - id: recuperar-extrato
    intent: Get a financial transaction statement
    question: How do I pull my account's transaction history?
  phrasing_ops: 1
  slug: asaas-extrato-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Installment API from Asaas — 2 operation(s) for installment.
  name: Asaas Installment API
  phrasing_intents:
  - id: create-installment-with-credit-card
    intent: Create an installment plan with a credit card
    question: How do I bill a customer in several installments with a credit card?
  - id: list-payments-of-a-installment
    intent: List payments of an installment
    question: Which payments have been made on an installment?
  phrasing_ops: 2
  slug: asaas-installment-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Link de pagamentos API from Asaas — 6 operation(s) for link de pagamentos.
  name: Asaas Link de pagamentos API
  phrasing_intents:
  - id: criar-um-link-de-pagamentos
    intent: Create a payment link
    question: How do I create a link customers can pay through?
  - id: listar-links-de-pagamentos
    intent: Listar links de pagamento
    question: Which payment links have I created?
  - id: atualizar-um-link-de-pagamentos
    intent: Update a payment link
    question: Can I change the amount or due date of an existing payment link?
  - id: recuperar-um-unico-link-de-pagamentos
    intent: Get a payment link
    question: What are the details of one payment link?
  - id: remover-um-link-de-pagamentos
    intent: Delete a payment link
    question: How do I permanently remove a payment link?
  - id: adicionar-uma-imagem-a-um-link-de-pagamentos
    intent: Add an image to a payment link
    question: How do I upload an image to a payment link?
  - id: listar-imagens-de-um-link-de-pagamentos
    intent: List images on a payment link
    question: What images are attached to a payment link?
  - id: restaurar-um-link-de-pagamentos
    intent: Restore a deleted payment link
    question: Can I bring back a payment link I deleted?
  phrasing_ops: 11
  slug: asaas-link-de-pagamentos-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Notas fiscais API from Asaas — 4 operation(s) for notas fiscais.
  name: Asaas Notas fiscais API
  phrasing_intents:
  - id: agendar-nota-fiscal
    intent: Schedule a municipal invoice
    question: How do I schedule an ISS invoice for a customer?
  - id: listar-notas-fiscais
    intent: List my issued invoices
    question: Which invoices have I issued so far?
  - id: atualizar-nota-fiscal
    intent: Update an invoice
    question: Can I change the value or taxes on an invoice?
  - id: recuperar-uma-nota-fiscal
    intent: Get one invoice
    question: What are the details of a specific invoice?
  - id: emitir-uma-nota-fiscal
    intent: Issue an invoice
    question: How do I issue an invoice that has already been scheduled?
  - id: cancelar-uma-nota-fiscal
    intent: Cancel an invoice
    question: Can I cancel an invoice that hasn't been issued yet?
  phrasing_ops: 6
  slug: asaas-notas-fiscais-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Pagamento de contas API from Asaas — 4 operation(s) for pagamento de contas.
  name: Asaas Pagamento de contas API
  phrasing_intents:
  - id: criar-um-pagamento-de-conta
    intent: Pay an account with a boleto
    question: How do I make a one-time payment from a bank slip?
  - id: listar-pagamento-de-contas
    intent: List boleto payments
    question: Which boleto payments have I created?
  - id: simular-um-pagamento-de-conta
    intent: Simulate a boleto payment
    question: Can I check what a boleto payment would cost before creating it?
  - id: recuperar-um-unico-pagamento-de-conta
    intent: Get a boleto payment
    question: How do I look up one boleto payment by ID?
  - id: cancelar-pagamento-de-contas
    intent: Cancel a boleto payment
    question: Can I cancel a boleto payment that hasn't been paid yet?
  phrasing_ops: 5
  slug: asaas-pagamento-de-contas-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Parcelamentos API from Asaas — 6 operation(s) for parcelamentos.
  name: Asaas Parcelamentos API
  phrasing_intents:
  - id: criar-parcelamento
    intent: Create an installment plan
    question: How do I split a customer's payment into installments?
  - id: listar-parcelamentos
    intent: List installment plans
    question: Which installment plans have I created?
  - id: recuperar-um-unico-parcelamento
    intent: Get one installment plan
    question: What are the details of a single installment plan?
  - id: remover-parcelamento
    intent: Delete an installment plan
    question: How do I delete an installment plan I no longer need?
  - id: gerar-carne-de-parcelamento
    intent: Generate a payment book for an installment plan
    question: Can I generate a payment book for an installment plan?
  - id: cancelar-cobrancas-de-um-parcelamento
    intent: Cancel pending and overdue installments
    question: How do I cancel the pending and overdue installments of a plan?
  - id: estornar-parcelamento
    intent: Refund an installment plan
    question: How do I refund an installment plan paid by card?
  - id: atualizar-splits-do-parcelamento
    intent: Update splits on an installment plan
    question: How do I change the splits on an installment plan?
  phrasing_ops: 8
  slug: asaas-parcelamentos-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Pix API from Asaas — 6 operation(s) for pix.
  name: Asaas Pix API
  phrasing_intents:
  - id: criar-uma-chave
    intent: Create a PIX key
    question: How do I register a PIX key for my account?
  - id: listar-chaves
    intent: List PIX keys
    question: Which PIX keys have I registered?
  - id: consultar-chave-pix
    intent: Look up a PIX key by value
    question: Is a PIX key already registered on my account?
  - id: recuperar-uma-unica-chave
    intent: Get one PIX key
    question: What type and status does a specific PIX key have?
  - id: remover-chave
    intent: Remove a PIX key
    question: How do I remove a PIX key I no longer use?
  - id: criar-qrcode-estatico
    intent: Create a static PIX QR code
    question: How do I generate a static QR code for a PIX payment?
  - id: deletar-qrcode-estatico
    intent: Delete a static PIX QR code
    question: How do I remove a static PIX QR code?
  - id: consulta-de-fichas-disponiveis-no-balde
    intent: Check available PIX key tokens
    question: How many PIX key tokens are left in my bucket?
  phrasing_ops: 8
  slug: asaas-pix-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Pix Recorrente API from Asaas — 5 operation(s) for pix recorrente.
  name: Asaas Pix Recorrente API
  phrasing_intents:
  - id: listar-recorrencias
    intent: List PIX recurrences
    question: Which PIX recurrences are set up in my Asaas account?
  - id: cancelar-item-de-uma-recorrencia
    intent: Cancel one item in a PIX recurrence
    question: How do I cancel a single installment in a PIX recurrence?
  - id: recuperar-uma-unica-recorrencia
    intent: Get a PIX recurrence
    question: What are the details of one PIX recurrence?
  - id: cancelar-uma-recorrencia
    intent: Cancel a PIX recurrence
    question: How do I cancel a whole PIX recurrence?
  - id: listar-itens-de-uma-recorrencia
    intent: List items of a PIX recurrence
    question: Which installments are in a PIX recurrence?
  phrasing_ops: 5
  slug: asaas-pix-recorrente-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Recargas de celular API from Asaas — 4 operation(s) for recargas de celular.
  name: Asaas Recargas de celular API
  phrasing_intents:
  - id: solicitar-recarga
    intent: Top up a mobile phone
    question: How do I top up a mobile phone with a specific value?
  - id: listar-recargas-de-celular
    intent: List mobile phone top-up orders
    question: Which mobile top-up orders have I placed?
  - id: recuperar-uma-unica-recarga-de-celular
    intent: Get one mobile top-up order
    question: What is the status of one mobile top-up order?
  - id: cancelar-uma-recarga-de-celular
    intent: Cancel a mobile top-up order
    question: Can I cancel a mobile top-up order before it goes through?
  - id: buscar-qual-provedor-o-numero-pertence-e-os-valores-disponiveis-para-recarga
    intent: Check a number's provider and recharge values
    question: Which mobile carrier does a number belong to and what top-up values are available?
  phrasing_ops: 5
  slug: asaas-recargas-de-celular-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Splits API from Asaas — 4 operation(s) for splits.
  name: Asaas Splits API
  phrasing_intents:
  - id: listar-splits-pagos
    intent: List paid splits
    question: Which splits have already been paid out?
  - id: recuperar-um-unico-split-pago
    intent: Get a paid split
    question: How do I look up one split that was already paid?
  - id: listar-splits-recebidos
    intent: List received splits
    question: Which splits have been received by my account?
  - id: recuperar-um-unico-split-recebido
    intent: Get a received split
    question: How do I look up one split that was received?
  phrasing_ops: 4
  slug: asaas-splits-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Subcontas Asaas API from Asaas — 5 operation(s) for subcontas asaas.
  name: Asaas Subcontas Asaas API
  phrasing_intents:
  - id: criar-subconta
    intent: Create a subaccount
    question: How do I create a subaccount for a partner?
  - id: listar-subcontas
    intent: Listar subcontas
    question: Which subaccounts have been created in my Asaas account?
  - id: recuperar-uma-unica-subconta
    intent: Get one subaccount
    question: What are the details of a specific subaccount?
  - id: encerrar-subconta-nao-baas
    intent: Close a non-BaaS subaccount
    question: How do I permanently close a subaccount that isn't a BaaS account?
  - id: criar-chave-de-api-para-uma-subconta
    intent: Create an API key for a subaccount
    question: How do I generate a new API key for a subaccount?
  - id: listar-chaves-de-api-de-uma-subconta
    intent: List a subaccount's API keys
    question: Which API keys exist for a subaccount?
  - id: atualizar-chave-de-api-de-uma-subconta
    intent: Update a subaccount API key
    question: How do I rename or disable an existing subaccount API key?
  - id: excluir-chave-de-api-de-uma-subconta
    intent: Delete a subaccount API key
    question: How do I revoke an API key from a subaccount?
  phrasing_ops: 9
  slug: asaas-subcontas-asaas-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Transfer API from Asaas — 1 operation(s) for transfer.
  name: Asaas Transfer API
  phrasing_intents:
  - id: cancel-a-transfer
    intent: Cancel a scheduled transfer
    question: How do I cancel a transfer I scheduled to send?
  phrasing_ops: 1
  slug: asaas-transfer-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Ações em sandbox API from Asaas — 3 operation(s) for ações em sandbox.
  name: Asaas Ações em sandbox API
  slug: asaas-a-es-em-sandbox-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Antecipações API from Asaas — 5 operation(s) for antecipações.
  name: Asaas Antecipações API
  phrasing_intents:
  - id: solicitar-antecipacao
    intent: Request a cash advance on a payment
    question: How do I get paid early on a customer's invoice?
  - id: listar-antecipacoes
    intent: List my cash advance requests
    question: Which of my cash advances have been approved or declined?
  - id: atualizar-status-da-antecipacao-automatica
    intent: Turn automatic cash advance on or off
    question: How do I enable automatic cash advances?
  - id: recuperar-status-da-antecipacao-automatica
    intent: Check automatic cash advance settings
    question: Is automatic cash advance enabled for my account?
  - id: recuperar-limites-de-antecipacoes
    intent: Check cash advance limits
    question: What is the maximum I can request as a cash advance?
  - id: recuperar-uma-unica-antecipacao
    intent: Get one cash advance
    question: What are the details of one cash advance?
  - id: cancelar-antecipacao
    intent: Cancel a cash advance
    question: Can I cancel a cash advance I requested?
  phrasing_ops: 7
  slug: asaas-antecipa-es-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Cartão de crédito API from Asaas — 2 operation(s) for cartão de crédito.
  name: Asaas Cartão de crédito API
  phrasing_intents:
  - id: salvar-ou-atualizar-configuracao-de-pre-autorizacao
    intent: Set the credit card pre-authorization expiry
    question: How long can a credit card pre-authorization stay valid?
  - id: recuperar-configuracao-de-pre-autorizacao
    intent: Get the credit card pre-authorization settings
    question: What is the current credit card pre-authorization configuration?
  - id: tokenizacao-de-cartao-de-credito
    intent: Tokenize a credit card
    question: How do I tokenize a card to store it for future charges?
  phrasing_ops: 3
  slug: asaas-cart-o-de-cr-dito-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Cobranças API from Asaas — 17 operation(s) for cobranças.
  name: Asaas Cobranças API
  phrasing_intents:
  - id: criar-nova-cobranca
    intent: Criar uma cobrança
    question: Como emitir uma cobrança para um cliente?
  - id: listar-cobrancas
    intent: List a customer's payments
    question: How do I see all payments, past and present?
  - id: criar-cobranca-com-cartao-de-credito
    intent: Criar cobrança com cartão de crédito
    question: Como cobrar um cliente com seu cartão de crédito?
  - id: recuperando-limites-de-cobrancas
    intent: Ver limites de cobrança
    question: Quais são os limites máximos de cobrança?
  - id: simulador-de-vendas
    intent: Simular vendas parceladas
    question: Quanto custa uma venda parcelada?
  - id: recuperar-uma-unica-cobranca
    intent: Buscar uma cobrança
    question: Como ver os detalhes de uma cobrança?
  - id: atualizar-cobranca-existente
    intent: Atualizar uma cobrança
    question: Posso alterar o valor ou vencimento de uma cobrança já emitida?
  - id: excluir-cobranca
    intent: Excluir uma cobrança
    question: Como cancelar uma cobrança antes de vencer?
  phrasing_ops: 20
  slug: asaas-cobran-as-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Cobranças com dados resumidos API from Asaas — 8 operation(s) for cobranças com dados resumidos.
  name: Asaas Cobranças com dados resumidos API
  phrasing_intents:
  - id: criar-nova-cobranca-com-dados-resumidos-na-resposta
    intent: Create a payment with summary data
    question: How do I create a payment with only the summary fields returned?
  - id: listar-cobrancas-com-dados-resumidos
    intent: List payments with summary data
    question: How do I list payments with just the summary fields?
  - id: criar-cobranca-com-cartao-de-credito-com-dados-resumidos-na-resposta
    intent: Charge a customer by card with summary data
    question: How do I charge a customer's card and get only the summary fields back?
  - id: recuperar-uma-unica-cobranca-com-dados-resumidos
    intent: Get one payment with summary data
    question: How do I fetch a single payment when I only need the summary fields?
  - id: atualizar-cobranca-existente-com-dados-resumidos-na-resposta
    intent: Update a payment with summary data
    question: How do I update a payment and get only the summary fields back?
  - id: excluir-cobranca-com-dados-resumidos
    intent: Delete a payment
    question: How do I cancel a charge that never happened?
  - id: capturar-cobranca-com-pre-autorizacao-com-dados-resumidos-na-resposta
    intent: Capture a pre-authorized payment with summary data
    question: How do I capture a pre-authorized payment and get only the summary fields back?
  - id: confirmar-recebimento-em-dinheiro-com-dados-resumidos-na-resposta
    intent: Confirm a cash payment with summary data
    question: How do I confirm a cash payment and get only the summary fields back?
  phrasing_ops: 11
  slug: asaas-cobran-as-com-dados-resumidos-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Configurações de Webhooks API from Asaas — 3 operation(s) for configurações de webhooks.
  name: Asaas Configurações de Webhooks API
  phrasing_intents:
  - id: criar-novo-webhook
    intent: Create a webhook
    question: How do I get Asaas notifications sent to my server?
  - id: listar-webhooks
    intent: List webhooks
    question: Which webhooks are registered on my account?
  - id: recuperar-um-unico-webhook
    intent: Get one webhook
    question: What URL and events does a specific webhook use?
  - id: atualizar-webhook-existente
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: remover-webhook
    intent: Remove a webhook
    question: How do I stop a webhook from firing?
  - id: remover-penalizacao-webhook
    intent: Clear a webhook's penalty
    question: How do I unpenalize a webhook that stopped receiving events?
  phrasing_ops: 6
  slug: asaas-configura-es-de-webhooks-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Documentos de cobranças API from Asaas — 2 operation(s) for documentos de cobranças.
  name: Asaas Documentos de cobranças API
  phrasing_intents:
  - id: fazer-upload-de-documentos-da-cobranca
    intent: Upload a document to a charge
    question: How do I attach a receipt to a charge?
  - id: listar-documentos-de-uma-cobranca
    intent: List documents attached to a charge
    question: Which documents are attached to a charge?
  - id: atualizar-definicoes-de-um-documento-da-cobranca
    intent: Update a charge document's settings
    question: Can I change when a document is available on a charge?
  - id: recuperar-um-unico-documento-da-cobranca
    intent: Get one document from a charge
    question: Can I download a single document attached to a charge?
  - id: excluir-documento-de-uma-cobranca
    intent: Delete a document from a charge
    question: How do I remove a document from a charge?
  phrasing_ops: 5
  slug: asaas-documentos-de-cobran-as-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Informações e personalização da conta API from Asaas — 7 operation(s) for informações e personalização da conta.
  name: Asaas Informações e personalização da conta API
  phrasing_intents:
  - id: excluir-subconta-white-label
    intent: Delete a White Label sub-account
    question: How do I remove a White Label sub-account?
  - id: recuperar-numero-de-conta-no-asaas
    intent: Get my account number
    question: What is my account number in Asaas?
  - id: recuperar-dados-comerciais
    intent: Get my account's commercial details
    question: What company and contact details are on my account?
  - id: atualizar-dados-comerciais
    intent: Update my account's commercial details
    question: How do I change my business name or phone on my account?
  - id: recuperar-taxas-da-conta
    intent: Get my account's fees
    question: What fees apply to my account?
  - id: salvar-personalizacao-da-fatura
    intent: Personalize my invoice
    question: How do I change the colors on my invoice?
  - id: recuperar-configuracoes-de-personalizacao
    intent: Get my checkout personalization settings
    question: What colors and logo are set on my checkout?
  - id: consultar-situacao-cadastral-da-conta
    intent: Check my account's registration status
    question: Is my account registered and in good standing?
  phrasing_ops: 9
  slug: asaas-informa-es-e-personaliza-o-da-conta-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Informações financeiras API from Asaas — 3 operation(s) for informações financeiras.
  name: Asaas Informações financeiras API
  phrasing_intents:
  - id: recuperar-saldo-da-conta
    intent: Get my account balance
    question: How much money is in my Asaas account right now?
  - id: estatisticas-de-cobrancas
    intent: Get total pending and received collection amounts
    question: What's my total value in pending collections?
  - id: recuperar-valores-de-split
    intent: Get split revenue totals
    question: How much revenue has been split to my partners?
  phrasing_ops: 3
  slug: asaas-informa-es-financeiras-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Informações fiscais API from Asaas — 9 operation(s) for informações fiscais.
  name: Asaas Informações fiscais API
  phrasing_intents:
  - id: criar-e-atualizar-informacoes-fiscais
    intent: Set or update fiscal information
    question: How do I set my business's municipal inscription and CNAE?
  - id: recuperar-informacoes-fiscais
    intent: Get my fiscal information
    question: What fiscal information is stored for my business?
  - id: listar-codigos-servicos-federais
    intent: List federal service codes
    question: What federal service codes are available?
  - id: listar-configuracoes-municipais
    intent: List municipal settings
    question: What municipal settings can I configure?
  - id: configurar-portal-emissor-de-notas-fiscais
    intent: Enable or disable the national portal as invoice issuer
    question: Can I turn on the national portal for issuing invoices?
  - id: listar-codigos-nbs
    intent: List NBS service codes
    question: What NBS codes exist for services?
  - id: listar-codigos-de-operadores-de-indicacoes
    intent: List operation indicator codes
    question: What operation indicator codes are there?
  - id: listar-servicos-municipais
    intent: List municipal service codes
    question: What municipal service codes are available?
  phrasing_ops: 10
  slug: asaas-informa-es-fiscais-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Negativações API from Asaas — 8 operation(s) for negativações.
  name: Asaas Negativações API
  phrasing_intents:
  - id: criar-uma-negativacao
    intent: File a dunning request
    question: How do I file a dunning request for a customer's overdue payment?
  - id: listar-negativacoes
    intent: List negativações
    question: Which dunning requests have been sent for a customer's overdue payment?
  - id: listar-cobrancas-disponiveis-para-negativacao
    intent: List overdue payments eligible for dunning
    question: Which overdue payments can I send a dunning request for?
  - id: simular-uma-negativacao
    intent: Simulate a dunning request
    question: What would a dunning request cost for a specific overdue payment?
  - id: recuperar-uma-unica-negativacao
    intent: Get one dunning request
    question: What is the status of a dunning request I filed?
  - id: cancelar-negativacao
    intent: Cancel a dunning request
    question: Can I cancel a dunning request that hasn't started yet?
  - id: reenviar-documentos
    intent: Resend documents for a dunning request
    question: Can I resend the documents for a dunning request that was rejected?
  - id: listar-historico-de-eventos
    intent: List events of a dunning request
    question: What events have happened on a dunning request since it started?
  phrasing_ops: 9
  slug: asaas-negativa-es-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Notificações API from Asaas — 2 operation(s) for notificações.
  name: Asaas Notificações API
  phrasing_intents:
  - id: atualizar-notificacoes-existentes-em-lote
    intent: Update several notifications at once
    question: How do I disable several customer notifications in one request?
  - id: atualizar-notificacao-existente
    intent: Enable or disable a notification
    question: How do I stop sending a customer's overdue payment reminder?
  phrasing_ops: 2
  slug: asaas-notifica-es-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Pix Automático API from Asaas — 5 operation(s) for pix automático.
  name: Asaas Pix Automático API
  phrasing_intents:
  - id: criar-uma-autorizacao-pix-automatico
    intent: Authorize automatic Pix payments
    question: How do I set up automatic Pix payments for a customer?
  - id: listar-autorizacoes-pix-automatico
    intent: List Pix Automático authorizations
    question: Which automatic Pix authorizations have I set up for a customer?
  - id: recuperar-uma-unica-autorizacao-pix-automatico
    intent: Get a Pix Automático authorization
    question: What are the terms of one automatic Pix authorization?
  - id: cancelar-uma-autorizacao-pix-automatico
    intent: Cancel a Pix Automático authorization
    question: How do I stop automatic Pix payments for a customer?
  - id: listar-instrucoes-de-pagamento-pix-automatico
    intent: List automatic Pix payment instructions
    question: Which automatic Pix payment instructions exist for a customer?
  - id: recuperar-uma-unica-instrucao-de-pagamento-pix-automatico
    intent: Get an automatic Pix payment instruction
    question: What are the details of one automatic Pix payment instruction?
  - id: criar-retentativa-de-instrucao-de-pagamento-pix-automatico
    intent: Retry an automatic Pix payment instruction
    question: How do I retry a failed automatic Pix payment instruction?
  phrasing_ops: 7
  slug: asaas-pix-autom-tico-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Registro de Recebíveis API from Asaas — 1 operation(s) for registro de recebíveis.
  name: Asaas Registro de Recebíveis API
  phrasing_intents:
  - id: recuperar-efeito-de-contrato-bloqueando-antecipacao-da-cobranca
    intent: List contract effects blocking a charge's advance
    question: Why can't I advance a charge's due date?
  phrasing_ops: 1
  slug: asaas-registro-de-receb-veis-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Transações Pix API from Asaas — 5 operation(s) for transações pix.
  name: Asaas Transações Pix API
  phrasing_intents:
  - id: decodificar-um-qrcode-para-pagamento
    intent: Decode a PIX QR code for payment
    question: How do I decode a PIX QR code to see what it pays?
  - id: pagar-um-qrcode
    intent: Pay a PIX QR code
    question: How do I pay a PIX QR code for a specific amount?
  - id: listar-transacoes
    intent: List PIX transactions
    question: What PIX transactions have been processed on my account?
  - id: recuperar-uma-unica-transacao
    intent: Get one PIX transaction
    question: How do I look up a single PIX transaction by its ID?
  - id: cancelar-uma-transacao-agendada
    intent: Cancel a scheduled PIX transaction
    question: How do I cancel a PIX transaction that was scheduled for later?
  phrasing_ops: 5
  slug: asaas-transa-es-pix-api
- baseURL: https://api.asaas.com/v3
  baseurl_source: declared
  description: The Transferências API from Asaas — 3 operation(s) for transferências.
  name: Asaas Transferências API
  phrasing_intents:
  - id: transferir-para-conta-de-outra-instituicao-ou-chave-pix
    intent: Transfer money to another bank or Pix key
    question: How do I send money to a recipient's bank account?
  - id: listar-transferencias
    intent: List transfers by date range or type
    question: Which transfers has Asaas made from my account in a given period?
  - id: transferir-para-conta-asaas
    intent: Transfer money to an Asaas wallet
    question: How do I move money into an Asaas wallet?
  - id: recuperar-uma-unica-transferencia
    intent: Get one transfer
    question: What are the details of a single transfer?
  phrasing_ops: 4
  slug: asaas-transfer-ncias-api
artifact_total: 225
asyncapis:
- description: ''
  name: Asaas Webhooks
  slug: asaas-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/asaas/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/asaas/changelog/asaas-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/asaas-changelog.yml
- group: operate
  href: https://artifacts.apis.io/asaas/rate-limits/asaas-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/asaas-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/asaas/well-known/asaas-ajuda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/asaas-ajuda-security.txt
- group: auth
  href: https://artifacts.apis.io/asaas/well-known/asaas-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/asaas-status-security.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://materiais.asaas.com/developers
- group: other
  href: https://artifacts.apis.io/asaas/capabilities/asaas-capability-edges.yml
  title: Asaas Business Capability Map
  type: CapabilityMap
  url: capabilities/asaas-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/asaas/agentic-access/asaas-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/asaas-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/asaas/rules/asaas-rules.yml
  title: ''
  type: Spectral
  url: rules/asaas-rules.yml
- group: design
  href: https://artifacts.apis.io/asaas/json-ld/asaas-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/asaas-context.jsonld
- group: design
  href: https://artifacts.apis.io/asaas/vocabulary/asaas-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/asaas-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/asaas/asyncapi/asaas-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/asaas-webhooks.yml
- group: design
  href: https://artifacts.apis.io/asaas/data-model/asaas-data-model.yml
  title: ''
  type: DataModel
  url: data-model/asaas-data-model.yml
- group: design
  href: https://artifacts.apis.io/asaas/errors/asaas-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/asaas-problem-types.yml
- group: design
  href: https://artifacts.apis.io/asaas/conformance/asaas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/asaas-conformance.yml
- group: agent
  href: https://artifacts.apis.io/asaas/llms/asaas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asaas-llms.txt
- group: agent
  href: https://artifacts.apis.io/asaas/mcp/asaas-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/asaas-mcp.yml
- group: agent
  href: https://artifacts.apis.io/asaas/well-known/asaas-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asaas-well-known.yml
- group: other
  href: https://artifacts.apis.io/asaas/hosts/asaas-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asaas-hosts.yml
- group: build
  href: https://artifacts.apis.io/asaas/integrations/asaas-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/asaas-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/asaas/vendors/asaas-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asaas-vendors.yml
- group: build
  href: https://artifacts.apis.io/asaas/packages/asaas-packages.yml
  title: ''
  type: SDKs
  url: packages/asaas-packages.yml
- group: build
  href: https://artifacts.apis.io/asaas/packages/asaas-packages.yml
  title: ''
  type: Packages
  url: packages/asaas-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.asaas.com/login/auth?customerSignUpOriginChannel=HOME
- group: auth
  href: https://artifacts.apis.io/asaas/authentication/asaas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/asaas-authentication.yml
- group: auth
  href: https://artifacts.apis.io/asaas/security/asaas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asaas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.asaas.com/
- group: start
  title: ''
  type: Signup
  url: https://www.asaas.com/cadastro
- group: docs
  title: ''
  type: Documentation
  url: https://docs.asaas.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.asaas.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.asaas.com/docs/visao-geral
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.asaas.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.asaas.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.asaas.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.asaas.com/precos
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.asaas.com/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asaas.com/politica-de-privacidade
- group: operate
  title: ''
  type: Support
  url: https://central.ajuda.asaas.com/hc/pt-br
- group: operate
  title: ''
  type: HelpCenter
  url: https://central.ajuda.asaas.com/hc/pt-br
- group: company
  title: ''
  type: Blog
  url: https://blog.asaas.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.asaas.com/llms.txt
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/asaas
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/asaas/
coverage:
  checked: '2026-12-07'
  detail: Provider's documentation at https://docs.asaas.com is a JS‑rendered shell with no accessible spec files.
  evidence:
  - status: 200
    url: https://docs.asaas.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25'
description: Asaas is a Brazilian financial-services and payments platform headquartered in Joinville, SC. It operates as a Banco Central-authorized payment institution and simplified credit company (SCD), offering small and medium businesses a digital account ("Conta Asaas") combined with collection, billing, and receivables tooling. The Asaas API (v3) at api.asaas.com is a REST/JSON surface covering Customers, Charges (Cobranças), Subscriptions, Installments, Pix (including Pix Automático recurring), Boleto, Credit Card, Checkout sessions, Payment Links, Split Payments, Transfers, Bill Payments, Anticipation of Receivables, Subaccounts / White-label, Invoices (Nota Fiscal), Escrow, Chargeback handling, Webhooks, and supporting services like Serasa default reporting, cell-phone recharges, and SMS / WhatsApp / email notifications. A full sandbox at sandbox.asaas.com, an Atlassian-hosted status page, a Discord developer community, and an llms.txt-indexed documentation site round out the developer
  experience. Asaas does not publish a first-party SDK on a GitHub org; the ecosystem is served by third-party community SDKs in Node.js, PHP, Python, Go, and Ruby plus e-commerce plugins for WooCommerce, Magento, and Nuvemshop.
features:
- description: Free monthly Conta Asaas with Mastercard debit card and unlimited internal transfers, positioned as a banking layer for SMBs.
  name: Digital Account
- description: Recurring authorized Pix debits for subscription-style billing in BRL, publicly released January 2026 alongside webhook support.
  name: Pix Automático
- description: Native marketplace splitting that distributes settled funds across multiple wallet IDs per charge.
  name: Split Payments
- description: On-demand or automatic anticipation of boleto, card, and Pix receivables against a discount fee.
  name: Anticipation of Receivables
- description: Create and KYC subaccounts via API for white-label and BaaS platforms; each subaccount has its own API key.
  name: White-Label Subaccounts
- description: Built-in notification engine over SMS, email, WhatsApp, and voice bot to chase overdue invoices; Asaas advertises ~80% default reduction.
  name: Automated Dunning
- description: Funds-in-guarantee accounts release on API-driven conditions for marketplace buyer protection.
  name: Escrow Accounts
- description: Schedule and issue Brazilian municipal NFS-e tied to a charge or subscription with tax-retention configuration.
  name: NFS-e Issuance
- description: Optional default reporting and credit-score lookups via Serasa tied to customer records.
  name: Serasa Reporting
- description: Full-feature sandbox.asaas.com environment for end-to-end integration testing before production.
  name: Sandbox
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/asaas.png
integrations:
- description: Official Asaas plugin for WordPress / WooCommerce stores.
  name: WooCommerce
- description: Asaas extension for Magento 2 storefronts.
  name: Magento
- description: Native Asaas integration for Nuvemshop / Tiendanube Brazilian merchants.
  name: Nuvemshop
- description: No-code automation marketplace with Asaas triggers and actions for connecting to hundreds of SaaS tools.
  name: Pluga
- description: Community Zapier integrations bridge Asaas events to thousands of downstream apps.
  name: Zapier
json_schemas:
- name: AccountDocumentDeleteResponseDTO
  property_count: 2
  slug: asaas-account-document-delete-response-dto
- name: AccountDocumentGetResponseDTO
  property_count: 2
  slug: asaas-account-document-get-response-dto
- name: AccountDocumentSaveRequestDTO
  property_count: 2
  slug: asaas-account-document-save-request-dto
- name: AccountDocumentShowResponseDTO
  property_count: 2
  slug: asaas-account-document-show-response-dto
- name: AccountDocumentUpdateRequestDTO
  property_count: 1
  slug: asaas-account-document-update-request-dto
- name: AccountInfoGetResponseDTO
  property_count: 23
  slug: asaas-account-info-get-response-dto
- name: AccountInfoSaveRequestDTO
  property_count: 16
  slug: asaas-account-info-save-request-dto
- name: AnticipationConfigurationGetResponseDTO
  property_count: 1
  slug: asaas-anticipation-configuration-get-response-dto
- name: AnticipationConfigurationUpdateRequestDTO
  property_count: 1
  slug: asaas-anticipation-configuration-update-request-dto
- name: AnticipationGetResponseDTO
  property_count: 14
  slug: asaas-anticipation-get-response-dto
- name: AnticipationLimitsResponseDTO
  property_count: 2
  slug: asaas-anticipation-limits-response-dto
- name: AnticipationListResponseDTO
  property_count: 6
  slug: asaas-anticipation-list-response-dto
- name: AnticipationSaveRequestDTO
  property_count: 3
  slug: asaas-anticipation-save-request-dto
- name: AnticipationSimulateRequestDTO
  property_count: 2
  slug: asaas-anticipation-simulate-request-dto
- name: AnticipationSimulateResponseDTO
  property_count: 10
  slug: asaas-anticipation-simulate-response-dto
- name: BillCancelRequestDTO
  property_count: 0
  slug: asaas-bill-cancel-request-dto
- name: BillGetResponseDTO
  property_count: 18
  slug: asaas-bill-get-response-dto
- name: BillListResponseDTO
  property_count: 6
  slug: asaas-bill-list-response-dto
- name: BillSaveRequestDTO
  property_count: 9
  slug: asaas-bill-save-request-dto
- name: BillSimulateRequestDTO
  property_count: 2
  slug: asaas-bill-simulate-request-dto
- name: BillSimulateResponseDTO
  property_count: 3
  slug: asaas-bill-simulate-response-dto
- name: ChargebackListResponseDTO
  property_count: 6
  slug: asaas-chargeback-list-response-dto
- name: ChargebackSaveDisputeRequestDTO
  property_count: 1
  slug: asaas-chargeback-save-dispute-request-dto
- name: ChargebackSaveDisputeResponseDTO
  property_count: 3
  slug: asaas-chargeback-save-dispute-response-dto
- name: CheckoutSessionCancelRequestDTO
  property_count: 0
  slug: asaas-checkout-session-cancel-request-dto
- name: CheckoutSessionResponseDTO
  property_count: 13
  slug: asaas-checkout-session-response-dto
- name: CheckoutSessionSaveRequestDTO
  property_count: 10
  slug: asaas-checkout-session-save-request-dto
- name: CreditBureauReportGetResponseDTO
  property_count: 6
  slug: asaas-credit-bureau-report-get-response-dto
- name: CreditBureauReportListResponseDTO
  property_count: 6
  slug: asaas-credit-bureau-report-list-response-dto
- name: CreditBureauReportSaveRequestDTO
  property_count: 2
  slug: asaas-credit-bureau-report-save-request-dto
- name: CreditCardPreAuthorizationConfigRequestDTO
  property_count: 1
  slug: asaas-credit-card-pre-authorization-config-request-dto
- name: CreditCardPreAuthorizationConfigResponseDTO
  property_count: 1
  slug: asaas-credit-card-pre-authorization-config-response-dto
- name: CreditCardTokenizeRequestDTO
  property_count: 4
  slug: asaas-credit-card-tokenize-request-dto
- name: CreditCardTokenizeResponseDTO
  property_count: 3
  slug: asaas-credit-card-tokenize-response-dto
- name: CustomerDeleteResponseDTO
  property_count: 2
  slug: asaas-customer-delete-response-dto
- name: CustomerGetResponseDTO
  property_count: 24
  slug: asaas-customer-get-response-dto
- name: CustomerListResponseDTO
  property_count: 6
  slug: asaas-customer-list-response-dto
- name: CustomerSaveRequestDTO
  property_count: 20
  slug: asaas-customer-save-request-dto
- name: CustomerUpdateRequestDTO
  property_count: 20
  slug: asaas-customer-update-request-dto
- name: FinanceBalanceResponseDTO
  property_count: 1
  slug: asaas-finance-balance-response-dto
- name: FinanceGetPaymentStatisticsResponseDTO
  property_count: 3
  slug: asaas-finance-get-payment-statistics-response-dto
- name: FinanceGetSplitStatisticsResponseDTO
  property_count: 2
  slug: asaas-finance-get-split-statistics-response-dto
- name: FinancialTransactionListResponseDTO
  property_count: 6
  slug: asaas-financial-transaction-list-response-dto
- name: FiscalInfoGetResponseDTO
  property_count: 18
  slug: asaas-fiscal-info-get-response-dto
- name: FiscalInfoListInvoiceNbsCodesResponseDTO
  property_count: 6
  slug: asaas-fiscal-info-list-invoice-nbs-codes-response-dto
- name: FiscalInfoListMunicipalServicesResponseDTO
  property_count: 6
  slug: asaas-fiscal-info-list-municipal-services-response-dto
- name: FiscalInfoMunicipalOptionsGetResponseDTO
  property_count: 13
  slug: asaas-fiscal-info-municipal-options-get-response-dto
- name: FiscalInfoOperationIndicatorCodeListResponseDTO
  property_count: 6
  slug: asaas-fiscal-info-operation-indicator-code-list-response-dto
- name: FiscalInfoSaveRequestDTO
  property_count: 18
  slug: asaas-fiscal-info-save-request-dto
- name: InstallmentDeletePaymentsResponseDTO
  property_count: 3
  slug: asaas-installment-delete-payments-response-dto
- name: InstallmentDeleteResponseDTO
  property_count: 2
  slug: asaas-installment-delete-response-dto
- name: InstallmentGetResponseDTO
  property_count: 20
  slug: asaas-installment-get-response-dto
- name: InstallmentListResponseDTO
  property_count: 6
  slug: asaas-installment-list-response-dto
- name: InstallmentSaveRequestDTO
  property_count: 14
  slug: asaas-installment-save-request-dto
- name: InstallmentUpdateSplitRequestDTO
  property_count: 1
  slug: asaas-installment-update-split-request-dto
- name: InvoiceCancelRequestDTO
  property_count: 1
  slug: asaas-invoice-cancel-request-dto
- name: InvoiceGetResponseDTO
  property_count: 25
  slug: asaas-invoice-get-response-dto
- name: InvoiceListResponseDTO
  property_count: 6
  slug: asaas-invoice-list-response-dto
- name: InvoicePathIdRequestDTO
  property_count: 0
  slug: asaas-invoice-path-id-request-dto
- name: InvoiceSaveRequestDTO
  property_count: 14
  slug: asaas-invoice-save-request-dto
- name: InvoiceUpdateRequestDTO
  property_count: 8
  slug: asaas-invoice-update-request-dto
- name: MobilePhoneRechargeFindProviderResponseDTO
  property_count: 2
  slug: asaas-mobile-phone-recharge-find-provider-response-dto
- name: MobilePhoneRechargeGetRequestDTO
  property_count: 0
  slug: asaas-mobile-phone-recharge-get-request-dto
- name: MobilePhoneRechargeGetResponseDTO
  property_count: 6
  slug: asaas-mobile-phone-recharge-get-response-dto
- name: MobilePhoneRechargeListResponseDTO
  property_count: 6
  slug: asaas-mobile-phone-recharge-list-response-dto
- name: MobilePhoneRechargeSaveRequestDTO
  property_count: 2
  slug: asaas-mobile-phone-recharge-save-request-dto
- name: MyAccountGetAccountFeesResponseDTO
  property_count: 7
  slug: asaas-my-account-get-account-fees-response-dto
- name: NotificationBatchUpdateRequestDTO
  property_count: 2
  slug: asaas-notification-batch-update-request-dto
- name: NotificationBatchUpdateResponseDTO
  property_count: 1
  slug: asaas-notification-batch-update-response-dto
- name: NotificationGetResponseDTO
  property_count: 13
  slug: asaas-notification-get-response-dto
- name: NotificationListResponseDTO
  property_count: 6
  slug: asaas-notification-list-response-dto
- name: NotificationUpdateRequestDTO
  property_count: 8
  slug: asaas-notification-update-request-dto
- name: PaymentBankSlipRefundResponseDTO
  property_count: 1
  slug: asaas-payment-bank-slip-refund-response-dto
- name: PaymentChargebackResponseDTO
  property_count: 12
  slug: asaas-payment-chargeback-response-dto
- name: PaymentCheckoutConfigGetResponseDTO
  property_count: 8
  slug: asaas-payment-checkout-config-get-response-dto
- name: PaymentCheckoutConfigSaveRequestDTO
  property_count: 5
  slug: asaas-payment-checkout-config-save-request-dto
- name: PaymentDocumentDeleteResponseDTO
  property_count: 2
  slug: asaas-payment-document-delete-response-dto
- name: PaymentDocumentGetResponseDTO
  property_count: 7
  slug: asaas-payment-document-get-response-dto
- name: PaymentDocumentListResponseDTO
  property_count: 6
  slug: asaas-payment-document-list-response-dto
- name: PaymentDocumentSaveRequestDTO
  property_count: 3
  slug: asaas-payment-document-save-request-dto
- name: PaymentDocumentUpdateRequestDTO
  property_count: 2
  slug: asaas-payment-document-update-request-dto
- name: PaymentDunningCancelResponseDTO
  property_count: 16
  slug: asaas-payment-dunning-cancel-response-dto
- name: PaymentDunningListPartialPaymentsResponseDTO
  property_count: 6
  slug: asaas-payment-dunning-list-partial-payments-response-dto
- name: PaymentDunningPaymentsAvailableForDunningResponseDTO
  property_count: 6
  slug: asaas-payment-dunning-payments-available-for-dunning-response-dto
- name: PaymentDunningSaveDocumentsResponseDTO
  property_count: 16
  slug: asaas-payment-dunning-save-documents-response-dto
- name: PaymentDunningSaveRequestDTO
  property_count: 13
  slug: asaas-payment-dunning-save-request-dto
- name: PaymentDunningShowResponseDTO
  property_count: 16
  slug: asaas-payment-dunning-show-response-dto
- name: PaymentGetResponseDTO
  property_count: 45
  slug: asaas-payment-get-response-dto
- name: PaymentLeanGetResponseDTO
  property_count: 34
  slug: asaas-payment-lean-get-response-dto
- name: PaymentLeanSaveWithCreditCardResponseDTO
  property_count: 35
  slug: asaas-payment-lean-save-with-credit-card-response-dto
- name: PaymentLinkGetResponseDTO
  property_count: 17
  slug: asaas-payment-link-get-response-dto
- name: PaymentLinkSaveRequestDTO
  property_count: 13
  slug: asaas-payment-link-save-request-dto
- name: PaymentLinkUpdateRequestDTO
  property_count: 13
  slug: asaas-payment-link-update-request-dto
- name: PaymentPathIdRequestDTO
  property_count: 0
  slug: asaas-payment-path-id-request-dto
- name: PaymentPixQrCodeResponseDTO
  property_count: 4
  slug: asaas-payment-pix-qr-code-response-dto
- name: PaymentRefundListResponseDTO
  property_count: 6
  slug: asaas-payment-refund-list-response-dto
- name: PaymentSplitGetResponseDTO
  property_count: 13
  slug: asaas-payment-split-get-response-dto
- name: PaymentSplitListResponseDTO
  property_count: 6
  slug: asaas-payment-split-list-response-dto
- name: PaymentSplitReceivedGetResponseDTO
  property_count: 13
  slug: asaas-payment-split-received-get-response-dto
- name: PaymentSplitReceivedListResponseDTO
  property_count: 6
  slug: asaas-payment-split-received-list-response-dto
- name: PixAddressKeyExternalGetResponseDTO
  property_count: 6
  slug: asaas-pix-address-key-external-get-response-dto
- name: PixAddressKeyGetResponseDTO
  property_count: 8
  slug: asaas-pix-address-key-get-response-dto
- name: PixAutomaticRecurringPaymentInstructionGetResponseDTO
  property_count: 9
  slug: asaas-pix-automatic-recurring-payment-instruction-get-response-dto
- name: PixAutomaticRecurringPaymentInstructionListResponseDTO
  property_count: 6
  slug: asaas-pix-automatic-recurring-payment-instruction-list-response-dto
- name: PixAutomaticRecurringPaymentInstructionSaveRetryRequestDTO
  property_count: 1
  slug: asaas-pix-automatic-recurring-payment-instruction-save-retry-request-dto
- name: PixQrCodeDecodeRequestDTO
  property_count: 3
  slug: asaas-pix-qr-code-decode-request-dto
- name: PixQrCodeDecodeResponseDTO
  property_count: 21
  slug: asaas-pix-qr-code-decode-response-dto
- name: PixQrCodeDeleteResponseDTO
  property_count: 2
  slug: asaas-pix-qr-code-delete-response-dto
- name: PixQrCodeSaveRequestDTO
  property_count: 8
  slug: asaas-pix-qr-code-save-request-dto
- name: PixQrCodeSaveResponseDTO
  property_count: 7
  slug: asaas-pix-qr-code-save-response-dto
- name: PixReceiverAutomaticRecurringAuthorizationGetResponseDTO
  property_count: 20
  slug: asaas-pix-receiver-automatic-recurring-authorization-get-response-dto
- name: PixReceiverAutomaticRecurringAuthorizationListResponseDTO
  property_count: 6
  slug: asaas-pix-receiver-automatic-recurring-authorization-list-response-dto
- name: PixReceiverAutomaticRecurringAuthorizationSaveRequestDTO
  property_count: 11
  slug: asaas-pix-receiver-automatic-recurring-authorization-save-request-dto
- name: PixRecurringTransactionCancelItemRequestDTO
  property_count: 0
  slug: asaas-pix-recurring-transaction-cancel-item-request-dto
- name: PixRecurringTransactionGetItemResponseDTO
  property_count: 9
  slug: asaas-pix-recurring-transaction-get-item-response-dto
- name: PixRecurringTransactionGetResponseDTO
  property_count: 10
  slug: asaas-pix-recurring-transaction-get-response-dto
- name: PixRecurringTransactionListResponseDTO
  property_count: 6
  slug: asaas-pix-recurring-transaction-list-response-dto
- name: PixTokenBucketGetAddressKeyResponseDTO
  property_count: 2
  slug: asaas-pix-token-bucket-get-address-key-response-dto
- name: PixTransactionGetResponseDTO
  property_count: 28
  slug: asaas-pix-transaction-get-response-dto
- name: PixTransactionListResponseDTO
  property_count: 6
  slug: asaas-pix-transaction-list-response-dto
- name: ReceivableRegistrationResponseDTO
  property_count: 6
  slug: asaas-receivable-registration-response-dto
- name: RecurringPixTransactionListItemsResponseDTO
  property_count: 1
  slug: asaas-recurring-pix-transaction-list-items-response-dto
- name: RecurringPixTransactionPathIdRequestDTO
  property_count: 0
  slug: asaas-recurring-pix-transaction-path-id-request-dto
- name: TransferGetResponseDTO
  property_count: 19
  slug: asaas-transfer-get-response-dto
- name: TransferListResponseDTO
  property_count: 6
  slug: asaas-transfer-list-response-dto
- name: TransferSaveInternalTransferRequestDTO
  property_count: 3
  slug: asaas-transfer-save-internal-transfer-request-dto
- name: TransferSaveInternalTransferResponseDTO
  property_count: 20
  slug: asaas-transfer-save-internal-transfer-response-dto
- name: TransferSaveRequestDTO
  property_count: 9
  slug: asaas-transfer-save-request-dto
- name: WalletShowResponseDTO
  property_count: 6
  slug: asaas-wallet-show-response-dto
- name: WebhookConfigGetResponseDTO
  property_count: 11
  slug: asaas-webhook-config-get-response-dto
- name: WebhookConfigSaveRequestDTO
  property_count: 9
  slug: asaas-webhook-config-save-request-dto
jsonld:
- class_count: 120
  name: Asaas Context
  property_count: 184
  slug: asaas-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.asaas.com over HTTP.
  name: Asaas MCP Server
  slug: asaas
modified: '2026-05-25'
name: Asaas
nav: Providers
network: true
overview: 'Asaas publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 57 APIs, including Anticipation API, Assinaturas API, Chargeback API, and 54 more. Tagged areas include Payments, Billing, Subscription, Pix, and Boleto.


  The Asaas catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Asaas'' developer surface includes changelog, authentication, signup flow, documentation, API reference, getting-started guide, sandbox, and 36 more developer resources.'
random_paper: 1
rate_limits:
- limit_count: 2
  name: Asaas Rate Limits
  slug: asaas-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Asaas API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 7
  slug: asaas-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 19.5
      score: 14.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.66
  coverage:
    artifact_dirs: 34
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 54.1
    discoverability: 80.0
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 37
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/asaas/asaas-2026-06-20T172451.png
security:
- kind: authentication
  name: Asaas Authentication
  slug: asaas-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Asaas Domain Security
  slug: asaas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: asaas-create-and-cancel-checkout
  slug: asaas-create-and-cancel-checkout
  url: https://artifacts.apis.io/asaas/skills/asaas-create-and-cancel-checkout.md
- name: asaas-create-and-retrieve-charge
  slug: asaas-create-and-retrieve-charge
  url: https://artifacts.apis.io/asaas/skills/asaas-create-and-retrieve-charge.md
- name: asaas-create-and-retrieve-customer
  slug: asaas-create-and-retrieve-customer
  url: https://artifacts.apis.io/asaas/skills/asaas-create-and-retrieve-customer.md
- name: asaas-create-pix-key-and-static-qrcode
  slug: asaas-create-pix-key-and-static-qrcode
  url: https://artifacts.apis.io/asaas/skills/asaas-create-pix-key-and-static-qrcode.md
- name: asaas-transferir-para-conta-e-recuperar
  slug: asaas-transferir-para-conta-e-recuperar
  url: https://artifacts.apis.io/asaas/skills/asaas-transferir-para-conta-e-recuperar.md
slug: asaas
solutions:
- description: Free Brazilian digital account with debit card targeted at MEIs and SMBs.
  name: Conta Asaas (Digital Account)
- description: The core billing product covering boleto, Pix, and card via a single API and UI.
  name: Cobranças (Charges)
- description: Subaccount-based product for partners building branded payments experiences on top of Asaas.
  name: Whitelabel / BaaS
- description: Checkout / payment-link product for accepting payments without a full integration.
  name: Asaas Pay
tags:
- Payments
- Billing
- Subscription
- Pix
- Boleto
- Credit Cards
- Checkout
- Split Payments
- Webhook
- Digital Account
- Receivables
- Invoicing
- Brazil
- Fintech
- Small Business
use_cases:
- description: Subscriptions API plus Pix Automático, boleto, or card to bill Brazilian SaaS customers in BRL with automated dunning.
  name: Recurring SaaS Billing
- description: Split Payments + Subaccounts + Escrow let marketplaces collect, hold, and disburse to sellers natively in BRL.
  name: Marketplace Settlement
- description: Service businesses (clinics, schools, gyms) automate billing, NFS-e issuance, and overdue-payment chasing via the Asaas dunning engine.
  name: Service-Business Collections
- description: ISVs embed Asaas under their brand using Subaccounts, KYC, and per-account API keys to ship a payments product without a banking stack.
  name: White-Label / BaaS
- description: Checkout sessions and payment links plug into custom storefronts and supported plugins for one-click Pix / boleto / card.
  name: E-commerce Checkout
website: https://www.asaas.com/
---
