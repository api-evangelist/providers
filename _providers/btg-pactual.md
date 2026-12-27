---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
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
    auth_clarity: negotiable
    cli: false
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 113
  human_in_the_loop: 0
  name: BTG Pactual Agentic Access
  operation_count: 206
  slug: btg-pactual-agentic-access
  summary_line: 206 operations · 113 acting
api_count: 42
apis:
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Accounts API from BTG Pactual — 2 operation(s) for accounts.
  name: BTG Pactual Accounts API
  phrasing_intents:
  - id: refreshOpenFinanceBalance
    intent: Refresh an Open Finance balance on demand
    question: How do I force a refresh of an Open Finance balance for a company's account?
  - id: refreshOpenFinanceStatement
    intent: Refresh an Open Finance account statement
    question: How do I force a refresh of a company's Open Finance statement?
  phrasing_ops: 2
  slug: btg-pactual-accounts-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Agendamento API from BTG Pactual — 2 operation(s) for agendamento.
  name: BTG Pactual Agendamento API
  phrasing_intents:
  - id: deleteByCompanyIdBankingCollectionsAutomaticPixSchedulingInstructionBySchedulingInstructionId
    intent: Delete an automatic Pix scheduling instruction
    question: How do I cancel an automatic Pix payment that hasn't been sent yet?
  - id: postByCompanyIdBankingCollectionsAutomaticPixAuthorizationByAuthorizationIdSchedulingInstruction
    intent: Schedule an automatic Pix payment
    question: How do I schedule an automatic Pix payment for a customer?
  - id: getByCompanyIdBankingCollectionsAutomaticPixAuthorizationByAuthorizationIdSchedulingInstruction
    intent: List scheduled Pix instructions for an authorization
    question: Which automatic Pix payments are scheduled under one of my authorizations?
  phrasing_ops: 3
  slug: btg-pactual-agendamento-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Agente de cambio API from BTG Pactual — 8 operation(s) for agente de cambio.
  name: BTG Pactual Agente de cambio API
  phrasing_intents:
  - id: postByCompanyTaxIdCambioAgentV3QuoteAccept
    intent: Accept a currency quote
    question: How do I accept a foreign exchange quote from a counterparty?
  - id: api/v3/odata/V3PreTicketsAvailableOData
    intent: List available pre-tickets
    question: Which pre-tickets are available for my company?
  - id: getByCompanyTaxIdCambioAgentV3CurrencyProduct
    intent: List currencies available per product
    question: Which currencies can I trade for a given product?
  - id: getByCompanyTaxIdCambioAgentV3QuoteIndicativeByCurrencyCode
    intent: Get indicative quotes for a currency
    question: What indicative rates are available for a currency?
  - id: getByCompanyTaxIdCambioAgentV3CurrencyProductDisbursementDays
    intent: List disbursement days for a product
    question: When can funds be disbursed for a product?
  - id: getByCompanyTaxIdCambioAgentV3Preticket
    intent: Get a pre-ticket
    question: What are the details of a pre-ticket?
  - id: postByCompanyTaxIdCambioAgentV3QuoteSimulate
    intent: Simulate a currency quote
    question: How much will a trade cost before I place it?
  - id: getByCompanyTaxIdCambioAgentV3CounterpartyBlockStatus
    intent: Check if a counterparty is blocked
    question: Is the counterparty I'm trading with blocked?
  phrasing_ops: 8
  slug: btg-pactual-agente-de-cambio-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Análise de Crédito Solar API from BTG Pactual — 2 operation(s) for análise de crédito solar.
  name: BTG Pactual Análise de Crédito Solar API
  phrasing_intents:
  - id: postCreditAnalysis
    intent: Run a solar credit analysis
    question: How do I run a credit analysis for a solar project?
  - id: getOriginators
    intent: Check if a solar company is an approved originator
    question: Is a particular distributor or integrator approved to run solar projects?
  phrasing_ops: 2
  slug: btg-pactual-an-lise-de-cr-dito-solar-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Arquivos API from BTG Pactual — 1 operation(s) for arquivos.
  name: BTG Pactual Arquivos API
  phrasing_intents:
  - id: CriarLinkS3ParaUploadDeArquivo
    intent: Get a temporary S3 link to upload a file
    question: How do I upload a file to BTG Empresas before linking it to an operation?
  phrasing_ops: 1
  slug: btg-pactual-arquivos-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Assets API from BTG Pactual — 2 operation(s) for assets.
  name: BTG Pactual Assets API
  phrasing_intents:
  - id: putFidcV1AssetsByAssetId
    intent: Fix a rejected FIDC asset and re-run admission
    question: How do I correct a CrediFlow asset that was rejected during admission?
  - id: getFidcV1Assets
    intent: Check an asset's admission status
    question: Has my CrediFlow asset been admitted yet?
  - id: postFidcV1Assets
    intent: Create a CrediFlow asset and start admission
    question: How do I create a new asset for a FIDC?
  phrasing_ops: 3
  slug: btg-pactual-assets-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Autorização API from BTG Pactual — 3 operation(s) for autorização.
  name: BTG Pactual Autorização API
  phrasing_intents:
  - id: deleteByCompanyIdBankingCollectionsAutomaticPixAuthorizationByAuthorizationId
    intent: Revoke an automatic Pix authorization
    question: How do I cancel an automatic Pix authorization for a customer?
  - id: patchByCompanyIdBankingCollectionsAutomaticPixAuthorizationByAuthorizationId
    intent: Update an automatic Pix authorization
    question: Can I change the first payment date of an automatic Pix authorization?
  - id: postByCompanyIdBankingCollectionsAutomaticPixAuthorizationFlow
    intent: Authorize automatic Pix payments
    question: How do I set up automatic Pix payments for a customer?
  - id: getByCompanyIdBankingCollectionsAutomaticPixAuthorization
    intent: List automatic Pix authorizations
    question: Which automatic Pix authorizations exist for my company?
  phrasing_ops: 4
  slug: btg-pactual-autoriza-o-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Averbação API from BTG Pactual — 1 operation(s) for averbação.
  name: BTG Pactual Averbação API
  phrasing_intents:
  - id: postV1FidcCreditAverbationByFundTaxId
    intent: Submit a FIDC averbation file
    question: How do I send a FIDC averbation file for a fund?
  phrasing_ops: 1
  slug: btg-pactual-averba-o-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Bordero API from BTG Pactual — 3 operation(s) for bordero.
  name: BTG Pactual Bordero API
  phrasing_intents:
  - id: cancelReceivablesFromBordero
    intent: Cancel receivables from a bordero
    question: How do I cancel specific receivables from a bordero?
  - id: createBordero
    intent: Create a bordero for receivables advance
    question: How do I create a bordero to finance my receivables?
  - id: getReceivablesFromBordero
    intent: List receivables in a bordero
    question: What receivables are in a bordero?
  phrasing_ops: 3
  slug: btg-pactual-bordero-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Cartões API from BTG Pactual — 1 operation(s) for cartões.
  name: BTG Pactual Cartões API
  phrasing_intents:
  - id: getByCompanyIdBankingCards
    intent: List a company's credit cards
    question: Which credit cards does a company have issued?
  phrasing_ops: 1
  slug: btg-pactual-cart-es-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Cessions API from BTG Pactual — 1 operation(s) for cessions.
  name: BTG Pactual Cessions API
  phrasing_intents:
  - id: getFidcV1Cessions
    intent: Check a FIDC cession's status
    question: Has my FIDC cession been priced and reserved yet?
  - id: postFidcV1Cessions
    intent: Ceder um ativo para um fundo
    question: Como cedemos um ativo para um fundo sem criar o ativo primeiro?
  phrasing_ops: 2
  slug: btg-pactual-cessions-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Colaboradores API from BTG Pactual — 5 operation(s) for colaboradores.
  name: BTG Pactual Colaboradores API
  phrasing_intents:
  - id: deactivateEmployee
    intent: Desligar um colaborador ativo
    question: Como desligar um funcionário ativo da folha de pagamento?
  - id: getEmployee
    intent: Buscar um colaborador da folha
    question: Quais dados cadastrais, status e conta bancária um funcionário tem na folha?
  - id: getEmployeeAccount
    intent: Ver o estado da conta bancária de um colaborador
    question: A conta bancária de um colaborador está ativa?
  - id: listEmployees
    intent: Listar colaboradores da folha
    question: Quais funcionários da empresa estão ativos, suspensos ou inativos?
  - id: reactivateEmployee
    intent: Reativar um colaborador inativo
    question: Como reativar um funcionário que foi desligado?
  phrasing_ops: 5
  slug: btg-pactual-colaboradores-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Collection API from BTG Pactual — 4 operation(s) for collection.
  name: BTG Pactual Collection API
  phrasing_intents:
  - id: putByCompanyIdBankingCollectionsByCollectionId
    intent: Update a banking collection
    question: How do I update the tags on a banking collection?
  - id: getByCompanyIdBankingCollectionsByCollectionId
    intent: Get one company's collection
    question: Can I look up one bank collection by its ID?
  - id: deleteByCompanyIdBankingCollectionsByCollectionId
    intent: Delete a banking collection
    question: How do I delete a single banking collection?
  - id: postByCompanyIdBankingCollections
    intent: Create a banking collection
    question: How do I create a new banking collection for a company?
  - id: getByCompanyIdBankingCollections
    intent: List a company's banking collections
    question: Which banking collections does a company have?
  - id: postByCompanyIdBankingCollectionsBatch
    intent: Create a batch of banking collections
    question: How do I issue many banking collections in one batch?
  - id: deleteByCompanyIdBankingCollectionsBadCreditBatch
    intent: Remove collections from bad credit batch
    question: How do I take collections out of a bad credit batch?
  - id: postByCompanyIdBankingCollectionsBadCreditBatch
    intent: Add collections to bad credit batch
    question: How do I send a batch of collections into bad credit?
  phrasing_ops: 8
  slug: btg-pactual-collection-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Commercial strategy API from BTG Pactual — 1 operation(s) for commercial strategy.
  name: BTG Pactual Commercial strategy API
  phrasing_intents:
  - id: addCompaniesToCommercialStrategyRequest
    intent: Associate companies with a commercial strategy
    question: How do I attach a batch of companies to a commercial strategy?
  phrasing_ops: 1
  slug: btg-pactual-commercial-strategy-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Company API from BTG Pactual — 3 operation(s) for company.
  name: BTG Pactual Company API
  phrasing_intents:
  - id: addCompaniesToCommercialStrategyRequest
    intent: Add companies to a commercial strategy
    question: How do I associate several suppliers with a commercial strategy?
  - id: createCompany
    intent: Register a new supplier
    question: How do I onboard a new supplier for a debtor?
  - id: getCompanyById
    intent: Check a supplier's onboarding status
    question: Has a particular supplier finished onboarding?
  phrasing_ops: 3
  slug: btg-pactual-company-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Consultar límite del pagador API from BTG Pactual — 1 operation(s) for consultar límite del pagador.
  name: BTG Pactual Consultar límite del pagador API
  phrasing_intents:
  - id: getColombiaPayerLimit
    intent: Get a payer's payment limit
    question: What is the total and available limit of a Colombian payer?
  phrasing_ops: 1
  slug: btg-pactual-consultar-l-mite-del-pagador-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Conta PJ API from BTG Pactual — 5 operation(s) for conta pj.
  name: BTG Pactual Conta PJ API
  phrasing_intents:
  - id: getByCompanyIdBankingAccounts
    intent: List a company's bank accounts
    question: Which bank accounts does a company hold?
  - id: getByCompanyIdBankingAccountsByAccountIdStatements
    intent: List a bank account's statements
    question: What transactions happened on a company's bank account?
  - id: getByCompanyIdBankingAccountsStatements
    intent: List statements for all company bank accounts
    question: Can I get the statements for every bank account a company holds?
  - id: getByCompanyIdBankingAccountsByAccountIdBalances
    intent: Get a bank account's balance
    question: What is the current balance of a company's bank account?
  - id: getByCompanyIdBankingAccountsByAccountIdStatementsPdf
    intent: Get a bank account statement as PDF
    question: Can I download a bank account's statement as a PDF?
  phrasing_ops: 5
  slug: btg-pactual-conta-pj-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Cotação API from BTG Pactual — 1 operation(s) for cotação.
  name: BTG Pactual Cotação API
  phrasing_intents:
  - id: postCambioPublicInstitutionalIndicative
    intent: Get indicative exchange rates for institutions
    question: What are the indicative exchange rates for major currencies?
  phrasing_ops: 1
  slug: btg-pactual-cota-o-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Credit Conciliation API from BTG Pactual — 2 operation(s) for credit conciliation.
  name: BTG Pactual Credit Conciliation API
  phrasing_intents:
  - id: getV1CreditConciliationByAgreementIdByCreditConciliationOrderId
    intent: Check a batch payment repatriation order
    question: Has my batch payment repatriation order been processed?
  - id: postV1CreditConciliationByAgreementId
    intent: Create a batch payment repatriation order
    question: How do I request a batch repatriation of payments for a convênio?
  phrasing_ops: 2
  slug: btg-pactual-credit-conciliation-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Débito Direto Autorizado API from BTG Pactual — 4 operation(s) for débito direto autorizado.
  name: BTG Pactual Débito Direto Autorizado API
  phrasing_intents:
  - id: postByCompanyIdBankingDirectDebit
    intent: Create a direct debit
    question: How do I set up a direct debit for a company?
  - id: deleteDirectDebit
    intent: Delete a direct debit
    question: How do I cancel a direct debit?
  - id: deleteConfig
    intent: Delete direct debit configurations
    question: How do I remove a direct debit configuration?
  - id: postConfig
    intent: Create direct debit configurations
    question: How do I create configurations for direct debits?
  - id: getDebits
    intent: List direct debits
    question: Which direct debits are set up for a company?
  - id: patchDebit
    intent: Update direct debits
    question: How do I update several direct debits at once?
  - id: getDebitsSummary
    intent: Summarize direct debits
    question: What is the summary of direct debits for a company?
  phrasing_ops: 7
  slug: btg-pactual-d-bito-direto-autorizado-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Desligamento API from BTG Pactual — 1 operation(s) for desligamento.
  name: BTG Pactual Desligamento API
  phrasing_intents:
  - id: postV1FidcCreditOffboardingByFundTaxId
    intent: Send FIDC employee offboarding files
    question: How do I send the employee offboarding file for a fund?
  phrasing_ops: 1
  slug: btg-pactual-desligamento-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The DisbursementGroups API from BTG Pactual — 1 operation(s) for disbursementgroups.
  name: BTG Pactual Disbursement Groups API
  phrasing_intents:
  - id: getFidcV1DisbursementGroups
    intent: Get a disbursement group
    question: What status is a disbursement group in and which assets does it hold?
  - id: postFidcV1DisbursementGroups
    intent: Create a disbursement group
    question: How do I group several assets into one disbursement group?
  phrasing_ops: 2
  slug: btg-pactual-disbursementgroups-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Document API from BTG Pactual — 1 operation(s) for document.
  name: BTG Pactual Document API
  phrasing_intents:
  - id: createDocument
    intent: Upload auxiliary documents for a credit operation
    question: How do I attach supporting documents to a credit operation?
  phrasing_ops: 1
  slug: btg-pactual-document-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Eligibility API from BTG Pactual — 1 operation(s) for eligibility.
  name: BTG Pactual Eligibility API
  phrasing_intents:
  - id: createEligibility
    intent: Check FIDC credit eligibility
    question: How do I check whether a credit operation is eligible for FIDC financing?
  phrasing_ops: 1
  slug: btg-pactual-eligibility-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Enriquecimento API from BTG Pactual — 5 operation(s) for enriquecimento.
  name: BTG Pactual Enriquecimento API
  phrasing_intents:
  - id: getAppsByClientIdWellKnownCustomersByTaxId
    intent: Get a client's basic company data
    question: What basic information does the partner hold for a company?
  - id: getAppsByClientIdWellKnownCustomersByTaxIdAddresses
    intent: Get a company's address
    question: Where is a company's registered address?
  - id: getAppsByClientIdWellKnownCustomersByTaxIdDocumentsByPathSuffix
    intent: List a company's documents
    question: Which documents exist for a company that I can download?
  - id: getAppsByClientIdWellKnownCustomersByTaxIdLegalRepresentatives
    intent: Get a company's legal representatives
    question: Who are the legal representatives of a company?
  - id: getAppsByClientIdWellKnownCustomersByTaxIdDocuments
    intent: Download a company document
    question: How do I download a specific document from a company?
  phrasing_ops: 5
  slug: btg-pactual-enriquecimento-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Escrituração API from BTG Pactual — 1 operation(s) for escrituração.
  name: BTG Pactual Escrituração API
  phrasing_intents:
  - id: postV1FidcCreditBookkeepingByFundTaxId
    intent: Send a FIDC credit bookkeeping file
    question: How do I upload a credit bookkeeping file for a FIDC fund?
  phrasing_ops: 1
  slug: btg-pactual-escritura-o-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Faturas API from BTG Pactual — 3 operation(s) for faturas.
  name: BTG Pactual Faturas API
  phrasing_intents:
  - id: getByCompanyIdBankingCardsInvoices
    intent: List credit card statements for a company
    question: What credit card statements does a company have?
  - id: getByCompanyIdBankingCardsInvoicesByInvoiceId
    intent: Get one credit card statement
    question: What are the details of a specific card statement?
  - id: getByCompanyIdBankingCardsInvoicesByInvoiceIdTransactions
    intent: List transactions on a card statement
    question: Which transactions made up a card statement?
  phrasing_ops: 3
  slug: btg-pactual-faturas-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Leads API from BTG Pactual — 1 operation(s) for leads.
  name: BTG Pactual Leads API
  phrasing_intents:
  - id: postFormKgiroStart
    intent: Start a kgiro credit request
    question: How do I kick off a kgiro credit application?
  phrasing_ops: 1
  slug: btg-pactual-leads-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Link de pagamento API from BTG Pactual — 3 operation(s) for link de pagamento.
  name: BTG Pactual Link de pagamento API
  phrasing_intents:
  - id: putByCompanyIdBankingPaymentLinkByPaymentLinkId
    intent: Edit a payment link
    question: Can I change the amount or name of an existing payment link?
  - id: deleteByCompanyIdBankingPaymentLinkByPaymentLinkId
    intent: Cancel a payment link
    question: How do I cancel a payment link so it stops accepting payments?
  - id: postByCompanyIdBankingPaymentLink
    intent: Create a payment link
    question: How do I create a payment link so customers can pay my invoice?
  - id: getByCompanyIdBankingPaymentLink
    intent: List a company's payment links
    question: Which payment links has my company created?
  - id: getByCompanyIdBankingPaymentLinkByPaymentLinkIdCollection
    intent: List a payment link's collections
    question: Which payments have been collected through a payment link?
  phrasing_ops: 5
  slug: btg-pactual-link-de-pagamento-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Link de Pagamento Recorrente API from BTG Pactual — 6 operation(s) for link de pagamento recorrente.
  name: BTG Pactual Link de Pagamento Recorrente API
  phrasing_intents:
  - id: putByCompanyIdBankingPaymentLinkRecurrenceById
    intent: Update a recurring payment link
    question: How do I change the amount or period of a recurring payment link?
  - id: deleteByCompanyIdBankingPaymentLinkRecurrenceById
    intent: Cancel a recurring payment link
    question: How do I cancel a recurring payment link so no more cycles are generated?
  - id: getByCompanyIdBankingPaymentLinkRecurrenceById
    intent: Get a recurring payment link
    question: How do I see the settings of one recurring payment link?
  - id: postByCompanyIdBankingPaymentLinkRecurrence
    intent: Create a recurring payment link
    question: How do I set up a recurring payment link for a customer?
  - id: getByCompanyIdBankingPaymentLinkRecurrence
    intent: List recurring payment links
    question: Which recurring payment links does my company have?
  - id: getByCompanyIdBankingPaymentLinkRecurrenceByIdCycle
    intent: List cycles of a recurring payment link
    question: What cycles have been generated for a recurring payment link?
  - id: patchByCompanyIdBankingPaymentLinkRecurrenceByIdPause
    intent: Pause a recurring payment link
    question: How do I pause a recurring payment link so no new cycles are generated?
  - id: postByCompanyIdBankingPaymentLinkRecurrenceCycleByCycleIdReactivate
    intent: Reactivate an expired payment link cycle
    question: How do I bring back an expired cycle of a recurring payment link?
  phrasing_ops: 9
  slug: btg-pactual-link-de-pagamento-recorrente-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Lote de Pagamentos API from BTG Pactual — 2 operation(s) for lote de pagamentos.
  name: BTG Pactual Lote de Pagamentos API
  phrasing_intents:
  - id: deleteByCompanyIdBankingBatchPaymentsByBatchId
    intent: Abandon a payment batch
    question: How do I abandon a batch payment I no longer need?
  - id: patchByCompanyIdBankingBatchPaymentsByBatchId
    intent: Process a payment batch
    question: How do I mark a payment batch as finished?
  - id: postByCompanyIdBankingBatchPayments
    intent: Open a payment batch
    question: How do I open a new batch of payments for my company?
  phrasing_ops: 3
  slug: btg-pactual-lote-de-pagamentos-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Motor de Crédito API from BTG Pactual — 3 operation(s) for motor de crédito.
  name: BTG Pactual Motor de Crédito API
  phrasing_intents:
  - id: postV1FidcCreditCreditengineByFundTaxIdCustomerEvaluation
    intent: Evaluate one customer's FIDC credit proposal
    question: Can I send a single customer's proposal to the FIDC credit engine for evaluation?
  - id: postV1FidcCreditCreditengineByFundTaxIdCustomersEvaluation
    intent: Send a batch of customers for FIDC credit evaluation
    question: How do I send a whole customer base to the FIDC credit engine at once?
  - id: getV1FidcCreditCreditengineByFundTaxIdCustomersEvaluationByCorrelationId
    intent: Get a batch customer evaluation result
    question: Where do I get the results of a batch customer evaluation?
  phrasing_ops: 3
  slug: btg-pactual-motor-de-cr-dito-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Onboarding API from BTG Pactual — 2 operation(s) for onboarding.
  name: BTG Pactual Onboarding API
  phrasing_intents:
  - id: listIssuers
    intent: List identity document issuers for payroll onboarding
    question: Which issuing authorities can I use when onboarding payroll employees?
  - id: submitOnboardingEmployees
    intent: Submit payroll employees for account onboarding
    question: How do I onboard payroll employees for BTG accounts?
  phrasing_ops: 2
  slug: btg-pactual-onboarding-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Onboarding Complex-Party API from BTG Pactual — 2 operation(s) for onboarding complex-party.
  name: BTG Pactual Onboarding Complex-Party API
  phrasing_intents:
  - id: postComplexPartyNaturalPerson
    intent: Onboard a natural person cedente
    question: How do I onboard a natural person as a cedente?
  - id: postComplexPartyCompany
    intent: Onboard a company cedente
    question: How do I onboard a company as a cedente?
  phrasing_ops: 2
  slug: btg-pactual-onboarding-complex-party-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Onboarding Simple-Party API from BTG Pactual — 2 operation(s) for onboarding simple-party.
  name: BTG Pactual Onboarding Simple-Party API
  phrasing_intents:
  - id: postSimplePartyNaturalPerson
    intent: Onboard a natural-person supplier
    question: How do I onboard a sole proprietor as a supplier?
  - id: postSimplePartyCompany
    intent: Onboard a company supplier
    question: How do I onboard a legal-person supplier?
  phrasing_ops: 2
  slug: btg-pactual-onboarding-simple-party-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Operaciones API from BTG Pactual — 3 operation(s) for operaciones.
  name: BTG Pactual Operaciones API
  phrasing_intents:
  - id: cancelColombiaBorderoReceivables
    intent: Cancel facturas de una operación
    question: ¿Cómo cancelo facturas de una operación de factoring en Colombia?
  - id: createColombiaBordero
    intent: Create an Colombia bordero (payment batch)
    question: How do I submit a batch of payables from a supplier in Colombia?
  - id: getColombiaBorderoReceivables
    intent: Consultar las facturas de una operación
    question: ¿Qué facturas forman parte de una operación de factoring?
  phrasing_ops: 3
  slug: btg-pactual-operaciones-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Operation API from BTG Pactual — 3 operation(s) for operation.
  name: BTG Pactual Operation API
  phrasing_intents:
  - id: createOperation
    intent: Create a fidc loan operation
    question: How do I create a fidc loan operation with a counterparty and term?
  - id: postOperations
    intent: Create an advance operation on receivables
    question: How do I create an advance operation on selected receivables?
  - id: getOperationById
    intent: Get an operation by id
    question: How do I look up an operation using its operationId?
  phrasing_ops: 3
  slug: btg-pactual-operation-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Pagamentos API from BTG Pactual — 8 operation(s) for pagamentos.
  name: BTG Pactual Pagamentos API
  phrasing_intents:
  - id: deleteByCompanyIdBankingPaymentsApprovalsByPaymentId
    intent: Cancel a pending payment approval
    question: How do I cancel a payment that is still waiting for approval?
  - id: deleteByCompanyIdBankingPaymentsByPaymentId
    intent: Cancel an scheduled payment
    question: How do I cancel a payment I scheduled for later?
  - id: getByCompanyIdBankingPaymentsByPaymentId
    intent: Get a specific payment or transfer
    question: What are the details of one payment I sent?
  - id: getByCompanyIdBankingPaymentsBarcodes
    intent: Look up payments by barcode
    question: Can I find a payment using its barcode?
  - id: postByCompanyIdBankingPayments
    intent: Create a payment or transfer
    question: How do I send a payment or transfer from my company?
  - id: getByCompanyIdBankingPayments
    intent: List a company's payments
    question: What payments has my company sent?
  - id: getByCompanyIdBankingPaymentsByPaymentIdReceipt
    intent: Get a payment receipt
    question: Can I download the receipt for a payment?
  - id: cancelPaymentBatch
    intent: Cancel a payroll payment batch
    question: How do I cancel a payroll batch that hasn't settled yet?
  phrasing_ops: 11
  slug: btg-pactual-pagamentos-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Pagamentos Recorrentes API from BTG Pactual — 5 operation(s) for pagamentos recorrentes.
  name: BTG Pactual Pagamentos Recorrentes API
  phrasing_intents:
  - id: patchByCompanyIdBankingPaymentsRecurrencesByRecurrenceId
    intent: Update a recurring payment schedule
    question: Can I change the type of an existing recurring payment?
  - id: deleteByCompanyIdBankingPaymentsRecurrencesByRecurrenceId
    intent: Delete a recurring payment schedule
    question: How do I stop a recurring payment schedule?
  - id: getByCompanyIdBankingPaymentsRecurrencesByRecurrenceId
    intent: Get a recurring payment schedule
    question: What are the details of one recurring payment schedule?
  - id: postByCompanyIdBankingPaymentsRecurrencesPeriodicities
    intent: List recurring payment periodicities
    question: What periodicity options exist for recurring payments?
  - id: postByCompanyIdBankingPaymentsRecurrences
    intent: Create a company recurring payment
    question: Can I schedule a recurring payment for my company?
  - id: getByCompanyIdBankingPaymentsRecurrences
    intent: List recurring payment schedules
    question: Which recurring payment schedules does my company have?
  - id: getByCompanyIdBankingPaymentsRecurrencesByRecurrenceIdPayments
    intent: List payments made by a recurring schedule
    question: What payments has a recurring schedule made?
  - id: getByCompanyIdBankingPaymentsRecurrencesSummary
    intent: Summarize recurring payments
    question: How many recurring payments does my company have?
  phrasing_ops: 8
  slug: btg-pactual-pagamentos-recorrentes-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Payment API from BTG Pactual — 2 operation(s) for payment.
  name: BTG Pactual Payment API
  phrasing_intents:
  - id: getFidcLoanV1SettlementBySettlementId
    intent: Look up a FIDC loan settlement
    question: Has a FIDC loan settlement been paid yet?
  - id: postFidcLoanV1Settlement
    intent: Register a FIDC loan payment
    question: How do I register a payment for a FIDC loan?
  phrasing_ops: 2
  slug: btg-pactual-payment-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Pix Cobrança API from BTG Pactual — 3 operation(s) for pix cobrança.
  name: BTG Pactual Pix Cobrança API
  phrasing_intents:
  - id: CreateInstantCollection
    intent: Create an instant Pix cash-in collection
    question: How do I create a Pix cash-in collection for a customer's payment?
  - id: GetInstantCollections
    intent: List instant Pix cash-in collections
    question: Which instant Pix cash-in collections have been created for my company?
  - id: CreateLocation
    intent: Create a Pix cash-in location
    question: How do I create a new QR code location for Pix cash-in?
  - id: GetLocations
    intent: List Pix cash-in locations
    question: What QR code locations are set up for Pix cash-in?
  - id: UnlinkLocation
    intent: Remove a Pix cash-in location from a collection
    question: How do I unlink a QR code location from a Pix cash-in collection?
  phrasing_ops: 5
  slug: btg-pactual-pix-cobran-a-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Portability API from BTG Pactual — 3 operation(s) for portability.
  name: BTG Pactual Portability API
  phrasing_intents:
  - id: cancelPortability
    intent: Cancel a FIDC portability
    question: Can I cancel a FIDC portability out after the fact?
  - id: confirmPortability
    intent: Confirm a FIDC portability
    question: How do I confirm a FIDC portability out once the proposal is accepted?
  - id: createPortability
    intent: Request a FIDC portability out
    question: How do I request a FIDC portability out for a contract?
  phrasing_ops: 3
  slug: btg-pactual-portability-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Prepayment API from BTG Pactual — 4 operation(s) for prepayment.
  name: BTG Pactual Prepayment API
  phrasing_intents:
  - id: postFidcLoanV1PrepaymentByContractNumberConfirm
    intent: Confirm a FIDC prepayment simulation
    question: How do I confirm a prepayment simulation and get the barcode?
  - id: getFidcLoanV1PrepaymentBySimulationIdentificationBankslip
    intent: Get a FIDC prepayment barcode
    question: Where do I get the barcode for a FIDC prepayment?
  - id: getFidcLoanV1PrepaymentByContractNumberBalance
    intent: Check a FIDC contract's prepayment balance
    question: What is the prepayment balance of a FIDC contract?
  - id: postFidcLoanV1PrepaymentByContractNumberSimulate
    intent: Simulate a FIDC prepayment
    question: How much would a FIDC prepayment cost for a given number of installments?
  phrasing_ops: 4
  slug: btg-pactual-prepayment-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Protest API from BTG Pactual — 4 operation(s) for protest.
  name: BTG Pactual Protest API
  phrasing_intents:
  - id: cancelProtest
    intent: Cancel one protest
    question: Can I cancel a single protest that is still scheduled or processing?
  - id: findProtest
    intent: Get a protest
    question: What are the details of a protest I scheduled?
  - id: cancelProtestBatch
    intent: Cancel protests for several bills in a batch
    question: Can I cancel protests for several bills in one request?
  - id: createProtestScheduleBatch
    intent: Schedule protests for several bills in a batch
    question: Can I schedule protests for many overdue bills at once?
  - id: createProtestSchedule
    intent: Schedule a protest for one bill
    question: Can I protest a single overdue bill when it reaches its due date?
  - id: getProtestDocument
    intent: Get a protest or cancellation document
    question: Where do I get the protest document after it is confirmed?
  phrasing_ops: 6
  slug: btg-pactual-protest-api
