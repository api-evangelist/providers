---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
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
    agent_skills: platform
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: Fiat Republic Agentic Access
  operation_count: 90
  slug: fiat-republic-agentic-access
  summary_line: 90 operations · 36 acting
api_count: 6
apis:
- description: RESTful API for crypto and stablecoin platforms to onboard end users (KYC/AML), open named and virtual fiat accounts, receive pay-ins and send payouts across GBP, EUR and USD schemes, run FX conversio
  name: Fiat Republic API
  slug: fiat-republic-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Alerts API from Fiat Republic — 2 operation(s) for alerts.
  name: Fiat Republic Alerts API
  phrasing_intents:
  - id: oxygen-list-alerts
    intent: List transaction monitoring alerts
    question: Which transaction monitoring alerts are still open?
  - id: oxygen-get-alert
    intent: Get a transaction monitoring alert
    question: What is the current state of a specific alert?
  phrasing_ops: 2
  slug: fiat-republic-alerts-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Conversions API from Fiat Republic — 2 operation(s) for conversions.
  name: Fiat Republic Conversions API
  phrasing_intents:
  - id: create-conversion
    intent: Convert fiat using a quote
    question: How do I convert money from one fiat account to another?
  - id: list-conversions
    intent: List currency conversions
    question: Which fiat-to-fiat conversions have I made?
  - id: get-conversion
    intent: Get a conversion
    question: What happened to a specific conversion?
  phrasing_ops: 3
  slug: fiat-republic-conversions-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Documents API from Fiat Republic — 2 operation(s) for documents.
  name: Fiat Republic Documents API
  phrasing_intents:
  - id: create-document
    intent: Upload a document
    question: How do I upload a PDF or JPEG document?
  - id: get-documents
    intent: Search or list documents
    question: How do I find a document by its ID?
  - id: update-document
    intent: Update a document
    question: How do I change the description of an existing document?
  phrasing_ops: 3
  slug: fiat-republic-documents-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Emt Payee API from Fiat Republic — 2 operation(s) for emt payee.
  name: Fiat Republic Emt Payee API
  phrasing_intents:
  - id: create-emt-payee
    intent: Create an EMT payee
    question: How do I add a new EMT payee for a token?
  - id: list-emt-payees
    intent: List EMT payees
    question: Which EMT payees have I set up?
  - id: get-emt-payee
    intent: Get an EMT payee
    question: What are the details of one EMT payee?
  - id: delete-emt-payee
    intent: Delete an EMT payee
    question: Can I remove an EMT payee?
  phrasing_ops: 4
  slug: fiat-republic-emt-payee-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Emt Payers API from Fiat Republic — 2 operation(s) for emt payers.
  name: Fiat Republic Emt Payers API
  phrasing_intents:
  - id: list-emt-payers
    intent: List EMT payers
    question: Which EMT payers have been created in a given date range?
  - id: get-emt-payer
    intent: Get an EMT payer
    question: How do I look up one EMT payer by id?
  phrasing_ops: 2
  slug: fiat-republic-emt-payers-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Emt Payments API from Fiat Republic — 2 operation(s) for emt payments.
  name: Fiat Republic Emt Payments API
  phrasing_intents:
  - id: create-emt-payment
    intent: Send an EMT payment
    question: How do I pay a recipient in EMT tokens?
  - id: list-emt-payments
    intent: List EMT payments
    question: Which EMT payments were made from a given wallet?
  - id: get-emt-payment
    intent: Get an EMT payment
    question: What are the details of one EMT payment?
  phrasing_ops: 3
  slug: fiat-republic-emt-payments-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Emt Wallets API from Fiat Republic — 2 operation(s) for emt wallets.
  name: Fiat Republic Emt Wallets API
  phrasing_intents:
  - id: list-emt-wallets
    intent: List EMT wallets
    question: Which EMT wallets exist on my account?
  - id: get-emt-wallet
    intent: Get an EMT wallet
    question: What is the status of a specific EMT wallet?
  phrasing_ops: 2
  slug: fiat-republic-emt-wallets-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The End Users API from Fiat Republic — 4 operation(s) for end users.
  name: Fiat Republic End Users API
  phrasing_intents:
  - id: create-business-end-user
    intent: Create a business end user
    question: How do I onboard a new business customer with its persons?
  - id: list-business-end-users
    intent: List business end users
    question: Which businesses have been created but not yet reviewed?
  - id: get-business-end-user
    intent: Get a business end user
    question: What are the details of one business end user?
  - id: update-business-end-user
    intent: Update a business end user
    question: Can I change the risk rating of an existing business?
  - id: create-individual-end-user
    intent: Create an individual end user
    question: How do I onboard a new individual customer?
  - id: list-individual-end-users
    intent: List individual end users
    question: Which individuals are still in review?
  - id: get-individual-end-user
    intent: Get an individual end user
    question: What are the details of one individual end user?
  - id: update-individual-end-user
    intent: Update an individual end user
    question: Can I change the risk rating of an existing individual?
  phrasing_ops: 8
  slug: fiat-republic-end-users-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Entities API from Fiat Republic — 2 operation(s) for entities.
  name: Fiat Republic Entities API
  phrasing_intents:
  - id: oxygen-list-entities
    intent: Search entities by name or country
    question: Which companies or individuals are registered in a given country?
  - id: oxygen-get-entity
    intent: Get an entity by ID
    question: How do I look up one entity by its ID?
  phrasing_ops: 2
  slug: fiat-republic-entities-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Events API from Fiat Republic — 3 operation(s) for events.
  name: Fiat Republic Events API
  phrasing_intents:
  - id: oxygen-create-entity
    intent: Create an individual or business entity
    question: How do I onboard a new customer as an individual or company?
  - id: oxygen-create-payment-channel
    intent: Create a bank account payment channel
    question: How do I link a bank account to an entity?
  - id: create-transaction
    intent: Create a transaction event
    question: How do I record a new transaction event?
  - id: oxygen-list-transactions
    intent: List transaction events
    question: Which transaction events have been processed for a given entity?
  phrasing_ops: 4
  slug: fiat-republic-events-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Fiat Accounts API from Fiat Republic — 3 operation(s) for fiat accounts.
  name: Fiat Republic Fiat Accounts API
  phrasing_intents:
  - id: create-fiat-account
    intent: Create a fiat account
    question: How do I open a new fiat account for a customer?
  - id: list-fiat-accounts
    intent: List fiat accounts
    question: Which fiat accounts do I hold in a given currency?
  - id: get-fiat-account
    intent: Get a fiat account
    question: What is the status and balance of one fiat account?
  - id: update-fiat-account
    intent: Update a fiat account
    question: Can I rename a fiat account or change its status?
  - id: get-fiat-account-copy
    intent: Get a fiat account statement
    question: Can I download the statement for a fiat account?
  phrasing_ops: 5
  slug: fiat-republic-fiat-accounts-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Investigations API from Fiat Republic — 2 operation(s) for investigations.
  name: Fiat Republic Investigations API
  phrasing_intents:
  - id: oxygen-create-investigations
    intent: Open an investigation
    question: How do I open an investigation on a suspicious transaction?
  - id: oxygen-list-investigations
    intent: List investigations
    question: Which investigations are open on a suspicious transaction?
  - id: oxygen-get-investigation
    intent: Get an investigation
    question: What is the status of a specific investigation?
  - id: oxygen-update-investigation
    intent: Update an investigation
    question: How do I close an investigation as resolved?
  phrasing_ops: 4
  slug: fiat-republic-investigations-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Member Businesses API from Fiat Republic — 2 operation(s) for member businesses.
  name: Fiat Republic Member Businesses API
  phrasing_intents:
  - id: list-member-businesses
    intent: List member businesses
    question: Which member businesses are registered in a given country?
  - id: get-business
    intent: Get a member business
    question: How do I look up one member business by ID?
  phrasing_ops: 2
  slug: fiat-republic-member-businesses-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Member Details API from Fiat Republic — 1 operation(s) for member details.
  name: Fiat Republic Member Details API
  phrasing_intents:
  - id: get-member-details
    intent: Get a member's details
    question: What details are stored for a Fiat Republic member?
  phrasing_ops: 1
  slug: fiat-republic-member-details-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Member Review Settings API from Fiat Republic — 1 operation(s) for member review settings.
  name: Fiat Republic Member Review Settings API
  phrasing_intents:
  - id: get-member-review-settings
    intent: Get member review settings
    question: Is member review enabled for my account?
  - id: update-member-review-settings
    intent: Enable or disable member review
    question: How do I turn member review on or off?
  phrasing_ops: 2
  slug: fiat-republic-member-review-settings-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Oauth API from Fiat Republic — 1 operation(s) for oauth.
  name: Fiat Republic OAuth API
  phrasing_intents:
  - id: create-api-token
    intent: Request an API token
    question: How do I get an API token for the Fiat Republic API?
  phrasing_ops: 1
  slug: fiat-republic-oauth-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Payees API from Fiat Republic — 6 operation(s) for payees.
  name: Fiat Republic Payees API
  phrasing_intents:
  - id: create-payee
    intent: Create a payee
    question: How do I add a new payee for an end user?
  - id: list-payee
    intent: List payees
    question: Which payees have been set up for a given end user?
  - id: validate-payee
    intent: Validate a payee's details
    question: Can I check a payee's bank details before saving it?
  - id: get_payeesverifications{id}
    intent: Get a payee verification
    question: What is the result of a payee verification?
  - id: post_payeesverifications{id}review
    intent: Approve or reject a payee verification
    question: How do I accept a payee verification that came back as a close match?
  - id: update-payee
    intent: Update a payee's details
    question: Can I change the address on a payee?
  - id: get-payee
    intent: Get a payee by ID
    question: How can I look up one payee's details by its ID?
  - id: delete-payee
    intent: Delete a payee
    question: How do I remove a payee?
  phrasing_ops: 9
  slug: fiat-republic-payees-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Payers API from Fiat Republic — 2 operation(s) for payers.
  name: Fiat Republic Payers API
  phrasing_intents:
  - id: list-payers
    intent: List Payers
    question: Which Payers are set up for a given end user?
  - id: get-payer
    intent: Get a Payer
    question: How do I look up one Payer by id?
  phrasing_ops: 2
  slug: fiat-republic-payers-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Payment Channels API from Fiat Republic — 2 operation(s) for payment channels.
  name: Fiat Republic Payment Channels API
  phrasing_intents:
  - id: oxygen-list-payment-channel
    intent: List payment channels
    question: Which payment channels are available to my entity?
  - id: oxygen-get-one-payment-channel
    intent: Get a payment channel
    question: What are the details of one payment channel?
  phrasing_ops: 2
  slug: fiat-republic-payment-channels-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Payment Returns API from Fiat Republic — 3 operation(s) for payment returns.
  name: Fiat Republic Payment Returns API
  phrasing_intents:
  - id: create-return
    intent: Return a payment to the sender
    question: How do I reverse a payment and send the money back to the payer?
  - id: list-returns
    intent: List payment returns
    question: Which payments have been returned?
  - id: get-return
    intent: Get a payment return
    question: What are the details of one payment return?
  phrasing_ops: 3
  slug: fiat-republic-payment-returns-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Payments API from Fiat Republic — 3 operation(s) for payments.
  name: Fiat Republic Payments API
  phrasing_intents:
  - id: create-payment
    intent: Send a payment
    question: How do I send money from one of my accounts to another?
  - id: list-payments
    intent: List payments
    question: Which payments did I send or receive in a given currency?
  - id: get-payment
    intent: Get a payment
    question: What is the status of a specific payment?
  - id: payment-review
    intent: Review a payment
    question: How do I approve or reject a payment that needs member review?
  phrasing_ops: 4
  slug: fiat-republic-payments-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Platform Users API from Fiat Republic — 2 operation(s) for platform users.
  name: Fiat Republic Platform Users API
  phrasing_intents:
  - id: oxygen-list-platform-users
    intent: List platform users
    question: Which platform users exist in the system?
  - id: oxygen-get-platform-user
    intent: Get a platform user
    question: How do I look up one platform user by ID?
  phrasing_ops: 2
  slug: fiat-republic-platform-users-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Quotes API from Fiat Republic — 1 operation(s) for quotes.
  name: Fiat Republic Quotes API
  phrasing_intents:
  - id: create-quote
    intent: Get a quote to buy or sell currency
    question: Can I lock in an exchange rate for a large currency conversion?
  phrasing_ops: 1
  slug: fiat-republic-quotes-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Rules API from Fiat Republic — 3 operation(s) for rules.
  name: Fiat Republic Rules API
  phrasing_intents:
  - id: oxygen-create-rule
    intent: Create a transaction monitoring rule
    question: How do I set up a new rule for transaction monitoring?
  - id: oxygen-list-rules
    intent: List transaction monitoring rules
    question: Which transaction monitoring rules are configured?
  - id: update-rule
    intent: Update a transaction monitoring rule
    question: How do I change the status of an existing rule?
  - id: oxygen-get-rule
    intent: Get a transaction monitoring rule
    question: What does a specific transaction monitoring rule define?
  phrasing_ops: 4
  slug: fiat-republic-rules-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Simulator API from Fiat Republic — 1 operation(s) for simulator.
  name: Fiat Republic Simulator API
  phrasing_intents:
  - id: create-payin
    intent: Simulate a bank payin on sandbox
    question: How do I simulate a bank deposit into a Fiat account for testing?
  phrasing_ops: 1
  slug: fiat-republic-simulator-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Transactions API from Fiat Republic — 2 operation(s) for transactions.
  name: Fiat Republic Transactions API
  phrasing_intents:
  - id: list-transactions
    intent: List transactions on a fiat account
    question: Which transactions moved money into or out of a particular fiat account?
  - id: get-transaction
    intent: Get a transaction
    question: How do I look up one transaction by id?
  phrasing_ops: 2
  slug: fiat-republic-transactions-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Transactions Summary API from Fiat Republic — 1 operation(s) for transactions summary.
  name: Fiat Republic Transactions Summary API
  phrasing_intents:
  - id: transactions-summary
    intent: Summarize a payment's transactions
    question: Can I get a summary of a payment's transactions?
  phrasing_ops: 1
  slug: fiat-republic-transactions-summary-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Virtual Account Transactions API from Fiat Republic — 1 operation(s) for virtual account transactions.
  name: Fiat Republic Virtual Account Transactions API
  phrasing_intents:
  - id: get-virtual-account-transactions
    intent: List transactions for a virtual account
    question: What transactions have flowed into a virtual account?
  phrasing_ops: 1
  slug: fiat-republic-virtual-account-transactions-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Virtual Accounts API from Fiat Republic — 2 operation(s) for virtual accounts.
  name: Fiat Republic Virtual Accounts API
  phrasing_intents:
  - id: create-virtual-account
    intent: Create a virtual account
    question: How do I create a virtual account for an end user?
  - id: list-virtual-accounts
    intent: List virtual accounts
    question: Which virtual accounts does a member have?
  - id: get-virtual-account
    intent: Get a virtual account
    question: What are the details of a virtual account?
  - id: update-virtual-account
    intent: Update a virtual account
    question: How do I block or close a virtual account?
  phrasing_ops: 4
  slug: fiat-republic-virtual-accounts-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Webhook Notifications API from Fiat Republic — 1 operation(s) for webhook notifications.
  name: Fiat Republic Webhook Notifications API
  phrasing_intents:
  - id: list-webhook-notifications
    intent: List webhook delivery attempts
    question: Which webhook deliveries failed for a given event?
  phrasing_ops: 1
  slug: fiat-republic-webhook-notifications-api
