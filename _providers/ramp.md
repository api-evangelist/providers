---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Ramp Agentic Access
  operation_count: 12
  slug: ramp-agentic-access
  summary_line: 12 operations
api_count: 3
apis:
- description: Machine-readable contract interface for Ramp MCP tools.
  name: Ramp MCP API
  slug: ramp-mcp-api
- baseURL: https://api.ramp.com/developer/v1
  baseurl_source: declared
  description: General ledger account resources used to map Ramp activity to accounting systems.
  name: Ramp Accounts API
  phrasing_intents:
  - id: listAccountingAccounts
    intent: List general ledger accounts
    question: Which general ledger accounts are set up for my organization?
  phrasing_ops: 1
  slug: ramp-accounts-api
- baseURL: https://api.ramp.com/developer/v1
  baseurl_source: declared
  description: Audit events recording activity within a Ramp organization.
  name: Ramp Audit Logs API
  phrasing_intents:
  - id: listAuditEvents
    intent: List audit log events
    question: Who changed settings in our Ramp account recently?
  phrasing_ops: 1
  slug: ramp-audit-logs-api
- baseURL: https://api.ramp.com/developer/v1
  baseurl_source: declared
  description: Bill pay records and approval workflows.
  name: Ramp Bills API
  phrasing_intents:
  - id: listBills
    intent: List bills
    question: Which bills have I issued?
  phrasing_ops: 1
  slug: ramp-bills-api
- baseURL: https://api.ramp.com/developer/v1
  baseurl_source: declared
  description: Physical and virtual cards issued to users and departments.
  name: Ramp Cards API
  phrasing_intents:
  - id: listCards
    intent: List cards
    question: Which cards are on my account?
  phrasing_ops: 1
  slug: ramp-cards-api
- baseURL: https://api.ramp.com/developer/v1
  baseurl_source: declared
  description: Department records used to organize spend.
  name: Ramp Departments API
  phrasing_intents:
  - id: listDepartments
    intent: List departments
    question: Which departments exist in my Ramp account?
  phrasing_ops: 1
  slug: ramp-departments-api
- baseURL: https://api.ramp.com/developer/v1
  baseurl_source: declared
  description: Location records used to organize spend.
  name: Ramp Locations API
  phrasing_intents:
  - id: listLocations
    intent: List company locations
    question: Which company locations are set up in Ramp?
  phrasing_ops: 1
  slug: ramp-locations-api
- baseURL: https://api.ramp.com/developer/v1
  baseurl_source: declared
  description: Out-of-pocket reimbursement requests.
  name: Ramp Reimbursements API
  phrasing_intents:
  - id: listReimbursements
    intent: List reimbursements
    question: Which reimbursements have been processed for my Ramp account?
  phrasing_ops: 1
  slug: ramp-reimbursements-api
- baseURL: https://api.ramp.com/developer/v1
  baseurl_source: declared
  description: Card statement records.
  name: Ramp Statements API
  phrasing_intents:
  - id: listStatements
    intent: List statements
    question: Which statements have been issued for my account?
  phrasing_ops: 1
  slug: ramp-statements-api
- baseURL: https://api.ramp.com/developer/v1
  baseurl_source: declared
  description: Card and bill transactions across the organization.
  name: Ramp Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List transactions
    question: Which transactions has my organization made?
  - id: getTransaction
    intent: Retrieve a transaction
    question: What are the details of one transaction?
  phrasing_ops: 2
  slug: ramp-transactions-api
- baseURL: https://api.ramp.com/developer/v1
  baseurl_source: declared
  description: User accounts within a Ramp organization.
  name: Ramp Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in the account
    question: Who are the users in my Ramp account?
  phrasing_ops: 1
  slug: ramp-users-api
- baseURL: https://api.ramp.com/developer/v1
  baseurl_source: declared
  description: Vendor records used by accounting integrations and bill pay workflows.
  name: Ramp Vendors API
  phrasing_intents:
  - id: listAccountingVendors
    intent: List accounting software vendors
    question: Which accounting software vendors can I connect to?
  phrasing_ops: 1
  slug: ramp-vendors-api
