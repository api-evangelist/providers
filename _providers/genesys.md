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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1604
  human_in_the_loop: 43
  name: Genesys Agentic Access
  operation_count: 3324
  slug: genesys-agentic-access
  summary_line: 3324 operations · 1604 acting · 43 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Manage virtual agent assistants.
  name: Genesys Agent Assistants API
  phrasing_intents:
  - id: getAssistantsAgentchecklistsLanguages
    intent: List supported agent checklist languages
    question: Which languages can agent checklists be written in?
  - id: getAssistantsAgentchecklist
    intent: Get an agent checklist
    question: How do I read one agent checklist by its ID?
  - id: putAssistantsAgentchecklist
    intent: Update an agent checklist
    question: How do I change the items in an existing agent checklist?
  - id: deleteAssistantsAgentchecklist
    intent: Delete an agent checklist
    question: How do I delete an agent checklist?
  - id: getAssistantsAgentchecklists
    intent: List agent checklists
    question: What agent checklists exist in my PureCloud org?
  - id: postAssistantsAgentchecklists
    intent: Create an agent checklist
    question: How do I create a new agent checklist?
  - id: getAssistantQueue
    intent: Get one queue an assistant handles
    question: Which queue does a particular assistant agent assist on?
  - id: putAssistantQueue
    intent: Assign an assistant to a queue
    question: How do I make an assistant active on a queue for certain media types?
  phrasing_ops: 23
  slug: genesys-agent-assistants-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Manage agent copilot configuration.
  name: Genesys Agent Copilot API
  phrasing_intents:
  - id: getAssistantCopilot
    intent: Get an assistant's copilot settings
    question: What copilot configuration is set up on this virtual agent?
  - id: putAssistantCopilot
    intent: Update an assistant's copilot settings
    question: How do I turn copilot on for an agent assistant?
  - id: getAssistantsCopilotFeaturesupport
    intent: Check copilot feature support per language
    question: Which languages does copilot support for wrap-up code prediction?
  phrasing_ops: 3
  slug: genesys-agent-copilot-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Agent UI settings and configuration
  name: Genesys Agent UI API
  phrasing_intents:
  - id: getUsersAgentuiAgentsAutoanswerAgentIdSettings
    intent: Get an agent's auto-answer settings
    question: What auto-answer settings are configured for an agent?
  - id: putUsersAgentuiAgentsAutoanswerAgentIdSettings
    intent: Set an agent's auto-answer settings
    question: How do I turn on auto-answer for an agent?
  - id: deleteUsersAgentuiAgentsAutoanswerAgentIdSettings
    intent: Reset an agent's auto-answer settings
    question: How do I reset an agent's auto-answer settings to defaults?
  - id: patchUsersAgentuiAgentsAutoanswerAgentIdSettings
    intent: Update an agent's auto-answer settings
    question: Can I change just one media type's auto-answer setting?
  phrasing_ops: 4
  slug: genesys-agent-ui-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Manage AI Studio configuration
  name: Genesys AI Studio API
  phrasing_intents:
  - id: postConversationsSummariesPreview
    intent: Preview a conversation summary
    question: Can I preview what a conversation summary would look like before saving it?
  - id: getConversationsSummariesSettings
    intent: List conversation summary settings
    question: What conversation summary settings are available?
  - id: postConversationsSummariesSettings
    intent: Create a conversation summary setting
    question: How do I create a summary setting for a specific language?
  - id: getConversationsSummariesSetting
    intent: Get a conversation summary setting
    question: What language and prompt does a given summary setting use?
  - id: putConversationsSummariesSetting
    intent: Update a conversation summary setting
    question: How do I change the prompt on an existing summary setting?
  - id: deleteConversationsSummariesSetting
    intent: Delete a conversation summary setting
    question: How do I delete a conversation summary setting I no longer use?
  - id: getGuide
    intent: Get a guide
    question: What is the current state of a guide?
  - id: patchGuide
    intent: Rename a guide
    question: How do I rename an existing guide?
  phrasing_ops: 21
  slug: genesys-ai-studio-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Rules and alerts
  name: Genesys Alerting API
  phrasing_intents:
  - id: getAlertingAlert
    intent: Get an alert
    question: How do I read one alert's details?
  - id: putAlertingAlert
    intent: Mark an alert as read or unread
    question: How do I mark an alert as unread so it shows up again?
  - id: deleteAlertingAlert
    intent: Delete an alert
    question: How do I clear a single alert?
  - id: patchAlertingAlert
    intent: Mute or snooze an alert
    question: How do I stop an alert from sending notifications for a while?
  - id: patchAlertingAlertsBulk
    intent: Mute or mark several alerts at once
    question: Can I silence a batch of alerts in one call?
  - id: postAlertingAlertsQuery
    intent: List my alerts
    question: Which alerts are currently raised for my rule type?
  - id: deleteAlertingAlertsAll
    intent: Clear all my alerts
    question: How do I clear every alert from my list at once?
  - id: patchAlertingAlertsAll
    intent: Mark all alerts read or unread
    question: How do I mark every alert as read?
  phrasing_ops: 15
  slug: genesys-alerting-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Analytics querying and reporting.
  name: Genesys Analytics API
  phrasing_intents:
  - id: postAnalyticsActionsAggregatesJobs
    intent: Run an async query for action aggregates
    question: How do I run a long-running query for action aggregates without waiting?
  - id: getAnalyticsActionsAggregatesJob
    intent: Check an async action aggregates job
    question: Has my action aggregates job finished?
  - id: deleteAnalyticsActionsAggregatesJob
    intent: Cancel an async action aggregates job
    question: How do I cancel an action aggregates job I started?
  - id: postAnalyticsActionsAggregatesQuery
    intent: Query action aggregates synchronously
    question: Can I get action aggregates back right away instead of as a job?
  - id: getAnalyticsActionsAggregatesJobResults
    intent: Fetch results of an action aggregates job
    question: How do I page through the results of an action aggregates job?
  - id: postAnalyticsAgentcopilotsAggregatesQuery
    intent: Query agent copilot aggregates
    question: How do I see how often agent copilots are used?
  - id: getAnalyticsAgentStatus
    intent: Get an agent's status and active sessions
    question: Is a particular agent online and how many sessions do they have?
  - id: postAnalyticsAgentsStatusCounts
    intent: Count agents by status
    question: How many agents are available, on a call or in a queue?
  phrasing_ops: 148
  slug: genesys-analytics-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Flows, Prompts, IVR schedules, Dependency Tracking
  name: Genesys Architect API
  phrasing_intents:
  - id: getFlowsDatatablesDivisionview
    intent: Get a division view of a flow datatable
    question: How do I read the division view of a flow datatable?
  - id: getFlowsDatatableExportJob
    intent: Check a flow datatable export job
    question: Has my flow datatable export finished?
  - id: postFlowsDatatableExportJobs
    intent: Export all rows from a flow datatable
    question: How do I export every row from a flow datatable?
  - id: postFlowsDatatableImportCsvJobs
    intent: Import rows from a CSV into a flow datatable
    question: How do I import a CSV file into a flow datatable?
  - id: getFlowsDatatableImportJob
    intent: Check a flow datatable import job
    question: Has my flow datatable import finished?
  - id: getFlowsDatatableImportJobs
    intent: List recent flow datatable import jobs
    question: What import jobs have run on my flow datatable recently?
  - id: postFlowsDatatableImportJobs
    intent: Import rows into a flow datatable
    question: How do I import a file of rows into a flow datatable?
  - id: getFlowsDatatable
    intent: Get a flow datatable's schema
    question: How do I read the JSON schema of a flow datatable?
  phrasing_ops: 154
  slug: genesys-architect-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Manage assistant copilot variations.
  name: Genesys Assistant Copilot Variations API
  phrasing_intents:
  - id: getAssistantVariation
    intent: Get one variation of an assistant copilot
    question: How do I read a single variation of an assistant copilot by its ID?
  - id: putAssistantVariation
    intent: Update an assistant copilot variation
    question: How do I change the transcription settings of an existing assistant variation?
  - id: deleteAssistantVariation
    intent: Delete an assistant copilot variation
    question: How do I delete a variation of an assistant copilot?
  - id: getAssistantVariations
    intent: List an assistant copilot's variations
    question: What variations exist for an assistant copilot?
  - id: postAssistantVariations
    intent: Create an assistant copilot variation
    question: How do I add a new variation to an assistant copilot?
  phrasing_ops: 5
  slug: genesys-assistant-copilot-variations-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: The Audit API from Genesys — 7 operation(s) for audit.
  name: Genesys Audit API
  phrasing_intents:
  - id: postAuditsQueryRealtimeRelated
    intent: Get audits related to one audit
    question: How do I see all the audit events triggered by a single action?
  - id: getAuditsQueryTransactionIdResults
    intent: Get audit query results
    question: How do I download the results of an audit query?
  - id: postAuditsQuery
    intent: Run a batch audit query
    question: How do I run a batch audit query over a date range?
  - id: getAuditsQueryTransactionId
    intent: Check an audit query's status
    question: Has my audit query finished yet?
  - id: postAuditsQueryRealtime
    intent: Query recent audits in real time
    question: How do I get the latest audit events for a service?
  - id: getAuditsQueryServicemapping
    intent: List audit services and fields
    question: Which services and fields can I query in the audit database?
  - id: getAuditsQueryRealtimeServicemapping
    intent: List real-time audit services and fields
    question: Which services can I query in real time?
  phrasing_ops: 7
  slug: genesys-audit-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Roles and permissions
  name: Genesys Authorization API
  phrasing_intents:
  - id: getAuthorizationDivisionsHome
    intent: Get the organization's home division
    question: Which division is my organization's home division?
  - id: getAuthorizationDivisionsLimit
    intent: Get the maximum number of divisions allowed
    question: What is the maximum number of divisions my organization can have?
  - id: getAuthorizationDivision
    intent: Get one authorization division
    question: How do I look up a single division by ID?
  - id: putAuthorizationDivision
    intent: Update a division
    question: How do I rename an existing division?
  - id: deleteAuthorizationDivision
    intent: Delete a division
    question: How do I delete a division I no longer use?
  - id: postAuthorizationDivisionRestore
    intent: Recreate a deleted division
    question: How do I bring back a division I deleted by mistake?
  - id: getAuthorizationDivisionsDeleted
    intent: List soft-deleted divisions
    question: Which divisions have been deleted but not permanently removed?
  - id: getAuthorizationDivisionsQuery
    intent: Search divisions by name or ID
    question: How do I find a division by its name?
  phrasing_ops: 59
  slug: genesys-authorization-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Genesys Cloud Background Assistant
  name: Genesys Background Assistant API
  phrasing_intents:
  - id: postScreenrecordingToken
    intent: Sign identifying info for screen recording
    question: How do I get a token to identify a background assistant for screen recording?
  phrasing_ops: 1
  slug: genesys-background-assistant-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: The Billing API from Genesys — 2 operation(s) for billing.
  name: Genesys Billing API
  phrasing_intents:
  - id: getBillingReportsBillableusage
    intent: Report billable license usage for a period
    question: How many licenses and devices were billable in a given month?
  - id: getBillingTrusteebillingoverviewTrustorOrgId
    intent: Get a partner-managed customer's billing overview
    question: What does a partner see when they look up a managed customer's billing?
  phrasing_ops: 2
  slug: genesys-billing-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Business Rules
  name: Genesys Business Rules API
  phrasing_intents:
  - id: getBusinessrulesDecisiontable
    intent: Get a decision table
    question: Can I fetch the full definition of a decision table by its ID?
  - id: deleteBusinessrulesDecisiontable
    intent: Delete a decision table
    question: How do I delete a decision table I no longer use?
  - id: patchBusinessrulesDecisiontable
    intent: Rename or describe a decision table
    question: Can I rename a decision table or change its description?
  - id: postBusinessrulesDecisiontableExecute
    intent: Run a published decision table
    question: How do I execute a published decision table with input data?
  - id: getBusinessrulesDecisiontableVersion
    intent: Get one decision table version
    question: Can I fetch a specific version of a decision table?
  - id: deleteBusinessrulesDecisiontableVersion
    intent: Delete a decision table version
    question: How do I delete an old version of a decision table?
  - id: patchBusinessrulesDecisiontableVersion
    intent: Update rows in a decision table version
    question: Can I edit the rows of a decision table version?
  - id: postBusinessrulesDecisiontableVersionCopy
    intent: Copy a decision table version
    question: How do I make a copy of a decision table version?
  phrasing_ops: 41
  slug: genesys-business-rules-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: The Carrier Services API from Genesys — 1 operation(s) for carrier services.
  name: Genesys Carrier Services API
  phrasing_intents:
  - id: getCarrierservicesIntegrationsEmergencylocationsMe
    intent: Get my emergency location
    question: What emergency location is set for the user I'm logged in as?
  - id: postCarrierservicesIntegrationsEmergencylocationsMe
    intent: Set my emergency location
    question: How do I set my emergency location for a phone number?
  phrasing_ops: 2
  slug: genesys-carrier-services-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Case Management
  name: Genesys Case Management API
  phrasing_intents:
  - id: getCasemanagementCaseAssociation
    intent: Get one association on a case
    question: How do I see a single interaction linked to a case?
  - id: postCasemanagementCasesAssociationsQuery
    intent: Find case associations by conversation
    question: Which cases are linked to a particular conversation?
  - id: getCasemanagementCaseAssociations
    intent: List a case's associations
    question: What interactions are attached to a case?
  - id: postCasemanagementCaseAssociations
    intent: Link a case to a work item or conversation
    question: How do I attach a conversation to an existing case?
  - id: postCasemanagementCaseplansQuery
    intent: Search case management case plans
    question: Can I find the case plans I use to manage cases?
  - id: getCasemanagementCaseplan
    intent: Get a case plan
    question: What are the settings of one case plan?
  - id: deleteCasemanagementCaseplan
    intent: Delete a case plan
    question: How do I delete a case plan?
  - id: patchCasemanagementCaseplan
    intent: Update a case plan
    question: Can I change the default due time on a case plan?
  phrasing_ops: 39
  slug: genesys-case-management-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: The Chat API from Genesys — 22 operation(s) for chat.
  name: Genesys Chat API
  phrasing_intents:
  - id: getChatsSettings
    intent: Get chat settings
    question: How long are chat messages retained in my organization?
  - id: putChatsSettings
    intent: Set chat settings in one update
    question: How do I change the chat message retention period?
  - id: patchChatsSettings
    intent: Change chat settings incrementally
    question: Can I change just the chat message retention period without touching other settings?
  - id: getChatsRoomMessage
    intent: Get messages by ID in a room
    question: How do I fetch specific messages by ID from a chat room?
  - id: getChatsUserMessage
    intent: Get messages by ID in a 1on1
    question: How do I fetch specific messages from a one-on-one chat?
  - id: getChatsMessage
    intent: Get a single chat message
    question: How do I read one chat message by its ID?
  - id: putChatsMessageReactions
    intent: Set reactions on a chat message
    question: How do I add or replace the reactions on a chat message?
  - id: getChatsRoomMessages
    intent: Get a room's chat history
    question: How do I read the chat history of a room?
  phrasing_ops: 34
  slug: genesys-chat-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Schedule and manage coaching appointments
  name: Genesys Coaching API
  phrasing_intents:
  - id: getCoachingAppointmentAnnotation
    intent: Get one annotation on a coaching appointment
    question: Can I read a single note left on a coaching appointment?
  - id: deleteCoachingAppointmentAnnotation
    intent: Delete an annotation on a coaching appointment
    question: How do I remove a note from a coaching appointment?
  - id: patchCoachingAppointmentAnnotation
    intent: Update an annotation on a coaching appointment
    question: Can I edit the text of a note on a coaching appointment?
  - id: getCoachingAppointmentAnnotations
    intent: List annotations on a coaching appointment
    question: What notes have been left on a coaching appointment?
  - id: postCoachingAppointmentAnnotations
    intent: Add an annotation to a coaching appointment
    question: How do I add a note to a coaching appointment?
  - id: getCoachingAppointment
    intent: Get a coaching appointment
    question: What are the details of a coaching appointment?
  - id: deleteCoachingAppointment
    intent: Delete a coaching appointment
    question: How do I cancel a coaching appointment?
  - id: patchCoachingAppointment
    intent: Update a coaching appointment
    question: Can I reschedule a coaching appointment?
  phrasing_ops: 21
  slug: genesys-coaching-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: The Content Management API from Genesys — 20 operation(s) for content management.
  name: Genesys Content Management API
  phrasing_intents:
  - id: getContentmanagementDocumentContent
    intent: Download a document's content
    question: How do I download the actual file behind a document?
  - id: postContentmanagementDocumentContent
    intent: Replace a document's content
    question: How do I overwrite the file inside an existing document?
  - id: getContentmanagementDocument
    intent: Get a document
    question: What are the details of a document, like its name and tags?
  - id: postContentmanagementDocument
    intent: Update a document
    question: How do I rename a document or change its tags?
  - id: deleteContentmanagementDocument
    intent: Delete a document
    question: How do I delete a document from content management?
  - id: getContentmanagementDocuments
    intent: List documents in a workspace
    question: Which documents exist in a workspace?
  - id: postContentmanagementDocuments
    intent: Add a document to a workspace
    question: How do I upload a new document into a workspace?
  - id: getContentmanagementQuery
    intent: Search documents with a phrase
    question: How do I search documents by keyword?
  phrasing_ops: 36
  slug: genesys-content-management-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: The Conversations API from Genesys — 231 operation(s) for conversations.
  name: Genesys Conversations API
  phrasing_intents:
  - id: postAnalyticsConversationsAggregatesQuery
    intent: Run a synchronous conversation aggregate query
    question: How do I get conversation volume and service levels for a date range in one request?
  - id: getAnalyticsConversationDetails
    intent: Get one conversation's details
    question: What happened in a single conversation?
  - id: postAnalyticsConversationsAggregatesJobs
    intent: Start an async conversation aggregate query
    question: How do I run a large conversation aggregate query that may take a while?
  - id: getAnalyticsConversationsAggregatesJob
    intent: Check an async conversation aggregate job
    question: Has my conversation aggregate job finished?
  - id: deleteAnalyticsConversationsAggregatesJob
    intent: Cancel an async conversation aggregate job
    question: How do I cancel a conversation aggregate job I started?
  - id: getAnalyticsConversationsAggregatesJobResults
    intent: Fetch results of an async conversation aggregate job
    question: Where do I get the results of a finished conversation aggregate job?
  - id: postAnalyticsConversationsActivityQuery
    intent: Query conversation activity observations
    question: How do I see activity observations for conversations?
  - id: postAnalyticsConversationsDetailsQuery
    intent: Query conversation details
    question: How do I find conversations that started within a date range?
  phrasing_ops: 338
  slug: genesys-conversations-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Data extensions
  name: Genesys Data Extensions API
  phrasing_intents:
  - id: getDataextensionsCoretype
    intent: Get a core type definition
    question: What fields does a particular core type have?
  - id: getDataextensionsCoretypes
    intent: List core types
    question: Which core types exist for building schemas?
  - id: getDataextensionsLimits
    intent: Get schema limits
    question: What are the limits on schema creation?
  phrasing_ops: 3
  slug: genesys-data-extensions-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Data privacy masking rules
  name: Genesys Data Privacy API
  phrasing_intents:
  - id: getDataprivacyMaskingrule
    intent: Get a data masking rule
    question: What characters does a particular masking rule replace?
  - id: deleteDataprivacyMaskingrule
    intent: Delete a data masking rule
    question: How do I remove a masking rule I no longer use?
  - id: patchDataprivacyMaskingrule
    intent: Update a data masking rule
    question: Can I change the characters a masking rule uses to hide text?
  - id: getDataprivacyMaskingrules
    intent: List data masking rules
    question: Which data masking rules are configured in PureCloud?
  - id: postDataprivacyMaskingrules
    intent: Create a data masking rule
    question: How do I create a new rule that masks sensitive data in messages?
  - id: postDataprivacyMaskingrulesValidate
    intent: Test a masking rule on text
    question: Will a given regex mask the text I expect before I create the rule?
  phrasing_ops: 6
  slug: genesys-data-privacy-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Download file
  name: Genesys Downloads API
  phrasing_intents:
  - id: getDownload
    intent: Get a download link for a file
    question: How do I get a secure link to download a file I uploaded?
  phrasing_ops: 1
  slug: genesys-downloads-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: The Emails API from Genesys — 2 operation(s) for emails.
  name: Genesys Emails API
  phrasing_intents:
  - id: getEmailsSettings
    intent: Get email Contact Center settings
    question: What email routing and threading settings are configured for my Contact Center?
  - id: patchEmailsSettings
    intent: Enable multiple-route destinations for inbound email
    question: Can one inbound email be routed to several destinations at once?
  - id: getEmailsSettingsThreading
    intent: Get email threading settings
    question: How are inbound emails being threaded into conversations?
  - id: deleteEmailsSettingsThreading
    intent: Reset email threading settings to defaults
    question: How do I reset email threading back to the defaults?
  - id: patchEmailsSettingsThreading
    intent: Change email threading settings
    question: Can a new conversation start when an inbound email subject changes?
  phrasing_ops: 5
  slug: genesys-emails-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Employee Engagement
  name: Genesys Employee Engagement API
  phrasing_intents:
  - id: deleteEmployeeengagementCelebration
    intent: Delete a celebration
    question: How do I remove a celebration from the recognition feed?
  - id: patchEmployeeengagementCelebration
    intent: Set a celebration's state
    question: How do I mark a celebration as completed?
  - id: getEmployeeengagementCelebrations
    intent: List celebrations
    question: What celebrations have been posted in employee engagement?
  - id: getEmployeeengagementRecognition
    intent: Get one recognition
    question: How do I look up a single recognition by ID?
  - id: getEmployeeengagementRecognitions
    intent: List sent recognitions
    question: Who has received recognitions from me?
  - id: postEmployeeengagementRecognitions
    intent: Send a recognition
    question: How do I send a recognition to a colleague?
  phrasing_ops: 6
  slug: genesys-employee-engagement-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Events
  name: Genesys Events API
  phrasing_intents:
  - id: postEventsConversations
    intent: Publish a batch of conversation events
    question: How do I send a batch of call transfer and hold events into PureCloud?
  - id: postEventsUsersRoutingstatus
    intent: Publish a batch of agent routing status events
    question: How do I send a batch of agent routing status changes?
  - id: postEventsUsersPresence
    intent: Publish a batch of user presence status events
    question: How do I send a batch of user presence status changes?
  phrasing_ops: 3
  slug: genesys-events-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: External Organizations, contacts, notes and relationships
  name: Genesys External Contacts API
  phrasing_intents:
  - id: postExternalcontactsBulkContactsRemove
    intent: Remove external contacts in bulk
    question: How do I remove several external contacts at once?
  - id: postExternalcontactsBulkContactsAdd
    intent: Add external contacts in bulk
    question: How do I import many external contacts in one request?
  - id: postExternalcontactsBulkContacts
    intent: Fetch external contacts in bulk
    question: How do I look up several external contacts by ID at once?
  - id: postExternalcontactsBulkContactsUpdate
    intent: Update external contacts in bulk
    question: How do I update many external contacts at once?
  - id: postExternalcontactsBulkContactsUnresolved
    intent: Fetch unresolved ancestor contacts
    question: How do I find the ancestor contacts of external contacts that are still unresolved?
  - id: postExternalcontactsBulkContactsDivisionviews
    intent: Fetch external contacts across divisions
    question: How do I see external contacts across multiple divisions?
  - id: postExternalcontactsBulkContactsEnrich
    intent: Enrich external contacts in bulk
    question: How do I enrich several external contacts in one request?
  - id: postExternalcontactsBulkNotesRemove
    intent: Remove notes on external contacts in bulk
    question: How do I remove notes from many external contacts at once?
  phrasing_ops: 145
  slug: genesys-external-contacts-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: The Fax API from Genesys — 5 operation(s) for fax.
  name: Genesys Fax API
  phrasing_intents:
  - id: getFaxSettings
    intent: Get fax settings
    question: What fax settings are configured for my organization?
  - id: putFaxSettings
    intent: Update fax settings
    question: How do I turn on email notifications for faxes?
  - id: getFaxDocumentContent
    intent: Download a fax document
    question: How do I download the content of a fax document?
  - id: getFaxDocument
    intent: Get a fax document
    question: What are the details of a specific fax document?
  - id: putFaxDocument
    intent: Update a fax document
    question: How do I rename a fax document?
  - id: deleteFaxDocument
    intent: Delete a fax document
    question: How do I delete a fax document?
  - id: getFaxDocuments
    intent: List fax documents
    question: Which faxes have been sent or received?
  - id: getFaxSummary
    intent: Get a fax summary
    question: What is the overall fax usage summary?
  phrasing_ops: 8
  slug: genesys-fax-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: IVR Flows
  name: Genesys Flows API
  phrasing_intents:
  - id: postAnalyticsFlowsAggregatesJobs
    intent: Run a flow aggregate query asynchronously
    question: How do I run a flow aggregate query that takes a long time to compute?
  - id: getAnalyticsFlowsAggregatesJob
    intent: Check a flow aggregate query job
    question: Has my long-running flow aggregate query finished?
  - id: deleteAnalyticsFlowsAggregatesJob
    intent: Cancel a flow aggregate query job
    question: How do I cancel a flow aggregate query I started?
  - id: getAnalyticsFlowsAggregatesJobResults
    intent: Get results of a flow aggregate query
    question: Where do I get the results of a finished flow aggregate query?
  - id: postAnalyticsFlowsObservationsQuery
    intent: Query flow observations
    question: How do I see individual flow observations matching a filter?
  - id: postAnalyticsFlowsActivityQuery
    intent: Query flow activity
    question: How do I get flow activity across agents or queues?
  - id: postAnalyticsFlowsAggregatesQuery
    intent: Query flow aggregates synchronously
    question: How do I get flow aggregates back right away?
  phrasing_ops: 7
  slug: genesys-flows-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Gamification, Scorecard, and leaderboard
  name: Genesys Gamification API
  phrasing_intents:
  - id: postGamificationContestsUploadsPrizeimages
    intent: Get a pre-signed URL to upload a gamification prize image
    question: How do I upload a prize image for gamification contests?
  - id: postEmployeeperformanceExternalmetricsData
    intent: Write external metric data for performance tracking
    question: How do I send external metric data for performance tracking?
  - id: getEmployeeperformanceExternalmetricsDefinition
    intent: Get an external metric definition
    question: What unit and precision does a given external metric definition have?
  - id: deleteEmployeeperformanceExternalmetricsDefinition
    intent: Delete an external metric definition
    question: How do I remove an external metric definition?
  - id: patchEmployeeperformanceExternalmetricsDefinition
    intent: Update an external metric definition
    question: How do I change the default objective type of an external metric definition?
  - id: getEmployeeperformanceExternalmetricsDefinitions
    intent: List external metric definitions
    question: Which external metric definitions exist in our organization?
  - id: postEmployeeperformanceExternalmetricsDefinitions
    intent: Create an external metric definition
    question: How do I add a new external metric definition?
  - id: getGamificationStatus
    intent: Check gamification activation status
    question: Is gamification turned on for our organization?
  phrasing_ops: 78
  slug: genesys-gamification-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Working with General Data Protection Regulation (GDPR) requests
  name: Genesys General Data Protection Regulation API
  phrasing_intents:
  - id: getGdprRequest
    intent: Get a GDPR request
    question: How do I look up a single GDPR request by its ID?
  - id: getGdprRequests
    intent: List GDPR requests
    question: Which GDPR requests have been submitted to PureCloud?
  - id: postGdprRequests
    intent: Submit a GDPR request
    question: How do I submit a right-to-erasure GDPR request for a user?
  - id: getGdprSubjects
    intent: Find GDPR subjects by search
    question: Which users match a GDPR subject search by email or phone?
  phrasing_ops: 4
  slug: genesys-general-data-protection-regulation-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: The Geolocation API from Genesys — 2 operation(s) for geolocation.
  name: Genesys Geolocation API
  phrasing_intents:
  - id: getUserGeolocation
    intent: Get a user's geolocation
    question: How do I find out which city and country a user's device is in?
  - id: patchUserGeolocation
    intent: Update a user's geolocation
    question: How do I set a user's primary geolocation client?
  - id: getGeolocationsSettings
    intent: Get geolocation settings
    question: Is geolocation enabled for my organization?
  - id: patchGeolocationsSettings
    intent: Update geolocation settings
    question: How do I turn geolocation on or off for the organization?
  phrasing_ops: 4
  slug: genesys-geolocation-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: The Greetings API from Genesys — 11 operation(s) for greetings.
  name: Genesys Greetings API
  phrasing_intents:
  - id: getGreetingMedia
    intent: Get a playback URI for a greeting
    question: How do I get a media playback link for a greeting?
  - id: getGreetingUsersDownloads
    intent: Download a user's greeting recording
    question: How do I download the recording of a user's greeting?
  - id: getGreetingGroupsDownloads
    intent: Download a group greeting recording
    question: How do I download the recording of a group greeting?
  - id: getGreetingDownloads
    intent: Download an organization greeting recording
    question: How do I download the organization's default greeting recording?
  - id: getGreeting
    intent: Get a greeting
    question: How do I look up one greeting by its ID?
  - id: putGreeting
    intent: Update a greeting
    question: How do I change the audio or type of an existing greeting?
  - id: deleteGreeting
    intent: Delete a greeting
    question: How do I remove a greeting I no longer need?
  - id: getGroupGreetingsDefaults
    intent: Get a group's default greetings
    question: What default greetings does a group use?
  phrasing_ops: 19
  slug: genesys-greetings-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Groups, members
  name: Genesys Groups API
  phrasing_intents:
  - id: getFieldconfig
    intent: Get field configuration for an entity type
    question: What fields are configurable for a given entity type?
  - id: getGroupIndividuals
    intent: List individuals in a group
    question: Who are the individuals directly assigned to a group?
  - id: getGroupMembers
    intent: List all members of a group
    question: Which people are members of a group, including owners and dynamically included users?
  - id: postGroupMembers
    intent: Add members to a group
    question: How do I add several people to a group at once?
  - id: deleteGroupMembers
    intent: Remove members from a group
    question: How do I remove people from a group?
  - id: getGroupProfile
    intent: Get a group's profile (deprecated)
    question: Can I still get a group's profile through the deprecated profile endpoint?
  - id: getProfilesGroups
    intent: List groups by Jabber ID (deprecated)
    question: Can I look up groups by Jabber ID using the deprecated profile listing?
  - id: getGroup
    intent: Get a group
    question: What are the details of a group?
  phrasing_ops: 14
  slug: genesys-groups-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Identity providers
  name: Genesys Identity Provider API
  phrasing_intents:
  - id: getIdentityprovidersAdfs
    intent: Get the ADFS identity provider
    question: What are the settings of my ADFS identity provider?
  - id: putIdentityprovidersAdfs
    intent: Create or update the ADFS identity provider
    question: How do I configure ADFS SSO for my PureCloud org?
  - id: deleteIdentityprovidersAdfs
    intent: Delete the ADFS identity provider
    question: How do I remove ADFS SSO from my org?
  - id: getIdentityprovidersCic
    intent: Get the Customer Interaction Center identity provider
    question: What are the settings of my Customer Interaction Center identity provider?
  - id: putIdentityprovidersCic
    intent: Create or update the CIC identity provider
    question: How do I set up single sign-on through my Customer Interaction Center server?
  - id: deleteIdentityprovidersCic
    intent: Delete the Customer Interaction Center identity provider
    question: How do I remove Customer Interaction Center SSO from my org?
  - id: getIdentityprovidersGsuite
    intent: Get the G Suite identity provider
    question: What are the settings of my G Suite identity provider?
  - id: putIdentityprovidersGsuite
    intent: Create or update the G Suite identity provider
    question: How do I configure G Suite SSO for my PureCloud org?
  phrasing_ops: 38
  slug: genesys-identity-provider-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Accelerated infrastructure configuration via reusable modules
  name: Genesys Infrastructure as Code API
  phrasing_intents:
  - id: getInfrastructureascodeAccelerator
    intent: Get an infrastructure-as-code accelerator
    question: What does a specific infrastructure-as-code accelerator require and what parameters does it take?
  - id: getInfrastructureascodeAccelerators
    intent: List infrastructure-as-code accelerators
    question: Which infrastructure-as-code accelerators can I run?
  - id: getInfrastructureascodeJob
    intent: Check an infrastructure-as-code job
    question: Did my infrastructure-as-code job finish, and what did it return?
  - id: getInfrastructureascodeJobs
    intent: List infrastructure-as-code job history
    question: What infrastructure-as-code jobs have been run on my environment?
  - id: postInfrastructureascodeJobs
    intent: Run an infrastructure-as-code accelerator
    question: How do I apply an infrastructure-as-code accelerator to my environment?
  phrasing_ops: 5
  slug: genesys-infrastructure-as-code-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: The Integrations API from Genesys — 69 operation(s) for integrations.
  name: Genesys Integrations API
  slug: genesys-integrations-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Customer intent
  name: Genesys Intents API
  phrasing_intents:
  - id: getIntentsCategories
    intent: List customer intent categories
    question: What customer intent categories are defined in PureCloud?
  - id: postIntentsCategories
    intent: Create a customer intent category
    question: How do I create a new category for customer intents?
  - id: getIntentsCategory
    intent: Get a customer intent category
    question: What are the details of one intent category?
  - id: deleteIntentsCategory
    intent: Delete a customer intent category
    question: How do I delete an intent category I no longer use?
  - id: patchIntentsCategory
    intent: Rename or redescribe an intent category
    question: Can I rename an existing intent category?
  - id: postIntentsAssignmentsExternalcontactCustomerintentAssignment
    intent: Assign a customer intent to an external contact
    question: How do I assign a customer intent to a specific external contact?
  - id: getIntentsAssignmentsExternalcontact
    intent: List customer intent assignments for an external contact
    question: Which customer intents have been assigned to a given external contact?
  - id: getIntentsCustomerintent
    intent: Get a customer intent
    question: What is the name and description of a specific customer intent?
  phrasing_ops: 16
  slug: genesys-intents-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Predictive Engagement, Customer Journey
  name: Genesys Journey API
  phrasing_intents:
  - id: postAnalyticsJourneysAggregatesQuery
    intent: Run a synchronous journey aggregates query
    question: How do I get journey metrics for a date range in one response?
  - id: postAnalyticsJourneysAggregatesJobs
    intent: Start an asynchronous journey aggregates query
    question: Can I kick off a journey aggregates query that returns later?
  - id: getAnalyticsJourneysAggregatesJob
    intent: Check an async journey aggregates job
    question: Is my journey aggregates job still running?
  - id: deleteAnalyticsJourneysAggregatesJob
    intent: Cancel an async journey aggregates job
    question: Can I cancel a journey aggregates query I started?
  - id: getAnalyticsJourneysAggregatesJobResults
    intent: Fetch results of an async journey aggregates job
    question: Where do I get the results of a journey aggregates job?
  - id: getExternalcontactsContactJourneySegments
    intent: List a contact's journey segments
    question: Which journey segments is a given external contact assigned to?
  - id: postExternalcontactsContactJourneySegments
    intent: Assign or unassign journey segments to a contact
    question: How do I put a contact into a journey segment?
  - id: getExternalcontactsContactJourneySessions
    intent: List a contact's journey sessions
    question: What journey sessions has a contact had?
  phrasing_ops: 92
  slug: genesys-journey-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Knowledge administration and search
  name: Genesys Knowledge API
  phrasing_intents:
  - id: getKnowledgeKnowledgebaseCategories
    intent: List categories in a knowledge base
    question: What categories exist in my knowledge base?
  - id: postKnowledgeKnowledgebaseCategories
    intent: Create a category in a knowledge base
    question: How do I create a new category under an existing category?
  - id: getKnowledgeKnowledgebaseCategory
    intent: Get a knowledge base category
    question: What is the name and parent of a specific category?
  - id: deleteKnowledgeKnowledgebaseCategory
    intent: Delete a knowledge base category
    question: How do I remove a category from a knowledge base?
  - id: patchKnowledgeKnowledgebaseCategory
    intent: Update a knowledge base category
    question: Can I rename an existing category?
  - id: getKnowledgeIntegrationOptions
    intent: Get sync options for a knowledge integration
    question: Which knowledge bases can a knowledge-connect integration sync with?
  - id: getKnowledgeKnowledgebase
    intent: Get a knowledge base
    question: What language and status is a knowledge base in?
  - id: deleteKnowledgeKnowledgebase
    intent: Delete a knowledge base
    question: How do I delete a knowledge base?
  phrasing_ops: 130
  slug: genesys-knowledge-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Language Understanding
  name: Genesys Language Understanding API
  phrasing_intents:
  - id: getLanguageunderstandingDomain
    intent: Look up an NLU domain
    question: How do I see the details of one language understanding domain?
  - id: deleteLanguageunderstandingDomain
    intent: Delete an NLU domain
    question: How do I delete a language understanding domain?
  - id: patchLanguageunderstandingDomain
    intent: Rename or change an NLU domain
    question: How do I rename an existing language understanding domain?
  - id: getLanguageunderstandingDomains
    intent: List all NLU domains
    question: Which language understanding domains exist in my PureCloud org?
  - id: postLanguageunderstandingDomains
    intent: Create an NLU domain
    question: How do I create a new language understanding domain?
  - id: getLanguageunderstandingDomainFeedbackFeedbackId
    intent: Look up one feedback item in an NLU domain
    question: How do I see a single piece of feedback on an NLU domain version?
  - id: deleteLanguageunderstandingDomainFeedbackFeedbackId
    intent: Delete one feedback item from an NLU domain
    question: How do I remove a single feedback item from an NLU domain version?
  - id: getLanguageunderstandingDomainFeedback
    intent: List feedback on an NLU domain version
    question: How do I see all the feedback collected on an NLU domain version?
  phrasing_ops: 40
  slug: genesys-language-understanding-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Available languages
  name: Genesys Languages API
  phrasing_intents:
  - id: getLanguage
    intent: Get a language (deprecated)
    question: Is there a deprecated endpoint for looking up a language by ID?
  - id: deleteLanguage
    intent: Delete a language (deprecated)
    question: Can I delete a language with the deprecated endpoint?
  - id: getLanguages
    intent: List supported languages (deprecated)
    question: What languages are supported, per the deprecated endpoint?
  - id: postLanguages
    intent: Create a language (deprecated)
    question: Can I still create a language through the deprecated endpoint?
  - id: getLanguagesTranslations
    intent: List languages available for translation
    question: Which languages can I translate into?
  - id: getLanguagesTranslationsBuiltin
    intent: Get a language's built-in translation
    question: What does the built-in translation say for a given language?
  - id: getLanguagesTranslationsOrganization
    intent: Get an organization's effective translation for a language
    question: What does the organization's effective translation say for a language?
  - id: getLanguagesTranslationsUser
    intent: Get a user's effective language translation
    question: What language translation does a specific user see?
  phrasing_ops: 8
  slug: genesys-languages-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Manage learning modules
  name: Genesys Learning API
  phrasing_intents:
  - id: postLearningAssessmentsScoring
    intent: Score answers on a learning assessment
    question: How do I score a learner's answers against an assessment form?
  - id: postLearningAssignmentsAggregatesQuery
    intent: Aggregate learning assignment data
    question: What are the completion rates for learning assignments over a date range?
  - id: getLearningAssignment
    intent: Get a learning assignment
    question: What is the due date and state of a learning assignment?
  - id: deleteLearningAssignment
    intent: Delete a learning assignment
    question: How do I remove a learning assignment from a user?
  - id: patchLearningAssignment
    intent: Update a learning assignment
    question: How do I mark a learning assignment as completed?
  - id: getLearningAssignments
    intent: List learning assignments
    question: Which learning assignments are overdue for a user?
  - id: postLearningAssignments
    intent: Assign a learning module to a user
    question: How do I assign a learning module to an agent?
  - id: patchLearningAssignmentReschedule
    intent: Reschedule a learning assignment
    question: How do I move a learning assignment to a new due date?
  phrasing_ops: 37
  slug: genesys-learning-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Per-user platform license assignments
  name: Genesys License API
  phrasing_intents:
  - id: getLicenseDefinition
    intent: Get a license definition
    question: What does a particular license definition include?
  - id: getLicenseDefinitions
    intent: List all license definitions
    question: Which license types are available to my organization?
  - id: postLicenseInfer
    intent: Infer licenses from role IDs
    question: Which licenses would a set of role IDs imply?
  - id: getLicenseToggle
    intent: Check a license toggle (deprecated)
    question: Is a particular feature toggle enabled?
  - id: postLicenseToggle
    intent: Set a license toggle (deprecated)
    question: Can I change a license toggle for a feature?
  - id: postLicenseOrganization
    intent: Batch update license assignments
    question: How do I assign licenses to many users at once?
  - id: getLicenseUser
    intent: Get a user's licenses
    question: What licenses does a specific user hold?
  - id: getLicenseUsers
    intent: List users with their licenses
    question: Which users have which licenses?
  phrasing_ops: 9
  slug: genesys-license-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Physical locations
  name: Genesys Locations API
  phrasing_intents:
  - id: getLocation
    intent: Get a location
    question: What address and emergency number is on file for a location?
  - id: deleteLocation
    intent: Delete a location
    question: How do I remove a location from PureCloud?
  - id: patchLocation
    intent: Update a location
    question: How do I change the emergency number on a location?
  - id: getLocationSublocations
    intent: List a location's sublocations
    question: Which sublocations belong under a given location?
  - id: getLocations
    intent: List all locations
    question: What locations exist in my PureCloud organization?
  - id: postLocations
    intent: Create a location
    question: How do I add a new location to PureCloud?
  - id: getLocationsSearch
    intent: Resume a location search
    question: Can I continue a location search using the q64 token from earlier?
  - id: postLocationsSearch
    intent: Search locations
    question: How do I find locations by name or address?
  phrasing_ops: 8
  slug: genesys-locations-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Browser Log Capture
  name: Genesys Log Capture API
  phrasing_intents:
  - id: getDiagnosticsLogcaptureBrowserEntriesDownloadJob
    intent: Check a browser log download job
    question: Has my browser log download finished?
  - id: postDiagnosticsLogcaptureBrowserEntriesDownloadJobs
    intent: Start a browser log download
    question: How do I download browser log entries for a user over a time range?
  - id: postDiagnosticsLogcaptureBrowserEntriesQuery
    intent: Query browser log entries
    question: Can I search browser log entries for a user?
  - id: getDiagnosticsLogcaptureBrowserUsers
    intent: List users with browser log capture
    question: Which users have browser log capture enabled?
  - id: getDiagnosticsLogcaptureBrowserUser
    intent: Get a user's browser log capture config
    question: Is browser log capture turned on for a user?
  - id: postDiagnosticsLogcaptureBrowserUser
    intent: Enable or extend browser log capture for a user
    question: How do I turn on browser log capture for a user?
  - id: deleteDiagnosticsLogcaptureBrowserUser
    intent: Disable browser log capture for a user
    question: How do I stop browser log capture for a user?
  phrasing_ops: 7
  slug: genesys-log-capture-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Messaging
  name: Genesys Messaging API
  phrasing_intents:
  - id: getMessagingSettings
    intent: List messaging settings
    question: Which messaging settings are configured for my organization?
  - id: postMessagingSettings
    intent: Create a messaging setting
    question: How do I create a new messaging setting for my integrations?
  - id: getMessagingSettingsDefault
    intent: Get the messaging default setting
    question: What messaging settings are used as the default for new integrations?
  - id: putMessagingSettingsDefault
    intent: Set the messaging default setting
    question: How do I change which messaging settings new integrations use by default?
  - id: deleteMessagingSettingsDefault
    intent: Clear the messaging default setting
    question: How do I remove the messaging default so integrations use the global default?
  - id: getMessagingSetting
    intent: Get a messaging setting
    question: How do I view one messaging setting's details?
  - id: deleteMessagingSetting
    intent: Delete a messaging setting
    question: How do I delete a messaging setting I no longer use?
  - id: patchMessagingSetting
    intent: Update a messaging setting
    question: How do I change the content template on an existing messaging setting?
  phrasing_ops: 13
  slug: genesys-messaging-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Devices
  name: Genesys Mobile Devices API
  phrasing_intents:
  - id: getMobiledevice
    intent: Get a mobile device
    question: What type and make is a given mobile device registered for push notifications?
  - id: putMobiledevice
    intent: Update a mobile device
    question: How do I change the notification ID on a mobile device?
  - id: deleteMobiledevice
    intent: Delete a mobile device
    question: How do I remove a mobile device from push notifications?
  - id: getMobiledevices
    intent: List registered mobile devices
    question: Which mobile devices are registered for push notifications?
  - id: postMobiledevices
    intent: Register a mobile device
    question: How do I register a new iPhone for push notifications?
  phrasing_ops: 5
  slug: genesys-mobile-devices-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Channels, subscriptions, topics, mobile push registration
  name: Genesys Notifications API
  phrasing_intents:
  - id: getNotificationsAvailabletopics
    intent: List notification topics
    question: What notification topics can I subscribe to?
  - id: getNotificationsChannels
    intent: List notification channels
    question: Which notification channels exist for my app?
  - id: postNotificationsChannels
    intent: Create a notification channel
    question: How do I create a new channel for receiving notifications?
  - id: headNotificationsChannel
    intent: Check a notification channel exists
    question: Is a given notification channel still valid?
  - id: getNotificationsChannelSubscriptions
    intent: List subscriptions on a channel
    question: Which topics is a notification channel subscribed to?
  - id: postNotificationsChannelSubscriptions
    intent: Add subscriptions to a channel
    question: How do I subscribe a channel to additional topics?
  - id: putNotificationsChannelSubscriptions
    intent: Replace a channel's subscriptions
    question: How do I replace the whole list of topics a channel subscribes to?
  - id: deleteNotificationsChannelSubscriptions
    intent: Remove all subscriptions from a channel
    question: How do I unsubscribe a channel from every topic?
  phrasing_ops: 8
  slug: genesys-notifications-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Access-controlled objects in the platform
  name: Genesys Objects API
  phrasing_intents:
  - id: getAuthorizationDivisionsHome
    intent: Find the home division of the organization
    question: Which division is set as the home division for my organization?
  - id: getAuthorizationDivisionsLimit
    intent: Get the maximum number of divisions allowed
    question: What is the maximum number of divisions my organization can have?
  - id: getAuthorizationDivision
    intent: Get one division
    question: What are the details of a specific division?
  - id: putAuthorizationDivision
    intent: Update a division
    question: How do I rename or redescribe an existing division?
  - id: deleteAuthorizationDivision
    intent: Delete a division
    question: How do I delete a division that is no longer needed?
  - id: postAuthorizationDivisionRestore
    intent: Recreate a deleted division
    question: Can I bring back a division I deleted by mistake?
  - id: getAuthorizationDivisionsDeleted
    intent: List soft-deleted divisions
    question: Which divisions were deleted but not permanently removed?
  - id: getAuthorizationDivisionsQuery
    intent: Search divisions by name or ID
    question: How do I find a division by its name?
  phrasing_ops: 11
  slug: genesys-objects-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Operational events
  name: Genesys Operational Events API
  phrasing_intents:
  - id: getUsageEventsDefinitions
    intent: List operational event definitions
    question: What operational event types can I query?
  - id: getUsageEventsDefinition
    intent: Get one operational event definition
    question: What does a specific operational event definition include?
  - id: postUsageEventsQuery
    intent: Query operational events over a time range
    question: How do I pull operational events for a date range?
  - id: postUsageEventsAggregatesQuery
    intent: Get operational event aggregates over a time range
    question: Can I get aggregated counts of operational events for a period?
  phrasing_ops: 4
  slug: genesys-operational-events-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Organization
  name: Genesys Organization API
  phrasing_intents:
  - id: getOrganizationsEmbeddedintegration
    intent: List domains allowed to embed PureCloud
    question: Which domains are on the allowlist for embedding PureCloud apps?
  - id: putOrganizationsEmbeddedintegration
    intent: Update domains allowed to embed PureCloud
    question: How do I add domains to the PureCloud embed allowlist?
  - id: getOrganizationsIpaddressauthentication
    intent: Get the IP address whitelist
    question: Which IP addresses are on the organization's IP allowlist?
  - id: putOrganizationsIpaddressauthentication
    intent: 'Deprecated: Set IP address whitelist settings'
    question: Can I still update the IP address whitelist using the deprecated endpoint?
  - id: getOrganizationsWhitelist
    intent: Get the domain allowlist (deprecated route)
    question: Is there an older endpoint that still returns the domain allowlist?
  - id: putOrganizationsWhitelist
    intent: 'Deprecated: Set domain whitelist and enable settings'
    question: Can I still enable the whitelist and set domains through the deprecated route?
  - id: getOrganizationsAuthenticationSettings
    intent: Get organization authentication settings
    question: What are the organization's multifactor authentication and password settings?
  - id: patchOrganizationsAuthenticationSettings
    intent: Update organization authentication settings
    question: How do I require multifactor authentication for my organization?
  phrasing_ops: 19
  slug: genesys-organization-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Organization Authorization
  name: Genesys Organization Authorization API
  phrasing_intents:
  - id: postOrgauthorizationTrusteesAudits
    intent: Audit trustee access across organizations
    question: Can I see what Customer Care has done in my organization?
  - id: getOrgauthorizationTrusteesCare
    intent: List organizations with Customer Care trust
    question: Which organizations have a trust with Customer Care?
  - id: postOrgauthorizationTrusteesCare
    intent: Trust Customer Care with full access
    question: How do I give Customer Care full access to my organization?
  - id: getOrgauthorizationTrustorCloneduser
    intent: Get a cloned trustee user
    question: What does a cloned user look like in my organization?
  - id: putOrgauthorizationTrustorCloneduser
    intent: Clone a trustee user into my organization
    question: How do I clone a trustee user into my organization?
  - id: deleteOrgauthorizationTrustorCloneduser
    intent: Delete a cloned trustee user
    question: How do I remove a trustee user's clone from my organization?
  - id: getOrgauthorizationTrustorClonedusers
    intent: List cloned users in a trustor organization
    question: Which users have been cloned from my trustor organization?
  - id: getOrgauthorizationTrusteesDefault
    intent: Get the Customer Care trust
    question: Does my organization already have a Customer Care trust?
  phrasing_ops: 46
  slug: genesys-organization-authorization-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: The Outbound API from Genesys — 102 operation(s) for outbound.
  name: Genesys Outbound API
  phrasing_intents:
  - id: putOutboundCampaignAgent
    intent: Notify an agent's state change in an outbound campaign
    question: How do I tell the dialer an agent moved to a new stage?
  - id: getOutboundAttemptlimit
    intent: Get one outbound attempt limit set
    question: What is the maximum number of calls allowed per contact in an attempt limit set?
  - id: putOutboundAttemptlimit
    intent: Update an outbound attempt limit set
    question: How do I raise the maximum calls per contact in an attempt limit set?
  - id: deleteOutboundAttemptlimit
    intent: Delete an outbound attempt limit set
    question: How do I remove an attempt limit set?
  - id: getOutboundAttemptlimits
    intent: List outbound attempt limit sets
    question: Which attempt limit sets exist for dialer campaigns?
  - id: postOutboundAttemptlimits
    intent: Create an outbound attempt limit set
    question: How do I cap how many times a contact can be called in a campaign?
  - id: getOutboundCallanalysisresponseset
    intent: Get a dialer call analysis response set
    question: What responses does a dialer call analysis set define?
  - id: putOutboundCallanalysisresponseset
    intent: Update a dialer call analysis response set
    question: How do I change the response a dialer gives to a disposition?
  phrasing_ops: 180
  slug: genesys-outbound-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: User and organization presences
  name: Genesys Presence API
  phrasing_intents:
  - id: getUsersPresencesPurecloudBulk
    intent: Get presence for users on the PureCloud source
    question: How do I check the presence status of several users against the PureCloud presence source?
  - id: getUsersPresenceBulk
    intent: Get presence for users on a single source
    question: Can I fetch the presence status of users for one presence source in a single call?
  - id: putUsersPresencesBulk
    intent: Update presence for many users at once
    question: How do I set the presence status of a large number of users in one request?
  - id: getPresencedefinition
    intent: Get a presence definition by ID
    question: What language labels and system presence does a presence definition have?
  - id: putPresencedefinition
    intent: Update a presence definition
    question: How do I change the language labels on a presence definition?
  - id: deletePresencedefinition
    intent: Delete a presence definition
    question: How do I remove a presence definition I no longer use?
  - id: getPresencedefinitions
    intent: List presence definitions
    question: Which presence definitions exist in my organization?
  - id: postPresencedefinitions
    intent: Create a presence definition
    question: How do I add a new presence definition with labels in several languages?
  phrasing_ops: 27
  slug: genesys-presence-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Work items, flows, triggers
  name: Genesys Process Automation API
  phrasing_intents:
  - id: postProcessautomationTriggersTopicTest
    intent: Test a trigger topic against events
    question: How do I test whether my triggers fire on a given topic?
  - id: getProcessautomationScheduledtrigger
    intent: Get one scheduled trigger
    question: What schedule and target does a particular scheduled trigger have?
  - id: putProcessautomationScheduledtrigger
    intent: Update a scheduled trigger
    question: How do I change the schedule of a scheduled trigger?
  - id: deleteProcessautomationScheduledtrigger
    intent: Delete a scheduled trigger
    question: How do I remove a scheduled trigger I no longer need?
  - id: getProcessautomationScheduledtriggers
    intent: List scheduled triggers
    question: Which scheduled triggers are currently enabled?
  - id: postProcessautomationScheduledtriggers
    intent: Create a scheduled trigger
    question: How do I schedule a flow to run on a recurring basis?
  - id: getProcessautomationTriggersTopics
    intent: List trigger topics
    question: Which topics can I write triggers against?
  - id: getProcessautomationTrigger
    intent: Get one process automation trigger
    question: Can I look up how one of my process automation triggers is configured?
  phrasing_ops: 13
  slug: genesys-process-automation-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Evaluations, calibrations
  name: Genesys Quality API
  phrasing_intents:
  - id: postAnalyticsEvaluationsAggregatesQuery
    intent: Run a synchronous query for evaluation aggregates
    question: How do I get evaluation scores aggregated over a time range in one call?
  - id: postAnalyticsEvaluationsAggregatesJobs
    intent: Run an asynchronous query for evaluation aggregates
    question: Can I kick off a long-running evaluation aggregates query and check it later?
  - id: getAnalyticsEvaluationsAggregatesJob
    intent: Check an evaluation aggregates query job
    question: Has my evaluation aggregates query finished yet?
  - id: deleteAnalyticsEvaluationsAggregatesJob
    intent: Cancel an evaluation aggregates query job
    question: Can I cancel an evaluation aggregates query that's still running?
  - id: getAnalyticsEvaluationsAggregatesJobResults
    intent: Fetch results of an evaluation aggregates query
    question: Where do I get the evaluation aggregates results once the job completes?
  - id: postAnalyticsSurveysAggregatesQuery
    intent: Run a synchronous query for survey aggregates
    question: How do I get survey scores aggregated over a time range in one call?
  - id: postAnalyticsSurveysAggregatesJobs
    intent: Run an asynchronous query for survey aggregates
    question: Can I kick off a long-running survey aggregates query and check it later?
  - id: getAnalyticsSurveysAggregatesJob
    intent: Check a survey aggregates query job
    question: Has my survey aggregates query finished yet?
  phrasing_ops: 76
  slug: genesys-quality-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Recordings, policies, annotations, orphans
  name: Genesys Recording API
  phrasing_intents:
  - id: getRecordingCrossplatformMediaretentionpolicies
    intent: List cross-platform media retention policies
    question: Which cross-platform media retention policies are enabled?
  - id: postRecordingCrossplatformMediaretentionpolicies
    intent: Create a cross-platform media retention policy
    question: How do I create a retention policy that deletes recordings after a set number of days?
  - id: deleteRecordingCrossplatformMediaretentionpolicies
    intent: Delete cross-platform media retention policies
    question: Can I delete several cross-platform retention policies at once?
  - id: getRecordingCrossplatformMediaretentionpolicy
    intent: Get a cross-platform media retention policy
    question: What conditions and actions does a particular cross-platform retention policy have?
  - id: putRecordingCrossplatformMediaretentionpolicy
    intent: Replace a cross-platform media retention policy
    question: How do I fully replace a cross-platform retention policy with new conditions and actions?
  - id: deleteRecordingCrossplatformMediaretentionpolicy
    intent: Delete a cross-platform media retention policy
    question: Can I delete one cross-platform retention policy?
  - id: patchRecordingCrossplatformMediaretentionpolicy
    intent: Enable or disable a cross-platform policy
    question: Can I turn a cross-platform retention policy on or off without replacing it?
  - id: getRecordingMediaretentionpolicies
    intent: List media retention policies
    question: Which media retention policies are enabled?
  phrasing_ops: 57
  slug: genesys-recording-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Responses, library, Response Assets, query
  name: Genesys Response Management API
  phrasing_intents:
  - id: postResponsemanagementLibrariesBulk
    intent: Get several response libraries at once
    question: How do I fetch a batch of response libraries by their IDs?
  - id: postResponsemanagementLibrariesQuery
    intent: Search response libraries
    question: How do I find response libraries that match certain criteria?
  - id: getResponsemanagementLibraries
    intent: List response management libraries
    question: Which response libraries exist in my response management?
  - id: postResponsemanagementLibraries
    intent: Create a response library
    question: How do I create a library to store reusable message templates?
  - id: getResponsemanagementLibrary
    intent: Get a response library
    question: What are the details of one response library?
  - id: putResponsemanagementLibrary
    intent: Rename a response library
    question: How do I rename an existing response library?
  - id: deleteResponsemanagementLibrary
    intent: Delete a response library
    question: How do I delete a response library and everything in it?
  - id: postResponsemanagementResponsesQuery
    intent: Search response management responses
    question: How do I search response management responses by text?
  phrasing_ops: 20
  slug: genesys-response-management-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Queues, wrapup codes, skills, email & sms config, predictive routing
  name: Genesys Routing API
  phrasing_intents:
  - id: postAnalyticsQueuesObservationsQuery
    intent: Query queue observations
    question: How do I get queue wait time and occupancy observations for a filter?
  - id: postAnalyticsRoutingActivityQuery
    intent: Query user activity observations
    question: How do I see how many conversations each agent handled?
  - id: getRoutingQueueEstimatedwaittime
    intent: Get a queue's estimated wait time
    question: How long will a caller wait in a queue before an agent?
  - id: getRoutingQueueMediatypeEstimatedwaittime
    intent: Get wait time for a media type in a queue
    question: How long does a chat wait in a queue before an agent?
  - id: getRoutingAvailablemediatypes
    intent: List media types available for routing
    question: Which media types can I route to?
  - id: getRoutingLanguage
    intent: Get a routing language
    question: How do I look up one routing language by ID?
  - id: deleteRoutingLanguage
    intent: Delete a routing language
    question: How do I remove a language from routing?
  - id: getRoutingLanguages
    intent: List routing languages
    question: Which languages are supported for routing?
  phrasing_ops: 175
  slug: genesys-routing-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: System for Cross-domain Identity Management
  name: Genesys SCIM API
  phrasing_intents:
  - id: getScimResourcetype
    intent: Get one SCIM resource type
    question: What attributes does a given SCIM resource type have?
  - id: getScimResourcetypes
    intent: List SCIM resource types
    question: Which resource types can I provision users, groups and other objects into?
  - id: getScimSchema
    intent: Get one SCIM schema
    question: What attributes does a particular SCIM schema define?
  - id: getScimSchemas
    intent: List SCIM schemas
    question: Which schemas define the attributes of SCIM users and groups?
  - id: getScimGroups
    intent: List SCIM groups
    question: What groups exist in my SCIM directory?
  - id: getScimGroup
    intent: Get a SCIM group
    question: How do I look up one SCIM group by ID?
  - id: putScimGroup
    intent: Replace a SCIM group
    question: How do I overwrite a SCIM group's members in one call?
  - id: patchScimGroup
    intent: Modify a SCIM group
    question: Can I add or remove one member from a SCIM group without resending the whole group?
  phrasing_ops: 30
  slug: genesys-scim-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Real-time screen monitoring
  name: Genesys Screen Monitoring API
  phrasing_intents:
  - id: getConversationParticipantScreenmonitorsSession
    intent: Get a conversation-level screen monitoring session
    question: How do I look up a screen monitoring session on a conversation participant?
  - id: deleteConversationParticipantScreenmonitorsSession
    intent: Stop a conversation-level screen monitoring session
    question: How do I stop screen monitoring on a conversation participant?
  - id: postConversationParticipantScreenmonitorsSessions
    intent: Start a conversation-level screen monitoring session
    question: How do I start screen monitoring on a conversation participant?
  - id: getScreenmonitorsUserSessions
    intent: List a user's screen monitoring sessions
    question: Which screen monitoring sessions has a user had?
  - id: getScreenmonitorsSessionsDetails
    intent: List all screen monitoring sessions in the org
    question: What screen monitoring sessions are running across the organization?
  - id: postScreenmonitorsSessionsUsersDetails
    intent: Get screen session details for several users
    question: Can I get screen monitor session details for a list of users?
  - id: getScreenmonitorsSettings
    intent: Get the organization's screen monitor settings
    question: What screen monitoring settings are enabled for the organization?
  - id: putScreenmonitorsSettings
    intent: Update the organization's screen monitor settings
    question: How do I change how many simultaneous screen sessions agents can have?
  phrasing_ops: 11
  slug: genesys-screen-monitoring-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Agent-facing scripts for interactions
  name: Genesys Scripts API
  phrasing_intents:
  - id: postScriptExport
    intent: Export a script as a download
    question: How do I download a script as a file for backup?
  - id: getScriptsUploadStatus
    intent: Check an imported script's upload status
    question: Has my imported script finished uploading?
  - id: getScriptPage
    intent: Get one page of a script
    question: What does a single page of a script contain?
  - id: getScriptPages
    intent: List the pages of a script
    question: Which pages make up a script?
  - id: getScriptsPublishedScriptIdPage
    intent: Get one published script page
    question: How do I read a single page of a published script?
  - id: getScriptsPublishedScriptIdPages
    intent: List the published pages of a script
    question: Which pages are in the published version of a script?
  - id: getScriptsPublishedScriptId
    intent: Get the published script
    question: What is the published version of a script?
  - id: getScriptsPublishedDivisionviews
    intent: List published scripts across divisions
    question: Which published scripts exist across my divisions?
  phrasing_ops: 15
  slug: genesys-scripts-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Search aggregate, users, groups
  name: Genesys Search API
  phrasing_intents:
  - id: postConversationsParticipantsAttributesSearch
    intent: Search conversations by participant attributes
    question: Can I search conversations for a specific participant's attributes?
  - id: postConversationsCustomattributesSearch
    intent: Search conversation custom attributes
    question: How do I look through conversation custom attributes across all my conversations?
  - id: getGroupsSearch
    intent: Continue a groups search with a q64 cursor
    question: How do I fetch the next page of groups after a search?
  - id: postGroupsSearch
    intent: Search groups
    question: How do I find groups by name or other attributes?
  - id: getLocationsSearch
    intent: Continue a locations search with a q64 cursor
    question: How do I get the next page of locations after a search?
  - id: postLocationsSearch
    intent: Search locations
    question: How do I find locations by name or other attributes?
  - id: getDocumentationSearch
    intent: Continue a documentation search with a q64 cursor
    question: How do I fetch the next page of documentation results?
  - id: postDocumentationSearch
    intent: Search documentation
    question: How do I search the product documentation?
  phrasing_ops: 23
  slug: genesys-search-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Persist settings
  name: Genesys Settings API
  phrasing_intents:
  - id: getUsersAgentuiAgentsAutoanswerAgentIdSettings
    intent: Get an agent's auto-answer settings
    question: What auto-answer settings are configured for a specific agent?
  - id: putUsersAgentuiAgentsAutoanswerAgentIdSettings
    intent: Set an agent's auto-answer settings
    question: How do I turn on auto-answer for an agent?
  - id: deleteUsersAgentuiAgentsAutoanswerAgentIdSettings
    intent: Reset an agent's auto-answer settings
    question: Can I reset an agent's auto-answer settings to defaults?
  - id: patchUsersAgentuiAgentsAutoanswerAgentIdSettings
    intent: Update an agent's auto-answer settings
    question: Can I change just one media type on an agent's auto-answer?
  - id: getEmailsSettings
    intent: Get email Contact Center settings
    question: What email settings are configured for the Contact Center?
  - id: patchEmailsSettings
    intent: Enable multiple-route email routing
    question: Can an inbound email that hits several routes create a conversation per route?
  - id: getEmailsSettingsThreading
    intent: Get email threading settings
    question: How does PureCloud group emails into threads?
  - id: deleteEmailsSettingsThreading
    intent: Reset email threading to defaults
    question: Can I reset email threading back to the default settings?
  phrasing_ops: 14
  slug: genesys-settings-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Resources and analytics related to social media listening and response
  name: Genesys Social Media API
  phrasing_intents:
  - id: postSocialmediaAnalyticsAggregatesJobs
    intent: Run an async query for social media aggregates
    question: How do I run a social media aggregate query that returns results later?
  - id: getSocialmediaAnalyticsAggregatesJob
    intent: Check a social media aggregates query job
    question: Has my social media aggregates query finished?
  - id: getSocialmediaAnalyticsAggregatesJobResults
    intent: Fetch pages of social media aggregates results
    question: How do I page through the results of a social media aggregates query?
  - id: getSocialmediaAnalyticsMessagesJob
    intent: Check a social media messages query job
    question: Has my social media messages query finished?
  - id: getSocialmediaAnalyticsMessagesJobResults
    intent: Get the results of an async social media messages query
    question: Can I fetch the next page of social media messages from an analytics query using a cursor?
  - id: postSocialmediaAnalyticsMessagesJobs
    intent: Start an async social media messages query
    question: What's the way to pull individual social media messages for a date range as a background job?
  - id: getSocialmediaTopicDataingestionrules
    intent: List social topic ingestion rules
    question: Which social media ingestion rules exist for a topic?
  - id: getSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleId
    intent: Get a Facebook ingestion rule
    question: How do I view one Facebook ingestion rule for a social topic?
  phrasing_ops: 49
  slug: genesys-social-media-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: The Speech & Text Analytics API from Genesys — 40 operation(s) for speech & text analytics.
  name: Genesys Speech & Text Analytics API
  phrasing_intents:
  - id: getSpeechandtextanalyticsCategories
    intent: List Speech and Text Analytics categories
    question: What categories are set up for Speech and Text Analytics?
  - id: postSpeechandtextanalyticsCategories
    intent: Create a Speech and Text Analytics category
    question: How do I create a new category for Speech and Text Analytics?
  - id: getSpeechandtextanalyticsCategory
    intent: Get a Speech and Text Analytics category
    question: What are the criteria of one Speech and Text Analytics category?
  - id: putSpeechandtextanalyticsCategory
    intent: Update a Speech and Text Analytics category
    question: Can I change the criteria of an existing Speech and Text Analytics category?
  - id: deleteSpeechandtextanalyticsCategory
    intent: Delete a Speech and Text Analytics category
    question: How do I remove a category from Speech and Text Analytics?
  - id: getSpeechandtextanalyticsConversation
    intent: Get Speech and Text Analytics for a conversation
    question: What did the Speech and Text Analytics find in a specific conversation?
  - id: getSpeechandtextanalyticsConversationSummaries
    intent: Get conversation summaries
    question: Can I get a summary of a conversation's Speech and Text Analytics results?
  - id: getSpeechandtextanalyticsDictionaryfeedbackDictionaryFeedbackId
    intent: Get a dictionary feedback entry
    question: How do I look up one dictionary feedback entry by ID?
  phrasing_ops: 59
  slug: genesys-speech-text-analytics-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Stations
  name: Genesys Stations API
  phrasing_intents:
  - id: deleteStationAssociateduser
    intent: Unassign the user from a station
    question: How do I detach the user assigned to a station?
  - id: getStation
    intent: Get a station
    question: What are the details of a single station?
  - id: getStations
    intent: List stations
    question: Which stations are available in my PureCloud organization?
  phrasing_ops: 3
  slug: genesys-stations-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Search suggest user, group, locations
  name: Genesys Suggest API
  phrasing_intents:
  - id: getSearch
    intent: Resume a saved search
    question: How do I continue a search I saved earlier?
  - id: postSearch
    intent: Search resources
    question: How do I search for conversations, users and other resources?
  - id: getSearchSuggest
    intent: Resume a saved suggest query
    question: How do I continue a suggest query I saved?
  - id: postSearchSuggest
    intent: Suggest matching resources
    question: Can I get suggestions for contacts and queues matching a name?
  phrasing_ops: 4
  slug: genesys-suggest-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Task Management
  name: Genesys Task Management API
  phrasing_intents:
  - id: getTaskmanagementWorkitemsBulkJobsUsersMe
    intent: List my bulk workitem jobs
    question: Which bulk workitem jobs have I created?
  - id: getTaskmanagementWorkitemsBulkAddJob
    intent: Get a bulk workitem add job
    question: What is the status of a bulk workitem add job?
  - id: deleteTaskmanagementWorkitemsBulkAddJob
    intent: Delete a bulk workitem add job
    question: How do I cancel a bulk add job for workitems?
  - id: patchTaskmanagementWorkitemsBulkAddJob
    intent: Update a bulk workitem add job
    question: Can I pause or resume a bulk workitem add job?
  - id: getTaskmanagementWorkitemsBulkAddJobResults
    intent: Get results of a bulk workitem add job
    question: Did my bulk workitem add job succeed?
  - id: postTaskmanagementWorkitemsBulkAddJobs
    intent: Create a bulk workitem add job
    question: How do I add many workitems in one bulk job?
  - id: getTaskmanagementWorkitemsBulkTerminateJobResults
    intent: Get results of a bulk workitem terminate job
    question: Which workitems were terminated by a bulk job?
  - id: getTaskmanagementWorkitemsBulkTerminateJob
    intent: Get a bulk workitem terminate job
    question: What is the status of a bulk workitem terminate job?
  phrasing_ops: 76
  slug: genesys-task-management-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Teams, members
  name: Genesys Teams API
  phrasing_intents:
  - id: postAnalyticsTeamsActivityQuery
    intent: Query team activity metrics
    question: How do I see how many interactions each team handled?
  - id: getTeamMembers
    intent: List a team's members
    question: Who are the members of a particular team?
  - id: postTeamMembers
    intent: Add members to a team
    question: How do I add several users to a team at once?
  - id: deleteTeamMembers
    intent: Remove members from a team
    question: How do I remove users from a team?
  - id: getTeam
    intent: Get a team
    question: What are the details of one team?
  - id: deleteTeam
    intent: Delete a team
    question: How do I delete a team?
  - id: patchTeam
    intent: Rename or update a team
    question: How do I rename a team?
  - id: getTeams
    intent: List teams
    question: Which teams exist in our organization?
  phrasing_ops: 10
  slug: genesys-teams-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Telephony providers and configuration
  name: Genesys Telephony API
  phrasing_intents:
  - id: getTelephonyMediaregions
    intent: List media regions for streaming
    question: Which AWS regions can media stream through for telephony?
  - id: getTelephonySettings
    intent: Get global telephony settings
    question: What global telephony settings are configured?
  - id: putTelephonySettings
    intent: Update global telephony settings
    question: How do I require a persistent connection for calls?
  - id: getTelephonyAgentGreetings
    intent: Get an agent's greetings
    question: What greeting does a specific agent play?
  - id: putTelephonyAgentGreetings
    intent: Update an agent's greetings
    question: How do I change an agent's inbound prompt?
  - id: getTelephonyAgentsGreetingsMe
    intent: Get my own greetings
    question: What greeting do I play when I answer calls?
  - id: putTelephonyAgentsGreetingsMe
    intent: Update my own greetings
    question: How do I change the greeting I hear when I answer a call?
  - id: postTelephonyNumbersRoutingAll
    intent: Re-route all numbers to another organization
    question: How do I move every number in my org to another organization?
  phrasing_ops: 22
  slug: genesys-telephony-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Edge phones, trunks, lines.
  name: Genesys Telephony Providers Edge API
  slug: genesys-telephony-providers-edge-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Chatbot Interactions
  name: Genesys Textbots API
  phrasing_intents:
  - id: postTextbotsBotflowsSessionTurns
    intent: Send a turn to a running bot flow session
    question: How do I send a user's message to a bot flow session that is already running?
  - id: postTextbotsBotflowsSessions
    intent: Start a bot flow session
    question: How do I launch a bot flow for a conversation?
  - id: postTextbotsBotsExecute
    intent: Send text to a bot to start or continue a dialog
    question: How do I start a text conversation with a bot through an integration?
  - id: getTextbotsBotsSearch
    intent: Find text bots by name or ID
    question: Which text bots are configured in my PureCloud org?
  phrasing_ops: 4
  slug: genesys-textbots-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Authentication Tokens
  name: Genesys Tokens API
  phrasing_intents:
  - id: getTokensMe
    intent: Get information about my current token
    question: How long does my current auth token last?
  - id: headTokensMe
    intent: Check that the API token works
    question: Is my API token still valid?
  - id: deleteTokensMe
    intent: Revoke my own auth token
    question: How do I sign myself out by revoking my token?
  - id: deleteToken
    intent: Revoke all tokens for a user
    question: How do I log a user out of every session at once?
  - id: getTokensTimeout
    intent: Get the idle token timeout setting
    question: How long is the idle token timeout set to?
  - id: putTokensTimeout
    intent: Set or disable the idle token timeout
    question: How do I make idle tokens expire after a set time?
  phrasing_ops: 6
  slug: genesys-tokens-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Presigned url generator for uploading files
  name: Genesys Uploads API
  phrasing_intents:
  - id: postGamificationContestsUploadsPrizeimages
    intent: Get a presigned URL to upload a gamification prize image
    question: How do I upload a prize image for a gamification contest?
  - id: postUploadsLearningCoverart
    intent: Get a presigned URL to upload learning module cover art
    question: How do I upload cover art for a learning module?
  - id: postUploadsWorkforcemanagementHistoricaldataCsv
    intent: Get a presigned URL to upload WFM historical data
    question: How do I upload a historical data file for workforce management?
  - id: postUploadsPublicassetsImages
    intent: Get a presigned URL to upload a public asset image
    question: How do I upload an image for a public asset?
  - id: postUploadsRecordings
    intent: Get a presigned URL to upload a recording file
    question: How do I upload a recording file?
  - id: postGuidesUploads
    intent: Get a presigned URL to upload guide file content
    question: How do I upload the file content for a guide?
  - id: postIntegrationsActionDraftFunctionUpload
    intent: Get a presigned URL to upload a draft function package
    question: How do I upload a draft function package for an integration action?
  - id: getKnowledgeKnowledgebaseUploadsUrlsJob
    intent: Check a knowledge base content upload from URL job
    question: Has my knowledge base content upload from URL finished?
  phrasing_ops: 11
  slug: genesys-uploads-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: View organizational level usage data
  name: Genesys Usage API
  phrasing_intents:
  - id: postOauthClientUsageQuery
    intent: Query API usage for an OAuth client
    question: How do I see how often a specific OAuth client called the API?
  - id: getOauthClientUsageSummary
    intent: Summarize an OAuth client's API usage
    question: What is the total API usage for an OAuth client over the last 30 days?
  - id: getOauthClientUsageQueryResult
    intent: Get results of an OAuth client usage query
    question: Where do I fetch the results of an OAuth client usage query?
  - id: postUsageQuery
    intent: Query organization-wide API usage
    question: How do I get total API usage across my whole organization?
  - id: getUsageQueryExecutionIdResults
    intent: Get results of an organization usage query
    question: Where do I fetch the results of an organization usage query?
  - id: postUsageSimplesearch
    intent: Search organization API usage
    question: How do I find API usage for specific OAuth clients or HTTP methods?
  - id: getUsageSimplesearchExecutionIdResults
    intent: Get results of a usage search
    question: Where do I fetch the results of a usage search?
  - id: postUsageClientClientIdAggregatesQueryJobs
    intent: Query a client's public API usage
    question: How do I see public API usage for one of my OAuth clients?
  phrasing_ops: 11
  slug: genesys-usage-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Summary, media
  name: Genesys User Recordings API
  phrasing_intents:
  - id: getUserrecording
    intent: Get a user recording
    question: Can I fetch one user recording by its ID?
  - id: putUserrecording
    intent: Update a user recording
    question: Can I rename a user recording?
  - id: deleteUserrecording
    intent: Delete a user recording
    question: Can I delete a user recording?
  - id: getUserrecordingTranscoding
    intent: Download a user recording
    question: How do I download a user recording in a specific format?
  - id: getUserrecordingsSummary
    intent: Get a summary of user recordings
    question: What is the overall summary of my user recordings?
  - id: getUserrecordings
    intent: List user recordings
    question: Which user recordings do I have?
  phrasing_ops: 6
  slug: genesys-user-recordings-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Me, routing, roles
  name: Genesys Users API
  slug: genesys-users-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Create and manage users rules and their dependents
  name: Genesys Users Rules API
  phrasing_intents:
  - id: getUsersRuleDependents
    intent: List dependents of a users rule
    question: Which other rules depend on a given users rule?
  - id: getUsersRuleDependentTypeId
    intent: Get one dependent of a users rule
    question: Can I look up a single dependent of a users rule by its type and ID?
  - id: getUsersRule
    intent: Get a users rule
    question: What criteria and settings does a particular users rule have?
  - id: deleteUsersRule
    intent: Delete a users rule
    question: How do I delete a users rule I no longer need?
  - id: patchUsersRule
    intent: Update a users rule
    question: Can I rename an existing users rule?
  - id: getUsersRules
    intent: List users rules
    question: Which users rules are enabled or disabled?
  - id: postUsersRules
    intent: Create a users rule
    question: How do I create a new users rule for my agents?
  - id: postUsersRulesQuery
    intent: Query the result of a users rule
    question: Which users match a given users rule's criteria?
  phrasing_ops: 9
  slug: genesys-users-rules-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: The Utilities API from Genesys — 4 operation(s) for utilities.
  name: Genesys Utilities API
  phrasing_intents:
  - id: postCertificateDetails
    intent: Parse an X.509 certificate
    question: How do I read the details of a PEM-encoded certificate?
  - id: getDate
    intent: Get the current system date and time
    question: What is the current system date and time?
  - id: getIpranges
    intent: Get public IP address ranges
    question: Which public IP ranges does Genesys Cloud use?
  - id: getTimezones
    intent: List time zones
    question: Which time zones are supported?
  phrasing_ops: 4
  slug: genesys-utilities-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Mailbox, messages, policy
  name: Genesys Voicemail API
  phrasing_intents:
  - id: getVoicemailGroupMessages
    intent: List a group's voicemail messages
    question: What voicemail messages are waiting for a team?
  - id: getVoicemailQueueMessages
    intent: List a queue's voicemail messages
    question: Which voicemail messages are sitting in a queue?
  - id: getVoicemailUserMessages
    intent: List a user's voicemail messages
    question: What voicemail messages have been left for a specific user?
  - id: getVoicemailGroupPolicy
    intent: Get a group's voicemail policy
    question: What voicemail settings does a team have?
  - id: patchVoicemailGroupPolicy
    intent: Update a group's voicemail policy
    question: How do I turn off voicemail notifications for a team?
  - id: getVoicemailMailbox
    intent: Get my voicemail mailbox
    question: What is my own voicemail mailbox like?
  - id: getVoicemailMeMailbox
    intent: Get my voicemail mailbox info
    question: What voicemail settings does the logged-in user have?
  - id: getVoicemailGroupMailbox
    intent: Get a group's voicemail mailbox
    question: What is a team's voicemail mailbox like?
  phrasing_ops: 27
  slug: genesys-voicemail-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Web Deployments
  name: Genesys Web Deployments API
  phrasing_intents:
  - id: getWebdeploymentsDeploymentCobrowseSessionId
    intent: Get a cobrowse session in a deployment
    question: How do I see the details of a cobrowsing session a visitor started in my web deployment?
  - id: deleteWebdeploymentsDeploymentCobrowseSessionId
    intent: End a cobrowse session in a deployment
    question: How do I end a cobrowsing session a visitor started in my web deployment?
  - id: postWebdeploymentsTokenRefresh
    intent: Refresh a JWT for a web deployment
    question: How do I get a new access token for a web deployment using its refresh token?
  - id: postWebdeploymentsTokenOauthcodegrantjwtexchange
    intent: Exchange an OAuth code for a web deployment JWT
    question: How do I turn an OAuth authorization code into a JWT for a web deployment?
  - id: deleteWebdeploymentsConfiguration
    intent: Delete all versions of a web deployment configuration
    question: How do I delete every version of a web deployment configuration?
  - id: getWebdeploymentsConfigurations
    intent: List web deployment configurations
    question: Which web deployment configurations exist in my account?
  - id: postWebdeploymentsConfigurations
    intent: Create a web deployment configuration draft
    question: How do I create a new draft of a web deployment configuration?
  - id: getWebdeploymentsConfigurationVersions
    intent: List versions of a web deployment configuration
    question: What versions exist for a web deployment configuration?
  phrasing_ops: 21
  slug: genesys-web-deployments-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: WebChat deployments
  name: Genesys WebChat API
  phrasing_intents:
  - id: postWebchatGuestConversations
    intent: Start a chat conversation from a web visitor
    question: How do I start an ACD chat conversation from a web visitor?
  - id: getWebchatDeployment
    intent: Get a web chat deployment
    question: What settings does a web chat deployment have?
  - id: putWebchatDeployment
    intent: Update a web chat deployment
    question: How do I change the allowed domains on a web chat deployment?
  - id: deleteWebchatDeployment
    intent: Delete a WebChat deployment
    question: How do I remove a WebChat deployment?
  - id: getWebchatDeployments
    intent: List WebChat deployments
    question: Which WebChat deployments exist?
  - id: postWebchatDeployments
    intent: Create a web chat deployment
    question: How do I create a new web chat deployment?
  - id: getWebchatSettings
    intent: Get WebChat deployment settings (deprecated)
    question: What WebChat deployment settings are currently in place?
  - id: putWebchatSettings
    intent: Update web chat deployment settings
    question: How do I require a web chat deployment?
  phrasing_ops: 19
  slug: genesys-webchat-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Web messaging
  name: Genesys WebMessaging API
  phrasing_intents:
  - id: postWebmessagingDeploymentPushdevice
    intent: Register a device token for web push messaging
    question: How do I register a browser tab's device token so web messaging works?
  - id: deleteWebmessagingDeploymentPushdevice
    intent: Remove a push device from a web messaging deployment
    question: How do I stop push notifications going to a device registered on web messaging?
  - id: patchWebmessagingDeploymentPushdevice
    intent: Edit a push device in a web messaging deployment
    question: Can I change the language a push device is registered with?
  - id: getWebmessagingMessages
    intent: Get messages for a web messaging session
    question: How do I retrieve the messages from a web messaging session?
  phrasing_ops: 4
  slug: genesys-webmessaging-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Widget deployments
  name: Genesys Widgets API
  phrasing_intents:
  - id: getWidgetsDeployment
    intent: Get a widget deployment
    question: How do I look up one widget deployment by its ID?
  - id: putWidgetsDeployment
    intent: Update a widget deployment
    question: How do I change the allowed domains on an existing widget deployment?
  - id: deleteWidgetsDeployment
    intent: Delete a widget deployment
    question: How do I remove a widget deployment?
  - id: getWidgetsDeployments
    intent: List widget deployments
    question: Which widget deployments exist in my PureCloud org?
  - id: postWidgetsDeployments
    intent: Create a widget deployment
    question: How do I create a new widget deployment for my website?
  phrasing_ops: 5
  slug: genesys-widgets-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Adherence, Schedules, Forecasts, Intraday Monitoring, Time Off Requests, Configuration
  name: Genesys Workforce Management API
  slug: genesys-workforce-management-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: OAuth clients, providers
  name: Genesys O Auth API
  phrasing_intents:
  - id: getOauthAuthorization
    intent: Check one authorized OAuth client
    question: Has a particular client been authorized by the resource owner?
  - id: getOauthAuthorizations
    intent: List authorized, requested and revoked OAuth clients
    question: Which OAuth clients have been authorized, requested or revoked?
  - id: getOauthScope
    intent: Get an OAuth scope
    question: What does a specific OAuth scope cover?
  - id: getOauthScopes
    intent: List OAuth scopes
    question: What OAuth scopes are available?
  - id: getOauthClient
    intent: Get an OAuth client
    question: Can I look up one OAuth client by ID?
  - id: putOauthClient
    intent: Update an OAuth client
    question: Can I change the redirect URIs or grant type of an existing OAuth client?
  - id: deleteOauthClient
    intent: Delete an OAuth client
    question: Can I remove an OAuth client I no longer use?
  - id: postOauthClientSecret
    intent: Regenerate an OAuth client secret
    question: How do I rotate an OAuth client's secret when it might have leaked?
  phrasing_ops: 13
  slug: genesys-oauth-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Anomaly detection and monitoring
  name: Genesys Anomaly Detection API
  phrasing_intents:
  - id: getSignalsAnomalydetectionQueueAnalysis
    intent: Get forecasted bounds for a queue
    question: What are the forecasted inbound volume bounds for a queue over a time range?
  - id: getSignalsAnomalydetectionQueuesMonitored
    intent: List queues under anomaly detection
    question: Which queues are currently monitored for anomalies?
  - id: patchSignalsAnomalydetectionQueuesMonitored
    intent: Add or remove queues from anomaly monitoring
    question: How do I turn anomaly detection on for a queue?
  - id: getSignalsAnomalydetectionQueuesAvailable
    intent: List queues eligible for anomaly detection
    question: Which queues can I enable anomaly detection on?
  - id: getSignalsAnomalydetectionSettings
    intent: Get anomaly detection settings
    question: What time zone and start day of week are used for anomaly detection?
  - id: putSignalsAnomalydetectionSettings
    intent: Update anomaly detection settings
    question: How do I change the time zone used for anomaly evaluation?
  - id: postSignalsAnomalydetectionQueueAnomaliesExportsJobs
    intent: Export queue anomaly data
    question: How do I export queue anomaly data for a date range?
  - id: postSignalsAnomalydetectionQueueAnomaliesSummary
    intent: Summarize queue anomalies over a period
    question: What's the overall summary of queue anomalies over a time range?
  phrasing_ops: 12
  slug: genesys-anomaly-detection-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: Dependency tracking for entities
  name: Genesys Dependencies API
  phrasing_intents:
  - id: getDependenciesTypeEntityTypeIdEntityIdConnectionsRequires
    intent: List what an entity depends on
    question: What other entities does this entity depend on?
  - id: getDependenciesTypeEntityTypeIdEntityIdConnectionsRequiredby
    intent: List what depends on an entity
    question: Which entities depend on this one?
  - id: getDependenciesTypeEntityTypeIdEntityIdConnectionsRequiredbycounts
    intent: Estimate how many entities depend on this one
    question: How many entities depend on this one, including indirectly?
  phrasing_ops: 3
  slug: genesys-dependencies-api
