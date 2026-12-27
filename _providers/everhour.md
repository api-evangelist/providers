---
access_model:
  confidence: medium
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
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 2
  name: Everhour Agentic Access
  operation_count: 88
  slug: everhour-agentic-access
  summary_line: 88 operations · 54 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.everhour.com
  baseurl_source: declared
  description: Clients and client budgets.
  name: Everhour Clients API
  phrasing_intents:
  - id: getAllClients
    intent: List clients
    question: Which clients have I set up in Everhour?
  - id: createClient
    intent: Create a client
    question: How do I add a new client to a project?
  - id: getClient
    intent: Get a client
    question: What are the details of one client?
  - id: updateClient
    intent: Update a client
    question: How do I rename a client?
  - id: updateClientBudget
    intent: Set a client budget
    question: How do I cap how much time or money a client can use?
  - id: deleteClientBudget
    intent: Remove a client budget
    question: How do I remove the budget cap from a client?
  phrasing_ops: 6
  slug: everhour-clients-api
- baseURL: https://api.everhour.com
  baseurl_source: declared
  description: Expenses, expense categories, and attachments.
  name: Everhour Expenses API
  phrasing_intents:
  - id: getAllExpenses
    intent: List all expenses
    question: What expenses have been recorded in Everhour?
  - id: createExpense
    intent: Record an expense
    question: How do I record a business expense against a project?
  - id: updateExpense
    intent: Edit an expense
    question: Can I change the amount or date of an existing expense?
  - id: deleteExpense
    intent: Delete an expense
    question: How do I remove an expense I recorded by mistake?
  - id: getAllExpenseCategories
    intent: List expense categories
    question: What expense categories are set up?
  - id: createExpenseCategory
    intent: Create an expense category
    question: How do I add a new expense category like mileage?
  - id: updateExpenseCategory
    intent: Edit an expense category
    question: Can I rename or recolor an existing expense category?
  - id: deleteExpenseCategory
    intent: Delete an expense category
    question: How do I delete an expense category I no longer use?
  phrasing_ops: 8
  slug: everhour-expenses-api
- baseURL: https://api.everhour.com
  baseurl_source: declared
  description: Invoices generated from tracked time and expenses.
  name: Everhour Invoices API
  phrasing_intents:
  - id: getAllInvoices
    intent: List all invoices
    question: Which invoices have been created in Everhour?
  - id: getInvoice
    intent: Get one invoice
    question: How do I look up a single invoice by its ID?
  - id: updateInvoice
    intent: Edit an invoice's details
    question: Can I change the tax or discount on an existing invoice?
  - id: deleteInvoice
    intent: Delete an invoice
    question: How do I delete an invoice I no longer need?
  - id: createInvoice
    intent: Create an invoice from time and expenses
    question: How do I turn a client's unpaid time into an invoice?
  - id: refreshInvoiceLineItems
    intent: Rebuild an invoice's line items
    question: The hours on my invoice are wrong; how do I recalculate them?
  - id: setInvoiceStatus
    intent: Mark an invoice as draft, sent or paid
    question: How do I mark an invoice as paid?
  - id: exportInvoice
    intent: Export an invoice to an accounting system
    question: How do I send an invoice to Xero or QuickBooks?
  phrasing_ops: 8
  slug: everhour-invoices-api
- baseURL: https://api.everhour.com
  baseurl_source: declared
  description: Projects, sections, billing, budgets, and integration sync.
  name: Everhour Projects API
  phrasing_intents:
  - id: getAllProjects
    intent: List projects
    question: Which projects exist in my Everhour workspace?
  - id: createProject
    intent: Create a project
    question: How do I create a new project in Everhour?
  - id: getProject
    intent: Get a project
    question: What are the details of one project?
  - id: updateProject
    intent: Update a project
    question: How do I rename an existing project?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project?
  - id: archiveProject
    intent: Archive or unarchive a project
    question: How do I archive a project?
  - id: updateProjectBilling
    intent: Set billing and budget on a project
    question: How do I bill a project hourly or as a fixed fee?
  - id: syncIntegrationProject
    intent: Sync an integration project into Everhour
    question: How do I bring an Asana or Trello project into Everhour right away?
  phrasing_ops: 13
  slug: everhour-projects-api
