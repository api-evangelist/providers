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
  - rate-limits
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
    auth_clarity: served
    cli: na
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 49.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: Moneyhub Agentic Access
  operation_count: 77
  slug: moneyhub-agentic-access
  summary_line: 77 operations · 36 acting
api_count: 1
apis:
- description: Moneyhub's Open Banking Payments API initiates account-to-account payments (Payment Initiation Service) over the UK Faster Payments rails as a cheaper, near-instant alternative to cards, direct debits
  name: Moneyhub Open Banking Payments API
  slug: moneyhub-open-banking-payments-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The accounts API from Moneyhub — 6 operation(s) for accounts.
  name: Moneyhub Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List a user's accounts with full data
    question: What bank, card and investment accounts does a user have connected, with their transaction data?
  - id: postAccounts
    intent: Add a manual account for a user
    question: How do I add a manually tracked account, like a property or pension, for a user?
  - id: getAccountsList
    intent: List accounts without extra data
    question: Is there a lighter call that lists a user's accounts without the additional data?
  - id: getAccountsByAccountId
    intent: Get one account
    question: What are the details and current balance of a single account?
  - id: patchAccountsByAccountId
    intent: Rename or edit an account
    question: How do I rename an account or change its provider name?
  - id: deleteAccountsByAccountId
    intent: Delete a manually created account
    question: Can I delete an account I added manually?
  - id: getAccountsByAccountIdBalances
    intent: Get an account's balance history
    question: How has an account's balance changed over time?
  - id: postAccountsByAccountIdBalances
    intent: Record a new account balance
    question: How do I update the value of a manual account on a given date?
  phrasing_ops: 10
  slug: moneyhub-accounts-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The affordability API from Moneyhub — 5 operation(s) for affordability.
  name: Moneyhub Affordability API
  phrasing_intents:
  - id: getAffordability
    intent: List affordability reports
    question: Which affordability calculations exist for a user?
  - id: postAffordability
    intent: Run an affordability calculation
    question: How do I check whether a user can afford a commitment based on their data?
  - id: getAffordabilityConfidence
    intent: Get affordability confidence
    question: How confident is the affordability result given the user's connected accounts and data?
  - id: getAffordabilityByReportId
    intent: Get an affordability report
    question: Can I fetch the result of an affordability calculation I already ran?
  - id: getAffordabilityIncome
    intent: List affordability income reports
    question: Which income-only affordability reports exist for a user?
  - id: postAffordabilityIncome
    intent: Run an income calculation
    question: How do I verify a user's income from their transactions?
  - id: getAffordabilityIncomeByReportId
    intent: Get an income calculation report
    question: Can I fetch the result of an income calculation I already requested?
  phrasing_ops: 7
  slug: moneyhub-affordability-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The beneficiaries API from Moneyhub — 2 operation(s) for beneficiaries.
  name: Moneyhub Beneficiaries API
  phrasing_intents:
  - id: getBeneficiaries
    intent: List payees a user has set up
    question: Who has a user saved as beneficiaries at their bank?
  - id: getBeneficiariesByBeneficiaryId
    intent: Get one beneficiary
    question: What details are held for a single beneficiary?
  phrasing_ops: 2
  slug: moneyhub-beneficiaries-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The categories API from Moneyhub — 3 operation(s) for categories.
  name: Moneyhub Categories API
  phrasing_intents:
  - id: getCategories
    intent: List spending categories
    question: Which categories can transactions be assigned to?
  - id: postCategories
    intent: Create a custom category
    question: How do I add my own transaction category?
  - id: getCategoriesByCategoryId
    intent: Get one category
    question: What is a specific category's name and group?
  - id: getCategoryGroups
    intent: List category groups
    question: What groups are categories organised into?
  phrasing_ops: 4
  slug: moneyhub-categories-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The categorise transactions API from Moneyhub — 1 operation(s) for categorise transactions.
  name: Moneyhub categorise transactions API
  phrasing_intents:
  - id: postCategoriseTransactions
    intent: Categorise a batch of transactions
    question: Can I categorise transactions from my own data without storing them?
  phrasing_ops: 1
  slug: moneyhub-categorise-transactions-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  conformant_ops: 0
  description: The counterparties API from Moneyhub — 2 operation(s) for counterparties.
  name: Moneyhub Counterparties API
  phrasing_intents:
  - id: getAccountsByAccountIdCounterparties
    intent: List an account's counterparties (deprecated)
    question: Who does a specific account pay or receive money from?
  - id: getGlobalCounterparties
    intent: List global counterparties
    question: What well-known merchants and companies are recognised as counterparties?
  phrasing_ops: 2
  slug: moneyhub-counterparties-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The holdings API from Moneyhub — 3 operation(s) for holdings.
  name: Moneyhub Holdings API
  phrasing_intents:
  - id: getAccountsByAccountIdHoldings
    intent: List an investment account's holdings
    question: What investments are held in an account?
  - id: getAccountsByAccountIdHoldingsByHoldingId
    intent: Get one holding with ISIN matches
    question: Can I look up a single holding and its matched ISIN codes?
  - id: getAccountsByAccountIdHoldingsWithMatches
    intent: List holdings with matched ISINs
    question: Which ISIN codes match each holding in an account?
  phrasing_ops: 3
  slug: moneyhub-holdings-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The notification thresholds API from Moneyhub — 2 operation(s) for notification thresholds.
  name: Moneyhub notification thresholds API
  phrasing_intents:
  - id: getAccountsByAccountIdNotificationThresholds
    intent: List an account's balance alerts
    question: Which balance alerts are set on an account?
  - id: postAccountsByAccountIdNotificationThresholds
    intent: Add a balance alert to an account
    question: How do I get alerted when an account balance crosses a value?
  - id: patchAccountsByAccountIdNotificationThresholdsByThresholdId
    intent: Change a balance alert
    question: Can I change the value of an existing alert threshold?
  - id: deleteAccountsByAccountIdNotificationThresholdsByThresholdId
    intent: Remove a balance alert
    question: How do I delete a notification threshold I no longer need?
  phrasing_ops: 4
  slug: moneyhub-notification-thresholds-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The projects API from Moneyhub — 2 operation(s) for projects.
  name: Moneyhub Projects API
  phrasing_intents:
  - id: getProjects
    intent: List a user's projects
    question: Which projects has a user set up to group transactions?
  - id: postProjects
    intent: Create a project
    question: How do I create a project to track spending, like a renovation?
  - id: getProjectsByProjectId
    intent: Get one project
    question: What are the details of a specific project?
  - id: patchProjectsByProjectId
    intent: Update or archive a project
    question: Can I archive a project instead of deleting it?
  - id: deleteProjectsByProjectId
    intent: Delete a project
    question: How do I delete a project I created?
  phrasing_ops: 5
  slug: moneyhub-projects-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The regular transactions API from Moneyhub — 2 operation(s) for regular transactions.
  name: Moneyhub regular transactions API
  phrasing_intents:
  - id: getRegularTransactions
    intent: List regular transactions
    question: Which recurring bills and incomes have been detected for a user?
  - id: postRegularTransactionsByAccountIdDetect
    intent: Detect regular transactions on an account
    question: How do I trigger detection of recurring payments on an account?
  phrasing_ops: 2
  slug: moneyhub-regular-transactions-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The rental records API from Moneyhub — 2 operation(s) for rental records.
  name: Moneyhub rental records API
  phrasing_intents:
  - id: getRentalRecords
    intent: Get the user's rental record
    question: Does a user already have a rental recognition record?
  - id: postRentalRecords
    intent: Create a rental recognition record
    question: How do I register a tenant's rent payments for recognition?
  - id: deleteRentalRecordsByRentalId
    intent: Delete a rental record
    question: How do I remove a user's rental recognition record?
  phrasing_ops: 3
  slug: moneyhub-rental-records-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The savings goals API from Moneyhub — 2 operation(s) for savings goals.
  name: Moneyhub savings goals API
  phrasing_intents:
  - id: getSavingsGoals
    intent: List savings goals
    question: What savings goals has a user set?
  - id: postSavingsGoals
    intent: Create a savings goal
    question: How do I set a target to save for, tied to certain accounts?
  - id: getSavingsGoalsByGoalId
    intent: Get one savings goal
    question: How close is a user to a specific savings goal?
  - id: patchSavingsGoalsByGoalId
    intent: Update a savings goal
    question: Can I change the target amount or date of a savings goal?
  - id: deleteSavingsGoalsByGoalId
    intent: Delete a savings goal
    question: How do I remove a savings goal I've abandoned?
  phrasing_ops: 5
  slug: moneyhub-savings-goals-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The spending analysis API from Moneyhub — 1 operation(s) for spending analysis.
  name: Moneyhub spending analysis API
  phrasing_intents:
  - id: postSpendingAnalysis
    intent: Analyse spending by category
    question: How much did a user spend in each category over a period?
  phrasing_ops: 1
  slug: moneyhub-spending-analysis-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The spending goals API from Moneyhub — 2 operation(s) for spending goals.
  name: Moneyhub spending goals API
  phrasing_intents:
  - id: getSpendingGoals
    intent: List spending goals
    question: Which spending budgets has a user set?
  - id: postSpendingGoals
    intent: Set a spending budget for a category
    question: How do I cap spending in a category each month?
  - id: getSpendingGoalsByGoalId
    intent: Get one spending goal
    question: How much of a category budget has been used?
  - id: patchSpendingGoalsByGoalId
    intent: Change a spending budget
    question: Can I change the amount of an existing spending budget?
  - id: deleteSpendingGoalsByGoalId
    intent: Delete a spending goal
    question: How do I remove a spending budget?
  phrasing_ops: 5
  slug: moneyhub-spending-goals-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The standard-financial-statements API from Moneyhub — 2 operation(s) for standard-financial-statements.
  name: Moneyhub Standard Financial Statements API
  phrasing_intents:
  - id: getStandardFinancialStatementsByReportId
    intent: Get a standard financial statement
    question: Can I fetch a standard financial statement I already generated?
  - id: getStandardFinancialStatements
    intent: List standard financial statements
    question: Which standard financial statements exist for a user?
  - id: postStandardFinancialStatements
    intent: Generate a standard financial statement
    question: How do I produce a standard financial statement of a user's income and outgoings?
  phrasing_ops: 3
  slug: moneyhub-standard-financial-statements-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The standing orders API from Moneyhub — 1 operation(s) for standing orders.
  name: Moneyhub standing orders API
  phrasing_intents:
  - id: getAccountsByAccountIdStandingOrders
    intent: List an account's standing orders
    question: Which standing orders are set up on a bank account?
  phrasing_ops: 1
  slug: moneyhub-standing-orders-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The statements API from Moneyhub — 1 operation(s) for statements.
  name: Moneyhub Statements API
  phrasing_intents:
  - id: getAccountsByAccountIdStatements
    intent: List an account's statements
    question: Where can I get the statements for a bank or card account?
  phrasing_ops: 1
  slug: moneyhub-statements-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The sync API from Moneyhub — 1 operation(s) for sync.
  name: Moneyhub Sync API
  phrasing_intents:
  - id: postSyncByConnectionId
    intent: Refresh a bank connection
    question: How do I pull the latest data from a user's bank connection?
  phrasing_ops: 1
  slug: moneyhub-sync-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The tax API from Moneyhub — 1 operation(s) for tax.
  name: Moneyhub Tax API
  phrasing_intents:
  - id: getTax
    intent: Gather rental income data for SA105
    question: Which transactions help answer the SA105 property section of a Self Assessment?
  phrasing_ops: 1
  slug: moneyhub-tax-api
