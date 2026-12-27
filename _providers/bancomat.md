---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    cli: half
    consent_identity: false
    delegated_identity: documented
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
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 0
  name: Bancomat Agentic Access
  operation_count: 131
  slug: bancomat-agentic-access
  summary_line: 131 operations · 58 acting
api_count: 4
apis:
- description: BANCOMAT Pay is a mobile payment service enabling Italian consumers to make e-commerce purchases and P2P transfers through a smartphone app linked to their bank account by phone number and IBAN. Merch
  name: BANCOMAT Pay
  slug: bancomat-pay
- baseURL: https://api.flowpay.it/v2
  baseurl_source: contract
  description: Manage accounts
  name: Bancomat Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List the user's accounts
    question: Which bank accounts does the user have access to?
  - id: createAisConsentSession
    intent: Start an account consent session
    question: How do I let a user grant consent to access their accounts?
  - id: getAccount
    intent: Get an account's details
    question: What are the details of a specific account?
  phrasing_ops: 3
  slug: bancomat-accounts-api
- baseURL: https://app.flowpay.it/api
  baseurl_source: declared
  description: Endpoint per il servizio di AIS in cui è possbile ottenere informazioni di un account o semplicemente un check iban
  name: Bancomat AIS Service API
  phrasing_intents:
  - id: postAis
    intent: Start a one-time AIS session
    question: How do I get a single-use link to read a customer's bank accounts?
  - id: getAisCheckIbanByIbanByVatCode
    intent: Check an IBAN against a VAT code
    question: Is this IBAN linked to the VAT number I have?
  - id: getAisByAisSessionID
    intent: Get an AIS session's status
    question: What is the current status of my AIS session?
  phrasing_ops: 3
  slug: bancomat-ais-service-api
- baseURL: https://api.flowpay.it/v2
  baseurl_source: contract
  description: Manage authentication
  name: Bancomat Authentication API
  phrasing_intents:
  - id: GetAccessToken
    intent: Get or refresh an OAuth access token
    question: How do I get an access token for the FlowPay API?
  - id: GetTokenInfo
    intent: Check an access token's details
    question: How do I verify an access token is still valid?
  phrasing_ops: 2
  slug: bancomat-authentication-api
- baseURL: https://app.flowpay.it/api
  baseurl_source: declared
  conformant_ops: 2
  description: Banche conformi allo standard PSD2
  name: Bancomat Banche API
  phrasing_intents:
  - id: getBanks
    intent: List banks available for payments
    question: Which banks can I send payments to?
  - id: getBanksByFlowpayID
    intent: Get a bank by its FlowPay ID
    question: How do I look up a bank by its FlowPay ID?
  phrasing_ops: 2
  slug: bancomat-banche-api
- baseURL: https://api.flowpay.it/v2
  baseurl_source: contract
  conformant_ops: 2
  description: Banks informations
  name: Bancomat Banks API
  phrasing_intents:
  - id: getBanks
    intent: List banks supported by FlowPay
    question: Which banks can I send payments to with FlowPay?
  - id: getBank
    intent: Get a bank's details
    question: What details are available for a specific bank?
  phrasing_ops: 2
  slug: bancomat-banks-api
- baseURL: https://app.flowpay.it/api
  baseurl_source: declared
  description: 'Questo endpoint consente di effettuare pagamenti bulk di documenti di diversi tipi. <br> Nota: l''API di questo endpoint non richiede scope specifici, il token di autorizzazione utilizzato deve avere a'
  name: Bancomat Bulk API
  phrasing_intents:
  - id: getByTenantIDBulk
    intent: List a tenant's bulk documents
    question: Which bulk documents belong to a particular tenant?
  - id: postByTenantIDBulk
    intent: Create a bulk document for a tenant
    question: How do I create a bulk payment document for a specific tenant?
  - id: deleteByTenantIDBulkByFingerprint
    intent: Delete a tenant's bulk document
    question: How do I delete a bulk payment document for a specific tenant?
  - id: getByTenantIDBulkByFingerprint
    intent: Get a tenant's bulk document
    question: What are the details of a bulk document for a given tenant?
  - id: createBulkPayment
    intent: Create a bulk payment document
    question: How do I create a bulk payment document from several document fingerprints?
  - id: listBulkPayments
    intent: List all bulk documents
    question: Which bulk payments exist across all tenants?
  - id: getBulkPayment
    intent: Get a bulk payment document
    question: What are the details of a bulk payment by its fingerprint?
  - id: deleteBulkPayment
    intent: Delete a bulk payment document
    question: How do I delete a bulk payment document?
  phrasing_ops: 8
  slug: bancomat-bulk-api
