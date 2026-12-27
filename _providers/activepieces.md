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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 0
  name: Activepieces Agentic Access
  operation_count: 94
  slug: activepieces-agentic-access
  summary_line: 94 operations · 56 acting
api_count: 2
apis:
- baseURL: https://cloud.activepieces.com/api/v1
  baseurl_source: declared
  description: Access execution history and run details
  name: Activepieces Flow Runs API
  phrasing_intents:
  - id: getV1FlowRuns
    intent: List flow runs
    question: How do I see the runs of a flow?
  - id: getV1FlowRunsCountByStatus
    intent: Count flow runs by status
    question: How many flow runs are in each status?
  - id: getV1FlowRunsById
    intent: Get a flow run
    question: How do I look up one flow run by its ID?
  - id: postV1FlowRunsCancel
    intent: Cancel paused or queued flow runs
    question: How do I cancel several paused flow runs at once?
  phrasing_ops: 4
  slug: activepieces-flow-runs-api
- baseURL: https://cloud.activepieces.com/api/v1
  baseurl_source: declared
  description: Manage automation workflows
  name: Activepieces Flows API
  phrasing_intents:
  - id: postV1Flows
    intent: Create a flow
    question: How do I create a new flow from a template?
  - id: getV1Flows
    intent: List flows in a project
    question: Which flows are in my project?
  - id: postV1FlowsById
    intent: Apply an operation to a flow
    question: How do I trigger a flow by its id?
  - id: getV1FlowsById
    intent: Get a flow
    question: What steps and settings does a flow have?
  - id: deleteV1FlowsById
    intent: Delete a flow
    question: How do I delete a flow?
  - id: getV1FlowsByIdTemplate
    intent: Export a flow as a template
    question: How do I export a flow as a template?
  phrasing_ops: 6
  slug: activepieces-flows-api
- baseURL: https://cloud.activepieces.com/api/v1
  baseurl_source: declared
  description: Organize flows with folders
  name: Activepieces Folders API
  phrasing_intents:
  - id: postV1Folders
    intent: Create a folder
    question: How do I create a new folder in a project?
  - id: getV1Folders
    intent: List project folders
    question: What folders exist in my project?
  - id: postV1FoldersById
    intent: Rename a folder
    question: Can I rename an existing folder?
  - id: getV1FoldersById
    intent: Get a folder
    question: How do I look up one folder by id?
  - id: deleteV1FoldersById
    intent: Delete a folder
    question: How do I delete a folder?
  phrasing_ops: 5
  slug: activepieces-folders-api
- baseURL: https://cloud.activepieces.com/api/v1
  baseurl_source: declared
  description: Manage integration pieces
  name: Activepieces Pieces API
  phrasing_intents:
  - id: postV1Pieces
    intent: Add a piece to a platform
    question: How do I add a new piece to my ActivePieces platform?
  phrasing_ops: 1
  slug: activepieces-pieces-api
- baseURL: https://cloud.activepieces.com/api/v1
  baseurl_source: declared
  description: Project management
  name: Activepieces Projects API
  phrasing_intents:
  - id: postV1Projects
    intent: Create a project
    question: How do I create a new project?
  - id: getV1Projects
    intent: List projects
    question: Which projects exist in my workspace?
  - id: postV1ProjectsById
    intent: Create or update a project by ID
    question: Can I create a project using a specific ID?
  - id: deleteV1ProjectsById
    intent: Delete a project
    question: How do I delete a project?
  phrasing_ops: 4
  slug: activepieces-projects-api
- baseURL: https://cloud.activepieces.com/api/v1
  baseurl_source: declared
  description: Flow templates
  name: Activepieces Templates API
  phrasing_intents:
  - id: getV1TemplatesById
    intent: Get a template
    question: How do I fetch one template by its ID?
  - id: postV1TemplatesById
    intent: Update a template
    question: How do I rename or retag an existing template?
  - id: deleteV1TemplatesById
    intent: Delete a template
    question: How do I delete a template I no longer use?
  - id: getV1TemplatesCategories
    intent: List template categories
    question: What categories are templates grouped into?
  - id: getV1Templates
    intent: List templates
    question: How do I find templates that use a particular piece?
  - id: postV1Templates
    intent: Create a template
    question: How do I create a new template from flows?
  phrasing_ops: 6
  slug: activepieces-templates-api
- baseURL: https://cloud.activepieces.com/api/v1
  baseurl_source: declared
  description: User management
  name: Activepieces Users API
  phrasing_intents:
  - id: getV1Users
    intent: List users
    question: Who are the users in my ActivePieces account?
  - id: postV1UsersById
    intent: Update a user's role or status
    question: How do I change a user's role?
  - id: deleteV1UsersById
    intent: Delete a user
    question: How do I remove a user from my account?
  - id: getV1UsersById
    intent: Get a user
    question: What role does a particular user have?
  phrasing_ops: 4
  slug: activepieces-users-api
