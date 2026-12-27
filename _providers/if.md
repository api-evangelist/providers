---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 0
  name: IF Agentic Access
  operation_count: 94
  slug: if-agentic-access
  summary_line: 94 operations · 43 acting
api_count: 11
apis:
- description: 'Single REST API for the Integrated Finance platform — clients, users, real / virtual / shared-pool accounts, bank transfers, currency exchanges, card issuing and processing, beneficiary verification, '
  name: Integrated Finance API
  slug: integrated-finance-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Account Statements API from IF — 4 operation(s) for account statements.
  name: IF Account Statements API
  phrasing_intents:
  - id: accounts.statement.list
    intent: List an account's statements
    question: What statements exist for a given account?
  - id: transaction-accounts.statements.list
    intent: List a transaction account's statements
    question: How do I pull all the statement lines for a transaction account?
  - id: transaction-accounts.statements.create
    intent: Create a transaction account statement
    question: How do I request a statement for a transaction account?
  - id: transaction-accounts.statements.get
    intent: Get a transaction account statement
    question: Has my transaction account statement finished processing?
  - id: transaction-accounts.statements.file.get
    intent: Download a transaction account statement CSV
    question: Can I download the CSV of a completed transaction account statement?
  phrasing_ops: 5
  slug: if-account-statements-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Accounts API from IF — 3 operation(s) for accounts.
  name: IF Accounts API
  phrasing_intents:
  - id: accounts.list
    intent: List bank accounts
    question: Which bank accounts do I hold?
  - id: accounts.create
    intent: Create a bank account
    question: How do I open a new bank account?
  - id: accounts.get
    intent: Get a bank account
    question: What are the details of one bank account?
  - id: accounts.update
    intent: Update a bank account
    question: How do I change the details of an existing bank account?
  - id: accounts.deposit-information.get
    intent: Get an account's deposit information
    question: Where do I find the deposit details for a bank account?
  phrasing_ops: 5
  slug: if-accounts-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Balance Adjustments API from IF — 1 operation(s) for balance adjustments.
  name: IF Balance Adjustments API
  phrasing_intents:
  - id: accounts.balance-adjustments.create
    intent: Create an account balance adjustment
    question: How do I adjust an account's balance with a workflow?
  phrasing_ops: 1
  slug: if-balance-adjustments-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Beneficiaries API from IF — 2 operation(s) for beneficiaries.
  name: IF Beneficiaries API
  phrasing_intents:
  - id: beneficiaries.list
    intent: List beneficiaries
    question: Which beneficiaries are set up for outgoing transfers?
  - id: beneficiaries.create
    intent: Add a beneficiary
    question: How do I add a new payee for outgoing transfers?
  - id: beneficiaries.get
    intent: Get a beneficiary
    question: How do I look up one beneficiary by ID?
  - id: beneficiaries.update
    intent: Update a beneficiary
    question: How do I change an existing beneficiary?
  phrasing_ops: 4
  slug: if-beneficiaries-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Beneficiary Bank Accounts API from IF — 2 operation(s) for beneficiary bank accounts.
  name: IF Beneficiary Bank Accounts API
  phrasing_intents:
  - id: beneficiaries.bankAccounts.list
    intent: List a beneficiary's bank accounts
    question: Which bank accounts are on file for a beneficiary?
  - id: beneficiaries.bankAccounts.create
    intent: Add a bank account to a beneficiary
    question: How do I add a bank account to a beneficiary?
  - id: beneficiaries.bankAccounts.get
    intent: Get one beneficiary bank account
    question: What account number and bank name are on a specific beneficiary bank account?
  - id: beneficiaries.bankAccounts.update
    intent: Update a beneficiary bank account
    question: Can I change the account number on a beneficiary's bank account?
  phrasing_ops: 4
  slug: if-beneficiary-bank-accounts-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Beneficiary Bank Accounts Metadata API from IF — 1 operation(s) for beneficiary bank accounts metadata.
  name: IF Beneficiary Bank Accounts Metadata API
  phrasing_intents:
  - id: beneficiaries.bankAccounts.requirements.get
    intent: Get beneficiary bank account requirements
    question: What bank account details does a beneficiary need to provide for a transfer?
  phrasing_ops: 1
  slug: if-beneficiary-bank-accounts-metadata-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Beneficiary Verifications API from IF — 1 operation(s) for beneficiary verifications.
  name: IF Beneficiary Verifications API
  phrasing_intents:
  - id: beneficiary-verifications.create
    intent: Verify a beneficiary
    question: How do I verify a beneficiary before sending money?
  phrasing_ops: 1
  slug: if-beneficiary-verifications-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Card Transaction Authentications API from IF — 2 operation(s) for card transaction authentications.
  name: IF Card Transaction Authentications API
  phrasing_intents:
  - id: card-transaction-authentications.list
    intent: List card transaction authentications
    question: Which card transaction authentications have been recorded?
  - id: card-transaction-authentications.get
    intent: Get a card transaction authentication
    question: What details are stored for one card transaction authentication?
  - id: card-transaction-authentications.update
    intent: Update a card transaction authentication
    question: How do I change the workflow of a card transaction authentication?
  phrasing_ops: 3
  slug: if-card-transaction-authentications-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Card Transactions API from IF — 2 operation(s) for card transactions.
  name: IF Card Transactions API
  phrasing_intents:
  - id: card-transactions.list
    intent: List card transactions
    question: What transactions have been made on a card?
  - id: card-transactions.get
    intent: Get a card transaction
    question: How do I look up one card transaction by ID?
  phrasing_ops: 2
  slug: if-card-transactions-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Cards API from IF — 5 operation(s) for cards.
  name: IF Cards API
  phrasing_intents:
  - id: cards.list
    intent: List cards
    question: Which cards have been issued to a user?
  - id: cards.create
    intent: Issue a card
    question: How do I issue a new card for a user?
  - id: cards.linkedAccount.list
    intent: List accounts linked to a card
    question: Which accounts are linked to a card?
  - id: cards.linkedAccount.add
    intent: Link an account to a card
    question: How do I link a bank account to a card?
  - id: cards.linkedAccount.remove
    intent: Unlink an account from a card
    question: How do I unlink a bank account from a card?
  - id: cards.otp.create
    intent: Generate a one-time password for a card
    question: How do I generate a one-time password for a card?
  - id: cards.get
    intent: Get a card
    question: What are the details of a card?
  - id: cards.update
    intent: Update a card
    question: How do I update a card's details?
  phrasing_ops: 8
  slug: if-cards-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Client Relations API from IF — 2 operation(s) for client relations.
  name: IF Client Relations API
  phrasing_intents:
  - id: client-relations.list
    intent: List a client's relations
    question: Which relations are set up for a client?
  - id: client-relations.create
    intent: Create a client relation
    question: How do I add a relation to a client?
  - id: client-relations.get
    intent: Get a client relation
    question: What are the details of one relation on a client?
  - id: client-relations.delete
    intent: Delete a client relation
    question: How do I remove a relation from a client?
  - id: client-relations.update
    intent: Update a client relation
    question: How do I change an existing relation on a client?
  phrasing_ops: 5
  slug: if-client-relations-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Clients API from IF — 2 operation(s) for clients.
  name: IF Clients API
  phrasing_intents:
  - id: clients.list
    intent: List clients
    question: Which clients have a given status?
  - id: clients.create
    intent: Create a client
    question: How do I add a new client to IF?
  - id: clients.get
    intent: Get a client
    question: How do I look up a client by ID?
  - id: clients.update
    intent: Update a client
    question: How do I change a client's details?
  phrasing_ops: 4
  slug: if-clients-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Direct Debit Mandates API from IF — 2 operation(s) for direct debit mandates.
  name: IF Direct Debit Mandates API
  phrasing_intents:
  - id: direct-debit-mandates.list
    intent: List direct debit mandates
    question: Which direct debit mandates have I set up?
  - id: direct-debit-mandates.create
    intent: Create a direct debit mandate
    question: How do I set up a direct debit mandate for a customer?
  - id: direct-debit-mandates.get
    intent: Get a direct debit mandate
    question: What are the details of one direct debit mandate?
  - id: direct-debit-mandates.update
    intent: Update a direct debit mandate
    question: How do I change an existing direct debit mandate?
  phrasing_ops: 4
  slug: if-direct-debit-mandates-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Direct Debit Payments API from IF — 2 operation(s) for direct debit payments.
  name: IF Direct Debit Payments API
  phrasing_intents:
  - id: direct-debit-payments.list
    intent: List direct debit payments
    question: Which direct debit payments have I made?
  - id: direct-debit-payments.get
    intent: Get a direct debit payment
    question: What is the status of one direct debit payment?
  - id: direct-debit-payments.update
    intent: Update a direct debit payment
    question: Can I change the workflow of an existing direct debit payment?
  phrasing_ops: 3
  slug: if-direct-debit-payments-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Exchange Quotes API from IF — 2 operation(s) for exchange quotes.
  name: IF Exchange Quotes API
  phrasing_intents:
  - id: exchanges.quote.create
    intent: Request an exchange quote
    question: How do I get a quote for exchanging one asset for another?
  - id: exchanges.quote.refresh
    intent: Refresh an existing exchange quote
    question: Can I update an exchange quote I already created?
  phrasing_ops: 2
  slug: if-exchange-quotes-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Exchange Transactions API from IF — 2 operation(s) for exchange transactions.
  name: IF Exchange Transactions API
  phrasing_intents:
  - id: exchanges.transaction.list
    intent: List exchange transactions
    question: What exchange transactions have I run?
  - id: exchanges.transaction.create
    intent: Create an exchange transaction
    question: How do I start an exchange transaction?
  - id: exchanges.transaction.get
    intent: Get an exchange transaction
    question: How do I look up one exchange transaction?
  - id: exchanges.transaction.update
    intent: Update an exchange transaction
    question: Can I change the workflow or data of an exchange transaction?
  phrasing_ops: 4
  slug: if-exchange-transactions-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Generic Transactions API from IF — 2 operation(s) for generic transactions.
  name: IF Generic Transactions API
  phrasing_intents:
  - id: generic-transactions.list
    intent: List generic transactions
    question: What generic transactions have I created?
  - id: generic-transactions.create
    intent: Create a generic transaction
    question: How do I create a generic transaction?
  - id: generic-transactions.get
    intent: Get a generic transaction
    question: How do I look up one generic transaction?
  - id: generic-transactions.update
    intent: Update a generic transaction
    question: How do I update an existing generic transaction?
  phrasing_ops: 4
  slug: if-generic-transactions-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Incoming Transfers API from IF — 2 operation(s) for incoming transfers.
  name: IF Incoming Transfers API
  phrasing_intents:
  - id: incoming-transfers.list
    intent: List incoming transfers
    question: Which incoming transfers have been received?
  - id: incoming-transfers.get
    intent: Get an incoming transfer
    question: How do I look up one incoming transfer?
  - id: incoming-transfers.update
    intent: Update an incoming transfer
    question: Can I change the workflow of an incoming transfer?
  phrasing_ops: 3
  slug: if-incoming-transfers-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Incoming Transfers - Compliance API from IF — 1 operation(s) for incoming transfers - compliance.
  name: IF Incoming Transfers - Compliance API
  phrasing_intents:
  - id: incoming-transfers.compliance-check.get
    intent: Get an incoming transfer's compliance check
    question: Has the compliance check passed for an incoming transfer?
  - id: incoming-transfers.compliance-check.update
    intent: Update an incoming transfer's compliance check
    question: Can I update the compliance check on an incoming transfer?
  phrasing_ops: 2
  slug: if-incoming-transfers-compliance-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Open Banking Consents API from IF — 2 operation(s) for open banking consents.
  name: IF Open Banking Consents API
  phrasing_intents:
  - id: open-banking-consent.list
    intent: List open banking consents
    question: Which open banking consents exist for a country code?
  - id: open-banking-consent.get
    intent: Get an open banking consent
    question: What are the details of one open banking consent?
  - id: open-banking-consent.update
    intent: Update an open banking consent
    question: How do I change the workflow of an open banking consent?
  phrasing_ops: 3
  slug: if-open-banking-consents-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Outgoing Transfers API from IF — 2 operation(s) for outgoing transfers.
  name: IF Outgoing Transfers API
  phrasing_intents:
  - id: outgoing-transfers.list
    intent: List outgoing transfers
    question: Which outgoing transfers have I sent?
  - id: outgoing-transfers.create
    intent: Send an outgoing transfer
    question: How do I send money out of my account?
  - id: outgoing-transfers.get
    intent: Get an outgoing transfer
    question: What is the status of one outgoing transfer?
  - id: outgoing-transfers.update
    intent: Update an outgoing transfer
    question: Can I change the workflow or metadata of an outgoing transfer?
  phrasing_ops: 4
  slug: if-outgoing-transfers-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Outgoing Transfers - Compliance API from IF — 1 operation(s) for outgoing transfers - compliance.
  name: IF Outgoing Transfers - Compliance API
  phrasing_intents:
  - id: outgoing-transfers.compliance-check.get
    intent: Get an outgoing transfer's compliance check
    question: Is a particular outgoing transfer compliant?
  - id: outgoing-transfers.compliance-check.update
    intent: Update an outgoing transfer's compliance check
    question: Can I change the compliance check result on an outgoing transfer?
  phrasing_ops: 2
  slug: if-outgoing-transfers-compliance-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Outgoing Transfers Metadata API from IF — 2 operation(s) for outgoing transfers metadata.
  name: IF Outgoing Transfers Metadata API
  phrasing_intents:
  - id: outgoing-transfers.date-metadata.get
    intent: Get outgoing transfer date metadata
    question: When are outgoing transfers scheduled for a given scope and scheme?
  - id: outgoing-transfers.date-metadata.get_1
    intent: Get outgoing transfer date metadata
    question: When will a transfer scheduled for a particular scope and scheme go out?
  phrasing_ops: 2
  slug: if-outgoing-transfers-metadata-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Provisioned Account Credits API from IF — 2 operation(s) for provisioned account credits.
  name: IF Provisioned Account Credits API
  phrasing_intents:
  - id: provisioned-account-credit.list
    intent: List provisioned account credits
    question: Which provisioned account credits have been issued?
  - id: provisioned-account-credit.create
    intent: Create a provisioned account credit
    question: How do I provision a credit for a connected account?
  - id: provisioned-account-credit.get
    intent: Get a provisioned account credit
    question: What are the details of one provisioned credit?
  phrasing_ops: 3
  slug: if-provisioned-account-credits-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Transaction Accounts API from IF — 2 operation(s) for transaction accounts.
  name: IF Transaction Accounts API
  phrasing_intents:
  - id: transaction-accounts.list
    intent: List transaction accounts
    question: Which bank accounts are connected to my IF client?
  - id: transaction-accounts.create
    intent: Create a transaction account
    question: How do I connect a bank account as a transaction account?
  - id: transaction-accounts.get
    intent: Get a transaction account
    question: What status and balance does a specific transaction account have?
  - id: transaction-accounts.update
    intent: Update a transaction account
    question: Can I change the details of an existing transaction account?
  phrasing_ops: 4
  slug: if-transaction-accounts-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The User & Client Relations API from IF — 2 operation(s) for user & client relations.
  name: IF User & Client Relations API
  phrasing_intents:
  - id: user-client-relations.list
    intent: List a user's client relations
    question: Which clients are linked to a user?
  - id: user-client-relations.create
    intent: Link a client to a user
    question: How do I connect a client to a user?
  - id: user-client-relations.get
    intent: Get a user client relation
    question: What are the details of one client relation?
  - id: user-client-relations.update
    intent: Update a user client relation
    question: Can I change the workflow on an existing client relation?
  phrasing_ops: 4
  slug: if-user-client-relations-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The User Invitations API from IF — 2 operation(s) for user invitations.
  name: IF User Invitations API
  phrasing_intents:
  - id: users.list_1
    intent: List a user's invitations
    question: Which invitations have been sent to a user?
  - id: user-invitations.get
    intent: Get a user invitation
    question: What are the details of one invitation sent to a user?
  - id: user-invitations.update
    intent: Update a user invitation
    question: Can I change the workflow of an invitation already sent?
  phrasing_ops: 3
  slug: if-user-invitations-api
