---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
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
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 226
  human_in_the_loop: 2
  name: Agave Agentic Access
  operation_count: 438
  slug: agave-agentic-access
  summary_line: 438 operations · 226 acting · 2 human-in-the-loop
api_count: 18
apis:
- description: 'Agave Link is a front-end component that enables users to select source systems, authenticate with their construction software accounts, and share data with your application, handling OAuth flows for '
  name: Agave Link Component
  slug: agave-link
- description: Agave File Manager is a front-end component that allows users to pick files and folders from linked construction software accounts to share with your application.
  name: Agave File Manager Component
  slug: agave-file-manager
- baseURL: https://api.agaveapi.com
  baseurl_source: declared
  description: Project budget and cost management resources.
  name: Agave Budgets API
  phrasing_intents:
  - id: listBudgets
    intent: List budget line items for a project
    question: How do I see the budget line items for a construction project?
  phrasing_ops: 1
  slug: agave-budgets-api
- baseURL: https://api.agaveapi.com
  baseurl_source: declared
  description: Prime contracts and commitment management.
  name: Agave Contracts API
  phrasing_intents:
  - id: listContracts
    intent: List prime contracts
    question: What prime contracts are set up in my source system?
  phrasing_ops: 1
  slug: agave-contracts-api
- baseURL: https://api.agaveapi.com
  baseurl_source: declared
  description: Job cost codes and cost types.
  name: Agave Cost Codes API
  phrasing_intents:
  - id: listCostCodes
    intent: List job cost codes
    question: What cost codes are set up for a project?
  phrasing_ops: 1
  slug: agave-cost-codes-api
- baseURL: https://api.agaveapi.com
  baseurl_source: declared
  description: Employee records and workforce management.
  name: Agave Employees API
  phrasing_intents:
  - id: listEmployees
    intent: List employees from a source system
    question: How do I pull employee records from a connected construction accounting system?
  phrasing_ops: 1
  slug: agave-employees-api
- baseURL: https://api.agaveapi.com
  baseurl_source: declared
  description: Accounts payable invoices and billing.
  name: Agave Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List accounts payable invoices
    question: How do I pull the bills I owe from my accounting system?
  - id: createInvoice
    intent: Create an accounts payable invoice
    question: How do I record a new bill from a vendor?
  phrasing_ops: 2
  slug: agave-invoices-api
- baseURL: https://api.agaveapi.com
  baseurl_source: declared
  description: Agave Link session management for user authentication.
  name: Agave Link Sessions API
  phrasing_intents:
  - id: createLinkSession
    intent: Start a link session for a source system
    question: How do I get a user's accounting system linked to Agave?
  phrasing_ops: 1
  slug: agave-link-sessions-api
- baseURL: https://api.agaveapi.com
  baseurl_source: declared
  description: Construction project management resources.
  name: Agave Projects API
  phrasing_intents:
  - id: listProjects
    intent: List construction projects
    question: Which construction projects are set up in my accounting system?
  - id: getProject
    intent: Get a construction project
    question: How do I look up one construction project by ID?
  phrasing_ops: 2
  slug: agave-projects-api
- baseURL: https://api.agaveapi.com
  baseurl_source: declared
  description: Employee timesheet and labor tracking.
  name: Agave Timesheets API
  phrasing_intents:
  - id: listTimesheets
    intent: List employee timesheets
    question: How do I pull employee timesheets from a linked accounting system?
  phrasing_ops: 1
  slug: agave-timesheets-api
- baseURL: https://api.agaveapi.com
  baseurl_source: declared
  description: Vendor and subcontractor management.
  name: Agave Vendors API
  phrasing_intents:
  - id: listVendors
    intent: List vendors and subcontractors
    question: Which vendors and subcontractors are in my source accounting system?
  phrasing_ops: 1
  slug: agave-vendors-api
