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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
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
    mcp_server: platform
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.0
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 77
  human_in_the_loop: 0
  name: NMI Agentic Access
  operation_count: 123
  slug: nmi-agentic-access
  summary_line: 123 operations · 77 acting
api_count: 10
apis:
- description: The NMI Three Step Redirect API keeps merchants outside the scope of transmitting sensitive payment data by routing cardholder information directly to NMI servers. Supports transaction, recurring bill
  name: NMI Three Step Redirect API
  slug: nmi-three-step-redirect-api
- description: The NMI Customer-Present Cloud API enables browser-based point-of-sale payment processing without software installation. Supports cloud device registration and control, payment requests on connected d
  name: NMI Customer-Present Cloud API
  slug: nmi-customer-present-cloud-api
- baseURL: https://sandbox.nmi.com/api
  baseurl_source: spec
  description: ''
  name: NMI Webhook Events API
  phrasing_intents:
  - id: create-auth-v5
    intent: Authorize a payment
    question: How do I hold funds on a card before capturing them?
  - id: create-credit-v5
    intent: Credit funds to a card
    question: How do I refund money to a card without a prior charge?
  - id: create-sale-v5
    intent: Charge a card in one step
    question: How do I charge a card and capture the payment in a single step?
  - id: validate-payment-v5
    intent: Validate a card without charging
    question: How do I check a card is valid before charging it?
  - id: get-payment-v5
    intent: Get a payment
    question: What are the details of a specific payment?
  - id: capture-payment-v5
    intent: Capture an authorized payment
    question: How do I capture a previously authorized payment?
  - id: refund-payment-v5
    intent: Refund a settled payment
    question: How do I refund a settled transaction back to the customer?
  - id: void-payment-v5
    intent: Void an unsettled payment
    question: How do I cancel a payment that hasn't settled yet?
  phrasing_ops: 8
  slug: nmi-payments-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: Here you can find information about webhook events
  name: NMI Payments Sign-Up API
  phrasing_intents:
  - id: create-auth-v5
    intent: Authorize a payment
    question: How do I hold funds on a card before capturing them?
  - id: create-credit-v5
    intent: Credit funds to a card
    question: How do I refund money to a card without a prior charge?
  - id: create-sale-v5
    intent: Charge a card in one step
    question: How do I charge a card and capture the payment in a single step?
  - id: validate-payment-v5
    intent: Validate a card without charging
    question: How do I check a card is valid before charging it?
  - id: get-payment-v5
    intent: Get a payment
    question: What are the details of a specific payment?
  - id: capture-payment-v5
    intent: Capture an authorized payment
    question: How do I capture a previously authorized payment?
  - id: refund-payment-v5
    intent: Refund a settled payment
    question: How do I refund a settled transaction back to the customer?
  - id: void-payment-v5
    intent: Void an unsettled payment
    question: How do I cancel a payment that hasn't settled yet?
  phrasing_ops: 8
  slug: nmi-signup-payments-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: The Affiliates API from NMI — 1 operation(s) for affiliates.
  name: NMI Affiliates API
  phrasing_intents:
  - id: getSubAffiliateList
    intent: List sub-affiliate accounts
    question: Which sub-affiliate accounts sit under my partner account?
  phrasing_ops: 1
  slug: nmi-affiliates-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: Here you can find information about endpoints that are related to Apple Pay.
  name: NMI Apple Pay API
  phrasing_intents:
  - id: addingApplePayToAMerchant
    intent: Enable Apple Pay for a merchant
    question: How do I turn on Apple Pay for a merchant?
  - id: queryingAMerchantsApplePayStatus
    intent: Check a merchant's Apple Pay status
    question: Is Apple Pay enabled for a merchant?
  phrasing_ops: 2
  slug: nmi-apple-pay-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: Manage merchant applications
  name: NMI Applications API
  phrasing_intents:
  - id: getApplications
    intent: List merchant applications
    question: Which merchant applications are still in draft?
  - id: createApplication
    intent: Create a merchant application
    question: How do I start a new merchant application?
  - id: getApplication
    intent: Get a merchant application
    question: What's the status of a specific application?
  - id: updateApplication
    intent: Update a draft application
    question: Can I change a merchant application while it's still a draft?
  - id: getApplicationLegalConsent
    intent: Get the legal consent URL for an application
    question: Where do I get the legal consent URL for an application?
  - id: getApplicationDownloadAgreement
    intent: Download a submitted application's agreement
    question: Where do I download the signed agreement after submitting an application?
  - id: uploadDocument
    intent: Upload supporting documents for an application
    question: Can I upload bank statements for an application?
  - id: submitApplication
    intent: Submit a merchant application for review
    question: How do I submit a merchant application?
  phrasing_ops: 9
  slug: nmi-applications-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: The Authorization endpoint allows clients to securely authenticate and obtain an access token for making requests to the API.
  name: NMI Authentication API
  phrasing_intents:
  - id: getAccessToken
    intent: Request an OAuth access token
    question: How do I get an access token for the NMI Payments Sign-Up API?
  phrasing_ops: 1
  slug: nmi-authentication-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: 'Authvia TXT2PAY® allows your merchants to request payments by text, with no download required. With NMI’s seamless Authvia integration, you can enable your merchants to create new text conversations, '
  name: NMI Authvia TXT2PAY API
  phrasing_intents:
  - id: post_v4-authvia-conversations
    intent: Start a text payment conversation
    question: How do I send a text request for a customer's payment?
  - id: get_v4-authvia-conversations
    intent: List text payment conversations
    question: Which text conversations are open with a customer?
  - id: get_v4-authvia-conversations-conversationid
    intent: Get a text payment conversation
    question: What are the details of one text payment conversation?
  - id: delete_v4-authvia-conversations-conversationid
    intent: Close a text payment conversation
    question: How do I close a text payment conversation that's no longer needed?
  phrasing_ops: 4
  slug: nmi-authvia-txt2pay-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: The Billing & Commission API from NMI — 2 operation(s) for billing & commission.
  name: NMI Billing & Commission API
  phrasing_intents:
  - id: seeMerchantBilling
    intent: See billing for merchants under my partner account
    question: How much has billing been charged on the merchants under my partner account?
  - id: seeYourCommission
    intent: See my commission earnings
    question: How much commission have I earned this month?
  phrasing_ops: 2
  slug: nmi-billing-commission-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: The Component Sessions API from NMI — 1 operation(s) for component sessions.
  name: NMI Component Sessions API
  phrasing_intents:
  - id: create-embedded-component-session
    intent: Create a session for embedded components
    question: How do I get a short-lived token for my embedded components?
  phrasing_ops: 1
  slug: nmi-component-sessions-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: Customer vault management endpoints
  name: NMI Customers API
  phrasing_intents:
  - id: create-customer-v5
    intent: Add a customer to the vault
    question: How do I add a new customer with a billing address to the vault?
  - id: list-customers-v5
    intent: List customers in the vault
    question: Which customers have a given email address in their vault?
  - id: get-customer-v5
    intent: Get a customer from the vault
    question: What billing and shipping addresses does a particular customer have?
  - id: update-customer-v5
    intent: Update a customer's addresses
    question: How do I change the billing or shipping addresses on an existing customer?
  - id: delete-customer-v5
    intent: Delete a customer from the vault
    question: How do I remove a customer and all their addresses from the vault?
  - id: add-billing-address-v5
    intent: Add a billing address and card to a customer
    question: How do I add a new card and billing address to an existing customer?
  - id: get-billing-address-v5
    intent: Get one billing address of a customer
    question: What are the details of a specific billing address on a customer?
  - id: update-billing-address-v5
    intent: Update a customer's billing address
    question: How do I change the zip code on an existing billing address?
  phrasing_ops: 13
  slug: nmi-customers-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: Query API (query.php) for retrieving transaction, subscription, and invoice data. Intended for existing Classic integrations.
  name: NMI Data and Transaction Reporting API
  phrasing_intents:
  - id: query
    intent: Query past transactions
    question: How do I pull past transactions from the reporting API?
  phrasing_ops: 1
  slug: nmi-data-and-transaction-reporting-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: Cloud device management and payment request endpoints
  name: NMI Devices API
  phrasing_intents:
  - id: list-devices-v5
    intent: List cloud payment devices
    question: Which cloud payment devices are registered to my merchant?
  - id: register-device-v5
    intent: Register a cloud payment device
    question: How do I register a new cloud card reader with my merchant?
  - id: get-device-v5
    intent: Get a cloud payment device
    question: What is the battery and WiFi status of one of my cloud devices?
  - id: update-device-v5
    intent: Rename or set default a cloud device
    question: Can I rename a cloud payment device or make it the default?
  - id: deregister-device-v5
    intent: Deregister a cloud payment device
    question: How do I remove a cloud card reader from my merchant so it can't take payments?
  - id: cancel-device-display-v5
    intent: Cancel a display on a cloud device
    question: How do I clear a QR code or other display off a cloud card reader?
  - id: display-device-qr-code-v5
    intent: Display a QR code on a cloud device
    question: How do I show a QR code on a cloud card reader screen?
  - id: cancel-device-payment-request-v5
    intent: Cancel an in-flight payment on a device
    question: How do I cancel a payment that is still in progress on a cloud card reader?
  phrasing_ops: 19
  slug: nmi-devices-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: The Fee Schedule API from NMI — 2 operation(s) for fee schedule.
  name: NMI Fee Schedule API
  phrasing_intents:
  - id: pullAllFeeSchedules
    intent: List all fee schedules
    question: Which fee schedules are available on my account?
  - id: getFeesInSchedule
    intent: List the fees in a fee schedule
    question: What fees are set on a particular fee schedule?
  phrasing_ops: 2
  slug: nmi-fee-schedule-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: Gateway Features
  name: NMI Gateway Features API
  phrasing_intents:
  - id: createMerchant
    intent: Create a new merchant account
    question: How do I create a new merchant account in the gateway?
  - id: getMerchantList
    intent: List merchant accounts under my partner account
    question: Which merchant accounts sit under my partner account?
  - id: patch_v4-merchants-gateway-id
    intent: Assign a fee schedule or send a merchant's welcome email
    question: How do I assign a fee schedule to a merchant I already created?
  - id: getSpecificMerchantInformation
    intent: Get a merchant's account details
    question: What are the details of a specific merchant account?
  - id: createMerchantKey
    intent: Create an API key for a merchant account
    question: How do I generate a new API key for a merchant?
  - id: getSettlementTime
    intent: Get a processor's settlement time
    question: When does a processor settle funds?
  - id: updatingSettlementTime
    intent: Update a processor's settlement time
    question: How do I change when a processor settles funds?
  - id: getTransactionData
    intent: Report live transactions for a merchant
    question: What transactions have come through a sub-affiliate's merchants?
  phrasing_ops: 10
  slug: nmi-gateway-features-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: Invoice management endpoints
  name: NMI Invoicing API
  phrasing_intents:
  - id: create-invoice-v5
    intent: Create and email an invoice
    question: How do I send a customer an invoice by email?
  - id: list-invoices-v5
    intent: List invoices
    question: Which invoices are still open or unpaid?
  - id: get-invoice-v5
    intent: Get an invoice
    question: What are the details of a specific invoice?
  - id: update-invoice-v5
    intent: Update an existing invoice
    question: Can I change the amount or payment terms on an invoice that already exists?
  - id: close-invoice-v5
    intent: Close an invoice
    question: How do I close an invoice so it can no longer be paid?
  - id: send-invoice-v5
    intent: Email an existing invoice
    question: How do I resend an invoice to a customer by email?
  phrasing_ops: 6
  slug: nmi-invoicing-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: The Marketplace App API from NMI — 1 operation(s) for marketplace app.
  name: NMI Marketplace App API
  phrasing_intents:
  - id: post_v4marketplace_appctvonboarding
    intent: Onboard a CTV merchant
    question: How do I onboard a merchant for CTV?
  phrasing_ops: 1
  slug: nmi-marketplace-app-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: Get all the information required for application submissions
  name: NMI Packages API
  phrasing_intents:
  - id: getPackages
    intent: List application sign-up packages
    question: Which application packages are available for sign-up?
  - id: getPackageById
    intent: Get the rules of a sign-up package
    question: What fields and formats does a particular application package require?
  phrasing_ops: 2
  slug: nmi-packages-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: Recurring payment plan management endpoints
  name: NMI Plans API
  phrasing_intents:
  - id: create-plan-v5
    intent: Create a recurring billing plan
    question: How do I set up a subscription that bills a fixed amount each month?
  - id: list-plans-v5
    intent: List recurring billing plans
    question: What recurring billing plans are set up for subscriptions?
  - id: get-plan-v5
    intent: Get a recurring billing plan
    question: What amount and payment count does a particular plan charge?
  - id: update-plan-v5
    intent: Update a recurring billing plan
    question: What happens to existing subscribers when I change a plan's amount or payments?
  - id: delete-plan-v5
    intent: Delete a recurring billing plan
    question: How do I remove a plan that no one subscribes to anymore?
  phrasing_ops: 5
  slug: nmi-plans-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: Here you can find information about endpoints that provide general services that are useful across a variety workflows.
  name: NMI Processors and Services API
  phrasing_intents:
  - id: cardType
    intent: Look up a card's type
    question: Is a card number a credit, debit or charge card?
  - id: addProcessorService
    intent: Add a processor or value-added service to a merchant
    question: How do I onboard a new processor for a merchant?
  - id: getMerchantProcessorsAndValueAddedServicesDetails
    intent: List a merchant's processors and services
    question: Which processors and value-added services are active for a merchant?
  - id: checkServices
    intent: List services available to offer merchants
    question: What services can I offer to new merchants?
  - id: getProcessorConfig
    intent: Get the config for a processor
    question: What fields do I need to add a specific processor?
  phrasing_ops: 5
  slug: nmi-processors-and-services-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: Product management endpoints for the Product Manager
  name: NMI Products API
  phrasing_intents:
  - id: create-product-v5
    intent: Create a product
    question: How do I add a new product to the Product Manager?
  - id: list-products-v5
    intent: List products in Product Manager
    question: What products are available in the Product Manager?
  - id: get-product-v5
    intent: Get a product by SKU
    question: What are the details of a product with a given SKU?
  - id: update-product-v5
    intent: Update a product
    question: How do I change the price of an existing product?
  - id: delete-product-v5
    intent: Delete a product
    question: How do I remove a product from the Product Manager?
  phrasing_ops: 5
  slug: nmi-products-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: Subscription management endpoints
  name: NMI Subscriptions API
  phrasing_intents:
  - id: create-subscription-v5
    intent: Create a recurring subscription
    question: How do I start a recurring subscription from a saved card?
  - id: list-subscriptions-v5
    intent: List subscriptions
    question: Which subscriptions are set up in my account?
  - id: get-subscription-v5
    intent: Get a subscription
    question: What are the details of one subscription?
  - id: update-subscription-v5
    intent: Update a subscription's billing info
    question: How do I change the amount or frequency of an existing subscription?
  - id: delete-subscription-v5
    intent: Delete a subscription
    question: How do I stop a customer's recurring charges?
  phrasing_ops: 5
  slug: nmi-subscriptions-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: Core payment processing operations including credit card, ACH, and cash transactions
  name: NMI Transactions API
  phrasing_intents:
  - id: processTransaction
    intent: Process a card payment
    question: How do I take a card payment over the NMI gateway?
  phrasing_ops: 1
  slug: nmi-transactions-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: Here you can find information about webhook events
  name: NMI Webhook Events API
  slug: nmi-webhook-events-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: Manage Webhook Subscriptions
  name: NMI Webhook Subscriptions API
  phrasing_intents:
  - id: getSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions are set up for my account?
  - id: createSubscription
    intent: Subscribe a callback URL to events
    question: How do I get webhook notifications sent to my server when events happen?
  - id: getSubscription
    intent: Get a webhook subscription
    question: What callback URL and events does a given webhook subscription have?
  - id: updateSubscription
    intent: Change a webhook subscription
    question: Can I change the callback URL of an existing webhook subscription?
  - id: deleteSubscription
    intent: Unsubscribe a callback URL
    question: How do I stop webhook notifications being sent to a URL?
  phrasing_ops: 5
  slug: nmi-webhook-subscriptions-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: The Merchants API from NMI, for merchants.
  name: NMI Merchants API
  phrasing_intents:
  - id: createMerchant
    intent: Create a merchant account in the gateway
    question: How do I create a new merchant account so I can add processors and value-added services?
  - id: getMerchantList
    intent: Search merchant accounts
    question: Which merchants are boarded under my partner account?
  - id: patch_v4-merchants-gateway-id
    intent: Assign a fee schedule or send a merchant's welcome email
    question: How do I assign a fee schedule to a merchant?
  - id: getSpecificMerchantInformation
    intent: Get a merchant's details
    question: What are the details of one merchant account?
  - id: createMerchantKey
    intent: Create an API key for a merchant
    question: How do I generate a new API key for a merchant?
  phrasing_ops: 5
  slug: nmi-merchants-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: The Settlement Time API from NMI, for settlement time.
  name: NMI Settlement Time API
  phrasing_intents:
  - id: getSettlementTime
    intent: Get a processor's settlement time
    question: What time does a processor settle funds each day?
  - id: updatingSettlementTime
    intent: Change a processor's settlement time
    question: How do I change when a processor settles its funds?
  phrasing_ops: 2
  slug: nmi-settlement-time-api
