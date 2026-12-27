---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 8
  name: Unit Agentic Access
  operation_count: 138
  slug: unit-co-agentic-access
  summary_line: 138 operations · 73 acting · 8 human-in-the-loop
api_count: 18
apis:
- baseURL: https://api.unit.co
  baseurl_source: declared
  description: Deposit and credit accounts.
  name: Unit Accounts API
  phrasing_intents:
  - id: getAccountsList
    intent: List accounts
    question: Which accounts exist on my Unit account?
  - id: createAccount
    intent: Create an account
    question: How do I open a new account for a customer?
  - id: getAccount
    intent: Get an account
    question: What are the details of a specific account?
  - id: updateAccount
    intent: Update an account
    question: Can I change the details of an existing account?
  - id: getAccountLimits
    intent: Get an account's limits
    question: What daily and monthly limits apply to an account?
  - id: freezeAccount
    intent: Freeze an account
    question: How do I freeze an account that might be compromised?
  - id: unfreezeAccount
    intent: Unfreeze an account
    question: Can I lift the freeze on an account?
  - id: closeAccount
    intent: Close an account
    question: How do I close an account?
  phrasing_ops: 17
  slug: unit-co-accounts-api
- baseURL: https://api.unit.co
  baseurl_source: declared
  description: Org-level and customer-level authentication tokens.
  name: Unit API Tokens API
  phrasing_intents:
  - id: getOrgApiTokensList
    intent: List an organization's API tokens
    question: Which API tokens does my organization hold?
  - id: createOrgApiToken
    intent: Create an organization API token
    question: How do I generate a new API token for my organization?
  - id: deleteOrgApiToken
    intent: Revoke an organization API token
    question: How do I revoke an organization API token?
  - id: createCustomerToken
    intent: Issue a customer token
    question: How do I issue a token for a customer?
  - id: createCustomerTokenVerification
    intent: Send a verification for a customer token
    question: How do I send an SMS or email verification before issuing a customer token?
  phrasing_ops: 5
  slug: unit-co-api-tokens-api
- baseURL: https://api.unit.co
  baseurl_source: declared
  description: Individual and business application onboarding (KYC/KYB).
  name: Unit Applications API
  phrasing_intents:
  - id: getApplicationsList
    intent: List individual and business applications
    question: Which individual and business applications are in progress?
  - id: createApplication
    intent: Create an individual or business application
    question: How do I start an individual application for a new customer?
  - id: getApplication
    intent: Get an application
    question: What are the details of one application?
  - id: updateApplication
    intent: Update an application
    question: Can I update an application after it has been submitted?
  - id: cancelApplication
    intent: Cancel an application
    question: How do I cancel an application that a customer no longer wants?
  - id: getApplicationDocuments
    intent: List the documents on an application
    question: What documents are attached to an application?
  - id: createApplicationDocument
    intent: Add a document to an application
    question: How do I attach a new document to an application?
  - id: uploadApplicationDocumentFile
    intent: Upload the file for an application document
    question: How do I upload the actual file for a document on an application?
  phrasing_ops: 15
  slug: unit-co-applications-api
- baseURL: https://api.unit.co
  baseurl_source: declared
  description: Completed card authorizations and real-time authorization requests.
  name: Unit Authorizations API
  phrasing_intents:
  - id: getAuthorizationsList
    intent: List card authorizations
    question: Which card authorizations have been made on my account?
  - id: getAuthorization
    intent: Get a card authorization
    question: What are the details of one card authorization?
  - id: getAuthorizationRequestsList
    intent: List authorization requests
    question: What authorization requests are waiting to be approved?
  - id: getAuthorizationRequest
    intent: Get an authorization request
    question: What is the status of a specific authorization request?
  - id: approveAuthorizationRequest
    intent: Approve an authorization request
    question: How do I approve a card authorization request?
  - id: declineAuthorizationRequest
    intent: Decline an authorization request
    question: How do I decline a card authorization request?
  phrasing_ops: 6
  slug: unit-co-authorizations-api
