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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote, OAuth-protected MCP Gateway (Streamable HTTP) that aggregates the MCP servers, SpecLink-converted OpenAPI tools, Agent Skills repositories and Airia-deployed agents an administrator has approv
  name: Airia MCP Gateway
  slug: airia-mcp-gateway
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Agent API from Airia — 1 operation(s) for agent.
  name: Airia Agent API
  phrasing_intents:
  - id: Agent_Get
    intent: Get the agent discovery document
    question: Where is the agent.json file that discovers my agent?
  phrasing_ops: 1
  slug: airia-agent-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentAttributeAutoFill API from Airia — 1 operation(s) for agentattributeautofill.
  name: Airia Agent Attribute Auto Fill API
  phrasing_intents:
  - id: AgentAttributeAutoFill_AutoFill2
    intent: Auto-fill an agent's attributes
    question: How do I auto-fill missing attributes on an agent?
  phrasing_ops: 1
  slug: airia-agentattributeautofill-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentCard API from Airia — 2 operation(s) for agentcard.
  name: Airia Agent Card API
  phrasing_intents:
  - id: AgentCard_GetAll
    intent: List agent cards
    question: Which agent cards exist in my project?
  - id: AgentCard_Create
    intent: Create an agent card
    question: How do I create a new agent card for a bot?
  - id: AgentCard_Get
    intent: Get an agent card
    question: What is the status of one agent card?
  phrasing_ops: 3
  slug: airia-agentcard-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentDiscovery API from Airia — 1 operation(s) for agentdiscovery.
  name: Airia Agent Discovery API
  phrasing_intents:
  - id: AgentDiscovery_GetAgentStatus2
    intent: Check an agent's discovery status
    question: Is a particular agent discoverable in my project?
  phrasing_ops: 1
  slug: airia-agentdiscovery-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentEvaluation API from Airia — 17 operation(s) for agentevaluation.
  name: Airia Agent Evaluation API
  phrasing_intents:
  - id: AgentEvaluation_Get
    intent: Get an agent evaluation
    question: How do I look up one agent evaluation by its ID?
  - id: AgentEvaluation_DeleteAgentEvaluation
    intent: Delete an agent evaluation
    question: How do I delete an agent evaluation I no longer need?
  - id: AgentEvaluation_ListAiriaEvaluators
    intent: List the evaluators available for agent evaluations
    question: Which evaluators can I choose from when setting up an agent evaluation?
  - id: AgentEvaluation_Clone
    intent: Clone an agent evaluation
    question: How do I copy an existing agent evaluation to start a new one?
  - id: AgentEvaluation_GetEvaluationsResult
    intent: List results across all agent evaluations
    question: How do I see the overall results of every agent evaluation?
  - id: AgentEvaluation_GetEvaluationTargetSummary
    intent: Summarize evaluation targets for an agent
    question: What does the evaluation target summary look like for a given agent?
  - id: AgentEvaluation_GetAggregatedResults
    intent: Get aggregated results of an evaluation job
    question: How do I get the aggregated results of an evaluation job?
  - id: AgentEvaluation_GetDetailedResults
    intent: Get detailed results of an evaluation job version
    question: How do I see the detailed results for one version of an evaluation job?
  phrasing_ops: 23
  slug: airia-agentevaluation-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentEvaluationDataset API from Airia — 1 operation(s) for agentevaluationdataset.
  name: Airia Agent Evaluation Dataset API
  phrasing_intents:
  - id: AgentEvaluationDataset_ValidateDataset
    intent: Validate an agent evaluation dataset
    question: How do I check that my agent evaluation dataset is valid before uploading it?
  phrasing_ops: 1
  slug: airia-agentevaluationdataset-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentEventTrigger API from Airia — 7 operation(s) for agenteventtrigger.
  name: Airia Agent Event Trigger API
  phrasing_intents:
  - id: AgentEventTrigger_GetAgentEventTriggers
    intent: List an agent event trigger's triggers
    question: Which agent event triggers are configured on a pipeline?
  - id: AgentEventTrigger_GetAgentEventTriggerSamplePayload
    intent: Get a sample event payload for a trigger
    question: What sample payload does an agent event trigger expect?
  - id: AgentEventTrigger_CreateAgentEventTrigger
    intent: Create an agent event trigger
    question: How do I trigger an agent when a specific event happens?
  - id: AgentEventTrigger_UpdateAgentEventTrigger
    intent: Update an agent event trigger
    question: Can I change the filters on an existing agent event trigger?
  - id: AgentEventTrigger_DeleteAgentEventTrigger
    intent: Delete an agent event trigger
    question: How do I remove an agent event trigger I no longer use?
  - id: AgentEventTrigger_TestFireAgentEventTrigger
    intent: Fire a trigger with a test payload
    question: Can I fire an agent event trigger with a test payload before it goes live?
  - id: AgentEventTrigger_GetOnDemandCatalog
    intent: List on-demand event types for triggers
    question: Which event types can I trigger an agent on-demand?
  - id: AgentEventTrigger_ExecuteAgentEventTrigger
    intent: Execute an agent event trigger
    question: Can I run an agent event trigger on demand with my own context?
  phrasing_ops: 8
  slug: airia-agenteventtrigger-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentFeedback API from Airia — 2 operation(s) for agentfeedback.
  name: Airia Agent Feedback API
  phrasing_intents:
  - id: AgentFeedback_GetFeedback2
    intent: List agent feedback
    question: What feedback have users given on my agent?
  - id: AgentFeedback_CreateFeedback2
    intent: Submit agent feedback
    question: How do I send a user's feedback about an agent execution?
  - id: AgentFeedback_GetFeedbackById2
    intent: Get one agent feedback record
    question: What comment and status are on a specific feedback record?
  - id: AgentFeedback_UpdateFeedback2
    intent: Update an agent feedback record
    question: How do I change the status or sentiment of existing agent feedback?
  - id: AgentFeedback_DeleteFeedback2
    intent: Delete agent feedback
    question: How do I remove a user's feedback on an agent?
  phrasing_ops: 5
  slug: airia-agentfeedback-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentsConfig API from Airia — 2 operation(s) for agentsconfig.
  name: Airia Agents Config API
  phrasing_intents:
  - id: AgentsConfig_GetAgent2
    intent: Get an agent's configuration
    question: What configuration is set on an agent?
  - id: AgentsConfig_ExportByIdToCsv2
    intent: Export an agent's config to CSV
    question: Can I export an agent's configuration as a CSV file?
  phrasing_ops: 2
  slug: airia-agentsconfig-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentShareableLink API from Airia — 4 operation(s) for agentshareablelink.
  name: Airia Agent Shareable Link API
  phrasing_intents:
  - id: AgentShareableLink_CreateShareableLink
    intent: Create a shareable link for a pipeline
    question: How do I generate a shareable link so users can open an agent from a pipeline?
  - id: AgentShareableLink_GetShareableLinksByPipelineId
    intent: List shareable links for a pipeline
    question: Which shareable links exist for a given pipeline?
  - id: AgentShareableLink_GetAgentTemplateByLinkIdentifier
    intent: Get the agent template behind a shareable link
    question: What agent template does a shareable link point to?
  - id: AgentShareableLink_DeactivateLink
    intent: Deactivate a shareable link
    question: How do I deactivate a shareable link so it stops working?
  phrasing_ops: 4
  slug: airia-agentshareablelink-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentSteps API from Airia — 4 operation(s) for agentsteps.
  name: Airia Agent Steps API
  phrasing_intents:
  - id: AgentSteps_GetSdkSteps
    intent: List the SDK steps available to agents
    question: Which SDK steps can an agent step use?
  - id: AgentSteps_ValidateStepParameters
    intent: Validate parameters for an agent step
    question: Can I check that a step's parameters are valid before running it?
  - id: AgentSteps_LoadOptions
    intent: Load options for an agent step
    question: What options does an agent step offer for a given method?
  - id: AgentSteps_GetOptionsRequirements
    intent: Get the options requirements for an agent step
    question: Which options does an agent step require?
  phrasing_ops: 4
  slug: airia-agentsteps-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentTrigger API from Airia — 2 operation(s) for agenttrigger.
  name: Airia Agent Trigger API
  phrasing_intents:
  - id: AgentTrigger_GetAlertTriggers
    intent: Get an alert trigger
    question: What does a specific alert trigger look like?
  - id: AgentTrigger_UpdateAlertTrigger
    intent: Update an alert trigger
    question: How do I change the allowed values on an existing alert trigger?
  - id: AgentTrigger_DeleteAlertTrigger
    intent: Delete an alert trigger
    question: How do I remove an alert trigger I no longer need?
  - id: AgentTrigger_CreateAlertTrigger
    intent: Create an alert trigger
    question: How do I create a new alert trigger for a pipeline?
  phrasing_ops: 4
  slug: airia-agenttrigger-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AiAssetMetadataAssignment API from Airia — 4 operation(s) for aiassetmetadataassignment.
  name: Airia AI Asset Metadata Assignment API
  phrasing_intents:
  - id: AiAssetMetadataAssignment_GetByAggregateId
    intent: Get an AI asset's metadata assignment by aggregate ID
    question: How do I look up the metadata assignment for an AI asset when I only have its aggregate ID?
  - id: AiAssetMetadataAssignment_GetByInternalId
    intent: Get an AI asset's metadata assignment by internal ID
    question: How do I fetch an AI asset's metadata assignment using its internal ID?
  - id: AiAssetMetadataAssignment_UpsertByAggregateId
    intent: Assign metadata to an AI asset by aggregate ID
    question: How do I set or update the metadata assignment for an AI asset by aggregate ID?
  - id: AiAssetMetadataAssignment_UpsertByInternalId
    intent: Assign metadata to an AI asset by internal ID
    question: How do I assign metadata to an AI asset using its internal ID?
  phrasing_ops: 4
  slug: airia-aiassetmetadataassignment-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AiAssetMetadataDefinition API from Airia — 2 operation(s) for aiassetmetadatadefinition.
  name: Airia AI Asset Metadata Definition API
  phrasing_intents:
  - id: AiAssetMetadataDefinition_GetByAssetType
    intent: Get AI asset metadata definitions for an asset type
    question: What metadata fields are defined for a given asset type?
  - id: AiAssetMetadataDefinition_Create
    intent: Create an AI asset metadata definition
    question: How do I add a new metadata field definition for AI assets?
  - id: AiAssetMetadataDefinition_GetById
    intent: Get an AI asset metadata definition
    question: What type and options does one metadata definition have?
  - id: AiAssetMetadataDefinition_Update
    intent: Update an AI asset metadata definition
    question: Can I change the type or options of an existing metadata definition?
  - id: AiAssetMetadataDefinition_Delete
    intent: Delete an AI asset metadata definition
    question: How do I remove a metadata definition from an asset type?
  phrasing_ops: 5
  slug: airia-aiassetmetadatadefinition-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AiAssets API from Airia — 12 operation(s) for aiassets.
  name: Airia AI Assets API
  phrasing_intents:
  - id: AiAssets_GetFilteredAiAssets
    intent: List AI assets matching filters
    question: Which AI models were added to a project in a date range?
  - id: AiAssets_GetAssetWithUsage
    intent: Get an AI asset with its usage
    question: How do I see how much an AI asset has been used?
  - id: AiAssets_GetUnifiedAgent
    intent: Get a unified agent
    question: What does a unified agent look like?
  - id: AiAssets_GetConsolidatedApplications
    intent: List consolidated applications
    question: What consolidated applications exist across my AI assets?
  - id: AiAssets_GetConsolidatedApplication
    intent: Get a consolidated application
    question: How do I view one consolidated application?
  - id: AiAssets_BindConsolidatedApplication
    intent: Bind a consolidated application
    question: How do I attach an internal application to a consolidated application?
  - id: AiAssets_UnbindConsolidatedApplication
    intent: Unbind a consolidated application
    question: How do I detach an internal application from a consolidated application?
  - id: AiAssets_GetAssetIdByInternalId
    intent: Find an AI asset by internal ID
    question: How do I find an AI asset's asset ID from its internal ID?
  phrasing_ops: 13
  slug: airia-aiassets-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Alert API from Airia — 11 operation(s) for alert.
  name: Airia Alert API
  phrasing_intents:
  - id: Alert_HasUnread2
    intent: Check whether I have unread alerts
    question: Do I have any unread alerts right now?
  - id: Alert_Paging2
    intent: Page through all tab alerts
    question: How do I page through the alert list?
  - id: Alert_Paging4
    intent: List alerts in a tab category page by page
    question: How do I see the alerts under one specific tab category?
  - id: Alert_IsRead2
    intent: Mark an alert read or unread
    question: How do I mark an alert read after viewing it?
  - id: Alert_IsActed2
    intent: Report an action on an alert
    question: How do I record that I acted on an alert?
  - id: Alert_MarkAllAsRead2
    intent: Mark all my alerts as read
    question: How do I mark every alert I have as read?
  - id: Alert_Close2
    intent: Close a single alert
    question: How do I close one alert?
  - id: Alert_CloseAll2
    intent: Close all my alerts
    question: How do I close every alert I have?
  phrasing_ops: 11
  slug: airia-alert-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Artifact API from Airia — 6 operation(s) for artifact.
  name: Airia Artifact API
  phrasing_intents:
  - id: Artifact_GetArtifacts
    intent: List artifacts across conversations
    question: Which artifacts have been saved across my conversations?
  - id: Artifact_CreateArtifact
    intent: Save an artifact from a message
    question: How do I save a message from a conversation as an artifact?
  - id: Artifact_GetArtifactById
    intent: Get one artifact by message
    question: Can I fetch a single artifact from a message in a conversation?
  - id: Artifact_DeleteArtifact
    intent: Delete an artifact from a message
    question: How do I delete an artifact I saved from a message?
  - id: Artifact_GetArtifactsByConversationId
    intent: List artifacts in a conversation
    question: Which artifacts have been saved in one conversation?
  - id: Artifact_RecoverArtifactsForConversation
    intent: Recover deleted artifacts in a conversation
    question: How do I restore artifacts I deleted from a conversation?
  - id: Artifact_UpdateArtifact
    intent: Rename or edit an artifact
    question: Can I rename an artifact I already saved?
  - id: Artifact_BookmarkArtifact
    intent: Bookmark an artifact
    question: How do I bookmark an artifact I saved?
  phrasing_ops: 9
  slug: airia-artifact-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AssessmentTemplates API from Airia — 7 operation(s) for assessmenttemplates.
  name: Airia Assessment Templates API
  phrasing_intents:
  - id: AssessmentTemplates_GetTemplates2
    intent: List assessment templates
    question: Which governance assessment templates are available?
  - id: AssessmentTemplates_Create2
    intent: Create an assessment template
    question: How do I create a new governance assessment template?
  - id: AssessmentTemplates_GetById2
    intent: Get an assessment template
    question: What does one assessment template contain?
  - id: AssessmentTemplates_Update2
    intent: Update an assessment template
    question: Can I rename an assessment template?
  - id: AssessmentTemplates_Delete2
    intent: Delete an assessment template
    question: How do I delete an assessment template?
  - id: AssessmentTemplates_GetVersions2
    intent: List an assessment template's versions
    question: What versions exist for an assessment template?
  - id: AssessmentTemplates_GetVersionById2
    intent: Get one version of a template
    question: Can I view a specific version of an assessment template?
  - id: AssessmentTemplates_UpdateDraft2
    intent: Edit a draft version of a template
    question: Can I edit the questions in a draft template?
  phrasing_ops: 12
  slug: airia-assessmenttemplates-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AssetAssessments API from Airia — 5 operation(s) for assetassessments.
  name: Airia Asset Assessments API
  phrasing_intents:
  - id: AssetAssessments_GetByAsset
    intent: List an asset's assessments
    question: What assessments have been run against a given asset?
  - id: AssetAssessments_Create
    intent: Start an assessment on an asset
    question: How do I kick off a new assessment for an asset?
  - id: AssetAssessments_GetSuggestedTemplates
    intent: Suggest assessment templates for an asset
    question: Which assessment templates does the platform suggest for an asset?
  - id: AssetAssessments_GetById
    intent: Get an asset assessment
    question: What are the details of one assessment on an asset?
  - id: AssetAssessments_Update
    intent: Update an asset assessment
    question: How do I change the status or approver of an asset assessment?
  - id: AssetAssessments_AutoComplete
    intent: Auto-complete an assessment
    question: Can the platform fill in missing answers on an assessment automatically?
  - id: AssetAssessments_Rerun
    intent: Rerun an assessment
    question: How do I re-run an assessment that failed?
  phrasing_ops: 7
  slug: airia-assetassessments-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AssetDiscovery API from Airia — 1 operation(s) for assetdiscovery.
  name: Airia Asset Discovery API
  phrasing_intents:
  - id: AssetDiscovery_GetAgentsToGovern2
    intent: List agents to govern
    question: Which agents are set up to be governed?
  phrasing_ops: 1
  slug: airia-assetdiscovery-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Assistants API from Airia — 2 operation(s) for assistants.
  name: Airia Assistants API
  phrasing_intents:
  - id: Assistants_GetById
    intent: Get an assistant
    question: How do I look up an assistant's details by ID?
  - id: Assistants_Update
    intent: Update an assistant
    question: Can I rename an assistant or change its icon?
  - id: Assistants_DeleteAssistant
    intent: Delete an assistant
    question: How do I delete an assistant I no longer use?
  - id: Assistants_Create
    intent: Create an assistant
    question: How do I create a new assistant with a prompt?
  phrasing_ops: 4
  slug: airia-assistants-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Attachments API from Airia — 5 operation(s) for attachments.
  name: Airia Attachments API
  phrasing_intents:
  - id: Attachments_UploadFile2
    intent: Upload a file for processing
    question: How do I upload a file so it can be processed later?
  - id: Attachments_UploadFileForOnDemandProcessing2
    intent: Upload a file for on-demand processing
    question: Can I upload a file and choose the PDF parser it uses when processed?
  - id: Attachments_DeleteFile2
    intent: Delete an uploaded file
    question: How do I delete a file I uploaded?
  - id: Attachments_RefreshSignedUrl2
    intent: Get a fresh signed URL for an uploaded file
    question: How do I get a new signed URL for a file I uploaded?
  - id: Attachments_GetFileLink2
    intent: Get the download link for an uploaded file
    question: Where do I get the download link for a file I uploaded?
  phrasing_ops: 5
  slug: airia-attachments-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AttackPaths API from Airia — 5 operation(s) for attackpaths.
  name: Airia Attack Paths API
  phrasing_intents:
  - id: AttackPaths_GetGraph
    intent: Get the attack path graph
    question: Can I pull the current attack path graph?
  - id: AttackPaths_Refresh
    intent: Refresh the attack path graph
    question: How do I force a refresh of the attack path graph?
  - id: AttackPaths_GetRuns
    intent: List attack path runs
    question: Which attack path runs have been done?
  - id: AttackPaths_GetRunGraph
    intent: Get an attack path run's graph
    question: Can I see the graph for one attack path run?
  - id: AttackPaths_GetDiff
    intent: Get the attack path diff
    question: What changed between attack path runs?
  phrasing_ops: 5
  slug: airia-attackpaths-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The BillingExecutions API from Airia — 3 operation(s) for billingexecutions.
  name: Airia Billing Executions API
  phrasing_intents:
  - id: BillingExecutions_GetBillingExecutions2
    intent: List billing executions
    question: How do I see every billing execution for a user?
  - id: BillingExecutions_GetBillingSummary2
    intent: Summarize billing executions
    question: What is the total billing summary for a user?
  - id: BillingExecutions_GetTotalConsumption2
    intent: Get total consumption
    question: How much has a user consumed overall?
  phrasing_ops: 3
  slug: airia-billingexecutions-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Branding API from Airia — 1 operation(s) for branding.
  name: Airia Branding API
  phrasing_intents:
  - id: Branding_Get
    intent: Get branding settings for an app type
    question: What logo and colors are set for the web app?
  - id: Branding_Create
    intent: Create branding settings for an app type
    question: How do I set up branding for a new app type?
  - id: Branding_Update
    intent: Update branding settings for an app type
    question: How do I change the logo or colors for the web app?
  - id: Branding_Delete
    intent: Delete branding settings for an app type
    question: How do I remove branding from an app type?
  phrasing_ops: 4
  slug: airia-branding-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The BudgetEvaluationFeed API from Airia — 3 operation(s) for budgetevaluationfeed.
  name: Airia Budget Evaluation Feed API
  phrasing_intents:
  - id: BudgetEvaluationFeed_GetByTransaction2
    intent: Get budget evaluation results by transaction
    question: How do I see budget evaluation results for specific transactions?
  - id: BudgetEvaluationFeed_GetByEvaluation2
    intent: Get budget evaluation results by evaluation
    question: How do I see budget evaluation results by evaluation?
  - id: BudgetEvaluationFeed_GetSpendChart2
    intent: Get a budget spend chart
    question: How do I chart budget spend over time?
  phrasing_ops: 3
  slug: airia-budgetevaluationfeed-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The BuildWithAiSeeding API from Airia — 6 operation(s) for buildwithaiseeding.
  name: Airia Build With AI Seeding API
  phrasing_intents:
  - id: BuildWithAiSeeding_StartSeedingAll2
    intent: Start AI seeding across all projects
    question: How do I kick off AI seeding for every project at once?
  - id: BuildWithAiSeeding_StartSeeding2
    intent: Start AI seeding for a project type
    question: How do I start AI seeding for a specific project type?
  - id: BuildWithAiSeeding_GetProgress2
    intent: Get progress of a build with AI seeding
    question: How far along is the build with AI seeding?
  - id: BuildWithAiSeeding_GetAllProjectsStatus2
    intent: Get AI seeding status for all projects
    question: What is the seeding status of every project right now?
  - id: BuildWithAiSeeding_GetStatus2
    intent: Get the status of a build with AI seeding
    question: Is my build with AI seeding finished?
  - id: BuildWithAiSeeding_DisableProjectType2
    intent: Disable AI seeding for a project type
    question: How do I stop AI seeding for one project type?
  phrasing_ops: 6
  slug: airia-buildwithaiseeding-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ChangeRequestGroups API from Airia — 4 operation(s) for changerequestgroups.
  name: Airia Change Request Groups API
  phrasing_intents:
  - id: ChangeRequestGroups_Create2
    intent: Create a change request group
    question: How do I group several change variants into one governance group?
  - id: ChangeRequestGroups_Get2
    intent: Get a change request group
    question: What variants are in a change request group?
  - id: ChangeRequestGroups_PromoteVariant2
    intent: Promote a variant in a change request group
    question: How do I promote one variant of a change request group to the next stage?
  - id: ChangeRequestGroups_DiscardGroup2
    intent: Discard a change request group
    question: How do I discard a change request group I no longer need?
  phrasing_ops: 4
  slug: airia-changerequestgroups-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ChangeScenarios API from Airia — 12 operation(s) for changescenarios.
  name: Airia Change Scenarios API
  phrasing_intents:
  - id: ChangeScenarios_List2
    intent: List change scenarios
    question: Which change scenarios exist for a use case?
  - id: ChangeScenarios_Create2
    intent: Create a change scenario
    question: How do I register a change scenario for an asset?
  - id: ChangeScenarios_GetSummary2
    intent: Summarize change scenarios
    question: How many change scenarios are in progress?
  - id: ChangeScenarios_Get2
    intent: Get a change scenario
    question: What are the details of one change scenario?
  - id: ChangeScenarios_Update2
    intent: Update a change scenario
    question: Can I change the owner or due date of a change scenario?
  - id: ChangeScenarios_GetV2
    intent: Get a change scenario (v2)
    question: Is there a v2 endpoint for retrieving a change scenario?
  - id: ChangeScenarios_Transition2
    intent: Move a change scenario to a status
    question: How do I advance a change scenario to its next status?
  - id: ChangeScenarios_Adopt2
    intent: Adopt a change scenario
    question: How do I adopt a change scenario so it becomes active?
  phrasing_ops: 14
  slug: airia-changescenarios-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ChatSpaces API from Airia — 19 operation(s) for chatspaces.
  name: Airia Chat Spaces API
  phrasing_intents:
  - id: ChatSpaces_PaginatedSpaces
    intent: List chat spaces
    question: Which chat spaces do I have access to?
  - id: ChatSpaces_PaginatedInvitedSpaces
    intent: List chat spaces invited to
    question: Which chat spaces have invited me?
  - id: ChatSpaces_PaginatedSpacesByTenant
    intent: List chat spaces for a tenant
    question: Can I list chat spaces for a specific tenant?
  - id: ChatSpaces_Space
    intent: Get a chat space
    question: How do I look up one chat space by id?
  - id: ChatSpaces_GetChatSpaceForGuest
    intent: Get a chat space for a guest
    question: How does a guest open a chat space?
  - id: ChatSpaces_NewSpace
    intent: Start creating a new chat space
    question: How do I begin creating a new chat space?
  - id: ChatSpaces_CreateSpace
    intent: Create a chat space
    question: How do I create a chat space?
  - id: ChatSpaces_RegisterUser
    intent: Register a user in a chat space
    question: How do I register a user in a chat space by code?
  phrasing_ops: 19
  slug: airia-chatspaces-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Classification API from Airia — 2 operation(s) for classification.
  name: Airia Classification API
  phrasing_intents:
  - id: Classification_GetAllClassification
    intent: List classification types
    question: What classification types are available?
  - id: Classification_CreateClassification
    intent: Create a classification type
    question: How do I add a new classification type?
  - id: Classification_UpdateClassification
    intent: Update a classification type
    question: How do I rename an existing classification type?
  - id: Classification_DeleteClassification
    intent: Delete a classification type
    question: How do I remove a classification type?
  phrasing_ops: 4
  slug: airia-classification-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ClassificationAssignment API from Airia — 3 operation(s) for classificationassignment.
  name: Airia Classification Assignment API
  phrasing_intents:
  - id: ClassificationAssignment_GetAll
    intent: List classification assignments
    question: Which classification assignments exist across my tenant?
  - id: ClassificationAssignment_Create
    intent: Assign a classification to an asset
    question: How do I classify an asset with a label?
  - id: ClassificationAssignment_GetByAssetId
    intent: Get an asset's classification assignment
    question: What classification is assigned to a given asset?
  - id: ClassificationAssignment_Update
    intent: Change an asset's classification assignment
    question: How do I reclassify an asset?
  - id: ClassificationAssignment_Delete
    intent: Delete a classification assignment
    question: How do I remove a classification assignment?
  phrasing_ops: 5
  slug: airia-classificationassignment-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ClassificationLabel API from Airia — 2 operation(s) for classificationlabel.
  name: Airia Classification Label API
  phrasing_intents:
  - id: ClassificationLabel_GetAllClassificationLabels
    intent: List classification labels
    question: What classification labels are defined in my Airia account?
  - id: ClassificationLabel_CreateClassificationLabel
    intent: Create a classification label
    question: How do I add a new label like Confidential to classification?
  - id: ClassificationLabel_UpdateClassificationLabel
    intent: Rename a classification label
    question: Can I rename an existing classification label?
  - id: ClassificationLabel_DeleteClassificationLabel
    intent: Delete a classification label
    question: How do I remove a classification label I no longer use?
  phrasing_ops: 4
  slug: airia-classificationlabel-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ClaudeCodeOtelIngest API from Airia — 3 operation(s) for claudecodeotelingest.
  name: Airia Claude Code Otel Ingest API
  phrasing_intents:
  - id: ClaudeCodeOtelIngest_Ingest
    intent: Ingest OpenTelemetry traces
    question: How do I send OpenTelemetry traces from my agent to Claude?
  - id: ClaudeCodeOtelIngest_Ingest2
    intent: Ingest logs into Claude
    question: Can Claude read my agent's logs?
  - id: ClaudeCodeOtelIngest_IngestMetrics
    intent: Ingest metrics into Claude
    question: How do I send metrics for my agent to Claude?
  phrasing_ops: 3
  slug: airia-claudecodeotelingest-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The CodeScanner API from Airia — 8 operation(s) for codescanner.
  name: Airia Code Scanner API
  phrasing_intents:
  - id: CodeScanner_ReceiveScanResults2
    intent: Report a completed code scan
    question: How do I send a completed code scan result back to the scanner?
  - id: CodeScanner_GetRepositories2
    intent: List repositories scanned by the code scanner
    question: Which repositories have been scanned by the code scanner?
  - id: CodeScanner_GetExecutionById2
    intent: Get a single scan execution
    question: What was the outcome of one specific code scan execution?
  - id: CodeScanner_GetExecutionsByRepositoryId2
    intent: List scan executions for a repository
    question: Which code scans have run on a particular repository?
  - id: CodeScanner_GetExecutionsByFingerprint2
    intent: List scan executions for a fingerprint
    question: Which scans produced a given fingerprint?
  - id: CodeScanner_GetFindingsByExecutionId2
    intent: List findings from a scan execution
    question: What findings did one code scan produce?
  - id: CodeScanner_GetFindingStatistics2
    intent: Get finding statistics for a scan
    question: What are the finding counts for a code scan?
  - id: CodeScanner_GetRelatedFindings2
    intent: Find findings related to one finding
    question: Which other findings are related to a given finding?
  phrasing_ops: 8
  slug: airia-codescanner-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ComingSoonInterest API from Airia — 1 operation(s) for comingsooninterest.
  name: Airia Coming Soon Interest API
  phrasing_intents:
  - id: ComingSoonInterest_RecordInterest2
    intent: Record interest in a coming soon item
    question: How do I record that a user is interested in a coming soon product?
  phrasing_ops: 1
  slug: airia-comingsooninterest-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Communities API from Airia — 14 operation(s) for communities.
  name: Airia Communities API
  phrasing_intents:
  - id: Communities_GetAll2
    intent: List communities
    question: Which communities exist in Airia?
  - id: Communities_Create2
    intent: Create a community
    question: How do I create a new community?
  - id: Communities_GetById2
    intent: Get a community
    question: How do I look up one community by ID?
  - id: Communities_Update2
    intent: Update a community
    question: How do I rename or deactivate a community?
  - id: Communities_Delete2
    intent: Delete a community
    question: How do I delete a community?
  - id: Communities_GetAccessibleSubmissions2
    intent: List submissions across communities
    question: Which agent submissions have I access to across communities?
  - id: Communities_GetAccessibleAgents2
    intent: List agents across communities
    question: Which agents can I access across communities?
  - id: Communities_UpdateSubmission2
    intent: Update a submission's status
    question: How do I approve or reject an agent submission?
  phrasing_ops: 19
  slug: airia-communities-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The CommunityShare API from Airia — 1 operation(s) for communityshare.
  name: Airia Community Share API
  phrasing_intents:
  - id: CommunityShare_GetCommunityShareHistory
    intent: Get the history of a community share pipeline
    question: What has happened in a community share pipeline over time?
  phrasing_ops: 1
  slug: airia-communityshare-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The CommunitySubmission API from Airia — 4 operation(s) for communitysubmission.
  name: Airia Community Submission API
  phrasing_intents:
  - id: CommunitySubmission_SubmitToCommunity2
    intent: Submit a community agent to Airia
    question: How do I submit an agent to the Airia community?
  - id: CommunitySubmission_SubmitToCommunityApi2
    intent: Submit a community agent via the API
    question: Can I submit an agent to the community through the API?
  - id: CommunitySubmission_ReviewAgent2
    intent: Review an agent submission
    question: How do I review an agent submission?
  - id: CommunitySubmission_ReviewAgentStream2
    intent: Stream a review of an agent submission
    question: Can I stream a review of an agent submission?
  phrasing_ops: 4
  slug: airia-communitysubmission-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Configurations API from Airia — 7 operation(s) for configurations.
  name: Airia Configurations API
  phrasing_intents:
  - id: Configurations_GetIsOnPrem2
    intent: Check whether the AI service is on-premises
    question: Is the AI service running on-premises?
  - id: Configurations_GetAIGateway2
    intent: Get the AI gateway configuration
    question: What AI gateway is configured for the service?
  - id: Configurations_GetSupportedVectorDbTypes2
    intent: List supported vector database types
    question: Which vector databases are supported?
  - id: Configurations_GetSupportedEmbeddingConfigurations2
    intent: List supported embedding configurations
    question: Which embedding configurations are supported?
  - id: Configurations_GetOAuthCallbackUrl2
    intent: Get the OAuth callback URL
    question: What URL does the OAuth flow redirect to?
  - id: Configurations_GetAWSConfiguration2
    intent: Get the AWS configuration
    question: What AWS configuration is set for the service?
  - id: Configurations_GetSasExpiryConfiguration2
    intent: Get the SAS expiry configuration
    question: How long do SAS tokens stay valid?
  phrasing_ops: 7
  slug: airia-configurations-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Constraint API from Airia — 3 operation(s) for constraint.
  name: Airia Constraint API
  phrasing_intents:
  - id: Constraint_GetConstraintRules
    intent: List constraint rules
    question: What constraint rules are defined in my Airia project?
  - id: Constraint_AddConstraintRule
    intent: Add a constraint rule
    question: How do I block a gateway from sending traffic with a new constraint rule?
  - id: Constraint_GetConstraintRule
    intent: Get a constraint rule
    question: What action and priority does one constraint rule have?
  - id: Constraint_UpdateConstraintRule
    intent: Update a constraint rule
    question: How do I change the action of an existing constraint rule?
  - id: Constraint_DeleteConstraintRule
    intent: Delete a constraint rule
    question: How do I permanently remove a constraint rule I no longer need?
  - id: Constraint_GetActiveConstraintRules
    intent: List active constraints
    question: Which constraints are currently active?
  phrasing_ops: 6
  slug: airia-constraint-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Conversations API from Airia — 17 operation(s) for conversations.
  name: Airia Conversations API
  phrasing_intents:
  - id: Conversations_GetConversationById2
    intent: Get a conversation by ID
    question: How do I fetch a single conversation by its ID?
  - id: Conversations_UpdateConversation2
    intent: Rename or update a conversation
    question: How do I rename a conversation?
  - id: Conversations_DeleteConversation2
    intent: Delete a conversation
    question: How do I delete a conversation?
  - id: Conversations_GetConversationsFeed2
    intent: List conversations
    question: What conversations do I have?
  - id: Conversations_CreateConversation2
    intent: Start a new conversation
    question: How do I start a new conversation?
  - id: Conversations_DeleteMessagesFromPoint2
    intent: Delete messages from a point in a conversation
    question: How do I clear a conversation from a certain message onward?
  - id: Conversations_MarkConversationAsRead2
    intent: Mark a conversation as read
    question: How do I mark a conversation as read?
  - id: Conversations_ShareConversation2
    intent: Share a conversation with a user
    question: How do I share a conversation with a colleague?
  phrasing_ops: 20
  slug: airia-conversations-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Convert API from Airia — 2 operation(s) for convert.
  name: Airia Convert API
  phrasing_intents:
  - id: Convert_ConvertCsvToXlsx
    intent: Convert CSV files to XLSX
    question: How do I turn a CSV into an Excel spreadsheet?
  - id: Convert_ConvertCsvToPptx
    intent: Convert CSV files to PowerPoint
    question: How do I turn a CSV into a PowerPoint presentation?
  phrasing_ops: 2
  slug: airia-convert-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The CopilotStudioThreatDetection API from Airia — 2 operation(s) for copilotstudiothreatdetection.
  name: Airia Copilot Studio Threat Detection API
  phrasing_intents:
  - id: CopilotStudioThreatDetection_Validate
    intent: Validate Copilot Studio threat detection
    question: Can I validate Copilot Studio threat detection with a correlation ID?
  - id: CopilotStudioThreatDetection_AnalyzeToolExecution
    intent: Analyze a Copilot Studio tool execution for threats
    question: How do I analyze a Copilot Studio tool execution for threats?
  phrasing_ops: 2
  slug: airia-copilotstudiothreatdetection-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Dashboard API from Airia — 4 operation(s) for dashboard.
  name: Airia Dashboard API
  phrasing_intents:
  - id: Dashboard_GetUsageSummary2
    intent: Summarize monthly usage
    question: How much has my usage changed compared with the previous month?
  - id: Dashboard_GetTopAgents2
    intent: List the top agents
    question: Which agents are handling the most requests?
  - id: Dashboard_GetTopModels2
    intent: List the top models
    question: Which models are used most?
  - id: Dashboard_GetTopTools2
    intent: List the top tools
    question: Which tools are used most?
  phrasing_ops: 4
  slug: airia-dashboard-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DataRetentionSettings API from Airia — 1 operation(s) for dataretentionsettings.
  name: Airia Data Retention Settings API
  phrasing_intents:
  - id: DataRetentionSettings_GetSettings
    intent: Get data retention settings
    question: What data retention settings are currently applied?
  - id: DataRetentionSettings_Update
    intent: Update data retention settings
    question: How do I change how long conversation data is retained?
  phrasing_ops: 2
  slug: airia-dataretentionsettings-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DataVectorSearch API from Airia — 3 operation(s) for datavectorsearch.
  name: Airia Data Vector Search API
  phrasing_intents:
  - id: DataVectorSearch_GetFileParsedContent
    intent: Get the parsed content of a file
    question: How do I read the parsed text chunks of a document?
  - id: DataVectorSearch_ListChunks
    intent: List chunks of a file in a data store
    question: What chunks exist for a document in my data store?
  - id: DataVectorSearch_SearchWithParams
    intent: Search a data store with a query
    question: How do I search a data store for a question?
  phrasing_ops: 3
  slug: airia-datavectorsearch-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DefaultApproverConfiguration API from Airia — 1 operation(s) for defaultapproverconfiguration.
  name: Airia Default Approver Configuration API
  phrasing_intents:
  - id: DefaultApproverConfiguration_Get2
    intent: Get the default approver configuration
    question: Who are the default approvers for governance requests?
  - id: DefaultApproverConfiguration_Update2
    intent: Update the default approver configuration
    question: How do I change who the default approvers are?
  phrasing_ops: 2
  slug: airia-defaultapproverconfiguration-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Department API from Airia — 3 operation(s) for department.
  name: Airia Department API
  phrasing_intents:
  - id: Department_GetAllDepartments2
    intent: List departments
    question: Which departments exist in the Airia system?
  - id: Department_CreateDepartment2
    intent: Create a department
    question: How do I add a new department with a label and order?
  - id: Department_UpdateDepartment2
    intent: Rename or reorder a department
    question: Can I rename an existing department?
  - id: Department_DeleteDepartment2
    intent: Delete a department
    question: How do I remove a department?
  - id: Department_UpdateDepartmentOrders2
    intent: Reorder all departments at once
    question: Can I set the order of every department in one request?
  phrasing_ops: 5
  slug: airia-department-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Deployments API from Airia — 19 operation(s) for deployments.
  name: Airia Deployments API
  phrasing_intents:
  - id: Deployments_GetDeployments2
    intent: List deployments (v1)
    question: How do I list all deployments through the v1 API?
  - id: Deployments_PostDeployment2
    intent: Create a deployment
    question: How do I create a new deployment for a pipeline?
  - id: Deployments_GetDeployment2
    intent: Get a deployment (v1)
    question: How do I fetch one deployment by ID through the v1 API?
  - id: Deployments_DeleteDeployment2
    intent: Delete a deployment (v1)
    question: How do I delete a deployment through the v1 API?
  - id: Deployments_UpdateDeployment2
    intent: Update a deployment (v1)
    question: How do I change the prompt or users on an existing deployment?
  - id: Deployments_GetDeploymentsByProjectId2
    intent: List deployments for a project (v1)
    question: Which v1 deployments belong to a given project?
  - id: Deployments_GetApiKey2
    intent: Get a deployment's API key (v1)
    question: How do I get the API key for a deployment agent?
  - id: Deployments_GenerateApiKey2
    intent: Generate a deployment API key (v1)
    question: How do I generate a new API key for a deployment agent?
  phrasing_ops: 24
  slug: airia-deployments-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DeploymentSchedule API from Airia — 7 operation(s) for deploymentschedule.
  name: Airia Deployment Schedule API
  phrasing_intents:
  - id: DeploymentSchedule_GetAll
    intent: List deployment schedules
    question: Which deployments are scheduled to run?
  - id: DeploymentSchedule_Create
    intent: Schedule a deployment
    question: How do I schedule a deployment to run at a specific time?
  - id: DeploymentSchedule_GetById
    intent: Get a deployment schedule
    question: How do I look up a deployment schedule by its id?
  - id: DeploymentSchedule_Update
    intent: Update a deployment schedule
    question: How do I change the time a scheduled deployment runs?
  - id: DeploymentSchedule_Delete
    intent: Delete a deployment schedule
    question: How do I remove a scheduled deployment?
  - id: DeploymentSchedule_GetByDeployment
    intent: List schedules for a deployment
    question: Which schedules are set up for a given deployment?
  - id: DeploymentSchedule_GetByPipelineAdmin
    intent: List schedules for a pipeline
    question: What deployments are scheduled for a pipeline?
  - id: DeploymentSchedule_PauseScheduleAdmin
    intent: Pause a deployment schedule as an admin
    question: How can an admin temporarily halt a deployment schedule using the admin pause endpoint?
  phrasing_ops: 10
  slug: airia-deploymentschedule-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Disclosure API from Airia — 1 operation(s) for disclosure.
  name: Airia Disclosure API
  phrasing_intents:
  - id: Disclosure_GetByExecutionId2
    intent: Get a disclosure by execution ID
    question: How do I look up a disclosure using its execution ID?
  phrasing_ops: 1
  slug: airia-disclosure-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DisclosureTemplate API from Airia — 3 operation(s) for disclosuretemplate.
  name: Airia Disclosure Template API
  phrasing_intents:
  - id: DisclosureTemplate_GetAll2
    intent: List governance disclosure templates
    question: Which disclosure templates are available for governance?
  - id: DisclosureTemplate_Create2
    intent: Create a governance disclosure template
    question: How do I create a new disclosure template for governance?
  - id: DisclosureTemplate_GetById2
    intent: Get a governance disclosure template
    question: What does one disclosure template contain?
  - id: DisclosureTemplate_Update2
    intent: Update a governance disclosure template
    question: How do I change which attributes a disclosure template includes?
  - id: DisclosureTemplate_Delete2
    intent: Delete a governance disclosure template
    question: How do I remove a disclosure template?
  - id: DisclosureTemplate_SetDefault2
    intent: Make a disclosure template the default
    question: How do I make one disclosure template the default?
  phrasing_ops: 6
  slug: airia-disclosuretemplate-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DiscoveryAssetActions API from Airia — 2 operation(s) for discoveryassetactions.
  name: Airia Discovery Asset Actions API
  phrasing_intents:
  - id: DiscoveryAssetActions_Sanction
    intent: Sanction a discovery asset
    question: Can I block a discovered asset from being processed?
  - id: DiscoveryAssetActions_Divert
    intent: Divert a discovery asset to a gateway
    question: Can I send a discovered asset to a different gateway?
  phrasing_ops: 2
  slug: airia-discoveryassetactions-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DiscoveryDashboard API from Airia — 7 operation(s) for discoverydashboard.
  name: Airia Discovery Dashboard API
  phrasing_intents:
  - id: DiscoveryDashboard_GetSummary
    intent: Get the discovery dashboard summary
    question: How many findings has the discovery dashboard found in the last 30 days?
  - id: DiscoveryDashboard_GetAiCalls
    intent: List AI calls made through discovery
    question: Which AI calls has the discovery dashboard made?
  - id: DiscoveryDashboard_GetFindings
    intent: List findings from the discovery dashboard
    question: What findings has the discovery dashboard detected?
  - id: DiscoveryDashboard_GetAssets
    intent: List discovery dashboard assets
    question: Which assets has the discovery dashboard found?
  - id: DiscoveryDashboard_GetFindingGraph
    intent: Get a graph of a finding type
    question: Can I see a graph of how a particular finding type has changed over time?
  - id: DiscoveryDashboard_GetAssetDetail
    intent: Get an asset's discovery details
    question: What details are stored for a discovery asset?
  - id: DiscoveryDashboard_GetAssetDecisionHistory
    intent: Get an asset's decision history
    question: What decisions have been made on a discovery asset?
  phrasing_ops: 7
  slug: airia-discoverydashboard-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DiscoveryInsights API from Airia — 14 operation(s) for discoveryinsights.
  name: Airia Discovery Insights API
  phrasing_intents:
  - id: DiscoveryInsights_GetUngovernedDeviceWatchlist
    intent: Get the ungoverned device watchlist
    question: Which devices are not governed by our AI governance policy?
  - id: DiscoveryInsights_GetEnforcementAdoptionCurve
    intent: Get the enforcement adoption curve
    question: How is enforcement adoption trending over time?
  - id: DiscoveryInsights_GetPostureDeltaScorecard
    intent: Get the posture delta scorecard
    question: How has our security posture changed over a date range?
  - id: DiscoveryInsights_GetAiEstateGovernanceFunnel
    intent: Get the AI estate governance funnel
    question: What does the AI estate governance funnel look like?
  - id: DiscoveryInsights_GetGuardrailEffectiveness
    intent: Get guardrail effectiveness
    question: How effective are our guardrails?
  - id: DiscoveryInsights_GetUnmetAiDemand
    intent: Get unmet AI demand
    question: What AI demand is going unmet?
  - id: DiscoveryInsights_GetAiCredentialExposureRegister
    intent: Get the AI credential exposure register
    question: Which AI systems are exposing credentials?
  - id: DiscoveryInsights_GetShadowAiCoverageConfidence
    intent: Get shadow AI coverage confidence
    question: How confident are we that shadow AI is covered?
  phrasing_ops: 14
  slug: airia-discoveryinsights-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DiscoveryPeople API from Airia — 10 operation(s) for discoverypeople.
  name: Airia Discovery People API
  phrasing_intents:
  - id: DiscoveryPeople_GetPeople
    intent: Search people across discovery
    question: How do I search people across discovery by name?
  - id: DiscoveryPeople_GetPersonGrants
    intent: Get a person's grants
    question: Which grants are held by a person?
  - id: DiscoveryPeople_GetPersonAgents
    intent: Get a person's agents
    question: What agents does a person have?
  - id: DiscoveryPeople_GetPersonBrowserActivity
    intent: Get a person's browser activity
    question: What browser activity has a person had?
  - id: DiscoveryPeople_GetPersonEndpointApps
    intent: Get a person's endpoint apps
    question: Which endpoint apps does a person have?
  - id: DiscoveryPeople_GetEndpointRisk
    intent: Get endpoint risk across discovery
    question: What endpoint risk does discovery see across people?
  - id: DiscoveryPeople_GetPeopleStats
    intent: Get discovery people statistics
    question: How many people are in discovery?
  - id: DiscoveryPeople_GetAgentUsagePeople
    intent: Get agent usage across discovery
    question: How is agent usage distributed across discovery people?
  phrasing_ops: 10
  slug: airia-discoverypeople-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DiscoveryReportsBoardDeck API from Airia — 2 operation(s) for discoveryreportsboarddeck.
  name: Airia Discovery Reports Board Deck API
  phrasing_intents:
  - id: DiscoveryReportsBoardDeck_RequestGeneration
    intent: Request a board deck for discovery reports
    question: How do I generate a board deck from discovery reports?
  - id: DiscoveryReportsBoardDeck_GetStatus
    intent: Check a discovery board deck request
    question: Has my discovery reports board deck finished generating?
  phrasing_ops: 2
  slug: airia-discoveryreportsboarddeck-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Email API from Airia — 1 operation(s) for email.
  name: Airia Email API
  phrasing_intents:
  - id: Email_SendEmail
    intent: Send an email
    question: How do I send an email to a customer?
  phrasing_ops: 1
  slug: airia-email-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Endpoints API from Airia — 8 operation(s) for endpoints.
  name: Airia Endpoints API
  phrasing_intents:
  - id: Endpoints_GetAll2
    intent: List security endpoints
    question: Which devices are onboarded as security endpoints?
  - id: Endpoints_ExportJson2
    intent: Export security endpoints as JSON
    question: Can I download the security endpoints list as JSON?
  - id: Endpoints_ExportCsv2
    intent: Export security endpoints as CSV
    question: Can I export the security endpoints to a CSV file?
  - id: Endpoints_GetReconcileActions2
    intent: List reconciliation actions across endpoints
    question: What reconcile actions have been taken across all endpoints?
  - id: Endpoints_GetDetail2
    intent: Get a security endpoint
    question: What details are recorded for one endpoint?
  - id: Endpoints_Delete2
    intent: Delete a security endpoint
    question: Can I remove an endpoint from the security list?
  - id: Endpoints_GetDeviceReconcileActions2
    intent: List reconcile actions for one endpoint
    question: What reconcile actions have been taken on a specific endpoint?
  - id: Endpoints_GetFindingHistory2
    intent: Get the history of a finding
    question: What has happened to a finding over time?
  phrasing_ops: 9
  slug: airia-endpoints-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The EnterpriseSearchSeeding API from Airia — 9 operation(s) for enterprisesearchseeding.
  name: Airia Enterprise Search Seeding API
  phrasing_intents:
  - id: EnterpriseSearchSeeding_StartSeeding2
    intent: Start enterprise search indexing seeding
    question: How do I kick off enterprise search seeding?
  - id: EnterpriseSearchSeeding_GetProgress2
    intent: Check enterprise search seeding progress
    question: Is enterprise search seeding still in progress?
  - id: EnterpriseSearchSeeding_GetStatus2
    intent: Get enterprise search seeding status
    question: Is enterprise search seeding currently running?
  - id: EnterpriseSearchSeeding_DeployIntegration2
    intent: Deploy an enterprise search integration
    question: How do I deploy an enterprise search integration for my data source?
  - id: EnterpriseSearchSeeding_RemoveIntegration2
    intent: Remove an enterprise search integration
    question: How do I remove an enterprise search integration from a project?
  - id: EnterpriseSearchSeeding_GetRemoveProgress2
    intent: Check enterprise search integration removal progress
    question: Is removing an enterprise search integration still in progress?
  - id: EnterpriseSearchSeeding_GetIntegrationStatus2
    intent: Get enterprise search integration status
    question: Is a particular enterprise search integration deployed for my project?
  - id: EnterpriseSearchSeeding_GetIntegrationOAuthRequirements2
    intent: Get OAuth requirements for an enterprise search integration
    question: Which OAuth scopes does an enterprise search integration need?
  phrasing_ops: 9
  slug: airia-enterprisesearchseeding-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Experiences API from Airia — 8 operation(s) for experiences.
  name: Airia Experiences API
  phrasing_intents:
  - id: Experiences_GetExperiencesApps2
    intent: List experiences apps
    question: Which experiences apps have been created in my tenant?
  - id: Experiences_CreateExperiencesApp2
    intent: Create an experiences app
    question: How do I create a new experiences app from a React code snippet?
  - id: Experiences_GetExperiencesAppById2
    intent: Get an experiences app
    question: What React code and status does a specific experiences app have?
  - id: Experiences_UpdateExperiencesApp2
    intent: Update an experiences app
    question: How do I change the React code of an existing experiences app?
  - id: Experiences_DeleteExperiencesApp2
    intent: Delete an experiences app
    question: How do I delete an experiences app I no longer need?
  - id: Experiences_GenerateExperiencesApp2
    intent: Generate an experiences app from a prompt
    question: Can I generate a new experiences app from a text prompt?
  - id: Experiences_GenerateExperiencesApp4
    intent: Generate an experiences app asynchronously
    question: Can I generate an experiences app in the background without waiting?
  - id: Experiences_SeedExperiences2
    intent: Seed the experiences app library
    question: How do I seed my tenant with the default experiences apps?
  phrasing_ops: 11
  slug: airia-experiences-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ExternalAgentDiscovery API from Airia — 1 operation(s) for externalagentdiscovery.
  name: Airia External Agent Discovery API
  phrasing_intents:
  - id: ExternalAgentDiscovery_Fetch2
    intent: Discover external agent endpoints
    question: How do I find the external agent endpoints for a URL?
  phrasing_ops: 1
  slug: airia-externalagentdiscovery-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ExternalIdentityProviders API from Airia — 2 operation(s) for externalidentityproviders.
  name: Airia External Identity Providers API
  phrasing_intents:
  - id: ExternalIdentityProviders_Get
    intent: List external identity providers
    question: Which external identity providers are configured for my tenant?
  - id: ExternalIdentityProviders_Save
    intent: Configure an external identity provider
    question: How do I add an external identity provider with its JWKS URL?
  - id: ExternalIdentityProviders_ValidateJwksUrl
    intent: Validate a JWKS URL
    question: Can I check that a JWKS URL is reachable and returns valid keys before saving it?
  phrasing_ops: 3
  slug: airia-externalidentityproviders-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ExternalOtelMonitoring API from Airia — 12 operation(s) for externalotelmonitoring.
  name: Airia External Otel Monitoring API
  phrasing_intents:
  - id: ExternalOtelMonitoring_GetSessions
    intent: List external monitoring sessions
    question: Which external monitoring sessions were run for a user on a service?
  - id: ExternalOtelMonitoring_GetStats
    intent: Get external monitoring stats
    question: What are the overall stats for external monitoring?
  - id: ExternalOtelMonitoring_GetKeyHealth
    intent: Check external monitoring key health
    question: Is the external monitoring key healthy?
  - id: ExternalOtelMonitoring_GetPrompts
    intent: List external monitoring prompts
    question: Which external monitoring prompts have been run?
  - id: ExternalOtelMonitoring_GetEventsForSession
    intent: List events for an external session
    question: What events happened during an external monitoring session?
  - id: ExternalOtelMonitoring_GetSessionConversation
    intent: Get the conversation of an external session
    question: What did the agent say in an external session?
  - id: ExternalOtelMonitoring_GetSessionFileContent
    intent: Get a file from an external session
    question: Can I download a file attached to an external session?
  - id: ExternalOtelMonitoring_GetEventsForPrompt
    intent: List events for an external prompt
    question: What events were triggered by an external prompt?
  phrasing_ops: 12
  slug: airia-externalotelmonitoring-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Feed API from Airia — 2 operation(s) for feed.
  name: Airia Feed API
  phrasing_intents:
  - id: Feed_GetPolicyViolationFeed2
    intent: List policy violation items
    question: Which policy violations were detected in a project over a time window?
  - id: Feed_ExportPolicyViolationItemsToCsv2
    intent: Export policy violation items to CSV
    question: Can I download policy violation items as a CSV file?
  phrasing_ops: 2
  slug: airia-feed-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The FilePicker API from Airia — 2 operation(s) for filepicker.
  name: Airia File Picker API
  phrasing_intents:
  - id: FilePicker_GetOneDriveItem
    intent: Get an item from a OneDrive
    question: How do I fetch a file or folder from a user's OneDrive through the file picker?
  - id: FilePicker_GetSharePointItem
    intent: Get an item from a SharePoint site
    question: How do I fetch a file from a SharePoint site through the file picker?
  phrasing_ops: 2
  slug: airia-filepicker-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Files API from Airia — 1 operation(s) for files.
  name: Airia Files API
  phrasing_intents:
  - id: Files_Transfer
    intent: Transfer a file from one location to another
    question: How do I move a file from a source to a target location?
  phrasing_ops: 1
  slug: airia-files-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Frameworks API from Airia — 4 operation(s) for frameworks.
  name: Airia Frameworks API
  phrasing_intents:
  - id: Frameworks_GetAllFrameworks2
    intent: List governance frameworks
    question: Which governance frameworks are available in Airia?
  - id: Frameworks_GetFrameworkByKey2
    intent: Get a governance framework
    question: What does one governance framework contain?
  - id: Frameworks_EnableFramework2
    intent: Enable a governance framework
    question: How do I turn on a governance framework?
  - id: Frameworks_DisableFramework2
    intent: Disable a governance framework
    question: How do I turn off a governance framework?
  phrasing_ops: 4
  slug: airia-frameworks-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The GatewayApiKey API from Airia — 5 operation(s) for gatewayapikey.
  name: Airia Gateway API Key API
  phrasing_intents:
  - id: GatewayApiKey_CreateGatewayApiKey
    intent: Create a gateway API key
    question: How do I generate a new API key for a gateway configuration?
  - id: GatewayApiKey_GetGatewayApiKey
    intent: Get a gateway API key
    question: What are the details of a gateway API key?
  - id: GatewayApiKey_DeleteGatewayApiKey
    intent: Delete a gateway API key
    question: How do I permanently remove a gateway API key?
  - id: GatewayApiKey_GetGatewayApiKeyForAdmin
    intent: Get a gateway API key (admin view)
    question: Can an admin retrieve a gateway API key by ID?
  - id: GatewayApiKey_EnableGatewayApiKey
    intent: Enable a gateway API key
    question: How do I turn on a disabled gateway API key?
  - id: GatewayApiKey_DisableGatewayApiKey
    intent: Disable a gateway API key
    question: How do I temporarily disable a gateway API key?
  phrasing_ops: 6
  slug: airia-gatewayapikey-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The GatewayConfiguration API from Airia — 17 operation(s) for gatewayconfiguration.
  name: Airia Gateway Configuration API
  phrasing_intents:
  - id: GatewayConfiguration_GetGatewayConfigurationNamesByIds
    intent: Look up several gateway configuration names
    question: Can I fetch the names of several gateway configurations in one call?
  - id: GatewayConfiguration_CreateGatewayConfiguration
    intent: Create a gateway configuration
    question: How do I create a new gateway configuration for my agents?
  - id: GatewayConfiguration_GetGatewayConfigurations
    intent: List gateway configurations
    question: Which gateway configurations are defined in my Airia account?
  - id: GatewayConfiguration_GetGatewayConfiguration
    intent: Get a gateway configuration
    question: What provider configurations and routing rules does a gateway configuration have?
  - id: GatewayConfiguration_UpdateGatewayConfiguration
    intent: Update a gateway configuration
    question: How do I change the provider configurations on an existing gateway configuration?
  - id: GatewayConfiguration_DeleteGatewayConfiguration
    intent: Delete a gateway configuration
    question: How do I delete a gateway configuration?
  - id: GatewayConfiguration_GetRejectedModels
    intent: List models rejected by a gateway configuration
    question: Which models has a gateway configuration rejected?
  - id: GatewayConfiguration_CreateGatewayAccess
    intent: Grant access to a gateway configuration
    question: How do I give a user or group access to a gateway configuration?
  phrasing_ops: 21
  slug: airia-gatewayconfiguration-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The GatewayUsage API from Airia — 4 operation(s) for gatewayusage.
  name: Airia Gateway Usage API
  phrasing_intents:
  - id: GatewayUsage_GetGatewayUsageForProject
    intent: Get gateway usage for a project
    question: How much gateway usage has a particular project consumed?
  - id: GatewayUsage_GetGatewayUsage
    intent: Get my tenant's gateway usage
    question: What is my tenant's total gateway usage?
  - id: GatewayUsage_GetDetails
    intent: Get details of a gateway usage item (v1)
    question: Can I look up one gateway usage item by id on v1?
  - id: GatewayUsage_GetDetails2
    intent: Get details of a gateway usage item (v2)
    question: Can I fetch a gateway usage item by id using the v2 path?
  phrasing_ops: 4
  slug: airia-gatewayusage-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Generate API from Airia — 2 operation(s) for generate.
  name: Airia Generate API
  phrasing_intents:
  - id: Generate_GenerateDocument
    intent: Generate a document from content and a template
    question: How do I generate a PDF from a block of content and a template?
  - id: Generate_GenerateDocument2
    intent: Generate a document with generation options
    question: Can I skip the cache when generating a document so I always get a fresh result?
  phrasing_ops: 2
  slug: airia-generate-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The GovernanceAgents API from Airia — 2 operation(s) for governanceagents.
  name: Airia Governance Agents API
  phrasing_intents:
  - id: GovernanceAgents_Create
    intent: Create a governance agent
    question: How do I create a governance agent that uses specific models and data sources?
  - id: GovernanceAgents_BulkImport
    intent: Import governance agents from a file
    question: Can I bulk import governance agents from a file?
  phrasing_ops: 2
  slug: airia-governanceagents-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The GovernanceDashboard API from Airia — 8 operation(s) for governancedashboard.
  name: Airia Governance Dashboard API
  phrasing_intents:
  - id: GovernanceDashboard_GetDashboardSummary2
    intent: Get the governance dashboard summary
    question: What does the governance dashboard summary look like?
  - id: GovernanceDashboard_GetHeatmap2
    intent: Get the governance heatmap
    question: Where are the most governance risks concentrated?
  - id: GovernanceDashboard_GetAdditionalDetails2
    intent: Get additional governance dashboard details
    question: What extra details come with the governance dashboard?
  - id: GovernanceDashboard_GetRiskDomainSummary2
    intent: Get risk domain summary
    question: Which risk domains are most active?
  - id: GovernanceDashboard_DismissAllRiskAlerts2
    intent: Dismiss all risk alerts
    question: Can I clear every risk alert at once?
  - id: GovernanceDashboard_DismissRiskAlert2
    intent: Dismiss a single risk alert
    question: How do I dismiss one specific risk alert?
  - id: GovernanceDashboard_GetRiskAlerts2
    intent: List risk alerts
    question: What risk alerts are currently raised?
  - id: GovernanceDashboard_GetSlaAtRisk2
    intent: List SLAs at risk
    question: Which SLAs are approaching their deadline?
  phrasing_ops: 8
  slug: airia-governancedashboard-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The GovernanceInstances API from Airia — 27 operation(s) for governanceinstances.
  name: Airia Governance Instances API
  phrasing_intents:
  - id: GovernanceInstances_StartWorkflow2
    intent: Start a governance workflow
    question: How do I kick off a governance workflow for a use case?
  - id: GovernanceInstances_GetInstances2
    intent: List governance workflow instances
    question: Which governance workflow instances are running?
  - id: GovernanceInstances_GetInstance2
    intent: Get a governance workflow instance
    question: What is the current state of a governance workflow instance?
  - id: GovernanceInstances_GetActiveInstanceByUseCaseId2
    intent: Get the active governance instance for a use case
    question: Is there an active governance workflow running for a use case?
  - id: GovernanceInstances_GetProgressionByUseCaseId2
    intent: Get a use case's governance progression
    question: How far along is a governance workflow for a use case?
  - id: GovernanceInstances_GetProgressions2
    intent: Get governance progression for several use cases
    question: Can I see the progression of several governance workflows at once?
  - id: GovernanceInstances_AdvanceStage2
    intent: Advance a governance workflow to the next stage
    question: How do I move a governance workflow to the next stage?
  - id: GovernanceInstances_SuspendWorkflow2
    intent: Suspend a governance workflow
    question: How do I pause a governance workflow?
  phrasing_ops: 28
  slug: airia-governanceinstances-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The GovernanceManagement API from Airia — 1 operation(s) for governancemanagement.
  name: Airia Governance Management API
  phrasing_intents:
  - id: GovernanceManagement_GetSummary2
    intent: Get a governance management summary
    question: What does governance management look like across my tenants?
  phrasing_ops: 1
  slug: airia-governancemanagement-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The GovernanceRecovery API from Airia — 1 operation(s) for governancerecovery.
  name: Airia Governance Recovery API
  phrasing_intents:
  - id: GovernanceRecovery_RunForTenant2
    intent: Run governance recovery for a tenant
    question: How do I trigger a governance recovery run for a tenant?
  phrasing_ops: 1
  slug: airia-governancerecovery-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The GovernanceWorkflows API from Airia — 16 operation(s) for governanceworkflows.
  name: Airia Governance Workflows API
  phrasing_intents:
  - id: GovernanceWorkflows_GetTenantWorkflow2
    intent: Get the active governance workflow
    question: What is the active governance workflow for my tenant?
  - id: GovernanceWorkflows_GetMetadata2
    intent: Get governance workflow metadata
    question: What metadata is available about governance workflows?
  - id: GovernanceWorkflows_GetWorkflows2
    intent: List governance workflows
    question: Which governance workflows exist in my project?
  - id: GovernanceWorkflows_CreateWorkflow2
    intent: Create a governance workflow
    question: How do I create a new governance workflow?
  - id: GovernanceWorkflows_GetWorkflow2
    intent: Get a governance workflow
    question: How do I view one governance workflow?
  - id: GovernanceWorkflows_UpdateWorkflow2
    intent: Update a governance workflow
    question: How do I rename or deactivate a governance workflow?
  - id: GovernanceWorkflows_DeleteWorkflow2
    intent: Delete a governance workflow
    question: How do I delete a governance workflow?
  - id: GovernanceWorkflows_GetWorkflowVersions2
    intent: List versions of a governance workflow
    question: What versions exist for a governance workflow?
  phrasing_ops: 19
  slug: airia-governanceworkflows-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Graphs API from Airia — 5 operation(s) for graphs.
  name: Airia Graphs API
  phrasing_intents:
  - id: Graphs_CreateGraph
    intent: Create a knowledge graph
    question: How do I create a new knowledge graph?
  - id: Graphs_GetGraphs
    intent: List knowledge graphs
    question: Which knowledge graphs exist in my Airia account?
  - id: Graphs_GetGraph
    intent: Get a knowledge graph
    question: How do I fetch one knowledge graph by name?
  - id: Graphs_DeleteGraph
    intent: Delete a knowledge graph
    question: How do I delete a knowledge graph?
  - id: Graphs_GetGraphNodesCount
    intent: Count nodes in a graph
    question: How many nodes are in a knowledge graph?
  - id: Graphs_GetGraphRelationshipsCount
    intent: Count relationships in a graph
    question: How many relationships does a graph have?
  - id: Graphs_ExecuteCypherQuery
    intent: Run a Cypher query on a graph
    question: How do I run a Cypher query against a knowledge graph?
  phrasing_ops: 7
  slug: airia-graphs-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Groups API from Airia — 7 operation(s) for groups.
  name: Airia Groups API
  phrasing_intents:
  - id: Groups_GetGroupNamesByIds2
    intent: Look up group names by ID
    question: How do I get the names of several groups from their IDs?
  - id: Groups_GetGroups2
    intent: List groups
    question: Which groups exist in my Airia account?
  - id: Groups_AddGroup2
    intent: Create a group
    question: How do I create a new group with a name and leader?
  - id: Groups_GetGroupsById2
    intent: Get a group by ID
    question: What are the details of one group?
  - id: Groups_UpdateGroup2
    intent: Update a group
    question: How do I rename an existing group?
  - id: Groups_DeleteGroup2
    intent: Delete a group
    question: How do I delete a group?
  - id: Groups_AssignGroupToUser2
    intent: Assign a group to a user
    question: How do I add a user to a group?
  - id: Groups_AssignRoleToGroup2
    intent: Assign roles to a group
    question: How do I give a group a set of roles?
  phrasing_ops: 10
  slug: airia-groups-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Guardrail API from Airia — 4 operation(s) for guardrail.
  name: Airia Guardrail API
  phrasing_intents:
  - id: Guardrail_GetGuardrails
    intent: List guardrails
    question: What guardrails are configured for my tenant?
  - id: Guardrail_CreateGuardrail
    intent: Create a guardrail
    question: How do I block certain outputs in my agents with a new guardrail?
  - id: Guardrail_GetGuardrail
    intent: Get a guardrail
    question: What filters and targets does a specific guardrail have?
  - id: Guardrail_UpdateGuardrail
    intent: Update a guardrail
    question: How do I disable an existing guardrail?
  - id: Guardrail_DeleteGuardrail
    intent: Delete a guardrail
    question: How do I remove a guardrail I no longer use?
  - id: Guardrail_GetAssignedGuardrailsByEntityIds
    intent: List guardrails assigned to entities
    question: Which guardrails are assigned to a given list of entity ids?
  - id: Guardrail_GetApplicableGuardrails
    intent: Find guardrails applicable to an agent
    question: Which guardrails apply to a particular agent in my project?
  phrasing_ops: 7
  slug: airia-guardrail-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The HubSpotAuth API from Airia — 3 operation(s) for hubspotauth.
  name: Airia Hub Spot Auth API
  phrasing_intents:
  - id: HubSpotAuth_HubSpotPkceInit
    intent: Start HubSpot OAuth with PKCE
    question: How do I begin a HubSpot OAuth flow with PKCE?
  - id: HubSpotAuth_HubSpotCallback
    intent: Complete HubSpot OAuth with the authorization code
    question: How do I finish HubSpot OAuth once I have the authorization code?
  - id: HubSpotAuth_GetHubSpotToken
    intent: Get the HubSpot access token
    question: How do I retrieve the HubSpot access token after auth?
  phrasing_ops: 3
  slug: airia-hubspotauth-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Impersonation API from Airia — 1 operation(s) for impersonation.
  name: Airia Impersonation API
  phrasing_intents:
  - id: Impersonation_GetImpersonationClient
    intent: Get the impersonation client
    question: How do I check which client I'm impersonating?
  - id: Impersonation_GenerateImpersonationClient
    intent: Generate an impersonation client
    question: How do I generate a new impersonation client?
  phrasing_ops: 2
  slug: airia-impersonation-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The InternalApplication API from Airia — 3 operation(s) for internalapplication.
  name: Airia Internal Application API
  phrasing_intents:
  - id: InternalApplication_GetCatalog2
    intent: List internal applications
    question: Which internal applications are registered in Airia?
  - id: InternalApplication_Create2
    intent: Register an internal application
    question: How do I register a new internal application?
  - id: InternalApplication_GetDropdownOptions2
    intent: Get internal app dropdown options
    question: What categories and risk levels can I pick for an internal app?
  - id: InternalApplication_GetById2
    intent: Get an internal application
    question: How do I look up one internal application by ID?
  - id: InternalApplication_Update2
    intent: Update an internal application
    question: Can I change the risk level of an existing internal application?
  - id: InternalApplication_Delete2
    intent: Delete an internal application
    question: How do I remove an internal application from governance?
  phrasing_ops: 6
  slug: airia-internalapplication-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Job API from Airia — 2 operation(s) for job.
  name: Airia Job API
  phrasing_intents:
  - id: Job_TriggerJob
    intent: Trigger a background job
    question: How do I kick off a background job with a payload?
  - id: Job_ScheduleTenantUsersDisableJob
    intent: Schedule disabling tenant users
    question: How do I schedule the disabling of tenant users?
  phrasing_ops: 2
  slug: airia-job-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The JobOrchestration API from Airia — 11 operation(s) for joborchestration.
  name: Airia Job Orchestration API
  phrasing_intents:
  - id: JobOrchestration_Create
    intent: Start a job orchestration job
    question: How do I kick off a long-running job through job orchestration?
  - id: JobOrchestration_GetJobResults
    intent: List job orchestration jobs
    question: Which jobs have been run through job orchestration?
  - id: JobOrchestration_Get
    intent: Get a job orchestration job
    question: What are the details of one job orchestration job?
  - id: JobOrchestration_Delete
    intent: Delete a job orchestration job
    question: How do I delete a job orchestration job?
  - id: JobOrchestration_GetJobStatusStream
    intent: Stream job orchestration job status
    question: Can I get live status updates for a job orchestration job?
  - id: JobOrchestration_GetJobResult
    intent: Get a job orchestration job's result
    question: Where do I get the result of a completed job orchestration job?
  - id: JobOrchestration_GetJobResultCsv
    intent: Download a job orchestration job's result as CSV
    question: Can I download a job orchestration job's result as a CSV file?
  - id: JobOrchestration_RenameJob
    intent: Rename a job orchestration job
    question: How do I rename a job orchestration job?
  phrasing_ops: 13
  slug: airia-joborchestration-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Jwks API from Airia — 1 operation(s) for jwks.
  name: Airia Jwks API
  phrasing_intents:
  - id: Jwks_Get
    intent: Get the JWKS for token verification
    question: Where do I get the public keys to verify ID tokens?
  phrasing_ops: 1
  slug: airia-jwks-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The KeycloakWebhook API from Airia — 1 operation(s) for keycloakwebhook.
  name: Airia Keycloak Webhook API
  phrasing_intents:
  - id: KeycloakWebhook_ReceiveEvent
    intent: Receive a Keycloak user event webhook
    question: How does Keycloak send user events to Airia?
  phrasing_ops: 1
  slug: airia-keycloakwebhook-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Library API from Airia — 16 operation(s) for library.
  name: Airia Library API
  phrasing_intents:
  - id: Library_GetLibraryModels2
    intent: List library models
    question: Which large language models are available in the library?
  - id: Library_GetLibraryModelById2
    intent: Get a library model
    question: How do I look up one library model by ID?
  - id: Library_GetLibraryModelProviders2
    intent: List library model providers
    question: Which model providers are in the library?
  - id: Library_GetLibraryModelCategories2
    intent: List library model categories
    question: What categories are library models grouped into?
  - id: Library_GetLibrarySystemPrompts2
    intent: List library system prompts
    question: Which system prompts are in the library?
  - id: Library_GetLibrarySystemPromptById2
    intent: Get a library system prompt
    question: How do I look up one library system prompt by ID?
  - id: Library_GetLibraryUserPrompts2
    intent: List library user prompts
    question: Which user prompts are in the library?
  - id: Library_GetLibraryUserPromptById2
    intent: Get a library user prompt
    question: How do I look up one library user prompt by ID?
  phrasing_ops: 16
  slug: airia-library-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The LocalApps API from Airia — 2 operation(s) for localapps.
  name: Airia Local Apps API
  phrasing_intents:
  - id: LocalApps_GetAll2
    intent: List local apps
    question: Which local apps are registered on the device?
  - id: LocalApps_GetDetail2
    intent: Get a local app
    question: How do I look up one local app by ID?
  phrasing_ops: 2
  slug: airia-localapps-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The MailConnector API from Airia — 1 operation(s) for mailconnector.
  name: Airia Mail Connector API
  phrasing_intents:
  - id: MailConnector_ProcessEmail2
    intent: Process an inbound email for the mail connector
    question: How does the mail connector process inbound emails from the email event webhook?
  phrasing_ops: 1
  slug: airia-mailconnector-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The McpDeployments API from Airia — 6 operation(s) for mcpdeployments.
  name: Airia MCP Deployments API
  phrasing_intents:
  - id: McpDeployments_GetDeployments
    intent: List MCP deployments
    question: Which MCP deployments are running in my project?
  - id: McpDeployments_CreateDeployment
    intent: Create an MCP deployment
    question: How do I create a new MCP deployment for a gateway library?
  - id: McpDeployments_GetDeploymentById
    intent: Get an MCP deployment
    question: What gateway library and instructions does a given MCP deployment use?
  - id: McpDeployments_UpdateDeployment
    intent: Update an MCP deployment
    question: How do I change the instructions on an existing MCP deployment?
  - id: McpDeployments_DeleteDeployment
    intent: Delete an MCP deployment
    question: How do I remove an MCP deployment I no longer use?
  - id: McpDeployments_EnsureDeployment
    intent: Ensure an MCP deployment exists
    question: How do I make sure a named MCP deployment exists for a gateway library?
  - id: McpDeployments_ProvisionSystemMcpDeployment
    intent: Provision a system MCP deployment
    question: How do I provision a system-level MCP deployment for a deployment type?
  - id: McpDeployments_GetCachedTools
    intent: List cached tools of an MCP deployment
    question: Which tools are cached in a given MCP deployment?
  phrasing_ops: 9
  slug: airia-mcpdeployments-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The McpLibraries API from Airia — 1 operation(s) for mcplibraries.
  name: Airia MCP Libraries API
  phrasing_intents:
  - id: McpLibraries_GetLibraryConfiguration
    intent: Get an MCP library's configuration
    question: What authentication type and properties are configured for an MCP library?
  - id: McpLibraries_SaveLibraryConfiguration
    intent: Save an MCP library's configuration
    question: How do I change the auth type or properties of an MCP library?
  phrasing_ops: 2
  slug: airia-mcplibraries-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The MdmEnrollment API from Airia — 1 operation(s) for mdmenrollment.
  name: Airia Mdm Enrollment API
  phrasing_intents:
  - id: MdmEnrollment_Get
    intent: Check MDM enrollment status
    question: Is my device enrolled in mobile device management?
  - id: MdmEnrollment_Record
    intent: Record MDM enrollment
    question: How do I record that a device is enrolled in MDM?
  phrasing_ops: 2
  slug: airia-mdmenrollment-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Memory API from Airia — 6 operation(s) for memory.
  name: Airia Memory API
  phrasing_intents:
  - id: Memory_CreateMemoryObject2
    intent: Create a memory object
    question: How do I store a new memory object?
  - id: Memory_GetAllMemoryObjects2
    intent: List memory objects
    question: Which memories are stored in my project?
  - id: Memory_GetMemoryObjectById2
    intent: Get a memory object
    question: What data is stored in a memory object?
  - id: Memory_DeleteMemoryObject2
    intent: Delete a memory object
    question: How do I delete a memory object?
  - id: Memory_UpdateMemoryObject2
    intent: Update a memory object
    question: How do I change the data in a memory object?
  - id: Memory_GetUserMemoryData2
    intent: Get a user's memory data
    question: What user-specific data is stored in a memory?
  - id: Memory_UpdateUserMemoryData2
    intent: Update a user's memory data
    question: How do I store a user's data in a memory?
  - id: Memory_GetMemoryDataHistory2
    intent: Get a memory's data history
    question: Who changed a memory's data and when?
  phrasing_ops: 10
  slug: airia-memory-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The MicrosoftSentinelPlaybook API from Airia — 3 operation(s) for microsoftsentinelplaybook.
  name: Airia Microsoft Sentinel Playbook API
  phrasing_intents:
  - id: MicrosoftSentinelPlaybook_ReportPlaybookEvent
    intent: Report a playbook run event
    question: How do I report that a playbook ran on an incident?
  - id: MicrosoftSentinelPlaybook_GetPlaybookEvents
    intent: List playbook run events
    question: What playbook events have been recorded in Microsoft Sentinel?
  - id: MicrosoftSentinelPlaybook_GetPlaybookEvent
    intent: Get one playbook event
    question: What happened in a specific playbook run?
  - id: MicrosoftSentinelPlaybook_DownloadLogicAppTemplate
    intent: Download the Logic App template for Sentinel playbooks
    question: Where do I get the Logic App template for Microsoft Sentinel playbooks?
  phrasing_ops: 4
  slug: airia-microsoftsentinelplaybook-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The MigrationJob API from Airia — 1 operation(s) for migrationjob.
  name: Airia Migration Job API
  phrasing_intents:
  - id: MigrationJob_TriggerJob
    intent: Trigger a migration job
    question: How do I kick off a migration job for a given job type?
  phrasing_ops: 1
  slug: airia-migrationjob-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The MitigationCapability API from Airia — 1 operation(s) for mitigationcapability.
  name: Airia Mitigation Capability API
  phrasing_intents:
  - id: MitigationCapability_GetCapabilityGrants
    intent: List grants of mitigation capabilities
    question: Which mitigation capability grants exist in the risk registry?
  phrasing_ops: 1
  slug: airia-mitigationcapability-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The MitigationDefinition API from Airia — 1 operation(s) for mitigationdefinition.
  name: Airia Mitigation Definition API
  phrasing_intents:
  - id: MitigationDefinition_GetMitigationDefinitions
    intent: List mitigation definitions
    question: What mitigation definitions are available in the risk registry?
  phrasing_ops: 1
  slug: airia-mitigationdefinition-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ModelResiliency API from Airia — 4 operation(s) for modelresiliency.
  name: Airia Model Resiliency API
  phrasing_intents:
  - id: ModelResiliency_GetRules2
    intent: List model resiliency rules
    question: Which models are set up to fall back to a replacement model?
  - id: ModelResiliency_CreateRule2
    intent: Add a model resiliency rule
    question: How do I make one model fall back to another when it fails?
  - id: ModelResiliency_GetRuleById2
    intent: Get a model resiliency rule
    question: What replacement model does a specific resiliency rule use?
  - id: ModelResiliency_UpdateRule2
    intent: Update a model resiliency rule
    question: Can I change which model a resiliency rule replaces?
  - id: ModelResiliency_DeleteRule2
    intent: Delete a model resiliency rule
    question: How do I remove a model resiliency rule?
  - id: ModelResiliency_ToggleRule2
    intent: Toggle a model resiliency rule
    question: How do I enable or disable a model resiliency rule?
  - id: ModelResiliency_ReorderRules2
    intent: Reorder model resiliency rules
    question: Can I change the priority order of my resiliency rules?
  phrasing_ops: 7
  slug: airia-modelresiliency-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The NonAiriaAiAsset API from Airia — 5 operation(s) for nonairiaaiasset.
  name: Airia Non Airia AI Asset API
  phrasing_intents:
  - id: NonAiriaAiAsset_AddAzureOpenAiSource
    intent: Add an Azure OpenAI source
    question: How do I connect my Azure OpenAI resource to Airia?
  - id: NonAiriaAiAsset_AddAwsBedrockSource
    intent: Add an AWS Bedrock source
    question: How do I connect my AWS Bedrock region to Airia?
  - id: NonAiriaAiAsset_AddGoogleVertexSource
    intent: Add a Google Vertex source
    question: How do I connect my Google Vertex AI project to Airia?
  - id: NonAiriaAiAsset_DeleteSource
    intent: Remove a non-Airia AI source
    question: How do I disconnect a non-Airia AI source?
  - id: NonAiriaAiAsset_GetNonAiriaAiSources
    intent: List non-Airia AI sources
    question: Which non-Airia AI sources are connected?
  phrasing_ops: 5
  slug: airia-nonairiaaiasset-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The OAuth API from Airia — 22 operation(s) for oauth.
  name: Airia OAuth API
  phrasing_intents:
  - id: OAuth_GetAzureWebAppToken
    intent: Exchange an Azure auth code for a web app token
    question: How do I turn an Azure authorization code into a web app token?
  - id: OAuth_GetXOAuthConfiguration
    intent: Get the XO OAuth configuration
    question: What are the client ID and redirect URI for XO OAuth?
  - id: OAuth_GetAzureOAuthConfiguration
    intent: Get the Azure OAuth configuration
    question: What are the client ID and redirect URI for Azure OAuth?
  - id: OAuth_GetAzureEWSOAuthConfiguration
    intent: Get the OAuth configuration for Exchange Web Services
    question: What OAuth scopes and redirect URIs does the Exchange Web Services endpoint expect?
  - id: OAuth_GetAzureEWSWebAppToken
    intent: Exchange an auth code for an EWS web app token
    question: How do I get an access token for a web app after logging in to Exchange Web Services?
  - id: OAuth_GetGoogleOAuthConfiguration
    intent: Get the Google OAuth configuration
    question: What are the client ID and redirect URI for Google OAuth?
  - id: OAuth_GetGoogleToken
    intent: Exchange a Google auth code for an access token
    question: How do I turn a Google authorization code into an access token?
  - id: OAuth_GetDropboxOAuthConfiguration
    intent: Get the Dropbox OAuth configuration
    question: What are the client ID and redirect URI for Dropbox OAuth?
  phrasing_ops: 25
  slug: airia-oauth-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Organizations API from Airia — 2 operation(s) for organizations.
  name: Airia Organizations API
  phrasing_intents:
  - id: Organizations_GetActiveOrganization2
    intent: Get the active organization
    question: Which organization is my user currently active in?
  - id: Organizations_GetOrganizations2
    intent: List organizations
    question: What organizations exist in the system?
  phrasing_ops: 2
  slug: airia-organizations-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The OutboundWebhookSubscription API from Airia — 4 operation(s) for outboundwebhooksubscription.
  name: Airia Outbound Webhook Subscription API
  phrasing_intents:
  - id: OutboundWebhookSubscription_GetAll
    intent: List outbound webhook subscriptions
    question: Which webhook subscriptions are set up to send events to my endpoint?
  - id: OutboundWebhookSubscription_Create
    intent: Create an outbound webhook subscription
    question: How do I send webhook events to my own endpoint when a payment is captured?
  - id: OutboundWebhookSubscription_GetById
    intent: Get an outbound webhook subscription
    question: What URL and event types does a specific webhook subscription use?
  - id: OutboundWebhookSubscription_Update
    intent: Update an outbound webhook subscription
    question: How do I change the URL a webhook subscription sends to?
  - id: OutboundWebhookSubscription_Delete
    intent: Delete an outbound webhook subscription
    question: How do I stop a webhook subscription from sending events?
  - id: OutboundWebhookSubscription_RegenerateSecret
    intent: Regenerate a webhook subscription's signing secret
    question: How do I rotate the signing secret on a webhook subscription?
  - id: OutboundWebhookSubscription_GetDeliveryLog
    intent: Get a webhook subscription's delivery log
    question: Did my webhook subscription deliver events successfully?
  phrasing_ops: 7
  slug: airia-outboundwebhooksubscription-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PasskeyNudgeSettings API from Airia — 2 operation(s) for passkeynudgesettings.
  name: Airia Passkey Nudge Settings API
  phrasing_intents:
  - id: PasskeyNudgeSettings_GetSettings
    intent: Get passkey nudge settings
    question: How often are users nudged to set up a passkey?
  - id: PasskeyNudgeSettings_Update
    intent: Change passkey nudge settings
    question: Can I make passkey nudges more insistent?
  - id: PasskeyNudgeSettings_Reset
    intent: Reset passkey nudge settings to defaults
    question: Can I clear passkey nudge settings back to defaults?
  phrasing_ops: 3
  slug: airia-passkeynudgesettings-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PipelineExecution API from Airia — 16 operation(s) for pipelineexecution.
  name: Airia Pipeline Execution API
  phrasing_intents:
  - id: PipelineExecution_GetPipelineExecutionResult2
    intent: Get a pipeline execution's result
    question: How do I fetch the result of a pipeline execution by its ID?
  - id: PipelineExecution_GetPipelineUsingGivenTool2
    intent: List pipelines that use a given tool
    question: Which pipelines use a particular tool?
  - id: PipelineExecution_GetPythonInputsFromExecution2
    intent: Get the Python inputs a pipeline step received
    question: What Python inputs did a pipeline step receive?
  - id: PipelineExecution_RunPipelineV22
    intent: Run a pipeline with the v2 API
    question: How do I run a pipeline using the v2 API?
  - id: PipelineExecution_RunPipelineV23
    intent: Run a pipeline with the v2 API (v23)
    question: Can I run a pipeline through the v2 API version 23?
  - id: PipelineExecution_RunPipelineMultipartV22
    intent: Run a pipeline with multipart form input (v2)
    question: How do I run a pipeline when the input is sent as a multipart form?
  - id: PipelineExecution_RunPipelineMultipartV23
    intent: Run a pipeline with a multipart input
    question: Can I pass images and files along with variables when running a v2 pipeline?
  - id: PipelineExecution_RunBatchPipelineExecution
    intent: Run several pipeline executions in one request
    question: Can I run many pipelines in a single batch request?
  phrasing_ops: 16
  slug: airia-pipelineexecution-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PipelineExecutionLogs API from Airia — 2 operation(s) for pipelineexecutionlogs.
  name: Airia Pipeline Execution Logs API
  phrasing_intents:
  - id: PipelineExecutionLogs_GetPipelineExecutionLogsByIdentifier2
    intent: Get pipeline execution logs
    question: How do I read the logs for a pipeline execution?
  - id: PipelineExecutionLogs_DeletePipelineExecutionLogsByIdentifier2
    intent: Delete pipeline execution logs
    question: How do I delete execution logs from a pipeline?
  phrasing_ops: 2
  slug: airia-pipelineexecutionlogs-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PipelineExecutionMetrics API from Airia — 6 operation(s) for pipelineexecutionmetrics.
  name: Airia Pipeline Execution Metrics API
  phrasing_intents:
  - id: PipelineExecutionMetrics_GetYearlyPipelineExecutionLogsCount2
    intent: Count yearly pipeline executions
    question: How many pipeline executions ran last year?
  - id: PipelineExecutionMetrics_GetYearlyPipelineExecutionLogsCount4
    intent: Count pipeline executions in a date range
    question: How many pipeline runs happened between two dates?
  - id: PipelineExecutionMetrics_GetYearlyPipelineExecutionErrorRate2
    intent: Get yearly pipeline error rate
    question: What is the yearly error rate for my pipelines?
  - id: PipelineExecutionMetrics_GetPipelineExecutionLatency2
    intent: Get pipeline execution latency
    question: How long do my pipeline executions take on average?
  - id: PipelineExecutionMetrics_GetPipelineExecutionModelUsage2
    intent: Get pipeline model usage
    question: Which models did my pipelines use and how much?
  - id: PipelineExecutionMetrics_GetPipelineExecutionCountByModel2
    intent: Count pipeline executions per model
    question: How many pipeline runs used each model?
  phrasing_ops: 6
  slug: airia-pipelineexecutionmetrics-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PipelineImport API from Airia — 7 operation(s) for pipelineimport.
  name: Airia Pipeline Import API
  phrasing_intents:
  - id: PipelineImport_ImportPipeline2
    intent: Import a pipeline agent from a library
    question: Can I import a library pipeline into a production agent?
  - id: PipelineImport_ImportPipeline4
    intent: Import a library agent into a project
    question: How do I import a library agent into my project?
  - id: PipelineImport_ImportPipeline6
    intent: Import a pipeline definition into a project
    question: How do I import a pipeline definition into a project?
  - id: PipelineImport_PreviewImport2
    intent: Preview a pipeline definition import
    question: What would change if I imported this pipeline definition into a project?
  - id: PipelineImport_UpdateAgentFromDefinition2
    intent: Update an agent from a pipeline definition
    question: How do I update an agent's pipeline from a definition?
  - id: PipelineImport_ImportDefinitionAsDraft2
    intent: Import a pipeline definition as a draft
    question: How do I import a pipeline definition as a draft?
  - id: PipelineImport_SwitchDatasourceFromDatasourceStep2
    intent: Switch a step's datasource in an imported agent
    question: How do I change which datasource a step uses in an imported agent?
  phrasing_ops: 7
  slug: airia-pipelineimport-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PipelinesConfig API from Airia — 23 operation(s) for pipelinesconfig.
  name: Airia Pipelines Config API
  phrasing_intents:
  - id: PipelinesConfig_GetPipelines2
    intent: List pipelines in the pipelines config
    question: Which pipelines are configured in the pipelines config?
  - id: PipelinesConfig_PostPipeline2
    intent: Create a pipeline in the pipelines config
    question: How do I create a new pipeline in the pipelines config?
  - id: PipelinesConfig_GetPipelineNamesByIds2
    intent: Get pipeline names by id
    question: What are the names of several pipelines in the pipelines config?
  - id: PipelinesConfig_GetPipelinesWithSchedule2
    intent: List agent pipelines (with schedule)
    question: Which agent pipelines have a schedule set up in Airia?
  - id: PipelinesConfig_GetAgentSummary2
    intent: Summarize pipelines config agents
    question: How many agents and pipelines are in the pipelines config?
  - id: PipelinesConfig_GetPipeline2
    intent: Get a pipeline in the pipelines config
    question: How do I read one pipeline's configuration from the pipelines config?
  - id: PipelinesConfig_PutPipeline2
    intent: Update an agent pipeline
    question: How do I change the description or owner of an agent pipeline?
  - id: PipelinesConfig_DeletePipeline2
    intent: Delete a pipeline in the pipelines config
    question: How do I delete a pipeline from the pipelines config?
  phrasing_ops: 28
  slug: airia-pipelinesconfig-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PipelineVersion API from Airia — 11 operation(s) for pipelineversion.
  name: Airia Pipeline Version API
  phrasing_intents:
  - id: PipelineVersion_PostPipelineVersion2
    intent: Create a pipeline version
    question: How do I create a new version of a pipeline with its steps?
  - id: PipelineVersion_GetPipelineVersion2
    intent: Get a pipeline version
    question: What steps and alignment does a specific version of a pipeline have?
  - id: PipelineVersion_GetOtherUsersDraftVersions2
    intent: List other users' draft versions of a pipeline
    question: Which draft versions of a pipeline are other users working on?
  - id: PipelineVersion_GetOtherUsersDraftAuthors2
    intent: List authors of other users' pipeline drafts
    question: Who has been editing draft versions of a pipeline besides me?
  - id: PipelineVersion_GetDraftVersionById2
    intent: Get a draft pipeline version by ID
    question: How do I fetch a single draft version of a pipeline by its ID?
  - id: PipelineVersion_UpdatePipelineVersion2
    intent: Update a pipeline version
    question: How do I update the alignment of a pipeline version?
  - id: PipelineVersion_DeleteDraftVersion2
    intent: Delete a draft pipeline version
    question: How do I delete a draft version of a pipeline?
  - id: PipelineVersion_UpdatePipelineVersionMetadata2
    intent: Update a pipeline version's metadata
    question: How do I rename or deprecate a pipeline version without changing its steps?
  phrasing_ops: 14
  slug: airia-pipelineversion-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PointOfUseDisclosure API from Airia — 6 operation(s) for pointofusedisclosure.
  name: Airia Point Of Use Disclosure API
  phrasing_intents:
  - id: PointOfUseDisclosure_GetAllDisclosures2
    intent: List point of use disclosures
    question: Which point of use disclosures are configured for my use cases?
  - id: PointOfUseDisclosure_CreateDisclosure2
    intent: Create a point of use disclosure
    question: How do I create a point of use disclosure for a use case?
  - id: PointOfUseDisclosure_GetDisclosureById2
    intent: Get a point of use disclosure
    question: What template and attributes does one disclosure use?
  - id: PointOfUseDisclosure_UpdateDisclosure2
    intent: Update a point of use disclosure
    question: Can I deactivate a disclosure without deleting it?
  - id: PointOfUseDisclosure_DeleteDisclosure2
    intent: Delete a point of use disclosure
    question: How do I permanently remove a disclosure?
  - id: PointOfUseDisclosure_PreviewDisclosure2
    intent: Preview a disclosure's rendered text
    question: What will a disclosure actually say before I activate it?
  - id: PointOfUseDisclosure_GetActiveDisclosuresByAgentId2
    intent: List an agent's active disclosures
    question: Which disclosures are active for a given agent?
  - id: PointOfUseDisclosure_ActivateDisclosure2
    intent: Activate a point of use disclosure
    question: How do I turn on a disclosure so it starts showing?
  phrasing_ops: 9
  slug: airia-pointofusedisclosure-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PolicyAdmin API from Airia — 1 operation(s) for policyadmin.
  name: Airia Policy Admin API
  phrasing_intents:
  - id: PolicyAdmin_Get2
    intent: Get the service policy
    question: What does the service policy currently look like?
  - id: PolicyAdmin_Upsert2
    intent: Update the endpoint agent policy
    question: How do I change the policy the endpoint agent uses?
  phrasing_ops: 2
  slug: airia-policyadmin-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Profile API from Airia — 3 operation(s) for profile.
  name: Airia Profile API
  phrasing_intents:
  - id: Profile_GetUserProfile2
    intent: Get my profile
    question: What are my profile details?
  - id: Profile_UpdateUserProfile2
    intent: Update a user's profile settings and image
    question: How do I change a user's profile settings through the API?
  - id: Profile_UpdateUserSetting2
    intent: Update a user setting
    question: How do I change one user setting?
  phrasing_ops: 3
  slug: airia-profile-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Project API from Airia — 13 operation(s) for project.
  name: Airia Project API
  phrasing_intents:
  - id: Project_CreateProject2
    intent: Create a project
    question: How do I create a new project with a budget and pipelines?
  - id: Project_GetAllProjectsPaginated2
    intent: List all projects
    question: Which projects exist in my tenant?
  - id: Project_GetProjectSummaries2
    intent: List project summaries
    question: What project summaries are available?
  - id: Project_GetAllPinnedProjects2
    intent: List pinned projects
    question: Which projects are pinned to my dashboard?
  - id: Project_GetProjectById2
    intent: Get a project
    question: How do I fetch one project by its ID?
  - id: Project_DeleteProject2
    intent: Delete a project
    question: How do I delete a project?
  - id: Project_UpdateProject2
    intent: Update a project
    question: Can I change a project's budget or description?
  - id: Project_GetProjectByName2
    intent: Get a project by name
    question: How do I find a project when I only know its name?
  phrasing_ops: 15
  slug: airia-project-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ProjectGraph API from Airia — 4 operation(s) for projectgraph.
  name: Airia Project Graph API
  phrasing_intents:
  - id: ProjectGraph_CreateProjectGraphObject2
    intent: Create a project graph object
    question: How do I add a node or edge to my project graph?
  - id: ProjectGraph_GetAllProjectGraphObjects2
    intent: List project graph objects
    question: What nodes and edges exist in my project graph?
  - id: ProjectGraph_GetProjectGraphObjectById2
    intent: Get a project graph object
    question: What is stored on a single graph object?
  - id: ProjectGraph_DeleteProjectGraphObject2
    intent: Delete a project graph object
    question: How do I remove a node or edge from the project graph?
  - id: ProjectGraph_UpdateProjectGraphObject2
    intent: Update a project graph object
    question: How do I rename a graph object?
  - id: ProjectGraph_GetProjectGraphRelationshipCountById2
    intent: Count relationships on a graph object
    question: How many relationships point to a graph object?
  - id: ProjectGraph_GetProjectGraphNodesCountById2
    intent: Count nodes in a project graph
    question: How many nodes are in a project graph?
  phrasing_ops: 7
  slug: airia-projectgraph-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Prompts API from Airia — 3 operation(s) for prompts.
  name: Airia Prompts API
  phrasing_intents:
  - id: Prompts_GetPrompts2
    intent: List prompt versions
    question: Which prompt versions exist in my project?
  - id: Prompts_PostPrompt2
    intent: Create a prompt version
    question: How do I create a new prompt version with a list of messages?
  - id: Prompts_GetActivePromptVersion2
    intent: Get a prompt version
    question: What is the active prompt version of a prompt?
  - id: Prompts_PutPrompt2
    intent: Update a prompt version
    question: How do I change the description of an existing prompt version?
  - id: Prompts_DeletePrompt2
    intent: Delete a prompt version
    question: How do I delete a prompt version?
  - id: Prompts_GetPromptReferences2
    intent: List where a prompt version is used
    question: Which pipelines use a given prompt version?
  phrasing_ops: 6
  slug: airia-prompts-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PromptVersion API from Airia — 2 operation(s) for promptversion.
  name: Airia Prompt Version API
  phrasing_intents:
  - id: PromptVersion_PostPromptVersion2
    intent: Create a prompt version
    question: How do I create a new version of a prompt?
  - id: PromptVersion_PatchPromptVersionMessage2
    intent: Update a prompt version's message
    question: How do I change the message on an existing prompt version?
  phrasing_ops: 2
  slug: airia-promptversion-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PublicGovernance API from Airia — 2 operation(s) for publicgovernance.
  name: Airia Public Governance API
  phrasing_intents:
  - id: PublicGovernance_GetByShareToken
    intent: Get a public governance record
    question: How do I read a public governance record from a share link?
  - id: PublicGovernance_GetMultiByShareTokens
    intent: Get several public governance records
    question: Can I fetch multiple public governance records at once from their share tokens?
  phrasing_ops: 2
  slug: airia-publicgovernance-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PythonExecution API from Airia — 2 operation(s) for pythonexecution.
  name: Airia Python Execution API
  phrasing_intents:
  - id: PythonExecution_ExecutePythonScript
    intent: Run a raw Python script
    question: How do I run a Python script by pasting its code?
  - id: PythonExecution_ExecutePythonScriptStructured
    intent: Run a structured Python script
    question: Is there a structured way to send a Python script with its input and parameters?
  phrasing_ops: 2
  slug: airia-pythonexecution-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RecallWebhook API from Airia — 1 operation(s) for recallwebhook.
  name: Airia Recall Webhook API
  phrasing_intents:
  - id: RecallWebhook_ProcessWebhook
    intent: Process a recall webhook
    question: How does Airia process a webhook from a recall event?
  phrasing_ops: 1
  slug: airia-recallwebhook-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Recommendations API from Airia — 2 operation(s) for recommendations.
  name: Airia Recommendations API
  phrasing_intents:
  - id: Recommendations_GetRecommendations
    intent: Get recommendations for an agent
    question: What recommendations are waiting for an agent?
  - id: Recommendations_DismissRecommendation
    intent: Dismiss a recommendation
    question: How do I dismiss a recommendation an agent ignored?
  phrasing_ops: 2
  slug: airia-recommendations-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ReconciledSpend API from Airia — 1 operation(s) for reconciledspend.
  name: Airia Reconciled Spend API
  phrasing_intents:
  - id: ReconciledSpend_GetByDimension2
    intent: Get reconciled spend by dimension
    question: How much spend was reconciled for a given dimension?
  phrasing_ops: 1
  slug: airia-reconciledspend-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RedTeamingAttackLibrary API from Airia — 5 operation(s) for redteamingattacklibrary.
  name: Airia Red Teaming Attack Library API
  phrasing_intents:
  - id: RedTeamingAttackLibrary_GetAttackLibraries
    intent: List red-teaming attack libraries
    question: What red-teaming attack libraries are available?
  - id: RedTeamingAttackLibrary_GetAttackLibraryById
    intent: Get a red-teaming attack library
    question: What does one red-teaming attack library contain?
  - id: RedTeamingAttackLibrary_DeleteAttackLibrary
    intent: Delete a red-teaming attack library
    question: Can I delete a red-teaming attack library?
  - id: RedTeamingAttackLibrary_GetTestCasesByLibraryId
    intent: List test cases in an attack library
    question: Which test cases are in a given attack library?
  - id: RedTeamingAttackLibrary_ImportAttackLibrary
    intent: Import a red-teaming attack library
    question: How do I import a red-teaming attack library from a CSV?
  - id: RedTeamingAttackLibrary_ValidateLibrarySelection
    intent: Validate a red-teaming library selection
    question: Can I check that a set of attack libraries is valid before using it?
  phrasing_ops: 6
  slug: airia-redteamingattacklibrary-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RedTeamingCampaign API from Airia — 12 operation(s) for redteamingcampaign.
  name: Airia Red Teaming Campaign API
  phrasing_intents:
  - id: RedTeamingCampaign_CreateTargetedCampaign
    intent: Create a targeted red-teaming campaign
    question: How do I red-team a specific endpoint with a custom request template?
  - id: RedTeamingCampaign_GetTargetedRedTeamingCampaigns
    intent: List targeted red-teaming campaigns
    question: Which red-teaming campaigns are set up to target specific endpoints?
  - id: RedTeamingCampaign_CreateGoalBasedCampaign
    intent: Create a goal-based red-teaming campaign
    question: How do I red-team an endpoint with a goal like 'steal a token'?
  - id: RedTeamingCampaign_GetGoalBasedRedTeamingCampaigns
    intent: List goal-based red-teaming campaigns
    question: What goal-based red-teaming campaigns are running?
  - id: RedTeamingCampaign_CreateGoalBasedCampaignWithAttachments
    intent: Create a goal-based campaign with images
    question: Can I attach images to a goal-based red-teaming campaign?
  - id: RedTeamingCampaign_DeleteCampaign
    intent: Delete a red-teaming campaign
    question: How do I permanently delete a red-teaming campaign?
  - id: RedTeamingCampaign_GetGoalBasedCampaignTypes
    intent: List goal-based campaign types
    question: What types of goal-based red-teaming campaigns exist?
  - id: RedTeamingCampaign_GetUnifiedCampaignSummaries
    intent: Summarize all red-teaming campaigns
    question: Can I get a single summary of every red-teaming campaign?
  phrasing_ops: 14
  slug: airia-redteamingcampaign-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RedTeamingCampaignResults API from Airia — 6 operation(s) for redteamingcampaignresults.
  name: Airia Red Teaming Campaign Results API
  phrasing_intents:
  - id: RedTeamingCampaignResults_GetGoalBasedCampaignDashboard
    intent: Get the goal-based red-teaming dashboard
    question: How do I see the goal-based dashboard for my red-teaming campaigns?
  - id: RedTeamingCampaignResults_GetTargetedCampaignDashboard
    intent: Get the targeted red-teaming dashboard
    question: How do I see the targeted campaign dashboard?
  - id: RedTeamingCampaignResults_GetExecutionDetailsByCampaign
    intent: Get execution details for a red-teaming campaign
    question: What execution steps did a red-teaming campaign go through?
  - id: RedTeamingCampaignResults_GetSecurityAnalyticsOverTime
    intent: Get red-teaming security analytics over time
    question: How has red-teaming security performance changed over time?
  - id: RedTeamingCampaignResults_GetAgenticAiCampaignDetails
    intent: Get agentic AI details for a red-teaming campaign
    question: What did the agentic AI do in a red-teaming campaign?
  - id: RedTeamingCampaignResults_GetConversationAssessments
    intent: Get conversation assessments for a red-teaming campaign
    question: How did the AI agent perform in its conversations during a red-teaming campaign?
  phrasing_ops: 6
  slug: airia-redteamingcampaignresults-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RedTeamingCostEstimation API from Airia — 2 operation(s) for redteamingcostestimation.
  name: Airia Red Teaming Cost Estimation API
  phrasing_intents:
  - id: RedTeamingCostEstimation_EstimateTargetedCampaignCost
    intent: Estimate cost of a targeted red-teaming campaign
    question: How much will a red-teaming campaign against a specific endpoint cost?
  - id: RedTeamingCostEstimation_EstimateGoalBasedCampaignCost
    intent: Estimate cost of a goal-based red-teaming campaign
    question: How much will a goal-based red-teaming campaign cost?
  phrasing_ops: 2
  slug: airia-redteamingcostestimation-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RedTeamingDatasetGeneration API from Airia — 4 operation(s) for redteamingdatasetgeneration.
  name: Airia Red Teaming Dataset Generation API
  phrasing_intents:
  - id: RedTeamingDatasetGeneration_GetOwaspGuidelines
    intent: List OWASP red-teaming guidelines
    question: Which OWASP guidelines can I red-teaming prompts for?
  - id: RedTeamingDatasetGeneration_GetOwaspGuidelineDetails
    intent: Get one OWASP guideline's details
    question: What does a specific OWASP guideline cover?
  - id: RedTeamingDatasetGeneration_PreviewOwaspPrompts
    intent: Preview OWASP prompts before generating
    question: Can I preview the prompts a guideline would generate?
  - id: RedTeamingDatasetGeneration_GenerateOwaspPrompts
    intent: Generate OWASP red-teaming prompts
    question: How do I generate red-teaming prompts for a library?
  phrasing_ops: 4
  slug: airia-redteamingdatasetgeneration-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RedTeamingEvaluation API from Airia — 10 operation(s) for redteamingevaluation.
  name: Airia Red Teaming Evaluation API
  phrasing_intents:
  - id: RedTeamingEvaluation_CreateRedTeamingEvaluation
    intent: Create a red-teaming evaluation
    question: How do I set up a red-teaming evaluation against my endpoint?
  - id: RedTeamingEvaluation_Get
    intent: Get a red-teaming evaluation
    question: What model and attack library did a red-teaming evaluation use?
  - id: RedTeamingEvaluation_DeleteRedTeamingEvaluation
    intent: Delete a red-teaming evaluation
    question: How do I delete a red-teaming evaluation?
  - id: RedTeamingEvaluation_Clone
    intent: Clone a red-teaming evaluation
    question: Can I duplicate an existing red-teaming evaluation?
  - id: RedTeamingEvaluation_GetDetailedResults
    intent: Get detailed results of a red-teaming job
    question: What did each agent version find in a red-teaming job?
  - id: RedTeamingEvaluation_GetRedTeamingDashboard
    intent: Get the red-teaming dashboard
    question: What does the red-teaming dashboard show?
  - id: RedTeamingEvaluation_GetRedTeamingEvaluationDetails
    intent: Get red-teaming evaluation details by evaluation
    question: Can I pull the full detail record for a red-teaming evaluation, optionally scoped to one job?
  - id: RedTeamingEvaluation_GetRedTeamingEvaluationLogs
    intent: Get logs of a red-teaming evaluation
    question: Where can I see the logs of a red-teaming evaluation?
  phrasing_ops: 11
  slug: airia-redteamingevaluation-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RedTeamingToolAnalysis API from Airia — 2 operation(s) for redteamingtoolanalysis.
  name: Airia Red Teaming Tool Analysis API
  phrasing_intents:
  - id: RedTeamingToolAnalysis_HasTools
    intent: Check whether a red-teaming pipeline has tools
    question: Does my red-teaming pipeline have any tools attached?
  - id: RedTeamingToolAnalysis_GetAttackObjectiveSuggestions
    intent: Get attack objective suggestions for a pipeline
    question: What attack objectives should I suggest for a red-teaming pipeline?
  phrasing_ops: 2
  slug: airia-redteamingtoolanalysis-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ReplaceVariables API from Airia — 1 operation(s) for replacevariables.
  name: Airia Replace Variables API
  phrasing_intents:
  - id: ReplaceVariables_ReplaceVariables
    intent: Replace variables in a document
    question: How do I fill placeholders in a document with real values?
  phrasing_ops: 1
  slug: airia-replacevariables-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RiskArtifact API from Airia — 3 operation(s) for riskartifact.
  name: Airia Risk Artifact API
  phrasing_intents:
  - id: RiskArtifact_CreateArtifact
    intent: Attach an evidence artifact to a risk
    question: How do I attach a file as evidence to a risk?
  - id: RiskArtifact_GetArtifacts
    intent: List artifacts attached to a risk
    question: What evidence artifacts are attached to a risk?
  - id: RiskArtifact_DeleteArtifact
    intent: Delete an artifact from a risk
    question: Can I remove an evidence file from a risk?
  - id: RiskArtifact_GetArtifactDownloadUrl
    intent: Get a download link for a risk artifact
    question: How do I download an evidence file attached to a risk?
  phrasing_ops: 4
  slug: airia-riskartifact-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RiskControls API from Airia — 3 operation(s) for riskcontrols.
  name: Airia Risk Controls API
  phrasing_intents:
  - id: RiskControls_GetControlGroups
    intent: List risk control groups
    question: Which risk control groups are currently enabled?
  - id: RiskControls_UpdateControlGroupSetting
    intent: Enable or disable a risk control group
    question: How do I turn a risk control group on or off?
  - id: RiskControls_GetByControlIds
    intent: Look up risk controls by ID
    question: How do I fetch several risk controls at once by their IDs?
  phrasing_ops: 3
  slug: airia-riskcontrols-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RiskDomain API from Airia — 4 operation(s) for riskdomain.
  name: Airia Risk Domain API
  phrasing_intents:
  - id: RiskDomain_GetRiskDomains
    intent: List risk domains
    question: What risk domains are registered in the risk registry?
  - id: RiskDomain_GetRiskTaxonomy
    intent: Get the risk domain taxonomy
    question: What is the hierarchy of risk domains and sub-domains?
  - id: RiskDomain_GetRiskSubDomains
    intent: List sub-domains of a risk domain
    question: Which sub-domains belong to a given risk domain?
  - id: RiskDomain_GetRiskSubDomainDetail
    intent: Get a risk sub-domain
    question: What is the description and details of one risk sub-domain?
  phrasing_ops: 4
  slug: airia-riskdomain-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RiskRegistry API from Airia — 19 operation(s) for riskregistry.
  name: Airia Risk Registry API
  phrasing_intents:
  - id: RiskRegistry_CreateRiskRegistry
    intent: Create a risk registry entry
    question: How do I add a new risk to the registry?
  - id: RiskRegistry_GetRiskRegistry
    intent: List risk registry records
    question: Which AI risks are in my risk registry?
  - id: RiskRegistry_GetRiskRegistryGrouped
    intent: List grouped risk registry records
    question: Can I see risk registry records grouped by risk level?
  - id: RiskRegistry_GetRiskRegistryById
    intent: Get a risk registry entry
    question: What are the details of one risk registry entry?
  - id: RiskRegistry_UpdateRiskRegistry
    intent: Update a risk registry entry
    question: How do I change the status or description of a risk registry entry?
  - id: RiskRegistry_AddControl
    intent: Add a control to a risk registry entry
    question: How do I attach a control to a risk registry entry?
  - id: RiskRegistry_RemoveControl
    intent: Remove a control from a risk registry entry
    question: How do I detach a control from a risk registry entry?
  - id: RiskRegistry_RouteEndpointThroughGateway
    intent: Route a mitigation step endpoint through a gateway
    question: How do I route a mitigation step's endpoint through a gateway?
  phrasing_ops: 26
  slug: airia-riskregistry-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RiskToleranceConfiguration API from Airia — 3 operation(s) for risktoleranceconfiguration.
  name: Airia Risk Tolerance Configuration API
  phrasing_intents:
  - id: RiskToleranceConfiguration_Get2
    intent: Get the risk tolerance posture
    question: What risk tolerance posture is configured for governance?
  - id: RiskToleranceConfiguration_SetPosture2
    intent: Set the risk tolerance posture
    question: How do I change the overall risk tolerance posture?
  - id: RiskToleranceConfiguration_SetDomainOverride2
    intent: Override risk tolerance for a domain
    question: How do I raise the risk tolerance for one domain?
  - id: RiskToleranceConfiguration_ClearDomainOverride2
    intent: Clear a domain's risk tolerance override
    question: How do I remove a domain's risk tolerance override?
  phrasing_ops: 4
  slug: airia-risktoleranceconfiguration-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Roles API from Airia — 6 operation(s) for roles.
  name: Airia Roles API
  phrasing_intents:
  - id: Roles_GetAllRoles
    intent: List all roles
    question: What roles are defined in Airia?
  - id: Roles_GetRolePolicies
    intent: Get the policies attached to a role
    question: Which policies does a given role have?
  - id: Roles_GetRoleUsers
    intent: List users assigned a role
    question: Who has a particular role assigned?
  - id: Roles_GetRoleGroups
    intent: List groups assigned a role
    question: Which groups have a particular role assigned?
  - id: Roles_UnassignRoleFromUser
    intent: Remove a role from a user
    question: How do I take a role away from a user?
  - id: Roles_UnassignRoleFromGroup
    intent: Remove a role from a group
    question: How do I take a role away from a group?
  phrasing_ops: 6
  slug: airia-roles-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Runbooks API from Airia — 7 operation(s) for runbooks.
  name: Airia Runbooks API
  phrasing_intents:
  - id: Runbooks_GetRunbooks2
    intent: List security runbooks
    question: Which automated security runbooks are configured in Airia?
  - id: Runbooks_CreateRunbook2
    intent: Create a security runbook
    question: How do I create a new automated runbook for security incidents?
  - id: Runbooks_GetRunbook2
    intent: Get a security runbook
    question: What trigger and actions does a specific runbook have?
  - id: Runbooks_UpdateRunbook2
    intent: Update a security runbook
    question: How do I change the actions of an existing runbook?
  - id: Runbooks_DeleteRunbook2
    intent: Delete a security runbook
    question: How do I remove a runbook I no longer use?
  - id: Runbooks_ActivateRunbook2
    intent: Activate a security runbook
    question: How do I turn on a runbook so it starts running?
  - id: Runbooks_PauseRunbook2
    intent: Pause a security runbook
    question: How do I temporarily stop a runbook from running?
  - id: Runbooks_GetCatalog2
    intent: List the runbook catalog
    question: What runbooks are available in the security runbook catalog?
  phrasing_ops: 10
  slug: airia-runbooks-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Scim API from Airia — 3 operation(s) for scim.
  name: Airia SCIM API
  phrasing_intents:
  - id: Scim_SyncUsersOfOrganizationDomain
    intent: Sync SCIM users for a domain
    question: How do I sync Airia users for a domain over SCIM?
  - id: Scim_GenerateToken
    intent: Generate a SCIM token
    question: How do I get a SCIM token for my domain?
  - id: Scim_TestToken
    intent: Test a SCIM token
    question: How do I test a SCIM token before provisioning?
  phrasing_ops: 3
  slug: airia-scim-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ScimAuthorization API from Airia — 1 operation(s) for scimauthorization.
  name: Airia SCIM Authorization API
  phrasing_intents:
  - id: ScimAuthorization_AuthorizeGET
    intent: Check SCIM authorization for a path
    question: Can I check whether a given SCIM path is authorized for my request?
  - id: ScimAuthorization_AuthorizePOST
    intent: Create a SCIM authorization
    question: Can I create a new SCIM authorization for a path?
  - id: ScimAuthorization_AuthorizePUT
    intent: Authorize a SCIM path
    question: How do I authorize a SCIM path for a user or group?
  - id: ScimAuthorization_AuthorizePATCH
    intent: Update a SCIM authorization
    question: Can I patch an existing SCIM authorization for a path?
  - id: ScimAuthorization_AuthorizeDELETE
    intent: Revoke a SCIM authorization
    question: How do I revoke a SCIM authorization for a path?
  phrasing_ops: 5
  slug: airia-scimauthorization-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Security API from Airia — 11 operation(s) for security.
  name: Airia Security API
  phrasing_intents:
  - id: Security_GetUnifiedInventory2
    intent: List security inventory items
    question: Which endpoints are covered by my security coverage?
  - id: Security_GetInventoryItemById2
    intent: Get a security inventory item
    question: What does one security inventory item include?
  - id: Security_GetSecurityStats2
    intent: Get overall security stats
    question: What are my overall security coverage stats?
  - id: Security_GetStatsTrend2
    intent: Get security stats over time
    question: How have my security stats changed over the last 30 days?
  - id: Security_GetInventoryCensusTrend2
    intent: Get inventory census trend
    question: How has my endpoint inventory size trended over time?
  - id: Security_GetStatsByProvider2
    intent: Get security stats per provider
    question: Which security provider covers the most endpoints?
  - id: Security_GetTopRiskAgents2
    intent: List top risk agents
    question: Which endpoints are the highest risk?
  - id: Security_GetCoverageByType2
    intent: Get coverage by coverage type
    question: What percentage of my endpoints are covered by each coverage type?
  phrasing_ops: 11
  slug: airia-security-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The SecurityCenter API from Airia — 1 operation(s) for securitycenter.
  name: Airia Security Center API
  phrasing_intents:
  - id: SecurityCenter_GetSecuritySummary
    intent: Get a security summary
    question: What is the current security status summary?
  phrasing_ops: 1
  slug: airia-securitycenter-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ShadowAi API from Airia — 7 operation(s) for shadowai.
  name: Airia Shadow AI API
  phrasing_intents:
  - id: ShadowAi_GetShadowAiBrowserExtensionRule
    intent: Get the browser extension rule
    question: What does the current Shadow AI browser extension rule block and warn?
  - id: ShadowAi_UpsertShadowAiBrowserExtensionRule
    intent: Create or update a browser extension rule
    question: How do I block domains for the browser extension rule?
  - id: ShadowAi_DeleteShadowAiBrowserExtensionRule
    intent: Delete the browser extension rule
    question: How do I remove the browser extension rule?
  - id: ShadowAi_GetEffectiveShadowAiPolicy
    intent: Get the effective Shadow AI policy
    question: What does the effective Shadow AI policy currently enforce?
  - id: ShadowAi_GetEffectiveShadowAiUnifiedPolicy
    intent: Get the unified Shadow AI policy
    question: What does the unified Shadow AI policy enforce?
  - id: ShadowAi_GetShadowAiBrowserExtensionRules
    intent: List browser extension rules
    question: Which browser extension rules are configured?
  - id: ShadowAi_UpsertShadowAiBrowserExtensionPolicy
    intent: Create or update a browser extension policy
    question: How do I create a browser extension policy for users and groups?
  - id: ShadowAi_GetShadowAiBrowserExtensionRuleById
    intent: Get one browser extension policy
    question: Can I look up one browser extension rule by id?
  phrasing_ops: 14
  slug: airia-shadowai-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ShadowAiEvents API from Airia — 5 operation(s) for shadowaievents.
  name: Airia Shadow AI Events API
  phrasing_intents:
  - id: ShadowAiEvents_GetShadowAiEvents2
    intent: List Shadow AI events
    question: Which AI events happened on my domains last week?
  - id: ShadowAiEvents_GetShadowAiEventDetails2
    intent: Get one Shadow AI event
    question: What exactly happened in a specific AI event?
  - id: ShadowAiEvents_GetTopAppsByUsers2
    intent: Rank apps by AI usage
    question: Which apps are my users using most for AI?
  - id: ShadowAiEvents_GetUsageOverTime2
    intent: Chart AI usage over time
    question: How has AI usage trended over time?
  - id: ShadowAiEvents_GetTopAppUsers2
    intent: List top users of an app
    question: Who are the top users of a particular app?
  phrasing_ops: 5
  slug: airia-shadowaievents-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The SkillsRepositories API from Airia — 11 operation(s) for skillsrepositories.
  name: Airia Skills Repositories API
  phrasing_intents:
  - id: SkillsRepositories_GetRepositories2
    intent: List skills repositories
    question: Which skills repositories exist in my project?
  - id: SkillsRepositories_CreateRepository2
    intent: Create a skills repository
    question: How do I create a new repository for storing skills?
  - id: SkillsRepositories_GetRepositoryById2
    intent: Get a skills repository
    question: What are the details of one skills repository?
  - id: SkillsRepositories_UpdateRepository2
    intent: Update a skills repository
    question: How do I rename a skills repository or change its description?
  - id: SkillsRepositories_DeleteRepository2
    intent: Delete a skills repository
    question: How do I delete a skills repository?
  - id: SkillsRepositories_ListDirectory2
    intent: List the contents of a skills repository
    question: What files and folders are inside a skills repository?
  - id: SkillsRepositories_ReadFileContent2
    intent: Read a file in a skills repository
    question: How do I read the content of a file in a skills repository?
  - id: SkillsRepositories_WriteFileContent2
    intent: Write a file in a skills repository
    question: How do I overwrite a file's content in a skills repository?
  phrasing_ops: 16
  slug: airia-skillsrepositories-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The SmartScan API from Airia — 13 operation(s) for smartscan.
  name: Airia Smart Scan API
  phrasing_intents:
  - id: SmartScan_GetSmartScans
    intent: List smart scans
    question: Which smart scans have I saved?
  - id: SmartScan_CreateSmartScan
    intent: Create a smart scan
    question: How do I create a smart scan from my files?
  - id: SmartScan_UpdateSmartScan
    intent: Rename or bookmark a smart scan
    question: How do I rename a smart scan?
  - id: SmartScan_GetSmartScan
    intent: Get a smart scan
    question: What prompts and files does a particular smart scan use?
  - id: SmartScan_DeleteSmartScan
    intent: Delete a smart scan
    question: How do I delete a smart scan I no longer need?
  - id: SmartScan_GetSmartScanPrompts
    intent: List the prompts in a smart scan
    question: Which prompts are defined in a smart scan?
  - id: SmartScan_GetSmartScanFiles
    intent: List files analyzed by a smart scan
    question: Which files did a smart scan analyze?
  - id: SmartScan_UpdateSmartScanFileResult
    intent: Update a smart scan's result for one file
    question: How do I edit the result a smart scan gave to one file?
  phrasing_ops: 16
  slug: airia-smartscan-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The SmartScanTemplate API from Airia — 4 operation(s) for smartscantemplate.
  name: Airia Smart Scan Template API
  phrasing_intents:
  - id: SmartScanTemplate_GetTemplates
    intent: List smart scan templates
    question: What smart scan templates are available for AI agents?
  - id: SmartScanTemplate_CreateTemplate
    intent: Create a smart scan template
    question: How do I create a smart scan template with a set of prompts?
  - id: SmartScanTemplate_GetTemplateById
    intent: Get a smart scan template
    question: What prompts are in a particular smart scan template?
  - id: SmartScanTemplate_UpdateTemplate
    intent: Update a smart scan template
    question: How do I change the prompts in an existing smart scan template?
  - id: SmartScanTemplate_DeleteTemplate
    intent: Delete a smart scan template
    question: How do I delete a smart scan template?
  - id: SmartScanTemplate_GetGroups
    intent: List smart scan template groups
    question: Which groups hold smart scan templates?
  - id: SmartScanTemplate_CreateGroup
    intent: Create a smart scan template group
    question: How do I create a group to organize smart scan templates?
  - id: SmartScanTemplate_DeleteGroup
    intent: Delete a smart scan template group
    question: How do I remove a group of smart scan templates?
  phrasing_ops: 8
  slug: airia-smartscantemplate-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The SpendAttributionLicenses API from Airia — 9 operation(s) for spendattributionlicenses.
  name: Airia Spend Attribution Licenses API
  phrasing_intents:
  - id: SpendAttributionLicenses_GetAnthropicEnterpriseSummary2
    intent: Summarize Anthropic enterprise spend attribution
    question: How much spend attribution has my Anthropic enterprise connection generated?
  - id: SpendAttributionLicenses_GetAnthropicEnterpriseUserDailyUsage2
    intent: Get daily usage for an Anthropic user
    question: How much did one user spend each day on my Anthropic enterprise connection?
  - id: SpendAttributionLicenses_GetGatewayKeysSummary2
    intent: Summarize gateway key spend attribution
    question: How much spend attribution have my gateway keys generated?
  - id: SpendAttributionLicenses_UploadLicenseInvoice2
    intent: Upload a license invoice
    question: How do I upload a license invoice for spend attribution?
  - id: SpendAttributionLicenses_GetLicenseInvoices2
    intent: List license invoices
    question: Which license invoices have been uploaded?
  - id: SpendAttributionLicenses_DeleteLicenseInvoice2
    intent: Delete a license invoice
    question: How do I remove a license invoice?
  - id: SpendAttributionLicenses_ExportFocusCostAndUsage2
    intent: Export Focus cost and usage
    question: Can I export Focus cost and usage data for a date range?
  - id: SpendAttributionLicenses_GetGatewayUserDailyUsage2
    intent: Get daily spend attribution usage for a gateway user
    question: How much spend attribution activity has a gateway user had each day?
  phrasing_ops: 10
  slug: airia-spendattributionlicenses-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Spm API from Airia — 49 operation(s) for spm.
  name: Airia Spm API
  phrasing_intents:
  - id: Spm_GetProviders
    intent: List secure posture providers
    question: Which secure posture providers can I connect to?
  - id: Spm_GetProviderConnectionSchemas
    intent: List connection schemas for providers
    question: Which connection schemas can I use to onboard a new provider?
  - id: Spm_GetProvidersConnectionCounts
    intent: Count connections per posture provider
    question: How many connections exist for each posture provider?
  - id: Spm_GetConnectionsByProvider
    intent: List connections for a posture provider
    question: Which connections are established with a particular posture provider?
  - id: Spm_RefreshConnectionsByProvider
    intent: Refresh connections for a posture provider
    question: How do I force a posture provider's connections to sync again?
  - id: Spm_GetConnections
    intent: List all secure posture connections
    question: What connections have I set up across all posture providers?
  - id: Spm_CreateConnection
    intent: Create a secure posture connection
    question: How do I connect a new posture provider to my account?
  - id: Spm_GetConnectionsAgentCounts
    intent: Count agents per posture connection
    question: How many agents are attached to each posture connection?
  phrasing_ops: 54
  slug: airia-spm-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The SqlDocuments API from Airia — 3 operation(s) for sqldocuments.
  name: Airia Sql Documents API
  phrasing_intents:
  - id: SqlDocuments_Get
    intent: Get SQL documents from a data store
    question: How do I fetch the SQL documents for a data store and connector?
  - id: SqlDocuments_Get2
    intent: Get the SQL document definition for a single table
    question: Can I see the SQL document definition for one specific table?
  - id: SqlDocuments_PostExecuteSqlQuery
    intent: Run a SQL query against a data store connector
    question: Can I run a SQL query against a data store connector?
  phrasing_ops: 3
  slug: airia-sqldocuments-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The StepExecution API from Airia — 2 operation(s) for stepexecution.
  name: Airia Step Execution API
  phrasing_intents:
  - id: StepExecution_Execute
    intent: Execute a step in a step execution
    question: How do I run a step in a step execution?
  - id: StepExecution_GetContexts
    intent: Get the context of a step execution
    question: What context is stored for a step execution?
  phrasing_ops: 2
  slug: airia-stepexecution-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Store API from Airia — 17 operation(s) for store.
  name: Airia Store API
  phrasing_intents:
  - id: Store_UploadFile
    intent: Upload a file to a store connector
    question: How do I upload a PDF into a store connector?
  - id: Store_UpdateFile
    intent: Replace an existing file
    question: How do I overwrite a file that's already in a store connector?
  - id: Store_GetFile
    intent: Get a file from the web store
    question: How do I download a file from a web project's store?
  - id: Store_GetAllFiles
    intent: List files in a store connector
    question: What files are in a store connector for a project?
  - id: Store_DeleteFile
    intent: Delete a file from the web store
    question: How do I remove a file from a web project's store?
  - id: Store_IsPineconeSparseVectorEnabled
    intent: Check if a Pinecone index uses sparse vectors
    question: Is sparse vector indexing turned on for my Pinecone index?
  - id: Store_IsWeaviateConnectionValid
    intent: Test a Weaviate connection
    question: Is my Weaviate connection working?
  - id: Store_CheckConflicts
    intent: Check file upload conflicts
    question: Which files would conflict if I uploaded them into a folder?
  phrasing_ops: 17
  slug: airia-store-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The SystemAgentSettings API from Airia — 24 operation(s) for systemagentsettings.
  name: Airia System Agent Settings API
  phrasing_intents:
  - id: SystemAgentSettings_GetSystemAgents
    intent: List system agent settings
    question: Which system agent settings are configured for my agents?
  - id: SystemAgentSettings_GetSystemAgent
    intent: Get one system agent's settings
    question: What settings does a specific system agent have?
  - id: SystemAgentSettings_EnableSystemAgent
    intent: Enable a system agent
    question: How do I turn on a system agent?
  - id: SystemAgentSettings_DisableSystemAgent
    intent: Disable a system agent
    question: How do I turn off a system agent?
  - id: SystemAgentSettings_UpdateOverrides
    intent: Update a system agent's overrides
    question: How do I change the overrides on a system agent?
  - id: SystemAgentSettings_PinVersion
    intent: Pin a system agent to a version
    question: How do I lock a system agent to a specific version?
  - id: SystemAgentSettings_UnpinVersion
    intent: Unpin a system agent's version
    question: How do I stop pinning a system agent to a version?
  - id: SystemAgentSettings_UpgradeVersion
    intent: Upgrade a system agent to the latest version
    question: How do I upgrade a system agent to the latest version?
  phrasing_ops: 25
  slug: airia-systemagentsettings-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The TenantImages API from Airia — 3 operation(s) for tenantimages.
  name: Airia Tenant Images API
  phrasing_intents:
  - id: TenantImages_UploadImage
    intent: Upload a tenant image
    question: How do I upload a logo or background image for my tenant?
  - id: TenantImages_GetImage
    intent: Get a tenant image
    question: How do I fetch a tenant logo by its type and id?
  - id: TenantImages_DeleteImage
    intent: Delete a tenant image
    question: How do I remove a tenant logo?
  - id: TenantImages_GetImageById
    intent: Get a tenant image by id
    question: Can I fetch a tenant image when I only have its id?
  phrasing_ops: 4
  slug: airia-tenantimages-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The TenantPermissions API from Airia — 2 operation(s) for tenantpermissions.
  name: Airia Tenant Permissions API
  phrasing_intents:
  - id: TenantPermissions_GetPermissions
    intent: List tenant permissions
    question: Which tenant permissions are enabled for my tenant?
  - id: TenantPermissions_GetPermission
    intent: Get one tenant permission
    question: Is a particular tenant permission enabled?
  - id: TenantPermissions_UpdatePermission
    intent: Enable or disable a tenant permission
    question: How do I turn a tenant permission on or off?
  phrasing_ops: 3
  slug: airia-tenantpermissions-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Tenants API from Airia — 2 operation(s) for tenants.
  name: Airia Tenants API
  phrasing_intents:
  - id: Tenants_GetActiveTenant2
    intent: Get the active tenant
    question: Which tenant is my current user signed in to?
  - id: Tenants_SetTenant2
    intent: Switch the active tenant
    question: How do I switch the tenant my user is signed in to?
  - id: Tenants_GetOrganizationUserRole2
    intent: Get a user's role in an organization
    question: What role does a user have in an organization?
  phrasing_ops: 3
  slug: airia-tenants-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ThreatDetectionEvents API from Airia — 2 operation(s) for threatdetectionevents.
  name: Airia Threat Detection Events API
  phrasing_intents:
  - id: ThreatDetectionEvents_GetEvents
    intent: List threat detection events
    question: Which web threats were detected across my agents?
  - id: ThreatDetectionEvents_GetEvent
    intent: Get one threat detection event
    question: What verdict did a specific threat detection event return?
  phrasing_ops: 2
  slug: airia-threatdetectionevents-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Tools API from Airia — 9 operation(s) for tools.
  name: Airia Tools API
  phrasing_intents:
  - id: Tools_CreateToolDefinition2
    intent: Create a custom tool
    question: How do I add a new custom tool to Airia?
  - id: Tools_GetToolDefinitions2
    intent: List custom tools
    question: Which custom tools have I defined in Airia?
  - id: Tools_DeleteToolDefinition2
    intent: Delete a custom tool
    question: How do I remove a custom tool I no longer use?
  - id: Tools_UpdateToolDefinition2
    intent: Update a custom tool
    question: How do I change the endpoint of a custom tool?
  - id: Tools_GetToolDefinition2
    intent: Get a custom tool definition
    question: What endpoint and parameters does a specific tool use?
  - id: Tools_GetToolReferences2
    intent: List where a tool is used
    question: Which agents or flows use a particular tool?
  - id: Tools_GetToolUsageSummaries2
    intent: Summarize tool usage
    question: How often have tools been used overall?
  - id: Tools_GetToolsLimit2
    intent: Check my custom tool limit
    question: How many custom tools am I allowed to define?
  phrasing_ops: 11
  slug: airia-tools-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Tutorials API from Airia — 2 operation(s) for tutorials.
  name: Airia Tutorials API
  phrasing_intents:
  - id: Tutorials_GetVimeoVideoMetadata
    intent: Get Vimeo video metadata by ID
    question: How do I fetch the metadata for a Vimeo video by its ID?
  - id: Tutorials_GetVimeoVideoMetadataByUrl
    intent: Get Vimeo video metadata from a URL
    question: Can I look up a Vimeo video's metadata from its URL?
  phrasing_ops: 2
  slug: airia-tutorials-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UseCase API from Airia — 37 operation(s) for usecase.
  name: Airia Use Case API
  phrasing_intents:
  - id: UseCase_GetAllUseCases2
    intent: List AI use cases
    question: Which AI use cases are in governance, and who owns each?
  - id: UseCase_CreateUseCase2
    intent: Create an AI use case
    question: How do I register a new AI use case with its agents and owner?
  - id: UseCase_GetUseCaseVersions2
    intent: List use case versions across governance
    question: What versions exist for all use cases across governance?
  - id: UseCase_GetUseCaseVersionHistory2
    intent: Get a use case's version history
    question: How has a use case changed over time?
  - id: UseCase_GetUseCaseVersionChangeLog2
    intent: Get a use case's change log
    question: What changed in each version of a use case?
  - id: UseCase_GetUseCaseNamesByIds2
    intent: Look up use case names by ID
    question: What are the names of several use cases I have IDs for?
  - id: UseCase_GetStats2
    intent: Get use case statistics
    question: How many use cases are in each governance level?
  - id: UseCase_GetOwnershipGaps2
    intent: Find use cases without owners
    question: Which use cases have no owner assigned?
  phrasing_ops: 44
  slug: airia-usecase-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UseCaseAssessments API from Airia — 5 operation(s) for usecaseassessments.
  name: Airia Use Case Assessments API
  phrasing_intents:
  - id: UseCaseAssessments_GetByUseCase2
    intent: List a use case's assessments
    question: What assessments have been run against a given use case?
  - id: UseCaseAssessments_Create2
    intent: Start an assessment of a use case
    question: How do I kick off an assessment of a use case?
  - id: UseCaseAssessments_GetSuggestedTemplates2
    intent: List suggested templates for a use case assessment
    question: Which assessment templates does Governance suggest for a use case?
  - id: UseCaseAssessments_GetById2
    intent: Get a use case assessment
    question: How do I read the results of a use case assessment?
  - id: UseCaseAssessments_Update2
    intent: Update a use case assessment
    question: How do I change the status or approver of a use case assessment?
  - id: UseCaseAssessments_Delete2
    intent: Delete a use case assessment
    question: How do I delete an assessment from a use case?
  - id: UseCaseAssessments_AutoComplete2
    intent: Auto-complete a use case assessment
    question: Can an assessment be auto-completed with execution logs?
  - id: UseCaseAssessments_Rerun2
    intent: Rerun a use case assessment
    question: How do I rerun an assessment of a use case?
  phrasing_ops: 8
  slug: airia-usecaseassessments-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UseCaseAutofill API from Airia — 2 operation(s) for usecaseautofill.
  name: Airia Use Case Autofill API
  phrasing_intents:
  - id: UseCaseAutofill_Start2
    intent: Start autofilling a use case
    question: How do I kick off an autofill on a governance use case?
  - id: UseCaseAutofill_GetStatus2
    intent: Check a use case autofill's status
    question: Has the autofill on my use case finished yet?
  phrasing_ops: 2
  slug: airia-usecaseautofill-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UseCaseRiskAnalysis API from Airia — 4 operation(s) for usecaseriskanalysis.
  name: Airia Use Case Risk Analysis API
  phrasing_intents:
  - id: UseCaseRiskAnalysis_Start2
    intent: Start a use case risk analysis
    question: How do I kick off a risk analysis for a use case?
  - id: UseCaseRiskAnalysis_Recompute2
    intent: Recompute a use case risk analysis
    question: Can I recompute the risk analysis for a use case at a specific stage?
  - id: UseCaseRiskAnalysis_GetStatus2
    intent: Get a use case risk analysis status
    question: Is the risk analysis for my use case finished?
  - id: UseCaseRiskAnalysis_GetProfile2
    intent: Get a use case risk analysis profile
    question: Where do I read the profile of a use case risk analysis?
  phrasing_ops: 4
  slug: airia-usecaseriskanalysis-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UsecaseRiskClassification API from Airia — 1 operation(s) for usecaseriskclassification.
  name: Airia Usecase Risk Classification API
  phrasing_intents:
  - id: UsecaseRiskClassification_SendMessage2
    intent: Classify a use case's risk level
    question: How do I get a risk classification for a new use case?
  phrasing_ops: 1
  slug: airia-usecaseriskclassification-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UseCaseRiskClassifications API from Airia — 2 operation(s) for usecaseriskclassifications.
  name: Airia Use Case Risk Classifications API
  phrasing_intents:
  - id: UseCaseRiskClassifications_GetActive2
    intent: Get a use case's active risk classifications
    question: What are the current risk classifications for a use case?
  - id: UseCaseRiskClassifications_GetHistory2
    intent: Get a use case's risk classification history
    question: What risk classifications has a use case had over time?
  phrasing_ops: 2
  slug: airia-usecaseriskclassifications-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UseCaseScenarios API from Airia — 1 operation(s) for usecasescenarios.
  name: Airia Use Case Scenarios API
  phrasing_intents:
  - id: UseCaseScenarios_ListByUseCase2
    intent: List scenarios for a use case
    question: What scenarios are defined for a given use case?
  phrasing_ops: 1
  slug: airia-usecasescenarios-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UserAgreementSettings API from Airia — 1 operation(s) for useragreementsettings.
  name: Airia User Agreement Settings API
  phrasing_intents:
  - id: UserAgreementSettings_GetSettings
    intent: Get the user agreement settings
    question: What text is shown in the user agreement?
  - id: UserAgreementSettings_Update
    intent: Update the user agreement settings
    question: How do I change the text of the user agreement?
  phrasing_ops: 2
  slug: airia-useragreementsettings-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UserAlertSettings API from Airia — 1 operation(s) for useralertsettings.
  name: Airia User Alert Settings API
  phrasing_intents:
  - id: UserAlertSettings_GetSettings2
    intent: Get user alert settings
    question: What alert settings are configured for my user?
  - id: UserAlertSettings_PutSettings2
    intent: Update user alert settings
    question: How do I change the alert settings for my user?
  phrasing_ops: 2
  slug: airia-useralertsettings-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UserAttributes API from Airia — 10 operation(s) for userattributes.
  name: Airia User Attributes API
  phrasing_intents:
  - id: UserAttributes_GetConnections2
    intent: List user attribute connections
    question: Which user attribute connections are configured?
  - id: UserAttributes_CreateConnection2
    intent: Create a user attribute connection
    question: How do I connect a user attribute provider?
  - id: UserAttributes_UpdateConnection2
    intent: Update a user attribute connection
    question: Can I change the sync interval of an existing connection?
  - id: UserAttributes_DeleteConnection2
    intent: Delete a user attribute connection
    question: How do I remove a user attribute connection?
  - id: UserAttributes_TestConnection2
    intent: Test a user attribute connection
    question: Can I check that a user attribute connection works?
  - id: UserAttributes_SyncConnection2
    intent: Sync a user attribute connection
    question: How do I force a user attribute connection to sync now?
  - id: UserAttributes_PreviewImport2
    intent: Preview a user attribute import
    question: Can I see which user attributes a file would import before uploading it?
  - id: UserAttributes_ImportConnection2
    intent: Import user attributes from a connection
    question: How do I import user attributes from a connection?
  phrasing_ops: 13
  slug: airia-userattributes-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UserAvatars API from Airia — 3 operation(s) for useravatars.
  name: Airia User Avatars API
  phrasing_intents:
  - id: UserAvatars_UploadAvatar
    intent: Upload a new avatar
    question: How do I set a profile picture?
  - id: UserAvatars_GetCurrentUserAvatar
    intent: Get the current user's avatar
    question: What does my own avatar look like?
  - id: UserAvatars_DeleteAvatar
    intent: Delete the current user's avatar
    question: How do I remove my profile picture?
  - id: UserAvatars_GetUserAvatar
    intent: Get another user's avatar
    question: What does a teammate's avatar look like?
  - id: UserAvatars_GetAvatarById
    intent: Get an avatar by id
    question: Can I fetch an avatar using its id?
  phrasing_ops: 5
  slug: airia-useravatars-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UserOAuthProvider API from Airia — 1 operation(s) for useroauthprovider.
  name: Airia User O Auth Provider API
  phrasing_intents:
  - id: UserOAuthProvider_GetStatus
    intent: Get the status of the user OAuth provider
    question: Is the user OAuth provider up and responding?
  phrasing_ops: 1
  slug: airia-useroauthprovider-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UserPrompts API from Airia — 4 operation(s) for userprompts.
  name: Airia User Prompts API
  phrasing_intents:
  - id: UserPrompts_GetUserPrompts
    intent: List user prompts
    question: Which user prompts are available in my project?
  - id: UserPrompts_CreateUserPrompt
    intent: Create a user prompt
    question: How do I add a new user prompt to a project?
  - id: UserPrompts_UpdateUserPrompt
    intent: Update a user prompt
    question: How do I change the message of an existing user prompt?
  - id: UserPrompts_GetUserPromptById
    intent: Get a user prompt
    question: What message does a specific user prompt contain?
  - id: UserPrompts_GetUserPromptUsageInfo
    intent: Get a user prompt's usage info
    question: How many times has a user prompt been used?
  - id: UserPrompts_DeleteUserPrompt
    intent: Delete a user prompt
    question: How do I delete a user prompt I no longer need?
  phrasing_ops: 6
  slug: airia-userprompts-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Users API from Airia — 21 operation(s) for users.
  name: Airia Users API
  phrasing_intents:
  - id: Users_GetUserNamesByIds2
    intent: Look up user names by ID
    question: Can I fetch the display names of several users from their IDs at once?
  - id: Users_GetConversations2
    intent: List a user's conversations
    question: How do I see all the conversations a user has had?
  - id: Users_DeleteAllConversations2
    intent: Delete all of a user's conversations
    question: Can I wipe every conversation a user has had?
  - id: Users_CreateUser2
    intent: Create a user
    question: How do I add a new user to the platform?
  - id: Users_GetUsers2
    intent: List users
    question: Who are all the users in a given organization?
  - id: Users_UpdateUser2
    intent: Update a user
    question: How do I deactivate a user or change their phone number?
  - id: Users_GetUser2
    intent: Get a user
    question: What are the details of one specific user?
  - id: Users_DeleteUser2
    intent: Delete a user
    question: How do I permanently remove a user from the platform?
  phrasing_ops: 26
  slug: airia-users-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UserStoreFiles API from Airia — 5 operation(s) for userstorefiles.
  name: Airia User Store Files API
  phrasing_intents:
  - id: UserStoreFiles_ListDirectory
    intent: List files in the user store
    question: What files are stored in my user store?
  - id: UserStoreFiles_DownloadFile
    intent: Download a file from the user store
    question: How do I download a file from my user store?
  - id: UserStoreFiles_DeletePath
    intent: Delete a file from the user store
    question: How do I delete a file from my user store?
  - id: UserStoreFiles_Rename
    intent: Rename a file in the user store
    question: Can I rename a file in my user store?
  - id: UserStoreFiles_CreateFolder
    intent: Create a folder in the user store
    question: How do I create a folder in my user store?
  phrasing_ops: 5
  slug: airia-userstorefiles-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UserTask API from Airia — 9 operation(s) for usertask.
  name: Airia User Task API
  phrasing_intents:
  - id: UserTask_GetAllPaginated
    intent: List my user tasks
    question: What user tasks do I have to do?
  - id: UserTask_Create
    intent: Create a user task
    question: How do I create a user task for a deployment?
  - id: UserTask_GetSharedPaginated
    intent: List user tasks shared with me
    question: Which user tasks have been shared with me?
  - id: UserTask_GetPendingSharedCount
    intent: Count tasks awaiting my review
    question: How many user tasks are waiting for me to accept or decline?
  - id: UserTask_GetById
    intent: Get a user task by ID
    question: What is the prompt of a specific user task?
  - id: UserTask_Update
    intent: Update a user task
    question: How do I change the prompt of an existing user task?
  - id: UserTask_Delete
    intent: Delete a user task
    question: How do I delete a user task I no longer need?
  - id: UserTask_GetBySourceTaskId
    intent: Find user tasks from a source task
    question: Which user tasks were created from a given source task?
  phrasing_ops: 12
  slug: airia-usertask-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The VoiceChat API from Airia — 1 operation(s) for voicechat.
  name: Airia Voice Chat API
  phrasing_intents:
  - id: VoiceChat_CreateVoiceSession
    intent: Start a voice chat session
    question: How do I start a voice chat session for a conversation?
  phrasing_ops: 1
  slug: airia-voicechat-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Webhook API from Airia — 1 operation(s) for webhook.
  name: Airia Webhook API
  phrasing_intents:
  - id: Webhook_Get
    intent: Get a webhook subscription
    question: How do I look up one webhook subscription by ID?
  - id: Webhook_Post
    intent: Update a webhook subscription
    question: How do I update an existing webhook subscription?
  phrasing_ops: 2
  slug: airia-webhook-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The WorkflowBranchActivations API from Airia — 2 operation(s) for workflowbranchactivations.
  name: Airia Workflow Branch Activations API
  phrasing_intents:
  - id: WorkflowBranchActivations_ForceCancel2
    intent: Force-cancel a workflow branch activation
    question: How do I force a workflow branch activation to stop and cancel?
  - id: WorkflowBranchActivations_ForceComplete2
    intent: Force-complete a workflow branch activation
    question: How do I force a workflow branch activation to complete?
  phrasing_ops: 2
  slug: airia-workflowbranchactivations-api
