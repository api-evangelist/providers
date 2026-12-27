---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Coralogix is an observability platform providing log analytics, metrics, tracing, and AI-powered insights.
  name: Coralogix
  slug: coralogix
- baseURL: https://api.eu2.coralogix.com
  baseurl_source: declared
  description: The Dashboards API from Coralogix — 7 operation(s) for dashboards.
  name: Coralogix Dashboards API
  phrasing_intents:
  - id: post_dashboards_dashboards_v1
    intent: Create a dashboard
    question: How do I create a new dashboard with a layout?
  - id: put_dashboards_dashboards_v1
    intent: Replace a dashboard
    question: How do I overwrite an existing dashboard's layout?
  - id: get_dashboards_dashboards_v1_slugs_slug
    intent: Get a dashboard by slug
    question: How do I open a dashboard using its URL slug?
  - id: get_dashboards_dashboards_v1_dashboardId
    intent: Get a dashboard
    question: How do I fetch a dashboard by its ID?
  - id: put_dashboards_dashboards_v1_dashboardId_default
    intent: Make a dashboard the default
    question: How do I set a dashboard as the default one when I log in?
  - id: post_dashboards_dashboards_v1_dashboardId_folder
    intent: Assign a dashboard to a folder
    question: How do I move a dashboard into a folder?
  - id: put_dashboards_pinned_v1_dashboardId
    intent: Add a dashboard to favorites
    question: How do I pin a dashboard to my favorites?
  - id: delete_dashboards_dashboardid_v1_dashboardId
    intent: Delete a dashboard
    question: How do I delete a dashboard?
  phrasing_ops: 8
  slug: coralogix-dashboards-api
- baseURL: https://api.eu2.coralogix.com
  baseurl_source: declared
  description: The Dataprime API from Coralogix — 2 operation(s) for dataprime.
  name: Coralogix Dataprime API
  phrasing_intents:
  - id: post_api_v1_dataprime_background_query_backgroundqueryid
    intent: Cancel a background query
    question: How do I cancel a background query I started in Dataprime?
  - id: post_api_v1_dataprime_dataprimeid
    intent: Run a background query over Dataprime
    question: How do I run a background query over my Dataprime data?
  phrasing_ops: 2
  slug: coralogix-dataprime-api