- baseURL: https://api.unit.co
  baseurl_source: declared
  description: Debit and credit card issuance and management.
  name: Unit Cards API
  phrasing_intents:
  - id: getCardsList
    intent: List cards
    question: Which cards do I have issued?
  - id: createCard
    intent: Issue a card
    question: How do I issue a new card to a customer?
  - id: getCard
    intent: Get a card
    question: What is the status of a specific card?
  - id: updateCard
    intent: Update a card
    question: Can I change a card's details after it is issued?
  - id: reportLostCard
    intent: Report a card as lost
    question: What do I do if a customer loses their card?
  - id: reportStolenCard
    intent: Report a card as stolen
    question: How do I report a card as stolen?
  - id: closeCard
    intent: Close a card
    question: How do I close a card?
  - id: freezeCard
    intent: Freeze a card
    question: How do I freeze a card to stop transactions?
  phrasing_ops: 13
  slug: unit-co-cards-api
- baseURL: https://api.unit.co
  baseurl_source: declared
  description: Check deposits and outbound check payments.
  name: Unit Checks API
  phrasing_intents:
  - id: getCheckDepositsList
    intent: List check deposits
    question: Which checks have been deposited into my account?
  - id: createCheckDeposit
    intent: Deposit a check
    question: How do I deposit a check through the API?
  - id: getCheckDeposit
    intent: Get a check deposit
    question: What is the status of a specific check deposit?
  - id: updateCheckDeposit
    intent: Update a check deposit
    question: Can I edit a check deposit after creating it?
  - id: confirmCheckDeposit
    intent: Confirm a check deposit
    question: How do I confirm a check deposit so it clears?
  - id: getFrontCheckDepositImage
    intent: Get the front image of a check deposit
    question: Can I view the front side of a deposited check?
  - id: getCheckPaymentsList
    intent: List check payments
    question: Which check payments have been issued?
  - id: createCheckPayment
    intent: Issue a check payment
    question: How do I issue a check payment to a vendor?
  phrasing_ops: 12
  slug: unit-co-checks-api
- baseURL: https://api.unit.co
  baseurl_source: declared
  description: External bank accounts and routing-number institution lookups.
  name: Unit Counterparties API
  phrasing_intents:
  - id: getCounterpartiesList
    intent: List counterparties
    question: Which counterparties have I set up?
  - id: createCounterparty
    intent: Create a counterparty
    question: How do I add a new counterparty?
  - id: getCounterparty
    intent: Get a counterparty
    question: What details are stored for one counterparty?
  - id: updateCounterparty
    intent: Update a counterparty
    question: Can I change the details of an existing counterparty?
  - id: deleteCounterparty
    intent: Delete a counterparty
    question: How do I remove a counterparty?
  - id: getCounterpartyBalance
    intent: Get a counterparty's balance
    question: What is the current balance of a counterparty?
  - id: getInstitution
    intent: Look up a bank by routing number
    question: Which bank has a given routing number?
  phrasing_ops: 7
  slug: unit-co-counterparties-api
- baseURL: https://api.unit.co
  baseurl_source: declared
  description: Repayments on credit accounts and receivables.
  name: Unit Credit and Repayments API
  phrasing_intents:
  - id: getRepaymentsList
    intent: List a customer's repayments
    question: What repayments have been made on a customer's account?
  - id: createRepayment
    intent: Make a repayment
    question: How do I make a one-off repayment on a customer's loan?
  - id: getRepayment
    intent: Get a repayment
    question: What amount and date was a specific repayment?
  - id: getRecurringRepaymentsList
    intent: List recurring repayments
    question: Which repayments are set up as recurring?
  - id: createRecurringRepayment
    intent: Set up a recurring repayment
    question: How do I set up a customer's loan to repay automatically each month?
  - id: getRecurringRepayment
    intent: Get a recurring repayment
    question: What is the status of one of my recurring payments?
  - id: disableRecurringRepayment
    intent: Stop a recurring repayment
    question: How do I stop a recurring repayment from going out?
  - id: enableRecurringRepayment
    intent: Restart a recurring repayment
    question: How do I turn a disabled recurring repayment back on?
  phrasing_ops: 8
  slug: unit-co-credit-and-repayments-api
