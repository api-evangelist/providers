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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 78
  human_in_the_loop: 1
  name: Qualpay Agentic Access
  operation_count: 136
  slug: qualpay-agentic-access
  summary_line: 136 operations · 78 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api-test.qualpay.com
  baseurl_source: declared
  description: The Account Updater API from Qualpay — 10 operation(s) for account updater.
  name: Qualpay Account Updater API
  phrasing_intents:
  - id: addAusJsonRequest
    intent: Submit an Account Updater request with full card numbers
    question: How do I submit a card number and expiration date for an Account Updater request?
  - id: putOnAusHold
    intent: Put cards on Account Updater harvest hold
    question: How do I stop Account Updater from harvesting a card?
  - id: releaseFromAusHold
    intent: Release cards from Account Updater harvest hold
    question: How do I let Account Updater harvest a card again?
  - id: cancelAusRequest
    intent: Cancel an in-progress Account Updater request
    question: Can I cancel an Account Updater request that is still in progress?
  - id: createAusRequest
    intent: Submit an Account Updater request using saved card IDs
    question: How do I submit saved card IDs for an Account Updater harvest?
  - id: browseAusRequestsDetail
    intent: List full Account Updater results for all requests
    question: Which cards were updated in every Account Updater request?
  - id: getAusDetail
    intent: List Account Updater results for one request
    question: What did each card return in a specific Account Updater request?
  - id: browseAusRequestsSummary
    intent: Summarize Account Updater results for all requests
    question: How many cards were updated across all Account Updater requests?
  phrasing_ops: 10
  slug: qualpay-account-updater-api
- baseURL: https://api-test.qualpay.com
  baseurl_source: declared
  description: Application
  name: Qualpay Application Boarding API
  phrasing_intents:
  - id: addApp
    intent: Create a new merchant application
    question: How do I create a new merchant application for a sales channel?
  - id: browseApps
    intent: List merchant applications
    question: Which merchant applications have been created?
  - id: browseSalesReps
    intent: List sales reps for applications
    question: Who are the sales representatives I can assign to a new application?
  - id: saveData
    intent: Save data on a merchant application
    question: How do I save business data on a new merchant application?
  - id: emailApp
    intent: Email an application to an owner
    question: How do I email a merchant application to its owner?
  - id: getApp
    intent: Get a merchant application's details
    question: What are the details of a merchant application?
  - id: uploadFile
    intent: Upload a document to an application
    question: How do I upload an ID verification document to a merchant application?
  - id: validateApp
    intent: Validate a merchant application
    question: Is a merchant application valid before I submit it?
  phrasing_ops: 8
  slug: qualpay-application-boarding-api
- baseURL: https://api-test.qualpay.com
  baseurl_source: declared
  description: Checkout
  name: Qualpay Checkout API
  phrasing_intents:
  - id: addCheckout
    intent: Create a hosted checkout link
    question: How do I send a customer a link to pay for an order?
  - id: getDetails
    intent: Look up a checkout link's payment
    question: Has the customer paid through my checkout link?
  - id: cancelCheckout
    intent: Cancel a checkout link
    question: How do I expire a checkout link so no one can pay through it?
  phrasing_ops: 3
  slug: qualpay-checkout-api
- baseURL: https://api-test.qualpay.com
  baseurl_source: declared
  description: Customer Vault
  name: Qualpay Customer Vault API
  phrasing_intents:
  - id: browseCustomers
    intent: List customers in the vault
    question: Which customers have we saved in the vault?
  - id: addCustomer
    intent: Add a customer to the vault
    question: How do I save a new customer with their card on file?
  - id: getCustomerByCardId
    intent: Find customers by card ID
    question: Which customer record holds a given card ID?
  - id: getCustomer
    intent: Get a customer's vault profile
    question: What are the details saved for one customer?
  - id: updateCustomer
    intent: Update a customer's profile
    question: How do I change a customer's email or phone number?
  - id: deleteCustomer
    intent: Delete a customer from the vault
    question: How do I remove a customer and all their subscriptions from the vault?
  - id: getBillingCards
    intent: List a customer's payment methods
    question: Which cards are on file for a customer?
  - id: updateBillingCard
    intent: Update a customer's card
    question: How do I change the expiration date on a saved card?
  phrasing_ops: 16
  slug: qualpay-customer-vault-api
