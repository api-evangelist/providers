---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Hubstaff Agentic Access
  operation_count: 62
  slug: hubstaff-agentic-access
  summary_line: 62 operations · 22 acting
api_count: 1
apis:
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: Tracked time as 10-minute activity blocks and daily aggregates, with keyboard/mouse activity percentages.
  name: Hubstaff Activities API
  phrasing_intents:
  - id: getV2OrganizationsOrganizationIdActivities
    intent: List every tracked activity block in an organization
    question: How do I get every 10-minute time block tracked across my organization?
  - id: getV2OrganizationsOrganizationIdActivitiesDaily
    intent: List daily aggregated activity totals for an organization
    question: What did my whole organization billable and non-billable time add up to each day?
  - id: getV2OrganizationsOrganizationIdLastActivities
    intent: List the most recent activity for each member
    question: What is the most recent tracked activity for each member of my organization?
  - id: getV2ProjectsProjectIdActivities
    intent: List every tracked activity block in a project
    question: How do I get every 10-minute time block tracked on one project?
  - id: getV2ProjectsProjectIdActivitiesDaily
    intent: List daily aggregated activity totals for a project
    question: What did each user billable and non-billable time add up to on a project each day?
  phrasing_ops: 5
  slug: hubstaff-activities-api
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: Application and URL usage captured while tracking, plus tracking settings.
  name: Hubstaff App & URL Tracking API
  phrasing_intents:
  - id: getV2OrganizationsOrganizationIdToolUsages
    intent: List app and website usage across the organization
    question: How much time did my team spend on apps and websites last month?
  - id: getV2OrganizationsOrganizationIdToolUsagesDaily
    intent: Get daily app and website usage totals
    question: What was our daily average app and website usage over a period?
  - id: getV2OrganizationsOrganizationIdAppAndUrlTrackingSettings
    intent: List app and URL tracking settings per member
    question: Which team members have app and URL tracking turned on?
  - id: putV2OrganizationsOrganizationIdAppAndUrlTrackingSettings
    intent: Set app and URL tracking for members
    question: How do I turn on app and URL tracking for members?
  phrasing_ops: 4
  slug: hubstaff-app-url-tracking-api
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: Expected work shifts (schedules), actual clock-in/clock-out shifts, and holidays.
  name: Hubstaff Attendance API
  phrasing_intents:
  - id: getV2OrganizationsOrganizationIdAttendanceSchedules
    intent: List attendance schedules
    question: What expected shifts have been set up for my team?
  - id: postV2OrganizationsOrganizationIdAttendanceSchedules
    intent: Create an attendance schedule
    question: How do I set up an expected shift for a team member?
  - id: getV2OrganizationsOrganizationIdAttendanceShifts
    intent: List actual attendance shifts
    question: Which team members clocked in and out each day?
  - id: getV2OrganizationsOrganizationIdHolidays
    intent: List organization holidays
    question: What holidays are set for my organization?
  phrasing_ops: 4
  slug: hubstaff-attendance-api
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: Invoices issued to clients.
  name: Hubstaff Client Invoices API
  phrasing_intents:
  - id: getV2OrganizationsOrganizationIdClientInvoices
    intent: List client invoices
    question: Which invoices have I sent to my clients?
  phrasing_ops: 1
  slug: hubstaff-client-invoices-api
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: Clients that projects are billed to.
  name: Hubstaff Clients API
  phrasing_intents:
  - id: getV2OrganizationsOrganizationIdClients
    intent: List clients in an organization
    question: Which clients are set up in my organization?
  - id: postV2OrganizationsOrganizationIdClients
    intent: Create a client
    question: How do I add a new client to my organization?
  - id: getV2ClientsClientId
    intent: Get a client
    question: What are the details of a specific client?
  - id: putV2ClientsClientId
    intent: Update a client
    question: How do I change a client's budget or name?
  phrasing_ops: 4
  slug: hubstaff-clients-api
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: Invite users to an organization.
  name: Hubstaff Invites API
  phrasing_intents:
  - id: getV2OrganizationsOrganizationIdInvites
    intent: List pending invites to an organization
    question: Who has been invited to my organization and are they still pending?
  - id: postV2OrganizationsOrganizationIdInvites
    intent: Invite a person to an organization
    question: How do I invite someone to join my organization by email?
  phrasing_ops: 2
  slug: hubstaff-invites-api
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: Organization membership - list, add, and update members and their pay/bill rates.
  name: Hubstaff Members API
  phrasing_intents:
  - id: getV2OrganizationsOrganizationIdMembers
    intent: List members of an organization
    question: Who are the members of my organization?
  - id: postV2OrganizationsOrganizationIdMembers
    intent: Create a new user and add them to an organization
    question: How do I create a brand-new user and add them to my Hubstaff organization in one step?
  - id: putV2OrganizationsOrganizationIdUpdateMembers
    intent: Update members of an organization
    question: How do I change the roles of several members in one request?
  - id: getV2TeamsTeamIdMembers
    intent: List members of a team
    question: Who is on a particular team?
  - id: getV2ProjectsProjectIdMembers
    intent: List members of a project
    question: Who is assigned to a project?
  phrasing_ops: 5
  slug: hubstaff-members-api
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: Organizations the authenticated user belongs to, plus seat usage.
  name: Hubstaff Organizations API
  phrasing_intents:
  - id: getV2Organizations
    intent: List organizations I'm in
    question: Which Hubstaff organizations is my user a member of?
  - id: postV2Organizations
    intent: Create an organization
    question: How do I create a new organization?
  - id: getV2OrganizationsOrganizationId
    intent: Get an organization
    question: What are the details of a specific organization?
  - id: getV2OrganizationsOrganizationIdSeats
    intent: Check an organization's seat counters
    question: How many seats are paid, occupied and open in an organization?
  phrasing_ops: 4
  slug: hubstaff-organizations-api
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: Projects within an organization, including budgets and project members.
  name: Hubstaff Projects API
  phrasing_intents:
  - id: getV2OrganizationsOrganizationIdProjects
    intent: List projects in an organization
    question: What projects exist in my organization?
  - id: postV2OrganizationsOrganizationIdProjects
    intent: Create a project
    question: How do I create a new project for my organization?
  - id: getV2ProjectsProjectId
    intent: Get a project
    question: What are the details of one project?
  - id: putV2ProjectsProjectId
    intent: Update an existing project
    question: How do I change the settings of a project that already exists in Hubstaff?
  phrasing_ops: 4
  slug: hubstaff-projects-api
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: Screenshots captured while tracking time.
  name: Hubstaff Screenshots API
  phrasing_intents:
  - id: getV2OrganizationsOrganizationIdScreenshots
    intent: List screenshots taken in an organization
    question: Which screenshots were taken by my team over a date range?
  - id: getV2OrganizationsOrganizationIdScreenshotsScreenshotId
    intent: Get one screenshot
    question: Can I fetch a single screenshot by its ID?
  phrasing_ops: 2
  slug: hubstaff-screenshots-api
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: Tasks (to-dos) within projects and organizations.
  name: Hubstaff Tasks API
  phrasing_intents:
  - id: getV2OrganizationsOrganizationIdTasks
    intent: List an organization's tasks
    question: What to-do tasks are assigned to users in my organization?
  - id: getV2ProjectsProjectIdTasks
    intent: List a project's tasks
    question: What tasks are assigned to a specific project?
  - id: postV2ProjectsProjectIdTasks
    intent: Create a task in a project
    question: How do I add a new to-do task to a project?
  - id: getV2TasksTaskId
    intent: Get a task
    question: What are the details of a specific task?
  - id: putV2TasksTaskId
    intent: Update a task
    question: How do I mark a task as completed?
  - id: deleteV2TasksTaskId
    intent: Delete a task
    question: How do I remove a task I no longer need?
  phrasing_ops: 6
  slug: hubstaff-tasks-api
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: Payments made to team members (payroll).
  name: Hubstaff Team Payments API
  phrasing_intents:
  - id: getV2OrganizationsOrganizationIdTeamPayments
    intent: List team payments
    question: How do I see payroll disbursements made to my team?
  phrasing_ops: 1
  slug: hubstaff-team-payments-api
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: Teams within an organization and their membership.
  name: Hubstaff Teams API
  phrasing_intents:
  - id: getV2OrganizationsOrganizationIdTeams
    intent: List teams in an organization
    question: Which teams exist in my organization?
  - id: postV2OrganizationsOrganizationIdTeams
    intent: Create a team
    question: How do I create a new team?
  - id: getV2TeamsTeamId
    intent: Get a team
    question: What are the details of a specific team?
  phrasing_ops: 3
  slug: hubstaff-teams-api
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: Audit trail of manual time edits.
  name: Hubstaff Time Edit Logs API
  phrasing_intents:
  - id: getV2OrganizationsOrganizationIdTimeEditLogs
    intent: List time edits across the organization
    question: How do I see every time edit made across my whole organization?
  phrasing_ops: 1
  slug: hubstaff-time-edit-logs-api
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: Create time entries for a user (manual time via the API).
  name: Hubstaff Time Entries API
  phrasing_intents:
  - id: postV2UsersUserIdTimeEntries
    intent: Record a time entry for a user
    question: How do I log time for a team member through the API?
  phrasing_ops: 1
  slug: hubstaff-time-entries-api
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: Time off requests, policies, and balances.
  name: Hubstaff Time Off API
  phrasing_intents:
  - id: getV2OrganizationsOrganizationIdTimeOffRequests
    intent: List time off requests
    question: How do I see all leave requests in my organization?
  - id: postV2OrganizationsOrganizationIdTimeOffRequests
    intent: Request time off
    question: How do I request a day off for an employee?
  - id: getV2TimeOffRequestsTimeOffRequestId
    intent: Get a time off request
    question: What dates and hours are included in a specific time off request?
  - id: putV2TimeOffRequestsTimeOffRequestId
    intent: Update a time off request
    question: Can I change the dates on a time off request?
  - id: deleteV2TimeOffRequestsTimeOffRequestId
    intent: Delete a time off request
    question: Can I delete a time off request that hasn't been approved yet?
  - id: getV2OrganizationsOrganizationIdTimeOffPolicies
    intent: List time off policies
    question: What time off policies does my organization have?
  - id: getV2OrganizationsOrganizationIdTimeOffBalances
    intent: Get time off balances
    question: How much time off does each employee have left?
  phrasing_ops: 7
  slug: hubstaff-time-off-api
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: Timesheet approval records - list and update status (open, submitted, approved, denied).
  name: Hubstaff Timesheets API
  phrasing_intents:
  - id: getV2OrganizationsOrganizationIdTimesheets
    intent: List timesheets for an organization
    question: How do I see the timesheets approved by my team for a date range?
  - id: putV2TimesheetsTimesheetId
    intent: Approve or deny a timesheet
    question: How do I approve a team member's submitted timesheet?
  phrasing_ops: 2
  slug: hubstaff-timesheets-api
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: The authenticated user and user profiles.
  name: Hubstaff Users API
  phrasing_intents:
  - id: getV2UsersMe
    intent: Get the current user
    question: Who am I authenticated as in Hubstaff?
  - id: getV2UsersUserId
    intent: Get a user by ID
    question: How do I look up a user's profile by their ID?
  phrasing_ops: 2
  slug: hubstaff-users-api