- baseURL: https://api.abs.btgpactual.com
  baseurl_source: contract
  description: The Recebíveis API from BTG Pactual — 1 operation(s) for recebíveis.
  name: BTG Pactual Recebíveis API
  phrasing_intents:
  - id: getByCompanyIdAcquirerReceivableUnits
    intent: List a company's receivable units
    question: Which receivable units does a merchant have scheduled for a given day?
  phrasing_ops: 1
  slug: btg-pactual-receb-veis-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Recebíveis de Cartão de Crédito API from BTG Pactual — 7 operation(s) for recebíveis de cartão de crédito.
  name: BTG Pactual Recebíveis de Cartão de Crédito API
  phrasing_intents:
  - id: getByCompanyIdCreditCreditCardReceivablesAllowedActions
    intent: See what I can do with card receivables
    question: What can I do with my card receivables, like advance or auto-advance?
  - id: postByCompanyIdCreditCreditCardReceivablesOperation
    intent: Advance selected card receivables
    question: How do I advance the card receivables I selected?
  - id: postByCompanyIdCreditCreditCardReceivables
    intent: Estimate card receivables advance for a value
    question: What would an advance of a certain amount cost me?
  - id: getByCompanyIdCreditCreditCardReceivables
    intent: List card receivables available for advance
    question: Which card receivables are still available to advance today?
  - id: getByCompanyIdCreditCreditCardReceivablesOperationById
    intent: Get a card receivable advance operation
    question: Where did a specific card receivables advance go?
  - id: getByCompanyIdCreditCreditCardReceivablesOperationPool
    intent: Get card receivables advance limits
    question: What is the maximum, minimum and available amount I can advance?
  - id: getByCompanyIdCreditCreditCardReceivablesBalanceSummary
    intent: Summarize card receivables balances
    question: What card receivables are still unpaid or not received by the acquirers?
  - id: getByCompanyIdCreditCreditCardReceivablesDisbursementAccounts
    intent: List card receivables disbursement accounts
    question: Which bank accounts can I pay card receivables advances into?
  phrasing_ops: 8
  slug: btg-pactual-receb-veis-de-cart-o-de-cr-dito-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Receivables API from BTG Pactual — 1 operation(s) for receivables.
  name: BTG Pactual Receivables API
  phrasing_intents:
  - id: receivableFiles
    intent: Attach files to receivables
    question: How do I attach supporting documents to receivables?
  phrasing_ops: 1
  slug: btg-pactual-receivables-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Renegotiation API from BTG Pactual — 6 operation(s) for renegotiation.
  name: BTG Pactual Renegotiation API
  phrasing_intents:
  - id: deleteRenegotiationByCustomerTaxIdAgreementByAgreementId
    intent: Cancel a renegotiation agreement
    question: Can I cancel a renegotiation before paying the good-faith installment?
  - id: postRenegotiationByCustomerTaxId
    intent: Confirm a renegotiation from a simulation
    question: How do I turn a renegotiation simulation into a confirmed agreement?
  - id: getRenegotiationByCustomerTaxIdCampaigns
    intent: List active renegotiation campaigns
    question: Which renegotiation campaigns are active for a fund?
  - id: getRenegotiationByCustomerTaxIdAgreementByAgreementIdInstallmentByInstallmentNumberBankslip
    intent: Get a renegotiation installment's bank slip
    question: Where do I get the boleto for one installment of a renegotiation?
  - id: getRenegotiationByCustomerTaxIdContracts
    intent: List renegotiable contracts
    question: Which contracts are eligible for renegotiation?
  - id: postRenegotiationByCustomerTaxIdSimulate
    intent: Simulate a renegotiation
    question: Can I simulate a renegotiation before confirming it?
  phrasing_ops: 6
  slug: btg-pactual-renegotiation-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Sacado-Simples API from BTG Pactual — 1 operation(s) for sacado-simples.
  name: BTG Pactual Sacado Simples API
  phrasing_intents:
  - id: createFinancierPayer
    intent: Register a payer for receivables financing
    question: How do I register a payer so their receivables can be financed?
  phrasing_ops: 1
  slug: btg-pactual-sacado-simples-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Settlement API from BTG Pactual — 2 operation(s) for settlement.
  name: BTG Pactual Settlement API
  phrasing_intents:
  - id: getSettlementsBySettlementId
    intent: Get a settlement request
    question: How do I look up a settlement request I already submitted?
  - id: postSettlements
    intent: Request settlement of receivables
    question: How do I request that a customer's receivables be settled?
  phrasing_ops: 2
  slug: btg-pactual-settlement-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Simulation API from BTG Pactual — 1 operation(s) for simulation.
  name: BTG Pactual Simulation API
  phrasing_intents:
  - id: createSimulation
    intent: Simulate a fidc loan
    question: Can I simulate a fidc loan for a given agreement?
  phrasing_ops: 1
  slug: btg-pactual-simulation-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Split API from BTG Pactual — 1 operation(s) for split.
  name: BTG Pactual Split API
  phrasing_intents:
  - id: findSplitById
    intent: Get a split of a charge
    question: How do I see the parts of a charge split?
  phrasing_ops: 1
  slug: btg-pactual-split-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Splitter API from BTG Pactual — 3 operation(s) for splitter.
  name: BTG Pactual Splitter API
  phrasing_intents:
  - id: postByCompanyIdBankingSplitter
    intent: Create a bank splitter for a beneficiary
    question: How do I set up a bank splitter for one of my beneficiaries?
  - id: listSplitters
    intent: List payment splitters
    question: Which payment splitters are set up for my company?
  - id: deleteSplitter
    intent: Delete a payment splitter
    question: How do I remove a payment splitter?
  - id: findSplitterById
    intent: Get a payment splitter
    question: What account and configuration does a specific splitter have?
  - id: updateSplitter
    intent: Update a payment splitter
    question: Can I change the account or configuration of an existing splitter?
  - id: findSplitterByTaxId
    intent: Find a payment splitter by tax ID
    question: Is there already a splitter set up for a given tax ID?
  phrasing_ops: 6
  slug: btg-pactual-splitter-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Subcredenciadoras API from BTG Pactual — 3 operation(s) for subcredenciadoras.
  name: BTG Pactual Subcredenciadoras API
  phrasing_intents:
  - id: createReceivablesAnticipation
    intent: Antecipar recebíveis de subcredenciadoras
    question: Como antecipo os recebíveis de uma subcredenciadora?
  - id: getCreditCardReceivablesCedente
    intent: Listar recebíveis de cartão para antecipação
    question: Quais recebíveis de cartão de crédito da minha credenciadora estão disponíveis para antecipação?
  - id: getReceivablesQuote
    intent: Obter cotação para antecipação de recebíveis
    question: Quanto custa antecipar uma lista de recebíveis?
  phrasing_ops: 3
  slug: btg-pactual-subcredenciadoras-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Trade API from BTG Pactual — 2 operation(s) for trade.
  name: BTG Pactual Trade API
  phrasing_intents:
  - id: getTradeById
    intent: Get one receivables trade
    question: What is the status of a single trade I already booked?
  - id: getTrades
    intent: List receivables trades
    question: Which receivables trades are still pending?
  phrasing_ops: 2
  slug: btg-pactual-trade-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Utilidades API from BTG Pactual — 2 operation(s) for utilidades.
  name: BTG Pactual Utilidades API
  phrasing_intents:
  - id: getOnboardingTypesAddress
    intent: List states and cities for onboarding
    question: Which states and cities are available for onboarding addresses?
  - id: getOnboardingTypesProfession
    intent: List professions for onboarding
    question: What professions are available for onboarding?
  phrasing_ops: 2
  slug: btg-pactual-utilidades-api
