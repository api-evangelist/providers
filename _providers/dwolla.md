---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 68
  human_in_the_loop: 0
  name: Dwolla Agentic Access
  operation_count: 164
  slug: dwolla-agentic-access
  summary_line: 164 operations · 68 acting
api_count: 19
apis:
- baseURL: https://api.dwolla.com
  baseurl_source: declared
  description: Operations related to Accounts
  name: Dwolla Accounts API
  phrasing_intents:
  - id: getAccount
    intent: View my main account details
    question: Where can I see the name and ID of my main Dwolla account?
  - id: createFundingSource
    intent: Add a bank account to my main account
    question: Can I connect a checking or savings account to my own main Dwolla account?
  - id: listFundingSources
    intent: List my main account's funding sources
    question: Which bank accounts are linked to my main account?
  - id: listAndSearchTransfers
    intent: Search my main account's transfers
    question: How do I find transfers on my main account between two dates?
  - id: listMassPayments
    intent: List my main account's mass payments
    question: Which mass payments has my main account sent, newest first?
  phrasing_ops: 5
  slug: dwolla-accounts-api
- baseURL: https://api.dwolla.com
  baseurl_source: declared
  description: Operations related to Beneficial Owners
  name: Dwolla beneficial owners API
  phrasing_intents:
  - id: listBeneficialOwnersForCustomer
    intent: List a business customer's beneficial owners
    question: Who are the beneficial owners on file for a business customer?
  - id: createBeneficialOwnerForCustomer
    intent: Add a beneficial owner to a business customer
    question: How do I add someone who owns 25% or more of a business customer?
  - id: retrieveBeneficialOwner
    intent: Get a beneficial owner's details
    question: What address and verification status does a beneficial owner have?
  - id: updateBeneficialOwner
    intent: Fix an incomplete beneficial owner's info
    question: Can I correct a beneficial owner's info when their verification is incomplete?
  - id: deleteBeneficialOwner
    intent: Remove a beneficial owner
    question: Can I permanently remove a beneficial owner from a business?
  - id: getBeneficialOwnershipStatusForCustomer
    intent: Check beneficial ownership certification status
    question: Has a business customer's beneficial ownership been certified yet?
  - id: certifyBeneficialOwnershipForCustomer
    intent: Certify a business's beneficial ownership
    question: How do I confirm all beneficial owner info is correct for a business?
  phrasing_ops: 7
  slug: dwolla-beneficial-owners-api
- baseURL: https://api.dwolla.com
  baseurl_source: declared
  description: Operations related to Client Tokens
  name: Dwolla client tokens API
  phrasing_intents:
  - id: createClientToken
    intent: Create a token for Drop-in components
    question: How do I get a client token for a Dwolla Drop-in component?
  phrasing_ops: 1
  slug: dwolla-client-tokens-api
- baseURL: https://api.dwolla.com
  baseurl_source: declared
  description: Operations related to Customers
  name: Dwolla Customers API
  phrasing_intents:
  - id: listAndSearchCustomers
    intent: Find customers by name, email or status
    question: Can I search my customers by name or business name?
  - id: createCustomer
    intent: Create a new customer
    question: How do I onboard a new personal or business verified customer?
  - id: getCustomer
    intent: Get a customer's details
    question: What identifying info is stored for one customer?
  - id: update
    intent: Update, upgrade or suspend a customer
    question: Can I upgrade an unverified customer to verified?
  - id: listBusinessClassifications
    intent: List business classifications
    question: Which industry classifications are available for business customers?
  - id: retrieveBusinessClassification
    intent: Get one business classification
    question: What industries fall under a specific business classification?
  phrasing_ops: 6
  slug: dwolla-customers-api
