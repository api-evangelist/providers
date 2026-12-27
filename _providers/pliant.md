---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 88
  human_in_the_loop: 2
  name: Pliant Agentic Access
  operation_count: 131
  slug: pliant-agentic-access
  summary_line: 131 operations · 88 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to account entries
  name: Pliant Account Entries API
  phrasing_intents:
  - id: get-account-entries
    intent: List a card account's booked entries
    question: What transactions have been booked on my card account?
  - id: create-account-entry-subscription
    intent: Subscribe to account entry events
    question: How do I get notified when a new account entry is booked?
  - id: remove-account-entry-subscription
    intent: Unsubscribe from account entry events
    question: How do I stop receiving account entry notifications?
  phrasing_ops: 3
  slug: pliant-account-entries-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to accounting projects
  name: Pliant Accounting Projects API
  phrasing_intents:
  - id: get-projects
    intent: List accounting projects
    question: What projects exist in my organization for accounting?
  - id: create-project
    intent: Create an accounting project
    question: How do I create a new project for cost tracking?
  - id: create-accounting-project-subscription
    intent: Subscribe to project change callbacks
    question: How do I get notified when projects change?
  - id: remove-accounting-project-subscription
    intent: Unsubscribe from project callbacks
    question: How do I stop receiving project change notifications?
  - id: assign-project-team
    intent: Restrict a project to a team
    question: How do I make a project visible only to certain teams?
  - id: unassign-project-team
    intent: Remove a team restriction from an accounting project
    question: How do I let every accounting team see a project again?
  - id: update-project
    intent: Update an accounting project
    question: How do I rename an existing project?
  - id: delete-project
    intent: Delete an accounting project
    question: How do I delete a project?
  phrasing_ops: 8
  slug: pliant-accounting-projects-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to accounting teams
  name: Pliant Accounting Teams API
  phrasing_intents:
  - id: get-teams
    intent: List accounting teams
    question: Which teams exist as cost centers in my organization?
  - id: create-team
    intent: Create an accounting team
    question: How do I create a new team for cost centers?
  - id: create-accounting-team-subscription
    intent: Subscribe to team callbacks
    question: How do I get notified when team records change?
  - id: remove-accounting-team-subscription
    intent: Unsubscribe from team callbacks
    question: How do I stop receiving team change notifications?
  - id: update-team
    intent: Update an accounting team
    question: How do I rename an existing team?
  - id: delete-team
    intent: Delete an accounting team
    question: How do I delete a team?
  - id: assign-to-team
    intent: Assign cardholders to a team
    question: How do I assign cardholders to an accounting team?
  - id: unassign-from-team
    intent: Unassign cardholders from a team
    question: How do I remove cardholders from a team?
  phrasing_ops: 9
  slug: pliant-accounting-teams-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to accounting transactions
  name: Pliant Accounting Transactions API
  phrasing_intents:
  - id: get-accounting-transactions-batch
    intent: List accounting transactions
    question: How do I pull the accounting transactions for a cardholder?
  - id: create-accounting-transaction-subscription
    intent: Subscribe to accounting transaction callbacks
    question: How do I get notified when accounting transactions change?
  - id: remove-accounting-transaction-subscription
    intent: Unsubscribe from accounting transaction callbacks
    question: How do I stop receiving accounting transaction callbacks?
  - id: update-custom-fields-on-accounting-transaction
    intent: Update custom fields on an accounting transaction
    question: How do I set custom fields on an accounting transaction?
  phrasing_ops: 4
  slug: pliant-accounting-transactions-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to callbacks
  name: Pliant Callbacks API
  phrasing_intents:
  - id: search-callbacks
    intent: List callbacks sent to me
    question: Which of my callbacks failed to deliver?
  - id: resend-callbacks
    intent: Resend callbacks I missed
    question: How do I re-send webhooks my system didn't receive?
  - id: get-callback
    intent: Get a callback's payload
    question: What was the payload of a callback I received?
  - id: get-callback-subscriptions
    intent: List my callback subscriptions
    question: Which webhook URLs am I subscribed to?
  - id: bulk-upsert-subscriptions
    intent: Subscribe to events with a callback URL
    question: How do I subscribe a new webhook URL to several events at once?
  - id: get-callback-log
    intent: List callbacks (deprecated)
    question: Is the old callback log still available?
  - id: get-callback-details
    intent: Get a callback's details (deprecated)
    question: Is the deprecated callback details endpoint still working?
  - id: delete-subscription
    intent: Unsubscribe a callback URL from events
    question: How do I stop a webhook URL from receiving events?
  phrasing_ops: 8
  slug: pliant-callbacks-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to card accounts
  name: Pliant Card Accounts API
  phrasing_intents:
  - id: get-card-accounts
    intent: List card accounts
    question: Which card accounts exist for my organization?
  - id: create-card-account
    intent: Create a card account
    question: How do I create a card account for a new team or department?
  - id: get-card-accounts-available-currencies
    intent: List currencies for card accounts
    question: Which currencies can I create card accounts in?
  - id: create-card-account-subscription
    intent: Subscribe to card account callbacks
    question: How do I get notified when card accounts change?
  - id: remove-card-account-subscription
    intent: Unsubscribe from card account callbacks
    question: How do I stop receiving card account change notifications?
  - id: create-card-account-transfer
    intent: Transfer money between card accounts
    question: How do I move money from one card account to another?
  - id: get-card-account-details
    intent: Get a card account's details
    question: What are the details of a specific card account?
  - id: update-card-account
    intent: Rename a card account
    question: How do I rename a card account?
  phrasing_ops: 9
  slug: pliant-card-accounts-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to card controls
  name: Pliant Card Controls API
  phrasing_intents:
  - id: update-card-controls-by-card
    intent: Change a card's controls
    question: How do I restrict a card to certain merchants or countries?
  - id: get-card-controls-by-card
    intent: List a card's controls
    question: What controls are set on a card, like spending limits and merchant categories?
  phrasing_ops: 2
  slug: pliant-card-controls-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to card copilots
  name: Pliant Card Copilots API
  phrasing_intents:
  - id: create-card-copilot-subscription
    intent: Subscribe to card copilot callbacks
    question: How do I get notified when copilots change on a card?
  - id: remove-card-copilot-subscription
    intent: Unsubscribe from card copilot callbacks
    question: How do I stop copilot change notifications for a card?
  - id: update-card-copilots
    intent: Set copilots on a card
    question: How do I add copilots to a travel card?
  - id: claim-card-as-copilot
    intent: Claim a card as cardholder
    question: How does a copilot take over a card?
  phrasing_ops: 4
  slug: pliant-card-copilots-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to card sensitive data
  name: Pliant Card Sensitive Data API
  phrasing_intents:
  - id: get-otp-for-pci-widget
    intent: Get an OTP for the PCI card widget
    question: How does a cardholder get sensitive card data through the PCI widget?
  - id: card-pan-and-cvv-pci-vault
    intent: Get a card's PAN and CVV (PCI-DSS)
    question: Can my PCI-DSS certified company fetch a card's PAN and CVV?
  - id: get-card-pin
    intent: Get a card's PIN
    question: What is the PIN of a physical and active card?
  - id: card-pan-tokenized-from-pci-proxy
    intent: Tokenize a card's PAN via PCI Proxy
    question: Can I get a tokenized PAN for a card to use in a non-PCI environment?
  phrasing_ops: 4
  slug: pliant-card-sensitive-data-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to cardholders
  name: Pliant Cardholders API
  phrasing_intents:
  - id: list-cardholders
    intent: List cardholders
    question: Which cardholders have been invited to my organization?
  - id: invite-cardholders
    intent: Invite a cardholder to register
    question: How do I invite someone to register as a cardholder?
  - id: register-cardholders
    intent: Register a cardholder without an app invite
    question: Can I create a cardholder that never uses the Pliant app?
  - id: create-cardholder-subscription
    intent: Subscribe to cardholder callbacks
    question: How do I get notified when cardholders change?
  - id: remove-cardholder-subscription
    intent: Unsubscribe from cardholder callbacks
    question: Can I stop receiving cardholder change notifications?
  - id: get-cardholder-details
    intent: Get a cardholder's details
    question: What are the details of a specific cardholder?
  - id: update-cardholders
    intent: Update a cardholder's details
    question: How do I change a cardholder's name, email or phone number?
  - id: deactivate-cardholder
    intent: Deactivate a cardholder and their cards
    question: How do I deactivate a cardholder and terminate their active cards?
  phrasing_ops: 8
  slug: pliant-cardholders-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to cards
  name: Pliant Cards API
  phrasing_intents:
  - id: get-cards
    intent: List cards
    question: Which cards are issued to a particular cardholder?
  - id: issue-card-with-cardholder
    intent: Issue a card for a cardholder
    question: How do I issue a new credit card for an existing cardholder?
  - id: get-available-cards
    intent: List cards available to issue
    question: What card types can I issue for my organization?
  - id: get-multiple-card-details
    intent: Get details for several cards
    question: Can I fetch the details of multiple cards in one request?
  - id: issue-card-with-cardholder-instant
    intent: Issue a card instantly
    question: Can I issue a card and cardholder together and have it be active right away?
  - id: issue-card-with-cardholder-instant-with-pci
    intent: Issue a card with PCI card data
    question: Can I get the card's PAN and CVV back in a PCI-DSS compliant way?
  - id: update-card-limit
    intent: Change a card's limit
    question: How do I raise or lower a card's spending limit?
  - id: load-cards-batch
    intent: Load money onto a batch of cards
    question: How do I top up several benefit cards at once?
  phrasing_ops: 23
  slug: pliant-cards-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to custom fields
  name: Pliant Custom Fields API
  phrasing_intents:
  - id: get-custom-fields
    intent: List custom fields on transactions
    question: What custom fields have I defined for transactions?
  - id: create-custom-field
    intent: Create a custom field for transactions
    question: How do I add a custom field to transactions?
  - id: update-custom-field
    intent: Update a custom field
    question: How do I deactivate a transaction custom field?
  - id: delete-custom-field
    intent: Delete an unused transaction custom field
    question: Can I delete a custom field used in transactions?
  - id: get-custom-field-options
    intent: List options of a select custom field
    question: What options are defined for a select transaction custom field?
  - id: create-custom-field-option
    intent: Add an option to a select custom field
    question: How do I add a new option to a select transaction custom field?
  - id: update-custom-field-option
    intent: Update a custom field option
    question: How do I deactivate a custom field option?
  - id: delete-custom-field-option
    intent: Delete an unused option on a transaction custom field
    question: Can I delete an option on a custom field that is still in use?
  phrasing_ops: 8
  slug: pliant-custom-fields-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to organizations
  name: Pliant Organizations API
  phrasing_intents:
  - id: list-organizations
    intent: List organizations
    question: Which organizations are registered in Pliant?
  - id: get-organization-details
    intent: Get an organization's details
    question: What are the details of a specific organization?
  phrasing_ops: 2
  slug: pliant-organizations-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to payments
  name: Pliant Payments API
  phrasing_intents:
  - id: get-payments
    intent: List payments
    question: How do I see all payments made by an organization?
  - id: create-payment-subscription
    intent: Subscribe to payment callbacks
    question: How do I get notified when a payment is made?
  - id: remove-payment-subscription
    intent: Unsubscribe from payment callbacks
    question: How do I stop payment notifications?
  - id: get-payments-detail
    intent: Get a payment
    question: What are the details of one payment?
  phrasing_ops: 4
  slug: pliant-payments-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to receipt automatching
  name: Pliant Receipt Automatching API
  phrasing_intents:
  - id: upload-receipt-to-automatcher
    intent: Automatch a receipt to a transaction
    question: How do I attach a scanned receipt to the transaction it came from?
  - id: metadata-receipt-to-automatcher
    intent: Find a transaction from receipt metadata
    question: Can I find which transaction a receipt belongs to without sending the file?
  - id: create-receipt-automatching-subscription
    intent: Subscribe to receipt automatching callbacks
    question: How do I get notified when receipt automatching finishes?
  - id: remove-receipt-automatching-subscription
    intent: Unsubscribe from receipt automatching callbacks
    question: How do I stop receiving automatching notifications?
  - id: get-receipt-automatcher-status
    intent: Check a receipt automatching task
    question: Has my receipt automatching finished yet?
  phrasing_ops: 5
  slug: pliant-receipt-automatching-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to receipts
  name: Pliant Receipts API
  phrasing_intents:
  - id: get-receipts
    intent: List receipts attached to a transaction
    question: Can I see the receipt metadata for one of my transactions?
  - id: upload-receipt
    intent: Upload a receipt to a transaction
    question: How do I attach a receipt image to a transaction?
  - id: create-receipt-subscription
    intent: Subscribe to receipt callbacks
    question: How do I get notified when receipts are added to a transaction?
  - id: remove-receipt-subscription
    intent: Unsubscribe from receipt callbacks
    question: How do I stop receiving receipt callback notifications?
  - id: get-receipt-detail
    intent: Get a receipt's details
    question: What metadata is stored for a receipt?
  - id: delete-receipt
    intent: Delete a receipt
    question: How do I remove a receipt from a transaction?
  - id: receipt-original
    intent: Download a receipt's original file
    question: Can I download the original scanned receipt file?
  - id: receipt-as-pdf
    intent: Download a receipt as a PDF
    question: Can I get a PDF version of a receipt?
  phrasing_ops: 10
  slug: pliant-receipts-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to statements
  name: Pliant Statements API
  phrasing_intents:
  - id: get-statements
    intent: List an organization's statements
    question: Which monthly statements exist for my organization?
  - id: get-statement-csv
    intent: Export a statement as CSV
    question: How do I download a statement as a CSV file?
  - id: create-statement-subscription
    intent: Subscribe to statement CSV download callbacks
    question: How do I get notified when a statement CSV is ready?
  - id: remove-statement-subscription
    intent: Unsubscribe from statement CSV download callbacks
    question: How do I stop getting notified about statement CSVs?
  - id: get-statement-detail
    intent: Get a statement's details
    question: What transactions and payments make up a statement?
  - id: get-statementPDF
    intent: Download a statement as a PDF
    question: How do I download a statement as a PDF?
  phrasing_ops: 6
  slug: pliant-statements-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to test data generation
  name: Pliant Test Data Generator (Sandbox-only) API
  slug: pliant-test-data-generator-sandbox-only-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to transactions
  name: Pliant Transactions API
  phrasing_intents:
  - id: get-transactions
    intent: List transactions for an organization
    question: Which transactions have I not yet synced to my partner system?
  - id: get-transactions-detail-batch
    intent: Get transaction details by ID
    question: Can I fetch the details of several transactions at once by their IDs?
  - id: update-transaction-partner-submission-status-batch
    intent: Mark several transactions as synced
    question: How do I mark a batch of transactions as synced in my partner system?
  - id: create-transaction-subscription
    intent: Subscribe to transaction callbacks
    question: How do I get notified when transactions change?
  - id: remove-transaction-subscription
    intent: Unsubscribe from transaction callbacks
    question: How do I stop receiving transaction change notifications?
  - id: get-transactions-detail
    intent: Get one transaction's details
    question: What category and merchant data does a single transaction have?
  - id: update-transaction-category
    intent: Change a transaction's category
    question: How do I reclassify a transaction?
  - id: update-transaction-comment
    intent: Add or edit a transaction's comment
    question: How do I add a note to a transaction?
  phrasing_ops: 11
  slug: pliant-transactions-api