- baseURL: https://api.agaveapi.com
  baseurl_source: declared
  description: Common resources in the Agave unified construction API.
  name: Agave Common API
  phrasing_intents:
  - id: getPing
    intent: Ping the Agave Link service
    question: Is the Agave Link service up and responding?
  - id: postLinkTokenCreate
    intent: Create a link token
    question: How do I get a link token for a user to connect their bank account?
  - id: postLinkTokenExchange
    intent: Exchange a link token for a connection
    question: How do I turn a link token into a connected account?
  - id: postLinkSessions
    intent: Create a link session (Link Mode)
    question: Can I create a link session so people can connect their bank accounts?
  - id: getLinkSessions
    intent: List active link sessions
    question: Which account linking sessions are currently active?
  - id: postLinkSessionsXxxExtend
    intent: Extend a link session
    question: Can I extend an existing link session?
  - id: postLinkSessionsXxxExpire
    intent: Expire a link session
    question: How do I close an account linking session early?
  - id: getLinkAccount
    intent: Get the linked account
    question: Which bank account is my user linked to?
  phrasing_ops: 30
  slug: agave-common-api
- baseURL: https://api.agaveapi.com
  baseurl_source: declared
  description: Customer Management resources in the Agave unified construction API.
  name: Agave Customer Management API
  phrasing_intents:
  - id: getActivities
    intent: List customer activities
    question: What activities have been logged for a customer?
  - id: postActivities
    intent: Log a new activity
    question: How do I record a new activity against a customer?
  - id: getActivitiesByActivityId
    intent: Show a customer activity
    question: What details are on a specific customer activity?
  - id: putActivitiesByActivityId
    intent: Update a customer activity
    question: Can I edit an activity I already logged?
  - id: deleteActivitiesByActivityId
    intent: Delete a customer activity
    question: Can I remove an old activity from a customer's record?
  - id: postActivitiesByActivityIdAttachments
    intent: Attach a file to an activity
    question: How do I attach a document to a customer activity?
  - id: getAppointments
    intent: List customer appointments
    question: What appointments are scheduled for a customer?
  - id: getAppointmentsByAppointmentId
    intent: Show a customer appointment
    question: What are the details of a specific customer appointment?
  phrasing_ops: 20
  slug: agave-customer-management-api
- baseURL: https://api.agaveapi.com
  baseurl_source: declared
  description: File Management resources in the Agave unified construction API.
  name: Agave File Management API
  phrasing_intents:
  - id: getRootFolder
    intent: List the root folder
    question: What is the root folder of my Agave file storage?
  - id: getFoldersByFolderId
    intent: Show a folder
    question: How do I look up a folder by its ID?
  - id: putFoldersByFolderId
    intent: Rename or update a folder
    question: Can I rename a folder or change its details?
  - id: deleteFoldersByFolderId
    intent: Delete a folder
    question: How do I delete a folder?
  - id: postFolders
    intent: Create a folder
    question: How do I create a new folder in my storage?
  - id: getFoldersByFolderIdFiles
    intent: List files in a folder
    question: Which files are inside a particular folder?
  - id: postFoldersByFolderIdFiles
    intent: Upload a file to a folder
    question: How do I upload a file into a folder?
  - id: getFilesByFileId
    intent: Show a file
    question: How do I look up a file by its ID?
  phrasing_ops: 21
  slug: agave-file-management-api
- baseURL: https://api.agaveapi.com
  baseurl_source: declared
  description: Financials Management resources in the Agave unified construction API.
  name: Agave Financials Management API
  slug: agave-financials-management-api
- baseURL: https://api.agaveapi.com
  baseurl_source: declared
  description: Project Management resources in the Agave unified construction API.
  name: Agave Project Management API
  phrasing_intents:
  - id: getProjects
    intent: List projects
    question: Which construction projects exist in our Agave account?
  - id: postProjects
    intent: Create a construction project
    question: How do I create a new construction project?
  - id: getProjectsByProjectId
    intent: Show a construction project
    question: What are the details of one construction project?
  - id: putProjectsByProjectId
    intent: Update a construction project
    question: Can I change the name or status of an existing project?
  - id: deleteProjectsByProjectId
    intent: Delete a construction project
    question: How do I delete a construction project?
  - id: getChecklists
    intent: List checklists
    question: Which checklists are available?
  - id: getChecklistsByChecklistId
    intent: Show a checklist
    question: What does one checklist contain?
  - id: getChecklistTemplates
    intent: List checklist templates
    question: What checklist templates can I reuse?
  phrasing_ops: 73
  slug: agave-project-management-api