- baseURL: https://api.dwolla.com
  baseurl_source: declared
  description: Operations related to Documents
  name: Dwolla Documents API
  phrasing_intents:
  - id: listCustomerDocuments
    intent: List a customer's verification documents
    question: Which ID documents has a customer submitted?
  - id: createCustomerDocument
    intent: Upload an ID document for a customer
    question: How do I upload a passport or license for a customer who needs documents?
  - id: listBeneficialOwnerDocuments
    intent: List a beneficial owner's documents
    question: What documents have been submitted for a beneficial owner?
  - id: createBeneficialOwnerDocument
    intent: Upload an ID document for a beneficial owner
    question: How can I send an ID document for a beneficial owner needing documents?
  - id: retrieveDocument
    intent: Check one document's status
    question: Was a specific uploaded document accepted or rejected?
  phrasing_ops: 5
  slug: dwolla-documents-api
- baseURL: https://api.dwolla.com
  baseurl_source: declared
  description: Operations related to Events
  name: Dwolla Events API
  phrasing_intents:
  - id: listEvents
    intent: List recent account events
    question: What state changes have happened across my Dwolla application lately?
  - id: getEvent
    intent: Get one event's details
    question: What resource did a specific event change?
  phrasing_ops: 2
  slug: dwolla-events-api
- baseURL: https://api.dwolla.com
  baseurl_source: declared
  description: Operations related to Exchange Sessions
  name: Dwolla exchange sessions API
  phrasing_intents:
  - id: createCustomerExchangeSession
    intent: Start a bank linking session for a customer
    question: How do I let a customer link their bank instantly through Plaid or MX?
  - id: retrieveCustomerExchangeSession
    intent: Get an exchange session's details
    question: Where do I find the partner link for an exchange session I created?
  - id: createReAuthExchangeSession
    intent: Re-authenticate an expired bank connection
    question: How can a user refresh a bank connection whose authorization expired?
  - id: listAvailableExchangeConnections
    intent: List a customer's available MX connections
    question: Which MX-authorized bank accounts can a customer connect?
  phrasing_ops: 4
  slug: dwolla-exchange-sessions-api
- baseURL: https://api.dwolla.com
  baseurl_source: declared
  description: Operations related to Exchanges
  name: Dwolla Exchanges API
  phrasing_intents:
  - id: listExchangePartners
    intent: List supported open banking partners
    question: Which open banking partners does Dwolla support?
  - id: getExchangePartner
    intent: Get one exchange partner
    question: What details are available for a single open banking partner?
  - id: listAccountExchanges
    intent: List my account's exchanges
    question: What bank connections exist on my own Dwolla account?
  - id: createAccountExchange
    intent: Create an exchange for my account
    question: Can I connect my own account's bank via Finicity?
  - id: getExchange
    intent: Get one exchange connection
    question: What partner and bank account does a given exchange link?
  - id: listCustomerExchanges
    intent: List a customer's exchanges
    question: Which bank connections does a customer have?
  - id: createCustomerExchange
    intent: Create an exchange for a customer
    question: How do I connect a customer's bank through Plaid, MX, Flinks or Finicity?
  phrasing_ops: 7
  slug: dwolla-exchanges-api
- baseURL: https://api.dwolla.com
  baseurl_source: declared
  description: Operations related to Funding Sources
  name: Dwolla funding sources API
  phrasing_intents:
  - id: listCustomerFundingSources
    intent: List a customer's funding sources
    question: Which bank accounts, cards or balance does a customer have?
  - id: createCustomerFundingSource
    intent: Add a bank or debit card for a customer
    question: How do I add a bank account or debit card to a customer?
  - id: getFundingSource
    intent: Get a funding source's details
    question: What type and status does a funding source have?
  - id: updateOrRemoveFundingSource
    intent: Rename or remove a funding source
    question: Can I rename a bank funding source?
  - id: getMicroDeposits
    intent: Check micro-deposit status
    question: Have the micro-deposits for a bank account arrived yet?
  - id: initiateOrVerifyMicroDeposits
    intent: Send or verify micro-deposits
    question: How do I verify a bank account with two small deposits?
  - id: getFundingSourceBalance
    intent: Check a funding source balance
    question: What's the available balance on a funding source?
  - id: getVanRouting
    intent: Get VAN account and routing numbers
    question: Where do I find account and routing numbers for a virtual account?
  phrasing_ops: 9
  slug: dwolla-funding-sources-api
