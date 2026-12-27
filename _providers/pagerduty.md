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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 167
  human_in_the_loop: 2
  name: PagerDuty Agentic Access
  operation_count: 337
  slug: pagerduty-agentic-access
  summary_line: 337 operations · 167 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://events.pagerduty.com
  baseurl_source: declared
  description: The PagerDuty Events API is a system for triggering, acknowledging, and resolving alerts from monitoring tools and other data sources.
  name: PagerDuty Events API
  slug: pagerduty-events-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: This describes your account's abilities by feature name. For example `"teams"`. An ability may be available to your account based on things like your pricing plan or account state.
  name: PagerDuty Abilities API
  phrasing_intents:
  - id: listAbilities
    intent: List my account's abilities
    question: Which features does my PagerDuty account have access to?
  - id: getAbility
    intent: Check whether my account has an ability
    question: Does my account have a particular feature ability?
  phrasing_ops: 2
  slug: pagerduty-abilities-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Developers can write their own functionality to insert into PagerDuty's UI.
  name: PagerDuty Add-Ons API
  phrasing_intents:
  - id: listAddon
    intent: List installed add-ons
    question: Which add-ons are installed on my account?
  - id: createAddon
    intent: Install a custom add-on
    question: How do I add my own custom UI piece to PagerDuty?
  - id: getAddon
    intent: Get an add-on
    question: What are the details of a specific add-on?
  - id: deleteAddon
    intent: Delete an add-on
    question: How do I remove an add-on I no longer use?
  - id: updateAddon
    intent: Update an add-on
    question: Can I change the URL of an existing add-on?
  phrasing_ops: 5
  slug: pagerduty-add-ons-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Alert Grouping Settings allow you to configure how alerts in services are grouped together into incidents.
  name: PagerDuty Alert Grouping Settings API
  phrasing_intents:
  - id: listAlertGroupingSettings
    intent: List alert grouping settings
    question: Which alert grouping settings are configured for my services?
  - id: postAlertGroupingSettings
    intent: Create an alert grouping setting
    question: How do I group alerts automatically for a service?
  - id: getAlertGroupingSetting
    intent: Get an alert grouping setting
    question: What grouping rules does a particular setting use?
  - id: deleteAlertGroupingSetting
    intent: Delete an alert grouping setting
    question: Can I delete an alert grouping setting I no longer use?
  - id: putAlertGroupingSetting
    intent: Update an alert grouping setting
    question: How do I change the grouping rules of an existing setting?
  phrasing_ops: 5
  slug: pagerduty-alert-grouping-settings-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Provides enriched incident data.
  name: PagerDuty Analytics API
  phrasing_intents:
  - id: getAnalyticsMetricsIncidentsAll
    intent: Get aggregated incident metrics across the account
    question: How long do incidents take to resolve across my whole account?
  - id: getAnalyticsMetricsIncidentsEscalationPolicy
    intent: Get escalation policy incident metrics
    question: How long does it take to engage responders under each escalation policy?
  - id: getAnalyticsMetricsIncidentsEscalationPolicyAll
    intent: Get escalation policy metrics across the account
    question: What is the average time to engage across all escalation policies?
  - id: getAnalyticsMetricsIncidentsService
    intent: Get service incident metrics
    question: How long does it take to resolve incidents for each service?
  - id: getAnalyticsMetricsIncidentsServiceAll
    intent: Get service metrics across the account
    question: What is the average time to resolve incidents across all services?
  - id: getAnalyticsMetricsIncidentsTeam
    intent: Get team incident metrics
    question: How long does it take to engage responders on each team?
  - id: getAnalyticsMetricsIncidentsTeamAll
    intent: Get team metrics across the account
    question: What is the average time to engage across all teams?
  - id: getAnalyticsMetricsRespondersAll
    intent: Get responder metrics across the account
    question: How long does it take responders to resolve incidents across the account?
  phrasing_ops: 13
  slug: pagerduty-analytics-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Provides audit record data.
  name: PagerDuty Audit API
  phrasing_intents:
  - id: listAuditRecords
    intent: List audit trail records
    question: Who changed what in our account recently?
  phrasing_ops: 1
  slug: pagerduty-audit-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Automation Actions invoke jobs that are staged in Runbook Automation or Process Automation.
  name: PagerDuty Automation Actions API
  phrasing_intents:
  - id: createAutomationAction
    intent: Create an automation action
    question: How do I create a script, process or runbook automation action?
  - id: getAllAutomationActions
    intent: List automation actions
    question: Which automation actions are available in my account?
  - id: getAutomationAction
    intent: Get an automation action
    question: What does a specific automation action contain?
  - id: deleteAutomationAction
    intent: Delete an automation action
    question: How do I delete an automation action?
  - id: updateAutomationAction
    intent: Update an automation action
    question: How do I change an existing automation action?
  - id: createAutomationActionInvocation
    intent: Invoke an automation action
    question: How do I run an automation action on an incident?
  - id: getAutomationActionsActionServiceAssociations
    intent: List services an action runs on
    question: Which services does an automation action run on?
  - id: createAutomationActionServiceAssocation
    intent: Associate an action with a service
    question: How do I make an automation action run on a specific service?
  phrasing_ops: 25
  slug: pagerduty-automation-actions-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Business services model capabilities that span multiple technical services and that may be owned by several different teams.
  name: PagerDuty Business Services API
  phrasing_intents:
  - id: listBusinessServices
    intent: List business services
    question: Which business services exist in my account?
  - id: createBusinessService
    intent: Create a business service
    question: How do I model a capability that spans several technical services?
  - id: getBusinessService
    intent: Get a business service
    question: What are the details of one business service?
  - id: deleteBusinessService
    intent: Delete a business service
    question: Can I delete a business service?
  - id: updateBusinessService
    intent: Update a business service
    question: Can I rename or change a business service?
  - id: createBusinessServiceAccountSubscription
    intent: Subscribe an account to a business service
    question: How do I subscribe my account to a business service?
  - id: removeBusinessServiceAccountSubscription
    intent: Unsubscribe an account from a business service
    question: How do I stop my account receiving notifications for a business service?
  - id: getBusinessServiceSubscribers
    intent: List subscribers to a business service
    question: Who is subscribed to a business service?
  phrasing_ops: 16
  slug: pagerduty-business-services-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Change Events enable you to send informational events about recent changes such as code deploys and system config changes from any system that can make an outbound HTTP connection. These events do not
  name: PagerDuty Change Events API
  phrasing_intents:
  - id: listChangeEvents
    intent: List change events across the account
    question: What change events have happened across my whole account recently?
  - id: createChangeEvent
    intent: Send a change event to PagerDuty
    question: How do I send a change event for a planned maintenance or configuration roll out?
  - id: getChangeEvent
    intent: Get a change event
    question: What details are recorded on one change event?
  - id: updateChangeEvent
    intent: Update a change event
    question: Can I edit a change event after it has been sent?
  - id: listIncidentRelatedChangeEvents
    intent: List change events correlated with an incident
    question: Which changes were correlated with a particular incident?
  - id: listServiceChangeEvents
    intent: List change events for a service
    question: What changes have been made to a specific service?
  phrasing_ops: 6
  slug: pagerduty-change-events-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: The Change Tags API from PagerDuty — 1 operation(s) for change tags.
  name: PagerDuty Change Tags API
  phrasing_intents:
  - id: createEntityTypeByIdChangeTags
    intent: Assign tags to an entity
    question: How do I tag an escalation policy, team or user?
  phrasing_ops: 1
  slug: pagerduty-change-tags-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Custom fields allow you to enrich PagerDuty incidents with critical and helpful metadata throughout the incident lifecycle.
  name: PagerDuty Custom Fields API
  phrasing_intents:
  - id: createCustomFieldsField
    intent: Create a custom field on incidents
    question: How do I add a custom field to incidents?
  - id: listCustomFieldsFields
    intent: List custom fields on incidents
    question: What custom fields are defined on my incidents?
  - id: getCustomFieldsField
    intent: Get a custom field on incidents
    question: What type and options does a custom field have?
  - id: updateCustomFieldsField
    intent: Update a custom field on incidents
    question: How do I rename or change a custom field?
  - id: deleteCustomFieldsField
    intent: Delete a custom field on incidents
    question: How do I remove a custom field?
  - id: createCustomFieldsFieldOption
    intent: Add an option to a custom field
    question: How do I add a new option to a custom field?
  - id: listCustomFieldsFieldOptions
    intent: List options of a custom field
    question: What options are available for a custom field?
  - id: updateCustomFieldsFieldOption
    intent: Update an option of a custom field
    question: How do I rename an existing option on a custom field?
  phrasing_ops: 9
  slug: pagerduty-custom-fields-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Escalation policies define which user should be alerted at which time.
  name: PagerDuty Escalation Policies API
  phrasing_intents:
  - id: listEscalationPolicies
    intent: List escalation policies
    question: Which escalation policies are defined for alerting users over time?
  - id: createEscalationPolicy
    intent: Create an escalation policy
    question: How do I define who gets alerted and when with a new escalation policy?
  - id: getEscalationPolicy
    intent: Get an escalation policy
    question: What rules does a specific escalation policy contain?
  - id: deleteEscalationPolicy
    intent: Delete an escalation policy
    question: How do I remove an escalation policy that is no longer used?
  - id: updateEscalationPolicy
    intent: Update an escalation policy
    question: Can I change the escalation rules of an existing policy?
  - id: listEscalationPolicyAuditRecords
    intent: List audit records for an escalation policy
    question: Who changed an escalation policy and when?
  phrasing_ops: 6
  slug: pagerduty-escalation-policies-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Event Orchestrations allow you to route events to an endpoint and create collections of Event Orchestrations, which define sets of actions to take based on event content.
  name: PagerDuty Event Orchestrations API
  phrasing_intents:
  - id: listEventOrchestrations
    intent: List global event orchestrations
    question: Which global event orchestrations exist on my account?
  - id: postOrchestration
    intent: Create a global event orchestration
    question: How do I create a global event orchestration that routes events by content?
  - id: getOrchestration
    intent: Get a global event orchestration
    question: What global rules and router rules does a specific orchestration have?
  - id: updateOrchestration
    intent: Update a global event orchestration
    question: How do I change the global rules on an existing orchestration?
  - id: deleteOrchestration
    intent: Delete a global event orchestration
    question: What happens to events sent to a routing key once its orchestration is deleted?
  - id: listOrchestrationIntegrations
    intent: List integrations for an orchestration
    question: Which integrations are attached to an event orchestration?
  - id: postOrchestrationIntegration
    intent: Create an integration for an orchestration
    question: How do I get a new routing key for an event orchestration?
  - id: getOrchestrationIntegration
    intent: Get an integration for an orchestration
    question: What routing key does a specific integration on an orchestration have?
  phrasing_ops: 31
  slug: pagerduty-event-orchestrations-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: A PagerDuty extension vendor represents a specific type of outbound extension such as Generic Webhook, Slack, ServiceNow.
  name: PagerDuty Extension Schemas API
  phrasing_intents:
  - id: listExtensionSchemas
    intent: List extension schemas
    question: Which extension vendors like Slack or ServiceNow are available to build outbound extensions?
  - id: getExtensionSchema
    intent: Get an extension schema
    question: What does a specific extension vendor schema define?
  phrasing_ops: 2
  slug: pagerduty-extension-schemas-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Extensions are representations of Extension Schema objects that are attached to Services.
  name: PagerDuty Extensions API
  phrasing_intents:
  - id: listExtensions
    intent: List service extensions
    question: Which extensions are attached to my services?
  - id: createExtension
    intent: Create a service extension
    question: How do I attach a new extension to a service?
  - id: getExtension
    intent: Get a service extension
    question: What are the details of one extension?
  - id: deleteExtension
    intent: Delete a service extension
    question: Can I remove an extension from a service?
  - id: updateExtension
    intent: Update a service extension
    question: Can I change an existing extension?
  - id: enableExtension
    intent: Enable a disabled extension
    question: How do I turn a disabled extension back on?
  phrasing_ops: 6
  slug: pagerduty-extensions-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: An Incident Workflow is a sequence of configurable Steps and associated Triggers that can execute automated Actions for a given Incident.
  name: PagerDuty Incident Workflows API
  phrasing_intents:
  - id: listIncidentWorkflows
    intent: List incident workflows
    question: Which incident workflows are configured in my account?
  - id: postIncidentWorkflow
    intent: Create an incident workflow
    question: How do I create a new incident workflow?
  - id: getIncidentWorkflow
    intent: Get an incident workflow
    question: What steps and triggers does a specific incident workflow have?
  - id: deleteIncidentWorkflow
    intent: Delete an incident workflow
    question: How do I delete an incident workflow?
  - id: putIncidentWorkflow
    intent: Update an incident workflow
    question: Can I change the steps or triggers of an existing incident workflow?
  - id: createIncidentWorkflowInstance
    intent: Start an instance of an incident workflow
    question: How do I trigger an incident workflow on an incident?
  - id: listIncidentWorkflowActions
    intent: List incident workflow actions
    question: What actions can I use in an incident workflow?
  - id: getIncidentWorkflowAction
    intent: Get an action in a workflow
    question: What does a particular workflow action in Incident Workflows do?
  phrasing_ops: 15
  slug: pagerduty-incident-workflows-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: An incident represents a problem or an issue that needs to be addressed and resolved. Incidents trigger on a service, which prompts notifications to go out to on-call responders per the service's esca
  name: PagerDuty Incidents API
  phrasing_intents:
  - id: listIncidents
    intent: List incidents
    question: What incidents have been opened on a particular service?
  - id: updateIncidents
    intent: Acknowledge, resolve or escalate many incidents
    question: Can I resolve several incidents in one call?
  - id: createIncident
    intent: Create an incident without a monitoring event
    question: Can I open an incident manually from my own system?
  - id: getIncident
    intent: Get an incident
    question: What is the current status and urgency of an incident?
  - id: updateIncident
    intent: Acknowledge, resolve or escalate an incident
    question: How do I resolve a single incident?
  - id: listIncidentAlerts
    intent: List alerts for an incident
    question: What alerts triggered a given incident?
  - id: updateIncidentAlerts
    intent: Resolve or reassign many alerts
    question: Can I resolve several alerts on an incident at once?
  - id: getIncidentAlert
    intent: Get an alert
    question: What caused a specific alert on an incident?
  phrasing_ops: 26
  slug: pagerduty-incidents-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Licenses are allocated to Users to allow for per-User access to PagerDuty functionality within an Account.
  name: PagerDuty Licenses API
  phrasing_intents:
  - id: listLicenseAllocations
    intent: List license allocations to users
    question: Which users in my account hold a license?
  - id: listLicenses
    intent: List licenses in the account
    question: What license types does my account have?
  phrasing_ops: 2
  slug: pagerduty-licenses-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: A log of all the events that happen to an Incident, and these are exposed as Log Entries.
  name: PagerDuty Log Entries API
  phrasing_intents:
  - id: listLogEntries
    intent: List incident log entries
    question: How do I see every event that happened to an incident?
  - id: getLogEntry
    intent: Get an incident log entry
    question: How do I read the details of one log entry?
  - id: updateLogEntryChannel
    intent: Update an incident log entry's channel
    question: How do I change which channel a log entry was sent to?
  phrasing_ops: 3
  slug: pagerduty-log-entries-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: A Maintenance Window is used to temporarily disable one or more Services for a set period of time.
  name: PagerDuty Maintenance Windows API
  phrasing_intents:
  - id: listMaintenanceWindows
    intent: List maintenance windows
    question: Which services are on maintenance right now?
  - id: createMaintenanceWindow
    intent: Create a maintenance window
    question: How do I schedule downtime for a service?
  - id: getMaintenanceWindow
    intent: Get a maintenance window
    question: What services and times does a maintenance window cover?
  - id: deleteMaintenanceWindow
    intent: End or delete a maintenance window
    question: How do I end a maintenance window that's still in progress?
  - id: updateMaintenanceWindow
    intent: Update a maintenance window
    question: Can I change the end time of an existing maintenance window?
  phrasing_ops: 5
  slug: pagerduty-maintenance-windows-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: A Notification is created when an Incident is triggered or escalated.
  name: PagerDuty Notifications API
  phrasing_intents:
  - id: listNotifications
    intent: List notifications sent to a user
    question: Which SMS, email, phone and push notifications did PagerDuty send to me?
  phrasing_ops: 1
  slug: pagerduty-notifications-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: An on-call represents a contiguous unit of time for which a User will be on call for a given Escalation Policy and Escalation Rules
  name: PagerDuty On-Calls API
  phrasing_intents:
  - id: listOnCalls
    intent: List on-call schedules
    question: Who is on call for each escalation policy right now?
  phrasing_ops: 1
  slug: pagerduty-on-calls-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Provides paused Incident reporting data on services and accounts that have paused Alerts.
  name: PagerDuty Paused Incident Reports API
  phrasing_intents:
  - id: getPausedIncidentReportAlerts
    intent: List alerts paused during a period
    question: Which alerts were triggered or resolved while paused over a date range?
  - id: getPausedIncidentReportCounts
    intent: Count paused incident usage
    question: How many incidents were paused during a period?
  phrasing_ops: 2
  slug: pagerduty-paused-incident-reports-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: A priority is a label representing the importance and impact of an incident. This feature is only available on Standard and Enterprise plans.
  name: PagerDuty Priorities API
  phrasing_intents:
  - id: listPriorities
    intent: List incident priorities
    question: What priority levels are configured for incidents?
  phrasing_ops: 1
  slug: pagerduty-priorities-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Response Plays are a package of Incident Actions that can be applied during an Incident's life cycle.
  name: PagerDuty Response Plays API
  phrasing_intents:
  - id: listResponsePlays
    intent: List response plays
    question: What response plays are available for my incident response?
  - id: createResponsePlay
    intent: Create a response play
    question: How do I create a reusable package of incident actions?
  - id: getResponsePlay
    intent: Get a response play
    question: What actions does a particular response play contain?
  - id: updateResponsePlay
    intent: Update a response play
    question: How do I change the actions in an existing response play?
  - id: deleteResponsePlay
    intent: Delete a response play
    question: How do I delete a response play I no longer use?
  - id: runResponsePlay
    intent: Run a response play on an incident
    question: How do I apply a response play to an incident?
  phrasing_ops: 6
  slug: pagerduty-response-plays-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Rulesets allow you to route events to an endpoint and create collections of Event Rules, which define sets of actions to take based on event content.
  name: PagerDuty Rulesets API
  phrasing_intents:
  - id: listRulesets
    intent: List event rulesets
    question: Which event rulesets are configured in my account?
  - id: createRuleset
    intent: Create an event ruleset
    question: How do I create a new ruleset to route events to an endpoint?
  - id: getRuleset
    intent: Get an event ruleset
    question: What are the details of one event ruleset?
  - id: updateRuleset
    intent: Update an event ruleset
    question: How do I change the configuration of an existing ruleset?
  - id: deleteRuleset
    intent: Delete an event ruleset
    question: How do I delete a ruleset I no longer need?
  - id: listRulesetEventRules
    intent: List event rules in a ruleset
    question: Which event rules are on a particular ruleset?
  - id: createRulesetEventRule
    intent: Add an event rule to a ruleset
    question: How do I add a new event rule to a ruleset?
  - id: getRulesetEventRule
    intent: Get an event rule in a ruleset
    question: What condition and actions does one event rule in a ruleset have?
  phrasing_ops: 10
  slug: pagerduty-rulesets-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: A Schedule determines the time periods that users are On-Call.
  name: PagerDuty Schedules API
  phrasing_intents:
  - id: listSchedules
    intent: List on-call schedules
    question: Which on-call schedules exist in my account?
  - id: createSchedule
    intent: Create an on-call schedule
    question: How do I set up a new on-call rotation?
  - id: getSchedule
    intent: Get an on-call schedule
    question: Who is on call in a schedule over a given period?
  - id: deleteSchedule
    intent: Delete an on-call schedule
    question: How do I remove an old on-call schedule?
  - id: updateSchedule
    intent: Update an on-call schedule
    question: How do I change the rotation on an existing schedule?
  - id: listSchedulesAuditRecords
    intent: List a schedule's audit records
    question: Who changed an on-call schedule and when?
  - id: listScheduleOverrides
    intent: List overrides on a schedule
    question: Which overrides are in place on a schedule for a time range?
  - id: createScheduleOverride
    intent: Create overrides on a schedule
    question: How do I put a specific person on call for a shift?
  phrasing_ops: 11
  slug: pagerduty-schedules-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Services are categorized into technical and business services. Dependencies can be created via any combination of these services.
  name: PagerDuty Service Dependencies API
  phrasing_intents:
  - id: createServiceDependency
    intent: Create dependencies between two services
    question: How do I model that Service A depends on Service B?
  - id: getBusinessServiceServiceDependencies
    intent: List a business service's dependencies
    question: Which services does a business service depend on?
  - id: deleteServiceDependency
    intent: Remove dependencies between two services
    question: How do I stop Service A from depending on Service B?
  - id: getTechnicalServiceServiceDependencies
    intent: Get a technical service's immediate dependencies
    question: Which other services directly depend on a given technical service?
  phrasing_ops: 4
  slug: pagerduty-service-dependencies-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: The Services API from PagerDuty — 8 operation(s) for services.
  name: PagerDuty Services API
  phrasing_intents:
  - id: listServices
    intent: List services
    question: Which services exist in my account?
  - id: createService
    intent: Create a service
    question: How do I create a new service to open incidents against?
  - id: getService
    intent: Get a service
    question: What are the details of one service?
  - id: deleteService
    intent: Delete a service
    question: How do I delete a service I no longer use?
  - id: updateService
    intent: Update a service
    question: How do I rename or change a service?
  - id: listServiceAuditRecords
    intent: List a service's audit records
    question: Who changed a service and when?
  - id: createServiceIntegration
    intent: Create an integration for a service
    question: How do I add an integration to a service?
  - id: updateServiceIntegration
    intent: Update an integration on a service
    question: How do I change an existing integration on a service?
  phrasing_ops: 15
  slug: pagerduty-services-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Standards help provide a clear understanding of what a good service configuration looks like, allowing to share and enforce organization guidelines across services to ensure adherence to best practice
  name: PagerDuty Standards API
  phrasing_intents:
  - id: listStandards
    intent: List standards across the account
    question: Which standards are defined across my whole account?
  - id: updateStandard
    intent: Update a standard
    question: How do I change the values or exclusions of an existing standard?
  - id: listResourceStandardsManyServices
    intent: Score many resources against a standard
    question: How do I score a batch of resources against a standard?
  - id: listResourceStandards
    intent: Score one resource against a standard
    question: What standards score does a single resource get?
  phrasing_ops: 4
  slug: pagerduty-standards-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Status Dashboards represent user-defined views for the Status Dashboard product that are limited to specific Business Services rather than the whole set of top-level Business Services (those with no d
  name: PagerDuty Status Dashboards API
  phrasing_intents:
  - id: listStatusDashboards
    intent: List custom status dashboards
    question: Which custom status dashboards exist in my account?
  - id: getStatusDashboardById
    intent: Get a status dashboard by ID
    question: How do I fetch a status dashboard using its ID?
  - id: getStatusDashboardServiceImpactsById
    intent: Get impacted services on a dashboard by ID
    question: Which business services are most impacted on a status dashboard?
  - id: getStatusDashboardByUrlSlug
    intent: Get a status dashboard by URL slug
    question: How do I fetch a status dashboard using its URL slug?
  - id: getStatusDashboardServiceImpactsByUrlSlug
    intent: Get impacted business services on a status dashboard
    question: What services are currently affected on a shared status dashboard?
  phrasing_ops: 5
  slug: pagerduty-status-dashboards-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Status Pages can be public or private read-only pages, that display the status of some predefined set of services, to be shared with customers or internal stakeholders.
  name: PagerDuty Status Pages API
  phrasing_intents:
  - id: listStatusPages
    intent: List status pages
    question: Which status pages do we have?
  - id: listStatusPageImpacts
    intent: List impacts on a status page
    question: What incidents are currently impacting a status page?
  - id: getStatusPageImpact
    intent: Get one impact on a status page
    question: What does a specific impact on a status page say?
  - id: listStatusPageServices
    intent: List services on a status page
    question: Which services are listed on a status page?
  - id: getStatusPageService
    intent: Get one service on a status page
    question: What does a single service listed on a status page report?
  - id: listStatusPageSeverities
    intent: List severities on a status page
    question: What severity levels are used on a status page?
  - id: getStatusPageSeverity
    intent: Get one severity on a status page
    question: What does a specific severity on a status page say?
  - id: listStatusPageStatuses
    intent: List statuses on a status page
    question: What statuses have been posted on a status page?
  phrasing_ops: 27
  slug: pagerduty-status-pages-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: The Tags API from PagerDuty — 4 operation(s) for tags.
  name: PagerDuty Tags API
  phrasing_intents:
  - id: getEntityTypeByIdTags
    intent: List tags applied to a user, team or escalation policy
    question: Which tags are applied to a particular escalation policy?
  - id: listTags
    intent: List all account tags
    question: What tags exist in my PagerDuty account?
  - id: createTags
    intent: Create a tag
    question: How do I create a new tag to group escalation policies?
  - id: getTag
    intent: Get a tag's details
    question: What label and details does a specific tag have?
  - id: deleteTag
    intent: Delete a tag
    question: How do I remove a tag I no longer use?
  - id: getTagsByEntityType
    intent: List entities linked to a tag
    question: Which escalation policies, teams or users carry a given tag?
  phrasing_ops: 6
  slug: pagerduty-tags-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: A team is a collection of Users and Escalation Policies that represent a group of people within an organization.
  name: PagerDuty Teams API
  phrasing_intents:
  - id: createTeam
    intent: Create a team
    question: How do I create a new team for a group of users?
  - id: listTeams
    intent: List teams in my account
    question: Which teams exist in my PagerDuty account?
  - id: getTeam
    intent: Get a team's details
    question: What escalation policies and members does a team have?
  - id: deleteTeam
    intent: Delete a team
    question: Can I delete a team that still has escalation policies?
  - id: updateTeam
    intent: Update a team
    question: How do I rename an existing team?
  - id: listTeamsAuditRecords
    intent: List a team's audit log
    question: Who changed a team and when?
  - id: deleteTeamEscalationPolicy
    intent: Remove an escalation policy from a team
    question: How do I detach an escalation policy from a team?
  - id: updateTeamEscalationPolicy
    intent: Add an escalation policy to a team
    question: How do I attach an escalation policy to a team?
  phrasing_ops: 14
  slug: pagerduty-teams-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Templates is a new feature which will allow customers to create message templates to be leveraged by (but not limited to) status updates. The API will be secured to customers with the status updates e
  name: PagerDuty Templates API
  phrasing_intents:
  - id: getTemplates
    intent: List notification templates
    question: What notification templates are available on my account?
  - id: createTemplate
    intent: Create a notification template
    question: How do I create a new notification template?
  - id: getTemplate
    intent: Get a notification template
    question: How do I view one notification template?
  - id: updateTemplate
    intent: Update a notification template
    question: How do I edit an existing notification template?
  - id: deleteTemplate
    intent: Delete a notification template
    question: How do I delete a notification template?
  - id: renderTemplate
    intent: Render a notification template
    question: How do I preview what a template will look like when rendered?
  - id: getTemplateFields
    intent: List fields available for templates
    question: Which fields can I use in a notification template?
  phrasing_ops: 7
  slug: pagerduty-templates-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Users are members of a PagerDuty account that have the ability to interact with Incidents and other data on the account.
  name: PagerDuty Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in the account
    question: Which users are in my PagerDuty account?
  - id: createUser
    intent: Create a user
    question: How do I add a new person to my account?
  - id: getUser
    intent: Get a user's details
    question: What are the details of a specific user?
  - id: deleteUser
    intent: Remove a user
    question: How do I remove someone from my account?
  - id: updateUser
    intent: Update a user
    question: How do I change a user's name or email?
  - id: listUsersAuditRecords
    intent: List audit records for a user
    question: Who changed a user's details and when?
  - id: getUserContactMethods
    intent: List a user's contact methods
    question: What phone number and email are on file for a user?
  - id: createUserContactMethod
    intent: Add a contact method to a user
    question: How do I add a phone number so a user can be notified?
  phrasing_ops: 35
  slug: pagerduty-users-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: A PagerDuty Vendor represents a specific type of integration. AWS Cloudwatch, Splunk, Datadog are all examples of vendors
  name: PagerDuty Vendors API
  phrasing_intents:
  - id: listVendors
    intent: List integrations vendors
    question: Which vendors like Splunk, Datadog and AWS CloudWatch are available for integrations?
  - id: getVendor
    intent: Get one vendor
    question: What details are stored for a single vendor?
  phrasing_ops: 2
  slug: pagerduty-vendors-api
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: A webhook is a way to receive events that occur on the PagerDuty platform via an HTTP POST request. V3 webhooks are set up by creating a webhook subscription.
  name: PagerDuty Webhooks API
  phrasing_intents:
  - id: listWebhookSubscriptions
    intent: List webhook subscriptions
    question: Which services or teams have webhook subscriptions configured?
  - id: createWebhookSubscription
    intent: Create a webhook subscription
    question: How do I send PagerDuty events to my own endpoint?
  - id: getWebhookSubscription
    intent: Get a webhook subscription
    question: Where can I see the details of one webhook subscription?
  - id: updateWebhookSubscription
    intent: Update a webhook subscription
    question: Can I change the URL of an existing webhook subscription?
  - id: deleteWebhookSubscription
    intent: Delete a webhook subscription
    question: How do I stop PagerDuty from sending events to an endpoint?
  - id: enableWebhookSubscription
    intent: Re-enable a disabled webhook subscription
    question: My webhook subscription got temporarily disabled, how do I turn it back on?
  - id: testWebhookSubscription
    intent: Send a test event to a webhook subscription
    question: How do I check that my webhook endpoint receives PagerDuty events?
  phrasing_ops: 7
  slug: pagerduty-webhooks-api
artifact_total: 138
asyncapis:
- description: 'AsyncAPI description of PagerDuty''s event-driven surface. Two complementary channels are modelled: 1. Outbound V3 Webhooks — PagerDuty POSTs a JSON envelope to subscriber URLs whenever a configured in'
  name: PagerDuty Events
  slug: pagerduty-events-asyncapi
collections:
- collection_type: postman
  name: PagerDuty Abilities API
  slug: postman-pagerduty-abilities-api
- collection_type: postman
  name: PagerDuty Abilities Add-Ons API
  slug: postman-pagerduty-add-ons-api
- collection_type: postman
  name: PagerDuty Abilities Alert Grouping Settings API
  slug: postman-pagerduty-alert-grouping-settings-api
- collection_type: postman
  name: PagerDuty Abilities Analytics API
  slug: postman-pagerduty-analytics-api
- collection_type: postman
  name: PagerDuty Abilities Audit API
  slug: postman-pagerduty-audit-api
- collection_type: postman
  name: PagerDuty Abilities Automation Actions API
  slug: postman-pagerduty-automation-actions-api
- collection_type: postman
  name: PagerDuty Abilities Business Services API
  slug: postman-pagerduty-business-services-api
- collection_type: postman
  name: PagerDuty Abilities Change Events API
  slug: postman-pagerduty-change-events-api
- collection_type: postman
  name: PagerDuty Abilities Change Tags API
  slug: postman-pagerduty-change-tags-api
- collection_type: postman
  name: PagerDuty Abilities Custom Fields API
  slug: postman-pagerduty-custom-fields-api
- collection_type: postman
  name: PagerDuty Abilities Escalation Policies API
  slug: postman-pagerduty-escalation-policies-api
- collection_type: postman
  name: PagerDuty Abilities Event Orchestrations API
  slug: postman-pagerduty-event-orchestrations-api
- collection_type: postman
  name: PagerDuty Abilities Extension Schemas API
  slug: postman-pagerduty-extension-schemas-api
- collection_type: postman
  name: PagerDuty Abilities Extensions API
  slug: postman-pagerduty-extensions-api
- collection_type: postman
  name: PagerDuty Abilities Incident Workflows API
  slug: postman-pagerduty-incident-workflows-api
- collection_type: postman
  name: PagerDuty Abilities Incidents API
  slug: postman-pagerduty-incidents-api
- collection_type: postman
  name: PagerDuty Abilities Licenses API
  slug: postman-pagerduty-licenses-api
- collection_type: postman
  name: PagerDuty Abilities Log Entries API
  slug: postman-pagerduty-log-entries-api
- collection_type: postman
  name: PagerDuty Abilities Maintenance Windows API
  slug: postman-pagerduty-maintenance-windows-api
- collection_type: postman
  name: PagerDuty Abilities Notifications API
  slug: postman-pagerduty-notifications-api
- collection_type: postman
  name: PagerDuty Abilities On-Calls API
  slug: postman-pagerduty-on-calls-api
- collection_type: postman
  name: PagerDuty Abilities Paused Incident Reports API
  slug: postman-pagerduty-paused-incident-reports-api
- collection_type: postman
  name: PagerDuty Abilities Priorities API
  slug: postman-pagerduty-priorities-api
- collection_type: postman
  name: PagerDuty Abilities Response Plays API
  slug: postman-pagerduty-response-plays-api
- collection_type: postman
  name: PagerDuty Abilities Rulesets API
  slug: postman-pagerduty-rulesets-api
- collection_type: postman
  name: PagerDuty Abilities Schedules API
  slug: postman-pagerduty-schedules-api
- collection_type: postman
  name: PagerDuty Abilities Service Dependencies API
  slug: postman-pagerduty-service-dependencies-api
- collection_type: postman
  name: PagerDuty Abilities Services API
  slug: postman-pagerduty-services-api
- collection_type: postman
  name: PagerDuty Abilities Standards API
  slug: postman-pagerduty-standards-api
- collection_type: postman
  name: PagerDuty Abilities Status Dashboards API
  slug: postman-pagerduty-status-dashboards-api
- collection_type: postman
  name: PagerDuty Abilities Status Pages API
  slug: postman-pagerduty-status-pages-api
- collection_type: postman
  name: PagerDuty Abilities Tags API
  slug: postman-pagerduty-tags-api
- collection_type: postman
  name: PagerDuty Abilities Teams API
  slug: postman-pagerduty-teams-api
- collection_type: postman
  name: PagerDuty Abilities Templates API
  slug: postman-pagerduty-templates-api
- collection_type: postman
  name: PagerDuty Abilities Users API
  slug: postman-pagerduty-users-api
- collection_type: postman
  name: PagerDuty Abilities Vendors API
  slug: postman-pagerduty-vendors-api
- collection_type: postman
  name: PagerDuty Abilities Webhooks API
  slug: postman-pagerduty-webhooks-api
- collection_type: open
  name: PagerDuty Abilities API
  slug: open-pagerduty-abilities-api
- collection_type: open
  name: PagerDuty Abilities Add-Ons API
  slug: open-pagerduty-add-ons-api
- collection_type: open
  name: PagerDuty Abilities Alert Grouping Settings API
  slug: open-pagerduty-alert-grouping-settings-api
- collection_type: open
  name: PagerDuty Abilities Analytics API
  slug: open-pagerduty-analytics-api
- collection_type: open
  name: PagerDuty Abilities Audit API
  slug: open-pagerduty-audit-api
- collection_type: open
  name: PagerDuty Abilities Automation Actions API
  slug: open-pagerduty-automation-actions-api
- collection_type: open
  name: PagerDuty Abilities Business Services API
  slug: open-pagerduty-business-services-api
- collection_type: open
  name: PagerDuty Abilities Change Events API
  slug: open-pagerduty-change-events-api
- collection_type: open
  name: PagerDuty Abilities Change Tags API
  slug: open-pagerduty-change-tags-api
- collection_type: open
  name: PagerDuty Abilities Custom Fields API
  slug: open-pagerduty-custom-fields-api
- collection_type: open
  name: PagerDuty Abilities Escalation Policies API
  slug: open-pagerduty-escalation-policies-api
- collection_type: open
  name: PagerDuty Abilities Event Orchestrations API
  slug: open-pagerduty-event-orchestrations-api
- collection_type: open
  name: PagerDuty Abilities Extension Schemas API
  slug: open-pagerduty-extension-schemas-api
- collection_type: open
  name: PagerDuty Abilities Extensions API
  slug: open-pagerduty-extensions-api
- collection_type: open
  name: PagerDuty Abilities Incident Workflows API
  slug: open-pagerduty-incident-workflows-api
- collection_type: open
  name: PagerDuty Abilities Incidents API
  slug: open-pagerduty-incidents-api
- collection_type: open
  name: PagerDuty Abilities Licenses API
  slug: open-pagerduty-licenses-api
- collection_type: open
  name: PagerDuty Abilities Log Entries API
  slug: open-pagerduty-log-entries-api
- collection_type: open
  name: PagerDuty Abilities Maintenance Windows API
  slug: open-pagerduty-maintenance-windows-api
- collection_type: open
  name: PagerDuty Abilities Notifications API
  slug: open-pagerduty-notifications-api
- collection_type: open
  name: PagerDuty Abilities On-Calls API
  slug: open-pagerduty-on-calls-api
- collection_type: open
  name: PagerDuty Abilities Paused Incident Reports API
  slug: open-pagerduty-paused-incident-reports-api
- collection_type: open
  name: PagerDuty Abilities Priorities API
  slug: open-pagerduty-priorities-api
- collection_type: open
  name: PagerDuty Abilities Response Plays API
  slug: open-pagerduty-response-plays-api
- collection_type: open
  name: PagerDuty Abilities Rulesets API
  slug: open-pagerduty-rulesets-api
- collection_type: open
  name: PagerDuty Abilities Schedules API
  slug: open-pagerduty-schedules-api
- collection_type: open
  name: PagerDuty Abilities Service Dependencies API
  slug: open-pagerduty-service-dependencies-api
- collection_type: open
  name: PagerDuty Abilities Services API
  slug: open-pagerduty-services-api
- collection_type: open
  name: PagerDuty Abilities Standards API
  slug: open-pagerduty-standards-api
- collection_type: open
  name: PagerDuty Abilities Status Dashboards API
  slug: open-pagerduty-status-dashboards-api
- collection_type: open
  name: PagerDuty Abilities Status Pages API
  slug: open-pagerduty-status-pages-api
- collection_type: open
  name: PagerDuty Abilities Tags API
  slug: open-pagerduty-tags-api
- collection_type: open
  name: PagerDuty Abilities Teams API
  slug: open-pagerduty-teams-api
- collection_type: open
  name: PagerDuty Abilities Templates API
  slug: open-pagerduty-templates-api
- collection_type: open
  name: PagerDuty Abilities Users API
  slug: open-pagerduty-users-api
- collection_type: open
  name: PagerDuty Abilities Vendors API
  slug: open-pagerduty-vendors-api
- collection_type: open
  name: PagerDuty Abilities Webhooks API
  slug: open-pagerduty-webhooks-api
common:
- group: operate
  href: https://artifacts.apis.io/pagerduty/rate-limits/pagerduty-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pagerduty-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pagerduty/finops/pagerduty-finops.yml
  title: ''
  type: FinOps
  url: finops/pagerduty-finops.yml
- group: other
  href: https://artifacts.apis.io/pagerduty/vendor-facets/pagerduty-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/pagerduty-vendor-facets.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pagerduty.com/pricing/incident-management/
- group: commercial
  href: https://artifacts.apis.io/pagerduty/plans/pagerduty-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pagerduty-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/pagerduty/capabilities/pagerduty-capability-edges.yml
  title: PagerDuty Business Capability Map
  type: CapabilityMap
  url: capabilities/pagerduty-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/pagerduty/overview
- group: agent
  href: https://artifacts.apis.io/pagerduty/agentic-access/pagerduty-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pagerduty-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pagerduty/security/pagerduty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagerduty-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pagerduty/authentication/pagerduty-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pagerduty-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pagerduty
- group: start
  title: ''
  type: Portal
  url: https://developer.pagerduty.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.pagerduty.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.pagerduty.com/docs/getting-started/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.pagerduty.com/docs/authentication
- group: start
  title: ''
  type: Signup
  url: https://www.pagerduty.com/sign-up-free/
- group: start
  title: ''
  type: Login
  url: https://identity.pagerduty.com/sign_in
- group: company
  title: ''
  type: Blog
  url: https://www.pagerduty.com/blog/
- group: operate
  title: ''
  type: Community
  url: https://community.pagerduty.com/
- group: operate
  title: ''
  type: Support
  url: https://support.pagerduty.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pagerduty.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pagerduty.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pagerduty.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PagerDuty
- group: company
  title: ''
  type: Website
  url: https://www.pagerduty.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.pagerduty.com/integrations/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/PagerDuty/pagerduty-mcp-server
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.pagerduty.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/pagerduty/terms/pagerduty-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pagerduty-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pagerduty/privacy/pagerduty-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pagerduty-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pagerduty/eligibility/pagerduty-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pagerduty-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pagerduty/data-license/pagerduty-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pagerduty-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pagerduty/github-agenthq-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pagerduty/cursor-plugin
created: '2026-03-16'
description: PagerDuty is a digital operations management platform that helps teams detect problems and resolve incidents with automated alerting, on-call management, and incident response workflows.
features:
- REST API for incidents, services, escalations, and on-call schedules
- Events API v2 for inbound alert ingestion (480 events/min/integration_key)
- Webhooks v3 with HMAC signing
- 750+ integrations with monitoring, ticketing, and chat tools
- Free tier up to 5 users with 1 schedule and 1 escalation policy
- Professional plan at $21/user/month with chat and Major Incident Workflow
- Business plan at $41/user/month with custom incident types and ITSM integrations
- Enterprise plan with incident workflows, post-incident reviews, ServiceNow sync
- PagerDuty Advance AI credits (1k/5k/20k by tier)
- Rundeck Automation (separate licensing)
- Status Pages (external up to 250/500 subscribers by tier)
- Internal Status Pages (Business+)
- REST API default rate of 960 req/min/token
- Analytics API rate-limited to 5 req/min/token
- Single Sign-On (Pro+) and SCIM provisioning
finops:
- has_sources: true
  method: derived
  name: PagerDuty Finops
  primary_unit: user
  service_category: ''
  slug: pagerduty-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pagerduty.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.pagerduty.com over HTTP.
  name: PagerDuty MCP Server
  slug: pagerduty
modified: '2026-05-30'
name: PagerDuty
nav: Providers
network: true
overview: 'PagerDuty publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Events API, Abilities API, Add-Ons API, and 35 more. Tagged areas include Alerting, DevOps, Incident Management, On-Call Management, and pagerduty.


  The PagerDuty catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PagerDuty''s developer surface includes pricing, authentication, developer portal, documentation, getting-started guide, signup flow, engineering blog, and 27 more developer resources.'
plans:
- name: PagerDuty Plans Pricing
  plan_count: 11
  slug: pagerduty-plans-pricing
- name: PagerDuty Price Estimates
  plan_count: 0
  slug: pagerduty-price-estimates
random_paper: 21
rate_limits:
- limit_count: 3
  name: PagerDuty Rate Limits
  slug: pagerduty-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: PagerDuty — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: pagerduty-asyncapi-spectral-rules
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.69
  coverage:
    artifact_dirs: 32
    catalog_earned: 53.8
    catalog_earned_first_party: 12.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 11.4
    contract_quality: 64.4
    developer_ergonomics: 56.3
    discoverability: 66.7
    operational_transparency: 19.0
  previous_composite: 53.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 37
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pagerduty/pagerduty-2026-06-20T191325.png
security:
- kind: authentication
  name: PagerDuty Authentication
  slug: pagerduty-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PagerDuty Domain Security
  slug: pagerduty-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: pagerduty
tags:
- Alerting
- DevOps
- Incident Management
- On-Call Management
- pagerduty
- Monitoring
- Incident Response
website: https://www.pagerduty.com/
---