- baseURL: https://cloud.activepieces.com/api/v1
  baseurl_source: declared
  description: Worker queue metrics
  name: Activepieces Worker Machines API
  phrasing_intents:
  - id: getV1WorkerMachinesQueueMetrics
    intent: Get worker machine queue metrics
    question: How many worker machines are in the queue right now?
  phrasing_ops: 1
  slug: activepieces-worker-machines-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The agent API from Activepieces — 5 operation(s) for agent.
  name: Activepieces Agent API
  phrasing_intents:
  - id: postV1ProjectsByProjectIdAgentToolsMcpValidate
    intent: Probe an MCP server configured as an agent tool
    question: How do I check that an MCP server my agent tool calls is reachable?
  - id: postV1AgentsConversations
    intent: Start a new agent conversation
    question: How do I start a new conversation with an agent?
  - id: getV1AgentsConversations
    intent: List agent conversations
    question: What conversations have my agents had?
  - id: getV1AgentsConversationsById
    intent: Get an agent conversation
    question: What is in one agent conversation?
  - id: postV1AgentsConversationsById
    intent: Rename or retarget an existing agent conversation
    question: Can I rename an agent conversation I already started?
  - id: deleteV1AgentsConversationsById
    intent: Delete an agent conversation
    question: How do I delete an agent conversation?
  - id: getV1AgentsConversationsByIdMessages
    intent: List messages in an agent conversation
    question: What messages have been exchanged in an agent conversation?
  - id: postV1AgentsConversationsByIdMessages
    intent: Send a message to an agent conversation
    question: How do I send a message to an agent conversation?
  phrasing_ops: 9
  slug: activepieces-agent-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The app-connections API from Activepieces — 5 operation(s) for app-connections.
  name: Activepieces App Connections API
  phrasing_intents:
  - id: postV1AppConnections
    intent: Create or refresh an app connection
    question: How do I connect a new account to a piece like Slack or Google Sheets?
  - id: getV1AppConnections
    intent: List app connections
    question: Which app connections are set up in my project?
  - id: getV1AppConnectionsById
    intent: Get an app connection
    question: How do I look up one app connection by its ID?
  - id: postV1AppConnectionsById
    intent: Rename or update an existing app connection
    question: How do I rename an app connection I already created?
  - id: deleteV1AppConnectionsById
    intent: Delete an app connection
    question: How do I disconnect a piece and remove its saved credentials?
  - id: getV1AppConnectionsOwners
    intent: List owners of app connections
    question: Who is the owner of each app connection in my project?
  - id: postV1AppConnectionsReplace
    intent: Replace one app connection with another
    question: How do I swap one app connection for another?
  - id: postV1AppConnectionsOauth2AuthorizationUrl
    intent: Get an OAuth2 authorization URL
    question: How do I get the OAuth2 URL to connect a piece?
  phrasing_ops: 8
  slug: activepieces-app-connections-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The embedding API from Activepieces — 1 operation(s) for embedding.
  name: Activepieces Embedding API
  phrasing_intents:
  - id: postV1EmbedSubdomainAllowedEmbedOrigins
    intent: Allow origins to embed the platform
    question: How do I let my own domains embed the platform in an iframe?
  phrasing_ops: 1
  slug: activepieces-embedding-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The event-destinations API from Activepieces — 1 operation(s) for event-destinations.
  name: Activepieces Event Destinations API
  phrasing_intents:
  - id: getV1EventDestinations
    intent: List event destinations
    question: Which event destinations are configured for my workflows?
  phrasing_ops: 1
  slug: activepieces-event-destinations-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The git-repos API from Activepieces — 1 operation(s) for git-repos.
  name: Activepieces Git Repos API
  phrasing_intents:
  - id: postV1GitRepos
    intent: Set up a git repository for a project
    question: How do I connect a git repo to a project?
  phrasing_ops: 1
  slug: activepieces-git-repos-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The global-connections API from Activepieces — 2 operation(s) for global-connections.
  name: Activepieces Global Connections API
  phrasing_intents:
  - id: postV1GlobalConnections
    intent: Create a global connection
    question: How do I create a global connection that new projects can pick from?
  - id: getV1GlobalConnections
    intent: List global connections
    question: Which global connections are available across my projects?
  - id: postV1GlobalConnectionsById
    intent: Create a global connection with a specific ID
    question: Can I create a global connection with a particular ID?
  - id: deleteV1GlobalConnectionsById
    intent: Delete a global connection
    question: How do I remove a global connection that no app uses anymore?
  phrasing_ops: 4
  slug: activepieces-global-connections-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The knowledge-base API from Activepieces — 8 operation(s) for knowledge-base.
  name: Activepieces Knowledge Base API
  phrasing_intents:
  - id: postV1KnowledgeBaseFiles
    intent: Register a file for knowledge base ingestion
    question: How do I register a file so it can be ingested into the knowledge base?
  - id: getV1KnowledgeBaseFiles
    intent: List knowledge base files
    question: Which files have been registered for knowledge base ingestion?
  - id: postV1KnowledgeBaseFilesUpload
    intent: Upload a file and register it for knowledge base ingestion
    question: Can I upload a file and create a knowledge base file record in one step?
  - id: deleteV1KnowledgeBaseFilesById
    intent: Delete a knowledge base file and its chunks
    question: How do I remove a knowledge base file and all its chunks?
  - id: getV1KnowledgeBaseFilesByIdChunksCount
    intent: Count the chunks of a knowledge base file
    question: How many chunks does a knowledge base file have?
  - id: postV1KnowledgeBaseFilesByIdExtractChunks
    intent: Extract text chunks from a knowledge base file
    question: Can I extract text chunks from a knowledge base file?
  - id: postV1KnowledgeBaseFilesByIdStoreChunks
    intent: Store or update chunks for a knowledge base file
    question: How do I store chunks for a knowledge base file?
  - id: getV1KnowledgeBaseFilesByIdChunks
    intent: List chunks of a knowledge base file
    question: What text chunks are in a knowledge base file?
  phrasing_ops: 9
  slug: activepieces-knowledge-base-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The mcp API from Activepieces — 4 operation(s) for mcp.
  name: Activepieces MCP API
  phrasing_intents:
  - id: getV1ProjectsByProjectIdMcpServer
    intent: Get a project's MCP server configuration
    question: What MCP server is a project configured to use?
  - id: postV1ProjectsByProjectIdMcpServer
    intent: Update a project's MCP server settings
    question: How do I disable tools on the MCP server for one project?
  - id: postV1ProjectsByProjectIdMcpServerRotate
    intent: Rotate a project's MCP server token
    question: How do I rotate the MCP server token for a single project?
  - id: getV1McpServer
    intent: Get the platform MCP server configuration
    question: What tools are disabled on the platform MCP server?
  - id: postV1McpServer
    intent: Update the platform MCP server settings
    question: How do I disable tools on the platform MCP server?
  - id: postV1McpServerRotate
    intent: Rotate the platform MCP server token
    question: How do I rotate the platform MCP server token?
  phrasing_ops: 6
  slug: activepieces-mcp-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The mcp-oauth API from Activepieces — 1 operation(s) for mcp-oauth.
  name: Activepieces MCP OAUTH API
  phrasing_intents:
  - id: postV1McpOauthApprove
    intent: Approve an MCP OAuth request
    question: How do I approve an MCP OAuth authorization request?
  phrasing_ops: 1
  slug: activepieces-mcp-oauth-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The platforms API from Activepieces — 1 operation(s) for platforms.
  name: Activepieces Platforms API
  phrasing_intents:
  - id: getV1PlatformsById
    intent: Get a platform by ID
    question: How do I look up a platform when I know its ID?
  phrasing_ops: 1
  slug: activepieces-platforms-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The project-members API from Activepieces — 3 operation(s) for project-members.
  name: Activepieces Project Members API
  phrasing_intents:
  - id: getV1ProjectMembers
    intent: List members of a project
    question: Who are the members of a given project?
  - id: deleteV1ProjectMembersById
    intent: Remove a project member
    question: How do I remove someone from a project?
  - id: getV1ProjectRolesByIdProjectMembers
    intent: List members of a project role
    question: Which users hold a particular project role?
  phrasing_ops: 3
  slug: activepieces-project-members-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The project-releases API from Activepieces — 1 operation(s) for project-releases.
  name: Activepieces Project Releases API
  phrasing_intents:
  - id: postV1ProjectReleases
    intent: Release a project to another project
    question: How do I export my flows to another project?
  phrasing_ops: 1
  slug: activepieces-project-releases-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The records API from Activepieces — 2 operation(s) for records.
  name: Activepieces Records API
  phrasing_intents:
  - id: postV1RecordsById
    intent: Update a record by id
    question: How do I update a record in a table by its id?
  - id: deleteV1Records
    intent: Delete records by id
    question: How do I delete records from a table?
  - id: getV1Records
    intent: List records in a table
    question: What records are in a table?
  phrasing_ops: 3
  slug: activepieces-records-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The sample-data API from Activepieces — 2 operation(s) for sample-data.
  name: Activepieces Sample Data API
  phrasing_intents:
  - id: postV1SampleDataTestStep
    intent: Create a test step sample
    question: How do I generate sample data for a test step in a flow version?
  - id: getV1SampleData
    intent: Get sample data for a step
    question: What sample data was generated for a step in a flow version?
  phrasing_ops: 2
  slug: activepieces-sample-data-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The tables API from Activepieces — 8 operation(s) for tables.
  name: Activepieces Tables API
  phrasing_intents:
  - id: postV1TablesById
    intent: Update a table
    question: Can I rename a table or change its status?
  - id: deleteV1TablesById
    intent: Delete a table
    question: How do I delete a table I no longer use?
  - id: getV1TablesById
    intent: Get a table
    question: How do I look up a table by its ID?
  - id: getV1Tables
    intent: List tables in a project
    question: Which tables exist in my project?
  - id: getV1TablesByIdTemplate
    intent: Export a table as a template
    question: How do I export a table as a reusable template?
  - id: getV1TablesCount
    intent: Count tables in a project
    question: How many tables are in my project?
  - id: getV1TablesByIdExport
    intent: Export a table's records
    question: How do I download all records from a table?
  - id: postV1TablesByIdWebhooks
    intent: Create a webhook on a table
    question: How do I get notified when records change in a table?
  phrasing_ops: 10
  slug: activepieces-tables-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The user-invitations API from Activepieces — 2 operation(s) for user-invitations.
  name: Activepieces User Invitations API
  phrasing_intents:
  - id: postV1UserInvitations
    intent: Invite a user to a project
    question: How do I invite a teammate to a project?
  - id: getV1UserInvitations
    intent: List user invitations
    question: Which user invitations have been sent for a project?
  - id: deleteV1UserInvitationsById
    intent: Revoke a user invitation
    question: Can I withdraw an invitation I sent by mistake?
  phrasing_ops: 3
  slug: activepieces-user-invitations-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The variables API from Activepieces — 2 operation(s) for variables.
  name: Activepieces Variables API
  phrasing_intents:
  - id: postV1Variables
    intent: Create a project variable
    question: How do I add a new variable to a project?
  - id: getV1Variables
    intent: List project variables
    question: Which variables are defined in my project?
  - id: postV1VariablesById
    intent: Update a project variable
    question: Can I change the value of an existing variable?
  - id: deleteV1VariablesById
    intent: Delete a project variable
    question: How do I remove a variable from my project?
  phrasing_ops: 4
  slug: activepieces-variables-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The ai-capabilities API from Activepieces — 2 operation(s) for ai-capabilities.
  name: Activepieces AI Capabilities API
  phrasing_intents:
  - id: getV1AiTools
    intent: List configured AI capabilities
    question: Which AI capabilities are configured in ActivePieces?
  - id: postV1AiTools
    intent: Set up an AI capability
    question: How do I add a web search capability with my own API key?
  - id: postV1AiToolsById
    intent: Update an AI capability
    question: Can I re-enable an AI capability with its saved key?
  - id: deleteV1AiToolsById
    intent: Reset an AI capability
    question: How do I reset an AI capability back to the default provider?
  phrasing_ops: 4
  slug: activepieces-ai-capabilities-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The ai-model-tiers API from Activepieces — 4 operation(s) for ai-model-tiers.
  name: Activepieces AI Model Tiers API
  phrasing_intents:
  - id: getV1PlatformModelTiersAdmin
    intent: List platform model tiers
    question: Which model tiers are available to builders?
  - id: postV1PlatformModelTiers
    intent: Create a platform model tier
    question: How do I add a new model tier with fallbacks for builders?
  - id: postV1PlatformModelTiersReorder
    intent: Set the model tier order
    question: How do I change the order model tiers appear in for builders?
  - id: postV1PlatformModelTiersById
    intent: Update a platform model tier
    question: How do I rename a model tier or change its default flag?
  - id: deleteV1PlatformModelTiersById
    intent: Delete a platform model tier
    question: How do I delete a model tier?
  phrasing_ops: 5
  slug: activepieces-ai-model-tiers-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The ai-providers API from Activepieces — 7 operation(s) for ai-providers.
  name: Activepieces AI Providers API
  phrasing_intents:
  - id: getV1AiProvidersConfigs
    intent: List connected AI provider keys
    question: Which AI provider keys are connected to my platform?
  - id: getV1AiProvidersConfigsByIdModels
    intent: List models an AI provider key can run
    question: Which models can a connected AI provider key run?
  - id: getV1AiProvidersConfigsByIdSuggestedModels
    intent: Suggest model IDs for a key with no model list
    question: Can the platform suggest model IDs for a provider that has no model list?
  - id: getV1AiProvidersModelOptionsPlatform
    intent: List models the platform can offer
    question: Which models can the platform offer for chat or flows?
  - id: postV1AiProviders
    intent: Connect a new AI provider key
    question: How do I connect a new AI provider key to the platform?
  - id: postV1AiProvidersByIdRecheck
    intent: Recheck an AI provider key's status
    question: How do I verify a connected AI provider key still works?
  - id: postV1AiProvidersById
    intent: Update an AI provider key
    question: How do I change the model scope or project access of an existing AI provider key?
  - id: deleteV1AiProvidersById
    intent: Delete an AI provider key
    question: How do I disconnect an AI provider key from the platform?
  phrasing_ops: 8
  slug: activepieces-ai-providers-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The ai-usage API from Activepieces — 3 operation(s) for ai-usage.
  name: Activepieces AI Usage API
  phrasing_intents:
  - id: getV1AiUsageOverview
    intent: Get an AI spend overview for a period
    question: How much have I spent on AI calls this month?
  - id: getV1AiUsageItems
    intent: Break down AI spend by dimension
    question: Which of my flows or agents cost the most in AI?
  - id: getV1AiUsageItemsByDimensionById
    intent: Get AI spend for one item
    question: How much did one specific flow cost in AI?
  phrasing_ops: 3
  slug: activepieces-ai-usage-api