- baseURL: https://api.dwolla.com
  baseurl_source: declared
  description: Operations related to Knowledge-Based Authentication
  name: Dwolla Kba API
  phrasing_intents:
  - id: initiateKbaForCustomer
    intent: Start a KBA session for a customer
    question: How do I start knowledge-based authentication for a personal verified customer?
  - id: getKbaQuestions
    intent: Get the KBA questions
    question: Which questions should a customer answer in a KBA session?
  - id: verifyKbaQuestions
    intent: Submit KBA answers
    question: How many answers must be submitted to pass KBA?
  phrasing_ops: 3
  slug: dwolla-kba-api
- baseURL: https://api.dwolla.com
  baseurl_source: declared
  description: Operations related to Labels
  name: Dwolla Labels API
  phrasing_intents:
  - id: getLabel
    intent: Get a label's details
    question: What amount is tracked on one label?
  - id: removeLabel
    intent: Delete a label
    question: Can I delete a label I no longer need?
  - id: listCustomerLabels
    intent: List a customer's labels
    question: Which labels does a verified customer have?
  - id: createCustomerLabel
    intent: Create a label for a customer
    question: How do I earmark funds for a verified customer with a label?
  - id: listLabelLedgerEntries
    intent: List a label's ledger entries
    question: What adjustments have been made to a label?
  - id: createLabelLedgerEntry
    intent: Adjust a label's amount
    question: Can I add or subtract funds on a label?
  - id: getLabelLedgerEntry
    intent: Get one label ledger entry
    question: What amount and date does a single ledger entry show?
  - id: createLabelReallocation
    intent: Move funds between two labels
    question: Can I shift money from one label to another?
  phrasing_ops: 9
  slug: dwolla-labels-api
- baseURL: https://api.dwolla.com
  baseurl_source: declared
  description: Operations related to Mass Payments
  name: Dwolla mass payments API
  phrasing_intents:
  - id: initiateMassPayment
    intent: Send a mass payment
    question: How do I pay up to 5,000 people in one batch?
  - id: getMassPayment
    intent: Check a mass payment's status
    question: Is my mass payment still pending or complete?
  - id: updateMassPayment
    intent: Process or cancel a deferred mass payment
    question: Can I trigger processing of a deferred mass payment?
  - id: listMassPaymentItems
    intent: List items in a mass payment
    question: Which items in a mass payment failed?
  - id: getMassPaymentItem
    intent: Get one mass payment item
    question: What happened to one recipient's payment in a batch?
  - id: listCustomerMassPayments
    intent: List a customer's mass payments
    question: Which mass payments has a verified customer sent?
  phrasing_ops: 6
  slug: dwolla-mass-payments-api
- baseURL: https://api.dwolla.com
  baseurl_source: declared
  description: Root API operations
  name: Dwolla Root API
  phrasing_intents:
  - id: getRoot
    intent: Discover available API resources
    question: What resources can my access token reach in the Dwolla API?
  phrasing_ops: 1
  slug: dwolla-root-api
- baseURL: https://api.dwolla.com
  baseurl_source: declared
  description: Sandbox-only operations for simulating processing of bank transfers
  name: Dwolla sandbox simulations API
  slug: dwolla-sandbox-simulations-api
- baseURL: https://api.dwolla.com
  baseurl_source: declared
  description: Operations related to Application Access Tokens
  name: Dwolla Tokens API
  phrasing_intents:
  - id: createApplicationAccessToken
    intent: Get an application access token
    question: How do I get an OAuth token for server-to-server calls?
  phrasing_ops: 1
  slug: dwolla-tokens-api
- baseURL: https://api.dwolla.com
  baseurl_source: declared
  description: Operations related to Transfers
  name: Dwolla Transfers API
  phrasing_intents:
  - id: initiateTransfer
    intent: Send a transfer
    question: How do I move money between two funding sources?
  - id: getTransfer
    intent: Get a transfer's details
    question: What's the status of a specific transfer?
  - id: cancelTransfer
    intent: Cancel a pending transfer
    question: Can I stop a transfer before it processes?
  - id: listCustomerTransfers
    intent: Search a customer's transfers
    question: Which transfers did a customer make last month?
  - id: listTransferFees
    intent: List fees on a transfer
    question: What fees were charged on a transfer?
  - id: getTransferFailureReason
    intent: Find out why a transfer failed
    question: Why did a bank transfer fail?
  phrasing_ops: 6
  slug: dwolla-transfers-api