- baseURL: https://secure.networkmerchants.com
  baseurl_source: declared
  description: The Users API from NMI, for users.
  name: NMI Users API
  phrasing_intents:
  - id: checkUsernameAvailability
    intent: Check whether a username is available
    question: Is a username already taken before I create a merchant?
  - id: getMerchantOrPartnerUserInfo
    intent: Look up users under a merchant or partner
    question: Which users belong to a merchant or sub-affiliate account?
  phrasing_ops: 2
  slug: nmi-users-api
artifact_total: 123
asyncapis:
- description: ''
  name: Nmi Webhooks
  slug: nmi-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/nmi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/nmi/sandbox/nmi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nmi-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.nmi.com/developers/security/
- group: build
  href: https://artifacts.apis.io/nmi/errors/nmi-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/nmi-decline-codes.yml
- group: other
  href: https://artifacts.apis.io/nmi/overlays/nmi-affiliates-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nmi-affiliates-api-phrasing-overlay.yaml
- group: build
  href: https://artifacts.apis.io/nmi/integrations/nmi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/nmi-integration-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nmi.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nmi.com/docs/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nmi.com/
- group: auth
  href: https://artifacts.apis.io/nmi/security/nmi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nmi-trust-center.yml
- group: other
  href: https://artifacts.apis.io/nmi/capabilities/nmi-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/nmi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nmi/agentic-access/nmi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nmi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nmi/rules/nmi-rules.yml
  title: ''
  type: Spectral
  url: rules/nmi-rules.yml
