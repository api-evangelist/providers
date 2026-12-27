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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bound
    cli: na
    consent_identity: false
    delegated_identity: false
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 135
  human_in_the_loop: 2
  name: Revolut Agentic Access
  operation_count: 267
  slug: revolut-agentic-access
  summary_line: 267 operations · 135 acting · 2 human-in-the-loop
api_count: 8
apis:
- baseURL: https://b2b.revolut.com/api/1.0
  baseurl_source: declared
  description: Manage [accounting settings](https://business.revolut.com/settings/accounting) for your business that can be assigned to your financial records such as [expenses](https://developer.revolut.com/docs/gu
  name: Revolut Accounting API
  phrasing_intents:
  - id: createAccountingCategory
    intent: Create an accounting category
    question: How do I add a new category for my expenses?
  - id: getAccountingCategories
    intent: List accounting categories
    question: What accounting categories are set up for my business?
  - id: getAccountingCategory
    intent: Get an accounting category
    question: What code and default tax rate does a given accounting category have?
  - id: updateAccountingCategory
    intent: Update an accounting category
    question: Can I rename an existing accounting category?
  - id: deleteAccountingCategory
    intent: Delete an accounting category
    question: How do I remove an accounting category I no longer use?
  - id: createLabelGroup
    intent: Create a label group
    question: How do I create a group of labels for my expenses?
  - id: getLabelGroups
    intent: List label groups
    question: Which label groups have I set up for my expenses?
  - id: getLabelGroup
    intent: Get a label group
    question: What labels are in a particular label group?
  phrasing_ops: 19
  slug: revolut-accounting-api
- baseURL: https://b2b.revolut.com/api/1.0
  baseurl_source: declared
  description: Manage accounting categories for your business. You can create, retrieve, and delete accounting categories that can be assigned to your financial records such as [expenses](https://developer.revolut.c
  name: Revolut Accounting categories API
  phrasing_intents:
  - id: createAccountingCategory
    intent: Create an accounting category
    question: How do I add a new category for my expenses?
  - id: getAccountingCategories
    intent: List accounting categories
    question: What expense categories can I assign to my transactions?
  - id: getAccountingCategory
    intent: Get an accounting category
    question: What tax rate is set on a specific accounting category?
  - id: updateAccountingCategory
    intent: Update an accounting category
    question: Can I rename or re-code an existing accounting category?
  - id: deleteAccountingCategory
    intent: Delete an accounting category
    question: How do I remove an accounting category I no longer use?
  phrasing_ops: 5
  slug: revolut-accounting-categories-api
- baseURL: https://b2b.revolut.com/api/1.0
  baseurl_source: declared
  description: 'Get the balances, full banking details, and other details of your business accounts. For more information, see the guides: [Get your account details](https://developer.revolut.com/docs/guides/manage-a'
  name: Revolut Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List all my accounts
    question: Which accounts do I have access to?
  - id: getAccount
    intent: Get an account by ID
    question: How do I look up one account by its ID?
  - id: getAccountDetails
    intent: Get an account's bank details
    question: Where do I find the IBAN and sort code for an account?
  - id: CreateAccountAccessConsents
    intent: Request access to a user's account data
    question: How do I get permission to read a user's account balances?
  - id: GetAccountAccessConsentsConsentId
    intent: Check an account access consent
    question: Is a given account access consent still active?
  - id: DeleteAccountAccessConsentsConsentId
    intent: Revoke an account access consent
    question: How do I cancel a user's consent to share their account data?
  - id: GetAccountsAccountId
    intent: Get an account's details within 5 minutes of consent
    question: Why can't I fetch an account's details after five minutes of authorisation?
  - id: GetAccountsAccountIdBalances
    intent: Get an account's balance
    question: What is the current balance of an account?
  phrasing_ops: 9
  slug: revolut-accounts-api
- baseURL: https://merchant.revolut.com
  baseurl_source: declared
  description: 'Operations for managing a merchant''s domain registration and configuration with Apple for integration of Apple Pay via Revolut. This includes initiating domain validation with Apple, a necessary step '
  name: Revolut Apple Pay merchant registration API
  phrasing_intents:
  - id: registerDomainApplePay
    intent: Register a domain for Apple Pay
    question: How do I let Apple Pay work on my website?
  - id: unregisterDomainApplePay
    intent: Unregister a domain from Apple Pay
    question: How do I stop Apple Pay on a website?
  phrasing_ops: 2
  slug: revolut-apple-pay-merchant-registration-api
- baseURL: https://oba-auth.revolut.com
  baseurl_source: declared
  description: 'These endpoints let you manage your applications. Applications can also be created in the [Developer Portal](https://developer.revolut.com/portal/). For more information, see: - [Register your applica'
  name: Revolut Applications API
  phrasing_intents:
  - id: getDistinguishedName
    intent: Get my transport certificate DN
    question: What is the distinguished name of my transport certificate?
  - id: registerApplication
    intent: Register an application via DCR
    question: How do I register an application with Revolut Open Banking?
  - id: getApplication
    intent: Get an application
    question: What are the details of an application I already registered?
  - id: updateApplication
    intent: Update an application
    question: How do I change the details of an existing application?
  - id: deleteApplication
    intent: Delete an application
    question: How do I delete an application I no longer use?
  phrasing_ops: 5
  slug: revolut-applications-api
- baseURL: https://revx.revolut.com/api/1.0
  baseurl_source: declared
  description: Get your Revolut X crypto exchange balances, including both crypto and fiat.
  name: Revolut Balance API
  phrasing_intents:
  - id: getAllBalances
    intent: Get crypto exchange balances
    question: What balances does my Revolut X crypto exchange account hold?
  phrasing_ops: 1
  slug: revolut-balance-api
- baseURL: https://b2b.revolut.com/api/1.0
  baseurl_source: declared
  description: Use card invitations to pre-create cards for [team members](https://developer.revolut.com/docs/guides/manage-accounts/teams/manage-team-members) who have not yet onboarded. Once the team member comple
  name: Revolut Card invitations API
  phrasing_intents:
  - id: createCardInvitation
    intent: Invite a team member to a virtual card
    question: How do I invite a new team member to a virtual card before they onboard?
  - id: getCardInvitations
    intent: List team member card invitations
    question: Which team member card invitations have been sent out in my organisation?
  - id: getCardInvitation
    intent: Get a card invitation
    question: What are the details of a specific card invitation?
  - id: updateCardInvitation
    intent: Change a pending card invitation
    question: Can I change the spending limits on a card invitation that hasn't been claimed yet?
  - id: cancelCardInvitation
    intent: Cancel a card invitation
    question: How do I cancel a card invitation before it is claimed?
  phrasing_ops: 5
  slug: revolut-card-invitations-api
- baseURL: https://b2b.revolut.com/api/1.0
  baseurl_source: declared
  description: Manage cards issued for your business, freeze, unfreeze, lock, unlock, terminate and update card settings, such as spending limits and merchant controls. :::note - This feature is not available in San
  name: Revolut Cards API
  phrasing_intents:
  - id: getCards
    intent: List the organisation's cards
    question: Which cards does our organisation have issued?
  - id: createCard
    intent: Create a virtual card
    question: How do I issue a virtual card to a team member?
  - id: getCard
    intent: Get a card's details
    question: What are the details of a specific card?
  - id: updateCard
    intent: Update a card's settings
    question: Can I change the spending limits on an existing card?
  - id: deleteCard
    intent: Terminate a card
    question: How do I close a card permanently?
  - id: updateCardContacts
    intent: Replace a company card's contacts
    question: How do I change who shares a company card?
  - id: updateCardReferences
    intent: Update a card's reference names
    question: Can I attach a reference name to a company card?
  - id: freezeCard
    intent: Freeze a card temporarily
    question: How do I stop a card from being used temporarily?
  phrasing_ops: 12
  slug: revolut-cards-api
- baseURL: https://revx.revolut.com/api/1.0
  baseurl_source: declared
  description: Get Revolut X configuration for traded assets and pairs.
  name: Revolut Configuration API
  phrasing_intents:
  - id: getAllCurrencies
    intent: List exchange currencies
    question: Which currencies are supported on the Revolut X exchange?
  - id: getAllCurrencyPairs
    intent: List traded currency pairs
    question: What currency pairs can I trade on Revolut X?
  phrasing_ops: 2
  slug: revolut-configuration-api
- baseURL: https://b2b.revolut.com/api/1.0
  baseurl_source: declared
  description: Manage counterparties that you intend to transact with. Request and response examples can vary based on the account provider's location and type of the counterparty. For more information, see the guid
  name: Revolut Counterparties API
  phrasing_intents:
  - id: validateAccountName
    intent: Check a counterparty's name against bank records
    question: Is a counterparty's account name valid against their bank account details?
  - id: getCounterparties
    intent: List my saved counterparties
    question: Which people or businesses have I saved as counterparties?
  - id: addCounterparty
    intent: Add a new counterparty to pay
    question: How do I add a new person or company as a counterparty?
  - id: getCounterpartyCountries
    intent: List countries and currencies for counterparties
    question: Which countries and currencies are supported for new counterparties?
  - id: getCounterpartyRequirements
    intent: Check required fields for a counterparty
    question: What fields are required to create a counterparty in a given country?
  - id: getCounterparty
    intent: Get a counterparty's details
    question: What account details are saved for a specific counterparty?
  - id: deleteCounterparty
    intent: Delete a saved counterparty
    question: Can I remove a counterparty I no longer pay?
  - id: updateCounterpartyPaymentMethod
    intent: Update a counterparty's bank account address
    question: Can I change the address on a counterparty's bank account?
  phrasing_ops: 8
  slug: revolut-counterparties-api
- baseURL: https://merchant.revolut.com
  baseurl_source: declared
  description: The Customers resource in the Merchant API is a pivotal tool for tracking and managing customer-related transactions within your e-commerce or retail platform. This resource provides a structured appr
  name: Revolut Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to my account?
  - id: retrieveCustomerList
    intent: List my customers
    question: Which of my customers were created in a given date range?
  - id: retrieveCustomer
    intent: Get a customer's profile
    question: What details are stored for a specific customer?
  - id: updateCustomer
    intent: Update a customer's details
    question: How do I change a customer's phone number?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I remove a customer from my account?
  - id: retrievePaymentMethodList
    intent: List a customer's saved payment methods
    question: Which payment methods are saved for a customer?
  - id: retrievePaymentMethod
    intent: Get a customer's saved payment method
    question: What details are stored for one saved payment method?
  - id: updatePaymentMethod
    intent: Change where a payment method is saved
    question: Can I stop a saved card from being used for recurring charges?
  phrasing_ops: 9
  slug: revolut-customers-api
- baseURL: https://merchant.revolut.com
  baseurl_source: declared
  description: Endpoints that allow merchants to view customer payment disputes. It provides a robust framework with high-level states (e.g., `won`, `lost`, `needs_response`, `under_review`) and detailed substates (
  name: Revolut Disputes API
  phrasing_intents:
  - id: retrieveDisputeList
    intent: List chargeback disputes
    question: Which chargebacks has my account received?
  - id: retrieveDispute
    intent: Get a dispute
    question: What are the details of one chargeback?
  - id: acceptDispute
    intent: Accept a dispute
    question: How do I concede a chargeback?
  - id: uploadDisputeEvidence
    intent: Upload evidence for a dispute
    question: How do I attach proof to a chargeback?
  - id: challengeDispute
    intent: Challenge a dispute
    question: How do I fight a chargeback with evidence?
  phrasing_ops: 5
  slug: revolut-disputes-api
- baseURL: https://oba-auth.revolut.com
  baseurl_source: declared
  description: '*Domestic payments*, which you can use for local payments in the local currency of the user. :::note Revolut supports only GBP as local in the UK and EUR in Single Euro Payments Area (SEPA) countries.'
  name: Revolut Domestic payment API
  phrasing_intents:
  - id: CreateDomesticPaymentConsents
    intent: Request a consent to make domestic payments
    question: How do I get a user's consent to pay them money locally?
  - id: GetDomesticPaymentConsentsConsentId
    intent: Get a domestic payment consent
    question: What does a domestic payment consent contain?
  - id: GetDomesticPaymentConsentsConsentIdFundsConfirmation
    intent: Check funds for a domestic payment
    question: Do I have enough money in my account to pay someone locally?
  - id: CreateDomesticPayments
    intent: Make a domestic payment
    question: How do I pay someone in the same country and currency?
  - id: GetDomesticPaymentsDomesticPaymentId
    intent: Get a domestic payment
    question: Has my domestic payment gone through?
  phrasing_ops: 5
  slug: revolut-domestic-payment-api
- baseURL: https://oba-auth.revolut.com
  baseurl_source: declared
  description: '*Domestic scheduled payments*, which you can use for local payments in the local currency of the user. :::note Revolut supports only GBP as local in the UK and EUR in Single Euro Payments Area (SEPA) '
  name: Revolut Domestic scheduled payment API
  phrasing_intents:
  - id: CreateDomesticScheduledPaymentConsents
    intent: Consent to a local scheduled payment
    question: How do I get a customer's consent to a recurring local payment?
  - id: GetDomesticScheduledPaymentConsentsConsentId
    intent: Check a scheduled payment consent
    question: Has a scheduled payment consent been granted?
  - id: CreateDomesticScheduledPayments
    intent: Schedule a recurring domestic payment
    question: Can I schedule a regular weekly or monthly bank transfer to a recipient?
  - id: GetDomesticScheduledPaymentsDomesticScheduledPaymentId
    intent: Check a scheduled domestic payment
    question: Has my scheduled domestic payment gone through?
  phrasing_ops: 4
  slug: revolut-domestic-scheduled-payment-api
- baseURL: https://oba-auth.revolut.com
  baseurl_source: declared
  description: '*Domestic standing orders*, which you can use for local payments in the local currency of the user. :::note Revolut supports only GBP as local in the UK and EUR in Single Euro Payments Area (SEPA) cou'
  name: Revolut Domestic standing order API
  phrasing_intents:
  - id: CreateDomesticStandingOrderConsents
    intent: Create a domestic standing order consent
    question: How do I get a customer's consent to set up a recurring GBP or EUR payment?
  - id: GetDomesticStandingOrderConsentsConsentId
    intent: Get a domestic standing order consent
    question: What are the details of a domestic standing order consent I created?
  - id: CreateDomesticStandingOrders
    intent: Create a domestic standing order
    question: How do I set up a recurring domestic payment to a UK bank account?
  - id: GetDomesticStandingOrdersDomesticStandingOrderId
    intent: Get a domestic standing order
    question: Has my domestic standing order gone through?
  phrasing_ops: 4
  slug: revolut-domestic-standing-order-api
- baseURL: https://oba-auth.revolut.com
  baseurl_source: declared
  description: 'You can create a draft payment to initiate a payment on behalf of a user, and request the approval for the draft payment in the user account. Then, you can retrieve or delete a draft payment. :::note '
  name: Revolut Draft payment API
  phrasing_intents:
  - id: listDraftPayment
    intent: List draft payments
    question: Which draft payments have I created?
  - id: createDraftPayment
    intent: Create a draft payment
    question: How do I create a draft payment a user can approve?
  - id: deleteDraftPaymentTransfer
    intent: Delete a transfer from a draft payment
    question: Can I remove a transfer from a draft payment before the user approves it?
  - id: findDraftPayment
    intent: Retrieve a draft payment
    question: What are the details of one draft payment?
  - id: deleteDraftPayment
    intent: Delete a draft payment
    question: Can I delete a draft payment a user hasn't approved yet?
  phrasing_ops: 5
  slug: revolut-draft-payment-api
- baseURL: https://b2b.revolut.com/api/1.0
  baseurl_source: declared
  description: 'Get the list of all the expenses, or use the filters to narrow down the results. You can also get a specific expense, or get a receipt related to an expense by providing their respective IDs. :::note '
  name: Revolut Expenses API
  phrasing_intents:
  - id: getExpenses
    intent: List business expenses
    question: How do I pull all my business expenses?
  - id: getExpense
    intent: Get one business expense
    question: How do I look up a single expense by ID?
  - id: getExpenseReceipt
    intent: Download a receipt attached to an expense
    question: How do I download the receipt for an expense?
  phrasing_ops: 3
  slug: revolut-expenses-api
- baseURL: https://oba-auth.revolut.com
  baseurl_source: declared
  description: The File Payment API from Revolut — 6 operation(s) for file payment.
  name: Revolut File Payment API
  phrasing_intents:
  - id: GetFilePaymentConsentsConsentId
    intent: Get a file payment consent
    question: What does a file payment consent cover?
  - id: CreateFilePaymentConsents
    intent: Create a file payment consent
    question: How do I ask a customer to consent to a file payment?
  - id: GetFilePaymentConsentsConsentIdFile
    intent: Download a file payment consent's uploaded file
    question: Where is the CSV file I uploaded for a file payment consent?
  - id: CreateFilePaymentConsentsConsentIdFile
    intent: Upload a payment file for a consent
    question: How do I upload a CSV file of payments for a file payment consent?
  - id: CreateFilePayments
    intent: Submit a file payment
    question: How do I submit a batch of payments as a file payment?
  - id: GetFilePaymentsFilePaymentId
    intent: Get a file payment's state
    question: Has my file payment gone through?
  - id: GetFilePaymentsFilePaymentIdReportFile
    intent: Download a file payment's report
    question: Where do I get the individual payment results of a file payment?
  phrasing_ops: 7
  slug: revolut-file-payment-api
- baseURL: https://b2b.revolut.com/api/1.0
  baseurl_source: declared
  description: 'Retrieve information on exchange rates between currencies, buy and sell currencies. For more information, see the guides: [Exchange money](https://developer.revolut.com/docs/guides/manage-accounts/exc'
  name: Revolut Foreign exchange API
  phrasing_intents:
  - id: getRate
    intent: Get a sell exchange rate
    question: What is the sell rate from USD to EUR?
  - id: exchangeMoney
    intent: Exchange money between currencies
    question: How do I sell USD and buy EUR in one transaction?
  - id: getExchangeReasons
    intent: List exchange reasons required for FX
    question: Which exchange reasons do I need to provide when exchanging large amounts?
  phrasing_ops: 3
  slug: revolut-foreign-exchange-api
- baseURL: https://oba-auth.revolut.com
  baseurl_source: declared
  description: '*International payments*, which you can use for international SWIFT payments in all currencies that Revolut supports. As a regulated third party provider, you can use the provided endpoints to initiat'
  name: Revolut International payment API
  phrasing_intents:
  - id: CreateInternationalPaymentConsents
    intent: Request a customer's consent for an international payment
    question: How do I ask a customer to consent to an international SWIFT payment?
  - id: GetInternationalPaymentConsentsConsentId
    intent: Get an international payment consent
    question: What are the details of an international payment consent I created?
  - id: GetInternationalPaymentConsentsConsentIdFundsConfirmation
    intent: Check funds for an international payment consent
    question: Can I check that funds are available before the customer authorizes a payment?
  - id: CreateInternationalPayments
    intent: Make an international payment from a consent
    question: How do I send an actual international SWIFT payment from a customer's consent?
  - id: GetInternationalPaymentsInternationalPaymentId
    intent: Get an international payment
    question: Has my international payment gone through?
  phrasing_ops: 5
  slug: revolut-international-payment-api
- baseURL: https://oba-auth.revolut.com
  baseurl_source: declared
  description: '*International scheduled payments*, which you can use for international SWIFT payments in all currencies that Revolut supports. As a regulated third party provider, you can use the provided endpoints '
  name: Revolut International scheduled payment API
  phrasing_intents:
  - id: CreateInternationalScheduledPaymentConsents
    intent: Create a consent for international scheduled payments
    question: How do I get a user's consent to make international scheduled payments?
  - id: GetInternationalScheduledPaymentConsentsConsentId
    intent: Get an international scheduled payment consent
    question: What are the details of an international scheduled payment consent?
  - id: GetInternationalScheduledPaymentConsentsConsentIdFundsConfirmation
    intent: Check funds for an international scheduled payment
    question: Can I check whether funds are available before making a scheduled international payment?
  - id: CreateInternationalScheduledPayments
    intent: Schedule an international payment
    question: How do I schedule a recurring payment to a foreign account?
  - id: GetInternationalScheduledPaymentsInternationalScheduledPaymentId
    intent: Get an international scheduled payment
    question: Has my scheduled international payment gone through?
  phrasing_ops: 5
  slug: revolut-international-scheduled-payment-api
- baseURL: https://oba-auth.revolut.com
  baseurl_source: declared
  description: '*International standing orders*, which you can use for international SWIFT payments in all currencies that Revolut supports. As a regulated third party provider, you can use the provided endpoints to '
  name: Revolut International standing order API
  phrasing_intents:
  - id: CreateInternationalStandingOrderConsents
    intent: Create an international standing order consent
    question: How do I ask a customer to give me a standing order consent for international payments?
  - id: GetInternationalStandingOrderConsentsConsentId
    intent: Get an international standing order consent
    question: What are the details of an international standing order consent I created?
  - id: CreateInternationalStandingOrders
    intent: Create an international standing order
    question: How do I set up a recurring international payment?
  - id: GetInternationalStandingOrdersInternationalStandingOrderId
    intent: Get an international standing order
    question: Has my international standing order gone through?
  phrasing_ops: 4
  slug: revolut-international-standing-order-api
- baseURL: https://b2b.revolut.com/api/1.0
  baseurl_source: declared
  description: Manage accounting labels and label groups for your business. Create, retrieve, update, and delete label groups and labels that can be added to your financial records such as [expenses](https://develop
  name: Revolut Labels API
  phrasing_intents:
  - id: createLabelGroup
    intent: Create a label group
    question: How do I create a new group of labels for my expenses?
  - id: getLabelGroups
    intent: List label groups
    question: What label groups have I set up for my accounting?
  - id: getLabelGroup
    intent: Get a label group
    question: What labels are in a particular label group?
  - id: updateLabelGroup
    intent: Rename a label group
    question: Can I rename an existing label group?
  - id: deleteLabelGroup
    intent: Delete a label group
    question: How do I delete a label group I no longer use?
  - id: createLabel
    intent: Add a label to a group
    question: How do I add a new label to an existing label group?
  - id: getLabels
    intent: List labels in a label group
    question: What labels are in a specific label group?
  - id: updateLabel
    intent: Rename a transaction label
    question: How do I rename a label inside a label group?
  phrasing_ops: 9
  slug: revolut-labels-api
- baseURL: https://merchant.revolut.com
  baseurl_source: declared
  description: The Locations API is designed to help merchants manage multiple points of sale, including both **online storefronts** and **physical stores**. Registering locations lets you differentiate and group yo
  name: Revolut Locations API
  phrasing_intents:
  - id: createLocation
    intent: Create a merchant location
    question: How do I add a new online or physical location for my business?
  - id: retrieveLocationList
    intent: List merchant locations
    question: Which online and physical locations does my merchant have?
  - id: retrieveLocation
    intent: Get a merchant location
    question: What are the details of one specific location?
  - id: updateLocation
    intent: Update a merchant location
    question: Can I change the details of an existing location?
  - id: deleteLocation
    intent: Delete a merchant location
    question: How do I remove a location I no longer use?
  phrasing_ops: 5
  slug: revolut-locations-api
- baseURL: https://revx.revolut.com/api/1.0
  baseurl_source: declared
  description: Retrieve real-time and historical market data for Revolut X.
  name: Revolut Market Data API
  phrasing_intents:
  - id: getOrderBook
    intent: Get the order book for a trading pair
    question: What are the current bids and asks for BTC-USD?
  - id: getCandles
    intent: Get OHLCV candles for a trading pair
    question: What were the open, high, low and close prices for BTC-USD last week?
  - id: getTicker
    intent: Get latest market data for all trading pairs
    question: What is the best bid, ask and last traded price for every trading pair?
  phrasing_ops: 3
  slug: revolut-market-data-api
- baseURL: https://merchant.revolut.com
  baseurl_source: declared
  description: The Orders resource in the Merchant API offers a comprehensive solution for managing the lifecycle of orders within your e-commerce or retail platform. Designed to streamline order processing, this re
  name: Revolut Orders API
  phrasing_intents:
  - id: createOrder
    intent: Create a merchant order
    question: How do I create an order to take a payment for a product?
  - id: retrieveOrderList
    intent: List my merchant orders
    question: Which orders have I created in Revolut Merchant?
  - id: retrieveOrder
    intent: Get a merchant order's details
    question: What are the full details of one order I created?
  - id: updateOrder
    intent: Update a merchant order
    question: Can I change the amount or description of an order after creating it?
  - id: incrementAuthorisation
    intent: Increase the authorised amount on a pre-authorised order
    question: How do I charge a hotel guest for extra minibar items on a pre-authorised order?
  - id: captureOrder
    intent: Capture funds on an uncaptured order
    question: How do I capture the funds of an order after a customer pays?
  - id: cancelOrder
    intent: Cancel an uncaptured order
    question: How do I cancel an order that hasn't been captured yet?
  - id: refundOrder
    intent: Refund a completed order
    question: How do I refund a customer's completed order?
  phrasing_ops: 18
  slug: revolut-orders-api
- baseURL: https://merchant.revolut.com
  baseurl_source: declared
  description: Other operations that can be done with the Merchant API.
  name: Revolut Other API
  phrasing_intents:
  - id: registerAddressValidationEndpoint
    intent: Register an address validation endpoint
    question: How do I let Fast checkout validate a shipping address?
  - id: retrieveSynchronousWebhookList
    intent: List synchronous webhooks
    question: Which address validation endpoints are registered for Fast checkout?
  - id: deleteSynchronousWebhook
    intent: Delete a synchronous webhook
    question: How do I stop Fast checkout from validating addresses through a webhook?
  phrasing_ops: 3
  slug: revolut-other-api
- baseURL: https://ramp-partners.revolut.com/partners/api/2.0
  baseurl_source: declared
  description: 'The **Partners** endpoints let you poll different exchange rates, display them on your website and compare them with other providers. For more details, see the guides: [Leverage the Crypto Ramp API](h'
  name: Revolut Partners API
  phrasing_intents:
  - id: retrieve-configuration
    intent: Get Ramp fiat, crypto and limits
    question: Which fiat currencies and crypto tokens does Ramp support, and what are the limits?
  - id: retrieve-an-order-quote
    intent: Get a crypto buy quote
    question: What will a customer pay in crypto for a given fiat amount?
  - id: retrieve-a-redirect-url
    intent: Get a Ramp buy redirect URL
    question: How do I send a customer to the Ramp app to buy crypto?
  - id: retrieve-an-order
    intent: Get a crypto onramp order
    question: Has a customer's crypto order gone through?
  - id: retrieve-all-orders
    intent: List crypto onramp orders
    question: Which crypto orders did I receive this week?
  phrasing_ops: 5
  slug: revolut-partners-api
- baseURL: https://b2b.revolut.com/api/1.0
  baseurl_source: declared
  description: 'Payment drafts let you prepare payments for future processing, prepare payments that require an approval, or prepare bulk or scheduled payments. Simply create a draft, and when you''re ready, [send it '
  name: Revolut Payment drafts API
  phrasing_intents:
  - id: getPaymentDrafts
    intent: List payment drafts
    question: Which payment drafts have I saved but not sent?
  - id: createPaymentDraft
    intent: Create a payment draft
    question: How do I save a batch of payments as a draft before sending them?
  - id: getPaymentDraft
    intent: Get a payment draft
    question: What payments are in a particular draft?
  - id: deletePaymentDraft
    intent: Delete a payment draft
    question: Can I delete a draft I no longer want to send?
  - id: updatePaymentDraft
    intent: Update a payment draft's title or schedule
    question: Can I change the title on a payment draft?
  - id: addPaymentDraftPayment
    intent: Add a payment to a draft
    question: How do I add another recipient to an existing payment draft?
  - id: updatePaymentDraftPayment
    intent: Update a payment in a draft
    question: Can I change the amount of one payment inside a draft?
  - id: deletePaymentDraftPayment
    intent: Remove a payment from a draft
    question: Can I take one payment out of a draft without deleting the draft?
  phrasing_ops: 8
  slug: revolut-payment-drafts-api
- baseURL: https://merchant.revolut.com
  baseurl_source: declared
  description: Operations for managing payment intents in the push payments to Revolut Terminal flow. A **payment intent** represents the intention to complete payment for a specific order on a specific Revolut Term
  name: Revolut Payment intents API
  phrasing_intents:
  - id: createPaymentIntent
    intent: Push a payment to a Revolut Terminal
    question: How do I send a customer's payment to a Revolut Terminal?
  - id: retrievePaymentIntent
    intent: Check a payment intent's status
    question: Has the customer finished paying on the terminal yet?
  - id: cancelPaymentIntent
    intent: Cancel a pending payment intent
    question: Can I cancel a payment intent before the customer pays?
  phrasing_ops: 3
  slug: revolut-payment-intents-api
- baseURL: https://merchant.revolut.com
  baseurl_source: declared
  description: Payment operations enable you to initiate payments, or track payment status transitions. You can use the ID of the payment to retrieve information about a specific payment. :::info For more informatio
  name: Revolut Payments API
  phrasing_intents:
  - id: payOrder
    intent: Pay for an order with a saved card
    question: How do I charge a customer's saved card to pay an order?
  - id: retrievePaymentList
    intent: List payments on an order
    question: What payments have been made on a saved order?
  - id: retrievePaymentDetails
    intent: Get a payment's details
    question: What is the status of a specific payment?
  phrasing_ops: 3
  slug: revolut-payments-api
- baseURL: https://b2b.revolut.com/api/1.0
  baseurl_source: declared
  description: Use payout links to send money without having to request full banking details of the recipient. The recipient must claim the money before the link expires. :::note This feature is available in the UK,
  name: Revolut Payout links API
  phrasing_intents:
  - id: createPayoutLink
    intent: Create a payout link
    question: How do I send money to someone without their bank details?
  - id: getPayoutLinks
    intent: List payout links
    question: Which payout links have I created?
  - id: getPayoutLink
    intent: Get a payout link
    question: What are the details of a specific payout link?
  - id: cancelPayoutLink
    intent: Cancel an unclaimed payout link
    question: Can I cancel a payout link before anyone claims it?
  - id: getTransferReasons
    intent: List transfer reasons for payouts
    question: Which transfer reasons do I need to provide for a payout to certain countries?
  phrasing_ops: 5
  slug: revolut-payout-links-api
- baseURL: https://merchant.revolut.com
  baseurl_source: declared
  description: 'Endpoints for retrieving information about payouts, allowing merchants to access details of funds withdrawn from their Merchant account to external bank accounts. Merchants can use these endpoints to '
  name: Revolut Payouts API
  phrasing_intents:
  - id: retrievePayoutList
    intent: List payouts from my merchant account
    question: Which payouts have I sent from my merchant account?
  - id: retrievePayout
    intent: Get a payout's details
    question: What are the details of one payout?
  phrasing_ops: 2
  slug: revolut-payouts-api
- baseURL: https://revx.revolut.com/api/1.0
  baseurl_source: declared
  conformant_ops: 1
  description: Get Revolut X real time public market data.
  name: Revolut Public Market Data API
  phrasing_intents:
  - id: getLastTrades
    intent: List the latest 100 crypto trades
    question: What were the most recent trades on Revolut X?
  - id: getPublicOrderBook
    intent: Get the crypto order book for a pair
    question: What are the current bids and asks for BTC-USD?
  phrasing_ops: 2
  slug: revolut-public-market-data-api
- baseURL: https://merchant.revolut.com
  baseurl_source: declared
  description: 'Use **Report runs** operations to generate CSV reports of your Merchant account transactions. Choose from the following report types based on your use case: | Report type | Description | | -----------'
  name: Revolut Report runs API
  phrasing_intents:
  - id: createReportRun
    intent: Generate a report of transactions
    question: How do I generate a CSV report of my transactions?
  - id: retrieveReportRun
    intent: Check a report run's status
    question: Has my report finished generating?
  - id: downloadReportFile
    intent: Download a generated report file
    question: How do I download the CSV file from a completed report run?
  phrasing_ops: 3
  slug: revolut-report-runs-api
- baseURL: https://b2b.revolut.com/api/1.0
  baseurl_source: declared
  description: 'The Simulations API is only available in the Sandbox environment. It lets you simulate certain events that are otherwise only possible in the production environment, such as your account''s top-up and '
  name: Revolut Simulations API
  phrasing_intents:
  - id: simulateTransferStateUpdate
    intent: Change a transfer's state in sandbox
    question: How do I mark a test transfer as completed?
  - id: simulateTopUp
    intent: Top up an account in sandbox
    question: How do I add money to my test account?
  phrasing_ops: 2
  slug: revolut-simulations-api
- baseURL: https://merchant.revolut.com
  baseurl_source: declared
  description: The Subscriptions API provides a complete solution for creating and managing recurring billing for your customers. You can automatically charge customers on flexible billing cycles, manage sophisticat
  name: Revolut Subscriptions API
  phrasing_intents:
  - id: createSubscriptionPlan
    intent: Create a subscription plan
    question: How do I create a subscription plan with a trial period?
  - id: retrieveSubscriptionPlanList
    intent: List subscription plans
    question: Which subscription plans are configured on my merchant account?
  - id: retrieveSubscriptionPlan
    intent: Retrieve a subscription plan
    question: What pricing variations and billing phases does a subscription plan have?
  - id: createSubscription
    intent: Create a subscription for a customer
    question: How do I sign a customer up for a subscription plan variation?
  - id: retrieveSubscriptionList
    intent: List subscriptions
    question: Which subscriptions exist on my merchant account?
  - id: retrieveSubscription
    intent: Retrieve a subscription
    question: What is the current state of a subscription?
  - id: updateSubscription
    intent: Update a subscription's external reference
    question: How do I correct the external reference on a subscription?
  - id: changeSubscriptionPlan
    intent: Switch a subscription to another plan variation
    question: How do I upgrade a customer to a higher-tier plan variation?
  phrasing_ops: 17
  slug: revolut-subscriptions-api
- baseURL: https://b2b.revolut.com/api/1.0
  baseurl_source: declared
  description: Manage tax rates for your business. Create, retrieve, update, and delete tax rates that can be assigned to your financial records such as [expenses](https://developer.revolut.com/docs/guides/manage-ac
  name: Revolut Tax rates API
  phrasing_intents:
  - id: createTaxRate
    intent: Add a tax rate
    question: How do I add a new tax rate for my expenses?
  - id: getTaxRates
    intent: List tax rates
    question: What tax rates can I apply to my expenses?
  - id: getTaxRate
    intent: Get a tax rate
    question: What percentage is a given tax rate?
  - id: updateTaxRate
    intent: Rename a tax rate
    question: Can I rename an existing tax rate?
  - id: deleteTaxRate
    intent: Delete a tax rate
    question: How do I remove a tax rate I no longer use?
  phrasing_ops: 5
  slug: revolut-tax-rates-api
- baseURL: https://b2b.revolut.com/api/1.0
  baseurl_source: declared
  description: 'Retrieve information on existing team members of your organisation, delete team members, and invite new members. For more information, see the guides: [Manage team members](https://developer.revolut.c'
  name: Revolut Team members API
  phrasing_intents:
  - id: getTeamMembers
    intent: List team members
    question: Who are the members of my business team?
  - id: inviteTeamMember
    intent: Invite a new team member
    question: How do I add a new person to my business team?
  - id: deleteTeamMember
    intent: Remove a team member
    question: How do I take someone off my business team?
  - id: getRoles
    intent: List team roles
    question: What roles are available for my team?
  phrasing_ops: 4
  slug: revolut-team-members-api
- baseURL: https://merchant.revolut.com
  baseurl_source: declared
  description: Operations for managing Revolut Terminal devices and push payment integrations with Point of Sale (POS) systems. The Terminals API enables POS software providers to integrate with Revolut Terminal dev
  name: Revolut Terminals API
  phrasing_intents:
  - id: retrieveTerminalList
    intent: List terminals at a location
    question: Which terminals are available at my location?
  phrasing_ops: 1
  slug: revolut-terminals-api
- baseURL: https://revx.revolut.com/api/1.0
  baseurl_source: declared
  description: 'Retrieve Revolut X trade history and execution details: view public market trades or your specific private trade executions (fills).'
  name: Revolut Trades API
  phrasing_intents:
  - id: getAllTrades
    intent: Get public trade history for a symbol
    question: What has been traded on the public book for BTC-USD?
  - id: getPrivateTrades
    intent: Get my own trade history
    question: Which trades have I personally filled?
  phrasing_ops: 2
  slug: revolut-trades-api
- baseURL: https://b2b.revolut.com/api/1.0
  baseurl_source: declared
  description: 'Get the details of your transactions. :::note An incoming or outgoing payment is represented as a transaction. ::: For more information, see the guides: [Retrieve transactions](https://developer.revol'
  name: Revolut Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: List a user's transactions
    question: How do I pull a user's transaction history from Revolut?
  - id: getTransaction
    intent: Get a transaction's details
    question: How can I look up a card payment by its transaction ID?
  - id: GetAccountsAccountIdDirectDebits
    intent: List an account's direct debits
    question: How do I get the direct debit mandates on a user's account?
  - id: GetAccountsAccountIdStandingOrders
    intent: List an account's standing orders
    question: What standing orders does a user have set up?
  - id: GetAccountsAccountIdTransactions
    intent: List an account's recent transactions
    question: How do I get the recent transactions for a user's account?
  phrasing_ops: 5
  slug: revolut-transactions-api
- baseURL: https://b2b.revolut.com/api/1.0
  baseurl_source: declared
  description: 'Move funds in the same currency between accounts of your business, or make payments to your counterparties. For more details, see the guides: [Send money](https://developer.revolut.com/docs/guides/man'
  name: Revolut Transfers API
  phrasing_intents:
  - id: getExchangeReasons
    intent: List exchange reasons for foreign exchange
    question: Which exchange reasons do I need to provide when exchanging money?
  - id: createPayment
    intent: Send a payment to another account or card
    question: How do I pay another business or personal account with a reference?
  - id: getIndicativeQuote
    intent: Estimate fees and delivery time for a payment
    question: What would the fees and exchange rate be for a payment before I send it?
  - id: getPaymentRequirements
    intent: Check which fields a payment destination requires
    question: Which fields become required for a payment to a specific destination?
  - id: createTransfer
    intent: Move money between business accounts
    question: How do I move funds between my own business accounts?
  - id: getTransferReasons
    intent: List transfer reasons for payments
    question: Which transfer reasons do I need to provide for a payment?
  phrasing_ops: 6
  slug: revolut-transfers-api
- baseURL: https://ramp-partners.revolut.com/partners/api/2.0
  baseurl_source: declared
  description: A webhook (also called a web callback) allows your system to receive an event from Ramp immediately after it happens. With the **Webhooks** endpoints, you can create, update, delete, and retrieve webh
  name: Revolut Webhooks API
  phrasing_intents:
  - id: retrieve-a-webhook
    intent: Get a webhook's details (Ramp API)
    question: How do I see the URL and events of a webhook I set up through the Ramp API?
  - id: update-a-webhook
    intent: Update a webhook (Ramp API)
    question: How do I change the URL a Ramp webhook posts to?
  - id: delete-a-webhook
    intent: Delete a webhook (Ramp API)
    question: How do I stop Ramp from sending events to a webhook URL?
  - id: retrieve-a-list-of-webhooks
    intent: List my webhooks (Ramp API)
    question: Which webhooks am I subscribed to on the Ramp platform?
  - id: create-a-webhook
    intent: Create a webhook (Ramp API)
    question: How do I get Ramp to push payment and order events to my URL?
  - id: createWebhook
    intent: Create a webhook (Merchant API)
    question: How do I register a webhook URL so the Merchant API pushes event notifications to it?
  - id: retrieveWebhookList
    intent: List my Merchant API webhooks
    question: Which Merchant API webhooks am I currently subscribed to?
  - id: retrieveWebhook
    intent: Get a webhook's details (Merchant API)
    question: How do I see the signing secret of a Merchant API webhook?
  phrasing_ops: 11
  slug: revolut-webhooks-api
- baseURL: https://b2b.revolut.com/api/1.0
  baseurl_source: declared
  description: ':::warning This is the v1 of the Webhooks API. This version is deprecated. For the latest version of the API, see [Webhooks (v2)](https://developer.revolut.com/docs/api/business#tag-webhooks-v2). ::: '
  name: Revolut Webhooks (v1) (deprecated) API
  phrasing_intents:
  - id: getWebhookV1
    intent: Get the webhook URL
    question: What URL is my account's webhook currently set to?
  - id: setUpWebhook
    intent: Set a webhook URL
    question: How do I start receiving event notifications by posting them to my own URL?
  - id: deleteWebhookV1
    intent: Delete the webhook URL
    question: How do I stop event notifications being sent to a URL I no longer use?
  phrasing_ops: 3
  slug: revolut-webhooks-v1-deprecated-api
- baseURL: https://b2b.revolut.com/api/1.0
  baseurl_source: declared
  description: :::note This is the latest version of the Webhooks API, v2. For the previous version of the API, see [Webhooks (v1) (deprecated)](https://developer.revolut.com/docs/api/business#tag-webhooks-v1-deprec
  name: Revolut Webhooks (v2) API
  phrasing_intents:
  - id: createWebhook
    intent: Subscribe a URL to event notifications
    question: How do I start receiving payment or transaction events at my own URL?
  - id: getWebhooks
    intent: List my webhooks
    question: Which webhooks do I have set up to receive event notifications?
  - id: getWebhook
    intent: Get one webhook's details
    question: What URL and events does a specific webhook use?
  - id: updateWebhook
    intent: Change a webhook's URL or events
    question: Can I point an existing webhook at a new URL?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop event notifications going to a URL I no longer use?
  - id: rotateWebhookSigningSecret
    intent: Rotate a webhook's signing secret
    question: How do I rotate the signing secret on a webhook?
  - id: getFailedWebhookEvents
    intent: List a webhook's failed events
    question: Why haven't my webhook events been delivered, and which ones failed?
  phrasing_ops: 7
  slug: revolut-webhooks-v2-api
- baseURL: https://partner.wallet.revolut.com
  baseurl_source: declared
  description: Pre-release preview (2026-07-01) of the Revolut Wallet Partner API, which lets onboarded partners create and manage passes in Revolut Wallet. Published by Revolut in the revolut-engineering/revolut-op
  name: Revolut Wallet Partner API
  phrasing_intents:
  - id: createPass
    intent: Create a pass in Revolut Wallet
    question: How do I add a new loyalty card or ticket to Revolut Wallet?
  - id: pushPassUpdate
    intent: Push an update to a pass
    question: How do I push a new version of a pass to every holder's wallet?
  - id: createTemplate
    intent: Create a pass template
    question: How do I define a reusable template for loyalty cards or boarding passes?
  - id: listTemplates
    intent: List pass templates
    question: Which pass templates have I created and what state are they in?
  - id: updateTemplate
    intent: Replace a pass template
    question: How do I replace a pass template with its latest content?
  - id: getTemplate
    intent: Retrieve a pass template
    question: What is the current state and content of one of my pass templates?
  - id: activateTemplate
    intent: Activate a pass template
    question: How do I make a draft pass template available for creating passes?
  - id: terminateTemplate
    intent: Terminate a pass template
    question: How do I retire a pass template so no new passes can be created from it?
  phrasing_ops: 8
  slug: revolut-wallet-partner-api
- baseURL: https://passes.partner.example/revolut-wallet
  baseurl_source: declared
  description: Auto-apply loyalty cards to Revolut-card transactions. :::warning [Pre-release preview] This is a pre-release preview of upcoming documentation. The features, workflows, and UI described here are subj
  name: Revolut Loyalty API
  slug: revolut-loyalty-api
- baseURL: https://passes.partner.example/revolut-wallet
  baseurl_source: declared
  description: Return the current state of a pass on request. :::warning [Pre-release preview] This is a pre-release preview of upcoming documentation. The features, workflows, and UI described here are subject to c
  name: Revolut [PREVIEW] Passes API
  slug: revolut-preview-passes-api
- baseURL: https://partner.wallet.revolut.com
  baseurl_source: declared
  description: Create, update, and manage the pass templates that give passes their branding, barcodes, layout, and default behaviour. :::warning [Pre-release preview] This is a pre-release preview of upcoming docum
  name: Revolut [PREVIEW] Templates API
  slug: revolut-preview-templates-api
- baseURL: https://passes.partner.example/revolut-wallet
  baseurl_source: declared
  description: Return what a Revolut-card transaction produced. :::warning [Pre-release preview] This is a pre-release preview of upcoming documentation. The features, workflows, and UI described here are subject to
  name: Revolut [PREVIEW] Transaction outcomes API
  slug: revolut-preview-transaction-outcomes-api
artifact_total: 275
asyncapis:
- description: ''
  name: Revolut Webhooks
  slug: revolut-webhooks
collections:
- collection_type: open
  name: Business Accounting API
  slug: open-revolut-accounting-api
- collection_type: open
  name: Business Accounting Accounting categories API
  slug: open-revolut-accounting-categories-api
- collection_type: open
  name: Business Accounting Accounts API
  slug: open-revolut-accounts-api
- collection_type: open
  name: Business Accounting Apple Pay merchant registration API
  slug: open-revolut-apple-pay-merchant-registration-api
- collection_type: open
  name: Business Accounting Applications API
  slug: open-revolut-applications-api
- collection_type: open
  name: Business Accounting Balance API
  slug: open-revolut-balance-api
- collection_type: open
  name: Business Accounting Card invitations API
  slug: open-revolut-card-invitations-api
- collection_type: open
  name: Business Accounting Cards API
  slug: open-revolut-cards-api
- collection_type: open
  name: Business Accounting Configuration API
  slug: open-revolut-configuration-api
- collection_type: open
  name: Business Accounting Counterparties API
  slug: open-revolut-counterparties-api
- collection_type: open
  name: Business Accounting Customers API
  slug: open-revolut-customers-api
- collection_type: open
  name: Business Accounting Disputes API
  slug: open-revolut-disputes-api
- collection_type: open
  name: Business Accounting Domestic payment API
  slug: open-revolut-domestic-payment-api
- collection_type: open
  name: Business Accounting Domestic scheduled payment API
  slug: open-revolut-domestic-scheduled-payment-api
- collection_type: open
  name: Business Accounting Domestic standing order API
  slug: open-revolut-domestic-standing-order-api
- collection_type: open
  name: Business Accounting Draft payment API
  slug: open-revolut-draft-payment-api
- collection_type: open
  name: Business Accounting Expenses API
  slug: open-revolut-expenses-api
- collection_type: open
  name: Business Accounting File Payment API
  slug: open-revolut-file-payment-api
- collection_type: open
  name: Business Accounting Foreign exchange API
  slug: open-revolut-foreign-exchange-api
- collection_type: open
  name: Business Accounting International payment API
  slug: open-revolut-international-payment-api
- collection_type: open
  name: Business Accounting International scheduled payment API
  slug: open-revolut-international-scheduled-payment-api
- collection_type: open
  name: Business Accounting International standing order API
  slug: open-revolut-international-standing-order-api
- collection_type: open
  name: Business Accounting Labels API
  slug: open-revolut-labels-api
- collection_type: open
  name: Business Accounting Locations API
  slug: open-revolut-locations-api
- collection_type: open
  name: Business Accounting Market Data API
  slug: open-revolut-market-data-api
- collection_type: open
  name: Business Accounting Orders API
  slug: open-revolut-orders-api
- collection_type: open
  name: Business Accounting Other API
  slug: open-revolut-other-api
- collection_type: open
  name: Business Accounting Partners API
  slug: open-revolut-partners-api
- collection_type: open
  name: Business Accounting Payment drafts API
  slug: open-revolut-payment-drafts-api
- collection_type: open
  name: Business Accounting Payment intents API
  slug: open-revolut-payment-intents-api
- collection_type: open
  name: Business Accounting Payments API
  slug: open-revolut-payments-api
- collection_type: open
  name: Business Accounting Payout links API
  slug: open-revolut-payout-links-api
- collection_type: open
  name: Business Accounting Payouts API
  slug: open-revolut-payouts-api
- collection_type: open
  name: Business Accounting Public Market Data API
  slug: open-revolut-public-market-data-api
- collection_type: open
  name: Business Accounting Report runs API
  slug: open-revolut-report-runs-api
- collection_type: open
  name: Business Accounting Simulations API
  slug: open-revolut-simulations-api
- collection_type: open
  name: Business Accounting Subscriptions API
  slug: open-revolut-subscriptions-api
- collection_type: open
  name: Business Accounting Tax rates API
  slug: open-revolut-tax-rates-api
- collection_type: open
  name: Business Accounting Team members API
  slug: open-revolut-team-members-api
- collection_type: open
  name: Business Accounting Terminals API
  slug: open-revolut-terminals-api
- collection_type: open
  name: Business Accounting Trades API
  slug: open-revolut-trades-api
- collection_type: open
  name: Business Accounting Transactions API
  slug: open-revolut-transactions-api
- collection_type: open
  name: Business Accounting Transfers API
  slug: open-revolut-transfers-api
- collection_type: open
  name: Business Accounting Webhooks API
  slug: open-revolut-webhooks-api
- collection_type: open
  name: Business Accounting Webhooks (v1) (deprecated) API
  slug: open-revolut-webhooks-v1-deprecated-api
- collection_type: open
  name: Business Accounting Webhooks (v2) API
  slug: open-revolut-webhooks-v2-api
common:
- group: build
  href: https://artifacts.apis.io/revolut/integrations/revolut-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/revolut-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/revolut/rules/revolut-rules.yml
  title: ''
  type: Spectral
  url: rules/revolut-rules.yml
- group: design
  href: https://artifacts.apis.io/revolut/json-ld/revolut-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/revolut-context.jsonld
- group: design
  href: https://artifacts.apis.io/revolut/vocabulary/revolut-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/revolut-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/revolut/hosts/revolut-hosts.yml
  title: ''
  type: Hosts
  url: hosts/revolut-hosts.yml
- group: other
  href: https://artifacts.apis.io/revolut/vendors/revolut-vendors.yml
  title: ''
  type: Vendors
  url: vendors/revolut-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.revolut.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.revolut.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/revolut/scopes/revolut-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/revolut-scopes.yml
- group: company
  title: ''
  type: Blog
  url: https://www.revolut.com/blog/
- group: operate
  href: https://artifacts.apis.io/revolut/rate-limits/revolut-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/revolut-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.revolut.com/en-US/business/business-account-plans/
- group: commercial
  href: https://artifacts.apis.io/revolut/plans/revolut-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/revolut-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/revolut/capabilities/revolut-capability-edges.yml
  title: Revolut Business Capability Map
  type: CapabilityMap
  url: capabilities/revolut-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/revolut-engineering/revolut-openapi/issues
- group: other
  href: https://artifacts.apis.io/revolut/overlays/revolut-business-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/revolut-business-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.revolut.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.revolut.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.revolut.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.revolut.com/docs/guides
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/revolut-engineering
- group: company
  title: ''
  type: Website
  url: https://www.revolut.com/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/revolut-engineering/revolut-openapi
- group: auth
  href: https://artifacts.apis.io/revolut/authentication/revolut-authentication.yml
  title: ''
  type: Authentication
  url: authentication/revolut-authentication.yml
- group: design
  href: https://artifacts.apis.io/revolut/conventions/revolut-conventions.yml
  title: ''
  type: Conventions
  url: conventions/revolut-conventions.yml
- group: design
  href: https://artifacts.apis.io/revolut/conventions/revolut-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/revolut-conventions.yml
- group: design
  href: https://artifacts.apis.io/revolut/errors/revolut-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/revolut-problem-types.yml
- group: design
  href: https://artifacts.apis.io/revolut/lifecycle/revolut-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/revolut-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/revolut/lifecycle/revolut-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/revolut-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/revolut/changelog/revolut-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/revolut-changelog.yml
- group: design
  href: https://artifacts.apis.io/revolut/conformance/revolut-conformance.yml
  title: ''
  type: Conformance
  url: conformance/revolut-conformance.yml
- group: auth
  href: https://artifacts.apis.io/revolut/conformance/revolut-conformance.yml
  title: ''
  type: Compliance
  url: conformance/revolut-conformance.yml
- group: design
  href: https://artifacts.apis.io/revolut/data-model/revolut-data-model.yml
  title: ''
  type: DataModel
  url: data-model/revolut-data-model.yml
- group: start
  href: https://artifacts.apis.io/revolut/sandbox/revolut-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/revolut-sandbox.yml
- group: design
  href: https://artifacts.apis.io/revolut/asyncapi/revolut-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/revolut-webhooks.yml
- group: build
  href: https://artifacts.apis.io/revolut/packages/revolut-packages.yml
  title: ''
  type: Packages
  url: packages/revolut-packages.yml
- group: build
  href: https://artifacts.apis.io/revolut/packages/revolut-packages.yml
  title: ''
  type: SDKs
  url: packages/revolut-packages.yml
- group: agent
  href: https://artifacts.apis.io/revolut/mcp/revolut-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/revolut-mcp.yml
- group: agent
  href: https://artifacts.apis.io/revolut/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/revolut/well-known/revolut-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/revolut-well-known.yml
- group: auth
  href: https://artifacts.apis.io/revolut/well-known/revolut-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/revolut-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.revolut.com/responsible-disclosure-program
- group: auth
  href: https://artifacts.apis.io/revolut/security/revolut-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/revolut-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/revolut/security/revolut-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revolut-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/revolut/agentic-access/revolut-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/revolut-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/revolut/privacy/revolut-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/revolut-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/revolut-engineering/revolut-agent-skills
created: '2026-07-17'
description: 'Revolut is a global financial technology company providing banking, payments, cards, foreign exchange, savings, and crypto services to retail and business customers. Its developer platform publishes several distinct REST APIs: the Business API (accounts, transfers, payments, counterparties, cards, webhooks), the Merchant API (online card acquiring, orders, captures, refunds, subscriptions), the Open Banking API (UK Open Banking / PSD2 account information and payment initiation, FAPI-secured with detached JWS), the Crypto Ramp API (fiat-to-crypto on/off ramp for partners), and the Revolut X crypto exchange API (balances, orders, trades, market data). Revolut publishes official OpenAPI specifications and Agent Skills on GitHub.'
finops:
- has_sources: true
  method: derived
  name: Revolut Finops
  primary_unit: subscription
  service_category: ''
  slug: revolut-finops
  template: false
image: https://assets.revolut.com/assets/revolut-app-icons/Developer.png
json_schemas:
- name: AccountBalance
  property_count: 0
  slug: revolut-account-balance
- name: Account
  property_count: 8
  slug: revolut-account
- name: AccountingCategoryResponse
  property_count: 6
  slug: revolut-accounting-category-response
- name: AllTradesPaginatedResponse
  property_count: 2
  slug: revolut-all-trades-paginated-response
- name: Candle
  property_count: 6
  slug: revolut-candle
- name: CardCreatedResponse
  property_count: 19
  slug: revolut-card-created-response
- name: CardInvitationCreatedResponse
  property_count: 14
  slug: revolut-card-invitation-created-response
- name: CardInvitationResponse
  property_count: 16
  slug: revolut-card-invitation-response
- name: CardInvitationUpdatedResponse
  property_count: 15
  slug: revolut-card-invitation-updated-response
- name: CardReferences
  property_count: 0
  slug: revolut-card-references
- name: CardResponse
  property_count: 20
  slug: revolut-card-response
- name: ClientTrade
  property_count: 16
  slug: revolut-client-trade
- name: Config
  property_count: 6
  slug: revolut-config
- name: CounterpartyCountriesResponse
  property_count: 1
  slug: revolut-counterparty-countries-response
- name: CounterpartyRequirementsResponse
  property_count: 1
  slug: revolut-counterparty-requirements-response
- name: Counterparty
  property_count: 10
  slug: revolut-counterparty
- name: CreateAccountingCategoryRequest
  property_count: 3
  slug: revolut-create-accounting-category-request
- name: CreateCounterpartyRequest
  property_count: 24
  slug: revolut-create-counterparty-request
- name: CreateLabelGroupRequest
  property_count: 2
  slug: revolut-create-label-group-request
- name: CreatePassResult
  property_count: 2
  slug: revolut-create-pass-result
- name: CreatePaymentDraftRequest
  property_count: 3
  slug: revolut-create-payment-draft-request
- name: CreateTaxRateRequest
  property_count: 2
  slug: revolut-create-tax-rate-request
- name: CreateWebhookRequest
  property_count: 2
  slug: revolut-create-webhook-request
- name: CurrenciesResponse
  property_count: 0
  slug: revolut-currencies-response
- name: CurrencyPairsResponse
  property_count: 0
  slug: revolut-currency-pairs-response
- name: Currency
  property_count: 0
  slug: revolut-currency
- name: Customer
  property_count: 6
  slug: revolut-customer-created
- name: Customer-Payment-Methods-v2
  property_count: 1
  slug: revolut-customer-payment-methods-v2
- name: Customer update
  property_count: 4
  slug: revolut-customer-update-v2
- name: Customer
  property_count: 7
  slug: revolut-customer-v3
- name: Dispute-Challenge
  property_count: 3
  slug: revolut-dispute-challenge
- name: Dispute-Evidence-Creation
  property_count: 1
  slug: revolut-dispute-evidence-creation
- name: Dispute-Evidence
  property_count: 1
  slug: revolut-dispute-evidence
- name: Dispute
  property_count: 11
  slug: revolut-dispute
- name: Disputes
  property_count: 0
  slug: revolut-disputes
- name: DraftPaymentListResponse
  property_count: 2
  slug: revolut-draft-payment-list-response
- name: DraftPaymentResponse
  property_count: 4
  slug: revolut-draft-payment-response
- name: EmptyBody
  property_count: 0
  slug: revolut-empty-body
- name: ExchangeRateResponse
  property_count: 5
  slug: revolut-exchange-rate-response
- name: ExchangeReasons
  property_count: 0
  slug: revolut-exchange-reasons
- name: ExchangeRequest
  property_count: 5
  slug: revolut-exchange-request
- name: ExchangeResponse
  property_count: 6
  slug: revolut-exchange-response
- name: Expense
  property_count: 14
  slug: revolut-expense
- name: GetApplicationResponse
  property_count: 9
  slug: revolut-get-application-response
- name: IndicativeQuoteRequest
  property_count: 7
  slug: revolut-indicative-quote-request
- name: IndicativeQuoteResponse
  property_count: 7
  slug: revolut-indicative-quote-response
- name: LabelGroupResponse
  property_count: 4
  slug: revolut-label-group-response
- name: LabelResponse
  property_count: 4
  slug: revolut-label-response
- name: LastTrades
  property_count: 2
  slug: revolut-last-trades
- name: Location-Creation
  property_count: 0
  slug: revolut-location-creation
- name: Location
  property_count: 0
  slug: revolut-location
- name: Location-Update
  property_count: 0
  slug: revolut-location-update
- name: MerchantControlsSchema
  property_count: 2
  slug: revolut-merchant-controls-schema
- name: OBReadAccount3
  property_count: 3
  slug: revolut-obread-account3
- name: OBReadBalance1
  property_count: 3
  slug: revolut-obread-balance1
- name: OBReadBeneficiary3
  property_count: 3
  slug: revolut-obread-beneficiary3
- name: OBReadConsentResponse1
  property_count: 4
  slug: revolut-obread-consent-response1
- name: OBReadConsent1
  property_count: 2
  slug: revolut-obread-consent1
- name: OBReadDirectDebit1
  property_count: 3
  slug: revolut-obread-direct-debit1
- name: OBReadStandingOrder4
  property_count: 3
  slug: revolut-obread-standing-order4
- name: OBReadTransaction4
  property_count: 3
  slug: revolut-obread-transaction4
- name: OBReportFileResponse
  property_count: 1
  slug: revolut-obreport-file-response
- name: OBWriteDomesticConsentResponse2
  property_count: 4
  slug: revolut-obwrite-domestic-consent-response2
- name: OBWriteDomesticConsent2
  property_count: 2
  slug: revolut-obwrite-domestic-consent2
- name: OBWriteDomesticResponse2
  property_count: 3
  slug: revolut-obwrite-domestic-response2
- name: OBWriteDomesticScheduledConsentResponse2
  property_count: 4
  slug: revolut-obwrite-domestic-scheduled-consent-response2
- name: OBWriteDomesticScheduledConsent2
  property_count: 2
  slug: revolut-obwrite-domestic-scheduled-consent2
- name: OBWriteDomesticScheduledResponse2
  property_count: 3
  slug: revolut-obwrite-domestic-scheduled-response2
- name: OBWriteDomesticScheduled2
  property_count: 2
  slug: revolut-obwrite-domestic-scheduled2
- name: OBWriteDomesticStandingOrderConsentResponse2
  property_count: 4
  slug: revolut-obwrite-domestic-standing-order-consent-response2
- name: OBWriteDomesticStandingOrderConsent2
  property_count: 2
  slug: revolut-obwrite-domestic-standing-order-consent2
- name: OBWriteDomesticStandingOrderResponse2
  property_count: 3
  slug: revolut-obwrite-domestic-standing-order-response2
- name: OBWriteDomesticStandingOrder2
  property_count: 2
  slug: revolut-obwrite-domestic-standing-order2
- name: OBWriteDomestic2
  property_count: 2
  slug: revolut-obwrite-domestic2
- name: OBWriteFileConsentResponse2
  property_count: 3
  slug: revolut-obwrite-file-consent-response2
- name: OBWriteFileConsent2
  property_count: 1
  slug: revolut-obwrite-file-consent2
- name: OBWriteFileResponse2
  property_count: 3
  slug: revolut-obwrite-file-response2
- name: OBWriteFile2
  property_count: 1
  slug: revolut-obwrite-file2
- name: OBWriteFundsConfirmationResponse1
  property_count: 3
  slug: revolut-obwrite-funds-confirmation-response1
- name: OBWriteInternationalConsentResponse2
  property_count: 4
  slug: revolut-obwrite-international-consent-response2
- name: OBWriteInternationalConsent2
  property_count: 2
  slug: revolut-obwrite-international-consent2
- name: OBWriteInternationalResponse2
  property_count: 3
  slug: revolut-obwrite-international-response2
- name: OBWriteInternationalScheduledConsentResponse2
  property_count: 4
  slug: revolut-obwrite-international-scheduled-consent-response2
- name: OBWriteInternationalScheduledConsent2
  property_count: 2
  slug: revolut-obwrite-international-scheduled-consent2
- name: OBWriteInternationalScheduledResponse2
  property_count: 3
  slug: revolut-obwrite-international-scheduled-response2
- name: OBWriteInternationalScheduled2
  property_count: 2
  slug: revolut-obwrite-international-scheduled2
- name: OBWriteInternationalStandingOrderConsentResponse2
  property_count: 4
  slug: revolut-obwrite-international-standing-order-consent-response2
- name: OBWriteInternationalStandingOrderConsent2
  property_count: 2
  slug: revolut-obwrite-international-standing-order-consent2
- name: OBWriteInternationalStandingOrderResponse2
  property_count: 3
  slug: revolut-obwrite-international-standing-order-response2
- name: OBWriteInternationalStandingOrder2
  property_count: 2
  slug: revolut-obwrite-international-standing-order2
- name: OBWriteInternational2
  property_count: 2
  slug: revolut-obwrite-international2
- name: OrderBookPublic
  property_count: 2
  slug: revolut-order-book-public
- name: OrderBook
  property_count: 2
  slug: revolut-order-book
- name: Order-Creation-v7
  property_count: 19
  slug: revolut-order-creation-v7
- name: OrderDetails
  property_count: 26
  slug: revolut-order-details
- name: OrderReplacementRequest
  property_count: 6
  slug: revolut-order-replacement-request
- name: Order
  property_count: 14
  slug: revolut-order
- name: Order-Update-v7
  property_count: 17
  slug: revolut-order-update-v7
- name: Order v7
  property_count: 31
  slug: revolut-order-v7
- name: Orders
  property_count: 0
  slug: revolut-orders
- name: PageToken
  property_count: 0
  slug: revolut-page-token
- name: PassCreateEnvelope
  property_count: 0
  slug: revolut-pass-create-envelope
- name: PassUpdateEnvelope
  property_count: 0
  slug: revolut-pass-update-envelope
- name: PaymentDraftResponse
  property_count: 4
  slug: revolut-payment-draft-response
- name: PaymentDraftsResponse
  property_count: 1
  slug: revolut-payment-drafts-response
- name: Payment Intent creation
  property_count: 2
  slug: revolut-payment-intent-creation
- name: Payment Intent
  property_count: 9
  slug: revolut-payment-intent
- name: Payment method update
  property_count: 1
  slug: revolut-payment-method-update
- name: Payment method
  property_count: 0
  slug: revolut-payment-method-v4
- name: PaymentRequest
  property_count: 7
  slug: revolut-payment-request
- name: Payment-Retrieval
  property_count: 9
  slug: revolut-payment-retrieval
- name: Payment-Retrieval-v3
  property_count: 19
  slug: revolut-payment-retrieval-v3
- name: PayoutLinkInitialProps
  property_count: 15
  slug: revolut-payout-link-initial-props
- name: Payout
  property_count: 6
  slug: revolut-payout
- name: PrivateTradesPaginatedResponse
  property_count: 2
  slug: revolut-private-trades-paginated-response
- name: Quote
  property_count: 4
  slug: revolut-quote
- name: RampRedirectUrl
  property_count: 1
  slug: revolut-ramp-redirect-url
- name: RegisterApplicationResponse
  property_count: 14
  slug: revolut-register-application-response
- name: Custom report CSV
  property_count: 64
  slug: revolut-report-run-csv-custom
- name: IC++ fee breakdown report CSV
  property_count: 19
  slug: revolut-report-run-csv-icpp
- name: Payments report CSV
  property_count: 26
  slug: revolut-report-run-csv-payments
- name: Payout statement report CSV
  property_count: 31
  slug: revolut-report-run-csv-payout
- name: Settlement report CSV
  property_count: 24
  slug: revolut-report-run-csv-settlement
- name: ReportRunDetails
  property_count: 3
  slug: revolut-report-run
- name: Role
  property_count: 4
  slug: revolut-role
- name: Saved-Payment-Method
  property_count: 1
  slug: revolut-saved-payment-method
- name: SpendingLimitsSchema
  property_count: 7
  slug: revolut-spending-limits-schema
- name: SpendingPeriodSchema
  property_count: 3
  slug: revolut-spending-period-schema
- name: Subscription-Change-Plan
  property_count: 4
  slug: revolut-subscription-change-plan
- name: Subscription-Cycle
  property_count: 13
  slug: revolut-subscription-cycle
- name: Subscription-Plan
  property_count: 7
  slug: revolut-subscription-plan
- name: Subscription
  property_count: 16
  slug: revolut-subscription
- name: Subscription-Usage-Creation
  property_count: 5
  slug: revolut-subscription-usage-creation
- name: Subscription-Usage
  property_count: 9
  slug: revolut-subscription-usage
- name: SynchronousWebhookCreation
  property_count: 3
  slug: revolut-synchronous-webhook-creation
- name: SynchronousWebhook
  property_count: 5
  slug: revolut-synchronous-webhook
- name: TaxRateResponse
  property_count: 5
  slug: revolut-tax-rate-response
- name: TeamMember
  property_count: 8
  slug: revolut-team-member
- name: TemplateCreate
  property_count: 11
  slug: revolut-template-create
- name: Template
  property_count: 16
  slug: revolut-template
- name: TemplateUpdate
  property_count: 11
  slug: revolut-template-update
- name: Terminals response
  property_count: 1
  slug: revolut-terminals-response
- name: TickersResponse
  property_count: 2
  slug: revolut-tickers-response
- name: TransactionPaymentRequest
  property_count: 10
  slug: revolut-transaction-payment-request
- name: Transaction
  property_count: 14
  slug: revolut-transaction
- name: Transactions
  property_count: 0
  slug: revolut-transactions
- name: TransferRequest
  property_count: 6
  slug: revolut-transfer-request
- name: TransferResponse
  property_count: 4
  slug: revolut-transfer-response
- name: UpdateAccountingCategoryRequest
  property_count: 3
  slug: revolut-update-accounting-category-request
- name: UpdateDraftPaymentRequest
  property_count: 6
  slug: revolut-update-draft-payment-request
- name: UpdateLabelGroupRequest
  property_count: 1
  slug: revolut-update-label-group-request
- name: UpdateLabelRequest
  property_count: 1
  slug: revolut-update-label-request
- name: UpdatePaymentDraftRequest
  property_count: 2
  slug: revolut-update-payment-draft-request
- name: UpdateTaxRateRequest
  property_count: 1
  slug: revolut-update-tax-rate-request
- name: UpdateWebhookRequest
  property_count: 2
  slug: revolut-update-webhook-request
- name: ValidateAccountNameRequest
  property_count: 0
  slug: revolut-validate-account-name-request
- name: ValidateAccountNameResponse
  property_count: 0
  slug: revolut-validate-account-name-response
- name: WebhookCreateRequest
  property_count: 2
  slug: revolut-webhook-create-request
- name: Webhook
  property_count: 4
  slug: revolut-webhook
- name: WebhookSigningSecretRotateRequest
  property_count: 1
  slug: revolut-webhook-signing-secret-rotate-request
- name: WebhookUpdateRequest
  property_count: 2
  slug: revolut-webhook-update-request
- name: Webhook update
  property_count: 2
  slug: revolut-webhook-update
- name: Webhook-v1
  property_count: 1
  slug: revolut-webhook-v1
- name: Webhook-v2-basic
  property_count: 3
  slug: revolut-webhook-v2-basic
- name: Webhook
  property_count: 4
  slug: revolut-webhook-v2
- name: Webhooks
  property_count: 0
  slug: revolut-webhooks
jsonld:
- class_count: 120
  name: Revolut Context
  property_count: 201
  slug: revolut-context
layout: provider
modified: '2026-10-06'
name: Revolut
nav: Providers
network: true
overview: 'Revolut publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including Accounting API, Accounting categories API, Accounts API, and 48 more. Tagged areas include Company, Fintech, Payments, Banking, and Open Banking.


  The Revolut catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Revolut''s developer surface includes support, engineering blog, pricing, documentation, API reference, getting-started guide, authentication, and 40 more developer resources.'
plans:
- name: Revolut Plans Pricing
  plan_count: 4
  slug: revolut-plans-pricing
- name: Revolut Price Estimates
  plan_count: 0
  slug: revolut-price-estimates
random_paper: 25
rate_limits:
- limit_count: 0
  name: Revolut Rate Limits
  slug: revolut-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Revolut API Rules
  rule_count: 14
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 3
  slug: revolut-rules
scopes:
- name: Revolut Scopes
  scope_count: 3
  slug: revolut-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: strong
  composite: 66.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.01
      facet: regulatory
      mean: 20.4
      score: 53.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.02
  coverage:
    artifact_dirs: 40
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 79.1
    developer_ergonomics: 73.3
    discoverability: 71.4
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - lithuania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 66.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 93.9
      derived: 0
      marker_coverage: 3.9
      total: 51
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 53.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/revolut/revolut-2026-08-17T081548.png
security:
- kind: authentication
  name: Revolut Authentication
  slug: revolut-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: Revolut Domain Security
  slug: revolut-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Revolut Vulnerability Disclosure
  slug: revolut-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: revolut
tags:
- Company
- Fintech
- Payments
- Banking
- Open Banking
- Merchant Acquiring
- Cryptocurrency
- Cards
- Consumer Banking
website: https://www.revolut.com/
---