- baseURL: https://api.dwolla.com
  baseurl_source: declared
  description: Operations related to Webhook Subscriptions
  name: Dwolla webhook subscriptions API
  phrasing_intents:
  - id: listWebhookSubscriptions
    intent: List webhook subscriptions
    question: Which webhook endpoints is my application subscribed with?
  - id: createWebhookSubscription
    intent: Subscribe a URL to webhooks
    question: How do I start receiving Dwolla webhooks at my endpoint?
  - id: getWebhookSubscription
    intent: Get a webhook subscription
    question: What URL and status does a webhook subscription have?
  - id: updateWebhookSubscription
    intent: Pause or resume a webhook subscription
    question: Can I temporarily pause webhook deliveries?
  - id: delete
    intent: Delete a webhook subscription
    question: Can I permanently stop all webhooks to an endpoint?
  - id: listWebhooks
    intent: List webhooks fired for a subscription
    question: Which webhooks were sent to a subscription last week?
  phrasing_ops: 6
  slug: dwolla-webhook-subscriptions-api
- baseURL: https://api.dwolla.com
  baseurl_source: declared
  description: Operations related to Webhooks
  name: Dwolla Webhooks API
  phrasing_intents:
  - id: getWebhook
    intent: Get a webhook's delivery details
    question: What response did my endpoint return for a webhook?
  - id: listWebhookRetries
    intent: List retries for a webhook
    question: How many times has a webhook been retried?
  - id: retryWebhook
    intent: Redeliver a webhook
    question: Can I resend a webhook my endpoint missed?
  phrasing_ops: 3
  slug: dwolla-webhooks-api
artifact_total: 125
asyncapis:
- description: ''
  name: Dwolla Webhooks
  slug: dwolla-webhooks
collections:
- collection_type: postman
  name: Dwolla API - Accounts
  slug: postman-dwolla-accounts
- collection_type: postman
  name: Dwolla API - Beneficial Owners
  slug: postman-dwolla-beneficial-owners
- collection_type: postman
  name: Dwolla API - Client Tokens
  slug: postman-dwolla-client-tokens
- collection_type: postman
  name: Dwolla API - Customers
  slug: postman-dwolla-customers
- collection_type: postman
  name: Dwolla API - Documents
  slug: postman-dwolla-documents
- collection_type: postman
  name: Dwolla API - Events
  slug: postman-dwolla-events
- collection_type: postman
  name: Dwolla API - Exchange Sessions
  slug: postman-dwolla-exchange-sessions
- collection_type: postman
  name: Dwolla API - Exchanges
  slug: postman-dwolla-exchanges
- collection_type: postman
  name: Dwolla API - Funding Sources
  slug: postman-dwolla-funding-sources
- collection_type: postman
  name: Dwolla API - Kba
  slug: postman-dwolla-kba
- collection_type: postman
  name: Dwolla API - Labels
  slug: postman-dwolla-labels
- collection_type: postman
  name: Dwolla API - Mass Payments
  slug: postman-dwolla-mass-payments
- collection_type: postman
  name: Dwolla API - Root
  slug: postman-dwolla-root
- collection_type: postman
  name: Dwolla API - Sandbox Simulations
  slug: postman-dwolla-sandbox-simulations
- collection_type: postman
  name: Dwolla API - Tokens
  slug: postman-dwolla-tokens
- collection_type: postman
  name: Dwolla API - Transfers
  slug: postman-dwolla-transfers
- collection_type: postman
  name: Dwolla API - Webhook Subscriptions
  slug: postman-dwolla-webhook-subscriptions
- collection_type: postman
  name: Dwolla API - Webhooks
  slug: postman-dwolla-webhooks
- collection_type: open
  name: Dwolla API - Accounts
  slug: open-dwolla-accounts