- baseURL: https://api.hubstaff.com/v2
  baseurl_source: declared
  description: Webhook subscriptions delivering real-time event notifications (timer.start, timer.stop, task.create, shift.late, etc.).
  name: Hubstaff Webhooks API
  phrasing_intents:
  - id: postV2OrganizationsOrganizationIdWebhooks
    intent: Subscribe an endpoint to organization events
    question: How do I get Hubstaff to send time tracking events to my own server?
  - id: getV2WebhooksWebhookId
    intent: Get a webhook's status and events
    question: Is my webhook active or still pending verification?
  - id: deleteV2WebhooksWebhookId
    intent: Delete a webhook
    question: How do I stop Hubstaff from sending events to an endpoint I no longer use?
  - id: postV2WebhooksWebhookIdActivate
    intent: Activate a verified webhook
    question: How do I start receiving events on a webhook after verifying my endpoint?
  phrasing_ops: 4
  slug: hubstaff-webhooks-api
artifact_total: 48
collections:
- collection_type: open
  name: Hubstaff Activities API
  slug: open-hubstaff-activities-api
- collection_type: open
  name: Hubstaff Activities App & URL Tracking API
  slug: open-hubstaff-app-url-tracking-api
- collection_type: open
  name: Hubstaff Activities Attendance API
  slug: open-hubstaff-attendance-api
