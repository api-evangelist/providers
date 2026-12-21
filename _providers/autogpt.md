---
access_model:
  confidence: high
  label: Paid subscription plus pay-as-you-go credits; free to self-host
  onboarding: unknown
  pricing: paid
  public: true
  source:
  - https://agpt.co/pricing
  - plans/autogpt-plans-pricing.yml
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-20'
api_count: 2
apis:
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The analytics API from AutoGPT — 2 operation(s) for analytics.
  name: AutoGPT Analytics API
  phrasing_intents:
  - id: postAnalyticsLogRawAnalytics
    intent: Log raw analytics data
    question: How do I send raw analytics data for a specific data index?
  - id: postAnalyticsLogRawMetric
    intent: Log a raw metric value
    question: How do I record a raw metric value with a name and a string?
  phrasing_ops: 2
  slug: autogpt-analytics-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The auth-email API from AutoGPT — 1 operation(s) for auth-email.
  name: AutoGPT Auth Email API
  phrasing_intents:
  - id: sendAuthTransactionalEmail
    intent: Send a transactional auth email
    question: How do I send a sign-in link to a user by email?
  phrasing_ops: 1
  slug: autogpt-auth-email-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The blocks API from AutoGPT — 2 operation(s) for blocks.
  name: AutoGPT Blocks API
  phrasing_intents:
  - id: getV1ListAvailableBlocks
    intent: List the available blocks
    question: Which blocks are available to use in the agent server?
  - id: postV1ExecuteGraphBlock
    intent: Execute a graph block (v1)
    question: How do I run a graph block through the v1 endpoint?
  - id: get_graph_blocks_v1_blocks_get
    intent: List the graph blocks
    question: What graph blocks exist in the v1 API?
  - id: execute_graph_block_v1_blocks__block_id__execute_post
    intent: Execute a graph block (v1 path)
    question: How do I execute a graph block using the v1 path?
  phrasing_ops: 4
  slug: autogpt-blocks-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The briefings API from AutoGPT — 1 operation(s) for briefings.
  name: AutoGPT Briefings API
  phrasing_intents:
  - id: getBriefingsGetLatestBriefing
    intent: Get today's or yesterday's briefing
    question: What briefing is waiting for me right now?
  phrasing_ops: 1
  slug: autogpt-briefings-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The Copilot Webhooks API from AutoGPT — 6 operation(s) for copilot webhooks.
  name: AutoGPT Copilot Webhooks API
  phrasing_intents:
  - id: _handle_command_request
    intent: Handle a Slack command
    question: How does the Copilot webhook respond to a Slack command?
  - id: _handle_event_request
    intent: Handle a Slack event
    question: How does the Copilot webhook react to a Slack event?
  - id: _handle_install
    intent: Complete the Slack app installation
    question: How do I finish installing the Copilot app in Slack?
  - id: _callback
    intent: Complete the Slack OAuth flow
    question: How does the Copilot webhook finish the Slack OAuth callback?
  - id: _handle_messages_request
    intent: Handle a Teams message
    question: How does the Copilot webhook handle messages from Microsoft Teams?
  - id: _handle_update_request
    intent: Handle Telegram updates
    question: How does the Copilot webhook process Telegram updates?
  phrasing_ops: 6
  slug: autogpt-copilot-webhooks-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The graphs API from AutoGPT — 3 operation(s) for graphs.
  name: AutoGPT Graphs API
  phrasing_intents:
  - id: deleteV1DisableExecutionSharing
    intent: Stop sharing a graph execution
    question: How do I revoke sharing on a graph execution?
  - id: postV1EnableExecutionSharing
    intent: Share a graph execution
    question: How do I share a graph execution with someone?
  - id: getV1ListAllExecutions
    intent: List all graph executions
    question: Which graph executions has my agent run across all graphs?
  - id: getV1UserCostSummary
    intent: Summarize my graph execution costs
    question: How much have my graph executions cost me this month?
  - id: deleteV1DeleteGraphExecution
    intent: Delete a graph execution
    question: How do I delete one execution of a graph?
  - id: getV1ListUserGraphs
    intent: List my agent graphs
    question: What agent graphs have I created?
  - id: postV1CreateNewGraph
    intent: Create an agent graph through the legacy endpoint
    question: Can I create a new agent graph using the older /api/graphs path?
  - id: deleteV1DeleteGraphPermanently
    intent: Permanently delete an agent graph
    question: How do I permanently delete an agent graph?
  phrasing_ops: 22
  slug: autogpt-graphs-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The health API from AutoGPT — 1 operation(s) for health.
  name: AutoGPT Health API
  phrasing_intents:
  - id: getHealthHealth
    intent: Check the agent server health
    question: Is the AutoGPT agent server up and responding?
  phrasing_ops: 1
  slug: autogpt-health-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The home API from AutoGPT — 1 operation(s) for home.
  name: AutoGPT Home API
  phrasing_intents:
  - id: get_home_dashboard
    intent: Open the home dashboard
    question: Where do I see the home dashboard for my agents?
  phrasing_ops: 1
  slug: autogpt-home-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The integrations API from AutoGPT — 6 operation(s) for integrations.
  name: AutoGPT Integrations API
  phrasing_intents:
  - id: getV1GetAyrshareSsoUrl
    intent: Generate a link to connect social accounts
    question: How do I let a user link their social media accounts through Ayrshare?
  - id: getV1CodexAccount
    intent: Get a Codex account
    question: What account does a Codex credential belong to?
  - id: getV1CodexRateLimits
    intent: Get Codex rate limits
    question: What are the rate limits for a Codex credential?
  - id: getV1ListCredentials
    intent: List all integration credentials
    question: Which API keys are stored for my integrations?
  - id: getV1ListProviders
    intent: List all integration providers
    question: Which integration providers are available?
  - id: getV1GetProviderConstants
    intent: Get provider names as constants
    question: Can I get the provider names as constants for code generation?
  - id: getV1GetProviderEnumExample
    intent: Get an example of the provider enum
    question: Can I see an example of the CompleteProviderNames enum?
  - id: getV1GetProviderNames
    intent: Get provider names in a structured format
    question: Can I get all provider names in a structured list?
  phrasing_ops: 27
  slug: autogpt-integrations-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The meta API from AutoGPT — 1 operation(s) for meta.
  name: AutoGPT Meta API
  phrasing_intents:
  - id: get_user_info_v1_me_get
    intent: Get my own user info
    question: How do I see my own user profile details?
  phrasing_ops: 1
  slug: autogpt-meta-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The monitoring API from AutoGPT — 1 operation(s) for monitoring.
  name: AutoGPT Monitoring API
  phrasing_intents:
  - id: metrics_metrics_get
    intent: Get Prometheus metrics
    question: How do I expose Prometheus metrics for my AutoGPT agent?
  phrasing_ops: 1
  slug: autogpt-monitoring-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The platform-linking API from AutoGPT — 8 operation(s) for platform-linking.
  name: AutoGPT Platform Linking API
  phrasing_intents:
  - id: getPlatform-linkingListAllPlatformServersLinkedToTheAuthenticatedUser
    intent: List linked platform servers
    question: Which platform servers are linked to my account?
  - id: deletePlatform-linkingUnlinkAPlatformServer
    intent: Unlink a platform server
    question: How do I unlink a platform server?
  - id: list_bot_platforms
    intent: List bot platforms and my links
    question: Which bot platforms are enabled on this deployment?
  - id: postPlatform-linkingConfirmAServerLinkToken(userMustBeAuthenticated)
    intent: Confirm a server link token
    question: How do I confirm a server link token to connect the agent server?
  - id: getPlatform-linkingGetDisplayInfoForALinkToken
    intent: Get info for a link token
    question: What does a link token display before I confirm it?
  - id: getPlatform-linkingListAllDmLinksForTheAuthenticatedUser
    intent: List my DM links
    question: Which DM links have I created?
  - id: deletePlatform-linkingUnlinkADm/UserLink
    intent: Unlink a DM link
    question: How do I unlink a DM link?
  - id: postPlatform-linkingConfirmAUserLinkToken(userMustBeAuthenticated)
    intent: Confirm a user link token
    question: How can I confirm a user link token after receiving it?
  phrasing_ops: 8
  slug: autogpt-platform-linking-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The push API from AutoGPT — 3 operation(s) for push.
  name: AutoGPT Push API
  phrasing_intents:
  - id: postPushRegisterAPushSubscriptionForTheCurrentUser
    intent: Register a push subscription for the current user
    question: How do I register a push subscription for the current user?
  - id: postPushRemoveAPushSubscription
    intent: Remove a push subscription
    question: How do I remove a push subscription?
  - id: getPushGetVapidPublicKeyForPushSubscription
    intent: Get the VAPID public key for push
    question: Where do I get the VAPID public key for push subscriptions?
  phrasing_ops: 3
  slug: autogpt-push-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The search API from AutoGPT — 1 operation(s) for search.
  name: AutoGPT Search API
  phrasing_intents:
  - id: getSearchGlobalSearch
    intent: Search agents, files and chats globally
    question: How do I search all agents, files and chats in one query?
  phrasing_ops: 1
  slug: autogpt-search-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The store API from AutoGPT — 4 operation(s) for store.
  name: AutoGPT Store API
  phrasing_intents:
  - id: getV2BuilderSearch
    intent: Search the agent marketplace
    question: How do I find an agent, block or integration in the marketplace?
  - id: getV2ListStoreAgents
    intent: List marketplace agents
    question: Which agents are featured in the marketplace?
  - id: getV2GetSpecificAgent
    intent: Get a marketplace agent's details
    question: What does a particular marketplace agent do and how do I read its changelog?
  - id: postV2CreateAgentReview
    intent: Review a marketplace agent
    question: How do I rate a marketplace agent and leave a comment?
  - id: getV2ListStoreCreators
    intent: List marketplace creators
    question: Who are the featured creators in the marketplace?
  - id: getV2GetCreatorDetails
    intent: Get a marketplace creator's profile
    question: What does a particular marketplace creator publish?
  - id: getV2GetAgentByVersion
    intent: Get a marketplace agent version
    question: How do I fetch the details of one version of a marketplace agent listing?
  - id: getV2GetAgentGraph
    intent: Get a marketplace agent's graph
    question: How do I see the outline of an agent's graph?
  phrasing_ops: 24
  slug: autogpt-store-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The tools API from AutoGPT — 2 operation(s) for tools.
  name: AutoGPT Tools API
  phrasing_intents:
  - id: find_agent_v1_tools_find_agent_post
    intent: Search the marketplace for agents
    question: Which agents can help me with a particular task?
  - id: run_agent_v1_tools_run_agent_post
    intent: Run or schedule a marketplace agent
    question: How do I run an agent from the marketplace?
  phrasing_ops: 2
  slug: autogpt-tools-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The user API from AutoGPT — 1 operation(s) for user.
  name: AutoGPT User API
  phrasing_intents:
  - id: get_user_info_v1_me_get
    intent: Get my user profile
    question: What user info does the v1 me endpoint return?
  phrasing_ops: 1
  slug: autogpt-user-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The workspace API from AutoGPT — 9 operation(s) for workspace.
  name: AutoGPT Workspace API
  phrasing_intents:
  - id: listWorkspaceFiles
    intent: List files in the workspace
    question: Which files are in my workspace?
  - id: uploadWorkspaceFile
    intent: Upload a file to the workspace
    question: How do I upload a file so an agent can see it?
  - id: deleteWorkspaceFile
    intent: Delete a workspace file
    question: How do I delete a file from the workspace?
  - id: getWorkspaceDownloadFileById
    intent: Download a workspace file
    question: How do I download a file from the workspace?
  - id: getWorkspaceFilePreview
    intent: Preview a workspace file
    question: Can I get a thumbnail preview of a file?
  - id: listWorkspaceFolders
    intent: List workspace folders
    question: What folders exist in my workspace?
  - id: createWorkspaceFolder
    intent: Create a workspace folder
    question: How do I create a folder in the workspace?
  - id: bulkMoveWorkspaceFiles
    intent: Move several workspace files to a folder
    question: How do I move many files into one folder?
  phrasing_ops: 11
  slug: autogpt-workspace-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The oauth API from AutoGPT — 9 operation(s) for oauth.
  name: AutoGPT OAUTH API
  phrasing_intents:
  - id: getOauthGetOauthAppInfo
    intent: Get public info about an OAuth app
    question: What name and scopes does an OAuth app advertise on its consent screen?
  - id: getOauthListMyOauthApps
    intent: List my OAuth applications
    question: Which OAuth apps have I registered?
  - id: patchOauthUpdateAppLogo
    intent: Set an app's logo URL
    question: How do I change the logo shown on an OAuth app's consent screen?
  - id: postOauthUploadAppLogo
    intent: Upload an app logo image
    question: How do I upload a square logo image for an OAuth app?
  - id: patchOauthUpdateAppStatus
    intent: Enable or disable an OAuth app
    question: How do I disable an OAuth app so no new authorizations work?
  - id: postOauthAuthorize
    intent: Authorize an OAuth app
    question: How do I get an authorization code for an OAuth app?
  - id: postOauthIntrospect
    intent: Check whether a token is valid
    question: Is this access token still valid, and which scopes does it carry?
  - id: postOauthRevoke
    intent: Revoke an access or refresh token
    question: How do I invalidate an access token so it can't be used anymore?
  phrasing_ops: 9
  slug: autogpt-oauth-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The admin API from AutoGPT — 64 operation(s) for admin.
  name: AutoGPT Admin API
  phrasing_intents:
  - id: getV2ExportBlockCostEstimates
    intent: Estimate credits per block execution
    question: How much would each block cost to run over a date range?
  - id: getV2CommandUsageBreakdown
    intent: Break down command usage over time
    question: Which commands did bots use most over the last days?
  - id: getV2BotServerRoster
    intent: List bot servers on a platform
    question: Which bot servers are online for a given platform?
  - id: getV2BotServer-countTimeseries(shardingCurve)
    intent: Plot bot server count over time
    question: How has the number of bot servers changed over time?
  - id: getV2BotUsageSummary
    intent: Summarize bot usage over time
    question: How much have bots been used over the last days?
  - id: getV2BotMessageTimeseries
    intent: Show bot message volume over time
    question: How many bot messages were sent each day?
  - id: getV2TopServersByActivity
    intent: Rank the most active bot servers
    question: Which bot servers have been most active recently?
  - id: getV2GetAgentDiagnostics
    intent: Get agent execution diagnostics
    question: Are any agents currently running or queued?
  phrasing_ops: 65
  slug: autogpt-admin-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The api-keys API from AutoGPT — 4 operation(s) for api-keys.
  name: AutoGPT API Keys API
  phrasing_intents:
  - id: getV1ListUserApiKeys
    intent: List my API keys
    question: Which API keys have I created?
  - id: postV1CreateNewApiKey
    intent: Create an API key
    question: How do I generate a new API key for my agents?
  - id: deleteV1RevokeApiKey
    intent: Revoke an API key
    question: How do I permanently disable an API key?
  - id: getV1GetSpecificApiKey
    intent: Get an API key
    question: Can I look up one API key by its ID?
  - id: putV1UpdateKeyPermissions
    intent: Change an API key's permissions
    question: Can I change what an existing API key is allowed to do?
  - id: postV1SuspendApiKey
    intent: Suspend an API key
    question: Can I temporarily pause an API key without revoking it?
  phrasing_ops: 6
  slug: autogpt-api-keys-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The auth API from AutoGPT — 5 operation(s) for auth.
  name: AutoGPT Auth API
  phrasing_intents:
  - id: postV1GetOrCreateUser
    intent: Get or create a user account
    question: How do I get or create a user account for the AutoGPT agent server?
  - id: postV1UpdateUserEmail
    intent: Update a user's email address
    question: How do I change the email on a user account?
  - id: getV1GetNotificationPreferences
    intent: Get a user's notification preferences
    question: What notification preferences does a user have?
  - id: postV1UpdateNotificationPreferences
    intent: Update a user's notification preferences
    question: How do I change how often I get email briefings?
  - id: postV1ApplyAVolume-knobChoiceFromABriefingFooterLink
    intent: Apply a briefing volume choice from a link
    question: How do I change my briefing volume using a link from the email footer?
  - id: getV1GetUserTimezone
    intent: Get a user's timezone
    question: What timezone is a user's account set to?
  - id: postV1UpdateUserTimezone
    intent: Update a user's timezone
    question: How do I change the timezone on my account?
  phrasing_ops: 7
  slug: autogpt-auth-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The Builder API from AutoGPT — 6 operation(s) for builder.
  name: AutoGPT Builder API
  phrasing_intents:
  - id: getV2GetBuilderBlocks
    intent: List blocks by category, type or provider
    question: Which blocks are available for a given category or type?
  - id: getV2GetSpecificBlocks
    intent: Get several blocks by ID
    question: How do I fetch a batch of blocks when I know their IDs?
  - id: getV2GetBuilderBlockCategories
    intent: List block categories with block counts
    question: How many blocks does each block category contain?
  - id: getV2GetBuilderItemCounts
    intent: Get counts for each blocks menu category
    question: How many items are in each category of the blocks menu?
  - id: getV2GetBuilderIntegrationProviders
    intent: List integration providers with block counts
    question: Which integration providers are available and how many blocks does each have?
  - id: getV2GetBuilderSuggestions
    intent: Get suggestions for the blocks menu
    question: What suggestions does the blocks menu show?
  phrasing_ops: 6
  slug: autogpt-builder-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The chat API from AutoGPT — 20 operation(s) for chat.
  name: AutoGPT Chat API
  phrasing_intents:
  - id: getV2GetTtlConfig
    intent: Get the chat stream Time-To-Live
    question: How long can a client reconnect to an active chat stream?
  - id: getV2HealthCheck
    intent: Check the chat service health
    question: Is the chat service up and running?
  - id: getV2[dummy]ToolResponseTypeExportForCodegen
    intent: Export tool response types for codegen
    question: Can I get the tool response models for frontend codegen?
  - id: getV2ListSessions
    intent: List my chat sessions
    question: What chat sessions do I have?
  - id: postV2CreateSession
    intent: Start a new chat session
    question: How do I start a fresh chat session?
  - id: deleteV2DeleteSession
    intent: Delete a chat session
    question: How do I permanently delete a chat session?
  - id: getV2GetSession
    intent: Get a chat session's messages
    question: What messages are in a chat session?
  - id: patchV2SessionAssignUser
    intent: Claim an anonymous chat session
    question: How do I claim an anonymous session as my own?
  phrasing_ops: 26
  slug: autogpt-chat-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The credits API from AutoGPT — 9 operation(s) for credits.
  name: AutoGPT Credits API
  phrasing_intents:
  - id: getV1GetUserCredits
    intent: Check my remaining credits
    question: How many credits do I have left on my account?
  - id: patchV1FulfillCheckoutSession
    intent: Fulfill a pending credit checkout
    question: How do I complete a credit checkout session that is still pending?
  - id: postV1RequestCreditTopUp
    intent: Request a credit top-up
    question: How do I buy more credits for my account?
  - id: getV1GetAutoTopUp
    intent: Check auto top-up settings
    question: Is auto top-up turned on for my account?
  - id: postV1ConfigureAutoTopUp
    intent: Set up auto top-up
    question: How do I automatically refill my credits when they drop below a certain amount?
  - id: getV1ListStripeInvoices
    intent: List my Stripe credit invoices
    question: Where can I see the invoices for my credit purchases?
  - id: getV1ManagePaymentMethods
    intent: Manage payment methods for credits
    question: Which payment methods are on file for my credit account?
  - id: getV1GetRefundRequests
    intent: Check refund requests for credits
    question: Have I submitted any refund requests for my credit transactions?
  phrasing_ops: 13
  slug: autogpt-credits-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The email API from AutoGPT — 2 operation(s) for email.
  name: AutoGPT Email API
  phrasing_intents:
  - id: postV1HandlePostmarkEmailWebhooks
    intent: Receive Postmark email webhooks
    question: How does the agent server receive delivery receipts from Postmark?
  - id: postV1OneClickEmailUnsubscribe
    intent: Unsubscribe from an email with a token
    question: How do I unsubscribe from an email using the one-click token?
  phrasing_ops: 2
  slug: autogpt-email-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The executions API from AutoGPT — 3 operation(s) for executions.
  name: AutoGPT Executions API
  phrasing_intents:
  - id: postV2ProcessReviewAction
    intent: Approve or reject pending reviews
    question: How do I approve or reject a batch of reviews in an execution?
  - id: getV2GetPendingReviewsForExecution
    intent: List pending reviews for an execution
    question: Which reviews are still waiting on an execution?
  - id: getV2GetPendingReviews
    intent: List my pending reviews
    question: What review decisions am I still waiting on?
  phrasing_ops: 3
  slug: autogpt-executions-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The experts API from AutoGPT — 12 operation(s) for experts.
  name: AutoGPT Experts API
  phrasing_intents:
  - id: list_experts
    intent: List hired experts
    question: Which experts have I hired?
  - id: hire_expert
    intent: Hire an expert from a template
    question: How do I hire an expert from a template?
  - id: list_expert_identities
    intent: List expert identities for chat
    question: What identities are available for chat?
  - id: list_expert_pods
    intent: List expert pods
    question: Which expert pods exist?
  - id: create_expert_pod
    intent: Create an expert pod
    question: How do I group experts into a pod?
  - id: create_raised_expert
    intent: Raise a new expert
    question: How do I raise a new expert with a role and avatar?
  - id: list_expert_templates
    intent: List expert templates
    question: What expert templates are available?
  - id: archive_expert
    intent: Archive an expert
    question: How do I archive an expert?
  phrasing_ops: 15
  slug: autogpt-experts-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The files API from AutoGPT — 1 operation(s) for files.
  name: AutoGPT Files API
  phrasing_intents:
  - id: postV1UploadFileToCloudStorage
    intent: Upload a file to cloud storage
    question: How do I upload a file so an agent can read it?
  phrasing_ops: 1
  slug: autogpt-files-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The invitations API from AutoGPT — 3 operation(s) for invitations.
  name: AutoGPT Invitations API
  phrasing_intents:
  - id: getV2ListPendingInvitationsForCurrentUser
    intent: List my pending invitations
    question: Which team invitations are waiting for me to accept?
  - id: postV2AcceptInvitation
    intent: Accept an invitation
    question: How do I accept an invitation to join a team?
  - id: postV2DeclineInvitation
    intent: Decline an invitation
    question: Can I turn down an invitation without joining?
  phrasing_ops: 3
  slug: autogpt-invitations-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The library API from AutoGPT — 12 operation(s) for library.
  name: AutoGPT Library API
  phrasing_intents:
  - id: getV2ListLibraryAgents
    intent: List agents in the library
    question: Which agents have I saved in my library?
  - id: postV2AddMarketplaceAgent
    intent: Install a marketplace agent to my library
    question: How do I install an agent from the marketplace into my agent library?
  - id: getV2GetLibraryAgentByGraphId
    intent: Get a library agent by graph ID
    question: How do I look up a library agent using its graph ID?
  - id: getV2ListFavoriteLibraryAgents
    intent: List favorite library agents
    question: Which agents have I marked as favorites?
  - id: getV2GetAgentByStoreId
    intent: Get a library agent by its marketplace ID
    question: How do I retrieve the library agent that came from a marketplace listing version?
  - id: deleteV2DeleteLibraryAgent
    intent: Delete a library agent
    question: How do I remove an agent from my library?
  - id: getV2GetLibraryAgent
    intent: Get one agent from my library
    question: How do I view one of the agents I've added to my library?
  - id: patchV2UpdateLibraryAgent
    intent: Update a library agent
    question: How do I rename a library agent or change its settings?
  phrasing_ops: 18
  slug: autogpt-library-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The mcp API from AutoGPT — 4 operation(s) for mcp.
  name: AutoGPT MCP API
  phrasing_intents:
  - id: postV2DiscoverAvailableToolsOnAnMcpServer
    intent: List tools on an MCP server
    question: Which tools does my MCP server expose?
  - id: postV2ExchangeOauthCodeForMcpTokens
    intent: Exchange an OAuth code for MCP tokens
    question: How do I turn an OAuth code into MCP tokens?
  - id: postV2InitiateOauthLoginForAnMcpServer
    intent: Start an OAuth login for an MCP server
    question: How do I open an OAuth popup to log in to an MCP server?
  - id: postV2StoreABearerTokenForAnMcpServer
    intent: Store a bearer token for an MCP server
    question: How do I save an MCP API key manually?
  phrasing_ops: 4
  slug: autogpt-mcp-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The memory API from AutoGPT — 8 operation(s) for memory.
  name: AutoGPT Memory API
  phrasing_intents:
  - id: erase_my_memory
    intent: Erase my entire account memory
    question: How do I wipe all of my account's memory?
  - id: erase_my_expert_memory
    intent: Erase one expert's isolated memory
    question: Can I wipe the isolated memory of one expert?
  - id: list_my_expert_memory_facts
    intent: List an expert's isolated facts
    question: What facts does one of my experts remember?
  - id: forget_my_expert_memory_fact
    intent: Forget one fact from an expert
    question: Can I remove a single fact from an expert's isolated memory?
  - id: get_my_expert_memory_overview
    intent: Get an expert's memory counts
    question: How many facts does one of my experts remember?
  - id: list_my_memory_facts
    intent: List my account's live facts
    question: What facts does my account remember?
  - id: forget_my_memory_fact
    intent: Forget one fact from my account
    question: Can I delete a single fact from my account memory?
  - id: get_my_memory_overview
    intent: Get my account memory counts
    question: How many facts does my account remember?
  phrasing_ops: 8
  slug: autogpt-memory-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The onboarding API from AutoGPT — 14 operation(s) for onboarding.
  name: AutoGPT Onboarding API
  phrasing_intents:
  - id: getV1OnboardingState
    intent: Check onboarding progress
    question: Where am I in the onboarding flow?
  - id: patchV1UpdateOnboardingState
    intent: Update an onboarding agent's state
    question: Has the agent onboarding wizard been shown to the user?
  - id: getV1RecommendedOnboardingAgents
    intent: List recommended onboarding agents
    question: Which agents are recommended to help me get started?
  - id: discard_brain_dump
    intent: Discard a half-uploaded brain dump
    question: How do I clear a brain dump I'm re-recording?
  - id: finalize_brain_dump
    intent: Finalize a brain dump take
    question: How do I assemble, scan and store a brain dump take?
  - id: get_brain_dump_intro
    intent: Get the brain dump greeting intro
    question: What greeting does the copilot home show during onboarding?
  - id: complete_brain_dump_greeting
    intent: Mark the brain dump greeting as done
    question: How do I mark the brain dump greeting as done?
  - id: upload_brain_dump_part
    intent: Upload a brain dump part
    question: How do I upload one part of a brain dump recording?
  phrasing_ops: 15
  slug: autogpt-onboarding-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The orgs API from AutoGPT — 15 operation(s) for orgs.
  name: AutoGPT Orgs API
  phrasing_intents:
  - id: getV2ListUserOrganizations
    intent: List my organizations
    question: Which organizations do I belong to?
  - id: postV2CreateOrganization
    intent: Create an organization
    question: How do I create a new organization for my team?
  - id: deleteV2DeleteOrganization
    intent: Delete an organization
    question: How do I delete an organization?
  - id: getV2GetOrganizationDetails
    intent: Get an organization's details
    question: What are the details of one organization?
  - id: patchV2UpdateOrganization
    intent: Update an organization
    question: Can I rename my organization or change its description?
  - id: getV2ListOrganizationAliases
    intent: List an organization's aliases
    question: What subdomain aliases does my organization have?
  - id: postV2CreateOrganizationAlias
    intent: Add an organization alias
    question: How do I add a subdomain alias to my organization?
  - id: postV2ConvertPersonalOrgToTeamOrg
    intent: Convert a personal org to a team org
    question: How do I turn my personal organization into a team organization?
  phrasing_ops: 27
  slug: autogpt-orgs-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The otto API from AutoGPT — 1 operation(s) for otto.
  name: AutoGPT Otto API
  phrasing_intents:
  - id: postV2ProxyOttoChatRequest
    intent: Ask Otto a question
    question: How do I send a question to Otto and get a reply?
  phrasing_ops: 1
  slug: autogpt-otto-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The presets API from AutoGPT — 4 operation(s) for presets.
  name: AutoGPT Presets API
  phrasing_intents:
  - id: getV2ListPresets
    intent: List my saved presets
    question: Which presets have I saved for my agent graphs?
  - id: postV2CreateANewPreset
    intent: Create a new preset
    question: How do I save a new preset for an agent graph?
  - id: postV2SetupTrigger
    intent: Set up a webhook-triggered preset
    question: How do I make a preset run automatically when a webhook fires?
  - id: deleteV2DeleteAPreset
    intent: Delete a preset
    question: How do I remove a preset I no longer use?
  - id: getV2GetASpecificPreset
    intent: Get a preset's details
    question: What inputs and credentials does a specific preset use?
  - id: patchV2UpdateAnExistingPreset
    intent: Update a preset
    question: Can I rename an existing preset or change its inputs?
  - id: postV2ExecuteAPreset
    intent: Run a preset
    question: How do I execute a preset with my own inputs?
  phrasing_ops: 7
  slug: autogpt-presets-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The Public API from AutoGPT — 1 operation(s) for public.
  name: AutoGPT Public API
  phrasing_intents:
  - id: getV1GetSharedExecution
    intent: Get a shared graph execution
    question: Can I fetch a shared graph execution by its share token?
  phrasing_ops: 1
  slug: autogpt-public-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The schedules API from AutoGPT — 4 operation(s) for schedules.
  name: AutoGPT Schedules API
  phrasing_intents:
  - id: getV1ListExecutionSchedulesForAGraph
    intent: List a graph's execution schedules
    question: Which cron schedules are set up to run a particular graph?
  - id: postV1CreateExecutionSchedule
    intent: Schedule a graph to run on a cron
    question: How do I run a graph automatically on a recurring cron schedule?
  - id: getV1ListExecutionSchedulesForAUser
    intent: List all execution schedules
    question: What execution schedules have I set up across all my graphs?
  - id: listCopilotFollowupSchedules
    intent: List copilot follow-up schedules
    question: Which follow-up schedules are set up for my copilot?
  - id: deleteV1DeleteExecutionSchedule
    intent: Delete an execution schedule
    question: How do I stop a cron schedule from running?
  phrasing_ops: 5
  slug: autogpt-schedules-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The skills API from AutoGPT — 2 operation(s) for skills.
  name: AutoGPT Skills API
  phrasing_intents:
  - id: listCopilotSkills
    intent: List my copilot skills
    question: Which copilot skills have I saved?
  - id: uploadCopilotSkill
    intent: Upload a copilot skill from an SKILL.md file
    question: How do I add a skill to the copilot library from an SKILL.md file?
  - id: deleteCopilotSkill
    intent: Delete a copilot skill
    question: How do I remove a skill I saved for the copilot?
  - id: readCopilotSkill
    intent: Read a copilot skill's full SKILL.md
    question: What triggers and body does a saved copilot skill have?
  phrasing_ops: 4
  slug: autogpt-skills-api
