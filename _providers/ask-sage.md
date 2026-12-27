---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 208
  human_in_the_loop: 16
  name: Ask Sage Agentic Access
  operation_count: 316
  slug: ask-sage-agentic-access
  summary_line: 316 operations · 208 acting · 16 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Admin operations for organization management
  name: Ask Sage Admin API
  phrasing_intents:
  - id: postAdminTotalPurchasedTokensOrganization
    intent: Get total tokens purchased for the organization
    question: How many tokens has my organization purchased in total?
  - id: postAdminUsedTokensForOrganization
    intent: Get total tokens used by the organization
    question: How many tokens has my organization used so far?
  - id: postAdminGetDataset
    intent: Get a user's assigned datasets (admin)
    question: Which datasets are assigned to a particular user?
  - id: postAdminExportUsersCsv
    intent: Export organization users to CSV
    question: How do I export every user in my organization to a CSV file?
  - id: postAdminUpdateUserVerified
    intent: Verify a user's email address
    question: How do I mark a user's email as verified?
  - id: postAdminUpdateUserPaid
    intent: Set a user's paid status
    question: How do I change a user's paid status?
  - id: postAdminUpdateUserBanned
    intent: Ban or unban a user
    question: How do I ban a user account?
  - id: postAdminUpdateUserTokens
    intent: Set a user's inference token limit
    question: How do I give a user more inference tokens?
  phrasing_ops: 25
  slug: ask-sage-admin-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 0
  description: Agent builder workflow and agent management
  name: Ask Sage Agent Builder API
  phrasing_intents:
  - id: postCreateWorkflow
    intent: Create a workflow
    question: How do I create a new workflow for my agent builder?
  - id: getGetWorkflow
    intent: Get a workflow (GET)
    question: Can I fetch a workflow by ID with a GET request?
  - id: postGetWorkflow
    intent: Get a workflow (POST)
    question: Is there a POST version of the workflow fetch?
  - id: getListWorkflows
    intent: List workflows (GET)
    question: How do I list all my workflows with a GET request?
  - id: postListWorkflows
    intent: List my agent workflows
    question: Which workflows can my agent run?
  - id: deleteDeleteWorkflow
    intent: Soft delete a workflow (DELETE)
    question: Can I soft delete a workflow with a DELETE request?
  - id: postDeleteWorkflow
    intent: Soft delete a workflow (POST)
    question: Can I soft delete a workflow with a POST request?
  - id: postSaveWorkflowVersion
    intent: Save a workflow version
    question: How do I save a new version of a workflow's DSL?
  phrasing_ops: 26
  slug: ask-sage-agent-builder-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Token allocation and distribution policies
  name: Ask Sage Allocation API
  phrasing_intents:
  - id: postAdminAllocationPolicyGet
    intent: Get the allocation policy
    question: What strategy and auto-increase settings does our allocation policy use?
  - id: postAdminAllocationPolicyUpdate
    intent: Update the allocation policy
    question: How do I turn on automatic token increases for users?
  - id: postAdminTokenDistributionPreview
    intent: Preview a token distribution
    question: How would a usage-based distribution split tokens across our users?
  - id: postAdminTokenDistributionExecute
    intent: Run a token distribution
    question: How do I actually distribute tokens to users according to a strategy?
  - id: postAdminAllocationDashboard
    intent: Get the allocation dashboard
    question: What does the allocation dashboard show for each token type?
  - id: postAdminActivateAllocationPreset
    intent: Activate an allocation preset
    question: How do I turn on a named allocation preset?
  - id: postAdminDisableAllocationPreset
    intent: Disable an allocation preset
    question: How do I turn off a token allocation preset for a team?
  - id: postAdminReclamationPreview
    intent: Preview token reclamation
    question: Which users would lose tokens under our reclamation schedule?
  phrasing_ops: 20
  slug: ask-sage-allocation-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 0
  description: API key operations
  name: Ask Sage API Key Management API
  phrasing_intents:
  - id: postGetUserApiKeys
    intent: List my API keys
    question: Which API keys have I issued?
  - id: postUserApiKey
    intent: Create an API key
    question: How do I generate a new API key for my account?
  - id: deleteUserApiKey
    intent: Delete an API key
    question: How do I permanently delete an API key?
  - id: getGetApiKeyScopes
    intent: List API key scopes
    question: What scopes can an API key be given?
  - id: postRevokeToken
    intent: Revoke an access token
    question: How do I revoke a specific access token?
  - id: postRevokeUserApiKey
    intent: Revoke an API key
    question: How do I revoke an API key I issued?
  phrasing_ops: 6
  slug: ask-sage-api-key-management-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Audio processing (TTS/STT)
  name: Ask Sage Audio API
  phrasing_intents:
  - id: postGetTextToSpeech
    intent: Convert text to speech
    question: How do I turn a prompt into spoken audio?
  phrasing_ops: 1
  slug: ask-sage-audio-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: User authentication and authorization
  name: Ask Sage Authentication API
  phrasing_intents:
  - id: postGetTokenWithApiKey
    intent: Exchange an API key for a bearer token
    question: How do I get a bearer access token from my API key?
  phrasing_ops: 1
  slug: ask-sage-authentication-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Chat session operations
  name: Ask Sage Chat Management API
  phrasing_intents:
  - id: postGetChats
    intent: List my chat sessions
    question: What chat sessions have I saved?
  - id: postGetChatSession
    intent: Get a chat session
    question: How do I open one saved chat session?
  - id: postDeleteChatSession
    intent: Delete a chat session
    question: How do I permanently delete a chat session?
  - id: postAppendChat
    intent: Send a message to a chat session
    question: How do I add a message to an existing chat session?
  - id: postCopyChat
    intent: Copy a chat session to another user
    question: How do I share a saved chat session with a teammate?
  - id: postCreateChatSession
    intent: Start a new chat session
    question: How do I start a new chat session?
  - id: postUpdateChatSessionTitle
    intent: Rename a chat session
    question: How do I rename a saved chat session?
  - id: postUpdateChatSessionJson
    intent: Replace a chat session's messages
    question: How do I overwrite the messages in a chat session?
  phrasing_ops: 8
  slug: ask-sage-chat-management-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 1
  description: Text generation and completions
  name: Ask Sage Completions API
  phrasing_intents:
  - id: postQuery
    intent: Generate an AI completion from a prompt
    question: How do I get an AI answer to a question?
  - id: postQueryWithFile
    intent: Generate a completion with file attachments
    question: Can I upload files so the AI answers questions about them?
  - id: postFollowUpQuestions
    intent: Suggest follow-up questions (POST)
    question: Can I get follow-up questions for a specific prompt?
  - id: getFollowUpQuestions
    intent: Suggest follow-up questions (GET)
    question: What follow-up questions could I ask after a conversation?
  phrasing_ops: 4
  slug: ask-sage-completions-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 0
  description: System configuration endpoints
  name: Ask Sage Configuration API
  phrasing_intents:
  - id: getGetPersonas
    intent: List available AI personas
    question: Which AI personas can I use for completions?
  - id: postGetPersonas
    intent: List available AI personas (POST)
    question: Can I get the list of personas with a POST request?
  phrasing_ops: 2
  slug: ask-sage-configuration-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 0
  description: Dataset operations and permissions
  name: Ask Sage Dataset Management API
  phrasing_intents:
  - id: postAddDataset
    intent: Create a dataset
    question: How do I create a new dataset to store my data?
  - id: postAssignDataset
    intent: Share a dataset with a user
    question: How do I share a dataset with a colleague by email?
  - id: postDeassignDataset
    intent: Revoke a dataset from a user
    question: How do I stop a colleague from accessing a dataset?
  - id: postUpdatePermissionDataset
    intent: Change a user's dataset permissions
    question: How do I change someone's access level on a dataset?
  - id: postGetDatasetsWithPermissions
    intent: List my datasets with permissions (POST)
    question: Can I filter my datasets to only the ones I'm authorized to access?
  - id: getGetDatasetsWithPermissions
    intent: List my datasets with permissions (GET)
    question: Which datasets do I have access to, with their permissions?
  - id: postDeleteDataset
    intent: Delete a dataset
    question: How do I permanently delete a dataset?
  - id: postGetDatasetPermissions
    intent: Check my permissions on a dataset
    question: What access level do I hold on a particular dataset?
  phrasing_ops: 11
  slug: ask-sage-dataset-management-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 1
  description: Knowledge dataset management
  name: Ask Sage Datasets API
  phrasing_intents:
  - id: getGetDatasets
    intent: List available knowledge datasets
    question: Which knowledge datasets are available to search?
  - id: postGetDatasets
    intent: List available knowledge datasets (POST)
    question: Is there a POST form of the dataset list?
  - id: deleteDataset
    intent: Delete a knowledge dataset
    question: How do I delete a whole knowledge dataset?
  - id: postDeleteFilenameFromDataset
    intent: Remove a file from a dataset
    question: How do I delete a specific file from a dataset?
  - id: getDeleteFilenameFromDataset
    intent: Remove a file from a dataset (GET)
    question: Can I remove a single file from a dataset with a GET request?
  - id: postGetAllFilesIngested
    intent: List all ingested files
    question: Which files have been ingested into any dataset?
  - id: postCopyFilesDataset
    intent: Copy files into a dataset
    question: How do I copy files from one dataset into another?
  - id: postGetDatasetInfo
    intent: Get metadata for a dataset
    question: Is a given dataset tabular or not?
  phrasing_ops: 9
  slug: ask-sage-datasets-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Deep agent operations
  name: Ask Sage Deep Agent API
  phrasing_intents:
  - id: postGetDeepAgent
    intent: Get streaming updates from a deep agent
    question: How do I stream the latest updates from a deep agent?
  phrasing_ops: 1
  slug: ask-sage-deep-agent-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: The Execute Agent API from Ask Sage — 1 operation(s) for execute agent.
  name: Ask Sage Execute Agent API
  phrasing_intents:
  - id: execute_agent_ep
    intent: Run an agent on a prompt
    question: How do I ask an agent to answer a question?
  phrasing_ops: 1
  slug: ask-sage-execute-agent-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 1
  description: User feedback operations
  name: Ask Sage Feedback API
  phrasing_intents:
  - id: postVoteDown
    intent: Vote down a response
    question: How do I report a wrong or bad response?
  - id: getVoteDown
    intent: Mark a response as unhelpful or incorrect
    question: How do I tell Ask Sage a response is wrong?
  phrasing_ops: 2
  slug: ask-sage-feedback-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: File processing and analysis
  name: Ask Sage Files API
  phrasing_intents:
  - id: postFile
    intent: Process and extract text from a file
    question: How do I upload a PDF so Ask Sage can read its text?
  - id: postGetVideoItem
    intent: Download a generated video
    question: How do I download a video Ask Sage generated for me?
  phrasing_ops: 2
  slug: ask-sage-files-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 0
  description: The List Agents API from Ask Sage — 1 operation(s) for list agents.
  name: Ask Sage List Agents API
  phrasing_intents:
  - id: list_agents_ep
    intent: List agents available to me
    question: Which agents can I use with Ask Sage?
  - id: postListAgents
    intent: List agents with a POST request
    question: Can I list agents using a POST request?
  phrasing_ops: 2
  slug: ask-sage-list-agents-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 1
  description: Model Context Protocol server management
  name: Ask Sage MCP Servers API
  phrasing_intents:
  - id: postAddMcpServer
    intent: Add an MCP server
    question: How do I register a new MCP server with Ask Sage?
  - id: getAddMcpServer
    intent: Add an MCP server via GET
    question: Can I add an MCP server using the GET method?
  - id: putUpdateMcpServer
    intent: Update an MCP server
    question: How do I change the URL of an MCP server I already added?
  - id: getListMcpServers
    intent: List my MCP servers
    question: Which MCP servers have I configured?
  - id: postListMcpServers
    intent: List my MCP servers (POST)
    question: Is there a POST version of the MCP server list?
  - id: getListMcpWhitelistedServers
    intent: List whitelisted MCP servers
    question: Which MCP servers are whitelisted?
  - id: postListMcpWhitelistedServers
    intent: List whitelisted MCP servers (POST)
    question: Is there a POST call for the whitelisted MCP server list?
  - id: getListMcpTools
    intent: List MCP tools from configured servers
    question: What tools does each of my MCP servers expose?
  phrasing_ops: 11
  slug: ask-sage-mcp-servers-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Memo management within workbooks
  name: Ask Sage Memos API
  phrasing_intents:
  - id: putMemo
    intent: Add a memo to a workbook
    question: How do I add a written memo to a workbook?
  - id: deleteMemo
    intent: Delete a memo
    question: How do I delete a memo I no longer need?
  - id: postGetMemos
    intent: List memos in a workbook
    question: What memos are in a workbook?
  phrasing_ops: 3
  slug: ask-sage-memos-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 1
  description: AI model management
  name: Ask Sage Models API
  phrasing_intents:
  - id: getGetModels
    intent: List available AI models
    question: Which AI models are available to call?
  - id: postGetModels
    intent: List available AI models (POST)
    question: Is there a POST form of the model list endpoint?
  phrasing_ops: 2
  slug: ask-sage-models-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 0
  description: Plugin execution and management
  name: Ask Sage Plugins API
  phrasing_intents:
  - id: postExecutePlugin
    intent: Run a plugin with values
    question: How do I run a plugin with specific values?
  - id: postExecutePluginWithFile
    intent: Run a plugin that takes a file
    question: How do I run a plugin that needs a file as input?
  - id: getGetPlugins
    intent: List available plugins
    question: Which plugins are available to run?
  - id: postGetPlugins
    intent: List available plugins (POST)
    question: Is there a POST form of the plugin list?
  phrasing_ops: 4
  slug: ask-sage-plugins-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Source management within workbooks
  name: Ask Sage Sources API
  phrasing_intents:
  - id: putSource
    intent: Add a source to a workbook
    question: How do I add a file or URL as a source in a workbook?
  - id: deleteSource
    intent: Delete a source from a workbook
    question: How do I remove a source from a workbook?
  - id: postGetSources
    intent: List the sources in a workbook
    question: What sources are in a workbook?
  phrasing_ops: 3
  slug: ask-sage-sources-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 0
  description: Superadmin system operations
  name: Ask Sage Superadmin API
  phrasing_intents:
  - id: postSuperadminGetAllUsersWithTokens
    intent: List all users with token usage
    question: How much inference and training token usage do all my users have?
  - id: postSuperadminExportUsersCsv
    intent: Export all users to CSV
    question: Can I export every user in my organization to a CSV file?
  - id: postSuperadminGetUsers
    intent: List users
    question: What users are in my organization?
  - id: postSuperadminGetUserCount
    intent: Count users
    question: How many users do I have?
  - id: postSuperadminGetStats
    intent: Get system statistics
    question: What are the overall system statistics for my organization?
  - id: postSuperadminGetTokenStats
    intent: Get token usage statistics
    question: How much token usage has my organization had overall?
  - id: postSuperadminGetAllLogs
    intent: Get system logs
    question: Where can I see the system logs for a user?
  - id: postSuperadminUpdateUserVerified
    intent: Mark a user's email as verified
    question: How do I mark a user's email as verified?
  phrasing_ops: 94
  slug: ask-sage-superadmin-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: System utilities and health checks
  name: Ask Sage System API
  phrasing_intents:
  - id: getGetHeaders
    intent: View the request headers sent to Ask Sage
    question: Which headers did my request actually carry to Ask Sage?
  - id: postGetHeaders
    intent: View the request headers sent to Ask Sage
    question: Can I see the headers my POST request carried to Ask Sage?
  phrasing_ops: 2
  slug: ask-sage-system-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Tabular data ingestion and querying
  name: Ask Sage Tabular Data API
  phrasing_intents:
  - id: postTrainTabular
    intent: Ingest a CSV or Excel file into a dataset
    question: How do I load a CSV file into a tabular dataset?
  - id: postQueryTabular
    intent: Ask a natural language question about tabular data
    question: Can I ask a question about my tabular data in plain English?
  - id: postTabularSchema
    intent: Get the schema of a tabular dataset
    question: What columns and data types does a tabular dataset have?
  phrasing_ops: 3
  slug: ask-sage-tabular-data-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Token request and approval workflow
  name: Ask Sage Token Requests API
  phrasing_intents:
  - id: postRequestTokens
    intent: Request more inference or training tokens
    question: How do I ask for more tokens when my pool is running low?
  - id: postGetMyTokenRequests
    intent: List my token requests
    question: What token requests have I submitted and what's their status?
  - id: postAdminAutoApprovalRuleGet
    intent: Get the organization's auto-approval rule
    question: Is auto-approval of token requests turned on for my organization?
  - id: postAdminAutoApprovalRuleUpdate
    intent: Update the organization's auto-approval rule
    question: How do I raise the maximum auto-approval amount for token requests?
  phrasing_ops: 4
  slug: ask-sage-token-requests-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 3
  description: Model training and content ingestion
  name: Ask Sage Training API
  phrasing_intents:
  - id: postTrain
    intent: Add content to the knowledge base (POST)
    question: How do I add new content to the knowledge base with a POST request?
  - id: getTrain
    intent: Add content to the knowledge base (GET)
    question: How do I add new content to the knowledge base with a GET request?
  - id: postTrainWithFile
    intent: Train the model on file content
    question: How do I train Ask Sage on the content of a file?
  - id: getTrainWithFile
    intent: Train from file content (GET)
    question: How do I train the model using the text inside a file?
  - id: postTrainWithArray
    intent: Train the model from an array of data
    question: How do I train the model on a JSON array of content?
  - id: getTrainWithArray
    intent: Train from an array of data (GET)
    question: How do I train the model on an array of content with a GET request?
  phrasing_ops: 6
  slug: ask-sage-training-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 0
  description: Token usage tracking
  name: Ask Sage Usage API
  phrasing_intents:
  - id: getCountMonthlyTokens
    intent: Count tokens used this month
    question: How many tokens has my account used this month?
  - id: postCountMonthlyTokens
    intent: Count tokens used this month for an app
    question: How many tokens has a specific app used this month?
  - id: getCountMonthlyTeachTokens
    intent: Get monthly teaching token usage
    question: How many teaching/training tokens has my account used this month?
  - id: postCountMonthlyTeachTokens
    intent: Count monthly teaching token usage
    question: Can I submit a request body to count monthly teaching tokens?
  - id: postCountMonthlyTokensLeftWithOrg
    intent: Count remaining monthly tokens with org limits
    question: How many tokens are left this month, considering both my limit and my organization's?
  phrasing_ops: 5
  slug: ask-sage-usage-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: User data and logs
  name: Ask Sage User Information API
  phrasing_intents:
  - id: postGetUserLogs
    intent: Get the user's activity logs
    question: What has the current user done in their Ask Sage account recently?
  - id: postGetUserLogins
    intent: Get the user's login history
    question: When did the current user last sign in?
  phrasing_ops: 2
  slug: ask-sage-user-information-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: User profile and settings management
  name: Ask Sage User Management API
  phrasing_intents:
  - id: postRegister
    intent: Register a new user
    question: How do I sign up a new user with Ask Sage?
  - id: postUpdate
    intent: Update my profile and company details
    question: How do I change my first name, last name and company name at Ask Sage?
  - id: postVerifyEmail
    intent: Verify a user's email address
    question: How do I confirm a user's email address after they sign up?
  - id: postLostPass
    intent: Request a password reset
    question: How do I send a user a password reset link?
  - id: postUpdateMfa
    intent: Enable or update multi-factor authentication
    question: How do I turn on or change a user's MFA?
  - id: postLogout
    intent: Log out a user
    question: How do I log a user out of their session?
  phrasing_ops: 6
  slug: ask-sage-user-management-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 1
  description: Utility endpoints
  name: Ask Sage Utilities API
  phrasing_intents:
  - id: postTokenizer
    intent: Count tokens in text
    question: How many tokens does a prompt contain?
  - id: getTokenizer
    intent: Count tokens in text
    question: How many tokens does a piece of text take up?
  - id: postAnalyzeAllLinks
    intent: Analyze links in text
    question: What does Ask Sage know about the links in my input?
  - id: postCheckLinkStatus
    intent: Check a link's HTTP status
    question: Is a given URL reachable?
  - id: postGetAndUploadLabels
    intent: Label a chat message
    question: Can Ask Sage tag a chat message with labels?
  - id: getGetLearningVideos
    intent: List learning videos
    question: What learning videos are available?
  - id: postGetLearningVideos
    intent: List learning videos (POST)
    question: Can I fetch the learning videos with a POST request?
  phrasing_ops: 7
  slug: ask-sage-utilities-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 0
  description: Widget/bot management
  name: Ask Sage Widgets API
  phrasing_intents:
  - id: postAddWidget
    intent: Create a widget
    question: How do I create a widget that queries a specific LLM?
  - id: putUpdateWidget
    intent: Update a widget
    question: Can I change the model or persona a widget uses?
  - id: getListWidgets
    intent: List widgets (GET)
    question: Which widgets have I created?
  - id: postListWidgets
    intent: List widgets (POST)
    question: Is there a POST form of the widget list?
  - id: deleteDeleteWidget
    intent: Delete a widget
    question: How do I delete a widget I no longer need?
  - id: postLeaderboardModels
    intent: List models on the leaderboard
    question: Which models are on the leaderboard?
  - id: postLeaderboardModelsDetailsByModelId
    intent: Get leaderboard model details
    question: What are the details of a leaderboard model?
  - id: postLeaderboardVote
    intent: Vote on a leaderboard model
    question: How do I upvote or downvote a model on the leaderboard?
  phrasing_ops: 8
  slug: ask-sage-widgets-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Workbook management
  name: Ask Sage Workbooks API
  phrasing_intents:
  - id: putWorkbook
    intent: Create a workbook
    question: How do I create a new workbook with a title?
  - id: deleteWorkbook
    intent: Delete a workbook
    question: How do I delete a workbook I no longer need?
  - id: postWorkbookChats
    intent: Replace a workbook's chat history
    question: How do I overwrite the stored chat history on a workbook?
  - id: postWorkbookSummary
    intent: Set a workbook's overall summary
    question: How do I set an overall summary on a workbook?
  - id: postGetWorkbooks
    intent: List my workbooks
    question: Which workbooks do I have access to?
  - id: postAssignWorkbook
    intent: Share a workbook with a user
    question: How do I share a workbook with a colleague?
  - id: postDeassignWorkbook
    intent: Revoke a workbook share
    question: How do I stop sharing a workbook with someone?
  - id: postGetWorkbookAssignments
    intent: List who a workbook is shared with
    question: Who has been given access to a particular workbook?
  phrasing_ops: 8
  slug: ask-sage-workbooks-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Organization management
  name: Ask Sage Organization API
  phrasing_intents:
  - id: postAdminTotalPurchasedTokensOrganization
    intent: Get total purchased tokens by organization
    question: How many tokens has my organization already bought?
  - id: postAdminUsedTokensForOrganization
    intent: Get used tokens by organization
    question: How many tokens has my organization used?
  - id: postSuperadminDeassignOrganization
    intent: Remove a user from their organization
    question: How do I remove a user from their organization?
  - id: postSuperadminGetAllOrganizations
    intent: List all organizations
    question: Which organizations exist in the system?
  - id: postSuperadminAddOrganization
    intent: Add a new organization
    question: How do I create a new organization?
  - id: putSuperadminUpdateOrganizationByOrganizationId
    intent: Update an organization's details
    question: How do I change an organization's name or contact?
  - id: getSuperadminGetOrganizationByOrganizationId
    intent: Get an organization's details
    question: What are the details of one organization?
  - id: postSuperadminAssignUsersToOrganization
    intent: Assign users to an organization
    question: How do I add several users to an organization at once?
  phrasing_ops: 27
  slug: ask-sage-organization-api
