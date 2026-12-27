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
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 1
  name: Interswitch Agentic Access
  operation_count: 49
  slug: interswitch-agentic-access
  summary_line: 49 operations · 25 acting · 1 human-in-the-loop
api_count: 10
apis:
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: The Airtime API from Interswitch — 3 operation(s) for airtime.
  name: Interswitch Airtime API
  phrasing_intents:
  - id: listAirtimeTelcos
    intent: List airtime billers
    question: Which mobile networks can I buy airtime for?
  - id: listAirtimeDenominations
    intent: List airtime denominations for a telco
    question: What airtime amounts can I buy for a network?
  - id: rechargeAirtime
    intent: Top up a mobile number with airtime
    question: How do I top up a customer's phone with airtime?
  phrasing_ops: 3
  slug: interswitch-airtime-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: The Balance API from Interswitch — 1 operation(s) for balance.
  name: Interswitch Balance API
  phrasing_intents:
  - id: getCardBalance
    intent: Get a card's balance
    question: How much is left on a Verve card?
  phrasing_ops: 1
  slug: interswitch-balance-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: The Billers API from Interswitch — 3 operation(s) for billers.
  name: Interswitch Billers API
  phrasing_intents:
  - id: listBillerCategories
    intent: List biller categories
    question: What categories of billers are available for payment?
  - id: listBillersInCategory
    intent: List billers in a category
    question: Which billers belong to a particular category?
  - id: listBillers
    intent: List all billers
    question: What billers can I pay through Quickteller?
  phrasing_ops: 3
  slug: interswitch-billers-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: The Cards API from Interswitch — 5 operation(s) for cards.
  name: Interswitch Cards API
  phrasing_intents:
  - id: createCard
    intent: Issue a new card to a customer
    question: How do I issue a Verve, debit or prepaid card to a customer?
  - id: getCard
    intent: Get a card's details
    question: What is the status of a card I issued?
  - id: blockCard
    intent: Block a card
    question: How do I block a stolen card?
  - id: unblockCard
    intent: Unblock a card
    question: How do I reactivate a blocked card?
  - id: validateCard
    intent: Check a card number is valid
    question: Is this card number valid before I issue it?
  phrasing_ops: 5
  slug: interswitch-cards-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: Hosted checkout payment initiation
  name: Interswitch Checkout API
  phrasing_intents:
  - id: initiateWebRedirectPayment
    intent: Redirect a customer to the hosted payment page
    question: How do I send a customer to Interswitch's hosted payment page?
  phrasing_ops: 1
  slug: interswitch-checkout-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: The Customer Validation API from Interswitch — 1 operation(s) for customer validation.
  name: Interswitch Customer Validation API
  phrasing_intents:
  - id: validateCustomer
    intent: Validate a customer ID with a biller
    question: Is a smartcard number valid before I charge it?
  phrasing_ops: 1
  slug: interswitch-customer-validation-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: The Customers API from Interswitch — 2 operation(s) for customers.
  name: Interswitch Customers API
  phrasing_intents:
  - id: getCustomerLoanStatus
    intent: Check a customer's loan status
    question: Is a particular customer's loan active or paid off?
  - id: listCustomerPaymentMethods
    intent: List a customer's payment methods
    question: Which payment methods are on file for a customer?
  phrasing_ops: 2
  slug: interswitch-customers-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: The Demography API from Interswitch — 1 operation(s) for demography.
  name: Interswitch Demography API
  phrasing_intents:
  - id: getCustomerDemography
    intent: Get a customer's demographic profile
    question: What age, gender and location does the switch know about a customer?
  phrasing_ops: 1
  slug: interswitch-demography-api