- baseURL: https://api.ramp.com/developer/v1
  baseurl_source: declared
  description: The Health API from Ramp, for health.
  name: Ramp Health API
  slug: ramp-health-api
- baseURL: https://api.ramp.com/developer/v1
  baseurl_source: declared
  description: The legacy API from Ramp, for legacy.
  name: Ramp Legacy API
  slug: ramp-legacy-api
- baseURL: https://api.ramp.com/developer/v1
  baseurl_source: declared
  description: The Oauth API from Ramp, for oauth.
  name: Ramp OAuth API
  slug: ramp-oauth-api
- baseURL: https://api.ramp.com/developer/v1
  baseurl_source: declared
  description: The ramp_data API from Ramp, for ramp_data.
  name: Ramp Ramp Data API
  slug: ramp-ramp-data-api
- baseURL: https://api.ramp.com/developer/v1
  baseurl_source: declared
  description: The Register API from Ramp, for register.
  name: Ramp Register API
  slug: ramp-register-api
arazzos:
- description: Resolve a transaction's card and user, then pull the user and card directories for attribution.
  name: Ramp Attribute Transaction To Cardholder
  slug: ramp-attribute-transaction-to-cardholder-workflow
- description: List audit events and the user directory to resolve the actor behind each event.
  name: Ramp Audit Event Target Lookup
  slug: ramp-audit-event-target-lookup-workflow
- description: Pull the card and user directories to build a per-cardholder card inventory.
  name: Ramp Card Inventory By Cardholder
  slug: ramp-card-inventory-by-cardholder-workflow
- description: Retrieve a transaction and pull the GL account list to support categorization.
  name: Ramp Categorize Transaction To Account
  slug: ramp-categorize-transaction-to-account-workflow
- description: Pull transactions, cards, and users together to assemble a single spend snapshot.
  name: Ramp Export Spend Snapshot
  slug: ramp-export-spend-snapshot-workflow
- description: List users, then list a date window of transactions to slice spend by cardholder.
  name: Ramp Find Cardholder Recent Spend
  slug: ramp-find-cardholder-recent-spend-workflow
- description: List transactions in a window and branch on whether the first one exceeds a threshold.
  name: Ramp Flag Large Transaction
  slug: ramp-flag-large-transaction-workflow
- description: List bills and branch into a vendor lookup only when the first bill is still open.
  name: Ramp Flag Open Bill Vendor
  slug: ramp-flag-open-bill-vendor-workflow
- description: List transactions in a date range, pick the first, and retrieve its full record.
  name: Ramp Inspect Transaction Detail
  slug: ramp-inspect-transaction-detail-workflow
- description: Pull departments, users, and transactions to roll spend up by department.
  name: Ramp Locate Department Spend
  slug: ramp-locate-department-spend-workflow
- description: Pull locations, users, and transactions to roll spend up by location.
  name: Ramp Locate Location Spend
  slug: ramp-locate-location-spend-workflow
- description: Pull the user, department, and location directories to build an org spend map.
  name: Ramp Map Users To Departments
  slug: ramp-map-users-to-departments-workflow
- description: Page through the general ledger account list by following the start cursor.
  name: Ramp Paginate Accounting Accounts
  slug: ramp-paginate-accounting-accounts-workflow
- description: Pull bills and the accounting vendor directory to resolve each bill's vendor.
  name: Ramp Reconcile Bills With Vendors
  slug: ramp-reconcile-bills-with-vendors-workflow
- description: Pull reimbursements and the user directory to attribute each request to a person.
  name: Ramp Reconcile Reimbursements To Users
  slug: ramp-reconcile-reimbursements-to-users-workflow
- description: List reimbursements and branch into a user lookup only when one is still pending.
  name: Ramp Review Pending Reimbursement Detail
  slug: ramp-review-pending-reimbursement-detail-workflow
- description: List statements, then pull the transactions for the statement period to reconcile a close.
  name: Ramp Statement Close Detail
  slug: ramp-statement-close-detail-workflow