- baseURL: https://api.unit.co
  baseurl_source: declared
  description: Customer profiles created from approved applications.
  name: Unit Customers API
  phrasing_intents:
  - id: getCustomersList
    intent: List customers
    question: Which customers have I created in Unit?
  - id: getCustomer
    intent: Get a customer
    question: How do I look up one customer's details by id?
  - id: updateCustomer
    intent: Update a customer
    question: Can I change a customer's details after creating them?
  - id: archiveCustomer
    intent: Archive a customer
    question: How do I archive a customer I no longer need?
  - id: addAuthorizedUsers
    intent: Add authorized users to a customer
    question: How do I add authorized users to a customer?
  - id: removeAuthorizedUsers
    intent: Remove authorized users from a customer
    question: How do I remove authorized users from a customer?
  phrasing_ops: 6
  slug: unit-co-customers-api
- baseURL: https://api.unit.co
  baseurl_source: declared
  description: Platform activity log.
  name: Unit Events API
  phrasing_intents:
  - id: getEventsList
    intent: List events
    question: What events have happened on my account in the last 90 days?
  - id: getEvent
    intent: Get an event
    question: Can I look up one event by its id?
  - id: fireEvent
    intent: Re-fire an event's webhook
    question: Can I re-send a webhook for an event in the sandbox?
  phrasing_ops: 3
  slug: unit-co-events-api
- baseURL: https://api.unit.co
  baseurl_source: declared
  description: Ad hoc fees and cashback-style rewards.
  name: Unit Fees and Rewards API
  phrasing_intents:
  - id: createFee
    intent: Create a fee
    question: How do I add a new fee to a customer's account?
  - id: reverseFee
    intent: Reverse a fee
    question: Can I reverse a fee that was charged by mistake?
  - id: getRewardsList
    intent: List rewards
    question: Which rewards are available to customers?
  - id: createReward
    intent: Create a reward
    question: How do I add a new reward to the rewards program?
  - id: getReward
    intent: Get a reward
    question: What are the details of a specific reward?
  phrasing_ops: 5
  slug: unit-co-fees-and-rewards-api
- baseURL: https://api.unit.co
  baseurl_source: declared
  description: Book, ACH, wire, recurring, and cash-deposit payments.
  name: Unit Payments API
  phrasing_intents:
  - id: getPaymentsList
    intent: List payments
    question: Which payments have I sent?
  - id: createPayment
    intent: Send a payment
    question: How do I send a wire or ACH payment?
  - id: getPayment
    intent: Get a sent payment
    question: What is the status of a payment I sent?
  - id: updatePayment
    intent: Update a sent payment
    question: Can I change a payment after sending it?
  - id: cancelPayment
    intent: Cancel a sent payment
    question: How do I cancel a payment I sent?
  - id: getReceivedPaymentsList
    intent: List received payments
    question: Which payments have been received?
  - id: getReceivedPayment
    intent: Get a received payment
    question: How do I look up a payment that came into my account?
  - id: updateReceivedPayment
    intent: Update a received payment
    question: Can I change a payment that was received?
  phrasing_ops: 19
  slug: unit-co-payments-api
- baseURL: https://api.unit.co
  baseurl_source: declared
  description: Stop payments and card/ACH disputes.
  name: Unit Risk and Fraud API
  phrasing_intents:
  - id: getStopPaymentsList
    intent: List stop payments
    question: Which stop payments have been issued on my account?
  - id: createStopPayment
    intent: Stop a payment
    question: How do I stop a payment that hasn't cleared yet?
  - id: getStopPayment
    intent: Get a stop payment
    question: What are the details of a specific stop payment?
  - id: disableStopPayment
    intent: Disable a stop payment
    question: Can I undo a stop payment I issued?
  - id: getDisputesList
    intent: List card disputes
    question: What disputes are open on my cards?
  - id: getDispute
    intent: Get a card dispute
    question: What's the status of a specific card dispute?
  phrasing_ops: 6
  slug: unit-co-risk-and-fraud-api