- baseURL: https://app.flowpay.it/api
  baseurl_source: declared
  description: 'Questo endpoint consente di concatenare i pagamenti tra diversi documenti, automatizzando il pagamento di una fattura utilizzando l''importo ricevuto da un''altra fattura attiva. <br> Nota: L''API per qu'
  name: Bancomat Chain API
  phrasing_intents:
  - id: getByTenantIDChain
    intent: List chain documents for a tenant
    question: Which chain documents belong to a given tenant?
  - id: postByTenantIDChain
    intent: Create a chain document for a tenant
    question: How do I create a chain document for a specific tenant?
  - id: getByTenantIDChainByFingerprint
    intent: Get a chain document for a tenant
    question: How do I look up one chain document by fingerprint for a tenant?
  - id: createChainPayment
    intent: Create a chain document
    question: How do I create a chain document linking a target to a trigger?
  - id: listChainPayments
    intent: List all chain documents
    question: Can I list every chain document across all tenants?
  - id: getChainPayment
    intent: Get a chain document
    question: How do I fetch one chain document by fingerprint?
  phrasing_ops: 6
  slug: bancomat-chain-api
- baseURL: https://api.flowpay.it/v2
  baseurl_source: contract
  description: This endpoint allows managing checkout sessions any document client has access to
  name: Bancomat Checkout API
  phrasing_intents:
  - id: createCheckout
    intent: Create a checkout for a document
    question: How do I create a checkout for a document the user needs to pay?
  - id: getCheckout
    intent: Get a checkout's details
    question: What are the details of a checkout I created?
  - id: deleteCheckout
    intent: Delete an unpaid checkout
    question: How do I delete a checkout that hasn't been paid yet?
  phrasing_ops: 3
  slug: bancomat-checkout-api
- baseURL: https://app.flowpay.it/api
  baseurl_source: declared
  description: Gestione del consenso per l'accesso ai dati bancari
  name: Bancomat Consent API
  phrasing_intents:
  - id: getByTenantIDConsents
    intent: List a tenant's bank consents
    question: Which bank consents has a tenant granted?
  - id: postByTenantIDConsents
    intent: Request a bank connection consent
    question: How do I get a user to consent to a bank connection?
  phrasing_ops: 2
  slug: bancomat-consent-api
- baseURL: https://api.flowpay.it/v2
  baseurl_source: contract
  description: Manage construction sites and related entities lifecycle
  name: Bancomat Construction API
  phrasing_intents:
  - id: addSiteWorker
    intent: Add a worker to a construction site
    question: How do I associate a worker with a construction site?
  - id: getWorkers
    intent: List workers on construction contracts
    question: Which workers are assigned to my construction contracts?
  - id: acceptSiteAssignment
    intent: Accept a construction site assignment
    question: How does a worker accept an assignment to a construction site?
  - id: withdrawFromSite
    intent: Withdraw from a construction contract
    question: Can a worker or site owner leave a construction contract?
  - id: createConstructionSite
    intent: Open a new construction site
    question: How do I open a new construction site?
  - id: getConstructionSites
    intent: List construction sites
    question: What construction sites do I manage?
  - id: getConstructionSite
    intent: Get a construction site's details
    question: What are the details of a specific construction site?
  - id: createQuote
    intent: Create a quote for a construction site
    question: How do I create a quote for a construction site?
  phrasing_ops: 12
  slug: bancomat-construction-api
- baseURL: https://api.flowpay.it/v2
  baseurl_source: contract
  description: The Constructions API from Bancomat — 1 operation(s) for constructions.
  name: Bancomat Constructions API
  phrasing_intents:
  - id: cashout
    intent: Cash out residual money from a site
    question: How do I withdraw the leftover money from a construction site wallet?
  phrasing_ops: 1
  slug: bancomat-constructions-api
- baseURL: https://app.flowpay.it/api
  baseurl_source: declared
  description: The Conti API from Bancomat — 1 operation(s) for conti.
  name: Bancomat Conti API
  phrasing_intents:
  - id: getByTenantIDAccounts
    intent: List accounts for a tenant
    question: Which accounts belong to a particular business tenant?
  phrasing_ops: 1
  slug: bancomat-conti-api
- baseURL: https://api.flowpay.it/v2
  baseurl_source: contract
  description: CRUD operations on documents
  name: Bancomat Documents API
  phrasing_intents:
  - id: createCreditNote
    intent: Issue a credit note
    question: How do I issue a credit note to a customer?
  - id: getCreditNotes
    intent: List credit notes
    question: Which credit notes have I issued?
  - id: getCreditNote
    intent: Get a credit note
    question: What are the details of a credit note?
  - id: deleteCreditNote
    intent: Delete a credit note
    question: Can I delete a credit note I issued?
  - id: createInvoice
    intent: Create an invoice
    question: How do I create an invoice for a customer?
  - id: getInvoices
    intent: List invoices
    question: Which invoices have I sent?
  - id: getInvoice
    intent: Get an invoice
    question: What are the details of an invoice?
  - id: pagopaPayment
    intent: Upload a pagoPA payment notice
    question: How do I upload a pagoPA payment notice?
  phrasing_ops: 16
  slug: bancomat-documents-api