- baseURL: https://api.integrated.finance
  baseurl_source: declared
  description: The Users API from IF — 2 operation(s) for users.
  name: IF Users API
  phrasing_intents:
  - id: users.list
    intent: List users in a category
    question: How do I list users who belong to a particular category?
  - id: users.create
    intent: Create a user
    question: How do I create a new user with a workflow and connection?
  - id: users.get
    intent: Get a user
    question: How do I look up one user by ID?
  - id: users.update
    intent: Update a user
    question: How do I update an existing user's data?
  phrasing_ops: 4
  slug: if-users-api
artifact_total: 128
asyncapis:
- description: ''
  name: If Webhooks
  slug: if-webhooks
common:
- group: other
  href: https://artifacts.apis.io/if/capabilities/if-capability-edges.yml
  title: IF Business Capability Map
  type: CapabilityMap
  url: capabilities/if-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/if/agentic-access/if-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/if-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/if/rules/if-rules.yml
  title: ''
  type: Spectral
  url: rules/if-rules.yml
- group: design
  href: https://artifacts.apis.io/if/json-ld/if-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/if-context.jsonld
- group: design
  href: https://artifacts.apis.io/if/vocabulary/if-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/if-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/if/data-model/if-data-model.yml
  title: ''
  type: DataModel
  url: data-model/if-data-model.yml