- baseURL: https://api-test.qualpay.com
  baseurl_source: declared
  description: Original dispute management operations.
  name: Qualpay Disputes v0.5 API
  phrasing_intents:
  - id: createDispute
    intent: Create test dispute data
    question: How do I generate test dispute data for a merchant?
  - id: acceptDispute
    intent: Accept a chargeback
    question: How do I accept a first-time chargeback?
  - id: getCreditedTran
    intent: List credited transactions for a dispute
    question: Which transactions were credited in a dispute?
  - id: getNonDisputedTran
    intent: List non-disputed transactions for a dispute
    question: Which transactions were debited but not disputed?
  - id: getRemedyUndisputedTran
    intent: List transactions for a Visa remedy response
    question: Which transactions qualify for a Visa remedy response?
  - id: resetDispute
    intent: Reset a dispute to new
    question: How do I reset a test dispute back to new?
  - id: submitDisputesResponse
    intent: Submit a dispute response with documents
    question: How do I submit a rebuttal with supporting documents?
  - id: getDisputeResponse
    intent: Get a submitted dispute response
    question: What rebuttal did I already submit for a dispute?
  phrasing_ops: 8
  slug: qualpay-disputes-v0-5-api
- baseURL: https://api-test.qualpay.com
  baseurl_source: declared
  description: API to allow automation of dispute reporting and responses.
  name: Qualpay Disputes v1.0 API
  phrasing_intents:
  - id: getDisputes
    intent: List chargeback disputes
    question: Which chargeback disputes has a merchant received?
  - id: getDispute
    intent: Get a chargeback dispute
    question: What is the status of a specific chargeback?
  - id: submitDisputeAction
    intent: Respond to a chargeback
    question: How do I fight a chargeback with evidence?
  - id: deleteDisputeFile
    intent: Remove a dispute file
    question: How do I delete a file I uploaded as evidence?
  - id: getDisputeFiles
    intent: List a dispute's evidence files
    question: What evidence files have been uploaded for a dispute?
  - id: uploadDisputeFile
    intent: Upload evidence for a dispute
    question: How do I upload proof to fight a chargeback?
  phrasing_ops: 6
  slug: qualpay-disputes-v1-0-api
- baseURL: https://api-test.qualpay.com
  baseurl_source: declared
  description: Embedded Fields
  name: Qualpay Embedded Fields API
  phrasing_intents:
  - id: getEmbeddedTransientKey
    intent: Get a transient key for embedded fields
    question: How do I get a transient key for tokenizing cards with embedded fields?
  phrasing_ops: 1
  slug: qualpay-embedded-fields-api
- baseURL: https://api-test.qualpay.com
  baseurl_source: declared
  description: The Integrator API from Qualpay — 3 operation(s) for integrator.
  name: Qualpay Integrator API
  phrasing_intents:
  - id: createTestAccount
    intent: Create a test merchant account
    question: How do I create a test merchant account for my integration?
  - id: rotateApiKey
    intent: Generate a new API key for a merchant
    question: How do I rotate the API security key for a merchant?
  - id: getMerchantSettings
    intent: Get supported card types and currencies for a merchant
    question: Which card types and currencies does a merchant account support?
  phrasing_ops: 3
  slug: qualpay-integrator-api
- baseURL: https://api-test.qualpay.com
  baseurl_source: declared
  description: Invoicing
  name: Qualpay Invoicing API
  phrasing_intents:
  - id: browseInvoices
    intent: List invoices for a merchant account
    question: Which invoices have been sent to my customers?
  - id: createInvoice
    intent: Create a draft invoice
    question: How do I create a draft invoice for a customer?
  - id: browseBouncedInvoices
    intent: List undelivered invoices
    question: Which invoices failed to deliver to customers?
  - id: browseInvoicePayments
    intent: List payments made on invoices
    question: Which payments have been made against my invoices?
  - id: cancelInvoice
    intent: Cancel an invoice
    question: How do I cancel an invoice so it can't be edited?
  - id: copyInvoice
    intent: Copy an invoice
    question: How do I make a copy of an invoice?
  - id: getInvoice
    intent: Get an invoice's details
    question: What are the details of a specific invoice?
  - id: updateDraftInvoice
    intent: Update a draft invoice
    question: How do I edit a draft invoice before sending it?
  phrasing_ops: 15
  slug: qualpay-invoicing-api