- collection_type: open
  name: Hubstaff Activities Client Invoices API
  slug: open-hubstaff-client-invoices-api
- collection_type: open
  name: Hubstaff Activities Clients API
  slug: open-hubstaff-clients-api
- collection_type: open
  name: Hubstaff Activities Invites API
  slug: open-hubstaff-invites-api
- collection_type: open
  name: Hubstaff Activities Members API
  slug: open-hubstaff-members-api
- collection_type: open
  name: Hubstaff Activities Organizations API
  slug: open-hubstaff-organizations-api
- collection_type: open
  name: Hubstaff Activities Projects API
  slug: open-hubstaff-projects-api
- collection_type: open
  name: Hubstaff Activities Screenshots API
  slug: open-hubstaff-screenshots-api
- collection_type: open
  name: Hubstaff Activities Tasks API
  slug: open-hubstaff-tasks-api
- collection_type: open
  name: Hubstaff Activities Team Payments API
  slug: open-hubstaff-team-payments-api
- collection_type: open
  name: Hubstaff Activities Teams API
  slug: open-hubstaff-teams-api
- collection_type: open
  name: Hubstaff Activities Time Edit Logs API
  slug: open-hubstaff-time-edit-logs-api
- collection_type: open
  name: Hubstaff Activities Time Entries API
  slug: open-hubstaff-time-entries-api
