---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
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
    error_semantics: verified
    event_surface_described: false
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
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 2
  name: Przelewy24 Agentic Access
  operation_count: 47
  slug: przelewy24-agentic-access
  summary_line: 47 operations · 22 acting · 2 human-in-the-loop
api_count: 6
apis:
- description: Primary Przelewy24 API covering core payment operations.
  name: Przelewy24 Main API
  slug: przelewy24-main-api
- baseURL: https://secure.przelewy24.pl/api/v1
  baseurl_source: declared
  description: The Additional API functionality API from Przelewy24 — 9 operation(s) for additional api functionality.
  name: Przelewy24 Additional API functionality API
  phrasing_intents:
  - id: getApiV1TestAccess
    intent: Test the API connection
    question: How do I check that my Przelewy24 API credentials work?
  - id: getApiV1PaymentMethods{lang}?amount=150&subgroup=1&currency=PLN
    intent: List payment methods for an amount
    question: Which payment methods are available for a specific amount?
  - id: postApiV1TransactionRefund
    intent: Refund transactions
    question: How do I refund a transaction that was paid in cash or by card?
  - id: postApiV1TransactionRegisterOffline
    intent: Register an offline payment
    question: How do I record a payment that was made in person or over the phone?
  - id: postApiV1TransactionRegisterTtl
    intent: Register a transaction with a time limit
    question: How do I register a transaction that must be paid within a set time?
  - id: postApiV1TransactionRegisterSplitpayment
    intent: Register a split-payment transaction
    question: How do I register a transaction that will be paid in installments?
  - id: getApiV1RefundByOrderIdByOrderId
    intent: Get a refund by order ID
    question: What are the details of a refund I issued earlier?
  - id: getApiV1TransactionBySessionIdBySessionId
    intent: Get a transaction by session ID
    question: How do I look up a transaction using the session ID I assigned?
  phrasing_ops: 9
  slug: przelewy24-additional-api-functionality-api
- baseURL: https://secure.przelewy24.pl/api/v1
  baseurl_source: declared
  description: Mass Payment Identification System is an easy way for a payer to make a payment to an individual bank account created. For a payer wishing to make a traditional transfer, an individual bank account is
  name: Przelewy24 Additional services Mass Payments Transactions API
  phrasing_intents:
  - id: postApiV11TransactionRegisterSimp
    intent: Register a SIMP mass payment
    question: How do I register a mass payment for a customer's session?
  - id: getApiV2TransactionBySessionIdBySessionId
    intent: Get SIMP payments by session ID
    question: What payments were made under a SIMP session ID?
  phrasing_ops: 2
  slug: przelewy24-additional-services-mass-payments-transactions-api
- baseURL: https://secure.przelewy24.pl/api/v1
  baseurl_source: declared
  description: The APay API API from Przelewy24 — 1 operation(s) for apay api.
  name: Przelewy24 APay API
  phrasing_intents:
  - id: getBundleApplepayByTOKEN
    intent: Get the Apple Pay token bundle
    question: How do I fetch the Apple Pay token bundle after a transaction?
  phrasing_ops: 1
  slug: przelewy24-apay-api-api
- baseURL: https://secure.przelewy24.pl/api/v1
  baseurl_source: declared
  description: The BLIK API API from Przelewy24 — 4 operation(s) for blik api.
  name: Przelewy24 BLIK API
  phrasing_intents:
  - id: postApiV1PaymentMethodBlikChargeByCode
    intent: Pay by BLIK code
    question: How do I charge a customer with the BLIK code from their app?
  - id: postApiV1PaymentMethodBlikChargeByAlias
    intent: Pay by BLIK alias
    question: Can I charge a customer with a BLIK alias instead of a code?
  - id: getApiV1PaymentMethodBlikGetAliasesByEmailByEmail
    intent: List a customer's BLIK aliases
    question: Which BLIK aliases are registered to a customer's email?
  - id: getApiV1PaymentMethodBlikGetAliasesByEmailByEmailCustom
    intent: List aliases with values
    question: Can I get only the BLIK aliases that have both a value and label?
  phrasing_ops: 4
  slug: przelewy24-blik-api-api
- baseURL: https://secure.przelewy24.pl/api/v1
  baseurl_source: declared
  description: The Card API API from Przelewy24 — 5 operation(s) for card api.
  name: Przelewy24 Card API
  phrasing_intents:
  - id: getApiV1CardInfoByOrderId
    intent: Get card details from a previous payment
    question: How do I charge a card again without the cardholder's CVV?
  - id: postApiV1CardChargeWith3ds
    intent: Charge a card with 3D Secure
    question: Can I charge a card that was previously registered with 3D Secure?
  - id: postApiV1CardCharge
    intent: Charge a card from its reference number
    question: Can I charge a card again using its reference number?
  - id: postApiV1CardPay
    intent: Charge a card by sending its details
    question: Can I charge a card directly by sending the card number, date and CVV?
  - id: putApiV1TransactionReject
    intent: Reject an authorised transaction
    question: Can I reverse a transaction that was already authorised?
  phrasing_ops: 5
  slug: przelewy24-card-api-api
- baseURL: https://secure.przelewy24.pl/api/v1
  baseurl_source: declared
  description: The Ekspres P24 API API from Przelewy24 — 10 operation(s) for ekspres p24 api.
  name: Przelewy24 Ekspres P24 API
  phrasing_intents:
  - id: getExpressV1AccessCheck
    intent: Check API access
    question: How do I test that my Ekspres key and password work?
  - id: getExpressV1UserBalance
    intent: Get my wallet balance
    question: What is my current balance across all wallets?
  - id: getExpressV1BankAvailability
    intent: Check bank transfer times
    question: When can a bank transfer be processed on a given weekday?
  - id: getExpressV1PaymentMethods
    intent: List payment methods available
    question: Which payment methods are available on przelewy24.pl right now?
  - id: putExpressV1PaymentRefund
    intent: Refund a rejected transfer
    question: How do I refund a transfer that was rejected by the bank?
  - id: postExpressV1TransferRequest
    intent: Send a transfer
    question: How do I send a transfer from my wallet?
  - id: postExpressV1TransferBasket
    intent: Send many transfers in one payment
    question: Can I process several transfers together through p24 or a card?
  - id: getExpressV1TransferHistory
    intent: List my transfer history
    question: What transfers have I sent in the last month?
  phrasing_ops: 10
  slug: przelewy24-ekspres-p24-api-api
- baseURL: https://secure.przelewy24.pl/api/v1
  baseurl_source: declared
  description: The GPay API API from Przelewy24 — 1 operation(s) for gpay api.
  name: Przelewy24 GPay API
  phrasing_intents:
  - id: getBundlePayWithGoogleByTOKEN
    intent: Complete a Pay with Google transaction
    question: How do I finish a Google Pay payment after the token is obtained?
  phrasing_ops: 1
  slug: przelewy24-gpay-api-api
- baseURL: https://secure.przelewy24.pl/api/v1
  baseurl_source: declared
  description: The Marketplace Management API API from Przelewy24 — 5 operation(s) for marketplace management api.
  name: Przelewy24 Marketplace Management API
  phrasing_intents:
  - id: postApiV1MultiStoreDispatchTransaction
    intent: Pay out funds to submerchants
    question: How do I pay out funds to a submerchant's account?
  - id: getApiV1MultiStoreDispatchInfoByOrderId
    intent: Get a dispatched transaction
    question: Has a particular dispatched transaction been paid out?
  - id: getApiV1MultiStoreFunds?merchantId={merchantId}
    intent: Check a merchant's balance
    question: What is the current balance of a submerchant?
  - id: getApiV1MultiStoreAffiliates?affiliateId={merchantId}
    intent: List registered submerchants
    question: Which submerchants are registered in my marketplace?
  - id: postApiV1MultiStoreRefund
    intent: Refund a dispatched transaction
    question: How do I refund a transaction I already paid out to a submerchant?
  phrasing_ops: 5
  slug: przelewy24-marketplace-management-api-api
- baseURL: https://secure.przelewy24.pl/api/v1
  baseurl_source: declared
  description: The Marketplace Merchant API API from Przelewy24 — 2 operation(s) for marketplace merchant api.
  name: Przelewy24 Marketplace Merchant API
  phrasing_intents:
  - id: postApiV1MerchantRegister
    intent: Register a new merchant shop
    question: How do I register my online shop as a merchant?
  - id: getApiV1MerchantExistsByIdentificationTypeByIdentificationNumber
    intent: Check if a merchant exists by NIP or PESEL
    question: Has a merchant with this NIP already been registered?
  phrasing_ops: 2
  slug: przelewy24-marketplace-merchant-api-api
