---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Basiq Agentic Access
  operation_count: 73
  slug: basiq-agentic-access
  summary_line: 73 operations · 24 acting
api_count: 10
apis:
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Accounts API from Basiq — 2 operation(s) for accounts.
  name: Basiq Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List a user's accounts
    question: Which bank accounts does a user have connected?
  - id: getAccount
    intent: Get one user account
    question: What are the details of a single account for a user?
  phrasing_ops: 2
  slug: basiq-accounts-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Authentication API from Basiq — 1 operation(s) for authentication.
  name: Basiq Authentication API
  phrasing_intents:
  - id: postToken
    intent: Get an auth token for the Basiq API
    question: How do I get an access token to call the Basiq API?
  phrasing_ops: 1
  slug: basiq-authentication-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Connections API from Basiq — 2 operation(s) for connections.
  name: Basiq Connections API
  phrasing_intents:
  - id: getConnections
    intent: List a user's connections
    question: Which bank connections does a user have set up?
  - id: refreshConnections
    intent: Refresh all of a user's connections
    question: How do I force a full refresh of every connection a user has?
  - id: getConnection
    intent: Retrieve a connection
    question: What are the details of one specific connection?
  - id: deleteConnection
    intent: Delete a connection
    question: Can I permanently remove a connection a user no longer uses?
  - id: refreshConnection
    intent: Refresh one connection asynchronously
    question: How do I refresh a single connection without touching the others?
  - id: purgeConnectionData
    intent: Purge a connection's data
    question: How do I remove all data a connection holds for an institution?
  phrasing_ops: 6
  slug: basiq-connections-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Transactions API from Basiq — 2 operation(s) for transactions.
  name: Basiq Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: List a user's transactions
    question: How do I pull all transactions for a user?
  - id: getTransaction
    intent: Retrieve a transaction
    question: How do I fetch one transaction by its ID?
  phrasing_ops: 2
  slug: basiq-transactions-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Users API from Basiq — 2 operation(s) for users.
  name: Basiq Users API
  phrasing_intents:
  - id: createUser
    intent: Create a new user
    question: How do I create a new user in Basiq?
  - id: getUser
    intent: Get a user's details
    question: What are the details of a user I created?
  - id: updateUser
    intent: Update a user's details
    question: How do I change a user's email or mobile?
  - id: deleteUser
    intent: Delete a user
    question: How do I permanently delete a user?
  phrasing_ops: 4
  slug: basiq-users-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Consents API from Basiq — 2 operation(s) for consents.
  name: Basiq Consents API
  phrasing_intents:
  - id: getConsents
    intent: List a user's data consents
    question: Which data consents has a user given?
  - id: deleteConsent
    intent: Delete a user's consent
    question: How do I permanently remove a user's data consent?
  phrasing_ops: 2
  slug: basiq-consents-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Jobs API from Basiq — 3 operation(s) for jobs.
  name: Basiq Jobs API
  phrasing_intents:
  - id: getUserJobs
    intent: List a user's recent jobs
    question: What jobs has a user had in the last 7 days?
  - id: getJobs
    intent: Retrieve a job
    question: How do I get the details of one job?
  - id: postJobMfa
    intent: Submit an MFA response to a job
    question: How do I answer a security question for a job?
  phrasing_ops: 3
  slug: basiq-jobs-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Affordability API from Basiq — 3 operation(s) for affordability.
  name: Basiq Affordability API
  phrasing_intents:
  - id: getAffordabilityList
    intent: List a user's affordability summaries
    question: What affordability summaries have been generated for a user?
  - id: postAffordability
    intent: Create an affordability summary
    question: How do I generate an affordability summary for a user?
  - id: getAffordability
    intent: Retrieve an affordability summary
    question: How do I open a specific affordability summary?
  - id: getAffordabilitySnapshotTransactions
    intent: List transactions in an affordability summary
    question: Which transactions make up an affordability summary?
  phrasing_ops: 4
  slug: basiq-affordability-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Analytics API from Basiq — 2 operation(s) for analytics.
  name: Basiq Analytics API
  phrasing_intents:
  - id: getUserAnalytics
    intent: Get user analytics for an app
    question: How many users and connections has my app had over a time interval?
  - id: getConnectionAnalytics
    intent: Get connection analytics
    question: What is the connection creation and disruption rate for my app?
  phrasing_ops: 2
  slug: basiq-analytics-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The AuthLinks API from Basiq — 1 operation(s) for authlinks.
  name: Basiq Auth Links API
  phrasing_intents:
  - id: postAuthLink
    intent: Create a bank linking auth link
    question: How do I generate a new URL for a user to link their bank accounts?
  - id: getAuthLink
    intent: Get a user's latest auth link
    question: What is the latest URL a user can use to link their bank accounts?
  - id: deleteAuthLink
    intent: Delete a user's auth link
    question: Can I revoke a user's bank linking URL before they use it?
  phrasing_ops: 3
  slug: basiq-authlinks-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Connectors API from Basiq — 2 operation(s) for connectors.
  name: Basiq Connectors API
  phrasing_intents:
  - id: getConnectors
    intent: List data connectors
    question: Which data connectors are available for my platform?
  - id: getConnector
    intent: Get a data connector
    question: What does a specific connector return when I call it?
  phrasing_ops: 2
  slug: basiq-connectors-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Enrich API from Basiq — 3 operation(s) for enrich.
  name: Basiq Enrich API
  phrasing_intents:
  - id: Enrich
    intent: Classify and enrich a transaction description
    question: Can I get a merchant name and category for a transaction description?
  - id: MerchantSearch
    intent: Search merchants by name or ABN
    question: How do I look up a merchant's details from its name?
  - id: GetMerchantById
    intent: Get a merchant's details by ID
    question: What details are stored for a merchant when I have its ID?
  phrasing_ops: 3
  slug: basiq-enrich-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Events API from Basiq — 4 operation(s) for events.
  name: Basiq Events API
  phrasing_intents:
  - id: getEvents
    intent: List events across the platform
    question: Which events have happened across my platform recently?
  - id: getTypeById
    intent: Retrieve an event
    question: How do I look up one event by its ID?
  - id: listEventTypes
    intent: List event types
    question: What event types are available for monitoring?
  - id: getEventTypeById
    intent: Look up an event type
    question: What events does a partner receive, such as account or transaction events?
  phrasing_ops: 4
  slug: basiq-events-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Expenses API from Basiq — 2 operation(s) for expenses.
  name: Basiq Expenses API
  phrasing_intents:
  - id: postExpenses
    intent: Create an expense summary for a user
    question: How do I get a monthly expense summary for a customer?
  - id: getExpenses
    intent: Retrieve an expense summary
    question: How do I read back an expense summary I already created?
  phrasing_ops: 2
  slug: basiq-expenses-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Identities API from Basiq — 2 operation(s) for identities.
  name: Basiq Identities API
  phrasing_intents:
  - id: getUserIdentities
    intent: List a user's identities
    question: What identities are on file for a user?
  - id: getUserIdentity
    intent: Get one user identity
    question: Can I fetch a single identity record by its ID?
  phrasing_ops: 2
  slug: basiq-identities-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Income API from Basiq — 2 operation(s) for income.
  name: Basiq Income API
  phrasing_intents:
  - id: postIncome
    intent: Create an income summary for a user
    question: How do I generate an affordability income summary for a customer?
  - id: getIncome
    intent: Retrieve an income summary
    question: How do I read back an affordability income summary I already created?
  phrasing_ops: 2
  slug: basiq-income-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Insights API from Basiq — 10 operation(s) for insights.
  name: Basiq Insights API
  phrasing_intents:
  - id: createInsight
    intent: Request an account verification insight for users
    question: How do I verify a customer's bank account balance with an insight?
  - id: getInsightTypes
    intent: List supported CDR insight types
    question: Which insight types does the CDR API support?
  - id: getInsightType
    intent: Get one insight type definition
    question: What input schema does a particular insight type expect?
  - id: listUserInsights
    intent: List a user's insights
    question: What insights have been generated for a user?
  - id: getInsightById
    intent: Get one insight for a user
    question: How do I read the details of a single insight?
  - id: getAccountInsights
    intent: Find insights matching an account number
    question: Which insights exist for a given bank account number?
  - id: getBalanceInsights
    intent: Find accounts meeting a balance range
    question: Which of a user's accounts fall within a minimum and maximum balance?
  - id: getIdentityInsights
    intent: Compare personal details to a user's records
    question: Does a user's name, phone or email match their bank records?
  phrasing_ops: 10
  slug: basiq-insights-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Payees API from Basiq — 2 operation(s) for payees.
  name: Basiq Payees API
  phrasing_intents:
  - id: GetPayees
    intent: List a user's payees
    question: Which payees are saved for a user?
  - id: GetPayeeDetails
    intent: Get a payee's details
    question: What details are stored for a specific payee?
  phrasing_ops: 2
  slug: basiq-payees-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Reports API from Basiq — 5 operation(s) for reports.
  name: Basiq Reports API
  phrasing_intents:
  - id: createreport
    intent: Create a report
    question: How do I generate a report with filters for a customer?
  - id: listallreports
    intent: List all created reports
    question: Which reports have I created and saved as snapshots?
  - id: retrieveReport
    intent: Retrieve a report
    question: How do I download a generated report as a PDF?
  - id: deleteReport
    intent: Delete a report and its snapshot
    question: Can I permanently delete a report and its snapshot data?
  - id: retrieveReportTransactions
    intent: List transactions in a report
    question: Which transactions belong to a particular report?
  - id: listReportTypes
    intent: List supported report types
    question: What report types can I create?
  - id: retrieveSpecificReportType
    intent: Get details of one report type
    question: What fields does a specific report type include?
  phrasing_ops: 7
  slug: basiq-reports-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: The Statements API from Basiq — 1 operation(s) for statements.
  name: Basiq Statements API
  phrasing_intents:
  - id: createStatement
    intent: Upload a bank statement file
    question: How do I upload a PDF bank statement for a user?
  phrasing_ops: 1
  slug: basiq-statements-api
