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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 224
  human_in_the_loop: 1
  name: FireHydrant Agentic Access
  operation_count: 411
  slug: firehydrant-agentic-access
  summary_line: 411 operations · 224 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.firehydrant.io/v1
  baseurl_source: declared
  description: The Audits API from FireHydrant — 1 operation(s) for audits.
  name: FireHydrant Audits API
  phrasing_intents:
  - id: getAuditEvent
    intent: Get an audit event
    question: Who changed a setting and when?
  phrasing_ops: 1
  slug: firehydrant-audits-api
- baseURL: https://api.firehydrant.io/v1
  baseurl_source: declared
  description: The Change Events API from FireHydrant — 2 operation(s) for change events.
  name: FireHydrant Change Events API
  phrasing_intents:
  - id: createChangeEvent
    intent: Create a change event
    question: How do I log a change event for a service?
  - id: getChangeEvent
    intent: Get a change event
    question: What summary and description does a change event have?
  - id: deleteChangeEvent
    intent: Delete a change event
    question: Can I remove a change event I logged by mistake?
  phrasing_ops: 3
  slug: firehydrant-change-events-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: The Changes API from FireHydrant — 1 operation(s) for changes.
  name: FireHydrant Changes API
  phrasing_intents:
  - id: listChangeTypes
    intent: List change types
    question: What change types are available for tracking?
  - id: listChanges
    intent: List changes
    question: Which changes have been recorded?
  - id: createChange
    intent: Create a change entry
    question: How do I log a new change?
  - id: listChangeEvents
    intent: List change events
    question: What change events happened in a time window?
  - id: createChangeEvent
    intent: Record a change event
    question: How do I log an incident or deployment as a change event?
  - id: getChangeEvent
    intent: Get a change event
    question: What details are stored on a change event?
  - id: deleteChangeEvent
    intent: Delete a change event
    question: How do I remove a change event?
  - id: updateChangeEvent
    intent: Update a change event
    question: How do I extend the end time of a change event?
  phrasing_ops: 19
  slug: firehydrant-changes-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: The Conversations API from FireHydrant — 1 operation(s) for conversations.
  name: FireHydrant Conversations API
  phrasing_intents:
  - id: listConversationComments
    intent: List comments on a conversation
    question: What comments have been posted on a conversation?
  - id: createConversationComment
    intent: Comment on a conversation
    question: How do I add a comment to a conversation?
  - id: getConversationComment
    intent: Get a conversation comment
    question: How do I read one comment on a conversation?
  - id: deleteConversationComment
    intent: Delete a conversation comment
    question: How do I delete a comment from a conversation?
  - id: updateConversationComment
    intent: Edit a conversation comment
    question: How do I edit a comment on a conversation?
  - id: listConversationCommentReactions
    intent: List reactions on a conversation comment
    question: Which reactions have been added to a conversation comment?
  - id: createConversationCommentReaction
    intent: React to a conversation comment
    question: How do I react to a comment in a conversation?
  - id: deleteConversationCommentReaction
    intent: Remove a reaction from a conversation comment
    question: How do I remove a reaction from a conversation comment?
  phrasing_ops: 9
  slug: firehydrant-conversations-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: The Environments API from FireHydrant — 2 operation(s) for environments.
  name: FireHydrant Environments API
  phrasing_intents:
  - id: listEnvironments
    intent: List environments in the v1 API
    question: Which environments exist in our organization?
  - id: createEnvironment
    intent: Create an environment in the v1 API
    question: How do I add a new environment to our organization?
  - id: getEnvironment
    intent: Get an environment in the v1 API
    question: What are the details of one environment in the v1 API?
  - id: deleteEnvironment
    intent: Archive an environment in the v1 API
    question: How do I archive an environment in the v1 API?
  - id: updateEnvironment
    intent: Update an environment in the v1 API
    question: How do I rename an existing environment in the v1 API?
  - id: getEnvironments
    intent: List environments
    question: Which environments are defined in Firehydrant?
  - id: postEnvironments
    intent: Create an environment in the legacy endpoint
    question: How do I add a new environment in the legacy endpoint?
  - id: getEnvironmentsByEnvironmentId
    intent: Retrieve an environment in the legacy endpoint
    question: What are the details of one environment in the legacy endpoint?
  phrasing_ops: 8
  slug: firehydrant-environments-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: The Functionalities API from FireHydrant — 1 operation(s) for functionalities.
  name: FireHydrant Functionalities API
  phrasing_intents:
  - id: listFunctionalities
    intent: List functionalities in the organization
    question: Which functionalities have been added to our organization?
  - id: createFunctionality
    intent: Create a functionality
    question: How do I create a new functionality for a team?
  - id: getFunctionality
    intent: Get a functionality
    question: What are the details of a single functionality?
  - id: deleteFunctionality
    intent: Archive a functionality
    question: How do I archive a functionality?
  - id: updateFunctionality
    intent: Update a functionality
    question: How do I rename a functionality?
  - id: getFunctionalityServices
    intent: List services under a functionality
    question: Which services belong to a given functionality?
  - id: getFunctionalities
    intent: List functionalities (legacy endpoint)
    question: Is there an older /functionalities endpoint for listing functionalities?
  - id: postFunctionalities
    intent: Create a feature functionality
    question: How do I add a new functionality to track a feature in FireHydrant?
  phrasing_ops: 8
  slug: firehydrant-functionalities-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: The Incidents API from FireHydrant — 5 operation(s) for incidents.
  name: FireHydrant Incidents API
  phrasing_intents:
  - id: getIncidentAiSummaryVoteStatus
    intent: Check whether an AI summary was voted on
    question: Has anyone voted on the AI-generated summary for an incident?
  - id: listIncidents
    intent: List incidents
    question: Which incidents are currently open in my organization?
  - id: createIncident
    intent: Create an incident
    question: How do I open a new incident from an alert?
  - id: getIncident
    intent: Get an incident
    question: What is the status and summary of a specific incident?
  - id: archiveIncident
    intent: Archive an incident
    question: How do I archive an incident so it's hidden from lists and metrics?
  - id: updateIncident
    intent: Update an incident
    question: Can I change the priority or severity of an existing incident?
  - id: deleteIncidentAlert
    intent: Remove an alert from an incident
    question: How do I detach an alert from an incident?
  - id: setIncidentAlertAsPrimary
    intent: Make an alert the primary alert on an incident
    question: How do I set an alert as the primary alert on an incident?
  phrasing_ops: 62
  slug: firehydrant-incidents-api