- baseURL: https://secure.przelewy24.pl/api/v1
  baseurl_source: declared
  description: The Marketplace Partner API API from Przelewy24 — 2 operation(s) for marketplace partner api.
  name: Przelewy24 Marketplace Partner API
  phrasing_intents:
  - id: getApiV1MultiStoreByAffiliateIdCrc
    intent: Download a submerchant's CRC key
    question: How do I get the CRC key for a submerchant?
  - id: getApiV1MultiStoreByAffiliateIdApiKey
    intent: Download a submerchant's API key
    question: How do I get the API key for a submerchant?
  phrasing_ops: 2
  slug: przelewy24-marketplace-partner-api-api
- baseURL: https://secure.przelewy24.pl/api/v1
  baseurl_source: declared
  description: In order to register a recurring transaction, it is necessary to send transaction registration request first to <a href="#tag/Transaction-service-API/paths/~1api~1v1~1transaction~1register/post">/tran
  name: Przelewy24 Recursion (doPayment) API
  phrasing_intents:
  - id: postApiV1TransactionDoPayment
    intent: Complete a payment without the JS/SDK
    question: How do I finish a payment when I don't have the Przelewy24 JS/SDK?
  phrasing_ops: 1
  slug: przelewy24-recursion-dopayment-api
- baseURL: https://secure.przelewy24.pl/api/v1
  baseurl_source: declared
  description: The Report API API from Przelewy24 — 3 operation(s) for report api.
  name: Przelewy24 Report API
  phrasing_intents:
  - id: getApiV1ReportHistory
    intent: Get transaction history for a period
    question: How do I pull batches, transactions and refunds for a date range?
  - id: getApiV1ReportBatchDetails
    intent: Get transactions in a batch
    question: Which transactions and refunds were paid in a batch?
  - id: postApiV1IssueWithdrawal
    intent: Generate a withdrawal batch
    question: How do I generate a batch of withdrawals?
  phrasing_ops: 3
  slug: przelewy24-report-api-api
- baseURL: https://secure.przelewy24.pl/api/v1
  baseurl_source: declared
  description: The Transaction service API API from Przelewy24 — 2 operation(s) for transaction service api.
  name: Przelewy24 Transaction service API
  phrasing_intents:
  - id: postApiV1TransactionRegister
    intent: Register a payment transaction
    question: How do I register a new payment transaction with Przelewy24?
  - id: putApiV1TransactionVerify
    intent: Verify a transaction
    question: How do I verify a transaction after the customer completes it?
  phrasing_ops: 2
  slug: przelewy24-transaction-service-api-api
artifact_total: 498
collections:
- collection_type: open
  name: Ekspres Przelewy24 REST API Documentation Additional API functionality API
  slug: open-przelewy24-additional-api-functionality-api
- collection_type: open
  name: Ekspres Przelewy24 REST API Documentation Additional API functionality Additional services Mass Payments Transactions API
  slug: open-przelewy24-additional-services-mass-payments-transactions-api
- collection_type: open
  name: Ekspres Przelewy24 REST API Documentation Additional API functionality APay API API
  slug: open-przelewy24-apay-api-api
- collection_type: open
  name: Ekspres Przelewy24 REST API Documentation Additional API functionality BLIK API API
  slug: open-przelewy24-blik-api-api
- collection_type: open
  name: Ekspres Przelewy24 REST API Documentation Additional API functionality Card API API
  slug: open-przelewy24-card-api-api
- collection_type: open
  name: Ekspres Przelewy24 REST API Documentation Additional API functionality Ekspres P24 API API
  slug: open-przelewy24-ekspres-p24-api-api
- collection_type: open
  name: Ekspres Przelewy24 REST API Documentation Additional API functionality GPay API API
  slug: open-przelewy24-gpay-api-api
- collection_type: open
  name: Ekspres Przelewy24 REST API Documentation Additional API functionality Marketplace Management API API
  slug: open-przelewy24-marketplace-management-api-api
- collection_type: open
  name: Ekspres Przelewy24 REST API Documentation Additional API functionality Marketplace Merchant API API
  slug: open-przelewy24-marketplace-merchant-api-api
- collection_type: open
  name: Ekspres Przelewy24 REST API Documentation Additional API functionality Marketplace Partner API API
  slug: open-przelewy24-marketplace-partner-api-api
- collection_type: open
  name: Ekspres Przelewy24 REST API Documentation Additional API functionality Recursion (doPayment) API
  slug: open-przelewy24-recursion-dopayment-api
- collection_type: open
  name: Ekspres Przelewy24 REST API Documentation Additional API functionality Report API API
  slug: open-przelewy24-report-api-api
- collection_type: open
  name: Ekspres Przelewy24 REST API Documentation Additional API functionality Transaction service API API
  slug: open-przelewy24-transaction-service-api-api
common:
- group: design
  href: https://artifacts.apis.io/przelewy24/rules/przelewy24-rules.yml
  title: ''
  type: Spectral
  url: rules/przelewy24-rules.yml
- group: design
  href: https://artifacts.apis.io/przelewy24/rules/przelewy24-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/przelewy24-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/przelewy24/json-ld/przelewy24-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/przelewy24-context.jsonld
- group: design
  href: https://artifacts.apis.io/przelewy24/vocabulary/przelewy24-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/przelewy24-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/przelewy24/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/przelewy24/data-model/przelewy24-data-model.yml
  title: ''
  type: DataModel
  url: data-model/przelewy24-data-model.yml
- group: design
  href: https://artifacts.apis.io/przelewy24/errors/przelewy24-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/przelewy24-problem-types.yml
- group: design
  href: https://artifacts.apis.io/przelewy24/conformance/przelewy24-conformance.yml
  title: ''
  type: Conformance
  url: conformance/przelewy24-conformance.yml
- group: other
  href: https://artifacts.apis.io/przelewy24/overlays/przelewy24-additional-api-functionality-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/przelewy24-additional-api-functionality-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/przelewy24/hosts/przelewy24-hosts.yml
  title: ''
  type: Hosts
  url: hosts/przelewy24-hosts.yml
- group: build
  href: https://artifacts.apis.io/przelewy24/integrations/przelewy24-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/przelewy24-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/przelewy24/vendors/przelewy24-vendors.yml
  title: ''
  type: Vendors
  url: vendors/przelewy24-vendors.yml
- group: build
  href: https://artifacts.apis.io/przelewy24/packages/przelewy24-packages.yml
  title: ''
  type: SDKs
  url: packages/przelewy24-packages.yml
- group: build
  href: https://artifacts.apis.io/przelewy24/packages/przelewy24-packages.yml
  title: ''
  type: Packages
  url: packages/przelewy24-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://s.przelewy24.pl/register2024
- group: auth
  title: ''
  type: Security
  url: https://www.przelewy24.pl/en/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/przelewy24
- group: other
  href: https://artifacts.apis.io/przelewy24/capabilities/przelewy24-capability-edges.yml
  title: Przelewy24 Business Capability Map
  type: CapabilityMap
  url: capabilities/przelewy24-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.przelewy24.pl/
- group: commercial
  href: https://artifacts.apis.io/przelewy24/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/przelewy24/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/przelewy24/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: agent
  href: https://artifacts.apis.io/przelewy24/agentic-access/przelewy24-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/przelewy24-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/przelewy24/security/przelewy24-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/przelewy24-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/przelewy24/authentication/przelewy24-authentication.yml
  title: ''
  type: Authentication
  url: authentication/przelewy24-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.przelewy24.pl/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.przelewy24.pl/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.przelewy24.pl/
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.przelewy24.pl/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.przelewy24.pl/en/offer/commissions-and-fees
- group: other
  title: ''
  type: Registration
  url: https://www.przelewy24.pl/en/start-cooperation
- group: operate
  title: ''
  type: Support
  url: https://www.przelewy24.pl/en/help-center/api-technical-support
- group: company
  title: ''
  type: Blog
  url: https://www.przelewy24.pl/en/news
- group: other
  title: ''
  type: PaymentMethods
  url: https://www.przelewy24.pl/en/payment-methods
