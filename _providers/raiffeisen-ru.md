---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 186
  human_in_the_loop: 3
  name: Raiffeisenbank (Russia) Agentic Access
  operation_count: 439
  slug: raiffeisen-ru-agentic-access
  summary_line: 439 operations · 186 acting · 3 human-in-the-loop
api_count: 53
apis:
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: 'API для просмотра информации и управления счетами: * Получение баланса счёта, к которому привязаны карты * Получение списка счетов по номеру карты'
  name: Raiffeisenbank (Russia) Accounts Operation API
  phrasing_intents:
  - id: getAccountBalance
    intent: Get the balance of a card-linked account
    question: What is the current balance of the account my cards are linked to?
  phrasing_ops: 1
  slug: raiffeisen-ru-accounts-operation-api-api
- baseURL: https://api.raiffeisen.ru/payables-financing
  baseurl_source: contract
  description: Агентский договора
  name: Raiffeisenbank (Russia) Agreement API
  phrasing_intents:
  - id: getAgreements
    intent: List a user's agreements
    question: Which agreements does a customer have with Raiffeisen?
  - id: getAccounts
    intent: List a contract's collection accounts
    question: Which accounts are set up for collection under a contract?
  - id: getAgreementsByCnums
    intent: List agreements for several client numbers
    question: Can I fetch agreements for a list of client numbers at once?
  - id: getAgreementDigest
    intent: Get a contract's digest for signing
    question: How do I get a digest of a contract to sign it?
  - id: getMainParametersDigest
    intent: Get a contract's main parameters digest
    question: Can I get a digest of just the main contract parameters?
  - id: patchAgreementAccount
    intent: Change a contract's collection account
    question: How do I change which account a contract collects from?
  phrasing_ops: 6
  slug: raiffeisen-ru-agreement-api
- baseURL: https://api.raiffeisen.ru/trade-finance
  baseurl_source: contract
  description: Соглашения
  name: Raiffeisenbank (Russia) Agreements API
  phrasing_intents:
  - id: getAgreements
    intent: List trade financing agreements
    question: Which trade finance agreements does my client have signed?
  - id: getAgreementById
    intent: Get one agreement
    question: What are the details of a specific agreement?
  - id: countAgreements
    intent: Count agreements for customer numbers
    question: How many agreements exist for a customer?
  phrasing_ops: 3
  slug: raiffeisen-ru-agreements-api
- baseURL: https://api.raiffeisen.ru/factoring
  baseurl_source: contract
  description: Сумма договора Факторинга
  name: Raiffeisenbank (Russia) Agreement Sum API
  phrasing_intents:
  - id: getAgreementSums
    intent: Get factoring contract sums
    question: What are the amounts available under my factoring contracts?
  phrasing_ops: 1
  slug: raiffeisen-ru-agreementsum-api
- baseURL: https://api.raiffeisen.ru/rcam-insurance
  baseurl_source: contract
  description: Информация о клиенте
  name: Raiffeisenbank (Russia) API - Client API
  phrasing_intents:
  - id: getClientInfo
    intent: Get a client's compliance status
    question: Is a particular client compliant with sanctions?
  - id: getFundAccountInfo
    intent: Get a client's fund account balance
    question: What is the current balance on a client's fund account?
  phrasing_ops: 2
  slug: raiffeisen-ru-api-client-api
- baseURL: https://api.raiffeisen.ru/rcam-insurance
  baseurl_source: contract
  description: The API - Fund API from Raiffeisenbank (Russia) — 1 operation(s) for api - fund.
  name: Raiffeisenbank (Russia) API - Fund API
  phrasing_intents:
  - id: getFundInfo
    intent: Get a fund's net asset value
    question: What is the net asset value of a fund on a given date?
  phrasing_ops: 1
  slug: raiffeisen-ru-api-fund-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: The applications API from Raiffeisenbank (Russia) — 2 operation(s) for applications.
  name: Raiffeisenbank (Russia) Applications API
  phrasing_intents:
  - id: createApplications
    intent: Submit an application to add an SBP account
    question: How do I apply to add a new bank account for SBP payments?
  - id: getApplications
    intent: List SBP account addition applications
    question: Which applications have been submitted to add a new SBP account?
  - id: getApplicationsInfo
    intent: Get an SBP account addition application
    question: What are the details of a specific SBP account addition application?
  phrasing_ops: 3
  slug: raiffeisen-ru-applications-api
- baseURL: https://api.raiffeisen.ru/enquiries
  baseurl_source: contract
  description: Работа с аудиторскими запросами
  name: Raiffeisenbank (Russia) Audits Controller API
  phrasing_intents:
  - id: createAuditOrder
    intent: Order an auditor's report
    question: How do I order an auditor's report for my company?
  - id: getAuditOrderById
    intent: Get an auditor's report request
    question: What status does my auditor's report request have?
  - id: getAuditReportData
    intent: Check an auditor's report file exists
    question: Is the auditor's report file ready yet?
  - id: downloadAuditReport
    intent: Download an auditor's report file
    question: How do I download the auditor's report file?
  phrasing_ops: 4
  slug: raiffeisen-ru-auditscontroller-api
- baseURL: https://api.raiffeisen.ru/invoices
  baseurl_source: contract
  description: Управление выставлением счетов на оплату
  name: Raiffeisenbank (Russia) Bills API
  phrasing_intents:
  - id: getBillDetails
    intent: Get a payment bill's details
    question: What are the details of a payment bill?
  - id: updateBill
    intent: Update a payment bill
    question: Can I change the goods and payee on an existing bill?
  - id: deleteBills
    intent: Change the status of payment bills
    question: How do I change the status of several bills at once?
  - id: getBillList
    intent: List payment bills
    question: Which payment bills were issued in a given year?
  - id: saveBill
    intent: Create a payment bill
    question: How do I create a new bill for a customer?
  - id: markBillsRemoved
    intent: Delete payment bills
    question: How do I delete several bills at once?
  - id: getDocument
    intent: Download a bill as a document
    question: Can I download a bill as a PDF?
  - id: getMeasurements
    intent: List units of measure for bills
    question: What units of measure can I choose from when creating a bill?
  phrasing_ops: 9
  slug: raiffeisen-ru-bills-api
- baseURL: https://api.raiffeisen.ru/brokerage
  baseurl_source: contract
  description: The brokerage-payment-orders API from Raiffeisenbank (Russia) — 2 operation(s) for brokerage-payment-orders.
  name: Raiffeisenbank (Russia) Brokerage Payment Orders API
  phrasing_intents:
  - id: getPaymentOrders
    intent: List brokerage payment orders
    question: Which brokerage payment orders have I sent?
  - id: createPaymentOrder
    intent: Create a brokerage payment order
    question: How do I send a payment order through the broker?
  - id: getPaymentOrder
    intent: Get a brokerage payment order
    question: What are the details of one broker payment order?
  phrasing_ops: 3
  slug: raiffeisen-ru-brokerage-payment-orders-api
- baseURL: https://api.raiffeisen.ru/brokerage
  baseurl_source: contract
  description: The brokerage-reports API from Raiffeisenbank (Russia) — 4 operation(s) for brokerage-reports.
  name: Raiffeisenbank (Russia) Brokerage Reports API
  phrasing_intents:
  - id: createReportTask
    intent: Generate a broker report
    question: How do I request a broker report for a period?
  - id: getReportTasks
    intent: List report generation tasks
    question: Which broker reports are being generated for my account?
  - id: getReportTask
    intent: Get a report generation task
    question: Has my report generation task finished?
  - id: getReportTypes
    intent: List broker report types
    question: What broker report types are available?
  - id: downloadReportFile
    intent: Download a generated report file
    question: How do I download a finished broker report?
  phrasing_ops: 5
  slug: raiffeisen-ru-brokerage-reports-api