- baseURL: https://au-api.basiq.io
  baseurl_source: declared
  description: Basiq Webhooks
  name: Basiq Webhooks API
  phrasing_intents:
  - id: addWebhook
    intent: Create a webhook
    question: How do I get notified when a new transaction comes in?
  - id: listAppWebhooks
    intent: List my webhooks
    question: Which webhooks have I set up to receive notifications?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop notifications going to a URL?
  - id: getWebhook
    intent: Get a webhook
    question: What URL and events does one of my webhooks use?
  - id: listMessages
    intent: List a webhook's delivery messages
    question: Did my webhook successfully deliver its notifications?
  - id: getWebhookMessage
    intent: Get one webhook message
    question: What did a specific webhook message contain?
  - id: testMessage
    intent: Send a test webhook message
    question: Can I test a webhook URL before live events arrive?
  phrasing_ops: 9
  slug: basiq-webhooks-api
artifact_total: 115
collections:
- collection_type: open
  name: Basiq Accounts API
  slug: open-basiq-accounts-api
- collection_type: open
  name: Basiq Accounts Affordability API
  slug: open-basiq-affordability-api
- collection_type: open
  name: Basiq API
  slug: open-basiq-api
- collection_type: open
  name: Basiq Accounts Authentication API
  slug: open-basiq-authentication-api
