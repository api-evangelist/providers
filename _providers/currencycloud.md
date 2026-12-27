---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 40.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 0
  name: Currencycloud Agentic Access
  operation_count: 111
  slug: currencycloud-agentic-access
  summary_line: 111 operations · 49 acting
api_count: 2
apis:
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: The Account Usage API from Currencycloud — 1 operation(s) for account usage.
  name: Currencycloud Account Usage API
  phrasing_intents:
  - id: getV1FormsByFormIdAccountUsage
    intent: Get an application's account usage
    question: What does an applicant say about how they plan to use their account?
  - id: putV1FormsByFormIdAccountUsage
    intent: Update an application's account usage
    question: How do I change the account usage on an application form?
  - id: deleteV1FormsByFormIdAccountUsage
    intent: Delete an application's account usage
    question: Can I clear the account usage from an application form?
  phrasing_ops: 3
  slug: currencycloud-account-usage-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: Create, search and update your Currencycloud account and any associated sub-accounts. Also provides you with the ability to use your own reference IDs for easy reconciliation with your internal system
  name: Currencycloud Accounts API
  phrasing_intents:
  - id: CreateAccount
    intent: Create a sub-account
    question: How do I create a sub-account for my white-labeled money transfer service?
  - id: GetAccount
    intent: Get a sub-account
    question: What are the details of a sub-account I created?
  - id: UpdateAccount
    intent: Update a sub-account
    question: How do I change the address on a sub-account?
  - id: GetAccountComplianceSettings
    intent: Get a sub-account's compliance settings
    question: What compliance settings are on a sub-account?
  - id: UpdateAccountComplianceSettings
    intent: Update a sub-account's compliance settings
    question: How do I set the expected transaction countries on a sub-account?
  - id: GetAuthenticatingAccount
    intent: Get the main account
    question: Which account is my API token authenticated against?
  - id: FindAccountsPost
    intent: Find sub-accounts
    question: How do I find sub-accounts by name or status?
  - id: GetAccountPaymentChargesSettings
    intent: Get a sub-account's payment charges settings
    question: What payment charges settings does a sub-account have?
  phrasing_ops: 10
  slug: currencycloud-accounts-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: Authenticate to gain access to the API. Log in to your Currencycloud account using your API Key and log out to terminate your session.
  name: Currencycloud Authenticate API
  phrasing_intents:
  - id: Login
    intent: Get an API authentication token
    question: How do I get a temporary token to call the Currencycloud API?
  - id: Logout
    intent: Retire an API authentication token
    question: How do I revoke my API token before it expires?
  phrasing_ops: 2
  slug: currencycloud-authenticate-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: Provides access to view balance information. View the balances that you currently hold in different currencies on your Currencycloud account.
  name: Currencycloud Balances API
  phrasing_intents:
  - id: GetBalance
    intent: Get my balance in a currency
    question: How much money do I have in a given currency?
  - id: FindBalances
    intent: Find balances across accounts
    question: Which accounts hold a balance above a certain amount?
  - id: TopUpMarginBalance
    intent: Top up the margin balance
    question: How do I add funds to my margin balance?
  phrasing_ops: 3
  slug: currencycloud-balances-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: Create, search and manage the list of individuals or companies that you send payments to.
  name: Currencycloud Beneficiaries API
  phrasing_intents:
  - id: FindBeneficiariesPost
    intent: Search beneficiaries
    question: How do I find a beneficiary by account number or IBAN?
  - id: GetBeneficiary
    intent: Get a beneficiary
    question: How do I look up one beneficiary's details by ID?
  - id: UpdateBeneficiary
    intent: Update a beneficiary
    question: How do I change a beneficiary's bank account number?
  - id: CreateBeneficiary
    intent: Add a beneficiary
    question: How do I add a new beneficiary to pay out to?
  - id: DeleteBeneficiary
    intent: Delete a beneficiary
    question: How do I remove a beneficiary I no longer pay?
  - id: ValidateBeneficiary
    intent: Check beneficiary bank details without saving
    question: Can I check a beneficiary's bank details before saving them?
  - id: BeneficiaryAccountVerification
    intent: Verify a beneficiary account name
    question: Can I confirm a beneficiary's name matches their bank account?
  phrasing_ops: 7
  slug: currencycloud-beneficiaries-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: The Business Information API from Currencycloud — 1 operation(s) for business information.
  name: Currencycloud Business Information API
  phrasing_intents:
  - id: getV1FormsByFormIdBusinessInformation
    intent: Get a corporate application's business information
    question: What business details were provided on a corporate application form?
  - id: putV1FormsByFormIdBusinessInformation
    intent: Update a corporate application's business information
    question: How do I change the legal entity or sector on a corporate application?
  - id: deleteV1FormsByFormIdBusinessInformation
    intent: Remove a company's business information from an application
    question: How do I clear the business details from a corporate application form?
  phrasing_ops: 3
  slug: currencycloud-business-information-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: Create, search and manage the list of users that have access in your Currencycloud account or associated sub-accounts.
  name: Currencycloud Contacts API
  phrasing_intents:
  - id: GetAuthenticatingContact
    intent: Get the logged-in contact
    question: Which contact record belongs to the API token I'm using?
  - id: FindContactsPost
    intent: Find contacts on the account
    question: How do I find a contact by email address?
  - id: GetContact
    intent: Get a contact by ID
    question: What are the details of one contact?
  - id: UpdateContact
    intent: Update a contact's details
    question: How do I change a contact's email address?
  - id: CreateContact
    intent: Create a contact on a sub-account
    question: How do I add a new contact to a sub-account?
  - id: GenrateHMACKey
    intent: Generate an HMAC key for the contact
    question: How do I generate a new HMAC key for the current contact?
  phrasing_ops: 6
  slug: currencycloud-contacts-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: Find, retrieve and create a live currency conversion. You can also create and manage the live conversion of funds between two currencies.
  name: Currencycloud Conversions API
  phrasing_intents:
  - id: CreateConversion
    intent: Convert currency at a fixed rate
    question: How do I convert dollars into euros at a fixed rate?
  - id: GetConversion
    intent: Get a conversion's details
    question: What is the status of a specific conversion?
  - id: FindConversions
    intent: Search conversions
    question: Which conversions did I make in a given currency pair?
  - id: ConversionCancellationQuote
    intent: Quote the cost of cancelling a conversion
    question: How much would it cost to cancel a conversion?
  - id: CancelConversion
    intent: Cancel a conversion
    question: How do I cancel a conversion I no longer need?
  - id: ConversionDateChangeQuote
    intent: Quote the cost of changing a conversion's date
    question: What would it cost to move a conversion to a later settlement date?
  - id: ConversionDateChange
    intent: Change a conversion's settlement date
    question: How do I move a conversion to a different settlement date?
  - id: ConversionProfitAndLoss
    intent: Report profit or loss on conversions
    question: Which conversions made or lost money?
  phrasing_ops: 11
  slug: currencycloud-conversions-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: The Country API from Currencycloud — 2 operation(s) for country.
  name: Currencycloud Country API
  phrasing_intents:
  - id: getV1Countries
    intent: List countries
    question: Which countries are supported for payments?
  - id: getV1CountriesByCountryCodeDocumentTypes
    intent: List ID document types for a country
    question: What ID documents are accepted for a customer from a given country?
  phrasing_ops: 2
  slug: currencycloud-country-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: The Currency API from Currencycloud — 1 operation(s) for currency.
  name: Currencycloud Currency API
  phrasing_intents:
  - id: getV1CurrenciesSupported
    intent: List currencies supported for payments
    question: Which currencies can I send or receive payments in?
  phrasing_ops: 1
  slug: currencycloud-currency-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: Requests that are only available in the Demo environment.
  name: Currencycloud Demo API
  phrasing_intents:
  - id: SimulateFunding
    intent: Emulate inbound funds to a sub-account
    question: How do I top up a sub-account's balance with demo funds?
  phrasing_ops: 1
  slug: currencycloud-demo-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: The Document Images API from Currencycloud — 2 operation(s) for document images.
  name: Currencycloud Document Images API
  phrasing_intents:
  - id: postV1FormsByFormIdDocumentsByDocumentIdDocumentImages
    intent: Upload an image of a document
    question: How do I upload a photo of a document required for an application form?
  - id: getV1FormsByFormIdDocumentsByDocumentIdDocumentImages
    intent: List the images of a document
    question: What images have been uploaded for a document on an application form?
  - id: deleteV1FormsByFormIdDocumentsByDocumentIdDocumentImagesByDocumentImageId
    intent: Delete a document image
    question: Can I remove an image I uploaded for a document?
  phrasing_ops: 3
  slug: currencycloud-document-images-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: The Documents API from Currencycloud — 2 operation(s) for documents.
  name: Currencycloud Documents API
  phrasing_intents:
  - id: postV1FormsByFormIdDocuments
    intent: Upload a document to an application form
    question: How do I upload an ID document to an application form?
  - id: getV1FormsByFormIdDocuments
    intent: List documents on an application form
    question: Which documents have been uploaded for an application form?
  - id: deleteV1FormsByFormIdDocumentsByDocumentId
    intent: Delete a document from an application form
    question: How do I remove a document from an application form?
  phrasing_ops: 3
  slug: currencycloud-documents-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: The Form API from Currencycloud — 3 operation(s) for form.
  name: Currencycloud Form API
  phrasing_intents:
  - id: postV1FormsByFormIdSubmit
    intent: Submit an application form
    question: How do I submit a completed application form?
  - id: getV1Forms
    intent: List application forms
    question: Which application forms have I started?
  - id: postV1Forms
    intent: Start a new account application
    question: How do I start a new account application?
  - id: getV1FormsByFormId
    intent: Get an application form
    question: What details are on a specific application form?
  - id: putV1FormsByFormId
    intent: Update an application form
    question: Can I change the email on an application form I started?
  - id: deleteV1FormsByFormId
    intent: Delete an application form
    question: Can I delete an application form I started by mistake?
  phrasing_ops: 6
  slug: currencycloud-form-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: Find funding accounts that can be used to settle and collect funds in each available currency.
  name: Currencycloud Funding API
  phrasing_intents:
  - id: FindFundingAccounts
    intent: List funding settlement instructions for a currency
    question: What bank details do I need to fund my sub-account in EUR?
  - id: GetFundingTransaction
    intent: Get a funded transaction
    question: How do I check the details of a funding transaction I approved?
  phrasing_ops: 2
  slug: currencycloud-funding-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: View information relating to the 'payer' for a payment that has been initiated through the platform.
  name: Currencycloud Payers API
  phrasing_intents:
  - id: GetPayer
    intent: Get a payer record
    question: How do I look up a payer's details by ID?
  phrasing_ops: 1
  slug: currencycloud-payers-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: Create, search, manage and action all of your domestic and international payments through this API.
  name: Currencycloud Payments API
  phrasing_intents:
  - id: CreatePayment
    intent: Submit a payment to a beneficiary
    question: How do I send money to a beneficiary with a reason and reference?
  - id: FindPayments
    intent: Search payments
    question: Which payments were made in a given currency?
  - id: GetPayment
    intent: Get a payment
    question: What are the details of a specific payment?
  - id: UpdatePayment
    intent: Update a payment
    question: Can I change the amount or beneficiary of a payment?
  - id: GetPaymentConfirmation
    intent: Get a payment's confirmation
    question: What confirmation does a payment need before it goes out?
  - id: GetNewPaymentSubmission
    intent: Get Swift submission details for a payment
    question: What pacs.008 or MT103 details are needed to submit a Swift payment?
  - id: AuthorisePayment
    intent: Authorise pending payments
    question: How do I authorise payments that are waiting for authorisation?
  - id: DeletePayment
    intent: Delete a payment
    question: Can I delete a payment I no longer need?
  phrasing_ops: 16
  slug: currencycloud-payments-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: The People API from Currencycloud — 2 operation(s) for people.
  name: Currencycloud People API
  phrasing_intents:
  - id: postV1FormsByFormIdPeople
    intent: Add a person to an application form
    question: How do I add a beneficial owner to an application form?
  - id: getV1FormsByFormIdPeople
    intent: List people on an application form
    question: Who are the people listed on an application form?
  - id: getV1FormsByFormIdByPersonId
    intent: Get one person on an application form
    question: What are the details of a specific person on a form?
  - id: putV1FormsByFormIdByPersonId
    intent: Update a person on an application form
    question: Can I change a person's address on an application form?
  - id: deleteV1FormsByFormIdByPersonId
    intent: Delete a person from an application form
    question: How do I remove a person from an application form?
  phrasing_ops: 5
  slug: currencycloud-people-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: Create new quotes to use for held rates conversions.
  name: Currencycloud Quotes API
  phrasing_intents:
  - id: CreateQuoteConversion
    intent: Request a held-rate quote for a conversion
    question: How do I lock in an exchange rate for a future currency conversion?
  phrasing_ops: 1
  slug: currencycloud-quotes-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: Super fast real-time access to live foreign exchange rates through the Currencycloud platform.
  name: Currencycloud Rates API
  phrasing_intents:
  - id: GetBasicRates
    intent: Get indicative FX rates for currency pairs
    question: What indicative exchange rate is available for EUR/USD right now?
  - id: GetDetailedRates
    intent: Get a tradeable FX rate quote
    question: What is the exact rate I can trade at to buy US dollars with euros?
  phrasing_ops: 2
  slug: currencycloud-rates-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: Easy access to view important data relevant to your Currencycloud account including beneficiary details, conversion dates, available currencies, payer required details, payment dates and settlement de
  name: Currencycloud Reference API
  phrasing_intents:
  - id: FinfBankDetailsPost
    intent: Find bank details for an account
    question: How do I find the bank account details for a given IBAN or sort code?
  - id: GetBeneficiaryRequirements
    intent: Get beneficiary details needed for a currency
    question: What details does a beneficiary need in a given country for a payment in a currency?
  - id: GetConversionDates
    intent: List non-trading dates for a currency pair
    question: When are the next weekends and holidays for a currency pair?
  - id: GetAvailableCurrencies
    intent: List currencies available for trading
    question: Which currencies can I trade on Currencycloud?
  - id: GetPayerRequirements
    intent: Get payer details needed for a payment
    question: What payer information do I need to make a payment from a country?
  - id: GetPaymentDates
    intent: List invalid payment dates for a currency
    question: When can't I make a payment in a currency?
  - id: GetPaymentFeeRules
    intent: Get payment fee rules
    question: What fees apply to my payments?
  - id: GetPaymentPurposeCodes
    intent: List payment purpose codes for a currency
    question: Which payment purpose codes are required for a currency?
  phrasing_ops: 9
  slug: currencycloud-reference-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: Ability to create and retrieve reports.
  name: Currencycloud Reporting API
  phrasing_intents:
  - id: GenerateConversionReport
    intent: Request a conversion report
    question: Can I get a report of conversions that settled within a date range?
  - id: GeneratePaymentReport
    intent: Request a payments report
    question: Can I get a report of payments made in a currency?
  - id: FindReportRequests
    intent: Find report requests
    question: Which conversion and payments reports have I requested?
  - id: RetrieveAReportRequest
    intent: Get a report request
    question: How do I check the status of a report request?
  phrasing_ops: 4
  slug: currencycloud-reporting-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: Sender of funds.
  name: Currencycloud Sender API
  phrasing_intents:
  - id: GetSenderDetails
    intent: Get the sender of a transaction
    question: Who sent the funds in a transaction?
  phrasing_ops: 1
  slug: currencycloud-sender-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: The Transaction Approval API from Currencycloud — 1 operation(s) for transaction approval.
  name: Currencycloud Transaction Approval API
  phrasing_intents:
  - id: CompleteCollectionsScreening
    intent: Accept or reject an inbound transaction
    question: Can I accept an inbound transaction before it is credited to the beneficiary?
  phrasing_ops: 1
  slug: currencycloud-transaction-approval-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: View balances and all pending and completed transactions in your Currencycloud account, as well as associated sub-account balances and transactions.
  name: Currencycloud Transactions API
  phrasing_intents:
  - id: FindTransactions
    intent: Search transactions
    question: Which payments settled in a given date range?
  - id: GetTransaction
    intent: Get a transaction
    question: How do I look up one transaction by its ID?
  phrasing_ops: 2
  slug: currencycloud-transactions-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: Search, retrieve and create a transfer of funds between your Currencycloud account and associated sub-accounts.
  name: Currencycloud Transfers API
  phrasing_intents:
  - id: CreateTransfer
    intent: Transfer money between accounts
    question: How do I move funds from one account to another?
  - id: GetTransfer
    intent: Get a transfer
    question: What is the status of a specific transfer?
  - id: FindTransfers
    intent: Find transfers
    question: Which transfers were made from a particular account?
  - id: CancelTransfer
    intent: Cancel a transfer
    question: Can I cancel a transfer that hasn't completed yet?
  phrasing_ops: 4
  slug: currencycloud-transfers-api
