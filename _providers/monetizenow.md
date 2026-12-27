---
access_model:
  confidence: high
  label: Contact sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: Accounts track all billing and selling details for a customer.
  name: MonetizeNow Account API
  phrasing_intents:
  - id: createAccount
    intent: Create an account
    question: How do I create a new customer account?
  - id: getAccounts
    intent: List accounts
    question: Which accounts exist in my tenant?
  - id: getAccountByCustomId
    intent: Get an account by custom ID
    question: How do I look up an account using my own custom ID?
  - id: updateAccountByCustomId
    intent: Update an account by custom ID
    question: Can I change the status of an account using its custom ID?
  - id: searchAccounts
    intent: Search accounts by name, ID or custom ID
    question: Can I search accounts by name across the tenant?
  - id: getAccountByAccountId
    intent: Get an account
    question: What details are stored on an account?
  - id: updateAccountByAccountId
    intent: Update an account
    question: Can I change an account's status or currency?
  - id: activateAccount
    intent: Activate an account
    question: How do I reactivate a suspended account?
  phrasing_ops: 11
  slug: monetizenow-account-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: The Account Overview API from MonetizeNow — 2 operation(s) for account overview.
  name: MonetizeNow Account Overview API
  phrasing_intents:
  - id: accountOverview
    intent: Get an account's bill group and subscriptions overview
    question: Which bill group and subscriptions does an account belong to?
  - id: getSubscriptionsOverviewByAccountV2
    intent: Get an account's subscriptions overview (v2)
    question: What subscriptions does an account have, using the v2 endpoint?
  phrasing_ops: 2
  slug: monetizenow-account-overview-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: The AccountDocument API from MonetizeNow — 7 operation(s) for accountdocument.
  name: MonetizeNow Account Document API
  phrasing_intents:
  - id: createAccountDocuments
    intent: Upload a document to an account
    question: How do I upload a new document to an account?
  - id: searchAccountDocuments
    intent: Search an account's documents
    question: Which documents have been uploaded for an account?
  - id: deleteAccountDocument
    intent: Delete an account document
    question: How do I remove a document from an account?
  - id: getAccountDocument
    intent: Get an account document
    question: What are the details of one account document?
  - id: updateAccountDocument
    intent: Replace an account document
    question: How do I replace an existing account document?
  - id: downloadAccountDocumentAttachment
    intent: Download an account document attachment
    question: How do I download the file attached to an account document?
  - id: updateAccountDocumentContacts
    intent: Set signers on an account document
    question: How do I set who needs to sign an account document?
  - id: draftAccountDocument
    intent: Draft an account document
    question: How do I put an account document into draft?
  phrasing_ops: 10
  slug: monetizenow-accountdocument-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: 'Billgroup is an object that allows you to group subscriptions. An account can have multiple bill groups representing different departments, people or groups under the account. The bill group is where '
  name: MonetizeNow Bill Group API
  phrasing_intents:
  - id: getAllBillGroups_1
    intent: List bill groups for an account
    question: Which bill groups exist for a given account?
  - id: getBillGroup_1
    intent: Get one bill group by ID (account scoped)
    question: What are the settings of a bill group I know the ID of?
  - id: updateBillGroup
    intent: Update a bill group's settings
    question: How do I change the billing day or net terms on a bill group?
  - id: activateBillGroup
    intent: Activate a bill group
    question: How do I reactivate a suspended bill group?
  - id: deactivateBillGroup
    intent: Deactivate a bill group
    question: How do I pause billing for a customer by deactivating their bill group?
  - id: getBillGroup
    intent: Get a bill group by ID (global)
    question: Can I fetch a bill group's details using its ID without knowing which account it belongs to?
  phrasing_ops: 6
  slug: monetizenow-billgroup-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: Contacts represent individual, address, and company deatils for your customers.
  name: MonetizeNow Contact API
  phrasing_intents:
  - id: createBillGroupContact
    intent: Add a contact to a bill group
    question: How do I add a person to a bill group so they can receive invoices?
  - id: updateBillGroupContact
    intent: Update a contact in a bill group
    question: Can I change the email on a contact already in a bill group?
  - id: createAccountContact
    intent: Add a contact to an account
    question: How do I add a contact to an account so they can be invoiced?
  - id: getAllContactsByAccountId
    intent: List contacts on an account
    question: Who are the contacts on my account?
  - id: getContactByAccountIdAndCustomId
    intent: Get an account contact by custom ID
    question: How do I find an account contact using my own custom ID?
  - id: getContactByAccountIdAndId
    intent: Get an account contact by ID
    question: How do I fetch a single contact from an account by its contact ID?
  - id: createContact
    intent: Create a contact
    question: How do I create a new contact without tying it to an account?
  - id: getAllContacts
    intent: List all contacts across accounts
    question: Which contacts exist across all accounts in the system?
  phrasing_ops: 10
  slug: monetizenow-contact-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: The Contract API from MonetizeNow — 6 operation(s) for contract.
  name: MonetizeNow Contract API
  phrasing_intents:
  - id: getAllContractsByAccountId
    intent: List contracts for an account
    question: Which contracts belong to a particular account?
  - id: getAllContracts
    intent: List all contracts
    question: What contracts exist across the whole platform?
  - id: getContractById
    intent: Get a contract
    question: How do I look up one contract by its ID?
  - id: updateContract
    intent: Change a contract's end action
    question: How do I change the end action on a contract?
  - id: amendContract
    intent: Amend a contract
    question: How do I amend an existing contract?
  - id: changeContractOwner
    intent: Change a contract's owner
    question: How do I transfer a contract to another user?
  - id: renewContract
    intent: Renew a contract
    question: How do I renew a contract?
  phrasing_ops: 7
  slug: monetizenow-contract-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: Credits can be used to adjust account balances.
  name: MonetizeNow Credit API
  phrasing_intents:
  - id: createCredit
    intent: Create a credit to adjust an account balance
    question: How do I issue a credit to an account's bill group?
  - id: updateCredit
    intent: Update a credit
    question: Can I change the amount or expiration of an existing credit?
  - id: getCreditsById
    intent: Get a credit by id
    question: What are the details of a credit I issued?
  - id: setCustomFields_1
    intent: Set custom fields on a credit
    question: Can I attach custom fields to a credit?
  - id: getCreditInPdf
    intent: Download a credit as a PDF
    question: Can I download a credit as a PDF?
  - id: voidCredit
    intent: Void a credit
    question: How do I cancel a credit I issued?
  phrasing_ops: 6
  slug: monetizenow-credit-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: An invoice is an itemized commercial document that records the products or services delivered to the customer, the total amount due, and the preferred payment method.
  name: MonetizeNow Invoice API
  phrasing_intents:
  - id: getInvoiceByAccountAndBillGroup
    intent: List invoices for a bill group
    question: Which invoices belong to a particular bill group?
  - id: getInvoiceByAccount
    intent: List invoices for an account
    question: What invoices have been issued to a customer account?
  - id: previewInvoice
    intent: Preview an upcoming invoice
    question: What will the next invoice for a subscription look like?
  - id: getInvoiceById
    intent: Get a single invoice
    question: How do I look up one invoice by its ID?
  - id: updateInvoice
    intent: Update an invoice's VAT, PO number and custom fields
    question: How do I correct the VAT number on an issued invoice?
  - id: getInvoicePdf
    intent: Download an invoice as PDF
    question: How do I get a printable PDF of an invoice?
  phrasing_ops: 6
  slug: monetizenow-invoice-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: Offerings are collections of products that you can sell to customers, they can be subscriptions, one-time, or minimum commit types.
  name: MonetizeNow Offering API
  phrasing_intents:
  - id: createOffering_1
    intent: Create an offering
    question: How do I define a new offering to sell my products?
  - id: getAllOffering
    intent: List offerings with a summary
    question: Which offerings are defined in my account?
  - id: searchOfferings
    intent: Search offerings by name or custom ID
    question: Can I find offerings by name or custom ID?
  - id: getAllOffering_1
    intent: List offerings with a summary (summary endpoint)
    question: Is there a summary endpoint that returns all offerings?
  - id: getOfferingById
    intent: Get an offering by ID
    question: How do I look up one offering by its ID?
  - id: updateOfferingById_1
    intent: Update an offering
    question: Can I change the products on an existing offering?
  - id: activateOfferingById
    intent: Activate an offering
    question: How do I activate an offering so it can be sold?
  - id: offeringArchiveById
    intent: Archive an offering
    question: How do I archive an offering I no longer sell?
  phrasing_ops: 10
  slug: monetizenow-offering-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: The Opportunity API from MonetizeNow — 5 operation(s) for opportunity.
  name: MonetizeNow Opportunity API
  phrasing_intents:
  - id: createOpportunity
    intent: Create an opportunity
    question: How do I create a new opportunity for an account?
  - id: getOpportunities
    intent: List opportunities for an account
    question: Which opportunities exist for a given account?
  - id: getOpportunityByCustomId
    intent: Get an opportunity by custom ID
    question: How do I look up an opportunity using its custom ID?
  - id: getOpportunity
    intent: Get one opportunity
    question: How do I see the details of a B2B SaaS opportunity?
  - id: linkOpportunityToQuote
    intent: Link an opportunity to a quote
    question: How do I attach a quote to an opportunity?
  - id: setPrimaryQuote
    intent: Make a quote the primary quote on an opportunity
    question: How do I make one quote the primary quote on an opportunity?
  phrasing_ops: 6
  slug: monetizenow-opportunity-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: Payment is an object that represents an amount paid to an invoice.
  name: MonetizeNow Payment API
  phrasing_intents:
  - id: payAllInvoicesByBillGroup
    intent: Pay all invoices in a bill group
    question: How do I pay every invoice in a bill group at once?
  - id: retrievePayments
    intent: List payments for an account
    question: Which payments have been made against an invoice on my account?
  - id: payInvoice
    intent: Pay an invoice
    question: How do I pay a customer's invoice with a specific amount?
  - id: invoiceManualPayment
    intent: Record a manual payment
    question: How do I record a payment that was received by check or bank transfer?
  - id: updateManualPayment
    intent: Update a manual payment
    question: How do I change the reference number on a manual payment?
  - id: retrievePaymentById
    intent: Get a payment by ID
    question: What are the details of a specific payment?
  - id: printPayment_1
    intent: Print a payment
    question: How do I print a payment receipt?
  - id: paymentRefund_1
    intent: Refund a payment
    question: How do I refund a payment to a customer?
  phrasing_ops: 8
  slug: monetizenow-payment-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: Payment gateway is a service that helps customer transfer money to pay for invoices.
  name: MonetizeNow Payment Gateway API
  phrasing_intents:
  - id: getPaymentGatewayList
    intent: List payment gateways in a tenant
    question: Which payment gateways are available in my tenant?
  - id: createSetupIntent
    intent: Create a setup intent for a payment gateway account
    question: How do I collect a customer's card details for a payment gateway account?
  phrasing_ops: 2
  slug: monetizenow-payment-gateway-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: The Price Uplift Configuration API from MonetizeNow — 1 operation(s) for price uplift configuration.
  name: MonetizeNow Price Uplift Configuration API
  phrasing_intents:
  - id: getPriceUpliftConfiguration
    intent: Get a price uplift configuration
    question: How do I read the price uplift settings for a product?
  - id: updatePriceUpliftConfiguration
    intent: Update a price uplift configuration
    question: How do I change the price uplift settings for a product?
  phrasing_ops: 2
  slug: monetizenow-price-uplift-configuration-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: A product is an item that a business sells to its customers.
  name: MonetizeNow Products API
  phrasing_intents:
  - id: createProduct
    intent: Create a product
    question: How do I add a new product to my catalog?
  - id: getAllProduct
    intent: List all products
    question: Which products are available in my billing catalog?
  - id: searchProducts
    intent: Search products
    question: How do I find a product by name or custom ID?
  - id: getProductById
    intent: Get a product
    question: What are the details of one product?
  - id: updateProduct
    intent: Update a product
    question: How do I change a product's name or status?
  - id: activateProductById
    intent: Activate a product
    question: How do I make an inactive product active?
  - id: deactivateProductById
    intent: Deactivate a product
    question: How do I pause a product so it can't be sold?
  phrasing_ops: 7
  slug: monetizenow-products-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: The Quote API from MonetizeNow — 18 operation(s) for quote.
  name: MonetizeNow Quote API
  phrasing_intents:
  - id: getAllQuotesByAccountId
    intent: List quotes for an account
    question: Which quotes have been sent to a particular account?
  - id: createNetNewQuote
    intent: Create a new quote
    question: How do I create a brand-new quote for an account?
  - id: getAllQuotes
    intent: List all quotes
    question: What quotes exist across the whole platform?
  - id: deleteQuoteByQuoteId
    intent: Delete a quote
    question: How do I delete a quote I no longer need?
  - id: getQuote
    intent: Get a quote
    question: What are the details of one quote?
  - id: updateQuote
    intent: Update an existing quote
    question: How do I change the terms or expiration of a quote that already exists?
  - id: acceptQuote_1
    intent: Accept a quote
    question: How does a customer accept a quote?
  - id: updateAddress
    intent: Update a quote's address
    question: How do I change the billing address on a quote?
  phrasing_ops: 25
  slug: monetizenow-quote-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: Rates allow you to add prices, pricing logic, currency details, and billing frequency to an offering
  name: MonetizeNow Rate API
  phrasing_intents:
  - id: createRateForOffering
    intent: Create a rate for an offering
    question: How do I define a new rate for a product offering?
  - id: getAllRatesByOfferingId
    intent: List rates for an offering
    question: What rates are defined for a product offering?
  - id: deleteRateByOfferingIdAndRateId
    intent: Delete a rate from an offering
    question: Can I delete a rate from an offering?
  - id: getRateByOfferingAndRateId
    intent: Get a rate by offering and rate Id
    question: How do I look up a single rate within an offering by its rate ID?
  - id: updateRateForOffering
    intent: Update a rate on an offering
    question: Can I change an existing rate on an offering?
  - id: activateRateByOfferingIdAndId
    intent: Activate a rate in an offering
    question: How do I make a rate available to customers in an offering?
  - id: cancelRateByOfferingIdAndId
    intent: Cancel a rate in an offering
    question: How do I stop a rate from being offered?
  - id: getAllRates
    intent: List all rates across offerings
    question: What rates exist across all offerings?
  phrasing_ops: 9
  slug: monetizenow-rate-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: Subscriptions are things your customers have been sold or signed up for that can be billed on a recurring basis.
  name: MonetizeNow Subscription API
  phrasing_intents:
  - id: getSubscriptionByAccountId
    intent: List subscriptions for an account
    question: Which subscriptions belong to a given account?
  - id: getAllSubscriptionByBillGroupId
    intent: List subscriptions in a bill group
    question: What subscriptions are in a particular bill group?
  - id: getSubscriptionByBillGroupIdAndSubscriptionId
    intent: Get one subscription in a bill group
    question: How do I look up a single subscription inside a bill group?
  - id: getSubscriptionById
    intent: Get a subscription by id
    question: How do I fetch a subscription by its id?
  phrasing_ops: 4
  slug: monetizenow-subscription-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: The Trial API from MonetizeNow — 4 operation(s) for trial.
  name: MonetizeNow Trial API
  phrasing_intents:
  - id: getTrialsByAccountId
    intent: List trials for an account
    question: Which trials are running for a particular account?
  - id: cancelTrial
    intent: Cancel a trial
    question: How do I end a trial early?
  - id: convertTrial
    intent: Convert a trial to a paid plan
    question: How do I turn a trial into a paid subscription?
  - id: createTrial
    intent: Start a trial for an account
    question: How do I start a free trial for a customer?
  - id: getTrials
    intent: List trials across accounts
    question: Which trials exist across all accounts?
  phrasing_ops: 5
  slug: monetizenow-trial-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: APIs to record, update and query usage events
  name: MonetizeNow Usage API
  phrasing_intents:
  - id: getUsageConsumption
    intent: Get total usage consumption for a time range
    question: How many units of a usage type did a subscription consume between two dates?
  - id: getUsageConsumptionPerDay
    intent: Get day-by-day usage consumption for a subscription
    question: How much has a subscription consumed each day over a date range?
  - id: getEvents
    intent: List usage events
    question: What usage events have been recorded for a subscription?
  - id: recordEvents
    intent: Record usage events in bulk
    question: How do I ingest usage events for metered billing?
  - id: editEventUnits
    intent: Update units or rated price on a usage event
    question: Can I correct the units consumed on a usage event?
  - id: voidEvent
    intent: Void a usage event
    question: How do I cancel a usage event so it isn't billed?
  phrasing_ops: 6
  slug: monetizenow-usage-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: The Credit Note API from MonetizeNow — 6 operation(s) for credit note.
  name: MonetizeNow Credit Note API
  phrasing_intents:
  - id: getAllCreditNotesByAccountId
    intent: List credit notes for an account
    question: Which credit notes have been issued to a particular account?
  - id: getCreditNoteById
    intent: Get a credit note
    question: What is the amount and status of one credit note?
  - id: setCustomFieldsForCreditNote
    intent: Set custom fields on a credit note
    question: Can I attach custom fields to a credit note?
  - id: printCreditNote
    intent: Print a credit note
    question: Can I get a printable version of a credit note?
  - id: voidCreditNote
    intent: Void a credit note
    question: How do I cancel a credit note I issued by mistake?
  - id: getAllCreditNotes
    intent: List credit notes on an invoice
    question: Which credit notes were issued against a specific invoice?
  - id: saveCreditNote
    intent: Issue a credit note on an invoice
    question: How do I issue a credit note to a customer?
  phrasing_ops: 7
  slug: monetizenow-credit-note-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: Payment methods are entities representing the instrument used to collect payments for invoices on a bill group. This can be Credit Cards, Direct Debit, ACH Credit etc.
  name: MonetizeNow Payment Method API
  phrasing_intents:
  - id: createGatewayAccount
    intent: Create a gateway account for a payment gateway
    question: How do I set up a new gateway account for a payment gateway on an account?
  - id: retrieveGatewayAccount
    intent: Get a gateway account for a payment gateway
    question: How do I look up the account details a payment gateway uses for a customer?
  - id: createPaymentMethod
    intent: Add a payment method from a token
    question: How do I add a card or bank account as a payment method by token?
  - id: retrievePaymentMethodList
    intent: List payment methods on an account
    question: Which payment methods are on a customer's account?
  - id: importPaymentMethod
    intent: Import external payment methods
    question: How do I bring in payment methods from another gateway account?
  - id: retrievePaymentMethod
    intent: Get a payment method
    question: What are the details of one payment method?
  - id: setDefault
    intent: Set a payment method as the default
    question: How do I make a payment method the default one?
  phrasing_ops: 7
  slug: monetizenow-payment-method-api