- group: company
  title: ''
  type: PartnerProgram
  url: https://www.przelewy24.pl/en/partner-program
- group: other
  title: ''
  type: Marketplace
  url: https://www.przelewy24.pl/en/payment-solutions/marketplace
- group: operate
  title: ''
  type: StatusPage
  url: https://status.przelewy24.pl/
created: '2026-06-13'
description: Przelewy24 is Poland's leading online payment gateway, providing REST APIs for bank transfer payments, card processing, BLIK mobile payments, and multi-currency payment processing for e-commerce merchants. With 91% brand recognition among Polish online customers, the platform connects merchants to over 165 Polish banks and supports payment methods including online bank transfers, credit and debit cards, BLIK, Google Pay, digital wallets, and prepaid cards. The API supports PLN and EUR currencies and enables transaction registration, payment verification, refunds, and real-time webhook notifications for payment events.
examples:
- key_count: 2
  name: Additionalproperties_Example
  slug: AdditionalProperties_example
- key_count: 2
  name: Availabilityhoursresponse_Example
  slug: AvailabilityHoursResponse_example
- key_count: 2
  name: Basicresponse_Example
  slug: BasicResponse_example
- key_count: 2
  name: Batchdetails200Responsebody_Example
  slug: BatchDetails200ResponseBody_example
- key_count: 2
  name: Batchdetailserror400Body_Example
  slug: BatchDetailsError400Body_example
- key_count: 2
  name: Batchobject_Example
  slug: BatchObject_example
- key_count: 2
  name: Batch_Example
  slug: Batch_example
- key_count: 2
  name: Blikalias200_Example
  slug: BlikAlias200_example
- key_count: 2
  name: Blikchargebyaliasresponse_Example
  slug: BlikChargeByAliasResponse_example
- key_count: 2
  name: Blikchargebycoderesponse_Example
  slug: BlikChargeByCodeResponse_example
- key_count: 2
  name: Blikoneclick_Example
  slug: BlikOneClick_example
- key_count: 2
  name: Cardchargerequestbody_Example
  slug: CardChargeRequestBody_example
- key_count: 2
  name: Cardnotificationextn_Example
  slug: CardNotificationExtN_example
- key_count: 2
  name: Cardnotificationext_Example
  slug: CardNotificationExt_example
- key_count: 2
  name: Cardpayresponse409_Example
  slug: CardPayResponse409_example
- key_count: 2
  name: Cardpaysuccessresponse_Example
  slug: CardPaySuccessResponse_example
- key_count: 2
  name: Cardpaythreedsecureresponse_Example
  slug: CardPayThreeDSecureResponse_example
- key_count: 2
  name: Cardregisterrequestbody_Example
  slug: CardRegisterRequestBody_example
- key_count: 2
  name: Cartparameters_Example
  slug: CartParameters_example
- key_count: 2
  name: Chargebyalias409_Example
  slug: ChargeByAlias409_example
- key_count: 2
  name: Chargecard3Dssuccessresponse_Example
  slug: ChargeCard3dsSuccessResponse_example
- key_count: 2
  name: Chargecardsuccessresponse_Example
  slug: ChargeCardSuccessResponse_example
- key_count: 2
  name: Databatchdetailsobject_Example
  slug: DataBatchDetailsObject_example
- key_count: 2
  name: Errorcoderesponse_Example
  slug: ErrorCodeResponse_example
- key_count: 2
  name: Generalerrorresponse_Example
  slug: GeneralErrorResponse_example
- key_count: 2
  name: Historyerror400Body_Example
  slug: HistoryError400Body_example
- key_count: 2
  name: Historyresponse200Body_Example
  slug: HistoryResponse200Body_example
- key_count: 2
  name: Inforesponse_Example
  slug: InfoResponse_example
- key_count: 2
  name: Invalidinputdatarefund_Example
  slug: InvalidInputDataRefund_example
- key_count: 2
  name: Invalidinputdata_Example
  slug: InvalidInputData_example
- key_count: 2
  name: Pageinformationobject_Example
  slug: PageInformationObject_example
- key_count: 2
  name: Paymentmethodsresponsemethod_Example
  slug: PaymentMethodsResponseMethod_example
- key_count: 2
  name: Paymentmethodsresponse_Example
  slug: PaymentMethodsResponse_example
- key_count: 2
  name: Recurringparamsin_Example
  slug: RecurringParamsIn_example
- key_count: 2
  name: Recurringparams_Example
  slug: RecurringParams_example
- key_count: 2
  name: Refund500Response_Example
  slug: Refund500Response_example
- key_count: 2
  name: Refundobject_Example
  slug: RefundObject_example
- key_count: 2
  name: Refundrequestarraydatabasic_Example
  slug: RefundRequestArrayDataBasic_example
- key_count: 2
  name: Refund_Example
  slug: Refund_example
- key_count: 2
  name: Refundscollection_Example
  slug: RefundsCollection_example
- key_count: 2
  name: Transaction200Blik_Example
  slug: Transaction200Blik_example
- key_count: 2
  name: Transactionbysessionidresponse_Example
  slug: TransactionBySessionIdResponse_example
- key_count: 2
  name: Transactionbysessionidsuccessresponse_Example
  slug: TransactionBySessionIdSuccessResponse_example
- key_count: 2
  name: Transactionnotfoundresponse_Example
  slug: TransactionNotFoundResponse_example
- key_count: 2
  name: Transactionobject_Example
  slug: TransactionObject_example
- key_count: 2
  name: Transactionrefund201Item_Example
  slug: TransactionRefund201Item_example
- key_count: 2
  name: Transactionrefund201_Example
  slug: TransactionRefund201_example
- key_count: 2
  name: Transactionrefund409Item_Example
  slug: TransactionRefund409Item_example
- key_count: 2
  name: Transactionrefund409_Example
  slug: TransactionRefund409_example
- key_count: 2
  name: Transactionrefundjsonrequestbody_Example
  slug: TransactionRefundJsonRequestBody_example
- key_count: 2
  name: Transactionrefundresult_Example
  slug: TransactionRefundResult_example
- key_count: 2
  name: Transactionrefundsinforesponse_Example
  slug: TransactionRefundsInfoResponse_example
- key_count: 2
  name: Transactionregisterofflinerequest_Example
  slug: TransactionRegisterOfflineRequest_example
- key_count: 2
  name: Transactionregistrationoffline200_Example
  slug: TransactionRegistrationOffline200_example
- key_count: 2
  name: Transactionregistrationoffline409_Example
  slug: TransactionRegistrationOffline409_example
- key_count: 2
  name: Transactionregistrationresponse_Example
  slug: TransactionRegistrationResponse_example
- key_count: 2
  name: Transactionrequestbody1_Example
  slug: TransactionRequestBody1_example
- key_count: 2
  name: Transactionresult_Example
  slug: TransactionResult_example
- key_count: 2
  name: Transactiontestaccess200_Example
  slug: TransactionTestAccess200_example
- key_count: 2
  name: Transactionverificationbody_Example
  slug: TransactionVerificationBody_example
- key_count: 2
  name: Transactionverificationresponse_Example
  slug: TransactionVerificationResponse_example
- key_count: 2
  name: Transactionwithrefundsresponse_Example
  slug: TransactionWithRefundsResponse_example
- key_count: 2
  name: Transaction_Example
  slug: Transaction_example
- key_count: 2
  name: Transtactionsplitpayment_Example
  slug: TranstactionSplitPayment_example
- key_count: 2
  name: Unauthorizedresponse_Example
  slug: UnauthorizedResponse_example
- key_count: 2
  name: Validationobject_Example
  slug: ValidationObject_example
- key_count: 2
  name: Alternativekeysitem_Example
  slug: alternativeKeysItem_example
- key_count: 2
  name: Availabilityhours_Example
  slug: availabilityHours_example
- key_count: 2
  name: Blikadnotification_Example
  slug: blikadnotification_example
- key_count: 2
  name: Bliknotification_Example
  slug: bliknotification_example
- key_count: 2
  name: Cardinfores_Example
  slug: cardinfores_example
- key_count: 2
  name: Cardpayjson_Example
  slug: cardpayjson_example
- key_count: 2
  name: Ekspres_Balanceobjectbody_Example
  slug: ekspres_BalanceObjectBody_example