- baseURL: https://api.moneyhub.co.uk/v2.0
  baseurl_source: declared
  description: The transactions API from Moneyhub — 9 operation(s) for transactions.
  name: Moneyhub Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: Search enriched transactions
    question: Which of a user's transactions are categorised, between two dates?
  - id: postTransactions
    intent: Add a transaction manually
    question: How do I add a transaction to a manual account?
  - id: getTransactionsUnenriched
    intent: List raw transactions without enrichment
    question: Can I get transactions without the categorisation and enrichment data?
  - id: getTransactionsByTransactionId
    intent: Get one enriched transaction
    question: What category and counterparty were assigned to one transaction?
  - id: patchTransactionsByTransactionId
    intent: Recategorise or edit a transaction
    question: Can I change the category of a transaction?
  - id: deleteTransactionsByTransactionId
    intent: Delete a transaction
    question: How do I delete a transaction?
  - id: getTransactionsUnenrichedByTransactionId
    intent: Get one raw transaction
    question: Can I see a single transaction exactly as the bank sent it, without enrichment?
  - id: postTransactionsCollection
    intent: Add many transactions at once
    question: How many transactions can I add in one bulk request?
  phrasing_ops: 16
  slug: moneyhub-transactions-api
artifact_total: 88
asyncapis:
- description: ''
  name: Moneyhub Webhooks
  slug: moneyhub-webhooks
