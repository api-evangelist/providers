---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 1
  name: Pluggy Agentic Access
  operation_count: 94
  slug: pluggy-agentic-access
  summary_line: 94 operations · 41 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL: https://enrichment-api.pluggy.ai
  baseurl_source: declared
  description: Pluggy Enrichment API -- transaction categorization, behavior analysis, and recurring-payments detection.
  name: Pluggy Enrichment API
  phrasing_intents:
  - id: categorize
    intent: Categorize a user's transactions
    question: Can I categorize a user's transactions into spending categories?
  - id: behavior-analysis
    intent: Analyze a user's spending behavior
    question: Can I analyze a user's spending patterns across categories?
  - id: recurring-payments
    intent: Detect recurring payments in transactions
    question: Can I find recurring payments in a user's transaction history?
  phrasing_ops: 3
  slug: enrichment-api
- baseURL: https://status.pluggy.ai
  baseurl_source: declared
  conformant_ops: 2
  description: Read the health of every Pluggy connector, product and infrastructure component plus open and past incidents (the data behind status.pluggy.ai); no authentication required.
  name: Pluggy Status API
  phrasing_intents:
  - id: status-snapshot
    intent: Get the full status snapshot
    question: What is the health of every connector and infrastructure component right now?
  - id: status-connector-incidents
    intent: List active incidents by connector
    question: Which connectors are currently affected by incidents?
  - id: status-summary
    intent: Get a status summary
    question: What is the overall status and how many incidents are open?
  phrasing_ops: 3
  slug: status-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Bank account information and management
  name: Pluggy Account API
  phrasing_intents:
  - id: accounts-list
    intent: List accounts for an item
    question: Which bank and credit accounts are connected to my item?
  - id: accounts-retrieve
    intent: Get an account
    question: What are the details of a specific account?
  - id: account-statements-list
    intent: List statements for an account
    question: What transactions have been collected for an account?
  - id: account-balance-get
    intent: Get an account's real-time balance
    question: Can I check an account's balance without syncing the item?
  phrasing_ops: 4
  slug: pluggy-account-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Authentication endpoints for API key generation and connect tokens
  name: Pluggy Auth API
  phrasing_intents:
  - id: auth-create
    intent: Get an API key for the Pluggy API
    question: How do I get an API key to call the Pluggy API?
  - id: connect-token-create
    intent: Create a Connect token
    question: How do I generate a Connect token for the Connect Widget?
  phrasing_ops: 2
  slug: pluggy-auth-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Automatic PIX payment scheduling and management
  name: Pluggy Automatic PIX API
  phrasing_intents:
  - id: payment-request-create-automatic-pix
    intent: Create an automatic PIX consent
    question: How do I set up automatic PIX payments for a customer?
  - id: payment-request-create-automatic-pix-schedule
    intent: Schedule an automatic PIX payment
    question: How do I schedule a single automatic PIX payment for a customer?
  - id: payment-request-get-automatic-pix-schedules
    intent: List automatic PIX scheduled payments
    question: Which automatic PIX payments are scheduled for a consent?
  - id: payment-request-get-automatic-pix-schedule
    intent: Get an automatic PIX scheduled payment
    question: What amount and date are set for one scheduled PIX payment?
  - id: payment-request-cancel-automatic-pix-consent
    intent: Cancel an automatic PIX consent
    question: How do I cancel automatic PIX consent so no more payments go out?
  - id: cancel-automatic-pix-schedule
    intent: Cancel an automatic PIX schedule
    question: How do I cancel a single scheduled PIX payment?
  - id: retry-automatic-pix-schedule
    intent: Retry an automatic PIX schedule
    question: How do I retry a PIX payment that failed?
  phrasing_ops: 7
  slug: pluggy-automatic-pix-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Credit card bill information
  name: Pluggy Bill API
  phrasing_intents:
  - id: bills-list
    intent: List credit card bills for an account
    question: Which credit card bills has Pluggy collected for my account?
  - id: bills-retrieve
    intent: Get one credit card bill
    question: How do I look up a single collected credit card bill?
  phrasing_ops: 2
  slug: pluggy-bill-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Boleto payment management
  name: Pluggy Boleto Management API
  phrasing_intents:
  - id: boleto-connection-create
    intent: Connect boleto credentials
    question: How do I connect my bank's boleto credentials to Pluggy?
  - id: boleto-connection-create-from-item
    intent: Create boleto connection from an item
    question: Can I create a boleto connection from an existing item?
  - id: boleto-create
    intent: Issue a boleto
    question: How do I issue a boleto from a boleto connection?
  - id: boleto-cancel
    intent: Cancel a boleto
    question: Can I cancel a boleto that hasn't been paid yet?
  - id: boleto-get
    intent: Get a boleto
    question: What are the details of a boleto?
  phrasing_ops: 5
  slug: pluggy-boleto-management-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Transaction categorization and rules
  name: Pluggy Category API
  phrasing_intents:
  - id: categories-list
    intent: List transaction categories
    question: What categories are available for categorizing transactions?
  - id: categories-retrieve
    intent: Get a transaction category
    question: How do I look up one category by its id?
  - id: client-category-rules-list
    intent: List my category rules
    question: Which category rules have I set up?
  - id: client-category-rules-create
    intent: Create a category rule
    question: How do I automatically categorize transactions that match a description?
  - id: client-category-rules-delete
    intent: Delete a category rule
    question: How do I remove a category rule I no longer use?
  phrasing_ops: 5
  slug: pluggy-category-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Financial institution connector management
  name: Pluggy Connector API
  phrasing_intents:
  - id: connectors-list
    intent: List available connectors
    question: Which bank connectors are available for a country?
  - id: connector-retrieve
    intent: Get a connector
    question: What does a specific connector support?
  - id: connectors-validate
    intent: Validate a connector's parameters
    question: Can I check connector parameters before using them?
  phrasing_ops: 3
  slug: pluggy-connector-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: User consent management for data access
  name: Pluggy Consent API
  phrasing_intents:
  - id: consents-list
    intent: List consents for an item
    question: Which data consents have been given to an item?
  - id: consent-retrieve
    intent: Get a consent
    question: How do I look up one consent by its id?
  phrasing_ops: 2
  slug: pluggy-consent-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: User identity verification and data
  name: Pluggy Identity API
  phrasing_intents:
  - id: identity-find-by-item
    intent: Find an identity by item
    question: How do I recover the identity of an item?
  - id: identity-retrieve
    intent: Retrieve an identity by ID
    question: How do I fetch an identity resource by its ID?
  phrasing_ops: 2
  slug: pluggy-identity-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Investment portfolio and asset management
  name: Pluggy Investment API
  phrasing_intents:
  - id: investments-list
    intent: List investments for an item
    question: Which investments have been collected for an item?
  - id: investments-retrieve
    intent: Get one investment
    question: How do I look up a single investment by its ID?
  - id: investment-transactions-list
    intent: List transactions for an investment
    question: What transactions make up a specific investment?
  phrasing_ops: 3
  slug: pluggy-investment-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Item management for syncing financial data
  name: Pluggy Items API
  phrasing_intents:
  - id: items-create
    intent: Create an item and sync its products
    question: How do I connect a bank account and sync its products?
  - id: items-retrieve
    intent: Get an item
    question: What products and status does a given item have?
  - id: items-update
    intent: Resync an item or update its credentials
    question: How do I force a resync of an item?
  - id: items-delete
    intent: Delete an item
    question: How do I disconnect a bank account and remove its item?
  - id: items-resources
    intent: List the resources an item's consent covers
    question: What does the end user's consent actually cover for an item?
  - id: items-send-mfa
    intent: Submit multi-factor authentication for an item
    question: How do I complete the MFA step for an item waiting for user input?
  - id: items-disable-autosync
    intent: Stop an item from auto-syncing
    question: How do I pause automatic updates on an item?
  - id: items-list-by-cursor
    intent: List items with cursor pagination
    question: Which items have I connected, most recently created first?
  phrasing_ops: 8
  slug: pluggy-items-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Loan information and management
  name: Pluggy Loan API
  phrasing_intents:
  - id: loans-list
    intent: List loans collected for an item
    question: Which loans have been collected for a given item?
  - id: loans-retrieve
    intent: Get a loan by id
    question: How do I look up one loan by its id?
  phrasing_ops: 2
  slug: pluggy-loan-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Merchant and company information by CNPJ
  name: Pluggy Merchant API
  phrasing_intents:
  - id: merchants-get-by-cnpj
    intent: Look up merchants by CNPJ
    question: How do I find the merchant record for a Brazilian company's CNPJ?
  phrasing_ops: 1
  slug: pluggy-merchant-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Payment customer management
  name: Pluggy Payment Customer API
  phrasing_intents:
  - id: payment-customers-list
    intent: List payment customers
    question: Which payment customers have been created?
  - id: payment-customer-create
    intent: Create a payment customer
    question: How do I create a payment customer for a payer?
  - id: payment-customer-retrieve
    intent: Get a payment customer
    question: What are the details of a payment customer?
  - id: payment-customer-delete
    intent: Delete a payment customer
    question: How do I delete a payment customer?
  - id: payment-customer-update
    intent: Update a payment customer
    question: Can I change a payment customer's email?
  phrasing_ops: 5
  slug: pluggy-payment-customer-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Payment intent processing
  name: Pluggy Payment Intent API
  phrasing_intents:
  - id: payment-intent-create
    intent: Create a payment intent
    question: How do I create a payment intent for a payment request?
  - id: payment-intents-list
    intent: List payment intents for a payment request
    question: Which payment intents were created for a payment request?
  - id: payment-intent-retrieve
    intent: Retrieve a payment intent
    question: How do I look up a payment intent by its id?
  phrasing_ops: 3
  slug: pluggy-payment-intent-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Payment recipient management
  name: Pluggy Payment Recipient API
  phrasing_intents:
  - id: payment-recipients-list
    intent: List payment recipients
    question: Which bank accounts are set up as payment recipients?
  - id: payment-recipient-create
    intent: Create a payment recipient
    question: How do I add a bank account as a payment recipient?
  - id: payment-recipient-retrieve
    intent: Get a payment recipient
    question: What bank account and institution does a payment recipient use?
  - id: payment-recipient-update
    intent: Update a payment recipient
    question: Can I change the bank account on an existing payment recipient?
  - id: payment-recipient-delete
    intent: Delete a payment recipient
    question: Can I remove a payment recipient?
  - id: payment-recipients-institution-list
    intent: List payment institutions
    question: Which financial institutions support payment recipients?
  - id: payment-recipient-institutions-retrieve
    intent: Get a payment institution
    question: What details are stored for one payment institution?
  phrasing_ops: 7
  slug: pluggy-payment-recipient-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Payment request creation and management
  name: Pluggy Payment Request API
  phrasing_intents:
  - id: payment-requests-list
    intent: List payment requests
    question: Which payment requests have been created for a customer?
  - id: payment-request-create
    intent: Create a payment request
    question: How do I create a payment request for a customer?
  - id: payment-request-create-pix-qr
    intent: Create a PIX QR payment request
    question: Can I create a PIX QR code payment request from a QR code?
  - id: payment-request-retrieve
    intent: Get a payment request
    question: What are the details of a payment request?
  - id: payment-request-delete
    intent: Delete a payment request
    question: Can I cancel a payment request before it is paid?
  - id: payment-request-update
    intent: Update a payment request
    question: Can I change the amount on an existing payment request?
  phrasing_ops: 6
  slug: pluggy-payment-request-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Payment scheduling operations
  name: Pluggy Payment Schedule API
  phrasing_intents:
  - id: payment-schedules-list
    intent: List scheduled payments on a payment request
    question: What payments are scheduled on a payment request?
  - id: payment-schedules-cancel
    intent: Cancel all scheduled payments on a request
    question: How do I cancel every scheduled payment on a payment request?
  - id: payment-schedules-cancel-specific
    intent: Cancel one scheduled payment
    question: Can I cancel just one scheduled payment instead of all of them?
  phrasing_ops: 3
  slug: pluggy-payment-schedule-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Bacen's credit information system, consulted through a connected Open Finance item
  name: Pluggy SCR API
  phrasing_intents:
  - id: items-retrieve-scr
    intent: Get a connected account's SCR credit registry
    question: What does a connected account owe across all loans and guarantees?
  phrasing_ops: 1
  slug: pluggy-scr-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Smart transfer functionality
  name: Pluggy Smart Transfer API
  phrasing_intents:
  - id: smart-tranfers-preauthorizations-list
    intent: List smart transfer preauthorizations
    question: Which smart transfer preauthorizations have I created?
  - id: smart-transfer-preauthorization-create
    intent: Create a smart transfer preauthorization
    question: How do I set up a smart transfer preauthorization with a connector?
  - id: smart-transfer-preauthorization-retrieve
    intent: Retrieve a smart transfer preauthorization
    question: What are the details of one smart transfer preauthorization?
  - id: smart-transfer-preauthorization-balance-retrieve
    intent: Read the source account balance for a preauthorization
    question: How much money is in the source account behind a preauthorization?
  - id: smart-transfer-preauthorization-data-consent-delete
    intent: Cancel the balance read permission on a preauthorization
    question: Can I stop the bank from reading the source account balance without cancelling the preauthorization?
  - id: smart-transfer-preauthorization-payments-list
    intent: List payments made under a preauthorization
    question: Which payments have been made under a given preauthorization?
  - id: smart-transfer-payment-create
    intent: Create a smart transfer payment
    question: How do I send money using a smart transfer preauthorization?
  - id: smart-transfer-paymentretrieve
    intent: Retrieve a smart transfer payment
    question: What are the details of one smart transfer payment?
  phrasing_ops: 8
  slug: pluggy-smart-transfer-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Financial transaction data and operations
  name: Pluggy Transaction API
  phrasing_intents:
  - id: transactions-list
    intent: List transactions (deprecated)
    question: How do I list transactions for an account with the older page-based pagination?
  - id: transactions-list-by-cursor
    intent: List transactions with cursor pagination
    question: How do I list transactions for an account with cursor-based pagination?
  - id: transactions-retrieve
    intent: Retrieve a transaction
    question: How do I fetch one transaction by its id?
  - id: transactions-Update
    intent: Update a transaction's category
    question: How do I reclassify a transaction into a different category?
  phrasing_ops: 4
  slug: pluggy-transaction-api