- group: design
  href: https://artifacts.apis.io/if/errors/if-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/if-problem-types.yml
- group: other
  href: https://artifacts.apis.io/if/hosts/if-hosts.yml
  title: ''
  type: Hosts
  url: hosts/if-hosts.yml
- group: other
  href: https://artifacts.apis.io/if/vendors/if-vendors.yml
  title: ''
  type: Vendors
  url: vendors/if-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://integrated.finance/press
- group: company
  title: ''
  type: Website
  url: https://integrated.finance
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.integrated.finance
- group: docs
  title: ''
  type: Documentation
  url: https://developer.integrated.finance/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.integrated.finance/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.integrated.finance/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://integrated.finance/support
- group: company
  title: ''
  type: Blog
  url: https://integrated.finance/insights
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/integrated-finance
- group: operate
  title: ''
  type: StatusPage
  url: https://integratedfinance.statuspage.io
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.integrated.finance/docs/changes-to-the-api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://integrated.finance/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://integrated.finance/terms-and-conditions
- group: auth
  title: ''
  type: Compliance
  url: https://integrated.finance/security-policy
- group: agent
  href: https://artifacts.apis.io/if/llms/if-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/if-llms.txt
- group: agent
  href: https://artifacts.apis.io/if/well-known/if-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/if-well-known.yml