- group: design
  href: https://artifacts.apis.io/nmi/json-ld/nmi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nmi-context.jsonld
- group: design
  href: https://artifacts.apis.io/nmi/vocabulary/nmi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nmi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nmi/asyncapi/nmi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nmi-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nmi/data-model/nmi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nmi-data-model.yml
- group: design
  href: https://artifacts.apis.io/nmi/conventions/nmi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nmi-conventions.yml
- group: design
  href: https://artifacts.apis.io/nmi/conventions/nmi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nmi-conventions.yml
- group: design
  href: https://artifacts.apis.io/nmi/errors/nmi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nmi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nmi/conformance/nmi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nmi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nmi/llms/nmi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nmi-llms.txt
- group: agent
  href: https://artifacts.apis.io/nmi/mcp/nmi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nmi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nmi/well-known/nmi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nmi-well-known.yml
- group: other
  href: https://artifacts.apis.io/nmi/hosts/nmi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nmi-hosts.yml
- group: other
  href: https://artifacts.apis.io/nmi/vendors/nmi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nmi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nmi.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nmi.com/policy/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.nmi.com/about-us/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.nmi.com/about-us/leadership/
- group: auth
  href: https://artifacts.apis.io/nmi/scopes/nmi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nmi-scopes.yml
- group: auth
  href: https://artifacts.apis.io/nmi/authentication/nmi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nmi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://nmi.com