- baseURL: https://app.flowpay.it/api
  baseurl_source: declared
  description: The Fatture API from Bancomat — 3 operation(s) for fatture.
  name: Bancomat Fatture API
  phrasing_intents:
  - id: getByTenantIDInvoices
    intent: List a tenant's invoices
    question: Which invoices have been uploaded for a tenant?
  - id: postByTenantIDInvoices
    intent: Create an invoice
    question: How do I upload a new invoice for a tenant?
  - id: getByTenantIDInvoicesPreferences
    intent: Get a tenant's invoice preferences
    question: What default accounts are set for invoicing?
  - id: putByTenantIDInvoicesPreferences
    intent: Set a tenant's invoice preferences
    question: How do I change the default accounts for invoicing?
  - id: deleteByTenantIDInvoicesByFingerprint
    intent: Delete an invoice
    question: How do I delete an invoice I uploaded?
  - id: getByTenantIDInvoicesByFingerprint
    intent: Get an invoice by fingerprint
    question: How do I look up an invoice by its fingerprint?
  - id: patchByTenantIDInvoicesByFingerprint
    intent: Update an invoice's terms or IBAN
    question: How do I change the due date of an invoice term?
  - id: putByTenantIDInvoicesByFingerprint
    intent: Mark an invoice's terms as paid externally
    question: How do I tell FlowPay an invoice term was paid outside the system?
  phrasing_ops: 8
  slug: bancomat-fatture-api
- baseURL: https://api.flowpay.it/v2
  baseurl_source: contract
  description: '{''$ref'': ''docs/fee_description.md''}'
  name: Bancomat Fee API
  phrasing_intents:
  - id: getFees
    intent: List fees applied to the customer
    question: Which fees has my customer been charged for the services provided?
  - id: list_fee_rules
    intent: List fee rules
    question: What fee rules apply to invoices or bills?
  - id: getFeeRules
    intent: Get fee rules for a document
    question: What fees apply to a specific invoice or bill?
  - id: getFeeRuleForPayer
    intent: Get a payer's fee rule for a document
    question: What fee does a specific payer pay for this document?
  phrasing_ops: 4
  slug: bancomat-fee-api
- baseURL: https://api.flowpay.it/v2
  baseurl_source: contract
  description: '{''$ref'': ''docs/invoice_lifecycle.md''}'
  name: Bancomat Invoices API
  phrasing_intents:
  - id: createCreditNote
    intent: Issue a credit note on an invoice
    question: Can I issue a credit note for an amount less than the invoice?
  - id: getCreditNotes
    intent: List credit notes
    question: Which credit notes have been raised and paid for a customer?
  - id: getCreditNote
    intent: Get a credit note
    question: What are the details of a specific credit note?
  - id: deleteCreditNote
    intent: Delete a credit note
    question: Can I delete a credit note I issued by mistake?
  - id: createInvoice
    intent: Create an invoice
    question: How do I send an invoice to a customer?
  - id: getInvoices
    intent: List invoices
    question: Which invoices are outstanding for a customer?
  - id: getInvoice
    intent: Get an invoice
    question: What are the details of a specific invoice?
  - id: createProformaInvoice
    intent: Create a proforma invoice
    question: How do I issue a proforma invoice to a client?
  phrasing_ops: 11
  slug: bancomat-invoices-api
- baseURL: https://api.flowpay.it/v2
  baseurl_source: contract
  description: '{''$ref'': ''docs/kyc_description.md''}'
  name: Bancomat KYC API
  phrasing_intents:
  - id: startKyc
    intent: Start a KYC session
    question: How do I start a KYC process for a user?
  - id: getKycStatus
    intent: Get KYC session status
    question: Has a user's KYC session been completed?
  phrasing_ops: 2
  slug: bancomat-kyc-api
- baseURL: https://app.flowpay.it/api
  baseurl_source: declared
  description: I pagamenti generati dall'approvazione di uno o più termini di pagamento relativi a una fattura
  name: Bancomat Pagamenti API
  phrasing_intents:
  - id: getByTenantIDPaymentsByServiceByFingerprint
    intent: Get a payment by service and fingerprint
    question: Which payment was made for a given invoice fingerprint?
  phrasing_ops: 1
  slug: bancomat-pagamenti-api
