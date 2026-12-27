---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 3
  name: Timely (Memory AS) Agentic Access
  operation_count: 92
  slug: timely-agentic-access
  summary_line: 92 operations · 55 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: Bulk create/update operations
  name: Timely (Memory AS) Bulk Operations API
  phrasing_intents:
  - id: bulkImportHours
    intent: Import time entries in bulk
    question: How do I import many time entries into a workspace at once?
  - id: bulkImportEvents
    intent: Import events in bulk
    question: Can I bulk create, update or delete events?
  phrasing_ops: 2
  slug: timely-bulk-operations-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: Client management
  name: Timely (Memory AS) Clients API
  phrasing_intents:
  - id: get11ByAccountIdClients
    intent: List clients in an account
    question: Which clients are set up in my account?
  - id: createClient
    intent: Create a client
    question: How do I add a new client to my account?
  - id: get11ByAccountIdClientsById
    intent: Get a client and its project counts
    question: How many projects does a particular client have?
  - id: put11ByAccountIdClientsById
    intent: Update a client
    question: How do I change a client's details?
  phrasing_ops: 4
  slug: timely-clients-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: Time-tracking compliance metrics for the workspace
  name: Timely (Memory AS) Compliance API
  phrasing_intents:
  - id: listCompliance
    intent: Get per-user time-tracking compliance
    question: How compliant are my team's time logs over a date range?
  phrasing_ops: 1
  slug: timely-compliance-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: Day locking for time entry modifications
  name: Timely (Memory AS) Day Properties API
  phrasing_intents:
  - id: listDayProperties
    intent: List locked days for users
    question: Which days are locked for time entry edits across my users?
  - id: createDayProperties
    intent: Lock or unlock days for edits
    question: How do I lock a day so no one can edit time entries for it?
  - id: updateDayProperties
    intent: Lock or unlock days for edits
    question: How do I unlock a day so users can edit time entries again?
  phrasing_ops: 3
  slug: timely-day-properties-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: Workflow states for events
  name: Timely (Memory AS) Event States API
  phrasing_intents:
  - id: listHourStates
    intent: List time entry states
    question: What time entry states are available for my account?
  - id: createHourState
    intent: Create a time entry state
    question: How do I add a new state for time entries?
  - id: updateHourState
    intent: Update a time entry state
    question: Can I rename or edit an existing time entry state?
  - id: deleteHourState
    intent: Delete a time entry state
    question: Can I remove a time entry state?
  - id: createStatePermissions
    intent: Set permissions on a time entry state
    question: How do I control who can use a time entry state?
  - id: deleteStatePermissions
    intent: Delete all permissions on a state
    question: How do I wipe every permission set on a time entry state?
  - id: listStates
    intent: List all states with permissions
    question: Which states exist in my account and who can use them?
  - id: createState
    intent: Create a state
    question: How do I create a new state for my account?
  phrasing_ops: 10
  slug: timely-event-states-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: Start and stop timers on events
  name: Timely (Memory AS) Event Timers API
  phrasing_intents:
  - id: startTimer
    intent: Start a time entry timer
    question: How do I start a timer on a time entry?
  - id: stopTimer
    intent: Stop a time entry timer
    question: How do I stop a timer on a time entry?
  phrasing_ops: 2
  slug: timely-event-timers-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: Track and manage time entries (events)
  name: Timely (Memory AS) Events API
  phrasing_intents:
  - id: listTimeEntries
    intent: List time entries
    question: How do I pull time entries from a project?
  - id: createHour
    intent: Log a time entry
    question: How do I record hours worked in Timely?
  - id: showHour
    intent: Get a time entry
    question: What are the details of one time entry?
  - id: updateHour
    intent: Edit a time entry
    question: How do I correct a time entry?
  - id: deleteHour
    intent: Delete a time entry
    question: How do I remove a time entry?
  phrasing_ops: 5
  slug: timely-events-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: Task planning and management
  name: Timely (Memory AS) Forecasts (Tasks) API
  phrasing_intents:
  - id: listTasks
    intent: List forecasted tasks
    question: How do I see the tasks forecasted for a project?
  - id: createTask
    intent: Create a forecasted task
    question: How do I add a new task to a project's forecast?
  - id: showTask
    intent: Get a forecasted task
    question: What are the details of one forecasted task?
  - id: updateTask
    intent: Update a forecasted task
    question: How do I change the hours or due date on a forecasted task?
  - id: deleteTask
    intent: Delete a forecasted task
    question: How do I remove a task from a project's forecast?
  - id: listTaskSummaries
    intent: Summarize forecasted tasks
    question: How many hours are forecasted for each user?
  phrasing_ops: 6
  slug: timely-forecasts-tasks-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: Billable utilisation, where time went, and engagement profitability
  name: Timely (Memory AS) Insights API
  phrasing_intents:
  - id: getInsights
    intent: Get billable utilisation and time breakdowns
    question: How much of my team's time is billable versus non-billable?
  - id: updateInsightsSettings
    intent: Change the Insights page settings
    question: Can I change the headline metric shown on the Insights page?
  phrasing_ops: 2
  slug: timely-insights-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: Work items from external tools that time can be logged against
  name: Timely (Memory AS) Linked Work Items API
  phrasing_intents:
  - id: listLinkedWorkItems
    intent: List linked work items
    question: Which work items are linked to my Timely account?
  - id: createLinkedWorkItem
    intent: Create a linked work item
    question: How do I link a work item from my project management tool to Timely?
  - id: getLinkedWorkItem
    intent: Get a linked work item
    question: What status and project is a linked work item in?
  - id: updateLinkedWorkItem
    intent: Update a linked work item
    question: Can I change the title or project of an existing linked work item?
  - id: deleteLinkedWorkItem
    intent: Delete a linked work item
    question: How do I remove a linked work item from my account?
  - id: upsertLinkedWorkItem
    intent: Create or update a linked work item by external ID
    question: Can I create a linked work item using my own external ID?
  phrasing_ops: 6
  slug: timely-linked-work-items-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: OAuth authentication
  name: Timely (Memory AS) OAuth API
  phrasing_intents:
  - id: createAccessToken
    intent: Exchange an authorization code for a token
    question: How do I turn an OAuth authorization code into an access token?
  - id: revokeAccessToken
    intent: Revoke an access token or refresh token
    question: How do I invalidate a leaked access token?
  - id: introspectAccessToken
    intent: Check whether an access token is active
    question: Is this access token still valid?
  - id: getCurrentTokenInfo
    intent: Get information about the current access token
    question: Which user and scopes does my current access token cover?
  - id: listAuthorizedApplications
    intent: List apps I've authorized
    question: Which third-party apps have I authorized to access my Timely account?
  - id: revokeApplicationAuthorization
    intent: Revoke one app's access to my account
    question: How do I disconnect a specific app from my account?
  phrasing_ops: 6
  slug: timely-oauth-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: Resource and project permissions
  name: Timely (Memory AS) Permissions API
  phrasing_intents:
  - id: listCurrentUserPermissions
    intent: List the current user's permissions
    question: Which resources can the signed-in user access?
  - id: listUserPermissions
    intent: List a user's resource permissions
    question: Which resources can a given user access in our account?
  phrasing_ops: 2
  slug: timely-permissions-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: Project and budget management
  name: Timely (Memory AS) Projects API
  phrasing_intents:
  - id: bulkReviewProjectClient
    intent: Move selected projects to a different client
    question: How do I reassign several projects to a new client at once?
  - id: bulkUpdateProjectPeople
    intent: Assign people or teams to selected projects
    question: How do I add or remove team members across a batch of projects?
  - id: bulkUpdateProjectTagSettings
    intent: Require tags on selected projects
    question: How do I force team members to tag time entries on selected projects?
  - id: pinProject
    intent: Pin a project for the current person
    question: How do I pin a project so it shows up at the top of my projects list?
  - id: createProject
    intent: Create a new project
    question: How do I create a new project in my account?
  - id: listProjects
    intent: List projects in an account
    question: What projects exist in my Timely account?
  - id: showProject
    intent: Get a project's details
    question: What are the details of a specific project?
  - id: updateProject
    intent: Update an existing project
    question: How do I rename an existing project or change its details?
  phrasing_ops: 9
  slug: timely-projects-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: Reporting and analytics
  name: Timely (Memory AS) Reports API
  phrasing_intents:
  - id: getReports
    intent: Get aggregated time totals by client and project
    question: How much time did each client and project bill in a date range?
  - id: filterReports
    intent: Filter and group time report data
    question: Can I group time entries by day or team and see billed entries?
  phrasing_ops: 2
  slug: timely-reports-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: User roles and permissions
  name: Timely (Memory AS) Roles API
  phrasing_intents:
  - id: listRoles
    intent: List roles in an account
    question: Which roles define admin, manager and employee permissions in my account?
  phrasing_ops: 1
  slug: timely-roles-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: Categorize and tag time entries
  name: Timely (Memory AS) Tags API
  phrasing_intents:
  - id: bulkManageTags
    intent: Apply an operation to several tags at once
    question: How do I archive or unarchive many tags in one request?
  - id: listTags
    intent: List all tags
    question: What tags exist in my account?
  - id: createTag
    intent: Create a label/tag
    question: How do I create a new label for my account?
  - id: getTag
    intent: Get a tag
    question: What details does a particular tag have?
  - id: updateTag
    intent: Update or archive a label
    question: Can I archive a label instead of deleting it?
  - id: deleteTag
    intent: Delete a tag
    question: How do I permanently remove a tag?
  phrasing_ops: 6
  slug: timely-tags-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: Team management
  name: Timely (Memory AS) Teams API
  phrasing_intents:
  - id: get11ByAccountIdTeamsSearch
    intent: Search teams by name
    question: How do I find a team by name in my account?
  - id: get11ByAccountIdTeams
    intent: List teams in an account
    question: What teams exist in my account?
  - id: createTeam
    intent: Create a team
    question: How do I create a new team for my account?
  - id: get11ByAccountIdTeamsById
    intent: Get a team's details
    question: Who are the users on a particular team?
  - id: put11ByAccountIdTeamsById
    intent: Replace a team's details
    question: How do I overwrite a team's name and project IDs?
  - id: patch11ByAccountIdTeamsById
    intent: Update a team's details
    question: How do I rename a team without replacing it?
  - id: delete11ByAccountIdTeamsById
    intent: Delete a team
    question: How do I delete a team from my account?
  phrasing_ops: 7
  slug: timely-teams-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: User working hour and day capacities
  name: Timely (Memory AS) User Capacities API
  phrasing_intents:
  - id: listUserCapacities
    intent: Get one user's working hours and limits
    question: What hours and weekly limits are set for a single user?
  - id: listUsersCapacities
    intent: Get capacity for several users
    question: Can I pull capacity configurations for multiple users at once?
  phrasing_ops: 2
  slug: timely-user-capacities-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: User management
  name: Timely (Memory AS) Users API
  phrasing_intents:
  - id: createTimesheetRequests
    intent: Remind users to complete their timesheets
    question: How do I nudge my team to fill in their timesheets?
  - id: getCurrentUser
    intent: Get the signed-in user
    question: Who am I logged in as in this workspace?
  - id: listUsers
    intent: List users in the workspace
    question: Who are the people in my workspace?
  - id: inviteUser
    intent: Invite a user to the workspace
    question: How do I add a new person to my workspace?
  - id: getUser
    intent: Get a user's details
    question: What are the details of a specific user?
  - id: updateUser
    intent: Update a user's details
    question: How do I change a user's name or email?
  - id: deleteUser
    intent: Remove a user from the workspace
    question: How do I remove someone from my workspace?
  - id: setUserAvatar
    intent: Upload a user's avatar
    question: How do I upload a profile photo for a user?
  phrasing_ops: 10
  slug: timely-users-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: Event payloads sent to your webhook endpoints
  name: Timely (Memory AS) Webhook Events API
  phrasing_intents:
  - id: getWebhookEvents
    intent: List webhook event types
    question: Which webhook events can I subscribe to?
  phrasing_ops: 1
  slug: timely-webhook-events-api