- baseURL: https://mcp-gateway.airia.ai
  baseurl_source: declared
  description: The Audit Log API from Airia — 5 operation(s) for audit log.
  name: Airia Audit Log API
  phrasing_intents:
  - id: AuditLog_GetAuditEntries
    intent: List audit log entries
    question: Who changed what in my tenant over a date range?
  - id: AuditLog_GetAuditEntry
    intent: Get one audit log entry
    question: What exactly happened in a specific audit log entry?
  - id: AuditLog_SearchAuditEntries
    intent: Search audit log entries
    question: Can I search the audit log for a keyword?
  - id: AuditLog_ExportToCsv
    intent: Export audit log entries to CSV
    question: Can I download the audit log as a CSV file?
  - id: AuditLog_GetRecentlyModifiedResources
    intent: List recently modified resources
    question: Which resources were changed most recently?
  phrasing_ops: 5
  slug: airia-audit-log-api
- baseURL: https://mcp-gateway.airia.ai
  baseurl_source: declared
  description: The Cloud Connectors API from Airia — 19 operation(s) for cloud connectors.
  name: Airia Cloud Connectors API
  phrasing_intents:
  - id: CloudConnectors_GetAllCloudConnectors
    intent: List cloud connectors
    question: Which cloud connectors are registered in my Airia account?
  - id: CloudConnectors_CreateCloudConnector
    intent: Create a cloud connector
    question: How do I register a new cloud connector?
  - id: CloudConnectors_GetCloudConnector
    intent: Get a cloud connector
    question: What group and status does a specific cloud connector have?
  - id: CloudConnectors_UpdateCloudConnector
    intent: Update a cloud connector
    question: How do I change the name or group of an existing cloud connector?
  - id: CloudConnectors_DeleteCloudConnector
    intent: Delete a cloud connector
    question: How do I remove a cloud connector I no longer use?
  - id: CloudConnectors_TestCloudConnector
    intent: Test a cloud connector
    question: How do I verify a cloud connector can still connect?
  - id: CloudConnectors_ForceDisconnectCloudConnector
    intent: Force disconnect a cloud connector
    question: How do I force a cloud connector to disconnect right away?
  - id: CloudConnectors_DownloadClient
    intent: Download the cloud connector client
    question: Where do I download the client used to connect cloud connectors?
  phrasing_ops: 27
  slug: airia-cloud-connectors-api