- baseURL: https://api.unit.co
  baseurl_source: declared
  description: Monthly account statements.
  name: Unit Statements API
  phrasing_intents:
  - id: getStatementsList
    intent: List account statements
    question: What statements have been issued for my accounts?
  - id: getStatementHtml
    intent: Get an account statement as HTML
    question: Can I view an account statement as HTML?
  - id: getStatementPdf
    intent: Get an account statement as PDF
    question: Can I download an account statement as a PDF?
  - id: getStatementBankPdf
    intent: Get a bank verification PDF
    question: Where do I get the bank verification PDF for an account?
  phrasing_ops: 4
  slug: unit-co-statements-api
- baseURL: https://api.unit.co
  baseurl_source: declared
  description: Annual tax documents.
  name: Unit Tax Forms API
  phrasing_intents:
  - id: getTaxFormsList
    intent: List tax forms
    question: Which tax forms have been filed for my customers?
  - id: getTaxForm
    intent: Get a tax form
    question: How do I look up one tax form by its ID?
  - id: getTaxFormPdf
    intent: Download a tax form as PDF
    question: Can I download a tax form as a PDF?
  phrasing_ops: 3
  slug: unit-co-tax-forms-api
- baseURL: https://api.unit.co
  baseurl_source: declared
  description: Posted, immutable ledger entries.
  name: Unit Transactions API
  phrasing_intents:
  - id: getTransactionsList
    intent: List transaction history
    question: What transactions has a customer made?
  - id: getTransaction
    intent: Get a transaction
    question: What are the details of one transaction?
  - id: updateTransaction
    intent: Update a transaction
    question: Can I edit a transaction after it's posted?
  phrasing_ops: 3
  slug: unit-co-transactions-api
- baseURL: https://api.unit.co
  baseurl_source: declared
  description: Subscriptions that deliver events as signed HTTP callbacks.
  name: Unit Webhooks API
  phrasing_intents:
  - id: getWebhooksList
    intent: List webhooks
    question: Which webhooks are registered on my account?
  - id: createWebhook
    intent: Create a webhook
    question: How do I register a new webhook endpoint?
  - id: getWebhook
    intent: Get a webhook
    question: How do I look up one webhook by id?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change an endpoint URL on a webhooks?
  - id: enableWebhook
    intent: Enable a webhook
    question: How do I turn a disabled webhook back on?
  - id: disableWebhook
    intent: Disable a webhook
    question: How do I pause a webhook so it stops receiving events?
  phrasing_ops: 6
  slug: unit-co-webhooks-api
artifact_total: 88
asyncapis:
- description: ''
  name: Unit Co Events Webhooks
  slug: unit-co-events-webhooks
collections:
- collection_type: postman
  name: Unit Accounts API
  slug: postman-unit-co-accounts-openapi
- collection_type: postman
  name: Unit Applications API
  slug: postman-unit-co-applications-openapi
- collection_type: postman
  name: Unit Card Authorizations API
  slug: postman-unit-co-authorizations-openapi
- collection_type: postman
  name: Unit Cards API
  slug: postman-unit-co-cards-openapi
- collection_type: postman
  name: Unit Checks API
  slug: postman-unit-co-checks-openapi
- collection_type: postman
  name: Unit Credit and Repayments API
  slug: postman-unit-co-credit-openapi
- collection_type: postman
  name: Unit Customers API
  slug: postman-unit-co-customers-openapi
- collection_type: postman
  name: Unit Disputes API
  slug: postman-unit-co-disputes-openapi
- collection_type: postman
  name: Unit Fees and Rewards API
  slug: postman-unit-co-fees-rewards-openapi
- collection_type: postman
  name: Unit Payments API
  slug: postman-unit-co-payments-openapi
- collection_type: postman
  name: Unit Sandbox and Reference API
  slug: postman-unit-co-sandbox-openapi
- collection_type: postman
  name: Unit Statements API
  slug: postman-unit-co-statements-openapi
- collection_type: postman
  name: Unit Stop Payments API
  slug: postman-unit-co-stop-payments-openapi
- collection_type: postman
  name: Unit Tax Forms API
  slug: postman-unit-co-tax-forms-openapi
- collection_type: postman
  name: Unit Transactions API
  slug: postman-unit-co-transactions-openapi
- collection_type: postman
  name: Unit Webhooks and Events API
  slug: postman-unit-co-webhooks-openapi