- baseURL: https://app.flowpay.it/api
  baseurl_source: declared
  description: pagoPA è il sistema nazionale italiano che permette ai cittadini di pagare la pubblica amministrazione. FlowPay partecipa a pagoPA e consente agli utenti di pagare con l'open banking.
  name: Bancomat Pago PA API
  phrasing_intents:
  - id: getPagopa
    intent: List pagoPA documents
    question: Which pagoPA documents are available to me?
  - id: postPagopa
    intent: Upload a pagoPA payment notice
    question: How do I upload a new pagoPA payment notice?
  - id: getPagopaByFingerprint
    intent: Get a pagoPA document by fingerprint
    question: What does a pagoPA document look like?
  - id: patchPagopaByFingerprint
    intent: Change a payer's email on a pagoPA notice
    question: Can I update the debtor's email on a pagoPA notice?
  - id: getPagopaReceipts:id
    intent: Download a pagoPA receipt PDF
    question: Can I download the payment receipt for a pagoPA document?
  - id: getPagopaReceipt
    intent: Download a pagoPA receipt PDF by fingerprint
    question: Can I download a pagoPA receipt using its fingerprint?
  phrasing_ops: 6
  slug: bancomat-pagopa-api
- baseURL: https://api.flowpay.it/v2
  baseurl_source: contract
  description: Access to payments initiated by FlowPay
  name: Bancomat Payments API
  phrasing_intents:
  - id: getPayments
    intent: List payments made through FlowPay
    question: Which payments have gone through FlowPay this month?
  - id: getPayment
    intent: Get a payment's details
    question: What are the details of a specific payment?
  phrasing_ops: 2
  slug: bancomat-payments-api
- baseURL: https://app.flowpay.it/api
  baseurl_source: declared
  description: 'Saldo conto corrente ## Balance Type The balance types given by this endpoint can be any of the following: | name | description | |---|---| | expected | Balance composed of booked entries and pending '
  name: Bancomat Saldo API
  phrasing_intents:
  - id: getByTenantIDBalances
    intent: List all company IBAN balances
    question: Which IBANs does my company have balances on?
  - id: getByTenantIDBalancesLast
    intent: Get the latest balance for each IBAN
    question: What is the most recent balance for each of my company's IBANs?
  phrasing_ops: 2
  slug: bancomat-saldo-api
- baseURL: https://app.flowpay.it/api
  baseurl_source: declared
  description: Gestione e creazione di un codici di checkout Il codice di checkout permette di far pagare un documento caricato su FlowPay attraverso il nostro flusso di checkout. Il flusso per il checkout passa dal
  name: Bancomat Sessioni di checkout API
  phrasing_intents:
  - id: postByTenantIDCheckout
    intent: Create a checkout code for a document
    question: How do I generate a Quick Pay link for an invoice?
  - id: postByTenantIDCheckoutIntents
    intent: Create checkout intents for a tenant
    question: Can I create checkout intents for a tenant without a document fingerprint?
  - id: deleteByTenantIDCheckoutByCode
    intent: Delete a checkout code
    question: How do I remove a checkout code I no longer need?
  - id: putByTenantIDCheckoutByCodePreferences
    intent: Update a checkout's preferences
    question: Can I change which payment methods a customer sees on a checkout?
  - id: getByTenantIDCheckoutByTypeByFingerprint
    intent: Get a checkout by document type and fingerprint
    question: Has the customer paid for the invoice I created a checkout for?
  phrasing_ops: 5
  slug: bancomat-sessioni-di-checkout-api
- baseURL: https://app.flowpay.it/api
  baseurl_source: declared
  description: The Stipendi API from Bancomat — 2 operation(s) for stipendi.
  name: Bancomat Stipendi API
  phrasing_intents:
  - id: getByTenantIDSalaries
    intent: List employee payslips
    question: Which payslips have been uploaded for my company?
  - id: patchByTenantIDSalaries
    intent: Update payslips in bulk
    question: Can I correct the IBANs on several payslips at once?
  - id: postByTenantIDSalaries
    intent: Upload employee payslips
    question: How do I upload payslips for all my employees at once?
  - id: deleteByTenantIDSalariesByFingerprint
    intent: Delete a payslip
    question: How do I delete a payslip I uploaded by mistake?
  - id: getByTenantIDSalariesByFingerprint
    intent: Get one payslip
    question: What are the details of a specific payslip?
  - id: patchByTenantIDSalariesByFingerprint
    intent: Update one payslip
    question: Can I change the IBAN on a single payslip?
  phrasing_ops: 6
  slug: bancomat-stipendi-api
- baseURL: https://api.flowpay.it/v2
  baseurl_source: contract
  description: Endpoint for retrieving transactions collected with AIS consent
  name: Bancomat Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: List a bank account's transactions
    question: How do I see the transactions on a FlowPay account?
  - id: getTransaction
    intent: Get a single transaction's details
    question: What are the details of one transaction?
  phrasing_ops: 2
  slug: bancomat-transactions-api
