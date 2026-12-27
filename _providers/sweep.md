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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 338
  human_in_the_loop: 4
  name: Sweep Agentic Access
  operation_count: 698
  slug: sweep-agentic-access
  summary_line: 698 operations · 338 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: Sweep's official hosted Model Context Protocol server — a remote SSE endpoint at https://sweepmcp.com/sse that connects a Sweep-governed view of Salesforce and connected enterprise systems to MCP clie
  name: Sweep MCP Server
  slug: sweep-mcp-server
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Account Selection API from Sweep — 2 operation(s) for account selection.
  name: Sweep Account Selection API
  phrasing_intents:
  - id: AccountSelectionController_getUserAccounts
    intent: List accounts available to the user
    question: Which Auth0 organizations can I switch between?
  - id: AccountSelectionController_createAccount
    intent: Create a new Auth0 organization
    question: How do I create a new Auth0 organization for my sub?
  - id: AccountSelectionController_deactivateAccount
    intent: Deactivate an account
    question: How do I deactivate an Auth0 organization?
  phrasing_ops: 3
  slug: sweep-account-selection-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Agentic Features API from Sweep — 2 operation(s) for agentic features.
  name: Sweep Agentic Features API
  phrasing_intents:
  - id: AgenticFeaturesController_getAgenticFeatureSettings
    intent: Get org-wide agentic feature settings
    question: Which agentic features are enabled for my organization?
  - id: AgenticFeaturesController_overrideAgenticFeatureSettings
    intent: Override org-wide agentic feature settings
    question: Can I override the default agentic feature settings for my organization?
  - id: AgenticFeaturesController_getDataAccessSettings
    intent: Get data access settings for agentic features
    question: Who is allowed to access data through agentic features?
  - id: AgenticFeaturesController_updateDataAccessSettings
    intent: Update data access settings for agentic features
    question: Can I change who is allowed to access data through agentic features?
  phrasing_ops: 4
  slug: sweep-agentic-features-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Ai Agents API from Sweep — 42 operation(s) for ai agents.
  name: Sweep Ai Agents API
  phrasing_intents:
  - id: AiAgentsController_getAgents
    intent: List my AI agents
    question: Which AI agents have I created?
  - id: AiAgentsController_createAgent
    intent: Create an AI agent
    question: How do I create a new AI agent?
  - id: AiAgentsController_renameAgent
    intent: Rename an AI agent
    question: Can I rename an AI agent I already created?
  - id: AiAgentsController_editAgentUserInstructions
    intent: Edit an agent's user instructions
    question: How do I change what an agent says to the user?
  - id: AiAgentsController_editAgentSystemInstructions
    intent: Edit an agent's system instructions
    question: Can I change an agent's system instructions?
  - id: AiAgentsController_patchAgentConfigurations
    intent: Patch an agent's configurations
    question: Can I add or remove configurations on an agent?
  - id: AiAgentsController_deleteAgent
    intent: Delete an AI agent
    question: How do I delete an AI agent?
  - id: AiAgentsController_generateFileUploadUrl
    intent: Generate a file upload URL for an agent
    question: How do I upload a file to an agent?
  phrasing_ops: 49
  slug: sweep-ai-agents-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The AI Artifacts (unauthenticated) API from Sweep — 1 operation(s) for ai artifacts (unauthenticated).
  name: Sweep AI Artifacts (unauthenticated) API
  phrasing_intents:
  - id: AiArtifactsUnauthenticatedController_getPublicArtifact
    intent: Get a public AI artifact
    question: Can I fetch a public AI artifact by its ID?
  phrasing_ops: 1
  slug: sweep-ai-artifacts-unauthenticated-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The ai-attachments API from Sweep — 4 operation(s) for ai-attachments.
  name: Sweep AI Attachments API
  phrasing_intents:
  - id: AiAttachmentsController_parse
    intent: Parse an AI attachment
    question: How do I get an AI agent to read and parse an uploaded attachment?
  - id: AiAttachmentsController_getDownloadUrl
    intent: Get a download URL for an AI attachment
    question: Where do I get a download link for an AI attachment?
  - id: AiAttachmentsController_getPreview
    intent: Preview an AI attachment
    question: Can I see a preview of an AI-parsed attachment?
  - id: AiAttachmentsController_getUploadUrls
    intent: Get upload URLs for chat attachments
    question: How do I get upload URLs for attachments in a chat?
  phrasing_ops: 4
  slug: sweep-ai-attachments-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The AI Prompts API from Sweep — 5 operation(s) for ai prompts.
  name: Sweep AI Prompts API
  phrasing_intents:
  - id: AiPromptsController_getPromptGroups
    intent: List AI prompt groups
    question: What prompt groups are available for AI prompts?
  - id: AiPromptsController_createPromptGroup
    intent: Create an AI prompt group
    question: How do I group AI prompts together?
  - id: AiPromptsController_getPrompts
    intent: List AI prompts
    question: Which AI prompts are available?
  - id: AiPromptsController_createPrompt
    intent: Create an AI prompt
    question: How do I save a new AI prompt?
  - id: AiPromptsController_updatePromptGroup
    intent: Rename or re-pin an AI prompt group
    question: How do I rename an existing prompt group?
  - id: AiPromptsController_deletePromptGroup
    intent: Delete an AI prompt group
    question: How do I remove an AI prompt group?
  - id: AiPromptsController_updatePrompt
    intent: Edit an AI prompt
    question: How do I change the text of an existing prompt?
  - id: AiPromptsController_deletePrompt
    intent: Delete an AI prompt
    question: How do I delete a saved AI prompt?
  phrasing_ops: 9
  slug: sweep-ai-prompts-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The AI Retrievers API from Sweep — 91 operation(s) for ai retrievers.
  name: Sweep AI Retrievers API
  phrasing_intents:
  - id: AiRetrieversController_getMe
    intent: Get my AI retriever identity
    question: Which AI retriever am I logged in as?
  - id: AiRetrieversController_getObjectParsedData
    intent: Parse an object's parsed data
    question: What parsed data does the AI retriever have for an object?
  - id: AiRetrieversController_getObjectSweepAutomations
    intent: List an object's Sweep automations
    question: Which Sweep automations apply to an object?
  - id: AiRetrieversController_getFieldConsumers
    intent: Find Salesforce field consumers
    question: Which Salesforce fields consume a given field?
  - id: AiRetrieversController_getFieldSweepConsumers
    intent: Find Sweep field consumers
    question: Which Sweep automations consume a given field?
  - id: AiRetrieversController_getConfigurationByName
    intent: Get an AI retriever configuration
    question: How do I fetch an AI retriever configuration by name?
  - id: AiRetrieversController_getConfigurationNacl
    intent: Get an AI retriever configuration's NAcl
    question: Where is the NAcl for an AI retriever configuration?
  - id: AiRetrieversController_getObjectNacl
    intent: Get an object's NAcl
    question: What NAcl does the AI retriever have for an object?
  phrasing_ops: 95
  slug: sweep-ai-retrievers-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The ai-session API from Sweep — 2 operation(s) for ai-session.
  name: Sweep AI Session API
  phrasing_intents:
  - id: AiSessionController_getSessions
    intent: List AI sessions
    question: Which AI sessions have I started?
  - id: AiSessionController_updateSessionStatus
    intent: Update an AI session's status
    question: How do I mark an AI session as completed?
  phrasing_ops: 2
  slug: sweep-ai-session-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The ai-stream API from Sweep — 1 operation(s) for ai-stream.
  name: Sweep AI Stream API
  phrasing_intents:
  - id: AiStreamController_handleStreamCompletion
    intent: Mark an AI stream as completed
    question: How do I mark an AI stream as finished after it completes?
  phrasing_ops: 1
  slug: sweep-ai-stream-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The AI User Skills API from Sweep — 3 operation(s) for ai user skills.
  name: Sweep AI User Skills API
  phrasing_intents:
  - id: AiUserSkillsController_listSkills
    intent: List a user's custom skills
    question: What skills has a user defined for an AI agent?
  - id: AiUserSkillsController_createSkill
    intent: Create a custom skill for a user
    question: How do I add a custom skill to an agent's user skills?
  - id: AiUserSkillsController_getSkill
    intent: Get a user skill
    question: What instructions does a specific user skill contain?
  - id: AiUserSkillsController_updateSkill
    intent: Update a user skill's instructions
    question: Can I change the instructions of an existing user skill?
  - id: AiUserSkillsController_deleteSkill
    intent: Delete a user skill
    question: How do I remove a custom skill from an agent?
  - id: AiUserSkillsController_setSkillEnabled
    intent: Enable or disable a user skill
    question: How do I turn a custom skill on or off for an agent?
  phrasing_ops: 6
  slug: sweep-ai-user-skills-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Assignment Groups API from Sweep — 3 operation(s) for assignment groups.
  name: Sweep Assignment Groups API
  phrasing_intents:
  - id: AssignmentGroupsController_getAssignmentGroups
    intent: List assignment groups
    question: Which assignment groups exist in my account?
  - id: AssignmentGroupsController_insertGroup
    intent: Create an assignment group
    question: How do I create a new assignment group?
  - id: AssignmentGroupsController_getCreditQueue
    intent: Get a group's credit queue
    question: How many credits are queued for an assignment group?
  - id: AssignmentGroupsController_createCreditQueue
    intent: Create a credit queue for a group
    question: How do I set up a credit queue for an assignment group?
  - id: AssignmentGroupsController_updateCreditQueue
    intent: Update a group's credit queue
    question: Can I add or remove records from an assignment group's credit queue?
  - id: AssignmentGroupsController_getAssignmentGroup
    intent: Get an assignment group
    question: What are the details of one assignment group?
  - id: AssignmentGroupsController_deleteGroup
    intent: Delete an assignment group
    question: How do I delete an assignment group?
  - id: AssignmentGroupsController_updateGroup
    intent: Update an assignment group
    question: Can I rename or change the members of an existing assignment group?
  phrasing_ops: 8
  slug: sweep-assignment-groups-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Automations API from Sweep — 43 operation(s) for automations.
  name: Sweep Automations API
  phrasing_intents:
  - id: AutomationController_getAutomations
    intent: List an organization's automations
    question: Which automations are set up in my organization?
  - id: AutomationController_createAutomation
    intent: Create a new automation
    question: How do I create a new automation for a record type?
  - id: AutomationController_getAutomationById
    intent: Get an automation by ID
    question: What are the details of one automation?
  - id: AutomationController_deleteAutomation
    intent: Delete an automation
    question: How do I delete an automation?
  - id: AutomationController_getVersionHistory
    intent: View an automation's version history
    question: Which versions has an automation had?
  - id: AutomationController_createReadOnlyAutomation
    intent: Create a read-only copy of an automation
    question: How do I create a read-only copy of an automation for another org?
  - id: AutomationController_createAlert
    intent: Create an alert automation
    question: How do I create an alert automation?
  - id: AutomationController_createMarketingAttribution
    intent: Create a marketing attribution automation
    question: How do I create a marketing attribution automation?
  phrasing_ops: 48
  slug: sweep-automations-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Backoffice API from Sweep — 67 operation(s) for backoffice.
  name: Sweep Backoffice API
  phrasing_intents:
  - id: BackofficeController_getAllAccounts
    intent: List all backoffice accounts
    question: Which accounts are managed in the backoffice?
  - id: BackofficeController_updateAccountsMany
    intent: Update many backoffice accounts at once
    question: Can I bulk update several backoffice accounts in one request?
  - id: BackofficeController_getAllUsers
    intent: List all backoffice users
    question: Who are the users in the backoffice?
  - id: BackofficeController_getInstalledPackagesForFreeAccounts
    intent: List packages installed on free accounts
    question: Which packages are installed on free-tier accounts?
  - id: BackofficeController_releaseAccount
    intent: Release a backoffice account
    question: How do I release a backoffice account?
  - id: BackofficeController_getSweepTransactionsLog
    intent: Get the sweep transactions log for an org
    question: Where can I see the sweep transactions log for a CRM org?
  - id: BackofficeController_fetch
    intent: Fetch a CRM org by operation
    question: Can I fetch a CRM org using a specific operation?
  - id: BackofficeController_forceRefreshToken
    intent: Force a CRM org's refresh token
    question: How do I force a CRM org to refresh its token?
  phrasing_ops: 75
  slug: sweep-backoffice-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The best-practices API from Sweep — 2 operation(s) for best-practices.
  name: Sweep Best Practices API
  phrasing_intents:
  - id: BestPracticesController_getAllBestPractices
    intent: List all best practice checks
    question: Which code quality checks does the best practices runner apply?
  - id: BestPracticesController_createBestPractice
    intent: Add a best practice
    question: How do I add a new best practice for a domain?
  - id: BestPracticesController_updateBestPractice
    intent: Change a best practice's severity
    question: Can I change the severity of an existing best practice?
  - id: BestPracticesController_deleteBestPractice
    intent: Delete a best practice
    question: How do I remove a best practice I no longer use?
  phrasing_ops: 4
  slug: sweep-best-practices-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Campaigns API from Sweep — 7 operation(s) for campaigns.
  name: Sweep Campaigns API
  phrasing_intents:
  - id: CampaignsController_getCampaigns
    intent: List campaigns
    question: Which campaigns are set up in my account?
  - id: CampaignsController_writeCampaign
    intent: Create a campaign
    question: How do I create a new campaign?
  - id: CampaignsController_getCampaignMemberStatusOfCampaign
    intent: Get a campaign's member status
    question: What is the member status of a specific campaign?
  - id: CampaignsController_deleteCampaignMemberStatus
    intent: Remove a campaign's member status
    question: How do I remove a member status record from a campaign?
  - id: CampaignsController_upsertCampaign
    intent: Update a campaign
    question: How do I update an existing campaign?
  - id: CampaignsController_deleteCampaign
    intent: Delete a campaign
    question: How do I delete a campaign?
  - id: CampaignsController_getAllCampaignMemberStatus
    intent: List all campaign member statuses
    question: Which member statuses exist across all my campaigns?
  - id: CampaignsController_addCampaignMemberStatusToCampaign
    intent: Add a member status to a campaign
    question: How do I add a member status record to a campaign?
  phrasing_ops: 10
  slug: sweep-campaigns-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Comments API from Sweep — 7 operation(s) for comments.
  name: Sweep Comments API
  phrasing_intents:
  - id: CommentsController_fetchCommentThreadsByFunnelMapId
    intent: List comment threads on a funnel map
    question: Which comments are open on a funnel map?
  - id: CommentsController_createCommentThread
    intent: Comment a funnel map position
    question: How do I annotate a spot on a funnel map with a comment?
  - id: CommentsController_updateCommentThreadResolved
    intent: Mark a funnel map comment thread resolved
    question: How do I close a funnel map comment thread?
  - id: CommentsController_updateCommentThreadPosition
    intent: Move a funnel map comment thread
    question: How do I move a comment thread on a funnel map?
  - id: CommentsController_updateCommentThreadReadBy
    intent: Mark a funnel map comment thread read
    question: How do I mark a funnel map comment thread as read?
  - id: CommentsController_createCommentReply
    intent: Reply to a funnel map comment thread
    question: How do I reply to a comment on a funnel map?
  - id: CommentsController_deleteCommentThread
    intent: Delete a funnel map comment thread
    question: How do I delete a comment thread from a funnel map?
  - id: CommentsController_deleteCommentReply
    intent: Delete a reply to a funnel map comment
    question: How do I delete a reply to a comment on a funnel map?
  phrasing_ops: 9
  slug: sweep-comments-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The CRM Orgs API from Sweep — 21 operation(s) for crm orgs.
  name: Sweep CRM Orgs API
  phrasing_intents:
  - id: CrmOrgsController_getOrgs
    intent: List connected CRM orgs
    question: Which CRM orgs are connected to my account?
  - id: CrmOrgsController_createOrgs
    intent: Connect a new CRM org
    question: How do I connect a new Salesforce org to my account?
  - id: CrmOrgsController_getSFDCOAuthPath
    intent: Get the Salesforce OAuth path for an org
    question: What OAuth URL do I send a user to connect a Salesforce org?
  - id: CrmOrgsController_getOrg
    intent: Get a CRM org's details
    question: What name and platform does a particular CRM org have?
  - id: CrmOrgsController_updateOrg
    intent: Rename a CRM org
    question: How do I rename an existing CRM org?
  - id: CrmOrgsController_getEmailTemplates
    intent: List email templates in a CRM org
    question: What email templates are available in a connected CRM org?
  - id: CrmOrgsController_getChildRelationshipNames
    intent: List child relationships of an object
    question: Which child relationships does a particular object have in a CRM org?
  - id: CrmOrgsController_getApexClasses
    intent: List Apex classes in a CRM org
    question: What Apex classes are available in a connected CRM org?
  phrasing_ops: 23
  slug: sweep-crm-orgs-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Dashboard API from Sweep — 2 operation(s) for dashboard.
  name: Sweep Dashboard API
  phrasing_intents:
  - id: DashboardController_getAccountStatus
    intent: Get my account status
    question: Is my account active and ready to use?
  - id: DashboardController_updateUserAndAccountName
    intent: Update my user and account name
    question: Can I change the name shown on my account?
  phrasing_ops: 2
  slug: sweep-dashboard-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Data 360 Orgs API from Sweep — 4 operation(s) for data 360 orgs.
  name: Sweep Data 360 Orgs API
  phrasing_intents:
  - id: Data360OrgController_createOrg
    intent: Create a Data 360 org
    question: How do I create a new Data 360 org for my account?
  - id: Data360OrgController_getOAuthUrl
    intent: Get the Salesforce OAuth URL for a Data 360 org
    question: What Salesforce OAuth URL do I need to connect my Data 360 org?
  - id: Data360OrgController_handleOAuthCode
    intent: Exchange a Salesforce OAuth code for tokens
    question: How do I exchange the authorization code I got from Salesforce for tokens?
  - id: Data360OrgController_completeConnection
    intent: Complete the Salesforce connection for a Data 360 org
    question: How do I finish connecting Salesforce to my Data 360 org?
  phrasing_ops: 4
  slug: sweep-data-360-orgs-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Data Integrations API from Sweep — 20 operation(s) for data integrations.
  name: Sweep Data Integrations API
  phrasing_intents:
  - id: DataIntegrationsController_handleSlackAuthAuthorizationCode
    intent: Exchange a Slack OAuth2 authorization code for a token
    question: How does a user connect their Slack workspace with data integrations?
  - id: DataIntegrationsController_getSlackRecipients
    intent: Look up Slack recipients by ID
    question: How do I resolve Slack user IDs to names?
  - id: DataIntegrationsController_getSlackConnectionDetails
    intent: Get the Slack connection status
    question: Is my Slack app connected?
  - id: DataIntegrationsController_editSlackConnection
    intent: Include sandboxes in the Slack connection
    question: Can I include sandbox workspaces in my Slack connection?
  - id: DataIntegrationsController_disconnectSlackApp
    intent: Disconnect the Slack app
    question: How do I disconnect the Slack app?
  - id: DataIntegrationsController_getAudit
    intent: Search the data integration audit trail
    question: What actions has a particular automation taken on my data?
  - id: DataIntegrationsController_getCustomIntegrations
    intent: List custom integrations
    question: Which custom integrations are set up?
  - id: DataIntegrationsController_createCustomIntegrations
    intent: Create a custom integration
    question: How do I add a custom integration with its own authentication?
  phrasing_ops: 24
  slug: sweep-data-integrations-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Data Integrations (Unauthenticated) API from Sweep — 5 operation(s) for data integrations (unauthenticated).
  name: Sweep Data Integrations (Unauthenticated) API
  phrasing_intents:
  - id: DataIntegrationsUnauthenticatedController_redirectToSlackAuthPath
    intent: Start the Slack OAuth flow for data integrations
    question: How do I connect my Slack workspace to a data integration?
  - id: DataIntegrationsUnauthenticatedController_SlackIncomingEvents
    intent: Receive incoming Slack events for data integrations
    question: How does a data integration receive incoming Slack events?
  - id: DataIntegrationsUnauthenticatedController_SlackInteractiveEvents
    intent: Receive interactive Slack events for data integrations
    question: How do I handle interactive Slack components in a data integration?
  - id: DataIntegrationsUnauthenticatedController_SlackExternalSelect
    intent: Respond to external select requests for data integrations
    question: How do I populate a Slack external select menu for a data integration?
  - id: DataIntegrationsUnauthenticatedController_redirectToMsTeamsOAuthPath
    intent: Start the Microsoft Teams OAuth flow for data integrations
    question: How do I connect my Microsoft Teams workspace to a data integration?
  phrasing_ops: 5
  slug: sweep-data-integrations-unauthenticated-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Deployments API from Sweep — 4 operation(s) for deployments.
  name: Sweep Deployments API
  phrasing_intents:
  - id: DeploymentsController_createDeployment
    intent: Deploy a funnel snapshot to a CRM org
    question: How do I push a saved funnel snapshot into a CRM org?
  - id: DeploymentsController_getCrmOrgDeployments
    intent: List deployments for a funnel in a CRM org
    question: Which deployments exist for a funnel in a CRM org?
  - id: DeploymentsController_getDeployment
    intent: Get one deployment
    question: How do I look up a single deployment by ID?
  - id: DeploymentsController_getDeployments
    intent: List deployments for a funnel
    question: Which deployments exist for a funnel across CRM orgs?
  phrasing_ops: 4
  slug: sweep-deployments-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The DevopsCenter API from Sweep — 1 operation(s) for devopscenter.
  name: Sweep Devops Center API
  phrasing_intents:
  - id: DevopsCenterController_getAllElementsInEnv
    intent: List elements in a target org
    question: What elements exist in a target CRM org?
  - id: DevopsCenterController_deployElementsInEnv
    intent: Deploy elements to a target org
    question: How do I deploy elements to a target CRM org?
  phrasing_ops: 2
  slug: sweep-devopscenter-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Diff API from Sweep — 2 operation(s) for diff.
  name: Sweep Diff API
  phrasing_intents:
  - id: DiffController_diffBySnapshotId
    intent: Diff a snapshot
    question: How do I see what changed between two snapshots of a funnel?
  - id: DiffController_diffByFunnelId
    intent: Get differences for a funnel
    question: How do I see the differences a funnel had between versions?
  phrasing_ops: 2
  slug: sweep-diff-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Documentation Platform API from Sweep — 49 operation(s) for documentation platform.
  name: Sweep Documentation Platform API
  phrasing_intents:
  - id: DocumentationPlatformController_searchElements
    intent: Search Snowflake documentation elements
    question: How do I find Snowflake documentation elements by schema and metadata type?
  - id: DocumentationPlatformController_findElementByName
    intent: Find a Snowflake element by name
    question: How do I look up a Snowflake documentation element by its name?
  - id: DocumentationPlatformController_getElementDependencies
    intent: List Snowflake element dependencies
    question: Which Snowflake elements depend on a given element?
  - id: DocumentationPlatformController_getElementDependents
    intent: List Snowflake elements that depend on one
    question: What Snowflake elements use a given element?
  - id: DocumentationPlatformController_getElementSummary
    intent: Get a Snowflake element summary
    question: Can I get a summary of a Snowflake documentation element?
  - id: DocumentationPlatformController_getElementSource
    intent: Get a Snowflake element's source
    question: Where is the source code of a Snowflake element?
  - id: DocumentationPlatformController_chatWithElement
    intent: Ask a documentation agent about a Snowflake element
    question: Can a documentation agent answer my question about a Snowflake element?
  - id: DocumentationPlatformController_listElements
    intent: List Snowflake elements
    question: How do I list all Snowflake elements of a given type?
  phrasing_ops: 49
  slug: sweep-documentation-platform-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Documentation Salesforce API from Sweep — 21 operation(s) for documentation salesforce.
  name: Sweep Documentation Salesforce API
  phrasing_intents:
  - id: DocumentationSalesforceController_getDocumentationData
    intent: Get the documentation data for a CRM org
    question: What does the documentation data for my CRM org contain?
  - id: DocumentationSalesforceController_getObjectTypes
    intent: List the object types in a CRM org
    question: Which object types exist in my CRM org?
  - id: DocumentationSalesforceController_createObjectDocumentation
    intent: Document an object in a CRM org
    question: How do I document a custom object in my CRM org?
  - id: DocumentationSalesforceController_toggleObjectFavorite
    intent: Favorite or unfavorite an object
    question: How do I favorite a custom object in my CRM org?
  - id: DocumentationSalesforceController_getMetadataTypes
    intent: List metadata types for a CRM org
    question: What metadata types are available in my CRM org?
  - id: DocumentationSalesforceController_getMetadata
    intent: Get one metadata type's details
    question: What does a specific metadata type contain?
  - id: DocumentationSalesforceController_getLayoutProperties
    intent: Get layout properties for a metadata element
    question: What layout properties does a metadata element have?
  - id: DocumentationSalesforceController_createAiDocumentationChat
    intent: Start an AI documentation chat
    question: Can I ask an AI chat about my CRM documentation?
  phrasing_ops: 26
  slug: sweep-documentation-salesforce-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Funnel Maps API from Sweep — 9 operation(s) for funnel maps.
  name: Sweep Funnel Maps API
  phrasing_intents:
  - id: FunnelMapsController_getAllFunnelMaps
    intent: List funnel maps
    question: Which funnel maps exist in my account?
  - id: FunnelMapsController_createFunnelMap
    intent: Create a funnel map
    question: How do I create a funnel map from my HubSpot or third-party funnels?
  - id: FunnelMapsController_getOneFunnelMap
    intent: Get a funnel map
    question: What does one funnel map contain?
  - id: FunnelMapsController_deleteOneFunnelMap
    intent: Delete a funnel map
    question: How do I delete a funnel map?
  - id: FunnelMapsController_getFunnelMapFields
    intent: List fields in a funnel map
    question: What fields are in a funnel map?
  - id: FunnelMapsController_updateFunnelMap
    intent: Update a funnel map
    question: How do I update an existing funnel map?
  - id: FunnelMapsController_updateFunnelMapIsPinned
    intent: Pin or unpin a funnel map
    question: How do I pin a funnel map?
  - id: FunnelMapsController_createAiProcessMiningFunnels
    intent: Mine funnels with AI
    question: Can AI mine my HubSpot or third-party funnels into funnel maps?
  phrasing_ops: 11
  slug: sweep-funnel-maps-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Funnels API from Sweep — 9 operation(s) for funnels.
  name: Sweep Funnels API
  phrasing_intents:
  - id: FunnelsController_checkFunnelNameAvailability
    intent: Check if a funnel name is available
    question: Is a funnel name already taken before I create it?
  - id: FunnelsController_createFunnel
    intent: Create a funnel from a template
    question: How do I create a funnel from a template in a CRM org?
  - id: FunnelsController_convertRecordTypeToFunnel
    intent: Create a funnel from a record type
    question: Can I turn an existing record type into a funnel?
  - id: FunnelsController_getFunnelAndSnapshotIdFromRecordType
    intent: Find a funnel for a record type
    question: Which funnel exists for a given record type?
  - id: FunnelsController_getFunnelSnapshots
    intent: List a funnel's snapshots
    question: What snapshots exist for a funnel?
  - id: FunnelsController_createFunnelSnapshot
    intent: Save a snapshot of a funnel
    question: How do I save a current version of a funnel?
  - id: FunnelsController_getFunnelSnapshot
    intent: Get one funnel snapshot
    question: Can I view a single snapshot of a funnel?
  - id: FunnelsController_setSnapshotName
    intent: Rename a funnel snapshot
    question: Can I rename a saved funnel version?
  phrasing_ops: 14
  slug: sweep-funnels-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The FunnelsAnalytics API from Sweep — 1 operation(s) for funnelsanalytics.
  name: Sweep Funnels Analytics API
  phrasing_intents:
  - id: FunnelsAnalyticsController_getFunnelAnalytics
    intent: Get funnel analytics for a period
    question: How many leads converted through my sales funnels last month?
  phrasing_ops: 1
  slug: sweep-funnelsanalytics-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Global API from Sweep — 1 operation(s) for global.
  name: Sweep Global API
  phrasing_intents:
  - id: GlobalController_getAll
    intent: List global settings for an organization
    question: What global settings are configured for my organization?
  phrasing_ops: 1
  slug: sweep-global-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The graph-db API from Sweep — 1 operation(s) for graph-db.
  name: Sweep Graph Db API
  phrasing_intents:
  - id: GraphDbController_syncOrg
    intent: Sync an organization's graph database
    question: How do I sync an organization's graph database?
  phrasing_ops: 1
  slug: sweep-graph-db-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from Sweep — 1 operation(s) for health.
  name: Sweep Health API
  phrasing_intents:
  - id: HealthController_health
    intent: Check the API health endpoint
    question: Is the API up and responding?
  phrasing_ops: 1
  slug: sweep-health-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Homepage API from Sweep — 1 operation(s) for homepage.
  name: Sweep Homepage API
  phrasing_intents:
  - id: HomepageController_loadHomepageStuff
    intent: Load the homepage
    question: What does the homepage show?
  phrasing_ops: 1
  slug: sweep-homepage-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The hubspot API from Sweep — 9 operation(s) for hubspot.
  name: Sweep Hubspot API
  phrasing_intents:
  - id: HubSpotController_getOrgs
    intent: List HubSpot organizations
    question: Which HubSpot organizations are connected to my account?
  - id: HubSpotController_getOrg
    intent: Get a HubSpot organization
    question: How do I look up one HubSpot organization by ID?
  - id: HubSpotController_oauth2Callback
    intent: Complete the HubSpot OAuth2 callback
    question: What happens after I authorize Sweep to access HubSpot?
  - id: HubSpotController_createOrgs
    intent: Connect a new HubSpot organization
    question: How do I connect a new HubSpot account to Sweep?
  - id: HubSpotController_getFields
    intent: List fields for a HubSpot object
    question: Which fields does a contact or company object have in HubSpot?
  - id: HubSpotController_deleteOrg
    intent: Disconnect a HubSpot organization
    question: How do I disconnect a HubSpot account from Sweep?
  - id: HubSpotController_getWorkflowFromHubpsot
    intent: Get a HubSpot workflow
    question: How do I fetch a workflow from HubSpot?
  - id: HubSpotController_getOrgByType
    intent: List HubSpot organizations by type
    question: Which HubSpot orgs are of a particular type?
  phrasing_ops: 9
  slug: sweep-hubspot-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The hubspot connector (unauthenticated) API from Sweep — 1 operation(s) for hubspot connector (unauthenticated).
  name: Sweep hubspot connector (unauthenticated) API
  phrasing_intents:
  - id: HubSpotConnectorController_redirectToHubspotOAuthPath
    intent: Start the HubSpot OAuth connection
    question: How do I connect my HubSpot account to Sweep?
  phrasing_ops: 1
  slug: sweep-hubspot-connector-unauthenticated-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Logo Dev API from Sweep — 1 operation(s) for logo dev.
  name: Sweep Logo Dev API
  phrasing_intents:
  - id: LogoDevController_searchLogo
    intent: Search the logo development library
    question: Can I search the logo development library by keyword?
  phrasing_ops: 1
  slug: sweep-logo-dev-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The MCP API from Sweep — 2 operation(s) for mcp.
  name: Sweep MCP API
  phrasing_intents:
  - id: MCPController_getTemporaryApikey[0]
    intent: Get a temporary MCP API key
    question: How do I get a temporary API key for MCP?
  - id: MCPController_getTemporaryApikey[1]
    intent: Get a deprecated MCP API key
    question: Is there an older deprecated endpoint for MCP keys?
  phrasing_ops: 2
  slug: sweep-mcp-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The MCP Connectors API from Sweep — 6 operation(s) for mcp connectors.
  name: Sweep MCP Connectors API
  phrasing_intents:
  - id: McpConnectorsController_getConnectors
    intent: List MCP connectors
    question: Which MCP connectors are configured?
  - id: McpConnectorsController_createConnector
    intent: Create an MCP connector
    question: How do I add a new MCP connector?
  - id: McpConnectorsController_getOAuthAuthorizationUrl
    intent: Get an MCP connector's OAuth URL
    question: How do I start OAuth for an MCP connector?
  - id: McpConnectorsController_handleOAuthCallback
    intent: Complete OAuth for an MCP connector
    question: How do I finish OAuth with the authorization code?
  - id: McpConnectorsController_deleteConnector
    intent: Delete an MCP connector
    question: How do I remove an MCP connector?
  - id: McpConnectorsController_getConnectionTools
    intent: List tools for an MCP connection
    question: Which tools are available on an MCP connection?
  - id: McpConnectorsController_updateConnectionToolPolicies
    intent: Update an MCP connection's tool policies
    question: How do I change which tools a connection can use?
  - id: McpConnectorsController_deleteConnection
    intent: Delete an MCP connection
    question: How do I delete an MCP connection?
  phrasing_ops: 8
  slug: sweep-mcp-connectors-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Non Admin Salesforce Connector (unauthenticated) API from Sweep — 2 operation(s) for non admin salesforce connector (unauthenticated).
  name: Sweep Non Admin Salesforce Connector (unauthenticated) API
  phrasing_intents:
  - id: NonAdminSalesforceConnectorUnauthenticatedController_redirectToSFDCOAuthPath
    intent: Start the non-admin Salesforce connector flow
    question: How do I connect a non-admin user's Salesforce org to Sweep?
  - id: NonAdminSalesforceConnectorUnauthenticatedController_oauth2Callback
    intent: Complete the non-admin Salesforce connector callback
    question: What happens after a non-admin user approves the Salesforce connection?
  phrasing_ops: 2
  slug: sweep-non-admin-salesforce-connector-unauthenticated-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Notifications API from Sweep — 3 operation(s) for notifications.
  name: Sweep Notifications API
  phrasing_intents:
  - id: NotificationsController_getNotifications
    intent: List my notifications
    question: What notifications have I received?
  - id: NotificationsController_eventReadNotifications
    intent: Mark a notification as read
    question: How do I mark one notification as read?
  - id: NotificationsController_eventReadAllNotifications
    intent: Mark all notifications as read
    question: Can I mark every notification as read at once?
  phrasing_ops: 3
  slug: sweep-notifications-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Orgs API from Sweep — 3 operation(s) for orgs.
  name: Sweep Orgs API
  phrasing_intents:
  - id: OrgsController_getAllOrgs
    intent: List connected orgs of a type
    question: Which of my connected orgs are CRM, Snowflake or Data360?
  - id: OrgsController_deleteOrg
    intent: Delete an org
    question: How do I delete an org?
  - id: OrgsController_getOrg
    intent: Get an org
    question: What are the details of one org?
  - id: OrgsController_renameOrg
    intent: Rename an org
    question: Can I rename an org?
  - id: OrgsController_fetchWorkspace
    intent: Fetch an org's workspace
    question: How do I refresh the workspace for an org?
  phrasing_ops: 5
  slug: sweep-orgs-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Product Plan API from Sweep — 1 operation(s) for product plan.
  name: Sweep Product Plan API
  phrasing_intents:
  - id: PlanController_getAllowedFeatures
    intent: List the features allowed on each plan
    question: Which features does each product plan include?
  phrasing_ops: 1
  slug: sweep-product-plan-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The projects API from Sweep — 17 operation(s) for projects.
  name: Sweep Projects API
  phrasing_intents:
  - id: AiProjectsController_createProject
    intent: Create an AI agent project
    question: How do I create a new agent project?
  - id: AiProjectsController_listProjects
    intent: List AI agent projects
    question: Which AI agent projects do I have?
  - id: AiProjectsController_listProjectAgentIds
    intent: List agent IDs across projects
    question: Which agent IDs belong to my projects?
  - id: AiProjectsController_getProjectByAgent
    intent: Find the project an agent belongs to
    question: Which agent project does a given agent ID belong to?
  - id: AiProjectsController_duplicateProject
    intent: Duplicate an agent project
    question: How do I copy an existing agent project?
  - id: AiProjectsController_getProject
    intent: Get an agent project
    question: What are the details of one agent project?
  - id: AiProjectsController_updateProject
    intent: Update an agent project
    question: Can I rename or change the visibility of an agent project?
  - id: AiProjectsController_deleteProject
    intent: Delete an agent project
    question: How do I delete an agent project?
  phrasing_ops: 22
  slug: sweep-projects-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  conformant_ops: 0
  description: The Python API from Sweep — 1 operation(s) for python.
  name: Sweep Python API
  phrasing_intents:
  - id: PythonController_checkPython
    intent: Check the Python controller
    question: Is the Python controller up and responding?
  phrasing_ops: 1
  slug: sweep-python-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The reporting API from Sweep — 7 operation(s) for reporting.
  name: Sweep Reporting API
  phrasing_intents:
  - id: ReportingController_getReporting
    intent: Get the reporting status
    question: Is reporting currently turned on?
  - id: ReportingController_isAllowedToActivateReporting
    intent: Check if reporting can be activated
    question: Can I turn on reporting right now?
  - id: ReportingController_activateReporting
    intent: Turn on reporting
    question: How do I enable reporting?
  - id: ReportingController_deactivateReporting
    intent: Turn off reporting
    question: How do I disable reporting?
  - id: ReportingController_getAllSfdcReports
    intent: List all Salesforce reports
    question: Which Salesforce reports are available?
  - id: ReportingController_getSfdcTabularReports
    intent: List tabular Salesforce reports
    question: Can I see only the tabular reports?
  - id: ReportingController_getSfdcReportColumns
    intent: Get columns of a Salesforce report
    question: What columns does a particular Salesforce report have?
  phrasing_ops: 7
  slug: sweep-reporting-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The RequestChanges API from Sweep — 3 operation(s) for requestchanges.
  name: Sweep Request Changes API
  phrasing_intents:
  - id: RequestChangesController_listRequestChanges
    intent: List request changes for funnels
    question: Which funnel changes are waiting for review?
  - id: RequestChangesController_createRequestChange
    intent: Request changes for a funnel
    question: How do I ask for changes to a funnel's map?
  - id: RequestChangesController_approveRequestChange
    intent: Approve a request change
    question: How do I approve a pending funnel change?
  - id: RequestChangesController_rejectRequestChange
    intent: Reject a request change
    question: How do I decline a funnel change request?
  phrasing_ops: 4
  slug: sweep-requestchanges-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The roles API from Sweep — 3 operation(s) for roles.
  name: Sweep Roles API
  phrasing_intents:
  - id: RolesController_getRoleGroups
    intent: List role groups
    question: What role groups are defined in my organization?
  - id: RolesController_createRoleGroup
    intent: Create a role group
    question: How do I define a new role group with its levels?
  - id: RolesController_updateRoleGroup
    intent: Update a role group
    question: Can I rename an existing role group or change its levels?
  - id: RolesController_deleteRoleGroup
    intent: Delete a role group
    question: How do I remove a role group I no longer need?
  phrasing_ops: 4
  slug: sweep-roles-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Rollups API from Sweep — 5 operation(s) for rollups.
  name: Sweep Rollups API
  phrasing_intents:
  - id: RollupController_getRollups
    intent: List rollups
    question: Which rollups exist in my org?
  - id: RollupController_createRollup
    intent: Create a rollup
    question: How do I create a new rollup?
  - id: RollupController_getRollupById
    intent: Get a rollup
    question: What field and object does a given rollup use?
  - id: RollupController_deleteRollup
    intent: Delete a rollup
    question: How do I delete a rollup?
  - id: RollupController_createReadOnlyRollup
    intent: Create a read-only rollup
    question: Can I create a read-only rollup for a field?
  - id: RollupController_editRollup
    intent: Edit a rollup version
    question: How do I edit an existing rollup version?
  - id: RollupController_deployRollup
    intent: Deploy a rollup version
    question: How do I deploy a rollup version to orgs?
  - id: RollupController_notifyAdminOnRollup
    intent: Notify admins about a rollup version
    question: How do I alert admins about a rollup version?
  phrasing_ops: 8
  slug: sweep-rollups-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Salesforce change feed API from Sweep — 3 operation(s) for salesforce change feed.
  name: Sweep Salesforce change feed API
  phrasing_intents:
  - id: SalesforceChangeFeedController_getChangeFeed
    intent: Get change feed entries for users
    question: How do I pull change feed entries for specific Salesforce users?
  - id: SalesforceChangeFeedController_addNotification
    intent: Create a change feed notification
    question: How do I get notified when a change happens to a record?
  - id: SalesforceChangeFeedController_getNotifications
    intent: List change feed notifications
    question: Which change feed notifications are set up?
  - id: SalesforceChangeFeedController_editNotification
    intent: Update a change feed notification
    question: Can I deactivate a change feed notification?
  - id: SalesforceChangeFeedController_deleteNotification
    intent: Delete a change feed notification
    question: How do I stop a change feed notification?
  phrasing_ops: 5
  slug: sweep-salesforce-change-feed-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Scheduling Dashboard API from Sweep — 18 operation(s) for scheduling dashboard.
  name: Sweep Scheduling Dashboard API
  phrasing_intents:
  - id: SchedulingDashboardController_getTeamCalendars
    intent: List team calendars
    question: What are the working hours of each team member in my CRM org?
  - id: SchedulingDashboardController_updateWorkingHours
    intent: Set a team member's working hours
    question: How do I change the working hours of a team member?
  - id: SchedulingDashboardController_sendInvite
    intent: Invite a team member to the scheduling dashboard
    question: How do I invite a new teammate to the scheduling dashboard?
  - id: SchedulingDashboardController_listMeetingTypes
    intent: List meeting types
    question: What meeting types are available for scheduling?
  - id: SchedulingDashboardController_createMeetingType
    intent: Create a meeting type
    question: How do I add a new meeting type?
  - id: SchedulingDashboardController_updateMeetingType
    intent: Update a meeting type
    question: How do I rename or edit an existing meeting type?
  - id: SchedulingDashboardController_deleteMeetingType
    intent: Delete a meeting type
    question: How do I remove a meeting type?
  - id: SchedulingDashboardController_listForms
    intent: List booking forms
    question: What booking forms have been created?
  phrasing_ops: 29
  slug: sweep-scheduling-dashboard-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The scheduling (public) API from Sweep — 8 operation(s) for scheduling (public).
  name: Sweep scheduling (public) API
  phrasing_intents:
  - id: SchedulingPublicUnauthenticatedController_webhook
    intent: Submit a lead to a scheduling form
    question: How does a lead get submitted to a scheduling form?
  - id: SchedulingPublicUnauthenticatedController_getBookingDetails
    intent: Get a booking's details
    question: What time and date is a booking?
  - id: SchedulingPublicUnauthenticatedController_getAvailability
    intent: Get availability for a booking link
    question: When is a booking link available?
  - id: SchedulingPublicUnauthenticatedController_book
    intent: Book a slot on a booking link
    question: How do I book a time slot on a booking link?
  - id: SchedulingPublicUnauthenticatedController_reschedule
    intent: Reschedule a booking
    question: Can I move an existing booking to another time?
  - id: SchedulingPublicUnauthenticatedController_resolveBookingLink
    intent: Resolve a booking link
    question: What does a booking link point to?
  - id: SchedulingPublicUnauthenticatedController_submitBookingLink
    intent: Submit a lead to a booking link
    question: How do I submit a lead to a booking link?
  - id: SchedulingPublicUnauthenticatedController_googleCallback
    intent: Complete Google OAuth for a booking link
    question: How do I connect a booking link to Google Calendar?
  phrasing_ops: 9
  slug: sweep-scheduling-public-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The ServiceNow Orgs API from Sweep — 3 operation(s) for servicenow orgs.
  name: Sweep ServiceNow Orgs API
  phrasing_intents:
  - id: ServiceNowOrgController_create
    intent: Add a ServiceNow org
    question: How do I connect my ServiceNow instance to Sweep?
  - id: ServiceNowOrgController_reconnect
    intent: Reconnect a ServiceNow org with new credentials
    question: How do I fix a ServiceNow org with bad credentials?
  - id: ServiceNowOrgController_delete
    intent: Remove a ServiceNow org
    question: How do I disconnect a ServiceNow org from Sweep?
  - id: ServiceNowOrgController_triggerFetch
    intent: Fetch ServiceNow metadata manually
    question: How do I force Sweep to refresh metadata for a ServiceNow org?
  phrasing_ops: 4
  slug: sweep-servicenow-orgs-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The SFDC Callout API from Sweep — 9 operation(s) for sfdc callout.
  name: Sweep SFDC Callout API
  phrasing_intents:
  - id: SfdcCalloutController_createSupportChat
    intent: Start a support chat
    question: How do I open a new support chat with the AI agent?
  - id: SfdcCalloutController_listSupportChats
    intent: List a user's support chats
    question: Which support chats have I opened with the AI agent?
  - id: SfdcCalloutController_sendSupportMessage
    intent: Send a message to a support chat
    question: How do I reply to a support chat?
  - id: SfdcCalloutController_getSupportChat
    intent: Get a support chat
    question: What is in one support chat?
  - id: SfdcCalloutController_externalMessage
    intent: Send an external message
    question: How do I send a message to the external message endpoint?
  - id: SfdcCalloutController_createChannels
    intent: Create channels
    question: How do I create channels for the AI agent?
  - id: SfdcCalloutController_createJobs
    intent: Create job execution requests
    question: How do I queue a job execution request?
  - id: SfdcCalloutController_createJobExecutions
    intent: Create job executions
    question: How do I create job executions?
  phrasing_ops: 11
  slug: sweep-sfdc-callout-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The SFDC Callout — Scheduling API from Sweep — 6 operation(s) for sfdc callout — scheduling.
  name: Sweep SFDC Callout — Scheduling API
  phrasing_intents:
  - id: SfdcCalloutSchedulingController_getAvailabilitySettings
    intent: Get a rep's Salesforce scheduling availability
    question: What hours and days is a rep available for Salesforce scheduling?
  - id: SfdcCalloutSchedulingController_updateAvailabilitySettings
    intent: Update a rep's Salesforce scheduling availability
    question: How do I change a rep's Salesforce availability hours?
  - id: SfdcCalloutSchedulingController_getConnectionStatus
    intent: Check a rep's Salesforce connection status
    question: Is the rep's Salesforce connection working?
  - id: SfdcCalloutSchedulingController_getGoogleOAuthUrl
    intent: Get the Google OAuth link for scheduling
    question: How do I connect Google Calendar for Salesforce scheduling?
  - id: SfdcCalloutSchedulingController_getZoomOAuthUrl
    intent: Get the Zoom OAuth link for scheduling
    question: How do I connect Zoom for Salesforce scheduling?
  - id: SfdcCalloutSchedulingController_disconnectGoogle
    intent: Disconnect Google Calendar from Salesforce scheduling
    question: How do I unlink Google Calendar from Salesforce scheduling?
  - id: SfdcCalloutSchedulingController_disconnectZoom
    intent: Disconnect Zoom from Salesforce scheduling
    question: How do I unlink Zoom from Salesforce scheduling?
  phrasing_ops: 7
  slug: sweep-sfdc-callout-scheduling-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Simulation API from Sweep — 2 operation(s) for simulation.
  name: Sweep Simulation API
  phrasing_intents:
  - id: SimulationController_runSimulation
    intent: Run a simulation
    question: How do I start a new simulation run?
  - id: SimulationController_getSimulationResult
    intent: Get a simulation result
    question: What did a simulation return for a traced user?
  phrasing_ops: 2
  slug: sweep-simulation-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Snowflake Orgs API from Sweep — 3 operation(s) for snowflake orgs.
  name: Sweep Snowflake Orgs API
  phrasing_intents:
  - id: SnowflakeOrgController_create
    intent: Create a Snowflake org
    question: How do I connect a Snowflake account to Sweep with key pair authentication?
  - id: SnowflakeOrgController_listDatabasesWithCredentials
    intent: List databases on a Snowflake account
    question: Can I see which databases a Snowflake account has without adding it as an org?
  - id: SnowflakeOrgController_delete
    intent: Delete a Snowflake org
    question: How do I remove a Snowflake org I connected?
  phrasing_ops: 3
  slug: sweep-snowflake-orgs-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Stages API from Sweep — 2 operation(s) for stages.
  name: Sweep Stages API
  phrasing_intents:
  - id: StagesController_getLeadingFieldsMetadata
    intent: Get metadata for leading fields
    question: What metadata is available for a set of leading fields?
  - id: StagesController_getLeadingFieldMetadataForSingleStage
    intent: Get metadata for one field at a stage
    question: What metadata does a single leading field have at a particular stage?
  phrasing_ops: 2
  slug: sweep-stages-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Sweep Fields API from Sweep — 4 operation(s) for sweep fields.
  name: Sweep Fields API
  phrasing_intents:
  - id: SweepFieldsController_getSweepFields
    intent: Get custom field definitions for an object type
    question: What custom fields are defined on a given object type in my CRM org?
  - id: SweepFieldsController_createSweepField
    intent: Create a custom field on an object
    question: How do I add a new custom field to an object in my CRM?
  - id: SweepFieldsController_getSweepFieldIdsByApiName
    intent: Look up custom field IDs by API name
    question: What field IDs correspond to a list of custom field API names?
  - id: SweepFieldsController_getSweepField
    intent: Get one custom field definition
    question: What type and properties does a single custom field have?
  - id: SweepFieldsController_updateSweepFields
    intent: Update a custom field
    question: How do I change the properties of an existing custom field?
  phrasing_ops: 5
  slug: sweep-sweep-fields-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Teams Integrations (Unauthenticated) API from Sweep — 1 operation(s) for teams integrations (unauthenticated).
  name: Sweep Teams Integrations (Unauthenticated) API
  phrasing_intents:
  - id: TeamsIntegrationUnauthenticatedController_handleMessage
    intent: Receive a Teams message for an unauthenticated integration
    question: How does an unauthenticated Teams integration receive messages?
  phrasing_ops: 1
  slug: sweep-teams-integrations-unauthenticated-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Templates API from Sweep — 4 operation(s) for templates.
  name: Sweep Templates API
  phrasing_intents:
  - id: TemplatesController_getShortTemplates
    intent: List short templates
    question: What short templates are available for my funnel maps?
  - id: TemplatesController_getTemplate
    intent: Get a funnel map template
    question: How do I fetch one funnel map template by its ID?
  - id: TemplatesController_funnelMapToTemplate
    intent: Create a funnel map template
    question: How do I create a funnel map template from a funnel map?
  - id: TemplatesController_convertTemplate
    intent: Convert a funnel map template to a CRM template
    question: How do I convert a funnel map template into a CRM template?
  phrasing_ops: 4
  slug: sweep-templates-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Territories API from Sweep — 2 operation(s) for territories.
  name: Sweep Territories API
  phrasing_intents:
  - id: TerritoriesController_getTerritories
    intent: List territories
    question: Which territories are defined in my account?
  - id: TerritoriesController_createTerritory
    intent: Create a territory
    question: How do I define a new territory with criteria?
  - id: TerritoriesController_updateTerritory
    intent: Update a territory
    question: Can I change the criteria of an existing territory?
  - id: TerritoriesController_deleteTerritory
    intent: Delete a territory
    question: How do I remove a territory?
  phrasing_ops: 4
  slug: sweep-territories-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The ThirdPartyFunnels API from Sweep — 2 operation(s) for thirdpartyfunnels.
  name: Sweep Third Party Funnels API
  phrasing_intents:
  - id: ThirdPartyFunnelsController_getAllFunnels
    intent: List third-party funnels
    question: Which third-party funnels are set up in my account?
  - id: ThirdPartyFunnelsController_createFunnel
    intent: Create a third-party funnel
    question: How do I add a new funnel that pulls data from a third-party system?
  - id: ThirdPartyFunnelsController_updateThirdPartyFunnel
    intent: Update a third-party funnel
    question: Can I change the steps or links of an existing third-party funnel?
  - id: ThirdPartyFunnelsController_deleteThirdPartyFunnel
    intent: Delete a third-party funnel
    question: How do I remove a third-party funnel?
  phrasing_ops: 4
  slug: sweep-thirdpartyfunnels-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The User SFDC Connection API from Sweep — 4 operation(s) for user sfdc connection.
  name: Sweep User SFDC Connection API
  phrasing_intents:
  - id: UserSfdcConnectionController_getConnectionStatus
    intent: Check a user's Salesforce connection status
    question: Is my user's Salesforce connection still active?
  - id: UserSfdcConnectionController_getOAuthUrl
    intent: Get the Salesforce OAuth URL for a user
    question: How do I start connecting a user's Salesforce account?
  - id: UserSfdcConnectionController_handleOAuthCallback
    intent: Complete the Salesforce connection with an OAuth callback
    question: What happens after a user finishes authorizing their Salesforce connection?
  - id: UserSfdcConnectionController_disconnect
    intent: Disconnect a user's Salesforce connection
    question: How do I disconnect a user's Salesforce connection?
  phrasing_ops: 4
  slug: sweep-user-sfdc-connection-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Users API from Sweep — 15 operation(s) for users.
  name: Sweep Users API
  phrasing_intents:
  - id: UsersController_getUser
    intent: Get the logged-in user
    question: Which user is my API key signed in as?
  - id: UsersController_patchUserDetails
    intent: Update my user profile
    question: How do I change my name or job title in the app?
  - id: UsersController_getPermissions
    intent: List my account permissions
    question: What permissions does my user have on the account?
  - id: UsersController_deleteUser
    intent: Delete a user from the account
    question: How do I remove a teammate from the account?
  - id: UsersController_startTrial
    intent: Start a free trial
    question: How do I start a free trial for my account?
  - id: UsersController_updateOnboardingStatus
    intent: Set a user's onboarding status
    question: How do I move a user to the next onboarding step?
  - id: UsersController_createInvitation
    intent: Invite a teammate to the account
    question: How do I invite a teammate to my account?
  - id: UsersController_removeInvitation
    intent: Cancel a pending invitation
    question: How do I cancel an invitation I sent to a teammate?
  phrasing_ops: 18
  slug: sweep-users-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Users (unauthenticated) API from Sweep — 1 operation(s) for users (unauthenticated).
  name: Sweep Users (unauthenticated) API
  phrasing_intents:
  - id: UsersUnauthenticatedController_resendVerificationEmail
    intent: Resend a user's email verification link
    question: How do I send a new verification email to a user who lost theirs?
  phrasing_ops: 1
  slug: sweep-users-unauthenticated-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Utility-bar API from Sweep — 2 operation(s) for utility-bar.
  name: Sweep Utility Bar API
  phrasing_intents:
  - id: UtilityBarController_toggleAiSupportForApps
    intent: Turn AI support on or off for apps
    question: How do I switch AI support on for my apps?
  - id: UtilityBarController_getApps
    intent: List apps in the utility bar
    question: Which apps are available in the utility bar?
  phrasing_ops: 2
  slug: sweep-utility-bar-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Webapp API from Sweep — 1 operation(s) for webapp.
  name: Sweep Webapp API
  phrasing_intents:
  - id: WebappController_getOpportunityStageOptions
    intent: Get opportunity stage options for the webapp
    question: What opportunity stages are available in the webapp for a given CRM org?
  phrasing_ops: 1
  slug: sweep-webapp-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Workato Orgs API from Sweep — 1 operation(s) for workato orgs.
  name: Sweep Workato Orgs API
  phrasing_intents:
  - id: WorkatoOrgController_create
    intent: Create a Workato org
    question: How do I create a Workato organization for my API client?
  phrasing_ops: 1
  slug: sweep-workato-orgs-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The workflows API from Sweep — 2 operation(s) for workflows.
  name: Sweep Workflows API
  phrasing_intents:
  - id: WorkflowController_getWorkflows
    intent: List workflows
    question: Which workflows are set up in my account?
  - id: WorkflowController_createWorkflow
    intent: Create a workflow
    question: How do I create a new workflow?
  - id: WorkflowController_updateWorkflow
    intent: Update a workflow
    question: How do I rename an existing workflow?
  - id: WorkflowController_deleteWorkflow
    intent: Delete a workflow
    question: How do I delete a workflow?
  phrasing_ops: 4
  slug: sweep-workflows-api