- baseURL: https://api.firehydrant.io/v1
  baseurl_source: declared
  description: The Ping API from FireHydrant — 1 operation(s) for ping.
  name: FireHydrant Ping API
  phrasing_intents:
  - id: ping
    intent: Check API connectivity and auth
    question: Is the FireHydrant API up and reachable?
  phrasing_ops: 1
  slug: firehydrant-ping-api
- baseURL: https://api.firehydrant.io/v1
  baseurl_source: declared
  description: The Priorities API from FireHydrant — 1 operation(s) for priorities.
  name: FireHydrant Priorities API
  phrasing_intents:
  - id: listPriorities
    intent: List incident priorities
    question: What priority levels are configured for incidents?
  - id: createPriority
    intent: Create an incident priority
    question: How do I add a new priority level for incidents?
  phrasing_ops: 2
  slug: firehydrant-priorities-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: The Runbooks API from FireHydrant — 2 operation(s) for runbooks.
  name: FireHydrant Runbooks API
  phrasing_intents:
  - id: listRunbookAudits
    intent: List runbook audit logs
    question: Who changed a runbook and when?
  - id: listRunbooks
    intent: List runbooks
    question: What runbooks are available for incidents?
  - id: createRunbook
    intent: Create a runbook
    question: How do I create a runbook for incident response?
  - id: listRunbookActions
    intent: List runbook actions
    question: Which integrations can I use in runbooks?
  - id: listRunbookExecutions
    intent: List runbook executions
    question: Which runbooks have been executed?
  - id: createRunbookExecution
    intent: Attach and execute a runbook on an incident
    question: How do I attach a runbook to an incident and start it?
  - id: getRunbookExecution
    intent: Get a runbook execution
    question: What is the status of a runbook execution?
  - id: deleteRunbookExecution
    intent: Terminate a runbook execution
    question: How do I stop a runbook execution that is still running?
  phrasing_ops: 22
  slug: firehydrant-runbooks-api