- baseURL: https://api.eu2.coralogix.com
  baseurl_source: declared
  description: The Mgmt API from Coralogix — 1 operation(s) for mgmt.
  name: Coralogix Mgmt API
  phrasing_intents:
  - id: delete_mgmt_openapi_5
    intent: Delete an action
    question: How do I delete an action by its ID?
  - id: post_mgmt_openapi_5
    intent: Create an action
    question: How do I create a new action in the management API?
  - id: put_mgmt_openapi_5
    intent: Replace all actions with a new set
    question: How do I overwrite every action in the management API?
  phrasing_ops: 3
  slug: coralogix-mgmt-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: View and manage your Actions.
  name: Coralogix Actions Service API
  phrasing_intents:
  - id: ActionsService_ListActions
    intent: List all actions
    question: What actions are configured for my team?
  - id: ActionsService_ReplaceAction
    intent: Replace all actions
    question: How do I overwrite every action with a new set?
  - id: ActionsService_CreateAction
    intent: Create an action
    question: How do I create a new action that opens a URL?
  - id: ActionsService_GetAction
    intent: Get an action
    question: What filter and URL does a specific action have?
  - id: ActionsService_DeleteAction
    intent: Delete an action
    question: How do I delete an action I no longer use?
  - id: ActionsService_AtomicBatchExecuteActions
    intent: Create several actions at once
    question: Can I create multiple actions in a single request?
  - id: ActionsService_OrderActions
    intent: Reorder actions
    question: How do I change the display order of my actions?
  phrasing_ops: 7
  slug: coralogix-actions-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage the catalog of AI applications discovered from spans.
  name: Coralogix AI Applications Service API
  phrasing_intents:
  - id: AiApplicationsService_ListAiApplications
    intent: List AI applications
    question: Which AI applications have been set up for anomaly detection?
  - id: AiApplicationsService_GetAiApplicationById
    intent: Get an AI application
    question: What are the settings of one AI application?
  - id: AiApplicationsService_DeleteAiApplication
    intent: Delete an AI application
    question: How do I remove an AI application I no longer use?
  - id: AiApplicationsService_GetCompanyModelPricing
    intent: Get custom model pricing
    question: What custom prices are set for my company's AI models?
  - id: AiApplicationsService_SetCompanyModelPricing
    intent: Set custom model pricing
    question: How do I change the custom price for a model across my company?
  - id: AiApplicationsService_DeleteCompanyModelPricing
    intent: Delete custom model pricing
    question: How do I reset the company-wide model pricing to the default?
  phrasing_ops: 6
  slug: coralogix-ai-applications-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage AI evaluations and the custom evaluation catalog for AI applications.
  name: Coralogix AI Evaluations Service API
  phrasing_intents:
  - id: AiEvaluationsService_GetCustomEvaluations
    intent: List custom evaluations
    question: Which custom evaluations are defined in my AI evaluation catalog?
  - id: AiEvaluationsService_CreateCustomEvaluation
    intent: Create a custom evaluation
    question: How do I define a new custom evaluation for my AI applications?
  - id: AiEvaluationsService_ListCustomEvaluationsForApplication
    intent: List custom evaluations linked to an app
    question: Which custom evaluations are linked to a specific AI application?
  - id: AiEvaluationsService_DeleteCustomEvaluation
    intent: Delete a custom evaluation
    question: How do I remove a custom evaluation from the catalog?
  - id: AiEvaluationsService_UpdateCustomEvaluation
    intent: Update a custom evaluation
    question: How do I change the instructions or safe definition of an existing custom evaluation?
  - id: AiEvaluationsService_LinkCustomEvaluation
    intent: Link a custom evaluation to an application
    question: How do I associate a custom evaluation with an AI application?
  - id: AiEvaluationsService_UnlinkCustomEvaluationFromApp
    intent: Unlink a custom evaluation from an application
    question: How do I detach a custom evaluation from an AI application?
  - id: AiEvaluationsService_CountAiAppsPerEvalType
    intent: Count AI apps per evaluation type
    question: How many AI applications use each evaluation type?
  phrasing_ops: 13
  slug: coralogix-ai-evaluations-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: View and manage your alerts using alert definitions - data structures that contain the configuration required to create an alert.
  name: Coralogix Alert definitions service API
  phrasing_intents:
  - id: AlertDefsService_ListAlertDefs
    intent: List alert definitions
    question: Which alert definitions exist in my Coralogix team?
  - id: AlertDefsService_ReplaceAlertDef
    intent: Update an alert definition
    question: How do I change the query or settings of an existing alert?
  - id: AlertDefsService_CreateAlertDef
    intent: Create an alert definition
    question: How do I create a new alert definition?
  - id: AlertDefsService_FilterOptionCounts
    intent: Count filter options across alerts
    question: How many alert definitions match each value of a given filter?
  - id: AlertDefsService_BulkCreateAlertDefs
    intent: Create many alert definitions at once
    question: Can I create several alert definitions in one request?
  - id: AlertDefsService_BulkDeleteAlertDefs
    intent: Delete many alert definitions at once
    question: Can I delete several alert definitions in a single request?
  - id: AlertDefsService_DownloadAlerts
    intent: Download alert definitions
    question: Can I download all my alert definitions as a file?
  - id: AlertDefsService_BulkReplaceAlertDefs
    intent: Replace many alert definitions at once
    question: Can I update several alert definitions in one request?
  phrasing_ops: 11
  slug: coralogix-alert-definitions-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Get information regarding your alert events - instances of alerts being triggered.
  name: Coralogix Alert events service API
  phrasing_intents:
  - id: AlertEventService_GetAlertEventsStats
    intent: Get alert event statistics
    question: What are the alert event statistics across my Coralogix account?
  - id: AlertEventService_GetAlertEvent
    intent: Get an alert event by ID
    question: How do I look up a single alert event by its ID?
  phrasing_ops: 2
  slug: coralogix-alert-events-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage your alert scheduler rules.
  name: Coralogix Alert Scheduler Rule service API
  phrasing_intents:
  - id: AlertSchedulerRuleService_GetBulkAlertSchedulerRule
    intent: List alert suppression rules
    question: Which alert suppression rules are currently active?
  - id: AlertSchedulerRuleService_UpdateAlertSchedulerRule
    intent: Update an alert suppression rule
    question: How do I change the schedule of an existing alert suppression rule?
  - id: AlertSchedulerRuleService_CreateAlertSchedulerRule
    intent: Create an alert suppression rule
    question: How do I suppress alerts during a maintenance window?
  - id: AlertSchedulerRuleService_UpdateBulkAlertSchedulerRule
    intent: Replace all alert suppression rules
    question: Can I replace every alert suppression rule in one request?
  - id: AlertSchedulerRuleService_CreateBulkAlertSchedulerRule
    intent: Create many alert suppression rules
    question: Can I create several suppression rules in a single request?
  - id: AlertSchedulerRuleService_GetAlertSchedulerRule
    intent: Get an alert suppression rule
    question: What schedule does a particular suppression rule use?
  - id: AlertSchedulerRuleService_DeleteAlertSchedulerRule
    intent: Delete an alert suppression rule
    question: How do I stop suppressing alerts by removing a suppression rule?
  phrasing_ops: 7
  slug: coralogix-alert-scheduler-rule-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Administrative operations for API Keys management.
  name: Coralogix API Keys Admin Service API
  phrasing_intents:
  - id: ApiKeysAdminService_GetTeamMembersApiKeys
    intent: List team members' API keys
    question: Which API keys do my team members have?
  - id: ApiKeysAdminService_DeleteApiKeys
    intent: Delete API keys
    question: How do I revoke several API keys at once?
  - id: ApiKeysAdminService_UpdateApiKeysStatus
    intent: Activate or deactivate API keys
    question: How do I deactivate an API key that might have leaked?
  phrasing_ops: 3
  slug: coralogix-api-keys-admin-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage your API Keys.
  name: Coralogix API Keys Service API
  phrasing_intents:
  - id: ApiKeysService_CreateApiKey
    intent: Create an API key
    question: How do I generate a new API key for my team?
  - id: ApiKeysService_GetApiKeys
    intent: List all API keys
    question: Which API keys exist for my team?
  - id: ApiKeysService_GetApiKey
    intent: Get an API key
    question: What are the details of a specific API key?
  - id: ApiKeysService_UpdateApiKey
    intent: Update an API key
    question: How do I deactivate an API key without deleting it?
  - id: ApiKeysService_DeleteApiKey
    intent: Delete an API key
    question: How do I permanently delete an API key?
  - id: ApiKeysService_GetSendDataApiKeys
    intent: List send-data API keys
    question: Which send-data API keys does my team have?
  phrasing_ops: 6
  slug: coralogix-api-keys-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage case events, comments, and external thread synchronization.
  name: Coralogix Case Events service API
  phrasing_intents:
  - id: CaseEventsService_CreateComment
    intent: Add a comment to a case
    question: How do I comment on a case in Coralogix?
  - id: CaseEventsService_ListEvents
    intent: List events on a case
    question: What happened on a particular case?
  - id: CaseEventsService_SyncExternalCaseEvents
    intent: Sync external events into a case
    question: How do I bring in comments from Slack into a case?
  - id: CaseEventsService_GetEvent
    intent: Get a case event
    question: How do I read one event from a case?
  - id: CaseEventsService_UpdateComment
    intent: Edit a comment on a case
    question: How do I edit a comment I already posted on a case?
  - id: CaseEventsService_DeleteComment
    intent: Delete a comment from a case
    question: How do I remove a comment from a case?
  phrasing_ops: 6
  slug: coralogix-case-events-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage case settings team configurations.
  name: Coralogix Case Settings service API
  phrasing_intents:
  - id: CaseSettingsService_CreateCaseSettings
    intent: Create a case settings team configuration
    question: How do I set up default case settings for a team?
  - id: CaseSettingsService_GetCaseSettings
    intent: Get a case settings team configuration
    question: What settings does a specific team configuration use?
  - id: CaseSettingsService_DeleteCaseSettings
    intent: Delete a case settings team configuration
    question: How do I remove a team configuration I no longer use?
  - id: CaseSettingsService_UpdateCaseSettings
    intent: Update a case settings team configuration
    question: Can I change the settings of an existing team configuration?
  - id: CaseSettingsService_GetActiveCaseSettings
    intent: Get the active case settings
    question: Which case settings are currently in effect for my org?
  - id: CaseSettingsService_GetSystemDefaultCaseSettings
    intent: Get the platform default case settings
    question: What are the platform-wide default settings for case configurations?
  phrasing_ops: 6
  slug: coralogix-case-settings-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Track notification adjacent data for cases.
  name: Coralogix Cases notification service API
  phrasing_intents:
  - id: CasesNotificationService_ListNotificationDeliveries
    intent: List notification deliveries for cases
    question: Which targets received notifications for a set of cases?
  phrasing_ops: 1
  slug: coralogix-cases-notification-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage cases throughout their lifecycle. Create, view, assign, acknowledge, unacknowledge, resolve, and close cases to streamline investigations and follow-ups.
  name: Coralogix Cases service API
  phrasing_intents:
  - id: CasesService_BulkAcknowledge
    intent: Acknowledge several cases at once
    question: Can I mark a batch of cases as acknowledged in one request?
  - id: CasesService_AcknowledgeCase
    intent: Acknowledge a single case
    question: How do I acknowledge a case so it stops showing as open?
  - id: CasesService_UnacknowledgeCase
    intent: Unacknowledge a case
    question: Can I undo an acknowledgment on a case?
  - id: CasesService_BulkAssign
    intent: Assign several cases to a user
    question: Can I assign a batch of cases to one person?
  - id: CasesService_BulkUnassign
    intent: Unassign several cases
    question: Can I remove the assignee from a batch of cases?
  - id: CasesService_AssignCase
    intent: Assign a case to a user
    question: How do I assign a single case to a teammate?
  - id: CasesService_UnassignCase
    intent: Unassign a case
    question: Can I remove the assignee from one case?
  - id: CasesService_ListCases
    intent: List cases with filters
    question: How do I list cases that match certain filters?
  phrasing_ops: 22
  slug: coralogix-cases-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Retrieve connector schemas for notification center integrations
  name: Coralogix Connector Schema service API
  phrasing_intents:
  - id: ConnectorSchemaService_GetConnectorSchema
    intent: Get a notification connector's schema
    question: What fields does a notification connector need?
  phrasing_ops: 1
  slug: coralogix-connector-schema-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: View and manage your connectors - integration instances for notification destinations
  name: Coralogix Connectors service API
  phrasing_intents:
  - id: ConnectorsService_ListConnectors
    intent: List notification connectors
    question: Which notification connectors are set up for my team?
  - id: ConnectorsService_ReplaceConnector
    intent: Update a notification connector
    question: How do I change the configuration of an existing notification connector?
  - id: ConnectorsService_CreateConnector
    intent: Create a notification connector
    question: How do I add a new email or webhook connector for notifications?
  - id: ConnectorsService_BatchGetConnectors
    intent: Get several notification connectors
    question: Can I fetch multiple notification connectors by ID at once?
  - id: ConnectorsService_BatchGetConnectorSummaries
    intent: Get summaries of several connectors
    question: Can I get summary info for several notification connectors without their full details?
  - id: ConnectorsService_ListConnectorSummaries
    intent: List notification connector summaries
    question: What notification connector summaries exist for my team?
  - id: ConnectorsService_GetConnectorTypeSummaries
    intent: List notification connector types
    question: Which notification connector types are available?
  - id: ConnectorsService_GetConnector
    intent: Get a notification connector
    question: What are the details of one notification connector?
  phrasing_ops: 9
  slug: coralogix-connectors-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Query for contextual data integration information.
  name: Coralogix Contextual data integration service API
  phrasing_intents:
  - id: ContextualDataIntegrationService_GetContextualDataIntegrations
    intent: List contextual data integrations
    question: Which contextual data integrations are set up for my team?
  - id: ContextualDataIntegrationService_UpdateContextualDataIntegration
    intent: Update a contextual data integration
    question: How do I change the settings of an existing contextual data integration?
  - id: ContextualDataIntegrationService_SaveContextualDataIntegration
    intent: Create a contextual data integration
    question: How do I create a new contextual data integration?
  - id: ContextualDataIntegrationService_GetContextualDataIntegrationDefinition
    intent: Get a contextual data integration type definition
    question: What fields does a given contextual data integration type expect?
  - id: ContextualDataIntegrationService_TestContextualDataIntegration
    intent: Test a contextual data integration
    question: How do I test a contextual data integration with sample data?
  - id: ContextualDataIntegrationService_GetContextualDataIntegrationDetails
    intent: Get a contextual data integration
    question: What are the details of a specific contextual data integration?
  - id: ContextualDataIntegrationService_DeleteContextualDataIntegration
    intent: Delete a contextual data integration
    question: How do I delete a contextual data integration?
  phrasing_ops: 7
  slug: coralogix-contextual-data-integration-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage your enrichments.
  name: Coralogix Custom Enrichments Service API
  phrasing_intents:
  - id: CustomEnrichmentService_GetCustomEnrichments
    intent: List custom enrichment rules
    question: Which custom enrichment rules are defined in my Coralogix account?
  - id: CustomEnrichmentService_UpdateCustomEnrichment
    intent: Update a custom enrichment rule
    question: How do I change the description or file of an existing custom enrichment?
  - id: CustomEnrichmentService_CreateCustomEnrichment
    intent: Create a custom enrichment rule
    question: How do I upload a new custom enrichment file?
  - id: CustomEnrichmentService_SearchCustomEnrichmentData
    intent: Search custom enrichment data
    question: Can I search the contents of all custom enrichment data?
  - id: CustomEnrichmentService_GetCustomEnrichment
    intent: Get a custom enrichment rule
    question: What are the details of one custom enrichment rule?
  - id: CustomEnrichmentService_DeleteCustomEnrichment
    intent: Delete a custom enrichment rule
    question: How do I delete a custom enrichment rule?
  phrasing_ops: 6
  slug: coralogix-custom-enrichments-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage your dashboard folders.
  name: Coralogix Dashboard folders service API
  phrasing_intents:
  - id: DashboardFoldersService_ListDashboardFolders
    intent: List dashboard folders
    question: Which folders contain my team's dashboards?
  - id: DashboardFoldersService_ReplaceDashboardFolder
    intent: Replace a dashboard folder
    question: How do I overwrite an existing dashboard folder?
  - id: DashboardFoldersService_CreateDashboardFolder
    intent: Create a dashboard folder
    question: How do I create a new folder for my dashboards?
  - id: DashboardFoldersService_GetDashboardFolder
    intent: Get a dashboard folder
    question: What are the details of one dashboard folder?
  - id: DashboardFoldersService_DeleteDashboardFolder
    intent: Delete a dashboard folder
    question: How do I delete a dashboard folder?
  phrasing_ops: 5
  slug: coralogix-dashboard-folders-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Get information about the Coralogix Dashboard catalog.
  name: Coralogix Dashboard service API
  phrasing_intents:
  - id: DashboardsService_CheckDashboard
    intent: Validate a dashboard definition
    question: Can I check a dashboard definition for errors before saving it?
  - id: DashboardsService_ReplaceDashboard
    intent: Replace a dashboard's definition or access policy
    question: How do I overwrite an existing dashboard's definition?
  - id: DashboardsService_CreateDashboard
    intent: Create a new dashboard
    question: How do I create a new custom dashboard?
  - id: DashboardCatalogService_GetDashboardCatalog
    intent: List dashboards I may access
    question: Which dashboards can I see?
  - id: DashboardsService_GetDashboardBySlug
    intent: Look up a dashboard by URL slug
    question: How do I find a dashboard from its URL slug?
  - id: DashboardsService_GetDashboard
    intent: Get a dashboard by ID
    question: How do I fetch a dashboard's definition by its ID?
  - id: DashboardsService_DeleteDashboard
    intent: Delete a dashboard
    question: How do I delete a dashboard?
  - id: DashboardsService_ReplaceDefaultDashboard
    intent: Set a dashboard as the default
    question: How do I make a dashboard the default one?
  phrasing_ops: 11
  slug: coralogix-dashboard-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Query billable data usage through the public Coralogix API using daily or hourly bucketed aggregations over supported labels.
  name: Coralogix Data Usage Query Service API
  phrasing_intents:
  - id: DataUsageQueryService_GetDataUsageCapabilities
    intent: Get the data usage API's capabilities
    question: Which measurement kinds and units does the data usage API support?
  - id: DataUsageQueryService_DataUsage
    intent: Query daily or hourly data usage
    question: How much billable data did I use each day last month?
  phrasing_ops: 2
  slug: coralogix-data-usage-query-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage your enrichments.
  name: Coralogix Enrichments Service API
  phrasing_intents:
  - id: EnrichmentService_GetEnrichments
    intent: List enrichment rules
    question: What enrichment rules are configured for my team?
  - id: EnrichmentService_AtomicOverwriteEnrichments
    intent: Replace only custom enrichments
    question: Can I replace just the custom enrichments without touching the rest?
  - id: EnrichmentService_AddEnrichments
    intent: Add new enrichment rules
    question: How do I add new enrichment rules to my team?
  - id: EnrichmentService_RemoveEnrichments
    intent: Delete specific enrichment rules
    question: How do I delete a few custom enrichments by ID?
  - id: EnrichmentService_AtomicOverwriteAllEnrichments
    intent: Replace all enrichments at once
    question: Can I replace every enrichment rule in one atomic request?
  - id: EnrichmentService_GetEnrichmentLimit
    intent: Get the enrichment limit
    question: What is the maximum number of enrichment rules allowed?
  - id: EnrichmentService_GetCompanyEnrichmentSettings
    intent: Get company enrichment settings
    question: What enrichment settings are applied to my team?
  phrasing_ops: 7
  slug: coralogix-enrichments-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Query information about registered entities in the notification center
  name: Coralogix Entities service API
  phrasing_intents:
  - id: EntitiesService_ListEntityTypes
    intent: List notification entity types
    question: What entity types can I attach notifications to?
  - id: EntitiesService_ListEntityTypeAttachmentTypes
    intent: List attachment types for an entity type
    question: Which attachment types can I attach to a given entity type?
  - id: EntitiesService_ListEntitySubTypes
    intent: List sub-types of an entity type
    question: What sub-types exist under a given entity type?
  phrasing_ops: 3
  slug: coralogix-entities-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: A service for querying events.
  name: Coralogix Events Service API
  phrasing_intents:
  - id: EventsService_ListAlertEvents
    intent: List alert events for alert versions
    question: Which alert events were fired for a given alert version?
  - id: EventsService_ListEvents
    intent: List alert events matching a filter
    question: How do I list the alert events that match a filter?
  - id: EventsService_ListEventsCount
    intent: Count alert events matching a filter
    question: How many alert events match a given filter?
  - id: EventsService_BatchGetEvent
    intent: Look up several alert events by ID
    question: Can I fetch a batch of alert events by their IDs?
  - id: EventsService_GetEventsStatistics
    intent: Get statistical aggregates for alert events
    question: What are the statistical aggregates for alert events matching a filter?
  - id: EventsService_GetEvent
    intent: Get one alert event by ID
    question: How do I fetch a single alert event by its ID?
  phrasing_ops: 6
  slug: coralogix-events-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage your events2metrics.
  name: Coralogix Events2Metrics Service API
  phrasing_intents:
  - id: Events2MetricService_ListE2M
    intent: List events-to-metrics rules
    question: Which events-to-metrics rules exist in my team?
  - id: Events2MetricService_ReplaceE2M
    intent: Update an events-to-metrics rule
    question: How do I change the query of an existing E2M rule?
  - id: Events2MetricService_CreateE2M
    intent: Create an events-to-metrics rule
    question: How do I turn a logs query into a metric with events-to-metrics?
  - id: Events2MetricService_AtomicBatchExecuteE2M
    intent: Run many E2M rules in one request
    question: Can I execute several events-to-metrics rules in a single atomic request?
  - id: Events2MetricService_GetE2M
    intent: Get an events-to-metrics rule
    question: What query and metric fields does a specific E2M rule use?
  - id: Events2MetricService_DeleteE2M
    intent: Delete an events-to-metrics rule
    question: How do I remove an events-to-metrics rule I no longer need?
  - id: Events2MetricService_ListLabelsCardinality
    intent: Check how many unique values E2M labels have
    question: How many unique values does an E2M label have?
  - id: Events2MetricService_GetLimits
    intent: Get events-to-metrics quotas
    question: What are my team's events-to-metrics limits?
  phrasing_ops: 8
  slug: coralogix-events2metrics-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: A service that enables querying for extension deployment information.
  name: Coralogix Extension deployment service API
  phrasing_intents:
  - id: ExtensionDeploymentService_GetDeployedExtensions
    intent: List deployed extensions
    question: Which extensions are deployed in my Coralogix account?
  - id: ExtensionDeploymentService_DeployExtension
    intent: Deploy an extension
    question: How do I deploy a new extension to Coralogix?
  - id: ExtensionDeploymentService_UpdateExtension
    intent: Update a deployed extension
    question: Can I change the configuration of an extension already deployed?
  - id: ExtensionDeploymentService_UndeployExtension
    intent: Undeploy an extension
    question: How do I remove an extension from Coralogix?
  phrasing_ops: 4
  slug: coralogix-extension-deployment-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: A service that enables querying for extension information.
  name: Coralogix Extension service API
  phrasing_intents:
  - id: ExtensionService_GetAllExtensions
    intent: List integrations extensions
    question: Which integrations extensions are available in my Coralogix account?
  - id: ExtensionService_GetExtension
    intent: Get an extension
    question: What are the details of one extension in the catalog?
  phrasing_ops: 2
  slug: coralogix-extension-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Create, read, update, and archive fleet-manager configuration groups.
  name: Coralogix Fleet Manager Configuration Groups API
  phrasing_intents:
  - id: ConfigurationGroupService_CreateConfigurationGroup
    intent: Create a fleet configuration group
    question: How do I create a fleet configuration group with a family?
  - id: ConfigurationGroupService_GetConfigurationGroup
    intent: Get a fleet configuration group
    question: How do I look up a fleet configuration group by ID?
  - id: ConfigurationGroupService_UpdateConfigurationGroup
    intent: Update a fleet configuration group
    question: How do I change the description or tags on a configuration group?
  - id: ConfigurationGroupService_ArchiveConfigurationGroup
    intent: Archive a fleet configuration group
    question: How do I archive a configuration group?
  phrasing_ops: 4
  slug: coralogix-fleet-manager-configuration-groups-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Create and manage view folders.
  name: Coralogix Folders for views service API
  phrasing_intents:
  - id: ViewsFoldersService_ListViewFolders
    intent: List view folders
    question: What folders are available for organizing my saved views?
  - id: ViewsFoldersService_ReplaceViewFolder
    intent: Replace a view folder
    question: How do I rename an existing view folder?
  - id: ViewsFoldersService_CreateViewFolder
    intent: Create a view folder
    question: How do I create a folder to organize my saved views?
  - id: ViewsFoldersService_GetViewFolder
    intent: Get a view folder
    question: What name and details does a specific view folder have?
  - id: ViewsFoldersService_DeleteViewFolder
    intent: Delete a view folder
    question: How do I delete a view folder I no longer use?
  phrasing_ops: 5
  slug: coralogix-folders-for-views-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: View and manage your global routers - entities that direct notifications to configured destinations based on conditions
  name: Coralogix Global routers service API
  phrasing_intents:
  - id: GlobalRoutersService_ListGlobalRouters
    intent: List notification routers
    question: Which notification routers are configured for my team?
  - id: GlobalRoutersService_ReplaceGlobalRouter
    intent: Update a notification router
    question: How do I overwrite an existing notification router's rules?
  - id: GlobalRoutersService_CreateGlobalRouter
    intent: Create a notification router
    question: How do I create a new notification router?
  - id: GlobalRoutersService_BatchGetGlobalRouters
    intent: Get summaries of several notification routers
    question: Can I get summary info for a batch of notification routers at once?
  - id: GlobalRoutersService_ValidateEntityLabelMatcher
    intent: Validate a notification router matcher
    question: Is my notification router matcher configuration valid?
  - id: GlobalRoutersService_GetGlobalRouter
    intent: Get a notification router
    question: What rules does a specific notification router contain?
  - id: GlobalRoutersService_DeleteGlobalRouter
    intent: Delete a notification router
    question: How do I delete a notification router?
  phrasing_ops: 7
  slug: coralogix-global-routers-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Resolve the team and user behind the presented credentials.
  name: Coralogix Identity Service API
  phrasing_intents:
  - id: IdentityService_WhoAmI
    intent: Identify the team behind my credentials
    question: Which team does my API key belong to?
  phrasing_ops: 1
  slug: coralogix-identity-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Handle all operations related to incident management within Coralogix. Identify, manage, and resolve incidents efficiently through automated workflows and team collaboration.
  name: Coralogix Incidents service API
  phrasing_intents:
  - id: IncidentsService_ListIncidentAggregations
    intent: Aggregate incident data
    question: Can I group incidents by severity or status?
  - id: IncidentsService_ListIncidentEvents
    intent: List incident events
    question: Can I list the events that triggered an incident?
  - id: IncidentsService_ListIncidentEventsTotalCount
    intent: Count incident events
    question: How many incident events match a filter?
  - id: IncidentsService_GetIncidentByEventId
    intent: Get an incident from an event
    question: Can I look up an incident by the alert event that triggered it?
  - id: IncidentsService_AcknowledgeIncidentByEventId
    intent: Acknowledge an incident from an event
    question: Can I acknowledge an incident by the alert event that raised it?
  - id: IncidentsService_ResolveIncidentByEventId
    intent: Resolve an incident from an event
    question: Can I resolve an incident by the alert event that raised it?
  - id: IncidentsService_GetFilterValues
    intent: Get filter values for incidents
    question: What values can I filter incidents by?
  - id: IncidentsService_ListIncidentEventsFilterValues
    intent: Get filter values for incident events
    question: Which values can an incident event be filtered by?
  phrasing_ops: 17
  slug: coralogix-incidents-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: A service that enables querying for integration information.
  name: Coralogix Integration service API
  phrasing_intents:
  - id: IntegrationService_GetIntegrations
    intent: List all integration definitions
    question: Which integration types can I deploy?
  - id: IntegrationService_GetIntegrationDefinition
    intent: Get an integration type's definition
    question: What does the configuration of a particular integration type look like?
  - id: IntegrationService_GetDeployedIntegration
    intent: Get a deployed integration instance
    question: How do I see the deployed configuration of an integration?
  - id: IntegrationService_DeleteIntegration
    intent: Delete a deployed integration
    question: How do I remove a deployed integration?
  - id: IntegrationService_GetRumApplicationVersionData
    intent: Get RUM application version data
    question: What versions of a RUM application are deployed?
  - id: IntegrationService_SyncRumData
    intent: Sync RUM integration data
    question: How do I force a sync of RUM data for my team?
  - id: IntegrationService_GetIntegrationDetails
    intent: Get details of an integration
    question: How do I see the details of a specific integration?
  - id: IntegrationService_ListManagedIntegrationKeys
    intent: List managed integration keys
    question: Which managed integration keys exist for my team?
  phrasing_ops: 13
  slug: coralogix-integration-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: IP access service provides the API for managing company IP access settings.
  name: Coralogix IP access service API
  phrasing_intents:
  - id: IpAccessService_GetCompanyIpAccessSettings
    intent: Get the team's IP access settings
    question: Which IP addresses are allowed to access our team's logs?
  - id: IpAccessService_ReplaceCompanyIpAccessSettings
    intent: Update the team's IP access settings
    question: How do I change the IP addresses allowed to our team's logs?
  - id: IpAccessService_CreateCompanyIpAccessSettings
    intent: Set IP access for the team
    question: How do I restrict team access to my Coralogix account to certain IP ranges?
  - id: IpAccessService_DeleteCompanyIpAccessSettings
    intent: Remove the team's IP access settings
    question: How do I lift all IP access restrictions on the team?
  phrasing_ops: 4
  slug: coralogix-ip-access-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: View and manage your storage targets for metrics.
  name: Coralogix Metrics Data Archive Service API
  phrasing_intents:
  - id: MetricsConfiguratorPublicService_GetTenantConfig
    intent: Get the metrics archive configuration
    question: What storage configuration is my tenant using for metrics archives?
  - id: MetricsConfiguratorPublicService_Update
    intent: Update the metrics archive configuration
    question: How do I change the retention period for archived metrics?
  - id: MetricsConfiguratorPublicService_ConfigureTenant
    intent: Create the metrics archive configuration
    question: How do I set up metrics archiving for my tenant for the first time?
  - id: MetricsConfiguratorPublicService_DisableArchive
    intent: Disable metrics archiving
    question: How do I stop archiving metrics for my tenant?
  - id: MetricsConfiguratorPublicService_EnableArchive
    intent: Enable metrics archiving
    question: How do I turn metrics archiving back on?
  - id: MetricsConfiguratorPublicService_ValidateBucket
    intent: Validate a metrics storage bucket
    question: Can I check that a storage bucket is accessible before archiving metrics?
  phrasing_ops: 6
  slug: coralogix-metrics-data-archive-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Test your notification center configurations including connectors, presets, and templates
  name: Coralogix Notifications testing service API
  slug: coralogix-notifications-testing-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: The Outgoing webhooks service API from Coralogix — 8 operation(s) for outgoing webhooks service.
  name: Coralogix Outgoing webhooks service API
  phrasing_intents:
  - id: OutgoingWebhooksService_ListOutgoingWebhookTypes
    intent: List outgoing webhook types
    question: Which outgoing webhook types can I configure?
  - id: OutgoingWebhooksService_GetOutgoingWebhookTypeDetails
    intent: Get details of a webhook type
    question: What does a particular outgoing webhook type expect in its payload?
  - id: OutgoingWebhooksService_TestOutgoingWebhook
    intent: Test an outgoing webhook configuration
    question: Can I test a webhook configuration before saving it?
  - id: OutgoingWebhooksService_ListAllOutgoingWebhooks
    intent: List all outgoing webhooks
    question: Which outgoing webhooks are configured for my team?
  - id: OutgoingWebhooksService_UpdateOutgoingWebhook
    intent: Update an outgoing webhook
    question: How do I change the URL of an existing outgoing webhook?
  - id: OutgoingWebhooksService_CreateOutgoingWebhook
    intent: Create an outgoing webhook
    question: How do I send logs to a third-party service with a webhook?
  - id: OutgoingWebhooksService_ListOutgoingWebhooks
    intent: List outgoing webhooks grouped by type
    question: Which webhooks of a given type do we have?
  - id: OutgoingWebhooksService_ListOutboundWebhooksSummary
    intent: Summarize outgoing webhooks
    question: What summary do I get for all outgoing webhooks?
  phrasing_ops: 11
  slug: coralogix-outgoing-webhooks-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: View and manage your TCO policies
  name: Coralogix Policies Service API
  phrasing_intents:
  - id: PoliciesService_AtomicOverwriteLogPolicies
    intent: Set log retention policies in one go
    question: How do I set all log retention policies at once?
  - id: PoliciesService_GetCompanyPolicies
    intent: List all data policies
    question: What data retention policies exist for my team?
  - id: PoliciesService_UpdatePolicy
    intent: Update an existing data policy
    question: How do I change the log rules on a policy I already have?
  - id: PoliciesService_CreatePolicy
    intent: Create a data policy
    question: How do I create a new data retention policy?
  - id: PoliciesService_ForecastPolicyUsage
    intent: Forecast how much data a policy would use
    question: How many bytes would a new policy match over a week?
  - id: PoliciesService_ReorderPolicies
    intent: Reorder all data policies
    question: How do I change the order of every data policy?
  - id: PoliciesService_BulkTestLogPolicies
    intent: Test data policies against sample data
    question: How do I test my data policies against sample log data?
  - id: PoliciesService_GetPolicy
    intent: Get a data policy
    question: What are the rules of a specific data policy?
  phrasing_ops: 13
  slug: coralogix-policies-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: View and manage your presets - pre-configured templates for notification content rendering
  name: Coralogix Presets service API
  phrasing_intents:
  - id: PresetsService_BatchGetPresets
    intent: Get several notification presets
    question: Can I fetch a list of notification presets by their IDs?
  - id: PresetsService_DeleteCustomPreset
    intent: Delete a custom notification preset
    question: How do I remove a custom notification preset?
  - id: PresetsService_SetCustomPresetAsDefault
    intent: Make a custom preset the default
    question: Can I set one of my custom presets as the default?
  - id: PresetsService_GetSystemDefaultPresetSummary
    intent: Summarize system default presets
    question: What are the default notification presets for a connector type?
  - id: PresetsService_GetPreset
    intent: Get a notification preset
    question: How do I view the details of one notification preset?
  - id: PresetsService_SetPresetAsDefault
    intent: Set a notification preset as default
    question: How do I make a notification preset the default for my entity?
  - id: PresetsService_CreateCustomPreset
    intent: Create a custom notification preset
    question: How do I create a custom notification preset?
  - id: PresetsService_GetDefaultPresetSummary
    intent: Summarize the default preset
    question: What does the default notification preset look like?
  phrasing_ops: 10
  slug: coralogix-presets-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage quota allocation rules for different entity types.
  name: Coralogix Quota Allocation Rule Set service API
  phrasing_intents:
  - id: QuotaAllocationRuleSetService_GetQuotaAllocationRuleSet
    intent: Get the current quota allocation rules
    question: What quota allocation rules are currently set for my team?
  - id: QuotaAllocationRuleSetService_ReplaceQuotaAllocationRuleSet
    intent: Replace the quota allocation rules
    question: How do I overwrite the team's quota allocation rules?
  - id: QuotaAllocationRuleSetService_CreateQuotaAllocationRuleSet
    intent: Create a new quota allocation rule set
    question: How do I create a new set of quota allocation rules?
  - id: QuotaAllocationRuleSetService_DeleteQuotaAllocationRuleSet
    intent: Delete the quota allocation rules
    question: How do I remove the team's quota allocation rules?
  phrasing_ops: 4
  slug: coralogix-quota-allocation-rule-set-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: A service to manage recording rules.
  name: Coralogix Recording Rules Service API
  phrasing_intents:
  - id: RuleGroupSets_List
    intent: List recording rule groups
    question: Which recording rule groups exist for my team?
  - id: RuleGroupSets_Create
    intent: Create a recording rule group
    question: How do I create a new recording rule group?
  - id: RuleGroupSets_Fetch
    intent: Get a recording rule group
    question: What rules are in a specific recording rule group?
  - id: RuleGroupSets_Update
    intent: Update a recording rule group
    question: How do I change the rules in an existing recording rule group?
  - id: RuleGroupSets_Delete
    intent: Delete a recording rule group
    question: How do I delete a recording rule group?
  phrasing_ops: 5
  slug: coralogix-recording-rules-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: View and manage retentions
  name: Coralogix Retentions Service API
  phrasing_intents:
  - id: RetentionsService_GetRetentions
    intent: List retention tags
    question: Which retention tags are available for my team?
  - id: RetentionsService_UpdateRetentions
    intent: Create or update retention tags
    question: How do I set a retention period on a log tag?
  - id: RetentionsService_ActivateRetentions
    intent: Activate retention tags
    question: How do I turn on retention tags for my logs?
  - id: RetentionsService_GetRetentionsEnabled
    intent: List enabled retention tags
    question: Which retention tags are currently active?
  phrasing_ops: 4
  slug: coralogix-retentions-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Service for managing system and custom roles.
  name: Coralogix Role Management Service API
  phrasing_intents:
  - id: RoleManagementService_ListCustomRoles
    intent: List custom roles
    question: Which custom roles exist in my team?
  - id: RoleManagementService_CreateRole
    intent: Create a custom role
    question: How do I create a custom role with a set of permissions?
  - id: RoleManagementService_GetCustomRole
    intent: Get a custom role
    question: What permissions does a particular custom role have?
  - id: RoleManagementService_UpdateRole
    intent: Update a custom role
    question: Can I rename a custom role or change its permissions?
  - id: RoleManagementService_DeleteRole
    intent: Delete a custom role
    question: How do I delete a custom role I no longer use?
  - id: RoleManagementService_ListSystemRoles
    intent: List built-in system roles
    question: What built-in system roles are available?
  phrasing_ops: 6
  slug: coralogix-role-management-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: A service to manage rule groups.
  name: Coralogix Rule Groups Service API
  phrasing_intents:
  - id: RuleGroupsService_GetCompanyUsageLimits
    intent: Get parsing rule usage limits
    question: How many parsing rules can my team create before hitting the limit?
  - id: RuleGroupsService_GetRuleGroupModelMapping
    intent: Get a parsing rule group's model mapping
    question: What does each log record look like for a parsing rule group?
  - id: RuleGroupsService_ListRuleGroups
    intent: List parsing rule groups
    question: Which parsing rule groups exist for my team?
  - id: RuleGroupsService_CreateRuleGroup
    intent: Create a parsing rule group
    question: How do I group parsing rules together for a team?
  - id: RuleGroupsService_BulkDeleteRuleGroup
    intent: Delete all parsing rule groups
    question: Can I delete every parsing rule group in one call?
  - id: RuleGroupsService_GetRuleGroup
    intent: Get a parsing rule group
    question: What matchers and subgroups does a parsing rule group have?
  - id: RuleGroupsService_UpdateRuleGroup
    intent: Update a parsing rule group
    question: How do I change the matchers on an existing parsing rule group?
  - id: RuleGroupsService_DeleteRuleGroup
    intent: Delete a parsing rule group
    question: How do I delete one parsing rule group?
  phrasing_ops: 8
  slug: coralogix-rule-groups-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage your SAML configuration
  name: Coralogix SAML Configuration Service API
  phrasing_intents:
  - id: SamlConfigurationService_SetActive
    intent: Activate or deactivate SAML for a team
    question: How do I turn SAML on or off for my team?
  - id: SamlConfigurationService_GetConfiguration
    intent: Get the team's SAML configuration
    question: What SAML settings are configured for my team?
  - id: SamlConfigurationService_SetIDPParameters
    intent: Set the identity provider parameters for SAML
    question: How do I configure the SAML identity provider settings?
  - id: SamlConfigurationService_GetSPParameters
    intent: Get the service provider parameters for SAML
    question: What are the SAML service provider settings for my team?
  phrasing_ops: 4
  slug: coralogix-saml-configuration-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: A service to manage scopes
  name: Coralogix Scopes Service API
  phrasing_intents:
  - id: ScopesService_GetTeamScopesByIds
    intent: Get team data access scopes by ID
    question: How do I look up a team data access scope by its ID?
  - id: ScopesService_UpdateScope
    intent: Update a team data access scope
    question: How do I change the filters on an existing team scope?
  - id: ScopesService_CreateScope
    intent: Create a team data access scope
    question: How do I create a new team data access scope?
  - id: ScopesService_GetTeamScopes
    intent: List all team data access scopes
    question: Which data access scopes does my team have?
  - id: ScopesService_DeleteScope
    intent: Delete a team data access scope
    question: How do I delete a team data access scope?
  phrasing_ops: 5
  slug: coralogix-scopes-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: A service for managing Service Level Objectives (SLOs).
  name: Coralogix Slos Service API
  phrasing_intents:
  - id: SlosService_ListSlos
    intent: List SLOs
    question: Which SLOs exist in my team?
  - id: SlosService_ReplaceSlo
    intent: Update an existing SLO
    question: How do I change the target threshold of an SLO I already have?
  - id: SlosService_CreateSlo
    intent: Create an SLO
    question: How do I create a new SLO for a service?
  - id: SlosService_BatchExecuteSlo
    intent: Execute all SLOs at once
    question: Can I trigger compliance evaluation for every SLO in one call?
  - id: SlosService_BatchGetSlos
    intent: Get several SLOs by ID
    question: Can I fetch multiple SLOs by their IDs in one request?
  - id: SlosService_GetSlo
    intent: Get one SLO's details
    question: What are the details of a specific SLO?
  - id: SlosService_DeleteSlo
    intent: Delete an SLO
    question: How do I delete an SLO I no longer use?
  - id: SlosService_GetSloStatus
    intent: Get an SLO's compliance and error budget
    question: What is the current compliance and error budget of an SLO?
  phrasing_ops: 10
  slug: coralogix-slos-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: View and manage your storage targets for logs.
  name: Coralogix Target Service API
  phrasing_intents:
  - id: S3TargetService_GetTarget
    intent: Get the log archive target
    question: Which S3 bucket is my log archive target configured to?
  - id: S3TargetService_SetTarget
    intent: Set the log archive target
    question: How do I archive my logs to an S3 bucket?
  phrasing_ops: 2
  slug: coralogix-target-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage Team Groups.
  name: Coralogix Team Groups Management Service API
  phrasing_intents:
  - id: GroupsMgmtService_GetTeamGroups
    intent: List team groups
    question: Which team groups exist in my Coralogix team?
  - id: GroupsMgmtService_CreateTeamGroup
    intent: Create a team group
    question: How do I create a new team group with a role and scope?
  - id: GroupsMgmtService_GetTeamGroup
    intent: Get a team group by ID
    question: What role and scope does a particular team group have?
  - id: GroupsMgmtService_GetTeamGroupByName
    intent: Get a team group by name
    question: Is there a team group with a given name?
  - id: GroupsMgmtService_UpdateTeamGroup
    intent: Update a team group
    question: How do I change the role assigned to a team group?
  - id: GroupsMgmtService_DeleteTeamGroup
    intent: Delete a team group
    question: How do I delete a team group?
  - id: GroupsMgmtService_GetGroupUsers
    intent: List users in a team group
    question: Who are the members of a team group?
  phrasing_ops: 7
  slug: coralogix-team-groups-management-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Deprecated. Read and manage the teams in an organization and the daily quota assigned to each of them.
  name: Coralogix Teams Service API
  phrasing_intents:
  - id: TeamService_ListTeams
    intent: List teams (deprecated)
    question: Which teams exist in my organization, including the default team?
  - id: TeamService_CreateTeamInOrg
    intent: Create a team (deprecated)
    question: Can I create a new team with a daily quota?
  - id: TeamService_GetTeam
    intent: Get a team (deprecated)
    question: What daily quota does a specific team have?
  - id: TeamService_UpdateTeam
    intent: Update a team (deprecated)
    question: Can I raise a team's daily quota?
  - id: TeamService_DeleteTeam
    intent: Delete a team (deprecated)
    question: What happens to a team's quota when I delete it?
  phrasing_ops: 5
  slug: coralogix-teams-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage team members (users) including creation, updates, search, and status management.
  name: Coralogix Users Management Service API
  phrasing_intents:
  - id: UsersMgmtService_SearchUsers
    intent: Search team members
    question: How do I find a team member by username?
  - id: UsersMgmtService_UpdateUsers
    intent: Update team members
    question: How do I change the roles or details of several team members at once?
  - id: UsersMgmtService_CreateUsers
    intent: Add team members
    question: How do I invite new people to my team?
  - id: UsersMgmtService_GetUser
    intent: Get a team member's details
    question: What are the details of one specific team member?
  - id: UsersMgmtService_UpdateUsersStatuses
    intent: Activate or revoke team members
    question: How do I deactivate a user without deleting them?
  phrasing_ops: 5
  slug: coralogix-users-management-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Create and manage views.
  name: Coralogix Views service API
  phrasing_intents:
  - id: ViewsService_ListViews
    intent: List saved views
    question: Which saved views exist in my company?
  - id: ViewsService_CreateView
    intent: Create a saved view
    question: How do I save a search as a view?
  - id: ViewsService_GetView
    intent: Get a saved view
    question: What filters and time range does a saved view have?
  - id: ViewsService_ReplaceView
    intent: Replace a saved view
    question: How do I change the filters on an existing view?
  - id: ViewsService_DeleteView
    intent: Delete a saved view
    question: How do I delete a saved view?
  phrasing_ops: 5
  slug: coralogix-views-service-api
