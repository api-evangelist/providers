---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 0
  name: DoorLoop Agentic Access
  operation_count: 96
  slug: doorloop-agentic-access
  summary_line: 96 operations · 49 acting
api_count: 2
apis:
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Accounts API from DoorLoop — 2 operation(s) for accounts.
  name: DoorLoop Accounts API
  phrasing_intents:
  - id: get-accounts
    intent: List chart of accounts
    question: What accounts are in my chart of accounts?
  - id: post-account
    intent: Create an account
    question: How do I add a new account to the chart of accounts?
  - id: get-account
    intent: Retrieve an account
    question: How do I look up one account by ID?
  - id: put-account
    intent: Update an account
    question: How do I rename an existing account?
  - id: delete-account
    intent: Delete an account
    question: How do I delete an account from the chart of accounts?
  phrasing_ops: 5
  slug: doorloop-accounts-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Communications API from DoorLoop — 2 operation(s) for communications.
  name: DoorLoop Communications API
  phrasing_intents:
  - id: get-communications
    intent: List communication logs
    question: How do I see all the emails and notes logged in DoorLoop?
  - id: post-communication
    intent: Log an email or note
    question: How do I log an email a broker sent to a client?
  - id: get-communication
    intent: Retrieve one communication log
    question: How do I read the full text of a single communication log entry?
  - id: put-communication
    intent: Update a communication log
    question: How do I correct the subject or body of a communication log?
  - id: delete-communication
    intent: Delete a communication log
    question: How do I remove a communication log entry?
  phrasing_ops: 5
  slug: doorloop-communications-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Expenses API from DoorLoop — 2 operation(s) for expenses.
  name: DoorLoop Expenses API
  phrasing_intents:
  - id: get-expenses
    intent: List expenses
    question: How do I pull all expenses from DoorLoop?
  - id: post-expense
    intent: Record an expense
    question: How do I record a new expense against a pay-from account?
  - id: get-expense
    intent: Retrieve an expense
    question: How do I view one expense by its ID?
  - id: put-expense
    intent: Update an expense
    question: How do I change the lines or date of an existing expense?
  - id: delete-expense
    intent: Delete an expense
    question: How do I remove an expense I recorded by mistake?
  phrasing_ops: 5
  slug: doorloop-expenses-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Files API from DoorLoop — 3 operation(s) for files.
  name: DoorLoop Files API
  phrasing_intents:
  - id: get-files
    intent: List uploaded files
    question: Which files have been uploaded to DoorLoop?
  - id: post-files
    intent: Upload a file
    question: How do I upload a document to a property or contact?
  - id: get-file
    intent: Get a file's metadata
    question: What are the details of a specific uploaded file?
  - id: put-file
    intent: Update a file's metadata
    question: Can I rename an existing file or change its tags?
  - id: delete-file
    intent: Delete a file
    question: How do I delete a file I uploaded?
  - id: download-file
    intent: Download a file
    question: How do I download an uploaded file?
  phrasing_ops: 6
  slug: doorloop-files-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Lease Charges API from DoorLoop — 2 operation(s) for lease charges.
  name: DoorLoop Lease Charges API
  phrasing_intents:
  - id: get-lease-charges
    intent: List lease charges
    question: Which charges are still open on a lease?
  - id: post-lease-charge
    intent: Create a lease charge
    question: How do I bill a tenant for a new charge?
  - id: get-lease-charge
    intent: Retrieve a lease charge
    question: What are the details of one lease charge?
  - id: put-lease-charge
    intent: Update a lease charge
    question: Can I change the lines on an existing lease charge?
  - id: delete-lease-charge
    intent: Delete a lease credit
    question: Can I remove a lease credit?
  phrasing_ops: 5
  slug: doorloop-lease-charges-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Lease Credits API from DoorLoop — 2 operation(s) for lease credits.
  name: DoorLoop Lease Credits API
  phrasing_intents:
  - id: get-lease-credits
    intent: List lease credits
    question: Which lease credits have been issued to a tenant?
  - id: post-lease-credit
    intent: Issue a lease credit
    question: How do I give a tenant a credit against their lease?
  - id: get-lease-credit
    intent: Retrieve a lease credit
    question: What are the details of one lease credit?
  - id: put-lease-credit
    intent: Update a lease credit
    question: Can I change the amount or memo on an existing lease credit?
  - id: delete-lease-credits-leaseCreditId
    intent: Delete a lease credit
    question: How do I remove a lease credit from a tenant's account?
  phrasing_ops: 5
  slug: doorloop-lease-credits-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Lease Payments API from DoorLoop — 2 operation(s) for lease payments.
  name: DoorLoop Lease Payments API
  phrasing_intents:
  - id: get-lease-payments
    intent: List lease payments
    question: How do I see all the rent payments collected for a property?
  - id: post-lease-payment
    intent: Record a lease payment
    question: How do I record a tenant's rent payment in DoorLoop?
  - id: get-lease-payment
    intent: Retrieve a lease payment
    question: How do I look up one rent payment by its ID?
  - id: put-lease-payment
    intent: Update a lease payment
    question: How do I correct the amount on a lease payment I already recorded?
  - id: delete-lease-payment
    intent: Delete a lease payment
    question: How do I remove a rent payment I recorded by mistake?
  phrasing_ops: 5
  slug: doorloop-lease-payments-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Lease Returned Payments API from DoorLoop — 2 operation(s) for lease returned payments.
  name: DoorLoop Lease Returned Payments API
  phrasing_intents:
  - id: get-lease-reversed-payments
    intent: List returned lease payments
    question: Which lease payments were returned to tenants?
  - id: post-lease-reversed-payments
    intent: Record a returned lease payment
    question: How do I mark a lease payment as returned?
  - id: get-lease-reversed-payment
    intent: Retrieve a returned lease payment
    question: What details are on one returned lease payment?
  - id: delete-lease-reversed-payment
    intent: Delete a returned lease payment
    question: Can I remove a returned lease payment record?
  phrasing_ops: 4
  slug: doorloop-lease-returned-payments-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Leases API from DoorLoop — 6 operation(s) for leases.
  name: DoorLoop Leases API
  phrasing_intents:
  - id: get-leases
    intent: List leases
    question: Which leases are active in a portfolio?
  - id: post-leases-full
    intent: Create a complete lease in one call
    question: Can I create a new lease with property, units, term, dates and tenants all in one transaction?
  - id: post-leases-move-in
    intent: Move tenants into a lease
    question: How do I record that tenants moved into a lease?
  - id: post-leases-move-out
    intent: Move tenants out of a lease
    question: How do I record that tenants moved out of a lease?
  - id: get-lease-tenants
    intent: List tenants on leases
    question: Who are the tenants on each active lease?
  - id: get-lease
    intent: Retrieve a lease
    question: What are the dates and status of a specific lease?
  phrasing_ops: 6
  slug: doorloop-leases-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Notes API from DoorLoop — 2 operation(s) for notes.
  name: DoorLoop Notes API
  phrasing_intents:
  - id: get-notes
    intent: List notes
    question: How do I see all the notes attached to a property?
  - id: post-notes
    intent: Create a note
    question: How do I add a note to a property or contact?
  - id: get-note
    intent: Retrieve a note
    question: How do I read one note by its ID?
  - id: put-note
    intent: Update a note
    question: How do I edit the text of an existing note?
  - id: delete-note
    intent: Delete a note
    question: How do I delete a note?
  phrasing_ops: 5
  slug: doorloop-notes-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Owners API from DoorLoop — 2 operation(s) for owners.
  name: DoorLoop Owners API
  phrasing_intents:
  - id: get-owners
    intent: List property owners
    question: Which property owners are on my portfolio?
  - id: post-owner
    intent: Create a property owner
    question: How do I add a new owner to a property?
  - id: get-owner
    intent: Get a property owner
    question: What are the details of one owner?
  - id: put-owner
    intent: Update a property owner
    question: How do I change an owner's management end date?
  - id: delete-owner
    intent: Delete a property owner
    question: How do I remove an owner from a property?
  phrasing_ops: 5
  slug: doorloop-owners-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Portfolios API from DoorLoop — 2 operation(s) for portfolios.
  name: DoorLoop Portfolios API
  phrasing_intents:
  - id: get-property-groups
    intent: List Portfolios
    question: Which Portfolios exist in DoorLoop?
  - id: get-property-group
    intent: Retrieve a Portfolio
    question: How do I look up one Portfolio by ID?
  phrasing_ops: 2
  slug: doorloop-portfolios-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Properties API from DoorLoop — 2 operation(s) for properties.
  name: DoorLoop Properties API
  phrasing_intents:
  - id: get-properties
    intent: List properties
    question: Which properties are in a given portfolio?
  - id: get-property
    intent: Get a property
    question: Can I look up one property by its ID?
  phrasing_ops: 2
  slug: doorloop-properties-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Reports API from DoorLoop — 4 operation(s) for reports.
  name: DoorLoop Reports API
  phrasing_intents:
  - id: get-reports-balance-sheet
    intent: Get a portfolio's balance sheet
    question: What does a portfolio's balance sheet look like under accrual accounting?
  - id: get-reports-cash-flow-statement
    intent: Get a portfolio's cash flow statement
    question: How much cash did a portfolio generate under cash accounting?
  - id: get-reports-profit-and-loss
    intent: Get a portfolio's profit and loss statement
    question: What were a portfolio's revenues and expenses under accrual accounting?
  - id: get-reports-rent-roll
    intent: Get a rent roll report
    question: What are the current rents and leases for a property owner?
  phrasing_ops: 4
  slug: doorloop-reports-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Tasks API from DoorLoop — 3 operation(s) for tasks.
  name: DoorLoop Tasks API
  phrasing_intents:
  - id: get-tasks
    intent: List tasks
    question: What tasks are assigned to me?
  - id: post-task
    intent: Create a task
    question: How do I create a task for a tenant?
  - id: post-task-update
    intent: Post an update on a task
    question: How do I post a comment on a task?
  - id: get-task
    intent: Get a task
    question: What is the status of a specific task?
  - id: put-task
    intent: Update a task
    question: How do I change the assignees on an existing task?
  - id: delete-task
    intent: Delete a task
    question: How do I delete a task?
  phrasing_ops: 6
  slug: doorloop-tasks-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Tenants API from DoorLoop — 2 operation(s) for tenants.
  name: DoorLoop Tenants API
  phrasing_intents:
  - id: get-tenants
    intent: List tenants
    question: How do I find all the tenants in a portfolio?
  - id: post-tenant
    intent: Create a prospect
    question: How do I add a new person to the tenant list before they sign a lease?
  - id: get-tenant
    intent: Retrieve a tenant
    question: What are the details of one tenant?
  - id: put-tenant
    intent: Update a tenant
    question: How do I change a tenant's phone number or email?
  - id: delete-tenant
    intent: Delete a tenant
    question: How do I remove a tenant from the system?
  phrasing_ops: 5
  slug: doorloop-tenants-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Units API from DoorLoop — 2 operation(s) for units.
  name: DoorLoop Units API
  phrasing_intents:
  - id: get-units
    intent: List units
    question: Which units are available in a property?
  - id: put-unit
    intent: Replace a unit's details
    question: How do I update a unit's rent or address?
  - id: get-unit
    intent: Get a unit
    question: What are the details of one unit?
  phrasing_ops: 3
  slug: doorloop-units-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Users API from DoorLoop — 3 operation(s) for users.
  name: DoorLoop Users API
  phrasing_intents:
  - id: get-users
    intent: List all users in the account
    question: Who are all the users in my DoorLoop account?
  - id: get-current-user
    intent: Get the user who created the API key
    question: Which user created the API key I'm using?
  - id: get-user
    intent: Retrieve a user by ID
    question: How do I fetch one user's details by their ID?
  phrasing_ops: 3
  slug: doorloop-users-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Vendor Bills API from DoorLoop — 2 operation(s) for vendor bills.
  name: DoorLoop Vendor Bills API
  phrasing_intents:
  - id: get-vendor-bills
    intent: List vendor bills
    question: Which vendor bills are still open?
  - id: post-vendor-bill
    intent: Create a vendor bill
    question: How do I record a new bill from a vendor?
  - id: get-vendor-bill
    intent: Retrieve a vendor bill
    question: What are the details of one vendor bill?
  - id: put-vendor-bill
    intent: Update a vendor bill
    question: Can I change the lines or due date of an existing vendor bill?
  - id: delete-vendor-bill
    intent: Delete a vendor bill
    question: How do I delete a vendor bill?
  phrasing_ops: 5
  slug: doorloop-vendor-bills-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Vendor Credits API from DoorLoop — 2 operation(s) for vendor credits.
  name: DoorLoop Vendor Credits API
  phrasing_intents:
  - id: get-vendor-credits
    intent: List vendor credits
    question: Which vendor credits have open balances?
  - id: post-vendor-credit
    intent: Create a vendor credit
    question: How do I issue a credit to a vendor?
  - id: get-vendor-credit
    intent: Get a vendor credit
    question: What are the details of one vendor credit?
  - id: put-vendor-credit
    intent: Update a vendor credit
    question: Can I change the due date on an existing vendor credit?
  - id: delete-vendor-Credit
    intent: Delete a vendor credit
    question: How do I delete a vendor credit?
  phrasing_ops: 5
  slug: doorloop-vendor-credits-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Vendors API from DoorLoop — 2 operation(s) for vendors.
  name: DoorLoop Vendors API
  phrasing_intents:
  - id: get-vendors
    intent: List vendors
    question: Which vendors are set up in DoorLoop?
  - id: post-vendor
    intent: Create a vendor
    question: How do I add a new vendor?
  - id: get-vendor
    intent: Retrieve a vendor
    question: What are the details of a vendor?
  - id: put-vendor
    intent: Update a vendor
    question: How do I change a vendor's name or phone number?
  - id: delete-vendor
    intent: Delete a vendor
    question: How do I remove a vendor?
  phrasing_ops: 5
  slug: doorloop-vendors-api
