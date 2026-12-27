---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: false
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
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: JustiFi Agentic Access
  operation_count: 90
  slug: justifi-agentic-access
  summary_line: 90 operations · 41 acting
api_count: 1
apis:
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: 'ACH return fees are fees charged by financial institutions when an ACH (Automated Clearing House) transaction is returned due to insufficient funds or other reasons. If an ACH transaction is returned '
  name: JustiFi Ach Return Fees API
  phrasing_intents:
  - id: GetAchReturnFee
    intent: Get an ACH return fee
    question: What are the details of a returned ACH return fee?
  phrasing_ops: 1
  slug: justifi-ach-return-fees-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: Creating an Address entity provides the necessary information to identify and locate a physical address. It may be associated with an Identity entity or Business entity to provide a more complete pict
  name: JustiFi Address API
  phrasing_intents:
  - id: CreateAddress
    intent: Create an address
    question: How do I add a new address to a customer?
  - id: ListAddresses
    intent: List addresses on the platform
    question: Which addresses are stored for my platform?
  - id: UpdateAddress
    intent: Update an address
    question: How do I change a customer's address?
  - id: GetAddress
    intent: Get an address
    question: What are the details of one address?
  phrasing_ops: 4
  slug: justifi-address-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: The API Credentials API from JustiFi — 1 operation(s) for api credentials.
  name: JustiFi API Credentials API
  phrasing_intents:
  - id: CreateAccessToken
    intent: Get an access token for the API
    question: How do I get a bearer access token to call the JustiFi API?
  phrasing_ops: 1
  slug: justifi-api-credentials-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: Balance transactions are the reflection of any movement of funds that affects the balance of an account. Oftentimes, a single financial transaction (like a payment) will result in the creation of many
  name: JustiFi Balance Transactions API
  phrasing_intents:
  - id: ListBalanceTransactions
    intent: List balance transactions
    question: What balance transactions have been recorded on my account?
  - id: GetBalanceTransaction
    intent: Get a balance transaction
    question: How do I look up one balance transaction by id?
  phrasing_ops: 2
  slug: justifi-balance-transactions-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: Create/manage bank accounts for your businesses. These accounts are used for paying out earnings for usage of various products, for example card processing.
  name: JustiFi Bank Account API
  phrasing_intents:
  - id: CreateBankAccount
    intent: Add a bank account
    question: How do I add a bank account for a business?
  - id: ListBankAccounts
    intent: List a business's bank accounts
    question: Which bank accounts have I created for a business?
  - id: GetBankAccount
    intent: Get a bank account
    question: What are the details of a bank account?
  phrasing_ops: 3
  slug: justifi-bank-account-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: The Bind Insurance API from JustiFi — 1 operation(s) for bind insurance.
  name: JustiFi Bind Insurance API
  phrasing_intents:
  - id: BindInsurance
    intent: Bind an insurance policy with a partner
    question: How do I bind an insurance policy with a JustiFi insurance partner?
  phrasing_ops: 1
  slug: justifi-bind-insurance-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: Creating a business entity is an essential step in integrating your business operations with JustiFi. It is also necessary to comply with local laws and regulations governing your operations. To creat
  name: JustiFi Business API
  phrasing_intents:
  - id: CreateBusiness
    intent: Create a business entity
    question: How do I add a new business to the platform?
  - id: ListBusinesses
    intent: List businesses on the platform
    question: Which businesses are registered on my platform?
  - id: UpdateBusiness
    intent: Update a business entity
    question: Can I change a business's website or phone number?
  - id: GetBusiness
    intent: Get a business entity
    question: What details are stored for a business?
  phrasing_ops: 4
  slug: justifi-business-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: Checkouts can be used to collect payments directly via API, or using our Checkout component. You can use a checkout to complete a payment via JustiFi, via BNPL, via terminal, and to purchase insurance
  name: JustiFi Checkouts API
  phrasing_intents:
  - id: CreateCheckout
    intent: Create a checkout
    question: How do I collect a card or ACH payment from a customer?
  - id: ListCheckouts
    intent: List checkouts
    question: Which checkouts have I created?
  - id: GetCheckout
    intent: Get a checkout
    question: What is the status of a checkout?
  - id: UpdateCheckout
    intent: Change a checkout's amount or description
    question: Can I raise the amount of an existing checkout?
  - id: CompleteCheckout
    intent: Complete a checkout and capture payment
    question: How do I capture a payment on a checkout?
  - id: RefundCheckout
    intent: Refund a checkout
    question: Can I refund only part of a checkout?
  phrasing_ops: 6
  slug: justifi-checkouts-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: A customer may dispute their payment with the card issuer/bank if they believe the charge is erroneous. When this happens, a dispute record is created and associated with their original payment.
  name: JustiFi Disputes API
  phrasing_intents:
  - id: ListDisputes
    intent: List chargeback disputes
    question: Which disputes are open against my charges?
  - id: GetDispute
    intent: Get a dispute
    question: What are the details of one chargeback dispute?
  - id: UpdateDispute
    intent: Update a dispute's metadata
    question: Can I add notes to a dispute?
  - id: CreateDisputeEvidence
    intent: Create dispute evidence
    question: How do I upload evidence for a chargeback?
  - id: UpdateDisputeResponse
    intent: Update a chargeback response
    question: Can I edit a chargeback response I already submitted?
  - id: SubmitDisputeResponse
    intent: Respond to a cardholder chargeback
    question: How do I challenge a cardholder chargeback with evidence?
  phrasing_ops: 6
  slug: justifi-disputes-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: Create/manage documents attached to your businesses and identities. When a document record is created using this API the response object returns a presigned url used to upload this document to an encr
  name: JustiFi Document API
  phrasing_intents:
  - id: CreateDocument
    intent: Upload a document and get a presigned URL
    question: How do I upload a file so I can attach it to a payment?
  - id: ListDocuments
    intent: List uploaded documents
    question: Which documents have I uploaded to JustiFi?
  - id: GetDocument
    intent: Get a document and its download URL
    question: Where can I download a document I uploaded?
  phrasing_ops: 3
  slug: justifi-document-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: 'Standard Fee Configurations allow platforms to set per-sub-account fee rates that are automatically applied at payment time. Configurations are managed per fee type — creating a new configuration for '
  name: JustiFi Fee Configurations API
  phrasing_intents:
  - id: ListFeeConfigurations
    intent: List active fee configurations for a sub account
    question: Which standard fee configurations are currently active for my sub account?
  - id: ListScheduledFeeConfigurations
    intent: List upcoming fee configurations
    question: What fee configurations are scheduled to start in the future for my sub account?
  - id: CreateFeeConfiguration
    intent: Create a fee configuration for a sub account
    question: How do I set a new standard fee rate for my sub account?
  - id: GetFeeConfiguration
    intent: Get the active fee configuration for a fee type
    question: What is the current fee rate for a specific fee type on my sub account?
  - id: GetFeeConfigurationHistory
    intent: List fee configurations for a sub account
    question: What standard fee configurations have been set up for a sub account?
  phrasing_ops: 5
  slug: justifi-fee-configurations-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: 'Creating an identity establishes a unique identification for people associated with your business. Accurately providing your information is crucial in ensuring that your identity is properly verified '
  name: JustiFi Identity API
  phrasing_intents:
  - id: CreateIdentity
    intent: Add a person's identity
    question: How do I add a person's name and birth date as an identity?
  - id: ListIdentities
    intent: List identities
    question: Which people have identities on my platform?
  - id: UpdateIdentity
    intent: Update an identity
    question: How do I change an existing identity's email or phone?
  - id: GetIdentity
    intent: Get an identity
    question: What name and birth date are on a given identity?
  phrasing_ops: 4
  slug: justifi-identity-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: Payment method groups are a way to associate payment methods to a single group for easy access.
  name: JustiFi Payment Method Groups API
  phrasing_intents:
  - id: CreatePaymentMethodGroup
    intent: Create a payment method group
    question: How do I group payment methods together for filtering?
  - id: ListPaymentMethodGroup
    intent: List payment method groups
    question: Which payment method groups are set up on my account?
  - id: GetPaymentMethodGroup
    intent: Get a payment method group
    question: What payment methods are in a particular group?
  - id: PatchPaymentMethodGroup
    intent: Add payment methods to a group
    question: How do I add payment methods to an existing group?
  - id: RemovePaymentMethodFromGroup
    intent: Remove a payment method from a group
    question: How do I take a payment method out of a group?
  phrasing_ops: 5
  slug: justifi-payment-method-groups-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: Payment methods refer to the specific form of payment each customer uses (e.g. their credit card). Payment methods are tokenized, then charged at time of payment.
  name: JustiFi Payment Methods API
  phrasing_intents:
  - id: CreatePaymentMethod
    intent: Save a new payment method
    question: How do I store a card on file for a customer?
  - id: ListPaymentMethods
    intent: List stored payment methods
    question: Which cards and bank accounts are saved on my account?
  - id: GetPaymentMethod
    intent: Get a stored payment method
    question: What card details are stored for a payment method?
  - id: UpdatePaymentMethod
    intent: Change a stored payment method
    question: How do I change the expiration date on a saved card?
  - id: ClonePaymentMethod
    intent: Copy a payment method to another sub account
    question: How do I share a saved card between sub accounts?
  phrasing_ops: 5
  slug: justifi-payment-methods-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: 'To charge a payment method the desired amount, you''ll use a payment. You can choose whether to charge a payment method that''s already been tokenized or tokenize a new one when you create the payment. '
  name: JustiFi Payments API
  phrasing_intents:
  - id: CreatePayment
    intent: Charge a payment method
    question: How do I charge a card or bank account in one step?
  - id: ListPayments
    intent: List payments
    question: Which payments have been made on my account?
  - id: GetPayment
    intent: Get a payment
    question: What is the status of a particular payment?
  - id: UpdatePayment
    intent: Update a payment's description or metadata
    question: Can I change the description on an existing payment?
  - id: CapturePayment
    intent: Capture an authorized payment
    question: How do I charge a card after authorizing it?
  - id: CreateRefund
    intent: Refund a payment
    question: How do I refund a customer's payment?
  - id: VoidPayment
    intent: Void a payment before settlement
    question: Can I cancel a payment before it settles?
  - id: GetPaymentBalanceTransactions
    intent: List a payment's balance transactions
    question: What balance transactions are linked to a payment?
  phrasing_ops: 8
  slug: justifi-payments-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: A payout hold is a resource that temporarily hold or pause payouts for a sub account. This feature is used for risk management, compliance, or business rule enforcement. Holds can be created automatic
  name: JustiFi Payout Holds API
  phrasing_intents:
  - id: ListPayoutHolds
    intent: List payout holds
    question: Which payouts are currently on hold?
  - id: GetPayoutHold
    intent: Get a payout hold
    question: What are the details of one payout hold?
  phrasing_ops: 2
  slug: justifi-payout-holds-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: 'Each day, a payout containing that day''s funds is automatically created for the purpose of distributing those funds to the active bank account. Payout amounts are calculated by summing the associated '
  name: JustiFi Payouts API
  phrasing_intents:
  - id: ListPayouts
    intent: List payouts
    question: Which payouts have been processed this month?
  - id: GetPayout
    intent: Get a payout
    question: What is the status of a specific payout?
  - id: UpdatePayout
    intent: Update a payout's metadata
    question: Can I add notes to a payout after it's processed?
  - id: GetPayoutCsvReport
    intent: Download a payout CSV report (deprecated)
    question: Can I still download a payout CSV report by report ID?
  phrasing_ops: 4
  slug: justifi-payouts-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: Proceeds represent your platform's take-home portion of the fees from your sub account's financial transactions. Proceeds are batched together according to the payout schedule configured on your accou
  name: JustiFi Proceeds API
  phrasing_intents:
  - id: ListProceeds
    intent: List proceeds payouts
    question: Which payouts have been made to my account?
  - id: GetProceeds
    intent: Get a proceeds payout
    question: What are the details of one proceeds payout?
  - id: GetProceedsReport
    intent: Get a proceeds report (deprecated)
    question: Can I still fetch a proceeds report by ID?
  phrasing_ops: 3
  slug: justifi-proceeds-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: Provisioning API for Products serves as an automated interface to configure resources based on your current entities informations, for example creating an account for card processing.
  name: JustiFi Provisioning API
  phrasing_intents:
  - id: ProductProvisioning
    intent: Provision a product for a business
    question: How do I provision a product for a business?
  phrasing_ops: 1
  slug: justifi-provisioning-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: When you refund a payment, a refund object is created. You can retrieve information about the refunds you've issued.
  name: JustiFi Refunds API
  phrasing_intents:
  - id: CreateRefund
    intent: Refund a payment
    question: How do I refund a customer's payment?
  - id: ListRefunds
    intent: List refunds
    question: Which refunds have been issued on my account?
  - id: GetRefund
    intent: Get a refund
    question: What is the status of a specific refund?
  - id: UpdateRefund
    intent: Update a refund's metadata
    question: Can I change the metadata on a refund?
  phrasing_ops: 4
  slug: justifi-refunds-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: Reports can be used to pull data for various different resources. They are CSV format, and can be filtered by date and sub account. Once a the create endpoint is called via POST, a report will be in `
  name: JustiFi Reports API
  phrasing_intents:
  - id: CreateReport
    intent: Create a report
    question: How do I generate a report for a date range?
  - id: ListSubAccounts
    intent: List generated reports
    question: Which reports have been generated in my account?
  - id: GetReport
    intent: Get a report's download URL
    question: How do I download a generated report?
  phrasing_ops: 3
  slug: justifi-reports-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: 'JustiFi provides a card present solution which allows you to collect a payment via a terminal provider via one of our technology partners. To collect a payment via terminal, you must first ensure you '
  name: JustiFi Terminals API
  phrasing_intents:
  - id: payTerminal
    intent: Send a checkout to a terminal
    question: How do I send a checkout to a terminal for payment?
  - id: listTerminals
    intent: List card terminals
    question: Which card terminals do I have?
  - id: getTerminal
    intent: Get a card terminal
    question: What are the details of one terminal?
  - id: updateTerminal
    intent: Rename a card terminal
    question: Can I rename a terminal?
  - id: getTerminalStatus
    intent: Get a terminal's status
    question: Is my terminal online?
  - id: postIdentifyTerminal
    intent: Make a terminal display its nickname
    question: Can I make a terminal show its nickname on screen?
  phrasing_ops: 6
  slug: justifi-terminals-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: Terminals Orders API for order management
  name: JustiFi Terminals Orders API
  phrasing_intents:
  - id: GetTerminalsOrder
    intent: Get a terminal order
    question: What is the status of a terminal order I placed?
  - id: ListTerminalsOrders
    intent: List terminal orders
    question: Which terminal orders have I placed?
  - id: terminalsOrder
    intent: Order terminals from a partner
    question: How do I order terminals from a technology partner?
  phrasing_ops: 3
  slug: justifi-terminals-orders-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: Legally binding rules and agreements that outline the rights, responsibilities, and limitations governing the use of the platform.
  name: JustiFi Terms and Conditions API
  phrasing_intents:
  - id: TermsAndConditions
    intent: Accept the current Terms and Conditions
    question: How do I accept the current Terms and Conditions for a business?
  phrasing_ops: 1
  slug: justifi-terms-and-conditions-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: The Voids API from JustiFi — 1 operation(s) for voids.
  name: JustiFi Voids API
  phrasing_intents:
  - id: VoidPayment
    intent: Void a payment before settlement
    question: Can I cancel a payment before it settles?
  phrasing_ops: 1
  slug: justifi-voids-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: The Web Component Tokens API from JustiFi — 1 operation(s) for web component tokens.
  name: JustiFi Web Component Tokens API
  phrasing_intents:
  - id: CreateWebComponentToken
    intent: Generate a web component token
    question: How do I get a token to render a web component on my frontend?
  phrasing_ops: 1
  slug: justifi-web-component-tokens-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: The Events API from JustiFi — 0 operation(s) for events.
  name: JustiFi Events API
  slug: justifi-events-api
- baseURL: https://api.justifi.ai/v1
  baseurl_source: declared
  description: Sub Accounts are the representation of your platform's customers for payment processing in JustiFi and are associated with your platform account.
  name: JustiFi Subaccounts API
  phrasing_intents:
  - id: CreateSubAccount
    intent: Create a sub account (deprecated)
    question: Can I still create sub accounts through the API?
  - id: ListSubAccounts
    intent: List sub accounts on my platform
    question: Which sub accounts have I created on my platform?
  - id: GetSubAccount
    intent: Get a sub account
    question: What details are stored for one sub account?
  - id: GetPayoutAccount
    intent: Get a sub account's payout bank account
    question: Which bank account is set up for payouts on a sub account?
  - id: GetSubAccountSettings
    intent: Get a sub account's settings
    question: What settings are configured on a sub account?
  phrasing_ops: 5
  slug: justifi-subaccounts-api
artifact_total: 64
asyncapis:
- description: ''
  name: Justifi Webhooks
  slug: justifi-webhooks
collections:
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees API
  slug: open-justifi-ach-return-fees-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Address API
  slug: open-justifi-address-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees API Credentials API
  slug: open-justifi-api-credentials-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Balance Transactions API
  slug: open-justifi-balance-transactions-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Bank Account API
  slug: open-justifi-bank-account-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Bind Insurance API
  slug: open-justifi-bind-insurance-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Business API
  slug: open-justifi-business-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Checkouts API
  slug: open-justifi-checkouts-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Disputes API
  slug: open-justifi-disputes-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Document API
  slug: open-justifi-document-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Fee Configurations API
  slug: open-justifi-fee-configurations-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Identity API
  slug: open-justifi-identity-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Payment Method Groups API
  slug: open-justifi-payment-method-groups-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Payment Methods API
  slug: open-justifi-payment-methods-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Payments API
  slug: open-justifi-payments-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Payout Holds API
  slug: open-justifi-payout-holds-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Payouts API
  slug: open-justifi-payouts-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Proceeds API
  slug: open-justifi-proceeds-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Provisioning API
  slug: open-justifi-provisioning-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Refunds API
  slug: open-justifi-refunds-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Reports API
  slug: open-justifi-reports-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Sub Accounts API
  slug: open-justifi-sub-accounts-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Terminals API
  slug: open-justifi-terminals-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Terminals Orders API
  slug: open-justifi-terminals-orders-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Terms and Conditions API
  slug: open-justifi-terms-and-conditions-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Voids API
  slug: open-justifi-voids-api
- collection_type: open
  name: JustiFi API Documentation Ach Return Fees Web Component Tokens API
  slug: open-justifi-web-component-tokens-api
common:
- group: commercial
  href: https://artifacts.apis.io/justifi/plans/justifi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/justifi-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/justifi/capabilities/justifi-capability-edges.yml
  title: JustiFi Business Capability Map
  type: CapabilityMap
  url: capabilities/justifi-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/justifi/overlays/justifi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/justifi-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.justifi.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.justifi.tech/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.justifi.tech/api-spec
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.justifi.tech/gettingStarted
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/justifi-tech
- group: company
  title: ''
  type: Blog
  url: https://justifi.ai/resources/posts
- group: operate
  title: ''
  type: StatusPage
  url: https://status.justifi.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://justifi.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.justifi.ai/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://justifi.ai/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://justifi.ai/security
- group: build
  href: https://artifacts.apis.io/justifi/packages/justifi-packages.yml
  title: ''
  type: Packages
  url: packages/justifi-packages.yml
- group: build
  href: https://artifacts.apis.io/justifi/packages/justifi-packages.yml
  title: ''
  type: SDKs
  url: packages/justifi-packages.yml
- group: build
  href: https://artifacts.apis.io/justifi/cli/justifi-cli.yml
  title: ''
  type: CLI
  url: cli/justifi-cli.yml
- group: design
  href: https://artifacts.apis.io/justifi/components/justifi-components.yml
  title: ''
  type: Components
  url: components/justifi-components.yml
- group: agent
  href: https://artifacts.apis.io/justifi/mcp/justifi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/justifi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/justifi/llms/justifi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/justifi-llms.txt
- group: auth
  href: https://artifacts.apis.io/justifi/authentication/justifi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/justifi-authentication.yml
- group: design
  href: https://artifacts.apis.io/justifi/conventions/justifi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/justifi-conventions.yml
- group: design
  href: https://artifacts.apis.io/justifi/conventions/justifi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/justifi-conventions.yml
- group: design
  href: https://artifacts.apis.io/justifi/lifecycle/justifi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/justifi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/justifi/conformance/justifi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/justifi-conformance.yml
- group: start
  href: https://artifacts.apis.io/justifi/sandbox/justifi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/justifi-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/justifi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/justifi/agentic-access/justifi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/justifi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/justifi/security/justifi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justifi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.justifi.ai
- group: other
  href: https://artifacts.apis.io/justifi/privacy/justifi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/justifi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/justifi/compliance/justifi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/justifi-compliance.yml
created: '2026-07-17'
description: JustiFi is an embedded-payments and PayFac-as-a-service platform that lets SaaS companies add payment processing to their software. Its REST API (base https://api.justifi.ai/v1) plus StencilJS web components handle sub-merchant onboarding, card and bank-account tokenization, payments, refunds, disputes, payouts, proceeds, checkouts, and card-present terminals, while JustiFi carries the PCI-DSS Level 1, SOC 2, and GDPR compliance burden. Authentication is OAuth 2.0 client-credentials yielding 24-hour Bearer tokens, with idempotent money movement, cursor pagination, and webhook events. Backed by Emergence Capital.
finops:
- has_sources: true
  method: derived
  name: JustiFi Finops
  primary_unit: ''
  service_category: ''
  slug: justifi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/justifi.png
layout: provider
modified: '2026-07-19'
name: JustiFi
nav: Providers
network: true
overview: 'JustiFi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Ach Return Fees API, Address API, API Credentials API, and 25 more. Tagged areas include Company, Fintech, Payments, Embedded Payments, and Payment Facilitation.


  The JustiFi catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  JustiFi''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, CLI, and 25 more developer resources.'
plans:
- name: JustiFi Plans Pricing
  plan_count: 0
  slug: justifi-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: JustiFi API Rules
  rule_count: 55
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 15
  slug: justifi-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 19.5
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.7
  coverage:
    artifact_dirs: 37
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 51.1
    developer_ergonomics: 76.2
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/justifi/justifi-2026-07-25T223338.png
security:
- kind: authentication
  name: JustiFi Authentication
  slug: justifi-authentication
  summary_line: oauth2/apiKey · 3 schemes
- kind: domain-security
  name: JustiFi Domain Security
  slug: justifi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Accept a card payment with JustiFi
  slug: justifi-accept-a-payment
  url: https://artifacts.apis.io/justifi/skills/justifi-accept-a-payment.md
- name: Onboard a merchant sub account with JustiFi
  slug: justifi-onboard-a-sub-account
  url: https://artifacts.apis.io/justifi/skills/justifi-onboard-a-sub-account.md
slug: justifi
tags:
- Company
- Fintech
- Payments
- Embedded Payments
- Payment Facilitation
- Payouts
- Developers
website: https://www.justifi.ai
---