artifact_total: 85
asyncapis:
- description: ''
  name: Sweep Event Surface
  slug: sweep-event-surface
common:
- group: other
  href: https://artifacts.apis.io/sweep/capabilities/sweep-capability-edges.yml
  title: Sweep Business Capability Map
  type: CapabilityMap
  url: capabilities/sweep-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.sweep.io/
- group: company
  title: ''
  type: Blog
  url: https://www.sweep.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sweep.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.sweep.io/
- group: operate
  title: ''
  type: Support
  url: https://www.sweep.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sweep.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sweep.io/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.sweep.io/security-compliance-governance
- group: agent
  href: https://artifacts.apis.io/sweep/mcp/sweep-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sweep-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sweep/llms/sweep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sweep-llms.txt
- group: design
  href: https://artifacts.apis.io/sweep/conformance/sweep-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sweep-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sweep/security/sweep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sweep-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.sweep.io/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sweep.io/en/articles/12844319-academy-overview
- group: docs
  title: ''
  type: APIReference
  url: https://api.sweep.io/api
- group: docs
  href: https://artifacts.apis.io/sweep/openapi/_original/sweep-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/sweep-api-openapi.yml
- group: auth
  href: https://artifacts.apis.io/sweep/authentication/sweep-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sweep-authentication.yml