- baseURL: https://qa.interswitchng.com
  baseurl_source: spec
  description: The Detail API from Interswitch — 1 operation(s) for detail.
  name: Interswitch Detail API
  phrasing_intents:
  - id: getTransactionDetail
    intent: Get a transaction's details
    question: Can I look up a single transaction by its ID?
  phrasing_ops: 1
  slug: interswitch-detail-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: The E-Pins API from Interswitch — 1 operation(s) for e-pins.
  name: Interswitch E-Pins API
  phrasing_intents:
  - id: purchaseEpinVoucher
    intent: Buy e-pin vouchers for airtime
    question: How do I buy e-pin vouchers instead of topping up a phone directly?
  phrasing_ops: 1
  slug: interswitch-e-pins-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: The Financial Habits API from Interswitch — 1 operation(s) for financial habits.
  name: Interswitch Financial Habits API
  phrasing_intents:
  - id: getFinancialHabits
    intent: Get a customer's financial habits
    question: What are a customer's spending habits and financial history?
  phrasing_ops: 1
  slug: interswitch-financial-habits-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: The Financial History API from Interswitch — 2 operation(s) for financial history.
  name: Interswitch Financial History API
  phrasing_intents:
  - id: getFinancialHistory
    intent: Get a customer's financial history
    question: How much has a customer spent over the last few months?
  - id: getAverageFinancialHistory
    intent: Get a customer's average financial history
    question: What is a customer's average monthly spending?
  phrasing_ops: 2
  slug: interswitch-financial-history-api
- baseURL: https://qa.interswitchng.com
  baseurl_source: spec
  description: Card data tokenization
  name: Interswitch Hosted Fields API
  phrasing_intents:
  - id: createHostedFieldsSession
    intent: Collect card details in a hosted fields session
    question: How do I collect a card payment without touching raw card data?
  phrasing_ops: 1
  slug: interswitch-hosted-fields-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: The Linking API from Interswitch — 1 operation(s) for linking.
  name: Interswitch Linking API
  phrasing_intents:
  - id: linkCard
    intent: Link a card to a customer
    question: How do I link a card to a customer?
  phrasing_ops: 1
  slug: interswitch-linking-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: The Loans API from Interswitch — 3 operation(s) for loans.
  name: Interswitch Loans API
  phrasing_intents:
  - id: fundLoan
    intent: Disburse funds for an accepted loan
    question: How do I disburse the funds for a loan that has been accepted?
  - id: debitLoanRepayment
    intent: Debit a repayment from a borrower's account
    question: How do I collect a repayment from a borrower's bank account?
  - id: updateLoanStatus
    intent: Update a loan's status
    question: Can I change a loan's status to funded or defaulted?
  phrasing_ops: 3
  slug: interswitch-loans-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: The Offers API from Interswitch — 2 operation(s) for offers.
  name: Interswitch Offers API
  phrasing_intents:
  - id: listLoanOffers
    intent: List loan offers for a customer
    question: Which loan offers are available to a customer?
  - id: acceptLoanOffer
    intent: Accept a loan offer
    question: How do I accept a loan offer for a customer?
  phrasing_ops: 2
  slug: interswitch-offers-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: The Payment Items API from Interswitch — 1 operation(s) for payment items.
  name: Interswitch Payment Items API
  phrasing_intents:
  - id: listBillerPaymentItems
    intent: List payment items for a biller
    question: What amounts or packages can I pay for a biller like DSTV or MTN?
  phrasing_ops: 1
  slug: interswitch-payment-items-api
- baseURL: https://qa.interswitchng.com
  baseurl_source: spec
  description: Hosted payment link generation
  name: Interswitch Payment Links API
  phrasing_intents:
  - id: createPaymentLink
    intent: Create a Pay Bill payment link
    question: How do I create a payment link for a customer's bill?
  phrasing_ops: 1
  slug: interswitch-payment-links-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: The Payments API from Interswitch — 5 operation(s) for payments.
  name: Interswitch Payments API
  phrasing_intents:
  - id: submitBillPaymentAdvice
    intent: Submit a bill payment advice
    question: How do I send a bill payment advice back to Quickteller?
  - id: generateLendingPaymentToken
    intent: Generate a lending payment token
    question: Can I generate a token for a customer's card to pay a loan?
  - id: validateLendingPaymentTokenOtp
    intent: Validate a lending payment token OTP
    question: How do I confirm the OTP for a lending payment token?
  - id: createCardPayment
    intent: Authorize and capture a card payment
    question: How do I capture a card payment using a tokenized card?
  - id: getPayment
    intent: Get a card payment
    question: What is the status of a card payment?
  phrasing_ops: 5
  slug: interswitch-payments-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: The PIN API from Interswitch — 1 operation(s) for pin.
  name: Interswitch PIN API
  phrasing_intents:
  - id: setCardPin
    intent: Set or reset a card PIN
    question: How do I set a new PIN on a Verve card?
  phrasing_ops: 1
  slug: interswitch-pin-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: The Providers API from Interswitch — 1 operation(s) for providers.
  name: Interswitch Providers API
  phrasing_intents:
  - id: listLoanProviders
    intent: List lenders offering loan offers
    question: Which lenders are offering loan offers?
  phrasing_ops: 1
  slug: interswitch-providers-api