- baseURL: https://api.everhour.com
  baseurl_source: declared
  description: Dashboard reports for projects, clients, and users.
  name: Everhour Reports API
  phrasing_intents:
  - id: getProjectsReport
    intent: Report time and profit per project
    question: How much time did my team spend on each project last month?
  - id: getClientsReport
    intent: Report on time and money per client
    question: How much time, billable and non-billable, did each client charge?
  - id: getUsersReport
    intent: Report time, time off and profit per user
    question: How much time did each team member bill last month?
  phrasing_ops: 3
  slug: everhour-reports-api
- baseURL: https://api.everhour.com
  baseurl_source: declared
  description: Resource planner assignments.
  name: Everhour Schedule API
  phrasing_intents:
  - id: getAllAssignments
    intent: List resource planner assignments
    question: Which team members are assigned to a project this week?
  - id: createAssignment
    intent: Assign a team member to a project or time off
    question: How do I schedule a team member on a project?
  - id: updateAssignment
    intent: Change a resource planner assignment
    question: Can I change the dates of an existing assignment?
  - id: deleteAssignment
    intent: Delete a resource planner assignment
    question: How do I remove a team member's assignment?
  phrasing_ops: 4
  slug: everhour-schedule-api
- baseURL: https://api.everhour.com
  baseurl_source: declared
  description: Tasks, task search, and task estimates.
  name: Everhour Tasks API
  phrasing_intents:
  - id: getProjectTasks
    intent: List tasks in a project
    question: What tasks are in a particular project?
  - id: createTask
    intent: Create a task in a project
    question: How do I add a new task to a project?
  - id: searchTasks
    intent: Search tasks across all projects
    question: Which tasks across every project match a keyword?
  - id: searchProjectTasks
    intent: Search tasks in one project
    question: How do I find a task by name within a single project?
  - id: getTask
    intent: Get a task
    question: What are the details of one task?
  - id: updateTask
    intent: Update a task
    question: How do I change a task's name or assignees?
  - id: deleteTask
    intent: Delete a task
    question: How do I delete a task?
  - id: updateTaskEstimate
    intent: Set or update a task's time estimate
    question: How do I set an estimated time on a task?
  phrasing_ops: 9
  slug: everhour-tasks-api
- baseURL: https://api.everhour.com
  baseurl_source: declared
  description: Time off types and allocations.
  name: Everhour Time Off API
  phrasing_intents:
  - id: getTimeOffTypes
    intent: List time off types
    question: What time off types are configured for our team?
  - id: createTimeOffType
    intent: Create a time off type
    question: How do I add a new leave type like parental leave?
  - id: updateTimeOffType
    intent: Update a time off type
    question: Can I rename an existing leave type?
  - id: deleteTimeOffType
    intent: Delete a time off type
    question: How do I remove a leave type we no longer track?
  - id: getAllAllocations
    intent: List time off allocations
    question: How much time off do each team member have left?
  - id: createAllocation
    intent: Create a time off allocation
    question: How do I give a team member a set number of vacation days?
  - id: updateAllocation
    intent: Update a time off allocation
    question: Can I change the number of days in an existing leave allocation?
  - id: deleteAllocation
    intent: Delete a time off allocation
    question: How do I remove a time off allocation?
  phrasing_ops: 8
  slug: everhour-time-off-api
- baseURL: https://api.everhour.com
  baseurl_source: declared
  description: Reported time records for the team, users, tasks, and projects.
  name: Everhour Time Records API
  phrasing_intents:
  - id: getAllTimeRecords
    intent: List time records across the team
    question: How do I see every time entry reported across my whole team?
  - id: getUserTimeRecords
    intent: List time records for one user
    question: How do I pull the time entries a single teammate has reported?
  - id: getTaskTimeRecords
    intent: List time records for one task
    question: How do I see how much time was logged against a specific task?
  - id: getProjectTimeRecords
    intent: List time records for one project
    question: How do I see the time logged against a particular project?
  - id: addTime
    intent: Log time against a task
    question: How do I log a few hours of work against a task for a teammate?
  - id: updateTimeRecord
    intent: Edit an existing time record
    question: How do I correct an existing time entry?
  - id: deleteTimeRecord
    intent: Delete a time record
    question: How do I remove a time entry I logged by mistake?
  phrasing_ops: 7
  slug: everhour-time-records-api