- baseURL: https://api.mypurecloud.com
  baseurl_source: declared
  description: The Virtual Agents API from Genesys, for virtual agents.
  name: Genesys Virtual Agents API
  phrasing_intents:
  - id: getAgenticVirtualagentJob
    intent: Check a virtual agent job
    question: Has the job to publish a virtual agent version finished?
  - id: deleteAgenticVirtualagentJobs
    intent: Delete a virtual agent
    question: How do I delete a virtual agent?
  - id: getAgenticVirtualagent
    intent: Get a virtual agent
    question: What is the current state of a virtual agent?
  - id: patchAgenticVirtualagent
    intent: Rename or update a virtual agent
    question: How do I rename a virtual agent?
  - id: postAgenticVirtualagentVersionJobs
    intent: Publish a virtual agent version
    question: How do I publish a new version of a virtual agent?
  - id: getAgenticVirtualagentVersion
    intent: Get a virtual agent version
    question: What does a specific version of a virtual agent contain?
  - id: patchAgenticVirtualagentVersion
    intent: Update a virtual agent version
    question: How do I edit the definition of a virtual agent version?
  - id: getAgenticVirtualagentVersionJob
    intent: Check a virtual agent version job
    question: Has the publishing of a virtual agent version finished?
  phrasing_ops: 11
  slug: genesys-virtual-agents-api