- baseURL: https://backend.agpt.co/external-api
  baseurl_source: declared
  description: The transfers API from AutoGPT — 4 operation(s) for transfers.
  name: AutoGPT Transfers API
  phrasing_intents:
  - id: getV2ListTransfersForActiveOrganization
    intent: List transfer requests for my organization
    question: Which transfer requests have been made for my organization?
  - id: postV2CreateTransferRequest
    intent: Request a transfer of a resource
    question: How do I transfer a resource to another organization?
  - id: postV2ApproveTransferRequest
    intent: Approve a transfer request
    question: How do I approve a transfer request?
  - id: postV2ExecuteApprovedTransfer
    intent: Execute an approved transfer
    question: How do I move a resource after its transfer request is approved?
  - id: postV2RejectTransferRequest
    intent: Reject a transfer request
    question: How do I decline a transfer request?
  phrasing_ops: 5
  slug: autogpt-transfers-api
artifact_total: 54
asyncapis:
- description: ''
  name: Autogpt Webhooks
  slug: autogpt-webhooks
common:
- group: other
  href: https://artifacts.apis.io/autogpt/capabilities/autogpt-capability-edges.yml
  title: AutoGPT Business Capability Map
  type: CapabilityMap
  url: capabilities/autogpt-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/autogpt/overlays/autogpt-external-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autogpt-external-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://agpt.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agpt.co/docs