- baseURL: https://cloud.activepieces.com/api
  baseurl_source: declared
  description: The platform-configuration API from Activepieces — 1 operation(s) for platform-configuration.
  name: Activepieces Platform Configuration API
  phrasing_intents:
  - id: postV1PlatformConfigurations
    intent: Update platform-wide AI and telemetry settings
    question: How do I change the default chat model for builders?
  phrasing_ops: 1
  slug: activepieces-platform-configuration-api
artifact_total: 178
collections:
- collection_type: postman
  name: Activepieces Connections API
  slug: postman-activepieces-connections-api
- collection_type: postman
  name: Activepieces Connections Flow Runs API
  slug: postman-activepieces-flow-runs-api
- collection_type: postman
  name: Activepieces Connections Flows API
  slug: postman-activepieces-flows-api
- collection_type: postman
  name: Activepieces Connections Folders API
  slug: postman-activepieces-folders-api
- collection_type: postman
  name: Activepieces Connections Pieces API
  slug: postman-activepieces-pieces-api
- collection_type: postman
  name: Activepieces Connections Projects API
  slug: postman-activepieces-projects-api
- collection_type: postman
  name: Activepieces Connections Templates API
  slug: postman-activepieces-templates-api
- collection_type: postman
  name: Activepieces Connections Users API
  slug: postman-activepieces-users-api