- baseURL: https://api.firehydrant.io/v1
  baseurl_source: declared
  description: The Scheduled Maintenances API from FireHydrant — 1 operation(s) for scheduled maintenances.
  name: FireHydrant Scheduled Maintenances API
  phrasing_intents:
  - id: createScheduledMaintenance
    intent: Schedule a maintenance window
    question: How do I schedule a planned maintenance window?
  phrasing_ops: 1
  slug: firehydrant-scheduled-maintenances-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: The Services API from FireHydrant — 2 operation(s) for services.
  name: FireHydrant Services API
  phrasing_intents:
  - id: ingestCatalogData
    intent: Ingest service catalog data
    question: How do I load my service catalog data into FireHydrant?
  - id: refreshCatalog
    intent: Refresh a service catalog
    question: How do I re-import a service catalog's data?
  - id: listInfrastructures
    intent: List infrastructure, functionality and environment objects
    question: Which infrastructure, functionality and environment objects exist?
  - id: createServiceDependency
    intent: Create a dependency between two services
    question: How do I record that one service depends on another?
  - id: getServiceDependency
    intent: Get a service dependency
    question: What are the details of one service dependency?
  - id: deleteServiceDependency
    intent: Delete a service dependency
    question: How do I remove a dependency between two services?
  - id: updateServiceDependency
    intent: Update a service dependency's note
    question: Can I change the note on an existing service dependency?
  - id: listServices
    intent: List services in the organization
    question: What services have been added to our organization?
  phrasing_ops: 24
  slug: firehydrant-services-api