- baseURL: https://qa.interswitchng.com
  baseurl_source: spec
  description: The Recurring Charges API from Interswitch — 1 operation(s) for recurring charges.
  name: Interswitch Recurring Charges API
  phrasing_intents:
  - id: chargeRecurringToken
    intent: Charge a stored card token on schedule
    question: How do I bill a stored card token on a recurring schedule?
  phrasing_ops: 1
  slug: interswitch-recurring-charges-api
- baseURL: https://qa.interswitchng.com
  baseurl_source: spec
  description: The Search API from Interswitch — 3 operation(s) for search.
  name: Interswitch Search API
  phrasing_intents:
  - id: quickTransactionSearch
    intent: Quick-search transactions
    question: Can I find transactions by date range and status?
  - id: searchTransactionByReference
    intent: Find a transaction by reference
    question: How do I look up one transaction by its reference?
  - id: bulkTransactionSearch
    intent: Look up several transactions by reference
    question: Can I look up many transactions at once by their reference numbers?
  phrasing_ops: 3
  slug: interswitch-search-api
- baseURL: https://qa.interswitchng.com
  baseurl_source: spec
  description: Step-up authentication
  name: Interswitch Three-D Secure API
  phrasing_intents:
  - id: createThreeDSecureSession
    intent: Start a 3D Secure authentication session
    question: How do I start 3D Secure authentication for a card payment?
  phrasing_ops: 1
  slug: interswitch-three-d-secure-api
- baseURL: https://qa.interswitchng.com
  baseurl_source: spec
  description: The Tokenization API from Interswitch — 1 operation(s) for tokenization.
  name: Interswitch Tokenization API
  phrasing_intents:
  - id: tokenizeCardForRecurring
    intent: Tokenize a card for recurring charges
    question: How do I tokenize a card so I can charge it on a schedule?
  phrasing_ops: 1
  slug: interswitch-tokenization-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: The Tokens API from Interswitch — 4 operation(s) for tokens.
  name: Interswitch Tokens API
  phrasing_intents:
  - id: generatePaycodeToken
    intent: Generate a one-time cardless access code
    question: How do I generate a one-time access code for a cardless transaction?
  - id: getPaycodeTokenStatus
    intent: Check a Paycode token's status
    question: Has the cardless access code been used yet?
  - id: cancelPaycodeToken
    intent: Cancel a Paycode token
    question: Can I cancel a cardless access code before it is used?
  - id: generateBulkPaycodeTokens
    intent: Generate many one-time cardless codes
    question: Can I generate a batch of one-time access codes at once?
  phrasing_ops: 4
  slug: interswitch-tokens-api
- baseURL: https://sandbox.interswitchng.com
  baseurl_source: spec
  description: Transaction status query
  name: Interswitch Transactions API
  phrasing_intents:
  - id: getTransactionStatus
    intent: Check a Web Checkout transaction's status
    question: Did the customer's Web Checkout payment go through?
  phrasing_ops: 1
  slug: interswitch-transactions-api
arazzos:
- description: Discover an airtime telco, pick a denomination, and recharge a phone number.
  name: Interswitch Airtime Recharge
  slug: interswitch-airtime-recharge-workflow
- description: Look up a biller's payment item, validate the customer, then submit a bill payment advice.
  name: Interswitch Validate Customer And Pay Bill
  slug: interswitch-bill-payment-validate-and-pay-workflow
- description: Authorize a card payment, step up to 3D Secure when required, then confirm the final payment status.
  name: Interswitch Card Payment With 3D Secure
  slug: interswitch-card-payment-with-3ds-workflow
- description: Open a hosted-fields session to collect card data out of PCI scope, then confirm the resulting payment.
  name: Interswitch Hosted Fields Checkout
  slug: interswitch-hosted-fields-checkout-workflow