- baseURL: https://api.currencycloud.com/v2
  baseurl_source: declared
  description: Manage withdrawal accounts
  name: Currencycloud Withdrawal Accounts API
  phrasing_intents:
  - id: FindWithdrawlAccount
    intent: List withdrawal accounts
    question: Which withdrawal accounts are set up for my account?
  - id: PullFundsFromWithdrawalAccount
    intent: Pull funds from a withdrawal account
    question: How do I pull funds out of a withdrawal account?
  phrasing_ops: 2
  slug: currencycloud-withdrawal-accounts-api
artifact_total: 150
asyncapis:
- description: ''
  name: Currencycloud Webhooks
  slug: currencycloud-webhooks
collections:
- collection_type: postman
  name: api-onboarding Account Usage API
  slug: postman-currencycloud-account-usage-api
- collection_type: postman
  name: api-onboarding Account Usage Accounts API
  slug: postman-currencycloud-accounts-api
- collection_type: postman
  name: api-onboarding Account Usage Authenticate API
  slug: postman-currencycloud-authenticate-api
- collection_type: postman
  name: api-onboarding Account Usage Balances API
  slug: postman-currencycloud-balances-api
- collection_type: postman
  name: api-onboarding Account Usage Beneficiaries API
  slug: postman-currencycloud-beneficiaries-api