artifact_total: 589
asyncapis:
- description: ''
  name: Genesys Notifications Webhooks
  slug: genesys-notifications-webhooks
collections:
- collection_type: open
  name: PureCloud Platform Agent Assistants API
  slug: open-genesys-agent-assistants-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Agent Copilot API
  slug: open-genesys-agent-copilot-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Agent UI API
  slug: open-genesys-agent-ui-api
- collection_type: open
  name: PureCloud Platform Agent Assistants AI Studio API
  slug: open-genesys-ai-studio-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Alerting API
  slug: open-genesys-alerting-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Analytics API
  slug: open-genesys-analytics-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Architect API
  slug: open-genesys-architect-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Assistant Copilot Variations API
  slug: open-genesys-assistant-copilot-variations-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Audit API
  slug: open-genesys-audit-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Authorization API
  slug: open-genesys-authorization-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Background Assistant API
  slug: open-genesys-background-assistant-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Billing API
  slug: open-genesys-billing-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Business Rules API
  slug: open-genesys-business-rules-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Carrier Services API
  slug: open-genesys-carrier-services-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Case Management API
  slug: open-genesys-case-management-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Chat API
  slug: open-genesys-chat-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Coaching API
  slug: open-genesys-coaching-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Content Management API
  slug: open-genesys-content-management-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Conversations API
  slug: open-genesys-conversations-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Data Extensions API
  slug: open-genesys-data-extensions-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Data Privacy API
  slug: open-genesys-data-privacy-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Downloads API
  slug: open-genesys-downloads-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Emails API
  slug: open-genesys-emails-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Employee Engagement API
  slug: open-genesys-employee-engagement-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Events API
  slug: open-genesys-events-api