- baseURL: https://member.fiatrepublic.com/api/v1
  baseurl_source: declared
  description: The Webhooks API from Fiat Republic — 2 operation(s) for webhooks.
  name: Fiat Republic Webhooks API
  phrasing_intents:
  - id: create-webhook
    intent: Register a webhook URL
    question: How do I start receiving notifications for new payments?
  - id: list-webhooks
    intent: List webhooks
    question: Which webhooks are registered for my account?
  - id: get-webhook
    intent: Get a webhook
    question: What URL and events does a specific webhook use?
  - id: update-webhook
    intent: Change a webhook's URL or events
    question: Can I point an existing webhook at a new URL?
  - id: delete-webhook
    intent: Delete a webhook
    question: How do I permanently remove a webhook?
  phrasing_ops: 5
  slug: fiat-republic-webhooks-api
artifact_total: 40
asyncapis:
- description: ''
  name: Fiat Republic Webhooks
  slug: fiat-republic-webhooks
common:
- group: other
  href: https://artifacts.apis.io/fiat-republic/capabilities/fiat-republic-capability-edges.yml
  title: Fiat Republic Business Capability Map
  type: CapabilityMap
  url: capabilities/fiat-republic-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fiat-republic/agentic-access/fiat-republic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fiat-republic-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fiat-republic/rules/fiat-republic-rules.yml
  title: ''
  type: Spectral
  url: rules/fiat-republic-rules.yml