collections:
- collection_type: postman
  name: Moneyhub Data API
  slug: postman-moneyhub-data-api-swagger
- collection_type: open
  name: Moneyhub Data API
  slug: open-moneyhub-data-api-swagger
common:
- group: operate
  href: https://artifacts.apis.io/moneyhub/rate-limits/moneyhub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moneyhub-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/moneyhub/rules/moneyhub-rules.yml
  title: ''
  type: Spectral
  url: rules/moneyhub-rules.yml
- group: design
  href: https://artifacts.apis.io/moneyhub/json-ld/moneyhub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/moneyhub-context.jsonld
- group: design
  href: https://artifacts.apis.io/moneyhub/vocabulary/moneyhub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/moneyhub-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/moneyhub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/moneyhub/hosts/moneyhub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moneyhub-hosts.yml
- group: other
  href: https://artifacts.apis.io/moneyhub/vendors/moneyhub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moneyhub-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://moneyhub.com/articles/price-and-value-in-the-era-of-consumer-duty/
- group: company
  title: ''
  type: Blog
  url: https://moneyhub.com/articles/
- group: company
  title: ''
  type: BlogRSS
  url: https://moneyhub.com/articles/feed/
- group: other
  href: https://artifacts.apis.io/moneyhub/capabilities/moneyhub-capability-edges.yml
  title: Moneyhub Business Capability Map
  type: CapabilityMap
  url: capabilities/moneyhub-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/moneyhub/overview