- collection_type: postman
  name: api-onboarding Account Usage Business Information API
  slug: postman-currencycloud-business-information-api
- collection_type: postman
  name: api-onboarding Account Usage Contacts API
  slug: postman-currencycloud-contacts-api
- collection_type: postman
  name: api-onboarding Account Usage Conversions API
  slug: postman-currencycloud-conversions-api
- collection_type: postman
  name: api-onboarding Account Usage Country API
  slug: postman-currencycloud-country-api
- collection_type: postman
  name: api-onboarding Account Usage Currency API
  slug: postman-currencycloud-currency-api
- collection_type: postman
  name: api-onboarding Account Usage Demo API
  slug: postman-currencycloud-demo-api
- collection_type: postman
  name: api-onboarding Account Usage Document Images API
  slug: postman-currencycloud-document-images-api
- collection_type: postman
  name: api-onboarding Account Usage Documents API
  slug: postman-currencycloud-documents-api
- collection_type: postman
  name: api-onboarding Account Usage Form API
  slug: postman-currencycloud-form-api
- collection_type: postman
  name: api-onboarding Account Usage Funding API
  slug: postman-currencycloud-funding-api
- collection_type: postman
  name: api-onboarding Account Usage Payers API
  slug: postman-currencycloud-payers-api
- collection_type: postman
  name: api-onboarding Account Usage Payments API
  slug: postman-currencycloud-payments-api