- group: other
  href: https://artifacts.apis.io/fiat-republic/hosts/fiat-republic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fiat-republic-hosts.yml
- group: build
  href: https://artifacts.apis.io/fiat-republic/integrations/fiat-republic-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fiat-republic-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fiat-republic/vendors/fiat-republic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fiat-republic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fiat-republic/security/fiat-republic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fiat-republic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fiat-republic/well-known/fiat-republic-security.txt
  title: ''
  type: Security
  url: well-known/fiat-republic-security.txt
- group: auth
  href: https://artifacts.apis.io/fiat-republic/security/fiat-republic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiat-republic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fiatrepublic.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fiatrepublic.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fiatrepublic.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fiatrepublic.com/reference/create-api-token
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fiatrepublic.com/docs/authentication-webhook-setup
- group: company
  title: ''
  type: Blog
  url: https://fiatrepublic.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://member.fiatrepublic.com/dashboard
- group: start
  title: ''
  type: Login
  url: https://member.fiatrepublic.com/dashboard
- group: operate
  title: ''
  type: Support
  url: https://fiatrepublic.atlassian.net/servicedesk/customer/portal/4
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fiatrepublic.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fiatrepublic.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.fiatrepublic.com/changelog
- group: operate
  href: https://artifacts.apis.io/fiat-republic/changelog/fiat-republic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fiat-republic-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://fiatrepublic.com/compliance
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/fiatrepublicdev/fiat-republic-developers/overview
- group: agent
  href: https://artifacts.apis.io/fiat-republic/llms/fiat-republic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fiat-republic-llms.txt