- baseURL: https://api.pluggy.ai
  baseurl_source: declared
  description: Webhook configuration and management
  name: Pluggy Webhook API
  phrasing_intents:
  - id: webhooks-list
    intent: List my application's webhooks
    question: Which webhook endpoints are attached to my application?
  - id: webhooks-create
    intent: Create a webhook listener
    question: How do I get notified when a new item is created?
  - id: webhooks-retrieve
    intent: Get one webhook listener
    question: What URL and event does a specific webhook listen to?
  - id: webhooks-update
    intent: Update a webhook listener
    question: Can I change the URL a webhook posts to?
  - id: webhooks-delete
    intent: Delete a webhook listener
    question: How do I stop a webhook from receiving notifications?
  phrasing_ops: 5
  slug: pluggy-webhook-api
artifact_total: 87
asyncapis:
- description: ''
  name: Pluggy Webhooks
  slug: pluggy-webhooks
common:
- group: other
  href: https://artifacts.apis.io/pluggy/capabilities/pluggy-capability-edges.yml
  title: Pluggy Business Capability Map
  type: CapabilityMap
  url: capabilities/pluggy-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/pluggy/well-known/pluggy-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pluggy-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/pluggy/well-known/pluggy-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pluggy-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/pluggy/agentic-access/pluggy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pluggy-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pluggy/rate-limits/pluggy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pluggy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pluggy/plans/pluggy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pluggy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pluggy/rules/pluggy-rules.yml
  title: ''
  type: Spectral
  url: rules/pluggy-rules.yml
