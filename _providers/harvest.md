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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 21.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 2
  name: Harvest Agentic Access
  operation_count: 55
  slug: harvest-agentic-access
  summary_line: 55 operations · 31 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: REST API for managing clients, projects, tasks, time entries, expenses, invoices, estimates, and users in Harvest. Supports OAuth 2.0 and Personal Access Token authentication, requires a Harvest-Accou
  name: Harvest API v2
  slug: api-v2
- baseURL: https://api.harvestapp.com/v2
  baseurl_source: declared
  description: The Clients API from Harvest — 2 operation(s) for clients.
  name: Harvest Clients API
  phrasing_intents:
  - id: listClients
    intent: List clients
    question: Which clients do we have in Harvest?
  - id: createClient
    intent: Create a client
    question: How do I add a new client to Harvest?
  - id: getClient
    intent: Retrieve a client
    question: How do I look up one client's details?
  - id: updateClient
    intent: Update a client
    question: How do I change a client's details?
  - id: deleteClient
    intent: Delete a client
    question: Can I remove a client from Harvest?
  phrasing_ops: 5
  slug: harvest-clients-api
- baseURL: https://api.harvestapp.com/v2
  baseurl_source: declared
  description: The Company API from Harvest — 1 operation(s) for company.
  name: Harvest Company API
  phrasing_intents:
  - id: getCompany
    intent: Get company settings
    question: What are my company's settings, like the currency and time zone?
  - id: updateCompany
    intent: Update company settings
    question: How do I change my company's currency or time zone?
  phrasing_ops: 2
  slug: harvest-company-api
- baseURL: https://api.harvestapp.com/v2
  baseurl_source: declared
  description: The Estimates API from Harvest — 2 operation(s) for estimates.
  name: Harvest Estimates API
  phrasing_intents:
  - id: listEstimates
    intent: List estimates
    question: Which estimates have I sent to clients?
  - id: createEstimate
    intent: Create an estimate
    question: How do I send a quote to a client?
  - id: getEstimate
    intent: Retrieve an estimate
    question: What are the details of a specific estimate?
  - id: updateEstimate
    intent: Update an estimate
    question: Can I change the line items on an estimate?
  - id: deleteEstimate
    intent: Delete an estimate
    question: Can I delete an estimate I sent by mistake?
  phrasing_ops: 5
  slug: harvest-estimates-api
- baseURL: https://api.harvestapp.com/v2
  baseurl_source: declared
  description: The Expenses API from Harvest — 2 operation(s) for expenses.
  name: Harvest Expenses API
  phrasing_intents:
  - id: listExpenses
    intent: List expenses
    question: What expenses have been recorded for my projects?
  - id: createExpense
    intent: Record an expense
    question: How do I record a business expense for a client?
  - id: getExpense
    intent: Retrieve an expense
    question: How do I look up one expense by ID?
  - id: updateExpense
    intent: Update an expense
    question: Can I edit an expense I already recorded?
  - id: deleteExpense
    intent: Delete an expense
    question: Can I delete an expense I recorded by mistake?
  phrasing_ops: 5
  slug: harvest-expenses-api
- baseURL: https://api.harvestapp.com/v2
  baseurl_source: declared
  description: The Invoices API from Harvest — 2 operation(s) for invoices.
  name: Harvest Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: Which invoices have I sent to clients?
  - id: createInvoice
    intent: Create an invoice
    question: How do I bill a client for work done?
  - id: getInvoice
    intent: Retrieve an invoice
    question: What are the line items on a specific invoice?
  - id: updateInvoice
    intent: Update an invoice
    question: How do I change the due date on an invoice?
  - id: deleteInvoice
    intent: Delete an invoice
    question: Can I delete an invoice I sent by mistake?
  phrasing_ops: 5
  slug: harvest-invoices-api
- baseURL: https://api.harvestapp.com/v2
  baseurl_source: declared
  description: The Projects API from Harvest — 2 operation(s) for projects.
  name: Harvest Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects
    question: Which projects are set up in my Harvest account?
  - id: createProject
    intent: Create a project
    question: How do I add a new project for a client?
  - id: getProject
    intent: Retrieve a project
    question: How do I look up one project by ID?
  - id: updateProject
    intent: Update a project
    question: How do I rename or change a project?
  - id: deleteProject
    intent: Delete a project
    question: Can I delete a project we no longer use?
  phrasing_ops: 5
  slug: harvest-projects-api