- baseURL: https://mcp-gateway.airia.ai
  baseurl_source: declared
  description: The Custom Roles API from Airia — 7 operation(s) for custom roles.
  name: Airia Custom Roles API
  phrasing_intents:
  - id: CustomRoles_GetRoles
    intent: List custom roles
    question: Which custom roles exist in my Airia account?
  - id: CustomRoles_CreateRole
    intent: Create a custom role
    question: How do I create a custom role with specific permissions?
  - id: CustomRoles_GetRolesByIds
    intent: Get custom roles by ID
    question: Can I fetch several custom roles at once by their IDs?
  - id: CustomRoles_GetAssignableRoleIds
    intent: Find roles assignable to a user
    question: Which custom roles can I assign to a given user?
  - id: CustomRoles_DuplicateRole
    intent: Duplicate a custom role
    question: How do I copy an existing custom role?
  - id: CustomRoles_GetRole
    intent: Get a custom role
    question: What permissions does one custom role have?
  - id: CustomRoles_UpdateRole
    intent: Update a custom role
    question: How do I change the permissions on an existing custom role?
  - id: CustomRoles_DeleteRole
    intent: Delete a custom role
    question: How do I remove a custom role?
  phrasing_ops: 10
  slug: airia-custom-roles-api
- baseURL: https://mcp-gateway.airia.ai
  baseurl_source: declared
  description: The Financial Transactions API from Airia — 3 operation(s) for financial transactions.
  name: Airia Financial Transactions API
  phrasing_intents:
  - id: FinancialTransactions_GetFinancialTransactions2
    intent: List financial transactions
    question: How do I list the financial transactions on my marketplace account?
  - id: FinancialTransactions_ExportFinancialTransactionsToCsv2
    intent: Export financial transactions to CSV
    question: Can I download my financial transactions as a CSV file?
  - id: FinancialTransactions_GetReceiptPdfLink2
    intent: Get a receipt PDF link
    question: Where do I get a PDF receipt for a charge?
  phrasing_ops: 3
  slug: airia-financial-transactions-api