artifact_total: 129
asyncapis:
- description: AsyncAPI description of Coralogix's publicly documented streaming and event-driven surfaces. This document covers only what Coralogix publishes in https://coralogix.com/docs/ and does not enumerate un
  name: Coralogix Streaming Surfaces
  slug: coralogix-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/coralogix/finops/coralogix-finops.yml
  title: ''
  type: FinOps
  url: finops/coralogix-finops.yml
- group: operate
  href: https://artifacts.apis.io/coralogix/rate-limits/coralogix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coralogix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coralogix/plans/coralogix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coralogix-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coralogix/rules/coralogix-rules.yml
  title: ''
  type: Spectral
  url: rules/coralogix-rules.yml
- group: design
  href: https://artifacts.apis.io/coralogix/rules/coralogix-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/coralogix-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/coralogix/json-ld/coralogix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coralogix-context.jsonld
- group: design
  href: https://artifacts.apis.io/coralogix/vocabulary/coralogix-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coralogix-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/coralogix/asyncapi/coralogix-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/coralogix-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/coralogix/data-model/coralogix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coralogix-data-model.yml
- group: operate
  href: https://artifacts.apis.io/coralogix/changelog/coralogix-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coralogix-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.coralogix.com/
- group: design
  href: https://artifacts.apis.io/coralogix/conformance/coralogix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coralogix-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coralogix/llms/coralogix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coralogix-llms.txt