- baseURL: https://api.firehydrant.io/v1
  baseurl_source: declared
  description: The Severities API from FireHydrant — 1 operation(s) for severities.
  name: FireHydrant Severities API
  phrasing_intents:
  - id: listSeverities
    intent: List incident severities
    question: What severity levels are configured for incidents?
  - id: createSeverity
    intent: Create an incident severity level
    question: How do I add a new severity level like Critical or Major?
  phrasing_ops: 2
  slug: firehydrant-severities-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: The Signals API from FireHydrant — 1 operation(s) for signals.
  name: FireHydrant Signals API
  phrasing_intents:
  - id: getSignalGroupedMetrics
    intent: Report grouped signal alert metrics
    question: How many signals did each team raise over a period?
  - id: getSignalsMttxAnalytics
    intent: Get mean time to acknowledge and resolve
    question: How long does it take my team to acknowledge and resolve signals?
  - id: getSignalsAnalyticsTimeseries
    intent: Report signal alert metrics over time
    question: How have signal alert counts trended over time?
  - id: debugSignal
    intent: Test a signal rule against signals
    question: Can I test a CEL signal expression against real signals before deploying it?
  - id: listSignalEmailTargets
    intent: List email targets for signals
    question: Which email addresses receive signals for my team?
  - id: createSignalEmailTarget
    intent: Create an email target for signals
    question: How do I have signals emailed to a team's inbox?
  - id: getSignalEmailTarget
    intent: Get a signal email target
    question: What rules and status expression does a specific signal email target use?
  - id: deleteSignalEmailTarget
    intent: Delete a signal email target
    question: How do I stop signals from being emailed to an address?
  phrasing_ops: 33
  slug: firehydrant-signals-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: The Teams API from FireHydrant — 2 operation(s) for teams.
  name: FireHydrant Teams API
  phrasing_intents:
  - id: listSchedules
    intent: List schedules imported from external sources
    question: Which schedules does FireHydrant pull in from our external sources?
  - id: listTeams
    intent: List teams in the organization
    question: Which teams exist in our organization?
  - id: createTeam
    intent: Create a team
    question: How do I create a new team?
  - id: getTeam
    intent: Get a team
    question: What are the details of a specific team?
  - id: archiveTeam
    intent: Archive a team
    question: How do I hide a team from lists and metrics?
  - id: updateTeam
    intent: Update a team
    question: How do I rename a team or change its description?
  - id: listTeamOnCallSchedules
    intent: List a team's on-call schedules
    question: Which on-call schedules does a team have?
  - id: createTeamOnCallSchedule
    intent: Create an on-call schedule for a team
    question: How do I set up an on-call schedule for a team?
  phrasing_ops: 14
  slug: firehydrant-teams-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  conformant_ops: 1
  description: Operations related to Account Settings
  name: FireHydrant Account Settings API
  phrasing_intents:
  - id: getAiPreferences
    intent: Get AI preferences
    question: What AI features are currently enabled for my account?
  - id: updateAiPreferences
    intent: Update AI preferences
    question: How do I turn on AI-generated incident summaries?
  - id: voteOnIncidentSummary
    intent: Vote on an AI-generated incident summary
    question: How do I upvote an AI-generated incident summary?
  - id: getBootstrap
    intent: Get initial application settings
    question: What initial settings does the application load with?
  - id: listEntitlements
    intent: List entitlements
    question: Which entitlements does my account have?
  - id: apiPingNoAuth
    intent: Check API connectivity without auth
    question: Is there an unauthenticated ping to test API connectivity?
  - id: apiPing
    intent: Check API connectivity
    question: How do I verify my API key works?
  - id: getSavedSearch
    intent: Get a saved search
    question: How do I retrieve one saved search?
  phrasing_ops: 10
  slug: firehydrant-account-settings-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: Operations related to Alerts
  name: FireHydrant Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List third-party alerts
    question: Which third-party alerts has FireHydrant ingested?
  - id: getAlert
    intent: Get a third-party alert
    question: What details does FireHydrant have for one third-party alert?
  - id: listIncidentAlerts
    intent: List alerts attached to an incident
    question: Which alerts have been attached to a given incident?
  - id: createIncidentAlerts
    intent: Attach third-party alerts to an incident
    question: How do I attach a third-party alert to an incident?
  - id: listAlertProcessingLogs
    intent: List alert processing log entries
    question: What did FireHydrant's alert processing do for a third-party alert?
  phrasing_ops: 5
  slug: firehydrant-alerts-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: Operations related to Communication
  name: FireHydrant Communication API
  phrasing_intents:
  - id: listStatusUpdateTemplates
    intent: List status update templates
    question: What status update templates are available for our incident response?
  - id: createStatusUpdateTemplate
    intent: Create a status update template
    question: How do I add a reusable template for status updates?
  - id: getStatusUpdateTemplate
    intent: Get a status update template
    question: What does one status update template contain?
  - id: deleteStatusUpdateTemplate
    intent: Delete a status update template
    question: How do I remove a status update template?
  - id: updateStatusUpdateTemplate
    intent: Update a status update template
    question: Can I change the text of an existing status update template?
  phrasing_ops: 5
  slug: firehydrant-communication-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: Operations related to Incident Settings
  name: FireHydrant Incident Settings API
  phrasing_intents:
  - id: listCustomFieldDefinitions
    intent: List custom field definitions
    question: What custom fields are defined for incidents?
  - id: createCustomFieldDefinition
    intent: Create a custom field
    question: How do I add a custom field to incidents?
  - id: deleteCustomFieldDefinition
    intent: Delete a custom field definition
    question: How do I remove a custom field definition?
  - id: updateCustomFieldDefinition
    intent: Update a custom field definition
    question: Can I rename a custom field definition?
  - id: getCustomFieldSelectOptions
    intent: List select options for a custom field
    question: What values can I pick for a custom select field?
  - id: getFormConfiguration
    intent: Get a form configuration
    question: How do I fetch a form configuration by its slug?
  - id: listIncidentRoles
    intent: List incident roles
    question: What roles are set up for incidents in my org?
  - id: createIncidentRole
    intent: Create an incident role
    question: How do I add a new role to the incident roster?
  phrasing_ops: 45
  slug: firehydrant-incident-settings-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: Operations related to Integrations
  name: FireHydrant Integrations API
  phrasing_intents:
  - id: listIntegrations
    intent: List all integrations
    question: Which integrations are available to connect?
  - id: listAwsCloudtrailBatches
    intent: List AWS CloudTrail batches
    question: Which AWS CloudTrail batches have been processed for my organization?
  - id: getAwsCloudTrailBatch
    intent: Get an AWS CloudTrail batch
    question: What events were included in a specific CloudTrail batch?
  - id: updateAwsCloudTrailBatch
    intent: Update an AWS CloudTrail batch
    question: How do I mark a CloudTrail batch as processed?
  - id: getAwsCloudtrailBatchEvents
    intent: List events in an AWS CloudTrail batch
    question: What API calls were recorded in a CloudTrail batch?
  - id: listAwsConnections
    intent: List AWS integration connections
    question: Which AWS accounts have integrations set up?
  - id: getAwsConnection
    intent: Get an AWS integration connection
    question: What role and status does a specific AWS connection use?
  - id: updateAwsConnection
    intent: Update an AWS integration connection
    question: How do I change the role an AWS connection assumes?
  phrasing_ops: 50
  slug: firehydrant-integrations-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: The metrics API from FireHydrant — 1 operation(s) for metrics.
  name: FireHydrant Metrics API
  phrasing_intents:
  - id: getV1MetricsMttx
    intent: Query infrastructure metrics over a date range
    question: How do I get infrastructure metrics for a custom query between two dates?
  phrasing_ops: 1
  slug: firehydrant-metrics-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: Operations related to Metrics/Reporting
  name: FireHydrant Metrics/Reporting API
  phrasing_intents:
  - id: listMeasurementDefinitions
    intent: List lifecycle measurement definitions
    question: What measurement definitions exist for lifecycle metrics?
  - id: createMeasurementDefinition
    intent: Create a lifecycle measurement definition
    question: How do I define a new lifecycle metric?
  - id: getMeasurementDefinition
    intent: Get a lifecycle measurement definition
    question: What does one measurement definition cover?
  - id: deleteMeasurementDefinition
    intent: Archive a lifecycle measurement definition
    question: How do I hide a lifecycle metric from reports?
  - id: updateMeasurementDefinition
    intent: Update a lifecycle measurement definition
    question: Can I rename an existing lifecycle measurement definition?
  - id: listIncidentMetrics
    intent: Report incident metrics over time
    question: How many incidents happened each day last month?
  - id: getMilestoneFunnelMetrics
    intent: Report milestone funnel metrics
    question: How many incidents reach each milestone over time?
  - id: listRetrospectiveMetrics
    intent: Report retrospective metrics for a date range
    question: What did we learn from incidents over a date range?
  phrasing_ops: 15
  slug: firehydrant-metrics-reporting-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: Operations related to Retrospectives
  name: FireHydrant Retrospectives API
  phrasing_intents:
  - id: listRetrospectiveQuestions
    intent: List retrospective questions
    question: What questions are configured for our incident retrospectives?
  - id: updateRetrospectiveQuestions
    intent: Update retrospective questions
    question: How do I change the questions asked in our retrospectives?
  - id: getRetrospectiveQuestion
    intent: Get a retrospective question
    question: What does one retrospective question ask?
  - id: listRetrospectiveReports
    intent: List retrospective reports
    question: Which incident retrospectives have been written?
  - id: createRetrospectiveReport
    intent: Create a retrospective report
    question: How do I start a retrospective report for an incident?
  - id: getPostMortemReport
    intent: Get a retrospective report
    question: What did our team write in a retrospective report?
  - id: updatePostMortemReport
    intent: Update a retrospective report
    question: Can I edit the summary of a retrospective report?
  - id: updateRetrospectiveField
    intent: Update a field in a retrospective report
    question: How do I change an answer in a retrospective report?
  phrasing_ops: 14
  slug: firehydrant-retrospectives-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: Operations related to SCIM
  name: FireHydrant SCIM API
  phrasing_intents:
  - id: getScimGroups
    intent: List teams via SCIM
    question: How do I list all teams in FireHydrant through SCIM?
  - id: createScimGroup
    intent: Create a team via SCIM
    question: How do I create a team through SCIM?
  - id: getScimGroup
    intent: Get a SCIM team
    question: How do I look up one team by its SCIM ID?
  - id: updateScimGroup
    intent: Update a SCIM team
    question: How do I rename a team and replace its members via SCIM?
  - id: deleteScimGroup
    intent: Delete a SCIM team
    question: How do I delete a team through SCIM?
  - id: getScimUsers
    intent: List users via SCIM
    question: How do I list all users in FireHydrant through SCIM?
  - id: createScimUser
    intent: Create a user via SCIM
    question: How do I provision a new user through SCIM?
  - id: getScimUser
    intent: Get a SCIM user
    question: How do I look up one user by its SCIM ID?
  phrasing_ops: 11
  slug: firehydrant-scim-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: Operations related to Status Pages
  name: FireHydrant Status Pages API
  phrasing_intents:
  - id: deleteIncidentStatusPage
    intent: Remove a status page from an incident
    question: How do I stop a status page from being attached to an incident?
  - id: createStatusPageSubscription
    intent: Subscribe to status page updates
    question: How do I sign up for status page notifications by email?
  - id: deleteNuncSubscription
    intent: Unsubscribe from status page notifications
    question: How do I stop receiving status page notifications?
  - id: listStatusPages
    intent: List hosted status pages
    question: Which hosted status pages does FireHydrant manage for my company?
  - id: createStatusPage
    intent: Create a hosted status page
    question: How do I create a new hosted status page for customer-facing status updates?
  - id: getStatusPage
    intent: Get a hosted status page
    question: What company name and website are on a hosted status page?
  - id: updateStatusPage
    intent: Update a hosted status page
    question: How do I change the company name or website on a hosted status page?
  - id: deleteStatusPage
    intent: Delete a hosted status page
    question: How do I delete a hosted status page and stop incident updates to it?
  phrasing_ops: 19
  slug: firehydrant-status-pages-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: Operations related to Tasks
  name: FireHydrant Tasks API
  phrasing_intents:
  - id: listChecklistTemplates
    intent: List checklist templates
    question: Which checklist templates exist in my FireHydrant organization?
  - id: createChecklistTemplate
    intent: Create a checklist template
    question: How do I create a reusable checklist template?
  - id: getChecklistTemplate
    intent: Get a checklist template
    question: What checks are in a particular checklist template?
  - id: deleteChecklistTemplate
    intent: Archive a checklist template
    question: How do I retire a checklist template?
  - id: updateChecklistTemplate
    intent: Update a checklist template
    question: Can I rename a checklist template or change its checks?
  - id: listIncidentTasks
    intent: List tasks on an incident
    question: What tasks are assigned to a specific incident?
  - id: createIncidentTask
    intent: Add a task to an incident
    question: How do I assign a new task to an incident?
  - id: getIncidentTask
    intent: Get a task on an incident
    question: What is the description and assignee of one task on an incident?
  phrasing_ops: 18
  slug: firehydrant-tasks-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: Operations related to Users
  name: FireHydrant Users API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the current user
    question: Who am I logged in as?
  - id: listUsers
    intent: List users in the organization
    question: Who are all the users in my organization?
  - id: getUser
    intent: Get a user by ID
    question: Can I look up one user by their ID?
  phrasing_ops: 3
  slug: firehydrant-users-api