- collection_type: postman
  name: api-onboarding Account Usage People API
  slug: postman-currencycloud-people-api
- collection_type: postman
  name: api-onboarding Account Usage Quotes API
  slug: postman-currencycloud-quotes-api
- collection_type: postman
  name: api-onboarding Account Usage Rates API
  slug: postman-currencycloud-rates-api
- collection_type: postman
  name: api-onboarding Account Usage Reference API
  slug: postman-currencycloud-reference-api
- collection_type: postman
  name: api-onboarding Account Usage Reporting API
  slug: postman-currencycloud-reporting-api
- collection_type: postman
  name: api-onboarding Account Usage Sender API
  slug: postman-currencycloud-sender-api
- collection_type: postman
  name: api-onboarding Account Usage Transaction Approval API
  slug: postman-currencycloud-transaction-approval-api
- collection_type: postman
  name: api-onboarding Account Usage Transactions API
  slug: postman-currencycloud-transactions-api
- collection_type: postman
  name: api-onboarding Account Usage Transfers API
  slug: postman-currencycloud-transfers-api
- collection_type: postman
  name: api-onboarding Account Usage Withdrawal Accounts API
  slug: postman-currencycloud-withdrawal-accounts-api
- collection_type: open
  name: api-onboarding Account Usage API
  slug: open-currencycloud-account-usage-api