- baseURL: https://api-test.qualpay.com
  baseurl_source: declared
  description: Payee Vault
  name: Qualpay Payee Vault API
  phrasing_intents:
  - id: browsePayees
    intent: List payees in the Payee Vault
    question: Which payees are stored in my Payee Vault?
  - id: addPayee
    intent: Add a payee to the Payee Vault
    question: How do I add a new payee to the Payee Vault?
  - id: updatePayeeAccount
    intent: Update a payee's bank account details
    question: How do I change the bank account on a payee profile?
  - id: getPayee
    intent: Get a payee profile
    question: What details are stored for a particular payee?
  - id: updatePayee
    intent: Update a payee's contact details
    question: How do I change a payee's name or email?
  - id: deletePayee
    intent: Delete a payee from the Payee Vault
    question: How do I remove a payee from the Payee Vault?
  phrasing_ops: 6
  slug: qualpay-payee-vault-api
- baseURL: https://api-test.qualpay.com
  baseurl_source: declared
  description: The Payment Gateway API from Qualpay — 16 operation(s) for payment gateway.
  name: Qualpay Payment Gateway API
  phrasing_intents:
  - id: GetCardTypeInformation
    intent: Look up a card's type and brand
    question: Is a card a prepaid card, and can I block it?
  - id: Authorization
    intent: Authorize a card for later capture
    question: How do I authorize a card so I can capture it later?
  - id: RequestBalance
    intent: Get a for-benefit-of merchant's balance
    question: What's the current balance of a for-benefit-of merchant account?
  - id: BatchClose
    intent: Close the open transaction batch
    question: How do I close the open batch of transactions early?
  - id: Capture
    intent: Capture an authorized transaction
    question: How do I capture an authorized card transaction?
  - id: Credit
    intent: Issue a credit to a cardholder
    question: How do I issue a credit to a cardholder's card?
  - id: SendReceipt
    intent: Email a transaction receipt to a customer
    question: How do I email a receipt for a successful transaction?
  - id: Expire
    intent: Invalidate a card token
    question: How do I stop a stored card token from being charged again?
  phrasing_ops: 16
  slug: qualpay-payment-gateway-api
- baseURL: https://api-test.qualpay.com
  baseurl_source: declared
  description: Recurring Billing
  name: Qualpay Recurring Billing API
  phrasing_intents:
  - id: browsePlans
    intent: List recurring billing plans
    question: Which recurring billing plans are set up for my store?
  - id: addPlan
    intent: Create a recurring billing plan
    question: How do I set up a monthly or annual subscription plan?
  - id: getPlan
    intent: Look up a recurring plan by code
    question: What are the details of a recurring plan with a given plan code?
  - id: updatePlan
    intent: Update a recurring plan
    question: How do I change the amount or frequency of an existing recurring plan?
  - id: archivePlan
    intent: Archive a recurring plan
    question: How do I archive a recurring plan so no new subscribers can sign up?
  - id: deletePlan
    intent: Delete a recurring plan
    question: How do I permanently delete a recurring plan?
  - id: browseSubscriptions
    intent: List all subscriptions
    question: Which subscriptions are active on my store?
  - id: addSubscription
    intent: Subscribe a customer to a plan
    question: How do I start a customer on a recurring plan?
  phrasing_ops: 19
  slug: qualpay-recurring-billing-api
- baseURL: https://api-test.qualpay.com
  baseurl_source: declared
  description: Reporting
  name: Qualpay Reporting API
  phrasing_intents:
  - id: browseBatches
    intent: List merchant batches
    question: Which batches of transactions have been settled for my merchant?
  - id: browseDeposits
    intent: List bank deposits and withdrawals
    question: What deposits and withdrawals have been recorded for my account?
  - id: browseDisputes
    intent: List chargebacks and disputes
    question: Which chargebacks or disputes are open against my merchant?
  - id: browseStatementDisputeAdjustmentData
    intent: List dispute adjustments on statements
    question: Which dispute adjustments appear on my merchant statements?
  - id: browseStatementFeeData
    intent: List fees deducted from statements
    question: What fees have been deducted from my merchant's statements?
  - id: browseStatementPlanData
    intent: List payment instrument types on statements
    question: Which card types and payment instruments appear on my statements?
  - id: browseStatementReserveData
    intent: List merchant reserve data on statements
    question: How much of my account reserve shows up on each statement?
  - id: browseStatementSettlementData
    intent: List settlement data on statements
    question: Which settlements are recorded on my merchant statements?
  phrasing_ops: 12
  slug: qualpay-reporting-api