- group: docs
  title: ''
  type: Documentation
  url: https://agpt.co/docs
- group: docs
  title: ''
  type: APIReference
  url: https://backend.agpt.co/external-api/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://agpt.co/docs/platform/using-the-platform/getting-started-cloud
- group: company
  title: ''
  type: Blog
  url: https://agpt.co/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Significant-Gravitas
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/orgs/Significant-Gravitas/projects/2
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/autogpt
- group: commercial
  title: ''
  type: Pricing
  url: https://agpt.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.agpt.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agpt.co/legal/platform-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agpt.co/legal/platform-privacy-policy
- group: operate
  href: https://artifacts.apis.io/autogpt/changelog/autogpt-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/autogpt-changelog.yml
- group: auth
  href: https://artifacts.apis.io/autogpt/authentication/autogpt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autogpt-authentication.yml
- group: auth
  href: https://artifacts.apis.io/autogpt/scopes/autogpt-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/autogpt-scopes.yml
- group: design
  href: https://artifacts.apis.io/autogpt/errors/autogpt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autogpt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autogpt/conventions/autogpt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autogpt-conventions.yml
- group: design
  href: https://artifacts.apis.io/autogpt/lifecycle/autogpt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/autogpt-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/autogpt/conformance/autogpt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autogpt-conformance.yml