- collection_type: open
  name: Basiq Accounts Connections API
  slug: open-basiq-connections-api
- collection_type: open
  name: Basiq Accounts Transactions API
  slug: open-basiq-transactions-api
- collection_type: open
  name: Basiq Accounts Users API
  slug: open-basiq-users-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/basiq/overview
- group: design
  href: https://artifacts.apis.io/basiq/rules/basiq-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/basiq-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/basiq/rules/basiq-rules.yml
  title: ''
  type: Spectral
  url: rules/basiq-rules.yml
- group: design
  href: https://artifacts.apis.io/basiq/rules/basiq-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/basiq-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/basiq/vocabulary/basiq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/basiq-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/basiq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/basiq/components/basiq-components.yml
  title: ''
  type: Components
  url: components/basiq-components.yml
- group: operate
  href: https://artifacts.apis.io/basiq/changelog/basiq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/basiq-changelog.yml
- group: design
  href: https://artifacts.apis.io/basiq/conventions/basiq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/basiq-conventions.yml
- group: start
  href: https://artifacts.apis.io/basiq/sandbox/basiq-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/basiq-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/basiq/lifecycle/basiq-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/basiq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/basiq/lifecycle/basiq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/basiq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/basiq/errors/basiq-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/basiq-error-codes.yml