- baseURL: https://api.agaveapi.com
  baseurl_source: declared
  description: Service Management resources in the Agave unified construction API.
  name: Agave Service Management API
  phrasing_intents:
  - id: getJobs
    intent: List construction jobs
    question: Which construction jobs are open on my Agave account?
  - id: getJobsByJobId
    intent: Show a construction job
    question: What are the details of a specific construction job?
  - id: getWorkOrders
    intent: List work orders
    question: Which work orders have been issued for my jobs?
  - id: postWorkOrders
    intent: Create a work order
    question: How do I create a new work order for a job?
  - id: getWorkOrdersByWorkOrderId
    intent: Show a work order
    question: What are the details of a specific work order?
  - id: putWorkOrdersByWorkOrderId
    intent: Update a work order
    question: How do I change the status of an existing work order?
  - id: deleteWorkOrdersByWorkOrderId
    intent: Delete a work order
    question: How do I cancel a work order I issued by mistake?
  - id: getServiceSites
    intent: List service sites
    question: Which service sites are registered on my account?
  phrasing_ops: 12
  slug: agave-service-management-api
- baseURL: https://api.agaveapi.com
  baseurl_source: declared
  description: Webhooks resources in the Agave unified construction API.
  name: Agave Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are configured on my account?
  - id: postWebhooks
    intent: Create a webhook
    question: How do I send a webhook to a URL when a payment is captured?
  - id: getWebhooksByWebhookId
    intent: Show a webhook
    question: What URL and events does a specific webhook send to?
  - id: deleteWebhooksByWebhookId
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 4
  slug: agave-webhooks-api
artifact_total: 125
asyncapis:
- description: ''
  name: Agave Webhooks
  slug: agave-webhooks
collections:
- collection_type: open
  name: Agave Unified Construction Budgets API
  slug: open-agave-budgets-api
- collection_type: open
  name: Agave Unified Construction Budgets Contracts API
  slug: open-agave-contracts-api
- collection_type: open
  name: Agave Unified Construction Budgets Cost Codes API
  slug: open-agave-cost-codes-api
- collection_type: open
  name: Agave Unified Construction Budgets Employees API
  slug: open-agave-employees-api
- collection_type: open
  name: Agave Unified Construction Budgets Invoices API
  slug: open-agave-invoices-api
- collection_type: open
  name: Agave Unified Construction Budgets Link Sessions API
  slug: open-agave-link-sessions-api
- collection_type: open
  name: Agave Unified Construction Budgets Projects API
  slug: open-agave-projects-api
- collection_type: open
  name: Agave Unified Construction Budgets Timesheets API
  slug: open-agave-timesheets-api
- collection_type: open
  name: Agave Unified Construction API
  slug: open-agave-unified-api
- collection_type: open
  name: Agave Unified Construction Budgets Vendors API
  slug: open-agave-vendors-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/agave/overview
- group: commercial
  href: https://artifacts.apis.io/agave/finops/agave-finops.yml
  title: ''
  type: FinOps
  url: finops/agave-finops.yml
- group: agent
  href: https://artifacts.apis.io/agave/agentic-access/agave-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agave-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/agave/security/agave-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/agave-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/agave/security/agave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agave-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/agave/authentication/agave-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agave-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agave-api
- group: start
  title: ''
  type: Portal
  url: https://docs.agaveapi.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agaveapi.com/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://docs.agaveapi.com/agave-api/identifiers
- group: commercial
  title: ''
  type: Pricing
  url: https://useagave.com/pricing
- group: auth
  title: ''
  type: Security
  url: https://security.agaveapi.com/