- group: auth
  href: https://artifacts.apis.io/nmi/security/nmi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nmi-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://docs.nmi.com
- group: other
  title: ''
  type: Developer Experience
  url: https://www.nmi.com/dev-experience/
- group: build
  title: ''
  type: SDKs
  url: https://www.nmi.com/payment-gateway-sdks-apis/
- group: start
  title: ''
  type: Integration Portal
  url: https://secure.networkmerchants.com/gw/merchants/resources/integration/integration_portal.php
- group: operate
  title: ''
  type: Support
  url: https://support.nmi.com
- group: company
  title: ''
  type: Blog
  url: https://www.nmi.com/blog/
- group: operate
  title: ''
  type: Contact
  url: https://www.nmi.com/about-us/contact-us/
- group: commercial
  href: https://artifacts.apis.io/nmi/terms/nmi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nmi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nmi/privacy/nmi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nmi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nmi/eligibility/nmi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nmi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nmi/data-license/nmi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nmi-data-license.yml
created: '2026-06-13'
description: NMI is a global embedded payments enablement platform providing full-stack payment technology with REST APIs for payment processing, tokenization, recurring billing, customer vault management, and payment facilitation across ecommerce, in-person, mobile, and unattended acquisition channels. With over 20 years of operation, NMI connects 1.2 million active merchants, 6,000 channel partners, and 150+ processor connections, processing over $502 billion in annual payments volume.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nmi.png
json_schemas:
- name: ACH - Credit
  property_count: 128
  slug: nmi-achcredit-request