artifact_total: 32
asyncapis:
- description: ''
  name: Pliant Callbacks Webhooks
  slug: pliant-callbacks-webhooks
common:
- group: other
  href: https://artifacts.apis.io/pliant/capabilities/pliant-capability-edges.yml
  title: Pliant Business Capability Map
  type: CapabilityMap
  url: capabilities/pliant-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/pliant/plans/pliant-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pliant-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pliant/agentic-access/pliant-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pliant-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pliant/rules/pliant-rules.yml
  title: ''
  type: Spectral
  url: rules/pliant-rules.yml
- group: design
  href: https://artifacts.apis.io/pliant/vocabulary/pliant-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pliant-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pliant/errors/pliant-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pliant-problem-types.yml
- group: other
  href: https://artifacts.apis.io/pliant/hosts/pliant-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pliant-hosts.yml
- group: other
  href: https://artifacts.apis.io/pliant/vendors/pliant-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pliant-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.getpliant.com/en-us/press
- group: auth
  href: https://artifacts.apis.io/pliant/security/pliant-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pliant-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.getpliant.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/pliant/well-known/pliant-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pliant-security.txt
- group: agent
  href: https://artifacts.apis.io/pliant/well-known/pliant-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pliant-well-known.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://customer-api.getpliant.com
- group: docs
  title: ''
  type: Documentation
  url: https://customer-api.getpliant.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://customer-api.getpliant.com/reference/list-organizations
