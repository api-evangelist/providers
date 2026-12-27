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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 227
  human_in_the_loop: 5
  name: Incident.io Agentic Access
  operation_count: 428
  slug: incident-io-agentic-access
  summary_line: 428 operations · 227 acting · 5 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Actions API from Incident.io — 2 operation(s) for actions.
  name: Incident.io Actions API
  phrasing_intents:
  - id: listActions
    intent: List actions
    question: What actions are available in incident.io?
  - id: getAction
    intent: Get a single action
    question: How do I look up one action by ID?
  phrasing_ops: 2
  slug: incident-io-actions-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Alert Attributes API from Incident.io — 2 operation(s) for alert attributes.
  name: Incident.io Alert Attributes API
  phrasing_intents:
  - id: listAlertAttributes
    intent: List alert attributes
    question: What alert attributes are defined for my alerting integrations?
  - id: createAlertAttribute
    intent: Create an alert attribute
    question: How do I add a new custom attribute to my alerts?
  - id: getAlertAttribute
    intent: Show an alert attribute
    question: What does a specific alert attribute do?
  - id: updateAlertAttribute
    intent: Update an alert attribute
    question: How do I rename or change an existing alert attribute?
  - id: deleteAlertAttribute
    intent: Delete an alert attribute
    question: How do I remove a custom alert attribute?
  phrasing_ops: 5
  slug: incident-io-alert-attributes-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Alert Routes API from Incident.io — 2 operation(s) for alert routes.
  name: Incident.io Alert Routes API
  phrasing_intents:
  - id: listAlertRoutes
    intent: List alert routes
    question: Which alert routes are configured in my incident.io workspace?
  - id: createAlertRoute
    intent: Create an alert route
    question: How do I create a new route that forwards alerts to a team?
  - id: getAlertRoute
    intent: Get an alert route
    question: What does a specific alert route do?
  - id: updateAlertRoute
    intent: Update an alert route
    question: How do I change an existing alert route?
  - id: deleteAlertRoute
    intent: Delete an alert route
    question: How do I remove an alert route?
  phrasing_ops: 5
  slug: incident-io-alert-routes-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Alert Sources API from Incident.io — 2 operation(s) for alert sources.
  name: Incident.io Alert Sources API
  phrasing_intents:
  - id: listAlertSources
    intent: List alert sources
    question: Which alert sources are configured for my incident.io workspace?
  - id: createAlertSource
    intent: Create an alert source
    question: How do I add a new source that can raise alerts?
  - id: getAlertSource
    intent: Show an alert source
    question: What type and settings does one alert source have?
  - id: updateAlertSource
    intent: Update an alert source
    question: Can I change the settings of an existing alert source?
  - id: deleteAlertSource
    intent: Delete an alert source
    question: How do I remove an alert source I no longer use?
  phrasing_ops: 5
  slug: incident-io-alert-sources-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Alerts API from Incident.io — 3 operation(s) for alerts.
  name: Incident.io Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List alert events
    question: What alert events have been raised in my account?
  - id: getAlert
    intent: Get one alert event
    question: How do I look up a single alert event by ID?
  - id: createAlertEvent
    intent: Raise a new alert event
    question: How do I raise a new alert event from an external system?
  phrasing_ops: 3
  slug: incident-io-alerts-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The API Keys API from Incident.io — 3 operation(s) for api keys.
  name: Incident.io API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List API keys
    question: Which API keys have been issued in my incident.io workspace?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for an integration?
  - id: getApiKey
    intent: Get an API key
    question: What are the details of one API key?
  - id: updateApiKey
    intent: Update an API key
    question: Can I rename an existing API key?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I revoke an API key?
  - id: rotateApiKey
    intent: Rotate an API key
    question: How do I rotate an API key to get a new secret?
  phrasing_ops: 6
  slug: incident-io-api-keys-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Catalog Entries API from Incident.io — 2 operation(s) for catalog entries.
  name: Incident.io Catalog Entries API
  phrasing_intents:
  - id: listCatalogEntries
    intent: List catalog entries
    question: What catalog entries exist in my incident.io instance?
  - id: createCatalogEntry
    intent: Create a catalog entry
    question: How do I add a new entry to the catalog?
  - id: getCatalogEntry
    intent: Get a catalog entry
    question: What does one catalog entry contain?
  - id: updateCatalogEntry
    intent: Update a catalog entry
    question: How do I edit an existing catalog entry?
  - id: deleteCatalogEntry
    intent: Delete a catalog entry
    question: How do I remove a catalog entry?
  phrasing_ops: 5
  slug: incident-io-catalog-entries-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Catalog Types API from Incident.io — 2 operation(s) for catalog types.
  name: Incident.io Catalog Types API
  phrasing_intents:
  - id: listCatalogTypes
    intent: List catalog types
    question: What catalog types are defined in my incident.io instance?
  - id: createCatalogType
    intent: Create a catalog type
    question: How do I define a new catalog type for incidents?
  - id: getCatalogType
    intent: Get a catalog type
    question: What fields does a specific catalog type have?
  - id: updateCatalogType
    intent: Update a catalog type
    question: How do I change the fields of an existing catalog type?
  - id: deleteCatalogType
    intent: Delete a catalog type
    question: How do I remove a catalog type I no longer use?
  phrasing_ops: 5
  slug: incident-io-catalog-types-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Custom Fields API from Incident.io — 2 operation(s) for custom fields.
  name: Incident.io Custom Fields API
  phrasing_intents:
  - id: listCustomFields
    intent: List custom fields
    question: What custom fields exist in my incident.io workspace?
  - id: createCustomField
    intent: Create a custom field
    question: How do I add a new custom field to incidents?
  - id: getCustomField
    intent: Get a custom field
    question: What type and settings does a specific custom field have?
  - id: updateCustomField
    intent: Update a custom field
    question: How do I change the type or settings of an existing custom field?
  - id: deleteCustomField
    intent: Delete a custom field
    question: How do I remove a custom field I no longer need?
  phrasing_ops: 5
  slug: incident-io-custom-fields-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Escalation Paths API from Incident.io — 2 operation(s) for escalation paths.
  name: Incident.io Escalation Paths API
  phrasing_intents:
  - id: listEscalationPaths
    intent: List escalation paths
    question: What escalation paths are configured for on-call routing?
  - id: createEscalationPath
    intent: Create an escalation path
    question: How do I set up a new escalation path for a team?
  - id: getEscalationPath
    intent: Get an escalation path
    question: How do I view one escalation path's steps?
  - id: updateEscalationPath
    intent: Update an escalation path
    question: Can I change the steps of an existing escalation path?
  - id: deleteEscalationPath
    intent: Delete an escalation path
    question: How do I remove an escalation path?
  phrasing_ops: 5
  slug: incident-io-escalation-paths-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Escalations API from Incident.io — 2 operation(s) for escalations.
  name: Incident.io Escalations API
  phrasing_intents:
  - id: listEscalations
    intent: List escalation policies
    question: What escalation policies are configured for my team?
  - id: createEscalation
    intent: Create an escalation policy
    question: How do I create a new escalation policy?
  - id: getEscalation
    intent: Get one escalation policy
    question: Can I fetch a single escalation policy by ID?
  phrasing_ops: 3
  slug: incident-io-escalations-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Follow-ups API from Incident.io — 2 operation(s) for follow-ups.
  name: Incident.io Follow-ups API
  phrasing_intents:
  - id: listFollowUps
    intent: List follow-up tasks
    question: What follow-up tasks have been created for incidents?
  - id: getFollowUp
    intent: Get a follow-up task
    question: How do I view one follow-up item?
  phrasing_ops: 2
  slug: incident-io-follow-ups-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Incident Roles API from Incident.io — 2 operation(s) for incident roles.
  name: Incident.io Incident Roles API
  phrasing_intents:
  - id: listIncidentRoles
    intent: List incident roles
    question: Which roles are defined for incident responders?
  - id: createIncidentRole
    intent: Create an incident role
    question: How do I add a new role like Escalation Lead to incidents?
  - id: getIncidentRole
    intent: Get an incident role
    question: What are the details of one incident role?
  - id: updateIncidentRole
    intent: Update an incident role
    question: How do I rename an existing incident role?
  - id: deleteIncidentRole
    intent: Delete an incident role
    question: How do I remove a role I no longer use?
  phrasing_ops: 5
  slug: incident-io-incident-roles-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Incident Statuses API from Incident.io — 2 operation(s) for incident statuses.
  name: Incident.io Incident Statuses API
  phrasing_intents:
  - id: listIncidentStatuses
    intent: List incident statuses
    question: What incident statuses are available for my incident statuses?
  - id: createIncidentStatus
    intent: Create an incident status
    question: How do I add a new status like Investigating to my incident statuses?
  - id: getIncidentStatus
    intent: Get an incident status
    question: What details does one incident status have?
  - id: updateIncidentStatus
    intent: Update an incident status
    question: How do I rename an existing incident status?
  - id: deleteIncidentStatus
    intent: Delete an incident status
    question: How do I remove an incident status I no longer use?
  phrasing_ops: 5
  slug: incident-io-incident-statuses-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Incident Types API from Incident.io — 2 operation(s) for incident types.
  name: Incident.io Incident Types API
  phrasing_intents:
  - id: listIncidentTypes
    intent: List incident types
    question: What incident types are configured for my team?
  - id: getIncidentType
    intent: Get an incident type
    question: How do I look up one incident type by ID?
  phrasing_ops: 2
  slug: incident-io-incident-types-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Incidents API from Incident.io — 2 operation(s) for incidents.
  name: Incident.io Incidents API
  phrasing_intents:
  - id: listIncidents
    intent: List incidents
    question: What incidents are currently open?
  - id: createIncident
    intent: Create an incident
    question: How do I create a new incident from an alert?
  - id: getIncident
    intent: Get an incident
    question: How do I read the details of one incident?
  - id: updateIncident
    intent: Update an incident
    question: Can I change an incident's status or assignee?
  phrasing_ops: 4
  slug: incident-io-incidents-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Maintenance Windows API from Incident.io — 2 operation(s) for maintenance windows.
  name: Incident.io Maintenance Windows API
  phrasing_intents:
  - id: listMaintenanceWindows
    intent: List maintenance windows
    question: Which maintenance windows are scheduled?
  - id: createMaintenanceWindow
    intent: Create a maintenance window
    question: How do I schedule a maintenance window?
  - id: getMaintenanceWindow
    intent: Get a maintenance window
    question: When does a particular maintenance window run?
  - id: updateMaintenanceWindow
    intent: Update a maintenance window
    question: Can I change the schedule of an existing maintenance window?
  - id: deleteMaintenanceWindow
    intent: Delete a maintenance window
    question: How do I remove a maintenance window?
  phrasing_ops: 5
  slug: incident-io-maintenance-windows-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Postmortem Documents API from Incident.io — 2 operation(s) for postmortem documents.
  name: Incident.io Postmortem Documents API
  phrasing_intents:
  - id: listPostmortemDocuments
    intent: List postmortem documents
    question: Which postmortem documents have been written for our incidents?
  - id: getPostmortemDocument
    intent: Get a postmortem document
    question: How do I read the full text of one postmortem document?
  - id: updatePostmortemDocument
    intent: Update a postmortem document
    question: Can I edit the text of a postmortem document?
  phrasing_ops: 3
  slug: incident-io-postmortem-documents-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Schedules API from Incident.io — 2 operation(s) for schedules.
  name: Incident.io Schedules API
  phrasing_intents:
  - id: listSchedules
    intent: List on-call schedules
    question: Which on-call schedules are set up in my incident.io workspace?
  - id: createSchedule
    intent: Create an on-call schedule
    question: How do I set up a new on-call schedule?
  - id: getSchedule
    intent: Get an on-call schedule
    question: What are the details of one on-call schedule?
  - id: updateSchedule
    intent: Update an on-call schedule
    question: How do I change an existing on-call schedule?
  - id: deleteSchedule
    intent: Delete an on-call schedule
    question: How do I remove an on-call schedule?
  phrasing_ops: 5
  slug: incident-io-schedules-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Severities API from Incident.io — 2 operation(s) for severities.
  name: Incident.io Severities API
  phrasing_intents:
  - id: listSeverities
    intent: List incident severities
    question: What severities are configured for incidents?
  - id: createSeverity
    intent: Create an incident severity
    question: How do I add a new severity level for incidents?
  - id: getSeverity
    intent: Get an incident severity
    question: How do I look up one severity by id?
  - id: updateSeverity
    intent: Update an incident severity
    question: How do I rename or change an existing severity?
  - id: deleteSeverity
    intent: Delete an incident severity
    question: How do I remove a severity level I no longer use?
  phrasing_ops: 5
  slug: incident-io-severities-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Status Pages API from Incident.io — 2 operation(s) for status pages.
  name: Incident.io Status Pages API
  phrasing_intents:
  - id: listStatusPages
    intent: List status pages
    question: Which status pages exist in my incident.io account?
  - id: getStatusPage
    intent: Get a status page
    question: How do I look up one status page by ID?
  phrasing_ops: 2
  slug: incident-io-status-pages-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Teams API from Incident.io — 2 operation(s) for teams.
  name: Incident.io Teams API
  phrasing_intents:
  - id: listTeams
    intent: List teams
    question: Which teams exist in my incident.io account?
  - id: getTeam
    intent: Get a team
    question: How do I look up one team by ID?
  phrasing_ops: 2
  slug: incident-io-teams-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Users API from Incident.io — 2 operation(s) for users.
  name: Incident.io Users API
  phrasing_intents:
  - id: listUsers
    intent: List users
    question: Who are the users in my incident.io workspace?
  - id: getUser
    intent: Get a user
    question: How do I look up one user by ID?
  phrasing_ops: 2
  slug: incident-io-users-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Utilities API from Incident.io — 3 operation(s) for utilities.
  name: Incident.io Utilities API
  phrasing_intents:
  - id: getIdentity
    intent: Test my API key identity
    question: How do I check which user my API key belongs to?
  - id: getOpenApiV2
    intent: Download the OpenAPI v2 definition
    question: Where can I download the OpenAPI v2 definition of the API?
  - id: getOpenApiV3
    intent: Download the OpenAPI v3 definition
    question: Can I get the OpenAPI v3 definition of the API?
  phrasing_ops: 3
  slug: incident-io-utilities-api