- collection_type: open
  name: Unit Accounts API
  slug: open-unit-co-accounts-api
- collection_type: open
  name: Unit Accounts API
  slug: open-unit-co-accounts
- collection_type: open
  name: Unit Accounts API Tokens API
  slug: open-unit-co-api-tokens-api
- collection_type: open
  name: Unit Accounts Applications API
  slug: open-unit-co-applications-api
- collection_type: open
  name: Unit Applications API
  slug: open-unit-co-applications
- collection_type: open
  name: Unit Accounts Authorizations API
  slug: open-unit-co-authorizations-api
- collection_type: open
  name: Unit Card Authorizations API
  slug: open-unit-co-authorizations
- collection_type: open
  name: Unit Accounts Cards API
  slug: open-unit-co-cards-api
- collection_type: open
  name: Unit Cards API
  slug: open-unit-co-cards
- collection_type: open
  name: Unit Accounts Checks API
  slug: open-unit-co-checks-api
- collection_type: open
  name: Unit Checks API
  slug: open-unit-co-checks
- collection_type: open
  name: Unit Accounts Counterparties API
  slug: open-unit-co-counterparties-api
- collection_type: open
  name: Unit Accounts Credit and Repayments API
  slug: open-unit-co-credit-and-repayments-api
- collection_type: open
  name: Unit Credit and Repayments API
  slug: open-unit-co-credit
- collection_type: open
  name: Unit Accounts Customers API
  slug: open-unit-co-customers-api
- collection_type: open
  name: Unit Customers API
  slug: open-unit-co-customers
- collection_type: open
  name: Unit Disputes API
  slug: open-unit-co-disputes
- collection_type: open
  name: Unit Accounts Events API
  slug: open-unit-co-events-api
- collection_type: open
  name: Unit Accounts Fees and Rewards API
  slug: open-unit-co-fees-and-rewards-api
- collection_type: open
  name: Unit Fees and Rewards API
  slug: open-unit-co-fees-rewards
- collection_type: open
  name: Unit OpenAPI specifications
  slug: open-unit-co-openapi-source
- collection_type: open
  name: Unit Accounts Payments API
  slug: open-unit-co-payments-api
- collection_type: open
  name: Unit Payments API
  slug: open-unit-co-payments
- collection_type: open
  name: Unit Accounts Risk and Fraud API
  slug: open-unit-co-risk-and-fraud-api
- collection_type: open
  name: Unit Sandbox and Reference API
  slug: open-unit-co-sandbox
- collection_type: open
  name: Unit Accounts Statements API
  slug: open-unit-co-statements-api
- collection_type: open
  name: Unit Statements API
  slug: open-unit-co-statements
- collection_type: open
  name: Unit Stop Payments API
  slug: open-unit-co-stop-payments
- collection_type: open
  name: Unit Accounts Tax Forms API
  slug: open-unit-co-tax-forms-api
- collection_type: open
  name: Unit Tax Forms API
  slug: open-unit-co-tax-forms
- collection_type: open
  name: Unit Accounts Transactions API
  slug: open-unit-co-transactions-api
- collection_type: open
  name: Unit Transactions API
  slug: open-unit-co-transactions
- collection_type: open
  name: Unit Accounts Webhooks API
  slug: open-unit-co-webhooks-api
- collection_type: open
  name: Unit Webhooks and Events API
  slug: open-unit-co-webhooks
- collection_type: open
  name: Unit API
  slug: open-unit-co
common:
- group: design
  href: https://artifacts.apis.io/unit-co/rules/unit-co-rules.yml
  title: ''
  type: Spectral
  url: rules/unit-co-rules.yml
- group: design
  href: https://artifacts.apis.io/unit-co/json-ld/unit-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unit-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/unit-co/vocabulary/unit-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unit-co-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/unit-co/errors/unit-co-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/unit-co-decline-codes.yml
- group: auth
  href: https://artifacts.apis.io/unit-co/well-known/unit-co-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unit-co-status-security.txt
- group: agent
  href: https://artifacts.apis.io/unit-co/well-known/unit-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unit-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/unit-co/hosts/unit-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unit-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/unit-co/vendors/unit-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unit-co-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.unit.co/hc/en-us