artifact_total: 34
asyncapis:
- description: ''
  name: Monetizenow Webhooks
  slug: monetizenow-webhooks
common:
- group: other
  href: https://artifacts.apis.io/monetizenow/capabilities/monetizenow-capability-edges.yml
  title: MonetizeNow Business Capability Map
  type: CapabilityMap
  url: capabilities/monetizenow-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.monetizenow.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.monetizenow.io/docs/welcome
- group: docs
  title: ''
  type: Documentation
  url: https://docs.monetizenow.io/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://docs.monetizenow.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.monetizenow.io/reference/getting-started-with-your-api
- group: company
  title: ''
  type: Blog
  url: https://www.monetizenow.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.monetizenow.ai/join-our-slack-community
- group: start
  title: ''
  type: Login
  url: https://app.monetizeplatform.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.monetizenow.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.monetizenow.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.monetizeplatform.com
- group: operate
  href: https://artifacts.apis.io/monetizenow/changelog/monetizenow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/monetizenow-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.monetizenow.io/reference/api-breaking-change-policy
- group: design
  href: https://artifacts.apis.io/monetizenow/lifecycle/monetizenow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/monetizenow-lifecycle.yml
- group: docs
  href: https://artifacts.apis.io/monetizenow/openapi/_original/monetizenow-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/monetizenow-openapi.json