artifact_total: 74
collections:
- collection_type: open
  name: Ask Sage Server Admin API
  slug: open-ask-sage-admin-api
- collection_type: open
  name: Ask Sage Server Admin Agent Builder API
  slug: open-ask-sage-agent-builder-api
- collection_type: open
  name: Ask Sage Server Admin Allocation API
  slug: open-ask-sage-allocation-api
- collection_type: open
  name: Ask Sage Server Admin API Key Management API
  slug: open-ask-sage-api-key-management-api
- collection_type: open
  name: Ask Sage Server Admin Audio API
  slug: open-ask-sage-audio-api
- collection_type: open
  name: Ask Sage Server Admin Authentication API
  slug: open-ask-sage-authentication-api
- collection_type: open
  name: Ask Sage Server Admin Chat Management API
  slug: open-ask-sage-chat-management-api
- collection_type: open
  name: Ask Sage Server Admin Completions API
  slug: open-ask-sage-completions-api
- collection_type: open
  name: Ask Sage Server Admin Configuration API
  slug: open-ask-sage-configuration-api
- collection_type: open
  name: Ask Sage Server Admin Dataset Management API
  slug: open-ask-sage-dataset-management-api
- collection_type: open
  name: Ask Sage Server Admin Datasets API
  slug: open-ask-sage-datasets-api