- group: design
  href: https://artifacts.apis.io/pluggy/json-ld/pluggy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pluggy-context.jsonld
- group: design
  href: https://artifacts.apis.io/pluggy/vocabulary/pluggy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pluggy-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pluggy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pluggy/asyncapi/pluggy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pluggy-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pluggy/data-model/pluggy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pluggy-data-model.yml
- group: design
  href: https://artifacts.apis.io/pluggy/components/pluggy-components.yml
  title: ''
  type: Components
  url: components/pluggy-components.yml
- group: operate
  href: https://artifacts.apis.io/pluggy/changelog/pluggy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pluggy-changelog.yml
- group: design
  href: https://artifacts.apis.io/pluggy/conventions/pluggy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pluggy-conventions.yml
- group: start
  href: https://artifacts.apis.io/pluggy/sandbox/pluggy-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pluggy-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.pluggy.ai/legal
- group: auth
  href: https://artifacts.apis.io/pluggy/authentication/pluggy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pluggy-authentication.yml
- group: design
  href: https://artifacts.apis.io/pluggy/lifecycle/pluggy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pluggy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pluggy/errors/pluggy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pluggy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pluggy/conformance/pluggy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pluggy-conformance.yml
- group: other
  href: https://artifacts.apis.io/pluggy/overlays/pluggy-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pluggy-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pluggy/llms/pluggy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pluggy-llms.txt