- key_count: 2
  name: Ekspres_Bankavailabilityobjectresponsebody_Example
  slug: ekspres_BankAvailabilityObjectResponseBody_example
- key_count: 2
  name: Ekspres_Generalerrorobjectresponsebody_Example
  slug: ekspres_GeneralErrorObjectResponseBody_example
- key_count: 2
  name: Ekspres_Generalerrorobject_Example
  slug: ekspres_GeneralErrorObject_example
- key_count: 2
  name: Ekspres_Getbankcheck_Example
  slug: ekspres_GetBankCheck_example
- key_count: 2
  name: Ekspres_Historyoutobjectbody_Example
  slug: ekspres_HistoryOutObjectBody_example
- key_count: 2
  name: Ekspres_Notificationtransferstatusbody_Example
  slug: ekspres_NotificationTransferStatusBody_example
- key_count: 2
  name: Ekspres_Paymentmethodobjectresponsebody_Example
  slug: ekspres_PaymentMethodObjectResponseBody_example
- key_count: 2
  name: Ekspres_Personobjectbody_Example
  slug: ekspres_PersonObjectBody_example
- key_count: 2
  name: Ekspres_Posttransferrefundbody_Example
  slug: ekspres_PostTransferRefundBody_example
- key_count: 2
  name: Ekspres_Putpaymentrefundbody_Example
  slug: ekspres_PutPaymentRefundBody_example
- key_count: 2
  name: Ekspres_Putpaymentrefundresponse_Example
  slug: ekspres_PutPaymentRefundResponse_example
- key_count: 2
  name: Ekspres_Transferbasketoutobjectbody_Example
  slug: ekspres_TransferBasketOutObjectBody_example
- key_count: 2
  name: Ekspres_Transferbasketpostbody_Example
  slug: ekspres_TransferBasketPostBody_example
- key_count: 2
  name: Ekspres_Transferbasketresultbody_Example
  slug: ekspres_TransferBasketResultBody_example
- key_count: 2
  name: Ekspres_Transferhistory200Responsebody_Example
  slug: ekspres_TransferHistory200ResponseBody_example
- key_count: 2
  name: Ekspres_Transferobjectbody_Example
  slug: ekspres_TransferObjectBody_example
- key_count: 2
  name: Ekspres_Transferoutobjectbody_Example
  slug: ekspres_TransferOutObjectBody_example
- key_count: 2
  name: Ekspres_Transferp24Refundobject_Example
  slug: ekspres_TransferP24RefundObject_example
- key_count: 2
  name: Ekspres_Transferrequestpostbody_Example
  slug: ekspres_TransferRequestPostBody_example
- key_count: 2
  name: Ekspres_Transferrequestresultobjectbody_Example
  slug: ekspres_TransferRequestResultObjectBody_example
- key_count: 2
  name: Ekspres_Userbalanceresponse200Body_Example
  slug: ekspres_UserBalanceResponse200Body_example
- key_count: 2
  name: Marketplace_403Forbiddengeneralerror_Example
  slug: marketplace_403ForbiddenGeneralError_example
- key_count: 2
  name: Marketplace_500Undefinedgeneralerror_Example
  slug: marketplace_500UndefinedGeneralError_example
- key_count: 2
  name: Marketplace_Affiliatesresponse200_Example
  slug: marketplace_AffiliatesResponse200_example
- key_count: 2
  name: Marketplace_Affiliatesresponse400_Example
  slug: marketplace_AffiliatesResponse400_example
- key_count: 2
  name: Marketplace_Affiliatesresponse404_Example
  slug: marketplace_AffiliatesResponse404_example
- key_count: 2
  name: Marketplace_Apikeyresponse200_Example
  slug: marketplace_ApiKeyResponse200_example
- key_count: 2
  name: Marketplace_Apikeyresponse400_Example
  slug: marketplace_ApiKeyResponse400_example
- key_count: 2
  name: Marketplace_Apikeyresponse404_Example
  slug: marketplace_ApiKeyResponse404_example
- key_count: 2
  name: Marketplace_Arraydetailsdispatchtransaction_Example
  slug: marketplace_ArrayDetailsDispatchTransaction_example
- key_count: 2
  name: Marketplace_Authorizationrequired_Example
  slug: marketplace_AuthorizationRequired_example
- key_count: 2
  name: Marketplace_Crcdataobject_Example
  slug: marketplace_CrcDataObject_example
- key_count: 2
  name: Marketplace_Crcresponse200_Example
  slug: marketplace_CrcResponse200_example
- key_count: 2
  name: Marketplace_Crcresponse400_Example
  slug: marketplace_CrcResponse400_example
- key_count: 2
  name: Marketplace_Crcresponse404_Example
  slug: marketplace_CrcResponse404_example
- key_count: 2
  name: Marketplace_Dataaffarrayobject_Example
  slug: marketplace_DataAffArrayObject_example
- key_count: 2
  name: Marketplace_Dataarrayobjectrefundbody_Example
  slug: marketplace_DataArrayObjectRefundBody_example
- key_count: 2
  name: Marketplace_Datadispatchinfoobject_Example
  slug: marketplace_DataDispatchInfoObject_example
- key_count: 2
  name: Marketplace_Dispatcharrayobject_Example
  slug: marketplace_DispatchArrayObject_example
- key_count: 2
  name: Marketplace_Dispatcherrorobjectbody_Example
  slug: marketplace_DispatchErrorObjectBody_example
- key_count: 2
  name: Marketplace_Dispatchinforesponse200_Example
  slug: marketplace_DispatchInfoResponse200_example
- key_count: 2
  name: Marketplace_Dispatchinforesponse404_Example
  slug: marketplace_DispatchInfoResponse404_example
- key_count: 2
  name: Marketplace_Dispatchresult600Objectarraybody_Example
  slug: marketplace_DispatchResult600ObjectArrayBody_example
- key_count: 2
  name: Marketplace_Dispatchresultobjectarraybody_Example
  slug: marketplace_DispatchResultObjectArrayBody_example
- key_count: 2
  name: Marketplace_Dispatchtransactionbody_Example
  slug: marketplace_DispatchTransactionBody_example
- key_count: 2
  name: Marketplace_Dispatchtransactionresponse200_Example
  slug: marketplace_DispatchTransactionResponse200_example
- key_count: 2
  name: Marketplace_Dispatchtransactionresponse400_Example
  slug: marketplace_DispatchTransactionResponse400_example
- key_count: 2
  name: Marketplace_Errordispatch400Object_Example
  slug: marketplace_ErrorDispatch400Object_example
- key_count: 2
  name: Marketplace_Errorrefundarrayobject_Example
  slug: marketplace_ErrorRefundArrayObject_example
- key_count: 2
  name: Marketplace_Fundsresponse200_Example
  slug: marketplace_FundsResponse200_example
- key_count: 2
  name: Marketplace_Fundsresponse400_Example
  slug: marketplace_FundsResponse400_example
- key_count: 2
  name: Marketplace_Fundsresponse403_Example
  slug: marketplace_FundsResponse403_example
- key_count: 2
  name: Marketplace_Merchanexistsresponse200_Example
  slug: marketplace_MerchanExistsResponse200_example
- key_count: 2
  name: Marketplace_Merchantexistsresponse400_Example
  slug: marketplace_MerchantExistsResponse400_example
- key_count: 2
  name: Marketplace_Merchantexistsresponse404_Example
  slug: marketplace_MerchantExistsResponse404_example
- key_count: 2
  name: Marketplace_Merchantregisterbody_Example
  slug: marketplace_MerchantRegisterBody_example
- key_count: 2
  name: Marketplace_Merchantregisterdataobject_Example
  slug: marketplace_MerchantRegisterDataObject_example
- key_count: 2
  name: Marketplace_Merchantregisterresponse200_Example
  slug: marketplace_MerchantRegisterResponse200_example
- key_count: 2
  name: Marketplace_Merchantregisterresponse201_Example
  slug: marketplace_MerchantRegisterResponse201_example
- key_count: 2
  name: Marketplace_Merchantregisterresponse400_Example
  slug: marketplace_MerchantRegisterResponse400_example
- key_count: 2
  name: Marketplace_Refundarrayobjectbody_Example
  slug: marketplace_RefundArrayObjectBody_example
- key_count: 2
  name: Marketplace_Refundresponse201_Example
  slug: marketplace_RefundResponse201_example