- baseURL: https://api.abs.btgpactual.com
  baseurl_source: contract
  description: The Vendas API from BTG Pactual — 2 operation(s) for vendas.
  name: BTG Pactual Vendas API
  phrasing_intents:
  - id: getByCompanyIdAcquirerSales
    intent: List a company's sales
    question: What card sales has a company made?
  - id: getByCompanyIdAcquirerSalesBySaleId
    intent: Get a company's sale
    question: How do I see the details of one sale?
  phrasing_ops: 2
  slug: btg-pactual-vendas-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Wallet API from BTG Pactual — 2 operation(s) for wallet.
  name: BTG Pactual Wallet API
  phrasing_intents:
  - id: getWallet
    intent: Search a fund's loan portfolio
    question: Which FIDC fund does a given portfolio belong to?
  - id: getWalletContract
    intent: Search a portfolio by contract or counterparty
    question: Can I look up a portfolio by the counterparty's tax ID?
  phrasing_ops: 2
  slug: btg-pactual-wallet-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Warranty API from BTG Pactual — 1 operation(s) for warranty.
  name: BTG Pactual Warranty API
  phrasing_intents:
  - id: postFidcLoanV1Warranty
    intent: Create a FIDC loan warranty
    question: How do I create a warranty for a FIDC loan?
  phrasing_ops: 1
  slug: btg-pactual-warranty-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Webhook API from BTG Pactual — 3 operation(s) for webhook.
  name: BTG Pactual Webhook API
  phrasing_intents:
  - id: postByCompanyIdAppsByAppIdWebhooksByWebhookIdSecret
    intent: Rotate a webhook secret
    question: How do I rotate the secret on an existing webhook?
  - id: patchByCompanyIdAppsByAppIdWebhooksByWebhookId
    intent: Update a webhook
    question: Can I change the endpoint or events of an existing webhook?
  - id: getByCompanyIdAppsByAppIdWebhooksByWebhookId
    intent: Get a webhook
    question: What endpoint and events does a specific webhook subscribe to?
  - id: deleteByCompanyIdAppsByAppIdWebhooksByWebhookId
    intent: Delete a webhook
    question: How do I stop an app from receiving notifications by removing a webhook?
  - id: postByCompanyIdAppsByAppIdWebhooks
    intent: Create a webhook
    question: How do I start receiving notifications for a product event?
  - id: getByCompanyIdAppsByAppIdWebhooks
    intent: List an app's webhooks
    question: Which webhooks are configured for my app?
  phrasing_ops: 6
  slug: btg-pactual-webhook-api