- group: design
  href: https://artifacts.apis.io/sweep/conventions/sweep-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sweep-conventions.yml
- group: design
  href: https://artifacts.apis.io/sweep/data-model/sweep-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sweep-data-model.yml
- group: design
  href: https://artifacts.apis.io/sweep/errors/sweep-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sweep-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sweep/lifecycle/sweep-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sweep-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/sweep/overlays/sweep-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sweep-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/sweep/packages/sweep-packages.yml
  title: ''
  type: Packages
  url: packages/sweep-packages.yml
- group: commercial
  href: https://artifacts.apis.io/sweep/plans/sweep-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sweep-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sweep/rate-limits/sweep-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sweep-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/sweep/agentic-access/sweep-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sweep-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/sweep/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/sweep/mcp/sweep-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sweep-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/sweep/security/sweep-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sweep-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/sweep/well-known/sweep-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sweep-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/sweep/terms/sweep-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sweep-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sweep/privacy/sweep-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sweep-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sweep/compliance/sweep-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sweep-compliance.yml
- group: other
  href: https://artifacts.apis.io/sweep/eligibility/sweep-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sweep-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sweep/ai-preferences/sweep-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sweep-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sweep/data-license/sweep-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sweep-data-license.yml
created: '2026-07-17'
description: Sweep is the agentic layer for enterprise systems. By connecting to platforms like Salesforce, Snowflake, ServiceNow, and HubSpot, Sweep reads live metadata and gives AI agents the context they need to understand, plan, and govern changes safely across complex systems. It unifies discovery, design, and build into one continuous workflow — auto-generating living documentation of every flow, field, and rule; visualizing end-to-end business processes; running metadata agents that audit and optimize org configuration; and shipping Salesforce automations, lead routing, alerts, and deduplication without custom code. Sweep also publishes an official Model Context Protocol (MCP) server that connects Salesforce context to AI assistants such as Claude and ChatGPT. Sweep is backed by Bessemer Venture Partners, Homebrew, and Insight Partners.
finops:
- has_sources: true
  method: derived
  name: Sweep Finops
  primary_unit: user
  service_category: ''
  slug: sweep-finops
  template: false