- description: List transactions, retrieve the first in full, then pull GL accounts for coding.
  name: Ramp Trace Transaction To Account Detail
  slug: ramp-trace-transaction-to-account-detail-workflow
artifact_total: 87
asyncapis:
- description: Event-driven surface for the Ramp Developer API. Ramp delivers webhook events to subscriber-provided HTTPS endpoints whenever state changes occur on resources such as transactions, bills, reimbursemen
  name: Ramp Developer API Webhooks
  slug: ramp-developer-api-webhooks-asyncapi
- description: ''
  name: Ramp Webhooks
  slug: ramp-webhooks
collections:
- collection_type: postman
  name: Ramp Developer API
  slug: postman-ramp-developer-api
- collection_type: open
  name: Ramp Developer Accounts API
  slug: open-ramp-accounts-api
- collection_type: open
  name: Ramp Developer Accounts Audit Logs API
  slug: open-ramp-audit-logs-api
- collection_type: open
  name: Ramp Developer Accounts Bills API
  slug: open-ramp-bills-api
- collection_type: open
  name: Ramp Developer Accounts Cards API
  slug: open-ramp-cards-api
- collection_type: open
  name: Ramp Developer Accounts Departments API
  slug: open-ramp-departments-api
- collection_type: open
  name: Ramp Developer API
  slug: open-ramp-developer-api
- collection_type: open
  name: Ramp Developer Accounts Locations API
  slug: open-ramp-locations-api
- collection_type: open
  name: Ramp Developer Accounts Reimbursements API
  slug: open-ramp-reimbursements-api
- collection_type: open
  name: Ramp Developer Accounts Statements API
  slug: open-ramp-statements-api
- collection_type: open
  name: Ramp Developer Accounts Transactions API
  slug: open-ramp-transactions-api
- collection_type: open
  name: Ramp Developer Accounts Users API
  slug: open-ramp-users-api
- collection_type: open
  name: Ramp Developer Accounts Vendors API
  slug: open-ramp-vendors-api
common:
- group: agent
  href: https://artifacts.apis.io/ramp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ramp/asyncapi/ramp-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ramp-webhooks.yml
- group: build
  href: https://artifacts.apis.io/ramp/cli/ramp-cli.yml
  title: ''
  type: CLI
  url: cli/ramp-cli.yml
- group: operate
  href: https://artifacts.apis.io/ramp/changelog/ramp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ramp-changelog.yml
- group: start
  href: https://artifacts.apis.io/ramp/sandbox/ramp-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ramp-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ramp/rules/ramp-rules.yml
  title: ''
  type: Spectral
  url: rules/ramp-rules.yml
- group: design
  href: https://artifacts.apis.io/ramp/rules/ramp-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ramp-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ramp/rules/ramp-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ramp-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ramp/asyncapi/ramp-developer-api-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/ramp-developer-api-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/ramp/data-model/ramp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ramp-data-model.yml
- group: design
  href: https://artifacts.apis.io/ramp/conventions/ramp-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ramp-conventions.yml
- group: design
  href: https://artifacts.apis.io/ramp/conventions/ramp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ramp-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.ramp.com/
- group: design
  href: https://artifacts.apis.io/ramp/errors/ramp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ramp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ramp/conformance/ramp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ramp-conformance.yml
- group: other
  href: https://artifacts.apis.io/ramp/overlays/ramp-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ramp-accounts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ramp/llms/ramp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ramp-llms.txt
- group: agent
  href: https://artifacts.apis.io/ramp/mcp/ramp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ramp-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ramp/well-known/ramp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ramp-security.txt
- group: auth
  href: https://artifacts.apis.io/ramp/well-known/ramp-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ramp-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/ramp/well-known/ramp-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ramp-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/ramp/well-known/ramp-community-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ramp-community-security.txt
- group: auth
  href: https://artifacts.apis.io/ramp/well-known/ramp-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ramp-app-security.txt
- group: auth
  href: https://artifacts.apis.io/ramp/well-known/ramp-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ramp-api-security.txt
- group: auth
  href: https://artifacts.apis.io/ramp/well-known/ramp-agents-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ramp-agents-security.txt