- name: ACH - Sale
  property_count: 128
  slug: nmi-achsale-request
- name: Add processor
  property_count: 20
  slug: nmi-add-processor-request
- name: Response
  property_count: 34
  slug: nmi-add-processor-service-response
- name: Adding Apple Pay to a Merchant
  property_count: 1
  slug: nmi-adding-apple-pay-to-amerchant-request
- name: Adding Apple Pay to a Merchant
  property_count: 1
  slug: nmi-adding-apple-pay-to-amerchant-response
- name: application-document
  property_count: 7
  slug: nmi-application-document
- name: Response
  property_count: 29
  slug: nmi-assign-fee-schedule-to-merchant-response
- name: Billing Address Response
  property_count: 16
  slug: nmi-billing-address-response
- name: Lookup Card Type
  property_count: 1
  slug: nmi-card-type-lookup-request
- name: Response
  property_count: 0
  slug: nmi-check-available-services-response
- name: ConversationAmountInput
  property_count: 0
  slug: nmi-conversation-amount-input
- name: ConversationCustomerPhoneWithDashes
  property_count: 0
  slug: nmi-conversation-customer-phone-with-dashes
- name: ConversationExpirationDateInput
  property_count: 0
  slug: nmi-conversation-expiration-date-input
- name: ConversationId
  property_count: 0
  slug: nmi-conversation-id