- group: design
  href: https://artifacts.apis.io/autogpt/data-model/autogpt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autogpt-data-model.yml
- group: build
  href: https://artifacts.apis.io/autogpt/packages/autogpt-packages.yml
  title: ''
  type: Packages
  url: packages/autogpt-packages.yml
- group: operate
  href: https://artifacts.apis.io/autogpt/rate-limits/autogpt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autogpt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/autogpt/plans/autogpt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autogpt-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/autogpt/llms/autogpt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autogpt-llms.txt
- group: design
  href: https://artifacts.apis.io/autogpt/asyncapi/autogpt-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/autogpt-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/autogpt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/autogpt/security/autogpt-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/autogpt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/autogpt/security/autogpt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/autogpt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/autogpt/security/autogpt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autogpt-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/autogpt/finops/autogpt-finops.yml
  title: ''
  type: FinOps
  url: finops/autogpt-finops.yml
- group: commercial
  href: https://artifacts.apis.io/autogpt/terms/autogpt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/autogpt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/autogpt/privacy/autogpt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autogpt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/autogpt/eligibility/autogpt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/autogpt-eligibility.yml
created: '2026-03-27'
description: 'AutoGPT, from Significant Gravitas, is an open-source platform for building, deploying and running autonomous AI agents that automate digital work — research, outreach, content, support — without writing code. Agents are composed as graphs of reusable blocks in a visual builder, or described in plain language to AutoPilot, then run continuously on schedules and triggers across 45+ connected services. The platform is free to self-host from GitHub and also sold as a managed cloud at agpt.co, where work is metered in automation credits. Developers reach it through the AutoGPT External API at backend.agpt.co/external-api, a 20-operation REST surface authenticated with an X-API-Key header or an OAuth 2.0 token, which can find and run agents, execute individual blocks, create agent graphs, read execution results and manage the third-party credentials agents act on. AutoGPT is also a fluent MCP client: its MCP Tool block connects an agent to any Model Context Protocol server over
  Streamable HTTP with OAuth and PKCE.'