- group: other
  href: https://artifacts.apis.io/coralogix/a2a/coralogix-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/coralogix-a2a.yml
- group: agent
  href: https://artifacts.apis.io/coralogix/well-known/coralogix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coralogix-well-known.yml
- group: other
  href: https://artifacts.apis.io/coralogix/hosts/coralogix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coralogix-hosts.yml
- group: other
  href: https://artifacts.apis.io/coralogix/vendors/coralogix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coralogix-vendors.yml
- group: build
  href: https://artifacts.apis.io/coralogix/packages/coralogix-packages.yml
  title: ''
  type: SDKs
  url: packages/coralogix-packages.yml
- group: build
  href: https://artifacts.apis.io/coralogix/packages/coralogix-packages.yml
  title: ''
  type: Packages
  url: packages/coralogix-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://coralogix.com/newsroom/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://coralogix.com/developers/
- group: auth
  href: https://artifacts.apis.io/coralogix/security/coralogix-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coralogix-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/coralogix/security/coralogix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coralogix-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coralogix
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coralogix
- group: company
  title: ''
  type: Website
  url: https://coralogix.com
- group: docs
  title: ''
  type: Documentation
  url: https://coralogix.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://coralogix.com/docs/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://coralogix.com/docs/user-guides/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://coralogix.com/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://coralogix.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://signup.coralogix.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coralogix.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coralogix.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://coralogix.com/feed/