- group: other
  href: https://artifacts.apis.io/monetizenow/overlays/monetizenow-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/monetizenow-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/monetizenow/authentication/monetizenow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monetizenow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/monetizenow/scopes/monetizenow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/monetizenow-scopes.yml
- group: design
  href: https://artifacts.apis.io/monetizenow/conventions/monetizenow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/monetizenow-conventions.yml
- group: design
  href: https://artifacts.apis.io/monetizenow/conventions/monetizenow-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/monetizenow-conventions.yml
- group: design
  href: https://artifacts.apis.io/monetizenow/errors/monetizenow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/monetizenow-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/monetizenow/rate-limits/monetizenow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/monetizenow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/monetizenow/plans/monetizenow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/monetizenow-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/monetizenow/data-model/monetizenow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/monetizenow-data-model.yml
- group: design
  href: https://artifacts.apis.io/monetizenow/asyncapi/monetizenow-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/monetizenow-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/monetizenow/mcp/monetizenow-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/monetizenow-mcp.yml
- group: build
  href: https://artifacts.apis.io/monetizenow/mcp/monetizenow-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/monetizenow-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/monetizenow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/monetizenow/llms/monetizenow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monetizenow-llms.txt
- group: agent
  href: https://artifacts.apis.io/monetizenow/well-known/monetizenow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monetizenow-well-known.yml