- collection_type: postman
  name: Activepieces Connections Worker Machines API
  slug: postman-activepieces-worker-machines-api
- collection_type: open
  name: Activepieces Connections API
  slug: open-activepieces-connections-api
- collection_type: open
  name: Activepieces Connections Flow Runs API
  slug: open-activepieces-flow-runs-api
- collection_type: open
  name: Activepieces Connections Flows API
  slug: open-activepieces-flows-api
- collection_type: open
  name: Activepieces Connections Folders API
  slug: open-activepieces-folders-api
- collection_type: open
  name: Activepieces Connections Pieces API
  slug: open-activepieces-pieces-api
- collection_type: open
  name: Activepieces Connections Projects API
  slug: open-activepieces-projects-api
- collection_type: open
  name: Activepieces Connections Templates API
  slug: open-activepieces-templates-api
- collection_type: open
  name: Activepieces Connections Users API
  slug: open-activepieces-users-api
- collection_type: open
  name: Activepieces Connections Worker Machines API
  slug: open-activepieces-worker-machines-api
- collection_type: open
  name: Activepieces API
  slug: open-activepieces
common:
- group: design
  href: https://artifacts.apis.io/activepieces/lifecycle/activepieces-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/activepieces-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/activepieces/rules/activepieces-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/activepieces-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/activepieces/rules/activepieces-rules.yml
  title: ''
  type: Spectral
  url: rules/activepieces-rules.yml