- baseURL: https://api.incident.io/v2
  baseurl_source: spec
  description: The Workflows API from Incident.io — 2 operation(s) for workflows.
  name: Incident.io Workflows API
  phrasing_intents:
  - id: listWorkflows
    intent: List workflows
    question: What workflows are defined in my incident.io workspace?
  - id: createWorkflow
    intent: Create a workflow
    question: How do I create a new workflow?
  - id: getWorkflow
    intent: Get a workflow
    question: What does a specific workflow contain?
  - id: updateWorkflow
    intent: Update a workflow
    question: How do I edit an existing workflow?
  - id: deleteWorkflow
    intent: Delete a workflow
    question: How do I delete a workflow?
  phrasing_ops: 5
  slug: incident-io-workflows-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage incident actions. These endpoints have been deprecated in favour of Actions V2 and Follow-ups V2, as these concepts have become increasingly separate. Incidents have two types of actions associ
  name: Incident.io Actions V1 API
  phrasing_intents:
  - id: ActionsV1#List
    intent: List incident actions
    question: What actions have been taken on a specific incident?
  - id: ActionsV1#Show
    intent: Get one incident action
    question: How do I look up a single action taken during an incident?
  phrasing_ops: 2
  slug: incident-io-actions-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage incident actions. These endpoints have been deprecated in favour of Actions V3, which returns the same action payload, and will be removed on 31 December 2026. The V3 List endpoint is paginated
  name: Incident.io Actions V2 API
  phrasing_intents:
  - id: ActionsV2#List
    intent: List actions for an incident
    question: What actions are assigned to a particular incident?
  - id: ActionsV2#Create
    intent: Add an action to an incident
    question: How do I assign a follow-up action to someone on an incident?
  - id: ActionsV2#Delete
    intent: Delete an incident action
    question: How do I remove an action from an incident?
  - id: ActionsV2#Show
    intent: Get an incident action
    question: What is the status of a specific action on an incident?
  - id: ActionsV2#Update
    intent: Update an incident action
    question: How do I mark an action as done?
  phrasing_ops: 5
  slug: incident-io-actions-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage incident actions. Incident actions are used during an incident, to track work such as 'restart the database' or 'contact the customer'. You can manage actions in the incident Slack channel with
  name: Incident.io Actions V3 API
  phrasing_intents:
  - id: ActionsV3#List
    intent: List actions across incidents
    question: Which actions have been created or updated on my incidents?
  - id: ActionsV3#Create
    intent: Create an action on an incident
    question: How do I add a follow-up action to an incident?
  - id: ActionsV3#Delete
    intent: Delete an incident action
    question: How do I remove an action from an incident?
  - id: ActionsV3#Show
    intent: Get an incident action
    question: What is the status and assignee of a specific action?
  - id: ActionsV3#Update
    intent: Update an incident action
    question: How do I mark an action as done or change its assignee?
  phrasing_ops: 5
  slug: incident-io-actions-v3-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: View and manage alert attributes. Alert attributes are used to parse structured data from alerts coming in via alert sources.
  name: Incident.io Alert Attributes V2 API
  phrasing_intents:
  - id: AlertAttributesV2#List
    intent: List alert attributes
    question: What alert attributes are defined for my alerting integrations?
  - id: AlertAttributesV2#Create
    intent: Create an alert attribute
    question: How do I add a new attribute to alert payloads?
  - id: AlertAttributesV2#Destroy
    intent: Delete an alert attribute
    question: How do I remove an alert attribute I no longer use?
  - id: AlertAttributesV2#Show
    intent: Show an alert attribute
    question: What type and emoji does one alert attribute have?
  - id: AlertAttributesV2#Update
    intent: Update an alert attribute
    question: How do I change the emoji on an existing alert attribute?
  phrasing_ops: 5
  slug: incident-io-alert-attributes-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: 'Create alerts within incident.io. The alerts API allows you to create alerts within incident.io by posting alert events. You can use alerts to automatically trigger incidents. To create an alert, you '
  name: Incident.io Alert Events V2 API
  phrasing_intents:
  - id: AlertEventsV2#CreateHTTP
    intent: Create an alert event from an HTTP source
    question: How do I send an alert event to incident.io from an HTTP source?
  phrasing_ops: 1
  slug: incident-io-alert-events-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage notes attached to alerts. Notes let your team capture context, decisions, and investigation findings against an individual alert without needing to declare an incident. Note content is stored a
  name: Incident.io Alert Notes V1 API
  phrasing_intents:
  - id: AlertNotesV1#List
    intent: List notes on an alert
    question: What notes have been added to a particular alert?
  - id: AlertNotesV1#Create
    intent: Add a note to an alert
    question: How do I add a note to an alert?
  - id: AlertNotesV1#Delete
    intent: Delete an alert note
    question: How do I remove a note from an alert?
  - id: AlertNotesV1#Show
    intent: Get one alert note
    question: What does a specific alert note say?
  - id: AlertNotesV1#Update
    intent: Replace an alert note's content
    question: How do I edit the text of an existing alert note?
  phrasing_ops: 5
  slug: incident-io-alert-notes-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Configure your alert routes in incident.io. Alert routes define how alerts from different sources are processed, grouped, and routed to the right teams and people.
  name: Incident.io Alert Routes V2 API
  phrasing_intents:
  - id: AlertRoutesV2#List
    intent: List alert routes
    question: Which alert routes exist in my incident.io account?
  - id: AlertRoutesV2#Create
    intent: Create an alert route
    question: How do I route alerts from certain sources into an incident channel?
  - id: AlertRoutesV2#Delete
    intent: Delete an alert route
    question: How do I remove an alert route I no longer use?
  - id: AlertRoutesV2#Show
    intent: Get an alert route
    question: What conditions and escalation does a specific alert route use?
  - id: AlertRoutesV2#Update
    intent: Update an alert route
    question: How do I change the conditions of an existing alert route?
  phrasing_ops: 5
  slug: incident-io-alert-routes-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Configure your alert routes in incident.io. Alert routes define how alerts from different sources are processed, grouped, and routed to the right teams and people.
  name: Incident.io Alert Routes V3 API
  phrasing_intents:
  - id: AlertRoutesV3#List
    intent: List alert routes
    question: Which alert routes exist in my account?
  - id: AlertRoutesV3#Create
    intent: Create an alert route
    question: How do I route alerts from specific sources into incidents?
  - id: AlertRoutesV3#Delete
    intent: Delete an alert route
    question: How do I remove an alert route I no longer use?
  - id: AlertRoutesV3#Show
    intent: Get an alert route
    question: What conditions and escalation does one alert route use?
  - id: AlertRoutesV3#Update
    intent: Update an alert route
    question: How do I change the conditions on an existing alert route?
  phrasing_ops: 5
  slug: incident-io-alert-routes-v3-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Configure your alert sources in incident.io. Alert sources are the systems that send alerts to incident.io, which can then be routed to the right people and teams.
  name: Incident.io Alert Sources V2 API
  phrasing_intents:
  - id: AlertSourcesV2#List
    intent: List alert sources
    question: Which alert sources are set up in my incident.io account?
  - id: AlertSourcesV2#Create
    intent: Create an alert source
    question: How do I set up a new source that sends alerts into incident.io?
  - id: AlertSourcesV2#Validate
    intent: Validate an alert source template
    question: Can I check an alert source template for errors before creating it?
  - id: AlertSourcesV2#Delete
    intent: Delete an alert source
    question: How do I remove an alert source I no longer use?
  - id: AlertSourcesV2#Show
    intent: Get an alert source
    question: What type and settings does one alert source have?
  - id: AlertSourcesV2#Update
    intent: Update an alert source
    question: How do I change the template of an existing alert source?
  phrasing_ops: 6
  slug: incident-io-alert-sources-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Read your alerts in incident.io. Alerts are events ingested from third parties by alert sources. They can trigger incidents and escalations, as configured in alert routes. To view your alerts, you can
  name: Incident.io Alerts V2 API
  phrasing_intents:
  - id: AlertsV2#ListAlertTags
    intent: List alert tags
    question: What alert tags exist in my organisation's vocabulary?
  - id: AlertsV2#List
    intent: List alerts
    question: Which alerts are currently firing in my account?
  - id: AlertsV2#Show
    intent: Get an alert
    question: What are the details of one alert?
  - id: AlertsV2#AddTags
    intent: Add tags to an alert
    question: How do I tag an alert without changing its other tags?
  - id: AlertsV2#RemoveTags
    intent: Remove tags from an alert
    question: How do I remove tags from an alert?
  - id: AlertsV2#Resolve
    intent: Resolve a firing alert
    question: How do I mark a currently firing alert as resolved?
  - id: AlertsV2#SetTags
    intent: Replace all tags on an alert
    question: How do I replace every tag on an alert?
  - id: AlertsV2#ListIncidentAlerts
    intent: List alert connections to incidents
    question: Which alerts are connected to which incidents?
  phrasing_ops: 10
  slug: incident-io-alerts-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Create and manage announcement rules. An announcement rule posts an announcement of each incident that matches its conditions into the channels it lists, rendered with an announcement template.
  name: Incident.io Announcement Rules V2 API
  phrasing_intents:
  - id: AnnouncementRulesV2#List
    intent: List announcement rules
    question: Which rules decide when incidents get announced?
  - id: AnnouncementRulesV2#Create
    intent: Create an announcement rule
    question: How do I announce incidents matching certain conditions?
  - id: AnnouncementRulesV2#Destroy
    intent: Delete an announcement rule
    question: How do I stop announcing incidents with a rule?
  - id: AnnouncementRulesV2#Show
    intent: Show an announcement rule
    question: What conditions does a specific announcement rule use?
  - id: AnnouncementRulesV2#Update
    intent: Update an announcement rule
    question: Can I change the conditions or channels of an existing announcement rule?
  phrasing_ops: 5
  slug: incident-io-announcement-rules-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Create and manage announcement templates. An announcement template controls which fields and actions appear on an announcement post. Each announcement rule renders its posts with one template.
  name: Incident.io Announcement Templates V2 API
  phrasing_intents:
  - id: AnnouncementTemplatesV2#List
    intent: List announcement templates
    question: Which announcement templates exist in my organisation?
  - id: AnnouncementTemplatesV2#Create
    intent: Create an announcement template
    question: How do I create a reusable template for incident announcements?
  - id: AnnouncementTemplatesV2#Destroy
    intent: Delete an announcement template
    question: Can I delete an announcement template that's still used by a workflow?
  - id: AnnouncementTemplatesV2#Show
    intent: Get an announcement template
    question: What actions and fields does a specific announcement template include?
  - id: AnnouncementTemplatesV2#Update
    intent: Replace an announcement template's actions and fields
    question: How do I change the actions shown on an existing announcement template?
  phrasing_ops: 5
  slug: incident-io-announcement-templates-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage API keys for your organization. This API lets you view, create, update, delete, and rotate API keys programmatically, including configuring account-level roles and roles scoped to specific team
  name: Incident.io API Keys V1 API
  phrasing_intents:
  - id: APIKeysV1#List
    intent: List API keys
    question: Which API keys exist in my incident.io account?
  - id: APIKeysV1#Create
    intent: Create an API key
    question: How do I issue a new API key for an integration?
  - id: APIKeysV1#Delete
    intent: Delete an API key
    question: How do I revoke an API key that leaked?
  - id: APIKeysV1#Show
    intent: Show an API key's details
    question: What roles and team assignments does a given API key have?
  - id: APIKeysV1#Update
    intent: Update an API key
    question: Can I rename an existing API key or change its roles?
  - id: APIKeysV1#Rotate
    intent: Rotate an API key's token
    question: How do I rotate an API key's access token without downtime?
  phrasing_ops: 6
  slug: incident-io-api-keys-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: To give you visibility over the changes that are made within your incident.io account, we use an audit log. Our audit log is powered by <a href="https://workos.com" target="_blank">WorkOS</a>. The log
  name: Incident.io Audit logs API
  slug: incident-io-audit-logs-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: 'View and manage call routes: phone numbers your customers can call to reach whoever is on call. Use these endpoints to read how a route is configured, and to change who it pages, the language it speak'
  name: Incident.io Call Routes V2 API
  phrasing_intents:
  - id: CallRoutesV2#List
    intent: List call routes
    question: Which call routes are set up for inbound phone calls?
  - id: CallRoutesV2#ListAllowedCallers
    intent: List numbers allowed to call a route
    question: Which phone numbers are allowed to call a particular call route?
  - id: CallRoutesV2#CreateAllowedCaller
    intent: Allow a number to call a route
    question: How do I let a specific phone number call a call route?
  - id: CallRoutesV2#DestroyAllowedCaller
    intent: Stop allowing a caller to call a route
    question: How do I stop a phone number from calling a call route?
  - id: CallRoutesV2#ShowAllowedCaller
    intent: Show one allowed caller
    question: What number and label does a specific allowed caller have?
  - id: CallRoutesV2#UpdateAllowedCaller
    intent: Replace an allowed caller's number
    question: Can I change which number is allowed to call a route?
  - id: CallRoutesV2#ListOptions
    intent: List a call route's phone-tree options
    question: In what order do callers hear the phone-tree options of a route?
  - id: CallRoutesV2#CreateOption
    intent: Add an option to a call route's menu
    question: How do I add a menu option to a call route's phone tree?
  phrasing_ops: 13
  slug: incident-io-call-routes-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: 'List Scribe call sessions. Call sessions are the individual meetings Scribe attended: several can accumulate over time. Use this endpoint together with Call Transcript Entries to export what Scribe tr'
  name: Incident.io Call Sessions V2 API
  phrasing_intents:
  - id: CallSessionsV2#List
    intent: List call sessions for an incident
    question: How do I see the phone call recordings made during an incident?
  phrasing_ops: 1
  slug: incident-io-call-sessions-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: 'List the transcript entries Scribe captured during a call session. Entries are returned oldest first, ordered by when each participant started speaking. To export a full transcript, page through with '
  name: Incident.io Call Transcript Entries V2 API
  phrasing_intents:
  - id: CallTranscriptEntriesV2#List
    intent: List call transcript entries
    question: How do I read the transcript entries from a call session?
  phrasing_ops: 1
  slug: incident-io-call-transcript-entries-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: 'Manage and browse catalog resources. These endpoints have been deprecated in favour of CatalogV3. The only breaking change is that the ''manual'' attribute mode is now split into ''api'' and ''dashboard''. '
  name: Incident.io Catalog V2 API
  phrasing_intents:
  - id: CatalogV2#ListEntries
    intent: List entries in a catalog type
    question: What entries are in a particular catalog type?
  - id: CatalogV2#CreateEntry
    intent: Create or update a catalog entry
    question: How do I add a new entry to a catalog type?
  - id: CatalogV2#DestroyEntry
    intent: Archive a catalog entry
    question: How do I archive a single entry from a catalog type?
  - id: CatalogV2#ShowEntry
    intent: Get a catalog entry
    question: What values does a specific catalog entry hold?
  - id: CatalogV2#UpdateEntry
    intent: Update a catalog entry
    question: How do I change the values of an existing catalog entry?
  - id: CatalogV2#ListResources
    intent: List catalog engine resources
    question: What attribute types can I use when defining a catalog type?
  - id: CatalogV2#ListTypes
    intent: List catalog types
    question: What catalog types exist in my organisation?
  - id: CatalogV2#CreateType
    intent: Create a catalog type
    question: How do I define a new catalog type for my organisation?
  phrasing_ops: 12
  slug: incident-io-catalog-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage and browse catalog resources. Use the incident.io catalog to track services, teams, product features and anything else that helps build a map of your organisation. These different categories of
  name: Incident.io Catalog V3 API
  phrasing_intents:
  - id: CatalogV3#ListEntries
    intent: List entries in a catalog type
    question: What entries exist in a particular catalog type?
  - id: CatalogV3#CreateEntry
    intent: Create an entry in a catalog type
    question: How do I add a new entry to a catalog type?
  - id: CatalogV3#BulkUpdateEntries
    intent: Update many catalog entries at once
    question: Can I update up to 250 catalog entries in a single request?
  - id: CatalogV3#DestroyEntry
    intent: Archive a catalog entry
    question: How do I archive a catalog entry?
  - id: CatalogV3#ShowEntry
    intent: Get a catalog entry
    question: How do I look up one catalog entry by ID?
  - id: CatalogV3#UpdateEntry
    intent: Update a catalog entry
    question: How do I change the values of an existing catalog entry?
  - id: CatalogV3#ListResources
    intent: List catalog engine resources
    question: What attribute types can I use when defining a catalog type's schema?
  - id: CatalogV3#ListTypes
    intent: List catalog types
    question: What catalog types exist in my organisation?
  phrasing_ops: 13
  slug: incident-io-catalog-v3-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage custom field options. Single- and multi-select custom fields have a list of all available options, which have a value, and a sort key. The value must be unique to the custom field. For example,
  name: Incident.io Custom Field Options V1 API
  phrasing_intents:
  - id: CustomFieldOptionsV1#List
    intent: List options of a custom field
    question: What values can users pick for a custom field?
  - id: CustomFieldOptionsV1#Create
    intent: Add an option to a custom field
    question: How do I add a new value to a custom field?
  - id: CustomFieldOptionsV1#Delete
    intent: Delete a custom field option
    question: Can I remove a choice from a custom field?
  - id: CustomFieldOptionsV1#Show
    intent: Get one custom field option
    question: What value and sort key does a custom field option have?
  - id: CustomFieldOptionsV1#Update
    intent: Change a custom field option's value or sort key
    question: How do I rename a custom field option?
  phrasing_ops: 5
  slug: incident-io-custom-field-options-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: 'Manage custom fields. Custom fields are used to attach metadata to incidents, which you can use when searching for incidents in the dashboard, triggering workflows, building announcement rules or for '
  name: Incident.io Custom Fields V1 API
  phrasing_intents:
  - id: CustomFieldsV1#List
    intent: List custom fields
    question: What custom fields have we defined for incidents?
  - id: CustomFieldsV1#Create
    intent: Create a custom field
    question: How do I add a custom field to incidents?
  - id: CustomFieldsV1#Delete
    intent: Delete a custom field
    question: How do I remove a custom field we no longer use?
  - id: CustomFieldsV1#Show
    intent: Get a custom field
    question: What type and description does one custom field have?
  - id: CustomFieldsV1#Update
    intent: Update a custom field
    question: How do I rename an existing custom field?
  phrasing_ops: 5
  slug: incident-io-custom-fields-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: 'Manage custom fields. Custom fields are used to attach metadata to incidents, which you can use when searching for incidents in the dashboard, triggering workflows, building announcement rules or for '
  name: Incident.io Custom Fields V2 API
  phrasing_intents:
  - id: CustomFieldsV2#List
    intent: List custom fields
    question: What custom fields have been added to my incident.io organisation?
  - id: CustomFieldsV2#Create
    intent: Create a custom field
    question: How do I add a custom field to my incidents?
  - id: CustomFieldsV2#Delete
    intent: Delete a custom field
    question: How do I remove a custom field I no longer use?
  - id: CustomFieldsV2#Show
    intent: Get a custom field
    question: What type and description does one custom field have?
  - id: CustomFieldsV2#Update
    intent: Update a custom field
    question: Can I rename an existing custom field?
  phrasing_ops: 5
  slug: incident-io-custom-fields-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Create and manage reusable, parameterised escalation path templates. An escalation path template declares parameters and a binding-aware path. Escalation paths built from a template bind those paramet
  name: Incident.io Escalation Path Templates V2 API
  phrasing_intents:
  - id: EscalationPathTemplatesV2#List
    intent: List escalation path templates
    question: Which escalation path templates are available for my team?
  - id: EscalationPathTemplatesV2#Create
    intent: Create an escalation path template
    question: How do I create a reusable escalation path template?
  - id: EscalationPathTemplatesV2#Destroy
    intent: Archive an escalation path template
    question: How do I archive an escalation path template?
  - id: EscalationPathTemplatesV2#Show
    intent: Get an escalation path template
    question: What does one escalation path template contain?
  - id: EscalationPathTemplatesV2#Update
    intent: Update an escalation path template
    question: How do I change the path in an existing escalation path template?
  phrasing_ops: 5
  slug: incident-io-escalation-path-templates-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Create and manage escalation paths, and create, list, filter and respond to escalations. With incident.io On-call you can create escalation paths that describe how a page should be escalated to people
  name: Incident.io Escalations V2 API
  phrasing_intents:
  - id: EscalationsV2#List
    intent: List escalations
    question: Who is currently being paged in my account?
  - id: EscalationsV2#Create
    intent: Escalate someone to an escalation path or users
    question: How do I page people according to an escalation path?
  - id: EscalationsV2#CheckEscalationPermissions
    intent: Check who can acknowledge or snooze an escalation
    question: Which users are allowed to acknowledge an escalation?
  - id: EscalationsV2#ReassignEscalation
    intent: Reassign an escalation to a new path or users
    question: How do I send a page to the right people after it went to the wrong ones?
  - id: EscalationsV2#RespondEscalation
    intent: Acknowledge, decline or snooze an escalation
    question: How do I acknowledge an escalation so it stops paging?
  - id: EscalationsV2#Show
    intent: Show an escalation
    question: What is the current status of a specific escalation?
  - id: EscalationsV2#CancelEscalation
    intent: Cancel an escalation
    question: How do I stop a page from continuing after an incident is resolved?
  phrasing_ops: 7
  slug: incident-io-escalations-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: 'Manage incident follow-ups. These endpoints have been deprecated in favour of Follow-ups V3, which returns the same follow-up payload, and will be removed on 31 December 2026. The V3 List endpoint is '
  name: Incident.io Follow-ups V2 API
  phrasing_intents:
  - id: Follow-upsV2#List
    intent: List follow-ups (deprecated v2)
    question: Can I list follow-ups from a specific incident using the v2 API?
  - id: Follow-upsV2#Create
    intent: Create a follow-up (deprecated v2)
    question: How do I create a follow-up on an incident with the v2 API?
  - id: Follow-upsV2#Delete
    intent: Delete a follow-up (deprecated v2)
    question: How do I delete a follow-up with the v2 API?
  - id: Follow-upsV2#Show
    intent: Get a follow-up (deprecated v2)
    question: Can I fetch one follow-up by ID with the v2 API?
  - id: Follow-upsV2#Update
    intent: Update a follow-up (deprecated v2)
    question: How do I change the status of a follow-up with the v2 API?
  - id: Follow-upsV2#ConnectExternalIssue
    intent: Connect a follow-up to an external issue (deprecated v2)
    question: Can I link a follow-up to an existing issue in my issue tracker with the v2 API?
  phrasing_ops: 6
  slug: incident-io-follow-ups-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage incident follow-ups. Incidents can have follow-ups associated with them, which track work that should be done after an incident (e.g. improving some documentation, or upgrading a dependency). T
  name: Incident.io Follow-ups V3 API
  phrasing_intents:
  - id: Follow-upsV3#List
    intent: List follow-ups for an incident
    question: Which follow-ups are outstanding on an incident?
  - id: Follow-upsV3#Create
    intent: Create a follow-up on an incident
    question: How do I add a follow-up to an incident?
  - id: Follow-upsV3#CreateFromLink
    intent: Create a follow-up from an issue URL
    question: How do I create a follow-up from an existing issue in Jira or GitHub?
  - id: Follow-upsV3#Delete
    intent: Delete a follow-up
    question: How do I delete a follow-up?
  - id: Follow-upsV3#Show
    intent: Get a follow-up
    question: What is the status of a specific follow-up?
  - id: Follow-upsV3#Update
    intent: Update a follow-up
    question: How do I change the status of a follow-up?
  - id: Follow-upsV3#ConnectExternalIssue
    intent: Connect a follow-up to an existing issue
    question: Can I link an existing issue tracker issue to a follow-up?
  phrasing_ops: 7
  slug: incident-io-follow-ups-v3-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: 'Send heartbeat pings for dead man''s switch monitoring. Heartbeat alert sources expect periodic pings. If pings stop arriving, alerts fire automatically. Use the ping endpoints to signal that your job '
  name: Incident.io Heartbeat V2 API
  phrasing_intents:
  - id: HeartbeatV2#Ping#1
    intent: Ping a heartbeat source (GET)
    question: How do I send a heartbeat ping to an alert source with a GET request?
  - id: HeartbeatV2#Ping
    intent: Ping a heartbeat source (POST)
    question: How do I POST a heartbeat ping to an alert source?
  phrasing_ops: 2
  slug: incident-io-heartbeat-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: 'Read everything that happened on an incident. The activity log is the full record: every status change, role handover, escalation, field edit and update, in the order they happened. Some of it gets pr'
  name: Incident.io Incident Activity Log Entries V2 API
  phrasing_intents:
  - id: IncidentActivityLogEntriesV2#List
    intent: List an incident's activity log entries
    question: What has happened on an incident over time?
  phrasing_ops: 1
  slug: incident-io-incident-activity-log-entries-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: 'Create, list and delete incident attachments. Incident Attachments allows you to connect resources from external systems into incidents. Examples include: PagerDuty incidents and GitHub pull requests.'
  name: Incident.io Incident Attachments V1 API
  phrasing_intents:
  - id: IncidentAttachmentsV1#List
    intent: List attachments on an incident
    question: Which external resources are attached to an incident?
  - id: IncidentAttachmentsV1#Create
    intent: Attach an external resource to an incident
    question: How do I attach a PagerDuty incident to an incident in incident.io?
  - id: IncidentAttachmentsV1#Delete
    intent: Remove an attachment from an incident
    question: How do I detach a resource from an incident?
  phrasing_ops: 3
  slug: incident-io-incident-attachments-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Configure the forms used to declare, accept, update, and resolve incidents. Each form carries its elements and the expressions those elements can reference. Escalate forms are not part of this API.
  name: Incident.io Incident Forms V3 API
  phrasing_intents:
  - id: IncidentFormsV3#List
    intent: List incident response forms
    question: What incident forms are configured for my account?
  - id: IncidentFormsV3#Create
    intent: Create an incident form
    question: How do I add a new incident form for an incident type?
  - id: IncidentFormsV3#Delete
    intent: Archive an incident form
    question: How do I retire an incident form?
  - id: IncidentFormsV3#Show
    intent: Get an incident form
    question: What elements and expressions does a particular incident form have?
  - id: IncidentFormsV3#Update
    intent: Replace an incident form
    question: How do I change the elements on an existing incident form?
  phrasing_ops: 5
  slug: incident-io-incident-forms-v3-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage private incident memberships
  name: Incident.io Incident Memberships V1 API
  phrasing_intents:
  - id: IncidentMembershipsV1#Create
    intent: Add a user to a private incident
    question: How do I give a teammate access to a private incident?
  - id: IncidentMembershipsV1#Revoke
    intent: Revoke a user's membership of a private incident
    question: How do I remove a teammate from a private incident?
  phrasing_ops: 2
  slug: incident-io-incident-memberships-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: View related incidents for an incident
  name: Incident.io Incident Relationships V1 API
  phrasing_intents:
  - id: IncidentRelationshipsV1#List
    intent: List incidents related to one incident
    question: Which incidents are related to a given incident?
  phrasing_ops: 1
  slug: incident-io-incident-relationships-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage incident roles. During an incident, you can assign responders to one of the incident roles that are configured in your organisation settings. Every organisation will have a special 'lead' role,
  name: Incident.io Incident Roles V1 API
  phrasing_intents:
  - id: IncidentRolesV1#List
    intent: List incident roles
    question: What incident roles are defined in my organisation?
  - id: IncidentRolesV1#Create
    intent: Create an incident role
    question: How do I add a new role for people to take during an incident?
  - id: IncidentRolesV1#Delete
    intent: Delete an incident role
    question: How do I remove a role that is no longer used?
  - id: IncidentRolesV1#Show
    intent: Get an incident role
    question: What instructions are given to someone nominated as a particular role?
  - id: IncidentRolesV1#Update
    intent: Update an incident role
    question: How do I change the instructions on an existing role?
  phrasing_ops: 5
  slug: incident-io-incident-roles-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage incident roles. During an incident, you can assign responders to one of the incident roles that are configured in your organisation settings. Every organisation will have a special 'lead' role,
  name: Incident.io Incident Roles V2 API
  phrasing_intents:
  - id: IncidentRolesV2#List
    intent: List incident response roles
    question: Which roles are defined for incident responders?
  - id: IncidentRolesV2#Create
    intent: Create an incident response role
    question: How do I define a new role for incident responders?
  - id: IncidentRolesV2#Delete
    intent: Remove an incident role
    question: How do I delete an incident role?
  - id: IncidentRolesV2#Show
    intent: Get an incident role
    question: What are the instructions for a specific incident role?
  - id: IncidentRolesV2#Update
    intent: Update an incident role
    question: How do I change the instructions on an existing incident role?
  phrasing_ops: 5
  slug: incident-io-incident-roles-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage incident statuses. Each incident has a status, picked from one of the statuses configured in your organisations settings. Statuses help communicate where an incident is in its lifecycle. You ca
  name: Incident.io Incident Statuses V1 API
  phrasing_intents:
  - id: IncidentStatusesV1#List
    intent: List incident statuses
    question: What incident statuses exist in my organisation?
  - id: IncidentStatusesV1#Create
    intent: Create an incident status
    question: How do I add a new status like Investigation to my incident workflow?
  - id: IncidentStatusesV1#Delete
    intent: Delete an incident status
    question: How do I remove a status I no longer use from my incident workflow?
  - id: IncidentStatusesV1#Show
    intent: Get an incident status
    question: What rank and description does a particular incident status have?
  - id: IncidentStatusesV1#Update
    intent: Update an incident status
    question: How do I rename an existing incident status?
  phrasing_ops: 5
  slug: incident-io-incident-statuses-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage team access to private incidents
  name: Incident.io Incident Team Memberships V1 API
  phrasing_intents:
  - id: IncidentTeamMembershipsV1#Create
    intent: Give a team access to a private incident
    question: How do I let a team view a private incident?
  - id: IncidentTeamMembershipsV1#Revoke
    intent: Revoke a team's access to a private incident
    question: Can I take a team's access away from a private incident?
  phrasing_ops: 2
  slug: incident-io-incident-team-memberships-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: 'Manage incident templates: reusable sets of values applied to incidents created from alerts.'
  name: Incident.io Incident Templates V1 API
  phrasing_intents:
  - id: IncidentTemplatesV1#List
    intent: List incident templates
    question: What incident templates are available for my organisation?
  - id: IncidentTemplatesV1#Create
    intent: Create an incident template
    question: How do I create a template that fills in incident fields automatically?
  - id: IncidentTemplatesV1#Validate
    intent: Validate an incident template config
    question: Is my incident template config valid before I create it?
  - id: IncidentTemplatesV1#Destroy
    intent: Archive an incident template
    question: How do I archive an incident template?
  - id: IncidentTemplatesV1#Show
    intent: Get an incident template
    question: What's the title and description of a specific incident template?
  - id: IncidentTemplatesV1#Update
    intent: Replace an incident template
    question: How do I change the fields an incident template sets?
  phrasing_ops: 6
  slug: incident-io-incident-templates-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: 'Read and write the items on an incident''s timeline. The timeline is the curated narrative of an incident: the handful of moments that explain what happened, rather than the activity log, which records'
  name: Incident.io Incident Timeline Items V2 API
  phrasing_intents:
  - id: IncidentTimelineItemsV2#List
    intent: List an incident's timeline items
    question: What happened during an incident, oldest first?
  - id: IncidentTimelineItemsV2#Create
    intent: Add a custom item to an incident timeline
    question: How do I add a custom note to an incident's timeline?
  - id: IncidentTimelineItemsV2#Update
    intent: Edit an incident timeline item
    question: Can I change the timestamp of a custom timeline item?
  phrasing_ops: 3
  slug: incident-io-incident-timeline-items-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: View incident timestamps. Each incident has a number of timestamps; some being defaults that we set on each incident for you, and other being configured for your organisation within settings. Timestam
  name: Incident.io Incident Timestamps V2 API
  phrasing_intents:
  - id: IncidentTimestampsV2#List
    intent: List incident timestamps
    question: What timestamps are recorded for incidents in my organisation?
  - id: IncidentTimestampsV2#Show
    intent: Get one incident timestamp
    question: How do I fetch a single incident timestamp by ID?
  phrasing_ops: 2
  slug: incident-io-incident-timestamps-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: View incident types. With incident types enabled, you can tailor your process to the situation you're responding to with different custom fields and roles for each incident type.
  name: Incident.io Incident Types V1 API
  phrasing_intents:
  - id: IncidentTypesV1#List
    intent: List incident types
    question: What incident types are defined in my organisation?
  - id: IncidentTypesV1#Show
    intent: Get one incident type
    question: How do I look up a single incident type by ID?
  phrasing_ops: 2
  slug: incident-io-incident-types-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: List and create incident updates. Incident Updates allows you to see all the updates that have been shared against a particular incident. This will include any time that the Severity or Status of an i
  name: Incident.io Incident Updates V2 API
  phrasing_intents:
  - id: IncidentUpdatesV2#List
    intent: List incident updates
    question: What has been reported in an incident so far?
  - id: IncidentUpdatesV2#Create
    intent: Post an incident update
    question: How do I share a status update on an incident?
  phrasing_ops: 2
  slug: incident-io-incident-updates-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Read who participated in an incident and the role they took.
  name: Incident.io IncidentParticipants V2 API
  phrasing_intents:
  - id: IncidentParticipantsV2#List
    intent: List an incident's participants and roles
    question: Who is helping with a particular incident and who is just observing?
  phrasing_ops: 1
  slug: incident-io-incidentparticipants-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Read how much time each participant has spent working on an incident.
  name: Incident.io IncidentParticipantWorkloads V2 API
  phrasing_intents:
  - id: IncidentParticipantWorkloadsV2#List
    intent: List participant workload for an incident
    question: How much time has each participant spent on an incident?
  phrasing_ops: 1
  slug: incident-io-incidentparticipantworkloads-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Create and read incidents. Incidents are a core resource, on which many other resources (actions, etc) are created. Care should be taken around these endpoints, as automation that creates duplicate in
  name: Incident.io Incidents V1 API
  phrasing_intents:
  - id: IncidentsV1#List
    intent: List incidents
    question: What incidents are open in my organisation right now?
  - id: IncidentsV1#Create
    intent: Create an incident
    question: How do I create a new incident from a Slack message?
  - id: IncidentsV1#Show
    intent: Get an incident
    question: What is the current status of a specific incident?
  phrasing_ops: 3
  slug: incident-io-incidents-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Create and read incidents. Incidents are a core resource, on which many other resources (actions, etc) are created. Care should be taken around these endpoints, as automation that creates duplicate in
  name: Incident.io Incidents V2 API
  phrasing_intents:
  - id: IncidentsV2#List
    intent: List incidents
    question: Which incidents are open in my organisation right now?
  - id: IncidentsV2#Create
    intent: Create an incident
    question: How do I open a new incident through the API?
  - id: IncidentsV2#Show
    intent: Get an incident
    question: How do I look up one incident by its ID?
  - id: IncidentsV2#Edit
    intent: Edit an existing incident
    question: How do I change the severity of an incident that's already open?
  - id: IncidentsV2#ImportPostmortemDocument
    intent: Import a postmortem document
    question: How do I import a postmortem markdown document into an incident?
  phrasing_ops: 5
  slug: incident-io-incidents-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage the IP allowlist. When enabled, the IP allowlist restricts authenticated traffic from the dashboard, public API and mobile app.
  name: Incident.io IPAllowlists V1 API
  phrasing_intents:
  - id: IPAllowlistsV1#ShowIPAllowlist
    intent: Show the organisation's IP allowlist
    question: Which IP addresses are allowed to access my incident.io organisation?
  - id: IPAllowlistsV1#UpdateIPAllowlist
    intent: Update the organisation's IP allowlist
    question: How do I restrict access to my organisation to certain IP ranges?
  phrasing_ops: 2
  slug: incident-io-ipallowlists-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage maintenance windows for temporarily overriding alert routing during planned maintenance. Maintenance windows allow you to suppress or redirect alerts during scheduled maintenance periods, preve
  name: Incident.io MaintenanceWindows V1 API
  phrasing_intents:
  - id: MaintenanceWindowsV1#List
    intent: List maintenance windows
    question: Which maintenance windows are scheduled for my team?
  - id: MaintenanceWindowsV1#Create
    intent: Create a maintenance window
    question: How do I schedule a maintenance window for a team?
  - id: MaintenanceWindowsV1#Delete
    intent: Archive a maintenance window
    question: How do I archive a maintenance window that is still active?
  - id: MaintenanceWindowsV1#Show
    intent: Get a maintenance window
    question: What are the start and end times of one maintenance window?
  - id: MaintenanceWindowsV1#Update
    intent: Update a maintenance window
    question: Can I change the end time of an existing maintenance window?
  phrasing_ops: 5
  slug: incident-io-maintenancewindows-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: 'View on-call notification pauses: windows in which a user''s on-call notifications are paused, so escalations skip them instead of paging them.'
  name: Incident.io On-call Notification Pauses V2 API
  phrasing_intents:
  - id: On-callNotificationPausesV2#List
    intent: List on-call notification pauses
    question: Which team members have on-call notifications paused right now?
  - id: On-callNotificationPausesV2#Show
    intent: Show an on-call notification pause
    question: How do I look up one on-call notification pause by ID?
  phrasing_ops: 2
  slug: incident-io-on-call-notification-pauses-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: 'Manage on-call pay configs: the rates that pay reports price on-call shifts against.'
  name: Incident.io Pay Configs V2 API
  phrasing_intents:
  - id: PayConfigsV2#List
    intent: List pay configurations
    question: Which pay configurations exist for my organisation?
  - id: PayConfigsV2#Create
    intent: Create a pay configuration
    question: How do I set up a new pay configuration for my team?
  - id: PayConfigsV2#Destroy
    intent: Delete a pay configuration
    question: Can I delete a pay config that a published report already priced against?
  - id: PayConfigsV2#Show
    intent: Get a pay configuration
    question: What base rate and timezone does a pay config use?
  - id: PayConfigsV2#Update
    intent: Update a pay configuration
    question: Can I change the base rate or timezone of an existing pay config?
  - id: PayConfigsV2#ListOneOffRules
    intent: List a pay config's one-off rules
    question: Which one-off pay rules apply to a pay config?
  - id: PayConfigsV2#CreateOneOffRule
    intent: Add a one-off rule to a pay config
    question: How do I add a one-off pay rule that covers a special event?
  - id: PayConfigsV2#DestroyOneOffRule
    intent: Remove a one-off rule
    question: What happens to time covered by a one-off rule I remove?
  phrasing_ops: 15
  slug: incident-io-pay-configs-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: View and manage on-call pay reports, which value the time users spent on-call over a date window.
  name: Incident.io Pay Reports V2 API
  phrasing_intents:
  - id: PayReportsV2#List
    intent: List pay reports
    question: Which pay reports have been generated for our on-call schedules?
  - id: PayReportsV2#Create
    intent: Request a pay report
    question: How do I generate a pay report for a date range?
  - id: PayReportsV2#Destroy
    intent: Delete a draft pay report
    question: Can I delete a draft pay report I no longer need?
  - id: PayReportsV2#Show
    intent: Get a pay report
    question: Has my pay report finished generating?
  - id: PayReportsV2#Publish
    intent: Publish a pay report
    question: How do I share a pay report with my team?
  - id: PayReportsV2#Unpublish
    intent: Unpublish a pay report
    question: Can I take a published pay report down?
  - id: PayReportsV2#Download
    intent: Download a pay report as CSV
    question: How do I get the per-user pay totals as a CSV?
  phrasing_ops: 7
  slug: incident-io-pay-reports-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage the policies that encode how your organisation should handle incidents. A policy scopes itself to a set of resources with conditions, states the requirements those resources must meet, and desc
  name: Incident.io Policies V2 API
  phrasing_intents:
  - id: PoliciesV2#List
    intent: List policies
    question: Which policies are configured for my organisation?
  - id: PoliciesV2#Create
    intent: Create a policy
    question: How do I create a policy that runs on every finding?
  - id: PoliciesV2#Delete
    intent: Archive a policy
    question: How do I stop a policy from evaluating?
  - id: PoliciesV2#Show
    intent: Get a policy
    question: What conditions and type does a specific policy have?
  - id: PoliciesV2#Update
    intent: Update a policy
    question: Can I change the conditions on an existing policy?
  phrasing_ops: 5
  slug: incident-io-policies-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: 'View and manage the findings your policies raise. A finding records that a resource fell short of a policy: a follow-up that was never exported, a schedule with a gap in cover, a user without the noti'
  name: Incident.io Policy Findings V2 API
  phrasing_intents:
  - id: PolicyFindingsV2#List
    intent: List policy findings
    question: Which policies are raising findings across my account?
  - id: PolicyFindingsV2#Show
    intent: Get a policy finding
    question: What does a specific policy finding say?
  - id: PolicyFindingsV2#Dismiss
    intent: Dismiss a policy finding
    question: How do I mark a policy finding as dismissed?
  - id: PolicyFindingsV2#Restore
    intent: Restore a dismissed policy finding
    question: Can I undo a dismissal and reopen a finding?
  phrasing_ops: 4
  slug: incident-io-policy-findings-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage post-mortem documents. Post-mortem documents capture the learnings from an incident, and are associated with a specific incident. Use this API to list and retrieve post-mortem documents, update
  name: Incident.io PostmortemDocuments V1 API
  phrasing_intents:
  - id: PostmortemDocumentsV1#List
    intent: List post-mortem documents
    question: Which post-mortems have been written for my incidents?
  - id: PostmortemDocumentsV1#Attach
    intent: Attach an external post-mortem to an incident
    question: How do I link a Confluence or Notion retrospective to an incident?
  - id: PostmortemDocumentsV1#Show
    intent: Get a post-mortem document
    question: What are the details of a specific post-mortem?
  - id: PostmortemDocumentsV1#UpdateStatus
    intent: Update a post-mortem document's status
    question: How do I mark a post-mortem as draft or published?
  - id: PostmortemDocumentsV1#ShowContent
    intent: Get a post-mortem's rendered content
    question: How do I get the full markdown of a post-mortem?
  phrasing_ops: 5
  slug: incident-io-postmortemdocuments-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage schedule sync targets (Slack user groups that schedules can sync to).
  name: Incident.io Schedule Sync Targets V2 API
  phrasing_intents:
  - id: ScheduleSyncTargetsV2#List
    intent: List schedule sync targets
    question: Which Slack groups have incident.io schedule sync targets?
  - id: ScheduleSyncTargetsV2#Create
    intent: Create a schedule sync target
    question: How do I sync a Slack user group with incident.io schedules?
  - id: ScheduleSyncTargetsV2#Destroy
    intent: Archive a schedule sync target
    question: How do I stop syncing a Slack group with incident.io schedules?
  - id: ScheduleSyncTargetsV2#Show
    intent: Get a schedule sync target
    question: Is a particular Slack group set up for schedule sync?
  - id: ScheduleSyncTargetsV2#Update
    intent: Add the bot to a sync target's group
    question: Can I make the incident.io bot join the group behind a sync target?
  phrasing_ops: 5
  slug: incident-io-schedule-sync-targets-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: View and manage schedules. Manage your full schedule of on-call rotations, including the users and rotation configuration.
  name: Incident.io Schedules V2 API
  phrasing_intents:
  - id: SchedulesV2#ListScheduleEntries
    intent: List who is on-call over a time window
    question: Who is on-call for a schedule right now or in the future?
  - id: SchedulesV2#ListOverrides
    intent: List overrides on a schedule
    question: Which one-off overrides are in place on a schedule?
  - id: SchedulesV2#CreateOverride
    intent: Create a one-off on-call override
    question: How do I cover someone's shift on a schedule?
  - id: SchedulesV2#DestroyOverride
    intent: Delete a schedule override
    question: How do I remove an override so the rotation takes over again?
  - id: SchedulesV2#ShowOverride
    intent: Get a single schedule override
    question: What are the start and end times of a specific override?
  - id: SchedulesV2#UpdateOverride
    intent: Change an existing override
    question: How do I move an override to a different time window?
  - id: SchedulesV2#List
    intent: List configured schedules
    question: Which on-call schedules are configured in incident.io?
  - id: SchedulesV2#Create
    intent: Create a schedule
    question: How do I create a new on-call schedule?
  phrasing_ops: 21
  slug: incident-io-schedules-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: 'Manage secrets: named credentials that workflows can reference. A secret''s value can be set and rotated but is never returned by the API.'
  name: Incident.io Secrets V2 API
  phrasing_intents:
  - id: SecretsV2#List
    intent: List secrets
    question: Which secrets are stored in my incident.io organisation?
  - id: SecretsV2#Create
    intent: Create a secret with a value
    question: How do I store a new secret value in incident.io?
  - id: SecretsV2#Destroy
    intent: Delete a secret permanently
    question: How do I permanently delete a secret's value?
  - id: SecretsV2#Show
    intent: Show a secret's metadata
    question: What metadata is stored for a secret, and how do I see its version history?
  - id: SecretsV2#Update
    intent: Update a secret's metadata
    question: Can I rename a secret or change its description?
  - id: SecretsV2#Rotate
    intent: Rotate a secret's value
    question: How do I rotate a secret so the old value can no longer be read?
  phrasing_ops: 6
  slug: incident-io-secrets-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage incident severities. Each incident has a severity, picked from one of the severities configured in your organisations settings. Severities help categorise incidents, and communicate urgency/imp
  name: Incident.io Severities V1 API
  phrasing_intents:
  - id: SeveritiesV1#List
    intent: List incident severities
    question: What severity levels are defined for incidents in my organisation?
  - id: SeveritiesV1#Create
    intent: Create an incident severity
    question: How do I add a new severity level to incidents?
  - id: SeveritiesV1#Delete
    intent: Delete an incident severity
    question: How do I remove a severity level we no longer use?
  - id: SeveritiesV1#Show
    intent: Get one incident severity
    question: What rank and description does a particular severity have?
  - id: SeveritiesV1#Update
    intent: Update an incident severity
    question: How do I change the description of an existing severity?
  phrasing_ops: 5
  slug: incident-io-severities-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage status page components. Components are organisation-scoped and can appear on multiple status pages via each page's structure. Use these endpoints to create and maintain components; use status p
  name: Incident.io Status Page Components V2 API
  phrasing_intents:
  - id: StatusPageComponentsV2#List
    intent: List status page components
    question: What components are on my status page?
  - id: StatusPageComponentsV2#Create
    intent: Create a status page component
    question: How do I add a new component to my status page?
  - id: StatusPageComponentsV2#Destroy
    intent: Archive a status page component
    question: How do I remove a component from my status page?
  - id: StatusPageComponentsV2#Show
    intent: Get a status page component
    question: What is the current status of one component on my page?
  - id: StatusPageComponentsV2#Update
    intent: Update a status page component
    question: Can I rename a component on my status page?
  phrasing_ops: 5
  slug: incident-io-status-page-components-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: This API currently only allows linked Response incidents for a status page incident to be listed.
  name: Incident.io Status Pages V1 API
  phrasing_intents:
  - id: StatusPagesV1#ListResponseIncidents
    intent: List response incidents linked to a status page incident
    question: Which response incidents are linked to a status page incident?
  phrasing_ops: 1
  slug: incident-io-status-pages-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage and publish to status pages. Before using these endpoints, you must create a status page in the incident.io dashboard (find Status Pages in the left navigation bar). You can then use the ListSt
  name: Incident.io Status Pages V2 API
  phrasing_intents:
  - id: StatusPagesV2#CreateStatusPageIncidentUpdate
    intent: Post an update on a status page incident
    question: How do I post a status update on a status page incident?
  - id: StatusPagesV2#ListStatusPageIncidents
    intent: List incidents on a status page
    question: What incidents are currently on my status page?
  - id: StatusPagesV2#CreateStatusPageIncident
    intent: Open a status page incident
    question: How do I open a status page incident for a component?
  - id: StatusPagesV2#ShowStatusPageIncident
    intent: Show a status page incident
    question: What is the current status of a status page incident?
  - id: StatusPagesV2#UpdateStatusPageIncident
    intent: Rename a status page incident
    question: Can I rename a status page incident?
  - id: StatusPagesV2#CreateStatusPageMaintenanceUpdate
    intent: Post an update on a status page maintenance window
    question: How do I post a status update on a status page maintenance window?
  - id: StatusPagesV2#ListStatusPageMaintenances
    intent: List maintenance windows on a status page
    question: What maintenance windows are scheduled on my status page?
  - id: StatusPagesV2#CreateStatusPageMaintenance
    intent: Schedule a status page maintenance window
    question: How do I schedule a maintenance window on a status page?
  phrasing_ops: 16
  slug: incident-io-status-pages-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage teams. Teams are groups of users that can be associated with incidents, escalation paths, and other resources. Teams are built on top of catalog entries, allowing you to enrich them with custom
  name: Incident.io Teams V3 API
  phrasing_intents:
  - id: TeamsV3#List
    intent: List teams in the organisation
    question: Which teams exist in our incident.io organisation?
  - id: TeamsV3#Show
    intent: Get a team
    question: How do I look up one team by ID?
  phrasing_ops: 2
  slug: incident-io-teams-v3-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage telemetry data source integrations.
  name: Incident.io Telemetry V2 API
  phrasing_intents:
  - id: TelemetryV2#UpdateDataSource
    intent: Update a telemetry data source
    question: How do I rotate the API key on a Grafana telemetry data source?
  phrasing_ops: 1
  slug: incident-io-telemetry-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: View users. Users all have a single base role, and can be assigned multiple custom roles. They can be managed via your Slack workspace or SAML provider.
  name: Incident.io Users V2 API
  phrasing_intents:
  - id: UsersV2#List
    intent: List users in the account
    question: Which users are in my incident.io account?
  - id: UsersV2#Show
    intent: Get a single user
    question: What details are stored for one user?
  - id: UsersV2#ListNotificationMethods
    intent: List a user's notification methods
    question: What phone numbers and email addresses are set up for a user?
  - id: UsersV2#ListNotificationRules
    intent: List a user's on-call notification rules
    question: Which notification rules apply to a user for on-call pages?
  - id: UsersV2#ShowPagingProvider
    intent: See a user's preferred escalation provider
    question: Which paging provider would be used to escalate to a user?
  - id: UsersV2#UpdatePagingProvider
    intent: Change a user's preferred escalation provider
    question: How do I make a user prefer a different paging provider?
  phrasing_ops: 6
  slug: incident-io-users-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Miscelaneous utility endpoints. Collection of utility functions that can help build integrations against this API.
  name: Incident.io Utilities V1 API
  phrasing_intents:
  - id: UtilitiesV1#Identity
    intent: Check my API key and its roles
    question: How do I test that my incident.io API key is valid?
  - id: UtilitiesV1#IPRanges
    intent: Get the IP ranges incident.io uses
    question: Which IP addresses does incident.io send requests from?
  - id: UtilitiesV1#OpenAPIV3
    intent: Download the OpenAPI v3 definition
    question: Where can I download the OpenAPI v3 definition of the incident.io API?
  phrasing_ops: 3
  slug: incident-io-utilities-v1-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Webhooks can be used to receive notifications when certain events occur in incident.io. This might be useful for annotating graphs in a monitoring tool with incidents, or keeping track of follow-ups i
  name: Incident.io Webhooks API
  slug: incident-io-webhooks-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: 'Read the history of your workflow runs. A workflow run is one execution of a workflow, carrying the progress of every step it ran. Where a step sent a webhook, that progress also carries the delivery:'
  name: Incident.io WorkflowRuns V2 API
  phrasing_intents:
  - id: WorkflowRunsV2#List
    intent: List workflow runs
    question: Which workflow runs were triggered by a particular incident?
  - id: WorkflowRunsV2#Show
    intent: Show a workflow run
    question: What webhook delivery did each step of a workflow run send?
  phrasing_ops: 2
  slug: incident-io-workflowruns-v2-api