- baseURL: https://api.harvestapp.com/v2
  baseurl_source: declared
  description: The Reports API from Harvest — 4 operation(s) for reports.
  name: Harvest Reports API
  phrasing_intents:
  - id: getClientsTimeReport
    intent: Report time by client
    question: How much time did each client bill?
  - id: getProjectsTimeReport
    intent: Report time by project
    question: How much time was spent on each project?
  - id: getTasksTimeReport
    intent: Report time by task
    question: How much time was spent on each task?
  - id: getTeamTimeReport
    intent: Report time by team member
    question: How much time did each team member bill?
  phrasing_ops: 4
  slug: harvest-reports-api
- baseURL: https://api.harvestapp.com/v2
  baseurl_source: declared
  description: The Roles API from Harvest — 2 operation(s) for roles.
  name: Harvest Roles API
  phrasing_intents:
  - id: listRoles
    intent: List roles
    question: Which roles are defined in my Harvest account?
  - id: createRole
    intent: Create a role
    question: How do I add a new role for users?
  - id: getRole
    intent: Retrieve a role
    question: What are the details of one role?
  - id: updateRole
    intent: Update a role
    question: How do I rename or change a role?
  - id: deleteRole
    intent: Delete a role
    question: How do I remove a role?
  phrasing_ops: 5
  slug: harvest-roles-api
- baseURL: https://api.harvestapp.com/v2
  baseurl_source: declared
  description: The Tasks API from Harvest — 2 operation(s) for tasks.
  name: Harvest Tasks API
  phrasing_intents:
  - id: listTasks
    intent: List project tasks
    question: What tasks are defined for our projects?
  - id: createTask
    intent: Create a project task
    question: How do I add a new task to a project?
  - id: getTask
    intent: Retrieve a task
    question: How do I look up one task by ID?
  - id: updateTask
    intent: Update a task
    question: How do I rename or edit an existing task?
  - id: deleteTask
    intent: Delete a task
    question: How do I remove a task we no longer use?
  phrasing_ops: 5
  slug: harvest-tasks-api
- baseURL: https://api.harvestapp.com/v2
  baseurl_source: declared
  description: The Users API from Harvest — 3 operation(s) for users.
  name: Harvest Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in the account
    question: Who are the users in my Harvest account?
  - id: createUser
    intent: Add a new user to the account
    question: How do I add a new person to the account?
  - id: getMe
    intent: Get the currently authenticated user
    question: Which user am I authenticated as?
  - id: getUser
    intent: Retrieve a user
    question: How do I look up one user's details?
  - id: updateUser
    intent: Update a user
    question: How do I change a user's details?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove someone from the account?
  phrasing_ops: 6
  slug: harvest-users-api
- baseURL: https://api.harvestapp.com/v2
  baseurl_source: declared
  description: The Time Entries API from Harvest — 5 operation(s) for time entries.
  name: Harvest Time Entries API
  phrasing_intents:
  - id: listTimeEntries
    intent: List time entries
    question: What time entries have I tracked this week?
  - id: createTimeEntry
    intent: Track time on a task
    question: How do I record time spent on a task?
  - id: getTimeEntry
    intent: Retrieve a time entry
    question: How do I look up one time entry?
  - id: updateTimeEntry
    intent: Edit a time entry
    question: Can I change the hours on a time entry?
  - id: deleteTimeEntry
    intent: Delete a time entry
    question: Can I delete a time entry I tracked by mistake?
  - id: restartTimeEntry
    intent: Restart a stopped time entry
    question: How do I resume a time entry I stopped?
  - id: stopTimeEntry
    intent: Stop a running time entry
    question: How do I stop a time entry that is still running?
  - id: deleteTimeEntryExternalReference
    intent: Remove an external reference from a time entry
    question: Can I unlink a time entry from the external system it was synced with?
  phrasing_ops: 8
  slug: harvest-time-entries-api
artifact_total: 34
collections:
- collection_type: open
  name: Harvest API v2 Clients API
  slug: open-harvest-clients-api