- collection_type: open
  name: PureCloud Platform Agent Assistants External Contacts API
  slug: open-genesys-external-contacts-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Fax API
  slug: open-genesys-fax-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Flows API
  slug: open-genesys-flows-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Gamification API
  slug: open-genesys-gamification-api
- collection_type: open
  name: PureCloud Platform Agent Assistants General Data Protection Regulation API
  slug: open-genesys-general-data-protection-regulation-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Geolocation API
  slug: open-genesys-geolocation-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Greetings API
  slug: open-genesys-greetings-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Groups API
  slug: open-genesys-groups-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Identity Provider API
  slug: open-genesys-identity-provider-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Infrastructure as Code API
  slug: open-genesys-infrastructure-as-code-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Integrations API
  slug: open-genesys-integrations-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Intents API
  slug: open-genesys-intents-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Journey API
  slug: open-genesys-journey-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Knowledge API
  slug: open-genesys-knowledge-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Language Understanding API
  slug: open-genesys-language-understanding-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Languages API
  slug: open-genesys-languages-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Learning API
  slug: open-genesys-learning-api
- collection_type: open
  name: PureCloud Platform Agent Assistants License API
  slug: open-genesys-license-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Locations API
  slug: open-genesys-locations-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Log Capture API
  slug: open-genesys-log-capture-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Messaging API
  slug: open-genesys-messaging-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Mobile Devices API
  slug: open-genesys-mobile-devices-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Notifications API
  slug: open-genesys-notifications-api