- baseURL: https://app.flowpay.it/api
  baseurl_source: declared
  description: 'Transazioni conto corrente Le transazioni possono essere filtrate per data e iban. utilizzando i seguenti parametri: - `dateFrom`: data di inizio del filtro in formato ISO8601 - `dateTo`: data di fine'
  name: Bancomat Transazioni API
  phrasing_intents:
  - id: getByTenantIDTransactions
    intent: List a tenant's transactions
    question: Which transactions belong to a tenant?
  - id: getByTenantIDTransactionsByTransactionID
    intent: Get one transaction
    question: Can I fetch a single transaction by its ID?
  phrasing_ops: 2
  slug: bancomat-transazioni-api
- baseURL: https://app.flowpay.it/api
  baseurl_source: declared
  description: Documenti senza Lifecycle
  name: Bancomat Transfer API
  phrasing_intents:
  - id: getByTenantIDTransfers
    intent: List a tenant's transfers
    question: Which SEPA transfers has my tenant scheduled?
  - id: postByTenantIDTransfers
    intent: Create a SEPA transfer
    question: How do I send a SEPA credit transfer from my tenant?
  - id: postByTenantIDTransfersPlan
    intent: Plan a recurring SEPA transfer
    question: Can I schedule a series of SEPA transfers for my tenant?
  - id: deleteByTenantIDTransfersByFingerprint
    intent: Delete a pending transfer
    question: Can I cancel a SEPA transfer before it executes?
  - id: getByTenantIDTransfersByFingerprint
    intent: Get a transfer
    question: What are the details of one SEPA transfer?
  phrasing_ops: 5
  slug: bancomat-transfer-api
- baseURL: https://api.flowpay.it/v2
  baseurl_source: contract
  description: Lifecycle-free documents
  name: Bancomat Transfers API
  phrasing_intents:
  - id: getTransfers
    intent: List SEPA transfers
    question: Which SEPA credit transfers have I scheduled?
  - id: createTransfer
    intent: Schedule a SEPA transfer
    question: How do I send money to a beneficiary by SEPA credit transfer?
  - id: getTransfer
    intent: Get a SEPA transfer
    question: What are the details of one scheduled SEPA transfer?
  - id: deleteTransfer
    intent: Cancel a pending SEPA transfer
    question: Can I cancel a SEPA transfer that hasn't executed yet?
  phrasing_ops: 4
  slug: bancomat-transfers-api
- baseURL: https://app.flowpay.it/api
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoint di gestione dei webhook
  name: Bancomat Webhook API
  phrasing_intents:
  - id: getWebhooks
    intent: List all webhooks across tenants
    question: Which webhook URLs have I registered across all my tenants?
  - id: getWebhooksTypes
    intent: List available webhook types
    question: Which webhook events can I subscribe to?
  - id: deleteWebhooksById
    intent: Delete a webhook or its events
    question: How do I remove a webhook entirely?
  - id: getWebhooksById
    intent: Get a webhook's details
    question: What URL and events does a specific webhook have?
  - id: putWebhooksByIdRenew
    intent: Renew a webhook for 7 days
    question: Can I extend a webhook's expiry by 7 days?
  - id: getByTenantIDWebhooks
    intent: List a tenant's webhooks
    question: Which webhooks are active for one tenant?
  - id: postByTenantIDWebhooks
    intent: Create a webhook for a tenant
    question: How do I register a webhook URL for a tenant?
  - id: deleteByTenantIDWebhooksById
    intent: Delete a tenant's webhook events
    question: Can I remove specific events from a tenant's webhook?
  phrasing_ops: 10
  slug: bancomat-webhook-api
- baseURL: https://api.flowpay.it/v2
  baseurl_source: contract
  description: Manage webhooks
  name: Bancomat Webhooks API
  slug: bancomat-webhooks-api
artifact_total: 124
asyncapis:
- description: ''
  name: Bancomat Flowpay Webhooks
  slug: bancomat-flowpay-webhooks
common:
- group: build
  href: https://artifacts.apis.io/bancomat/integrations/bancomat-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bancomat-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/bancomat/agentic-access/bancomat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bancomat-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bancomat/rules/bancomat-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bancomat-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bancomat/rules/bancomat-rules.yml
  title: ''
  type: Spectral
  url: rules/bancomat-rules.yml
- group: design
  href: https://artifacts.apis.io/bancomat/vocabulary/bancomat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bancomat-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/bancomat/lifecycle/bancomat-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bancomat-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/bancomat/hosts/bancomat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bancomat-hosts.yml
- group: other
  href: https://artifacts.apis.io/bancomat/vendors/bancomat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bancomat-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://flowpay.it/who-we-are/team
- group: commercial
  href: https://artifacts.apis.io/bancomat/finops/bancomat-finops.yml
  title: ''
  type: FinOps
  url: finops/bancomat-finops.yml