- group: design
  href: https://artifacts.apis.io/basiq/errors/basiq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/basiq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/basiq/conformance/basiq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/basiq-conformance.yml
- group: other
  href: https://artifacts.apis.io/basiq/overlays/basiq-accounts-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/basiq-accounts-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/basiq/llms/basiq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/basiq-llms.txt
- group: build
  href: https://artifacts.apis.io/basiq/mcp/basiq-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/basiq-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/basiq/mcp/basiq-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/basiq-mcp.yml
- group: auth
  href: https://artifacts.apis.io/basiq/well-known/basiq-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/basiq-status-security.txt
- group: auth
  href: https://artifacts.apis.io/basiq/well-known/basiq-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/basiq-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/basiq/well-known/basiq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/basiq-well-known.yml
- group: other
  href: https://artifacts.apis.io/basiq/hosts/basiq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/basiq-hosts.yml
- group: build
  href: https://artifacts.apis.io/basiq/integrations/basiq-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/basiq-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/basiq/vendors/basiq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/basiq-vendors.yml
- group: build
  href: https://artifacts.apis.io/basiq/packages/basiq-packages.yml
  title: ''
  type: SDKs
  url: packages/basiq-packages.yml
- group: build
  href: https://artifacts.apis.io/basiq/packages/basiq-packages.yml
  title: ''
  type: Packages
  url: packages/basiq-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.basiq.io
- group: commercial
  href: https://artifacts.apis.io/basiq/plans/basiq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/basiq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/basiq/rate-limits/basiq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/basiq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/basiq/finops/basiq-finops.yml
  title: ''
  type: FinOps
  url: finops/basiq-finops.yml
- group: other
  href: https://artifacts.apis.io/basiq/capabilities/basiq-capability-edges.yml
  title: Basiq Business Capability Map
  type: CapabilityMap
  url: capabilities/basiq-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/basiq/agentic-access/basiq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/basiq-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/basiq/security/basiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/basiq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/basiq/authentication/basiq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/basiq-authentication.yml
- group: company
  title: Basiq
  type: Website
  url: https://www.basiq.io/
- group: start
  title: Basiq Developer Docs
  type: DeveloperPortal
  url: https://api.basiq.io/docs
- group: docs
  title: Guides
  type: Documentation
  url: https://api.basiq.io/docs
- group: docs
  title: API Reference
  type: APIReference
  url: https://api.basiq.io/reference
- group: start
  title: Quickstart
  type: GettingStarted
  url: https://api.basiq.io/docs/getting-started
- group: operate
  title: Changelog
  type: ChangeLog
  url: https://api.basiq.io/changelog
- group: operate
  title: Basiq Status
  type: StatusPage
  url: https://status.basiq.io/
- group: operate
  title: Basiq Help Center
  type: HelpCenter
  url: https://docs.basiq.io/en/
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.basiq.io/pricing.html
- group: start
  title: Sign Up
  type: SignUp
  url: https://dashboard.basiq.io/register
- group: start
  title: Developer Dashboard Login
  type: Login
  url: https://dashboard.basiq.io/login
- group: other
  title: Developer Dashboard
  type: Dashboard
  url: https://dashboard.basiq.io/
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/basiqio
- group: auth
  title: Data Security
  type: Security
  url: https://www.basiq.io/data-security.html
- group: auth
  title: Consumer Data Right (CDR) Policy
  type: Compliance
  url: https://docs.basiq.io/en/articles/5088017-consumer-data-right-cdr-policy
- group: company
  title: About Basiq
  type: About
  url: https://www.basiq.io/company/about.html
- group: operate
  title: Contact Us
  type: Contact
  url: https://www.basiq.io/contact.html
- group: commercial
  title: Basiq Terms of Service
  type: TermsOfService
  url: https://docs.basiq.io/en/articles/415750-basiq-terms-of-service
- group: commercial
  title: Basiq Privacy Policy
  type: PrivacyPolicy
  url: https://docs.basiq.io/en/articles/382581-basiq-privacy-policy
- group: design
  href: https://artifacts.apis.io/basiq/rules/basiq-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/basiq-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/basiq/vocabulary/basiq-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/basiq-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/basiq/json-ld/basiq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/basiq-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://api.basiq.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/basiq/terms/basiq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/basiq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/basiq/privacy/basiq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/basiq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/basiq/compliance/basiq-compliance.yml
  title: ''
  type: Attestations
  url: compliance/basiq-compliance.yml