- baseURL: https://api.firehydrant.io
  baseurl_source: contract
  description: Operations related to Webhooks
  name: FireHydrant Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are configured in FireHydrant?
  - id: createWebhook
    intent: Create a webhook
    question: How do I send incident events to a URL with a webhook?
  - id: getWebhook
    intent: Get a webhook
    question: What URL and state does a particular webhook have?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I point an existing webhook at a new URL?
  - id: listWebhookDeliveries
    intent: List deliveries to a webhook
    question: Did my webhook receive any recent deliveries?
  phrasing_ops: 6
  slug: firehydrant-webhooks-api
artifact_total: 60
asyncapis:
- description: ''
  name: Firehydrant Webhooks
  slug: firehydrant-webhooks
collections:
- collection_type: open
  name: FireHydrant REST Audits API
  slug: open-firehydrant-audits-api
- collection_type: open
  name: FireHydrant REST Audits Change Events API
  slug: open-firehydrant-change-events-api
- collection_type: open
  name: FireHydrant REST Audits Changes API
  slug: open-firehydrant-changes-api
- collection_type: open
  name: FireHydrant REST Audits Conversations API
  slug: open-firehydrant-conversations-api
- collection_type: open
  name: FireHydrant REST Audits Environments API
  slug: open-firehydrant-environments-api