- collection_type: open
  name: Ask Sage Server Admin Deep Agent API
  slug: open-ask-sage-deep-agent-api
- collection_type: open
  name: Ask Sage Server Admin Execute Agent API
  slug: open-ask-sage-execute-agent-api
- collection_type: open
  name: Ask Sage Server Admin Feedback API
  slug: open-ask-sage-feedback-api
- collection_type: open
  name: Ask Sage Server Admin Files API
  slug: open-ask-sage-files-api
- collection_type: open
  name: Ask Sage Server Admin List Agents API
  slug: open-ask-sage-list-agents-api
- collection_type: open
  name: Ask Sage Server Admin MCP Servers API
  slug: open-ask-sage-mcp-servers-api
- collection_type: open
  name: Ask Sage Server Admin Memos API
  slug: open-ask-sage-memos-api
- collection_type: open
  name: Ask Sage Server Admin Models API
  slug: open-ask-sage-models-api
- collection_type: open
  name: Ask Sage Server Admin Plugins API
  slug: open-ask-sage-plugins-api
- collection_type: open
  name: Ask Sage Server Admin Sources API
  slug: open-ask-sage-sources-api
- collection_type: open
  name: Ask Sage Server Admin Superadmin API
  slug: open-ask-sage-superadmin-api
- collection_type: open
  name: Ask Sage Server Admin System API
  slug: open-ask-sage-system-api