- name: ConversationInstructions
  property_count: 0
  slug: nmi-conversation-instructions
- name: Customer Vault Billing Request
  property_count: 17
  slug: nmi-create-customer-billing
- name: Create Customer Request
  property_count: 4
  slug: nmi-create-customer-request
- name: Create Invoice Request
  property_count: 10
  slug: nmi-create-invoice-request
- name: Response
  property_count: 6
  slug: nmi-create-merchant-keys-response
- name: Create a Merchant
  property_count: 19
  slug: nmi-create-merchant-request
- name: Response
  property_count: 29
  slug: nmi-create-merchant-response
- name: Credit Card - Capture
  property_count: 8
  slug: nmi-credit-card-capture-request
- name: Credit Card - Complete Partial Payment in Full
  property_count: 126
  slug: nmi-credit-card-payment-in-full-partial-request
- name: Credit Card - Sale
  property_count: 127
  slug: nmi-credit-card-sale-request
- name: Customer Response
  property_count: 6
  slug: nmi-customer-response
- name: Device List Response
  property_count: 5
  slug: nmi-device-list-response
- name: Device Response
  property_count: 15
  slug: nmi-device-response
- name: full-application
  property_count: 7
  slug: nmi-full-application
- name: Response
  property_count: 0
  slug: nmi-get-fees-in-schedule-response
