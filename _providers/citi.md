---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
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
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 173
  human_in_the_loop: 1
  name: Citi Agentic Access
  operation_count: 273
  slug: citi-agentic-access
  summary_line: 273 operations · 173 acting · 1 human-in-the-loop
api_count: 117
apis:
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Account Notification API from Citi — 1 operation(s) for account notification.
  name: Citi Account Notification API
  phrasing_intents:
  - id: AccountNotificationSubscriptionRequest
    intent: Subscribe to transaction notifications
    question: How do I get notified when a transaction happens on a credit card?
  phrasing_ops: 1
  slug: citi-account-notification-api
- baseURL: https://tts.apib2b.citi.com/tts/cards
  baseurl_source: contract
  description: The Accounts API from Citi — 6 operation(s) for accounts.
  name: Citi Accounts API
  phrasing_intents:
  - id: AccountBalanceInquiry
    intent: Check an account's balance and available credit
    question: What is the current balance and available credit on a card?
  - id: AllStatements
    intent: Get a statement summary for an account
    question: Can I pull the summary of statements for a bank account?
  - id: StatementTransactions
    intent: Get transactions for a statement period
    question: How do I pull the transactions posted on a statement cycle?
  - id: UnbilledTransactions
    intent: Get unbilled transactions
    question: What transactions haven't been billed yet?
  - id: getAccounts
    intent: List fund accounts with balances and status
    question: Which fund accounts does a fund manager have, and what are their balances?
  - id: getAccountsAmountavailability
    intent: Check if an account has enough funds
    question: Can I check whether a client has sufficient funds to complete a transaction?
  phrasing_ops: 6
  slug: citi-accounts-api
- baseURL: https://b2b.tts.icgservices.citi.com/citiconnect/prod
  baseurl_source: contract
  description: The Addonservices API from Citi — 1 operation(s) for addonservices.
  name: Citi Addonservices API
  phrasing_intents:
  - id: createEntityId
    intent: Create an Entity ID
    question: How do I create an Entity ID for a new merchant?
  - id: modifyEntityId
    intent: Update an Entity ID
    question: Can I update an Entity ID after it's created?
  - id: getEntityDetails
    intent: Check an Entity ID's status and details
    question: Has my Entity ID been approved yet?
  phrasing_ops: 3
  slug: citi-addonservices-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Authentication API from Citi — 3 operation(s) for authentication.
  name: Citi Authentication API
  phrasing_intents:
  - id: authentication
    intent: Start payer authentication for a payment
    question: How do I authenticate a payer before accepting a card payment?
  - id: updateAuthentication
    intent: Update an existing payer authentication
    question: Can I change the authentication request after it has been sent?
  - id: postOauthToken
    intent: Request an access token for the API
    question: How do I get an access token to call the Citi API?
  phrasing_ops: 3
  slug: citi-authentication-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Authenticationservices API from Citi — 4 operation(s) for authenticationservices.
  name: Citi Authenticationservices API
  phrasing_intents:
  - id: oAuthV1UsingPOST
    intent: Request an OAuth v1 access token
    question: How do I get an access token using the older v1 OAuth endpoint?
  - id: oAuthV2UsingPOST
    intent: Request an OAuth v2 access token
    question: How do I authenticate against the v2 OAuth endpoint?
  - id: oAuthV3UsingPOST
    intent: Request an OAuth v3 access token
    question: How do I get an OAuth v3 bearer token for the Citi API?
  - id: oAuthV4UsingPOST
    intent: Request an OAuth v4 access token
    question: What does the v4 token request need to authenticate my API calls?
  phrasing_ops: 4
  slug: citi-authenticationservices-api
- baseURL: https://prod.api.placeholder.com/dual-auth
  baseurl_source: contract
  description: Dual Auth Authorization Request and Response
  name: Citi Authorization API
  phrasing_intents:
  - id: postApiAuthorization
    intent: Submit a card authorization request
    question: How do I send a card authorization request through the dual auth endpoint?
  phrasing_ops: 1
  slug: citi-authorization-api
- baseURL: https://tts.sit.apib2b.citi.com/citiconnect/sit5/accountstatementservices
  baseurl_source: contract
  description: The Balance API from Citi — 1 operation(s) for balance.
  name: Citi Balance API
  phrasing_intents:
  - id: getAccountBalance
    intent: Get a balance for an account
    question: How do I check the balance of an account?
  phrasing_ops: 1
  slug: citi-balance-api
- baseURL: https://b2b.tts.icgservices.citi.com/citiconnect/openbanking/ukr/accountconsentservices/v1
  baseurl_source: contract
  description: API services to provide accounts, balances and transactions details.
  name: Citi Bank Data Sharing API
  phrasing_intents:
  - id: getAccountsByClientId
    intent: Get account details for a consent
    question: What account details are linked to a given consent?
  - id: getBalancesByClientId
    intent: Get account balances for a consent
    question: What are the balances on the accounts covered by a consent?
  - id: getTransactionByAccountId
    intent: Get transaction history for an account
    question: What transactions have been posted to an account?
  phrasing_ops: 3
  slug: citi-bankdatasharing-api
- baseURL: https://b2b.api.icg.citi.com/citiconnect/prod
  baseurl_source: contract
  description: 'Before initiating payment, POST beneficiary validation details to confirm that you are sending to the correct beneficiary. Validating beneficiary information is a two-step process: 1. Make a POST requ'
  name: Citi Beneficiary Validation API
  phrasing_intents:
  - id: expressBeneficiaryValidation
    intent: Validate a beneficiary bank account
    question: How do I check whether a beneficiary's bank account is valid before paying them?
  - id: findBeneficiaryValidation
    intent: Check a beneficiary validation by UETR
    question: Has the beneficiary account validation I started earlier completed?
  - id: getBeneficiaryDetails
    intent: Look up a beneficiary's bank details
    question: How do I find the bank account details of a beneficiary I want to pay?
  phrasing_ops: 3
  slug: citi-beneficiary-validation-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Billing API from Citi — 6 operation(s) for billing.
  name: Citi Billing API
  phrasing_intents:
  - id: getApiServicesFebf0553D4554849B6fa2337b4989b0fFilter
    intent: List custody billing activities
    question: How much did I pay in custody fees across all my safekeeping accounts?
  - id: getApiServices3291fe1b9d6f42859836A2c66ac1dbd3Filter
    intent: List valuation fees per security
    question: What valuation fees were charged on each security in my custody invoices?
  - id: getApiServicesF733f311C85c4b66A29e64dec7d84753Filter
    intent: List corporate action fees
    question: What fees were charged for a particular corporate action event?
  - id: getApiServicesD3723b0bC5b94306854c8d1e7bc59ed3Filter
    intent: List corporate action income fees
    question: How much did I get paid in corporate action income on a given invoice?
  - id: getApiServicesA5ae4ee1C9c84b1b94378acdc6ac815cFilter
    intent: List transaction fees
    question: What transaction fees were charged on a trade?
  - id: getApiServicesBfd3c72700344ac49905B58ca4437cf2Filter
    intent: List surcharges
    question: Which surcharges were added to an invoice?
  phrasing_ops: 6
  slug: citi-billing-api
- baseURL: https://tts.sit.apib2b.citi.com/citiconnect/sit5/accountstatementservices/v1
  baseurl_source: contract
  description: API services to provide Block & Filters in an account.
  name: Citi Blocks & Filters API
  phrasing_intents:
  - id: Blocks
    intent: Block all or specific parties on an account
    question: How do I block all incoming payments to my account?
  - id: getBlockAndFiltersStatus
    intent: Check the status of a block or filter
    question: Is my block or filter request still pending?
  - id: updateBlockAndFilter
    intent: Update an existing block or filter
    question: Can I change the start date of an existing block?
  - id: deleteBlockAndFilter
    intent: Delete a block or filter
    question: How do I remove a block or filter I created?
  - id: createFilters
    intent: Add a filter to an existing block
    question: How do I restrict incoming payments to just one party?
  phrasing_ops: 5
  slug: citi-blocks-filters-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Branch API from Citi — 1 operation(s) for branch.
  name: Citi Branch API
  phrasing_intents:
  - id: getBranchHoliday
    intent: Get branch holidays for a date range
    question: Which branches are closed on a given day?
  - id: postBranchHoliday
    intent: Look up bank branch holidays
    question: When are the holidays for a bank branch this year so I can plan payments ahead?
  phrasing_ops: 2
  slug: citi-branch-api
- baseURL: https://tts.apib2b.citi.com/tts/cards/vca/v1
  baseurl_source: contract
  description: The Cancel API from Citi — 1 operation(s) for cancel.
  name: Citi Cancel API
  phrasing_intents:
  - id: cancel
    intent: Cancel a virtual card account
    question: How do I cancel a virtual card account I no longer need?
  phrasing_ops: 1
  slug: citi-cancel-api
- baseURL: https://b2b.api.icg.citi.com/citiconnect/prod/gatewayservices
  baseurl_source: contract
  description: KYC certification submission and retrieval
  name: Citi Certification API
  phrasing_intents:
  - id: submitCertification
    intent: Submit or update a merchant's KYC certification
    question: How do I send my merchant's business details for KYC review?
  - id: getCertification
    intent: Check a merchant's KYC review status
    question: Has my merchant KYC review been completed yet?
  phrasing_ops: 2
  slug: citi-certification-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Citiconnect API from Citi — 2 operation(s) for citiconnect.
  name: Citi Citiconnect API
  phrasing_intents:
  - id: getCiticonnectProdSelfservicesV1PaymentCutoff
    intent: Get a branch's payment cut-off time
    question: What time does a branch stop accepting payments for same-day settlement?
  - id: postCiticonnectProdSelfservicesV1PaymentCutoff
    intent: Inquire about a branch's payout cut-off time
    question: When does a branch close for receiving payments?
  - id: getBeneficiaryDetails
    intent: Look up a beneficiary's account details
    question: How do I verify a beneficiary's account details before paying them?
  phrasing_ops: 3
  slug: citi-citiconnect-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: Reúne endpoints destinados a lidar com gerenciamento de cobranças associadas a uma recorrência.
  name: Citi Cob R API
  phrasing_intents:
  - id: putDigitalpaymentsBrV1CobrByTxid
    intent: Create a recurring charge
    question: How do I create a recurring charge with a txid I choose?
  - id: patchDigitalpaymentsBrV1CobrByTxid
    intent: Change a recurring charge's status
    question: How do I change the status of a recurring charge?
  - id: getDigitalpaymentsBrV1CobrByTxid
    intent: Get a recurring charge
    question: How do I look up one recurring charge by its txid?
  - id: postDigitalpaymentsBrV1Cobr
    intent: Create a recurring charge with a generated txid
    question: How do I create a recurring charge when the PSP generates the txid?
  - id: getDigitalpaymentsBrV1Cobr
    intent: List recurring charges
    question: Which recurring charges were created between two dates?
  - id: postDigitalpaymentsBrV1CobrByTxidRetentativaByData
    intent: Request a retry of a recurring charge
    question: How do I retry a failed recurring charge on a specific date?
  phrasing_ops: 6
  slug: citi-cobr-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Collection API from Citi — 4 operation(s) for collection.
  name: Citi Collection API
  phrasing_intents:
  - id: getCollectionInquiry
    intent: Check the status of a collection request
    question: What is the current status of a collection request I submitted?
  - id: postCollectionResponseinitiation
    intent: Respond to an incoming collection request
    question: How do I accept an incoming request to pay?
  - id: postCollectionRequestinitiation
    intent: Send a collection request to a payer
    question: How do I request a payment from a customer using Request To Pay?
  - id: postCollectionInitiation
    intent: Initiate a collection to a payee account
    question: How do I push a collection request to a payee's account?
  phrasing_ops: 4
  slug: citi-collection-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Contract status inquiry API from Citi — 1 operation(s) for contract status inquiry.
  name: Citi Contract status inquiry API
  phrasing_intents:
  - id: processContractStatus
    intent: Check the status of an FX contract
    question: Has my FX deal been booked or cancelled?
  phrasing_ops: 1
  slug: citi-contract-status-inquiry-api