- group: other
  href: https://artifacts.apis.io/basiq/eligibility/basiq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/basiq-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/basiq/data-license/basiq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/basiq-data-license.yml
created: '2026-03-27'
description: Basiq is an Australian open banking and financial data API platform providing unified access to bank account data and enrichment services. It enables fintechs, lenders, and financial service providers to connect to 180+ Australian and New Zealand banks via CDR (Consumer Data Right) and third-party connectors. The Basiq API provides user management, bank connections, account balances, transaction history, income verification, and expense categorization. Uses JWT Bearer token authentication. Basiq Pty Ltd (ABN 95 616 592 011) is an accredited data recipient under the CDR and a wholly-owned but non-guaranteed subsidiary of Cuscal Limited.
examples:
- key_count: 5
  name: Account
  slug: account
- key_count: 3
  name: Accountlistresponse
  slug: accountlistresponse
- key_count: 4
  name: Connection
  slug: connection
- key_count: 3
  name: Connectionlistresponse
  slug: connectionlistresponse
- key_count: 3
  name: Createconnectionrequest
  slug: createconnectionrequest
- key_count: 4
  name: Createuserrequest
  slug: createuserrequest
- key_count: 5
  name: Errorresponse
  slug: errorresponse
- key_count: 3
  name: Expensereport
  slug: expensereport
- key_count: 3
  name: Incomeverification
  slug: incomeverification
- key_count: 3
  name: Tokenresponse
  slug: tokenresponse
- key_count: 5
  name: Transaction
  slug: transaction
- key_count: 4
  name: Transactionlistresponse
  slug: transactionlistresponse
- key_count: 5
  name: User
  slug: user
features:
- description: Connect to 180+ Australian and New Zealand banks via CDR and third-party connectors.
  name: Bank Connections
- description: Retrieve real-time account balances, available funds, and account metadata.
  name: Account Data
- description: Access enriched transaction history with categorization and merchant data.
  name: Transaction History
- description: Automated income stream identification and regular/irregular income calculation.
  name: Income Verification
- description: Transaction-based expense categorization for affordability and budgeting analysis.
  name: Expense Categorization
- description: Consumer Data Right (CDR) compliant data access for Australian open banking.
  name: CDR Compliance
- description: Transaction enrichment with merchant names, categories, and subcategories.
  name: Data Enrichment
finops:
- has_sources: true
  method: derived
  name: Basiq Finops
  primary_unit: ''
  service_category: ''
  slug: basiq-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/basiq.png
integrations:
- name: Xero
- name: MYOB
- name: Salesforce
- name: Zapier
- name: Commonwealth Bank
- name: ANZ
- name: Westpac
- name: NAB
json_schemas:
- name: Account
  property_count: 8
  slug: account
- name: AccountListResponse
  property_count: 3
  slug: accountlistresponse
- name: AccountInsightResponse
  property_count: 6
  slug: basiq-account-insight-response
- name: AnalyticsResponse
  property_count: 6
  slug: basiq-analytics-response
- name: ConnectionAnalyticsResponse
  property_count: 6
  slug: basiq-connection-analytics-response
- name: ExpenseRatioInsightResponse
  property_count: 6
  slug: basiq-expense-ratio-insight-response
- name: Insight
  property_count: 7
  slug: basiq-insight
- name: InsightTypeItem
  property_count: 6
  slug: basiq-insight-type-item
- name: MerchantDetails
  property_count: 8
  slug: basiq-merchant-details
- name: PayeeDetailsResponse
  property_count: 12
  slug: basiq-payee-details-response
- name: PayeesListResponse
  property_count: 5
  slug: basiq-payees-list-response
- name: PostInsightsRequest
  property_count: 3
  slug: basiq-post-insights-request
- name: PostInsightsResponse
  property_count: 7
  slug: basiq-post-insights-response
- name: SingleMerchantResponse
  property_count: 5
  slug: basiq-single-merchant-response
- name: WebhookStats
  property_count: 7
  slug: basiq-webhook-stats
- name: Connection
  property_count: 4
  slug: connection
- name: ConnectionListResponse
  property_count: 3
  slug: connectionlistresponse
- name: CreateConnectionRequest
  property_count: 3
  slug: createconnectionrequest