- group: auth
  href: https://artifacts.apis.io/if/authentication/if-authentication.yml
  title: ''
  type: Authentication
  url: authentication/if-authentication.yml
- group: auth
  href: https://artifacts.apis.io/if/scopes/if-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/if-scopes.yml
- group: design
  href: https://artifacts.apis.io/if/conventions/if-conventions.yml
  title: ''
  type: Conventions
  url: conventions/if-conventions.yml
- group: design
  href: https://artifacts.apis.io/if/conventions/if-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/if-conventions.yml
- group: operate
  href: https://artifacts.apis.io/if/changelog/if-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/if-changelog.yml
- group: design
  href: https://artifacts.apis.io/if/lifecycle/if-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/if-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/if/conformance/if-conformance.yml
  title: ''
  type: Conformance
  url: conformance/if-conformance.yml
- group: start
  href: https://artifacts.apis.io/if/sandbox/if-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/if-sandbox.yml
- group: design
  href: https://artifacts.apis.io/if/asyncapi/if-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/if-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/if/mcp/if-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/if-mcp.yml
- group: auth
  href: https://artifacts.apis.io/if/security/if-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/if-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/if/terms/if-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/if-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/if/privacy/if-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/if-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/if/deprecation/if-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/if-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/if/compliance/if-compliance.yml
  title: ''
  type: Attestations
  url: compliance/if-compliance.yml