artifact_total: 55
common:
- group: agent
  href: https://artifacts.apis.io/doorloop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/doorloop/conventions/doorloop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/doorloop-conventions.yml
- group: auth
  href: https://artifacts.apis.io/doorloop/well-known/doorloop-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doorloop-support-security.txt
- group: other
  href: https://artifacts.apis.io/doorloop/capabilities/doorloop-capability-edges.yml
  title: DoorLoop Business Capability Map
  type: CapabilityMap
  url: capabilities/doorloop-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/doorloop/agentic-access/doorloop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/doorloop-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/doorloop/rules/doorloop-rules.yml
  title: ''
  type: Spectral
  url: rules/doorloop-rules.yml
- group: design
  href: https://artifacts.apis.io/doorloop/json-ld/doorloop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/doorloop-context.jsonld
- group: design
  href: https://artifacts.apis.io/doorloop/vocabulary/doorloop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/doorloop-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/doorloop/data-model/doorloop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/doorloop-data-model.yml
- group: design
  href: https://artifacts.apis.io/doorloop/errors/doorloop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/doorloop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/doorloop/conformance/doorloop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doorloop-conformance.yml
- group: agent
  href: https://artifacts.apis.io/doorloop/llms/doorloop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doorloop-llms.txt
- group: agent
  href: https://artifacts.apis.io/doorloop/mcp/doorloop-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/doorloop-mcp.yml