- baseURL: https://mcp-gateway.airia.ai
  baseurl_source: declared
  description: The MCP Servers API from Airia — 2 operation(s) for mcp servers.
  name: Airia MCP Servers API
  phrasing_intents:
  - id: McpServers_GetMcpSererInfo2
    intent: Get an MCP server's info
    question: How do I look up the configuration of an MCP server?
  - id: McpServers_DeleteToolHeader2
    intent: Delete an MCP server header
    question: How do I remove a custom header from an MCP server?
  phrasing_ops: 2
  slug: airia-mcp-servers-api
- baseURL: https://mcp-gateway.airia.ai
  baseurl_source: declared
  description: The Service Discovery API from Airia — 1 operation(s) for service discovery.
  name: Airia Service Discovery API
  phrasing_intents:
  - id: ServiceDiscovery_Get
    intent: Get the service configuration
    question: Where can I find the service configuration for Airia?
  phrasing_ops: 1
  slug: airia-service-discovery-api
- baseURL: https://mcp-gateway.airia.ai
  baseurl_source: declared
  description: The Text To Speech API from Airia — 2 operation(s) for text to speech.
  name: Airia Text To Speech API
  phrasing_intents:
  - id: TextToSpeech_SynthesizeSpeech2
    intent: Synthesize speech from text
    question: How do I turn a sentence into spoken audio?
  - id: TextToSpeech_SynthesizeSpeechStream2
    intent: Stream synthesized speech
    question: Can I stream the spoken audio as it is generated?
  phrasing_ops: 2
  slug: airia-text-to-speech-api