- group: start
  title: ''
  type: GettingStarted
  url: https://customer-api.getpliant.com/docs/introduction
- group: company
  title: ''
  type: Website
  url: https://www.getpliant.com/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.getpliant.com/en-us/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getpliant.com/en-us/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.getpliant.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.getpliant.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://www.getpliant.com/en-us/book-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getpliant.com/en-us/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://customer-api.getpliant.com/page/status
- group: operate
  title: ''
  type: Deprecation
  url: https://customer-api.getpliant.com/docs/versioning
- group: operate
  title: ''
  type: ChangeLog
  url: https://customer-api.getpliant.com/changelog
- group: agent
  href: https://artifacts.apis.io/pliant/mcp/pliant-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pliant-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pliant/authentication/pliant-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pliant-authentication.yml
- group: design
  href: https://artifacts.apis.io/pliant/asyncapi/pliant-callbacks-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pliant-callbacks-webhooks.yml
- group: start
  href: https://artifacts.apis.io/pliant/sandbox/pliant-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pliant-sandbox.yml
- group: design
  href: https://artifacts.apis.io/pliant/conventions/pliant-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pliant-conventions.yml
- group: design
  href: https://artifacts.apis.io/pliant/errors/pliant-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pliant-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pliant/lifecycle/pliant-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pliant-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pliant/data-model/pliant-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pliant-data-model.yml