- group: other
  href: https://artifacts.apis.io/if/eligibility/if-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/if-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/if/ai-preferences/if-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/if-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/if/data-license/if-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/if-data-license.yml
created: '2026-07-17'
description: Integrated Finance (IF) is a modular fintech infrastructure platform — a "financial operating system" — that lets companies build banking, card, and payment experiences for their users without becoming a bank. Its orchestration layers (IF API interface, IF CORE workflow, IF CONNECT integration) sit on top of multiple banking, card-issuing, FX, and compliance providers and expose a single REST API covering clients and users, real / virtual / shared-pool accounts, incoming and outgoing bank transfers, currency exchanges, card issuing and processing (including 3DS and PIN management), beneficiary verification, generic transactions, and open-banking consents. Authentication is OAuth 2.0 on Keycloak (JWT client assertion, client_credentials); the API supports idempotency on all POST endpoints, Ed25519-signed webhooks with automatic retry, and a full sandbox environment for testing.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/if.png
json_schemas:
- name: AccountAdjustmentCreateRequest
  property_count: 4
  slug: if-account-adjustment-create-request
- name: AccountAdjustmentCreateResponse
  property_count: 4
  slug: if-account-adjustment-create-response
- name: AccountCreateRequest
  property_count: 4
  slug: if-account-create-request