- description: Issue a new card to a customer, set its PIN, then read back the activated card.
  name: Interswitch Issue And Activate Card
  slug: interswitch-issue-and-activate-card-workflow
- description: Generate a lending payment token, confirm it with an OTP, then debit a loan repayment with it.
  name: Interswitch Lending Enroll Payment Method
  slug: interswitch-lending-enroll-payment-method-workflow
- description: Fetch a customer's loan offers, accept one, fund the loan, then confirm the customer's loan status.
  name: Interswitch Lending Offer To Disbursement
  slug: interswitch-lending-offer-to-disbursement-workflow
- description: Validate a card PAN, link it to a customer, then read the linked card's balance.
  name: Interswitch Link And Check Card Balance
  slug: interswitch-link-and-check-card-balance-workflow
- description: Generate a cardless Paycode token, poll its status, and cancel it if it is not yet used.
  name: Interswitch Paycode Generate And Track
  slug: interswitch-paycode-generate-and-track-workflow
- description: Confirm an original payment, raise a refund against it, then poll the refund to a terminal state.
  name: Interswitch Payment Refund And Track
  slug: interswitch-payment-refund-workflow
- description: Tokenize a card once, then charge the stored token for a recurring payment.
  name: Interswitch Recurring Tokenize And Charge
  slug: interswitch-recurring-tokenize-and-charge-workflow
- description: Find a transaction by merchant reference, then pull its full detail for reconciliation.
  name: Interswitch Transaction Reconciliation
  slug: interswitch-transaction-reconciliation-workflow
- description: Resolve a bank code, confirm the recipient account name, then send a single transfer.
  name: Interswitch Transfer With Name Inquiry
  slug: interswitch-transfer-with-name-inquiry-workflow
- description: Initiate a hosted Web Redirect payment, then server-side requery to confirm before delivering value.
  name: Interswitch Web Checkout And Confirm
  slug: interswitch-web-checkout-confirm-workflow
artifact_total: 126
collections:
- collection_type: postman
  name: Interswitch Airtime Recharge API
  slug: postman-interswitch-airtime-recharge-api
- collection_type: postman
  name: Interswitch Bills Payment API
  slug: postman-interswitch-bills-payment-api
- collection_type: postman
  name: Interswitch Card 360 API
  slug: postman-interswitch-card-360-api
- collection_type: postman
  name: Interswitch Customer Insights API
  slug: postman-interswitch-customer-insights-api
- collection_type: postman
  name: Interswitch Lending API
  slug: postman-interswitch-lending-api
- collection_type: postman
  name: Interswitch Paycode API
  slug: postman-interswitch-paycode-api
- collection_type: postman
  name: Interswitch Payment Gateway API
  slug: postman-interswitch-payment-gateway-api
- collection_type: postman
  name: Interswitch Recurring Payments API
  slug: postman-interswitch-recurring-payments-api
- collection_type: postman
  name: Interswitch Refunds API
  slug: postman-interswitch-refunds-api
- collection_type: postman
  name: Interswitch Transaction Search API
  slug: postman-interswitch-transaction-search-api
- collection_type: postman
  name: Interswitch Transfers API
  slug: postman-interswitch-transfers-api
- collection_type: postman
  name: Interswitch Web Checkout API
  slug: postman-interswitch-web-checkout-api
- collection_type: open
  name: Interswitch Recharge Airtime API
  slug: open-interswitch-airtime-api
- collection_type: open
  name: Interswitch Airtime Recharge API
  slug: open-interswitch-airtime-recharge-api
- collection_type: open
  name: Interswitch Recharge Airtime Balance API
  slug: open-interswitch-balance-api
- collection_type: open
  name: Interswitch Recharge Airtime Bank Codes API
  slug: open-interswitch-bank-codes-api
- collection_type: open
  name: Interswitch Recharge Airtime Billers API
  slug: open-interswitch-billers-api
- collection_type: open
  name: Interswitch Bills Payment API
  slug: open-interswitch-bills-payment-api
- collection_type: open
  name: Interswitch Recharge Airtime Bulk Transfers API
  slug: open-interswitch-bulk-transfers-api