- group: commercial
  href: https://artifacts.apis.io/coralogix/terms/coralogix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coralogix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coralogix/privacy/coralogix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coralogix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coralogix/eligibility/coralogix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coralogix-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coralogix/ai-preferences/coralogix-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coralogix-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coralogix/data-license/coralogix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coralogix-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coralogix/cx-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coralogix/cx-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coralogix/coralogix-cursor-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.coralogix.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.coralogix.com/.well-known/skills/index.json
created: '2026-03-27'
description: Coralogix is a comprehensive observability platform that delivers real‑time log analytics, metrics, tracing, and AI‑driven insights. It enables developers, DevOps, and SRE teams to monitor applications, infrastructure, and services across cloud, on‑premise, and hybrid environments. Features include infinite data retention, customizable dashboards, alerting, OpenTelemetry support, and integrations with major cloud providers and third‑party tools, helping organizations ensure performance, reliability, and security at scale.
finops:
- has_sources: true
  method: derived
  name: Coralogix Finops
  primary_unit: gb
  service_category: ''
  slug: coralogix-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coralogix.png
json_schemas:
- name: Access policy action
  property_count: 2
  slug: coralogix-access-policy-action
- name: ActionExecutionRequest
  property_count: 3
  slug: coralogix-action-execution-request
- name: Alert definition properties
  property_count: 30
  slug: coralogix-alert-def-properties