- name: CreateUserRequest
  property_count: 4
  slug: createuserrequest
- name: ErrorResponse
  property_count: 5
  slug: errorresponse
- name: ExpenseReport
  property_count: 3
  slug: expensereport
- name: IncomeVerification
  property_count: 3
  slug: incomeverification
- name: TokenResponse
  property_count: 3
  slug: tokenresponse
- name: Transaction
  property_count: 10
  slug: transaction
- name: TransactionListResponse
  property_count: 4
  slug: transactionlistresponse
- name: User
  property_count: 6
  slug: user
json_structures:
- name: Account
  property_count: 0
  slug: account
- name: Accountlistresponse
  property_count: 0
  slug: accountlistresponse
- name: Connection
  property_count: 0
  slug: connection
- name: Connectionlistresponse
  property_count: 0
  slug: connectionlistresponse
- name: Createconnectionrequest
  property_count: 0
  slug: createconnectionrequest
- name: Createuserrequest
  property_count: 0
  slug: createuserrequest
- name: Errorresponse
  property_count: 0
  slug: errorresponse
- name: Expensereport
  property_count: 0
  slug: expensereport
- name: Incomeverification
  property_count: 0
  slug: incomeverification
- name: Tokenresponse
  property_count: 0
  slug: tokenresponse
- name: Transaction
  property_count: 0
  slug: transaction
- name: Transactionlistresponse
  property_count: 0
  slug: transactionlistresponse
- name: User
  property_count: 0
  slug: user
jsonld:
- class_count: 8
  name: Basiq Context
  property_count: 32
  slug: basiq-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.basiq.io over streamable HTTP; 5 tools listed.
  name: Basiq API MCP Server
  slug: basiq-api
modified: '2026-10-21'
name: Basiq
nav: Providers
network: true
overview: 'Basiq publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Accounts API, Authentication API, Connections API, and 18 more. Tagged areas include Australia, Banking, CDR, Financial Data, and Fintech.


  The Basiq catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Basiq''s developer surface includes changelog, sandbox, engineering blog, authentication, documentation, API reference, getting-started guide, and 56 more developer resources.'
plans:
- name: Basiq Plans Pricing
  plan_count: 2
  slug: basiq-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 6
  name: Basiq Rate Limits
  slug: basiq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Basiq — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: basiq-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Basiq API Rules
  rule_count: 16
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 0
  slug: basiq-rules
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Basiq API Rules
  rule_count: 22
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 15
  slug: basiq-spectral-rules
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 20.4
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.62
  coverage:
    artifact_dirs: 46
    catalog_earned: 89.0
    catalog_earned_first_party: 20.0
    catalog_gap: 26.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 45.5
    contract_quality: 75.2
    developer_ergonomics: 59.9
    discoverability: 90.0
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 33.3
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/basiq/basiq-2026-06-20T173039.png
security:
- kind: authentication
  name: Basiq Authentication
  slug: basiq-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Basiq Domain Security
  slug: basiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: basiq-manage-connections-and-consent
  slug: basiq-manage-connections-and-consent
  url: https://artifacts.apis.io/basiq/skills/basiq-manage-connections-and-consent.md
- name: basiq-onboard-user
  slug: basiq-onboard-user
  url: https://artifacts.apis.io/basiq/skills/basiq-onboard-user.md
- name: basiq-read-financial-data
  slug: basiq-read-financial-data
  url: https://artifacts.apis.io/basiq/skills/basiq-read-financial-data.md
slug: basiq
tags:
- Australia
- Banking
- CDR
- Financial Data
- Fintech
- Open Banking
- Transaction
- Lending
- Account Verification
use_cases:
- description: Use income verification and expense data to assess creditworthiness and affordability.
  name: Lending and Credit Assessment
- description: Aggregate bank accounts and transactions for budgeting and financial planning tools.
  name: Personal Finance Apps
- description: Automate bank statement verification and income confirmation for home loan applications.
  name: Mortgage Applications
- description: Assess buy-now-pay-later affordability using real-time transaction and income data.
  name: BNPL Affordability
- description: Provide financial planners with complete client financial pictures across institutions.
  name: Financial Advisory
- description: Verify bank account ownership for payment and identity verification workflows.
  name: Account Verification
website: https://www.basiq.io/
---