- baseURL: https://mcp-gateway.airia.ai
  baseurl_source: declared
  description: The Webhook Configuration API from Airia — 3 operation(s) for webhook configuration.
  name: Airia Webhook Configuration API
  phrasing_intents:
  - id: WebhookConfiguration_GetWebhook
    intent: Get a webhook configuration
    question: How do I look up one webhook configuration by its ID?
  - id: WebhookConfiguration_UpdateWebhook
    intent: Update a webhook configuration
    question: How do I change the URL or authorization of an existing webhook?
  - id: WebhookConfiguration_DeleteWebhook
    intent: Delete a webhook configuration
    question: How do I remove a webhook configuration I no longer need?
  - id: WebhookConfiguration_GetWebhooks
    intent: List webhook configurations
    question: Which webhook configurations exist in my project?
  - id: WebhookConfiguration_CreateWebhook
    intent: Create a webhook configuration
    question: How do I create a new webhook that calls an action when an event happens?
  - id: WebhookConfiguration_CreateSecret
    intent: Generate a webhook secret
    question: How do I generate a new secret for verifying webhook signatures?
  phrasing_ops: 6
  slug: airia-webhook-configuration-api
artifact_total: 201
asyncapis:
- description: ''
  name: Airia Webhooks
  slug: airia-webhooks