- baseURL: https://tts.apib2b.citi.com/tts/cards/vca/v1
  baseurl_source: contract
  description: The Create API from Citi — 1 operation(s) for create.
  name: Citi Create API
  phrasing_intents:
  - id: create
    intent: Create a virtual card account
    question: How do I create a virtual card account with spending limits?
  phrasing_ops: 1
  slug: citi-create-api
- baseURL: https://tts.apib2b.citi.com/tts/cards/disputes
  baseurl_source: contract
  description: Operations related to dispute management
  name: Citi Create Dispute request API
  phrasing_intents:
  - id: createDispute
    intent: Submit a chargeback dispute on a transaction
    question: How do I open a chargeback dispute on a card transaction?
  phrasing_ops: 1
  slug: citi-create-dispute-request-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Digitalpayments API from Citi — 5 operation(s) for digitalpayments.
  name: Citi Digitalpayments API
  phrasing_intents:
  - id: getpaymentmethod
    intent: List enabled payment methods
    question: Which payment methods are enabled for my merchant account?
  - id: Payments
    intent: Submit a payment with a selected method
    question: How do I accept a payment from a customer using a specific payment method?
  - id: refundPayments
    intent: Refund a payment
    question: Can I issue a partial refund for a payment?
  - id: collectionUpdate
    intent: Update a submitted payment
    question: Can I change the amount or currency of a payment after submitting it?
  - id: getpaymentstatus
    intent: Get a payment's status
    question: Has a payment been settled yet?
  - id: getrefundpaymentstatus
    intent: Get a refund's status
    question: Has a refund been processed?
  phrasing_ops: 6
  slug: citi-digitalpayments-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: Webhook notification to be sent to clients for case status
  name: Citi Dispute webhook API
  phrasing_intents:
  - id: disputeNotifications
    intent: Receive dispute case status webhooks
    question: How does Citi notify me when a card dispute case status changes?
  phrasing_ops: 1
  slug: citi-dispute-webhook-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Document API from Citi — 1 operation(s) for document.
  name: Citi Document API
  phrasing_intents:
  - id: postDocumentUpload
    intent: Upload a trade document
    question: How do I upload a trade document to initiate a transaction?
  phrasing_ops: 1
  slug: citi-document-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Emandateservices API from Citi — 4 operation(s) for emandateservices.
  name: Citi Emandateservices API
  phrasing_intents:
  - id: EmandateServicesInitiationOperation
    intent: Initiate an eMandate (v1)
    question: How do I register a direct debit eMandate with Citi using the v1 API?
  - id: EmandateServicesStatusInquiryOperation
    intent: Check an eMandate's status (v1)
    question: Has the eMandate I initiated been accepted yet?
  - id: eMandateInitiation
    intent: Initiate an eMandate (v2)
    question: How do I create a SEPA or BACS eMandate through the v2 API?
  - id: eMandateStatusInquiry
    intent: Check the status of an eMandate
    question: Has a mandate I submitted been accepted?
  phrasing_ops: 4
  slug: citi-emandateservices-api
- baseURL: https://b2b.api.icg.citi.com/citiconnect/prod/gatewayservices
  baseurl_source: contract
  description: File management
  name: Citi File API
  phrasing_intents:
  - id: fileUpload
    intent: Upload KYC or KYB documents
    question: How do I upload my business's KYC documents for verification?
  - id: downloadFile
    intent: Get download links for uploaded files
    question: How do I download files I uploaded earlier?
  phrasing_ops: 2
  slug: citi-file-api
- baseURL: https://b2b.api.icg.citi.com/citiconnect/prod/gatewayservices
  baseurl_source: contract
  description: The Fx API from Citi — 2 operation(s) for fx.
  name: Citi Fx API
  phrasing_intents:
  - id: fxQuery
    intent: Get a foreign exchange rate for a transaction
    question: What is the current FX rate for buying euros with dollars?
  - id: postFxOauth2Token
    intent: Request an access token for FX transactions
    question: How do I get an access token to make FX rate requests?
  phrasing_ops: 2
  slug: citi-fx-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Fxgateway API from Citi — 13 operation(s) for fxgateway.
  name: Citi Fxgateway API
  phrasing_intents:
  - id: postFxgatewayAsyncBenchmarkorderApiV1
    intent: Request a spot, forward or swap fixing order (async)
    question: How do I request a spot fixing order through the async benchmark endpoint?
  - id: postFxgatewaySyncBenchmarkorderApiV1
    intent: Request a spot, forward or swap fixing order
    question: How do I request a spot fixing order in the FX gateway?
  - id: postFxgatewayAsyncOrdercancelApiV1
    intent: Cancel an FX order (async)
    question: How do I cancel an FX order I placed through the async endpoint?
  - id: postFxgatewaySyncOrdercancelApiV1
    intent: Cancel an FX order (sync)
    question: How do I cancel an FX order I placed through the sync endpoint?
  - id: postFxgatewayApiV1
    intent: Submit standard FX orders
    question: How do I submit a standard FX order through the generic FX gateway endpoint?
  - id: postFxgatewayAsyncOrderreportApiV1
    intent: Check a deal's status (async)
    question: How do I check the current status of a deal through the async order report endpoint?
  - id: postFxgatewaySyncOrderreportApiV1
    intent: Check a deal's status (sync)
    question: How do I check a deal's status synchronously?
  - id: postFxgatewayAsyncMarketorderApiV1
    intent: Request a spot or forward market order (async)
    question: How do I request a spot or forward market order through the async endpoint?
  phrasing_ops: 13
  slug: citi-fxgateway-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: API services to support FX Rate Inquiry
  name: Citi Fx Rate Inquiry API
  phrasing_intents:
  - id: getFxRates
    intent: Get foreign exchange rates for a currency pair
    question: What is the exchange rate from USD to EUR?
  phrasing_ops: 1
  slug: citi-fxrateinquiry-api
- baseURL: https://tts.apib2b.citi.com
  baseurl_source: contract
  description: Operations for retrieving VCA transaction notifications
  name: Citi Get Notifications API
  phrasing_intents:
  - id: getNotification
    intent: Pull VCA card network notifications
    question: How do I pull card network events notifications for a VCA subscription?
  phrasing_ops: 1
  slug: citi-get-notifications-api
- baseURL: https://tts.apib2b.citi.com/tts/cards/vca/v2/reports
  baseurl_source: contract
  description: The GetVcaDetails API from Citi — 1 operation(s) for getvcadetails.
  name: Citi Get Vca Details API
  phrasing_intents:
  - id: getVcaDetails
    intent: Get a virtual card account's details
    question: What balance and controls does a virtual card account have?
  phrasing_ops: 1
  slug: citi-getvcadetails-api
- baseURL: https://sit.b2b.api.icg.citi.com/citiconnect/sit5/iis/api/funds/transferagency
  baseurl_source: contract
  description: Operations related to Holdings
  name: Citi Holdings API
  phrasing_intents:
  - id: getAccountHoldings
    intent: Get current holdings across funds
    question: What does each fund hold today?
  phrasing_ops: 1
  slug: citi-holdings-api
- baseURL: https://sit.b2b.api.icg.citi.com/citiconnect/sit5/iis/api/funds/transferagency
  baseurl_source: contract
  description: Operations related to Investors
  name: Citi Investors API
  phrasing_intents:
  - id: getInvestors
    intent: Get investor profiles for a fund manager
    question: How do I pull investor profiles for a fund manager?
  phrasing_ops: 1
  slug: citi-investors-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Ipscheme API from Citi — 1 operation(s) for ipscheme.
  name: Citi Ipscheme API
  phrasing_intents:
  - id: getIpschemeEligibilitycheck
    intent: Check if a bank supports instant payments
    question: Can I check whether a beneficiary bank supports instant payments before sending money?
  phrasing_ops: 1
  slug: citi-ipscheme-api
- baseURL: https://b2b.api.icg.citi.com/citiconnect/prod/gatewayservices
  baseurl_source: contract
  description: Account linkage operations for external payments
  name: Citi Link Account API
  phrasing_intents:
  - id: linkAccount
    intent: Link an external account for payouts
    question: How do I verify a beneficiary's bank account so I can pay them?
  - id: getLinkedAccount
    intent: Check a linked creditor account
    question: Is my creditor account verified and available for payments?
  phrasing_ops: 2
  slug: citi-linkaccount-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: Mandate API
  name: Citi Mandate API
  phrasing_intents:
  - id: initiateMandate
    intent: Start a mandate creation request
    question: How do I start a new mandate from my ERP?
  - id: getMandate
    intent: Check a mandate's status
    question: Is my mandate active or still pending?
  - id: cancelMandate
    intent: Cancel a mandate request
    question: How do I cancel a mandate I started?
  phrasing_ops: 3
  slug: citi-mandate-api