- group: auth
  href: https://artifacts.apis.io/doorloop/well-known/doorloop-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doorloop-status-security.txt
- group: agent
  href: https://artifacts.apis.io/doorloop/well-known/doorloop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doorloop-well-known.yml
- group: other
  href: https://artifacts.apis.io/doorloop/hosts/doorloop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doorloop-hosts.yml
- group: build
  href: https://artifacts.apis.io/doorloop/integrations/doorloop-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/doorloop-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/doorloop/vendors/doorloop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doorloop-vendors.yml
- group: build
  href: https://artifacts.apis.io/doorloop/packages/doorloop-packages.yml
  title: ''
  type: SDKs
  url: packages/doorloop-packages.yml
- group: build
  href: https://artifacts.apis.io/doorloop/packages/doorloop-packages.yml
  title: ''
  type: Packages
  url: packages/doorloop-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.doorloop.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://support.doorloop.com/en/
- group: auth
  title: ''
  type: Security
  url: https://www.doorloop.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.doorloop.com/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.doorloop.com/press
- group: start
  title: ''
  type: Login
  url: https://www.doorloop.com/login
- group: auth
  href: https://artifacts.apis.io/doorloop/authentication/doorloop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doorloop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/doorloop/security/doorloop-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/doorloop-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/doorloop/security/doorloop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doorloop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.doorloop.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.doorloop.com/reference/introduction
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/mezbahalam/doorloop
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/doorloop/
- group: company
  title: ''
  type: Blog
  url: https://www.doorloop.com/blogs/doorloop