- baseURL: https://api.timelyapp.com
  baseurl_source: declared
  description: Manage webhook subscriptions for event notifications
  name: Timely (Memory AS) Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are configured to notify me when time entries change?
  - id: createWebhook
    intent: Create a webhook
    question: How do I get notified when a new time entry is created?
  - id: showWebhook
    intent: Show a webhook
    question: What URL and events does a particular webhook subscribe to?
  - id: updateWebhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from sending notifications forever?
  phrasing_ops: 5
  slug: timely-webhooks-api
artifact_total: 41
asyncapis:
- description: ''
  name: Timely Webhooks
  slug: timely-webhooks
common:
- group: other
  href: https://artifacts.apis.io/timely/capabilities/timely-capability-edges.yml
  title: Timely (Memory AS) Business Capability Map
  type: CapabilityMap
  url: capabilities/timely-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/timely/agentic-access/timely-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/timely-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/timely/rules/timely-rules.yml
  title: ''
  type: Spectral
  url: rules/timely-rules.yml
- group: design
  href: https://artifacts.apis.io/timely/json-ld/timely-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/timely-context.jsonld
- group: design
  href: https://artifacts.apis.io/timely/vocabulary/timely-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/timely-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/timely/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/timely/asyncapi/timely-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/timely-webhooks.yml