- baseURL: https://api-test.qualpay.com
  baseurl_source: declared
  description: The Token API from Qualpay — 3 operation(s) for token.
  name: Qualpay Token API
  phrasing_intents:
  - id: generatePendingToken
    intent: Generate a pending token for a card
    question: How do I create a pending token for a card I already authorized?
  - id: tokenStatus
    intent: Check a pending token's status
    question: Has my pending token been processed yet?
  - id: unblockToken
    intent: Unblock a blocked token
    question: How do I retry a payment on a card that is blocked?
  phrasing_ops: 3
  slug: qualpay-token-api
- baseURL: https://api-test.qualpay.com
  baseurl_source: declared
  description: The Transaction API from Qualpay — 1 operation(s) for transaction.
  name: Qualpay Transaction API
  phrasing_intents:
  - id: refundNonPg
    intent: Refund a third-party gateway transaction
    question: Can I refund a purchase made through a third-party gateway?
  phrasing_ops: 1
  slug: qualpay-transaction-api
- baseURL: https://api-test.qualpay.com
  baseurl_source: declared
  description: Webhooks
  name: Qualpay Webhooks API
  phrasing_intents:
  - id: browseWebhook
    intent: List webhooks on my account
    question: Which webhooks are configured on my account?
  - id: addWebhook
    intent: Add a webhook to my account
    question: How do I get payment events pushed to my server automatically?
  - id: getWebhook
    intent: Get a webhook's configuration
    question: What URL and events does a particular webhook use?
  - id: editWebhook
    intent: Update a webhook's URL or events
    question: How do I point an existing webhook at a new endpoint?
  - id: disableWebhook
    intent: Pause a webhook
    question: Can I stop a webhook from firing without deleting it?
  - id: enableWebhook
    intent: Reactivate a webhook
    question: How do I turn a disabled webhook back on?
  - id: getEvents
    intent: List events a webhook has received
    question: Which events has a webhook already fired?
  - id: addEvent
    intent: Add an event type to a webhook
    question: How do I make a webhook fire for a new event type?
  phrasing_ops: 9
  slug: qualpay-webhooks-api
artifact_total: 82
common:
- group: other
  href: https://artifacts.apis.io/qualpay/capabilities/qualpay-capability-edges.yml
  title: Qualpay Business Capability Map
  type: CapabilityMap
  url: capabilities/qualpay-capability-edges.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qualpay.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qualpay.com/legal/terms-and-conditions-v2
- group: start
  title: ''
  type: GettingStarted
  url: https://help.qualpay.com/help/my-account
- group: agent
  href: https://artifacts.apis.io/qualpay/agentic-access/qualpay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qualpay-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/qualpay/rules/qualpay-rules.yml
  title: ''
  type: Spectral
  url: rules/qualpay-rules.yml
- group: design
  href: https://artifacts.apis.io/qualpay/json-ld/qualpay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qualpay-context.jsonld
- group: design
  href: https://artifacts.apis.io/qualpay/vocabulary/qualpay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qualpay-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/qualpay/data-model/qualpay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qualpay-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.qualpay.com/security
- group: design
  href: https://artifacts.apis.io/qualpay/errors/qualpay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qualpay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qualpay/conformance/qualpay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qualpay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qualpay/llms/qualpay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qualpay-llms.txt
- group: agent
  href: https://artifacts.apis.io/qualpay/well-known/qualpay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qualpay-well-known.yml
- group: other
  href: https://artifacts.apis.io/qualpay/hosts/qualpay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qualpay-hosts.yml
- group: other
  href: https://artifacts.apis.io/qualpay/vendors/qualpay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qualpay-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app-test.qualpay.com/login/signup
- group: auth
  title: ''
  type: Security
  url: https://www.qualpay.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.qualpay.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qualpay