- group: build
  href: https://artifacts.apis.io/pluggy/mcp/pluggy-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pluggy-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pluggy/mcp/pluggy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pluggy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pluggy/well-known/pluggy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pluggy-well-known.yml
- group: other
  href: https://artifacts.apis.io/pluggy/hosts/pluggy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pluggy-hosts.yml
- group: other
  href: https://artifacts.apis.io/pluggy/vendors/pluggy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pluggy-vendors.yml
- group: build
  href: https://artifacts.apis.io/pluggy/packages/pluggy-packages.yml
  title: ''
  type: SDKs
  url: packages/pluggy-packages.yml
- group: build
  href: https://artifacts.apis.io/pluggy/packages/pluggy-packages.yml
  title: ''
  type: Packages
  url: packages/pluggy-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.pluggy.ai
- group: auth
  href: https://artifacts.apis.io/pluggy/security/pluggy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pluggy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pluggy/security/pluggy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pluggy-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pluggy.ai/en
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pluggy.ai/en/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pluggy.ai/en/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.pluggy.ai/en/docs/get-started/contact
- group: company
  title: ''
  type: Blog
  url: https://www.pluggy.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.pluggy.ai/en/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pluggy.ai/en/pricing
- group: build
  title: ''
  type: Postman
  url: https://docs.pluggy.ai/en/docs/developer-tools/postman
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.pluggy.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pluggy.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pluggyai
- group: start
  title: ''
  type: Login
  url: https://dashboard.pluggy.ai/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pluggy.ai/docs/termos-e-condicoes-de-uso.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pluggy.ai/docs/politica-de-privacidade.pdf