- collection_type: open
  name: Ask Sage Server Admin Tabular Data API
  slug: open-ask-sage-tabular-data-api
- collection_type: open
  name: Ask Sage Server Admin Token Requests API
  slug: open-ask-sage-token-requests-api
- collection_type: open
  name: Ask Sage Server Admin Training API
  slug: open-ask-sage-training-api
- collection_type: open
  name: Ask Sage Server Admin Usage API
  slug: open-ask-sage-usage-api
- collection_type: open
  name: Ask Sage Server Admin User Information API
  slug: open-ask-sage-user-information-api
- collection_type: open
  name: Ask Sage Server Admin User Management API
  slug: open-ask-sage-user-management-api
- collection_type: open
  name: Ask Sage Server Admin Utilities API
  slug: open-ask-sage-utilities-api
- collection_type: open
  name: Ask Sage Server Admin Widgets API
  slug: open-ask-sage-widgets-api
- collection_type: open
  name: Ask Sage Server Admin Workbooks API
  slug: open-ask-sage-workbooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/ask-sage/plans/ask-sage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ask-sage-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ask-sage/capabilities/ask-sage-capability-edges.yml
  title: Ask Sage Business Capability Map
  type: CapabilityMap
  url: capabilities/ask-sage-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ask-sage/overlays/ask-sage-server-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ask-sage-server-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.asksage.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.asksage.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.asksage.ai/docs/v1/api-documentation/api-documentation.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.asksage.ai/docs/v1/api-documentation/api-endpoints.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.asksage.ai/docs/v1/asksage-platform/getting-started/getting-started.html