- baseURL: https://api.empresas.btgpactual.com
  baseurl_source: declared
  description: The Workflow de crédito solar API from BTG Pactual — 12 operation(s) for workflow de crédito solar.
  name: BTG Pactual Workflow de crédito solar API
  phrasing_intents:
  - id: postFormSolarProposalsAccept
    intent: Accept a solar proposal
    question: How do I accept a solar proposal in the workflow?
  - id: getCustomersByCustomerIdentificationOperatorsByOperatorIdentificationDocumentsByExternalIdentification
    intent: Get a solar customer's submitted documents
    question: Which documents has a solar customer submitted?
  - id: postFormSolarIncomeAuthCards
    intent: Send equipment billing authorization letters
    question: How do I send the equipment billing authorization letters?
  - id: postFormSolarRenderProposals
    intent: Download the indicative solar proposal
    question: Where do I download the indicative solar proposal?
  - id: postFormSolarDisbursementReceipts
    intent: Submit the disbursement receipt
    question: How do I submit the disbursement receipt?
  - id: postFormSolarNotifyEmailProposals
    intent: Email the indicative solar proposal
    question: How do I email the indicative solar proposal to the customer?
  - id: postFormSolarInvoices
    intent: Submit solar invoices
    question: How do I submit solar invoices?
  - id: postFormSolarInvoicesPendencies
    intent: Submit pending solar invoices
    question: How do I submit solar invoices that were pendented?
  phrasing_ops: 12
  slug: btg-pactual-workflow-de-cr-dito-solar-api