- collection_type: open
  name: PureCloud Platform Agent Assistants OAuth API
  slug: open-genesys-oauth-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Objects API
  slug: open-genesys-objects-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Operational Events API
  slug: open-genesys-operational-events-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Organization API
  slug: open-genesys-organization-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Organization Authorization API
  slug: open-genesys-organization-authorization-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Outbound API
  slug: open-genesys-outbound-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Presence API
  slug: open-genesys-presence-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Process Automation API
  slug: open-genesys-process-automation-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Quality API
  slug: open-genesys-quality-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Recording API
  slug: open-genesys-recording-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Response Management API
  slug: open-genesys-response-management-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Routing API
  slug: open-genesys-routing-api
- collection_type: open
  name: PureCloud Platform Agent Assistants SCIM API
  slug: open-genesys-scim-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Screen Monitoring API
  slug: open-genesys-screen-monitoring-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Scripts API
  slug: open-genesys-scripts-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Search API
  slug: open-genesys-search-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Settings API
  slug: open-genesys-settings-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Social Media API
  slug: open-genesys-social-media-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Speech & Text Analytics API
  slug: open-genesys-speech-text-analytics-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Stations API
  slug: open-genesys-stations-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Suggest API
  slug: open-genesys-suggest-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Task Management API
  slug: open-genesys-task-management-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Teams API
  slug: open-genesys-teams-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Telephony API
  slug: open-genesys-telephony-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Telephony Providers Edge API
  slug: open-genesys-telephony-providers-edge-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Textbots API
  slug: open-genesys-textbots-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Tokens API
  slug: open-genesys-tokens-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Uploads API
  slug: open-genesys-uploads-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Usage API
  slug: open-genesys-usage-api