- key_count: 2
  name: Marketplace_Refundresponse400_Example
  slug: marketplace_RefundResponse400_example
- key_count: 2
  name: Marketplace_Refundresponsearrdataobj_Example
  slug: marketplace_RefundResponseArrDataObj_example
- key_count: 2
  name: Marketplace_Refundresponsearrayobject_Example
  slug: marketplace_RefundResponseArrayObject_example
- key_count: 2
  name: Marketplace_Refundrsponse409_Example
  slug: marketplace_RefundRsponse409_example
- key_count: 2
  name: Marketplace_Representativesarray_Example
  slug: marketplace_RepresentativesArray_example
- key_count: 2
  name: Marketplace_Transactionrefundbody_Example
  slug: marketplace_TransactionRefundBody_example
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/przelewy24.png
json_schemas:
- name: 403ForbiddenGeneralError
  property_count: 2
  slug: 403ForbiddenGeneralError
- name: 409ErrorResponse
  property_count: 2
  slug: 409ErrorResponse
- name: 500UndefinedGeneralError
  property_count: 2
  slug: 500UndefinedGeneralError
- name: AdditionalProperties
  property_count: 2
  slug: AdditionalProperties
- name: AffiliatesResponse200
  property_count: 2
  slug: AffiliatesResponse200
- name: AffiliatesResponse400
  property_count: 2
  slug: AffiliatesResponse400
- name: AffiliatesResponse404
  property_count: 2
  slug: AffiliatesResponse404
- name: Alias
  property_count: 2
  slug: Alias
- name: Alternativekey
  property_count: 3
  slug: Alternativekey
- name: ApiKeyResponse200
  property_count: 3
  slug: ApiKeyResponse200
- name: ApiKeyResponse400
  property_count: 2
  slug: ApiKeyResponse400
- name: ApiKeyResponse404
  property_count: 2
  slug: ApiKeyResponse404
- name: ArrayDetailsDispatchTransaction
  property_count: 4
  slug: ArrayDetailsDispatchTransaction
- name: AuthorizationRequired
  property_count: 2
  slug: AuthorizationRequired
- name: AvailabilityHoursResponse
  property_count: 3
  slug: AvailabilityHoursResponse
- name: BalanceObjectBody
  property_count: 2
  slug: BalanceObjectBody
- name: BankAvailabilityObjectResponseBody
  property_count: 5
  slug: BankAvailabilityObjectResponseBody
- name: BasicResponse
  property_count: 2
  slug: BasicResponse
- name: Batch
  property_count: 4
  slug: Batch
- name: BatchDetails200ResponseBody
  property_count: 4
  slug: BatchDetails200ResponseBody
- name: BatchDetailsError400Body
  property_count: 2
  slug: BatchDetailsError400Body
- name: BatchObject
  property_count: 6
  slug: BatchObject
- name: BlikAlias200
  property_count: 4
  slug: BlikAlias200
- name: BlikChargeByAliasResponse
  property_count: 1
  slug: BlikChargeByAliasResponse
- name: BlikChargeByCodeResponse
  property_count: 2
  slug: BlikChargeByCodeResponse
- name: BlikOneClick
  property_count: 5
  slug: BlikOneClick
- name: CardChargeRequestBody
  property_count: 1
  slug: CardChargeRequestBody
- name: CardNotificationExt
  property_count: 14
  slug: CardNotificationExt
- name: CardNotificationExtN
  property_count: 8
  slug: CardNotificationExtN
- name: CardPayResponse409
  property_count: 2
  slug: CardPayResponse409
- name: CardPaySuccessResponse
  property_count: 2
  slug: CardPaySuccessResponse
- name: CardPayThreeDSecureResponse
  property_count: 2
  slug: CardPayThreeDSecureResponse
- name: CardPaymentNegativeNotification
  property_count: 6
  slug: CardPaymentNegativeNotification
- name: CardPaymentNegativeNotificationResult
  property_count: 5
  slug: CardPaymentNegativeNotificationResult
- name: CardPaymentPositiveNotification
  property_count: 7
  slug: CardPaymentPositiveNotification
- name: CardPaymentPositiveNotificationCardInfoData
  property_count: 9
  slug: CardPaymentPositiveNotificationCardInfoData
- name: CardPaymentPositiveNotificationResult
  property_count: 3
  slug: CardPaymentPositiveNotificationResult
- name: CardPaymentPositiveNotificationSecurity
  property_count: 7
  slug: CardPaymentPositiveNotificationSecurity
- name: CardRegisterRequestBody
  property_count: 5
  slug: CardRegisterRequestBody
- name: CartParameters
  property_count: 7
  slug: CartParameters
- name: ChargeByAlias409
  property_count: 2
  slug: ChargeByAlias409
- name: ChargeCard3dsSuccessResponse
  property_count: 2
  slug: ChargeCard3dsSuccessResponse
- name: ChargeCardSuccessResponse
  property_count: 2
  slug: ChargeCardSuccessResponse
- name: CrcDataObject
  property_count: 2
  slug: CrcDataObject
- name: CrcResponse200
  property_count: 2
  slug: CrcResponse200
- name: CrcResponse400
  property_count: 2
  slug: CrcResponse400
- name: CrcResponse404
  property_count: 2
  slug: CrcResponse404
- name: DataAffArrayObject
  property_count: 6
  slug: DataAffArrayObject
- name: DataArrayObjectRefundBody
  property_count: 2
  slug: DataArrayObjectRefundBody
- name: DataBatchDetailsObject
  property_count: 3
  slug: DataBatchDetailsObject
- name: DataDispatchInfoObject
  property_count: 2
  slug: DataDispatchInfoObject
- name: DispatchArrayObject
  property_count: 5
  slug: DispatchArrayObject
- name: DispatchErrorObjectBody
  property_count: 2
  slug: DispatchErrorObjectBody
- name: DispatchInfoResponse200
  property_count: 2
  slug: DispatchInfoResponse200
- name: DispatchInfoResponse404
  property_count: 2
  slug: DispatchInfoResponse404
- name: DispatchResult600ObjectArrayBody
  property_count: 6
  slug: DispatchResult600ObjectArrayBody
- name: DispatchResultObjectArrayBody
  property_count: 7
  slug: DispatchResultObjectArrayBody
- name: DispatchTransactionBody
  property_count: 2
  slug: DispatchTransactionBody
- name: DispatchTransactionResponse200
  property_count: 2
  slug: DispatchTransactionResponse200
- name: DispatchTransactionResponse400
  property_count: 2
  slug: DispatchTransactionResponse400
- name: ErrorCodeResponse
  property_count: 2
  slug: ErrorCodeResponse
- name: ErrorDispatch400Object
  property_count: 2
  slug: ErrorDispatch400Object
- name: ErrorRefundArrayObject
  property_count: 6
  slug: ErrorRefundArrayObject
- name: FundsResponse200
  property_count: 2
  slug: FundsResponse200
- name: FundsResponse400
  property_count: 2
  slug: FundsResponse400
- name: FundsResponse403
  property_count: 2
  slug: FundsResponse403
- name: GeneralErrorObject
  property_count: 2
  slug: GeneralErrorObject
- name: GeneralErrorObjectResponseBody
  property_count: 1
  slug: GeneralErrorObjectResponseBody
- name: GeneralErrorResponse
  property_count: 2
  slug: GeneralErrorResponse
- name: GetBankCheck
  property_count: 1
  slug: GetBankCheck
- name: HistoryDataObject
  property_count: 0
  slug: HistoryDataObject
- name: HistoryError400Body
  property_count: 3
  slug: HistoryError400Body
- name: HistoryOutObjectBody
  property_count: 9
  slug: HistoryOutObjectBody
- name: HistoryResponse200Body
  property_count: 4
  slug: HistoryResponse200Body
- name: InfoResponse
  property_count: 2
  slug: InfoResponse
- name: InvalidInputData
  property_count: 2
  slug: InvalidInputData
- name: InvalidInputDataRefund
  property_count: 2
  slug: InvalidInputDataRefund
- name: IssueWithdrawalRequestBody
  property_count: 3
  slug: IssueWithdrawalRequestBody
- name: MerchanExistsResponse200
  property_count: 2
  slug: MerchanExistsResponse200
- name: MerchantExistsResponse400
  property_count: 2
  slug: MerchantExistsResponse400