- collection_type: open
  name: Dwolla API - Beneficial Owners
  slug: open-dwolla-beneficial-owners
- collection_type: open
  name: Dwolla API - Client Tokens
  slug: open-dwolla-client-tokens
- collection_type: open
  name: Dwolla API - Customers
  slug: open-dwolla-customers
- collection_type: open
  name: Dwolla API - Documents
  slug: open-dwolla-documents
- collection_type: open
  name: Dwolla API - Events
  slug: open-dwolla-events
- collection_type: open
  name: Dwolla API - Exchange Sessions
  slug: open-dwolla-exchange-sessions
- collection_type: open
  name: Dwolla API - Exchanges
  slug: open-dwolla-exchanges
- collection_type: open
  name: Dwolla API - Funding Sources
  slug: open-dwolla-funding-sources
- collection_type: open
  name: Dwolla API - Kba
  slug: open-dwolla-kba
- collection_type: open
  name: Dwolla API - Labels
  slug: open-dwolla-labels
- collection_type: open
  name: Dwolla API - Mass Payments
  slug: open-dwolla-mass-payments
- collection_type: open
  name: Dwolla API - Root
  slug: open-dwolla-root
- collection_type: open
  name: Dwolla API - Sandbox Simulations
  slug: open-dwolla-sandbox-simulations
- collection_type: open
  name: Dwolla API - Tokens
  slug: open-dwolla-tokens
- collection_type: open
  name: Dwolla API - Transfers
  slug: open-dwolla-transfers
- collection_type: open
  name: Dwolla API - Webhook Subscriptions
  slug: open-dwolla-webhook-subscriptions
- collection_type: open
  name: Dwolla API - Webhooks
  slug: open-dwolla-webhooks
- collection_type: open
  name: Dwolla API
  slug: open-dwolla
common:
- group: auth
  href: https://artifacts.apis.io/dwolla/scopes/dwolla-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dwolla-scopes.yml
- group: build
  href: https://artifacts.apis.io/dwolla/integrations/dwolla-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dwolla-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/dwolla/rules/dwolla-rules.yml
  title: ''
  type: Spectral
  url: rules/dwolla-rules.yml
- group: design
  href: https://artifacts.apis.io/dwolla/json-ld/dwolla-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dwolla-context.jsonld
- group: design
  href: https://artifacts.apis.io/dwolla/vocabulary/dwolla-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dwolla-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/dwolla/a2a/dwolla-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dwolla-a2a.yml
- group: other
  href: https://artifacts.apis.io/dwolla/vendors/dwolla-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dwolla-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.dwolla.com/features/security
- group: company
  title: ''
  type: Blog
  url: https://www.dwolla.com/updates
- group: company
  title: ''
  type: BlogRSS
  url: https://www.dwolla.com/updates/rss.xml
- group: commercial
  href: https://artifacts.apis.io/dwolla/plans/dwolla-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dwolla-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/dwolla/capabilities/dwolla-capability-edges.yml
  title: Dwolla Business Capability Map
  type: CapabilityMap
  url: capabilities/dwolla-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Dwolla/dwolla-openapi/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Dwolla/dwolla-openapi/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dwolla/overview
- group: agent
  href: https://artifacts.apis.io/dwolla/agentic-access/dwolla-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dwolla-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dwolla/security/dwolla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dwolla-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dwolla/security/dwolla-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dwolla-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.dwolla.com/security/
- group: company
  title: ''
  type: Website
  url: https://dwolla.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.dwolla.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.dwolla.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.dwolla.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.dwolla.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://discuss.dwolla.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Dwolla
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dwolla.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://accounts-sandbox.dwolla.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://dashboard.dwolla.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dwolla.com/legal/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dwolla.com/legal/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dwolla.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.dwolla.com/docs/changelog
- group: operate
  href: https://artifacts.apis.io/dwolla/changelog/dwolla-changelog.yml
  title: Dwolla changelog (structured)
  type: ChangeLog
  url: changelog/dwolla-changelog.yml
- group: agent
  href: https://artifacts.apis.io/dwolla/llms/dwolla-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dwolla-llms.txt