- collection_type: open
  name: api-onboarding Account Usage Accounts API
  slug: open-currencycloud-accounts-api
- collection_type: open
  name: api-onboarding Account Usage Authenticate API
  slug: open-currencycloud-authenticate-api
- collection_type: open
  name: api-onboarding Account Usage Balances API
  slug: open-currencycloud-balances-api
- collection_type: open
  name: api-onboarding Account Usage Beneficiaries API
  slug: open-currencycloud-beneficiaries-api
- collection_type: open
  name: api-onboarding Account Usage Business Information API
  slug: open-currencycloud-business-information-api
- collection_type: open
  name: api-onboarding Account Usage Contacts API
  slug: open-currencycloud-contacts-api
- collection_type: open
  name: api-onboarding Account Usage Conversions API
  slug: open-currencycloud-conversions-api
- collection_type: open
  name: api-onboarding Account Usage Country API
  slug: open-currencycloud-country-api
- collection_type: open
  name: api-onboarding Account Usage Currency API
  slug: open-currencycloud-currency-api
- collection_type: open
  name: api-onboarding Account Usage Demo API
  slug: open-currencycloud-demo-api
- collection_type: open
  name: api-onboarding Account Usage Document Images API
  slug: open-currencycloud-document-images-api
- collection_type: open
  name: api-onboarding Account Usage Documents API
  slug: open-currencycloud-documents-api
- collection_type: open
  name: api-onboarding Account Usage Form API
  slug: open-currencycloud-form-api
- collection_type: open
  name: api-onboarding Account Usage Funding API
  slug: open-currencycloud-funding-api
- collection_type: open
  name: api-onboarding Account Usage Payers API
  slug: open-currencycloud-payers-api