- group: build
  href: https://artifacts.apis.io/monetizenow/packages/monetizenow-packages.yml
  title: ''
  type: Packages
  url: packages/monetizenow-packages.yml
- group: design
  href: https://artifacts.apis.io/monetizenow/components/monetizenow-components.yml
  title: ''
  type: Components
  url: components/monetizenow-components.yml
- group: design
  href: https://artifacts.apis.io/monetizenow/conformance/monetizenow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monetizenow-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.monetizenow.ai/information-security-policy
- group: auth
  href: https://artifacts.apis.io/monetizenow/security/monetizenow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/monetizenow-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.monetizenow.ai/information-security-policy
- group: auth
  href: https://artifacts.apis.io/monetizenow/security/monetizenow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/monetizenow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/monetizenow/security/monetizenow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monetizenow-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/monetizenow/terms/monetizenow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/monetizenow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/monetizenow/privacy/monetizenow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monetizenow-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/monetizenow/deprecation/monetizenow-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/monetizenow-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/monetizenow/compliance/monetizenow-compliance.yml
  title: ''
  type: Attestations
  url: compliance/monetizenow-compliance.yml
- group: other
  href: https://artifacts.apis.io/monetizenow/eligibility/monetizenow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/monetizenow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/monetizenow/ai-preferences/monetizenow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/monetizenow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/monetizenow/data-license/monetizenow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/monetizenow-data-license.yml