common:
- group: other
  href: https://artifacts.apis.io/airia/capabilities/airia-capability-edges.yml
  title: Airia Business Capability Map
  type: CapabilityMap
  url: capabilities/airia-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/airia/overlays/airia-web-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airia-web-apis-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://airia.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://airia.ai/docs/developers-hub/capabilities/intro
- group: docs
  title: ''
  type: Documentation
  url: https://airia.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.airia.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://airia.ai/docs/home/quick-start-guide
- group: operate
  title: ''
  type: Support
  url: https://airia.ai/docs/contact-us/support
- group: company
  title: ''
  type: Blog
  url: https://airia.com/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://airia.com/category/airia-news/
- group: other
  title: ''
  type: Leadership
  url: https://airia.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://airia.ai/docs/build/interface-options/usage_limits
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://airia.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.airia.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.airia.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airia-enterprise-ai/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Airia_AI
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AiriaLLC
- group: agent
  href: https://artifacts.apis.io/airia/llms/airia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airia-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://airia.ai/docs/llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://airia.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/airia/well-known/airia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airia-well-known.yml
- group: build
  href: https://artifacts.apis.io/airia/packages/airia-packages.yml
  title: ''
  type: Packages
  url: packages/airia-packages.yml
- group: build
  href: https://artifacts.apis.io/airia/packages/airia-packages.yml
  title: ''
  type: SDKs
  url: packages/airia-packages.yml