- baseURL: https://tts.sit.apib2b.citi.com/citiconnect/sit5/recievablesservices
  baseurl_source: contract
  description: The Mandates API from Citi — 4 operation(s) for mandates.
  name: Citi Mandates API
  phrasing_intents:
  - id: createMandate
    intent: Create a mandate
    question: How do I set up a mandate so a payer can be debited?
  - id: inquiryMandate
    intent: Check a mandate's status
    question: Is a mandate active or suspended?
  - id: updateMandateStatus
    intent: Suspend, release or cancel a mandate
    question: Can I suspend a mandate that's still active?
  - id: amendmandate
    intent: Amend an existing mandate
    question: Can I change the amount or frequency on a mandate?
  - id: recallMandate
    intent: Recall a mandate before payer approval
    question: Can I recall a mandate if the payer hasn't approved it yet?
  phrasing_ops: 5
  slug: citi-mandates-api
- baseURL: https://b2b.api.icg.citi.com/citiconnect/prod/gatewayservices
  baseurl_source: contract
  description: Merchant onboarding and management operations
  name: Citi Merchant Creation API
  phrasing_intents:
  - id: merchantCreation
    intent: Onboard a new merchant
    question: How do I onboard a new merchant onto the payment platform?
  - id: getMerchantId
    intent: Look up a merchant's ID
    question: How do I find the merchant ID for a partner user on the payment platform?
  phrasing_ops: 2
  slug: citi-merchantcreation-api
- baseURL: https://tts.apib2b.citi.com/tts/cards/vca/v1
  baseurl_source: contract
  description: The Modify API from Citi — 1 operation(s) for modify.
  name: Citi Modify API
  phrasing_intents:
  - id: modify
    intent: Modify a virtual card account
    question: How do I change the spending limits on a virtual card?
  phrasing_ops: 1
  slug: citi-modify-api
- baseURL: https://tts.apib2b.citi.com/tts/cards
  baseurl_source: contract
  description: The Mvca API from Citi — 3 operation(s) for mvca.
  name: Citi Mvca API
  phrasing_intents:
  - id: POST
    intent: Enroll a user for a virtual card
    question: How do I enroll a new user for a virtual card based on their demographic data?
  - id: PUT
    intent: Maintain a user's card account
    question: How do I update a user's demographic data on their card account?
  - id: purge
    intent: Delete a user and their card account
    question: How do I delete a user and their card account from the virtual card program?
  phrasing_ops: 3
  slug: citi-mvca-api
- baseURL: https://b2b.api.icg.citi.com/citiconnect/prod
  baseurl_source: contract
  description: The Non-Payment Messages API from Citi — 2 operation(s) for non-payment messages.
  name: Citi Non-Payment Messages API
  phrasing_intents:
  - id: createMessage
    intent: Send a non-payment message about a transaction
    question: How do I send a request for a refund on a transaction?
  - id: findMessageByMessageId
    intent: Check the status of a non-payment message
    question: Has the refund request I sent been processed yet?
  phrasing_ops: 2
  slug: citi-non-payment-messages-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: Dual Auth Notification Request Payload
  name: Citi Notification API
  phrasing_intents:
  - id: postApiNotification
    intent: Send a dual auth notification for a card transaction
    question: How do I send a dual auth notification for a card transaction?
  phrasing_ops: 1
  slug: citi-notification-api
- baseURL: https://b2b.tts.icgservices.citi.com/citiconnect/prod/paymentservices/v3/payment/initiation
  baseurl_source: contract
  description: The Pacs 00800108 API from Citi — 1 operation(s) for pacs 00800108.
  name: Citi Pacs 00800108 API
  phrasing_intents:
  - id: paymentInitiationUsingPOST
    intent: Initiate a payment via ISO 20022 pacs.008
    question: How do I send a payment over CitiConnect using the ISO 20022 pacs.008.001.08 format?
  phrasing_ops: 1
  slug: citi-pacs-00800108-api
- baseURL: https://b2b.tts.icgservices.citi.com/citiconnect/prod/paymentservices/v3/payment/initiation
  baseurl_source: contract
  description: The Pacs 00900108 API from Citi — 1 operation(s) for pacs 00900108.
  name: Citi Pacs 00900108 API
  phrasing_intents:
  - id: paymentInitiationUsingPOST
    intent: Initiate a payment
    question: How do I send a payment through CitiConnect?
  phrasing_ops: 1
  slug: citi-pacs-00900108-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: PayerID Inquiry API has an ability to Inquiry API has an ability to inquire statuses of a single payer ID or assignee ID.
  name: Citi Payer ID Inquiry API
  phrasing_intents:
  - id: payerIdInquiry
    intent: Check a payer ID or assignee ID status
    question: Is a payer ID number still active?
  phrasing_ops: 1
  slug: citi-payeridinquiry-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: PayerID Maintenance API has an ability to activate PayerID.
  name: Citi Payer ID Maintenance API
  phrasing_intents:
  - id: payerIdMaintenance
    intent: Activate, reactivate or deactivate payer IDs
    question: How do I deactivate a payer ID so it stops receiving incoming payments?
  phrasing_ops: 1
  slug: citi-payeridmaintenance-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: PayerID Reservations API has an ability to reserve PayerID.
  name: Citi Payer ID Reservation API
  phrasing_intents:
  - id: payerIdReservation
    intent: Reserve Payer IDs
    question: How do I reserve payer IDs for my accounts?
  phrasing_ops: 1
  slug: citi-payeridreservation-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: PayerID Update accounts and currencies API has an ability to update accounts and currency details of the given Payer ID.
  name: Citi Payer ID Update Accountsand Currencies API
  phrasing_intents:
  - id: payerIdUpdateAccount
    intent: Update a payer's account and currency
    question: How do I change the currency on a payer's accounts?
  phrasing_ops: 1
  slug: citi-payeridupdateaccountsandcurrencies-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: PayerID Update assignee API has an ability to update, add or remove assignee details of the given Payer ID.
  name: Citi Payer ID Update Assignee API
  phrasing_intents:
  - id: payerIdUpdateAssigneeDetails
    intent: Update a payer's assignee details
    question: How do I change the merchant or beneficiary on a payer ID?
  phrasing_ops: 1
  slug: citi-payeridupdateassignee-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: Payment Acceptance API
  name: Citi Payment Acceptance API
  phrasing_intents:
  - id: getPayment-Method
    intent: List payment methods enabled for me
    question: Which payment methods are enabled for my merchant account?
  - id: Payments
    intent: Submit a payment with a payment method
    question: How do I submit a payment using a payment method I chose?
  - id: getpaymentstatus
    intent: Check a payment transaction's status
    question: Has a specific payment transaction gone through?
  - id: collectionUpdate
    intent: Update a payment transaction
    question: Can I update a payment transaction after it was created?
  phrasing_ops: 4
  slug: citi-payment-acceptance-api
- baseURL: https://b2b.api.icg.citi.com/citiconnect/prod/gatewayservices
  baseurl_source: contract
  description: Payout and payment query operations
  name: Citi Payment API
  phrasing_intents:
  - id: createPayout
    intent: Pay out from a merchant account
    question: How do I pay money out of my Citi merchant account?
  - id: getPayment
    intent: Look up a payment's status and settlement
    question: Has my payment settled yet, and what was its processing state?
  - id: postPaymentInquiry
    intent: Inquire about a payment's status
    question: What is the status of a payment I sent?
  - id: getPaymentInquiry
    intent: Inquire about a payment by end-to-end ID
    question: Can I check a payment's status using my end-to-end ID?
  - id: paymentStatusInquiry
    intent: Get enhanced details for incoming and outgoing payments
    question: Can I get detailed status for both incoming and outgoing payments?
  - id: postPaymentBanksearch
    intent: Search banks for a payment method
    question: How do I find bank details for ACH or FVT payments in CitiConnect?
  phrasing_ops: 6
  slug: citi-payment-api
- baseURL: https://b2b.tts.icgservices.citi.com/citiconnect/openbanking/ukr/paymentconsentservices/v1
  baseurl_source: contract
  description: APIs to TPP for payment order consent creation and inquiry.
  name: Citi Payment Order Consent API
  phrasing_intents:
  - id: paymentOrderConsent
    intent: Create a payment order consent
    question: How do I get a PSU's consent to pay someone on their behalf?
  - id: paymentOrderConsentInquiry
    intent: Check a payment order consent
    question: Has the PSU's consent for a payment been granted yet?
  phrasing_ops: 2
  slug: citi-paymentorderconsent-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: Use the Payments endpoint to initiate and track instant payments. While all payments can be sent through a single CitiConnect API, it is important to observe local country requirements to avoid reject
  name: Citi Payments API
  phrasing_intents:
  - id: fiPaymentReconfirmation
    intent: Reconfirm or reject a payment
    question: How do I get a payment reconfirmed or rejected?
  - id: FICancellationAPI
    intent: Stop or recall a payment
    question: How do I stop a payment that hasn't settled yet?
  - id: expressPaymentInitiation
    intent: Send an instant credit transfer
    question: How do I send an instant payment?
  - id: findPayments
    intent: Look up payment statuses
    question: What is the latest status of my payments?
  - id: findPaymentByUetr
    intent: Get a payment's status by UETR
    question: What is the latest status of a payment with a given UETR?
  - id: makePayment
    intent: Submit a payment
    question: How do I submit a payment using a consent?
  - id: getPayment
    intent: Get a payment's details and status
    question: What are the latest processing state and status history of a payment?
  phrasing_ops: 7
  slug: citi-payments-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: reúne endpoints destinados a lidar com gerenciamento de Pix recebidos.
  name: Citi Pix API
  phrasing_intents:
  - id: putDigitalpaymentsBrV1PixByE2eidDevolucaoById
    intent: Request a Pix refund
    question: How do I refund a Pix transaction to the payer?
  phrasing_ops: 1
  slug: citi-pix-api
- baseURL: https://b2b.api.icg.citi.com/citiconnect/prod/paymentinsights
  baseurl_source: contract
  description: APIs for retrieving proof of payment reports.
  name: Citi Proof Of Payment API
  phrasing_intents:
  - id: getPaymentStatus
    intent: Get proof of payment for a transaction
    question: Has a specific payment been credited yet?
  - id: getProofofpaymentByEndToEndId
    intent: Inquire about a payment by end-to-end ID
    question: Is a payment with a given end-to-end ID still in progress?
  phrasing_ops: 2
  slug: citi-proofofpayment-api