created: '2026-07-17'
description: 'MonetizeNow is an enterprise monetization platform that unifies quoting, billing, and usage metering into a single quote-to-cash system for B2B SaaS companies. It combines a CPQ/quote builder with guided selling, a billing engine supporting subscriptions, credits, and usage-based pricing, multi-currency payments (via Stripe), dunning, revenue recognition, and real-time usage metering. The platform exposes a REST API (base https://api.monetizeplatform.com) authenticated with an x-api-key header: 156 operations across 124 paths covering accounts, contacts, addresses, bill groups, quotes, opportunities, contracts, subscriptions, invoices, payments, payment methods, credits, credit notes, products, offerings, rates, price uplift, usage events, trials, account documents for e-signature, and a self-service checkout flow, plus a 30-event webhook surface. MonetizeNow publishes OpenAPI 3.0.3 per operation inside its ReadMe reference rather than as one downloadable document, and it operates
  an OAuth-protected hosted MCP server at https://mcp.monetizeplatform.com/mcp that appears nowhere in its documentation. Pre-built connectors integrate Salesforce, HubSpot, Attio, NetSuite, QuickBooks, Xero, DocuSign, Adobe Sign, Anrok, Avalara, and Taxwire. MonetizeNow is backed by Uncork Capital.'
finops:
- has_sources: true
  method: derived
  name: MonetizeNow Finops
  primary_unit: ''
  service_category: ''
  slug: monetizenow-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/monetizenow.png