- name: Response
  property_count: 8
  slug: nmi-get-merchant-list-response
- name: Response
  property_count: 0
  slug: nmi-get-merchant-or-partner-user-info-response
- name: Report Response
  property_count: 8
  slug: nmi-get-merchant-processors-and-value-added-services-details-response
- name: Response
  property_count: 15
  slug: nmi-get-processor-config-response
- name: Get Settlement Time Response
  property_count: 38
  slug: nmi-get-settlement-time-response
- name: Response
  property_count: 27
  slug: nmi-get-specific-merchant-information-response
- name: Get Sub-Affiliate List
  property_count: 5
  slug: nmi-get-sub-affiliates-list-request
- name: Response
  property_count: 8
  slug: nmi-get-sub-affiliates-list-response
- name: Response
  property_count: 8
  slug: nmi-get-transaction-data-response
- name: Invoice Response
  property_count: 15
  slug: nmi-invoice-response
- name: NmiRecordId
  property_count: 0
  slug: nmi-nmi-record-id
- name: Collection of Fields
  property_count: 6
  slug: nmi-package-collection
- name: package-fields
  property_count: 0
  slug: nmi-package-fields
- name: pagination
  property_count: 4
  slug: nmi-pagination
- name: Device Payment Validate Request
  property_count: 16
  slug: nmi-payment-device-validate-request
- name: Payment Request Cancellation Response
  property_count: 4
  slug: nmi-payment-request-cancellation-response
- name: Payment Request Status Response
  property_count: 5
  slug: nmi-payment-request-status-response
- name: PlanCreateRequest
  property_count: 4
  slug: nmi-plan-create-request
- name: Plan Response
  property_count: 8
  slug: nmi-plan-response
- name: Plan Update Request
  property_count: 5
  slug: nmi-plan-update-request
- name: Product Create Request
  property_count: 11
  slug: nmi-product-create-request
- name: Product Response V5
  property_count: 13
  slug: nmi-product-response-v5
- name: Product Update Request
  property_count: 10
  slug: nmi-product-update-request
- name: Prompt Request Status Response
  property_count: 6
  slug: nmi-prompt-request-status-response
- name: Pull All Fee Schedules
  property_count: 3
  slug: nmi-pull-all-fee-schedules-request
- name: Response
  property_count: 6
  slug: nmi-pull-all-fee-schedules-response
- name: Response - Customer Vault Report Type
  property_count: 1
  slug: nmi-query-customer-vault-response
- name: Response - Invoicing Report Type
  property_count: 1
  slug: nmi-query-invoicing-response