- name: MerchantExistsResponse404
  property_count: 2
  slug: MerchantExistsResponse404
- name: MerchantRegisterBody
  property_count: 29
  slug: MerchantRegisterBody
- name: MerchantRegisterDataObject
  property_count: 2
  slug: MerchantRegisterDataObject
- name: MerchantRegisterResponse200
  property_count: 3
  slug: MerchantRegisterResponse200
- name: MerchantRegisterResponse201
  property_count: 3
  slug: MerchantRegisterResponse201
- name: MerchantRegisterResponse400
  property_count: 3
  slug: MerchantRegisterResponse400
- name: NetworkTokenNotification
  property_count: 6
  slug: NetworkTokenNotification
- name: NetworkTokenNotificationCard
  property_count: 3
  slug: NetworkTokenNotificationCard
- name: NetworkTokenNotificationCardArt
  property_count: 3
  slug: NetworkTokenNotificationCardArt
- name: NetworkTokenNotificationCardExpireDate
  property_count: 2
  slug: NetworkTokenNotificationCardExpireDate
- name: NetworkTokenNotificationCardLogotype
  property_count: 3
  slug: NetworkTokenNotificationCardLogotype
- name: NetworkTokenNotificationTokenExpire
  property_count: 2
  slug: NetworkTokenNotificationTokenExpire
- name: NotificationTransferStatusBody
  property_count: 6
  slug: NotificationTransferStatusBody
- name: OverallObject
  property_count: 0
  slug: OverallObject
- name: PageInformationObject
  property_count: 3
  slug: PageInformationObject
- name: PaymentMethodObjectResponseBody
  property_count: 3
  slug: PaymentMethodObjectResponseBody
- name: PaymentMethodsResponse
  property_count: 7
  slug: PaymentMethodsResponse
- name: PaymentMethodsResponseMethod
  property_count: 9
  slug: PaymentMethodsResponseMethod
- name: PersonObjectBody
  property_count: 6
  slug: PersonObjectBody
- name: PostTransferRefundBody
  property_count: 3
  slug: PostTransferRefundBody
- name: PutPaymentRefundBody
  property_count: 2
  slug: PutPaymentRefundBody
- name: PutPaymentRefundResponse
  property_count: 4
  slug: PutPaymentRefundResponse
- name: RecurringParametersA
  property_count: 8
  slug: RecurringParametersA
- name: RecurringParametersM
  property_count: 8
  slug: RecurringParametersM
- name: RecurringParametersO
  property_count: 4
  slug: RecurringParametersO
- name: RecurringParams
  property_count: 5
  slug: RecurringParams
- name: RecurringParamsIn
  property_count: 8
  slug: RecurringParamsIn
- name: Refund
  property_count: 4
  slug: Refund
- name: Refund500Response
  property_count: 2
  slug: Refund500Response
- name: RefundArrayObjectBody
  property_count: 5
  slug: RefundArrayObjectBody
- name: RefundObject
  property_count: 7
  slug: RefundObject
- name: RefundRequestArrayDataBasic
  property_count: 4
  slug: RefundRequestArrayDataBasic
- name: RefundResponse201
  property_count: 2
  slug: RefundResponse201
- name: RefundResponse400
  property_count: 2
  slug: RefundResponse400
- name: RefundResponseArrDataObj
  property_count: 2
  slug: RefundResponseArrDataObj
- name: RefundResponseArrayObject
  property_count: 7
  slug: RefundResponseArrayObject
- name: RefundRsponse409
  property_count: 2
  slug: RefundRsponse409
- name: RefundsCollection
  property_count: 7
  slug: RefundsCollection
- name: RepresentativesArray
  property_count: 2
  slug: RepresentativesArray
- name: SIMPConflict
  property_count: 2
  slug: SIMPConflict
- name: SIMPGetTransactionBySessionId200
  property_count: 2
  slug: SIMPGetTransactionBySessionId200
- name: SIMPResponse400
  property_count: 2
  slug: SIMPResponse400
- name: SIMPTransactionBySessionIdResponse200
  property_count: 18
  slug: SIMPTransactionBySessionIdResponse200
- name: SIMPTransactionRegistrationResponse
  property_count: 2
  slug: SIMPTransactionRegistrationResponse
- name: Transaction
  property_count: 4
  slug: Transaction
- name: Transaction200Blik
  property_count: 2
  slug: Transaction200Blik
- name: TransactionBySessionIdResponse
  property_count: 18
  slug: TransactionBySessionIdResponse
- name: TransactionBySessionIdSuccessResponse
  property_count: 2
  slug: TransactionBySessionIdSuccessResponse
- name: TransactionNotFoundResponse
  property_count: 2
  slug: TransactionNotFoundResponse
- name: TransactionObject
  property_count: 17
  slug: TransactionObject
- name: TransactionRefund201
  property_count: 2
  slug: TransactionRefund201
- name: TransactionRefund201Item
  property_count: 6
  slug: TransactionRefund201Item
- name: TransactionRefund409
  property_count: 2
  slug: TransactionRefund409
- name: TransactionRefund409Item
  property_count: 6
  slug: TransactionRefund409Item
- name: TransactionRefundBody
  property_count: 4
  slug: TransactionRefundBody
- name: TransactionRefundJsonRequestBody
  property_count: 4
  slug: TransactionRefundJsonRequestBody
- name: TransactionRefundResult
  property_count: 10
  slug: TransactionRefundResult
- name: TransactionRefundsInfoResponse
  property_count: 2
  slug: TransactionRefundsInfoResponse
- name: TransactionRegisterOfflineRequest
  property_count: 1
  slug: TransactionRegisterOfflineRequest
- name: TransactionRegisterTtl
  property_count: 28
  slug: TransactionRegisterTtl
- name: TransactionRegistrationOffline200
  property_count: 2
  slug: TransactionRegistrationOffline200
- name: TransactionRegistrationOffline409
  property_count: 2
  slug: TransactionRegistrationOffline409
- name: TransactionRegistrationResponse
  property_count: 2
  slug: TransactionRegistrationResponse
- name: TransactionRegistrationSIMPBody
  property_count: 33
  slug: TransactionRegistrationSIMPBody
- name: TransactionReject200
  property_count: 2
  slug: TransactionReject200
- name: TransactionRejectJsonRequestBodyV11
  property_count: 3
  slug: TransactionRejectJsonRequestBodyV11
- name: TransactionRequestBody1
  property_count: 30
  slug: TransactionRequestBody1
- name: TransactionResult
  property_count: 10
  slug: TransactionResult
- name: TransactionTestAccess200
  property_count: 2
  slug: TransactionTestAccess200
- name: TransactionVerificationBody
  property_count: 7
  slug: TransactionVerificationBody
- name: TransactionVerificationResponse
  property_count: 2
  slug: TransactionVerificationResponse
- name: TransactionWithRefundsResponse
  property_count: 5
  slug: TransactionWithRefundsResponse
- name: TransferBasketOutObjectBody
  property_count: 3
  slug: TransferBasketOutObjectBody
- name: TransferBasketPostBody
  property_count: 13
  slug: TransferBasketPostBody
- name: TransferBasketResultBody
  property_count: 1
  slug: TransferBasketResultBody
- name: TransferHistory200ResponseBody
  property_count: 1
  slug: TransferHistory200ResponseBody
- name: TransferObjectBody
  property_count: 10
  slug: TransferObjectBody
- name: TransferOutObjectBody
  property_count: 3
  slug: TransferOutObjectBody
- name: TransferP24RefundObject
  property_count: 5
  slug: TransferP24RefundObject
- name: TransferRequestPostBody
  property_count: 13
  slug: TransferRequestPostBody
- name: TransferRequestResultObjectBody
  property_count: 1
  slug: TransferRequestResultObjectBody
- name: TranstactionSplitPayment
  property_count: 27
  slug: TranstactionSplitPayment
- name: UnauthorizedResponse
  property_count: 2
  slug: UnauthorizedResponse
- name: UserBalanceResponse200Body
  property_count: 2
  slug: UserBalanceResponse200Body
- name: ValidationObject
  property_count: 1
  slug: ValidationObject
- name: WithdrawalResponseBody
  property_count: 2
  slug: WithdrawalResponseBody
- name: alternativeKeysItem
  property_count: 2
  slug: alternativeKeysItem
- name: availabilityHours
  property_count: 3
  slug: availabilityHours