- name: AccountDepositInformationResponse
  property_count: 4
  slug: if-account-deposit-information-response
- name: AccountOpenBankingConsentUpdateRequest
  property_count: 4
  slug: if-account-open-banking-consent-update-request
- name: AccountOpenBankingConsentUpdateResponse
  property_count: 4
  slug: if-account-open-banking-consent-update-response
- name: AccountStatementsListRequest
  property_count: 4
  slug: if-account-statements-list-request
- name: AccountStatementsListResponse
  property_count: 4
  slug: if-account-statements-list-response
- name: BeneficiaryBankAccountMetadataResponse
  property_count: 4
  slug: if-beneficiary-bank-account-metadata-response
- name: BeneficiaryBankAccountUpdateRequest
  property_count: 4
  slug: if-beneficiary-bank-account-update-request
- name: BeneficiaryBankAccountUpdateResponse
  property_count: 4
  slug: if-beneficiary-bank-account-update-response
- name: BeneficiaryCreateRequest
  property_count: 4
  slug: if-beneficiary-create-request
- name: BeneficiaryCreateResponse
  property_count: 4
  slug: if-beneficiary-create-response
- name: BeneficiaryGetResponse
  property_count: 4
  slug: if-beneficiary-get-response
- name: BeneficiaryListResponse
  property_count: 4
  slug: if-beneficiary-list-response
- name: BeneficiaryUpdateRequest
  property_count: 4
  slug: if-beneficiary-update-request
- name: BeneficiaryVerificationRequest
  property_count: 4
  slug: if-beneficiary-verification-request
- name: BeneficiaryVerificationResponse
  property_count: 4
  slug: if-beneficiary-verification-response
- name: CardAccountCreateRequest
  property_count: 4
  slug: if-card-account-create-request
- name: CardAccountCreateResponse
  property_count: 4
  slug: if-card-account-create-response
- name: CardAccountDeleteResponse
  property_count: 4
  slug: if-card-account-delete-response
- name: CardAccountListResponse
  property_count: 4
  slug: if-card-account-list-response
- name: CardOTPCreateRequest
  property_count: 4
  slug: if-card-otpcreate-request
- name: CardOTPCreateResponse
  property_count: 4
  slug: if-card-otpcreate-response
- name: CardTransactionAuthenticationGetResponse
  property_count: 4
  slug: if-card-transaction-authentication-get-response
- name: CardTransactionAuthenticationListResponse
  property_count: 4
  slug: if-card-transaction-authentication-list-response