- name: Response - Profile Report Type With Processor Details
  property_count: 1
  slug: nmi-query-profile-with-processor-details-response
- name: Response - Recurring Plans Report Type
  property_count: 1
  slug: nmi-query-recurring-plan-response
- name: Response - Recurring Report Type
  property_count: 1
  slug: nmi-query-recurring-response
- name: Response
  property_count: 1
  slug: nmi-query-response
- name: Querying A Merchant's Apple Pay Status
  property_count: 1
  slug: nmi-querying-amerchants-apple-pay-status200-response
- name: Response
  property_count: 19
  slug: nmi-response
- name: scope-types
  property_count: 0
  slug: nmi-scope-types
- name: See Merchants' Billing
  property_count: 4
  slug: nmi-see-merchant-billing-request
- name: Response
  property_count: 8
  slug: nmi-see-merchant-billing-response
- name: See Merchants' Billing
  property_count: 4
  slug: nmi-see-your-commission-request
- name: Response
  property_count: 8
  slug: nmi-see-your-commission-response
- name: Subscription Create Request
  property_count: 7
  slug: nmi-subscription-create-request
- name: Subscription Response
  property_count: 9
  slug: nmi-subscription-response
- name: subscription
  property_count: 6
  slug: nmi-subscription
- name: Subscription Update Request
  property_count: 14
  slug: nmi-subscription-update-request
- name: Update Customer Request
  property_count: 4
  slug: nmi-update-customer-request
- name: Update Customer Vault Billing Request
  property_count: 17
  slug: nmi-update-customer-vault-billing-request
- name: Update Invoice Request
  property_count: 10
  slug: nmi-update-invoice-request
- name: Updating Settlement Time
  property_count: 1
  slug: nmi-updating-settlement-time-request
- name: Response
  property_count: 38
  slug: nmi-updating-settlement-time-response
jsonld:
- class_count: 120
  name: Nmi Context
  property_count: 423
  slug: nmi-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.nmi.com over HTTP; 7 tools listed.
  name: NMI MCP Server
  slug: nmi
modified: '2026-09-16'
name: NMI
nav: Providers
network: true
overview: 'NMI publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Webhook Events API, Payments Sign-Up API, Affiliates API, and 26 more. Tagged areas include Payments, Payment Gateway, Payment Processing, Tokenization, and Recurring Billing.


  The NMI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  NMI''s developer surface includes sandbox, API reference, getting-started guide, documentation, authentication, developer portal, support, and 38 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 16
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: NMI API Rules
  rule_count: 59
  severity_counts:
    error: 35
    hint: 0
    info: 5
    warn: 19
  slug: nmi-rules
scopes:
- name: NMI Scopes
  scope_count: 6
  slug: nmi-scopes
  summary_line: 6 scopes · clientCredentials
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.63
      facet: regulatory
      mean: 19.5
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.44
  coverage:
    artifact_dirs: 42
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.3
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 79.9
    developer_ergonomics: 72.6
    discoverability: 76.7
    operational_transparency: 7.1
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 26
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nmi/nmi-2026-06-20T190340.png
security:
- kind: authentication
  name: NMI Authentication
  slug: nmi-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: NMI Domain Security
  slug: nmi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: NMI Trust Center
  slug: nmi-trust-center
  summary_line: PCI DSS, GDPR
skill_count: 4
skills:
- name: nmi-create-customer-with-addresses
  slug: nmi-create-customer-with-addresses
- name: nmi-process-sale-and-capture
  slug: nmi-process-sale-and-capture
- name: nmi-process-transaction-and-fetch-data
  slug: nmi-process-transaction-and-fetch-data
- name: nmi-provision-merchant
  slug: nmi-provision-merchant
slug: nmi
tags:
- Payments
- Payment Gateway
- Payment Processing
- Tokenization
- Recurring Billing
- Customer Vault
- Fintech
- Embedded Payments
- Payment Facilitation
website: https://nmi.com
---