layout: provider
modified: '2026-09-16'
name: MonetizeNow
nav: Providers
network: true
overview: 'MonetizeNow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Account API, Account Overview API, Account Document API, and 18 more. Tagged areas include Company, Monetization, Billing, Subscription, and Usage-Based Pricing.


  The MonetizeNow catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  MonetizeNow''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, authentication, and 39 more developer resources.'
plans:
- name: MonetizeNow Plans Pricing
  plan_count: 0
  slug: monetizenow-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: MonetizeNow Rate Limits
  slug: monetizenow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: MonetizeNow API Rules
  rule_count: 45
  severity_counts:
    error: 32
    hint: 0
    info: 2
    warn: 11
  slug: monetizenow-rules
scopes:
- name: MonetizeNow Scopes
  scope_count: 0
  slug: monetizenow-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.23
      facet: regulatory
      mean: 19.5
      score: 41.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.53
  coverage:
    artifact_dirs: 40
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 54.1
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 76.2
  previous_composite: 60.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 41.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/monetizenow/monetizenow-2026-08-07T184153.png
security:
- kind: authentication
  name: MonetizeNow Authentication
  slug: monetizenow-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: MonetizeNow Domain Security
  slug: monetizenow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MonetizeNow Vulnerability Disclosure
  slug: monetizenow-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: MonetizeNow Trust Center
  slug: monetizenow-trust-center
  summary_line: SOC 2 Type II, GDPR, Independent penetration testing
skill_count: 3
skills:
- name: Create an account and build a quote
  slug: monetizenow-create-account-and-quote
  url: https://artifacts.apis.io/monetizenow/skills/monetizenow-create-account-and-quote.md
- name: Manage the contract lifecycle
  slug: monetizenow-manage-contract-lifecycle
  url: https://artifacts.apis.io/monetizenow/skills/monetizenow-manage-contract-lifecycle.md
- name: Record usage and bill an invoice
  slug: monetizenow-record-usage-and-bill
  url: https://artifacts.apis.io/monetizenow/skills/monetizenow-record-usage-and-bill.md
slug: monetizenow
tags:
- Company
- Monetization
- Billing
- Subscription
- Usage-Based Pricing
- Quote-to-Cash
- CPQ
- Payments
- Invoicing
- Revenue
- Software-as-a-Service
- Fintech
website: https://www.monetizenow.ai/
---