- collection_type: open
  name: Interswitch Card 360 API
  slug: open-interswitch-card-360-api
- collection_type: open
  name: Interswitch Recharge Airtime Cards API
  slug: open-interswitch-cards-api
- collection_type: open
  name: Interswitch Recharge Airtime Checkout API
  slug: open-interswitch-checkout-api
- collection_type: open
  name: Interswitch Customer Insights API
  slug: open-interswitch-customer-insights-api
- collection_type: open
  name: Interswitch Recharge Airtime Customer Validation API
  slug: open-interswitch-customer-validation-api
- collection_type: open
  name: Interswitch Recharge Airtime Customers API
  slug: open-interswitch-customers-api
- collection_type: open
  name: Interswitch Recharge Airtime Demography API
  slug: open-interswitch-demography-api
- collection_type: open
  name: Interswitch Recharge Airtime Detail API
  slug: open-interswitch-detail-api
- collection_type: open
  name: Interswitch Recharge Airtime E-Pins API
  slug: open-interswitch-e-pins-api
- collection_type: open
  name: Interswitch Recharge Airtime Financial Habits API
  slug: open-interswitch-financial-habits-api
- collection_type: open
  name: Interswitch Recharge Airtime Financial History API
  slug: open-interswitch-financial-history-api
- collection_type: open
  name: Interswitch Recharge Airtime Hosted Fields API
  slug: open-interswitch-hosted-fields-api
- collection_type: open
  name: Interswitch Lending API
  slug: open-interswitch-lending-api
- collection_type: open
  name: Interswitch Recharge Airtime Linking API
  slug: open-interswitch-linking-api
- collection_type: open
  name: Interswitch Recharge Airtime Loans API
  slug: open-interswitch-loans-api
- collection_type: open
  name: Interswitch Recharge Airtime Name Inquiry API
  slug: open-interswitch-name-inquiry-api
- collection_type: open
  name: Interswitch Recharge Airtime Offers API
  slug: open-interswitch-offers-api
- collection_type: open
  name: Interswitch Paycode API
  slug: open-interswitch-paycode-api
- collection_type: open
  name: Interswitch Payment Gateway API
  slug: open-interswitch-payment-gateway-api
- collection_type: open
  name: Interswitch Recharge Airtime Payment Items API
  slug: open-interswitch-payment-items-api
- collection_type: open
  name: Interswitch Recharge Airtime Payment Links API
  slug: open-interswitch-payment-links-api
- collection_type: open
  name: Interswitch Recharge Airtime Payments API
  slug: open-interswitch-payments-api
- collection_type: open
  name: Interswitch Recharge Airtime PIN API
  slug: open-interswitch-pin-api
- collection_type: open
  name: Interswitch Recharge Airtime Providers API
  slug: open-interswitch-providers-api
- collection_type: open
  name: Interswitch Recharge Airtime Recurring Charges API
  slug: open-interswitch-recurring-charges-api
- collection_type: open
  name: Interswitch Recurring Payments API
  slug: open-interswitch-recurring-payments-api
- collection_type: open
  name: Interswitch Recharge Airtime Refunds API
  slug: open-interswitch-refunds-api
- collection_type: open
  name: Interswitch Recharge Airtime Search API
  slug: open-interswitch-search-api
- collection_type: open
  name: Interswitch Recharge Airtime Three-D Secure API
  slug: open-interswitch-three-d-secure-api
- collection_type: open
  name: Interswitch Recharge Airtime Tokenization API
  slug: open-interswitch-tokenization-api
- collection_type: open
  name: Interswitch Recharge Airtime Tokens API
  slug: open-interswitch-tokens-api
- collection_type: open
  name: Interswitch Transaction Search API
  slug: open-interswitch-transaction-search-api
- collection_type: open
  name: Interswitch Recharge Airtime Transactions API
  slug: open-interswitch-transactions-api
- collection_type: open
  name: Interswitch Recharge Airtime Transfers API
  slug: open-interswitch-transfers-api
- collection_type: open
  name: Interswitch Web Checkout API
  slug: open-interswitch-web-checkout-api
common:
- group: other
  href: https://artifacts.apis.io/interswitch/capabilities/interswitch-capability-edges.yml
  title: Interswitch Business Capability Map
  type: CapabilityMap
  url: capabilities/interswitch-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.interswitchgroup.com/