- group: commercial
  title: ''
  type: Legal
  url: https://www.pluggy.ai/legal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pluggyai
- group: commercial
  href: https://artifacts.apis.io/pluggy/terms/pluggy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pluggy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pluggy/privacy/pluggy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pluggy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pluggy/compliance/pluggy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pluggy-compliance.yml
- group: other
  href: https://artifacts.apis.io/pluggy/eligibility/pluggy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pluggy-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pluggyai/agent-skills
created: '2026-10-18'
description: Pluggy is a Brazilian Open Finance infrastructure company (pluggy.ai) offering APIs to connect bank data, collect payments and move money across Brazilian financial institutions. Its platform aggregates accounts, transactions, investments, credit card bills and identity data through direct and regulated Open Finance connectors, with the Pluggy Connect drop-in widget, a sandbox environment, a developer dashboard and an MCP server for developer tooling.
finops:
- has_sources: true
  method: derived
  name: Pluggy Finops
  primary_unit: subscription
  service_category: ''
  slug: pluggy-finops
  template: false
image: https://www.pluggy.ai/opengraph-image
json_schemas:
- name: Account
  property_count: 15
  slug: pluggy-account
- name: AuthRequest
  property_count: 2
  slug: pluggy-auth-request
- name: AuthResponse
  property_count: 1
  slug: pluggy-auth-response
- name: Bill
  property_count: 9
  slug: pluggy-bill
- name: BoletoConnection
  property_count: 4
  slug: pluggy-boleto-connection
- name: Category
  property_count: 5
  slug: pluggy-category
- name: ClientCategoryRule
  property_count: 6
  slug: pluggy-client-category-rule
- name: ConnectTokenRequest
  property_count: 2
  slug: pluggy-connect-token-request
- name: ConnectTokenResponse
  property_count: 1
  slug: pluggy-connect-token-response
- name: ConnectorIncidents
  property_count: 2
  slug: pluggy-connector-incidents
- name: ConnectorListResponse
  property_count: 4
  slug: pluggy-connector-list-response
- name: Connector
  property_count: 24
  slug: pluggy-connector
- name: Consent
  property_count: 7
  slug: pluggy-consent
- name: CreateBoletoConnectionFromItem
  property_count: 1
  slug: pluggy-create-boleto-connection-from-item
- name: CreateBoletoConnection
  property_count: 2
  slug: pluggy-create-boleto-connection
- name: CreateBoleto
  property_count: 2
  slug: pluggy-create-boleto
- name: CreateClientCategoryRule
  property_count: 5
  slug: pluggy-create-client-category-rule
- name: CreateOrUpdatePaymentCustomer
  property_count: 5
  slug: pluggy-create-or-update-payment-customer
- name: CreatePaymentCustomerRequestBody
  property_count: 6
  slug: pluggy-create-payment-customer-request-body
- name: CreatePaymentRecipient
  property_count: 4
  slug: pluggy-create-payment-recipient