- group: auth
  href: https://artifacts.apis.io/ramp/well-known/ramp-accountants-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ramp-accountants-security.txt
- group: agent
  href: https://artifacts.apis.io/ramp/well-known/ramp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ramp-well-known.yml
- group: other
  href: https://artifacts.apis.io/ramp/hosts/ramp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ramp-hosts.yml
- group: build
  href: https://artifacts.apis.io/ramp/integrations/ramp-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ramp-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ramp/vendors/ramp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ramp-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://ramp.com/security
- group: start
  title: ''
  type: GettingStarted
  url: https://support.ramp.com/getting-started-as-an-admin
- group: commercial
  href: https://artifacts.apis.io/ramp/plans/ramp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ramp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ramp/rate-limits/ramp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ramp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ramp/finops/ramp-finops.yml
  title: ''
  type: FinOps
  url: finops/ramp-finops.yml
- group: other
  href: https://artifacts.apis.io/ramp/capabilities/ramp-capability-edges.yml
  title: Ramp Business Capability Map
  type: CapabilityMap
  url: capabilities/ramp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ramp/agentic-access/ramp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ramp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ramp/security/ramp-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ramp-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ramp/security/ramp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ramp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ramp/security/ramp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ramp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ramp/authentication/ramp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ramp-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ramp/scopes/ramp-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ramp-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ramp/overview
- group: design
  href: https://artifacts.apis.io/ramp/arazzo/ramp-attribute-transaction-to-cardholder-workflow.yml
  title: Ramp Attribute Transaction To Cardholder
  type: Arazzo
  url: arazzo/ramp-attribute-transaction-to-cardholder-workflow.yml
- group: design
  href: https://artifacts.apis.io/ramp/arazzo/ramp-audit-event-target-lookup-workflow.yml
  title: Ramp Audit Event Target Lookup
  type: Arazzo
  url: arazzo/ramp-audit-event-target-lookup-workflow.yml
- group: design
  href: https://artifacts.apis.io/ramp/arazzo/ramp-card-inventory-by-cardholder-workflow.yml
  title: Ramp Card Inventory By Cardholder
  type: Arazzo
  url: arazzo/ramp-card-inventory-by-cardholder-workflow.yml
- group: design
  href: https://artifacts.apis.io/ramp/arazzo/ramp-categorize-transaction-to-account-workflow.yml
  title: Ramp Categorize Transaction To Account
  type: Arazzo
  url: arazzo/ramp-categorize-transaction-to-account-workflow.yml
- group: design
  href: https://artifacts.apis.io/ramp/arazzo/ramp-export-spend-snapshot-workflow.yml
  title: Ramp Export Spend Snapshot
  type: Arazzo
  url: arazzo/ramp-export-spend-snapshot-workflow.yml
- group: design
  href: https://artifacts.apis.io/ramp/arazzo/ramp-find-cardholder-recent-spend-workflow.yml
  title: Ramp Find Cardholder Recent Spend
  type: Arazzo
  url: arazzo/ramp-find-cardholder-recent-spend-workflow.yml
- group: design
  href: https://artifacts.apis.io/ramp/arazzo/ramp-flag-large-transaction-workflow.yml
  title: Ramp Flag Large Transaction
  type: Arazzo
  url: arazzo/ramp-flag-large-transaction-workflow.yml
- group: design
  href: https://artifacts.apis.io/ramp/arazzo/ramp-flag-open-bill-vendor-workflow.yml
  title: Ramp Flag Open Bill Vendor
  type: Arazzo
  url: arazzo/ramp-flag-open-bill-vendor-workflow.yml
- group: design
  href: https://artifacts.apis.io/ramp/arazzo/ramp-inspect-transaction-detail-workflow.yml
  title: Ramp Inspect Transaction Detail
  type: Arazzo
  url: arazzo/ramp-inspect-transaction-detail-workflow.yml
- group: design
  href: https://artifacts.apis.io/ramp/arazzo/ramp-locate-department-spend-workflow.yml
  title: Ramp Locate Department Spend
  type: Arazzo
  url: arazzo/ramp-locate-department-spend-workflow.yml