- group: agent
  href: https://artifacts.apis.io/moneyhub/agentic-access/moneyhub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moneyhub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/moneyhub/security/moneyhub-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/moneyhub-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://moneyhub.com/policies/security-and-trust-at-moneyhub/
- group: auth
  href: https://artifacts.apis.io/moneyhub/security/moneyhub-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/moneyhub-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://moneyhub.com/policies/security-and-trust-at-moneyhub/
- group: auth
  href: https://artifacts.apis.io/moneyhub/security/moneyhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moneyhub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/moneyhub/authentication/moneyhub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moneyhub-authentication.yml
- group: auth
  href: https://artifacts.apis.io/moneyhub/scopes/moneyhub-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/moneyhub-scopes.yml
- group: agent
  href: https://artifacts.apis.io/moneyhub/well-known/moneyhub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moneyhub-well-known.yml
- group: agent
  href: https://artifacts.apis.io/moneyhub/llms/moneyhub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moneyhub-llms.txt
- group: design
  href: https://artifacts.apis.io/moneyhub/errors/moneyhub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moneyhub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moneyhub/conventions/moneyhub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moneyhub-conventions.yml
- group: design
  href: https://artifacts.apis.io/moneyhub/lifecycle/moneyhub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/moneyhub-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://docs.moneyhubenterprise.com/docs/system-availability-and-performance-metrics
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.moneyhubenterprise.com/docs/versioning
- group: design
  href: https://artifacts.apis.io/moneyhub/conformance/moneyhub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moneyhub-conformance.yml
- group: start
  href: https://artifacts.apis.io/moneyhub/sandbox/moneyhub-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/moneyhub-sandbox.yml
- group: design
  href: https://artifacts.apis.io/moneyhub/data-model/moneyhub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moneyhub-data-model.yml
- group: agent
  href: https://artifacts.apis.io/moneyhub/mcp/moneyhub-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/moneyhub-mcp.yml
- group: build
  href: https://artifacts.apis.io/moneyhub/packages/moneyhub-packages.yml
  title: ''
  type: Packages
  url: packages/moneyhub-packages.yml
- group: build
  href: https://artifacts.apis.io/moneyhub/packages/moneyhub-packages.yml
  title: ''
  type: SDKs
  url: packages/moneyhub-packages.yml
- group: operate
  href: https://artifacts.apis.io/moneyhub/changelog/moneyhub-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/moneyhub-changelog.yml
- group: design
  href: https://artifacts.apis.io/moneyhub/components/moneyhub-components.yml
  title: ''
  type: Components
  url: components/moneyhub-components.yml
- group: design
  href: https://artifacts.apis.io/moneyhub/asyncapi/moneyhub-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/moneyhub-webhooks.yml