- group: auth
  href: https://artifacts.apis.io/fiat-republic/authentication/fiat-republic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fiat-republic-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fiat-republic/scopes/fiat-republic-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fiat-republic-scopes.yml
- group: design
  href: https://artifacts.apis.io/fiat-republic/conventions/fiat-republic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fiat-republic-conventions.yml
- group: design
  href: https://artifacts.apis.io/fiat-republic/conventions/fiat-republic-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fiat-republic-conventions.yml
- group: operate
  href: https://artifacts.apis.io/fiat-republic/rate-limits/fiat-republic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fiat-republic-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/fiat-republic/errors/fiat-republic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fiat-republic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fiat-republic/lifecycle/fiat-republic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fiat-republic-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/fiat-republic/lifecycle/fiat-republic-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fiat-republic-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/fiat-republic/sandbox/fiat-republic-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fiat-republic-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fiat-republic/data-model/fiat-republic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fiat-republic-data-model.yml
- group: design
  href: https://artifacts.apis.io/fiat-republic/asyncapi/fiat-republic-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fiat-republic-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fiat-republic/conformance/fiat-republic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fiat-republic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fiat-republic/mcp/fiat-republic-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fiat-republic-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fiat-republic/well-known/fiat-republic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fiat-republic-well-known.yml
- group: auth
  href: https://artifacts.apis.io/fiat-republic/well-known/fiat-republic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fiat-republic-security.txt