- collection_type: open
  name: PureCloud Platform Agent Assistants User Recordings API
  slug: open-genesys-user-recordings-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Users API
  slug: open-genesys-users-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Users Rules API
  slug: open-genesys-users-rules-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Utilities API
  slug: open-genesys-utilities-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Voicemail API
  slug: open-genesys-voicemail-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Web Deployments API
  slug: open-genesys-web-deployments-api
- collection_type: open
  name: PureCloud Platform Agent Assistants WebChat API
  slug: open-genesys-webchat-api
- collection_type: open
  name: PureCloud Platform Agent Assistants WebMessaging API
  slug: open-genesys-webmessaging-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Widgets API
  slug: open-genesys-widgets-api
- collection_type: open
  name: PureCloud Platform Agent Assistants Workforce Management API
  slug: open-genesys-workforce-management-api
common:
- group: operate
  href: https://artifacts.apis.io/genesys/rate-limits/genesys-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/genesys-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/genesys/mcp/genesys-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/genesys-tool-crosswalk.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.genesys.com/company/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.genesys.com/company/leadership
- group: commercial
  href: https://artifacts.apis.io/genesys/finops/genesys-finops.yml
  title: ''
  type: FinOps
  url: finops/genesys-finops.yml
- group: design
  href: https://artifacts.apis.io/genesys/rules/genesys-rules.yml
  title: ''
  type: Spectral
  url: rules/genesys-rules.yml
- group: design
  href: https://artifacts.apis.io/genesys/json-ld/genesys-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/genesys-context.jsonld
- group: design
  href: https://artifacts.apis.io/genesys/vocabulary/genesys-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/genesys-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/genesys/conventions/genesys-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/genesys-conventions.yml
- group: agent
  href: https://artifacts.apis.io/genesys/mcp/genesys-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/genesys-mcp.yml
- group: other
  href: https://artifacts.apis.io/genesys/hosts/genesys-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genesys-hosts.yml
- group: build
  href: https://artifacts.apis.io/genesys/integrations/genesys-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/genesys-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/genesys/vendors/genesys-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genesys-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://community.genesys.com/HigherLogic/Security/SAML/localSAMLLoginService.aspx?ReturnUrl=https%3a%2f%2fcommunity.genesys.com%2fhome
- group: auth
  href: https://artifacts.apis.io/genesys/security/genesys-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/genesys-vulnerability-disclosure.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/genesys/overview
- group: commercial
  href: https://artifacts.apis.io/genesys/plans/genesys-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genesys-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/genesys/capabilities/genesys-capability-edges.yml
  title: Genesys Business Capability Map
  type: CapabilityMap
  url: capabilities/genesys-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/genesys/overlays/genesys-platform-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/genesys-platform-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/genesys/security/genesys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genesys-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.genesys.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.genesys.cloud
- group: docs
  title: ''
  type: Documentation
  url: https://developer.genesys.cloud/platform/api/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.genesys.cloud/openapi-explorer/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.genesys.cloud/authorization/platform-auth/
- group: company
  title: ''
  type: Blog
  url: https://developer.genesys.cloud/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.genesys.cloud/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mypurecloud
- group: commercial
  title: ''
  type: Pricing
  url: https://www.genesys.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.genesys.com/free-trial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.genesys.com/company/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.genesys.com/company/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mypurecloud.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.genesys.cloud/changelog/
- group: build
  href: https://artifacts.apis.io/genesys/packages/genesys-packages.yml
  title: ''
  type: Packages
  url: packages/genesys-packages.yml
- group: build
  href: https://artifacts.apis.io/genesys/packages/genesys-packages.yml
  title: ''
  type: SDKs
  url: packages/genesys-packages.yml
- group: agent
  href: https://artifacts.apis.io/genesys/mcp/genesys-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/genesys-mcp.yml
- group: agent
  href: https://artifacts.apis.io/genesys/well-known/genesys-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genesys-well-known.yml
- group: auth
  href: https://artifacts.apis.io/genesys/well-known/genesys-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/genesys-security.txt
- group: design
  href: https://artifacts.apis.io/genesys/lifecycle/genesys-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/genesys-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.genesys.cloud/platform/api/versioning
- group: design
  href: https://artifacts.apis.io/genesys/conformance/genesys-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genesys-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.genesys.com/trust-center/compliance
- group: auth
  href: https://artifacts.apis.io/genesys/security/genesys-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/genesys-trust-center.yml
- group: auth
  title: ''
  type: Trust
  url: https://www.genesys.com/trust-center
- group: design
  href: https://artifacts.apis.io/genesys/asyncapi/genesys-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/genesys-notifications-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/genesys/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/genesys/conventions/genesys-conventions.yml
  title: ''
  type: Conventions
  url: conventions/genesys-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/genesys/terms/genesys-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/genesys-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/genesys/privacy/genesys-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/genesys-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/genesys/deprecation/genesys-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/genesys-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/genesys/compliance/genesys-compliance.yml
  title: ''
  type: Attestations
  url: compliance/genesys-compliance.yml
- group: other
  href: https://artifacts.apis.io/genesys/eligibility/genesys-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/genesys-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/genesys/data-license/genesys-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/genesys-data-license.yml
created: '2026-07-17'
description: Genesys is a global cloud customer experience (CX) and contact center software company whose flagship Genesys Cloud CX platform powers omnichannel customer engagement, routing, workforce management, and AI-driven orchestration. The Genesys Cloud Platform API is a large REST API of more than 3,000 public operations spanning conversations, routing, analytics, telephony (edge), workforce management, knowledge, journey, outbound, quality, gamification, integrations, and administration. It is secured with OAuth 2, described by a public OpenAPI (Swagger 2.0) definition, and supported by official SDKs for Java, .NET, Python, Go, JavaScript/Node, and iOS/Swift, a command-line interface, a notifications/websocket event surface, and a weekly changelog.
finops:
- has_sources: true
  method: derived
  name: Genesys Finops
  primary_unit: user
  service_category: ''
  slug: genesys-finops
  template: false
image: https://www.genesys.com/favicon.ico
json_schemas:
- name: AcceleratorInput
  property_count: 3
  slug: genesys-accelerator-input
- name: AcceleratorList
  property_count: 10
  slug: genesys-accelerator-list
- name: AcceleratorSpecification
  property_count: 13
  slug: genesys-accelerator-specification
- name: ActionMap
  property_count: 20
  slug: genesys-action-map
- name: ActivityPlanResponse
  property_count: 27
  slug: genesys-activity-plan-response
- name: ADFS
  property_count: 19
  slug: genesys-adfs
- name: AgentChecklist
  property_count: 9
  slug: genesys-agent-checklist
- name: AgentGreeting
  property_count: 6
  slug: genesys-agent-greeting
- name: AnalyticsConversationWithoutAttributes
  property_count: 22
  slug: genesys-analytics-conversation-without-attributes
- name: Annotation
  property_count: 15
  slug: genesys-annotation
- name: ApiUsageClientQuery
  property_count: 4
  slug: genesys-api-usage-client-query
- name: ApiUsageOrganizationQuery
  property_count: 4
  slug: genesys-api-usage-organization-query
- name: ApiUsageQueryResult
  property_count: 3
  slug: genesys-api-usage-query-result
- name: ApiUsageSimpleSearch
  property_count: 5
  slug: genesys-api-usage-simple-search
- name: AssistantCopilotVariationListing
  property_count: 4
  slug: genesys-assistant-copilot-variation-listing
- name: AssistantCopilotVariation
  property_count: 13
  slug: genesys-assistant-copilot-variation
- name: AssistantQueue
  property_count: 6
  slug: genesys-assistant-queue
- name: AssistantQueueUsersJobsResponse
  property_count: 4
  slug: genesys-assistant-queue-users-jobs-response
- name: AssistantQueueUsersQueryResponse
  property_count: 2
  slug: genesys-assistant-queue-users-query-response
- name: Assistant
  property_count: 13
  slug: genesys-assistant
- name: AsyncQueryStatus
  property_count: 5
  slug: genesys-async-query-status
- name: AuditQueryExecutionResultsResponse
  property_count: 4
  slug: genesys-audit-query-execution-results-response
- name: AuditQueryExecutionStatusResponse
  property_count: 7
  slug: genesys-audit-query-execution-status-response
- name: AuditQueryRequest
  property_count: 4
  slug: genesys-audit-query-request
- name: AuditRealtimeQueryRequest
  property_count: 6
  slug: genesys-audit-realtime-query-request
- name: AuditRealtimeQueryResultsResponse
  property_count: 5
  slug: genesys-audit-realtime-query-results-response
- name: AuditRealtimeRelatedRequest
  property_count: 3
  slug: genesys-audit-realtime-related-request
- name: AuthorizationPolicy
  property_count: 12
  slug: genesys-authorization-policy
- name: AuthorizationSettings
  property_count: 6
  slug: genesys-authorization-settings
- name: AuthzDivisionCursorListing
  property_count: 4
  slug: genesys-authz-division-cursor-listing
- name: AuthzDivisionEntityListing
  property_count: 10
  slug: genesys-authz-division-entity-listing
- name: AuthzDivision
  property_count: 6
  slug: genesys-authz-division
- name: AutoAnswerSettings
  property_count: 1
  slug: genesys-auto-answer-settings
- name: AvailableTopicEntityListing
  property_count: 1
  slug: genesys-available-topic-entity-listing
- name: AvailableTranslations
  property_count: 2
  slug: genesys-available-translations
- name: BackgroundAssistantUserAuthenticatedInfo
  property_count: 1
  slug: genesys-background-assistant-user-authenticated-info
- name: BatchConversationEventRequest
  property_count: 32
  slug: genesys-batch-conversation-event-request
- name: BatchEventResponse
  property_count: 1
  slug: genesys-batch-event-response
- name: BatchUserPresenceEventRequest
  property_count: 1
  slug: genesys-batch-user-presence-event-request
- name: BatchUserRoutingStatusEventRequest
  property_count: 1
  slug: genesys-batch-user-routing-status-event-request
- name: BillingUsageReport
  property_count: 7
  slug: genesys-billing-usage-report