- baseURL: https://api.raiffeisen.ru/pay-control
  baseurl_source: contract
  description: Покупатели
  name: Raiffeisenbank (Russia) Buyer API
  phrasing_intents:
  - id: getBuyerRequisites
    intent: Find a buyer by INN
    question: How do I find a buyer's bank details from its INN?
  - id: getBuyers
    intent: List buyers matching filters
    question: Which buyers are still pending or inactive?
  - id: createBuyer
    intent: Create a buyer
    question: How do I add a new buyer to my account?
  - id: getBuyerById
    intent: Get a buyer
    question: What are the details of one buyer?
  phrasing_ops: 4
  slug: raiffeisen-ru-buyer-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: 'Для информирования Компании о проведенных операциях по картам могут использоваться уведомления на адрес, указанный в настройках. В составе API имеется следующий функционал: * уведомление о блокировке '
  name: Raiffeisenbank (Russia) Callback API
  phrasing_intents:
  - id: postsettingsUrl
    intent: Set the URL and auth for card callback notifications
    question: How do I register a callback URL for card operation notifications?
  - id: sendTestCallback
    intent: Send a test callback notification
    question: How do I test that my callback URL receives card notifications?
  phrasing_ops: 2
  slug: raiffeisen-ru-callback-api-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: Для информирования ТСП о проведенных платежах и возвратах могут использоваться HTTP-уведомления на адрес, указанный в его настройках. Адрес для уведомлений можно указать в [личном кабинете](https://ww
  name: Raiffeisenbank (Russia) Callback API
  phrasing_intents:
  - id: post-settings-v1-callback
    intent: Set the callback URL for notifications
    question: How do I tell Raiffeisen Pay where to send payment notifications?
  - id: postApiSettingsV1Callback
    intent: Set the callback URL for API notifications
    question: Can I register a callback URL for API notifications?
  phrasing_ops: 2
  slug: raiffeisen-ru-callback-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: Методы позволяют получить список операций и итоговые суммы за определенный промежуток времени. Возможно использование методов для закрытия кассового периода.
  name: Raiffeisenbank (Russia) Cash Reconciliation API
  phrasing_intents:
  - id: get-report-v1-transactions-summary
    intent: Get a summary of transactions for a period
    question: How do I get a summary of SBP and card transactions for a date range?
  - id: get-report-v1-transactions
    intent: Get detailed transaction reports for a period
    question: Can I pull the full transaction details for a single order?
  - id: getV1TransactionsSummary
    intent: Get a summary of transactions (v1)
    question: How do I get a transaction summary using the v1 endpoint?
  - id: getV1Transactions
    intent: Get transaction details for a period
    question: How do I pull transaction detail reports for a three-day period?
  phrasing_ops: 4
  slug: raiffeisen-ru-cashreconciliation-api
- baseURL: https://api.raiffeisen.ru/pay-control
  baseurl_source: contract
  description: Клиенты
  name: Raiffeisenbank (Russia) Client API
  phrasing_intents:
  - id: getClients
    intent: List clients matching filters
    question: Which of my clients are registered for debt management?
  - id: createClient
    intent: Register a client for debt management
    question: How do I register a new client for debt management?
  - id: getClientById
    intent: Get a client by ID
    question: What details are stored for a client?
  - id: getClientAccountInfo
    intent: List a client's accounts
    question: Which accounts does a client have available?
  - id: patchClientContact
    intent: Update a client contact
    question: How do I change a client's contact email?
  phrasing_ops: 5
  slug: raiffeisen-ru-client-api
- baseURL: https://api.raiffeisen.ru/fx
  baseurl_source: contract
  description: The Client settings API from Raiffeisenbank (Russia) — 1 operation(s) for client settings.
  name: Raiffeisenbank (Russia) Client settings API
  phrasing_intents:
  - id: tradesSecurities
    intent: List spot and forward currency instruments
    question: Which currency pairs can I trade spot or forward?
  phrasing_ops: 1
  slug: raiffeisen-ru-client-settings-api
- baseURL: https://api.raiffeisen.ru/client-tariffs
  baseurl_source: contract
  description: The client-tariff-plan-change-correspond-controller API from Raiffeisenbank (Russia) — 1 operation(s) for client-tariff-plan-change-correspond-controller.
  name: Raiffeisenbank (Russia) Client Tariff Plan Change Correspond Controller API
  phrasing_intents:
  - id: createTariffChangeRequestCorrespond
    intent: Cancel a future tariff change
    question: Can a client cancel a tariff plan change they scheduled for the future?
  phrasing_ops: 1
  slug: raiffeisen-ru-client-tariff-plan-change-correspond-controller-api
- baseURL: https://api.raiffeisen.ru/client-tariffs
  baseurl_source: contract
  description: The client-tariff-plan-change-request-controller API from Raiffeisenbank (Russia) — 8 operation(s) for client-tariff-plan-change-request-controller.
  name: Raiffeisenbank (Russia) Client Tariff Plan Change Request Controller API
  phrasing_intents:
  - id: generateCTChangeRequestTemplate
    intent: Generate a tariff change request template
    question: How do I generate an HTML template for a client's tariff change request?
  - id: createCTChangeRequest
    intent: Submit a tariff change request
    question: How do I submit a formal request to switch a client to a new tariff plan?
  - id: getClientCTChangeRequestStateHistory
    intent: View a tariff change request's status history
    question: What status changes has a client's tariff change request gone through?
  - id: getClientCTChangeRequestPreSignView
    intent: Get fields for signing a tariff change request
    question: Which fields of a tariff change request need the client's signature?
  - id: downloadClientCTChangeRequestBody
    intent: Download a tariff change request as PDF
    question: How do I download a client's tariff change request as a PDF?
  - id: getClientCTChangeRequestBodyView
    intent: View a tariff change request (client view)
    question: What does a client see when they open their tariff change request?
  - id: getClientCTChangeRequestsListView
    intent: List a client's tariff change requests
    question: What tariff change requests has a client submitted?
  - id: deleteClientCTChangeRequest
    intent: Delete an unsigned tariff change request
    question: Can I delete a tariff change request before the client signs it?
  phrasing_ops: 8
  slug: raiffeisen-ru-client-tariff-plan-change-request-controller-api
- baseURL: https://api.raiffeisen.ru/client-tariffs
  baseurl_source: contract
  description: The client-tariff-plan-change-request-dvr-controller API from Raiffeisenbank (Russia) — 1 operation(s) for client-tariff-plan-change-request-dvr-controller.
  name: Raiffeisenbank (Russia) Client Tariff Plan Change Request Dvr Controller API
  phrasing_intents:
  - id: getClientCTChangeRequestBodyDVRView
    intent: View a client's tariff change request
    question: How do I see a client's request to change their tariff plan?
  phrasing_ops: 1
  slug: raiffeisen-ru-client-tariff-plan-change-request-dvr-controller-api
- baseURL: https://api.raiffeisen.ru/invoices
  baseurl_source: contract
  description: Управление закрывающими документами
  name: Raiffeisenbank (Russia) Closing Documents API
  phrasing_intents:
  - id: getDocumentDetails
    intent: Get a closing document's details
    question: What does a specific closing document contain?
  - id: updateDocument
    intent: Update a closing document
    question: Can I edit the details of a closing document?
  - id: getDocuments
    intent: List closing documents
    question: Which closing documents exist for a customer?
  - id: createDocument
    intent: Create a closing document
    question: How do I issue a consignment note, work act or UPD as a new closing document?
  - id: removeDocuments
    intent: Delete closing documents
    question: Can I delete several closing documents at once?
  - id: file
    intent: Download a closing document as a file
    question: Can I download a closing document as PDF?
  phrasing_ops: 6
  slug: raiffeisen-ru-closingdocuments-api
- baseURL: https://api.raiffeisen.ru/adm
  baseurl_source: contract
  description: The code-blocking API from Raiffeisenbank (Russia) — 1 operation(s) for code-blocking.
  name: Raiffeisenbank (Russia) Code Blocking API
  phrasing_intents:
  - id: deactivateCode
    intent: Request deactivation of a payment code
    question: How do I stop a customer from using a payment code?
  phrasing_ops: 1
  slug: raiffeisen-ru-code-blocking-api
- baseURL: https://api.raiffeisen.ru/adm
  baseurl_source: contract
  description: The Codes API from Raiffeisenbank (Russia) — 2 operation(s) for codes.
  name: Raiffeisenbank (Russia) Codes API
  phrasing_intents:
  - id: getCodeList
    intent: List payment codes
    question: Which payment codes have been issued?
  - id: getCodeDetails
    intent: Get a payment code's details
    question: What are the details of a specific payment code?
  phrasing_ops: 2
  slug: raiffeisen-ru-codes-api
- baseURL: https://api.raiffeisen.ru/pay-control
  baseurl_source: contract
  description: Условия
  name: Raiffeisenbank (Russia) Condition API
  phrasing_intents:
  - id: getConditions
    intent: List service conditions
    question: Which service conditions are set up for a customer?
  - id: createOrUpdateCondition
    intent: Create or update a service condition
    question: How do I set up a new service condition for a customer?
  - id: getConditionDigest
    intent: Get a digest of a service condition for signing
    question: How do I get a digest of a service condition before signing?
  - id: getConditionById
    intent: Get a service condition
    question: What are the details of a specific service condition?
  - id: deleteConditionById
    intent: Retire a service condition
    question: How do I retire a service condition?
  - id: getConditionReport
    intent: Get a service condition document for preview
    question: Can I preview the document of a service condition before sending it?
  - id: sendConditionToSign
    intent: Send a service condition to the customer for signature
    question: How do I send a service condition to the customer for signature?
  phrasing_ops: 7
  slug: raiffeisen-ru-condition-api
- baseURL: https://api.raiffeisen.ru/treasury
  baseurl_source: contract
  description: The connection API from Raiffeisenbank (Russia) — 2 operation(s) for connection.
  name: Raiffeisenbank (Russia) Connection API
  phrasing_intents:
  - id: getUserEligibleCompanies
    intent: List eligible companies for a connection
    question: Which companies is a user allowed to connect to?
  - id: getEligibleCompanies
    intent: Find companies by INN for connection
    question: Can I find companies by INN for connection?
  phrasing_ops: 2
  slug: raiffeisen-ru-connection-api
- baseURL: https://api.raiffeisen.ru/factoring
  baseurl_source: contract
  description: Контракт
  name: Raiffeisenbank (Russia) Contract API
  phrasing_intents:
  - id: getContracts
    intent: List factoring contracts
    question: Which factoring contracts do I have?
  phrasing_ops: 1
  slug: raiffeisen-ru-contract-api
- baseURL: https://api.raiffeisen.ru/foreign-trade
  baseurl_source: contract
  description: Сведения о контракте
  name: Raiffeisenbank (Russia) Contract Details API
  phrasing_intents:
  - id: createCurrencyContract
    intent: Submit contract details for foreign counterparty
    question: How do I register a contract with a foreign counterparty for currency control?
  - id: getCurrencyContract
    intent: Get a submitted contract's details
    question: What details were submitted for a contract with a foreign counterparty?
  - id: getCurrencyContractStatus
    intent: Check a contract's currency control status
    question: Has the bank processed my contract submission yet?
  phrasing_ops: 3
  slug: raiffeisen-ru-contract-details-api
- baseURL: https://api.raiffeisen.ru/foreign-trade
  baseurl_source: contract
  description: The Contracts API from Raiffeisenbank (Russia) — 2 operation(s) for contracts.
  name: Raiffeisenbank (Russia) Contracts API
  phrasing_intents:
  - id: getForeignTradeContracts
    intent: List foreign trade contracts
    question: Which foreign trade contracts have been registered with the bank?
  - id: exportForeignTradeContracts
    intent: Export foreign trade contracts to Excel
    question: Can I download foreign trade contracts as an Excel file?
  phrasing_ops: 2
  slug: raiffeisen-ru-contracts-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: 'Для реализации взаимодействия Райффайзенбанк предоставляет API: * запрос на создание карт с использованием HTTP; * получение информации о статусе запроса на создание карт'
  name: Raiffeisenbank (Russia) Corpcards API
  phrasing_intents:
  - id: emissionCardsBatch
    intent: Request a batch of cards to be issued
    question: How do I request a batch of new cards to be issued?
  - id: emissionCardsBatchStatus
    intent: Check a card issuance batch
    question: Has my card issuance batch been processed yet?
  - id: emissionCardsBinding
    intent: Request binding of instant cards
    question: How do I bind instant cards to accounts?
  - id: emissionCardsBindingStatus
    intent: Check an instant card binding batch
    question: Has my instant card binding batch been processed?
  phrasing_ops: 4
  slug: raiffeisen-ru-corpcards-api-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  conformant_ops: 1
  description: Дополнительная информация для выпуска карт
  name: Raiffeisenbank (Russia) Corpcards Info API
  phrasing_intents:
  - id: getBranch
    intent: List card issuance branches
    question: Which bank branches issue corporate cards?
  phrasing_ops: 1
  slug: raiffeisen-ru-corpcards-info-api-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: 'Для просмотра информации и управления картой Райффайзенбанк предоставляет API: * Просмотр списка карт * Подробная информация по карте * История действий * Список операций * Реквизиты карты * Установка'
  name: Raiffeisenbank (Russia) Corpcards Operation API
  phrasing_intents:
  - id: getCardsWithFilterAndPagination
    intent: List corporate cards with filter and pagination
    question: How do I list corporate cards for one account with pagination?
  - id: getCardById
    intent: Get a corporate card
    question: What are the details of a specific corporate card?
  - id: getCardActionHistory
    intent: Get the action history of a card
    question: What actions have been taken on a card, like blocks or limits?
  - id: getCardRequisites
    intent: Get a card's details for payment processing
    question: Where do I get a card's details so I can accept payments?
  - id: setCardLimit
    intent: Set a card's daily or monthly limit
    question: How do I cap daily cash withdrawals on a card?
  - id: changeCardStatus
    intent: Block, unblock or close a card
    question: How do I block a lost corporate card?
  - id: getCardOperations
    intent: List a card's transactions (v1)
    question: What transactions have been made on a card in the last 7 days?
  - id: getCardOperationsV2
    intent: List a card's transactions (v2)
    question: Can I filter a card's transactions by merchant name and amount?
  phrasing_ops: 10
  slug: raiffeisen-ru-corpcards-operation-api-api
- baseURL: https://api.raiffeisen.ru/letters
  baseurl_source: contract
  description: Переписка
  name: Raiffeisenbank (Russia) Correspondences API
  phrasing_intents:
  - id: createCorrespondence
    intent: Start a correspondence with the bank
    question: How do I start a correspondence with the bank?
  - id: searchCorrespondences
    intent: List an organization's correspondences
    question: Which correspondences has my organization received?
  - id: getCorrespondence
    intent: Get a correspondence (legacy)
    question: Can I still read a correspondence by its id with the older endpoint?
  - id: getCorrespondenceV2
    intent: Get a correspondence by id
    question: How do I read a correspondence by its id?
  phrasing_ops: 4
  slug: raiffeisen-ru-correspondences-api
- baseURL: https://api.raiffeisen.ru/payables-financing
  baseurl_source: contract
  description: Кредитор
  name: Raiffeisenbank (Russia) Creditor API
  phrasing_intents:
  - id: findOrganizations
    intent: Find a creditor by INN
    question: How do I look up a company's bank details by its INN?
  - id: getCreditors
    intent: List creditors
    question: Which creditors are set up under a given agreement?
  - id: createCreditor
    intent: Add a creditor to an agreement
    question: How do I add a company as a creditor under an agency agreement?
  phrasing_ops: 3
  slug: raiffeisen-ru-creditor-api
- baseURL: https://api.raiffeisen.ru/foreign-trade
  baseurl_source: contract
  description: Сведения о валютных операциях
  name: Raiffeisenbank (Russia) Currency Transaction Certificate API
  phrasing_intents:
  - id: unsignedCurrencyTransactionCertificate
    intent: Import unsigned currency transaction data
    question: How do I send raw XML with currency transaction details without a signature?
  - id: signedCurrencyTransactionCertificate
    intent: Send signed currency transaction data
    question: How do I send signed ISO 20022 currency transaction data?
  - id: currencyTransactionCertificateStatus
    intent: Check a currency transaction message
    question: Has my currency transaction message been processed?
  - id: currencyTransactionCertificatePaymentStatus
    intent: Check an ISO 20022 currency certificate status
    question: Has the bank accepted my ISO 20022 certificate request?
  phrasing_ops: 4
  slug: raiffeisen-ru-currency-transaction-certificate-api
- baseURL: https://api.raiffeisen.ru/foreign-trade
  baseurl_source: contract
  description: Операции с валютными переводами
  name: Raiffeisenbank (Russia) Currency Transfer API
  phrasing_intents:
  - id: unsignedCurrencyTransfer
    intent: Import unsigned currency payments
    question: How do I send a cross-border payment draft without a digital signature?
  - id: signedCurrencyTransfer
    intent: Send signed currency payments
    question: How do I send currency payments that already have a digital signature?
  - id: currencyTransferStatus
    intent: Get the status of a group payment
    question: Has my group currency payment been processed yet?
  - id: currencyTransferPaymentStatus
    intent: Check a signed payment's status
    question: Has my signed cross-border payment been credited yet?
  phrasing_ops: 4
  slug: raiffeisen-ru-currency-transfer-api
- baseURL: https://api.raiffeisen.ru/custody
  baseurl_source: contract
  description: The custody API from Raiffeisenbank (Russia) — 4 operation(s) for custody.
  name: Raiffeisenbank (Russia) Custody API
  phrasing_intents:
  - id: createStatementTask
    intent: Request a custody statement
    question: How do I request a custody statement for a date range?
  - id: getStatementTask
    intent: Check a custody statement task
    question: Has my custody statement task finished?
  - id: getStatementTasks
    intent: List custody statement tasks
    question: Which custody statement tasks have I created?
  - id: getStatementTaskResult
    intent: Download a custody statement file
    question: How do I download the zip file with my custody statement?
  phrasing_ops: 4
  slug: raiffeisen-ru-custody-api
- baseURL: https://api.raiffeisen.ru/payables-financing
  baseurl_source: contract
  description: Рабочий день
  name: Raiffeisenbank (Russia) Day API
  phrasing_intents:
  - id: workingTime
    intent: Check whether a date is a working day
    question: Is a given date a working day for factorings?
  phrasing_ops: 1
  slug: raiffeisen-ru-day-api
- baseURL: https://api.raiffeisen.ru/factoring
  baseurl_source: contract
  description: Основные условия обслуживания поставщик-дебитор
  name: Raiffeisenbank (Russia) Deal Conditions API
  phrasing_intents:
  - id: getDealConditions
    intent: Get factoring deal conditions
    question: What are the base terms of a factoring deal for a supplier?
  phrasing_ops: 1
  slug: raiffeisen-ru-dealconditions-api
- baseURL: https://api.raiffeisen.ru/fx
  baseurl_source: contract
  description: The Deals history API from Raiffeisenbank (Russia) — 3 operation(s) for deals history.
  name: Raiffeisenbank (Russia) Deals history API
  phrasing_intents:
  - id: tradesBlotter
    intent: List spot and forward deals
    question: What spot and forward deals have I done?
  - id: swapsBlotter
    intent: List swap deals
    question: Which currency swaps have I done?
  - id: deliverableConversionBlotter
    intent: List deal confirmations
    question: Which deal confirmations have I received?
  phrasing_ops: 3
  slug: raiffeisen-ru-deals-history-api
- baseURL: https://api.raiffeisen.ru/factoring
  baseurl_source: contract
  description: Дебитор
  name: Raiffeisenbank (Russia) Debtor API
  phrasing_intents:
  - id: getDebtorById
    intent: Get a debtor
    question: How do I look up a debtor by ID?
  phrasing_ops: 1
  slug: raiffeisen-ru-debtor-api
- baseURL: https://id.business.raiffeisen.ru
  baseurl_source: contract
  conformant_ops: 1
  description: Аутентификация пользователя и управление токенами OAuth2.
  name: Raiffeisenbank (Russia) Аутентификация API
  phrasing_intents:
  - id: authorize
    intent: Start the OAuth authorization code flow
    question: How do I start the OAuth authorization code flow for my client app?
  - id: token
    intent: Exchange an authorization code for tokens
    question: How do I exchange an authorization code for access and refresh tokens?
  - id: revokeToken
    intent: Revoke an access or refresh token
    question: How do I revoke an access token I no longer need?
  - id: getJwks
    intent: Get public keys for JWT signature verification
    question: Where do I get the public keys to verify JWT signatures?
  - id: tokenLiveness
    intent: Check that an access token is valid and not revoked
    question: Is my access token still valid and not revoked?
  - id: getLoginPage
    intent: Get the login form for a new authentication flow
    question: What does the login form look like before I start entering credentials?
  - id: submitLoginStep
    intent: Submit a login step
    question: How do I submit my username and password to log in?
  - id: restartLogin
    intent: Restart the login flow after an error
    question: How do I restart the login flow after a failed attempt?
  phrasing_ops: 30
  slug: raiffeisen-ru-default-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: 'Для получения информации о доставке карты Райффайзенбанк предоставляет API: * Информация о доставке карты'
  name: Raiffeisenbank (Russia) Delivery API
  phrasing_intents:
  - id: getDeliveryInfoV2
    intent: Check a card's delivery status
    question: Has my card been shipped yet?
  phrasing_ops: 1
  slug: raiffeisen-ru-delivery-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: The deprecated API from Raiffeisenbank (Russia) — 3 operation(s) for deprecated.
  name: Raiffeisenbank (Russia) Deprecated API
  phrasing_intents:
  - id: get-payments-v1-orders-orderId-transaction
    intent: Check a payment transaction's status
    question: Has the customer's payment transaction been completed?
  - id: get-payment-v1-orders-orderId
    intent: Get a payment order's details
    question: What are the details of a payment order?
  - id: post-payments-v1-orders-orderId-refunds-refundId
    intent: Refund a payment
    question: How do I refund a customer's payment?
  - id: get-payments-v1-orders-orderId-refunds-refundId
    intent: Check a refund's status
    question: Has a refund been processed yet?
  phrasing_ops: 4
  slug: raiffeisen-ru-deprecated-api
- baseURL: https://api.raiffeisen.ru/media-content
  baseurl_source: contract
  description: The dictionaries-v-1-controller API from Raiffeisenbank (Russia) — 1 operation(s) for dictionaries-v-1-controller.
  name: Raiffeisenbank (Russia) Dictionaries V 1 Controller API
  phrasing_intents:
  - id: v1GetColorDictionary
    intent: Get the color dictionary
    question: What colors are available for the app's color scheme?
  phrasing_ops: 1
  slug: raiffeisen-ru-dictionaries-v-1-controller-api
- baseURL: https://api.raiffeisen.ru/doc-recognition
  baseurl_source: contract
  description: documents recognition
  name: Raiffeisenbank (Russia) Documents API
  phrasing_intents:
  - id: uploadDocument
    intent: Upload a PDF for LLM processing
    question: How do I send a PDF document to be processed by the LLM?
  - id: getDocumentStatus
    intent: Check a document's processing status
    question: Has my uploaded document finished processing?
  phrasing_ops: 2
  slug: raiffeisen-ru-documents-api
- baseURL: https://api.raiffeisen.ru/domestic-payments
  baseurl_source: contract
  description: The domestic-payments API from Raiffeisenbank (Russia) — 15 operation(s) for domestic-payments.
  name: Raiffeisenbank (Russia) Domestic Payments API
  phrasing_intents:
  - id: import1CDomesticPayment
    intent: Import individual payments from a 1C file
    question: How do I send single payments from a 1C file?
  - id: importXmlDomesticPayment
    intent: Import individual payments from an XML file
    question: Can I upload single payments as XML instead of 1C?
  - id: importMT103DomesticPayment
    intent: Import individual payments from an MT103 file
    question: How do I import SWIFT MT103 payments?
  - id: importCsvDomesticPayment
    intent: Import individual payments from a CSV file
    question: Can I send one-off payments as a CSV file?
  - id: import1CMassPayment
    intent: Import a mass payment from a 1C file
    question: How do I send a batch of payments from a 1C file in one request?
  - id: importXmlMassPayment
    intent: Import a mass payment from an XML file
    question: Can I send a batch of payments as an XML file?
  - id: importMT103MassPayment
    intent: Import a mass payment from an MT103 file
    question: Can I upload a batch of payments as one MT103 file?
  - id: importCsvMassPayment
    intent: Import a mass payment from a CSV file
    question: Can I send many payments in one CSV file?
  phrasing_ops: 15
  slug: raiffeisen-ru-domestic-payments-api
- baseURL: https://api.raiffeisen.ru/loans-financing
  baseurl_source: contract
  description: Досрочное погашение
  name: Raiffeisenbank (Russia) Early Repayment API
  phrasing_intents:
  - id: getEarlyRepaymentsToBeSigned
    intent: List early repayments ready to sign
    question: Which early repayments are waiting for my signature?
  - id: getEarlyRepaymentSignInformation
    intent: Get signature details for early repayments
    question: What do I need to sign before approving an early repayment?
  - id: acceptSignature
    intent: Sign an early repayment with a digital signature
    question: How do I approve an early repayment with my digital signature?
  - id: deleteEarlyRepayment
    intent: Delete an early repayment
    question: Can I cancel an early repayment I no longer want?
  - id: getEarlyRepayment
    intent: Get an early repayment
    question: What are the details of one early repayment?
  - id: createEarlyRepayment
    intent: Create an early repayment
    question: How do I pay off a loan early?
  - id: updateEarlyRepayment
    intent: Update an early repayment
    question: Can I change an early repayment after it's created?
  phrasing_ops: 7
  slug: raiffeisen-ru-earlyrepayment-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: 'API для управления категориями трат: * Получение категорий MCC * Создание и применение категорий трат по категориям и MCC * Получение сохраненных категорий трат'
  name: Raiffeisenbank (Russia) Expenses Categories API
  phrasing_intents:
  - id: getExpenseCategories
    intent: List card spending categories
    question: What spending categories are available for cards?
  - id: getExpenseCategory
    intent: Get a card spending category
    question: What MCC codes belong to a spending category?
  - id: getClientExpenseCategoryRestrictions
    intent: List spending category restrictions
    question: Which spending categories are restricted on a card or account?
  - id: applyExpenseCategoryRestriction
    intent: Restrict a spending category
    question: How do I block a spending category on a card?
  - id: removeExpenseCategoryRestriction
    intent: Remove a spending category restriction
    question: How do I lift a spending category block?
  - id: getExpenseCategoryRestrictionNames
    intent: List saved spending categories
    question: What spending categories have I saved?
  - id: createExpenseCategoryRestriction
    intent: Create a spending category
    question: How do I create a new spending category?
  phrasing_ops: 7
  slug: raiffeisen-ru-expenses-categories-api-api
- baseURL: https://api.raiffeisen.ru/payables-financing
  baseurl_source: contract
  description: Счета на оплату комиссий
  name: Raiffeisenbank (Russia) Fee Invoice API
  phrasing_intents:
  - id: getFeeInvoicesDebt
    intent: Get commission debt for a contract
    question: How much commission debt remains on a contract?
  phrasing_ops: 1
  slug: raiffeisen-ru-feeinvoice-api
- baseURL: https://api.raiffeisen.ru/foreign-trade
  baseurl_source: contract
  description: Загрузка, проверка и скачивание вложений
  name: Raiffeisenbank (Russia) Files API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a file for currency control
    question: How do I upload a contract document for currency control review?
  - id: getFileMetadata
    intent: Get a currency control file's metadata
    question: When does a currency control file expire?
  - id: downloadFile
    intent: Download a currency control file
    question: Can I download a currency control file I uploaded?
  phrasing_ops: 3
  slug: raiffeisen-ru-files-api
- baseURL: https://api.raiffeisen.ru/factoring
  baseurl_source: contract
  description: Запрос на финансирование
  name: Raiffeisenbank (Russia) Financing Request API
  phrasing_intents:
  - id: getFinancingRequests
    intent: List financing requests
    question: Which of my factoring financing requests are still pending?
  - id: createFinancingRequest
    intent: Request factoring financing for supplies
    question: How do I ask for factoring financing on my outstanding supplies?
  - id: deleteFinancingRequest
    intent: Archive a financing request
    question: How do I archive a financing request?
  - id: getFinancingRequestById
    intent: Get a financing request
    question: What are the details of one financing request?
  phrasing_ops: 4
  slug: raiffeisen-ru-financingrequest-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: 'Для фискализации чеков через партнёра Райффайзенбанк предоставляет API из следующих запросов: * Сохранение чека * Регистрация чека * Получение статуса чека Взаимодействие осуществляется по протоколу H'
  name: Raiffeisenbank (Russia) Fiscal Controller API
  phrasing_intents:
  - id: post-fiscal-v1-receipts-sell
    intent: Save a sales receipt
    question: How do I create a fiscal receipt for a sale?
  - id: put-fiscal-v1-receipts-sell-receiptNumber
    intent: Register a sales receipt
    question: How do I send a sales receipt to the fiscal data operator?
  - id: get-fiscal-v1-receipts-sell-receiptNumber
    intent: Check a sales receipt's status
    question: Has my sales receipt been registered yet?
  - id: post-fiscal-v1-receipts-refund
    intent: Save a fiscal refund receipt
    question: How do I register a refund receipt in Raif Pay?
  - id: put-fiscal-v1-receipts-refund-receiptNumber
    intent: Register a refund receipt
    question: How do I send a refund receipt to the fiscal data office?
  - id: get-fiscal-v1-receipts-refund-receiptNumber
    intent: Check a refund receipt's registration status
    question: Has my refund receipt been registered with the tax authority yet?
  phrasing_ops: 6
  slug: raiffeisen-ru-fiscal-controller-api
- baseURL: https://api.raiffeisen.ru/fx
  baseurl_source: contract
  description: The Forward API from Raiffeisenbank (Russia) — 3 operation(s) for forward.
  name: Raiffeisenbank (Russia) Forward API
  phrasing_intents:
  - id: getForwardValueDates
    intent: Get forward settlement dates for instruments
    question: Which settlement dates are available for a forward on a given currency pair?
  - id: getNdfFixingReferences
    intent: Get the spot fixing reference for an NDF
    question: What fixing reference does the bank use to compare the forward rate for an NDF?
  - id: getForwardRfq
    intent: Get a forward exchange rate quote
    question: What is the forward rate for buying or selling a currency pair?
  phrasing_ops: 3
  slug: raiffeisen-ru-forward-api
- baseURL: https://api.raiffeisen.ru/foreign-trade
  baseurl_source: contract
  description: Операции с распоряжениями о распределении валютной выручки
  name: Raiffeisenbank (Russia) Funds Distribution Order API
  phrasing_intents:
  - id: unsignedFundsDistributionOrder
    intent: Import unsigned currency-revenue distribution orders
    question: How do I submit a currency-revenue distribution order that hasn't been signed yet?
  - id: signedFundsDistributionOrder
    intent: Import signed currency-revenue distribution orders
    question: Where do I send a currency-revenue distribution order that is already signed?
  - id: fundsDistributionOrderStatus
    intent: Check status of a currency distribution message
    question: Has my currency distribution message been processed?
  - id: fundsDistributionOrderDocumentStatus
    intent: Check status of one distribution order
    question: Has a specific distribution order in my message been processed?
  phrasing_ops: 4
  slug: raiffeisen-ru-funds-distribution-order-api
- baseURL: https://api.raiffeisen.ru/client-tariffs
  baseurl_source: contract
  description: The future-client-tariff-plan-controller API from Raiffeisenbank (Russia) — 1 operation(s) for future-client-tariff-plan-controller.
  name: Raiffeisenbank (Russia) Future Client Tariff Plan Controller API
  phrasing_intents:
  - id: getFutureClientTariffPlanPublicProjectionsByCnum
    intent: List a client's future tariff plans
    question: What future tariff plans are projected for a client?
  phrasing_ops: 1
  slug: raiffeisen-ru-future-client-tariff-plan-controller-api
- baseURL: https://api.raiffeisen.ru/trade-finance
  baseurl_source: contract
  description: Выпущенные гарантии в кабинете бенефициара
  name: Raiffeisenbank (Russia) Guarantee Beneficiary API
  phrasing_intents:
  - id: searchByFilter
    intent: Search the beneficiary's guarantees
    question: Which guarantees has my company been issued as beneficiary?
  - id: findById
    intent: Get one guarantee as beneficiary
    question: What are the details of a specific guarantee I am beneficiary of?
  phrasing_ops: 2
  slug: raiffeisen-ru-guarantee-beneficiary-api
- baseURL: https://api.raiffeisen.ru/trade-finance
  baseurl_source: contract
  description: Отказы от прав
  name: Raiffeisenbank (Russia) Guarantee Renunciation API
  phrasing_intents:
  - id: findById_1
    intent: Get one guarantee renunciation
    question: How do I look up a single guarantee renunciation by its ID?
  - id: getRenunciationsByGuaranteeId
    intent: List renunciations for a guarantee
    question: Which guarantee renunciations exist for a given guarantee ID?
  - id: count_1
    intent: Count guarantee renunciations
    question: How many guarantee renunciations does my organization have?
  - id: getStatusHistory
    intent: Get status history of a renunciation
    question: How has the status of a guarantee renunciation changed over time?
  phrasing_ops: 4
  slug: raiffeisen-ru-guarantee-renunciation-api
- baseURL: https://api.raiffeisen.ru/trade-finance
  baseurl_source: contract
  description: Печатные формы для отказов от прав
  name: Raiffeisenbank (Russia) Guarantee Renunciation Forms API
  phrasing_intents:
  - id: getPrintForm
    intent: Generate a guarantee renunciation print form
    question: How do I print the form a beneficiary needs to renounce a guarantee?
  phrasing_ops: 1
  slug: raiffeisen-ru-guarantee-renunciation-forms-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: Схема сценария работы с выставлением счета со стороны Получателя. Применяется в тех случаях, когда нужно выставить счета с использование СБП B2B или Платежного поручения <a href='images/b2b-invoice.sv
  name: Raiffeisenbank (Russia) Invoice API
  phrasing_intents:
  - id: createInvoice
    intent: Выставить счет по СБП
    question: Как выставить счет на оплату через СБП?
  - id: getInvoice
    intent: Посмотреть выставленный счет
    question: Как проверить статус выставленного счета?
  - id: cancelInvoice
    intent: Отменить выставленный счет
    question: Как отменить счет, который я выставил?
  - id: generateInvoicePdf
    intent: Скачать PDF выставленного счета
    question: Как получить PDF-копию выставленного счета?
  phrasing_ops: 4
  slug: raiffeisen-ru-invoice-api
- baseURL: https://api.raiffeisen.ru/trade-finance
  baseurl_source: contract
  description: Выпущенные гарантии
  name: Raiffeisenbank (Russia) Issued guarantees API
  phrasing_intents:
  - id: getActivesByCnum
    intent: List active guarantees for a client
    question: Which guarantees are still active for a given client number?
  - id: getFeesForClientInExcel
    intent: Export one guarantee's commission schedule to Excel
    question: How do I get the commission schedule for a single guarantee as an Excel file?
  - id: getAllFeesForClientInExcel
    intent: Export commission schedules for several guarantees to Excel
    question: Can I export the commission schedules for many guarantees into one Excel file?
  - id: getChangeLogList
    intent: List changes made to a guarantee
    question: What changes have been made to a particular guarantee?
  - id: getAllByFilterAndCNum
    intent: List guarantees matching a client number and filter
    question: How do I find guarantees for a client that match a filter?
  phrasing_ops: 5
  slug: raiffeisen-ru-issued-guarantees-api
- baseURL: https://api.raiffeisen.ru/payables-financing
  baseurl_source: contract
  description: Лимит
  name: Raiffeisenbank (Russia) Limit API
  phrasing_intents:
  - id: getLimits
    intent: Get the credit limit
    question: What is the credit limit for a client?
  phrasing_ops: 1
  slug: raiffeisen-ru-limit-api
- baseURL: https://api.raiffeisen.ru/loans-financing
  baseurl_source: contract
  description: Транш
  name: Raiffeisenbank (Russia) Loan API
  phrasing_intents:
  - id: getLoans
    intent: List a facility's credit lines
    question: Which credit lines does a facility have?
  phrasing_ops: 1
  slug: raiffeisen-ru-loan-api
- baseURL: https://api.raiffeisen.ru/letters
  baseurl_source: contract
  description: Письма
  name: Raiffeisenbank (Russia) Mails API
  phrasing_intents:
  - id: createMail
    intent: Create a letter in a correspondence
    question: How do I create a new letter in a correspondence?
  - id: uploadAttachments
    intent: Upload attachments to a letter
    question: How do I attach files to a letter?
  - id: getAttachment
    intent: Download an attachment from a letter
    question: How do I download an attachment from a letter?
  - id: getAttachmentInfo
    intent: Check an attachment's size without downloading it
    question: Can I check an attachment's size without downloading it?
  - id: submitMail
    intent: Submit a letter with a certificate signature
    question: How do I submit a letter with a certificate signature?
  - id: submitMailV2
    intent: Submit a letter using the v2 endpoint
    question: Is there a v2 endpoint for submitting a letter?
  phrasing_ops: 6
  slug: raiffeisen-ru-mails-api
- baseURL: https://api.raiffeisen.ru/loro
  baseurl_source: contract
  description: Конвертация MX и MT сообщений
  name: Raiffeisenbank (Russia) Конвертация MX и MT сообщений API
  phrasing_intents:
  - id: convertMtMessageToMxFormat
    intent: Convert an MT message to MX
    question: How do I convert a SWIFT MT message into MX format?
  - id: convertMxMessageToMtFormat
    intent: Convert an MX message to MT format
    question: How can I convert a SWIFT MX message to MT for the Raiffeisen bank?
  phrasing_ops: 2
  slug: raiffeisen-ru-mx-mt-api
- baseURL: https://api.raiffeisen.ru/pay-control
  baseurl_source: contract
  description: Уведомление
  name: Raiffeisenbank (Russia) Notice API
  phrasing_intents:
  - id: getNotices
    intent: List payment notices
    question: Which payment notices have been sent to my customers?
  - id: getNoticeById
    intent: Get a payment notice
    question: What are the details of one payment notice?
  - id: getNoticeDigest
    intent: Get a notice summary
    question: Can I get a short summary of a payment notice?
  - id: getNoticeByConditionId
    intent: Find a notice by its conditions
    question: Can I find a notice using the conditions it was created under?
  - id: sendNoticeToSigningOnPaper
    intent: Send a notice to paper signing
    question: How do I move a notice into paper signing?
  phrasing_ops: 5
  slug: raiffeisen-ru-notice-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: The notification-external API from Raiffeisenbank (Russia) — 2 operation(s) for notification-external.
  name: Raiffeisenbank (Russia) Notification External API
  phrasing_intents:
  - id: postV1Notifications
    intent: Create a payment notification
    question: How do I send a payment notification to a customer?
  - id: deleteV1Notification
    intent: Delete a payment notification
    question: How do I remove a notification I sent?
  phrasing_ops: 2
  slug: raiffeisen-ru-notification-external-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: The notification-settings-external API from Raiffeisenbank (Russia) — 2 operation(s) for notification-settings-external.
  name: Raiffeisenbank (Russia) Notification Settings External API
  phrasing_intents:
  - id: postV1NotificationSettings
    intent: Create notification settings for a merchant
    question: How do I set up email notifications for my merchant?
  - id: getV1NotificationSettings
    intent: Get a merchant's notification settings
    question: What notification settings are configured for my merchant?
  - id: deleteV1NotificationSettings
    intent: Delete a merchant notification setting
    question: How do I remove a notification setting from a merchant?
  phrasing_ops: 3
  slug: raiffeisen-ru-notification-settings-external-api
- baseURL: https://api.raiffeisen.ru/factoring
  baseurl_source: contract
  description: Контекст факторингового предложения и доступности
  name: Raiffeisenbank (Russia) Offer API
  phrasing_intents:
  - id: getOffer
    intent: Get a factoring offer
    question: What eligibility and indicative conditions does a factoring offer have?
  phrasing_ops: 1
  slug: raiffeisen-ru-offer-api
- baseURL: https://api.raiffeisen.ru/fx
  baseurl_source: contract
  description: The Option API from Raiffeisenbank (Russia) — 1 operation(s) for option.
  name: Raiffeisenbank (Russia) Option API
  phrasing_intents:
  - id: getOptionQuote
    intent: Request an option premium quote
    question: How do I get the premium for an option on a given strike and value date?
  phrasing_ops: 1
  slug: raiffeisen-ru-option-api
- baseURL: https://api.raiffeisen.ru/payables-financing
  baseurl_source: contract
  description: Поручение
  name: Raiffeisenbank (Russia) Order API
  phrasing_intents:
  - id: getOrders
    intent: Search payment orders
    question: How do I find payment orders for a factoring agreement?
  - id: getOrderById
    intent: Get a payment order
    question: What are the details of one payment order?
  - id: getTotalDebt
    intent: Get the total debt on an agreement
    question: What is the total outstanding debt under a factoring agreement?
  - id: getPaymentOrderReport
    intent: Download a payment order PDF
    question: How do I download the bank-signed payment order as a PDF?
  - id: getPaymentOrderReportSize
    intent: Check a payment order PDF size
    question: How big is the payment order PDF for a given order?
  - id: getPaymentOrdersReportSize
    intent: Check a payment orders ZIP size
    question: How big is the ZIP of payment orders for a batch of orders?
  - id: getPaymentOrdersReport
    intent: Download payment orders as a ZIP
    question: How do I download several payment orders as one ZIP file?
  - id: createDynamicPaymentLink
    intent: Create a dynamic payment link
    question: How do I create a dynamic payment link for a customer?
  phrasing_ops: 11
  slug: raiffeisen-ru-order-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: 'Методы для работы с заказами: создание, получение списка, получение информации о заказе.'
  name: Raiffeisenbank (Russia) Orders API
  phrasing_intents:
  - id: get-payments-v1-merchants-publicId-orders-id
    intent: Get an order
    question: How do I look up a customer's order by its ID?
  - id: post-payments-v2-orders-orderId-clear
    intent: Clear an order
    question: How do I force a settlement of an order?
  phrasing_ops: 2
  slug: raiffeisen-ru-orders-api
- baseURL: https://api.raiffeisen.ru/payables-financing
  baseurl_source: contract
  description: Пакет поручений
  name: Raiffeisenbank (Russia) Packet API
  phrasing_intents:
  - id: getPackets
    intent: List payment packets
    question: Which payment packets have been uploaded under my agreement?
  - id: createPacket
    intent: Upload a packet of payment orders
    question: How do I upload a batch of payment orders as one packet?
  - id: getPacketById
    intent: Get a payment packet
    question: What orders are in a specific packet?
  phrasing_ops: 3
  slug: raiffeisen-ru-packet-api
- baseURL: https://api.raiffeisen.ru/loro
  baseurl_source: contract
  description: Валидация PACS.009.01 и PACS.008.01 сообщений mx формата
  name: Raiffeisenbank (Russia) Валидация pacs сообщений API
  phrasing_intents:
  - id: validatePacs
    intent: Validate a PACS message
    question: How can I check a PACS.009.01 or PACS.008.01 message for errors before sending?
  phrasing_ops: 1
  slug: raiffeisen-ru-pacs-api
- baseURL: https://api.raiffeisen.ru/payables-financing
  baseurl_source: contract
  description: Парсер файлов реестров
  name: Raiffeisenbank (Russia) Parser API
  phrasing_intents:
  - id: parsePacket
    intent: Parse a payment orders packet file
    question: How do I turn a Пакет поручений file into structured payment records?
  - id: parseTaxPacket
    intent: Parse a tax payment orders packet file
    question: How do I parse a Пакет поручений file that contains tax payments?
  - id: createTaxPacket
    intent: Submit tax payment orders
    question: How do I submit payment orders for tax payments?
  phrasing_ops: 3
  slug: raiffeisen-ru-parser-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: 'Для реализации взаимодействия с партнёром Райффайзенбанк предоставляет API для: * открытия платежной формы с использованием HTTP запросов; * получения информации о статусе заказа.'
  name: Raiffeisenbank (Russia) Pay Controller API
  phrasing_intents:
  - id: get-payments-v1-merchants-publicId-orders-id
    intent: Get a merchant order
    question: How do I look up a customer's order by its ID?
  - id: delete-payment-v1-orders-orderId
    intent: Cancel an unpaid merchant order
    question: How do I cancel a customer's order that hasn't been paid yet?
  - id: createRefundV2
    intent: Refund a merchant order
    question: How do I issue a refund to a customer for a merchant order?
  - id: post-payments-v2-orders-orderId-clear
    intent: Force settle a merchant order
    question: How do I force settle a merchant order and clear its payments?
  - id: getRefundV2
    intent: Check a refund's status
    question: Has a refund I issued been processed yet?
  - id: get-fiscal-v1-orders-orderId-receipts
    intent: List a merchant order's fiscal receipts
    question: Which fiscal receipts have been registered for a merchant order?
  - id: get-fiscal-v1-orders-orderId-refunds-refundId-receipt
    intent: Get a refund's fiscal receipt
    question: Where can I see the fiscal receipt for a refund?
  phrasing_ops: 7
  slug: raiffeisen-ru-pay-controller-api
- baseURL: https://api.raiffeisen.ru/adm
  baseurl_source: contract
  description: The payer-email-change API from Raiffeisenbank (Russia) — 1 operation(s) for payer-email-change.
  name: Raiffeisenbank (Russia) Payer Email Change API
  phrasing_intents:
  - id: updateCode
    intent: Change a payer's email on a code
    question: How do I change the email on a payer code so checks are sent to the right address?
  phrasing_ops: 1
  slug: raiffeisen-ru-payer-email-change-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: Простой способ для интеграции. Клиента необходимо перенаправить на платежную форму, передав параметры заказа.<br><br> [[Схема взаимодействия]](#section/Shema-raboty/Platezhnaya-forma-banka).
  name: Raiffeisenbank (Russia) Payform API
  phrasing_intents:
  - id: get-pay
    intent: Open a payment form for a customer
    question: How does a customer pay a merchant's order through the payment form?
  - id: post-pay
    intent: Create a payment and open the form
    question: How do I create a payment order and open the form for my customer?
  - id: post-v1-merchants-publicId-forms
    intent: Create a subscription form for SberPay or card
    question: How do I get a link for a customer to bind their SberPay account or card?
  - id: post-payments-v1-merchants-publicId-orders-payment-link2
    intent: Create an order and get a payment link
    question: How do I create an order and get a payment link for a customer?
  phrasing_ops: 4
  slug: raiffeisen-ru-payform-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: The payout-accounts API from Raiffeisenbank (Russia) — 1 operation(s) for payout-accounts.
  name: Raiffeisenbank (Russia) Payout Accounts API
  phrasing_intents:
  - id: get-v1-payout-accounts-list
    intent: List payout accounts
    question: Which payout accounts does my customer have?
  phrasing_ops: 1
  slug: raiffeisen-ru-payout-accounts-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: 'Для реализации взаимодействия с партнёром Райффайзенбанк предоставляет API из следующих запросов: * получение списка банков, принимающих выплаты по СБП, * запрос на проведение выплаты, * запрос на соз'
  name: Raiffeisenbank (Russia) Payout Controller API
  phrasing_intents:
  - id: get-payout-v1-sbp-banks
    intent: List banks that accept SBP payouts
    question: Which Russian banks can receive payouts through the System for Transfer of Funds (SBP)?
  - id: get-payout-v2-sbp-banks
    intent: List SBP payout banks (v2)
    question: Is there a v2 endpoint for the list of SBP payout banks?
  - id: get-payout-v3-sbp-banks
    intent: List SBP payout banks with BIK
    question: Can I get the SBP payout bank list that includes BIK codes?
  - id: post-payout-v1-payouts
    intent: Send a payout (v1)
    question: How do I send a payout to a recipient's bank account?
  - id: post-v2-payouts
    intent: Send a payout (v2)
    question: Is there a v2 endpoint for sending a payout?
  - id: post-payout-v1-payouts-draft
    intent: Create a payout draft (v1)
    question: Can I create a draft payout and check it before sending?
  - id: get-payout-v1-payouts-id
    intent: Get a payout (v1)
    question: How do I check the status of a payout sent through the v1 endpoint?
  - id: put-payout-v1-payouts-id
    intent: Confirm a payout (v1)
    question: How do I confirm a payout after creating a draft with the v1 endpoint?
  phrasing_ops: 21
  slug: raiffeisen-ru-payout-controller-api
- baseURL: https://api.raiffeisen.ru/payroll
  baseurl_source: contract
  description: The payroll-statements-methods API from Raiffeisenbank (Russia) — 3 operation(s) for payroll-statements-methods.
  name: Raiffeisenbank (Russia) Payroll Statements Methods API
  phrasing_intents:
  - id: create-statement
    intent: Create a payroll statement
    question: How do I create a payroll statement for employees?
  - id: get-statement-status
    intent: Check a payroll statement's status
    question: Has my payroll statement been executed yet?
  - id: get-statement-transfers
    intent: List transfers in a payroll statement
    question: Which transfers in a payroll statement have gone through?
  phrasing_ops: 3
  slug: raiffeisen-ru-payroll-statements-methods-api
- baseURL: https://api.raiffeisen.ru/payables-financing
  baseurl_source: contract
  description: Заявление на досрочное погашение основного долга
  name: Raiffeisenbank (Russia) Proposition API
  phrasing_intents:
  - id: propositionsSearch
    intent: Search early repayment propositions
    question: Can I find early repayment propositions for a loan agreement?
  - id: createPropositions
    intent: Create an early repayment proposition
    question: How do I submit an early repayment proposition for a loan?
  - id: changePropositionStatusToRetired
    intent: Archive an early repayment proposition
    question: How do I archive an early repayment proposition?
  - id: getPropositionsDigests
    intent: Get digests of early repayment propositions
    question: Can I fetch digest hashes for several early repayment propositions?
  - id: propositionsSign
    intent: Submit a signature for a proposition
    question: How do I send a signature for an early repayment proposition?
  phrasing_ops: 5
  slug: raiffeisen-ru-proposition-api
- baseURL: https://pay.raif.ru/api
  baseurl_source: contract
  description: 'Для реализации взаимодействия с партнёром Райффайзенбанк предоставляет API из следующих запросов: * отмена QR-кода, * получение данных по зарегистрированному QR-коду, * получение данных по платежу, * '
  name: Raiffeisenbank (Russia) QR API
  phrasing_intents:
  - id: createQrV2
    intent: Register a static or dynamic QR for SBP
    question: How do I generate a static QR code for a customer to pay over SBP?
  - id: deleteQrV2
    intent: Cancel a registered QR
    question: How do I cancel a QR code before it is paid?
  - id: getQrV2
    intent: Get a registered QR code's details
    question: What are the details of a QR code I registered earlier?
  - id: updateStaticQr
    intent: Replace a static QR's parameters
    question: How do I change the amount on a static QR?
  - id: getPaymentInfo
    intent: Get the payment behind a QR
    question: Has the payment behind my QR been made?
  - id: get-payments-v1-merchants-publicId-orders-id-sbp
    intent: Check an SBP order's status
    question: Has the customer paid for my SBP order?
  - id: createRefundOld
    intent: Refund a payment over SBP
    question: How do I refund a customer's SBP payment?
  - id: getRefundOld
    intent: Check a refund's status
    question: Has my refund been processed?
  phrasing_ops: 10
  slug: raiffeisen-ru-qr-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: The qr-sender API from Raiffeisenbank (Russia) — 5 operation(s) for qr-sender.
  name: Raiffeisenbank (Russia) Qr Sender API
  phrasing_intents:
  - id: getQr
    intent: Get a payment link
    question: How do I fetch the details of a payment link?
  - id: createPayment
    intent: Send a single payment
    question: How do I send one payment to a recipient?
  - id: getPaymentOld
    intent: Get a single payment
    question: How do I check the status of one payment?
  - id: createPaymentBundles
    intent: Send a batch of payments
    question: How do I send many payments in one batch?
  - id: getPaymentBundleById
    intent: Get a payment batch
    question: How do I check the status of a payment batch?
  phrasing_ops: 5
  slug: raiffeisen-ru-qr-sender-api
- baseURL: https://pay.raif.ru/api
  baseurl_source: contract
  description: 'Для реализации взаимодействия с кассовой ссылкой СБП (QRVariable) Райффайзенбанк предоставляет API из следующих запросов: * создание заказа * проведение возврата * получение статуса возврата * получен'
  name: Raiffeisenbank (Russia) QR Variable API
  phrasing_intents:
  - id: bindDraftQrToMerchant
    intent: Bind a draft QR to a merchant
    question: How do I attach a draft QR code to my merchant account?
  - id: createOrderQRVariable
    intent: Create a variable QR order
    question: How do I create a new order that can be paid by scanning a variable QR code?
  - id: getOrderQRVariable
    intent: Get a variable QR order
    question: Has a variable QR order been paid yet?
  - id: cancelOrderQRVariable
    intent: Cancel a variable QR order
    question: Can I cancel a variable QR order before it is paid?
  - id: createRefundOld
    intent: Refund a variable QR order
    question: How do I refund a customer who paid by scanning a variable QR code?
  - id: getRefundOld
    intent: Check a refund status
    question: Has my refund been processed yet?
  - id: getBanksForRefunds
    intent: List banks that accept SBP refunds
    question: Which banks accept refunds made through the SBP?
  phrasing_ops: 7
  slug: raiffeisen-ru-qrvariable-api
- baseURL: https://api.raiffeisen.ru/exchange-rate
  baseurl_source: contract
  description: API курса валют ЦБ
  name: Raiffeisenbank (Russia) Rates API
  phrasing_intents:
  - id: rateByDate
    intent: Get a currency exchange rate for a date
    question: What was the exchange rate between two currencies on a specific day?
  phrasing_ops: 1
  slug: raiffeisen-ru-rates-api-api
- baseURL: https://api.raiffeisen.ru/factoring
  baseurl_source: contract
  description: Реестр поставок
  name: Raiffeisenbank (Russia) Registry API
  phrasing_intents:
  - id: parseRegistry
    intent: Parse a factoring supply registry
    question: How do I parse a supply registry for factoring at Raiffeisen?
  phrasing_ops: 1
  slug: raiffeisen-ru-registry-api
- baseURL: https://api.raiffeisen.ru/factoring
  baseurl_source: contract
  description: Отчет
  name: Raiffeisenbank (Russia) Report API
  phrasing_intents:
  - id: getRegisteredSuppliesReport
    intent: Generate a report of registered supplies
    question: How do I get a report of supplies registered in a factoring agreement?
  phrasing_ops: 1
  slug: raiffeisen-ru-report-api
- baseURL: https://api.raiffeisen.ru/bank-statements
  baseurl_source: contract
  description: The Report V1 API from Raiffeisenbank (Russia) — 12 operation(s) for report v1.
  name: Raiffeisenbank (Russia) Report V1 API
  phrasing_intents:
  - id: xmlRequest
    intent: Generate an XML statement report
    question: How do I generate an XML statement report for a period?
  - id: excelRequest
    intent: Generate an Excel statement report
    question: How do I export a statement as an Excel file?
  - id: mt942Request
    intent: Generate an MT942 statement report
    question: How do I generate a SWIFT MT942 statement report?
  - id: mt942DeltaRequest
    intent: Generate an MT942 delta statement
    question: How do I get the next incremental MT942 statement for today?
  - id: mt940Request
    intent: Generate an MT940 statement report
    question: How do I generate an MT940 statement report?
  - id: pdfAttachmentsRequest
    intent: Generate PDF attachments to a statement
    question: How do I generate PDF attachments for statement lines?
  - id: pdfRequest
    intent: Generate a PDF statement with or without attachments
    question: How do I generate a signed PDF statement with attachments?
  - id: oneCRequest
    intent: Generate a 1C statement report
    question: How do I generate a 1C statement report for a period?
  phrasing_ops: 13
  slug: raiffeisen-ru-report-v1-api
- baseURL: https://api.raiffeisen.ru/bank-statements
  baseurl_source: contract
  description: The Report V1 Sync API from Raiffeisenbank (Russia) — 3 operation(s) for report v1 sync.
  name: Raiffeisenbank (Russia) Report V1 Sync API
  phrasing_intents:
  - id: mt940SyncRequest
    intent: Generate a bank statement in MT940 format
    question: How do I download a full MT940 statement for a date range?
  - id: mt942SyncRequest
    intent: Generate a bank statement in MT942 format
    question: How do I get a standard MT942 statement for a date range?
  - id: mt942DeltaSyncRequest
    intent: Get a daily incremental MT942 statement
    question: How do I get the next incremental MT942 statement for today?
  phrasing_ops: 3
  slug: raiffeisen-ru-report-v1-sync-api
- baseURL: https://api.raiffeisen.ru/bank-statements
  baseurl_source: contract
  description: The Report V2 API from Raiffeisenbank (Russia) — 1 operation(s) for report v2.
  name: Raiffeisenbank (Russia) Report V2 API
  phrasing_intents:
  - id: oneCRequestV2
    intent: Generate a 1C statement
    question: How do I generate a 1C-format statement for my account?
  phrasing_ops: 1
  slug: raiffeisen-ru-report-v2-api
- baseURL: https://api.raiffeisen.ru/treasury
  baseurl_source: contract
  description: The reports API from Raiffeisenbank (Russia) — 3 operation(s) for reports.
  name: Raiffeisenbank (Russia) Reports API
  phrasing_intents:
  - id: createAccountBalancesReport
    intent: Request an account balances report
    question: How do I get a report of balances across all treasury accounts?
  - id: getReports
    intent: List my treasury reports
    question: Which reports have I requested for my treasury?
  - id: downloadReport
    intent: Скачать отчет казначейства
    question: Где взять отчет, который подготовил Единое казначейство?
  phrasing_ops: 3
  slug: raiffeisen-ru-reports-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: 'Схема сценария работы с многоразовым Qr со стороны Получателя. Он удобен, когда транзакции носят повторяющийся характер или требуется обеспечить удобство для плательщика, позволяя использовать одну и '
  name: Raiffeisenbank (Russia) Reusable Payment Link API
  phrasing_intents:
  - id: createReusablePaymentLink
    intent: Create a reusable B2B payment link
    question: How do I let a customer pay my company by SberPayment without sending an invoice?
  - id: getReusablePaymentLink
    intent: Get a reusable payment link
    question: What is the status of a reusable payment link I created?
  - id: deleteReusablePaymentLink
    intent: Cancel a reusable payment link
    question: How do I cancel a reusable payment link so it can't be paid?
  - id: getReusablePaymentLinkTransactions
    intent: List transactions on reusable payment links
    question: Which payments went through my reusable payment links last month?
  phrasing_ops: 4
  slug: raiffeisen-ru-reusable-payment-link-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: The rp-accounting-account API from Raiffeisenbank (Russia) — 2 operation(s) for rp-accounting-account.
  name: Raiffeisenbank (Russia) Rp Accounting Account API
  phrasing_intents:
  - id: get-v1-accounts
    intent: List accounts
    question: Which accounts do I have access to?
  - id: get-v1-accounts-{id}
    intent: Get an account
    question: What details are available for one account?
  phrasing_ops: 2
  slug: raiffeisen-ru-rp-accounting-account-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: The rp-accounting API from Raiffeisenbank (Russia) — 2 operation(s) for rp-accounting.
  name: Raiffeisenbank (Russia) Rp Accounting API
  phrasing_intents:
  - id: get-v1-accounts
    intent: List my bank accounts
    question: Which accounts do I have in the Raiffeisen B2B payment system?
  - id: get-v1-accounts-{id}
    intent: Get one account
    question: What details are on a specific account?
  phrasing_ops: 2
  slug: raiffeisen-ru-rp-accounting-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: В данном разделе описаны методы, расширяющие сценарий проведения платежа.
  name: Raiffeisenbank (Russia) Scenario Expansion API
  phrasing_intents:
  - id: post-payments-v2-merchants-publicId-orders-orderId-refunds
    intent: Refund a payment
    question: How do I refund a customer's payment on an order?
  - id: get-payments-v2-merchants-publicId-orders-orderId-refunds-refundId
    intent: Get a refund
    question: What is the status of a refund I issued?
  - id: post-payments-v2-merchants-publicId-orders-orderId-clear
    intent: Force a settlement on an order
    question: How do I force a settlement on an order?
  - id: get-v1-merchants-publicId-subscriptions-id
    intent: Get a subscription
    question: What are the details of a subscription?
  - id: delete-v1-merchants-publicId-subscriptions-id
    intent: Cancel a subscription
    question: How do I cancel a subscription?
  phrasing_ops: 5
  slug: raiffeisen-ru-scenario-expansion-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: Этот раздел позволяет вам удобно управлять распределением денег при получении денежных средств через СБП B2B. Вы можете создать заказ и указать, на какие счета и в каком объёме нужно зачислить получен
  name: Raiffeisenbank (Russia) Splits API
  phrasing_intents:
  - id: createPaymentLinkSplits
    intent: Create a split-order payment link
    question: How do I create a payment link where the amount splits between several recipients?
  - id: getQrImage
    intent: Get the QR image for a split-order link
    question: How do I get a QR code image for a split-order payment link?
  - id: getOrderSplitsPaymentLinkInfo
    intent: Get a split-order payment link
    question: What are the details of a split-order payment link I created?
  - id: deleteOrderSplits
    intent: Cancel a split-order payment link
    question: How do I cancel a split-order payment link that hasn't been paid yet?
  - id: createOrder
    intent: Create a split payment order
    question: How do I create a split payment order?
  - id: putOrder
    intent: Create or update a payment link
    question: Can I change the amount or comment on a payment link I already created?
  - id: getOrder
    intent: Check a payment link's status
    question: Has a payment link been paid yet?
  - id: cancelOrder
    intent: Cancel a payment link
    question: How do I cancel a payment link that hasn't been paid?
  phrasing_ops: 11
  slug: raiffeisen-ru-splits-api
- baseURL: https://api.raiffeisen.ru/fx
  baseurl_source: contract
  description: The Spot API from Raiffeisenbank (Russia) — 3 operation(s) for spot.
  name: Raiffeisenbank (Russia) Spot API
  phrasing_intents:
  - id: tradesRates
    intent: Get a spot exchange rate
    question: What is the spot rate for buying or selling a currency pair?
  - id: tradesDigest
    intent: Request a deal digest for a spot trade
    question: How do I get a signed digest for a spot FX trade before placing an order?
  - id: tradesCreate
    intent: Place a spot trade
    question: How do I place a spot FX trade after signing the deal digest?
  phrasing_ops: 3
  slug: raiffeisen-ru-spot-api
- baseURL: https://api.raiffeisen.ru/factoring
  baseurl_source: contract
  description: Сублимит - лимит на дебитора в рамках конкретного договора Факторинга
  name: Raiffeisenbank (Russia) Sublimit API
  phrasing_intents:
  - id: getSublimits
    intent: Get sublimits for a factoring deal
    question: What sublimits are available for a factoring deal?
  phrasing_ops: 1
  slug: raiffeisen-ru-sublimit-api
- baseURL: https://pay.raif.ru/api
  baseurl_source: contract
  description: Для включения подписок необходима дополнительная настройка. Для этого заполните заявку в [Онлайн-банке](https://www.rbo.raiffeisen.ru/sign-form/subscription). Посмотреть клиентский путь можно с помощь
  name: Raiffeisenbank (Russia) Subscription API
  phrasing_intents:
  - id: createSubscription
    intent: Create a QR for a subscription
    question: How do I generate a QR code that lets a customer subscribe to a recurring payment?
  - id: getSubscription
    intent: Get a subscription
    question: What are the details of a subscription I created?
  - id: cancelSubscription
    intent: Cancel a subscription
    question: How do I cancel a customer's subscription?
  - id: createSubscriptionPayment
    intent: Charge a subscription
    question: How do I charge a customer's account through a subscription?
  - id: getSubscriptionPaymentStatus
    intent: Check a subscription payment
    question: Has a payment made through a subscription been completed?
  phrasing_ops: 5
  slug: raiffeisen-ru-subscription-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: В данном разделе описаны методы, с помощью которых можно провести списание по оформленной подписке, а также получить статус платежа. **API для данного сценария может быть расширяемым**.
  name: Raiffeisenbank (Russia) Subscriptions API
  phrasing_intents:
  - id: post-payments-v1-merchants-publicId-payments
    intent: Create a payment from a saved card
    question: How do I charge a saved card on file for a subscription?
  - id: get-payments-v1-merchants-publicId-payments-id
    intent: Get a payment's status
    question: Has a payment been captured yet?
  - id: get-v1-merchants-publicId-subscriptions-id
    intent: Get a subscription
    question: What are the details of a subscription?
  - id: patch-v1-merchants-publicId-subscriptions-id
    intent: Update a subscription
    question: Can I change the description or auto-charge settings of a subscription?
  - id: delete-v2-merchants-publicId-subscriptions-id
    intent: Cancel a subscription
    question: Can I stop a subscription from charging again?
  phrasing_ops: 5
  slug: raiffeisen-ru-subscriptions-api
- baseURL: https://api.raiffeisen.ru/factoring
  baseurl_source: contract
  description: Поставщик
  name: Raiffeisenbank (Russia) Supplier API
  phrasing_intents:
  - id: getSupplierById
    intent: Get a supplier
    question: How do I look up a supplier's details by ID?
  phrasing_ops: 1
  slug: raiffeisen-ru-supplier-api
- baseURL: https://api.raiffeisen.ru/factoring
  baseurl_source: contract
  description: Поставка
  name: Raiffeisenbank (Russia) Supply API
  phrasing_intents:
  - id: uploadSupplies
    intent: Upload a supply to the registry
    question: How do I add a new supply to the factoring registry?
  - id: getSupplyById
    intent: Get a supply by id
    question: What are the details of one supply?
  - id: editSupply
    intent: Edit a supply
    question: How do I correct the payment date on a supply?
  - id: getSupplies
    intent: Search supplies
    question: Which supplies are waiting for payment by a certain date?
  - id: getSuppliesForAmount
    intent: Find supplies under a financing amount
    question: Which supplies can I finance for up to a given amount?
  - id: getSuppliesSummary
    intent: Summarize supplies by status
    question: How many supplies are in a given status?
  - id: getRegistryReports
    intent: Get supply registry documents for signing
    question: Where do I get the registry documents to sign?
  - id: getRegistries
    intent: Get digests of supply registries
    question: What is the digest of the supply registries for additional signing?
  phrasing_ops: 11
  slug: raiffeisen-ru-supply-api
- baseURL: https://api.raiffeisen.ru/client-tariffs
  baseurl_source: contract
  description: The tariff-plan-controller API from Raiffeisenbank (Russia) — 1 operation(s) for tariff-plan-controller.
  name: Raiffeisenbank (Russia) Tariff Plan Controller API
  phrasing_intents:
  - id: getClientAvailableTariffPlans
    intent: List tariff plans available to a client
    question: Which tariff plans are available to a legal entity client?
  phrasing_ops: 1
  slug: raiffeisen-ru-tariff-plan-controller-api
- baseURL: https://api.raiffeisen.ru/client-tariffs
  baseurl_source: contract
  description: Операции с документами тарифных планов
  name: Raiffeisenbank (Russia) Tariff plan documents API
  phrasing_intents:
  - id: downloadTariffPlanDocumentContent
    intent: Download a tariff plan document
    question: How do I download the PDF of a customer's tariff plan document?
  - id: getTariffPlanDocumentByClient
    intent: Get a customer's tariff plan document
    question: Which tariff plan document does a customer have?
  phrasing_ops: 2
  slug: raiffeisen-ru-tariff-plan-documents-api
- baseURL: https://api.raiffeisen.ru/factoring
  baseurl_source: contract
  description: Тарифный план
  name: Raiffeisenbank (Russia) Tariff Plan API
  phrasing_intents:
  - id: getTariffPlans
    intent: List factoring tariff plans
    question: What factoring tariff plans are available?
  phrasing_ops: 1
  slug: raiffeisen-ru-tariffplan-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: Для получения тестовых данных для интеграции напишите на ecom@raiffeisen.ru. В ответном письме мы отправим вам токен для авторизации в тестовой среде и два счёта для тестирования сервиса. Ниже предста
  name: Raiffeisenbank (Russia) Testing API
  slug: raiffeisen-ru-testing-api
- baseURL: https://api.raiffeisen.ru/letters
  baseurl_source: contract
  description: Темы переписок
  name: Raiffeisenbank (Russia) Topics API
  phrasing_intents:
  - id: getTopics
    intent: List correspondence topics for bank letters
    question: What conversation topics can I choose for letters sent to the bank?
  phrasing_ops: 1
  slug: raiffeisen-ru-topics-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: '**Методы в разработке** Методы позволяют создавать и проводить B2B-платежи двумя способами: - по QR-коду или платежной ссылке, - по банковским реквизитам получателя. Способ зависит от значения поля `t'
  name: Raiffeisenbank (Russia) Transfers V2 API
  phrasing_intents:
  - id: createPaymentV2
    intent: Create a B2B payment by QR or details
    question: Can I send a B2B payment from my app by scanning the recipient's QR code?
  - id: getPaymentV2
    intent: Get a B2B payment
    question: What is the status of a B2B payment I created?
  - id: createPaymentBundleV2
    intent: Create a batch of B2B payments
    question: How do I send several B2B payments in one batch?
  - id: getPaymentBundleV2
    intent: Get a B2B payment bundle
    question: Can I see all the payments in a B2B bundle?
  phrasing_ops: 4
  slug: raiffeisen-ru-transfers-v2-api
- baseURL: https://api.raiffeisen.ru/consents
  baseurl_source: contract
  description: The ukep-controller API from Raiffeisenbank (Russia) — 3 operation(s) for ukep-controller.
  name: Raiffeisenbank (Russia) Ukep Controller API
  phrasing_intents:
  - id: visualizeBkiConsent
    intent: Get hash values for a BKR consent to sign
    question: How do I get the hash values of a BKR consent before signing it with my digital certificate?
  - id: saveSignedDocuments
    intent: Save signed documents with UKEP
    question: How do I save digitally signed documents through an organization's electronic signature?
  - id: checkOrganizationDetails
    intent: Check organization details and signer eligibility
    question: Is the organization I'm signing for eligible to be a signer?
  phrasing_ops: 3
  slug: raiffeisen-ru-ukep-controller-api
- baseURL: https://api.raiffeisen.ru/permissions
  baseurl_source: contract
  description: The Пермиссии V1 API from Raiffeisenbank (Russia) — 2 operation(s) for пермиссии v1.
  name: Raiffeisenbank (Russia) Пермиссии V1 API
  phrasing_intents:
  - id: permissionsV1Legacy
    intent: List a user's permissions
    question: What permissions does a user have across the system?
  - id: permissionsV1LegacyByObj
    intent: Check a user's permissions on an object
    question: Does a user have permission on a specific object?
  phrasing_ops: 2
  slug: raiffeisen-ru-v1-api
- baseURL: https://api.raiffeisen.ru/permissions
  baseurl_source: contract
  description: The Пермиссии V2 API from Raiffeisenbank (Russia) — 3 operation(s) for пермиссии v2.
  name: Raiffeisenbank (Russia) Пермиссии V2 API
  phrasing_intents:
  - id: permissionsV2
    intent: List a user's permissions
    question: Which permissions does the current user have across the bank?
  - id: permissionsV2ByObj
    intent: Get a user's permissions for an object
    question: What permissions does a user have on a specific object?
  - id: permissionsV2ByObjAndCnum
    intent: Get a user's permissions for an object and cnum
    question: What permissions does a user have on an object at a specific cnum?
  phrasing_ops: 3
  slug: raiffeisen-ru-v2-api
- baseURL: https://api.raiffeisen.ru/raif-pay
  baseurl_source: declared
  description: Для работы с карточными платежами с вашей формой, потребуется PCI DSS сертификация вашей организации. PCI DSS — стандарт информационной безопасности, принятый в индустрии платежных карт Visa и MasterC
  name: Raiffeisenbank (Russia) White Label API
  phrasing_intents:
  - id: post-payments-v1-merchants-publicId-payments
    intent: Create a payment
    question: How do I create a payment for my merchant?
  - id: post3DSMethod
    intent: Send the 3D Secure method response
    question: How does the cardholder's browser send the 3D Secure method data back to the bank?
  - id: get-payments-v1-merchants-publicId-payments-id
    intent: Get a payment's status and 3D Secure data
    question: What is the current status of a payment and what 3D Secure data does it need?
  - id: put-payments-v1-merchants-publicId-payments-id
    intent: Continue a payment
    question: How do I continue a payment after the cardholder is redirected to the issuer's ACS?
  - id: put-payments-v1-merchants-publicId-payments-id-3ds1-confirm
    intent: Confirm a 3D Secure v.1 result
    question: How do I confirm a 3D Secure v.1 result and finish the payment?
  - id: put-api-payments-v1-merchants-publicId-payments-id-3ds2-confirm
    intent: Confirm a 3D Secure v.2 result
    question: How do I confirm a 3D Secure v.2 result and complete the payment?
  phrasing_ops: 6
  slug: raiffeisen-ru-white-label-api
- baseURL: https://api.raiffeisen.ru/loans-financing
  baseurl_source: contract
  description: Информация о клиенте
  name: Raiffeisenbank (Russia) Client Info API
  phrasing_intents:
  - id: getClientAccounts
    intent: Get client loan account balances
    question: What is the balance on the client's loan accounts?
  phrasing_ops: 1
  slug: raiffeisen-ru-client-info-api
artifact_total: 249
asyncapis:
- description: ''
  name: Raiffeisen Ru Webhooks
  slug: raiffeisen-ru-webhooks
common:
- group: other
  href: https://artifacts.apis.io/raiffeisen-ru/capabilities/raiffeisen-ru-capability-edges.yml
  title: Raiffeisenbank (Russia) Business Capability Map
  type: CapabilityMap
  url: capabilities/raiffeisen-ru-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/raiffeisen-ru/asyncapi/raiffeisen-ru-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/raiffeisen-ru-webhooks.yml
- group: build
  href: https://artifacts.apis.io/raiffeisen-ru/integrations/raiffeisen-ru-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/raiffeisen-ru-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/raiffeisen-ru/agentic-access/raiffeisen-ru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/raiffeisen-ru-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/raiffeisen-ru/rules/raiffeisen-ru-rules.yml
  title: ''
  type: Spectral
  url: rules/raiffeisen-ru-rules.yml
- group: design
  href: https://artifacts.apis.io/raiffeisen-ru/rules/raiffeisen-ru-rest-api-guide-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/raiffeisen-ru-rest-api-guide-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/raiffeisen-ru/json-ld/raiffeisen-ru-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/raiffeisen-ru-context.jsonld
- group: design
  href: https://artifacts.apis.io/raiffeisen-ru/vocabulary/raiffeisen-ru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/raiffeisen-ru-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/raiffeisen-ru/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/raiffeisen-ru/data-model/raiffeisen-ru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/raiffeisen-ru-data-model.yml
- group: design
  href: https://artifacts.apis.io/raiffeisen-ru/components/raiffeisen-ru-components.yml
  title: ''
  type: Components
  url: components/raiffeisen-ru-components.yml
- group: operate
  href: https://artifacts.apis.io/raiffeisen-ru/changelog/raiffeisen-ru-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/raiffeisen-ru-changelog.yml
- group: design
  href: https://artifacts.apis.io/raiffeisen-ru/conventions/raiffeisen-ru-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/raiffeisen-ru-conventions.yml
- group: design
  href: https://artifacts.apis.io/raiffeisen-ru/conventions/raiffeisen-ru-conventions.yml
  title: ''
  type: Conventions
  url: conventions/raiffeisen-ru-conventions.yml
- group: start
  href: https://artifacts.apis.io/raiffeisen-ru/sandbox/raiffeisen-ru-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/raiffeisen-ru-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/raiffeisen-ru/scopes/raiffeisen-ru-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/raiffeisen-ru-scopes.yml
- group: operate
  href: https://artifacts.apis.io/raiffeisen-ru/lifecycle/raiffeisen-ru-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/raiffeisen-ru-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/raiffeisen-ru/lifecycle/raiffeisen-ru-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/raiffeisen-ru-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/raiffeisen-ru/errors/raiffeisen-ru-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/raiffeisen-ru-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/raiffeisen-ru/errors/raiffeisen-ru-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/raiffeisen-ru-error-codes.yml
- group: design
  href: https://artifacts.apis.io/raiffeisen-ru/errors/raiffeisen-ru-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/raiffeisen-ru-problem-types.yml
- group: design
  href: https://artifacts.apis.io/raiffeisen-ru/conformance/raiffeisen-ru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/raiffeisen-ru-conformance.yml
- group: other
  href: https://artifacts.apis.io/raiffeisen-ru/overlays/raiffeisen-ru-adm-deposit-codes-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/raiffeisen-ru-adm-deposit-codes-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/raiffeisen-ru/llms/raiffeisen-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raiffeisen-ru-llms.txt
- group: build
  href: https://artifacts.apis.io/raiffeisen-ru/mcp/raiffeisen-ru-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/raiffeisen-ru-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/raiffeisen-ru/mcp/raiffeisen-ru-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/raiffeisen-ru-mcp.yml
- group: agent
  href: https://artifacts.apis.io/raiffeisen-ru/well-known/raiffeisen-ru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/raiffeisen-ru-well-known.yml
- group: other
  href: https://artifacts.apis.io/raiffeisen-ru/hosts/raiffeisen-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/raiffeisen-ru-hosts.yml
- group: build
  href: https://artifacts.apis.io/raiffeisen-ru/packages/raiffeisen-ru-packages.yml
  title: ''
  type: SDKs
  url: packages/raiffeisen-ru-packages.yml
- group: build
  href: https://artifacts.apis.io/raiffeisen-ru/packages/raiffeisen-ru-packages.yml
  title: ''
  type: Packages
  url: packages/raiffeisen-ru-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.raiffeisen.ru/about/press/releases/
- group: auth
  href: https://artifacts.apis.io/raiffeisen-ru/authentication/raiffeisen-ru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/raiffeisen-ru-authentication.yml
- group: auth
  href: https://artifacts.apis.io/raiffeisen-ru/security/raiffeisen-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raiffeisen-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.raiffeisen.ru/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.raiffeisen.ru/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.raiffeisen.ru/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.raiffeisen.ru/docs/howToStart
- group: start
  title: ''
  type: Sandbox
  url: https://developer.raiffeisen.ru/docs/sandbox
- group: operate
  title: ''
  type: Support
  url: https://developer.raiffeisen.ru/docs/support
- group: company
  title: ''
  type: News
  url: https://developer.raiffeisen.ru/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pay.raif.ru/dev/
- group: start
  title: ''
  type: SignUp
  url: https://www.rbo.raiffeisen.ru/integrations/api/integrations
- group: start
  title: ''
  type: Login
  url: https://online.raiffeisen.ru/login/main
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Raiffeisen-DGTL
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.raiffeisen.ru/static/common/about/disclaimer/policy_processing_of_personal_data.pdf
- group: company
  title: ''
  type: Newsroom
  url: https://www.raiffeisen.ru/about/press/
- group: operate
  title: ''
  type: Contact
  url: https://www.raiffeisen.ru/about/feedback/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/Raiffeisen-DGTL/rest-api-guide/blob/b2afc8e0247d5ff43a3cb61b2c343752fd2f6ee6/spectral/base-ruleset.yaml
- group: other
  href: https://artifacts.apis.io/raiffeisen-ru/privacy/raiffeisen-ru-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/raiffeisen-ru-privacy-policy.yml
created: '2026-10-09'
description: Raiffeisenbank (AO Raiffeisenbank, Райффайзен Банк) is a Russian bank providing a full range of banking services to retail and corporate clients (mortgages, loans, deposits, business banking). Through its Raiffeisen API developer portal (developer.raiffeisen.ru) it publishes a catalog of public corporate banking APIs for payments, account statements, payroll, liquidity and FX, connectable directly from 1C or ERP systems, with OAuth 2.0 authentication, a sandbox and documentation; it also runs the separate Raif Pay API for merchant payments, and its Raiffeisen-DGTL GitHub organization publishes a REST API design guide with Spectral rules.
image: https://www.raiffeisen.ru/static/common/initial/opengraf.png
json_schemas:
- name: AccEmployeePermissionDTO
  property_count: 3
  slug: raiffeisen-ru-acc-employee-permission-dto
- name: AgreementResponse
  property_count: 11
  slug: raiffeisen-ru-agreement-response
- name: AgreementsFilterRequest
  property_count: 3
  slug: raiffeisen-ru-agreements-filter-request
- name: AgreementsResponse
  property_count: 4
  slug: raiffeisen-ru-agreements-response
- name: ApiProcessImportDto
  property_count: 9
  slug: raiffeisen-ru-api-process-import-dto
- name: ApiProcessImportFullDto
  property_count: 9
  slug: raiffeisen-ru-api-process-import-full-dto
- name: ApiShortProcessImportDto
  property_count: 1
  slug: raiffeisen-ru-api-short-process-import-dto
- name: AuditOrderResponse
  property_count: 11
  slug: raiffeisen-ru-audit-order-response
- name: AuditRequest
  property_count: 3
  slug: raiffeisen-ru-audit-request
- name: AvailableTariffPlansView
  property_count: 2
  slug: raiffeisen-ru-available-tariff-plans-view
- name: BillDetailsResponse
  property_count: 13
  slug: raiffeisen-ru-bill-details-response
- name: BillRequest
  property_count: 6
  slug: raiffeisen-ru-bill-request
- name: Buyer
  property_count: 10
  slug: raiffeisen-ru-buyer
- name: ClientInfoResponse
  property_count: 2
  slug: raiffeisen-ru-client-info-response
- name: ClientTariffPlanChangeRequestBodyView
  property_count: 4
  slug: raiffeisen-ru-client-tariff-plan-change-request-body-view
- name: ClientTariffPlanChangeRequestPreSignView
  property_count: 13
  slug: raiffeisen-ru-client-tariff-plan-change-request-pre-sign-view
- name: ClientTariffPlanChangeRequestStateHistoryView
  property_count: 2
  slug: raiffeisen-ru-client-tariff-plan-change-request-state-history-view
- name: ClosingDocumentDetailsResponse
  property_count: 5
  slug: raiffeisen-ru-closing-document-details-response
- name: ClosingDocumentListResponse
  property_count: 5
  slug: raiffeisen-ru-closing-document-list-response
- name: Code
  property_count: 6
  slug: raiffeisen-ru-code
- name: ColorResource
  property_count: 2
  slug: raiffeisen-ru-color-resource
- name: comparisonSummaryRep
  property_count: 2
  slug: raiffeisen-ru-comparison-summary-rep
- name: ConditionRequest
  property_count: 9
  slug: raiffeisen-ru-condition-request
- name: Condition
  property_count: 13
  slug: raiffeisen-ru-condition
- name: CreateAuditOrderResponse
  property_count: 9
  slug: raiffeisen-ru-create-audit-order-response
- name: CreateExcelReportRequest
  property_count: 12
  slug: raiffeisen-ru-create-excel-report-request
- name: CreateExternalCorrespondenceRequest
  property_count: 4
  slug: raiffeisen-ru-create-external-correspondence-request
- name: CreateExternalMailRequest
  property_count: 4
  slug: raiffeisen-ru-create-external-mail-request
- name: CreateMt940ReportRequest
  property_count: 13
  slug: raiffeisen-ru-create-mt940-report-request
- name: CreateMt942ReportRequest
  property_count: 12
  slug: raiffeisen-ru-create-mt942-report-request
- name: CreateNotificationRequest
  property_count: 3
  slug: raiffeisen-ru-create-notification-request
- name: CreateNotificationResponse
  property_count: 1
  slug: raiffeisen-ru-create-notification-response
- name: CreateNotificationSettingsRequest
  property_count: 1
  slug: raiffeisen-ru-create-notification-settings-request
- name: CreatePdfReportRequest
  property_count: 13
  slug: raiffeisen-ru-create-pdf-report-request
- name: CreateStatementRequest
  property_count: 3
  slug: raiffeisen-ru-create-statement-request
- name: CreateStatementResponse
  property_count: 1
  slug: raiffeisen-ru-create-statement-response
- name: Create1CReportRequest
  property_count: 12
  slug: raiffeisen-ru-create1-creport-request
- name: Create1CReportRequestV2
  property_count: 12
  slug: raiffeisen-ru-create1-creport-request-v2
- name: CurrencyContractRequest
  property_count: 13
  slug: raiffeisen-ru-currency-contract-request
- name: CurrencyContractResponse
  property_count: 20
  slug: raiffeisen-ru-currency-contract-response
- name: DeactivateCodeRequest
  property_count: 1
  slug: raiffeisen-ru-deactivate-code-request
- name: DeactivateCodeResponse
  property_count: 1
  slug: raiffeisen-ru-deactivate-code-response
- name: DeliverableConversionBlotterRequest
  property_count: 4
  slug: raiffeisen-ru-deliverable-conversion-blotter-request
- name: DeliverableConversionBlotterResponse
  property_count: 2
  slug: raiffeisen-ru-deliverable-conversion-blotter-response
- name: DigestResource
  property_count: 9
  slug: raiffeisen-ru-digest-resource
- name: DigestStatResource
  property_count: 2
  slug: raiffeisen-ru-digest-stat-resource
- name: DigestV2Resources
  property_count: 4
  slug: raiffeisen-ru-digest-v2-resources
- name: DocumentStatusResponse
  property_count: 2
  slug: raiffeisen-ru-document-status-response
- name: EligibleCompaniesResponse
  property_count: 4
  slug: raiffeisen-ru-eligible-companies-response
- name: EmployeeRoleRequest
  property_count: 2
  slug: raiffeisen-ru-employee-role-request
- name: EmployeeRoleResponse
  property_count: 3
  slug: raiffeisen-ru-employee-role-response
- name: ErrorPageDataDTO
  property_count: 2
  slug: raiffeisen-ru-error-page-data-dto
- name: FileMetadata
  property_count: 8
  slug: raiffeisen-ru-file-metadata
- name: FileUploadRequest
  property_count: 2
  slug: raiffeisen-ru-file-upload-request
- name: FileUploadResponse
  property_count: 8
  slug: raiffeisen-ru-file-upload-response
- name: ForeignTradeContract
  property_count: 29
  slug: raiffeisen-ru-foreign-trade-contract
- name: FundAccountResponse
  property_count: 5
  slug: raiffeisen-ru-fund-account-response
- name: FundInfoDto
  property_count: 2
  slug: raiffeisen-ru-fund-info-dto
- name: GetActivesByCnumRequest
  property_count: 1
  slug: raiffeisen-ru-get-actives-by-cnum-request
- name: GetCodeListResponse
  property_count: 4
  slug: raiffeisen-ru-get-code-list-response
- name: GetExternalCorrespondenceResponse
  property_count: 10
  slug: raiffeisen-ru-get-external-correspondence-response
- name: GetExternalCorrespondenceV2Response
  property_count: 11
  slug: raiffeisen-ru-get-external-correspondence-v2-response
- name: GuaranteeBeneficiaryDto
  property_count: 11
  slug: raiffeisen-ru-guarantee-beneficiary-dto
- name: GuaranteeBeneficiaryFilterRequest
  property_count: 3
  slug: raiffeisen-ru-guarantee-beneficiary-filter-request
- name: GuaranteeBeneficiaryResponse
  property_count: 4
  slug: raiffeisen-ru-guarantee-beneficiary-response
- name: GuaranteeChangeLogDto
  property_count: 11
  slug: raiffeisen-ru-guarantee-change-log-dto
- name: GuaranteeCommissionExcelRequest
  property_count: 4
  slug: raiffeisen-ru-guarantee-commission-excel-request
- name: GuaranteeFilterRequest
  property_count: 3
  slug: raiffeisen-ru-guarantee-filter-request
- name: GuaranteeRenunciationDto
  property_count: 16
  slug: raiffeisen-ru-guarantee-renunciation-dto
- name: GuaranteeShortDTO
  property_count: 2
  slug: raiffeisen-ru-guarantee-short-dto
- name: GuaranteesResponse
  property_count: 4
  slug: raiffeisen-ru-guarantees-response
- name: LoginStepRequestDTO
  property_count: 5
  slug: raiffeisen-ru-login-step-request-dto
- name: LoginViewDataDTO
  property_count: 3
  slug: raiffeisen-ru-login-view-data-dto
- name: NewsContentCounterResource
  property_count: 5
  slug: raiffeisen-ru-news-content-counter-resource
- name: Notice
  property_count: 6
  slug: raiffeisen-ru-notice
- name: NotificationSettingsResponse
  property_count: 0
  slug: raiffeisen-ru-notification-settings-response
- name: OperationDtoV2
  property_count: 4
  slug: raiffeisen-ru-operation-dto-v2
- name: OrderResponse
  property_count: 17
  slug: raiffeisen-ru-order-response
- name: PacketResponse
  property_count: 10
  slug: raiffeisen-ru-packet-response
- name: PageBillMiniResponse
  property_count: 12
  slug: raiffeisen-ru-page-bill-mini-response
- name: PageResponseClientTariffPlanChangeRequestListView
  property_count: 5
  slug: raiffeisen-ru-page-response-client-tariff-plan-change-request-list-view
- name: PageResponseFutureClientTariffPlanPublicView
  property_count: 5
  slug: raiffeisen-ru-page-response-future-client-tariff-plan-public-view
- name: PaymentOrderCreateRequest
  property_count: 5
  slug: raiffeisen-ru-payment-order-create-request
- name: PaymentOrder
  property_count: 8
  slug: raiffeisen-ru-payment-order
- name: PermissionsContextV1
  property_count: 3
  slug: raiffeisen-ru-permissions-context-v1
- name: ProductNewsV2Resource
  property_count: 10
  slug: raiffeisen-ru-product-news-v2-resource
- name: ProductNewsV2Resources
  property_count: 4
  slug: raiffeisen-ru-product-news-v2-resources
- name: PublicJwksResponseDTO
  property_count: 1
  slug: raiffeisen-ru-public-jwks-response-dto
- name: Rate
  property_count: 6
  slug: raiffeisen-ru-rate
- name: ReadStatusResource
  property_count: 1
  slug: raiffeisen-ru-read-status-resource
- name: reportPaymentCardResponse
  property_count: 10
  slug: raiffeisen-ru-report-payment-card-response
- name: reportPaymentSbpResponse
  property_count: 10
  slug: raiffeisen-ru-report-payment-sbp-response
- name: reportRefundCardResponse
  property_count: 10
  slug: raiffeisen-ru-report-refund-card-response
- name: reportRefundSbpResponse
  property_count: 10
  slug: raiffeisen-ru-report-refund-sbp-response
- name: ReportResponse
  property_count: 1
  slug: raiffeisen-ru-report-response
- name: ReportTaskCreateRequest
  property_count: 7
  slug: raiffeisen-ru-report-task-create-request
- name: ReportTask
  property_count: 14
  slug: raiffeisen-ru-report-task
- name: ReportTaskType
  property_count: 5
  slug: raiffeisen-ru-report-task-type
- name: SearchCorrespondencesRequest
  property_count: 3
  slug: raiffeisen-ru-search-correspondences-request
- name: StatResource
  property_count: 1
  slug: raiffeisen-ru-stat-resource
- name: StatementStatusResponse
  property_count: 5
  slug: raiffeisen-ru-statement-status-response
- name: StatementTransfersResponse
  property_count: 5
  slug: raiffeisen-ru-statement-transfers-response
- name: StatusHistoryResponse
  property_count: 1
  slug: raiffeisen-ru-status-history-response
- name: StreamingResponseBody
  property_count: 0
  slug: raiffeisen-ru-streaming-response-body
- name: SubmitExternalMailRequest
  property_count: 7
  slug: raiffeisen-ru-submit-external-mail-request
- name: SupplyList
  property_count: 0
  slug: raiffeisen-ru-supply-list
- name: Supply
  property_count: 16
  slug: raiffeisen-ru-supply
- name: TariffPlanDocumentPublicView
  property_count: 4
  slug: raiffeisen-ru-tariff-plan-document-public-view
- name: TaskCreateRequest
  property_count: 8
  slug: raiffeisen-ru-task-create-request
- name: TaskResponse
  property_count: 5
  slug: raiffeisen-ru-task-response
- name: TfoCounterResult
  property_count: 1
  slug: raiffeisen-ru-tfo-counter-result
- name: TokenRequestDTO
  property_count: 7
  slug: raiffeisen-ru-token-request-dto
- name: TokenRevocationRequestDTO
  property_count: 4
  slug: raiffeisen-ru-token-revocation-request-dto
- name: TreasuryReportsResponse
  property_count: 4
  slug: raiffeisen-ru-treasury-reports-response
- name: UiCountAgreementsResponse
  property_count: 2
  slug: raiffeisen-ru-ui-count-agreements-response
- name: UpdateCodeRequest
  property_count: 1
  slug: raiffeisen-ru-update-code-request
- name: UPDRequest
  property_count: 8
  slug: raiffeisen-ru-updrequest
- name: UserEligibleCompaniesResponse
  property_count: 4
  slug: raiffeisen-ru-user-eligible-companies-response
- name: WebinarV2Resource
  property_count: 14
  slug: raiffeisen-ru-webinar-v2-resource
- name: WebinarsV2Resources
  property_count: 4
  slug: raiffeisen-ru-webinars-v2-resources
jsonld:
- class_count: 120
  name: Raiffeisen Ru Context
  property_count: 196
  slug: raiffeisen-ru-context
layout: provider
mcp_servers:
- description: 'Official remote MCP server published by Raiffeisenbank (Russia) giving AI assistants access to the public developer portal (developer.raif.ru / developer.raiffeisen.ru): documentation in Russian and E'
  name: Raiffeisenbank (Russia) Developer Portal MCP Server
  slug: raiffeisenbank-russia-developer-portal-mcp-server
modified: '2026-10-09'
name: Raiffeisenbank (Russia)
nav: Providers
network: true
overview: 'Raiffeisenbank (Russia) publishes 53 API contracts, indexed on the [APIs.io](https://apis.io/) network as 113 APIs, including Accounts Operation API, Agreement API, Agreements API, and 110 more. Tagged areas include Company, Banking, Financial Services, Corporate Banking, and Payments.


  The Raiffeisenbank (Russia) catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Raiffeisenbank (Russia)''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, support, product news, and 42 more developer resources.'
plans:
- name: Raiffeisenbank (Russia) Plans Pricing
  plan_count: 0
  slug: raiffeisen-ru-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Raiffeisenbank (Russia) Rate Limits
  slug: raiffeisen-ru-rate-limits
rules:
- authorship: provider
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Raiffeisenbank (Russia) — rest api guide rules
  rule_count: 60
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 7
  slug: raiffeisen-ru-rest-api-guide-spectral-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Raiffeisenbank (Russia) API Rules
  rule_count: 15
  severity_counts:
    error: 5
    hint: 0
    info: 4
    warn: 6
  slug: raiffeisen-ru-rules
scopes:
- name: Raiffeisenbank (Russia) Scopes
  scope_count: 4
  slug: raiffeisen-ru-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.17
      facet: regulatory
      mean: 20.4
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.41
  coverage:
    artifact_dirs: 38
    catalog_earned: 79.3
    catalog_earned_first_party: 18.0
    catalog_gap: 35.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 76.5
    contract_quality: 72.2
    developer_ergonomics: 62.2
    discoverability: 91.7
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 113
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/raiffeisen-ru/raiffeisen-ru-2026-10-11T113117.png
security:
- kind: authentication
  name: Raiffeisenbank (Russia) Authentication
  slug: raiffeisen-ru-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Raiffeisenbank (Russia) Domain Security
  slug: raiffeisen-ru-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: raiffeisen-ru-authorization
  slug: raiffeisen-ru-authorization
  url: https://artifacts.apis.io/raiffeisen-ru/skills/raiffeisen-ru-authorization.md
- name: raiffeisen-ru-bank-statements
  slug: raiffeisen-ru-bank-statements
  url: https://artifacts.apis.io/raiffeisen-ru/skills/raiffeisen-ru-bank-statements.md
- name: raiffeisen-ru-domestic-payments-import
  slug: raiffeisen-ru-domestic-payments-import
  url: https://artifacts.apis.io/raiffeisen-ru/skills/raiffeisen-ru-domestic-payments-import.md
- name: raiffeisen-ru-raif-pay-payouts
  slug: raiffeisen-ru-raif-pay-payouts
  url: https://artifacts.apis.io/raiffeisen-ru/skills/raiffeisen-ru-raif-pay-payouts.md
- name: raiffeisen-ru-raif-pay-sbp-qr
  slug: raiffeisen-ru-raif-pay-sbp-qr
  url: https://artifacts.apis.io/raiffeisen-ru/skills/raiffeisen-ru-raif-pay-sbp-qr.md
slug: raiffeisen-ru
tags:
- Company
- Banking
- Financial Services
- Corporate Banking
- Payments
- Open Banking
- Russia
website: https://www.raiffeisen.ru/
---