- baseURL: https://api.incident.io
  baseurl_source: spec
  description: Manage workflows. Workflows allow you to automate certain actions and behaviors based on specific triggers.
  name: Incident.io Workflows V2 API
  phrasing_intents:
  - id: WorkflowsV2#ListWorkflows
    intent: List workflows
    question: Which workflows are available in my incident.io workspace?
  - id: WorkflowsV2#CreateWorkflow
    intent: Create a workflow
    question: How do I create a new workflow that runs on standard and test incidents?
  - id: WorkflowsV2#DestroyWorkflow
    intent: Archive a workflow
    question: How do I archive a workflow I no longer use?
  - id: WorkflowsV2#ShowWorkflow
    intent: Get a workflow
    question: What steps and trigger does a specific workflow have?
  - id: WorkflowsV2#UpdateWorkflow
    intent: Update an incident workflow
    question: How do I change the conditions or steps on an existing workflow?
  phrasing_ops: 5
  slug: incident-io-workflows-v2-api
- baseURL: https://api.incident.io
  baseurl_source: declared
  description: Attach tickets, pull requests and links to an alert or alert group, so responders can find related work.
  name: Incident.io Alert Attachments V2 API
  slug: incident-io-alert-attachments-v2-api
- baseURL: https://api.incident.io
  baseurl_source: declared
  description: 'Manage how alerts are grouped: each team''s grouping preference, and the organisation''s default. A team''s preference takes priority over the default grouping of every alert route its alerts match. The '
  name: Incident.io Alert Grouping Preferences V3 API
  slug: incident-io-alert-grouping-preferences-v3-api