- group: other
  href: https://artifacts.apis.io/bancomat/capabilities/bancomat-capability-edges.yml
  title: Bancomat Business Capability Map
  type: CapabilityMap
  url: capabilities/bancomat-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bancomat/overlays/bancomat-flowpay-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bancomat-flowpay-api-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bancomat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/bancomat/overlays/bancomat-flowpay-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bancomat-flowpay-api-v2-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bancomat/mcp/bancomat-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bancomat-mcp.yml
- group: company
  title: FlowPay (a Bancomat company)
  type: Website
  url: https://flowpay.it/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FlowPay
- group: company
  title: ''
  type: Blog
  url: https://blog.flowpay.it/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.flowpay.it/feed/
- group: operate
  title: FlowPay API support ticket portal (YouTrack)
  type: Support
  url: https://youtrack.flowpay.it/
- group: operate
  title: BANCOMAT contact
  type: Support
  url: https://bancomat.it/en/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://bancomat.it/en/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bancomat.it/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bancomat.it/en/terms-and-conditions
- group: operate
  title: ''
  type: PressReleases
  url: https://bancomat.it/en/press-releases
- group: start
  title: BANCOMAT Insight (member-only portal, OTP login)
  type: Login
  url: https://insight.bancomat.it/
- group: build
  href: https://artifacts.apis.io/bancomat/packages/bancomat-packages.yml
  title: ''
  type: Packages
  url: packages/bancomat-packages.yml
- group: build
  href: https://artifacts.apis.io/bancomat/packages/bancomat-packages.yml
  title: ''
  type: SDKs
  url: packages/bancomat-packages.yml
- group: build
  href: https://artifacts.apis.io/bancomat/cli/bancomat-cli.yml
  title: ''
  type: CLI
  url: cli/bancomat-cli.yml
- group: agent
  href: https://artifacts.apis.io/bancomat/well-known/bancomat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bancomat-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bancomat/authentication/bancomat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bancomat-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bancomat/scopes/bancomat-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bancomat-scopes.yml
- group: design
  href: https://artifacts.apis.io/bancomat/errors/bancomat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bancomat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bancomat/conventions/bancomat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bancomat-conventions.yml
- group: design
  href: https://artifacts.apis.io/bancomat/lifecycle/bancomat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bancomat-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bancomat/conformance/bancomat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bancomat-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bancomat/conformance/bancomat-conformance.yml
  title: ''
  type: Compliance
  url: conformance/bancomat-conformance.yml
- group: design
  href: https://artifacts.apis.io/bancomat/data-model/bancomat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bancomat-data-model.yml
- group: agent
  href: https://artifacts.apis.io/bancomat/llms/bancomat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bancomat-llms.txt
- group: commercial
  href: https://artifacts.apis.io/bancomat/plans/bancomat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bancomat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bancomat/rate-limits/bancomat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bancomat-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/bancomat/security/bancomat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bancomat-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bancomatofficial
- group: company
  title: BANCOMAT S.p.A.
  type: Website
  url: https://bancomat.it/en
- group: company
  title: About BANCOMAT S.p.A.
  type: Website
  url: https://bancomat.it/en/the-company
- group: design
  href: https://artifacts.apis.io/bancomat/rules/bancomat-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/bancomat-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bancomat/vocabulary/bancomat-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/bancomat-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/bancomat/json-ld/bancomat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bancomat-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/bancomat/terms/bancomat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bancomat-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/bancomat/data-license/bancomat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bancomat-data-license.yml
created: '2024-01-15'
description: BANCOMAT S.p.A. is Italy's leading payment network operator managing the PagoBancomat debit card scheme, ATM network, and BANCOMAT Pay mobile payment service. Launched in 1983 for ATM withdrawals and expanded in 1986 with PagoBancomat for PIN-based POS payments, the network underpins Italian electronic payment infrastructure. BANCOMAT Pay, introduced in 2019, enables mobile e-commerce and P2P payments linked to bank accounts via phone number and IBAN. Since the 2025-07-22 acquisition of FlowPay S.r.l., a Bank of Italy-authorised payment institution (AISP/PISP), the group also publishes a public open-banking REST API — account information, payment initiation, invoicing, pagoPA notices and webhooks — with OpenAPI contracts on docs.flowpay.it and GitHub.
features:
- description: Italy's largest ATM cash withdrawal network operational since 1983.
  name: ATM Network
- description: PIN-based POS debit card payments accepted at millions of Italian merchants.
  name: PagoBancomat Debit
- description: Mobile app payment service for e-commerce and P2P transfers linked to bank accounts.
  name: BANCOMAT Pay Mobile
- description: QR code-based checkout integration for online and in-store merchants.
  name: QR Code Payments
- description: Deep integration with Italian banks enabling account-linked payment authorization.
  name: Bank Integration