- baseURL: https://api.everhour.com
  baseurl_source: declared
  description: Clock-in/clock-out attendance timecards.
  name: Everhour Timecards API
  phrasing_intents:
  - id: getAllTimecards
    intent: List team timecards for a date range
    question: How do I see every team member's timecards for last month?
  - id: getUserTimecards
    intent: List one user's timecards
    question: What did a specific teammate clock in and out for each day?
  - id: getTimecard
    intent: Get one user's timecard for a day
    question: What did a teammate clock in and out for on a specific day?
  - id: updateTimecard
    intent: Edit a user's daily timecard
    question: Can I change a teammate's clock-out time on a day?
  - id: deleteTimecard
    intent: Delete a user's daily timecard
    question: Can I delete a teammate's timecard for a day?
  - id: clockIn
    intent: Clock a user in for today
    question: How do I clock a teammate in for today?
  - id: clockOut
    intent: Clock a user out for today
    question: How do I clock a teammate out for today?
  phrasing_ops: 7
  slug: everhour-timecards-api
- baseURL: https://api.everhour.com
  baseurl_source: declared
  description: Start, inspect, and stop running timers.
  name: Everhour Timers API
  phrasing_intents:
  - id: startTimer
    intent: Start a timer on a task
    question: How do I start tracking time on a task?
  - id: getRunningTimer
    intent: Get my running timer
    question: Which timer is running for me right now?
  - id: stopTimer
    intent: Stop my running timer
    question: How do I stop the timer I'm running?
  - id: getAllTeamTimers
    intent: List running timers across the team
    question: Which timers are running across my team right now?
  phrasing_ops: 4
  slug: everhour-timers-api
- baseURL: https://api.everhour.com
  baseurl_source: declared
  description: Weekly timesheets and the timesheet approval workflow.
  name: Everhour Timesheets API
  phrasing_intents:
  - id: getUserTimesheets
    intent: Get a user's weekly timesheets
    question: How do I see a team member's weekly timesheets?
  - id: getTeamTimesheets
    intent: Get the team's timesheets for a week
    question: What did the whole team bill for a given week?
  - id: submitTimesheetApproval
    intent: Submit a timesheet for approval
    question: How do I submit a weekly timesheet for approval?
  - id: reviewTimesheetApproval
    intent: Approve or reject a timesheet approval request
    question: How do I approve a team member's timesheet approval request?
  - id: discardTimesheetApproval
    intent: Discard a submitted timesheet approval request
    question: How do I withdraw a timesheet approval request I already submitted?
  phrasing_ops: 5
  slug: everhour-timesheets-api
- baseURL: https://api.everhour.com
  baseurl_source: declared
  description: Current user and team members.
  name: Everhour Users API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the user behind my API key
    question: Which user profile owns the API key I'm calling with?
  - id: getAllUsers
    intent: List every team member
    question: Who are all the people on my team with their roles and statuses?
  phrasing_ops: 2
  slug: everhour-users-api
- baseURL: https://api.everhour.com
  baseurl_source: declared
  description: Webhook subscriptions for resource change events.
  name: Everhour Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Subscribe a URL to Everhour events
    question: How do I get Everhour to send project and task changes to my server?
  - id: getWebhook
    intent: Get a webhook subscription
    question: Which URL and events does a given webhook subscribe to?
  - id: updateWebhook
    intent: Change a webhook's URL or events
    question: How do I point an existing webhook at a new URL?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop Everhour from sending events to a URL?
  phrasing_ops: 4
  slug: everhour-webhooks-api
artifact_total: 37
collections:
- collection_type: open
  name: Everhour Clients API
  slug: open-everhour-clients-api
- collection_type: open
  name: Everhour Clients Expenses API
  slug: open-everhour-expenses-api