- baseURL: https://api.incident.io
  baseurl_source: declared
  description: 'Read and replace the alert rules in your account. Alert rules decide what happens to each alert: who is paged, where it is posted, and whether an incident is created. They are stored as sets: the orga'
  name: Incident.io Alert Rules V3 API
  slug: incident-io-alert-rules-v3-api
- baseURL: https://api.incident.io
  baseurl_source: declared
  description: 'View and manage call routes: phone numbers your customers can call to reach whoever is on call. Use these endpoints to read how a route is configured, and to change who it pages, the language it speak'
  name: Incident.io Call Routes V3 API
  slug: incident-io-call-routes-v3-api
- baseURL: https://api.incident.io
  baseurl_source: declared
  description: Create and manage reusable, parameterised escalation path templates. An escalation path template declares parameters and a binding-aware path. Escalation paths built from a template bind those paramet
  name: Incident.io Escalation Path Templates V3 API
  slug: incident-io-escalation-path-templates-v3-api
- baseURL: https://api.incident.io
  baseurl_source: declared
  description: Create and manage escalation paths, and import them from external providers. An escalation path describes how a page should be escalated to people and schedules.
  name: Incident.io Escalation Paths V2 API
  slug: incident-io-escalation-paths-v2-api
- baseURL: https://api.incident.io
  baseurl_source: declared
  description: Create and manage escalation paths, and import them from external providers. An escalation path describes how a page should be escalated to people and schedules. Its branches are on escalation urgency
  name: Incident.io Escalation Paths V3 API
  slug: incident-io-escalation-paths-v3-api