- group: commercial
  title: ''
  type: Pricing
  url: https://www.doorloop.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.doorloop.com
- group: other
  title: ''
  type: X
  url: https://x.com/doorloopapp
- group: commercial
  href: https://artifacts.apis.io/doorloop/plans/doorloop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doorloop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/doorloop/rate-limits/doorloop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doorloop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/doorloop/finops/doorloop-finops.yml
  title: ''
  type: FinOps
  url: finops/doorloop-finops.yml
coverage:
  checked: '2026-12-08'
  detail: The DoorLoop website provides no API documentation or machine-readable spec.
  evidence:
  - status: 200
    url: https://www.doorloop.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: DoorLoop is property management software with a REST API for managing properties, units, leases, rent collection, maintenance requests, accounting, and tenant communication. The API provides two-way access to read and write data across nearly every DoorLoop feature, with predictable resource-oriented URLs, JSON-encoded request and response bodies, and standard HTTP response codes. API access is included on the Premium plan.
finops:
- has_sources: true
  method: derived
  name: DoorLoop Finops
  primary_unit: unit
  service_category: ''
  slug: doorloop-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/doorloop.png
json_schemas:
- name: Account
  property_count: 5
  slug: doorloop-account
- name: communication
  property_count: 17
  slug: doorloop-communication