- description: Person-to-person money transfers between Italian bank accounts via mobile app.
  name: P2P Transfers
finops:
- has_sources: true
  method: derived
  name: Bancomat Finops
  primary_unit: ''
  service_category: ''
  slug: bancomat-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bancomat.png
integrations:
- description: Integration via Nexi XPay Global payment gateway for merchant acceptance.
  name: Nexi
- description: Integration via Axerve/Fabrick for Italian e-commerce BANCOMAT Pay acceptance.
  name: Axerve (Fabrick)
- description: Integration via PPRO for international PSP access to BANCOMAT Pay.
  name: PPRO
- description: Integration via HiPay payment platform.
  name: HiPay
- description: Integration via Viva.com payment services.
  name: Viva.com
- description: Integration via PayPal Braintree payment gateway.
  name: PayPal Braintree
- description: Integration via Nuvei payment technology platform.
  name: Nuvei
json_schemas:
- name: Accounts
  property_count: 0
  slug: bancomat-accounts
- name: AIS-Session
  property_count: 2
  slug: bancomat-ais-session
- name: Balances
  property_count: 0
  slug: bancomat-balances
- name: BankAccount
  property_count: 6
  slug: bancomat-bank-account
- name: Bank
  property_count: 9
  slug: bancomat-bank
- name: Banks
  property_count: 0
  slug: bancomat-banks
- name: Bulk_2
  property_count: 4
  slug: bancomat-bulk-2
- name: Bulk
  property_count: 3
  slug: bancomat-bulk
- name: Chain
  property_count: 5
  slug: bancomat-chain
- name: check-iban
  property_count: 1
  slug: bancomat-check-iban
- name: CheckoutPreferencesResponse
  property_count: 3
  slug: bancomat-checkout-preferences-response
- name: CheckoutPreferences
  property_count: 6
  slug: bancomat-checkout-preferences
- name: CheckoutRequest
  property_count: 4
  slug: bancomat-checkout-request
- name: CheckoutResponse
  property_count: 3
  slug: bancomat-checkout-response
- name: Checkout
  property_count: 7
  slug: bancomat-checkout
- name: CompanyVATNumber
  property_count: 0
  slug: bancomat-company-vatnumber
- name: ConsentDTO
  property_count: 7
  slug: bancomat-consent-dto
- name: ConstructionProgress
  property_count: 5
  slug: bancomat-construction-progress
- name: ConstructionSite
  property_count: 5
  slug: bancomat-construction-site
- name: ConsumerNationalID
  property_count: 0
  slug: bancomat-consumer-national-id
- name: CreateAisSessionRequest
  property_count: 7
  slug: bancomat-create-ais-session-request
- name: DocumentAttachment
  property_count: 3
  slug: bancomat-document-attachment
- name: DocumentItem
  property_count: 6
  slug: bancomat-document-item
- name: DocumentKindEnum_2
  property_count: 0
  slug: bancomat-document-kind-enum-2
- name: DocumentKindEnum
  property_count: 0
  slug: bancomat-document-kind-enum
- name: DocumentTerm
  property_count: 5
  slug: bancomat-document-term
- name: EditInvoiceRequest
  property_count: 3
  slug: bancomat-edit-invoice-request
- name: FeeRuleAmountMap
  property_count: 0
  slug: bancomat-fee-rule-amount-map
- name: FeeRuleMap
  property_count: 0
  slug: bancomat-fee-rule-map
- name: FeeRule
  property_count: 9
  slug: bancomat-fee-rule
- name: Fee
  property_count: 6
  slug: bancomat-fee
- name: Fingerprint_2
  property_count: 0
  slug: bancomat-fingerprint-2
- name: Fingerprint
  property_count: 0
  slug: bancomat-fingerprint
- name: GetCheckoutResponse
  property_count: 2
  slug: bancomat-get-checkout-response
- name: InvoicePreference
  property_count: 3
  slug: bancomat-invoice-preference
- name: Invoice
  property_count: 14
  slug: bancomat-invoice
- name: KYCDossier
  property_count: 8
  slug: bancomat-kycdossier
- name: LatestBalances
  property_count: 0
  slug: bancomat-latest-balances
- name: NewInvoice
  property_count: 10
  slug: bancomat-new-invoice
- name: PaginatedResult
  property_count: 4
  slug: bancomat-paginated-result
- name: pagoPA
  property_count: 6
  slug: bancomat-pago-pa
- name: pagoPAFieldLess
  property_count: 5
  slug: bancomat-pago-pafield-less
- name: PaidOutsideFlowPayTermList
  property_count: 0
  slug: bancomat-paid-outside-flow-pay-term-list
- name: Payment
  property_count: 9
  slug: bancomat-payment
- name: Payments
  property_count: 0
  slug: bancomat-payments
- name: PostWebHook
  property_count: 3
  slug: bancomat-post-web-hook