- group: design
  href: https://artifacts.apis.io/ramp/arazzo/ramp-locate-location-spend-workflow.yml
  title: Ramp Locate Location Spend
  type: Arazzo
  url: arazzo/ramp-locate-location-spend-workflow.yml
- group: design
  href: https://artifacts.apis.io/ramp/arazzo/ramp-map-users-to-departments-workflow.yml
  title: Ramp Map Users To Departments
  type: Arazzo
  url: arazzo/ramp-map-users-to-departments-workflow.yml
- group: design
  href: https://artifacts.apis.io/ramp/arazzo/ramp-paginate-accounting-accounts-workflow.yml
  title: Ramp Paginate Accounting Accounts
  type: Arazzo
  url: arazzo/ramp-paginate-accounting-accounts-workflow.yml
- group: design
  href: https://artifacts.apis.io/ramp/arazzo/ramp-reconcile-bills-with-vendors-workflow.yml
  title: Ramp Reconcile Bills With Vendors
  type: Arazzo
  url: arazzo/ramp-reconcile-bills-with-vendors-workflow.yml
- group: design
  href: https://artifacts.apis.io/ramp/arazzo/ramp-reconcile-reimbursements-to-users-workflow.yml
  title: Ramp Reconcile Reimbursements To Users
  type: Arazzo
  url: arazzo/ramp-reconcile-reimbursements-to-users-workflow.yml
- group: design
  href: https://artifacts.apis.io/ramp/arazzo/ramp-review-pending-reimbursement-detail-workflow.yml
  title: Ramp Review Pending Reimbursement Detail
  type: Arazzo
  url: arazzo/ramp-review-pending-reimbursement-detail-workflow.yml
- group: design
  href: https://artifacts.apis.io/ramp/arazzo/ramp-statement-close-detail-workflow.yml
  title: Ramp Statement Close Detail
  type: Arazzo
  url: arazzo/ramp-statement-close-detail-workflow.yml
- group: design
  href: https://artifacts.apis.io/ramp/arazzo/ramp-trace-transaction-to-account-detail-workflow.yml
  title: Ramp Trace Transaction To Account Detail
  type: Arazzo
  url: arazzo/ramp-trace-transaction-to-account-detail-workflow.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ramp-public
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ramp
- group: company
  title: ''
  type: Website
  url: https://ramp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ramp.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ramp.com/developer-api/v1/overview/introduction
- group: auth
  title: ''
  type: Authentication
  url: https://docs.ramp.com/developer-api/v1/guides/authorization
- group: start
  title: ''
  type: Signup
  url: https://app.ramp.com/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://ramp.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://ramp.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.ramp.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ramp.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ramp.com/legal/platform-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ramp.com/legal/privacy-policy
- group: design
  href: https://artifacts.apis.io/ramp/vocabulary/ramp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ramp-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://ramp.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.ramp.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/ramp/terms/ramp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ramp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ramp/privacy/ramp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ramp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ramp/eligibility/ramp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ramp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ramp/ai-preferences/ramp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ramp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ramp/data-license/ramp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ramp-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ramp-public/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ramp-public/cursor-plugin
created: '2025-02-17'
description: Ramp is a finance automation platform that combines corporate cards, expense management, accounts payable, vendor management, and accounting integrations into a single product. The Ramp Developer API enables developers to access and manage Ramp account data, build applications for the Ramp App Center reaching over 25,000 Ramp customers, and automate financial workflows by integrating Ramp into existing systems.
examples:
- key_count: 2
  name: Ramp List Cards Example
  slug: ramp-list-cards-example
- key_count: 2
  name: Ramp List Transactions Example
  slug: ramp-list-transactions-example
- key_count: 2
  name: Ramp List Users Example
  slug: ramp-list-users-example
finops:
- has_sources: true
  method: derived
  name: Ramp Finops
  primary_unit: user
  service_category: ''
  slug: ramp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ramp.png
json_schemas:
- name: AiIndexMetricRequest
  property_count: 5
  slug: ramp-ai-index-metric-request