- group: agent
  href: https://artifacts.apis.io/interswitch/agentic-access/interswitch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/interswitch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/interswitch/security/interswitch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interswitch-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/interswitch/authentication/interswitch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/interswitch-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/interswitch/overview
- group: design
  href: https://artifacts.apis.io/interswitch/arazzo/interswitch-airtime-recharge-workflow.yml
  title: Interswitch Airtime Recharge
  type: Arazzo
  url: arazzo/interswitch-airtime-recharge-workflow.yml
- group: design
  href: https://artifacts.apis.io/interswitch/arazzo/interswitch-bill-payment-validate-and-pay-workflow.yml
  title: Interswitch Validate Customer And Pay Bill
  type: Arazzo
  url: arazzo/interswitch-bill-payment-validate-and-pay-workflow.yml
- group: design
  href: https://artifacts.apis.io/interswitch/arazzo/interswitch-card-payment-with-3ds-workflow.yml
  title: Interswitch Card Payment With 3D Secure
  type: Arazzo
  url: arazzo/interswitch-card-payment-with-3ds-workflow.yml
- group: design
  href: https://artifacts.apis.io/interswitch/arazzo/interswitch-hosted-fields-checkout-workflow.yml
  title: Interswitch Hosted Fields Checkout
  type: Arazzo
  url: arazzo/interswitch-hosted-fields-checkout-workflow.yml
- group: design
  href: https://artifacts.apis.io/interswitch/arazzo/interswitch-issue-and-activate-card-workflow.yml
  title: Interswitch Issue And Activate Card
  type: Arazzo
  url: arazzo/interswitch-issue-and-activate-card-workflow.yml
- group: design
  href: https://artifacts.apis.io/interswitch/arazzo/interswitch-lending-enroll-payment-method-workflow.yml
  title: Interswitch Lending Enroll Payment Method
  type: Arazzo
  url: arazzo/interswitch-lending-enroll-payment-method-workflow.yml
- group: design
  href: https://artifacts.apis.io/interswitch/arazzo/interswitch-lending-offer-to-disbursement-workflow.yml
  title: Interswitch Lending Offer To Disbursement
  type: Arazzo
  url: arazzo/interswitch-lending-offer-to-disbursement-workflow.yml
- group: design
  href: https://artifacts.apis.io/interswitch/arazzo/interswitch-link-and-check-card-balance-workflow.yml
  title: Interswitch Link And Check Card Balance
  type: Arazzo
  url: arazzo/interswitch-link-and-check-card-balance-workflow.yml
- group: design
  href: https://artifacts.apis.io/interswitch/arazzo/interswitch-paycode-generate-and-track-workflow.yml
  title: Interswitch Paycode Generate And Track
  type: Arazzo
  url: arazzo/interswitch-paycode-generate-and-track-workflow.yml
- group: design
  href: https://artifacts.apis.io/interswitch/arazzo/interswitch-payment-refund-workflow.yml
  title: Interswitch Payment Refund And Track
  type: Arazzo
  url: arazzo/interswitch-payment-refund-workflow.yml
- group: design
  href: https://artifacts.apis.io/interswitch/arazzo/interswitch-recurring-tokenize-and-charge-workflow.yml
  title: Interswitch Recurring Tokenize And Charge
  type: Arazzo
  url: arazzo/interswitch-recurring-tokenize-and-charge-workflow.yml
- group: design
  href: https://artifacts.apis.io/interswitch/arazzo/interswitch-transaction-reconciliation-workflow.yml
  title: Interswitch Transaction Reconciliation
  type: Arazzo
  url: arazzo/interswitch-transaction-reconciliation-workflow.yml
- group: design
  href: https://artifacts.apis.io/interswitch/arazzo/interswitch-transfer-with-name-inquiry-workflow.yml
  title: Interswitch Transfer With Name Inquiry
  type: Arazzo
  url: arazzo/interswitch-transfer-with-name-inquiry-workflow.yml
- group: design
  href: https://artifacts.apis.io/interswitch/arazzo/interswitch-web-checkout-confirm-workflow.yml
  title: Interswitch Web Checkout And Confirm
  type: Arazzo
  url: arazzo/interswitch-web-checkout-confirm-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://www.interswitchgroup.com
