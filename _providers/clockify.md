---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 110
  human_in_the_loop: 1
  name: Clockify Agentic Access
  operation_count: 166
  slug: clockify-agentic-access
  summary_line: 166 operations · 110 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: REST API for Clockify providing access to workspaces, users, groups, projects, tasks, clients, tags, time entries, reports, webhooks, and approvals. Authentication uses the X-Api-Key request header wi
  name: Clockify REST API
  slug: rest-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Approval API from Clockify — 5 operation(s) for approval.
  name: Clockify Approval API
  phrasing_intents:
  - id: getApprovalRequests
    intent: List time approval requests
    question: Which time entries are waiting for approval in my workspace?
  - id: createApprrovalRequest
    intent: Submit an approval request for the current period
    question: How do I submit a new approval request for the current period?
  - id: resubmitApprovalRequest
    intent: Resubmit entries for approval in a period
    question: How do I resubmit time entries that were rejected for approval?
  - id: createApprovalForOther
    intent: Submit an approval request for another user
    question: Can I submit an approval request on behalf of a teammate?
  - id: resubmitApprovalRequestForOther
    intent: Resubmit a user's entries for approval
    question: How do I resubmit a teammate's rejected entries for approval?
  - id: updateApprovalStatus
    intent: Approve or reject an approval request
    question: How do I approve an approval request?
  phrasing_ops: 6
  slug: clockify-approval-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Audit Log Report API from Clockify — 1 operation(s) for audit log report.
  name: Clockify Audit Log Report API
  phrasing_intents:
  - id: getAuditLogs
    intent: Generate an audit log report
    question: Who changed what in my workspace and when?
  phrasing_ops: 1
  slug: clockify-audit-log-report-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Balance API from Clockify — 2 operation(s) for balance.
  name: Clockify Balance API
  phrasing_intents:
  - id: getBalancesForPolicy
    intent: Get time-off balances under a policy
    question: How much time off is left under a given policy for each user?
  - id: updateBalance
    intent: Adjust a user's time-off balance
    question: How do I add or remove days from a user's time-off balance?
  - id: getBalancesForUser
    intent: Get a user's time-off balance
    question: How many time-off days does a specific user have?
  phrasing_ops: 3
  slug: clockify-balance-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Client API from Clockify — 2 operation(s) for client.
  name: Clockify Client API
  phrasing_intents:
  - id: getClients
    intent: List clients in a workspace
    question: Which clients are set up in my workspace?
  - id: createClient
    intent: Add a client
    question: How do I add a new client to a workspace?
  - id: deleteClient
    intent: Delete a client
    question: How do I remove a client from a workspace?
  - id: getClient
    intent: Get a client
    question: How do I look up one client by ID?
  - id: updateClient
    intent: Update a client
    question: How do I change a client's email or address?
  phrasing_ops: 5
  slug: clockify-client-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Custom fields API from Clockify — 4 operation(s) for custom fields.
  name: Clockify Custom fields API
  phrasing_intents:
  - id: ofWorkspace
    intent: List a workspace's custom fields
    question: What custom fields exist in my workspace?
  - id: create
    intent: Create a custom field on a workspace
    question: How do I add a custom field to a workspace?
  - id: delete
    intent: Delete a workspace custom field
    question: How do I delete a custom field from a workspace?
  - id: editCustomField
    intent: Update a workspace custom field
    question: Can I rename a custom field already on the workspace?
  - id: getCustomFieldsOfProject
    intent: List a project's custom fields
    question: Which custom fields are attached to a project?
  - id: removeDefaultValueOfProject
    intent: Remove a custom field from a project
    question: How do I stop a project from using a custom field?
  - id: editProjectCustomFieldDefaultValue
    intent: Set a project custom field's default value
    question: How do I set a default value for a custom field on a project?
  phrasing_ops: 7
  slug: clockify-custom-fields-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: For use case see [Entity Changes Use Cases](#tag/Entity-Changes:-Use-cases)
  name: Clockify Entity changes (Experimental) API
  phrasing_intents:
  - id: getCreatedEntityInfo
    intent: List entities created in a date range
    question: Which projects, tasks or time entries were created in my workspace this week?
  - id: getDeletedEntityInfo
    intent: List entities deleted in a date range
    question: Which projects or tasks were deleted from my workspace this week?
  - id: getUpdatedEntityInfo
    intent: List entities updated in a date range
    question: Which projects or tasks were updated in my workspace this week?
  phrasing_ops: 3
  slug: clockify-entity-changes-experimental-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Expense API from Clockify — 6 operation(s) for expense.
  name: Clockify Expense API
  phrasing_intents:
  - id: getExpenses
    intent: List expenses in a workspace
    question: How do I pull all expenses recorded in a workspace?
  - id: createExpense
    intent: Record an expense for a user
    question: Can I record a meal or travel expense for a teammate?
  - id: getCategories
    intent: List expense categories
    question: What expense categories exist in my workspace?
  - id: createExpenseCategory
    intent: Add an expense category
    question: How do I create a new expense category?
  - id: deleteCategory
    intent: Delete an expense category
    question: How do I permanently remove an expense category?
  - id: updateCategory
    intent: Rename or edit an expense category
    question: How do I rename an existing expense category?
  - id: updateExpenseCategoryStatus
    intent: Archive an expense category
    question: How do I archive an expense category?
  - id: deleteExpense
    intent: Delete an expense
    question: How do I delete an expense I recorded by mistake?
  phrasing_ops: 11
  slug: clockify-expense-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Expense Report API from Clockify — 1 operation(s) for expense report.
  name: Clockify Expense Report API
  phrasing_intents:
  - id: generateDetailedReportV1
    intent: Generate an expense report
    question: Can I pull expense reports for a date range?
  phrasing_ops: 1
  slug: clockify-expense-report-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Group API from Clockify — 4 operation(s) for group.
  name: Clockify Group API
  phrasing_intents:
  - id: getUserGroups
    intent: List user groups in a workspace
    question: Which user groups exist in my workspace?
  - id: createUserGroup
    intent: Create a user group
    question: How do I create a new user group in a workspace?
  - id: deleteUserGroup
    intent: Delete a user group
    question: How do I delete a user group?
  - id: updateUserGroup
    intent: Rename a user group
    question: Can I rename an existing user group?
  - id: addUser
    intent: Add a user to a group
    question: How do I add a user to a user group?
  - id: deleteUser
    intent: Remove a user from a group
    question: How do I take a user out of a group?
  phrasing_ops: 6
  slug: clockify-group-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Holiday API from Clockify — 3 operation(s) for holiday.
  name: Clockify Holiday API
  phrasing_intents:
  - id: getHolidays
    intent: List holidays in a workspace
    question: Which public holidays are set up in my workspace?
  - id: createHoliday
    intent: Add a holiday to a workspace
    question: How do I add a public holiday to my workspace?
  - id: getHolidaysInPeriod
    intent: List holidays in a date range
    question: Which holidays fall between two dates?
  - id: deleteHoliday
    intent: Delete a holiday
    question: How do I remove a holiday from my workspace?
  - id: updateHoliday
    intent: Update a holiday
    question: Can I change the dates of an existing holiday?
  phrasing_ops: 5
  slug: clockify-holiday-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Invoice API from Clockify — 12 operation(s) for invoice.
  name: Clockify Invoice API
  phrasing_intents:
  - id: getInvoices
    intent: List invoices in a workspace
    question: Which invoices have been issued in my workspace?
  - id: createInvoice
    intent: Create an invoice
    question: How do I bill a client with a new invoice?
  - id: getInvoicesInfo
    intent: Search invoices with a POST filter
    question: Can I search invoices by amount or balance with a POST body?
  - id: getInvoiceSettings
    intent: Get workspace invoice settings
    question: What language and defaults are set for invoices in my workspace?
  - id: updateInvoiceSettings
    intent: Change invoice language and defaults
    question: How do I change the language my invoices are generated in?
  - id: deleteInvoice
    intent: Delete an invoice
    question: How do I remove an invoice I no longer need?
  - id: getInvoice
    intent: Get an invoice
    question: What are the details of one invoice?
  - id: updateInvoice
    intent: Update an invoice
    question: How do I change the due date or discount on an existing invoice?
  phrasing_ops: 17
  slug: clockify-invoice-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Policy API from Clockify — 2 operation(s) for policy.
  name: Clockify Policy API
  phrasing_intents:
  - id: findPoliciesForWorkspace
    intent: List time-off policies in a workspace
    question: Which time-off policies exist in my workspace?
  - id: createPolicy
    intent: Create a time-off policy
    question: How do I set up a new time-off policy for a group of users?
  - id: deletePolicy
    intent: Delete a time-off policy
    question: How do I remove a time-off policy from a workspace?
  - id: getPolicy
    intent: Get a time-off policy
    question: What are the settings of a specific time-off policy?
  - id: updatePolicyStatus
    intent: Archive or unarchive a time-off policy
    question: How do I archive a time-off policy without deleting it?
  - id: updatePolicy
    intent: Update a time-off policy
    question: How do I change the users or user groups covered by a time-off policy?
  phrasing_ops: 6
  slug: clockify-policy-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Project API from Clockify — 8 operation(s) for project.
  name: Clockify Project API
  phrasing_intents:
  - id: getProjects
    intent: List projects in a workspace
    question: Which projects are in my Clockify workspace?
  - id: createNewProject
    intent: Create a project
    question: How do I create a new project in a workspace?
  - id: createProjectFromTemplate
    intent: Create a project from a template
    question: Can I clone a project from a template?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project from a workspace?
  - id: getProject
    intent: Get a project
    question: How do I look up one project by ID?
  - id: updateProject
    intent: Update a project
    question: How do I rename a project or change its color?
  - id: updateEstimate
    intent: Update a project's time or budget estimate
    question: How do I set a time estimate on a project?
  - id: updateMemberships
    intent: Set project memberships with rates
    question: How do I set each member's rate on a project?
  phrasing_ops: 12
  slug: clockify-project-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Scheduling API from Clockify — 10 operation(s) for scheduling.
  name: Clockify Scheduling API
  phrasing_intents:
  - id: getAllAssignments
    intent: List all scheduling assignments
    question: How do I see every scheduled assignment across the workspace?
  - id: getFilteredProjectTotals
    intent: Total scheduled hours per project
    question: How many hours are scheduled on each project in a date range?
  - id: getProjectTotalsForSingleProject
    intent: Total hours on one project
    question: How many hours are scheduled on a single project?
  - id: publishAssignments
    intent: Publish scheduled assignments
    question: How do I publish the schedule so users can see it?
  - id: createRecurring
    intent: Recur a user's assignment across a workspace
    question: How do I schedule a user to work a set number of hours per day on a project?
  - id: deleteRRecurringAssignment
    intent: Delete a recurring assignment
    question: How do I delete a recurring assignment?
  - id: editRecurring
    intent: Update a recurring assignment
    question: How do I change the hours or end date of a recurring assignment?
  - id: editRecurringPeriod
    intent: Change a recurring assignment's period
    question: How do I change how often a recurring assignment repeats?
  phrasing_ops: 11
  slug: clockify-scheduling-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: This endpoint group contains deprecated endpoints from the [Scheduling](#tag/Scheduling) endpoint group.
  name: Clockify Scheduling (Deprecated) API
  phrasing_intents:
  - id: getProjectTotals
    intent: Get scheduled time per project
    question: How much time is scheduled per project in a date range?
  phrasing_ops: 1
  slug: clockify-scheduling-deprecated-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Shared Report API from Clockify — 3 operation(s) for shared report.
  name: Clockify Shared Report API
  phrasing_intents:
  - id: generateSharedReportV1
    intent: Generate a shared report
    question: How do I get the data behind a shared report?
  - id: getSharedReportsV1
    intent: List my shared reports
    question: Which reports have I shared in a workspace?
  - id: saveSharedReportV1
    intent: Create a shared report
    question: How do I share a report with others?
  - id: deleteSharedReportV1
    intent: Delete a shared report
    question: How do I remove a shared report I no longer need?
  - id: updateSharedReportV1
    intent: Update a shared report
    question: Can I rename a shared report?
  phrasing_ops: 5
  slug: clockify-shared-report-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Tag API from Clockify — 2 operation(s) for tag.
  name: Clockify Tag API
  phrasing_intents:
  - id: getTags
    intent: List tags in a workspace
    question: What tags exist in my Clockify workspace?
  - id: createNewTag
    intent: Add a tag to a workspace
    question: How do I create a new tag for my workspace?
  - id: deleteTag
    intent: Delete a tag
    question: How do I delete a tag I no longer use?
  - id: getTag
    intent: Get a tag by ID
    question: What is the name and status of one tag?
  - id: updateTag
    intent: Rename or archive a tag
    question: How do I rename an existing tag?
  phrasing_ops: 5
  slug: clockify-tag-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Task API from Clockify — 4 operation(s) for task.
  name: Clockify Task API
  phrasing_intents:
  - id: getTasks
    intent: List tasks on a project
    question: What tasks are on a project?
  - id: createTask
    intent: Add a task to a project
    question: How do I add a new task to a project?
  - id: setTaskCostRate
    intent: Set a task's cost rate
    question: How do I set the cost rate for a task?
  - id: setTaskHourlyRate
    intent: Set a task's billable rate
    question: How do I bill a task at an hourly rate?
  - id: deleteTask
    intent: Delete a task from a project
    question: How do I remove a task from a project?
  - id: getTask
    intent: Get a task on a project
    question: What are the details of one task?
  - id: updateTask
    intent: Update a task on a project
    question: How do I rename a task or change its estimate?
  phrasing_ops: 7
  slug: clockify-task-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Team Report API from Clockify — 1 operation(s) for team report.
  name: Clockify Team Report API
  phrasing_intents:
  - id: generateAttendanceReport
    intent: Generate an attendance report
    question: How do I generate a team attendance report for a date range?
  phrasing_ops: 1
  slug: clockify-team-report-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: This endpoint group is deprecated and should not be used.
  name: Clockify Template (Deprecated) API
  phrasing_intents:
  - id: getTemplates
    intent: List templates in a workspace
    question: What templates are saved in my workspace?
  - id: createMany
    intent: Create templates in a workspace
    question: How do I save a new template in a workspace?
  - id: delete_1
    intent: Delete a template
    question: How do I delete a template from a workspace?
  - id: getTemplate
    intent: Get a template by ID
    question: How do I look up one template by its ID?
  - id: update
    intent: Rename a template
    question: How do I rename a template?
  phrasing_ops: 5
  slug: clockify-template-deprecated-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Time entry API from Clockify — 6 operation(s) for time entry.
  name: Clockify Time entry API
  phrasing_intents:
  - id: createTimeEntry
    intent: Add a time entry to a workspace
    question: How do I log time against a project in my workspace?
  - id: updateInvoicedStatus
    intent: Mark time entries as invoiced
    question: How do I mark several time entries as invoiced in one call?
  - id: getInProgressTimeEntries
    intent: List in-progress time entries
    question: Which time entries are currently running on my workspace?
  - id: deleteTimeEntry
    intent: Delete a time entry
    question: How do I delete a single time entry from a workspace?
  - id: getTimeEntry
    intent: Get a time entry
    question: What project and task is a particular time entry attached to?
  - id: updateTimeEntry
    intent: Update a time entry
    question: How do I change the end time of an existing time entry?
  - id: deleteMany
    intent: Delete several time entries for a user
    question: How do I delete multiple time entries for a user at once?
  - id: getTimeEntries
    intent: List a user's time entries
    question: What time entries has a user logged on a workspace?
  phrasing_ops: 12
  slug: clockify-time-entry-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Time Entry Report API from Clockify — 3 operation(s) for time entry report.
  name: Clockify Time Entry Report API
  phrasing_intents:
  - id: generateDetailedReport
    intent: Generate a detailed time entry report
    question: How do I get a detailed breakdown of time entries for a date range?
  - id: generateSummaryReport
    intent: Generate a summary time entry report
    question: How do I summarize time entries by project or user?
  - id: generateWeeklyReport
    intent: Generate a weekly time entry report
    question: How do I get a weekly summary of time entries?
  phrasing_ops: 3
  slug: clockify-time-entry-report-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Time Off API from Clockify — 4 operation(s) for time off.
  name: Clockify Time Off API
  phrasing_intents:
  - id: createTimeOffRequest
    intent: Request time off under a policy
    question: How do I request a vacation day under a time off policy?
  - id: deleteTimeOffRequest
    intent: Delete a time off request
    question: How do I cancel a vacation request under a time off policy?
  - id: changeTimeOffRequestStatus
    intent: Approve or reject a time off request
    question: How do I approve a team member's time off request?
  - id: createTimeOffRequestForOther
    intent: Request time off for another user
    question: How do I request leave on behalf of a teammate?
  - id: getTimeOffRequest
    intent: List time off requests in a workspace
    question: Which time off requests have been submitted in my workspace?
  phrasing_ops: 5
  slug: clockify-time-off-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The User API from Clockify — 8 operation(s) for user.
  name: Clockify User API
  phrasing_intents:
  - id: uploadImage
    intent: Upload a user profile photo
    question: How do I set a profile picture for my Clockify user?
  - id: getLoggedUser
    intent: Get my own user profile
    question: What are my own user details in Clockify?
  - id: getMemberProfile
    intent: Get another user's profile
    question: How do I see a teammate's profile details?
  - id: updateMemberProfileWithAdditionalData
    intent: Update a user's profile
    question: How do I change a teammate's name or work capacity?
  - id: getUsersOfWorkspace
    intent: List users in a workspace
    question: Who are the members of a workspace?
  - id: filterUsersOfWorkspace
    intent: Filter workspace users with a POST body
    question: Can I filter workspace users by name and account status in a POST request?
  - id: upsertUserCustomFieldValue
    intent: Set a user's custom field value
    question: How do I store a custom field value on a user?
  - id: getManagersOfUser
    intent: Find a user's managers
    question: Who manages a particular user?
  phrasing_ops: 10
  slug: clockify-user-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Webhooks API from Clockify — 5 operation(s) for webhooks.
  name: Clockify Webhooks API
  phrasing_intents:
  - id: getAddonWebhooks
    intent: List webhooks for an addon
    question: Which webhooks are registered for a specific addon in my workspace?
  - id: getWebhooks
    intent: List webhooks on a workspace
    question: What webhooks are set up across my whole workspace?
  - id: createWebhook
    intent: Create a webhook
    question: How do I send Clockify events to my own endpoint?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop Clockify from sending events to an endpoint?
  - id: getWebhook
    intent: Get a webhook
    question: What URL and event type does a specific webhook use?
  - id: updateWebhook
    intent: Update a webhook
    question: Can I change the URL or event type of an existing webhook?
  - id: getLogsForWebhook
    intent: Get a webhook's delivery logs
    question: Did my endpoint receive the events a webhook sent?
  - id: generateNewToken
    intent: Rotate a webhook's verification token
    question: How do I rotate a webhook's token so old payloads stop verifying?
  phrasing_ops: 8
  slug: clockify-webhooks-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: The Workspace API from Clockify — 8 operation(s) for workspace.
  name: Clockify Workspace API
  phrasing_intents:
  - id: getWorkspacesOfUser
    intent: List workspaces I belong to
    question: Which workspaces do I have access to in Clockify?
  - id: createWorkspace
    intent: Create a new workspace
    question: How do I create a new workspace for my team?
  - id: getWorkspaceOfUser
    intent: Get a workspace's details
    question: What are the details of one workspace?
  - id: setWorkspaceCostRate
    intent: Set a workspace's cost rate
    question: How do I set the cost rate for a workspace?
  - id: setWorkspaceHourlyRate
    intent: Set a workspace's billable rate
    question: How do I set the hourly billable rate for a workspace?
  - id: addUsers
    intent: Add a user to a workspace
    question: How do I invite a new person to a workspace?
  - id: updateUserStatus
    intent: Change a user's workspace status
    question: How do I deactivate a user in a workspace?
  - id: setCostRateForUser
    intent: Set a user's cost rate
    question: How do I set a user's cost rate for billing?
  phrasing_ops: 9
  slug: clockify-workspace-api
- baseURL: https://api.clockify.me/api/v1
  baseurl_source: declared
  description: This endpoint group contains deprecated endpoints from the [Workspace](#tag/Workspace) endpoint group.
  name: Clockify Workspace (Deprecated) API
  phrasing_intents:
  - id: removeMember
    intent: Remove a user from a workspace
    question: How do I remove a user from a workspace?
  phrasing_ops: 1
  slug: clockify-workspace-deprecated-api
artifact_total: 62
collections:
- collection_type: open
  name: Clockify Approval API
  slug: open-clockify-approval-api
- collection_type: open
  name: Clockify Approval Audit Log Report API
  slug: open-clockify-audit-log-report-api
- collection_type: open
  name: Clockify Approval Balance API
  slug: open-clockify-balance-api
- collection_type: open
  name: Clockify Approval Client API
  slug: open-clockify-client-api
- collection_type: open
  name: Clockify Approval Custom fields API
  slug: open-clockify-custom-fields-api
- collection_type: open
  name: Clockify Approval Entity changes (Experimental) API
  slug: open-clockify-entity-changes-experimental-api
- collection_type: open
  name: Clockify Approval Expense API
  slug: open-clockify-expense-api
- collection_type: open
  name: Clockify Approval Expense Report API
  slug: open-clockify-expense-report-api
- collection_type: open
  name: Clockify Approval Group API
  slug: open-clockify-group-api
- collection_type: open
  name: Clockify Approval Holiday API
  slug: open-clockify-holiday-api
- collection_type: open
  name: Clockify Approval Invoice API
  slug: open-clockify-invoice-api
- collection_type: open
  name: Clockify Approval Policy API
  slug: open-clockify-policy-api
- collection_type: open
  name: Clockify Approval Project API
  slug: open-clockify-project-api
- collection_type: open
  name: Clockify Approval Scheduling API
  slug: open-clockify-scheduling-api
- collection_type: open
  name: Clockify Approval Scheduling (Deprecated) API
  slug: open-clockify-scheduling-deprecated-api
- collection_type: open
  name: Clockify Approval Shared Report API
  slug: open-clockify-shared-report-api
- collection_type: open
  name: Clockify Approval Tag API
  slug: open-clockify-tag-api
- collection_type: open
  name: Clockify Approval Task API
  slug: open-clockify-task-api
- collection_type: open
  name: Clockify Approval Team Report API
  slug: open-clockify-team-report-api
- collection_type: open
  name: Clockify Approval Template (Deprecated) API
  slug: open-clockify-template-deprecated-api
- collection_type: open
  name: Clockify Approval Time entry API
  slug: open-clockify-time-entry-api
- collection_type: open
  name: Clockify Approval Time Entry Report API
  slug: open-clockify-time-entry-report-api
- collection_type: open
  name: Clockify Approval Time Off API
  slug: open-clockify-time-off-api
- collection_type: open
  name: Clockify Approval User API
  slug: open-clockify-user-api
- collection_type: open
  name: Clockify Approval Webhooks API
  slug: open-clockify-webhooks-api
- collection_type: open
  name: Clockify Approval Workspace API
  slug: open-clockify-workspace-api
- collection_type: open
  name: Clockify Approval Workspace (Deprecated) API
  slug: open-clockify-workspace-deprecated-api
- collection_type: open
  name: Clockify API
  slug: open-clockify
common:
- group: other
  href: https://artifacts.apis.io/clockify/capabilities/clockify-capability-edges.yml
  title: Clockify Business Capability Map
  type: CapabilityMap
  url: capabilities/clockify-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clockify/agentic-access/clockify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clockify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/clockify/security/clockify-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clockify-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clockify/security/clockify-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clockify-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clockify/security/clockify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clockify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/clockify/authentication/clockify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clockify-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clockify
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clockify
- group: company
  title: ''
  type: Website
  url: https://clockify.me
- group: docs
  title: ''
  type: Documentation
  url: https://docs.clockify.me/
- group: commercial
  title: ''
  type: Pricing
  url: https://clockify.me/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.clockify.me/en/signup
- group: operate
  title: ''
  type: Help Center
  url: https://clockify.me/help
- group: agent
  title: ''
  type: LlmsText
  url: https://api.clockify.me/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://clockify.me/blog/feed/
created: '2026-05-11'
description: Clockify is a time tracking and timesheet platform used by teams to track work hours across projects with a timer, manual timesheets, kiosk check-in, scheduling, expense tracking, invoicing, and reporting. The Clockify REST API exposes workspaces, users, projects, tasks, tags, clients, time entries, reports, and webhooks, and authenticates with an X-Api-Key header.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clockify.png
layout: provider
modified: '2026-05-11'
name: Clockify
nav: Providers
network: true
overview: 'Clockify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Approval API, Audit Log Report API, Balance API, and 25 more. Tagged areas include Time Tracking, Timesheets, Productivity, Project Management, and Reporting.


  The Clockify catalog on APIs.io includes 1 Spectral governance ruleset.


  Clockify''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, and 10 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Clockify API Rules
  rule_count: 54
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 13
  slug: clockify-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.7
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 46.6
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 27
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/clockify/clockify-2026-06-20T174530.png
security:
- kind: authentication
  name: Clockify Authentication
  slug: clockify-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Clockify Domain Security
  slug: clockify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clockify Vulnerability Disclosure
  slug: clockify-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Clockify Trust Center
  slug: clockify-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: clockify
tags:
- Time Tracking
- Timesheets
- Productivity
- Project Management
- Reporting
- Invoicing
- Workforce
website: https://clockify.me
---