- name: Alert definition to replace
  property_count: 3
  slug: coralogix-alert-def-to-replace
- name: AlertSchedulerRule
  property_count: 10
  slug: coralogix-alert-scheduler-rule
- name: API Key Status Update
  property_count: 2
  slug: coralogix-api-key-status-update
- name: AtomicBatchExecuteActionsResponse
  property_count: 1
  slug: coralogix-atomic-batch-execute-actions-response
- name: Bulk delete alert definitions response
  property_count: 2
  slug: coralogix-bulk-delete-alert-defs-response
- name: Bulk replace alert definitions response
  property_count: 4
  slug: coralogix-bulk-replace-alert-defs-response
- name: Case filters
  property_count: 14
  slug: coralogix-case-filters
- name: Case lifecycle settings
  property_count: 6
  slug: coralogix-case-lifecycle
- name: Get case filter values response
  property_count: 8
  slug: coralogix-cases-v1-get-filter-values-response
- name: Pagination request
  property_count: 3
  slug: coralogix-cases-v1-pagination-request
- name: Comment attachment
  property_count: 3
  slug: coralogix-comment-attachment
- name: Create alert scheduler rule response data structure
  property_count: 1
  slug: coralogix-create-alert-scheduler-rule-response
- name: Key Permissions
  property_count: 2
  slug: coralogix-create-api-key-request-key-permissions