- group: design
  href: https://artifacts.apis.io/activepieces/rules/activepieces-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/activepieces-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/activepieces/vocabulary/activepieces-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/activepieces-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/activepieces/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/activepieces/data-model/activepieces-data-model.yml
  title: ''
  type: DataModel
  url: data-model/activepieces-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.activepieces.com/security
- group: design
  href: https://artifacts.apis.io/activepieces/conformance/activepieces-conformance.yml
  title: ''
  type: Conformance
  url: conformance/activepieces-conformance.yml
- group: other
  href: https://artifacts.apis.io/activepieces/overlays/activepieces-event-destinations-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/activepieces-event-destinations-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/activepieces/llms/activepieces-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/activepieces-llms.txt
- group: agent
  href: https://artifacts.apis.io/activepieces/mcp/activepieces-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/activepieces-mcp.yml
- group: agent
  href: https://artifacts.apis.io/activepieces/well-known/activepieces-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/activepieces-well-known.yml
- group: other
  href: https://artifacts.apis.io/activepieces/hosts/activepieces-hosts.yml
  title: ''
  type: Hosts
  url: hosts/activepieces-hosts.yml
- group: build
  href: https://artifacts.apis.io/activepieces/integrations/activepieces-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/activepieces-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/activepieces/vendors/activepieces-vendors.yml
  title: ''
  type: Vendors
  url: vendors/activepieces-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.activepieces.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.activepieces.com/privacy
- group: start
  title: ''
  type: Login
  url: https://cloud.activepieces.com/sign-in
- group: docs
  title: ''
  type: APIReference
  url: https://www.activepieces.com/docs/install/reference/limits
- group: auth
  href: https://artifacts.apis.io/activepieces/security/activepieces-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/activepieces-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/activepieces/plans/activepieces-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/activepieces-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/activepieces/rate-limits/activepieces-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/activepieces-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/activepieces/finops/activepieces-finops.yml
  title: ''
  type: FinOps
  url: finops/activepieces-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.activepieces.com/solutions/engineering
- group: company
  title: ''
  type: Website
  url: https://www.activepieces.com/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/activepieces/activepieces/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/activepieces/activepieces/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/activepieces/activepieces/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/activepieces/activepieces/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/activepieces/activepieces/blob/main/CONTRIBUTING.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/activepieces/overview
