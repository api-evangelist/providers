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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 231
  human_in_the_loop: 17
  name: PipesHub Agentic Access
  operation_count: 388
  slug: pipeshub-agentic-access
  summary_line: 388 operations · 231 acting · 17 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Custom AI agents with specialized capabilities and tool integrations
  name: PipesHub Agents API
  phrasing_intents:
  - id: listAgents
    intent: List custom AI agents
    question: Which AI agents have I or my team built?
  - id: createAgent
    intent: Create a custom AI agent
    question: How do I make an AI assistant that can search the web and files?
  - id: getAgent
    intent: Get an agent's configuration
    question: What system prompt, tools and knowledge base does an agent have?
  - id: updateAgent
    intent: Update an agent's configuration
    question: How do I give an existing agent a new system prompt or tools?
  - id: deleteAgent
    intent: Soft-delete an agent
    question: How do I delete an AI agent I no longer need?
  - id: listAgentArchivedConversationsGrouped
    intent: List archived agent chats grouped by agent
    question: Which of my archived agent conversations are there across all agents, grouped by agent?
  - id: listAgentConversationArchives
    intent: List an agent's archived conversations
    question: How do I find the archived conversations with one particular agent?
  - id: uploadAgentConversationChatAttachments
    intent: Upload files to an agent chat
    question: Can I attach documents to a conversation with an agent?
  phrasing_ops: 24
  slug: pipeshub-agents-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Manage individual AI model providers - add, update, delete, and set defaults.
  name: PipesHub AI Models Providers API
  phrasing_intents:
  - id: getModelsByType
    intent: List configured models of a type
    question: Which models of a given type are configured in PipesHub?
  - id: getAvailableModelsByType
    intent: List selectable models of a type
    question: Which individual model names can I pick from in a model picker for a type?
  - id: addAIModelProvider
    intent: Add an AI model provider
    question: How do I add a new AI model provider like OpenAI or Azure OpenAI?
  - id: updateAIModelProvider
    intent: Update an AI model provider
    question: How do I change the configuration of an existing model provider?
  - id: deleteAIModelProvider
    intent: Delete an AI model provider
    question: How do I remove a model provider configuration?
  - id: setDefaultAIModel
    intent: Set a default model for a type
    question: How do I make one model the default for its type?
  - id: prepareEmbeddingModel
    intent: Prepare a local embedding model
    question: How do I kick off a local embedding model download on the embedding server?
  - id: streamEmbeddingDownloadProgress
    intent: Stream embedding model download progress
    question: How do I watch an embedding model download progress in real time?
  phrasing_ops: 11
  slug: pipeshub-ai-models-providers-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Configure authentication providers including Azure AD, Microsoft, Google OAuth, SAML SSO, and custom OAuth 2.0.
  name: PipesHub Authentication Configuration API
  phrasing_intents:
  - id: setAzureAdAuthConfig
    intent: Configure Azure AD as an authentication provider
    question: How do I let users sign in with their work or school accounts?
  - id: getAzureAdAuthConfig
    intent: Get Azure AD authentication configuration
    question: What Azure AD tenant and client ID is configured for login?
  - id: setMicrosoftAuthConfig
    intent: Configure Microsoft account login
    question: How do I let users sign in with their personal Microsoft accounts?
  - id: getMicrosoftAuthConfig
    intent: Get Microsoft account authentication configuration
    question: What Microsoft account settings are configured for login?
  - id: setGoogleAuthConfig
    intent: Configure Google OAuth login
    question: How do I let users sign in with their Google accounts?
  - id: getGoogleAuthConfig
    intent: Get Google authentication configuration
    question: What Google OAuth settings are configured for login?
  - id: setSsoAuthConfig
    intent: Configure SAML SSO with an identity provider
    question: How do I set up SAML 2.0 single sign-on with Okta or OneLogin?
  - id: getSsoAuthConfig
    intent: Get SAML SSO configuration
    question: What SAML SSO settings are configured for single sign-on?
  phrasing_ops: 10
  slug: pipeshub-authentication-configuration-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Manage organization-level configuration including Slack bot integration, AI models, and metrics collection.
  name: PipesHub Configuration Manager API
  phrasing_intents:
  - id: getSlackBotConfigs
    intent: List Slack bot configurations
    question: Which Slack bot configurations exist in my organization?
  - id: createSlackBotConfig
    intent: Create a Slack bot configuration
    question: How do I add a new Slack bot configuration to my organization?
  - id: updateSlackBotConfig
    intent: Update a Slack bot configuration
    question: How do I change an existing Slack bot configuration?
  - id: deleteSlackBotConfig
    intent: Delete a Slack bot configuration
    question: How do I remove a Slack bot configuration?
  - id: setMetricsCollectionPushInterval
    intent: Set the metrics push interval
    question: How often does the metrics collection push data to the server?
  - id: setMetricsCollectionRemoteServer
    intent: Set the metrics collection server URL
    question: Where does the metrics collection server URL point to?
  - id: getAIModelsConfig
    intent: Get the AI models configuration
    question: What AI models configuration is set up for my organization?
  - id: createAIModelsConfig
    intent: Initialize the AI models configuration
    question: How do I initialize the AI models configuration for my organization?
  phrasing_ops: 11
  slug: pipeshub-configuration-manager-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Connector-related operations
  name: PipesHub Connector API
  phrasing_intents:
  - id: getRecordContent
    intent: Get a record's parsed content
    question: How do I read the full parsed content of a knowledge record?
  - id: navigateKnowledgeGraph
    intent: Browse the knowledge graph
    question: How do I explore the knowledge graph like a file explorer?
  - id: lookupRecordByIdentifier
    intent: Resolve an external reference to a record
    question: How do I turn a Jira issue key into a record ID?
  phrasing_ops: 3
  slug: pipeshub-connector-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Configure authentication, sync settings, and filters for connectors
  name: PipesHub Connector Configuration API
  phrasing_intents:
  - id: getConnectorConfig
    intent: Get a connector's configuration
    question: What credentials and sync settings does a connector currently use?
  - id: updateConnectorConfig
    intent: Update a connector's configuration
    question: How do I change a connector's credentials or sync schedule?
  - id: updateConnectorAuthConfig
    intent: Rotate a connector's credentials
    question: How do I rotate the credentials on a connector without touching its sync settings?
  - id: updateConnectorFiltersSyncConfig
    intent: Change what a connector syncs or its schedule
    question: How do I change which records a connector syncs without re-authenticating?
  phrasing_ops: 4
  slug: pipeshub-connector-configuration-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Enable/disable connectors for sync or agent functionality
  name: PipesHub Connector Control API
  phrasing_intents:
  - id: toggleConnector
    intent: Enable or disable a connector's sync or agent
    question: How do I turn off data sync for a connector?
  phrasing_ops: 1
  slug: pipeshub-connector-control-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Dynamic filter options for selecting which data to sync
  name: PipesHub Connector Filters API
  phrasing_intents:
  - id: getConnectorFilters
    intent: List a connector's sync filters
    question: Which fields can I filter a connector's synced data by?
  - id: saveConnectorFilters
    intent: Save a connector's filter selections
    question: How do I tell PipesHub which folders or files to sync?
  - id: getFilterFieldOptions
    intent: List options for a dynamic filter
    question: How do I get the folder options for a Google Drive connector?
  phrasing_ops: 3
  slug: pipeshub-connector-filters-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Create, manage, and delete connector instances for your organization
  name: PipesHub Connector Instances API
  phrasing_intents:
  - id: listConnectorInstances
    intent: List all connector instances
    question: Which connectors are configured in my organization?
  - id: createConnectorInstance
    intent: Create a connector instance
    question: How do I add a new Google Drive connector to my organization?
  - id: listActiveConnectors
    intent: List active connector instances
    question: Which connectors are currently syncing data?
  - id: listInactiveConnectors
    intent: List inactive connector instances
    question: Which connectors are disabled?
  - id: listConfiguredConnectors
    intent: List configured connector instances
    question: Which connectors have completed their configuration?
  - id: listActiveAgentConnectors
    intent: List connectors enabled for AI agents
    question: Which connectors are available to AI agents?
  - id: getConnectorInstance
    intent: Get a connector instance
    question: What settings are configured on a specific connector?
  - id: deleteConnectorInstance
    intent: Delete a connector instance
    question: How do I permanently remove a connector instance?
  phrasing_ops: 12
  slug: pipeshub-connector-instances-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: OAuth 2.0 authorization flow for connectors requiring user consent
  name: PipesHub Connector OAuth API
  phrasing_intents:
  - id: getOAuthAuthorizationUrl
    intent: Get an OAuth authorization URL for a connector
    question: How do I start the OAuth login flow for a connector?
  - id: handleOAuthCallback
    intent: Handle the OAuth callback after login
    question: What happens after the user finishes authorizing a connector?
  - id: getTokenFromCode
    intent: Exchange a Google authorization code for tokens (deprecated)
    question: Can I still exchange a Google authorization code for tokens with the legacy endpoint?
  phrasing_ops: 3
  slug: pipeshub-connector-oauth-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Browse available connector types and their configuration schemas
  name: PipesHub Connector Registry API
  phrasing_intents:
  - id: getConnectorRegistry
    intent: List available connector types
    question: Which connector types can I configure?
  - id: getConnectorSchema
    intent: Get a connector type's configuration schema
    question: What credentials and settings does a connector type require?
  phrasing_ops: 2
  slug: pipeshub-connector-registry-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: The Connectors API from PipesHub — 1 operation(s) for connectors.
  name: PipesHub Connectors API
  phrasing_intents:
  - id: getAllScheduledConnectorInstancesInternal
    intent: List connectors scheduled for sync
    question: Which connectors are configured to sync on a schedule?
  phrasing_ops: 1
  slug: pipeshub-connectors-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Server-backed Speech-to-Text (STT) and Text-to-Speech (TTS) for the chat UI. These endpoints are used by the chat frontend when an admin has configured a TTS/STT provider under the AI Models configura
  name: PipesHub Conversational Speech API
  phrasing_intents:
  - id: transcribeChatAudio
    intent: Transcribe a recorded chat audio clip
    question: How do I turn a recorded chat audio clip into text?
  - id: synthesizeChatSpeech
    intent: Read a chat message aloud as audio
    question: How do I get a chat message read aloud as audio?
  - id: getChatSpeechCapabilities
    intent: Check whether the chat should use server speech
    question: Should the chat use the server's text-to-speech or fall back to the browser's Web Speech API?
  phrasing_ops: 3
  slug: pipeshub-conversational-speech-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: AI-powered conversational chat management with citations and follow-up questions
  name: PipesHub Conversations API
  phrasing_intents:
  - id: createConversation
    intent: Start a non-streaming assistant conversation
    question: How do I ask an AI assistant a question and wait for the full answer in one call?
  - id: streamChat
    intent: Start a streaming assistant conversation
    question: Can I stream an AI assistant's answer token by token?
  - id: uploadConversationChatAttachments
    intent: Upload chat attachments for an assistant conversation
    question: How do I attach a PDF or image to an assistant conversation?
  - id: deleteConversationChatAttachment
    intent: Delete a chat attachment
    question: How do I remove an uploaded file from a conversation?
  - id: getAllConversations
    intent: List my assistant conversations
    question: What assistant conversations have I started?
  - id: getArchivedConversations
    intent: List archived conversations
    question: How do I find a conversation I archived?
  - id: searchArchivedConversations
    intent: Search archived assistant conversations
    question: How do I find a message in my archived assistant conversations?
  - id: getConversationById
    intent: Get an assistant conversation by ID
    question: What is the full message history of an assistant conversation?
  phrasing_ops: 22
  slug: pipeshub-conversations-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Endpoints for scheduling, managing, and monitoring data crawling jobs for enterprise connectors. The Crawling Manager uses BullMQ (Redis-based queue) to schedule and execute crawling jobs that sync da
  name: PipesHub Crawling Jobs API
  phrasing_intents:
  - id: scheduleCrawlingJob
    intent: Schedule a connector crawl
    question: How do I sync my Google Drive into the search index?
  - id: getCrawlingJobStatus
    intent: Get a connector's crawling job status
    question: What state is my connector's most recent crawl in?
  - id: removeCrawlingJob
    intent: Remove a connector's crawling job
    question: How do I stop a connector's crawl permanently?
  - id: getAllCrawlingJobStatus
    intent: Get all crawling job statuses
    question: What are all the scheduled crawls doing across my organization?
  - id: removeAllCrawlingJob
    intent: Remove all crawling jobs
    question: How do I clear every scheduled crawl from my organization?
  - id: pauseCrawlingJob
    intent: Pause a connector's crawling job
    question: How do I temporarily stop a connector's crawl?
  - id: resumeCrawlingJob
    intent: Resume a connector's crawling job
    question: How do I restart a connector's crawl after pausing it?
  - id: getQueueStats
    intent: Get crawling job queue statistics
    question: How many crawling jobs are active, waiting or completed?
  phrasing_ops: 8
  slug: pipeshub-crawling-jobs-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Service-to-service storage endpoints, authenticated with the storage scoped token rather than a signed-in user's session, so these are **not** callable by API clients or the browser. Storage checks on
  name: PipesHub Internal Storage API
  phrasing_intents:
  - id: internalUploadDocument
    intent: Store a file with a document record
    question: How do I store a file and create its document record in one call?
  - id: internalCreatePlaceholderDocument
    intent: Create a document record without a file
    question: How do I create a document record for a file I'll upload later?
  - id: internalGetDocumentById
    intent: Read a document record
    question: What are the details of a document record?
  - id: internalDeleteDocumentById
    intent: Mark a document record deleted
    question: How do I delete a document record?
  - id: internalDownloadDocument
    intent: Download a document
    question: How do I download a document's file?
  - id: internalGetDocumentBuffer
    intent: Read a document's bytes
    question: How do I read the raw bytes of a document?
  - id: internalUpdateDocumentBuffer
    intent: Replace a document's bytes
    question: How do I replace the content of a document?
  - id: internalUploadNextVersion
    intent: Add a new version of a document
    question: How do I add a new version to an existing document?
  phrasing_ops: 11
  slug: pipeshub-internal-storage-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Knowledge base management operations
  name: PipesHub Knowledge Base API
  phrasing_intents:
  - id: createKnowledgeBase
    intent: Create a knowledge base
    question: How do I create a new knowledge base for organizing documents?
  - id: listKnowledgeBases
    intent: List knowledge bases
    question: Which knowledge bases do I have access to?
  - id: getKnowledgeBase
    intent: Get a knowledge base
    question: What are the details of a specific knowledge base?
  - id: updateKnowledgeBase
    intent: Rename a knowledge base
    question: Can I rename an existing knowledge base?
  - id: deleteKnowledgeBase
    intent: Delete a knowledge base
    question: How do I permanently delete a knowledge base and everything in it?
  - id: getRecordById
    intent: Get a record
    question: What metadata is stored for a single record?
  - id: updateRecord
    intent: Rename or replace a record's file
    question: Can I change the name or file of an existing record?
  - id: deleteRecord
    intent: Delete a record
    question: How do I permanently delete a single record?
  phrasing_ops: 22
  slug: pipeshub-knowledge-base-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Unified browse API for root and child nodes (apps, record groups, folders, records) with filtering and search
  name: PipesHub Knowledge Hub API
  phrasing_intents:
  - id: getKnowledgeHubRootNodes
    intent: List root nodes of the knowledge hub
    question: Which connector apps and collection apps sit at the top of my knowledge hub?
  - id: getKnowledgeHubChildNodes
    intent: List children of a knowledge hub node
    question: What folders and files sit inside a connector app in my knowledge hub?
  phrasing_ops: 2
  slug: pipeshub-knowledge-hub-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Model Context Protocol (MCP) endpoints for AI tool integration. PipesHub exposes a Streamable HTTP MCP server that allows MCP-compatible clients (such as Claude Desktop, Cursor, or custom agents) to i
  name: PipesHub MCP API
  phrasing_intents:
  - id: handleMCPRequest
    intent: Send an MCP JSON-RPC request
    question: How does an MCP client negotiate capabilities and protocol version?
  - id: handleMCPStreamingRequest
    intent: Stream MCP events over Server-Sent Events
    question: Can my MCP client subscribe to events with Server-Sent Events?
  phrasing_ops: 2
  slug: pipeshub-mcp-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Configure telemetry and metrics collection for application monitoring and analytics. PipesHub collects anonymized usage metrics to help improve the product. Metrics are pushed to a configurable remote
  name: PipesHub Metrics Collection API
  phrasing_intents:
  - id: getMetricsCollection
    intent: Get the metrics collection configuration
    question: Is metrics collection currently enabled on my PipesHub instance?
  - id: toggleMetricsCollection
    intent: Enable or disable metrics collection
    question: How do I turn off metrics collection for my instance?
  phrasing_ops: 2
  slug: pipeshub-metrics-collection-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: In-app notifications for the signed-in user (connector errors, warnings, and related alerts)
  name: PipesHub Notifications API
  phrasing_intents:
  - id: listInAppNotifications
    intent: List my in-app notifications
    question: What notifications have been sent to me in the last 30 days?
  - id: getNotificationStats
    intent: Get my notification counts
    question: How many unread notifications do I have?
  - id: markAllInAppNotificationsRead
    intent: Mark all my notifications read
    question: How do I mark every unread notification as read?
  - id: markInAppNotificationRead
    intent: Mark one notification as read
    question: How do I mark a single notification as read?
  - id: markInAppNotificationUnread
    intent: Mark one notification as unread
    question: How do I move a notification back to unread?
  - id: archiveInAppNotification
    intent: Archive a notification
    question: How do I archive a notification so it stops showing in my list?
  - id: unarchiveInAppNotification
    intent: Restore an archived notification
    question: How do I bring an archived notification back into my list?
  - id: dismissInAppNotification
    intent: Dismiss a notification
    question: How do I delete a notification from my account?
  phrasing_ops: 8
  slug: pipeshub-notifications-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: OAuth 2.0 token exchange for third-party authentication providers
  name: PipesHub OAuth API
  phrasing_intents:
  - id: exchangeOAuthCode
    intent: Exchange an OAuth code for tokens
    question: How do I turn the authorization code a user got back into access and ID tokens?
  phrasing_ops: 1
  slug: pipeshub-oauth-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: 'Manage OAuth 2.0 client applications registered with PipesHub. OAuth apps allow third-party applications to access PipesHub APIs on behalf of users or organizations. Each app receives a client ID and '
  name: PipesHub OAuth Apps API
  phrasing_intents:
  - id: listOAuthApps
    intent: List my OAuth apps
    question: Which OAuth apps have I registered?
  - id: createOAuthApp
    intent: Register a new OAuth app
    question: How do I register an OAuth app for my organization?
  - id: listOAuthScopes
    intent: List OAuth scopes I can use
    question: Which OAuth scopes am I allowed to register on an app?
  - id: getOAuthApp
    intent: Get an OAuth app's details
    question: What are the configuration details of one of my OAuth apps?
  - id: updateOAuthApp
    intent: Update an OAuth app
    question: How do I change the redirect URIs of an OAuth app?
  - id: deleteOAuthApp
    intent: Delete an OAuth app
    question: How do I permanently remove an OAuth app?
  - id: regenerateOAuthAppSecret
    intent: Regenerate an OAuth app's client secret
    question: How do I rotate the client secret of an app I own?
  - id: suspendOAuthApp
    intent: Suspend an OAuth app
    question: How do I block new token issuance for an app?
  phrasing_ops: 12
  slug: pipeshub-oauth-apps-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Admin management of OAuth credentials for connector types
  name: PipesHub OAuth Configuration API
  phrasing_intents:
  - id: listToolsetOAuthConfigs
    intent: List OAuth configs for a toolset type
    question: Which OAuth client configurations are registered for a given toolset type?
  - id: updateToolsetOAuthConfig
    intent: Update an OAuth config for a toolset type
    question: How do I change the OAuth client settings for a toolset type?
  - id: deleteToolsetOAuthConfig
    intent: Delete an OAuth config for a toolset type
    question: Can I remove an OAuth client configuration from a toolset type?
  - id: getOAuthRegistry
    intent: List connector types that support OAuth
    question: Which connector types can be authenticated with OAuth?
  - id: getOAuthConnectorType
    intent: Get details of an OAuth-capable connector type
    question: What are the OAuth settings for a specific connector type?
  - id: listOAuthConfigs
    intent: List all OAuth configurations in the org
    question: What OAuth configurations exist across the whole organization?
  - id: listOAuthConfigsByType
    intent: List OAuth configs for one connector type
    question: Which OAuth configurations are set up for a single connector type?
  - id: createOAuthConfig
    intent: Create an OAuth configuration for a connector type
    question: How do I set up OAuth credentials so users can authenticate a connector?
  phrasing_ops: 11
  slug: pipeshub-oauth-configuration-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: PipesHub OAuth 2.0 Authorization Server implementing RFC 6749, RFC 7636 (PKCE), and OpenID Connect. **Supported Grant Types:** - `authorization_code` - Standard OAuth flow with PKCE support - `client_
  name: PipesHub OAuth Provider API
  phrasing_intents:
  - id: oauthAuthorize
    intent: Start the OAuth authorization code flow
    question: How does a user grant an OAuth app access to their PipesHub account?
  - id: oauthAuthorizeConsent
    intent: Grant or deny OAuth app access
    question: How does a user accept an OAuth app's access request?
  - id: oauthToken
    intent: Exchange an authorization code for tokens
    question: How does an app turn an OAuth authorization code into access and refresh tokens?
  - id: oauthRevoke
    intent: Revoke an access or refresh token
    question: How do I revoke an access token so an app can no longer call PipesHub?
  - id: oauthIntrospect
    intent: Check whether a token is active
    question: Is a given access token still valid?
  phrasing_ops: 5
  slug: pipeshub-oauth-provider-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: OpenID Connect 1.0 endpoints for identity federation and discovery. **Discovery:** - `/.well-known/openid-configuration` - Authorization server metadata - `/.well-known/oauth-authorization-server` - A
  name: PipesHub OpenID Connect API
  phrasing_intents:
  - id: oauthUserInfo
    intent: Get the user behind an access token
    question: Who is the user behind my access token?
  - id: openidConfiguration
    intent: Discover OpenID Connect endpoints
    question: Where are the authorization and token endpoints for OpenID Connect?
  - id: oauthAuthorizationServerMetadata
    intent: Discover OAuth 2.0 server metadata
    question: Which OAuth 2.0 authorization server issues tokens for my resource?
  - id: jwks
    intent: Get the public keys for verifying tokens
    question: Where do I get the public keys to verify ID tokens?
  - id: oauthProtectedResource
    intent: Discover protected resource metadata
    question: Which authorization server should my client use for this resource?
  phrasing_ops: 5
  slug: pipeshub-openid-connect-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Admin configuration of authentication methods including MFA steps and allowed providers
  name: PipesHub Organization Auth Config API
  phrasing_intents:
  - id: getAuthMethods
    intent: Get the organization's auth methods
    question: Which authentication methods are configured for my organization?
  - id: updateAuthMethod
    intent: Update the organization's auth methods
    question: How do I change the multi-factor login steps for my organization?
  - id: setUpAuthConfig
    intent: Set up organization authentication
    question: How do I initialize org authentication with a contact email?
  phrasing_ops: 3
  slug: pipeshub-organization-auth-config-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Organization management operations
  name: PipesHub Organizations API
  phrasing_intents:
  - id: checkOrgExists
    intent: Check whether an organization exists
    question: Has any organization been created in PipesHub yet?
  - id: getOrgHealth
    intent: Check the organization module health
    question: Is the organization module up and running?
  - id: createOrganization
    intent: Create a new organization and admin
    question: How do I set up a new PipesHub organization with an admin user?
  - id: getCurrentOrganization
    intent: Get my organization's profile
    question: What are the details of the organization I'm signed in to?
  - id: updateOrganization
    intent: Update my organization's profile
    question: How do I change my organization's contact email?
  - id: deleteOrganization
    intent: Soft-delete my organization
    question: How do I delete my organization?
  - id: uploadOrganizationLogo
    intent: Upload or replace my organization's logo
    question: How do I upload a logo for my organization?
  - id: getOrganizationLogo
    intent: Get my organization's logo
    question: What logo is my organization using?
  phrasing_ops: 11
  slug: pipeshub-organizations-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Permission management for knowledge bases
  name: PipesHub Permissions API
  phrasing_intents:
  - id: createKBPermission
    intent: Grant access to a knowledge base
    question: How do I give someone access to a knowledge base?
  - id: listKBPermissions
    intent: List who has access to a knowledge base
    question: Who has been granted access to my knowledge base?
  - id: updateKBPermissions
    intent: Change user roles on a knowledge base
    question: How do I change a user's role on a knowledge base?
  - id: deleteKBPermissions
    intent: Revoke access from a knowledge base
    question: How do I remove someone's access to a knowledge base?
  phrasing_ops: 4
  slug: pipeshub-permissions-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Self-service, long-lived, scoped, revocable credentials that act as their creator — unlike an OAuth app's `client_credentials` flow, which acts as the app. **Who can create one** - **Any authenticated
  name: PipesHub Personal Access Tokens API
  phrasing_intents:
  - id: listPersonalAccessTokens
    intent: List my own personal access tokens
    question: Which personal access tokens have I created?
  - id: createPersonalAccessToken
    intent: Create a personal access token
    question: How do I mint a personal access token for my own use?
  - id: listPersonalAccessTokenScopes
    intent: List scopes available for a PAT
    question: What scopes can I choose when creating a personal access token?
  - id: revokePersonalAccessToken
    intent: Revoke one of my own PATs
    question: How do I revoke a personal access token I created?
  - id: adminListPersonalAccessTokens
    intent: List every active PAT in the org
    question: Can an admin see all personal access tokens across the org?
  - id: adminRevokePersonalAccessToken
    intent: Revoke any user's PAT as admin
    question: How do I revoke a PAT belonging to another user?
  phrasing_ops: 6
  slug: pipeshub-personal-access-tokens-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Platform-wide settings including file upload limits, feature flags, and custom system prompts.
  name: PipesHub Platform Settings API
  phrasing_intents:
  - id: setPlatformSettings
    intent: Change the platform-wide file upload limit and feature flags
    question: How do I raise the maximum file upload size for the whole platform?
  - id: getPlatformSettings
    intent: Get the platform-wide file upload limit and feature flags
    question: What is the current file upload limit for the platform?
  - id: getAvailableFeatureFlags
    intent: List all user-toggleable feature flags
    question: Which feature flags can an admin turn on or off?
  - id: getEffectivePlatformFeatureFlags
    intent: Get the resolved values of all feature flags
    question: Is the beta connectors flag on for me right now?
  - id: setCustomSystemPrompt
    intent: Update the custom system prompt
    question: How do I change the custom system prompt for Internal Search?
  - id: getCustomSystemPrompt
    intent: Get the custom system prompt
    question: What custom system prompt is currently set?
  phrasing_ops: 6
  slug: pipeshub-platform-settings-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Workspaces that group related assistant and agent conversations under a shared name, custom instructions, a knowledge scope, and reference files. Projects can be shared with teammates; project members
  name: PipesHub Projects API
  phrasing_intents:
  - id: setConversationProject
    intent: Link a chat conversation to a project
    question: How do I put a chat conversation into a project?
  - id: setConversationProjectVisibility
    intent: Set a chat conversation's project visibility
    question: Can I make a chat conversation visible to other project members?
  - id: createProject
    intent: Create a project
    question: How do I create a new project workspace?
  - id: listProjects
    intent: List projects
    question: Which projects do I have access to?
  - id: getProjectById
    intent: Get a project
    question: What are the details of a project?
  - id: updateProject
    intent: Update a project
    question: Can I rename a project or change its description?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project I own?
  - id: archiveProject
    intent: Archive a project
    question: How do I archive a project so it's hidden from the sidebar?
  phrasing_ops: 18
  slug: pipeshub-projects-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Configure public URLs for frontend application and connector callbacks.
  name: PipesHub Public URLs API
  phrasing_intents:
  - id: setFrontendPublicUrl
    intent: Set the frontend public URL
    question: How do I change the URL the frontend app uses for OAuth redirects?
  - id: getFrontendPublicUrl
    intent: Get the frontend public URL
    question: What URL is the frontend application reachable at?
  - id: setConnectorPublicUrl
    intent: Set the connector public URL
    question: How do I change the callback URL for connector OAuth?
  - id: getConnectorPublicUrl
    intent: Get the connector public URL
    question: What URL are connector OAuth callbacks sent to?
  phrasing_ops: 4
  slug: pipeshub-public-urls-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Record management and operations
  name: PipesHub Records API
  phrasing_intents:
  - id: updateRecordKbConnector
    intent: Update a record in the local knowledge base
    question: How do I update a record in my local knowledge base connector?
  phrasing_ops: 1
  slug: pipeshub-records-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: SAML 2.0 Single Sign-On integration with enterprise Identity Providers
  name: PipesHub SAML API
  phrasing_intents:
  - id: signInViaSAML
    intent: Start SAML single sign-on
    question: How do I send a user to their identity provider for SSO?
  - id: samlSignInCallback
    intent: Complete the SAML sign-in callback
    question: What happens after the user logs in with their identity provider?
  - id: updateSamlAppConfig
    intent: Reload SAML configuration
    question: How do I reload SAML settings after updating them?
  phrasing_ops: 3
  slug: pipeshub-saml-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Enterprise semantic search across all indexed knowledge with relevance scoring
  name: PipesHub Semantic Search API
  phrasing_intents:
  - id: search
    intent: Search the knowledge base by meaning
    question: How do I find documents in my organization's knowledge base by meaning rather than exact keywords?
  - id: searchHistory
    intent: List my search history
    question: What searches have I saved in PipesHub?
  - id: deleteSearchHistory
    intent: Clear all search history
    question: How do I permanently delete every search I've saved?
  - id: getSearchById
    intent: Get a saved search
    question: How do I retrieve a search I saved earlier?
  - id: deleteSearchById
    intent: Delete one saved search
    question: How do I delete a single search I saved?
  - id: archiveSearch
    intent: Archive a search
    question: How do I hide a search from my history without deleting it?
  - id: unarchiveSearch
    intent: Restore an archived search
    question: How do I bring an archived search back into my history?
  phrasing_ops: 7
  slug: pipeshub-semantic-search-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: 'Machine identities that automation authenticates as, so a script reads with its own permissions rather than borrowing a person''s. A service account is an ordinary user record with `kind: "service"`. I'
  name: PipesHub Service Accounts API
  phrasing_intents:
  - id: listServiceAccounts
    intent: List service accounts
    question: Which machine identities exist in my organisation?
  - id: createServiceAccount
    intent: Create a service account
    question: How do I create a machine identity for an integration?
  - id: getServiceAccount
    intent: Get a service account
    question: What details are stored for one service account?
  - id: updateServiceAccount
    intent: Rename, describe or disable a service account
    question: How do I disable a service account's tokens?
  - id: deleteServiceAccount
    intent: Delete a service account
    question: How do I remove a machine identity?
  phrasing_ops: 5
  slug: pipeshub-service-accounts-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: The credential a service account authenticates with. A service token is an OAuth access token, so signing, hashing, revocation and the `/mcp` path are the same machinery personal access tokens use. Wh
  name: PipesHub Service Tokens API
  phrasing_intents:
  - id: listServiceTokens
    intent: List a service account's tokens
    question: Which tokens does a service account hold?
  - id: createServiceToken
    intent: Mint a token for a service account
    question: How do I issue a token for a service account?
  - id: listServiceTokenScopes
    intent: List scopes a service token may be given
    question: What scopes can a service token be issued with?
  - id: revokeServiceToken
    intent: Revoke a service token
    question: How do I revoke one token from a service account?
  phrasing_ops: 4
  slug: pipeshub-service-tokens-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: 'Beta: Skills (SKILL.md packages) that agents load on demand — CRUD, versioning, resources, import (npm/URL/upload), and learning-loop candidate review. Gated by the ENABLE_SKILLS platform feature flag'
  name: PipesHub Skills API
  phrasing_intents:
  - id: listSkills
    intent: List skills
    question: Which custom and org-wide skills do I have access to?
  - id: createSkill
    intent: Create a custom skill
    question: How do I create a custom skill from a structured form?
  - id: getSkillCategories
    intent: List skill categories and tags
    question: What skill categories and tags are available?
  - id: searchSkills
    intent: Search the skill catalog
    question: How do I find skills by name, description or tag?
  - id: getPendingSkillCandidates
    intent: List pending skill candidates
    question: Which learning-loop skill candidates are waiting for review?
  - id: approveSkillCandidate
    intent: Approve a skill candidate
    question: How do I promote a learning-loop skill candidate into the catalog?
  - id: rejectSkillCandidate
    intent: Reject a skill candidate
    question: How do I decline a learning-loop skill candidate?
  - id: previewNpmSkillImport
    intent: Preview an npm skill import
    question: How do I preview a skill imported from an npm package?
  phrasing_ops: 26
  slug: pipeshub-skills-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Configure SMTP email server for sending notifications and invitations.
  name: PipesHub SMTP Configuration API
  phrasing_intents:
  - id: createSMTPConfig
    intent: Configure the SMTP server for sending emails
    question: How do I set up Gmail SMTP for sending user invitations and password resets?
  - id: getSMTPConfig
    intent: Get the SMTP server configuration
    question: What SMTP server and port is configured for sending emails?
  - id: getSMTPConfigStatus
    intent: Check whether SMTP is configured
    question: Is an SMTP server configured so user invites can go out?
  phrasing_ops: 3
  slug: pipeshub-smtp-configuration-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Configure storage backend for file uploads and documents. Supports AWS S3, Azure Blob Storage, or local filesystem.
  name: PipesHub Storage Configuration API
  phrasing_intents:
  - id: getStorageConfig
    intent: Get the current storage configuration
    question: Which storage backend is currently active for my data?
  - id: createStorageConfig
    intent: Set or update the storage configuration
    question: How do I switch my storage backend to S3?
  phrasing_ops: 2
  slug: pipeshub-storage-configuration-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Team management operations
  name: PipesHub Teams API
  phrasing_intents:
  - id: createTeam
    intent: Create a team
    question: How do I create a team in PipesHub?
  - id: getUserTeams
    intent: List teams I belong to
    question: Which teams does the current user belong to?
  - id: getTeamById
    intent: Get a team by ID
    question: How do I look up a team's details from its graph key?
  - id: updateTeam
    intent: Update a team's metadata and members
    question: How do I rename a team or change its description?
  - id: deleteTeam
    intent: Delete a team
    question: How do I permanently delete a team?
  - id: getTeamUsers
    intent: List a team's members
    question: Who are the members of a team?
  phrasing_ops: 6
  slug: pipeshub-teams-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: The Toolset API from PipesHub — 1 operation(s) for toolset.
  name: PipesHub Toolset API
  phrasing_intents:
  - id: getMyToolsets
    intent: List my toolsets and their auth status
    question: Which of my organization's toolsets have I not authenticated with yet?
  phrasing_ops: 1
  slug: pipeshub-toolset-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Configure authentication and settings for toolset instances
  name: PipesHub Toolset Configuration API
  phrasing_intents:
  - id: getToolsetConfig
    intent: Get a toolset's configuration
    question: What auth and base URL does a toolset instance use?
  - id: saveToolsetConfig
    intent: Save a toolset's configuration (deprecated)
    question: Is the deprecated save call still supported for a toolset?
  - id: updateToolsetConfig
    intent: Replace a toolset's configuration
    question: How do I change the base URL a toolset instance points to?
  - id: deleteToolsetConfig
    intent: Delete a toolset instance and its config
    question: How do I remove a toolset instance and its configuration?
  phrasing_ops: 4
  slug: pipeshub-toolset-configuration-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Create, manage, and configure toolset instances for your organization
  name: PipesHub Toolset Instances API
  phrasing_intents:
  - id: createToolset
    intent: Create a toolset instance with auth
    question: How do I create a toolset instance for my agent with its authentication config?
  - id: listConfiguredToolsets
    intent: List my configured toolsets
    question: Which toolset instances have I configured for my agent?
  - id: checkToolsetStatus
    intent: Check a toolset's authentication status
    question: Is my toolset instance authenticated?
  - id: reauthenticateToolset
    intent: Re-authenticate a toolset instance
    question: How do I force a user to re-authenticate a toolset?
  - id: getAgentToolsets
    intent: List an agent's toolsets with auth status
    question: Which toolset instances does an agent have, with their auth status?
  - id: authenticateAgentToolset
    intent: Authenticate an agent toolset instance
    question: How do I authenticate an agent-bound toolset instance?
  - id: updateAgentToolsetCredentials
    intent: Update an agent toolset's stored credentials
    question: How do I rotate the stored credentials on an agent toolset?
  - id: removeAgentToolsetCredentials
    intent: Remove an agent toolset's stored credentials
    question: How do I delete the stored credentials from an agent toolset?
  phrasing_ops: 19
  slug: pipeshub-toolset-instances-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: OAuth 2.0 authorization flow for toolsets requiring user consent
  name: PipesHub Toolset OAuth API
  phrasing_intents:
  - id: getToolsetOAuthUrl
    intent: Get an OAuth URL for a toolset
    question: How do I get the authorization URL for a toolset?
  - id: handleToolsetOAuthCallback
    intent: Complete the OAuth flow for a toolset
    question: What happens after the user approves a toolset's OAuth request?
  - id: getAgentToolsetOAuthUrl
    intent: Get an OAuth URL for an agent's toolset instance
    question: How do I get consent for a toolset instance bound to an agent?
  - id: getInstanceOAuthAuthorizationUrl
    intent: Start OAuth consent for a toolset instance
    question: How do I start the OAuth consent flow for a specific toolset instance?
  phrasing_ops: 4
  slug: pipeshub-toolset-oauth-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Browse available toolsets and their configuration schemas for agent integrations
  name: PipesHub Toolset Registry API
  phrasing_intents:
  - id: listToolsetRegistry
    intent: List toolsets available in the registry
    question: Which toolsets can I configure and use with my agents?
  - id: getToolsetSchema
    intent: Get the configuration schema for a toolset type
    question: What configuration options does a given toolset type expect?
  phrasing_ops: 2
  slug: pipeshub-toolset-registry-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: User authentication including multi-step MFA, password reset, OTP login, and token management
  name: PipesHub User Account API
  phrasing_intents:
  - id: initAuth
    intent: Start a multi-step login session
    question: How do I begin the login flow before sending credentials?
  - id: authenticate
    intent: Authenticate with a password, OTP or SSO
    question: How do I sign in with my password using the session token?
  - id: generateLoginOtp
    intent: Request a sign-in code by email
    question: How do I get a one-time code to log in instead of a password?
  - id: forgotPassword
    intent: Request a password reset link
    question: How do I reset my password if I forgot it?
  - id: resetPasswordWithToken
    intent: Set a new password from a reset link
    question: How do I set a new password using the token from the reset email?
  - id: validateEmailChangeToken
    intent: Validate an email change token
    question: How do I confirm the token before changing my email address?
  - id: refreshToken
    intent: Get a new access token
    question: How do I get a fresh access token before my current one expires?
  - id: logout
    intent: Log out the current session
    question: How do I end my current login session?
  phrasing_ops: 9
  slug: pipeshub-user-account-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: User group management operations
  name: PipesHub User Groups API
  phrasing_intents:
  - id: createUserGroup
    intent: Create a user group
    question: How do I create a new user group for my team?
  - id: getAllUserGroups
    intent: List user groups in the organization
    question: Which user groups exist in my PipesHub organization?
  - id: getUserGroupById
    intent: Get a user group by ID
    question: What type and member count does a particular user group have?
  - id: updateUserGroup
    intent: Rename a user group
    question: How do I rename an existing user group?
  - id: deleteUserGroup
    intent: Delete a custom user group
    question: How do I delete a user group I no longer use?
  - id: addUsersToGroup
    intent: Add users to user groups
    question: How do I add several users to a group at once?
  - id: removeUsersFromGroup
    intent: Remove users from user groups
    question: How do I take users out of a group?
  - id: getGroupsForUser
    intent: List the groups a user belongs to
    question: Which user groups does a particular person belong to?
  phrasing_ops: 11
  slug: pipeshub-user-groups-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: User management operations
  name: PipesHub Users API
  phrasing_intents:
  - id: getUsersHealth
    intent: Check the users module health
    question: Is the users module up and responding?
  - id: getAllUsers
    intent: List users in the organization
    question: How do I get every user in my organization?
  - id: createUser
    intent: Create a new user account
    question: How do I add a new employee to the organization?
  - id: getUserById
    intent: Get a user's profile
    question: What are the details of a specific user?
  - id: updateUser
    intent: Update a user's profile
    question: How do I change a user's job title or phone number?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a former employee from the organization?
  - id: getUserEmailById
    intent: Get a user's email address
    question: What email address is on file for a user?
  - id: updateEmail
    intent: Request an email address change
    question: How does a user change their own email address?
  phrasing_ops: 24
  slug: pipeshub-users-api
- baseURL: https://app.pipeshub.com/api/v1
  baseurl_source: declared
  description: Manage web search providers (DuckDuckGo, Serper, Tavily, Exa) and settings for internet search.
  name: PipesHub Web Search API
  phrasing_intents:
  - id: getWebSearchProviders
    intent: List configured web search providers
    question: Which web search providers are configured in my PipesHub account?
  - id: updateWebSearchSettings
    intent: Change global web search settings
    question: How do I stop web search results from including images?
  - id: addWebSearchProvider
    intent: Add a web search provider
    question: How do I add DuckDuckGo as a web search provider?
  - id: updateWebSearchProvider
    intent: Update a web search provider
    question: How do I change the API key on an existing web search provider?
  - id: deleteWebSearchProvider
    intent: Remove a web search provider
    question: How do I remove a web search provider I no longer use?
  - id: updateDefaultWebSearchProvider
    intent: Set the default web search provider
    question: How do I make a different provider the default for web search?
  phrasing_ops: 6
  slug: pipeshub-web-search-api
artifact_total: 133
asyncapis:
- description: ''
  name: Pipeshub Webhooks
  slug: pipeshub-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/pipeshub/finops/pipeshub-finops.yml
  title: ''
  type: FinOps
  url: finops/pipeshub-finops.yml
- group: build
  href: https://artifacts.apis.io/pipeshub/integrations/pipeshub-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pipeshub-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pipeshub/capabilities/pipeshub-capability-edges.yml
  title: PipesHub Business Capability Map
  type: CapabilityMap
  url: capabilities/pipeshub-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pipeshub/agentic-access/pipeshub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pipeshub-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pipeshub/rate-limits/pipeshub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pipeshub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pipeshub/plans/pipeshub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pipeshub-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pipeshub/rules/pipeshub-rules.yml
  title: ''
  type: Spectral
  url: rules/pipeshub-rules.yml
- group: design
  href: https://artifacts.apis.io/pipeshub/rules/pipeshub-pipeshub-ai-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/pipeshub-pipeshub-ai-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/pipeshub/json-ld/pipeshub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pipeshub-context.jsonld
- group: design
  href: https://artifacts.apis.io/pipeshub/vocabulary/pipeshub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pipeshub-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pipeshub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pipeshub/asyncapi/pipeshub-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pipeshub-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pipeshub/data-model/pipeshub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pipeshub-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pipeshub/changelog/pipeshub-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pipeshub-changelog.yml
- group: design
  href: https://artifacts.apis.io/pipeshub/conventions/pipeshub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pipeshub-conventions.yml
- group: start
  href: https://artifacts.apis.io/pipeshub/sandbox/pipeshub-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pipeshub-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/pipeshub/lifecycle/pipeshub-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pipeshub-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pipeshub/lifecycle/pipeshub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pipeshub-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pipeshub/errors/pipeshub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pipeshub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pipeshub/conformance/pipeshub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pipeshub-conformance.yml
- group: other
  href: https://artifacts.apis.io/pipeshub/overlays/pipeshub-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pipeshub-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pipeshub/llms/pipeshub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pipeshub-llms.txt
- group: other
  href: https://artifacts.apis.io/pipeshub/a2a/pipeshub-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pipeshub-a2a.yml
- group: build
  href: https://artifacts.apis.io/pipeshub/mcp/pipeshub-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pipeshub-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pipeshub/mcp/pipeshub-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pipeshub-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pipeshub/well-known/pipeshub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pipeshub-well-known.yml
- group: other
  href: https://artifacts.apis.io/pipeshub/hosts/pipeshub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pipeshub-hosts.yml
- group: other
  href: https://artifacts.apis.io/pipeshub/vendors/pipeshub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pipeshub-vendors.yml
- group: build
  href: https://artifacts.apis.io/pipeshub/packages/pipeshub-packages.yml
  title: ''
  type: SDKs
  url: packages/pipeshub-packages.yml
- group: build
  href: https://artifacts.apis.io/pipeshub/packages/pipeshub-packages.yml
  title: ''
  type: Packages
  url: packages/pipeshub-packages.yml
- group: auth
  href: https://artifacts.apis.io/pipeshub/scopes/pipeshub-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pipeshub-scopes.yml
- group: auth
  href: https://artifacts.apis.io/pipeshub/authentication/pipeshub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pipeshub-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pipeshub/security/pipeshub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipeshub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pipeshub.com/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/pipeshub-ai/pipeshub-ai/blob/a883af6d0f5d31f57d07d88dfcb1e9c483343e38/.spectral.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pipeshub.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pipeshub.com/developer/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pipeshub.com/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.pipeshub.com/additional-resources/changelog
- group: company
  title: ''
  type: Blog
  url: https://pipeshub.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pipeshub-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://pipeshub.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.pipeshub.com/
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.pipeshub.com/
- group: auth
  title: ''
  type: Security
  url: https://pipeshub.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pipeshub.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pipeshub.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/K5RskzJBm2
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pipeshub
- group: other
  title: ''
  type: X
  url: https://x.com/PipesHub
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@PipesHub-GenAI
- group: commercial
  href: https://artifacts.apis.io/pipeshub/terms/pipeshub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pipeshub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pipeshub/privacy/pipeshub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pipeshub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pipeshub/eligibility/pipeshub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pipeshub-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pipeshub/ai-preferences/pipeshub-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pipeshub-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pipeshub/data-license/pipeshub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pipeshub-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pipeshub-ai/mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pipeshub-ai/sharp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.pipeshub.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.pipeshub.com/.well-known/skills/index.json
created: '2026-10-09'
description: PipesHub is an open-source, enterprise-ready workplace AI platform positioned as an open-source alternative to Glean. It unifies scattered business data by connecting to business and enterprise apps, provides explainable, permission-aware enterprise search across them, and powers AI agents that get work done. It can be self-hosted from its public GitHub repository (pipeshub-ai/pipeshub-ai) or used as a hosted app, and documents a developer API reference for building on its enterprise context layer.
finops:
- has_sources: true
  method: derived
  name: PipesHub Finops
  primary_unit: ''
  service_category: ''
  slug: pipeshub-finops
  template: true
image: https://framerusercontent.com/images/87N6FTaGQx1IeB0Klbo9hPHAOus.png
json_schemas:
- name: AddAIModelProviderRequest
  property_count: 7
  slug: pipeshub-add-aimodel-provider-request
- name: AgentCreateConversationRequest
  property_count: 17
  slug: pipeshub-agent-create-conversation-request
- name: AIModelFieldSchema
  property_count: 10
  slug: pipeshub-aimodel-field-schema
- name: AzureAdAuthConfig
  property_count: 2
  slug: pipeshub-azure-ad-auth-config
- name: ConnectorConfig
  property_count: 10
  slug: pipeshub-connector-config
- name: ConnectorInstance
  property_count: 19
  slug: pipeshub-connector-instance
- name: ConnectorPagination
  property_count: 4
  slug: pipeshub-connector-pagination
- name: ConnectorSchema
  property_count: 5
  slug: pipeshub-connector-schema
- name: ConnectorStats
  property_count: 2
  slug: pipeshub-connector-stats
- name: ConnectorToggleRequest
  property_count: 3
  slug: pipeshub-connector-toggle-request
- name: ConnectorType
  property_count: 13
  slug: pipeshub-connector-type
- name: Conversation
  property_count: 26
  slug: pipeshub-conversation
- name: CreateConnectorRequest
  property_count: 7
  slug: pipeshub-create-connector-request
- name: CreateConversationRequest
  property_count: 17
  slug: pipeshub-create-conversation-request
- name: CreateOAuthAppRequest
  property_count: 11
  slug: pipeshub-create-oauth-app-request
- name: CreateOAuthConfigRequest
  property_count: 3
  slug: pipeshub-create-oauth-config-request
- name: EmbeddingDownloadProgressPayload
  property_count: 8
  slug: pipeshub-embedding-download-progress-payload
- name: FilterOptions
  property_count: 1
  slug: pipeshub-filter-options
- name: GenericOAuthConfig
  property_count: 8
  slug: pipeshub-generic-oauth-config
- name: GetAIModelsProvidersResponse
  property_count: 3
  slug: pipeshub-get-aimodels-providers-response
- name: GetModelRolesResponse
  property_count: 2
  slug: pipeshub-get-model-roles-response
- name: GetModelsByTypeResponse
  property_count: 3
  slug: pipeshub-get-models-by-type-response
- name: GetRecordByIdResponseSchema
  property_count: 5
  slug: pipeshub-get-record-by-id-response-schema
- name: GetRecordContentResponseSchema
  property_count: 1
  slug: pipeshub-get-record-content-response-schema
- name: GoogleAuthConfig
  property_count: 1
  slug: pipeshub-google-auth-config
- name: InAppNotification
  property_count: 15
  slug: pipeshub-in-app-notification
- name: JobStatus
  property_count: 11
  slug: pipeshub-job-status
- name: JWKS
  property_count: 1
  slug: pipeshub-jwks
- name: KnowledgeHubNodesResponse
  property_count: 11
  slug: pipeshub-knowledge-hub-nodes-response
- name: LookupRecordResponseSchema
  property_count: 5
  slug: pipeshub-lookup-record-response-schema
- name: MetricsCollectionConfig
  property_count: 5
  slug: pipeshub-metrics-collection-config
- name: MicrosoftAuthConfig
  property_count: 2
  slug: pipeshub-microsoft-auth-config
- name: NavigateKnowledgeGraphResponseSchema
  property_count: 10
  slug: pipeshub-navigate-knowledge-graph-response-schema
- name: OAuthAppListResponse
  property_count: 2
  slug: pipeshub-oauth-app-list-response
- name: OAuthAppResponse
  property_count: 17
  slug: pipeshub-oauth-app-response
- name: OAuthConfig
  property_count: 9
  slug: pipeshub-oauth-config
- name: OAuthConsentRequest
  property_count: 7
  slug: pipeshub-oauth-consent-request
- name: OAuthExchangeRequest
  property_count: 3
  slug: pipeshub-oauth-exchange-request
- name: OAuthExchangeResponse
  property_count: 4
  slug: pipeshub-oauth-exchange-response
- name: OAuthIntrospectRequest
  property_count: 4
  slug: pipeshub-oauth-introspect-request
- name: OAuthIntrospectResponse
  property_count: 12
  slug: pipeshub-oauth-introspect-response
- name: OAuthProtectedResourceMetadata
  property_count: 5
  slug: pipeshub-oauth-protected-resource-metadata
- name: OAuthRevokeRequest
  property_count: 4
  slug: pipeshub-oauth-revoke-request
- name: OAuthScopesGroupedResponse
  property_count: 1
  slug: pipeshub-oauth-scopes-grouped-response
- name: OAuthTokenRequest
  property_count: 8
  slug: pipeshub-oauth-token-request
- name: OAuthTokenResponse
  property_count: 6
  slug: pipeshub-oauth-token-response
- name: OAuthUserInfoResponse
  property_count: 8
  slug: pipeshub-oauth-user-info-response
- name: OpenIDConfiguration
  property_count: 15
  slug: pipeshub-open-idconfiguration
- name: PrepareEmbeddingModelRequest
  property_count: 2
  slug: pipeshub-prepare-embedding-model-request
- name: Record
  property_count: 32
  slug: pipeshub-record
- name: RegenerateOAuthAppSecretResponse
  property_count: 3
  slug: pipeshub-regenerate-oauth-app-secret-response
- name: ResyncConnectorRequestBody
  property_count: 2
  slug: pipeshub-resync-connector-request-body
- name: SaveConnectorFiltersRequest
  property_count: 1
  slug: pipeshub-save-connector-filters-request
- name: ScheduleConfig
  property_count: 0
  slug: pipeshub-schedule-config
- name: SpeakRequest
  property_count: 4
  slug: pipeshub-speak-request
- name: SpeechCapabilitiesResponse
  property_count: 2
  slug: pipeshub-speech-capabilities-response
- name: SSOAuthConfig
  property_count: 5
  slug: pipeshub-ssoauth-config
- name: TranscriptionResponse
  property_count: 3
  slug: pipeshub-transcription-response
- name: UpdateAIModelProviderRequest
  property_count: 6
  slug: pipeshub-update-aimodel-provider-request
- name: UpdateConnectorAuthRequest
  property_count: 2
  slug: pipeshub-update-connector-auth-request
- name: UpdateConnectorConfigRequest
  property_count: 4
  slug: pipeshub-update-connector-config-request
- name: UpdateConnectorFiltersSyncRequest
  property_count: 3
  slug: pipeshub-update-connector-filters-sync-request
- name: UpdateConnectorNameRequest
  property_count: 1
  slug: pipeshub-update-connector-name-request
- name: UpdateModelRolesRequest
  property_count: 1
  slug: pipeshub-update-model-roles-request
- name: UpdateModelRolesResponse
  property_count: 3
  slug: pipeshub-update-model-roles-response
- name: UpdateOAuthAppRequest
  property_count: 10
  slug: pipeshub-update-oauth-app-request
jsonld:
- class_count: 120
  name: Pipeshub Context
  property_count: 279
  slug: pipeshub-context
layout: provider
mcp_servers:
- description: PipesHub exposes a remote MCP endpoint over Streamable HTTP at {PIPESHUB_INSTANCE_URL}/mcp ("no local npm packages or stdio processes needed"), plus an optional local stdio bridge published as the npm
  name: PipesHub MCP Server
  slug: pipeshub-mcp-server
modified: '2026-10-09'
name: PipesHub
nav: Providers
network: true
overview: 'PipesHub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including Agents API, AI Models Providers API, Authentication Configuration API, and 48 more. Tagged areas include Company, Artificial Intelligence, Enterprise Search, AI Agents, and Open Source.


  The PipesHub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  PipesHub''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 53 more developer resources.'
plans:
- name: PipesHub Plans Pricing
  plan_count: 2
  slug: pipeshub-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: PipesHub Rate Limits
  slug: pipeshub-rate-limits
rules:
- authorship: provider
  effective_rule_count: 44
  extends:
  - spectral:oas
  name: PipesHub — pipeshub ai rules
  rule_count: 3
  severity_counts:
    error: 8
    hint: 1
    info: 0
    warn: 8
  slug: pipeshub-pipeshub-ai-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: PipesHub API Rules
  rule_count: 71
  severity_counts:
    error: 44
    hint: 0
    info: 5
    warn: 22
  slug: pipeshub-rules
scopes:
- name: PipesHub Scopes
  scope_count: 43
  slug: pipeshub-scopes
  summary_line: 43 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 67.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 61.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.98
  coverage:
    artifact_dirs: 46
    catalog_earned: 75.8
    catalog_earned_first_party: 8.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 41.7
    contract_quality: 72.5
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 67.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 51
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
    score: 33.3
screenshot: https://apis.io/screenshots/pipeshub/pipeshub-2026-10-11T112606.png
security:
- kind: authentication
  name: PipesHub Authentication
  slug: pipeshub-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: PipesHub Domain Security
  slug: pipeshub-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: ask-a-cited-question
  slug: pipeshub-ask-a-cited-question
  url: https://artifacts.apis.io/pipeshub/skills/pipeshub-ask-a-cited-question.md
- name: browse-the-knowledge-graph
  slug: pipeshub-browse-the-knowledge-graph
  url: https://artifacts.apis.io/pipeshub/skills/pipeshub-browse-the-knowledge-graph.md
- name: chat-with-an-agent
  slug: pipeshub-chat-with-an-agent
  url: https://artifacts.apis.io/pipeshub/skills/pipeshub-chat-with-an-agent.md
- name: find-and-read-a-document
  slug: pipeshub-find-and-read-a-document
  url: https://artifacts.apis.io/pipeshub/skills/pipeshub-find-and-read-a-document.md
slug: pipeshub
tags:
- Company
- Artificial Intelligence
- Enterprise Search
- AI Agents
- Open Source
- Knowledge Management
- Workplace AI
website: https://pipeshub.com/
---