- group: auth
  href: https://artifacts.apis.io/qualpay/authentication/qualpay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qualpay-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qualpay/security/qualpay-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qualpay-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/qualpay/security/qualpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qualpay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.qualpay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.qualpay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.qualpay.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.qualpay.com/reference
- group: operate
  title: ''
  type: Support
  url: https://www.qualpay.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.qualpay.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qualpay.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/qualpay/workspace/qualpay-api
- group: commercial
  href: https://artifacts.apis.io/qualpay/terms/qualpay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qualpay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qualpay/privacy/qualpay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qualpay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qualpay/compliance/qualpay-compliance.yml
  title: ''
  type: Attestations
  url: compliance/qualpay-compliance.yml
- group: other
  href: https://artifacts.apis.io/qualpay/eligibility/qualpay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qualpay-eligibility.yml
coverage:
  checked: '2026-10-26'
  detail: Qualpay provides markdown documentation via llms.txt but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://developer.qualpay.com/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: Qualpay provides a comprehensive payments platform offering embedded finance services, customizable checkout, recurring billing, virtual terminal, ACH/eCheck processing, and industry‑specific solutions for nonprofits, utilities, energy, waste management, propane, e‑commerce, B2B and home services. Their developer hub offers hosted APIs, webhooks, sandbox testing, detailed documentation, and sample code to integrate payment processing quickly and securely.
json_schemas:
- name: AddAppRequest-2
  property_count: 3
  slug: qualpay-add-app-request-2
- name: AddBillingCardRequest
  property_count: 22
  slug: qualpay-add-billing-card-request
- name: AddCustomerRequest
  property_count: 13
  slug: qualpay-add-customer-request
- name: AddPayeeRequest
  property_count: 7
  slug: qualpay-add-payee-request
- name: AddRecurringPlanRequest
  property_count: 20
  slug: qualpay-add-recurring-plan-request
- name: AddShippingAddressRequest
  property_count: 13
  slug: qualpay-add-shipping-address-request
- name: AddSubscriptionRequest
  property_count: 21
  slug: qualpay-add-subscription-request
- name: AusCancelResponse
  property_count: 3
  slug: qualpay-aus-cancel-response
- name: AusHoldRequest
  property_count: 3
  slug: qualpay-aus-hold-request
- name: AusListDetailResponse
  property_count: 5
  slug: qualpay-aus-list-detail-response
- name: AusListSummaryResponse
  property_count: 5
  slug: qualpay-aus-list-summary-response
- name: AusReleaseRequest
  property_count: 3
  slug: qualpay-aus-release-request
- name: AusUpdatedResponse
  property_count: 5
  slug: qualpay-aus-updated-response
- name: BrowseAppsResult-2
  property_count: 5
  slug: qualpay-browse-apps-result-2
- name: BrowseSalesRepsResult-2
  property_count: 5
  slug: qualpay-browse-sales-reps-result-2
- name: CancelCheckoutResponse
  property_count: 2
  slug: qualpay-cancel-checkout-response
- name: CheckoutLinkResponse
  property_count: 3
  slug: qualpay-checkout-link-response
- name: CheckoutRequest
  property_count: 19
  slug: qualpay-checkout-request
- name: CheckoutResponse
  property_count: 3
  slug: qualpay-checkout-response
- name: CorrespondingTransactionResponse
  property_count: 5
  slug: qualpay-corresponding-transaction-response
- name: CreateInvoiceRequest
  property_count: 17
  slug: qualpay-create-invoice-request
- name: DisputeDetail
  property_count: 5
  slug: qualpay-dispute-detail
- name: DisputeResponse
  property_count: 5
  slug: qualpay-dispute-response
- name: EmailAppRequest
  property_count: 2
  slug: qualpay-email-app-request
- name: EmbeddedKeyResponse
  property_count: 3
  slug: qualpay-embedded-key-response
- name: GetAppResult-2
  property_count: 3
  slug: qualpay-get-app-result-2
- name: InvoiceBouncedResponse
  property_count: 5
  slug: qualpay-invoice-bounced-response
- name: InvoiceListResponse
  property_count: 5
  slug: qualpay-invoice-list-response
- name: InvoicePaymentListResponse
  property_count: 5
  slug: qualpay-invoice-payment-list-response
- name: InvoicePaymentRequest
  property_count: 5
  slug: qualpay-invoice-payment-request