- baseURL: https://tts.apib2b.citi.com/tts/cards
  baseurl_source: contract
  description: These are operations related to provisioning requests.
  name: Citi Provisioning API
  phrasing_intents:
  - id: initialEligibilityCheck
    intent: Check a card's eligibility for tokenization
    question: Can I check whether a card is eligible to be tokenized before provisioning it?
  - id: tokenActivationRequest
    intent: Activate a digital wallet token
    question: How do I activate a token once the card is provisioned in the wallet?
  - id: sendPassCode
    intent: Send a passcode to the cardholder
    question: How do I send a one-time passcode to the cardholder during token activation?
  phrasing_ops: 3
  slug: citi-provisioning-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Proxylookup API from Citi — 1 operation(s) for proxylookup.
  name: Citi Proxylookup API
  phrasing_intents:
  - id: postProxylookup
    intent: Check whether a Zelle recipient's account is valid
    question: Is a Zelle recipient's account valid before I send money?
  phrasing_ops: 1
  slug: citi-proxylookup-api
- baseURL: https://tts.apib2b.citi.com/tts/cards/iva
  baseurl_source: contract
  description: The Public Key API from Citi — 1 operation(s) for public key.
  name: Citi Public Key API
  phrasing_intents:
  - id: publicKey
    intent: Get the public key for user authentication
    question: How do I fetch the public key for a user's OAuth token?
  phrasing_ops: 1
  slug: citi-public-key-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: Webhook push notification operations for authorized and clearing transactions
  name: Citi push Notifications API
  phrasing_intents:
  - id: pushNotification
    intent: Receive authorized and clearing transaction webhooks
    question: How do I get notified when a card transaction is authorized or cleared?
  phrasing_ops: 1
  slug: citi-push-notifications-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: Reúne endpoints destinados a lidar com gerenciamento de recorrências.
  name: Citi Rec API
  phrasing_intents:
  - id: getDigitalpaymentsBrV1RecByIdRec
    intent: Get a recurring debit (recorrência)
    question: How do I look up a recurring debit by its ID?
  - id: patchDigitalpaymentsBrV1RecByIdRec
    intent: Update a recurring payment
    question: How do I change the status of an existing recurring payment?
  - id: getDigitalpaymentsBrV1Rec
    intent: List recurring payments
    question: Which recurring payments are set up for a given CPF or CNPJ?
  - id: postDigitalpaymentsBrV1Rec
    intent: Create a recurring payment
    question: How do I set up a recurring payment for a customer?
  phrasing_ops: 4
  slug: citi-rec-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: Refunds API
  name: Citi Refunds API
  phrasing_intents:
  - id: refundPayments
    intent: Send an instant refund for an incoming payment
    question: How do I return an incoming PIX payment to the sender as an instant refund?
  - id: getrefundpaymentstatus
    intent: Get a refund's transaction status (digitalpayments)
    question: How do I check the status of a refund I sent through the digitalpayments endpoint?
  - id: refundUpdate
    intent: Update a digitalpayments refund
    question: Can I change a refund I already sent through digitalpayments?
  - id: expressRefundInitiation
    intent: Refund a payment via the payments-services endpoint
    question: Can I refund a card payment through the payments-services refund endpoint?
  - id: findRefunds
    intent: Inquire refund statuses (paymentservices)
    question: How do I check the status of refunds I initiated through paymentservices?
  - id: findRefundById
    intent: Get a refund status by ID (paymentservices)
    question: How do I check the status of one refund I sent through paymentservices?
  phrasing_ops: 6
  slug: citi-refunds-api
- baseURL: https://b2b.api.icg.citi.com/citiconnect/prod/gatewayservices
  baseurl_source: contract
  description: Transaction and balance reporting operations
  name: Citi Reporting API
  phrasing_intents:
  - id: getTransactions
    intent: Report a merchant's transactions
    question: How do I pull a merchant's transaction history for reporting?
  - id: getBalanceReport
    intent: Report a merchant's account balance
    question: How do I reconcile a merchant's account balance over a period?
  phrasing_ops: 2
  slug: citi-reporting-api
- baseURL: https://b2b.api.icg.citi.com/citiconnect/prod
  baseurl_source: contract
  description: API services to support Request for Information
  name: Citi Request for Information API
  phrasing_intents:
  - id: findRequestForInformationByRfiId
    intent: Look up a request for information
    question: How do I check the status of a request for information?
  phrasing_ops: 1
  slug: citi-request-for-information-api-api
- baseURL: https://b2b.api.icg.citi.com/citiconnect/prod
  baseurl_source: contract
  description: API services to support Response to Request for Information
  name: Citi Response to Request for Information API
  phrasing_intents:
  - id: responseToRequestForInformation
    intent: Respond to a request for information
    question: How do I answer a request for information from Citi?
  - id: findResponseToRequestForInformationByRfiId
    intent: Inquire about a response to an RFI
    question: Has my response to a request for information been received?
  phrasing_ops: 2
  slug: citi-response-to-request-for-information-api-api
- baseURL: https://b2b.api.icg.citi.com/citiconnect/prod/gatewayservices
  baseurl_source: contract
  description: Request for Information operations
  name: Citi Rfi API
  phrasing_intents:
  - id: saveRfiResponse
    intent: Answer questions in an open RFI
    question: How do I reply to the questions Citi sent me in an RFI?
  - id: queryRfi
    intent: List or look up a request for information
    question: What KYC or beneficiary information has Citi asked me to provide?
  - id: submitRfiResponse
    intent: Submit an RFI and close it
    question: How do I submit my answers to an RFI so it can be closed?
  phrasing_ops: 3
  slug: citi-rfi-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Services API from Citi — 14 operation(s) for services.
  name: Citi Services API
  phrasing_intents:
  - id: getApiServicesE0b623965920427096b126dddee0c242Filter
    intent: Get custody cash balances for a date
    question: What was the cash balance in a custody account on a particular date?
  - id: getApiServices1bcf00beB7824f9fA8140752b0326ae6Filter
    intent: Get current cash balances for cash accounts
    question: What is the current cash balance in my cash accounts right now?
  - id: getApiServicesF54714863c4845bc9b1f05a7d57bdc71Filter
    intent: List custody cash transactions for a date
    question: How do I pull custody cash transactions for a particular date?
  - id: getApiServices0687f793B6874ac09337E6a0c8445918Filter
    intent: List cash transactions for the current business day
    question: What cash transactions posted today for my cash accounts?
  - id: getApiServicesE31d956425234b9681441bc9579a7f85Filter
    intent: List foreign exchange trade data
    question: What FX trades were executed today?
  - id: getApiServices3de83caeF7b84ba68f2f4869ce6284e2Filter
    intent: Get daily settlement discipline penalties
    question: What penalty was imposed on a failed trade on a particular settlement date?
  - id: getApiServices4b1404f9E30e434dAca0151861edacf1Filter
    intent: Get monthly settlement discipline penalties
    question: Which counterparty owed me a penalty last month?
  - id: getApiServices56e333ad69344a2699244c74d60397f2Filter
    intent: List safekeeping and cash accounts
    question: What safekeeping and cash accounts does my client ID have?
  phrasing_ops: 14
  slug: citi-services-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Sessions API from Citi — 2 operation(s) for sessions.
  name: Citi Sessions API
  phrasing_intents:
  - id: getSession
    intent: Get a payment acceptance session
    question: What is the latest status of a payment acceptance session?
  - id: createsession
    intent: Create a payment acceptance session
    question: How do I start a new payment acceptance session?
  - id: updatesession
    intent: Update a payment acceptance session
    question: Can I change the card or ACH details on an existing session?
  phrasing_ops: 3
  slug: citi-sessions-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: Reúne endpoints destinados a lidar com gerenciamento de solicitações de recorrências.
  name: Citi Solic Rec API
  phrasing_intents:
  - id: postDigitalpaymentsBrV1Solicrec
    intent: Request a recurring payment confirmation
    question: How do I ask the recipient to confirm a recurring payment?
  - id: getDigitalpaymentsBrV1SolicrecByIdSolicRec
    intent: Check a recurring payment confirmation request
    question: Has the recipient confirmed my recurring payment request?
  - id: patchDigitalpaymentsBrV1SolicrecByIdSolicRec
    intent: Approve or reject a recurring payment request
    question: Can I approve a recurring payment request the recipient confirmed?
  phrasing_ops: 3
  slug: citi-solicrec-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: Statement
  name: Citi Statement API
  phrasing_intents:
  - id: initiateStatement
    intent: Request an account statement
    question: How do I generate a statement for an account?
  phrasing_ops: 1
  slug: citi-statement-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: Statement Services v1
  name: Citi Statement Services v1 API
  phrasing_intents:
  - id: initiateAccountStatement
    intent: Request an account statement
    question: How do I request a statement for a date range?
  - id: getAccountStatement
    intent: Retrieve a generated statement
    question: How do I download a statement once it's ready?
  phrasing_ops: 2
  slug: citi-statement-services-v1-api
- baseURL: https://tts.apib2b.citi.com/tts/cards/disputes
  baseurl_source: contract
  description: Operations related to dispute status enquiry
  name: Citi Status Enquiry request API
  phrasing_intents:
  - id: getDisputeStatus
    intent: Get a dispute case's status
    question: Has my card dispute been resolved yet?
  phrasing_ops: 1
  slug: citi-status-enquiry-request-api
- baseURL: https://sit.b2b.tts.icgservices.citi.com/tts
  baseurl_source: contract
  description: Operations related to ETF Order Approval processing
  name: Citi Submit Action API
  phrasing_intents:
  - id: submitAction
    intent: Approve, reject or cancel an ETF order
    question: How does a portfolio manager approve an ETF order on the ACES Dealing Portal?
  phrasing_ops: 1
  slug: citi-submitaction-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: Operations related to ETF basket processing
  name: Citi Submit Plf API
  phrasing_intents:
  - id: submitPlf
    intent: Submit a PLF request for an ETF basket
    question: How do I request creation of an ETF basket through PLF?
  phrasing_ops: 1
  slug: citi-submitplf-api
- baseURL: https://tts.apib2b.citi.com/tts/cards
  baseurl_source: contract
  description: Operations related to event subscriptions
  name: Citi Subscription API
  phrasing_intents:
  - id: createSubscription
    intent: Subscribe to payment events
    question: How do I get notified when a payment is authorized?
  - id: deleteSubscription
    intent: Delete a payment event subscription
    question: How do I stop receiving notifications for a subscription?
  - id: getSubscription
    intent: Get a payment event subscription
    question: What events is a given subscription set up to notify on?
  - id: updateSubscription
    intent: Update a payment event subscription
    question: Can I change the event type or conditions of an existing subscription?
  phrasing_ops: 4
  slug: citi-subscription-api