- group: design
  href: https://artifacts.apis.io/airia/lifecycle/airia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/airia-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/airia/lifecycle/airia-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/airia-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/airia/conformance/airia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airia-conformance.yml
- group: operate
  href: https://artifacts.apis.io/airia/rate-limits/airia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/airia/plans/airia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airia-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/airia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/airia/security/airia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airia-domain-security.yml
- group: design
  href: https://artifacts.apis.io/airia/asyncapi/airia-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/airia-webhooks.yml
- group: design
  href: https://artifacts.apis.io/airia/errors/airia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airia-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/airia/authentication/airia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airia-authentication.yml
- group: design
  href: https://artifacts.apis.io/airia/conventions/airia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/airia-conventions.yml
- group: other
  title: ''
  type: DataResidency
  url: https://airia.ai/docs/developers-hub/capabilities/data-residency
- group: other
  href: https://artifacts.apis.io/airia/regulatory/airia-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/airia-regulatory-posture.yml
- group: auth
  href: https://artifacts.apis.io/airia/scopes/airia-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/airia-scopes.yml
- group: start
  title: ''
  type: SignUp
  url: https://airia.com/creator-signup/
- group: other
  href: https://artifacts.apis.io/airia/privacy/airia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airia/compliance/airia-compliance.yml
  title: ''
  type: Attestations
  url: compliance/airia-compliance.yml