artifact_total: 77
asyncapis:
- description: ''
  name: Btg Pactual Webhooks
  slug: btg-pactual-webhooks
common:
- group: other
  href: https://artifacts.apis.io/btg-pactual/capabilities/btg-pactual-capability-edges.yml
  title: BTG Pactual Business Capability Map
  type: CapabilityMap
  url: capabilities/btg-pactual-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/btg-pactual/well-known/btg-pactual-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/btg-pactual-status-security.txt
- group: build
  href: https://artifacts.apis.io/btg-pactual/integrations/btg-pactual-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/btg-pactual-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/btg-pactual/agentic-access/btg-pactual-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/btg-pactual-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/btg-pactual/rate-limits/btg-pactual-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/btg-pactual-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/btg-pactual/rules/btg-pactual-rules.yml
  title: ''
  type: Spectral
  url: rules/btg-pactual-rules.yml
- group: design
  href: https://artifacts.apis.io/btg-pactual/vocabulary/btg-pactual-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/btg-pactual-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/btg-pactual/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/btg-pactual/asyncapi/btg-pactual-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/btg-pactual-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/btg-pactual/changelog/btg-pactual-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/btg-pactual-changelog.yml
- group: design
  href: https://artifacts.apis.io/btg-pactual/conventions/btg-pactual-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/btg-pactual-conventions.yml