- collection_type: open
  name: Harvest API v2 Clients Company API
  slug: open-harvest-company-api
- collection_type: open
  name: Harvest API v2 Clients Estimates API
  slug: open-harvest-estimates-api
- collection_type: open
  name: Harvest API v2 Clients Expenses API
  slug: open-harvest-expenses-api
- collection_type: open
  name: Harvest API v2 Clients Invoices API
  slug: open-harvest-invoices-api
- collection_type: open
  name: Harvest API v2 Clients Projects API
  slug: open-harvest-projects-api
- collection_type: open
  name: Harvest API v2 Clients Reports API
  slug: open-harvest-reports-api
- collection_type: open
  name: Harvest API v2 Clients Roles API
  slug: open-harvest-roles-api
- collection_type: open
  name: Harvest API v2 Clients Tasks API
  slug: open-harvest-tasks-api
- collection_type: open
  name: Harvest API v2 Clients TimeEntries API
  slug: open-harvest-timeentries-api
- collection_type: open
  name: Harvest API v2 Clients Users API
  slug: open-harvest-users-api
- collection_type: open
  name: Harvest API v2
  slug: open-harvest
common:
- group: operate
  href: https://artifacts.apis.io/harvest/rate-limits/harvest-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/harvest-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/harvest/plans/harvest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/harvest-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/harvest/capabilities/harvest-capability-edges.yml
  title: Harvest Business Capability Map
  type: CapabilityMap
  url: capabilities/harvest-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/harvest/agentic-access/harvest-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/harvest-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/harvest/security/harvest-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/harvest-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/harvest/security/harvest-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/harvest-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/harvest/security/harvest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harvest-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/harvest/authentication/harvest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/harvest-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.getharvest.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.getharvest.com/api-v2/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getharvest.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://id.getharvest.com/signup
- group: company
  title: ''
  type: Blog
  url: https://www.getharvest.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.getharvest.com
- group: operate
  title: ''
  type: StatusPage
  url: https://www.harveststatus.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/harvesthq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/harvest
- group: other
  href: https://artifacts.apis.io/harvest/compliance/harvest-compliance.yml
  title: ''
  type: Attestations
  url: compliance/harvest-compliance.yml
created: '2026-05-11'
description: Harvest is a cloud-based time tracking, project management, expense tracking, and invoicing platform used by agencies, consultancies, and professional services teams to track billable hours, manage budgets, and bill clients. The platform provides reporting on team utilization, project profitability, and budget burn, and integrates with tools like Asana, Trello, Slack, and QuickBooks. Harvest's REST API v2 provides full programmatic access to clients, projects, tasks, time entries, expenses, invoices, estimates, and users using OAuth 2.0 or Personal Access Token authentication.
finops:
- has_sources: true
  method: derived
  name: Harvest Finops
  primary_unit: seat
  service_category: ''
  slug: harvest-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/harvest.png
layout: provider
modified: '2026-05-11'
name: Harvest
nav: Providers
network: true
overview: 'Harvest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Clients API, Company API, Estimates API, and 9 more. Tagged areas include Time Tracking, Project Management, Invoicing, Expense Tracking, and Timesheets.


  The Harvest catalog on APIs.io includes 1 Spectral governance ruleset.


  Harvest''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, support, and 12 more developer resources.'
plans:
- name: Harvest Plans Pricing
  plan_count: 6
  slug: harvest-plans-pricing
- name: Harvest Price Estimates
  plan_count: 0
  slug: harvest-price-estimates
random_paper: 5
rate_limits:
- limit_count: 2
  name: Harvest Rate Limits
  slug: harvest-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Harvest API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: harvest-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.98
  coverage:
    artifact_dirs: 23
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 47.6
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/harvest/harvest-2026-06-20T182526.png
security:
- kind: authentication
  name: Harvest Authentication
  slug: harvest-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Harvest Domain Security
  slug: harvest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Harvest Vulnerability Disclosure
  slug: harvest-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Harvest Trust Center
  slug: harvest-trust-center
  summary_line: SOC 2, PCI DSS
slug: harvest
tags:
- Time Tracking
- Project Management
- Invoicing
- Expense Tracking
- Timesheets
- Professional Services
- Harvest
website: https://www.getharvest.com
---