- group: other
  href: https://artifacts.apis.io/fiat-republic/privacy/fiat-republic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fiat-republic-privacy-policy.yml
created: '2026-07-17'
description: Fiat Republic is a UK- and EU-regulated Banking-as-a-Service provider that gives crypto platforms, exchanges and stablecoin issuers a single API and single liability contract for local fiat rails. Its RESTful API automates end-user onboarding with embedded KYC/AML, named and virtual fiat accounts, pay-ins and payouts across GBP (Faster Payments / CHAPS), EUR (SEPA / SEPA Instant) and USD schemes, FX conversion, Verification of Payee (VoP), returns and recalls, and its Oxygen transaction-monitoring product. Access is via OAuth 2.0 client-credentials with PAYMENTS and OXYGEN scopes, HMAC-SHA256-signed webhooks using the HTTP Message Signatures standard, idempotency keys, and separate sandbox and production environments. Fiat Republic operates as an Electronic Money Institution regulated by the FCA (UK) and De Nederlandsche Bank (NL), with MSB registrations in the US and Canada.
image: https://fiatrepublic.com/images/og-image.png
layout: provider
modified: '2026-07-19'
name: Fiat Republic
nav: Providers
network: true
overview: 'Fiat Republic publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Alerts API, Conversions API, Documents API, and 29 more. Tagged areas include Company, Banking, Payments, Fintech, and Cryptocurrency.


  The Fiat Republic catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Fiat Republic''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, support, changelog, and 34 more developer resources.'
random_paper: 39
rate_limits:
- limit_count: 7
  name: Fiat Republic Rate Limits
  slug: fiat-republic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Fiat Republic API Rules
  rule_count: 11
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 4
  slug: fiat-republic-rules
scopes:
- name: Fiat Republic Scopes
  scope_count: 2
  slug: fiat-republic-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 20.4
      score: 30.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.89
  coverage:
    artifact_dirs: 31
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 61.0
    developer_ergonomics: 54.7
    discoverability: 78.6
    operational_transparency: 81.0
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 31
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fiat-republic/fiat-republic-2026-07-25T214357.png
security:
- kind: authentication
  name: Fiat Republic Authentication
  slug: fiat-republic-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Fiat Republic Domain Security
  slug: fiat-republic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fiat Republic Vulnerability Disclosure
  slug: fiat-republic-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fiat-republic
tags:
- Company
- Banking
- Payments
- Fintech
- Cryptocurrency
- Stablecoins
- Banking as a Service
- Embedded Finance
- Compliance
- KYC
- SEPA
- Faster Payments
website: https://fiatrepublic.com
---