- name: Create Api Key Response
  property_count: 3
  slug: coralogix-create-api-key-response
- name: Create bulk alert scheduler rule response data structure
  property_count: 1
  slug: coralogix-create-bulk-alert-scheduler-rule-response
- name: Create case settings response
  property_count: 1
  slug: coralogix-create-case-settings-response
- name: Create comment event response
  property_count: 1
  slug: coralogix-create-comment-response
- name: CustomEvaluationExample
  property_count: 2
  slug: coralogix-custom-evaluation-example
- name: DeleteAiApplicationResponse
  property_count: 1
  slug: coralogix-delete-ai-application-response
- name: DeleteAiEvaluationResponse
  property_count: 1
  slug: coralogix-delete-ai-evaluation-response
- name: Delete API Keys Response
  property_count: 0
  slug: coralogix-delete-api-keys-response
- name: DeleteCompanyModelPricingResponse
  property_count: 1
  slug: coralogix-delete-company-model-pricing-response
- name: DeleteCustomEvaluationResponse
  property_count: 1
  slug: coralogix-delete-custom-evaluation-response
- name: Download alerts response
  property_count: 2
  slug: coralogix-download-alerts-response
- name: EvaluationConfig
  property_count: 19
  slug: coralogix-evaluation-config
- name: Get active case settings response
  property_count: 1
  slug: coralogix-get-active-case-settings-response