- name: AiIndexRequest
  property_count: 2
  slug: ramp-ai-index-request
- name: ApplyBlankCanvasWorkflowEditsRequestBody
  property_count: 5
  slug: ramp-apply-blank-canvas-workflow-edits-request-body
- name: Body_ramp_audit_logs_list
  property_count: 4
  slug: ramp-body-ramp-audit-logs-list
- name: Ramp Card
  property_count: 7
  slug: ramp-card
- name: CompareVendorsRequest
  property_count: 2
  slug: ramp-compare-vendors-request
- name: DraftProcurementRequestRequestBody
  property_count: 17
  slug: ramp-draft-procurement-request-request-body
- name: GetCategorySummaryRequest
  property_count: 2
  slug: ramp-get-category-summary-request
- name: GetCategoryVendorsRequest
  property_count: 5
  slug: ramp-get-category-vendors-request
- name: GetVendorProfileRequest
  property_count: 2
  slug: ramp-get-vendor-profile-request
- name: QueryReportingDatasetRequestBody
  property_count: 8
  slug: ramp-query-reporting-dataset-request-body
- name: ReportingCreateReportMCPRequest
  property_count: 18
  slug: ramp-reporting-create-report-mcprequest
- name: SearchFlightsRequestBody
  property_count: 37
  slug: ramp-search-flights-request-body
- name: Ramp Transaction
  property_count: 11
  slug: ramp-transaction
- name: Ramp User
  property_count: 10
  slug: ramp-user
json_structures:
- name: Ramp Card Structure
  property_count: 0
  slug: ramp-card-structure
- name: Ramp Transaction Structure
  property_count: 0
  slug: ramp-transaction-structure
- name: Ramp User Structure
  property_count: 0
  slug: ramp-user-structure
jsonld:
- class_count: 20
  name: Ramp Context
  property_count: 4
  slug: ramp-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ramp.com over HTTP.
  name: Ramp MCP Server
  slug: ramp
modified: '2026-05-30'
name: Ramp
nav: Providers
network: true
overview: 'Ramp publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Accounts API, Audit Logs API, Bills API, and 14 more. Tagged areas include Finance, Spend Management, Corporate Cards, Expense Management, and Accounts Payable.


  The Ramp catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Ramp''s developer surface includes CLI, changelog, sandbox, getting-started guide, authentication, documentation, signup flow, and 77 more developer resources.'
plans:
- name: Ramp Plans Pricing
  plan_count: 3
  slug: ramp-plans-pricing
- name: Ramp Price Estimates
  plan_count: 0
  slug: ramp-price-estimates
random_paper: 32
rate_limits:
- limit_count: 5
  name: Ramp Rate Limits
  slug: ramp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Ramp — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: ramp-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ramp — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: ramp-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Ramp API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 2
    info: 0
    warn: 4
  slug: ramp-rules
scopes:
- name: Ramp Scopes
  scope_count: 12
  slug: ramp-scopes
  summary_line: 12 scopes · clientCredentials
score:
  band: strong
  composite: 66.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.03
      facet: regulatory
      mean: 19.5
      score: 46.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 62.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.44
  coverage:
    artifact_dirs: 51
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 67.7
    developer_ergonomics: 33.1
    discoverability: 90.0
    operational_transparency: 50.0
  previous_composite: 66.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 68.8
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 46.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/ramp/ramp-2026-06-20T192620.png
security:
- kind: authentication
  name: Ramp Authentication
  slug: ramp-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Ramp Domain Security
  slug: ramp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ramp Vulnerability Disclosure
  slug: ramp-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Ramp Trust Center
  slug: ramp-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, FedRAMP
skill_count: 1
skills:
- name: ramp-list-category-vendors
  slug: ramp-list-category-vendors
  url: https://artifacts.apis.io/ramp/skills/ramp-list-category-vendors.md
slug: ramp
tags:
- Finance
- Spend Management
- Corporate Cards
- Expense Management
- Accounts Payable
- Bill Pay
- Accounting
- Reimbursement
website: https://ramp.com/
---