- group: design
  href: https://artifacts.apis.io/timely/data-model/timely-data-model.yml
  title: ''
  type: DataModel
  url: data-model/timely-data-model.yml
- group: operate
  href: https://artifacts.apis.io/timely/changelog/timely-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/timely-changelog.yml
- group: auth
  href: https://artifacts.apis.io/timely/authentication/timely-authentication.yml
  title: ''
  type: Authentication
  url: authentication/timely-authentication.yml
- group: auth
  href: https://artifacts.apis.io/timely/scopes/timely-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/timely-scopes.yml
- group: design
  href: https://artifacts.apis.io/timely/errors/timely-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/timely-problem-types.yml
- group: commercial
  href: https://artifacts.apis.io/timely/plans/timely-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/timely-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.timely.com/security/
- group: design
  href: https://artifacts.apis.io/timely/conformance/timely-conformance.yml
  title: ''
  type: Conformance
  url: conformance/timely-conformance.yml
- group: agent
  href: https://artifacts.apis.io/timely/llms/timely-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timely-llms.txt
- group: agent
  href: https://artifacts.apis.io/timely/well-known/timely-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/timely-well-known.yml
- group: other
  href: https://artifacts.apis.io/timely/hosts/timely-hosts.yml
  title: ''
  type: Hosts
  url: hosts/timely-hosts.yml