- name: PutWebHook
  property_count: 2
  slug: bancomat-put-web-hook
- name: SalaryBatchUpdate
  property_count: 0
  slug: bancomat-salary-batch-update
- name: SalaryResponse
  property_count: 12
  slug: bancomat-salary-response
- name: SalaryResponseTemp
  property_count: 9
  slug: bancomat-salary-response-temp
- name: SalaryUpdate
  property_count: 3
  slug: bancomat-salary-update
- name: SiteQuote
  property_count: 8
  slug: bancomat-site-quote
- name: SiteWorkerContractCreation
  property_count: 3
  slug: bancomat-site-worker-contract-creation
- name: SiteWorkerContract
  property_count: 4
  slug: bancomat-site-worker-contract
- name: Transaction
  property_count: 10
  slug: bancomat-transaction
- name: Transactions
  property_count: 0
  slug: bancomat-transactions
- name: Transfer
  property_count: 7
  slug: bancomat-transfer
- name: WebHookDeleteRequest
  property_count: 1
  slug: bancomat-web-hook-delete-request
- name: WebHookDetail
  property_count: 5
  slug: bancomat-web-hook-detail
- name: XML
  property_count: 0
  slug: bancomat-xml
jsonld:
- class_count: 0
  name: Bancomat Context
  property_count: 15
  slug: bancomat-context
layout: provider
mcp_servers:
- description: MCP server requiring OAuth; 59 tools listed. A candidate, not confirmed as published by the provider.
  name: flowpay-api-v2 (candidate)
  slug: flowpay-api-v2-candidate
modified: '2026-09-17'
name: Bancomat
nav: Providers
network: true
overview: 'Bancomat publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Accounts API, AIS Service API, Authentication API, and 27 more. Tagged areas include ATM, Banking, Financial Services, Italy, and Mobile Payments.


  The Bancomat catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Bancomat''s developer surface includes engineering blog, support, FAQ, CLI, authentication, and 45 more developer resources.'
plans:
- name: Bancomat Plans Pricing
  plan_count: 0
  slug: bancomat-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: Bancomat Rate Limits
  slug: bancomat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Bancomat API Rules
  rule_count: 16
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 6
  slug: bancomat-rules
- authorship: unmarked
  effective_rule_count: 10
  extends: []
  name: Bancomat API Rules
  rule_count: 10
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 5
  slug: bancomat-spectral-rules
scopes:
- name: Bancomat Scopes
  scope_count: 55
  slug: bancomat-scopes
  summary_line: 55 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 20.4
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.39
  coverage:
    artifact_dirs: 41
    catalog_earned: 69.0
    catalog_earned_first_party: 8.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 45.5
    contract_quality: 78.3
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 41.4
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    - jurisdiction: EU
      standard: psd2-sca
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bancomat/bancomat-2026-06-20T172935.png
security:
- kind: authentication
  name: Bancomat Authentication
  slug: bancomat-authentication
  summary_line: oauth2 · 3 schemes
- kind: domain-security
  name: Bancomat Domain Security
  slug: bancomat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: bancomat-flowpay-bulk-pay-documents
  slug: bancomat-flowpay-bulk-pay-documents
  url: https://artifacts.apis.io/bancomat/skills/bancomat-flowpay-bulk-pay-documents.md
- name: bancomat-flowpay-connect-bank-account
  slug: bancomat-flowpay-connect-bank-account
  url: https://artifacts.apis.io/bancomat/skills/bancomat-flowpay-connect-bank-account.md
- name: bancomat-flowpay-invoice-to-checkout
  slug: bancomat-flowpay-invoice-to-checkout
  url: https://artifacts.apis.io/bancomat/skills/bancomat-flowpay-invoice-to-checkout.md
- name: bancomat-flowpay-pay-pagopa-notice
  slug: bancomat-flowpay-pay-pagopa-notice
  url: https://artifacts.apis.io/bancomat/skills/bancomat-flowpay-pay-pagopa-notice.md
slug: bancomat
tags:
- ATM
- Banking
- Financial Services
- Italy
- Mobile Payments
- Payments
- Debit Cards
- Open Banking
- PSD2
- Account Information
- Payment Initiation
- Invoicing
- pagoPA
use_cases:
- description: Debit card ATM withdrawals across Italy's national banking network.
  name: ATM Cash Withdrawals
- description: PIN-based debit card payments at retail point-of-sale terminals.
  name: POS Debit Payments
- description: Online checkout integration via BANCOMAT Pay mobile app.
  name: E-Commerce Payments
- description: Person-to-person payments between bank accounts via mobile app.
  name: P2P Money Transfer
- description: Enable BANCOMAT Pay as a local Italian payment method for online stores.
  name: Merchant Acceptance
website: https://flowpay.it/
---