- group: operate
  title: ''
  type: Support
  url: https://docs.asksage.ai/docs/v1/support.html
- group: company
  title: ''
  type: Blog
  url: https://www.asksage.ai/company/newsroom/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ask-Sage
- group: commercial
  title: ''
  type: Pricing
  url: https://www.asksage.ai/how-to-buy/
- group: start
  title: ''
  type: SignUp
  url: https://chat.asksage.ai/
- group: start
  title: ''
  type: Login
  url: https://chat.asksage.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.asksage.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asksage.ai/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.asksage.ai/use-cases/compliance/
- group: build
  href: https://artifacts.apis.io/ask-sage/packages/ask-sage-packages.yml
  title: ''
  type: Packages
  url: packages/ask-sage-packages.yml
- group: build
  href: https://artifacts.apis.io/ask-sage/packages/ask-sage-packages.yml
  title: ''
  type: SDKs
  url: packages/ask-sage-packages.yml
- group: agent
  href: https://artifacts.apis.io/ask-sage/mcp/ask-sage-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ask-sage-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ask-sage/llms/ask-sage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ask-sage-llms.txt
- group: design
  href: https://artifacts.apis.io/ask-sage/conformance/ask-sage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ask-sage-conformance.yml
- group: design
  href: https://artifacts.apis.io/ask-sage/errors/ask-sage-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ask-sage-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ask-sage/lifecycle/ask-sage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ask-sage-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ask-sage/conventions/ask-sage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ask-sage-conventions.yml