- group: other
  href: https://artifacts.apis.io/moneyhub/overlays/moneyhub-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/moneyhub-data-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.moneyhub.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.moneyhubenterprise.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.moneyhubenterprise.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://moneyhub.github.io/api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.moneyhubenterprise.com/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://identity.moneyhub.co.uk/oidc/.well-known/openid-configuration
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/moneyhub
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/moneyhub
- group: company
  title: ''
  type: Blog
  url: https://www.moneyhub.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.moneyhub.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moneyhub.com/policies/global-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moneyhub.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/moneyhub/terms/moneyhub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moneyhub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moneyhub/privacy/moneyhub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moneyhub-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/moneyhub/deprecation/moneyhub-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/moneyhub-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/moneyhub/compliance/moneyhub-compliance.yml
  title: ''
  type: Attestations
  url: compliance/moneyhub-compliance.yml
- group: other
  href: https://artifacts.apis.io/moneyhub/eligibility/moneyhub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moneyhub-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/moneyhub/data-license/moneyhub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moneyhub-data-license.yml
created: '2026-07-24'
description: 'Moneyhub is a UK open banking and open finance platform, headquartered in London with offices in Bristol and Ljubljana, that lets banks, pension providers, wealth managers, insurers and fintechs embed account aggregation, transaction data enrichment, financial insight and account-to-account payment initiation into their own products. Regulated by the FCA as an Account Information Service Provider (AISP), Payment Initiation Service Provider (PISP) and Credit Information Services Provider (CISP), Moneyhub ships a genuinely API-first surface: a RESTful, Swagger/OpenAPI-documented Data & Intelligence API for AIS aggregation, enrichment and affordability, and an Open Banking Payments API that initiates instant Faster Payments over the UK''s Open Banking rails as a cheaper alternative to cards and direct debits. Authentication and payment consent run entirely through an OpenID Connect / OAuth2 identity layer at identity.moneyhub.co.uk, with client-credentials, authorization-code
  and jwt-bearer grants and fine-grained scopes for data and payment initiation.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AccountPatch
  property_count: 3
  slug: moneyhub-account-patch
- name: AccountPost
  property_count: 8
  slug: moneyhub-account-post
- name: Account
  property_count: 24
  slug: moneyhub-account
- name: AffordabilityIncomeMetadata
  property_count: 2
  slug: moneyhub-affordability-income-metadata
- name: AffordabilityIncomePost
  property_count: 3
  slug: moneyhub-affordability-income-post
- name: AffordabilityIncome
  property_count: 5
  slug: moneyhub-affordability-income
- name: AffordabilityPost
  property_count: 3
  slug: moneyhub-affordability-post
- name: Affordability
  property_count: 7
  slug: moneyhub-affordability
- name: BalancePost
  property_count: 2
  slug: moneyhub-balance-post
- name: Balance
  property_count: 3
  slug: moneyhub-balance
- name: Beneficiary
  property_count: 14
  slug: moneyhub-beneficiary
- name: CategoriseTransactionsPost
  property_count: 3
  slug: moneyhub-categorise-transactions-post
- name: CategoriseTransactions
  property_count: 4
  slug: moneyhub-categorise-transactions
- name: CategoryGroup
  property_count: 2
  slug: moneyhub-category-group
- name: CategoryPost
  property_count: 2
  slug: moneyhub-category-post
- name: Category
  property_count: 4
  slug: moneyhub-category
- name: Counterparty
  property_count: 7
  slug: moneyhub-counterparty
- name: GlobalCounterpartyV3
  property_count: 14
  slug: moneyhub-global-counterparty-v3
- name: HoldingWithMatchesAndHistory
  property_count: 11
  slug: moneyhub-holding-with-matches-and-history
- name: HoldingWithMatches
  property_count: 10
  slug: moneyhub-holding-with-matches
- name: HoldingsValuation
  property_count: 2
  slug: moneyhub-holdings-valuation
- name: Links
  property_count: 3
  slug: moneyhub-links
- name: NotificationThresholdPost
  property_count: 2
  slug: moneyhub-notification-threshold-post
- name: NotificationThreshold
  property_count: 3
  slug: moneyhub-notification-threshold
- name: ProjectPatch
  property_count: 4
  slug: moneyhub-project-patch
- name: ProjectPost
  property_count: 3
  slug: moneyhub-project-post
- name: Project
  property_count: 6
  slug: moneyhub-project
- name: RecurringTransactionEstimate
  property_count: 7
  slug: moneyhub-recurring-transaction-estimate
- name: RegularTransactions
  property_count: 21
  slug: moneyhub-regular-transactions
- name: RentalRecordsPost
  property_count: 13
  slug: moneyhub-rental-records-post
- name: RentalRecords
  property_count: 19
  slug: moneyhub-rental-records