- baseURL: https://tts.apib2b.citi.com/tts/cards/mvca/v1/token-lifecycle-events
  baseurl_source: contract
  description: The Token Lifecycle Events API from Citi — 1 operation(s) for token lifecycle events.
  name: Citi Token Lifecycle Events API
  phrasing_intents:
  - id: lifecycle
    intent: Report a mobile virtual card token lifecycle event
    question: How do I tell Citi when a mobile virtual card token is created, updated or deleted?
  phrasing_ops: 1
  slug: citi-token-lifecycle-events-api
- baseURL: https://tts.apib2b.citi.com/tts/cards/mvca/v1/token-lifecycle-events
  baseurl_source: contract
  description: The Token Provisioning Events API from Citi — 1 operation(s) for token provisioning events.
  name: Citi Token Provisioning Events API
  phrasing_intents:
  - id: provision
    intent: Report a mobile wallet token provisioning event
    question: How do I send a token provisioning event for a mobile virtual card?
  phrasing_ops: 1
  slug: citi-token-provisioning-events-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: Tokens API
  name: Citi Tokens API
  phrasing_intents:
  - id: tokenize
    intent: Create a payment acceptance token
    question: How do I tokenize a card for payment acceptance?
  - id: getToken
    intent: Get a payment acceptance token's status
    question: Has a payment acceptance token been created yet?
  - id: updateToken
    intent: Update a payment acceptance token
    question: Can I change the billing address on an existing acceptance token?
  - id: deleteToken
    intent: Delete a payment acceptance token
    question: How do I remove a payment acceptance token?
  phrasing_ops: 4
  slug: citi-tokens-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Trade API from Citi — 3 operation(s) for trade.
  name: Citi Trade API
  phrasing_intents:
  - id: getTradeInquiry
    intent: Inquire about a trade's status
    question: Has my standby letter of credit been issued yet?
  - id: postTradeInitiation
    intent: Initiate a Guarantee or Standby Letter of Credit
    question: How do I issue a guarantee or SBLC through my ERP?
  - id: postTradeModifyorcancel
    intent: Amend or cancel a trade
    question: Can I amend an existing standby letter of credit?
  phrasing_ops: 3
  slug: citi-trade-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Trade Finance Undertaking API from Citi — 2 operation(s) for trade finance undertaking.
  name: Citi Trade Finance Undertaking API
  phrasing_intents:
  - id: getBankGuarantees
    intent: List trade finance undertakings
    question: Which bank guarantees have I applied for?
  - id: createBankGuarantee
    intent: Apply for a trade finance undertaking
    question: How do I apply for a bank guarantee or standby letter of credit?
  - id: getBankGuarantee
    intent: Get a trade finance undertaking
    question: What are the terms and status of one trade finance undertaking?
  - id: modifyBankGuarantee
    intent: Amend a trade finance undertaking
    question: How do I reduce or extend an existing bank guarantee?
  phrasing_ops: 4
  slug: citi-trade-finance-undertaking-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Transaction API from Citi — 2 operation(s) for transaction.
  name: Citi Transaction API
  phrasing_intents:
  - id: postTransactionInquiry
    intent: Inquire about a payment's status
    question: Has a payment I sent been settled yet?
  - id: getTransactionHistoryreport
    intent: Get transaction history as a report
    question: How do I pull a CSV of my transaction history for reconciliation?
  - id: postTransactionHistoryreport
    intent: Request a transaction history report
    question: Can I request a transaction history report for a date range?
  phrasing_ops: 3
  slug: citi-transaction-api
- baseURL: https://sit.b2b.api.icg.citi.com/citiconnect/sit5/iis/api/funds/transferagency
  baseurl_source: contract
  description: Operations related to Transactions
  name: Citi Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: Get fund transactions for a date range
    question: How do I pull all fund transactions for a client account between two trade dates?
  phrasing_ops: 1
  slug: citi-transactions-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Txrefund API from Citi — 1 operation(s) for txrefund.
  name: Citi Txrefund API
  phrasing_intents:
  - id: postTxrefund
    intent: Request a refund of a payment
    question: How do I ask the creditor to refund a payment I sent?
  phrasing_ops: 1
  slug: citi-txrefund-api
- baseURL: https://tts.apib2b.citi.com/tts/cards/iva
  baseurl_source: contract
  description: The User Profile API from Citi — 1 operation(s) for user profile.
  name: Citi User Profile API
  phrasing_intents:
  - id: userProfile
    intent: Update a cardholder's profile
    question: How do I update a cardholder's email or phone number?
  phrasing_ops: 1
  slug: citi-user-profile-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Validate API from Citi — 1 operation(s) for validate.
  name: Citi Validate API
  phrasing_intents:
  - id: postValidateAddress
    intent: Validate a VPA ID before payment
    question: How do I check a VPA ID is valid before sending a payment request?
  phrasing_ops: 1
  slug: citi-validate-api
- baseURL: https://b2b.api.icg.citi.com/citiconnect/prod
  baseurl_source: contract
  description: API services to support beneficiary/bank validation initiation
  name: Citi Validations API
  phrasing_intents:
  - id: expressBeneficiaryValidation
    intent: Validate a beneficiary's bank details
    question: Can I check a beneficiary's bank details before sending a payment?
  phrasing_ops: 1
  slug: citi-validations-api-api
- baseURL: https://tts.apib2b.citi.com/tts/cards
  baseurl_source: contract
  description: The Vca API from Citi — 9 operation(s) for vca.
  name: Citi Vca API
  phrasing_intents:
  - id: generateAuthReport_2
    intent: Get ID provisioning details for a virtual card program
    question: How do I get the ID provisioning details for a virtual card program?
  - id: getPurchaseTemplateDetails
    intent: Get details of a virtual card purchase template
    question: What controls and MCC groupings does a virtual card purchase template define?
  - id: createSubscription
    intent: Subscribe to virtual card notifications
    question: How do I get authorization alerts sent to me for a virtual card program?
  - id: getSubscription
    intent: Retrieve a virtual card notification subscription
    question: What conditions does an existing virtual card authorization subscription use?
  - id: updateSubscription
    intent: Update a virtual card notification subscription
    question: How do I change the conditions of an existing virtual card authorization subscription?
  - id: deleteSubscription
    intent: Delete a virtual card notification subscription
    question: How do I stop authorization notifications going to a webhook?
  - id: create
    intent: Create virtual card accounts with spending controls
    question: How do I create virtual cards with a spending limit and validity period?
  - id: update
    intent: Modify a virtual card account
    question: How do I change the spending controls on a virtual card I already created?
  phrasing_ops: 11
  slug: citi-vca-api
- baseURL: https://tts.apib2b.citi.com/tts/cards
  baseurl_source: contract
  description: The VCA Clearing Exception Report API from Citi — 1 operation(s) for vca clearing exception report.
  name: Citi VCA Clearing Exception Report API
  phrasing_intents:
  - id: getClearingExceptionReport
    intent: Report clearing exceptions for a virtual card
    question: How do I find transactions where the clearing amount exceeded the cumulative limit?
  phrasing_ops: 1
  slug: citi-vca-clearing-exception-report-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The vca-create-notification-service API from Citi — 1 operation(s) for vca-create-notification-service.
  name: Citi Vca Create Notification Service API
  phrasing_intents:
  - id: create
    intent: Notify on a virtual card creation
    question: How do I send a webhook notification when a virtual card is created?
  phrasing_ops: 1
  slug: citi-vca-create-notification-service-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: Virtual Account Single Entity
  name: Citi Virtual Account Single Entity API
  phrasing_intents:
  - id: virtualAccountActivateOrReserve
    intent: Create a virtual account
    question: How do I open a virtual account for a customer?
  - id: getVirtualAccounts
    intent: Check a virtual account's status
    question: Is a virtual account I reserved still active?
  - id: updateVirtualAccounts
    intent: Modify or reopen a virtual account
    question: Can I change the description or address of an existing virtual account?
  - id: deleteVirtualAccount
    intent: Delete an active virtual account
    question: How do I close a virtual account I no longer need?
  phrasing_ops: 4
  slug: citi-virtual-account-single-entity-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Virtual Account-Wallet API from Citi — 1 operation(s) for virtual account-wallet.
  name: Citi Virtual Account-Wallet API
  phrasing_intents:
  - id: virtualAccountReservation
    intent: Reserve virtual accounts
    question: How do I reserve virtual accounts for my receivables?
  - id: virtualAccountActivation
    intent: Activate a reserved virtual account
    question: How do I activate a virtual account I reserved?
  - id: virtualAccountUpdate
    intent: Update a virtual account
    question: Can I change the details of an existing virtual account?
  - id: virtualAccountInquiry
    intent: Check a virtual account's status and details
    question: How do I check whether a virtual account reservation was activated?
  - id: virtualAccountDeactivation
    intent: Deactivate a virtual account
    question: Can I deactivate a virtual account that still holds a balance?
  phrasing_ops: 5
  slug: citi-virtual-account-wallet-api
- baseURL: https://b2b.api.icg.citi.com/citiconnect/prod/gatewayservices
  baseurl_source: contract
  description: Wallet management and balance operations
  name: Citi Wallet API
  phrasing_intents:
  - id: activateWallet
    intent: Apply for a virtual account
    question: How do I apply for a virtual account to start sending and receiving funds?
  - id: getWalletBalances
    intent: Get wallet balances
    question: What is the available balance in my wallet?
  - id: getWallet
    intent: Check a virtual account's status
    question: Is my virtual account active and ready to use?
  phrasing_ops: 3
  slug: citi-wallet-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: Reúne endpoints para gerenciamento de notificações por parte do PSP recebedor ao usuário recebedor.
  name: Citi Webhook API
  phrasing_intents:
  - id: putWebhookByChave
    intent: Set a Pix webhook URL
    question: How do I get notified when Pix payments arrive on a Pix key?
  phrasing_ops: 1
  slug: citi-webhook-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: Reúne endpoints para gerenciamento de notificações de cobranças recorrentes por parte do PSP recebedor ao usuário recebedor.
  name: Citi Webhook Cob R API
  phrasing_intents:
  - id: putWebhookcobr
    intent: Set the webhook for recurring charge notifications
    question: How do I get notified when a recurring Pix charge is paid?
  phrasing_ops: 1
  slug: citi-webhookcobr-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: Reúne endpoints para gerenciamento de notificações de recorrências por parte do PSP recebedor ao usuário recebedor.
  name: Citi Webhook Rec API
  phrasing_intents:
  - id: putWebhookrec
    intent: Configure a webhook for recurring payments
    question: How do I get notified about recurring payments on a Pix key?
  phrasing_ops: 1
  slug: citi-webhookrec-api