- group: design
  href: https://artifacts.apis.io/ask-sage/components/ask-sage-components.yml
  title: ''
  type: Components
  url: components/ask-sage-components.yml
- group: design
  href: https://artifacts.apis.io/ask-sage/data-model/ask-sage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ask-sage-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ask-sage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/ask-sage/security/ask-sage-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ask-sage-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ask-sage/security/ask-sage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ask-sage-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ask-sage/agentic-access/ask-sage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ask-sage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ask-sage/authentication/ask-sage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ask-sage-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/ask-sage/terms/ask-sage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ask-sage-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ask-sage/privacy/ask-sage-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ask-sage-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ask-sage/eligibility/ask-sage-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ask-sage-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ask-sage/ai-preferences/ask-sage-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ask-sage-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ask-sage/data-license/ask-sage-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ask-sage-data-license.yml
created: '2026-07-17'
description: Ask Sage is a secure, government- and defense-grade generative AI platform that gives regulated organizations access to a broad catalog of commercial and open large language models behind a strict compliance boundary (FedRAMP High, DoD Impact Level 5/6, CMMC, NIST 800-53, GDPR). Beyond chat, it offers retrieval over private datasets, agents and an Agent Builder, plugins, a Deep Agent, and Model Context Protocol (MCP) integrations for Microsoft 365, GitHub, and Box. The platform is exposed through two REST APIs — a Server API for core AI operations (models, completions, agents, datasets, training) and a User API for authentication, API keys, and dataset management — plus OpenAI-, Anthropic-, and Gemini-style compatibility endpoints and an official Python client.
finops:
- has_sources: true
  method: derived
  name: Ask Sage Finops
  primary_unit: ''
  service_category: ''
  slug: ask-sage-finops
  template: true