- baseURL: https://api.incident.io
  baseurl_source: declared
  description: Create, list, filter and respond to escalations. Each escalation pages at an escalation urgency, which V3 returns as urgency.
  name: Incident.io Escalations V3 API
  slug: incident-io-escalations-v3-api
- baseURL: https://api.incident.io
  baseurl_source: declared
  description: Manage the organisation glossary. The glossary is the organisation's own terms (service names, acronyms, internal jargon) and what they mean. AI features use it so they understand those terms wherever
  name: Incident.io Glossary Entries V2 API
  slug: incident-io-glossary-entries-v2-api
- baseURL: https://api.incident.io
  baseurl_source: declared
  description: Record whether an incident.io resource is managed in the dashboard or by an external tool such as Terraform.
  name: Incident.io Managed Resources V2 API
  slug: incident-io-managed-resources-v2-api
- baseURL: https://api.incident.io
  baseurl_source: declared
  description: Manage how each team's alerts are grouped, on every alert route. A team's grouping preference takes priority over the default grouping of any alert route its alerts match. A team without one groups by
  name: Incident.io Team Grouping Preferences V3 API
  slug: incident-io-team-grouping-preferences-v3-api
artifact_total: 402
asyncapis:
- description: ''
  name: Incident Io Webhooks
  slug: incident-io-webhooks