- group: company
  title: ''
  type: Partners
  url: https://useagave.com/partner-hub
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agave-api
- group: build
  href: https://artifacts.apis.io/agave/packages/agave-packages.yml
  title: Agave client libraries (1 npm package, 1 unpinned CDN script - both first-party)
  type: SDKs
  url: packages/agave-packages.yml
- group: build
  title: React SDK (archived)
  type: SDKs
  url: https://github.com/agave-api/react-agave-link
- group: docs
  href: https://artifacts.apis.io/agave/openapi/_ae-authored/agave-unified-api-from-postman-openapi.yml
  title: Agave Unified Construction API (derived from Agave's published Postman collection)
  type: OpenAPI
  url: openapi/_ae-authored/agave-unified-api-from-postman-openapi.yml
- group: docs
  href: https://artifacts.apis.io/agave/openapi/_ae-authored/agave-unified-api-openapi.yml
  title: Agave Unified Construction API (API Evangelist, from documentation)
  type: OpenAPI
  url: openapi/_ae-authored/agave-unified-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-budget-list-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-budget-list-schema.json
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-budget-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-budget-schema.json
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-contract-list-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-contract-list-schema.json
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-contract-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-contract-schema.json
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-cost-code-list-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-cost-code-list-schema.json
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-cost-code-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-cost-code-schema.json
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-employee-list-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-employee-list-schema.json
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-employee-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-employee-schema.json
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-invoice-list-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-invoice-list-schema.json
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-invoice-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-invoice-request-schema.json
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-invoice-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-invoice-schema.json
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-link-session-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-link-session-request-schema.json
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-link-session-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-link-session-schema.json
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-project-list-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-project-list-schema.json
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-project-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-project-schema.json
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-timesheet-list-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-timesheet-list-schema.json
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-timesheet-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-timesheet-schema.json
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-vendor-list-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-vendor-list-schema.json
- group: docs
  href: https://artifacts.apis.io/agave/json-schema/unified-api-vendor-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unified-api-vendor-schema.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-budget-list-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-budget-list-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-budget-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-budget-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-contract-list-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-contract-list-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-contract-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-contract-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-cost-code-list-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-cost-code-list-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-cost-code-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-cost-code-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-employee-list-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-employee-list-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-employee-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-employee-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-invoice-list-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-invoice-list-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-invoice-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-invoice-request-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-invoice-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-invoice-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-link-session-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-link-session-request-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-link-session-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-link-session-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-project-list-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-project-list-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-project-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-project-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-timesheet-list-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-timesheet-list-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-timesheet-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-timesheet-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-vendor-list-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-vendor-list-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-structure/unified-api-vendor-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/unified-api-vendor-structure.json
- group: design
  href: https://artifacts.apis.io/agave/json-ld/agave-unified-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agave-unified-context.jsonld
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-budget-example.json
  title: ''
  type: Examples
  url: examples/unified-api-budget-example.json
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-budget-list-example.json
  title: ''
  type: Examples
  url: examples/unified-api-budget-list-example.json
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-contract-example.json
  title: ''
  type: Examples
  url: examples/unified-api-contract-example.json
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-contract-list-example.json
  title: ''
  type: Examples
  url: examples/unified-api-contract-list-example.json
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-cost-code-example.json
  title: ''
  type: Examples
  url: examples/unified-api-cost-code-example.json
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-cost-code-list-example.json
  title: ''
  type: Examples
  url: examples/unified-api-cost-code-list-example.json
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-employee-example.json
  title: ''
  type: Examples
  url: examples/unified-api-employee-example.json
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-employee-list-example.json
  title: ''
  type: Examples
  url: examples/unified-api-employee-list-example.json
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-invoice-example.json
  title: ''
  type: Examples
  url: examples/unified-api-invoice-example.json
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-invoice-list-example.json
  title: ''
  type: Examples
  url: examples/unified-api-invoice-list-example.json
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-invoice-request-example.json
  title: ''
  type: Examples
  url: examples/unified-api-invoice-request-example.json
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-link-session-example.json
  title: ''
  type: Examples
  url: examples/unified-api-link-session-example.json
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-link-session-request-example.json
  title: ''
  type: Examples
  url: examples/unified-api-link-session-request-example.json
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-project-example.json
  title: ''
  type: Examples
  url: examples/unified-api-project-example.json
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-project-list-example.json
  title: ''
  type: Examples
  url: examples/unified-api-project-list-example.json
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-timesheet-example.json
  title: ''
  type: Examples
  url: examples/unified-api-timesheet-example.json
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-timesheet-list-example.json
  title: ''
  type: Examples
  url: examples/unified-api-timesheet-list-example.json
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-vendor-example.json
  title: ''
  type: Examples
  url: examples/unified-api-vendor-example.json
- group: build
  href: https://artifacts.apis.io/agave/examples/unified-api-vendor-list-example.json
  title: ''
  type: Examples
  url: examples/unified-api-vendor-list-example.json
- group: design
  href: https://artifacts.apis.io/agave/rules/agave-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/agave-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/agave/vocabulary/agave-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/agave-vocabulary.yaml
- group: company
  title: ''
  type: Blog
  url: https://useagave.com/blog
- group: build
  href: https://artifacts.apis.io/agave/packages/agave-packages.yml
  title: ''
  type: Packages
  url: packages/agave-packages.yml
- group: agent
  href: https://artifacts.apis.io/agave/well-known/agave-well-known.yml
  title: /.well-known/ probe - no document served on any Agave host (403 on the API host, 404 elsewhere)
  type: WellKnownProbe
  url: well-known/agave-well-known.yml
- group: agent
  href: https://artifacts.apis.io/agave/mcp/agave-mcp.yml
  title: Agave MCP - shipped product, endpoint not published
  type: MCPServer
  url: mcp/agave-mcp.yml
- group: build
  href: https://artifacts.apis.io/agave/mcp/agave-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/agave-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agave/llms/agave-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agave-llms.txt
- group: other
  href: https://artifacts.apis.io/agave/overlays/agave-unified-api-from-postman-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agave-unified-api-from-postman-overlay.yaml
- group: design
  href: https://artifacts.apis.io/agave/conformance/agave-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agave-conformance.yml
- group: auth
  title: Agave security and compliance portal - SOC 2, GDPR
  type: Compliance
  url: https://security.agaveapi.com/
- group: design
  href: https://artifacts.apis.io/agave/errors/agave-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agave-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agave/lifecycle/agave-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agave-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.agaveapi.com
- group: operate
  href: https://artifacts.apis.io/agave/changelog/agave-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agave-changelog.yml
- group: operate
  title: Agave Product Updates
  type: ChangeLog
  url: https://useagave.com/product-updates
- group: design
  href: https://artifacts.apis.io/agave/conventions/agave-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agave-conventions.yml
- group: design
  href: https://artifacts.apis.io/agave/conventions/agave-conventions.yml
  title: Idempotency - enforced (409 on a repeated key) but the header name is not published
  type: Idempotency
  url: conventions/agave-conventions.yml
- group: operate
  href: https://artifacts.apis.io/agave/rate-limits/agave-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agave-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agave/plans/agave-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agave-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/agave/sandbox/agave-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/agave-sandbox.yml
- group: design
  href: https://artifacts.apis.io/agave/components/agave-components.yml
  title: ''
  type: Components
  url: components/agave-components.yml
- group: design
  href: https://artifacts.apis.io/agave/data-model/agave-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agave-data-model.yml
- group: design
  href: https://artifacts.apis.io/agave/asyncapi/agave-webhooks.yml
  title: Agave webhooks - 7 of 100+ source systems, unsigned delivery
  type: Webhooks
  url: asyncapi/agave-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/agave/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: Agave Postman Collection (437 requests) - Agave's only machine-readable contract
  type: Postman
  url: https://docs.agaveapi.com/agave-api/postman-collection
- group: build
  href: https://artifacts.apis.io/agave/collections/agave-api-provider.postman_collection.json
  title: Agave-published Postman collection, saved verbatim
  type: PostmanCollection
  url: collections/agave-api-provider.postman_collection.json
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agaveapi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.agaveapi.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.agaveapi.com/reference
- group: operate
  title: Agave API support
  type: Support
  url: mailto:api-support@agaveapi.com
- group: start
  title: ''
  type: SignUp
  url: https://useagave.com/get-access
- group: start
  title: ''
  type: Login
  url: https://app.agaveapi.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://useagave.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://useagave.com/privacy
- group: company
  title: ''
  type: Website
  url: https://useagave.com
- group: build
  title: Agave source-system integrations
  type: Integrations
  url: https://useagave.com/integrations
- group: commercial
  href: https://artifacts.apis.io/agave/terms/agave-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agave-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agave/privacy/agave-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agave-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agave/eligibility/agave-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agave-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agave/ai-preferences/agave-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agave-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agave/data-license/agave-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agave-data-license.yml
created: '2025-03-01'
description: Agave is a unified API platform for the construction industry, enabling software companies and contractors to read and write data across 100+ construction and accounting software systems including Procore, Autodesk Build, QuickBooks, Sage, Viewpoint, and more.
examples:
- key_count: 8
  name: Unified Api Budget Example
  slug: unified-api-budget-example
- key_count: 3
  name: Unified Api Budget List Example
  slug: unified-api-budget-list-example
- key_count: 8
  name: Unified Api Contract Example
  slug: unified-api-contract-example
- key_count: 3
  name: Unified Api Contract List Example
  slug: unified-api-contract-list-example
- key_count: 5
  name: Unified Api Cost Code Example
  slug: unified-api-cost-code-example
- key_count: 3
  name: Unified Api Cost Code List Example
  slug: unified-api-cost-code-list-example
- key_count: 7
  name: Unified Api Employee Example
  slug: unified-api-employee-example
- key_count: 3
  name: Unified Api Employee List Example
  slug: unified-api-employee-list-example
- key_count: 8
  name: Unified Api Invoice Example
  slug: unified-api-invoice-example
- key_count: 3
  name: Unified Api Invoice List Example
  slug: unified-api-invoice-list-example
- key_count: 5
  name: Unified Api Invoice Request Example
  slug: unified-api-invoice-request-example
- key_count: 3
  name: Unified Api Link Session Example
  slug: unified-api-link-session-example
- key_count: 2
  name: Unified Api Link Session Request Example
  slug: unified-api-link-session-request-example
- key_count: 11
  name: Unified Api Project Example
  slug: unified-api-project-example
- key_count: 3
  name: Unified Api Project List Example
  slug: unified-api-project-list-example
- key_count: 8
  name: Unified Api Timesheet Example
  slug: unified-api-timesheet-example
- key_count: 3
  name: Unified Api Timesheet List Example
  slug: unified-api-timesheet-list-example
- key_count: 7
  name: Unified Api Vendor Example
  slug: unified-api-vendor-example
- key_count: 3
  name: Unified Api Vendor List Example
  slug: unified-api-vendor-list-example
features:
- description: Single REST API to read and write data across 100+ construction and accounting software systems with normalized data models.
  name: Unified Construction API
- description: Pre-built front-end component for user authentication that handles OAuth flows for all supported construction software platforms.
  name: Agave Link Authentication
- description: Automatic synchronization of jobs, financials, timesheets, and cost data between field systems and ERP platforms.
  name: ERP Sync
- description: AI-powered invoice capture, job matching, cost code coding, approval routing, and ERP sync for accounts payable workflows.
  name: AP Invoice Automation
- description: Direct passthrough of requests to source system APIs with Agave handling authentication and protocol translation.
  name: Passthrough Requests
- description: Real-time webhook notifications for data changes in connected construction software systems.
  name: Webhooks
- description: Sandbox mode for testing integrations without affecting production data in connected systems.
  name: Sandbox Environments
- description: Pre-built front-end component for browsing and selecting files from connected construction document storage systems.
  name: Agave File Manager
finops:
- has_sources: true
  method: derived
  name: Agave Finops
  primary_unit: ''
  service_category: ''
  slug: agave-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agave.png
integrations:
- description: Full read/write integration with Procore for projects, budgets, contracts, commitments, and documents.
  name: Procore
- description: Integration with Autodesk Build for project management and document storage.
  name: Autodesk Build
- description: Integration with QuickBooks Online for job costing, invoices, and financial data.
  name: QuickBooks Online
- description: Integration with Sage 100 Contractor for construction job costing and accounting.
  name: Sage 100 Contractor
- description: Integration with Sage Intacct cloud ERP for construction financial management.
  name: Sage Intacct
- description: Integration with Viewpoint Vista for construction ERP including SQL-based data access.
  name: Viewpoint Vista
- description: Integration with ServiceTitan for field service management and job costing.
  name: ServiceTitan
- description: Integration with Acumatica cloud ERP for construction financial management.
  name: Acumatica
- description: Integration with Foundation construction accounting software.
  name: Foundation
- description: Integration with CMiC enterprise construction ERP platform.
  name: CMiC
json_schemas:
- name: BudgetList
  property_count: 3
  slug: unified-api-budget-list
- name: Budget
  property_count: 8
  slug: unified-api-budget
- name: ContractList
  property_count: 3
  slug: unified-api-contract-list
- name: Contract
  property_count: 8
  slug: unified-api-contract
- name: CostCodeList
  property_count: 3
  slug: unified-api-cost-code-list
- name: CostCode
  property_count: 5
  slug: unified-api-cost-code
- name: EmployeeList
  property_count: 3
  slug: unified-api-employee-list
- name: Employee
  property_count: 7
  slug: unified-api-employee
- name: InvoiceList
  property_count: 3
  slug: unified-api-invoice-list
- name: InvoiceRequest
  property_count: 5
  slug: unified-api-invoice-request
- name: Invoice
  property_count: 8
  slug: unified-api-invoice
- name: LinkSessionRequest
  property_count: 2
  slug: unified-api-link-session-request
- name: LinkSession
  property_count: 3
  slug: unified-api-link-session
- name: ProjectList
  property_count: 3
  slug: unified-api-project-list
- name: Project
  property_count: 11
  slug: unified-api-project
- name: TimesheetList
  property_count: 3
  slug: unified-api-timesheet-list
- name: Timesheet
  property_count: 8
  slug: unified-api-timesheet
- name: VendorList
  property_count: 3
  slug: unified-api-vendor-list
- name: Vendor
  property_count: 7
  slug: unified-api-vendor
json_structures:
- name: Unified Api Budget List Structure
  property_count: 3
  slug: unified-api-budget-list-structure
- name: Unified Api Budget Structure
  property_count: 8
  slug: unified-api-budget-structure
- name: Unified Api Contract List Structure
  property_count: 3
  slug: unified-api-contract-list-structure
- name: Unified Api Contract Structure
  property_count: 8
  slug: unified-api-contract-structure
- name: Unified Api Cost Code List Structure
  property_count: 3
  slug: unified-api-cost-code-list-structure
- name: Unified Api Cost Code Structure
  property_count: 5
  slug: unified-api-cost-code-structure
- name: Unified Api Employee List Structure
  property_count: 3
  slug: unified-api-employee-list-structure
- name: Unified Api Employee Structure
  property_count: 7
  slug: unified-api-employee-structure
- name: Unified Api Invoice List Structure
  property_count: 3
  slug: unified-api-invoice-list-structure
- name: Unified Api Invoice Request Structure
  property_count: 5
  slug: unified-api-invoice-request-structure
- name: Unified Api Invoice Structure
  property_count: 8
  slug: unified-api-invoice-structure
- name: Unified Api Link Session Request Structure
  property_count: 2
  slug: unified-api-link-session-request-structure
- name: Unified Api Link Session Structure
  property_count: 3
  slug: unified-api-link-session-structure
- name: Unified Api Project List Structure
  property_count: 3
  slug: unified-api-project-list-structure
- name: Unified Api Project Structure
  property_count: 11
  slug: unified-api-project-structure
- name: Unified Api Timesheet List Structure
  property_count: 3
  slug: unified-api-timesheet-list-structure
- name: Unified Api Timesheet Structure
  property_count: 8
  slug: unified-api-timesheet-structure
- name: Unified Api Vendor List Structure
  property_count: 3
  slug: unified-api-vendor-list-structure
- name: Unified Api Vendor Structure
  property_count: 7
  slug: unified-api-vendor-structure
jsonld:
- class_count: 24
  name: Agave Unified Context
  property_count: 42
  slug: agave-unified-context
layout: provider
mcp_servers:
- description: 'Agave MCP is a shipped, named Agave product — "Interact with your ERP & PM data securely in ChatGPT, Claude, or Copilot" — listed in the site navigation, the pricing page and the footer alongside ERP '
  name: Agave MCP - shipped product, endpoint not published
  slug: agave-mcp
modified: '2026-08-30'
name: Agave
nav: Providers
network: true
overview: 'Agave is listed with 18 APIs on the [APIs.io](https://apis.io/) network, including Budgets API, Contracts API, Cost Codes API, and 15 more. Tagged areas include Accounting, Construction, Integration, ERP, and Project Management.


  The Agave catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Agave''s developer surface includes authentication, developer portal, getting-started guide, pricing, code examples, engineering blog, changelog, and 111 more developer resources.'
plans:
- name: Agave Plans Pricing
  plan_count: 0
  slug: agave-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 4
  name: Agave Rate Limits
  slug: agave-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Agave — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: agave-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Agave API Rules
  rule_count: 29
  severity_counts:
    error: 14
    hint: 0
    info: 0
    warn: 15
  slug: agave-spectral-rules
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.62
  coverage:
    artifact_dirs: 44
    catalog_earned: 72.0
    catalog_earned_first_party: 12.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 36.9
    developer_ergonomics: 76.2
    discoverability: 70.0
    operational_transparency: 78.6
  previous_composite: 59.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 18
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agave/agave-2026-06-20T165757.png
security:
- kind: authentication
  name: Agave Authentication
  slug: agave-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Agave Domain Security
  slug: agave-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Agave Trust Center
  slug: agave-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: Link a construction source system to Agave
  slug: agave-link-a-source-system
  url: https://artifacts.apis.io/agave/skills/agave-link-a-source-system.md
- name: Post an AP invoice with line items into the customer's ERP
  slug: agave-post-ap-invoice
  url: https://artifacts.apis.io/agave/skills/agave-post-ap-invoice.md
- name: Read a project's job-cost position
  slug: agave-read-job-cost-position
  url: https://artifacts.apis.io/agave/skills/agave-read-job-cost-position.md
- name: Subscribe to Agave webhooks and verify what arrives
  slug: agave-subscribe-to-webhooks
  url: https://artifacts.apis.io/agave/skills/agave-subscribe-to-webhooks.md
slug: agave
tags:
- Accounting
- Construction
- Integration
- ERP
- Project Management
- Unified API
- iPaaS
- Webhook
- Field Service Management
- Invoicing
use_cases:
- description: Construction software companies integrate with 100+ other platforms via a single API instead of building and maintaining individual integrations.
  name: Construction Software Integration
- description: Automatically sync jobs, cost codes, and financials between project management systems like Procore and ERP systems like QuickBooks or Sage.
  name: ERP and PM Sync
- description: Automate AP invoice capture, job matching, and ERP posting using AI-powered invoice processing workflows.
  name: Invoice Processing Automation
- description: Pull budget, contract, commitment, and cost data from construction software for real-time job cost analysis and reporting.
  name: Job Costing
- description: Sync employee timesheets from field systems to accounting ERPs to eliminate manual payroll data entry.
  name: Timesheet Integration
- description: Enable users to select and share files from connected construction document storage systems using Agave File Manager.
  name: Document Management
website: https://useagave.com
---
