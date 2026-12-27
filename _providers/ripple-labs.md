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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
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
  score: 52.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 96
  human_in_the_loop: 0
  name: Ripple Labs Agentic Access
  operation_count: 201
  slug: ripple-labs-agentic-access
  summary_line: 201 operations · 96 acting
api_count: 5
apis:
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage addresses
  name: Ripple Labs Addresses API
  phrasing_intents:
  - id: CounterpartyService_ListGlobalAddresses
    intent: List all addresses in the organization
    question: Which addresses does my organization hold across all counterparties?
  - id: CounterpartyService_ListGlobalAddresses2
    intent: List organization addresses with a POST body
    question: Is there a POST version of the organization address list that takes a search term in the body?
  - id: CounterpartyService_ListAddresses
    intent: List addresses of a counterparty
    question: Which addresses are on file for a counterparty?
  - id: CounterpartyService_CreateAddress
    intent: Create an address for a counterparty
    question: How do I add a new address for a counterparty?
  - id: CounterpartyService_GetAddress
    intent: Get one address of a counterparty
    question: What are the details of a single address held by a counterparty?
  - id: CounterpartyService_DeleteAddress
    intent: Delete an address from a counterparty
    question: How do I remove an address from a counterparty?
  - id: CounterpartyService_ListAddresses2
    intent: List a counterparty's addresses with a POST body
    question: Is there a POST version of the counterparty address list that takes a body filter?
  phrasing_ops: 7
  slug: ripple-labs-addresses-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage credentials
  name: Ripple Labs API Credentials API
  phrasing_intents:
  - id: CredentialService_ExchangeCredential
    intent: Exchange client credentials for an access token
    question: How do I get an access token for the Palisade API using my client ID and secret?
  phrasing_ops: 1
  slug: ripple-labs-api-credentials-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: 'Use these operations to audit your accounts. | Operation | Method | Description | | -- | -- | -- | | [Get audits](/products/payments-odl/api-docs/ripplenet/reference/openapi/auditing/getaudits) | GET '
  name: Ripple Labs Auditing API
  phrasing_intents:
  - id: getAudits
    intent: Get the RippleNet audit trail
    question: Who changed accounts, fees or rates on my RippleNet instance?
  - id: getEventTrailForPayment
    intent: Get a payment's state change trail
    question: How did a specific payment move through RippleNet?
  phrasing_ops: 2
  slug: ripple-labs-auditing-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use this API operation to manage your authentication tokens. | Operation | Method | Description | | --------- | ------ | ----------- | | [Obtain an access token](#operation/getAccessToken) | POST | Re
  name: Ripple Labs Authentication API
  phrasing_intents:
  - id: getAccessToken
    intent: Get a bearer access token
    question: How do I get a bearer token for the Ripple Mint API?
  phrasing_ops: 1
  slug: ripple-labs-authentication-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to view balances and statements for a ledger. | Operation | Method | Description | | -- | -- | -- | | [Get balances](/products/payments-odl/api-docs/ripplenet/reference/openapi/ba
  name: Ripple Labs Balances and statements API
  phrasing_intents:
  - id: getBalances
    intent: Get balances for local and remote accounts
    question: What are the balances of my RippleNet address across local and remote accounts?
  - id: getLedgerBalances
    intent: Get ledger balances for a RippleNet address
    question: What does my RippleNet ledger show as my balance?
  - id: getStatement
    intent: Get a statement for a RippleNet account
    question: How do I pull a statement of payments and transfers for a RippleNet account?
  - id: getStatementByExternalAccountId
    intent: Get a statement for an external account ID
    question: Can I get a statement for an account using its external account ID?
  - id: getLedgerAccountStatement
    intent: Get a statement for a Ledger account (deprecated)
    question: How do I get a statement for a Ledger account using the deprecated Ledger account statement call?
  phrasing_ops: 5
  slug: ripple-labs-balances-and-statements-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to view balances
  name: Ripple Labs Balances API
  phrasing_intents:
  - id: BalanceService_GetOrgBalances
    intent: Get my organization's balances
    question: What balances does my organization hold across all vaults?
  - id: BalanceService_GetVaultBalances
    intent: Get a vault's balances
    question: What balances are in one vault?
  - id: BalanceService_GetWalletBalances
    intent: Get a wallet's balances
    question: What balances does a specific wallet hold?
  - id: BalanceService_SyncWalletBalances
    intent: Refresh a wallet's balances
    question: How do I refresh the balances of a wallet?
  phrasing_ops: 4
  slug: ripple-labs-balances-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to perform beneficiary confirmations. | Operation | Method | Description | | -- | -- | -- | | [Get account lookup by status](/products/payments-odl/api-docs/ripplenet/reference/op
  name: Ripple Labs Beneficiary confirmation API
  phrasing_intents:
  - id: getAccountLookupByStatus
    intent: List beneficiary account lookups
    question: Which beneficiary account lookups are still pending?
  - id: initiateAccountLookup
    intent: Look up a beneficiary's account details
    question: How do I check a beneficiary's account details before sending a payment?
  - id: completeAccountLookup
    intent: Submit a beneficiary account lookup result
    question: How do I confirm a beneficiary's account details after the lookup?
  - id: getAccountLookupById
    intent: Get a beneficiary account lookup
    question: What details were returned for a specific beneficiary account lookup?
  phrasing_ops: 4
  slug: ripple-labs-beneficiary-confirmation-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage counterparties
  name: Ripple Labs Counterparties API
  phrasing_intents:
  - id: CounterpartyService_ListCounterparties
    intent: List counterparties
    question: Which counterparties are set up in Palisade?
  - id: CounterpartyService_CreateCounterparty
    intent: Create a counterparty
    question: How do I add a new counterparty?
  - id: CounterpartyService_GetCounterparty
    intent: Get a counterparty
    question: What details are stored for one counterparty?
  - id: CounterpartyService_DeleteCounterparty
    intent: Delete a counterparty
    question: How do I remove a counterparty?
  - id: CounterpartyService_UpdateCounterparty
    intent: Update a counterparty
    question: Can I rename an existing counterparty?
  - id: CounterpartyService_ListCounterparties2
    intent: Search counterparties with a POST body
    question: Is there a POST search for counterparties?
  phrasing_ops: 6
  slug: ripple-labs-counterparties-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to view RippleNet Server health. | Operation | Method | Description | | -- | -- | -- | | [Check health](/products/payments-odl/api-docs/ripplenet/reference/openapi/diagnostics/che
  name: Ripple Labs Diagnostics API
  phrasing_intents:
  - id: checkHealth
    intent: Check the xCurrent server health
    question: Is my xCurrent server up?
  - id: checkHeartbeat
    intent: Check peer heartbeat status
    question: Are my xCurrent peers still connected?
  phrasing_ops: 2
  slug: ripple-labs-diagnostics-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to manage exchange transfers. | Operation | Method | Description | | -- | -- | -- | | [Get exchange transfers](/products/payments-odl/api-docs/ripplenet/reference/openapi/exchange
  name: Ripple Labs Exchange transfers API
  phrasing_intents:
  - id: getExchangeTransfers
    intent: List exchange transfers
    question: Which exchange transfers have I made?
  - id: executeExchangeTransfer
    intent: Move funds between accounts with an exchange transfer
    question: How do I move USD from one account to another account in EUR?
  - id: getExchangeTransferQuote
    intent: Get a quote for an exchange transfer
    question: What will an exchange transfer cost me before I send it?
  - id: completeExchangeTransfer
    intent: Mark an exchange transfer as completed
    question: How do I confirm an exchange transfer was made on both ledgers?
  - id: getExchangeTransferById
    intent: Get an exchange transfer
    question: What is the status of a specific exchange transfer?
  phrasing_ops: 5
  slug: ripple-labs-exchange-transfers-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to configure fees. | Operation | Method | Description | | -- | -- | -- | | [Get fees](/products/payments-odl/api-docs/ripplenet/reference/openapi/fees/getfees) | GET | List all fe
  name: Ripple Labs Fees API
  phrasing_intents:
  - id: getFees
    intent: List network fees
    question: Which fees are configured on my RippleNet instance?
  - id: createFee
    intent: Create a fee
    question: How do I charge a fee for a specific payment type?
  - id: getFeeById
    intent: Get a fee by ID
    question: What are the details of a specific fee?
  - id: updateFee
    intent: Update a fee
    question: How do I change an existing fee?
  - id: deleteFee
    intent: Delete a fee
    question: How do I remove a fee from my issuer configuration?
  phrasing_ops: 5
  slug: ripple-labs-fees-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to retrieve liquidations from the Smart Liquidation service. | Operation | Method | Description | | -- | -- | -- | | [Get liquidations](#operation/getLiquidations) | GET | List al
  name: Ripple Labs Liquidations API
  phrasing_intents:
  - id: getLiquidations
    intent: List XRP liquidations over a date range
    question: Which XRP liquidations happened between two dates?
  - id: getLiquidationById
    intent: Get one XRP liquidation
    question: What is the status of a specific XRP liquidation?
  - id: getLiquidationsByRipplenetPaymentId
    intent: List XRP liquidations for a payment
    question: Which liquidations were part of a particular RippleNet payment?
  phrasing_ops: 3
  slug: ripple-labs-liquidations-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these API operations to obtain details about market-capitalization supply for a stablecoin currency. | Operation | Method | Description | | --------- | ------ | ----------- | | [Get total supply](
  name: Ripple Labs Market Cap API
  phrasing_intents:
  - id: getMarketCapTotal
    intent: Get total RLUSD supply
    question: How many RLUSD tokens have been issued in total?
  - id: getMarketCapTotalAmount
    intent: Get total RLUSD supply as a number
    question: What is the total number of RLUSD tokens issued?
  - id: getMarketCapCirculating
    intent: Get circulating RLUSD supply
    question: How much RLUSD is actually in circulation?
  - id: getMarketCapCirculatingAmount
    intent: Get circulating RLUSD supply as a number
    question: What is the circulating RLUSD amount?
  phrasing_ops: 4
  slug: ripple-labs-market-cap-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: ''
  name: Ripple Labs Non-orchestration payments API
  phrasing_intents:
  - id: getPayments
    intent: List payments
    question: Which payments were sent or received by a particular account?
  - id: getPaymentByPaymentId
    intent: Get a payment
    question: What is the status and details of one payment?
  - id: lockPayment
    intent: Lock a payment
    question: How do I lock a payment so all institutions commit to it?
  - id: rejectLockPayment
    intent: Reject a payment lock
    question: How do I stop a payment from being locked?
  - id: retryAcceptPayment
    intent: Retry a payment after a lock was rejected
    question: How do I fix a payment that was rejected and send it back to accepted?
  - id: failPayment
    intent: Fail a payment
    question: How do I permanently stop a payment that is no longer valid?
  - id: settlePayment
    intent: Settle a locked payment
    question: How do I execute a payment that is fully locked?
  - id: finalizePayment
    intent: Log a sub-state while a payment is executed
    question: How do I record what is happening to a payment while it is executed?
  phrasing_ops: 16
  slug: ripple-labs-non-orchestration-payments-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: ''
  name: Ripple Labs Orchestration payments API
  phrasing_intents:
  - id: createOrchestrationPayment
    intent: Create an orchestration payment
    question: How do I send money over RippleNet with an orchestration template?
  - id: getOrchestrationPayments
    intent: List orchestration payments
    question: Which orchestration payments have been sent or received?
  - id: getOrchestrationPayment
    intent: Get an orchestration payment
    question: What is the status of a specific orchestration payment?
  - id: returnOrchestrationPayment
    intent: Return an orchestration payment
    question: How do I return money that was sent over RippleNet?
  - id: acceptOrchestrationPayment
    intent: Accept an orchestration payment quote
    question: How do I accept a quote and turn it into an orchestration payment?
  - id: reverseOrchestrationPayment
    intent: Reverse an orchestration payment
    question: How do I reverse a payment that was already sent?
  - id: getOrchestrationPaymentNotifications
    intent: List orchestration payment notifications
    question: Which orchestration payment notifications have been sent?
  - id: getOrchestrationPaymentNotificationsByUniqueReferenceNumber
    intent: Get orchestration notifications for a payment
    question: What notifications have been sent for a particular orchestration payment?
  phrasing_ops: 12
  slug: ripple-labs-orchestration-payments-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to manage payment expirations. | Operation | Method | Description | | -- | -- | -- | | [Get payment expiry by ID](/products/payments-odl/api-docs/ripplenet/reference/openapi/payme
  name: Ripple Labs Payment expiration API
  phrasing_intents:
  - id: getPaymentExpiryById
    intent: Get a payment expiry's TTL
    question: How long does a payment expiry stay valid before it expires?
  - id: updatePaymentExpiry
    intent: Change a payment expiry's TTL
    question: Can I shorten or extend how long a payment expiry stays valid?
  - id: deletePaymentExpiry
    intent: Delete a payment expiry
    question: How do I remove a payment expiry that is no longer needed?
  - id: getPaymentExpiries
    intent: List payment expiries
    question: Which payment expiries are configured on my instance?
  - id: createPaymentExpiry
    intent: Create a payment expiry
    question: How do I set a payment expiry for a currency between two partners?
  phrasing_ops: 5
  slug: ripple-labs-payment-expiration-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Payout Method operations let receivers create and manage payout methods. Senders can generate quotes based on these receiver payout methods. | Operation | Method | Description | | -- | -- | -- | | [Cr
  name: Ripple Labs Payout method API
  phrasing_intents:
  - id: createPayoutMethod
    intent: Create a payout method
    question: How do I add a new payout method for my receiving partner?
  - id: getPayoutMethods
    intent: List payout methods
    question: Which payout methods has my receiving partner created?
  - id: getPayoutMethodById
    intent: Get a payout method
    question: What are the details of one payout method?
  - id: updatePayoutMethod
    intent: Update a payout method
    question: How do I change an existing payout method?
  - id: deletePayoutMethod
    intent: Delete a payout method
    question: How do I remove a payout method?
  - id: getAllCategories
    intent: List payout method categories
    question: What categories can payout methods be grouped into?
  phrasing_ops: 6
  slug: ripple-labs-payout-method-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to configure your RippleNet platform accounts. | Operation | Method | Description | | -- | -- | -- | | [Create platform](/products/payments-odl/api-docs/ripplenet/reference/openap
  name: Ripple Labs Platform accounts API
  phrasing_intents:
  - id: createPlatform
    intent: Create a RippleNet platform
    question: How do I register a bank or exchange as a RippleNet platform?
  - id: getAllPlatforms
    intent: List RippleNet platforms
    question: Which RippleNet platforms are active?
  - id: getPlatformByPlatformId
    intent: Get a RippleNet platform
    question: What type and institution does a RippleNet platform represent?
  - id: updatePlatform
    intent: Update a RippleNet platform
    question: Can I change the type or institution of an existing RippleNet platform?
  - id: deletePlatformByPlatformId
    intent: Delete a RippleNet platform
    question: How do I remove a RippleNet platform?
  - id: createPlatformAccount
    intent: Create a RippleNet platform account
    question: How do I register a real-world account as a RippleNet platform account?
  - id: getPlatformAccounts
    intent: List RippleNet platform accounts
    question: Which RippleNet platform accounts exist?
  - id: getPlatformAccountByPlatformAccountId
    intent: Get a RippleNet platform account
    question: What currency and external account does a RippleNet platform account hold?
  phrasing_ops: 12
  slug: ripple-labs-platform-accounts-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage connections policies
  name: Ripple Labs Policies API
  phrasing_intents:
  - id: PolicyService_ListGlobalWalletLimits
    intent: List organization wallet limits (GET)
    question: What daily or monthly limits are set across my whole organization?
  - id: PolicyService_ListGlobalWalletLimits2
    intent: List organization wallet limits (POST)
    question: Is there a POST version of the organization wallet limits list?
  - id: PolicyService_ListWalletLimits
    intent: List a wallet's limits (GET)
    question: What limits apply to a specific wallet in a vault?
  - id: PolicyService_CreateWalletLimit
    intent: Create a wallet limit
    question: How do I cap how much of an asset a wallet can hold?
  - id: PolicyService_GetWalletLimit
    intent: Get a wallet limit
    question: What are the details of one wallet limit?
  - id: PolicyService_DeleteWalletLimit
    intent: Delete a wallet limit
    question: How do I remove a limit from a wallet?
  - id: PolicyService_ListWalletLimits2
    intent: List a wallet's limits (POST)
    question: Is there a POST search for a wallet's limits?
  phrasing_ops: 7
  slug: ripple-labs-policies-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to configure your RippleNet pool accounts. | Operation | Method | Description | | -- | -- | -- | | [Get all pool accounts](/products/payments-odl/api-docs/ripplenet/reference/open
  name: Ripple Labs Pool accounts API
  phrasing_intents:
  - id: getAllPoolAccounts
    intent: List pool accounts on a node
    question: Which pool accounts are configured on my RippleNet node?
  - id: getPoolAccountByPoolAccountId
    intent: Get a pool account
    question: How do I look up one pool account by its ID?
  phrasing_ops: 2
  slug: ripple-labs-pool-accounts-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to manage quote expirations. | Operation | Method | Description | | -- | -- | -- | | [List quote expiries](/products/payments-odl/api-docs/ripplenet/reference/openapi/quote-expira
  name: Ripple Labs Quote expiration API
  phrasing_intents:
  - id: getQuoteExpiries
    intent: List configured quote expiries
    question: What quote expiry times are configured for my RippleNet payments?
  - id: createQuoteExpiry
    intent: Set a quote expiration window
    question: How long can a quote stay open before it expires?
  - id: getQuoteExpiryById
    intent: Get one quote expiry's time to live
    question: How long does a specific quote expiry last?
  - id: updateQuoteExpiry
    intent: Change a quote expiry's time to live
    question: Can I extend how long a quote stays open?
  phrasing_ops: 4
  slug: ripple-labs-quote-expiration-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to manage your quotes. | Operation | Method | Description | | -- | -- | -- | | [Accept quote](/products/payments-odl/api-docs/ripplenet/reference/openapi/quotes/acceptquote) | POS
  name: Ripple Labs Quotes API
  phrasing_intents:
  - id: acceptQuote
    intent: Accept a payment quote
    question: How do I start a payment using a quote I received?
  - id: getQuotes
    intent: List payment quotes
    question: Which payment quotes have I received?
  - id: getQuoteByQuoteId
    intent: Get a payment quote
    question: What are the details of one quote?
  - id: createQuoteCollection
    intent: Get quotes for a proposed payment
    question: How much will a payment cost me in a given currency?
  - id: getQuoteCollectionById
    intent: Get a quote collection
    question: What quotes were returned for a proposed payment?
  phrasing_ops: 5
  slug: ripple-labs-quotes-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: 'Use these operations to manage your rates. | Operation | Method | Description | | -- | -- | -- | | [Get rates](/products/payments-odl/api-docs/ripplenet/reference/openapi/rates/getrates) | GET | Gets '
  name: Ripple Labs Rates API
  phrasing_intents:
  - id: getRates
    intent: List configured exchange rates
    question: What exchange rates are configured for my RippleNet instance?
  - id: createRate
    intent: Create an exchange rate
    question: How do I set a custom exchange rate for a currency pair?
  - id: getRateById
    intent: Get an exchange rate by ID
    question: What are the details of one configured exchange rate?
  - id: updateRate
    intent: Update an exchange rate
    question: How do I change an existing exchange rate?
  - id: deleteRate
    intent: Delete an exchange rate
    question: How do I remove a configured exchange rate?
  phrasing_ops: 5
  slug: ripple-labs-rates-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: The Report Service API provides `PAYMENT_OPS`, `RECON`, and `FAILURE_CONVERSION_SSA` reports in either CSV or JSON format.
  name: Ripple Labs Reports API
  phrasing_intents:
  - id: getReports
    intent: List ODL transaction reports
    question: Which On-Demand Liquidity reports are available to download?
  - id: postReport
    intent: Request a custom ODL transaction report
    question: How do I get a CSV of my ODL payments for a date range?
  - id: getReport
    intent: Get a report's download link
    question: Where do I get the download link for a report I requested?
  - id: deleteReport
    intent: Delete an ODL transaction report
    question: Can I delete a report I no longer need?
  - id: getReportDownload
    intent: Download an ODL transaction report
    question: How do I download the transaction data from a report?
  phrasing_ops: 5
  slug: ripple-labs-reports-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to interact with your payment requests. | Operation | Method | Description | | -- | -- | -- | | [Get requests for payment](/products/payments-odl/api-docs/ripplenet/reference/open
  name: Ripple Labs Request for payment API
  phrasing_intents:
  - id: getRequestsForPayment
    intent: List requests for payment
    question: Which requests for payment have I sent or received?
  - id: sendRequestForPayment
    intent: Send a request for payment
    question: How do I ask someone to pay me in RippleNet?
  - id: getRequestForPaymentById
    intent: Get a request for payment
    question: What are the details of one request for payment?
  - id: acceptRequestForPayment
    intent: Accept a request for payment
    question: How do I accept a request for payment I received?
  - id: failRequestForPayment
    intent: Fail a request for payment
    question: How do I reject a request for payment?
  phrasing_ops: 5
  slug: ripple-labs-request-for-payment-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage sweep configurations
  name: Ripple Labs Sweep Configurations API
  phrasing_intents:
  - id: SweepService_TriggerSweepConfiguration
    intent: Run a sweep configuration now
    question: How do I run a sweep configuration on demand instead of waiting for its schedule?
  phrasing_ops: 1
  slug: ripple-labs-sweep-configurations-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage organization tags
  name: Ripple Labs Tags API
  phrasing_intents:
  - id: VaultService_ListGlobalTags
    intent: List all organization tags
    question: What tags are defined for my organization?
  phrasing_ops: 1
  slug: ripple-labs-tags-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage transactions
  name: Ripple Labs Transactions API
  phrasing_intents:
  - id: TransactionsService_ListTransactions
    intent: List organization transactions
    question: Which transactions has my organization made?
  - id: TransactionsService_EstimateTransferFee
    intent: Estimate a transfer's fee
    question: How much will a transfer cost before I send it?
  - id: TransactionsService_ListTransactions2
    intent: Search organization transactions with a JSON filter
    question: Can I send a complex filter object in a request body to query my organization's transactions?
  - id: TransactionsService_ListWalletTransactions
    intent: List a wallet's transactions
    question: What transactions have been made from one of my vault wallets?
  - id: TransactionsService_RawTransaction
    intent: Create a raw transaction
    question: How do I send a transaction that is already encoded in RLP or binary?
  - id: TransactionsService_SignPlaintext
    intent: Sign a plaintext message
    question: Can I sign a message without sending any tokens?
  - id: TransactionsService_TransferTransaction
    intent: Transfer tokens from a wallet
    question: How do I send tokens from one of my vault wallets?
  - id: TransactionsService_GetTransaction
    intent: Get a transaction
    question: What is the status and hash of a specific transaction?
  phrasing_ops: 14
  slug: ripple-labs-transactions-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: The Transactions - Sweep API from Ripple Labs — 2 operation(s) for transactions - sweep.
  name: Ripple Labs Transactions - Sweep API
  phrasing_intents:
  - id: TransactionsService_ListSweepInstanceTransactions
    intent: List transactions in a sweep
    question: Which transactions were processed in a sweep?
  - id: TransactionsService_ListSweepInstanceTransactions2
    intent: List sweep transactions with a request body
    question: Can I list a sweep's transactions by posting a pagination object?
  phrasing_ops: 2
  slug: ripple-labs-transactions-sweep-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage XRP specific transactions
  name: Ripple Labs Transactions - XRP API
  phrasing_intents:
  - id: TransactionsService_SubmitAccountSet
    intent: Set an account's flags, domain or message key
    question: How do I set the domain or message key on an XRP account?
  - id: TransactionsService_SubmitAMMCreate
    intent: Create an XRP AMM pool
    question: How do I create an automated market maker pool on XRP?
  - id: TransactionsService_SubmitAMMDeposit
    intent: Deposit into an XRP AMM pool
    question: How do I add liquidity to an XRP AMM pool?
  - id: TransactionsService_SubmitAMMWithdraw
    intent: Withdraw from an XRP AMM pool
    question: How do I remove liquidity from an XRP AMM pool?
  - id: TransactionsService_SubmitClawback
    intent: Recover issued tokens from an account
    question: How do I claw back tokens I issued to a user?
  - id: TransactionsService_SubmitOfferCancel
    intent: Cancel an XRP offer
    question: How do I cancel an offer I posted on XRP?
  - id: TransactionsService_SubmitOfferCreate
    intent: Place an XRP offer
    question: How do I buy or sell XRP at a set price on the XRP ledger?
  - id: TransactionsService_SubmitSignerListSet
    intent: Set an account's signer list
    question: How do I change the signers on an XRP account?
  phrasing_ops: 9
  slug: ripple-labs-transactions-xrp-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Use these operations to manage your transfers. | Operation | Method | Description | | -- | -- | -- | | [Get transfers](/products/payments-odl/api-docs/ripplenet/reference/openapi/transfers/gettransfer
  name: Ripple Labs Transfers API
  phrasing_intents:
  - id: getTransfers
    intent: List RippleNet transfers
    question: Which RippleNet transfers have a given label?
  - id: getTransferEstimate
    intent: Estimate the fee to send a transfer
    question: How much would it cost to send funds from my exchange to a bank account?
  - id: getTransferById
    intent: Get a transfer by ID
    question: What are the details of one transfer?
  - id: executeTransfer
    intent: Transfer funds between RippleNet accounts
    question: How do I move funds from one RippleNet account to another?
  - id: completeTransfer
    intent: Mark a transfer as completed
    question: How do I mark a transfer as completed once it's done on the ledger?
  - id: addTransferLabels
    intent: Add labels to a transfer
    question: How do I tag a transfer with a label?
  - id: deleteTransferLabels
    intent: Remove labels from a transfer
    question: How do I remove a label from a transfer?
  phrasing_ops: 7
  slug: ripple-labs-transfers-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage vault tags
  name: Ripple Labs Vault Tags API
  phrasing_intents:
  - id: VaultService_ListGlobalVaultTags
    intent: List all vault tags in the org
    question: What tags are defined across the whole organization?
  - id: VaultService_ListVaultTags
    intent: List tags on a vault
    question: Which tags are applied to a specific vault?
  - id: VaultService_DeleteVaultTag
    intent: Remove a tag from a vault
    question: How do I untag a vault?
  - id: VaultService_AddVaultTag
    intent: Add a tag to a vault
    question: How do I tag a vault with a new label?
  phrasing_ops: 4
  slug: ripple-labs-vault-tags-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage vaults
  name: Ripple Labs Vaults API
  phrasing_intents:
  - id: VaultService_ListVaults
    intent: List vaults with GET
    question: Which vaults exist in my organization?
  - id: VaultService_CreateVault
    intent: Create a vault
    question: How do I create a new vault to store secrets?
  - id: VaultService_GetVault
    intent: Get a vault
    question: What are the details of one vault?
  - id: VaultService_UpdateVault
    intent: Update a vault's name and description
    question: How do I rename an existing vault?
  - id: VaultService_ListVaults2
    intent: List vaults with the POST list
    question: Is there a POST search for vaults that takes a filter body?
  phrasing_ops: 5
  slug: ripple-labs-vaults-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage wallet tags
  name: Ripple Labs Wallet Tags API
  phrasing_intents:
  - id: VaultService_ListWalletTagsInVault
    intent: List all tags across a vault's wallets
    question: Which tags are used across every wallet in a vault?
  - id: VaultService_ListWalletTags
    intent: List the tags on one wallet
    question: What tags are applied to a specific wallet?
  - id: VaultService_DeleteWalletTag
    intent: Remove a tag from a wallet
    question: How do I remove a tag from a wallet?
  - id: VaultService_AddWalletTag
    intent: Add a tag to a wallet
    question: How do I label a wallet with a new tag?
  phrasing_ops: 4
  slug: ripple-labs-wallet-tags-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage wallets
  name: Ripple Labs Wallets API
  phrasing_intents:
  - id: VaultService_ListVaultWallets
    intent: List wallets in a vault
    question: Which wallets are in a particular vault?
  - id: VaultService_CreateWallet
    intent: Create a wallet in a vault
    question: How do I create a new HSM or MPC wallet inside a vault?
  - id: VaultService_GetWallet
    intent: Get a wallet in a vault
    question: What are the details of one wallet inside a vault?
  - id: VaultService_DeleteWallet
    intent: Delete a vault wallet
    question: How do I delete a wallet from a vault?
  - id: VaultService_UpdateWallet
    intent: Rename or redescribe a vault wallet
    question: How do I rename a wallet that lives inside a vault?
  - id: VaultService_GetWalletSequence
    intent: Get a wallet's blockchain nonce
    question: What is the current blockchain sequence number of a vault wallet?
  - id: VaultService_UpdateWalletSettings
    intent: Update a wallet's settings
    question: How do I change the settings of a wallet in a vault?
  - id: VaultService_ListVaultWallets2
    intent: List vault wallets with a POST body
    question: Is there a POST body version of listing wallets in a vault?
  phrasing_ops: 11
  slug: ripple-labs-wallets-api
- baseURL: https://api.ripple.com
  baseurl_source: declared
  description: Used to manage webhooks
  name: Ripple Labs Webhooks API
  phrasing_intents:
  - id: WebhookService_ListWebhooks
    intent: List webhooks
    question: Which webhooks are set up to receive notifications?
  - id: WebhookService_CreateWebhook
    intent: Create a webhook
    question: How do I get a webhook to post payment events to my server?
  - id: WebhookService_GetWebhook
    intent: Get a webhook
    question: What endpoint and name does a particular webhook have?
  - id: WebhookService_DeleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from sending notifications?
  - id: WebhookService_ListSubscriptions
    intent: List a webhook's subscriptions
    question: Which domains and scopes subscribe to a given webhook?
  - id: WebhookService_CreateSubscriptions
    intent: Subscribe to a webhook
    question: How do I start receiving webhook events for a domain?
  - id: WebhookService_GetSubscription
    intent: Get a webhook subscription
    question: What scope and domain does a specific subscription cover?
  - id: WebhookService_DeleteSubscription
    intent: Unsubscribe from a webhook
    question: How do I stop receiving webhook events for a domain?
  phrasing_ops: 10
  slug: ripple-labs-webhooks-api
artifact_total: 82
asyncapis:
- description: ''
  name: Ripple Labs Stablecoin Webhooks
  slug: ripple-labs-stablecoin-webhooks
collections:
- collection_type: open
  name: Palisade Addresses API
  slug: open-ripple-labs-addresses-api
- collection_type: open
  name: Palisade Addresses API Credentials API
  slug: open-ripple-labs-api-credentials-api
- collection_type: open
  name: Palisade Addresses Auditing API
  slug: open-ripple-labs-auditing-api
- collection_type: open
  name: Palisade Addresses Authentication API
  slug: open-ripple-labs-authentication-api
- collection_type: open
  name: Palisade Addresses Balances and statements API
  slug: open-ripple-labs-balances-and-statements-api
- collection_type: open
  name: Palisade Addresses Balances API
  slug: open-ripple-labs-balances-api
- collection_type: open
  name: Palisade Addresses Beneficiary confirmation API
  slug: open-ripple-labs-beneficiary-confirmation-api
- collection_type: open
  name: Palisade Addresses Counterparties API
  slug: open-ripple-labs-counterparties-api
- collection_type: open
  name: Palisade Addresses Diagnostics API
  slug: open-ripple-labs-diagnostics-api
- collection_type: open
  name: Palisade Addresses Exchange transfers API
  slug: open-ripple-labs-exchange-transfers-api
- collection_type: open
  name: Palisade Addresses Fees API
  slug: open-ripple-labs-fees-api
- collection_type: open
  name: Palisade Addresses Liquidations API
  slug: open-ripple-labs-liquidations-api
- collection_type: open
  name: Palisade Addresses Market Cap API
  slug: open-ripple-labs-market-cap-api
- collection_type: open
  name: Palisade Addresses Non-orchestration payments API
  slug: open-ripple-labs-non-orchestration-payments-api
- collection_type: open
  name: Palisade Addresses Orchestration payments API
  slug: open-ripple-labs-orchestration-payments-api
- collection_type: open
  name: Palisade Addresses Payment expiration API
  slug: open-ripple-labs-payment-expiration-api
- collection_type: open
  name: Palisade Addresses Payout method API
  slug: open-ripple-labs-payout-method-api
- collection_type: open
  name: Palisade Addresses Platform accounts API
  slug: open-ripple-labs-platform-accounts-api
- collection_type: open
  name: Palisade Addresses Policies API
  slug: open-ripple-labs-policies-api
- collection_type: open
  name: Palisade Addresses Pool accounts API
  slug: open-ripple-labs-pool-accounts-api
- collection_type: open
  name: Palisade Addresses Quote expiration API
  slug: open-ripple-labs-quote-expiration-api
- collection_type: open
  name: Palisade Addresses Quotes API
  slug: open-ripple-labs-quotes-api
- collection_type: open
  name: Palisade Addresses Rates API
  slug: open-ripple-labs-rates-api
- collection_type: open
  name: Palisade Addresses Reports API
  slug: open-ripple-labs-reports-api
- collection_type: open
  name: Palisade Addresses Request for payment API
  slug: open-ripple-labs-request-for-payment-api
- collection_type: open
  name: Palisade Addresses Sweep Configurations API
  slug: open-ripple-labs-sweep-configurations-api
- collection_type: open
  name: Palisade Addresses Tags API
  slug: open-ripple-labs-tags-api
- collection_type: open
  name: Palisade Addresses Transactions API
  slug: open-ripple-labs-transactions-api
- collection_type: open
  name: Palisade Addresses Transactions - Sweep API
  slug: open-ripple-labs-transactions-sweep-api
- collection_type: open
  name: Palisade Addresses Transactions - XRP API
  slug: open-ripple-labs-transactions-xrp-api
- collection_type: open
  name: Palisade Addresses Transfers API
  slug: open-ripple-labs-transfers-api
- collection_type: open
  name: Palisade Addresses Vault Tags API
  slug: open-ripple-labs-vault-tags-api
- collection_type: open
  name: Palisade Addresses Vaults API
  slug: open-ripple-labs-vaults-api
- collection_type: open
  name: Palisade Addresses Wallet Tags API
  slug: open-ripple-labs-wallet-tags-api
- collection_type: open
  name: Palisade Addresses Wallets API
  slug: open-ripple-labs-wallets-api
- collection_type: open
  name: Palisade Addresses Webhooks API
  slug: open-ripple-labs-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/ripple-labs/capabilities/ripple-labs-capability-edges.yml
  title: Ripple Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/ripple-labs-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/ripple-labs/security/ripple-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ripple-labs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ripple-labs/security/ripple-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ripple-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ripple-labs/agentic-access/ripple-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ripple-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ripple-labs/scopes/ripple-labs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ripple-labs-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ripple-labs/authentication/ripple-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ripple-labs-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://ripple.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ripple.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ripple.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ripple.com/products/stablecoin/api/reference/rlusd-openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ripple.com/products/stablecoin/api/get-started
- group: company
  title: ''
  type: Blog
  url: https://ripple.com/insights/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ripple
- group: operate
  title: ''
  type: Support
  url: https://ripple.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ripple.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ripple.com/legal/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://ripple.com/security/
- group: design
  href: https://artifacts.apis.io/ripple-labs/conformance/ripple-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ripple-labs-conformance.yml
- group: build
  href: https://artifacts.apis.io/ripple-labs/packages/ripple-labs-packages.yml
  title: ''
  type: Packages
  url: packages/ripple-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/ripple-labs/packages/ripple-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/ripple-labs-packages.yml
- group: agent
  href: https://artifacts.apis.io/ripple-labs/well-known/ripple-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ripple-labs-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ripple-labs/mcp/ripple-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ripple-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ripple-labs/llms/ripple-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ripple-labs-llms.txt
- group: design
  href: https://artifacts.apis.io/ripple-labs/errors/ripple-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ripple-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ripple-labs/lifecycle/ripple-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ripple-labs-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.ripple.com/products/stablecoin/api/change-history
- group: start
  href: https://artifacts.apis.io/ripple-labs/sandbox/ripple-labs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ripple-labs-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ripple-labs/conventions/ripple-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ripple-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/ripple-labs/conventions/ripple-labs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ripple-labs-conventions.yml
- group: operate
  href: https://artifacts.apis.io/ripple-labs/changelog/ripple-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ripple-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/ripple-labs/data-model/ripple-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ripple-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/ripple-labs/asyncapi/ripple-labs-stablecoin-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ripple-labs-stablecoin-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ripple-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/ripple-labs/overlays/ripple-labs-rlusd-overlay.yaml
  title: RLUSD Mint API overlay
  type: Overlay
  url: overlays/ripple-labs-rlusd-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ripple-labs/overlays/ripple-labs-ripplenet-overlay.yaml
  title: RippleNet Server API overlay
  type: Overlay
  url: overlays/ripple-labs-ripplenet-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ripple-labs/overlays/ripple-labs-report-service-overlay.yaml
  title: Report Service API overlay
  type: Overlay
  url: overlays/ripple-labs-report-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ripple-labs/overlays/ripple-labs-smart-liquidation-overlay.yaml
  title: Smart Liquidation API overlay
  type: Overlay
  url: overlays/ripple-labs-smart-liquidation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ripple-labs/overlays/ripple-labs-palisade-wallet-overlay.yaml
  title: Palisade Wallet API overlay
  type: Overlay
  url: overlays/ripple-labs-palisade-wallet-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/ripple-labs/terms/ripple-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ripple-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ripple-labs/privacy/ripple-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ripple-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ripple-labs/compliance/ripple-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ripple-labs-compliance.yml
- group: other
  href: https://artifacts.apis.io/ripple-labs/eligibility/ripple-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ripple-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ripple-labs/ai-preferences/ripple-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ripple-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ripple-labs/data-license/ripple-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ripple-labs-data-license.yml
created: '2026-07-17'
description: Ripple (legally Ripple Labs Inc.) is a blockchain and crypto-enabled financial infrastructure company whose developer surface spans Ripple Payments (RippleNet Server API, On-Demand Liquidity, Payments Direct, Report Service, and Smart Liquidation), the RLUSD stablecoin "Ripple Mint" API, and Palisade Wallet-as-a-Service for institutional digital-asset custody. Its APIs let banks, fintechs, and enterprises move money cross-border, mint and redeem the RLUSD stablecoin, run treasury and reporting, and custody digital assets. Ripple also stewards the open-source XRP Ledger (documented at xrpl.org) with first-party client libraries xrpl.js and xrpl-py. Product documentation lives at docs.ripple.com; the legacy ripplelabs.com domain redirects to ripple.com.
image: https://ripple.com/favicon.ico
layout: provider
mcp_servers:
- description: Ripple's product documentation (docs.ripple.com) is served on the Redocly platform, which exposes a hosted, OAuth-protected Model Context Protocol server over the docs and API references. An MCP clien
  name: Ripple Labs MCP Server
  slug: ripple-docs
modified: '2026-07-21'
name: Ripple Labs
nav: Providers
network: true
overview: 'Ripple Labs publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Addresses API, API Credentials API, Auditing API, and 33 more. Tagged areas include Company, Financial Services, Payments, Cross-Border Payments, and Blockchain.


  The Ripple Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ripple Labs'' developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, sandbox, and 37 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Ripple Labs API Rules
  rule_count: 59
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 22
  slug: ripple-labs-rules
scopes:
- name: Ripple Labs Scopes
  scope_count: 2
  slug: ripple-labs-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 19.5
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.15
  coverage:
    artifact_dirs: 39
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 60.4
    developer_ergonomics: 71.5
    discoverability: 76.7
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 56.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 36
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ripple-labs/ripple-labs-2026-08-17T081609.png
security:
- kind: authentication
  name: Ripple Labs Authentication
  slug: ripple-labs-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Ripple Labs Domain Security
  slug: ripple-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ripple Labs Trust Center
  slug: ripple-labs-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: Approve a flexible RLUSD redemption
  slug: ripple-labs-approve-flexible-redemption
  url: https://artifacts.apis.io/ripple-labs/skills/ripple-labs-approve-flexible-redemption.md
- name: List and inspect RLUSD stablecoin transactions
  slug: ripple-labs-list-stablecoin-transactions
  url: https://artifacts.apis.io/ripple-labs/skills/ripple-labs-list-stablecoin-transactions.md
slug: ripple-labs
tags:
- Company
- Financial Services
- Payments
- Cross-Border Payments
- Blockchain
- Cryptocurrency
- Stablecoins
- Digital Assets
- Custody
- Wallets
- Fintech
website: https://ripple.com
---