- group: agent
  href: https://artifacts.apis.io/activepieces/agentic-access/activepieces-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/activepieces-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/activepieces/security/activepieces-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/activepieces-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/activepieces/authentication/activepieces-authentication.yml
  title: ''
  type: Authentication
  url: authentication/activepieces-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/activepieces
- group: start
  title: ''
  type: Portal
  url: https://www.activepieces.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.activepieces.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.activepieces.com/docs/getting-started/introduction
- group: auth
  title: ''
  type: Authentication
  url: https://www.activepieces.com/docs/endpoints/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.activepieces.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/activepieces
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/activepieces/activepieces
- group: operate
  title: ''
  type: StatusPage
  url: https://status.activepieces.com/
- group: design
  href: https://artifacts.apis.io/activepieces/rules/activepieces-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/activepieces-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/activepieces/vocabulary/activepieces-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/activepieces-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/activepieces/json-ld/activepieces-context.jsonld
  title: Activepieces Context
  type: JSONLD
  url: json-ld/activepieces-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://www.activepieces.com/rss.xml
created: '2026-03-16'
description: Activepieces is an open-source, no-code automation platform that enables users to streamline workflows by connecting various applications and automating tasks. It supports over 400 MCP servers and integrations, allowing developers to build custom TypeScript-based pieces. The platform offers AI agents, MCPs, and workflow automation capabilities with both cloud and self-hosted deployment options.
examples:
- key_count: 8
  name: Activepieces Connection Example
  slug: activepieces-connection-example
- key_count: 3
  name: Activepieces Connection List Example
  slug: activepieces-connection-list-example
- key_count: 5
  name: Activepieces Create Flow Request Example
  slug: activepieces-create-flow-request-example
- key_count: 2
  name: Activepieces Create Folder Request Example
  slug: activepieces-create-folder-request-example
- key_count: 1
  name: Activepieces Create Project Request Example
  slug: activepieces-create-project-request-example
- key_count: 3
  name: Activepieces Create Template Request Example
  slug: activepieces-create-template-request-example
- key_count: 9
  name: Activepieces Flow Example
  slug: activepieces-flow-example
- key_count: 3
  name: Activepieces Flow List Example
  slug: activepieces-flow-list-example
- key_count: 9
  name: Activepieces Flow Run Example
  slug: activepieces-flow-run-example
- key_count: 3
  name: Activepieces Flow Run List Example
  slug: activepieces-flow-run-list-example
- key_count: 5
  name: Activepieces Folder Example
  slug: activepieces-folder-example
- key_count: 3
  name: Activepieces Folder List Example
  slug: activepieces-folder-list-example
- key_count: 6
  name: Activepieces Piece Example
  slug: activepieces-piece-example
- key_count: 6
  name: Activepieces Project Example
  slug: activepieces-project-example
- key_count: 3
  name: Activepieces Project List Example
  slug: activepieces-project-list-example
- key_count: 1
  name: Activepieces Queue Metrics Example
  slug: activepieces-queue-metrics-example
- key_count: 5
  name: Activepieces Template Example
  slug: activepieces-template-example
- key_count: 3
  name: Activepieces Template List Example
  slug: activepieces-template-list-example
- key_count: 3
  name: Activepieces Update Flow Request Example
  slug: activepieces-update-flow-request-example
- key_count: 1
  name: Activepieces Update Folder Request Example
  slug: activepieces-update-folder-request-example
- key_count: 2
  name: Activepieces Update Project Request Example
  slug: activepieces-update-project-request-example
- key_count: 3
  name: Activepieces Update User Request Example
  slug: activepieces-update-user-request-example
- key_count: 5
  name: Activepieces Upsert Connection Request Example
  slug: activepieces-upsert-connection-request-example
- key_count: 8
  name: Activepieces User Example
  slug: activepieces-user-example
- key_count: 3
  name: Activepieces User List Example
  slug: activepieces-user-list-example
features:
- description: No-code drag-and-drop interface for building automation workflows with triggers and actions.
  name: Visual Flow Builder
- description: Over 400 pre-built integrations (pieces) written in TypeScript, available as MCP servers for AI agents.
  name: 400+ Integration Pieces
- description: Native AI agent creation and orchestration within automation workflows.
  name: AI Agents
- description: Every piece automatically becomes an MCP server for use with AI agents and LLMs like Claude.
  name: MCP Servers
- description: Build custom TypeScript-based integration pieces and publish them to npm.
  name: Custom Pieces
- description: Version control for flows with publish/draft states and rollback capabilities.
  name: Flow Versioning
- description: Add approval steps, delays, and human decision points in automation workflows.
  name: Human-in-the-Loop
- description: Deploy on Docker, Kubernetes, AWS, GCP, or any cloud provider with full data control.
  name: Self-Hosting
- description: Synchronize flows with Git repositories for version control and CI/CD integration.
  name: Git Sync