- collection_type: open
  name: api-onboarding Account Usage Payments API
  slug: open-currencycloud-payments-api
- collection_type: open
  name: api-onboarding Account Usage People API
  slug: open-currencycloud-people-api
- collection_type: open
  name: api-onboarding Account Usage Quotes API
  slug: open-currencycloud-quotes-api
- collection_type: open
  name: api-onboarding Account Usage Rates API
  slug: open-currencycloud-rates-api
- collection_type: open
  name: api-onboarding Account Usage Reference API
  slug: open-currencycloud-reference-api
- collection_type: open
  name: api-onboarding Account Usage Reporting API
  slug: open-currencycloud-reporting-api
- collection_type: open
  name: api-onboarding Account Usage Sender API
  slug: open-currencycloud-sender-api
- collection_type: open
  name: api-onboarding Account Usage Transaction Approval API
  slug: open-currencycloud-transaction-approval-api
- collection_type: open
  name: api-onboarding Account Usage Transactions API
  slug: open-currencycloud-transactions-api
- collection_type: open
  name: api-onboarding Account Usage Transfers API
  slug: open-currencycloud-transfers-api
- collection_type: open
  name: api-onboarding Account Usage Withdrawal Accounts API
  slug: open-currencycloud-withdrawal-accounts-api
common:
- group: design
  href: https://artifacts.apis.io/currencycloud/rules/currencycloud-rules.yml
  title: ''
  type: Spectral
  url: rules/currencycloud-rules.yml
- group: design
  href: https://artifacts.apis.io/currencycloud/json-ld/currencycloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/currencycloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/currencycloud/vocabulary/currencycloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/currencycloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/currencycloud/errors/currencycloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/currencycloud-problem-types.yml
- group: other
  href: https://artifacts.apis.io/currencycloud/hosts/currencycloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/currencycloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/currencycloud/vendors/currencycloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/currencycloud-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.currencycloud.com/legal/security
- group: company
  title: ''
  type: Blog
  url: https://blog.currencycloud.com/
- group: other
  href: https://artifacts.apis.io/currencycloud/capabilities/currencycloud-capability-edges.yml
  title: Currencycloud Business Capability Map
  type: CapabilityMap
  url: capabilities/currencycloud-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/currencycloud/overlays/currencycloud-reference-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/currencycloud-reference-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/currencycloud/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.currencycloud.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.currencycloud.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.currencycloud.com/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.currencycloud.com/guides/getting-started/getting-started-with-the-api/
- group: auth
  href: https://artifacts.apis.io/currencycloud/authentication/currencycloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/currencycloud-authentication.yml
- group: start
  title: ''
  type: SignUp
  url: https://developer.currencycloud.com/register-for-an-api-key/
- group: operate
  title: ''
  type: Support
  url: https://support.currencycloud.com/hc/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.currencycloud.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.visa.co.uk/legal/global-privacy-notice.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CurrencyCloud
- group: operate
  title: ''
  type: StatusPage
  url: https://status.currencycloud.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.currencycloud.com/guides/platform-specifics/deprecation-policy/
- group: build
  title: ''
  type: Postman
  url: https://github.com/CurrencyCloud/postman
- group: build
  href: https://artifacts.apis.io/currencycloud/packages/currencycloud-packages.yml
  title: ''
  type: SDKs
  url: packages/currencycloud-packages.yml
- group: build
  href: https://artifacts.apis.io/currencycloud/packages/currencycloud-packages.yml
  title: ''
  type: Packages
  url: packages/currencycloud-packages.yml
- group: agent
  href: https://artifacts.apis.io/currencycloud/mcp/currencycloud-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/currencycloud-mcp.yml
- group: agent
  href: https://artifacts.apis.io/currencycloud/well-known/currencycloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/currencycloud-well-known.yml
- group: design
  href: https://artifacts.apis.io/currencycloud/conformance/currencycloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/currencycloud-conformance.yml
- group: auth
  href: https://artifacts.apis.io/currencycloud/security/currencycloud-trust-center.yml
  title: ''
  type: Compliance
  url: security/currencycloud-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/currencycloud/security/currencycloud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/currencycloud-trust-center.yml
- group: design
  href: https://artifacts.apis.io/currencycloud/errors/currencycloud-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/currencycloud-error-codes.yml
- group: design
  href: https://artifacts.apis.io/currencycloud/lifecycle/currencycloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/currencycloud-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/currencycloud/changelog/currencycloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/currencycloud-changelog.yml
- group: operate
  href: https://artifacts.apis.io/currencycloud/rate-limits/currencycloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/currencycloud-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/currencycloud/conventions/currencycloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/currencycloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/currencycloud/conventions/currencycloud-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/currencycloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/currencycloud/data-model/currencycloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/currencycloud-data-model.yml