- group: other
  href: https://artifacts.apis.io/timely/vendors/timely-vendors.yml
  title: ''
  type: Vendors
  url: vendors/timely-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.timely.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.timely.com/help/
- group: auth
  title: ''
  type: Security
  url: https://www.timely.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.timely.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.timely.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.timelyapp.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.timely.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://www.timely.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.timely.com/help/handbook/getting-started/quick-start-onboarding/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.timelyapp.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.timely.com/
- group: auth
  href: https://artifacts.apis.io/timely/security/timely-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/timely-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/timely/security/timely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timely-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timelyapp.com/
- group: commercial
  href: https://artifacts.apis.io/timely/terms/timely-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/timely-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/timely/privacy/timely-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/timely-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/timely/compliance/timely-compliance.yml
  title: ''
  type: Attestations
  url: compliance/timely-compliance.yml
- group: other
  href: https://artifacts.apis.io/timely/eligibility/timely-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/timely-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/timely/ai-preferences/timely-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/timely-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/timely/data-license/timely-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/timely-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: Timely's developer portal renders the API reference via JavaScript and does not expose a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://developer.timely.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: Timely provides AI‑powered automatic time‑tracking software for consultancies, agencies and SaaS businesses. Its platform captures billable hours, improves utilization, and offers data‑driven insights to help teams work smarter and increase profitability.
finops:
- has_sources: true
  method: derived
  name: Timely (Memory AS) Finops
  primary_unit: subscription
  service_category: ''
  slug: timely-finops
  template: false
image: https://www.timely.com/cdn/665734560acfe09755fa0223_opne.png
json_schemas:
- name: V1.Forecast
  property_count: 21
  slug: timely-v1-forecast
- name: V1.Hour
  property_count: 51
  slug: timely-v1-hour
- name: V1.InsightsResponse
  property_count: 35
  slug: timely-v1-insights-response
- name: V1.Project
  property_count: 55
  slug: timely-v1-project
- name: V1.Projects.Create
  property_count: 1
  slug: timely-v1-projects-create
- name: V1.Projects.Update
  property_count: 1
  slug: timely-v1-projects-update
jsonld:
- class_count: 67
  name: Timely Context
  property_count: 249
  slug: timely-context
layout: provider
modified: '2026-10-27'
name: Timely (Memory AS)
nav: Providers
network: true
overview: 'Timely (Memory AS) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Bulk Operations API, Clients API, Compliance API, and 18 more. Tagged areas include Company, Time Tracking, Artificial Intelligence, Software-as-a-Service, and Productivity.


  The Timely (Memory AS) catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Timely (Memory AS)''s developer surface includes changelog, authentication, support, pricing, engineering blog, getting-started guide, documentation, and 32 more developer resources.'
plans:
- name: Timely (Memory AS) Plans Pricing
  plan_count: 7
  slug: timely-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Timely (Memory AS) Rate Limits
  slug: timely-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Timely (Memory AS) API Rules
  rule_count: 64
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 14
  slug: timely-rules
scopes:
- name: Timely (Memory AS) Scopes
  scope_count: 1
  slug: timely-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.06
      facet: regulatory
      mean: 15.1
      score: 35.5
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 60.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.56
  coverage:
    artifact_dirs: 45
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 35.6
    contract_quality: 68.4
    developer_ergonomics: 41.3
    discoverability: 64.3
    operational_transparency: 31.0
  previous_composite: 68.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/timely/timely-2026-11-03T144756.png
security:
- kind: authentication
  name: Timely (Memory AS) Authentication
  slug: timely-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Timely (Memory AS) Domain Security
  slug: timely-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Timely (Memory AS) Trust Center
  slug: timely-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 3
skills:
- name: create-project
  slug: timely-create-project
  url: https://artifacts.apis.io/timely/skills/timely-create-project.md
- name: list-projects
  slug: timely-list-projects
  url: https://artifacts.apis.io/timely/skills/timely-list-projects.md
- name: log-time
  slug: timely-log-time
  url: https://artifacts.apis.io/timely/skills/timely-log-time.md
slug: timely
tags:
- Company
- Time Tracking
- Artificial Intelligence
- Software-as-a-Service
- Productivity
website: https://timelyapp.com/
---