- name: blikadnotification
  property_count: 4
  slug: blikadnotification
- name: bliknotification
  property_count: 1
  slug: bliknotification
- name: cardData
  property_count: 2
  slug: cardData
- name: cardinfores
  property_count: 2
  slug: cardinfores
- name: cardpayjson
  property_count: 6
  slug: cardpayjson
- name: clear_new
  property_count: 4
  slug: clear_new
- name: eventFail
  property_count: 1
  slug: eventFail
- name: eventFailData
  property_count: 3
  slug: eventFailData
- name: eventLoading
  property_count: 1
  slug: eventLoading
- name: eventLoadingData
  property_count: 2
  slug: eventLoadingData
- name: eventReady
  property_count: 1
  slug: eventReady
- name: eventReadyData
  property_count: 4
  slug: eventReadyData
- name: eventStart
  property_count: 1
  slug: eventStart
- name: eventStartData
  property_count: 2
  slug: eventStartData
- name: eventSuccess
  property_count: 1
  slug: eventSuccess
- name: eventSuccessData
  property_count: 3
  slug: eventSuccessData
- name: eventSuccessDataData
  property_count: 9
  slug: eventSuccessDataData
- name: extended_AdditionalProperties
  property_count: 2
  slug: extended_AdditionalProperties
- name: extended_Alias
  property_count: 2
  slug: extended_Alias
- name: extended_Alternativekey
  property_count: 3
  slug: extended_Alternativekey
- name: extended_AvailabilityHoursResponse
  property_count: 3
  slug: extended_AvailabilityHoursResponse
- name: extended_BasicResponse
  property_count: 2
  slug: extended_BasicResponse
- name: extended_Batch
  property_count: 4
  slug: extended_Batch
- name: extended_BatchDetails200ResponseBody
  property_count: 4
  slug: extended_BatchDetails200ResponseBody
- name: extended_BatchDetailsError400Body
  property_count: 2
  slug: extended_BatchDetailsError400Body
- name: extended_BatchObject
  property_count: 6
  slug: extended_BatchObject
- name: extended_BlikAlias200
  property_count: 4
  slug: extended_BlikAlias200
- name: extended_BlikChargeByAliasResponse
  property_count: 1
  slug: extended_BlikChargeByAliasResponse
- name: extended_BlikChargeByCodeResponse
  property_count: 2
  slug: extended_BlikChargeByCodeResponse
- name: extended_BlikOneClick
  property_count: 5
  slug: extended_BlikOneClick
- name: extended_CardChargeRequestBody
  property_count: 1
  slug: extended_CardChargeRequestBody
- name: extended_CardNotificationExt
  property_count: 14
  slug: extended_CardNotificationExt
- name: extended_CardNotificationExtN
  property_count: 8
  slug: extended_CardNotificationExtN
- name: extended_CardPayResponse409
  property_count: 2
  slug: extended_CardPayResponse409
- name: extended_CardPaySuccessResponse
  property_count: 2
  slug: extended_CardPaySuccessResponse
- name: extended_CardPayThreeDSecureResponse
  property_count: 2
  slug: extended_CardPayThreeDSecureResponse
- name: extended_CardRegisterRequestBody
  property_count: 5
  slug: extended_CardRegisterRequestBody
- name: extended_CartParameters
  property_count: 7
  slug: extended_CartParameters
- name: extended_ChargeByAlias409
  property_count: 2
  slug: extended_ChargeByAlias409
- name: extended_ChargeCard3dsSuccessResponse
  property_count: 2
  slug: extended_ChargeCard3dsSuccessResponse
- name: extended_ChargeCardSuccessResponse
  property_count: 2
  slug: extended_ChargeCardSuccessResponse
- name: extended_DataBatchDetailsObject
  property_count: 3
  slug: extended_DataBatchDetailsObject
- name: extended_ErrorCodeResponse
  property_count: 2
  slug: extended_ErrorCodeResponse
- name: extended_GeneralErrorResponse
  property_count: 2
  slug: extended_GeneralErrorResponse
- name: extended_HistoryDataObject
  property_count: 0
  slug: extended_HistoryDataObject
- name: extended_HistoryError400Body
  property_count: 3
  slug: extended_HistoryError400Body
- name: extended_HistoryResponse200Body
  property_count: 4
  slug: extended_HistoryResponse200Body
- name: extended_InvalidInputData
  property_count: 2
  slug: extended_InvalidInputData
- name: extended_InvalidInputDataRefund
  property_count: 2
  slug: extended_InvalidInputDataRefund
- name: extended_OverallObject
  property_count: 0
  slug: extended_OverallObject
- name: extended_PageInformationObject
  property_count: 3
  slug: extended_PageInformationObject
- name: extended_PaymentMethodsResponse
  property_count: 7
  slug: extended_PaymentMethodsResponse
- name: extended_PaymentMethodsResponseMethod
  property_count: 9
  slug: extended_PaymentMethodsResponseMethod
- name: extended_RecurringParametersA
  property_count: 8
  slug: extended_RecurringParametersA
- name: extended_RecurringParametersM
  property_count: 8
  slug: extended_RecurringParametersM
- name: extended_RecurringParametersO
  property_count: 4
  slug: extended_RecurringParametersO
- name: extended_RecurringParams
  property_count: 5
  slug: extended_RecurringParams
- name: extended_RecurringParamsIn
  property_count: 8
  slug: extended_RecurringParamsIn
- name: extended_Refund
  property_count: 4
  slug: extended_Refund
- name: extended_Refund500Response
  property_count: 2
  slug: extended_Refund500Response
- name: extended_RefundObject
  property_count: 7
  slug: extended_RefundObject
- name: extended_RefundRequestArrayDataBasic
  property_count: 4
  slug: extended_RefundRequestArrayDataBasic
- name: extended_RefundsCollection
  property_count: 7
  slug: extended_RefundsCollection
- name: extended_Transaction
  property_count: 4
  slug: extended_Transaction
- name: extended_Transaction200Blik
  property_count: 2
  slug: extended_Transaction200Blik
- name: extended_TransactionBySessionIdResponse
  property_count: 18
  slug: extended_TransactionBySessionIdResponse
- name: extended_TransactionBySessionIdSuccessResponse
  property_count: 2
  slug: extended_TransactionBySessionIdSuccessResponse
- name: extended_TransactionNotFoundResponse
  property_count: 2
  slug: extended_TransactionNotFoundResponse
- name: extended_TransactionObject
  property_count: 17
  slug: extended_TransactionObject
- name: extended_TransactionRefund201
  property_count: 2
  slug: extended_TransactionRefund201
- name: extended_TransactionRefund201Item
  property_count: 6
  slug: extended_TransactionRefund201Item
- name: extended_TransactionRefund409
  property_count: 2
  slug: extended_TransactionRefund409
- name: extended_TransactionRefund409Item
  property_count: 6
  slug: extended_TransactionRefund409Item
- name: extended_TransactionRefundJsonRequestBody
  property_count: 4
  slug: extended_TransactionRefundJsonRequestBody
- name: extended_TransactionRefundResult
  property_count: 10
  slug: extended_TransactionRefundResult
- name: extended_TransactionRefundsInfoResponse
  property_count: 2
  slug: extended_TransactionRefundsInfoResponse
- name: extended_TransactionRegisterOfflineRequest
  property_count: 1
  slug: extended_TransactionRegisterOfflineRequest
- name: extended_TransactionRegistrationOffline200
  property_count: 2
  slug: extended_TransactionRegistrationOffline200
- name: extended_TransactionRegistrationOffline409
  property_count: 2
  slug: extended_TransactionRegistrationOffline409
- name: extended_TransactionRegistrationResponse
  property_count: 2
  slug: extended_TransactionRegistrationResponse
- name: extended_TransactionRequestBody1
  property_count: 32
  slug: extended_TransactionRequestBody1
- name: extended_TransactionResult
  property_count: 10
  slug: extended_TransactionResult
- name: extended_TransactionTestAccess200
  property_count: 2
  slug: extended_TransactionTestAccess200
- name: extended_TransactionVerificationBody
  property_count: 7
  slug: extended_TransactionVerificationBody
- name: extended_TransactionVerificationResponse
  property_count: 2
  slug: extended_TransactionVerificationResponse
- name: extended_TransactionWithRefundsResponse
  property_count: 5
  slug: extended_TransactionWithRefundsResponse