- name: BulkResponse
  property_count: 3
  slug: genesys-bulk-response
- name: BusinessRulesDataSchema
  property_count: 9
  slug: genesys-business-rules-data-schema
- name: CampaignRule
  property_count: 16
  slug: genesys-campaign-rule
- name: Campaign
  property_count: 42
  slug: genesys-campaign
- name: Case
  property_count: 21
  slug: genesys-case
- name: CaseplanCreateResponse
  property_count: 19
  slug: genesys-caseplan-create-response
- name: CelebrationStateParam
  property_count: 1
  slug: genesys-celebration-state-param
- name: Certificate
  property_count: 1
  slug: genesys-certificate
- name: ChannelEntityListing
  property_count: 1
  slug: genesys-channel-entity-listing
- name: Channel
  property_count: 3
  slug: genesys-channel
- name: ChannelTopicEntityListing
  property_count: 1
  slug: genesys-channel-topic-entity-listing
- name: ChannelTopic
  property_count: 5
  slug: genesys-channel-topic
- name: ChatMessageResponse
  property_count: 15
  slug: genesys-chat-message-response
- name: ClientPublicApiUsageQueryRequest
  property_count: 9
  slug: genesys-client-public-api-usage-query-request
- name: CoachingAnnotation
  property_count: 9
  slug: genesys-coaching-annotation
- name: CoachingAppointmentResponse
  property_count: 21
  slug: genesys-coaching-appointment-response
- name: CoachingNotification
  property_count: 11
  slug: genesys-coaching-notification
- name: CoachingScheduleSlotsJobRequest
  property_count: 6
  slug: genesys-coaching-schedule-slots-job-request
- name: CobrowseWebMessagingSession
  property_count: 7
  slug: genesys-cobrowse-web-messaging-session
- name: CommandStatus
  property_count: 8
  slug: genesys-command-status
- name: CommonAlert
  property_count: 19
  slug: genesys-common-alert
- name: CommonRuleBulkUpdateNotificationsRequest
  property_count: 4
  slug: genesys-common-rule-bulk-update-notifications-request
- name: CommonRule
  property_count: 15
  slug: genesys-common-rule
- name: ContactList
  property_count: 20
  slug: genesys-contact-list
- name: ContactListTemplate
  property_count: 17
  slug: genesys-contact-list-template
- name: ContestsCreateRequest
  property_count: 15
  slug: genesys-contests-create-request
- name: ContestsResponse
  property_count: 25
  slug: genesys-contests-response
- name: ConversationAggregationQuery
  property_count: 12
  slug: genesys-conversation-aggregation-query
- name: ConversationAsyncAggregationQuery
  property_count: 13
  slug: genesys-conversation-async-aggregation-query
- name: Conversation
  property_count: 17
  slug: genesys-conversation
- name: Copilot
  property_count: 13
  slug: genesys-copilot
- name: CoretypeListing
  property_count: 3
  slug: genesys-coretype-listing
- name: Coretype
  property_count: 11
  slug: genesys-coretype
- name: CreateCoachingAppointmentRequest
  property_count: 13
  slug: genesys-create-coaching-appointment-request
- name: CreateGuideVersion
  property_count: 4
  slug: genesys-create-guide-version
- name: CreateQueueRequest
  property_count: 42
  slug: genesys-create-queue-request
- name: CreateRecognition
  property_count: 6
  slug: genesys-create-recognition
- name: CreateRoomRequest
  property_count: 3
  slug: genesys-create-room-request
- name: CreateScheduledTriggerRequest
  property_count: 5
  slug: genesys-create-scheduled-trigger-request
- name: CreateShareResponse
  property_count: 11
  slug: genesys-create-share-response
- name: CreateTriggerRequest
  property_count: 8
  slug: genesys-create-trigger-request
- name: CreateWebChatConversationRequest
  property_count: 6
  slug: genesys-create-web-chat-conversation-request
- name: CreateWorkPlan
  property_count: 31
  slug: genesys-create-work-plan
- name: CustomProvider
  property_count: 20
  slug: genesys-custom-provider
- name: CustomerIntentAssignmentListing
  property_count: 10
  slug: genesys-customer-intent-assignment-listing
- name: CustomerIntentListing
  property_count: 10
  slug: genesys-customer-intent-listing
- name: CustomerIntentResponse
  property_count: 7
  slug: genesys-customer-intent-response
- name: CustomerIntent
  property_count: 6
  slug: genesys-customer-intent
- name: CustomerInteractionCenter
  property_count: 19
  slug: genesys-customer-interaction-center
- name: CustomerSourceIntentListing
  property_count: 10
  slug: genesys-customer-source-intent-listing
- name: DataSchema
  property_count: 9
  slug: genesys-data-schema
- name: DecisionTableExportJob
  property_count: 15
  slug: genesys-decision-table-export-job
- name: DecisionTableImportJob
  property_count: 15
  slug: genesys-decision-table-import-job
- name: DecisionTable
  property_count: 13
  slug: genesys-decision-table
- name: DecisionTableVersion
  property_count: 14
  slug: genesys-decision-table-version
- name: DefaultGreetingList
  property_count: 10
  slug: genesys-default-greeting-list
- name: DeploymentIdentityResolutionConfig
  property_count: 5
  slug: genesys-deployment-identity-resolution-config
- name: DialerContact
  property_count: 15
  slug: genesys-dialer-contact
- name: DictionaryFeedback
  property_count: 16
  slug: genesys-dictionary-feedback
- name: DirectoryUserDevicesListing
  property_count: 10
  slug: genesys-directory-user-devices-listing
- name: Document
  property_count: 31
  slug: genesys-document
- name: DocumentationSearchResponse
  property_count: 9
  slug: genesys-documentation-search-response
- name: DomainEntityListing
  property_count: 10
  slug: genesys-domain-entity-listing
- name: DomainLogicalInterface
  property_count: 42
  slug: genesys-domain-logical-interface
- name: DomainOrganizationRoleCreate
  property_count: 15
  slug: genesys-domain-organization-role-create
- name: DomainOrganizationRole
  property_count: 15
  slug: genesys-domain-organization-role
- name: DownloadResponse
  property_count: 7
  slug: genesys-download-response
- name: Draft
  property_count: 8
  slug: genesys-draft
- name: Edge
  property_count: 43
  slug: genesys-edge
- name: EmailSettings
  property_count: 1
  slug: genesys-email-settings
- name: EmailThreadingSettings
  property_count: 2
  slug: genesys-email-threading-settings
- name: EmergencyLocation
  property_count: 6
  slug: genesys-emergency-location
- name: EscalationRuleResponse
  property_count: 15
  slug: genesys-escalation-rule-response
- name: EvaluationAggregationQuery
  property_count: 9
  slug: genesys-evaluation-aggregation-query
- name: EvaluationAsyncAggregationQuery
  property_count: 10
  slug: genesys-evaluation-async-aggregation-query
- name: EvaluationResponse
  property_count: 42
  slug: genesys-evaluation-response
- name: Evaluation
  property_count: 43
  slug: genesys-evaluation
- name: EventAggregatesQueryRequest
  property_count: 1
  slug: genesys-event-aggregates-query-request
- name: EventAggregatesResponse
  property_count: 2
  slug: genesys-event-aggregates-response
- name: EventDefinitionListing
  property_count: 1
  slug: genesys-event-definition-listing
- name: EventDefinition
  property_count: 3
  slug: genesys-event-definition
- name: EventQueryRequest
  property_count: 4
  slug: genesys-event-query-request
- name: EventQueryResponse
  property_count: 4
  slug: genesys-event-query-response
- name: ExecutionDataGlobalSettingsResponse
  property_count: 7
  slug: genesys-execution-data-global-settings-response
- name: ExecutionDataSettingsRequest
  property_count: 1
  slug: genesys-execution-data-settings-request
- name: ExportScriptRequest
  property_count: 2
  slug: genesys-export-script-request
- name: ExternalContact
  property_count: 38
  slug: genesys-external-contact
- name: ExternalContactsSettings
  property_count: 2
  slug: genesys-external-contacts-settings
- name: ExternalOrganization
  property_count: 24
  slug: genesys-external-organization
- name: FacebookDataIngestionRuleResponse
  property_count: 12
  slug: genesys-facebook-data-ingestion-rule-response
- name: FacebookDataIngestionRuleVersionResponse
  property_count: 12
  slug: genesys-facebook-data-ingestion-rule-version-response
- name: FaxConfig
  property_count: 2
  slug: genesys-fax-config
- name: FaxDocumentEntityListing
  property_count: 10
  slug: genesys-fax-document-entity-listing
- name: FaxDocument
  property_count: 18
  slug: genesys-fax-document
- name: FaxSummary
  property_count: 3
  slug: genesys-fax-summary
- name: FieldConfig
  property_count: 8
  slug: genesys-field-config
- name: FlowActivityQuery
  property_count: 4
  slug: genesys-flow-activity-query
- name: FlowActivityResponse
  property_count: 2
  slug: genesys-flow-activity-response
- name: FlowAggregationQuery
  property_count: 9
  slug: genesys-flow-aggregation-query
- name: FlowAsyncAggregationQuery
  property_count: 10
  slug: genesys-flow-async-aggregation-query
- name: FlowObservationQuery
  property_count: 3
  slug: genesys-flow-observation-query
- name: Flow
  property_count: 24
  slug: genesys-flow
- name: FlowVersion
  property_count: 24
  slug: genesys-flow-version
- name: FlowsQueryCriteriaResponse
  property_count: 5
  slug: genesys-flows-query-criteria-response
- name: Function
  property_count: 8
  slug: genesys-function
- name: FunctionUploadRequest
  property_count: 2
  slug: genesys-function-upload-request
- name: FunctionUploadResponse
  property_count: 3
  slug: genesys-function-upload-response
- name: GamificationContestPrizeImageUploadUrlRequest
  property_count: 6
  slug: genesys-gamification-contest-prize-image-upload-url-request
- name: GDPRRequestEntityListing
  property_count: 10
  slug: genesys-gdprrequest-entity-listing
- name: GDPRRequest
  property_count: 11
  slug: genesys-gdprrequest
- name: GDPRSubjectEntityListing
  property_count: 10
  slug: genesys-gdprsubject-entity-listing
- name: GenericSAML
  property_count: 20
  slug: genesys-generic-saml
- name: Geolocation
  property_count: 11
  slug: genesys-geolocation
- name: GeolocationSettings
  property_count: 5
  slug: genesys-geolocation-settings
- name: GetAlertQuery
  property_count: 8
  slug: genesys-get-alert-query
- name: GetCelebrationListing
  property_count: 10
  slug: genesys-get-celebration-listing
- name: GetRulesQuery
  property_count: 9
  slug: genesys-get-rules-query
- name: GetUploadSourceUrlJobStatusResponse
  property_count: 5
  slug: genesys-get-upload-source-url-job-status-response
- name: GKNDocumentationSearchResponse
  property_count: 9
  slug: genesys-gkndocumentation-search-response
- name: GreetingListing
  property_count: 10
  slug: genesys-greeting-listing
- name: GreetingMediaInfo
  property_count: 3
  slug: genesys-greeting-media-info
- name: Greeting
  property_count: 12
  slug: genesys-greeting
- name: GroupCreate
  property_count: 17
  slug: genesys-group-create
- name: GroupProfile
  property_count: 6
  slug: genesys-group-profile
- name: Group
  property_count: 17
  slug: genesys-group
- name: GroupSearchRequest
  property_count: 6
  slug: genesys-group-search-request
- name: GroupUpdate
  property_count: 14
  slug: genesys-group-update
- name: GroupsSearchResponse
  property_count: 9
  slug: genesys-groups-search-response
- name: GSuite
  property_count: 19
  slug: genesys-gsuite
- name: Guide
  property_count: 9
  slug: genesys-guide
- name: GuideSessionTurnResponse
  property_count: 6
  slug: genesys-guide-session-turn-response
- name: GuideVersion
  property_count: 10
  slug: genesys-guide-version
- name: IdleTokenTimeout
  property_count: 5
  slug: genesys-idle-token-timeout
- name: ImportScriptStatusResponse
  property_count: 3
  slug: genesys-import-script-status-response
- name: InboundRoute
  property_count: 19
  slug: genesys-inbound-route
- name: InfrastructureascodeJob
  property_count: 10
  slug: genesys-infrastructureascode-job
- name: InstagramDataIngestionRuleResponse
  property_count: 12
  slug: genesys-instagram-data-ingestion-rule-response
- name: InstagramDataIngestionRuleVersionResponse
  property_count: 12
  slug: genesys-instagram-data-ingestion-rule-version-response
- name: IntegrationConfiguration
  property_count: 8
  slug: genesys-integration-configuration
- name: Integration
  property_count: 9
  slug: genesys-integration
- name: IntegrationType
  property_count: 24
  slug: genesys-integration-type
- name: IntentsCategory
  property_count: 5
  slug: genesys-intents-category
- name: IpAddressRangeListing
  property_count: 1
  slug: genesys-ip-address-range-listing
- name: IVR
  property_count: 18
  slug: genesys-ivr
- name: JourneyAggregationQuery
  property_count: 9
  slug: genesys-journey-aggregation-query
- name: JourneyAsyncAggregationQuery
  property_count: 10
  slug: genesys-journey-async-aggregation-query
- name: JsonNodeSearchResponse
  property_count: 10
  slug: genesys-json-node-search-response
- name: KnowledgeBase
  property_count: 12
  slug: genesys-knowledge-base
- name: KnowledgeDocumentFeedbackResponse
  property_count: 16
  slug: genesys-knowledge-document-feedback-response
- name: KnowledgeDocumentFeedback
  property_count: 16
  slug: genesys-knowledge-document-feedback
- name: KnowledgeDocumentResponse
  property_count: 22
  slug: genesys-knowledge-document-response
- name: KnowledgeDocumentSearchRequest
  property_count: 18
  slug: genesys-knowledge-document-search-request
- name: KnowledgeGuestDocumentResponse
  property_count: 17
  slug: genesys-knowledge-guest-document-response
- name: LanguageEntityListing
  property_count: 10
  slug: genesys-language-entity-listing
- name: Language
  property_count: 6
  slug: genesys-language
- name: LanguageSupportResponse
  property_count: 1
  slug: genesys-language-support-response
- name: LearningCoverArtUploadUrlRequest
  property_count: 5
  slug: genesys-learning-cover-art-upload-url-request
- name: LearningModule
  property_count: 27
  slug: genesys-learning-module
- name: LibraryEntityListing
  property_count: 10
  slug: genesys-library-entity-listing
- name: Library
  property_count: 8
  slug: genesys-library
- name: LicenseBatchAssignmentRequest
  property_count: 1
  slug: genesys-license-batch-assignment-request
- name: LicenseDefinition
  property_count: 6
  slug: genesys-license-definition
- name: LicenseOrgToggle
  property_count: 2
  slug: genesys-license-org-toggle
- name: LicenseUpdateStatus
  property_count: 3
  slug: genesys-license-update-status
- name: LicenseUser
  property_count: 3
  slug: genesys-license-user
- name: LimitChangeRequestDetails
  property_count: 14
  slug: genesys-limit-change-request-details
- name: LimitChangeRequestsEntityListing
  property_count: 4
  slug: genesys-limit-change-requests-entity-listing
- name: Line
  property_count: 22
  slug: genesys-line
- name: LocationCreateDefinition
  property_count: 8
  slug: genesys-location-create-definition
- name: LocationDefinition
  property_count: 16
  slug: genesys-location-definition
- name: LocationEntityListing
  property_count: 10
  slug: genesys-location-entity-listing
- name: LocationSearchRequest
  property_count: 7
  slug: genesys-location-search-request
- name: LocationUpdateDefinition
  property_count: 8
  slug: genesys-location-update-definition
- name: LocationsSearchResponse
  property_count: 9
  slug: genesys-locations-search-response
- name: LogCaptureDownloadExecutionResponse
  property_count: 6
  slug: genesys-log-capture-download-execution-response
- name: LogCaptureQueryRequest
  property_count: 3
  slug: genesys-log-capture-query-request
- name: LogCaptureQueryResponse
  property_count: 3
  slug: genesys-log-capture-query-response
- name: LogCaptureUserConfigurationListing
  property_count: 3
  slug: genesys-log-capture-user-configuration-listing
- name: LogCaptureUserConfigurationResponse
  property_count: 4
  slug: genesys-log-capture-user-configuration-response
- name: LogCaptureUserConfiguration
  property_count: 5
  slug: genesys-log-capture-user-configuration
- name: MaskingRuleListing
  property_count: 1
  slug: genesys-masking-rule-listing
- name: MaskingRule
  property_count: 11
  slug: genesys-masking-rule
- name: MaskingRuleValidateRequest
  property_count: 2
  slug: genesys-masking-rule-validate-request
- name: MaskingRuleValidateResponse
  property_count: 3
  slug: genesys-masking-rule-validate-response
- name: MessagingCampaign
  property_count: 21
  slug: genesys-messaging-campaign
- name: MessagingConfigListing
  property_count: 10
  slug: genesys-messaging-config-listing
- name: MessagingSettingDefaultRequest
  property_count: 1
  slug: genesys-messaging-setting-default-request
- name: MessagingSettingRequest
  property_count: 5
  slug: genesys-messaging-setting-request
- name: MessagingSetting
  property_count: 10
  slug: genesys-messaging-setting