- collection_type: open
  name: Hubstaff Activities Time Off API
  slug: open-hubstaff-time-off-api
- collection_type: open
  name: Hubstaff Activities Timesheets API
  slug: open-hubstaff-timesheets-api
- collection_type: open
  name: Hubstaff Activities Users API
  slug: open-hubstaff-users-api
- collection_type: open
  name: Hubstaff Activities Webhooks API
  slug: open-hubstaff-webhooks-api
- collection_type: open
  name: Hubstaff API
  slug: open-hubstaff
common:
- group: other
  href: https://artifacts.apis.io/hubstaff/capabilities/hubstaff-capability-edges.yml
  title: Hubstaff Business Capability Map
  type: CapabilityMap
  url: capabilities/hubstaff-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hubstaff/agentic-access/hubstaff-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hubstaff-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hubstaff/security/hubstaff-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hubstaff-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hubstaff/security/hubstaff-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hubstaff-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hubstaff/authentication/hubstaff-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hubstaff-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NetsoftHoldings
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hubstaff
- group: company
  title: ''
  type: Website
  url: https://hubstaff.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hubstaff.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://hubstaff.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.hubstaff.com/
- group: company
  title: ''
  type: Blog
  url: https://hubstaff.com/blog
- group: commercial
  href: https://artifacts.apis.io/hubstaff/plans/hubstaff-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hubstaff-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hubstaff/rate-limits/hubstaff-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hubstaff-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hubstaff/finops/hubstaff-finops.yml
  title: ''
  type: FinOps
  url: finops/hubstaff-finops.yml
created: '2026-07-11'
description: Hubstaff is a time tracking and workforce analytics platform for remote, hybrid, and field teams. The Hubstaff API v2 provides read and write access to tracked time (10-minute activity blocks and daily aggregates), time entries, timesheets and approvals, time off, attendance schedules and shifts, organizations, members, teams, projects, tasks, clients, invoices, team payments, screenshots, app and URL usage, and webhooks - authenticated with OAuth 2.0 / OpenID Connect or personal access tokens.
finops:
- has_sources: true
  method: generated
  name: Hubstaff Finops
  primary_unit: ''
  service_category: Business Applications
  slug: hubstaff-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hubstaff.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.hubstaff.com over HTTP.
  name: Hubstaff MCP Server
  slug: hubstaff
modified: '2026-07-11'
name: Hubstaff
nav: Providers
network: true
overview: 'Hubstaff publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Activities API, App & URL Tracking API, Attendance API, and 16 more. Tagged areas include Time Tracking, Timesheets, Workforce Management, Productivity, and Employee Monitoring.


  The Hubstaff catalog on APIs.io includes 1 Spectral governance ruleset.


  Hubstaff''s developer surface includes authentication, documentation, pricing, support, engineering blog, and 10 more developer resources.'
plans:
- name: Hubstaff Plans Pricing
  plan_count: 6
  slug: hubstaff-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 4
  name: Hubstaff Rate Limits
  slug: hubstaff-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Hubstaff API Rules
  rule_count: 66
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 8
  slug: hubstaff-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 18.8
      score: 21.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.52
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 34.9
    discoverability: 68.3
    operational_transparency: 21.4
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hubstaff/hubstaff-2026-07-25T221622.png
security:
- kind: authentication
  name: Hubstaff Authentication
  slug: hubstaff-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Hubstaff Domain Security
  slug: hubstaff-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hubstaff Vulnerability Disclosure
  slug: hubstaff-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hubstaff
tags:
- Time Tracking
- Timesheets
- Workforce Management
- Productivity
- Employee Monitoring
- Project Management
- Payroll
website: https://hubstaff.com
---