- name: CardTransactionAuthenticationUpdateRequest
  property_count: 4
  slug: if-card-transaction-authentication-update-request
- name: CardTransactionAuthenticationUpdateResponse
  property_count: 4
  slug: if-card-transaction-authentication-update-response
- name: CardTransactionGetResponse
  property_count: 4
  slug: if-card-transaction-get-response
- name: CardTransactionListResponse
  property_count: 4
  slug: if-card-transaction-list-response
- name: ClientCreateRequest
  property_count: 4
  slug: if-client-create-request
- name: ClientCreateResponse
  property_count: 4
  slug: if-client-create-response
- name: ClientGetResponse
  property_count: 4
  slug: if-client-get-response
- name: ClientListResponse
  property_count: 4
  slug: if-client-list-response
- name: ClientRelationCreateRequest
  property_count: 4
  slug: if-client-relation-create-request
- name: ClientRelationCreateResponse
  property_count: 4
  slug: if-client-relation-create-response
- name: ClientRelationDeleteResponse
  property_count: 4
  slug: if-client-relation-delete-response
- name: ClientRelationListResponse
  property_count: 4
  slug: if-client-relation-list-response
- name: ClientRelationUpdateRequest
  property_count: 4
  slug: if-client-relation-update-request
- name: ClientRelationUpdateResponse
  property_count: 4
  slug: if-client-relation-update-response
- name: ClientUpdateRequest
  property_count: 4
  slug: if-client-update-request
- name: ClientUpdateResponse
  property_count: 4
  slug: if-client-update-response
- name: ComplianceCheckUpdateResponse
  property_count: 4
  slug: if-compliance-check-update-response
- name: DirectDebitMandateUpdateRequestBody
  property_count: 4
  slug: if-direct-debit-mandate-update-request-body
- name: DirectDebitPaymentGetResponse
  property_count: 4
  slug: if-direct-debit-payment-get-response
- name: DirectDebitPaymentListResponse
  property_count: 4
  slug: if-direct-debit-payment-list-response
- name: DirectDebitPaymentUpdateRequestBody
  property_count: 4
  slug: if-direct-debit-payment-update-request-body
- name: DirectDebitPaymentUpdateResponse
  property_count: 4
  slug: if-direct-debit-payment-update-response
- name: ExchangeCreateRequest
  property_count: 4
  slug: if-exchange-create-request
- name: ExchangeCreateResponse
  property_count: 4
  slug: if-exchange-create-response
- name: ExchangeListResponse
  property_count: 4
  slug: if-exchange-list-response
- name: ExchangeUpdateRequest
  property_count: 4
  slug: if-exchange-update-request
- name: ExchangeUpdateResponse
  property_count: 4
  slug: if-exchange-update-response
- name: GenericTransactionCreateRequest
  property_count: 4
  slug: if-generic-transaction-create-request
- name: GenericTransactionCreateResponse
  property_count: 4
  slug: if-generic-transaction-create-response
- name: GenericTransactionGetResponse
  property_count: 4
  slug: if-generic-transaction-get-response
- name: GenericTransactionListResponse
  property_count: 4
  slug: if-generic-transaction-list-response
- name: GenericTransactionUpdateRequest
  property_count: 4
  slug: if-generic-transaction-update-request
- name: GenericTransactionUpdateResponse
  property_count: 4
  slug: if-generic-transaction-update-response
- name: IncomingTransferUpdateResponse
  property_count: 4
  slug: if-incoming-transfer-update-response
- name: OpenBankingConsentListResponse
  property_count: 4
  slug: if-open-banking-consent-list-response
- name: OutgoingTransferCreateRequest
  property_count: 4
  slug: if-outgoing-transfer-create-request
- name: OutgoingTransferCreateResponse
  property_count: 4
  slug: if-outgoing-transfer-create-response
- name: OutgoingTransferDateMetadataResponse
  property_count: 4
  slug: if-outgoing-transfer-date-metadata-response
- name: OutgoingTransferGetResponse
  property_count: 4
  slug: if-outgoing-transfer-get-response
- name: OutgoingTransferListResponse
  property_count: 4
  slug: if-outgoing-transfer-list-response