- group: design
  href: https://artifacts.apis.io/btg-pactual/conventions/btg-pactual-conventions.yml
  title: ''
  type: Conventions
  url: conventions/btg-pactual-conventions.yml
- group: start
  href: https://artifacts.apis.io/btg-pactual/sandbox/btg-pactual-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/btg-pactual-sandbox.yml
- group: design
  href: https://artifacts.apis.io/btg-pactual/lifecycle/btg-pactual-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/btg-pactual-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/btg-pactual/errors/btg-pactual-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/btg-pactual-problem-types.yml
- group: design
  href: https://artifacts.apis.io/btg-pactual/conformance/btg-pactual-conformance.yml
  title: ''
  type: Conformance
  url: conformance/btg-pactual-conformance.yml
- group: other
  href: https://artifacts.apis.io/btg-pactual/overlays/btg-pactual-acquirers-paymentlink-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/btg-pactual-acquirers-paymentlink-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/btg-pactual/well-known/btg-pactual-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/btg-pactual-well-known.yml
- group: other
  href: https://artifacts.apis.io/btg-pactual/hosts/btg-pactual-hosts.yml
  title: ''
  type: Hosts
  url: hosts/btg-pactual-hosts.yml
- group: other
  href: https://artifacts.apis.io/btg-pactual/vendors/btg-pactual-vendors.yml
  title: ''
  type: Vendors
  url: vendors/btg-pactual-vendors.yml