collections:
- collection_type: open
  name: Incident.io Actions API
  slug: open-incident-io-actions-api
- collection_type: open
  name: Incident.io Actions Alert Attributes API
  slug: open-incident-io-alert-attributes-api
- collection_type: open
  name: Incident.io Actions Alert Routes API
  slug: open-incident-io-alert-routes-api
- collection_type: open
  name: Incident.io Actions Alert Sources API
  slug: open-incident-io-alert-sources-api
- collection_type: open
  name: Incident.io Actions Alerts API
  slug: open-incident-io-alerts-api
- collection_type: open
  name: Incident.io Actions API Keys API
  slug: open-incident-io-api-keys-api
- collection_type: open
  name: Incident.io Actions Catalog Entries API
  slug: open-incident-io-catalog-entries-api
- collection_type: open
  name: Incident.io Actions Catalog Types API
  slug: open-incident-io-catalog-types-api
- collection_type: open
  name: Incident.io Actions Custom Fields API
  slug: open-incident-io-custom-fields-api
- collection_type: open
  name: Incident.io Actions Escalation Paths API
  slug: open-incident-io-escalation-paths-api
- collection_type: open
  name: Incident.io Actions Escalations API
  slug: open-incident-io-escalations-api
- collection_type: open
  name: Incident.io Actions Follow-ups API
  slug: open-incident-io-follow-ups-api
- collection_type: open
  name: Incident.io Actions Incident Roles API
  slug: open-incident-io-incident-roles-api
- collection_type: open
  name: Incident.io Actions Incident Statuses API
  slug: open-incident-io-incident-statuses-api
- collection_type: open
  name: Incident.io Actions Incident Types API
  slug: open-incident-io-incident-types-api
- collection_type: open
  name: Incident.io Actions Incidents API
  slug: open-incident-io-incidents-api
- collection_type: open
  name: Incident.io Actions Maintenance Windows API
  slug: open-incident-io-maintenance-windows-api
- collection_type: open
  name: Incident.io Actions Postmortem Documents API
  slug: open-incident-io-postmortem-documents-api
- collection_type: open
  name: Incident.io Actions Schedules API
  slug: open-incident-io-schedules-api
- collection_type: open
  name: Incident.io Actions Severities API
  slug: open-incident-io-severities-api
- collection_type: open
  name: Incident.io Actions Status Pages API
  slug: open-incident-io-status-pages-api
- collection_type: open
  name: Incident.io Actions Teams API
  slug: open-incident-io-teams-api
- collection_type: open
  name: Incident.io Actions Users API
  slug: open-incident-io-users-api
- collection_type: open
  name: Incident.io Actions Utilities API
  slug: open-incident-io-utilities-api
- collection_type: open
  name: Incident.io Actions Workflows API
  slug: open-incident-io-workflows-api
- collection_type: open
  name: Incident.io API
  slug: open-incident-io
common:
- group: design
  href: https://artifacts.apis.io/incident-io/rules/incident-io-rules.yml
  title: ''
  type: Spectral
  url: rules/incident-io-rules.yml
- group: design
  href: https://artifacts.apis.io/incident-io/rules/incident-io-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/incident-io-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/incident-io/json-ld/incident-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/incident-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/incident-io/vocabulary/incident-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/incident-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/incident-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/incident-io/asyncapi/incident-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/incident-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/incident-io/data-model/incident-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/incident-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/incident-io/cli/incident-io-cli.yml
  title: ''
  type: CLI
  url: cli/incident-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/incident-io/changelog/incident-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/incident-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/incident-io/conventions/incident-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/incident-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/incident-io/conventions/incident-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/incident-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/incident-io/errors/incident-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/incident-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/incident-io/conformance/incident-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/incident-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/incident-io/overlays/incident-io-actions-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/incident-io-actions-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/incident-io/llms/incident-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/incident-io-llms.txt
- group: other
  href: https://artifacts.apis.io/incident-io/a2a/incident-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/incident-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/incident-io/mcp/incident-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/incident-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/incident-io/well-known/incident-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/incident-io-security.txt
- group: auth
  href: https://artifacts.apis.io/incident-io/well-known/incident-io-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/incident-io-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/incident-io/well-known/incident-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/incident-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/incident-io/well-known/incident-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/incident-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/incident-io/hosts/incident-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/incident-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/incident-io/integrations/incident-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/incident-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/incident-io/vendors/incident-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/incident-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/incident-io/packages/incident-io-packages.yml
  title: ''
  type: SDKs
  url: packages/incident-io-packages.yml
- group: build
  href: https://artifacts.apis.io/incident-io/packages/incident-io-packages.yml
  title: ''
  type: Packages
  url: packages/incident-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://incident.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.incident.io
- group: auth
  title: ''
  type: Security
  url: https://incident.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://incident.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://incident.io/pricing
- group: other
  title: ''
  type: Leadership
  url: https://incident.io/team/data
- group: operate
  title: ''
  type: ChangeLog
  url: https://incident.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.incident.io/alerts/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.incident.io/api-reference/introduction
- group: commercial
  href: https://artifacts.apis.io/incident-io/plans/incident-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/incident-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/incident-io/rate-limits/incident-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/incident-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/incident-io/finops/incident-io-finops.yml
  title: ''
  type: FinOps
  url: finops/incident-io-finops.yml
- group: other
  href: https://artifacts.apis.io/incident-io/capabilities/incident-io-capability-edges.yml
  title: Incident.io Business Capability Map
  type: CapabilityMap
  url: capabilities/incident-io-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/incident-io/vendor-facets/incident-io-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/incident-io-vendor-facets.yml
- group: agent
  href: https://artifacts.apis.io/incident-io/agentic-access/incident-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/incident-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/incident-io/security/incident-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/incident-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/incident-io/security/incident-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/incident-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/incident-io/security/incident-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/incident-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/incident-io/authentication/incident-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/incident-io-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/incident-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/incident-io
- group: company
  title: ''
  type: Website
  url: https://incident.io
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.incident.io
- group: agent
  title: ''
  type: LlmsText
  url: https://incident.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://incident.io/blog
- group: other
  href: https://artifacts.apis.io/incident-io/compliance/incident-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/incident-io-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/incident-io/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/incident-io/claude-skills
coverage:
  checked: '2026-12-09'
  detail: API documentation is served as JavaScript-rendered pages, preventing easy machine-readable contract discovery.
  evidence:
  - status: 200
    url: https://api-docs.incident.io
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-27'
description: incident.io provides an AI‑powered software reliability platform that helps engineering teams investigate, respond to, and prevent incidents. The platform offers on‑call routing, automated investigations, incident response tools, and status pages for companies that need to maintain high availability.
features:
- 'Basic: free Slack/MS Teams native incident response'
- 'Team: $15/user/mo annual + $10/user for on-call'
- 'Pro: $25/user/mo + $20/user for on-call; AI Scribe, SSO/SAML'
- 'Enterprise: custom; Slack Enterprise Grid, Sandbox, CSM'
- 'On-Call only: $20/user/mo standalone alerting'
- Slack-native and MS Teams-native flow
- AI suggestions for incident triage
- AI Scribe for post-mortem writing (Pro+)
- Status pages (public + internal)
- Workflows for automation
- Heartbeats for synthetic monitoring
- REST API at api.incident.io
- Default 600 req/min/org
- Webhook delivery + Catalog API
- OAuth 2.0 + Bearer tokens
- Live call routing for paged engineers
finops:
- has_sources: true
  method: generated
  name: Incident.io Finops
  primary_unit: ''
  service_category: Incident Response
  slug: incident-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/incident-io.png
json_schemas:
- name: ActionsCreatePayloadV2
  property_count: 3
  slug: incident-io-actions-create-payload-v2
- name: ActionsCreatePayloadV3
  property_count: 3
  slug: incident-io-actions-create-payload-v3
- name: ActionsCreateResultV2
  property_count: 1
  slug: incident-io-actions-create-result-v2
- name: ActionsCreateResultV3
  property_count: 1
  slug: incident-io-actions-create-result-v3
- name: ActionsListResultV1
  property_count: 1
  slug: incident-io-actions-list-result-v1
- name: ActionsListResultV2
  property_count: 1
  slug: incident-io-actions-list-result-v2
- name: ActionsListResultV3
  property_count: 2
  slug: incident-io-actions-list-result-v3
- name: ActionsShowResultV1
  property_count: 1
  slug: incident-io-actions-show-result-v1
- name: ActionsShowResultV2
  property_count: 1
  slug: incident-io-actions-show-result-v2
- name: ActionsShowResultV3
  property_count: 1
  slug: incident-io-actions-show-result-v3
- name: ActionsUpdatePayloadV2
  property_count: 3
  slug: incident-io-actions-update-payload-v2
- name: ActionsUpdatePayloadV3
  property_count: 3
  slug: incident-io-actions-update-payload-v3
- name: ActionsUpdateResultV2
  property_count: 1
  slug: incident-io-actions-update-result-v2
- name: ActionsUpdateResultV3
  property_count: 1
  slug: incident-io-actions-update-result-v3
- name: AlertAttributesCreatePayloadV2
  property_count: 5
  slug: incident-io-alert-attributes-create-payload-v2
- name: AlertAttributesCreateResultV2
  property_count: 1
  slug: incident-io-alert-attributes-create-result-v2
- name: AlertAttributesListResultV2
  property_count: 1
  slug: incident-io-alert-attributes-list-result-v2
- name: AlertAttributesShowResultV2
  property_count: 1
  slug: incident-io-alert-attributes-show-result-v2
- name: AlertAttributesUpdatePayloadV2
  property_count: 5
  slug: incident-io-alert-attributes-update-payload-v2
- name: AlertAttributesUpdateResultV2
  property_count: 1
  slug: incident-io-alert-attributes-update-result-v2
- name: AlertEventsCreateHTTPPayloadV2
  property_count: 6
  slug: incident-io-alert-events-create-httppayload-v2
- name: AlertEventsCreateHTTPResultV2
  property_count: 3
  slug: incident-io-alert-events-create-httpresult-v2
- name: AlertNotesCreatePayloadV1
  property_count: 3
  slug: incident-io-alert-notes-create-payload-v1
- name: AlertNotesCreateResultV1
  property_count: 1
  slug: incident-io-alert-notes-create-result-v1
- name: AlertNotesListResultV1
  property_count: 2
  slug: incident-io-alert-notes-list-result-v1
- name: AlertNotesShowResultV1
  property_count: 1
  slug: incident-io-alert-notes-show-result-v1
- name: AlertNotesUpdatePayloadV1
  property_count: 1
  slug: incident-io-alert-notes-update-payload-v1
- name: AlertNotesUpdateResultV1
  property_count: 1
  slug: incident-io-alert-notes-update-result-v1
- name: AlertRoutesCreatePayloadV2
  property_count: 14
  slug: incident-io-alert-routes-create-payload-v2
- name: AlertRoutesCreatePayloadV3
  property_count: 11
  slug: incident-io-alert-routes-create-payload-v3
- name: AlertRoutesCreateResultV2
  property_count: 1
  slug: incident-io-alert-routes-create-result-v2
- name: AlertRoutesCreateResultV3
  property_count: 1
  slug: incident-io-alert-routes-create-result-v3
- name: AlertRoutesListResultV2
  property_count: 2
  slug: incident-io-alert-routes-list-result-v2
- name: AlertRoutesListResultV3
  property_count: 2
  slug: incident-io-alert-routes-list-result-v3
- name: AlertRoutesShowResultV2
  property_count: 1
  slug: incident-io-alert-routes-show-result-v2
- name: AlertRoutesShowResultV3
  property_count: 1
  slug: incident-io-alert-routes-show-result-v3