- name: OutgoingTransferUpdateRequest
  property_count: 4
  slug: if-outgoing-transfer-update-request
- name: OutgoingTransferUpdateResponse
  property_count: 4
  slug: if-outgoing-transfer-update-response
- name: ProvisionedAccountCreditCreateRequest
  property_count: 4
  slug: if-provisioned-account-credit-create-request
- name: ProvisionedAccountCreditCreateResponse
  property_count: 4
  slug: if-provisioned-account-credit-create-response
- name: ProvisionedAccountCreditGetResponse
  property_count: 4
  slug: if-provisioned-account-credit-get-response
- name: ProvisionedAccountCreditListResponse
  property_count: 4
  slug: if-provisioned-account-credit-list-response
- name: QuoteRefreshRequest
  property_count: 4
  slug: if-quote-refresh-request
- name: TransactionAccountCreateRequest
  property_count: 4
  slug: if-transaction-account-create-request
- name: TransactionAccountCreateResponse
  property_count: 4
  slug: if-transaction-account-create-response
- name: TransactionAccountStatementListResponse
  property_count: 4
  slug: if-transaction-account-statement-list-response
- name: TransactionAccountStatementRequest
  property_count: 4
  slug: if-transaction-account-statement-request
- name: TransactionAccountStatementResponse
  property_count: 4
  slug: if-transaction-account-statement-response
- name: TransactionAccountUpdateRequest
  property_count: 4
  slug: if-transaction-account-update-request
- name: UserClientRelationCreatePlatformRequest
  property_count: 4
  slug: if-user-client-relation-create-platform-request
- name: UserClientRelationCreatePlatformResponse
  property_count: 4
  slug: if-user-client-relation-create-platform-response
- name: UserClientRelationUpdatePlatformRequest
  property_count: 4
  slug: if-user-client-relation-update-platform-request
- name: UserCreateRequest
  property_count: 4
  slug: if-user-create-request
- name: UserCreateResponse
  property_count: 4
  slug: if-user-create-response
- name: UserGetResponse
  property_count: 4
  slug: if-user-get-response
- name: UserInvitationGetResponse
  property_count: 4
  slug: if-user-invitation-get-response
- name: UserInvitationListResponse
  property_count: 4
  slug: if-user-invitation-list-response
- name: UserInvitationUpdatePlatformRequest
  property_count: 4
  slug: if-user-invitation-update-platform-request
- name: UserInvitationUpdatePlatformResponse
  property_count: 4
  slug: if-user-invitation-update-platform-response
- name: UserListPlatformResponse
  property_count: 4
  slug: if-user-list-platform-response
- name: UserUpdateRequest
  property_count: 4
  slug: if-user-update-request
- name: UserUpdateResponse
  property_count: 4
  slug: if-user-update-response
jsonld:
- class_count: 120
  name: If Context
  property_count: 142
  slug: if-context
layout: provider
modified: '2026-07-19'
name: IF
nav: Providers
network: true
overview: 'IF publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Account Statements API, Accounts API, Balance Adjustments API, and 26 more. Tagged areas include Company, Financial Services, Embedded Finance, Banking as a Service, and Payments.


  The IF catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  IF''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, changelog, and 36 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: IF API Rules
  rule_count: 11
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 0
  slug: if-rules
scopes:
- name: IF Scopes
  scope_count: 11
  slug: if-scopes
  summary_line: 11 scopes · clientCredentials
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.72
      facet: regulatory
      mean: 19.5
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.34
  coverage:
    artifact_dirs: 39
    catalog_earned: 65.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 33.3
    contract_quality: 65.6
    developer_ergonomics: 62.8
    discoverability: 80.4
    operational_transparency: 52.4
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 28
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/if/if-2026-07-25T222048.png
security:
- kind: authentication
  name: IF Authentication
  slug: if-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: IF Domain Security
  slug: if-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: if
tags:
- Company
- Financial Services
- Embedded Finance
- Banking as a Service
- Payments
- Cards
- Foreign Exchange
- Compliance
- Open Banking
website: https://integrated.finance
---