- description: Trigger flows via webhooks from any external system or service.
  name: Webhook Triggers
- description: Full programmatic access to manage flows, connections, projects, and execution history.
  name: REST API
- description: Share and reuse flow templates across projects and teams.
  name: Flow Templates
finops:
- has_sources: true
  method: derived
  name: Activepieces Finops
  primary_unit: subscription
  service_category: ''
  slug: activepieces-finops
  template: false
image: /assets/icons/activepieces.png
integrations:
- description: Trigger workflows on GitHub events and automate repository operations.
  name: GitHub
- description: Send emails, parse inbound mail, and automate email workflows.
  name: Gmail
- description: Send notifications, create channels, and respond to Slack events.
  name: Slack
- description: Integrate GPT models for AI-powered automation and content generation.
  name: OpenAI
- description: Read and write data to Google Sheets for data synchronization workflows.
  name: Google Sheets
- description: Sync records and trigger workflows from Airtable database changes.
  name: Airtable
- description: Create and update Salesforce records from automation workflows.
  name: Salesforce
- description: Trigger flows on payment events and automate billing operations.
  name: Stripe
json_schemas:
- name: app-connection
  property_count: 18
  slug: activepieces-app-connection
- name: ConnectionList
  property_count: 3
  slug: activepieces-connection-list
- name: Connection
  property_count: 8
  slug: activepieces-connection
- name: CreateFlowRequest
  property_count: 5
  slug: activepieces-create-flow-request
- name: CreateFolderRequest
  property_count: 2
  slug: activepieces-create-folder-request
- name: CreateProjectRequest
  property_count: 1
  slug: activepieces-create-project-request
- name: CreateTemplateRequest
  property_count: 3
  slug: activepieces-create-template-request
- name: embeddingInput
  property_count: 1
  slug: activepieces-embedding-input
- name: FlowList
  property_count: 3
  slug: activepieces-flow-list
- name: FlowRunList
  property_count: 3
  slug: activepieces-flow-run-list
- name: FlowRun
  property_count: 9
  slug: activepieces-flow-run
- name: Flow
  property_count: 9
  slug: activepieces-flow
- name: FolderList
  property_count: 3
  slug: activepieces-folder-list
- name: Folder
  property_count: 5
  slug: activepieces-folder
- name: git-repo
  property_count: 8
  slug: activepieces-git-repo
- name: Piece
  property_count: 6
  slug: activepieces-piece
- name: ProjectList
  property_count: 3
  slug: activepieces-project-list
- name: project-release
  property_count: 10
  slug: activepieces-project-release
- name: Project
  property_count: 6
  slug: activepieces-project
- name: QueueMetrics
  property_count: 1
  slug: activepieces-queue-metrics
- name: TemplateList
  property_count: 3
  slug: activepieces-template-list
- name: Template
  property_count: 5
  slug: activepieces-template
- name: UpdateFlowRequest
  property_count: 3
  slug: activepieces-update-flow-request
- name: UpdateFolderRequest
  property_count: 1
  slug: activepieces-update-folder-request
- name: UpdateProjectRequest
  property_count: 2
  slug: activepieces-update-project-request
- name: UpdateUserRequest
  property_count: 3
  slug: activepieces-update-user-request
- name: UpsertConnectionRequest
  property_count: 5
  slug: activepieces-upsert-connection-request
- name: user-invitation
  property_count: 11
  slug: activepieces-user-invitation
- name: UserList
  property_count: 3
  slug: activepieces-user-list
- name: User
  property_count: 8
  slug: activepieces-user
- name: variable
  property_count: 9
  slug: activepieces-variable
json_structures:
- name: Activepieces Connection List Structure
  property_count: 3
  slug: activepieces-connection-list-structure
- name: Activepieces Connection Structure
  property_count: 8
  slug: activepieces-connection-structure
- name: Activepieces Create Flow Request Structure
  property_count: 5
  slug: activepieces-create-flow-request-structure
- name: Activepieces Create Folder Request Structure
  property_count: 2
  slug: activepieces-create-folder-request-structure
- name: Activepieces Create Project Request Structure
  property_count: 1
  slug: activepieces-create-project-request-structure
- name: Activepieces Create Template Request Structure
  property_count: 3
  slug: activepieces-create-template-request-structure
- name: Activepieces Flow List Structure
  property_count: 3
  slug: activepieces-flow-list-structure
- name: Activepieces Flow Run List Structure
  property_count: 3
  slug: activepieces-flow-run-list-structure
- name: Activepieces Flow Run Structure
  property_count: 9
  slug: activepieces-flow-run-structure
- name: Activepieces Flow Structure
  property_count: 9
  slug: activepieces-flow-structure
- name: Activepieces Folder List Structure
  property_count: 3
  slug: activepieces-folder-list-structure
- name: Activepieces Folder Structure
  property_count: 5
  slug: activepieces-folder-structure
- name: Activepieces Piece Structure
  property_count: 6
  slug: activepieces-piece-structure