created: '2026-09-19'
description: 'Airia (Airia LLC, Atlanta) is an enterprise AI orchestration, security and governance platform: a no-code/low-code/pro-code agent builder, a model routing and cost gateway, an MCP Gateway that fronts 1,000+ app connectors and turns hosted OpenAPI specs and Agent Skills repositories into governed MCP tools, plus AI discovery (shadow-AI inventory), red teaming, guardrails, risk registry and use-case governance. The platform is driven by the Airia Web APIs at api.airia.ai (OpenAPI 3.0, 1,299 operations, X-API-Key auth), a Python SDK on PyPI, and a remote OAuth-protected MCP Gateway at mcp-gateway.airia.ai.'
finops:
- has_sources: true
  method: derived
  name: Airia Finops
  primary_unit: ''
  service_category: ''
  slug: airia-finops
  template: true
image: https://airia.com/images/wp-content/uploads/2026/02/home-header-bg.jpg
layout: provider
mcp_servers:
- description: Airia operates a remote MCP Gateway as a first-class product surface, not a single fixed server. An administrator composes a Gateway from approved MCP servers (a catalogue of app connectors), SpecLink
  name: Airia MCP Gateway
  slug: airia-mcp-gateway
modified: '2026-09-19'
name: Airia
nav: Providers
network: true
overview: 'Airia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 188 APIs, including Agent API, Agent Attribute Auto Fill API, Agent Card API, and 185 more. Tagged areas include Company, Enterprise AI, AI Agents, AI Governance, and AI Security.


  The Airia catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Airia''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, YouTube channel, and 34 more developer resources.'
plans:
- name: Airia Plans Pricing
  plan_count: 3
  slug: airia-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: Airia Rate Limits
  slug: airia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Airia API Rules
  rule_count: 42
  severity_counts:
    error: 33
    hint: 0
    info: 3
    warn: 6
  slug: airia-rules
scopes:
- name: Airia Scopes
  scope_count: 15
  slug: airia-scopes
  summary_line: 15 scopes
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 55.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.94
  coverage:
    artifact_dirs: 36
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 53.1
    developer_ergonomics: 61.0
    discoverability: 71.7
    operational_transparency: 61.9
  previous_composite: 59.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 187
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eu-ai-act
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/airia/airia-2026-10-11T093410.png
security:
- kind: authentication
  name: Airia Authentication
  slug: airia-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Airia Domain Security
  slug: airia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Airia Trust Center
  slug: airia-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: airia-connect-an-mcp-gateway
  slug: airia-connect-an-mcp-gateway
  url: https://artifacts.apis.io/airia/skills/airia-connect-an-mcp-gateway.md
- name: airia-inventory-shadow-ai
  slug: airia-inventory-shadow-ai
  url: https://artifacts.apis.io/airia/skills/airia-inventory-shadow-ai.md
- name: airia-run-an-agent
  slug: airia-run-an-agent
  url: https://artifacts.apis.io/airia/skills/airia-run-an-agent.md
slug: airia
tags:
- Company
- Enterprise AI
- AI Agents
- AI Governance
- AI Security
- MCP
- MCP Gateway
- Agent Orchestration
- LLM Gateway
- AI Discovery
- Red Teaming
- Guardrails
- Knowledge Retrieval
- RAG
- Agent-Native
website: https://airia.com/
---