- collection_type: open
  name: FireHydrant REST Audits Functionalities API
  slug: open-firehydrant-functionalities-api
- collection_type: open
  name: FireHydrant REST Audits Incidents API
  slug: open-firehydrant-incidents-api
- collection_type: open
  name: FireHydrant REST Audits Ping API
  slug: open-firehydrant-ping-api
- collection_type: open
  name: FireHydrant REST Audits Priorities API
  slug: open-firehydrant-priorities-api
- collection_type: open
  name: FireHydrant REST Audits Runbooks API
  slug: open-firehydrant-runbooks-api
- collection_type: open
  name: FireHydrant REST Audits Scheduled Maintenances API
  slug: open-firehydrant-scheduled-maintenances-api
- collection_type: open
  name: FireHydrant REST Audits Services API
  slug: open-firehydrant-services-api
- collection_type: open
  name: FireHydrant REST Audits Severities API
  slug: open-firehydrant-severities-api
- collection_type: open
  name: FireHydrant REST Audits Signals API
  slug: open-firehydrant-signals-api
- collection_type: open
  name: FireHydrant REST Audits Teams API
  slug: open-firehydrant-teams-api
- collection_type: open
  name: FireHydrant REST API
  slug: open-firehydrant
common:
- group: other
  href: https://artifacts.apis.io/firehydrant/capabilities/firehydrant-capability-edges.yml
  title: FireHydrant Business Capability Map
  type: CapabilityMap
  url: capabilities/firehydrant-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/firehydrant/agentic-access/firehydrant-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/firehydrant-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/firehydrant/security/firehydrant-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/firehydrant-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/firehydrant/security/firehydrant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firehydrant-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/firehydrant/authentication/firehydrant-authentication.yml
  title: ''
  type: Authentication
  url: authentication/firehydrant-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/firehydrant
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/firehydrant
- group: company
  title: ''
  type: Website
  url: https://firehydrant.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.firehydrant.com