- group: company
  title: ''
  type: Newsroom
  url: https://www.unit.co/resources/press
- group: other
  href: https://artifacts.apis.io/unit-co/capabilities/unit-co-capability-edges.yml
  title: Unit Business Capability Map
  type: CapabilityMap
  url: capabilities/unit-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/unit-co/agentic-access/unit-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unit-co-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unit-co/security/unit-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/unit-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/unit-co/security/unit-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unit-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unit-co/security/unit-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unit-co-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/unit-co/authentication/unit-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unit-co-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unit-finance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unit-finance
- group: company
  title: ''
  type: Website
  url: https://www.unit.co/
- group: docs
  title: ''
  type: Documentation
  url: https://www.unit.co/docs/api/
- group: commercial
  href: https://artifacts.apis.io/unit-co/plans/unit-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unit-co-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unit-co/rate-limits/unit-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unit-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unit-co/finops/unit-co-finops.yml
  title: ''
  type: FinOps
  url: finops/unit-co-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.unit.co/blog/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/unit/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.unit.co/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unit.co/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unit.co/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.unit.co/
- group: auth
  title: ''
  type: Security
  url: https://www.unit.co/security
- group: build
  title: ''
  type: Integrations
  url: https://www.unit.co/integrations
- group: docs
  title: ''
  type: APIReference
  url: https://www.unit.co/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.unit.co/docs/api/getting-started/tooling
- group: start
  title: ''
  type: SignUp
  url: https://app.unit.co/
- group: build
  title: Unit API Postman Collection
  type: Postman
  url: https://unit.co/docs/UnitAPI.postman_collection.json
- group: auth
  title: ''
  type: Compliance
  url: https://www.unit.co/security
- group: operate
  title: ''
  type: Deprecation
  url: https://www.unit.co/docs/api/using-the-api#deprecations
- group: auth
  href: https://artifacts.apis.io/unit-co/scopes/unit-co-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/unit-co-scopes.yml
- group: design
  href: https://artifacts.apis.io/unit-co/conventions/unit-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unit-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/unit-co/conventions/unit-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/unit-co-conventions.yml
- group: build
  href: https://artifacts.apis.io/unit-co/packages/unit-co-packages.yml
  title: ''
  type: Packages
  url: packages/unit-co-packages.yml
- group: build
  href: https://artifacts.apis.io/unit-co/packages/unit-co-packages.yml
  title: ''
  type: SDKs
  url: packages/unit-co-packages.yml
- group: design
  href: https://artifacts.apis.io/unit-co/errors/unit-co-problem-types.yml
  title: Unit API Error Codes
  type: ErrorCatalog
  url: errors/unit-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unit-co/lifecycle/unit-co-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unit-co-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/unit-co/conformance/unit-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unit-co-conformance.yml
- group: start
  href: https://artifacts.apis.io/unit-co/sandbox/unit-co-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/unit-co-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/unit-co/changelog/unit-co-changelog.yml
  title: Unit White-Label Components Changelog
  type: ChangeLog
  url: changelog/unit-co-changelog.yml
- group: design
  href: https://artifacts.apis.io/unit-co/components/unit-co-components.yml
  title: ''
  type: Components
  url: components/unit-co-components.yml
- group: design
  href: https://artifacts.apis.io/unit-co/data-model/unit-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unit-co-data-model.yml
- group: agent
  href: https://artifacts.apis.io/unit-co/mcp/unit-co-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/unit-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unit-co/llms/unit-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unit-co-llms.txt
- group: other
  href: https://artifacts.apis.io/unit-co/overlays/unit-co-openapi-source-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unit-co-openapi-source-overlay.yaml
- group: design
  href: https://artifacts.apis.io/unit-co/asyncapi/unit-co-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/unit-co-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/unit-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/unit-co/terms/unit-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unit-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unit-co/privacy/unit-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unit-co-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/unit-co/deprecation/unit-co-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/unit-co-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/unit-co/compliance/unit-co-compliance.yml
  title: ''
  type: Attestations
  url: compliance/unit-co-compliance.yml