- group: design
  href: https://artifacts.apis.io/currencycloud/asyncapi/currencycloud-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/currencycloud-webhooks.yml
- group: start
  href: https://artifacts.apis.io/currencycloud/sandbox/currencycloud-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/currencycloud-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/currencycloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/currencycloud/agentic-access/currencycloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/currencycloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/currencycloud/security/currencycloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/currencycloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.currencycloud.com
- group: operate
  href: https://artifacts.apis.io/currencycloud/deprecation/currencycloud-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/currencycloud-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/currencycloud/compliance/currencycloud-compliance.yml
  title: ''
  type: Attestations
  url: compliance/currencycloud-compliance.yml
created: '2026-07-17'
description: 'Currencycloud is a cross-border payments and foreign-exchange platform, part of Visa, that provides a robust, predictable REST API for converting money between currencies, holding multi-currency balances, and making payments around the world. Its API v2 spans 18 domains — authentication, accounts and sub-accounts, balances, beneficiaries, contacts, conversions, funding, payers, payments, quotes, rates, reference data, reporting, transactions, transfers and withdrawal accounts — and lets businesses dynamically register sub-accounts to offer white-labelled money-transfer services to their own customers. Currencycloud is an FCA-authorised Electronic Money Institution (registration #900199) and a FinCEN-registered money transmitter, and publishes official SDKs for JavaScript, Python, Ruby, PHP, Java and .NET.'
finops:
- has_sources: true
  method: derived
  name: Currencycloud Finops
  primary_unit: ''
  service_category: ''
  slug: currencycloud-finops
  template: true
image: https://raw.githubusercontent.com/CurrencyCloud/currencycloud-swagger/master/apps/website/public/images/introduction-header.png
json_schemas:
- name: AcceptTermsResponse
  property_count: 2
  slug: currencycloud-accept-terms-response
- name: AccountComplianceSettings
  property_count: 18
  slug: currencycloud-account-compliance-settings
- name: AccountPaymentChargesSetting
  property_count: 5
  slug: currencycloud-account-payment-charges-setting
- name: Account
  property_count: 28
  slug: currencycloud-account
- name: account_usage
  property_count: 16
  slug: currencycloud-account-usage
- name: AuthenticationToken
  property_count: 1
  slug: currencycloud-authentication-token
- name: Balance
  property_count: 6
  slug: currencycloud-balance
- name: BankDetails
  property_count: 13
  slug: currencycloud-bank-details
- name: BeneficiaryAccountVerificationResult
  property_count: 5
  slug: currencycloud-beneficiary-account-verification-result
- name: BeneficiaryRequirements
  property_count: 19
  slug: currencycloud-beneficiary-requirements
- name: Beneficiary
  property_count: 36
  slug: currencycloud-beneficiary
- name: business_information
  property_count: 17
  slug: currencycloud-business-information
- name: Contact
  property_count: 16
  slug: currencycloud-contact
- name: ConversionCancellationQuote
  property_count: 3
  slug: currencycloud-conversion-cancellation-quote
- name: ConversionDateChange
  property_count: 8
  slug: currencycloud-conversion-date-change
- name: ConversionDates
  property_count: 7
  slug: currencycloud-conversion-dates
- name: ConversionProfitAndLoss
  property_count: 2
  slug: currencycloud-conversion-profit-and-loss
- name: Conversion
  property_count: 29
  slug: currencycloud-conversion
- name: ConversionSplitHistory
  property_count: 3
  slug: currencycloud-conversion-split-history
- name: create_account_usage_request
  property_count: 12
  slug: currencycloud-create-account-usage-request
- name: create_business_information_request
  property_count: 13
  slug: currencycloud-create-business-information-request
- name: create_document_image_request
  property_count: 2
  slug: currencycloud-create-document-image-request
- name: create_document_request
  property_count: 2
  slug: currencycloud-create-document-request
- name: create_form_request
  property_count: 12
  slug: currencycloud-create-form-request
- name: create_person_request
  property_count: 14
  slug: currencycloud-create-person-request
- name: document_image
  property_count: 4
  slug: currencycloud-document-image
- name: document
  property_count: 5
  slug: currencycloud-document
- name: document_with_image_ids
  property_count: 8
  slug: currencycloud-document-with-image-ids
- name: form
  property_count: 18
  slug: currencycloud-form
- name: form_with_associations
  property_count: 21
  slug: currencycloud-form-with-associations
- name: FundingAccount
  property_count: 14
  slug: currencycloud-funding-account