- group: build
  href: https://artifacts.apis.io/btg-pactual/packages/btg-pactual-packages.yml
  title: ''
  type: SDKs
  url: packages/btg-pactual-packages.yml
- group: build
  href: https://artifacts.apis.io/btg-pactual/packages/btg-pactual-packages.yml
  title: ''
  type: Packages
  url: packages/btg-pactual-packages.yml
- group: auth
  href: https://artifacts.apis.io/btg-pactual/authentication/btg-pactual-authentication.yml
  title: ''
  type: Authentication
  url: authentication/btg-pactual-authentication.yml
- group: auth
  href: https://artifacts.apis.io/btg-pactual/scopes/btg-pactual-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/btg-pactual-scopes.yml
- group: auth
  href: https://artifacts.apis.io/btg-pactual/security/btg-pactual-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/btg-pactual-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.btgpactual.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.empresas.btgpactual.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.empresas.btgpactual.com/docs/intro
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.empresas.btgpactual.com/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://developers.empresas.btgpactual.com/apis
- group: start
  title: ''
  type: Sandbox
  url: https://developers.empresas.btgpactual.com/entrar/sandbox
- group: start
  title: ''
  type: Login
  url: https://developers.empresas.btgpactual.com/entrar/area-do-desenvolvedor
- group: operate
  title: ''
  type: Support
  url: https://developers.empresas.btgpactual.com/docs/suporte