- baseURL: https://tts.apib2b.citi.com/tts/cards
  baseurl_source: contract
  description: Operation related to webhook requests.
  name: Citi Webhooks API
  phrasing_intents:
  - id: digitalWalletToken
    intent: Request a digital wallet token
    question: How do I request a digital wallet token for a card?
  - id: digitalWalletTokenTransition
    intent: Transition a digital wallet token request
    question: How do I move a digital wallet token request to the next step?
  phrasing_ops: 2
  slug: citi-webhooks-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The WorldLink Cancel FX API from Citi — 1 operation(s) for worldlink cancel fx.
  name: Citi WorldLink Cancel FX API
  phrasing_intents:
  - id: cancelFx
    intent: Cancel a booked FX deal
    question: Can I cancel an FX deal I booked earlier?
  phrasing_ops: 1
  slug: citi-worldlink-cancel-fx-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The WorldLink v2 API from Citi — 3 operation(s) for worldlink v2.
  name: Citi WorldLink v2 API
  phrasing_intents:
  - id: doddFrankRequestUsingPOST
    intent: Get Dodd Frank fees, taxes and delivery dates
    question: How do I get the fees and delivery dates for a cross-border payment under Dodd Frank?
  - id: PaymentStatusInquiries
    intent: Check the status of a cross-border payment
    question: Has my cross-border payment been processed yet?
  - id: PaymentValidation
    intent: Validate a payment before submission
    question: Will my payment be rejected before I submit it?
  phrasing_ops: 3
  slug: citi-worldlink-v2-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The WorldLink v3 API from Citi — 3 operation(s) for worldlink v3.
  name: Citi WorldLink v3 API
  phrasing_intents:
  - id: paymentInitiation
    intent: Initiate a cross-border payment
    question: How do I send a payment in a foreign currency through WorldLink?
  - id: processRateRequest
    intent: Get a foreign exchange rate quote
    question: What is the current exchange rate for a currency pair?
  - id: bookFx
    intent: Book a foreign exchange deal
    question: How do I lock in an FX rate I already received?
  phrasing_ops: 3
  slug: citi-worldlink-v3-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Worldlinkservices API from Citi — 2 operation(s) for worldlinkservices.
  name: Citi Worldlinkservices API
  phrasing_intents:
  - id: bookFx
    intent: Book a foreign exchange deal
    question: How do I book an FX deal once I have a rate quote?
  - id: processRateRequest
    intent: Inquire a foreign exchange rate
    question: What is the current exchange rate for a currency pair?
  phrasing_ops: 2
  slug: citi-worldlinkservices-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Bulk Payments API from Citi — 1 operation(s) for bulk payments.
  name: Citi Bulk Payments API
  phrasing_intents:
  - id: bulkpaymentinitiation
    intent: Initiate a bulk payment of many transfers
    question: How do I send a large number of outgoing payments in one request?
  phrasing_ops: 1
  slug: citi-bulk-payments-api
- baseURL: https://b2b.tts.icgservices.citi.com/citiconnect/openbanking/ukr/accountconsentservices/v1
  baseurl_source: contract
  description: API services to create, retrieve, and delete account information consent.
  name: Citi Consent Management API
  phrasing_intents:
  - id: accountInformationConsent
    intent: Request a consent to read a customer's accounts
    question: How does a TPP ask a customer to share their account balances and transactions?
  - id: accountInformationConsentInquiry
    intent: Check an account information consent
    question: Is a customer's account consent still valid?
  - id: accountInformationConsentDeletion
    intent: Revoke an account information consent
    question: How do I revoke a customer's consent to read their accounts?
  phrasing_ops: 3
  slug: citi-consent-management-api
- baseURL: https://tts.sit.apib2b.citi.com/citiconnect/sit5/receivablesservices
  baseurl_source: contract
  description: The Direct Debits API from Citi — 1 operation(s) for direct debits.
  name: Citi Direct Debits API
  phrasing_intents:
  - id: initiationRequest
    intent: Initiate a direct debit
    question: How do I take a payment from a customer's account?
  - id: inquiryRequest
    intent: Check a direct debit's status
    question: Has my direct debit been paid yet?
  phrasing_ops: 2
  slug: citi-direct-debits-api
- baseURL: https://tts.apib2b.citi.com/citiconnect/prod
  baseurl_source: declared
  description: The Payment Services API from Citi — 5 operation(s) for payment services.
  name: Citi Payment Services API
  phrasing_intents:
  - id: qrCodeCreation
    intent: Create a QR code for a payment
    question: Can I generate a QR code for a client to pay a bill by scanning it?
  - id: dynamicCollectionCreateWithDueDate
    intent: Create a collection with a due date
    question: How do I create a collection that must be paid by a certain date?
  - id: dynamicCollectionUpdateWithDueDate
    intent: Update a collection with a due date
    question: Can I change the due date of a collection I already created?
  - id: dynamicCollectionInquiryWithDueDate
    intent: Get a collection with due date
    question: What are the due date details of a collection I created?
  - id: dynamicCollectionInquiryListWithDueDate
    intent: List collections with due dates
    question: Which of my collections have a due date?
  - id: dynamicCollectionCreation
    intent: Create an immediate collection
    question: How do I create an immediate collection that is paid right away?
  - id: dynamicCollectionInquiry
    intent: Get an immediate collection
    question: What are the details of an immediate collection?
  - id: dynamicCollectionUpdate
    intent: Update an immediate collection
    question: Can I change the amount of an immediate collection?
  phrasing_ops: 9
  slug: citi-payment-services-api
- baseURL: https://$(catalog.host)/selfservices/v3
  baseurl_source: contract
  description: API to validate taxId status
  name: Citi Tax ID validation API
  phrasing_intents:
  - id: validateTaxIdDetails
    intent: Validate a tax ID
    question: Is a given tax ID valid in a country?
  phrasing_ops: 1
  slug: citi-tax-id-validation-api
- baseURL: https://tts.apib2b.citi.com/tts/cards/mobile/v1
  baseurl_source: contract
  description: The Virtual Card API from Citi — 1 operation(s) for virtual card.
  name: Citi Virtual Card API
  phrasing_intents:
  - id: create
    intent: Create a virtual card
    question: How do I issue a new virtual card for a supplier payment?
  - id: modify
    intent: Change a virtual card's details
    question: How do I change the spending controls on a virtual card?
  - id: cancel
    intent: Cancel a virtual card
    question: How do I cancel a virtual card that is no longer needed?
  phrasing_ops: 3
  slug: citi-virtual-card-api
artifact_total: 294
asyncapis:
- description: ''
  name: Citi Webhooks
  slug: citi-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/citi/agentic-access/citi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/citi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/citi/rules/citi-rules.yml
  title: ''
  type: Spectral
  url: rules/citi-rules.yml
- group: design
  href: https://artifacts.apis.io/citi/json-ld/citi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/citi-context.jsonld
- group: design
  href: https://artifacts.apis.io/citi/vocabulary/citi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/citi-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/citi/hosts/citi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/citi-hosts.yml
- group: other
  href: https://artifacts.apis.io/citi/vendors/citi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/citi-vendors.yml
- group: other
  href: https://artifacts.apis.io/citi/capabilities/citi-capability-edges.yml
  title: Citi Business Capability Map
  type: CapabilityMap
  url: capabilities/citi-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/citi/overlays/citi-authentication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/citi-authentication-overlay.yaml
- group: other
  href: https://artifacts.apis.io/citi/overlays/citi-account-reporting-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/citi-account-reporting-overlay.yaml
- group: other
  href: https://artifacts.apis.io/citi/overlays/citi-outgoing-payments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/citi-outgoing-payments-overlay.yaml
- group: other
  href: https://artifacts.apis.io/citi/overlays/citi-accept-payments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/citi-accept-payments-overlay.yaml
- group: other
  href: https://artifacts.apis.io/citi/overlays/citi-commercial-cards-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/citi-commercial-cards-overlay.yaml
- group: other
  href: https://artifacts.apis.io/citi/overlays/citi-fx-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/citi-fx-overlay.yaml
- group: other
  href: https://artifacts.apis.io/citi/overlays/citi-custody-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/citi-custody-overlay.yaml
- group: other
  href: https://artifacts.apis.io/citi/overlays/citi-transfer-agency-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/citi-transfer-agency-overlay.yaml
- group: other
  href: https://artifacts.apis.io/citi/overlays/citi-open-banking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/citi-open-banking-overlay.yaml
- group: other
  href: https://artifacts.apis.io/citi/overlays/citi-trade-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/citi-trade-overlay.yaml
- group: other
  href: https://artifacts.apis.io/citi/overlays/citi-gateway-services-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/citi-gateway-services-overlay.yaml
- group: other
  href: https://artifacts.apis.io/citi/overlays/citi-additional-payment-services-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/citi-additional-payment-services-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.citi.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.citi.com/apis/marketplace
- group: start
  title: ''
  type: Portal
  url: https://partner.citi.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://developer.citi.com/apidocs/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.citi.com/apidocs/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.citi.com/apidocs/authentication/authentication-only-guide
- group: start
  title: ''
  type: SignUp
  url: https://partner.citi.com/user/register
- group: start
  title: ''
  type: Login
  url: https://partner.citi.com/user/login
- group: operate
  title: ''
  type: Support
  url: https://partner.citi.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://partner.citi.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://partner.citi.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.citigroup.com/global/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/citi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/citi
- group: start
  href: https://artifacts.apis.io/citi/sandbox/citi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/citi-sandbox.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.citigroup.com/global/insights/citiconnect-api-portal
- group: auth
  href: https://artifacts.apis.io/citi/authentication/citi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/citi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/citi/scopes/citi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/citi-scopes.yml
- group: design
  href: https://artifacts.apis.io/citi/conventions/citi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/citi-conventions.yml
- group: design
  href: https://artifacts.apis.io/citi/conventions/citi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/citi-conventions.yml
- group: design
  href: https://artifacts.apis.io/citi/conformance/citi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/citi-conformance.yml
- group: auth
  href: https://artifacts.apis.io/citi/conformance/citi-conformance.yml
  title: ''
  type: Compliance
  url: conformance/citi-conformance.yml
- group: design
  href: https://artifacts.apis.io/citi/errors/citi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/citi-problem-types.yml
- group: build
  href: https://artifacts.apis.io/citi/errors/citi-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/citi-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/citi/lifecycle/citi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/citi-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/citi/lifecycle/citi-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/citi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/citi/data-model/citi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/citi-data-model.yml
- group: design
  href: https://artifacts.apis.io/citi/asyncapi/citi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/citi-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/citi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/citi/mcp/citi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/citi-mcp.yml
- group: auth
  href: https://artifacts.apis.io/citi/security/citi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/citi/security/citi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/citi-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.citi.com/reporting-vulnerability