- group: docs
  title: Interswitch Developer Documentation
  type: Documentation
  url: https://docs.interswitchgroup.com/docs/home
- group: docs
  title: Interswitch API Reference
  type: Documentation
  url: https://docs.interswitchgroup.com/reference
- group: start
  title: Interswitch Developer Console
  type: Signup
  url: https://developer.interswitchgroup.com
- group: start
  title: Interswitch API Marketplace
  type: Portal
  url: https://developer.interswitchgroup.com/marketplace
- group: auth
  title: Authentication
  type: Authentication
  url: https://docs.interswitchgroup.com/docs/authentication
- group: auth
  title: Passport OAuth Token (Sandbox)
  type: Authentication
  url: https://passport-sandbox.interswitchng.com/passport/oauth/token
- group: design
  title: Webhooks
  type: Webhooks
  url: https://docs.interswitchgroup.com/docs/webhooks
- group: design
  title: Response Codes
  type: ErrorCodes
  url: https://docs.interswitchgroup.com/docs/response-codes
- group: docs
  title: llms.txt
  type: Documentation
  url: https://docs.interswitchgroup.com/llms.txt
- group: operate
  title: Interswitch Developer Slack
  type: Forums
  url: https://join.slack.com/t/iswdevelopercommunity/shared_invite/zt-2lbdgbkjq-7Byrv6unYM2nX5RwK4MQ7g
- group: company
  title: ''
  type: Blog
  url: https://www.interswitchgroup.com/blog
- group: operate
  title: ''
  type: PressReleases
  url: https://www.interswitchgroup.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.interswitchgroup.com/support
- group: company
  title: ''
  type: Careers
  url: https://www.interswitchgroup.com/company/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.interswitchgroup.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.interswitchgroup.com/terms-of-use
- group: auth
  title: ''
  type: Compliance
  url: https://www.interswitchgroup.com/compliance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/interswitch-group
- group: company
  title: ''
  type: Twitter
  url: https://x.com/interswitchgrp
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@InterswitchGroup
- group: build
  title: Integrating to the Interswitch Payment Gateway (community)
  type: CodeExamples
  url: https://github.com/techquest/integrating-to-ipg
- group: build
  title: Interswitch PHP Payment SDK (community)
  type: SDKs
  url: https://github.com/techquest/payment_php
- group: build
  title: Interswitch Laravel SDK (community)
  type: SDKs
  url: https://github.com/techquest/isw-laravel-sdk
- group: build
  title: Interswitch React SDK (community)
  type: SDKs
  url: https://github.com/techquest/isw-react-sdk
- group: build
  title: Interswitch Android Payment SDK (community)
  type: SDKs
  url: https://github.com/akinmail/isw-payment-sdk-android
- group: build
  title: Interswitch iOS Payment SDK (community)
  type: SDKs
  url: https://github.com/akinmail/isw-payment-sdk-ios
- group: commercial
  href: https://artifacts.apis.io/interswitch/plans/interswitch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/interswitch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/interswitch/rate-limits/interswitch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/interswitch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/interswitch/finops/interswitch-finops.yml
  title: ''
  type: FinOps
  url: finops/interswitch-finops.yml
- group: design
  href: https://artifacts.apis.io/interswitch/vocabulary/interswitch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/interswitch-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/interswitch/rules/interswitch-rules.yml
  title: ''
  type: Spectral
  url: rules/interswitch-rules.yml
created: '2026-05-24'
description: Interswitch is Nigeria's foundational digital payments and transaction-switching company, founded in 2002 and regulated by the Central Bank of Nigeria. It owns the Verve card scheme (Africa's first domestic EMV chip-and-PIN brand), the Quickteller consumer and business payments platform, the Webpay / Web Checkout gateway, the Paycode cardless service, and the underlying transaction switch that connects Nigerian banks, fintechs, billers, and merchants. The Interswitch developer platform exposes REST APIs for accepting payments, sending transfers, paying bills, recharging airtime, generating cardless tokens, issuing Verve cards (Card 360), originating loans, accessing customer insights, and searching transactions — all under OAuth 2.0 client-credentials authentication via the Passport token service and HMAC-SHA512-signed webhooks. The company is expanding from Nigeria into Ghana, Kenya, Uganda, and other African markets.
examples:
- key_count: 5
  name: Interswitch Web Checkout Example
  slug: interswitch-web-checkout-example