- group: build
  title: ''
  type: Integrations
  url: https://firehydrant.com/integrations/
- group: company
  title: ''
  type: Blog
  url: https://firehydrant.com/rss.xml
- group: docs
  href: https://artifacts.apis.io/firehydrant/openapi/_original/firehydrant-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/firehydrant-api-openapi.yml
- group: other
  href: https://artifacts.apis.io/firehydrant/overlays/firehydrant-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firehydrant-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.firehydrant.com/reference/firehydrant-api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.firehydrant.com/reference/firehydrant-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.firehydrant.com/docs/admin-quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.firehydrant.com/docs/contacting-support
- group: commercial
  title: ''
  type: Pricing
  url: https://firehydrant.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.firehydrant.io/registrations/new/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firehydrant.com/legal/ssa/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firehydrant.com/legal/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.firehydrant.com/
- group: design
  href: https://artifacts.apis.io/firehydrant/lifecycle/firehydrant-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/firehydrant-lifecycle.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://firehydrant.com/changelog/
- group: operate
  href: https://artifacts.apis.io/firehydrant/changelog/firehydrant-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/firehydrant-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://firehydrant.com/security/
- group: auth
  href: https://artifacts.apis.io/firehydrant/security/firehydrant-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/firehydrant-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Compliance
  url: https://firehydrant.com/security/
- group: design
  href: https://artifacts.apis.io/firehydrant/conformance/firehydrant-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firehydrant-conformance.yml
- group: build
  href: https://artifacts.apis.io/firehydrant/packages/firehydrant-packages.yml
  title: ''
  type: Packages
  url: packages/firehydrant-packages.yml
- group: build
  href: https://artifacts.apis.io/firehydrant/packages/firehydrant-packages.yml
  title: ''
  type: SDKs
  url: packages/firehydrant-packages.yml
- group: build
  href: https://artifacts.apis.io/firehydrant/cli/firehydrant-cli.yml
  title: ''
  type: CLI
  url: cli/firehydrant-cli.yml
- group: agent
  href: https://artifacts.apis.io/firehydrant/mcp/firehydrant-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/firehydrant-mcp.yml
- group: build
  href: https://artifacts.apis.io/firehydrant/mcp/firehydrant-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/firehydrant-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/firehydrant/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/firehydrant/llms/firehydrant-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firehydrant-llms.txt
- group: design
  href: https://artifacts.apis.io/firehydrant/asyncapi/firehydrant-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/firehydrant-webhooks.yml
- group: design
  href: https://artifacts.apis.io/firehydrant/conventions/firehydrant-conventions.yml
  title: ''
  type: Conventions
  url: conventions/firehydrant-conventions.yml
- group: design
  href: https://artifacts.apis.io/firehydrant/errors/firehydrant-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/firehydrant-problem-types.yml
- group: design
  href: https://artifacts.apis.io/firehydrant/data-model/firehydrant-data-model.yml
  title: ''
  type: DataModel
  url: data-model/firehydrant-data-model.yml
- group: operate
  href: https://artifacts.apis.io/firehydrant/rate-limits/firehydrant-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/firehydrant-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/firehydrant/plans/firehydrant-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/firehydrant-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/firehydrant/finops/firehydrant-finops.yml
  title: ''
  type: FinOps
  url: finops/firehydrant-finops.yml