created: '2026-03-21'
description: 'Citi is the consumer and institutional brand of Citigroup, serving over 200 million customers across 160 countries. Citi runs one of the largest published API estates in banking: 118 machine-readable OpenAPI and Swagger contracts covering 297 operations are served from developer.citi.com across payment initiation and status, payment acceptance and collections, account reporting and statements, commercial cards and virtual card accounts, CitiFX Gateway and Instant FX, custody and securities services, funds transfer agency, trade services, open banking and gateway services. The payment estate is ISO 20022 native: pain.001, pacs.008, pacs.009 and camt.056 message types are declared inside the contracts themselves, in matched JSON and XML encodings. Authentication is OAuth 2.0 client-credentials over mutual TLS with message-level PKI signing. A sandbox estate is declared in the contracts; production access is relationship-managed through Citi sales.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/citi.png
json_schemas:
- name: 0687f793-b687-4ac0-9337-e6a0c8445918-json-response-schema
  property_count: 2
  slug: citi-0687f793-b687-4ac0-9337-e6a0c8445918-json-response-schema
- name: 1040640e-125f-41e2-a262-88dea5f338bd-json-response-schema
  property_count: 2
  slug: citi-1040640e-125f-41e2-a262-88dea5f338bd-json-response-schema
- name: 1bcf00be-b782-4f9f-a814-0752b0326ae6-json-response-schema
  property_count: 2
  slug: citi-1bcf00be-b782-4f9f-a814-0752b0326ae6-json-response-schema
- name: 27d18376-6358-40f1-9f63-23a72d40196f-json-response-schema
  property_count: 2
  slug: citi-27d18376-6358-40f1-9f63-23a72d40196f-json-response-schema
- name: 3291fe1b-9d6f-4285-9836-a2c66ac1dbd3-json-response-schema
  property_count: 2
  slug: citi-3291fe1b-9d6f-4285-9836-a2c66ac1dbd3-json-response-schema
- name: 3de83cae-f7b8-4ba6-8f2f-4869ce6284e2-json-response-schema
  property_count: 2
  slug: citi-3de83cae-f7b8-4ba6-8f2f-4869ce6284e2-json-response-schema
- name: 4b1404f9-e30e-434d-aca0-151861edacf1-json-response-schema
  property_count: 2
  slug: citi-4b1404f9-e30e-434d-aca0-151861edacf1-json-response-schema
- name: a5ae4ee1-c9c8-4b1b-9437-8acdc6ac815c-json-response-schema
  property_count: 2
  slug: citi-a5ae4ee1-c9c8-4b1b-9437-8acdc6ac815c-json-response-schema
- name: AccountSummaryInboundRequest
  property_count: 1
  slug: citi-account-summary-inbound-request
- name: AccountsInformation
  property_count: 2
  slug: citi-accounts-information
- name: AckResponsePayload
  property_count: 2
  slug: citi-ack-response-payload
- name: AmendMandateDetails
  property_count: 5
  slug: citi-amend-mandate-details
- name: Authentication-Payer-Request
  property_count: 7
  slug: citi-authentication-payer-request
- name: Authentication Payer Response
  property_count: 7
  slug: citi-authentication-payer-response
- name: Authentication Request
  property_count: 4
  slug: citi-authentication-request
- name: Authentication Response
  property_count: 4
  slug: citi-authentication-response
- name: authorizationRequest
  property_count: 38
  slug: citi-authorization-request
- name: authorizationResponse
  property_count: 1
  slug: citi-authorization-response
- name: BalInquiryRequest
  property_count: 4
  slug: citi-bal-inquiry-request
- name: BalInquiryResponse
  property_count: 6
  slug: citi-bal-inquiry-response
- name: Balance Information
  property_count: 2
  slug: citi-balance-information
- name: BalanceInquiryResponse
  property_count: 1
  slug: citi-balance-inquiry-response
- name: BalanceReportResponse
  property_count: 0
  slug: citi-balance-report-response
- name: BalanceRequest
  property_count: 5
  slug: citi-balance-request
- name: BeneficiaryValidationRequest
  property_count: 5
  slug: citi-beneficiary-validation-request
- name: BeneficiaryValidationResponse
  property_count: 4
  slug: citi-beneficiary-validation-response
- name: bfd3c727-0034-4ac4-9905-b58ca4437cf2-json-response-schema
  property_count: 2
  slug: citi-bfd3c727-0034-4ac4-9905-b58ca4437cf2-json-response-schema
- name: Block And Filters Create Request
  property_count: 5
  slug: citi-blocks-and-filters-create-request
- name: Block and filters response
  property_count: 4
  slug: citi-blocks-and-filters-create-response
- name: Block and Filters response
  property_count: 6
  slug: citi-blocks-and-filters-get-response
- name: Pagination Metadata
  property_count: 4
  slug: citi-blocks-and-filters-pagination-metadata
- name: blocks response
  property_count: 3
  slug: citi-blocks-and-filters-response
- name: Block And Filters Update Request
  property_count: 3
  slug: citi-blocks-and-filters-update-request
- name: CancelVirtualCardRequest
  property_count: 4
  slug: citi-cancel-virtual-card-request
- name: CancelVirtualCardResponse
  property_count: 3
  slug: citi-cancel-virtual-card-response
- name: CardEnrollmentPartialSuccessResponse
  property_count: 4
  slug: citi-card-enrollment-partial-success-response
- name: CardEnrollmentRequest
  property_count: 4
  slug: citi-card-enrollment-request
- name: CardEnrollmentSuccessResponse
  property_count: 4
  slug: citi-card-enrollment-success-response
- name: CardMaintenancePartialSuccessResponse
  property_count: 5
  slug: citi-card-maintenance-partial-success-response
- name: CardMaintenanceRequest
  property_count: 6
  slug: citi-card-maintenance-request
- name: CardMaintenanceSuccessResponse
  property_count: 5
  slug: citi-card-maintenance-success-response
- name: CaseRequest
  property_count: 3
  slug: citi-case-request
- name: CashAccount
  property_count: 10
  slug: citi-cash-account
- name: CertificationRequest
  property_count: 3
  slug: citi-certification-request
- name: Cobrança Recorrente Completa
  property_count: 14
  slug: citi-cob-rcompleta
- name: Cobrança Recorrente Gerada
  property_count: 9
  slug: citi-cob-rgerada
- name: Cobranças recorrentes consultadas
  property_count: 2
  slug: citi-cobs-rconsultadas
- name: CreateVirtualCardRequest
  property_count: 37
  slug: citi-create-virtual-card-request
- name: CreateVirtualCardResponse
  property_count: 39
  slug: citi-create-virtual-card-response
- name: d3723b0b-c5b9-4306-854c-8d1e7bc59ed3-json-response-schema
  property_count: 2
  slug: citi-d3723b0b-c5b9-4306-854c-8d1e7bc59ed3-json-response-schema
- name: Devolução
  property_count: 8
  slug: citi-devolucao
- name: DisputeCaseStatusUpdate
  property_count: 4
  slug: citi-dispute-case-status-update
- name: DocumentReq
  property_count: 1
  slug: citi-document-req
- name: Document
  property_count: 1
  slug: citi-document
- name: EnhancedRequest
  property_count: 3
  slug: citi-enhanced-request
- name: EntityIDRequest
  property_count: 3
  slug: citi-entity-id-request
- name: ExecutionReport_2
  property_count: 8
  slug: citi-execution-report-2
- name: ExecutionReport
  property_count: 8
  slug: citi-execution-report
- name: f733f311-c85c-4b66-a29e-64dec7d84753-json-response-schema
  property_count: 2
  slug: citi-f733f311-c85c-4b66-a29e-64dec7d84753-json-response-schema
- name: febf0553-d455-4849-b6fa-2337b4989b0f-json-response-schema
  property_count: 2
  slug: citi-febf0553-d455-4849-b6fa-2337b4989b0f-json-response-schema
- name: fi_cancellation_request
  property_count: 7
  slug: citi-fi-cancellation-request
- name: fi_reconfirmation_request
  property_count: 5
  slug: citi-fi-reconfirmation-request
- name: FileDownloadResponse
  property_count: 0
  slug: citi-file-download-response
- name: FileUploadResponse
  property_count: 3
  slug: citi-file-upload-response
- name: FinalBeneficiaryValidationResponse
  property_count: 12
  slug: citi-final-beneficiary-validation-response
- name: FinalMessageResponse
  property_count: 5
  slug: citi-final-message-response
- name: Fx-Deal-Inquiry-API-Response
  property_count: 1
  slug: citi-fx-get-deal-operation-response
- name: FxQueryRequest
  property_count: 6
  slug: citi-fx-query-request
- name: FxQueryResponse
  property_count: 9
  slug: citi-fx-query-response
- name: Fx-Rate-Response
  property_count: 5
  slug: citi-fx-rate-response
- name: FXBenchMarkOrder
  property_count: 6
  slug: citi-fxbench-mark-order
- name: FXBenchmarkOrder
  property_count: 6
  slug: citi-fxbenchmark-order
- name: FXQuoteReportResponse
  property_count: 8
  slug: citi-fxquote-report-response
- name: FXQuoteResponse
  property_count: 8
  slug: citi-fxquote-response
- name: GetCertificationResponse
  property_count: 7
  slug: citi-get-certification-response
- name: GetInvestorAccountHoldingsResponse
  property_count: 2
  slug: citi-get-investor-account-holdings-response
- name: GetInvestorsResponse
  property_count: 2
  slug: citi-get-investors-response
- name: GetLinkAccountResponse
  property_count: 0
  slug: citi-get-link-account-response
- name: GetMerchantOnboarding
  property_count: 4
  slug: citi-get-merchant-onboarding
- name: GetPaymentOrderConsent
  property_count: 4
  slug: citi-get-payment-order-consent-dto
- name: GetPaymentResponse
  property_count: 2
  slug: citi-get-payment-response
- name: GetVcaDetailsInboundRequest
  property_count: 6
  slug: citi-get-vca-details-inbound-request
- name: GetVcaDetailsInboundResponse
  property_count: 32
  slug: citi-get-vca-details-inbound-response
- name: GlobalPaymentIdResponse
  property_count: 1
  slug: citi-global-payment-id-response
- name: InitialAcknowledgementResponse
  property_count: 4
  slug: citi-initial-acknowledgement-response
- name: InitialBeneficiaryValidationResponse
  property_count: 7
  slug: citi-initial-beneficiary-validation-response
- name: InitialEligibilityCheckRequest
  property_count: 3
  slug: citi-initial-eligibility-check-request