- group: operate
  title: ''
  type: Community
  url: https://developers.empresas.btgpactual.com/comunidade
- group: company
  title: ''
  type: Blog
  url: https://developers.empresas.btgpactual.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.empresas.btgpactual.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.empresas.btgpactual.com/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/interstellar-flare-793012/workspace/public-btg-empresas
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/btg-pactual
- group: company
  title: ''
  type: Careers
  url: https://carreiras.btgpactual.com/vagas/
created: '2026-10-18'
description: BTG Pactual is a Brazilian investment bank and financial services group, describing itself as the largest investment bank in Latin America, offering investment, banking and business accounts to individuals and companies. Its BTG Pactual Empresas developer portal publishes business banking APIs (Banking PJ, account opening, FIDC, supply-chain finance, credit anticipation, solar credit and BTG Pay) with BTG Id OAuth authorization, a sandbox, webhooks, Postman collections, a changelog and a status page; its GitHub organization hosts Python clients for BTG Solutions data, trade and OTC market services.
finops:
- has_sources: true
  method: derived
  name: BTG Pactual Finops
  primary_unit: ''
  service_category: ''
  slug: btg-pactual-finops
  template: true
image: https://www.btgpactual.com/assets/images/bg-logo-shared.png
layout: provider
modified: '2026-10-18'
name: BTG Pactual
nav: Providers
network: true
overview: 'BTG Pactual publishes 42 API contracts, indexed on the [APIs.io](https://apis.io/) network as 61 APIs, including Accounts API, Agendamento API, Agente de cambio API, and 58 more. Tagged areas include Company, Banking, Financial Services, Investment Banking, and Brazil.


  The BTG Pactual catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  BTG Pactual''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, API reference, support, and 33 more developer resources.'
plans:
- name: BTG Pactual Plans Pricing
  plan_count: 0
  slug: btg-pactual-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: BTG Pactual Rate Limits
  slug: btg-pactual-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: BTG Pactual API Rules
  rule_count: 60
  severity_counts:
    error: 36
    hint: 0
    info: 5
    warn: 19
  slug: btg-pactual-rules
scopes:
- name: BTG Pactual Scopes
  scope_count: 62
  slug: btg-pactual-scopes
  summary_line: 62 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 20.4
      score: 22.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.21
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.8
    catalog_earned_first_party: 8.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 35.6
    contract_quality: 57.3
    developer_ergonomics: 73.8
    discoverability: 82.1
    operational_transparency: 69.0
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
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 61
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/btg-pactual/btg-pactual-2026-11-03T122713.png
security:
- kind: authentication
  name: BTG Pactual Authentication
  slug: btg-pactual-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: BTG Pactual Domain Security
  slug: btg-pactual-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 7
skills:
- name: anticipate-card-receivables
  slug: btg-pactual-anticipate-card-receivables
  url: https://artifacts.apis.io/btg-pactual/skills/btg-pactual-anticipate-card-receivables.md
- name: collect-with-pix-cash-in
  slug: btg-pactual-collect-with-pix-cash-in
  url: https://artifacts.apis.io/btg-pactual/skills/btg-pactual-collect-with-pix-cash-in.md
- name: fidc-loan-portability
  slug: btg-pactual-fidc-loan-portability
  url: https://artifacts.apis.io/btg-pactual/skills/btg-pactual-fidc-loan-portability.md
- name: manage-payment-splitters
  slug: btg-pactual-manage-payment-splitters
  url: https://artifacts.apis.io/btg-pactual/skills/btg-pactual-manage-payment-splitters.md
- name: protest-a-bill
  slug: btg-pactual-protest-a-bill
  url: https://artifacts.apis.io/btg-pactual/skills/btg-pactual-protest-a-bill.md
- name: run-payroll-batch
  slug: btg-pactual-run-payroll-batch
  url: https://artifacts.apis.io/btg-pactual/skills/btg-pactual-run-payroll-batch.md
- name: submit-supply-chain-bordero
  slug: btg-pactual-submit-supply-chain-bordero
  url: https://artifacts.apis.io/btg-pactual/skills/btg-pactual-submit-supply-chain-bordero.md
slug: btg-pactual
tags:
- Company
- Banking
- Financial Services
- Investment Banking
- Brazil
- Payments
- Open Banking
- Fintech
website: https://www.btgpactual.com
---