- group: agent
  href: https://artifacts.apis.io/dwolla/mcp/dwolla-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dwolla-mcp.yml
- group: build
  href: https://artifacts.apis.io/dwolla/mcp/dwolla-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dwolla-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dwolla/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/dwolla/overlays/dwolla-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dwolla-overlay.yaml
- group: build
  href: https://artifacts.apis.io/dwolla/packages/dwolla-packages.yml
  title: ''
  type: Packages
  url: packages/dwolla-packages.yml
- group: build
  href: https://artifacts.apis.io/dwolla/packages/dwolla-packages.yml
  title: ''
  type: SDKs
  url: packages/dwolla-packages.yml
- group: auth
  href: https://artifacts.apis.io/dwolla/authentication/dwolla-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dwolla-authentication.yml
- group: design
  href: https://artifacts.apis.io/dwolla/conventions/dwolla-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dwolla-conventions.yml
- group: design
  href: https://artifacts.apis.io/dwolla/conventions/dwolla-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dwolla-conventions.yml
- group: design
  href: https://artifacts.apis.io/dwolla/errors/dwolla-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dwolla-problem-types.yml
- group: build
  href: https://artifacts.apis.io/dwolla/errors/dwolla-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/dwolla-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/dwolla/lifecycle/dwolla-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dwolla-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/dwolla/lifecycle/dwolla-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dwolla-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/dwolla/sandbox/dwolla-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dwolla-sandbox.yml
- group: design
  href: https://artifacts.apis.io/dwolla/components/dwolla-components.yml
  title: ''
  type: Components
  url: components/dwolla-components.yml
- group: design
  href: https://artifacts.apis.io/dwolla/asyncapi/dwolla-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dwolla-webhooks.yml
- group: design
  href: https://artifacts.apis.io/dwolla/conformance/dwolla-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dwolla-conformance.yml
- group: design
  href: https://artifacts.apis.io/dwolla/data-model/dwolla-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dwolla-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dwolla/rate-limits/dwolla-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dwolla-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/dwolla/well-known/dwolla-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dwolla-well-known.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dwolla
- group: docs
  href: https://artifacts.apis.io/dwolla/openapi/_original/dwolla-openapi.yml
  title: Dwolla API (full bundled OpenAPI 3.1)
  type: OpenAPI
  url: openapi/_original/dwolla-openapi.yml
- group: build
  title: Dwolla OpenAPI source repository
  type: SourceCode
  url: https://github.com/Dwolla/dwolla-openapi
- group: other
  href: https://artifacts.apis.io/dwolla/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/dwolla/terms/dwolla-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dwolla-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dwolla/privacy/dwolla-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dwolla-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dwolla/compliance/dwolla-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dwolla-compliance.yml
- group: other
  href: https://artifacts.apis.io/dwolla/eligibility/dwolla-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dwolla-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dwolla/data-license/dwolla-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dwolla-data-license.yml
created: '2026-07-17'
description: Dwolla is a Des Moines-based fintech providing an account-to-account (A2A) payments platform that lets businesses programmatically move money across the U.S. banking system. Its v2 REST API — a JSON-HAL hypermedia API secured with OAuth 2.0 client-credentials — supports ACH (standard and Same-Day), instant/real-time payments over the RTP Network and FedNow Service, bank funding sources with micro-deposit and Open Banking (Plaid/MX) verification, verified Customers (personal and business with beneficial-owner/KYC flows), mass payments, labels and ledgers, virtual account numbers, and webhook event notifications. Dwolla ships official SDKs for Node, Python, Ruby, PHP, C#, and Kotlin, low-code Drop-in Components, and a read-only MCP server for AI agents.
finops:
- has_sources: true
  method: derived
  name: Dwolla Finops
  primary_unit: ''
  service_category: ''
  slug: dwolla-finops
  template: true
image: https://github.com/Dwolla.png
json_schemas:
- name: Account
  property_count: 5
  slug: dwolla-account
- name: AvailableExchangeConnections
  property_count: 2
  slug: dwolla-available-exchange-connections