- collection_type: open
  name: Everhour Clients Invoices API
  slug: open-everhour-invoices-api
- collection_type: open
  name: Everhour Clients Projects API
  slug: open-everhour-projects-api
- collection_type: open
  name: Everhour Clients Reports API
  slug: open-everhour-reports-api
- collection_type: open
  name: Everhour Clients Schedule API
  slug: open-everhour-schedule-api
- collection_type: open
  name: Everhour Clients Tasks API
  slug: open-everhour-tasks-api
- collection_type: open
  name: Everhour Clients Time Off API
  slug: open-everhour-time-off-api
- collection_type: open
  name: Everhour Clients Time Records API
  slug: open-everhour-time-records-api
- collection_type: open
  name: Everhour Clients Timecards API
  slug: open-everhour-timecards-api
- collection_type: open
  name: Everhour Clients Timers API
  slug: open-everhour-timers-api
- collection_type: open
  name: Everhour Clients Timesheets API
  slug: open-everhour-timesheets-api
- collection_type: open
  name: Everhour Clients Users API
  slug: open-everhour-users-api
- collection_type: open
  name: Everhour Clients Webhooks API
  slug: open-everhour-webhooks-api
- collection_type: open
  name: Everhour API
  slug: open-everhour
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://everhour.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/everhour/capabilities/everhour-capability-edges.yml
  title: Everhour Business Capability Map
  type: CapabilityMap
  url: capabilities/everhour-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/everhour/agentic-access/everhour-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/everhour-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/everhour/security/everhour-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/everhour-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/everhour/security/everhour-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everhour-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/everhour/authentication/everhour-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everhour-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://everhour.com
- group: docs
  title: ''
  type: Documentation
  url: https://everhour.docs.apiary.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/everhour
- group: commercial
  title: ''
  type: Pricing
  url: https://everhour.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://everhour.com/blog/
- group: commercial
  href: https://artifacts.apis.io/everhour/plans/everhour-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/everhour-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/everhour/rate-limits/everhour-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/everhour-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/everhour/finops/everhour-finops.yml
  title: ''
  type: FinOps
  url: finops/everhour-finops.yml
- group: other
  href: https://artifacts.apis.io/everhour/compliance/everhour-compliance.yml
  title: ''
  type: Attestations
  url: compliance/everhour-compliance.yml
created: '2026-07-11'
description: Everhour is a time tracking and budgeting platform for teams that embeds timers and timesheets directly inside the project management tools teams already use - Asana, Trello, ClickUp, Jira, GitHub, Basecamp, Notion, Monday, Linear, and more. The Everhour REST API (api.everhour.com, X-Api-Key auth) gives programmatic access to time records, running timers, weekly timesheets and approvals, clock-in/clock-out timecards, projects and tasks, clients, invoices, expenses, resource scheduling, time off, and reporting dashboards, plus webhooks for time, timer, task, and project change events.
finops:
- has_sources: true
  method: generated
  name: Everhour Finops
  primary_unit: ''
  service_category: Business Applications
  slug: everhour-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/everhour.png
layout: provider
modified: '2026-10-06'
name: Everhour
nav: Providers
network: true
overview: 'Everhour publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Clients API, Expenses API, Invoices API, and 11 more. Tagged areas include Time Tracking, Timesheets, Productivity, Project Management, and Budgeting.


  The Everhour catalog on APIs.io includes 1 Spectral governance ruleset.


  Everhour''s developer surface includes authentication, documentation, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Everhour Plans Pricing
  plan_count: 3
  slug: everhour-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Everhour Rate Limits
  slug: everhour-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Everhour API Rules
  rule_count: 68
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 9
  slug: everhour-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.5
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 59.7
    developer_ergonomics: 22.1
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 32.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/everhour/everhour-2026-07-25T213727.png
security:
- kind: authentication
  name: Everhour Authentication
  slug: everhour-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Everhour Domain Security
  slug: everhour-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Everhour Trust Center
  slug: everhour-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
slug: everhour
tags:
- Time Tracking
- Timesheets
- Productivity
- Project Management
- Budgeting
- Invoicing
website: https://everhour.com
---