- name: extended_TranstactionSplitPayment
  property_count: 27
  slug: extended_TranstactionSplitPayment
- name: extended_UnauthorizedResponse
  property_count: 2
  slug: extended_UnauthorizedResponse
- name: extended_ValidationObject
  property_count: 1
  slug: extended_ValidationObject
- name: extended_alternativeKeysItem
  property_count: 2
  slug: extended_alternativeKeysItem
- name: extended_availabilityHours
  property_count: 3
  slug: extended_availabilityHours
- name: extended_blikadnotification
  property_count: 4
  slug: extended_blikadnotification
- name: extended_bliknotification
  property_count: 1
  slug: extended_bliknotification
- name: extended_cardinfores
  property_count: 2
  slug: extended_cardinfores
- name: extended_cardpayjson
  property_count: 6
  slug: extended_cardpayjson
- name: options
  property_count: 7
  slug: options
- name: other
  property_count: 0
  slug: other
- name: other2
  property_count: 1
  slug: other2
- name: AffiliatesResponse200
  property_count: 2
  slug: przelewy24-affiliates-response200
- name: ApiKeyResponse200
  property_count: 3
  slug: przelewy24-api-key-response200
- name: BankAvailabilityObjectResponseBody
  property_count: 5
  slug: przelewy24-bank-availability-object-response-body
- name: BatchDetails200ResponseBody
  property_count: 4
  slug: przelewy24-batch-details200-response-body
- name: BlikChargeByCodeResponse
  property_count: 2
  slug: przelewy24-blik-charge-by-code-response
- name: BlikOneClick
  property_count: 5
  slug: przelewy24-blik-one-click
- name: CardChargeRequestBody
  property_count: 1
  slug: przelewy24-card-charge-request-body
- name: CardPaySuccessResponse
  property_count: 2
  slug: przelewy24-card-pay-success-response
- name: CardRegisterRequestBody
  property_count: 5
  slug: przelewy24-card-register-request-body
- name: cardinfores
  property_count: 2
  slug: przelewy24-cardinfores
- name: ChargeCardSuccessResponse
  property_count: 2
  slug: przelewy24-charge-card-success-response
- name: CrcResponse200
  property_count: 2
  slug: przelewy24-crc-response200
- name: DispatchInfoResponse200
  property_count: 2
  slug: przelewy24-dispatch-info-response200
- name: DispatchTransactionBody
  property_count: 2
  slug: przelewy24-dispatch-transaction-body
- name: DispatchTransactionResponse200
  property_count: 2
  slug: przelewy24-dispatch-transaction-response200
- name: HistoryResponse200Body
  property_count: 4
  slug: przelewy24-history-response200-body
- name: IssueWithdrawalRequestBody
  property_count: 3
  slug: przelewy24-issue-withdrawal-request-body
- name: MerchanExistsResponse200
  property_count: 2
  slug: przelewy24-merchan-exists-response200
- name: MerchantRegisterBody
  property_count: 29
  slug: przelewy24-merchant-register-body
- name: MerchantRegisterResponse200
  property_count: 3
  slug: przelewy24-merchant-register-response200
- name: MerchantRegisterResponse201
  property_count: 3
  slug: przelewy24-merchant-register-response201
- name: PaymentMethodsResponseMethod_2
  property_count: 9
  slug: przelewy24-payment-methods-response-method-2
- name: PaymentMethodsResponseMethod
  property_count: 9
  slug: przelewy24-payment-methods-response-method
- name: PostTransferRefundBody
  property_count: 3
  slug: przelewy24-post-transfer-refund-body
- name: PutPaymentRefundBody
  property_count: 2
  slug: przelewy24-put-payment-refund-body
- name: PutPaymentRefundResponse
  property_count: 4
  slug: przelewy24-put-payment-refund-response
- name: RecurringParams
  property_count: 5
  slug: przelewy24-recurring-params
- name: RefundResponse201
  property_count: 2
  slug: przelewy24-refund-response201
- name: SIMPGetTransactionBySessionId200
  property_count: 2
  slug: przelewy24-simpget-transaction-by-session-id200
- name: SIMPTransactionRegistrationResponse
  property_count: 2
  slug: przelewy24-simptransaction-registration-response
- name: TransactionRefundBody
  property_count: 4
  slug: przelewy24-transaction-refund-body
- name: TransactionRefundJsonRequestBody
  property_count: 4
  slug: przelewy24-transaction-refund-json-request-body
- name: TransactionRegisterTtl
  property_count: 28
  slug: przelewy24-transaction-register-ttl
- name: TransactionRegistrationOffline200
  property_count: 2
  slug: przelewy24-transaction-registration-offline200
- name: TransactionRegistrationResponse
  property_count: 2
  slug: przelewy24-transaction-registration-response
- name: TransactionRegistrationSIMPBody
  property_count: 33
  slug: przelewy24-transaction-registration-simpbody
- name: TransactionRejectJsonRequestBodyV11
  property_count: 3
  slug: przelewy24-transaction-reject-json-request-body-v11
- name: TransactionRequestBody1
  property_count: 32
  slug: przelewy24-transaction-request-body1
- name: TransactionVerificationBody
  property_count: 7
  slug: przelewy24-transaction-verification-body
- name: TransactionVerificationResponse
  property_count: 2
  slug: przelewy24-transaction-verification-response
- name: Transaction200Blik
  property_count: 2
  slug: przelewy24-transaction200-blik
- name: TransferBasketPostBody
  property_count: 13
  slug: przelewy24-transfer-basket-post-body
- name: TransferRequestPostBody
  property_count: 13
  slug: przelewy24-transfer-request-post-body
- name: TranstactionSplitPayment
  property_count: 27
  slug: przelewy24-transtaction-split-payment
- name: WithdrawalResponseBody
  property_count: 2
  slug: przelewy24-withdrawal-response-body
- name: przelewy24
  property_count: 3
  slug: przelewy24
- name: przelewy24_new
  property_count: 4
  slug: przelewy24_new
- name: recurring
  property_count: 1
  slug: recurring
- name: render
  property_count: 3
  slug: render
- name: renderOptions
  property_count: 14
  slug: renderOptions
- name: render_new
  property_count: 3
  slug: render_new
jsonld:
- class_count: 28
  name: context Context
  property_count: 4
  slug: context
- class_count: 0
  name: Provider Context
  property_count: 0
  slug: provider
- class_count: 120
  name: Przelewy24 Context
  property_count: 151
  slug: przelewy24-context
layout: provider
modified: '2026-09-16'
name: Przelewy24
nav: Providers
network: true
overview: 'Przelewy24 publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Additional API functionality API, Additional services Mass Payments Transactions API, APay API, and 11 more. Tagged areas include Payments, Payment Gateway, Bank Transfers, BLIK, and Card Payments.


  The Przelewy24 catalog on APIs.io includes 3 JSON-LD contexts and 2 Spectral governance rulesets.


  Przelewy24''s developer surface includes signup flow, authentication, documentation, sandbox, pricing, support, engineering blog, and 30 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 0
rate_limits:
- limit_count: 6
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Przelewy24 — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: przelewy24-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Przelewy24 API Rules
  rule_count: 63
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 20
  slug: przelewy24-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 19.5
      score: 15.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.51
  coverage:
    artifact_dirs: 32
    catalog_earned: 70.8
    catalog_earned_first_party: 0.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 57.4
    discoverability: 71.4
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 48.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 92.3
      total: 13
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/przelewy24/przelewy24-2026-06-20T192230.png
security:
- kind: authentication
  name: Przelewy24 Authentication
  slug: przelewy24-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Przelewy24 Domain Security
  slug: przelewy24-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: przelewy24-mass-payments-transaction
  slug: przelewy24-mass-payments-transaction
  url: https://artifacts.apis.io/przelewy24/skills/przelewy24-mass-payments-transaction.md
- name: przelewy24-register-and-verify-transaction
  slug: przelewy24-register-and-verify-transaction
  url: https://artifacts.apis.io/przelewy24/skills/przelewy24-register-and-verify-transaction.md
slug: przelewy24
tags:
- Payments
- Payment Gateway
- Bank Transfers
- BLIK
- Card Payments
- E-Commerce
- Poland
- Polish
- Multi-Currency
- Fintech
website: https://www.przelewy24.pl/
---