image: https://cdn.sanity.io/images/9eu1m6zu/production/374242d70c2b95ec76d45f450e2ef6fe33024c38-4320x1951.png
layout: provider
mcp_servers:
- description: Sweep's official hosted MCP server. It exposes a Sweep-governed view of Salesforce and connected enterprise systems to MCP clients, marketed as "the missing layer that connects Salesforce to Claude an
  name: Sweep MCP
  slug: sweep-mcp
modified: '2026-09-16'
name: Sweep
nav: Providers
network: true
overview: 'Sweep publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 70 APIs, including Account Selection API, Agentic Features API, Ai Agents API, and 67 more. Tagged areas include Company, Cloud, Salesforce, Revenue Operations, and Metadata.


  The Sweep catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sweep''s developer surface includes engineering blog, pricing, support, documentation, getting-started guide, API reference, authentication, and 30 more developer resources.'
plans:
- name: Sweep Plans Pricing
  plan_count: 13
  slug: sweep-plans-pricing
- name: Sweep Price Estimates
  plan_count: 0
  slug: sweep-price-estimates
random_paper: 28
rate_limits:
- limit_count: 0
  name: Sweep Rate Limits
  slug: sweep-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Sweep API Rules
  rule_count: 49
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 6
  slug: sweep-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 53.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.7
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 51.2
    developer_ergonomics: 48.3
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 69
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/sweep/sweep-2026-08-17T082224.png
security:
- kind: authentication
  name: Sweep Authentication
  slug: sweep-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sweep Domain Security
  slug: sweep-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sweep Trust Center
  slug: sweep-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: Audit automations before deploying one
  slug: sweep-audit-automations
  url: https://artifacts.apis.io/sweep/skills/sweep-audit-automations.md
- name: Connect a Salesforce org and inventory its metadata
  slug: sweep-connect-and-inventory-a-salesforce-org
  url: https://artifacts.apis.io/sweep/skills/sweep-connect-and-inventory-a-salesforce-org.md
- name: Govern outbound MCP connectors and tool policies
  slug: sweep-govern-mcp-connectors
  url: https://artifacts.apis.io/sweep/skills/sweep-govern-mcp-connectors.md
- name: Trace a metadata element and its blast radius
  slug: sweep-trace-metadata-dependencies
  url: https://artifacts.apis.io/sweep/skills/sweep-trace-metadata-dependencies.md
slug: sweep
tags:
- Company
- Cloud
- Salesforce
- Revenue Operations
- Metadata
- Governance
- AI Agents
- MCP
- Automation
- Documentation
- REST API
- OpenAPI
- Enterprise Systems
- Snowflake
- ServiceNow
- Data Governance
website: https://www.sweep.io/
---