- name: AlertRoutesUpdatePayloadV2
  property_count: 15
  slug: incident-io-alert-routes-update-payload-v2
- name: AlertRoutesUpdatePayloadV3
  property_count: 12
  slug: incident-io-alert-routes-update-payload-v3
- name: AlertRoutesUpdateResultV2
  property_count: 1
  slug: incident-io-alert-routes-update-result-v2
- name: AlertRoutesUpdateResultV3
  property_count: 1
  slug: incident-io-alert-routes-update-result-v3
- name: AlertSourcesCreatePayloadV2
  property_count: 14
  slug: incident-io-alert-sources-create-payload-v2
- name: AlertSourcesCreateResultV2
  property_count: 1
  slug: incident-io-alert-sources-create-result-v2
- name: AlertSourcesListResultV2
  property_count: 1
  slug: incident-io-alert-sources-list-result-v2
- name: AlertSourcesShowResultV2
  property_count: 1
  slug: incident-io-alert-sources-show-result-v2
- name: AlertSourcesUpdatePayloadV2
  property_count: 14
  slug: incident-io-alert-sources-update-payload-v2
- name: AlertSourcesUpdateResultV2
  property_count: 1
  slug: incident-io-alert-sources-update-result-v2
- name: AlertsAddTagsResultV2
  property_count: 1
  slug: incident-io-alerts-add-tags-result-v2
- name: AlertsListIncidentAlertsResultV2
  property_count: 2
  slug: incident-io-alerts-list-incident-alerts-result-v2
- name: AlertsListResultV2
  property_count: 2
  slug: incident-io-alerts-list-result-v2
- name: AlertsRemoveTagsResultV2
  property_count: 1
  slug: incident-io-alerts-remove-tags-result-v2
- name: AlertsResolveResultV2
  property_count: 1
  slug: incident-io-alerts-resolve-result-v2
- name: AlertsSetTagsResultV2
  property_count: 1
  slug: incident-io-alerts-set-tags-result-v2
- name: AnnouncementRulesCreatePayloadV2
  property_count: 10
  slug: incident-io-announcement-rules-create-payload-v2
- name: AnnouncementRulesCreateResultV2
  property_count: 1
  slug: incident-io-announcement-rules-create-result-v2
- name: AnnouncementRulesListResultV2
  property_count: 2
  slug: incident-io-announcement-rules-list-result-v2
- name: AnnouncementRulesShowResultV2
  property_count: 1
  slug: incident-io-announcement-rules-show-result-v2
- name: AnnouncementRulesUpdatePayloadV2
  property_count: 10
  slug: incident-io-announcement-rules-update-payload-v2
- name: AnnouncementRulesUpdateResultV2
  property_count: 1
  slug: incident-io-announcement-rules-update-result-v2
- name: AnnouncementTemplatesCreatePayloadV2
  property_count: 4
  slug: incident-io-announcement-templates-create-payload-v2
- name: AnnouncementTemplatesCreateResultV2
  property_count: 1
  slug: incident-io-announcement-templates-create-result-v2
- name: AnnouncementTemplatesListResultV2
  property_count: 1
  slug: incident-io-announcement-templates-list-result-v2
- name: AnnouncementTemplatesShowResultV2
  property_count: 1
  slug: incident-io-announcement-templates-show-result-v2
- name: AnnouncementTemplatesUpdatePayloadV2
  property_count: 4
  slug: incident-io-announcement-templates-update-payload-v2
- name: AnnouncementTemplatesUpdateResultV2
  property_count: 1
  slug: incident-io-announcement-templates-update-result-v2
- name: APIKeysCreatePayloadV1
  property_count: 5
  slug: incident-io-apikeys-create-payload-v1
- name: APIKeysCreateResultV1
  property_count: 2
  slug: incident-io-apikeys-create-result-v1
- name: APIKeysListResultV1
  property_count: 2
  slug: incident-io-apikeys-list-result-v1
- name: APIKeysRotateResultV1
  property_count: 2
  slug: incident-io-apikeys-rotate-result-v1
- name: APIKeysShowResultV1
  property_count: 1
  slug: incident-io-apikeys-show-result-v1
- name: APIKeysUpdatePayloadV1
  property_count: 5
  slug: incident-io-apikeys-update-payload-v1
- name: CallRoutesCreateOptionPayloadV2
  property_count: 3
  slug: incident-io-call-routes-create-option-payload-v2
- name: CallRoutesListResultV2
  property_count: 2
  slug: incident-io-call-routes-list-result-v2
- name: CallRoutesShowResultV2
  property_count: 1
  slug: incident-io-call-routes-show-result-v2
- name: CallRoutesUpdateOptionPayloadV2
  property_count: 3
  slug: incident-io-call-routes-update-option-payload-v2
- name: CallRoutesUpdatePayloadV2
  property_count: 5
  slug: incident-io-call-routes-update-payload-v2
- name: CallRoutesUpdateResultV2
  property_count: 1
  slug: incident-io-call-routes-update-result-v2
- name: CallSessionsListResultV2
  property_count: 2
  slug: incident-io-call-sessions-list-result-v2
- name: CallTranscriptEntriesListResultV2
  property_count: 2
  slug: incident-io-call-transcript-entries-list-result-v2
- name: CatalogBulkUpdateEntriesPayloadV3
  property_count: 3
  slug: incident-io-catalog-bulk-update-entries-payload-v3
- name: CatalogCreateTypePayloadV2
  property_count: 9
  slug: incident-io-catalog-create-type-payload-v2
- name: CatalogCreateTypePayloadV3
  property_count: 11
  slug: incident-io-catalog-create-type-payload-v3
- name: CatalogListEntriesResultV2
  property_count: 3
  slug: incident-io-catalog-list-entries-result-v2
- name: CatalogListEntriesResultV3
  property_count: 3
  slug: incident-io-catalog-list-entries-result-v3
- name: CatalogListTypesResultV2
  property_count: 1
  slug: incident-io-catalog-list-types-result-v2
- name: CatalogListTypesResultV3
  property_count: 1
  slug: incident-io-catalog-list-types-result-v3
- name: CatalogShowEntryResultV2
  property_count: 2
  slug: incident-io-catalog-show-entry-result-v2
- name: CatalogShowEntryResultV3
  property_count: 2
  slug: incident-io-catalog-show-entry-result-v3
- name: CatalogUpdateEntryResultV2
  property_count: 2
  slug: incident-io-catalog-update-entry-result-v2
- name: CatalogUpdateTypePayloadV2
  property_count: 8
  slug: incident-io-catalog-update-type-payload-v2
- name: CatalogUpdateTypePayloadV3
  property_count: 10
  slug: incident-io-catalog-update-type-payload-v3
- name: CustomFieldOptionsCreatePayloadV1
  property_count: 3
  slug: incident-io-custom-field-options-create-payload-v1
- name: CustomFieldOptionsCreateResultV1
  property_count: 1
  slug: incident-io-custom-field-options-create-result-v1
- name: CustomFieldOptionsListResultV1
  property_count: 2
  slug: incident-io-custom-field-options-list-result-v1
- name: CustomFieldOptionsShowResultV1
  property_count: 1
  slug: incident-io-custom-field-options-show-result-v1
- name: CustomFieldOptionsUpdatePayloadV1
  property_count: 2
  slug: incident-io-custom-field-options-update-payload-v1
- name: CustomFieldOptionsUpdateResultV1
  property_count: 1
  slug: incident-io-custom-field-options-update-result-v1
- name: CustomFieldsCreatePayloadV1
  property_count: 9
  slug: incident-io-custom-fields-create-payload-v1
- name: CustomFieldsCreatePayloadV2
  property_count: 8
  slug: incident-io-custom-fields-create-payload-v2
- name: CustomFieldsCreateResultV1
  property_count: 1
  slug: incident-io-custom-fields-create-result-v1
- name: CustomFieldsCreateResultV2
  property_count: 1
  slug: incident-io-custom-fields-create-result-v2
- name: CustomFieldsListResultV1
  property_count: 1
  slug: incident-io-custom-fields-list-result-v1
- name: CustomFieldsListResultV2
  property_count: 1
  slug: incident-io-custom-fields-list-result-v2
- name: CustomFieldsShowResultV1
  property_count: 1
  slug: incident-io-custom-fields-show-result-v1
- name: CustomFieldsShowResultV2
  property_count: 1
  slug: incident-io-custom-fields-show-result-v2
- name: CustomFieldsUpdatePayloadV1
  property_count: 8
  slug: incident-io-custom-fields-update-payload-v1
- name: CustomFieldsUpdatePayloadV2
  property_count: 6
  slug: incident-io-custom-fields-update-payload-v2
- name: CustomFieldsUpdateResultV1
  property_count: 1
  slug: incident-io-custom-fields-update-result-v1
- name: CustomFieldsUpdateResultV2
  property_count: 1
  slug: incident-io-custom-fields-update-result-v2
- name: EscalationPathTemplatesCreatePayloadV2
  property_count: 7
  slug: incident-io-escalation-path-templates-create-payload-v2
- name: EscalationPathTemplatesCreateResultV2
  property_count: 1
  slug: incident-io-escalation-path-templates-create-result-v2
- name: EscalationPathTemplatesListResultV2
  property_count: 2
  slug: incident-io-escalation-path-templates-list-result-v2
- name: EscalationPathTemplatesShowResultV2
  property_count: 1
  slug: incident-io-escalation-path-templates-show-result-v2
- name: EscalationPathTemplatesUpdatePayloadV2
  property_count: 7
  slug: incident-io-escalation-path-templates-update-payload-v2
- name: EscalationPathTemplatesUpdateResultV2
  property_count: 1
  slug: incident-io-escalation-path-templates-update-result-v2
- name: EscalationsCreatePathPayloadV2
  property_count: 8
  slug: incident-io-escalations-create-path-payload-v2
- name: EscalationsListPathsResultV2
  property_count: 2
  slug: incident-io-escalations-list-paths-result-v2
- name: EscalationsListResultV2
  property_count: 2
  slug: incident-io-escalations-list-result-v2
- name: EscalationsUpdatePathPayloadV2
  property_count: 8
  slug: incident-io-escalations-update-path-payload-v2
- name: FollowUpsConnectExternalIssueResultV2
  property_count: 1
  slug: incident-io-follow-ups-connect-external-issue-result-v2
- name: FollowUpsConnectExternalIssueResultV3
  property_count: 1
  slug: incident-io-follow-ups-connect-external-issue-result-v3
- name: FollowUpsCreateFromLinkResultV3
  property_count: 1
  slug: incident-io-follow-ups-create-from-link-result-v3
- name: FollowUpsCreatePayloadV2
  property_count: 9
  slug: incident-io-follow-ups-create-payload-v2
- name: FollowUpsCreatePayloadV3
  property_count: 9
  slug: incident-io-follow-ups-create-payload-v3
- name: FollowUpsCreateResultV2
  property_count: 1
  slug: incident-io-follow-ups-create-result-v2
- name: FollowUpsCreateResultV3
  property_count: 1
  slug: incident-io-follow-ups-create-result-v3
- name: FollowUpsListResultV2
  property_count: 1
  slug: incident-io-follow-ups-list-result-v2
- name: FollowUpsListResultV3
  property_count: 2
  slug: incident-io-follow-ups-list-result-v3
- name: FollowUpsShowResultV2
  property_count: 1
  slug: incident-io-follow-ups-show-result-v2
- name: FollowUpsUpdatePayloadV2
  property_count: 8
  slug: incident-io-follow-ups-update-payload-v2
- name: FollowUpsUpdatePayloadV3
  property_count: 8
  slug: incident-io-follow-ups-update-payload-v3
- name: IncidentActivityLogEntriesListResultV2
  property_count: 2
  slug: incident-io-incident-activity-log-entries-list-result-v2
- name: IncidentAttachmentsCreatePayloadV1
  property_count: 2
  slug: incident-io-incident-attachments-create-payload-v1
- name: IncidentAttachmentsCreateResultV1
  property_count: 1
  slug: incident-io-incident-attachments-create-result-v1
- name: IncidentAttachmentsListResultV1
  property_count: 1
  slug: incident-io-incident-attachments-list-result-v1
- name: IncidentFormsCreatePayloadV3
  property_count: 4
  slug: incident-io-incident-forms-create-payload-v3
- name: IncidentFormsCreateResultV3
  property_count: 1
  slug: incident-io-incident-forms-create-result-v3
- name: IncidentFormsListResultV3
  property_count: 2
  slug: incident-io-incident-forms-list-result-v3
- name: IncidentFormsShowResultV3
  property_count: 1
  slug: incident-io-incident-forms-show-result-v3
- name: IncidentFormsUpdatePayloadV3
  property_count: 4
  slug: incident-io-incident-forms-update-payload-v3
- name: IncidentFormsUpdateResultV3
  property_count: 1
  slug: incident-io-incident-forms-update-result-v3
- name: IncidentMembershipsCreatePayloadV1
  property_count: 2
  slug: incident-io-incident-memberships-create-payload-v1
- name: IncidentMembershipsCreateResultV1
  property_count: 1
  slug: incident-io-incident-memberships-create-result-v1
- name: IncidentMembershipsRevokePayloadV1
  property_count: 2
  slug: incident-io-incident-memberships-revoke-payload-v1
- name: IncidentParticipantWorkloadsListHoursResultV2
  property_count: 3
  slug: incident-io-incident-participant-workloads-list-hours-result-v2
- name: IncidentParticipantWorkloadsListResultV2
  property_count: 2
  slug: incident-io-incident-participant-workloads-list-result-v2
- name: IncidentParticipantsListResultV2
  property_count: 1
  slug: incident-io-incident-participants-list-result-v2
- name: IncidentRelationshipsListResultV1
  property_count: 2
  slug: incident-io-incident-relationships-list-result-v1