- name: expense
  property_count: 11
  slug: doorloop-expense
- name: file
  property_count: 10
  slug: doorloop-file
- name: fullLeaseCreateRequest
  property_count: 18
  slug: doorloop-full-lease-create-request
- name: Lease-Payment
  property_count: 21
  slug: doorloop-lease-payment
- name: leaseReversedPayment
  property_count: 7
  slug: doorloop-lease-reversed-payment
- name: journalEntry
  property_count: 6
  slug: doorloop-lease-transaction
- name: mongoId
  property_count: 0
  slug: doorloop-mongo-id
- name: note
  property_count: 7
  slug: doorloop-note
- name: owner
  property_count: 22
  slug: doorloop-owner
- name: profitAndLossReportItem
  property_count: 2
  slug: doorloop-profit-and-loss-report-item
- name: propertyGroup
  property_count: 3
  slug: doorloop-property-group
- name: property
  property_count: 12
  slug: doorloop-property
- name: task
  property_count: 21
  slug: doorloop-task
- name: tenant
  property_count: 25
  slug: doorloop-tenant
- name: unit
  property_count: 15
  slug: doorloop-unit
- name: user
  property_count: 23
  slug: doorloop-user
- name: vendor
  property_count: 23
  slug: doorloop-vendor
- name: vendorTransaction
  property_count: 10
  slug: doorloop-vendor-transaction
jsonld:
- class_count: 31
  name: Doorloop Context
  property_count: 150
  slug: doorloop-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.doorloop.com over HTTP.
  name: DoorLoop MCP Server
  slug: doorloop
modified: '2026-06-13'
name: DoorLoop
nav: Providers
network: true
overview: 'DoorLoop publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Accounts API, Communications API, Expenses API, and 18 more. Tagged areas include Property Management, Real Estate, Leases, Rent Collection, and Maintenance.


  The DoorLoop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DoorLoop''s developer surface includes support, authentication, documentation, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: DoorLoop Plans Pricing
  plan_count: 3
  slug: doorloop-plans-pricing
- name: DoorLoop Price Estimates
  plan_count: 0
  slug: doorloop-price-estimates
random_paper: 38
rate_limits:
- limit_count: 1
  name: DoorLoop Rate Limits
  slug: doorloop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: DoorLoop API Rules
  rule_count: 68
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 13
  slug: doorloop-rules
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.15
  coverage:
    artifact_dirs: 36
    catalog_earned: 79.8
    catalog_earned_first_party: 12.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 85.9
    developer_ergonomics: 41.2
    discoverability: 86.7
    operational_transparency: 33.3
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 21
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/doorloop/doorloop-2026-06-20T180153.png
security:
- kind: authentication
  name: DoorLoop Authentication
  slug: doorloop-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: DoorLoop Domain Security
  slug: doorloop-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DoorLoop Vulnerability Disclosure
  slug: doorloop-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: doorloop-create-and-retrieve-expense
  slug: doorloop-create-and-retrieve-expense
  url: https://artifacts.apis.io/doorloop/skills/doorloop-create-and-retrieve-expense.md
- name: doorloop-create-and-retrieve-vendor
  slug: doorloop-create-and-retrieve-vendor
  url: https://artifacts.apis.io/doorloop/skills/doorloop-create-and-retrieve-vendor.md
- name: doorloop-lease-charge-crud
  slug: doorloop-lease-charge-crud
  url: https://artifacts.apis.io/doorloop/skills/doorloop-lease-charge-crud.md
slug: doorloop
tags:
- Property Management
- Real Estate
- Leases
- Rent Collection
- Maintenance
- Accounting
- Tenant Communication
website: https://www.doorloop.com
---