finops:
- has_sources: true
  method: derived
  name: AutoGPT Finops
  primary_unit: subscription
  service_category: ''
  slug: autogpt-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/autogpt.png
layout: provider
modified: '2026-08-29'
name: AutoGPT
nav: Providers
network: true
overview: 'AutoGPT publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Analytics API, Auth Email API, Blocks API, and 38 more. Tagged areas include AI Agents, AI Automation, Agent Platform, Workflow Automation, and MCP.


  The AutoGPT catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  AutoGPT''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 29 more developer resources.'
plans:
- name: AutoGPT Plans Pricing
  plan_count: 4
  slug: autogpt-plans-pricing
- name: AutoGPT Price Estimates
  plan_count: 0
  slug: autogpt-price-estimates
random_paper: 12
rate_limits:
- limit_count: 0
  name: AutoGPT Rate Limits
  slug: autogpt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: AutoGPT API Rules
  rule_count: 57
  severity_counts:
    error: 35
    hint: 0
    info: 5
    warn: 17
  slug: autogpt-rules
scopes:
- name: AutoGPT Scopes
  scope_count: 10
  slug: autogpt-scopes
  summary_line: 10 scopes · authorization_code
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 57.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.83
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 55.1
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 61.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 9.8
      total: 41
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/autogpt/autogpt-2026-06-20T172646.png
security:
- kind: authentication
  name: AutoGPT Authentication
  slug: autogpt-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: AutoGPT Domain Security
  slug: autogpt-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AutoGPT Vulnerability Disclosure
  slug: autogpt-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: autogpt-build-and-publish-an-agent
  slug: autogpt-build-and-publish-an-agent
- name: autogpt-manage-integration-credentials
  slug: autogpt-manage-integration-credentials
- name: autogpt-run-an-agent
  slug: autogpt-run-an-agent
slug: autogpt
tags:
- AI Agents
- AI Automation
- Agent Platform
- Workflow Automation
- MCP
- Open Source
- No-Code
- LLM Orchestration
- Agent Marketplace
website: https://agpt.co
---