- name: CreateSmartTransferPayment
  property_count: 5
  slug: pluggy-create-smart-transfer-payment
- name: CreateSmartTransferPreauthorization
  property_count: 7
  slug: pluggy-create-smart-transfer-preauthorization
- name: ICountResponse
  property_count: 1
  slug: pluggy-icount-response
- name: IdentityResponse
  property_count: 30
  slug: pluggy-identity-response
- name: Investment
  property_count: 44
  slug: pluggy-investment
- name: IssuedBoleto
  property_count: 17
  slug: pluggy-issued-boleto
- name: ItemParameter
  property_count: 0
  slug: pluggy-item-parameter
- name: Item
  property_count: 18
  slug: pluggy-item
- name: Loan
  property_count: 27
  slug: pluggy-loan
- name: Merchant
  property_count: 5
  slug: pluggy-merchant
- name: PageResponseCategories
  property_count: 4
  slug: pluggy-page-response-categories
- name: PageResponseCategoryRules
  property_count: 4
  slug: pluggy-page-response-category-rules
- name: PageResponseConsents
  property_count: 4
  slug: pluggy-page-response-consents
- name: ParameterValidationResponse
  property_count: 2
  slug: pluggy-parameter-validation-response
- name: PaymentCustomer
  property_count: 9
  slug: pluggy-payment-customer
- name: PaymentInstitution
  property_count: 7
  slug: pluggy-payment-institution
- name: PaymentRecipient
  property_count: 10
  slug: pluggy-payment-recipient
- name: PaymentRequest
  property_count: 19
  slug: pluggy-payment-request
- name: SchedulePayment
  property_count: 6
  slug: pluggy-schedule-payment
- name: SCR
  property_count: 5
  slug: pluggy-scr-response
- name: SmartTransferPayment
  property_count: 10
  slug: pluggy-smart-transfer-payment
- name: SmartTransferPreauthorizationBalance
  property_count: 2
  slug: pluggy-smart-transfer-preauthorization-balance
- name: SmartTransferPreauthorization
  property_count: 12
  slug: pluggy-smart-transfer-preauthorization
- name: StatusSnapshot
  property_count: 6
  slug: pluggy-status-snapshot
- name: StatusSummary
  property_count: 4
  slug: pluggy-status-summary
- name: Transaction
  property_count: 23
  slug: pluggy-transaction
- name: UpdatePaymentRecipient
  property_count: 4
  slug: pluggy-update-payment-recipient
- name: Webhook
  property_count: 7
  slug: pluggy-webhook
jsonld:
- class_count: 120
  name: Pluggy Context
  property_count: 462
  slug: pluggy-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pluggy.ai over streamable HTTP requiring OAuth; 34 tools listed.
  name: Pluggy MCP Server
  slug: pluggy-docs
modified: '2026-10-18'
name: Pluggy
nav: Providers
network: true
overview: 'Pluggy publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Enrichment API, Status API, Account API, and 21 more. Tagged areas include Company, Open Finance, Banking, Financial Data, and Payments.


  The Pluggy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Pluggy''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 47 more developer resources.'
plans:
- name: Pluggy Plans Pricing
  plan_count: 2
  slug: pluggy-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 24
  name: Pluggy Rate Limits
  slug: pluggy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Pluggy API Rules
  rule_count: 17
  severity_counts:
    error: 9
    hint: 0
    info: 3
    warn: 5
  slug: pluggy-rules
score:
  band: exemplar
  composite: 74.5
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
    base: 74.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.52
  coverage:
    artifact_dirs: 46
    catalog_earned: 88.8
    catalog_earned_first_party: 20.0
    catalog_gap: 26.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 22.0
    contract_quality: 84.8
    developer_ergonomics: 66.9
    discoverability: 90.0
    operational_transparency: 83.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 74.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/pluggy/pluggy-2026-11-03T141330.png
security:
- kind: authentication
  name: Pluggy Authentication
  slug: pluggy-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Pluggy Domain Security
  slug: pluggy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pluggy Trust Center
  slug: pluggy-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: pluggy-doctor
  slug: pluggy-doctor
- name: pluggy-integration
  slug: pluggy-integration
- name: pluggy-open-finance
  slug: pluggy-open-finance
- name: pluggy-payments
  slug: pluggy-payments
slug: pluggy
tags:
- Company
- Open Finance
- Banking
- Financial Data
- Payments
- Brazil
- Fintech
website: https://www.pluggy.ai
---