- group: other
  href: https://artifacts.apis.io/unit-co/eligibility/unit-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unit-co-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/unit-co/ai-preferences/unit-co-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/unit-co-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/unit-co/data-license/unit-co-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unit-co-data-license.yml
created: '2026-07-02'
description: Unit is a Banking-as-a-Service (BaaS) platform that lets companies embed deposit accounts, cards, payments, and lending into their own products without becoming a bank. A single REST API, built on the JSON:API specification (media type application/vnd.api+json) and secured with Bearer/JWT tokens, covers onboarding (Applications), Customers, Deposit and Credit Accounts, Debit and Credit Cards, real-time card Authorizations, Payments (Book, ACH, Wire, Recurring, Cash Deposits), Counterparties, Checks, Transactions, Statements, Tax Forms, Fees, Rewards, Credit and Repayments, and Events delivered as signed HTTP webhooks. Unit publishes an official OpenAPI 3.0.2 specification (github.com/unit-finance/openapi-unit-sdk) plus generated Node.js, Python, Ruby, and Java SDKs. Sandbox runs at api.s.unit.sh; production access is provisioned per signed BaaS agreement with Unit's partner banks.
finops:
- has_sources: true
  method: derived
  name: Unit Finops
  primary_unit: ''
  service_category: ''
  slug: unit-co-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unit-co.png
json_schemas:
- name: CreateAccountRequest
  property_count: 1
  slug: unit-co-create-account-request
- name: CreateApplicationRequest
  property_count: 1
  slug: unit-co-create-application-request
- name: CreateCardRequest
  property_count: 1
  slug: unit-co-create-card-request
- name: CreatePaymentRequest
  property_count: 1
  slug: unit-co-create-payment-request
- name: CreateWebhookRequest
  property_count: 1
  slug: unit-co-create-webhook-request
jsonld:
- class_count: 10
  name: Unit Co Context
  property_count: 13
  slug: unit-co-context
layout: provider
modified: '2026-08-08'
name: Unit
nav: Providers
network: true
overview: 'Unit publishes 18 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Accounts API, API Tokens API, Applications API, and 14 more. Tagged areas include Fintech, Banking as a Service, Banking, Payments, and Card Issuing.


  The Unit catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Unit''s developer surface includes support, authentication, documentation, engineering blog, API reference, getting-started guide, signup flow, and 54 more developer resources.'
plans:
- name: Unit Plans Pricing
  plan_count: 0
  slug: unit-co-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: Unit Rate Limits
  slug: unit-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Unit API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: unit-co-rules
scopes:
- name: Unit Scopes
  scope_count: 46
  slug: unit-co-scopes
  summary_line: 46 scopes
score:
  band: exemplar
  composite: 69.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.4
      facet: regulatory
      mean: 19.5
      score: 48.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.73
  coverage:
    artifact_dirs: 49
    catalog_earned: 72.2
    catalog_earned_first_party: 8.0
    catalog_gap: 42.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 41.7
    contract_quality: 65.5
    developer_ergonomics: 76.2
    discoverability: 91.1
    operational_transparency: 81.0
  previous_composite: 69.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 48.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/unit-co/unit-co-2026-06-20T200056.png
security:
- kind: authentication
  name: Unit Authentication
  slug: unit-co-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Unit Domain Security
  slug: unit-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Unit Vulnerability Disclosure
  slug: unit-co-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Unit Trust Center
  slug: unit-co-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 3
skills:
- name: issue-and-manage-debit-card
  slug: unit-co-issue-and-manage-card
  url: https://artifacts.apis.io/unit-co/skills/unit-co-issue-and-manage-card.md
- name: onboard-customer-and-open-deposit-account
  slug: unit-co-onboard-customer-and-open-account
  url: https://artifacts.apis.io/unit-co/skills/unit-co-onboard-customer-and-open-account.md
- name: originate-ach-payment
  slug: unit-co-originate-ach-payment
  url: https://artifacts.apis.io/unit-co/skills/unit-co-originate-ach-payment.md
slug: unit-co
tags:
- Fintech
- Banking as a Service
- Banking
- Payments
- Card Issuing
- ACH
- Lending
- JSON:API
- Embedded Finance
website: https://www.unit.co/
---