- name: FundingTransaction
  property_count: 13
  slug: currencycloud-funding-transaction
- name: HeldRateQuote
  property_count: 19
  slug: currencycloud-held-rate-quote
- name: HMACKey
  property_count: 1
  slug: currencycloud-hmackey
- name: Pagination
  property_count: 8
  slug: currencycloud-pagination
- name: Payer
  property_count: 15
  slug: currencycloud-payer
- name: PaymentConfirmation
  property_count: 9
  slug: currencycloud-payment-confirmation
- name: PaymentDates
  property_count: 2
  slug: currencycloud-payment-dates
- name: PaymentDeliveryDate
  property_count: 6
  slug: currencycloud-payment-delivery-date
- name: PaymentFeeRule
  property_count: 6
  slug: currencycloud-payment-fee-rule
- name: PaymentFee
  property_count: 7
  slug: currencycloud-payment-fee
- name: Payment
  property_count: 31
  slug: currencycloud-payment
- name: PaymentTrackingInfo
  property_count: 6
  slug: currencycloud-payment-tracking-info
- name: person
  property_count: 18
  slug: currencycloud-person
- name: QuotePaymentFee
  property_count: 7
  slug: currencycloud-quote-payment-fee
- name: RateDetailed
  property_count: 14
  slug: currencycloud-rate-detailed
- name: RatesBasic
  property_count: 2
  slug: currencycloud-rates-basic
- name: ReportRequest
  property_count: 12
  slug: currencycloud-report-request
- name: Sender
  property_count: 10
  slug: currencycloud-sender
- name: SettlementAccount
  property_count: 14
  slug: currencycloud-settlement-account
- name: SimulateFunding
  property_count: 17
  slug: currencycloud-simulate-funding
- name: TopUpMarginBalance
  property_count: 3
  slug: currencycloud-top-up-margin-balance
- name: Transaction
  property_count: 17
  slug: currencycloud-transaction
- name: Transfer
  property_count: 14
  slug: currencycloud-transfer
- name: WithdrawalAccount
  property_count: 8
  slug: currencycloud-withdrawal-account
- name: WithdrawalPullFundsRequestDetails
  property_count: 5
  slug: currencycloud-withdrawal-pull-funds-request-details
jsonld:
- class_count: 120
  name: Currencycloud Context
  property_count: 314
  slug: currencycloud-context
layout: provider
modified: '2026-07-18'
name: Currencycloud
nav: Providers
network: true
overview: 'Currencycloud publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Account Usage API, Accounts API, Authenticate API, and 24 more. Tagged areas include Company, Fintech, Payments, Foreign Exchange, and Cross-Border Payments.


  The Currencycloud catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Currencycloud''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, signup flow, support, and 39 more developer resources.'
plans:
- name: Currencycloud Plans Pricing
  plan_count: 0
  slug: currencycloud-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 10
  name: Currencycloud Rate Limits
  slug: currencycloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Currencycloud API Rules
  rule_count: 13
  severity_counts:
    error: 8
    hint: 0
    info: 4
    warn: 1
  slug: currencycloud-rules
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 20.4
      score: 25.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.46
  coverage:
    artifact_dirs: 43
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 70.5
    developer_ergonomics: 76.2
    discoverability: 66.1
    operational_transparency: 95.2
  previous_composite: 63.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/currencycloud/currencycloud-2026-07-25T210947.png
security:
- kind: authentication
  name: Currencycloud Authentication
  slug: currencycloud-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Currencycloud Domain Security
  slug: currencycloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Currencycloud Trust Center
  slug: currencycloud-trust-center
  summary_line: ISO/IEC 27001:2022, ISO/IEC 27018, PCI DSS Level 1, SOC 1, SOC 2, SOC 3, FIPS, GDPR, UK DPA
skill_count: 3
skills:
- name: currencycloud-check-balances-and-transfer
  slug: currencycloud-check-balances-and-transfer
  url: https://artifacts.apis.io/currencycloud/skills/currencycloud-check-balances-and-transfer.md
- name: currencycloud-convert-and-pay
  slug: currencycloud-convert-and-pay
  url: https://artifacts.apis.io/currencycloud/skills/currencycloud-convert-and-pay.md
- name: currencycloud-onboard-subaccount
  slug: currencycloud-onboard-subaccount
  url: https://artifacts.apis.io/currencycloud/skills/currencycloud-onboard-subaccount.md
slug: currencycloud
tags:
- Company
- Fintech
- Payments
- Foreign Exchange
- Cross-Border Payments
- Money Transfer
- Currency Conversion
- Banking
website: https://www.currencycloud.com
---