- name: Activepieces Project List Structure
  property_count: 3
  slug: activepieces-project-list-structure
- name: Activepieces Project Structure
  property_count: 6
  slug: activepieces-project-structure
- name: Activepieces Queue Metrics Structure
  property_count: 1
  slug: activepieces-queue-metrics-structure
- name: Activepieces Template List Structure
  property_count: 3
  slug: activepieces-template-list-structure
- name: Activepieces Template Structure
  property_count: 5
  slug: activepieces-template-structure
- name: Activepieces Update Flow Request Structure
  property_count: 3
  slug: activepieces-update-flow-request-structure
- name: Activepieces Update Folder Request Structure
  property_count: 1
  slug: activepieces-update-folder-request-structure
- name: Activepieces Update Project Request Structure
  property_count: 2
  slug: activepieces-update-project-request-structure
- name: Activepieces Update User Request Structure
  property_count: 3
  slug: activepieces-update-user-request-structure
- name: Activepieces Upsert Connection Request Structure
  property_count: 5
  slug: activepieces-upsert-connection-request-structure
- name: Activepieces User List Structure
  property_count: 3
  slug: activepieces-user-list-structure
- name: Activepieces User Structure
  property_count: 8
  slug: activepieces-user-structure
jsonld:
- class_count: 25
  name: Activepieces Context
  property_count: 35
  slug: activepieces-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.activepieces.com over HTTP.
  name: Activepieces MCP Server
  slug: activepieces
modified: '2026-10-06'
name: Activepieces
nav: Providers
network: true
overview: 'Activepieces publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Flow Runs API, Flows API, Folders API, and 27 more. Tagged areas include Automation, No-Code, Open Source, Workflows, and AI Agents.


  The Activepieces catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Activepieces'' developer surface includes API reference, engineering blog, authentication, developer portal, documentation, getting-started guide, pricing, and 41 more developer resources.'
plans:
- name: Activepieces Plans Pricing
  plan_count: 6
  slug: activepieces-plans-pricing
- name: Activepieces Price Estimates
  plan_count: 0
  slug: activepieces-price-estimates
random_paper: 29
rate_limits:
- limit_count: 5
  name: Activepieces Rate Limits
  slug: activepieces-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Activepieces — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: activepieces-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Activepieces API Rules
  rule_count: 48
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 7
  slug: activepieces-rules
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Activepieces API Rules
  rule_count: 31
  severity_counts:
    error: 10
    hint: 0
    info: 5
    warn: 16
  slug: activepieces-spectral-rules
score:
  band: exemplar
  composite: 71.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 65.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.57
  coverage:
    artifact_dirs: 40
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 45.5
    contract_quality: 78.7
    developer_ergonomics: 54.1
    discoverability: 75.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 30
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/activepieces/activepieces-2026-06-20T164235.png
security:
- kind: authentication
  name: Activepieces Authentication
  slug: activepieces-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Activepieces Domain Security
  slug: activepieces-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Activepieces Trust Center
  slug: activepieces-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: activepieces-cancel-flow-run
  slug: activepieces-cancel-flow-run
  url: https://artifacts.apis.io/activepieces/skills/activepieces-cancel-flow-run.md
- name: activepieces-create-and-retrieve-table
  slug: activepieces-create-and-retrieve-table
  url: https://artifacts.apis.io/activepieces/skills/activepieces-create-and-retrieve-table.md
- name: activepieces-create-flow
  slug: activepieces-create-flow
  url: https://artifacts.apis.io/activepieces/skills/activepieces-create-flow.md
- name: activepieces-records-manage
  slug: activepieces-records-manage
  url: https://artifacts.apis.io/activepieces/skills/activepieces-records-manage.md
slug: activepieces
solutions:
- description: Free, open-source self-hosted deployment with unlimited flows and no task limits.
  name: Community Edition
- description: Cloud plan at $25/mo with 10 active flows, AI agents, and 500 AI credits.
  name: Plus
- description: Cloud plan at $150/mo with 50 active flows, team collaboration, and 1,000 AI credits.
  name: Business
- description: Custom pricing with unlimited flows, SSO, audit logs, and custom AI model support.
  name: Enterprise
tags:
- Automation
- No-Code
- Open Source
- Workflows
- AI Agents
- MCP
- Workflow Automation
use_cases:
- description: Automate lead capture, email sequences, and CRM updates from marketing platforms.
  name: Marketing Automation
- description: Sync contacts, deals, and activities between CRM, email, and communication tools.
  name: Sales Operations
- description: Keep data in sync across databases, spreadsheets, and SaaS applications.
  name: Data Synchronization
- description: Use Activepieces as an MCP server to give AI agents access to 400+ integrations.
  name: AI Agent Orchestration
- description: Automate user provisioning, notifications, and system integrations.
  name: IT Automation
- description: Automate order processing, inventory updates, and customer notifications.
  name: E-Commerce Operations
- description: Embed Activepieces as a white-label automation platform in SaaS products.
  name: Developer Integration Platform
website: https://www.activepieces.com/
---