image: https://www.asksage.ai/wp-content/uploads/2021/06/3_WHT.png
layout: provider
modified: '2026-07-18'
name: Ask Sage
nav: Providers
network: true
overview: 'Ask Sage publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Admin API, Agent Builder API, Allocation API, and 30 more. Tagged areas include Company, Artificial Intelligence, Generative AI, LLM, and Government.


  The Ask Sage catalog on APIs.io includes 1 Spectral governance ruleset.


  Ask Sage''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Ask Sage Plans Pricing
  plan_count: 0
  slug: ask-sage-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Ask Sage API Rules
  rule_count: 63
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 14
  slug: ask-sage-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 13.3
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.8
  coverage:
    artifact_dirs: 37
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 55.3
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 42.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 48.5
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ask-sage/ask-sage-2026-07-25T201421.png
security:
- kind: authentication
  name: Ask Sage Authentication
  slug: ask-sage-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ask Sage Domain Security
  slug: ask-sage-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Ask Sage Trust Center
  slug: ask-sage-trust-center
  summary_line: FedRAMP, GDPR
skill_count: 2
skills:
- name: Query a model with a private dataset (RAG)
  slug: ask-sage-query-with-dataset
  url: https://artifacts.apis.io/ask-sage/skills/ask-sage-query-with-dataset.md
- name: Run an Ask Sage agent
  slug: ask-sage-run-agent
  url: https://artifacts.apis.io/ask-sage/skills/ask-sage-run-agent.md
slug: ask-sage
tags:
- Company
- Artificial Intelligence
- Generative AI
- LLM
- Government
- Defense
- Compliance
- FedRAMP
website: https://www.asksage.ai/
---