- name: InitialEligibilityCheckResponse
  property_count: 3
  slug: citi-initial-eligibility-check-response
- name: InitialResponseToRequestForInformation
  property_count: 2
  slug: citi-initial-response-to-request-for-information
- name: InquiryMandateResponse
  property_count: 7
  slug: citi-inquiry-mandate-response
- name: Inquiry-Request
  property_count: 4
  slug: citi-inquiry-request
- name: Inquiry-Response
  property_count: 6
  slug: citi-inquiry-response
- name: LinkAccountRequest
  property_count: 4
  slug: citi-link-account-request
- name: Mandate Cancellation Request
  property_count: 1
  slug: citi-mandate-cancellation-request
- name: MandateClientDetails
  property_count: 5
  slug: citi-mandate-client-details
- name: mandate_full_details
  property_count: 4
  slug: citi-mandate-full-details
- name: MandateInitiationRequest
  property_count: 1
  slug: citi-mandate-initiation-request
- name: mandateInqResponse
  property_count: 2
  slug: citi-mandate-inq-response
- name: Mandate-Inquiry-Response
  property_count: 0
  slug: citi-mandate-inquiry-response
- name: mandate_response
  property_count: 1
  slug: citi-mandate-response
- name: MerchantOnboardingRequest
  property_count: 4
  slug: citi-merchant-onboarding-request
- name: MerchantOnboardingResponse
  property_count: 2
  slug: citi-merchant-onboarding-response
- name: MessageRequest
  property_count: 2
  slug: citi-message-request
- name: ModifyVirtualCardRequest
  property_count: 38
  slug: citi-modify-virtual-card-request
- name: ModifyVirtualCardResponse
  property_count: 37
  slug: citi-modify-virtual-card-response
- name: notificationRequest
  property_count: 42
  slug: citi-notification-request
- name: oAuthTokenRequest
  property_count: 5
  slug: citi-o-auth-token-2
- name: oAuthTokenRequest
  property_count: 5
  slug: citi-o-auth-token
- name: Pagination Metadata
  property_count: 4
  slug: citi-pagination-metadata
- name: Payer-ID-Maintenance-Request
  property_count: 6
  slug: citi-payer-id-maintenance-request
- name: Payer-ID-Reservation-Request
  property_count: 3
  slug: citi-payer-id-reservation-request
- name: Payer-ID-Update-Accounts-Request
  property_count: 2
  slug: citi-payer-id-update-accounts-request
- name: Payer-ID-Update-Assignee-Request
  property_count: 5
  slug: citi-payer-id-update-assignee-request
- name: PaymentInitiationRequest
  property_count: 8
  slug: citi-payment-initiation-request
- name: Payment Initial Refund Notification
  property_count: 4
  slug: citi-payment-l0-refund-notification
- name: Payment Notification
  property_count: 8
  slug: citi-payment-notification
- name: GetPaymentOrderConsent
  property_count: 4
  slug: citi-payment-order-consent-dto
- name: PaymentOrderConsentRequest
  property_count: 3
  slug: citi-payment-order-consent-request-dto
- name: PaymentPostRequest
  property_count: 3
  slug: citi-payment-post-request
- name: PaymentRefundNotification
  property_count: 10
  slug: citi-payment-refund-notification
- name: PaymentRequest
  property_count: 5
  slug: citi-payment-request
- name: PaymentResponse
  property_count: 5
  slug: citi-payment-response
- name: Payments
  property_count: 13
  slug: citi-payments
- name: ProofOfPaymentResponse
  property_count: 1
  slug: citi-proof-of-payment-response
- name: ProxyLookupRequest
  property_count: 4
  slug: citi-proxy-lookup-request
- name: ProxyLookupSuccessResponse
  property_count: 3
  slug: citi-proxy-lookup-success-response
- name: publicKey
  property_count: 1
  slug: citi-public-key
- name: Recorrência Completa
  property_count: 14
  slug: citi-rec-completa
- name: Recorrência Gerada
  property_count: 10
  slug: citi-rec-gerada
- name: RecallMandate
  property_count: 2
  slug: citi-recall-mandate
- name: Recorrencias consultadas
  property_count: 2
  slug: citi-recs-consultadas
- name: Refund update request
  property_count: 3
  slug: citi-refund-update-request
- name: Refunds
  property_count: 12
  slug: citi-refunds-initiation
- name: Refunds-Request
  property_count: 4
  slug: citi-refunds-request
- name: Refunds-Response
  property_count: 0
  slug: citi-refunds-response
- name: Refunds
  property_count: 5
  slug: citi-refunds
- name: Request-For-Information
  property_count: 4
  slug: citi-request-for-information
- name: Request
  property_count: 2
  slug: citi-request
- name: oAuthTokenResponse
  property_count: 1
  slug: citi-response-2
- name: Response
  property_count: 4
  slug: citi-response
- name: Response-To-Request-For-Information
  property_count: 2
  slug: citi-response-to-request-for-information
- name: RfiQueryResponse
  property_count: 0
  slug: citi-rfi-query-response
- name: RfiSaveRequest
  property_count: 2
  slug: citi-rfi-save-request
- name: RfiSaveResponse
  property_count: 3
  slug: citi-rfi-save-response
- name: RfiSubmitRequest
  property_count: 1
  slug: citi-rfi-submit-request
- name: RfiSubmitResponse
  property_count: 1
  slug: citi-rfi-submit-response
- name: SendPassCodeMarqetaRequest
  property_count: 4
  slug: citi-send-pass-code-marqeta-request
- name: Create Session Request
  property_count: 2
  slug: citi-session-create-request
- name: Create Session Response
  property_count: 3
  slug: citi-session-create-response
- name: Create Status Response
  property_count: 5
  slug: citi-session-status-response
- name: Update Request
  property_count: 3
  slug: citi-session-update-request
- name: Update Status Response
  property_count: 5
  slug: citi-session-update-response
- name: Solicitação de Recorrência Completa
  property_count: 7
  slug: citi-solic-rec-completa
- name: StatementInitiationRequest
  property_count: 7
  slug: citi-statement-initiation-request
- name: StatementRequest
  property_count: 7
  slug: citi-statement-request
- name: StatementResponse
  property_count: 2
  slug: citi-statement-response
- name: StatementTransactionsInboundRequest
  property_count: 5
  slug: citi-statement-transactions-inbound-request
- name: SubscriptionReqType
  property_count: 7
  slug: citi-subscription-req-type
- name: SubscriptionResponse
  property_count: 1
  slug: citi-subscription-response
- name: successResponsePayload
  property_count: 1
  slug: citi-success-response-payload
- name: SyncResponse
  property_count: 1
  slug: citi-sync-response
- name: oAuthTokenResponse
  property_count: 4
  slug: citi-token-2
- name: TokenActivationRequest
  property_count: 5
  slug: citi-token-activation-request
- name: TokenActivationResponse
  property_count: 7
  slug: citi-token-activation-response
- name: oAuthTokenResponse
  property_count: 4
  slug: citi-token
- name: Transaction Information
  property_count: 2
  slug: citi-transaction-information
- name: TransactionReportResponse
  property_count: 0
  slug: citi-transaction-report-response
- name: TransactionRequest
  property_count: 7
  slug: citi-transaction-request
- name: TransactionResponse
  property_count: 5
  slug: citi-transaction-response
- name: UnbilledTransactionsInboundRequest
  property_count: 3
  slug: citi-unbilled-transactions-inbound-request
- name: UnbilledTransactionsInboundResponse
  property_count: 5
  slug: citi-unbilled-transactions-inbound-response
- name: UpdateMandateDetails
  property_count: 3
  slug: citi-update-mandate-details
- name: Webhook
  property_count: 1
  slug: citi-webhook
jsonld:
- class_count: 120
  name: Citi Context
  property_count: 424
  slug: citi-context
layout: provider
mcp_servers:
- description: ''
  name: Citi MCP Server
  slug: citi-mcp-yml
modified: '2026-09-05'
name: Citi
nav: Providers
network: true
overview: 'Citi publishes 117 API contracts, indexed on the [APIs.io](https://apis.io/) network as 104 APIs, including Account Notification API, Accounts API, Addonservices API, and 101 more. Tagged areas include Banking, Financial Services, Open Banking, Payments, and Treasury.


  The Citi catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Citi''s developer surface includes developer portal, documentation, API reference, getting-started guide, signup flow, support, engineering blog, and 45 more developer resources.'
plans:
- name: Citi Plans Pricing
  plan_count: 0
  slug: citi-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Citi Rate Limits
  slug: citi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Citi API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 7
  slug: citi-rules
scopes:
- name: Citi Scopes
  scope_count: 24
  slug: citi-scopes
  summary_line: 24 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.66
      facet: regulatory
      mean: 20.4
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 52.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.88
  coverage:
    artifact_dirs: 36
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 75.8
    developer_ergonomics: 64.5
    discoverability: 71.4
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 93.3
      derived: 0
      marker_coverage: 0.0
      total: 107
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/citi/citi-2026-06-20T174409.png
security:
- kind: authentication
  name: Citi Authentication
  slug: citi-authentication
  summary_line: apiKey/http/oauth2/unknown · 10 schemes
- kind: domain-security
  name: Citi Domain Security
  slug: citi-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Citi Vulnerability Disclosure
  slug: citi-vulnerability-disclosure
  summary_line: Bugcrowd
skill_count: 6
skills:
- name: citi-account-reporting
  slug: citi-account-reporting
  url: https://artifacts.apis.io/citi/skills/citi-account-reporting.md
- name: citi-authenticate
  slug: citi-authenticate
  url: https://artifacts.apis.io/citi/skills/citi-authenticate.md
- name: citi-initiate-and-track-payment
  slug: citi-initiate-and-track-payment
  url: https://artifacts.apis.io/citi/skills/citi-initiate-and-track-payment.md
- name: citi-onboard-a-merchant
  slug: citi-onboard-a-merchant
  url: https://artifacts.apis.io/citi/skills/citi-onboard-a-merchant.md
- name: citi-reverse-a-payment
  slug: citi-reverse-a-payment
  url: https://artifacts.apis.io/citi/skills/citi-reverse-a-payment.md
- name: citi-virtual-card-lifecycle
  slug: citi-virtual-card-lifecycle
  url: https://artifacts.apis.io/citi/skills/citi-virtual-card-lifecycle.md
slug: citi
tags:
- Banking
- Financial Services
- Open Banking
- Payments
- Treasury
- ISO 20022
- Commercial Cards
- Foreign Exchange
- Custody
- Trade Finance
- Corporate Banking
- API Gateway
website: https://www.citi.com
---