- name: BeneficialOwner
  property_count: 7
  slug: dwolla-beneficial-owner
- name: BeneficialOwners
  property_count: 2
  slug: dwolla-beneficial-owners
- name: BeneficialOwnership
  property_count: 2
  slug: dwolla-beneficial-ownership
- name: CreateAccountFundingSource
  property_count: 6
  slug: dwolla-create-account-funding-source
- name: CreateCustomerExchangeSessionForWeb
  property_count: 1
  slug: dwolla-create-customer-exchange-session-for-web
- name: CreateCustomerExchangeSessionWithRedirect
  property_count: 1
  slug: dwolla-create-customer-exchange-session-with-redirect
- name: Create Customer Funding Source
  property_count: 0
  slug: dwolla-create-customer-funding-source
- name: CreateFinicitySecureExchange
  property_count: 2
  slug: dwolla-create-finicity-secure-exchange
- name: CreateInternationalBeneficialOwner
  property_count: 5
  slug: dwolla-create-international-beneficial-owner
- name: CreateMXOpenBankingExchange
  property_count: 2
  slug: dwolla-create-mxopen-banking-exchange
- name: CreatePlaidOpenBankingExchange
  property_count: 2
  slug: dwolla-create-plaid-open-banking-exchange
- name: CreateReAuthExchangeSessionForWeb
  property_count: 0
  slug: dwolla-create-re-auth-exchange-session-for-web
- name: CreateReAuthExchangeSessionWithRedirect
  property_count: 1
  slug: dwolla-create-re-auth-exchange-session-with-redirect
- name: CreateTokenBasedExchange
  property_count: 2
  slug: dwolla-create-token-based-exchange
- name: CreateUSBeneficialOwner
  property_count: 5
  slug: dwolla-create-usbeneficial-owner
- name: CreateVerifiedBusinessCustomerWithController
  property_count: 19
  slug: dwolla-create-verified-business-customer-with-controller
- name: CreateVerifiedBusinessCustomerWithInternationalController
  property_count: 19
  slug: dwolla-create-verified-business-customer-with-international-controller
- name: Document
  property_count: 8
  slug: dwolla-document
- name: Documents
  property_count: 3
  slug: dwolla-documents
- name: Event
  property_count: 5
  slug: dwolla-event
- name: Events
  property_count: 4
  slug: dwolla-events
- name: ExchangePartner
  property_count: 5
  slug: dwolla-exchange-partner
- name: Exchange
  property_count: 4
  slug: dwolla-exchange
- name: ExchangeSession
  property_count: 4
  slug: dwolla-exchange-session
- name: FundingSource
  property_count: 13
  slug: dwolla-funding-source
- name: FundingSources
  property_count: 3
  slug: dwolla-funding-sources
- name: HalLink
  property_count: 3
  slug: dwolla-hal-link
- name: LabelLedgerEntries
  property_count: 3
  slug: dwolla-label-ledger-entries
- name: LabelLedgerEntry
  property_count: 4
  slug: dwolla-label-ledger-entry
- name: Label
  property_count: 4
  slug: dwolla-label
- name: Labels
  property_count: 3
  slug: dwolla-labels
- name: MassPaymentItem
  property_count: 6
  slug: dwolla-mass-payment-item
- name: MassPayment
  property_count: 8
  slug: dwolla-mass-payment
- name: MassPayments
  property_count: 3
  slug: dwolla-mass-payments
- name: OnDemandAuthorization
  property_count: 3
  slug: dwolla-on-demand-authorization
- name: RetryVerifiedBusinessWithController
  property_count: 14
  slug: dwolla-retry-verified-business-with-controller
- name: RetryVerifiedBusinessWithInternationalController
  property_count: 14
  slug: dwolla-retry-verified-business-with-international-controller
- name: Root
  property_count: 1
  slug: dwolla-root
- name: SandboxSimulationBankProcessingResponse
  property_count: 2
  slug: dwolla-sandbox-simulation-bank-processing-response
- name: SandboxSimulationCustomerVerificationResponse
  property_count: 2
  slug: dwolla-sandbox-simulation-customer-verification-response