- name: Get alert event response
  property_count: 4
  slug: coralogix-get-alert-event-response
- name: Get alert event statistics response
  property_count: 1
  slug: coralogix-get-alert-event-stats-response
- name: Get Api Keys Response
  property_count: 1
  slug: coralogix-get-api-keys-response
- name: Get bulk alert scheduler rule response data structure
  property_count: 2
  slug: coralogix-get-bulk-alert-scheduler-rule-response
- name: Get case settings response
  property_count: 1
  slug: coralogix-get-case-settings-response
- name: GetCompanyModelPricingResponse
  property_count: 1
  slug: coralogix-get-company-model-pricing-response
- name: GetDashboardsDashboardsV1DashboardidResponse
  property_count: 14
  slug: coralogix-get-dashboards-dashboards-v1-dashboardid-response
- name: GetDashboardsDashboardsV1SlugsSlugResponse
  property_count: 14
  slug: coralogix-get-dashboards-dashboards-v1-slugs-slug-response
- name: Get Api Key Response
  property_count: 1
  slug: coralogix-get-send-data-api-keys-response
- name: Get default case settings response
  property_count: 2
  slug: coralogix-get-system-default-case-settings-response
- name: Get Team Members API Keys Response
  property_count: 1
  slug: coralogix-get-team-members-api-keys-response
- name: Global indicator settings
  property_count: 2
  slug: coralogix-global-indicator-settings
- name: LinkCustomEvaluationResponse
  property_count: 2
  slug: coralogix-link-custom-evaluation-response
- name: ListActionsResponse
  property_count: 1
  slug: coralogix-list-actions-response
- name: ListAiApplicationsResponse
  property_count: 1
  slug: coralogix-list-ai-applications-response
- name: List notification deliveries response
  property_count: 1
  slug: coralogix-list-notification-deliveries-response
- name: ModelPrice
  property_count: 4
  slug: coralogix-model-price
- name: Owner
  property_count: 3
  slug: coralogix-owner
- name: PostApiV1DataprimeBackgroundQueryBackgroundqueryidRequest
  property_count: 1
  slug: coralogix-post-api-v1-dataprime-background-query-backgroundqueryid-request
- name: PostApiV1DataprimeDataprimeidRequest
  property_count: 5
  slug: coralogix-post-api-v1-dataprime-dataprimeid-request
- name: PostDashboardsDashboardsV1Request
  property_count: 14
  slug: coralogix-post-dashboards-dashboards-v1-request
- name: PostDashboardsDashboardsV1Response
  property_count: 14
  slug: coralogix-post-dashboards-dashboards-v1-response
- name: PostMgmtOpenapi5Request
  property_count: 9
  slug: coralogix-post-mgmt-openapi5-request
- name: PutDashboardsDashboardsV1Request
  property_count: 14
  slug: coralogix-put-dashboards-dashboards-v1-request
- name: SetCompanyModelPricingResponse
  property_count: 1
  slug: coralogix-set-company-model-pricing-response
- name: Sync external Case events response
  property_count: 1
  slug: coralogix-sync-external-case-events-response
- name: UnlinkCustomEvaluationFromAppResponse
  property_count: 2
  slug: coralogix-unlink-custom-evaluation-from-app-response
- name: Create alert scheduler rule response data structure
  property_count: 1
  slug: coralogix-update-alert-scheduler-rule-response
- name: Permissions
  property_count: 1
  slug: coralogix-update-api-key-request-permissions
- name: Update API Keys Status Response
  property_count: 0
  slug: coralogix-update-api-keys-status-response
- name: Update bulk alert scheduler rule response data structure
  property_count: 1
  slug: coralogix-update-bulk-alert-scheduler-rule-response
- name: Update comment event response
  property_count: 1
  slug: coralogix-update-comment-response
- name: UrlField
  property_count: 2
  slug: coralogix-url-field
- name: Get event response
  property_count: 1
  slug: coralogix-v1-get-event-response
- name: List events response
  property_count: 1
  slug: coralogix-v1-list-events-response
- name: v2.Action
  property_count: 12
  slug: coralogix-v2-action
- name: v2.SourceType
  property_count: 0
  slug: coralogix-v2-source-type
jsonld:
- class_count: 15
  name: Coralogix Context
  property_count: 29
  slug: coralogix-context
layout: provider
modified: '2026-05-29'
name: Coralogix
nav: Providers
network: true
overview: 'Coralogix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 54 APIs, including Coralogix, Dashboards API, Dataprime API, and 51 more. Tagged areas include AIOps, Observability, Monitoring, Cloud, and DevOps.


  The Coralogix catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Coralogix''s developer surface includes changelog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 38 more developer resources.'
plans:
- name: Coralogix Plans Pricing
  plan_count: 5
  slug: coralogix-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Coralogix Rate Limits
  slug: coralogix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Coralogix — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 6
  slug: coralogix-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Coralogix API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: coralogix-rules
score:
  band: strong
  composite: 63.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 61.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.59
  coverage:
    artifact_dirs: 39
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 35.6
    contract_quality: 76.0
    developer_ergonomics: 57.4
    discoverability: 66.1
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 54
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/coralogix/coralogix-2026-06-20T175022.png
security:
- kind: domain-security
  name: Coralogix Domain Security
  slug: coralogix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Coralogix Trust Center
  slug: coralogix-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR
slug: coralogix
tags:
- AIOps
- Observability
- Monitoring
- Cloud
- DevOps
website: https://coralogix.com
---