- group: design
  href: https://artifacts.apis.io/pliant/conformance/pliant-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pliant-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pliant/conformance/pliant-conformance.yml
  title: ''
  type: Compliance
  url: conformance/pliant-conformance.yml
- group: design
  href: https://artifacts.apis.io/pliant/components/pliant-components.yml
  title: ''
  type: Components
  url: components/pliant-components.yml
- group: agent
  href: https://artifacts.apis.io/pliant/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/pliant/llms/pliant-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pliant-llms.txt
- group: auth
  href: https://artifacts.apis.io/pliant/security/pliant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pliant-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/pliant/deprecation/pliant-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/pliant-deprecation-policy.yml
created: '2026-07-17'
description: Pliant is a Berlin-based financial technology company offering a business credit card and spend-management platform, plus Cards-as-a-Service (CaaS) and Banking-as-a-Service (BaaS) infrastructure for banks and platforms. Its Pro API lets customers programmatically issue physical, virtual, single-use and specialized cards (travel, fleet, benefits, insurance-claim), apply card controls and advanced limits, retrieve transactions and accounting data, manage receipts, projects, teams and statements, and subscribe to real-time callbacks. Pliant is PCI DSS certified, ISO/IEC 27001:2022 certified and holds an EU e-money license, with customers including BMW, Decathlon, Deutsche Telekom and Commerzbank.
finops:
- has_sources: true
  method: derived
  name: Pliant Finops
  primary_unit: ''
  service_category: ''
  slug: pliant-finops
  template: true