- name: SandboxSimulationRequest
  property_count: 0
  slug: dwolla-sandbox-simulation-request
- name: TransferAmount
  property_count: 2
  slug: dwolla-transfer-amount
- name: Transfer
  property_count: 12
  slug: dwolla-transfer
- name: Transfers
  property_count: 3
  slug: dwolla-transfers
- name: UpdateUnverifiedBank
  property_count: 4
  slug: dwolla-update-unverified-bank
- name: UpgradeToVerifiedBusiness
  property_count: 14
  slug: dwolla-upgrade-to-verified-business
- name: VerifiedBusinessCustomer
  property_count: 21
  slug: dwolla-verified-business-customer
- name: VerifyMicroDeposits
  property_count: 2
  slug: dwolla-verify-micro-deposits
- name: WebhookRetries
  property_count: 3
  slug: dwolla-webhook-retries
- name: Webhook
  property_count: 7
  slug: dwolla-webhook
- name: WebhookSubscription
  property_count: 5
  slug: dwolla-webhook-subscription
jsonld:
- class_count: 120
  name: Dwolla Context
  property_count: 81
  slug: dwolla-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 14 tools listed.
  name: Dwolla MCP Server
  slug: dwolla
modified: '2026-10-06'
name: Dwolla
nav: Providers
network: true
overview: 'Dwolla publishes 19 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Accounts API, beneficial owners API, client tokens API, and 15 more. Tagged areas include Payments, ACH, Bank Transfers, Fintech, and Account-to-Account Payments.


  The Dwolla catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Dwolla''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 57 more developer resources.'
plans:
- name: Dwolla Plans Pricing
  plan_count: 1
  slug: dwolla-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: Dwolla Rate Limits
  slug: dwolla-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Dwolla API Rules
  rule_count: 17
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 3
  slug: dwolla-rules
scopes:
- name: Dwolla Scopes
  scope_count: 0
  slug: dwolla-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 65.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 20.4
      score: 32.8
      weight: 0.15
    - against: base
      contribution: -7.19
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.88
  coverage:
    artifact_dirs: 47
    catalog_earned: 83.8
    catalog_earned_first_party: 16.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 41.7
    contract_quality: 79.6
    developer_ergonomics: 72.7
    discoverability: 76.7
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  open_source:
    applies: true
    score: 0.0
  previous_composite: 65.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dwolla/dwolla-2026-07-25T212550.png
security:
- kind: authentication
  name: Dwolla Authentication
  slug: dwolla-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Dwolla Domain Security
  slug: dwolla-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Dwolla Trust Center
  slug: dwolla-trust-center
  summary_line: SOC 2 Type 2
skill_count: 5
skills:
- name: dwolla-mass-payment-payout
  slug: dwolla-mass-payment-payout
  url: https://artifacts.apis.io/dwolla/skills/dwolla-mass-payment-payout.md
- name: dwolla-onboard-business-verified-customer
  slug: dwolla-onboard-business-verified-customer
  url: https://artifacts.apis.io/dwolla/skills/dwolla-onboard-business-verified-customer.md
- name: dwolla-onboard-personal-verified-customer
  slug: dwolla-onboard-personal-verified-customer
  url: https://artifacts.apis.io/dwolla/skills/dwolla-onboard-personal-verified-customer.md
- name: dwolla-send-ach-transfer
  slug: dwolla-send-ach-transfer
  url: https://artifacts.apis.io/dwolla/skills/dwolla-send-ach-transfer.md
- name: dwolla-subscribe-webhooks
  slug: dwolla-subscribe-webhooks
  url: https://artifacts.apis.io/dwolla/skills/dwolla-subscribe-webhooks.md
slug: dwolla
tags:
- Payments
- ACH
- Bank Transfers
- Fintech
- Account-to-Account Payments
- Money Movement
- Instant Payments
- Open Banking
- Webhook
- KYC
- United States
- Open Finance
- Same-Day ACH
- RTP
- FedNow
- Mass Payments
- Drop-in Components
- SDK
- Sandbox
website: https://dwolla.com
---