- name: IncidentRolesCreatePayloadV1
  property_count: 5
  slug: incident-io-incident-roles-create-payload-v1
- name: IncidentRolesCreatePayloadV2
  property_count: 4
  slug: incident-io-incident-roles-create-payload-v2
- name: IncidentRolesCreateResultV1
  property_count: 1
  slug: incident-io-incident-roles-create-result-v1
- name: IncidentRolesCreateResultV2
  property_count: 1
  slug: incident-io-incident-roles-create-result-v2
- name: IncidentRolesListResultV1
  property_count: 1
  slug: incident-io-incident-roles-list-result-v1
- name: IncidentRolesListResultV2
  property_count: 1
  slug: incident-io-incident-roles-list-result-v2
- name: IncidentRolesShowResultV1
  property_count: 1
  slug: incident-io-incident-roles-show-result-v1
- name: IncidentRolesShowResultV2
  property_count: 1
  slug: incident-io-incident-roles-show-result-v2
- name: IncidentRolesUpdatePayloadV1
  property_count: 5
  slug: incident-io-incident-roles-update-payload-v1
- name: IncidentRolesUpdatePayloadV2
  property_count: 4
  slug: incident-io-incident-roles-update-payload-v2
- name: IncidentRolesUpdateResultV1
  property_count: 1
  slug: incident-io-incident-roles-update-result-v1
- name: IncidentRolesUpdateResultV2
  property_count: 1
  slug: incident-io-incident-roles-update-result-v2
- name: IncidentStatusesCreatePayloadV1
  property_count: 4
  slug: incident-io-incident-statuses-create-payload-v1
- name: IncidentStatusesCreateResultV1
  property_count: 1
  slug: incident-io-incident-statuses-create-result-v1
- name: IncidentStatusesListResultV1
  property_count: 1
  slug: incident-io-incident-statuses-list-result-v1
- name: IncidentStatusesShowResultV1
  property_count: 1
  slug: incident-io-incident-statuses-show-result-v1
- name: IncidentStatusesUpdatePayloadV1
  property_count: 3
  slug: incident-io-incident-statuses-update-payload-v1
- name: IncidentStatusesUpdateResultV1
  property_count: 1
  slug: incident-io-incident-statuses-update-result-v1
- name: IncidentTeamMembershipsCreatePayloadV1
  property_count: 2
  slug: incident-io-incident-team-memberships-create-payload-v1
- name: IncidentTeamMembershipsCreateResultV1
  property_count: 1
  slug: incident-io-incident-team-memberships-create-result-v1
- name: IncidentTeamMembershipsRevokePayloadV1
  property_count: 2
  slug: incident-io-incident-team-memberships-revoke-payload-v1
- name: IncidentTemplatesCreatePayloadV1
  property_count: 3
  slug: incident-io-incident-templates-create-payload-v1
- name: IncidentTemplatesCreateResultV1
  property_count: 1
  slug: incident-io-incident-templates-create-result-v1
- name: IncidentTemplatesListResultV1
  property_count: 2
  slug: incident-io-incident-templates-list-result-v1
- name: IncidentTemplatesShowResultV1
  property_count: 1
  slug: incident-io-incident-templates-show-result-v1
- name: IncidentTemplatesUpdatePayloadV1
  property_count: 3
  slug: incident-io-incident-templates-update-payload-v1
- name: IncidentTemplatesValidatePayloadV1
  property_count: 3
  slug: incident-io-incident-templates-validate-payload-v1
- name: IncidentTimelineItemsCreatePayloadV2
  property_count: 5
  slug: incident-io-incident-timeline-items-create-payload-v2
- name: IncidentTimelineItemsCreateResultV2
  property_count: 1
  slug: incident-io-incident-timeline-items-create-result-v2
- name: IncidentTimelineItemsListResultV2
  property_count: 2
  slug: incident-io-incident-timeline-items-list-result-v2
- name: IncidentTimelineItemsUpdatePayloadV2
  property_count: 3
  slug: incident-io-incident-timeline-items-update-payload-v2
- name: IncidentTimelineItemsUpdateResultV2
  property_count: 1
  slug: incident-io-incident-timeline-items-update-result-v2
- name: IncidentTimestampsListResultV2
  property_count: 1
  slug: incident-io-incident-timestamps-list-result-v2
- name: IncidentTimestampsShowResultV2
  property_count: 1
  slug: incident-io-incident-timestamps-show-result-v2
- name: IncidentTypesListResultV1
  property_count: 1
  slug: incident-io-incident-types-list-result-v1
- name: IncidentTypesShowResultV1
  property_count: 1
  slug: incident-io-incident-types-show-result-v1
- name: IncidentUpdatesCreatePayloadV2
  property_count: 5
  slug: incident-io-incident-updates-create-payload-v2
- name: IncidentUpdatesCreateResultV2
  property_count: 1
  slug: incident-io-incident-updates-create-result-v2
- name: IncidentUpdatesListResultV2
  property_count: 2
  slug: incident-io-incident-updates-list-result-v2
- name: IncidentsCreatePayloadV1
  property_count: 13
  slug: incident-io-incidents-create-payload-v1
- name: IncidentsCreatePayloadV2
  property_count: 14
  slug: incident-io-incidents-create-payload-v2
- name: IncidentsCreateResultV1
  property_count: 1
  slug: incident-io-incidents-create-result-v1
- name: IncidentsCreateResultV2
  property_count: 1
  slug: incident-io-incidents-create-result-v2
- name: IncidentsEditPayloadV2
  property_count: 2
  slug: incident-io-incidents-edit-payload-v2
- name: IncidentsEditResultV2
  property_count: 1
  slug: incident-io-incidents-edit-result-v2
- name: IncidentsListResultV1
  property_count: 2
  slug: incident-io-incidents-list-result-v1
- name: IncidentsListResultV2
  property_count: 2
  slug: incident-io-incidents-list-result-v2
- name: IncidentsShowResultV1
  property_count: 1
  slug: incident-io-incidents-show-result-v1
- name: IncidentsShowResultV2
  property_count: 1
  slug: incident-io-incidents-show-result-v2
- name: IPAllowlistsShowIPAllowlistResultV1
  property_count: 1
  slug: incident-io-ipallowlists-show-ipallowlist-result-v1
- name: IPAllowlistsUpdateIPAllowlistPayloadV1
  property_count: 3
  slug: incident-io-ipallowlists-update-ipallowlist-payload-v1
- name: IPAllowlistsUpdateIPAllowlistResultV1
  property_count: 1
  slug: incident-io-ipallowlists-update-ipallowlist-result-v1
- name: ListResponse
  property_count: 2
  slug: incident-io-list-response
- name: ListResponse
  property_count: 2
  slug: incident-io-listresponse
- name: MaintenanceWindowsCreatePayloadV1
  property_count: 15
  slug: incident-io-maintenance-windows-create-payload-v1
- name: MaintenanceWindowsCreateResultV1
  property_count: 1
  slug: incident-io-maintenance-windows-create-result-v1
- name: MaintenanceWindowsListResultV1
  property_count: 2
  slug: incident-io-maintenance-windows-list-result-v1
- name: MaintenanceWindowsShowResultV1
  property_count: 1
  slug: incident-io-maintenance-windows-show-result-v1
- name: MaintenanceWindowsUpdatePayloadV1
  property_count: 15
  slug: incident-io-maintenance-windows-update-payload-v1
- name: MaintenanceWindowsUpdateResultV1
  property_count: 1
  slug: incident-io-maintenance-windows-update-result-v1
- name: OnCallNotificationPausesListResultV2
  property_count: 2
  slug: incident-io-on-call-notification-pauses-list-result-v2
- name: OnCallNotificationPausesShowResultV2
  property_count: 1
  slug: incident-io-on-call-notification-pauses-show-result-v2
- name: PayConfigsCreateOneOffRulePayloadV2
  property_count: 4
  slug: incident-io-pay-configs-create-one-off-rule-payload-v2
- name: PayConfigsCreatePayloadV2
  property_count: 7
  slug: incident-io-pay-configs-create-payload-v2
- name: PayConfigsCreateWeeklyRulePayloadV2
  property_count: 4
  slug: incident-io-pay-configs-create-weekly-rule-payload-v2
- name: PayConfigsListResultV2
  property_count: 2
  slug: incident-io-pay-configs-list-result-v2
- name: PayConfigsUpdatePayloadV2
  property_count: 5
  slug: incident-io-pay-configs-update-payload-v2
- name: PayConfigsUpdateWeeklyRulePayloadV2
  property_count: 4
  slug: incident-io-pay-configs-update-weekly-rule-payload-v2
- name: PayReportsCreatePayloadV2
  property_count: 9
  slug: incident-io-pay-reports-create-payload-v2
- name: PayReportsCreateResultV2
  property_count: 1
  slug: incident-io-pay-reports-create-result-v2
- name: PayReportsListResultV2
  property_count: 2
  slug: incident-io-pay-reports-list-result-v2
- name: PayReportsPublishResultV2
  property_count: 1
  slug: incident-io-pay-reports-publish-result-v2
- name: PayReportsShowResultV2
  property_count: 1
  slug: incident-io-pay-reports-show-result-v2
- name: PayReportsUnpublishResultV2
  property_count: 1
  slug: incident-io-pay-reports-unpublish-result-v2
- name: PoliciesCreatePayloadV2
  property_count: 12
  slug: incident-io-policies-create-payload-v2
- name: PoliciesCreateResultV2
  property_count: 1
  slug: incident-io-policies-create-result-v2
- name: PoliciesListResultV2
  property_count: 2
  slug: incident-io-policies-list-result-v2
- name: PoliciesShowResultV2
  property_count: 1
  slug: incident-io-policies-show-result-v2
- name: PoliciesUpdatePayloadV2
  property_count: 12
  slug: incident-io-policies-update-payload-v2
- name: PoliciesUpdateResultV2
  property_count: 1
  slug: incident-io-policies-update-result-v2
- name: PolicyFindingsDismissPayloadV2
  property_count: 1
  slug: incident-io-policy-findings-dismiss-payload-v2
- name: PolicyFindingsDismissResultV2
  property_count: 1
  slug: incident-io-policy-findings-dismiss-result-v2
- name: PolicyFindingsListResultV2
  property_count: 2
  slug: incident-io-policy-findings-list-result-v2
- name: PolicyFindingsRestoreResultV2
  property_count: 1
  slug: incident-io-policy-findings-restore-result-v2
- name: PolicyFindingsShowResultV2
  property_count: 1
  slug: incident-io-policy-findings-show-result-v2
- name: PostmortemDocumentsAttachPayloadV1
  property_count: 3
  slug: incident-io-postmortem-documents-attach-payload-v1
- name: PostmortemDocumentsAttachResultV1
  property_count: 1
  slug: incident-io-postmortem-documents-attach-result-v1
- name: PostmortemDocumentsListResultV1
  property_count: 2
  slug: incident-io-postmortem-documents-list-result-v1
- name: PostmortemDocumentsShowContentResultV1
  property_count: 1
  slug: incident-io-postmortem-documents-show-content-result-v1
- name: PostmortemDocumentsShowResultV1
  property_count: 1
  slug: incident-io-postmortem-documents-show-result-v1
- name: PostmortemDocumentsUpdateStatusResultV1
  property_count: 1
  slug: incident-io-postmortem-documents-update-status-result-v1
- name: Resource
  property_count: 0
  slug: incident-io-resource
- name: ScheduleSyncTargetsCreateResultV2
  property_count: 1
  slug: incident-io-schedule-sync-targets-create-result-v2
- name: ScheduleSyncTargetsListResultV2
  property_count: 2
  slug: incident-io-schedule-sync-targets-list-result-v2
json_structures:
- name: Incident.io Structure
  property_count: 0
  slug: incident-io-structure
jsonld:
- class_count: 120
  name: Incident Io Context
  property_count: 123
  slug: incident-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.incident.io over HTTP.
  name: Incident.io MCP Server
  slug: incident-io
modified: '2026-05-19'
name: Incident.io
nav: Providers
network: true
overview: 'Incident.io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 103 APIs, including Actions API, Alert Attributes API, Alert Routes API, and 100 more. Tagged areas include AIOps, Incident Management, Monitoring, Incident Response, and Root Cause Analysis.


  The Incident.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Incident.io''s developer surface includes CLI, changelog, pricing, getting-started guide, API reference, authentication, documentation, and 47 more developer resources.'
plans:
- name: Incident.io Plans Pricing
  plan_count: 5
  slug: incident-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 3
  name: Incident.io Rate Limits
  slug: incident-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Incident.io — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: incident-io-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Incident.io API Rules
  rule_count: 65
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 16
  slug: incident-io-rules
score:
  band: exemplar
  composite: 66.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 60.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.75
  coverage:
    artifact_dirs: 41
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 45.5
    contract_quality: 83.9
    developer_ergonomics: 50.6
    discoverability: 78.3
    operational_transparency: 57.1
  previous_composite: 66.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 58.7
      total: 104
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
    score: 38.9
screenshot: https://apis.io/screenshots/incident-io/incident-io-2026-06-20T183308.png
security:
- kind: authentication
  name: Incident.io Authentication
  slug: incident-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Incident.io Domain Security
  slug: incident-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Incident.io Vulnerability Disclosure
  slug: incident-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Incident.io Trust Center
  slug: incident-io-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: incident-io-create-and-show-incident
  slug: incident-io-create-and-show-incident
  url: https://artifacts.apis.io/incident-io/skills/incident-io-create-and-show-incident.md
- name: incident-io-resolve-alert
  slug: incident-io-resolve-alert
  url: https://artifacts.apis.io/incident-io/skills/incident-io-resolve-alert.md
slug: incident-io
tags:
- AIOps
- Incident Management
- Monitoring
- Incident Response
- Root Cause Analysis
- Status Pages
- Software Reliability
website: https://incident.io
---