features:
- Verve — Africa's first and largest domestic EMV chip-and-PIN card scheme, accepted at Interswitch-acquired ATMs, POS terminals, and online merchants across Nigeria
- Quickteller — multi-rail consumer and business payments platform spanning bills, airtime, transfers, and merchant payments
- Quickteller Business — merchant dashboard for collections, payment links, invoices, refunds, and webhooks
- Web Checkout (Webpay) — hosted payment page with inline JavaScript popup and Web Redirect modes; Verve, Visa, and Mastercard acceptance
- Payment Gateway — server-to-server card payments, Hosted Fields, 3D Secure, Google Pay
- Transfers — Single, Bulk, Name Inquiry, and Bank Code Resolution endpoints over the NIBSS Instant Payment rails
- Bills Payment — hundreds of Nigerian billers (DSTV, GOTV, PHCN, school fees, TSA government payments)
- Airtime & Data Recharge — direct top-up and e-pin voucher delivery for MTN, Airtel, Glo, and 9mobile
- Paycode (Pay with Mobile) — cardless ATM withdrawal and merchant token generation, single and bulk
- Card 360 — issuer-processor card management for Verve, debit, and prepaid cards (create, PIN, block, link, balance)
- Lending Service — nano loans, salary lending, value financing under `/lending-service/api/v1` and `/v3`
- Customer Insights — demography, financial history, and financial-habit data products for credit decisioning
- Transaction Search — Quick, Reference, Bulk, and Detail lookups for back-office reconciliation
- Recurring Payments — Verve / Visa / Mastercard tokenization plus scheduled charges for subscriptions
- Refunds — full and partial refund lifecycle with T+1 auto-settlement
- Webhooks — HMAC-SHA512-signed events for TRANSACTION, SUBSCRIPTION, PAYMENT LINKS, and INVOICES
- Authentication — OAuth 2.0 client-credentials via the Passport token service plus legacy InterswitchAuth signature scheme (SHA1-signed headers)
- Sandbox environment at `sandbox.interswitchng.com` and `qa.interswitchng.com` with public test credentials
- Smartfuel, Quickteller Homes, Smart City, and TransSwitch verticals served by the same core APIs
- QR code interoperability across Nigerian banks
finops:
- has_sources: true
  method: generated
  name: Interswitch Finops
  primary_unit: transaction
  service_category: Financial Services
  slug: interswitch-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/interswitch.png
json_schemas:
- name: Interswitch Payment
  property_count: 0
  slug: interswitch-payment
jsonld:
- class_count: 0
  name: Interswitch Context
  property_count: 7
  slug: interswitch-context
layout: provider
modified: '2026-05-24'
name: Interswitch
nav: Providers
network: true
overview: 'Interswitch publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Airtime API, Balance API, Billers API, and 24 more. Tagged areas include Payments, Payment Infrastructure, Card Network, Verve, and Quickteller.


  The Interswitch catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Interswitch''s developer surface includes authentication, developer portal, documentation, signup flow, engineering blog, support, YouTube channel, and 45 more developer resources.'
plans:
- name: Interswitch Plans Pricing
  plan_count: 5
  slug: interswitch-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Interswitch Rate Limits
  slug: interswitch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Interswitch — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: interswitch-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Interswitch API Rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: interswitch-rules
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.49
  coverage:
    artifact_dirs: 26
    catalog_earned: 63.4
    catalog_earned_first_party: 0.0
    catalog_gap: 51.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 27.3
    contract_quality: 55.6
    developer_ergonomics: 54.7
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 45.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/interswitch/interswitch-2026-06-20T183513.png
security:
- kind: authentication
  name: Interswitch Authentication
  slug: interswitch-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Interswitch Domain Security
  slug: interswitch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: interswitch
tags:
- Payments
- Payment Infrastructure
- Card Network
- Verve
- Quickteller
- Webpay
- Bills Payment
- Transfers
- Lending
- Fintech
- Africa
- Nigeria
website: https://www.interswitchgroup.com/
---