- name: MerchantSettingsResponse
  property_count: 3
  slug: qualpay-merchant-settings-response
- name: NewAccountRequest
  property_count: 5
  slug: qualpay-new-account-request
- name: PayeeAccountResponse
  property_count: 5
  slug: qualpay-payee-account-response
- name: PayeeListResponse
  property_count: 5
  slug: qualpay-payee-list-response
- name: PGApiBatchCloseRequest
  property_count: 10
  slug: qualpay-pgapi-batch-close-request
- name: PGApiTokenizeRequest
  property_count: 25
  slug: qualpay-pgapi-tokenize-request
- name: PGApiTransactionRequest
  property_count: 54
  slug: qualpay-pgapi-transaction-request
- name: PGApiTransactionResponse
  property_count: 12
  slug: qualpay-pgapi-transaction-response
- name: PGApiVerifyRequest
  property_count: 30
  slug: qualpay-pgapi-verify-request
- name: PGApiVerifyResponse
  property_count: 10
  slug: qualpay-pgapi-verify-response
- name: QPApiListResponse
  property_count: 5
  slug: qualpay-qpapi-list-response
- name: QPApiResponse
  property_count: 3
  slug: qualpay-qpapi-response
- name: RecurringPlanListResponse
  property_count: 5
  slug: qualpay-recurring-plan-list-response
- name: RotateKeyRequest
  property_count: 1
  slug: qualpay-rotate-key-request
- name: RotateKeyResponse
  property_count: 3
  slug: qualpay-rotate-key-response
- name: SettledTransactionResponse
  property_count: 5
  slug: qualpay-settled-transaction-response
- name: StatementDisputeResponse
  property_count: 5
  slug: qualpay-statement-dispute-response
- name: StatementReserveResponse
  property_count: 5
  slug: qualpay-statement-reserve-response
- name: StatementSettlementResponse
  property_count: 5
  slug: qualpay-statement-settlement-response
- name: SubscriptionLabelsListResponse
  property_count: 5
  slug: qualpay-subscription-labels-list-response
- name: TransactionRequestResponse
  property_count: 5
  slug: qualpay-transaction-request-response
- name: TransactionRequestResponse2
  property_count: 3
  slug: qualpay-transaction-request-response2
- name: UpdateBillingCardRequest
  property_count: 18
  slug: qualpay-update-billing-card-request
- name: UpdateCustomerRequest
  property_count: 10
  slug: qualpay-update-customer-request
- name: UpdateDraftRequest
  property_count: 13
  slug: qualpay-update-draft-request
- name: UpdatePayeeAccountRequest
  property_count: 5
  slug: qualpay-update-payee-account-request
- name: UpdatePayeeRequest
  property_count: 5
  slug: qualpay-update-payee-request
- name: UpdateRecurringPlanRequest
  property_count: 19
  slug: qualpay-update-recurring-plan-request
- name: UpdateShippingAddressRequest
  property_count: 14
  slug: qualpay-update-shipping-address-request
- name: UpdateSubscriptionRequest
  property_count: 8
  slug: qualpay-update-subscription-request
jsonld:
- class_count: 120
  name: Qualpay Context
  property_count: 268
  slug: qualpay-context
layout: provider
modified: '2026-10-26'
name: Qualpay
nav: Providers
network: true
overview: 'Qualpay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account Updater API, Application Boarding API, Checkout API, and 13 more. Tagged areas include Payments, Payment Processing, Merchant Services, B2B Payments, and Reporting.


  The Qualpay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Qualpay''s developer surface includes getting-started guide, signup flow, authentication, documentation, API reference, support, engineering blog, and 28 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Qualpay API Rules
  rule_count: 66
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 12
  slug: qualpay-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 19.5
      score: 29.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.1
  coverage:
    artifact_dirs: 32
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 78.3
    developer_ergonomics: 45.3
    discoverability: 62.5
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qualpay/qualpay-2026-11-03T141812.png
security:
- kind: authentication
  name: Qualpay Authentication
  slug: qualpay-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Qualpay Domain Security
  slug: qualpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Qualpay Trust Center
  slug: qualpay-trust-center
  summary_line: PCI DSS
slug: qualpay
tags:
- Payments
- Payment Processing
- Merchant Services
- B2B Payments
- Reporting
- Tokenization
website: https://www.qualpay.com/
---