image: https://a.storyblok.com/f/169635/1200x630/92b10eaf7c/pliant-og-image.png
layout: provider
mcp_servers:
- description: 'Pliant publishes an official hosted/remote MCP server for the Pro API (Customer). It exposes direct API access to Pliant Pro API functionality, documentation search, real-time data from the connected '
  name: Pliant MCP Server
  slug: pliant-customer-api
modified: '2026-07-20'
name: Pliant
nav: Providers
network: true
overview: 'Pliant publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account Entries API, Accounting Projects API, Accounting Teams API, and 16 more. Tagged areas include Company, Payments, Corporate Cards, Card Issuing, and Spend Management.


  The Pliant catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Pliant''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, support, signup flow, and 35 more developer resources.'
plans:
- name: Pliant Plans Pricing
  plan_count: 3
  slug: pliant-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Pliant API Rules
  rule_count: 16
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 4
  slug: pliant-rules
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 19.5
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.35
  coverage:
    artifact_dirs: 36
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 63.1
    developer_ergonomics: 56.4
    discoverability: 76.7
    operational_transparency: 48.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 62.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/pliant/pliant-2026-08-17T081307.png
security:
- kind: authentication
  name: Pliant Authentication
  slug: pliant-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Pliant Domain Security
  slug: pliant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pliant Vulnerability Disclosure
  slug: pliant-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: Issue a travel virtual card with controls
  slug: pliant-issue-travel-card
  url: https://artifacts.apis.io/pliant/skills/pliant-issue-travel-card.md
- name: Onboard a cardholder
  slug: pliant-onboard-cardholder
  url: https://artifacts.apis.io/pliant/skills/pliant-onboard-cardholder.md
- name: Reconcile transactions and attach receipts
  slug: pliant-reconcile-transactions
  url: https://artifacts.apis.io/pliant/skills/pliant-reconcile-transactions.md
- name: Subscribe to real-time callbacks
  slug: pliant-subscribe-callbacks
  url: https://artifacts.apis.io/pliant/skills/pliant-subscribe-callbacks.md
slug: pliant
tags:
- Company
- Payments
- Corporate Cards
- Card Issuing
- Spend Management
- Expense Management
- Fintech
- Cards-as-a-Service
- Banking as a Service
- Travel
- Accounting
website: https://www.getpliant.com/en-us
---