- group: commercial
  href: https://artifacts.apis.io/firehydrant/terms/firehydrant-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/firehydrant-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/firehydrant/privacy/firehydrant-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/firehydrant-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/firehydrant/compliance/firehydrant-compliance.yml
  title: ''
  type: Attestations
  url: compliance/firehydrant-compliance.yml
- group: other
  href: https://artifacts.apis.io/firehydrant/eligibility/firehydrant-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/firehydrant-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/firehydrant/data-license/firehydrant-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/firehydrant-data-license.yml
created: '2026-03-27'
description: FireHydrant is an incident management platform, now part of Freshworks, that covers the whole incident lifecycle — declaring and driving incidents from Slack or Microsoft Teams, Signals on-call scheduling and alerting, automated runbooks, a service catalog with environments and functionalities, its own hosted status pages, AI-enriched incident summaries, and retrospectives with analytics. Its REST API at api.firehydrant.io/v1 is a 373-operation, 228-path surface covering incidents, alerts, teams, runbooks, changes, integrations, webhooks and SCIM 2.0 provisioning, authenticated with a single organization API key sent as a Bearer token. FireHydrant also ships an official MCP server, first-party TypeScript and Go SDKs, a Terraform provider, and the fhcli change-event CLI.
finops:
- has_sources: true
  method: derived
  name: FireHydrant Finops
  primary_unit: responder
  service_category: ''
  slug: firehydrant-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/firehydrant.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 5 tools listed.
  name: FireHydrant
  slug: firehydrant
modified: '2026-09-16'
name: FireHydrant
nav: Providers
network: true
overview: 'FireHydrant publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Audits API, Change Events API, Changes API, and 25 more. Tagged areas include AIOps, Incident Management, On-Call, Alerting, and Status Pages.


  The FireHydrant catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  FireHydrant''s developer surface includes authentication, documentation, engineering blog, API reference, getting-started guide, support, pricing, and 41 more developer resources.'
plans:
- name: FireHydrant Plans Pricing
  plan_count: 3
  slug: firehydrant-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: FireHydrant Rate Limits
  slug: firehydrant-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: FireHydrant API Rules
  rule_count: 58
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 16
  slug: firehydrant-rules
score:
  band: exemplar
  composite: 69.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.08
  coverage:
    artifact_dirs: 41
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 18.2
    contract_quality: 59.2
    developer_ergonomics: 73.8
    discoverability: 71.7
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 96.6
      derived: 0
      marker_coverage: 3.4
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/firehydrant/firehydrant-2026-06-20T181235.png
security:
- kind: authentication
  name: FireHydrant Authentication
  slug: firehydrant-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: FireHydrant Domain Security
  slug: firehydrant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FireHydrant Vulnerability Disclosure
  slug: firehydrant-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: FireHydrant Trust Center
  slug: firehydrant-trust-center
  summary_line: SOC 2, ISO 27001, CSA STAR
skill_count: 5
skills:
- name: Declare and drive a FireHydrant incident
  slug: firehydrant-declare-and-drive-incident
  url: https://artifacts.apis.io/firehydrant/skills/firehydrant-declare-and-drive-incident.md
- name: Record change events from CI into FireHydrant
  slug: firehydrant-record-change-events-from-ci
  url: https://artifacts.apis.io/firehydrant/skills/firehydrant-record-change-events-from-ci.md
- name: Work a FireHydrant retrospective to publication
  slug: firehydrant-retrospective-workflow
  url: https://artifacts.apis.io/firehydrant/skills/firehydrant-retrospective-workflow.md
- name: Provision FireHydrant users and teams over SCIM 2.0
  slug: firehydrant-scim-provisioning
  url: https://artifacts.apis.io/firehydrant/skills/firehydrant-scim-provisioning.md
- name: Triage FireHydrant Signals alerts and find who is on call
  slug: firehydrant-triage-alerts-and-oncall
  url: https://artifacts.apis.io/firehydrant/skills/firehydrant-triage-alerts-and-oncall.md
slug: firehydrant
tags:
- AIOps
- Incident Management
- On-Call
- Alerting
- Status Pages
- Runbooks
- Site Reliability Engineering
- Observability
- Retrospectives
- DevOps
website: https://firehydrant.com
---