- name: MinerExecuteRequest
  property_count: 6
  slug: genesys-miner-execute-request
- name: Miner
  property_count: 24
  slug: genesys-miner
- name: MinerTopic
  property_count: 9
  slug: genesys-miner-topic
- name: ModifiableRuleProperties
  property_count: 9
  slug: genesys-modifiable-rule-properties
- name: NluDomain
  property_count: 9
  slug: genesys-nlu-domain
- name: NluDomainVersion
  property_count: 16
  slug: genesys-nlu-domain-version
- name: Note
  property_count: 10
  slug: genesys-note
- name: NuanceBot
  property_count: 13
  slug: genesys-nuance-bot
- name: OAuthAuthorization
  property_count: 11
  slug: genesys-oauth-authorization
- name: OAuthClientEntityListing
  property_count: 10
  slug: genesys-oauth-client-entity-listing
- name: OAuthClientRequest
  property_count: 10
  slug: genesys-oauth-client-request
- name: OAuthClient
  property_count: 17
  slug: genesys-oauth-client
- name: OrgAuthSettings
  property_count: 7
  slug: genesys-org-auth-settings
- name: OrganizationCallMetrics
  property_count: 9
  slug: genesys-organization-call-metrics
- name: OrganizationFeatures
  property_count: 13
  slug: genesys-organization-features
- name: OrganizationLink
  property_count: 5
  slug: genesys-organization-link
- name: OrganizationPresence
  property_count: 11
  slug: genesys-organization-presence
- name: OrganizationPublicApiUsageQueryRequest
  property_count: 10
  slug: genesys-organization-public-api-usage-query-request
- name: Organization
  property_count: 15
  slug: genesys-organization
- name: OrphanRecording
  property_count: 16
  slug: genesys-orphan-recording
- name: Page
  property_count: 8
  slug: genesys-page
- name: ParsedCertificate
  property_count: 1
  slug: genesys-parsed-certificate
- name: PatchActionMap
  property_count: 20
  slug: genesys-patch-action-map
- name: Phone
  property_count: 27
  slug: genesys-phone
- name: PolicyAttributeSet
  property_count: 5
  slug: genesys-policy-attribute-set
- name: PostTextRequest
  property_count: 14
  slug: genesys-post-text-request
- name: PostTextResponse
  property_count: 10
  slug: genesys-post-text-response
- name: Program
  property_count: 12
  slug: genesys-program
- name: PublishScriptRequestData
  property_count: 2
  slug: genesys-publish-script-request-data
- name: PureEngage
  property_count: 20
  slug: genesys-pure-engage
- name: PushDeviceInsertRequest
  property_count: 4
  slug: genesys-push-device-insert-request
- name: PushDeviceUpdateRequest
  property_count: 2
  slug: genesys-push-device-update-request
- name: QueueRequest
  property_count: 41
  slug: genesys-queue-request
- name: Queue
  property_count: 41
  slug: genesys-queue
- name: RecognitionBase
  property_count: 10
  slug: genesys-recognition-base
- name: Recognition
  property_count: 12
  slug: genesys-recognition
- name: Recognitions
  property_count: 5
  slug: genesys-recognitions
- name: RecordingJob
  property_count: 14
  slug: genesys-recording-job
- name: RecordingJobsQuery
  property_count: 13
  slug: genesys-recording-jobs-query
- name: RecordingMetadata
  property_count: 22
  slug: genesys-recording-metadata
- name: Recording
  property_count: 35
  slug: genesys-recording
- name: ReportingExportJobRequest
  property_count: 21
  slug: genesys-reporting-export-job-request
- name: ReportingExportJobResponse
  property_count: 34
  slug: genesys-reporting-export-job-response
- name: ResponseAsset
  property_count: 12
  slug: genesys-response-asset
- name: ResponseAssetSearchRequest
  property_count: 5
  slug: genesys-response-asset-search-request
- name: ResponseEntityListing
  property_count: 10
  slug: genesys-response-entity-listing
- name: Response
  property_count: 16
  slug: genesys-response
- name: Room
  property_count: 11
  slug: genesys-room
- name: RoomUpdateRequest
  property_count: 4
  slug: genesys-room-update-request
- name: ScheduleGroup
  property_count: 17
  slug: genesys-schedule-group
- name: Schedule
  property_count: 16
  slug: genesys-schedule
- name: ScheduledTrigger
  property_count: 8
  slug: genesys-scheduled-trigger
- name: SchemaQuantityLimits
  property_count: 16
  slug: genesys-schema-quantity-limits
- name: ScimConfigResourceType
  property_count: 8
  slug: genesys-scim-config-resource-type
- name: ScimGroupListResponse
  property_count: 5
  slug: genesys-scim-group-list-response
- name: ScimServiceProviderConfig
  property_count: 10
  slug: genesys-scim-service-provider-config
- name: ScimV2CreateUser
  property_count: 13
  slug: genesys-scim-v2-create-user
- name: ScimV2Group
  property_count: 6
  slug: genesys-scim-v2-group
- name: ScimV2User
  property_count: 15
  slug: genesys-scim-v2-user
- name: ScreenMonitorSettings
  property_count: 2
  slug: genesys-screen-monitor-settings
- name: ScreenMonitoringDetails
  property_count: 1
  slug: genesys-screen-monitoring-details
- name: ScreenMonitoringSessionEntityListing
  property_count: 1
  slug: genesys-screen-monitoring-session-entity-listing
- name: ScreenMonitoringSession
  property_count: 8
  slug: genesys-screen-monitoring-session
- name: ScreenMonitoringUserDetailsEntityListing
  property_count: 1
  slug: genesys-screen-monitoring-user-details-entity-listing
- name: ScriptEntityListing
  property_count: 11
  slug: genesys-script-entity-listing
- name: Script
  property_count: 15
  slug: genesys-script
- name: SearchRequest
  property_count: 10
  slug: genesys-search-request
- name: SelfAgentGreeting
  property_count: 6
  slug: genesys-self-agent-greeting
- name: SentimentFeedback
  property_count: 6
  slug: genesys-sentiment-feedback
- name: ServerDate
  property_count: 1
  slug: genesys-server-date
- name: Session
  property_count: 51
  slug: genesys-session
- name: Share
  property_count: 11
  slug: genesys-share
- name: SignedData
  property_count: 1
  slug: genesys-signed-data
- name: SipSearchResult
  property_count: 8
  slug: genesys-sip-search-result
- name: SIPSearchPublicRequest
  property_count: 10
  slug: genesys-sipsearch-public-request
- name: Site
  property_count: 31
  slug: genesys-site
- name: SmsPhoneNumber
  property_count: 28
  slug: genesys-sms-phone-number
- name: SocialMediaAsyncAggregationQuery
  property_count: 7
  slug: genesys-social-media-async-aggregation-query
- name: StaCategory
  property_count: 10
  slug: genesys-sta-category
- name: StartScreenMonitorResponseBody
  property_count: 1
  slug: genesys-start-screen-monitor-response-body
- name: StationEntityListing
  property_count: 11
  slug: genesys-station-entity-listing
- name: Station
  property_count: 16
  slug: genesys-station
- name: SuggestSearchRequest
  property_count: 3
  slug: genesys-suggest-search-request
- name: SummarySetting
  property_count: 18
  slug: genesys-summary-setting
- name: SupportedContentListing
  property_count: 10
  slug: genesys-supported-content-listing
- name: SupportedContent
  property_count: 9
  slug: genesys-supported-content
- name: SurveyAggregationQuery
  property_count: 9
  slug: genesys-survey-aggregation-query
- name: SurveyAsyncAggregationQuery
  property_count: 10
  slug: genesys-survey-async-aggregation-query
- name: TeamActivityQuery
  property_count: 4
  slug: genesys-team-activity-query
- name: TeamActivityResponse
  property_count: 2
  slug: genesys-team-activity-response
- name: TeamMemberAddListingResponse
  property_count: 2
  slug: genesys-team-member-add-listing-response
- name: Team
  property_count: 8
  slug: genesys-team
- name: TeamSearchRequest
  property_count: 6
  slug: genesys-team-search-request
- name: TeamsSearchResponse
  property_count: 9
  slug: genesys-teams-search-response
- name: TextBotFlowLaunchRequest
  property_count: 6
  slug: genesys-text-bot-flow-launch-request
- name: TextBotFlowLaunchResponse
  property_count: 1
  slug: genesys-text-bot-flow-launch-response
- name: TextBotFlowTurnRequest
  property_count: 5
  slug: genesys-text-bot-flow-turn-request
- name: TextBotFlowTurnResponse
  property_count: 7
  slug: genesys-text-bot-flow-turn-response
- name: TimeOffRequestResponse
  property_count: 25
  slug: genesys-time-off-request-response
- name: TimeZoneEntityListing
  property_count: 10
  slug: genesys-time-zone-entity-listing
- name: TokenInfo
  property_count: 6
  slug: genesys-token-info
- name: Topic
  property_count: 16
  slug: genesys-topic
- name: TranscriptSearchRequest
  property_count: 8
  slug: genesys-transcript-search-request
- name: Trigger
  property_count: 11
  slug: genesys-trigger
- name: Trunk
  property_count: 29
  slug: genesys-trunk
- name: TrustCreate
  property_count: 5
  slug: genesys-trust-create
- name: TrustGroup
  property_count: 18
  slug: genesys-trust-group
- name: TrustRequest
  property_count: 7
  slug: genesys-trust-request
- name: TrustUser
  property_count: 39
  slug: genesys-trust-user
- name: TrusteeAuditQueryRequest
  property_count: 7
  slug: genesys-trustee-audit-query-request
- name: TrusteeBillingOverview
  property_count: 17
  slug: genesys-trustee-billing-overview
- name: Trustee
  property_count: 10
  slug: genesys-trustee
- name: UnifiedCommunicationsIntegration
  property_count: 14
  slug: genesys-unified-communications-integration
- name: UpdateCoachingAppointmentRequest
  property_count: 12
  slug: genesys-update-coaching-appointment-request
- name: UpdateGuideVersion
  property_count: 4
  slug: genesys-update-guide-version
- name: UpdateScheduledTriggerRequest
  property_count: 6
  slug: genesys-update-scheduled-trigger-request
- name: UpdateTriggerRequest
  property_count: 9
  slug: genesys-update-trigger-request
- name: UploadUrlRequest
  property_count: 5
  slug: genesys-upload-url-request
- name: UrlResponse
  property_count: 1
  slug: genesys-url-response
- name: UserChatSettingsPost
  property_count: 3
  slug: genesys-user-chat-settings-post
- name: UserDevice
  property_count: 10
  slug: genesys-user-device
- name: UserLicensesEntityListing
  property_count: 5
  slug: genesys-user-licenses-entity-listing
- name: UserMe
  property_count: 56
  slug: genesys-user-me
- name: UserPresence
  property_count: 10
  slug: genesys-user-presence
- name: UserQueue
  property_count: 41
  slug: genesys-user-queue
- name: UserRecordingEntityListing
  property_count: 10
  slug: genesys-user-recording-entity-listing
- name: UserRecording
  property_count: 12
  slug: genesys-user-recording
- name: UserScheduleAdherence
  property_count: 24
  slug: genesys-user-schedule-adherence
- name: User
  property_count: 39
  slug: genesys-user
- name: UserSearchRequest
  property_count: 9
  slug: genesys-user-search-request
- name: UserSettingsForChat
  property_count: 4
  slug: genesys-user-settings-for-chat
- name: UsersRulesCreateRuleRequest
  property_count: 4
  slug: genesys-users-rules-create-rule-request
- name: UsersRulesDependentList
  property_count: 10
  slug: genesys-users-rules-dependent-list
- name: UsersRulesDependent
  property_count: 8
  slug: genesys-users-rules-dependent
- name: UsersRulesRuleList
  property_count: 10
  slug: genesys-users-rules-rule-list
- name: UsersRulesRule
  property_count: 13
  slug: genesys-users-rules-rule
- name: UsersRulesRuleSettings
  property_count: 2
  slug: genesys-users-rules-rule-settings
- name: VoicemailGroupPolicy
  property_count: 15
  slug: genesys-voicemail-group-policy
- name: VoicemailMailboxInfo
  property_count: 13
  slug: genesys-voicemail-mailbox-info
- name: VoicemailMessage
  property_count: 21
  slug: genesys-voicemail-message
- name: VoicemailOrganizationPolicy
  property_count: 11
  slug: genesys-voicemail-organization-policy
- name: VoicemailUserPolicy
  property_count: 5
  slug: genesys-voicemail-user-policy
- name: VoicemailsSearchResponse
  property_count: 9
  slug: genesys-voicemails-search-response
- name: WebChatDeployment
  property_count: 10
  slug: genesys-web-chat-deployment
- name: WebChatGuestMediaRequest
  property_count: 7
  slug: genesys-web-chat-guest-media-request
- name: WebChatMemberInfo
  property_count: 13
  slug: genesys-web-chat-member-info
- name: WebChatMessage
  property_count: 8
  slug: genesys-web-chat-message
- name: WebChatTyping
  property_count: 4
  slug: genesys-web-chat-typing
- name: WebDeploymentActiveConfigurationOnDeployment
  property_count: 2
  slug: genesys-web-deployment-active-configuration-on-deployment
- name: WebDeploymentConfigurationVersion
  property_count: 23
  slug: genesys-web-deployment-configuration-version
- name: WebDeployment
  property_count: 15
  slug: genesys-web-deployment
- name: WebDeploymentsOAuthExchangeRequest
  property_count: 3
  slug: genesys-web-deployments-oauth-exchange-request
- name: WebEventResponse
  property_count: 18
  slug: genesys-web-event-response
- name: WebMessagingMessageEntityList
  property_count: 5
  slug: genesys-web-messaging-message-entity-list
- name: WhatsAppIntegration
  property_count: 19
  slug: genesys-whats-app-integration
- name: WidgetDeploymentEntityListing
  property_count: 3
  slug: genesys-widget-deployment-entity-listing
- name: WidgetDeployment
  property_count: 10
  slug: genesys-widget-deployment
- name: WorkPlan
  property_count: 36
  slug: genesys-work-plan
- name: WorkPlanValidationRequest
  property_count: 35
  slug: genesys-work-plan-validation-request
- name: Workitem
  property_count: 37
  slug: genesys-workitem
- name: WorkitemUpdate
  property_count: 24
  slug: genesys-workitem-update
- name: WorkitemVersion
  property_count: 38
  slug: genesys-workitem-version
- name: WorkspaceMember
  property_count: 9
  slug: genesys-workspace-member
- name: Workspace
  property_count: 12
  slug: genesys-workspace
- name: WorktypeCreate
  property_count: 20
  slug: genesys-worktype-create
- name: WorktypeVersion
  property_count: 27
  slug: genesys-worktype-version
jsonld:
- class_count: 120
  name: Genesys Context
  property_count: 220
  slug: genesys-context
layout: provider
modified: '2026-07-19'
name: Genesys
nav: Providers
network: true
overview: 'Genesys publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 90 APIs, including Agent Assistants API, Agent Copilot API, Agent UI API, and 87 more. Tagged areas include Company, Software, Contact Center, Customer Experience, and CCaaS.


  The Genesys catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Genesys'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 47 more developer resources.'
plans:
- name: Genesys Plans Pricing
  plan_count: 4
  slug: genesys-plans-pricing
- name: Genesys Price Estimates
  plan_count: 0
  slug: genesys-price-estimates
random_paper: 6
rate_limits:
- limit_count: 3
  name: Genesys Rate Limits
  slug: genesys-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Genesys API Rules
  rule_count: 71
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 13
  slug: genesys-rules
scopes:
- name: Genesys Scopes
  scope_count: 135
  slug: genesys-scopes
  summary_line: 135 scopes · implicit
score:
  band: exemplar
  composite: 73.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 20.4
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 65.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.15
  coverage:
    artifact_dirs: 51
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 35.6
    contract_quality: 70.5
    developer_ergonomics: 30.7
    discoverability: 78.3
    operational_transparency: 73.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 73.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 90
    mcp: third-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: fedramp
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/genesys/genesys-2026-07-25T215607.png
security:
- kind: authentication
  name: Genesys Authentication
  slug: genesys-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Genesys Domain Security
  slug: genesys-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Genesys Vulnerability Disclosure
  slug: genesys-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Genesys Trust Center
  slug: genesys-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, ISO 27001:2022, ISO 27017:2015, ISO 27018:2019, ISO 42001:2023, PCI DSS, HIPAA, HITRUST, FedRAMP, GDPR, CCPA, LGPD, HDS
skill_count: 3
skills:
- name: inspect-routing-queues-and-members
  slug: genesys-manage-routing-queues
  url: https://artifacts.apis.io/genesys/skills/genesys-manage-routing-queues.md
- name: query-conversation-analytics
  slug: genesys-query-conversation-analytics
  url: https://artifacts.apis.io/genesys/skills/genesys-query-conversation-analytics.md
- name: subscribe-to-real-time-notifications
  slug: genesys-subscribe-notifications
  url: https://artifacts.apis.io/genesys/skills/genesys-subscribe-notifications.md
slug: genesys
tags:
- Company
- Software
- Contact Center
- Customer Experience
- CCaaS
- Telephony
- Conversational AI
- Workforce Management
- Cloud Communications
- CPaaS
- Customer Service
website: https://www.genesys.com
---