- name: SavingsGoalsPatch
  property_count: 6
  slug: moneyhub-savings-goals-patch
- name: SavingsGoalsPost
  property_count: 6
  slug: moneyhub-savings-goals-post
- name: SavingsGoals
  property_count: 10
  slug: moneyhub-savings-goals
- name: SpendingAnalysisPost
  property_count: 4
  slug: moneyhub-spending-analysis-post
- name: SpendingAnalysis
  property_count: 2
  slug: moneyhub-spending-analysis
- name: SpendingGoalPatch
  property_count: 2
  slug: moneyhub-spending-goal-patch
- name: SpendingGoalPost
  property_count: 4
  slug: moneyhub-spending-goal-post
- name: SpendingGoal
  property_count: 7
  slug: moneyhub-spending-goal
- name: StandardFinancialStatement
  property_count: 5
  slug: moneyhub-standard-financial-statement
- name: StandardFinancialStatementsMetadata
  property_count: 5
  slug: moneyhub-standard-financial-statements-metadata
- name: StandardFinancialStatementsPost
  property_count: 3
  slug: moneyhub-standard-financial-statements-post
- name: StandingOrder
  property_count: 13
  slug: moneyhub-standing-order
- name: Statement
  property_count: 20
  slug: moneyhub-statement
- name: SyncPost
  property_count: 3
  slug: moneyhub-sync-post
- name: Tax
  property_count: 3
  slug: moneyhub-tax
- name: TransactionCollectionPost
  property_count: 0
  slug: moneyhub-transaction-collection-post
- name: TransactionPatch
  property_count: 11
  slug: moneyhub-transaction-patch
- name: TransactionPost
  property_count: 11
  slug: moneyhub-transaction-post
- name: Transaction
  property_count: 32
  slug: moneyhub-transaction
- name: TransactionSplit
  property_count: 5
  slug: moneyhub-transaction-split
- name: TransactionUnenriched
  property_count: 24
  slug: moneyhub-transaction-unenriched
jsonld:
- class_count: 59
  name: Moneyhub Context
  property_count: 187
  slug: moneyhub-context
layout: provider
modified: '2026-10-06'
name: Moneyhub
nav: Providers
network: true
overview: 'Moneyhub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Accounts API, Affordability API, Beneficiaries API, and 18 more. Tagged areas include Payments, United Kingdom, Open Banking, Open Finance, and Account-to-Account.


  The Moneyhub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Moneyhub''s developer surface includes pricing, engineering blog, authentication, sandbox, changelog, documentation, API reference, and 48 more developer resources.'
plans:
- name: Moneyhub Plans Pricing
  plan_count: 0
  slug: moneyhub-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Moneyhub Rate Limits
  slug: moneyhub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Moneyhub API Rules
  rule_count: 16
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 2
  slug: moneyhub-rules
scopes:
- name: Moneyhub Scopes
  scope_count: 108
  slug: moneyhub-scopes
  summary_line: 108 scopes
score:
  band: exemplar
  composite: 73.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.81
      facet: regulatory
      mean: 20.4
      score: 59.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.69
  coverage:
    artifact_dirs: 48
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 81.2
    developer_ergonomics: 66.4
    discoverability: 73.2
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 73.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    - jurisdiction: UK
      standard: uk-open-banking
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 59.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/moneyhub/moneyhub-2026-08-07T184155.png
security:
- kind: authentication
  name: Moneyhub Authentication
  slug: moneyhub-authentication
  summary_line: oauth2/openIdConnect/http · 3 schemes
- kind: domain-security
  name: Moneyhub Domain Security
  slug: moneyhub-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Moneyhub Vulnerability Disclosure
  slug: moneyhub-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Moneyhub Trust Center
  slug: moneyhub-trust-center
  summary_line: ISO 27001
skill_count: 2
skills:
- name: moneyhub-annotate-transaction
  slug: moneyhub-annotate-transaction
  url: https://artifacts.apis.io/moneyhub/skills/moneyhub-annotate-transaction.md
- name: moneyhub-sync-and-read-transactions
  slug: moneyhub-sync-and-read-transactions
  url: https://artifacts.apis.io/moneyhub/skills/moneyhub-sync-and-read-transactions.md
slug: moneyhub
tags:
- Payments
- United Kingdom
- Open Banking
- Open Finance
- Account-to-Account
- Payment Initiation
- Data Aggregation
- AISP
- PISP
- Fintech
website: https://www.moneyhub.com/
---
