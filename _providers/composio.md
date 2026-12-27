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
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 3
  name: Composio Agentic Access
  operation_count: 107
  slug: composio-agentic-access
  summary_line: 107 operations · 58 acting · 3 human-in-the-loop
api_count: 3
apis:
- baseURL: https://backend.composio.dev/api/v3
  baseurl_source: declared
  description: Authentication configuration management
  name: Composio Auth Configs API
  phrasing_intents:
  - id: listAuthConfigs
    intent: List auth configs (legacy endpoint)
    question: What does the older authConfigs list endpoint return?
  - id: createAuthConfig
    intent: Create an auth config with credentials
    question: How do I create an auth config with my own client ID and secret?
  - id: postAuthConfigs
    intent: Create a custom auth config for a toolkit
    question: How do I use my own OAuth client ID and secret instead of Composio's?
  - id: getAuthConfigs
    intent: List authentication configurations
    question: Which OAuth and API key configs exist for my toolkits?
  - id: getAuthConfigsByNanoid
    intent: Get an authentication configuration
    question: What credentials are stored in a specific auth config?
  - id: patchAuthConfigsByNanoid
    intent: Update an authentication configuration
    question: How do I rotate the credentials in an existing auth config?
  - id: deleteAuthConfigsByNanoid
    intent: Delete an authentication configuration
    question: Can I delete an auth config I no longer use?
  - id: patchAuthConfigsByNanoidByStatus
    intent: Enable or disable an auth config
    question: How do I temporarily disable an auth config without deleting it?
  phrasing_ops: 8
  slug: composio-auth-configs-api
- baseURL: https://backend.composio.dev/api/v3
  baseurl_source: declared
  description: Authentication related endpoints
  name: Composio Authentication API
  phrasing_intents:
  - id: getAuthSessionInfo
    intent: Get my current session and access details
    question: Which project and organization is my current session authenticated against?
  - id: postAuthSessionLogout
    intent: Sign myself out of the application
    question: How do I log myself out of the application?
  phrasing_ops: 2
  slug: composio-authentication-api
- baseURL: https://backend.composio.dev/api/v3
  baseurl_source: declared
  description: CLI integration endpoints
  name: Composio CLI API
  phrasing_intents:
  - id: postCliCodactFailures
    intent: Report a CLI codact failure
    question: How do I send a codact failure from my CLI to Composio?
  phrasing_ops: 1
  slug: composio-cli-api
- baseURL: https://backend.composio.dev/api/v3
  baseurl_source: declared
  description: The CLI Authentication API from Composio — 2 operation(s) for cli authentication.
  name: Composio CLI Authentication API
  phrasing_intents:
  - id: postCliCreateSession
    intent: Start a CLI authentication session
    question: How do I get a 6-digit code to authenticate my CLI?
  - id: getCliGetSession
    intent: Check a CLI session's status
    question: Has my CLI session been linked yet?
  phrasing_ops: 2
  slug: composio-cli-authentication-api
- baseURL: https://backend.composio.dev/api/v3
  baseurl_source: declared
  description: Connected account management
  name: Composio Connected Accounts API
  phrasing_intents:
  - id: listConnectedAccounts
    intent: List authenticated connections to third-party apps
    question: Which third-party apps have my users authenticated with?
  - id: createConnectedAccount
    intent: Connect a user to an app (legacy)
    question: How do I start an OAuth flow to connect a user to a third-party app?
  - id: getConnectedAccount
    intent: Get a connected account
    question: How do I see details of one connected account?
  - id: deleteConnectedAccount
    intent: Remove a connected account by its ID
    question: Can I permanently remove a connection using its connectedAccountId?
  - id: getConnectedAccounts
    intent: List connected accounts
    question: Which users have connected their Gmail or Slack accounts to my project?
  - id: postConnectedAccounts
    intent: Connect an external account for a user
    question: How do I connect a user's Gmail account to my app through OAuth?
  - id: getConnectedAccountsByNanoid
    intent: Get a connected account by nanoid
    question: What auth config and status does a connected account have?
  - id: deleteConnectedAccountsByNanoid
    intent: Delete a connected account
    question: How do I disconnect a user's account from my app?
  phrasing_ops: 12
  slug: composio-connected-accounts-api
- baseURL: https://backend.composio.dev/api/v3
  baseurl_source: declared
  description: File management
  name: Composio Files API
  phrasing_intents:
  - id: getFilesList
    intent: List files in my project
    question: Which files have been processed in my project?
  - id: postFilesUploadRequest
    intent: Get a presigned URL to upload a file
    question: How do I upload a file to S3 through an app?
  phrasing_ops: 2
  slug: composio-files-api
- baseURL: https://backend.composio.dev/api/v3
  baseurl_source: declared
  description: Logging and monitoring
  name: Composio Logs API
  phrasing_intents:
  - id: postInternalTriggerLogs
    intent: Search trigger event logs
    question: How do I see the trigger events that ran in my workspace?
  - id: getInternalTriggerLogById
    intent: Get a trigger event log
    question: What happened in a specific trigger event?
  - id: postInternalActionExecutionLogs
    intent: Search action execution logs
    question: How do I see the actions my agents executed?
  - id: getInternalActionExecutionFields
    intent: List fields available for action logs
    question: Which fields can I filter action execution logs by?
  - id: getInternalActionExecutionLogById
    intent: Get an action execution log
    question: What did a specific action execution return?
  phrasing_ops: 5
  slug: composio-logs-api
- baseURL: https://backend.composio.dev/api/v3
  baseurl_source: declared
  description: MCP server management
  name: Composio MCP API
  phrasing_intents:
  - id: getMcpServers
    intent: List MCP servers
    question: Which MCP servers exist in my project?
  - id: postMcpServers
    intent: Create an MCP server
    question: How do I create an MCP server that connects to my apps?
  - id: postMcpServersCustom
    intent: Create an MCP server for several apps
    question: Can one MCP server connect to multiple applications at once?
  - id: postMcpServersGenerate
    intent: Generate a connection URL for an MCP server
    question: How do I get a connection URL for one of my existing MCP servers?
  - id: getMcpById
    intent: Get an MCP server's details
    question: What apps and tools is a particular MCP server configured with?
  - id: patchMcpById
    intent: Update an MCP server's configuration
    question: Can I rename an existing MCP server?
  - id: deleteMcpById
    intent: Delete an MCP server
    question: How do I remove an MCP server I no longer use?
  - id: getMcpAppByAppKey
    intent: List MCP servers for an app
    question: Which MCP servers have access to a particular app?
  phrasing_ops: 11
  slug: composio-mcp-api
- baseURL: https://backend.composio.dev/api/v3
  baseurl_source: declared
  description: Endpoints to help with migration from v1 to v3
  name: Composio Migration API
  phrasing_intents:
  - id: getMigrationGetNanoid
    intent: Convert a legacy UUID to a NanoId
    question: How do I turn an old UUID into a NanoId for v3?
  phrasing_ops: 1
  slug: composio-migration-api
- baseURL: https://backend.composio.dev/api/v3
  baseurl_source: declared
  description: The Organization Management API from Composio — 5 operation(s) for organization management.
  name: Composio Organization Management API
  phrasing_intents:
  - id: getOrgConsumerConnectedToolkits
    intent: List toolkits a consumer user has connected
    question: Which toolkits has a particular user connected to their account?
  phrasing_ops: 1
  slug: composio-organization-management-api
- baseURL: https://backend.composio.dev/api/v3
  baseurl_source: declared
  description: The Projects API from Composio — 6 operation(s) for projects.
  name: Composio Projects API
  phrasing_intents:
  - id: getOrgProjectConfig
    intent: Get the organization's project settings
    question: What 2FA and secret key masking settings does my organization have for projects?
  - id: patchOrgProjectConfig
    intent: Update the organization's project settings
    question: How do I turn on 2FA for all projects in my organization?
  - id: postOrgOwnerProjectNew
    intent: Create a new project
    question: How do I create a separate project for staging?
  - id: getOrgOwnerProjectList
    intent: List all projects in the organization
    question: Which projects exist in my organization?
  - id: getOrgOwnerProjectByNanoId
    intent: Get a project's details
    question: What are the webhook URLs and secrets for a specific project?
  - id: deleteOrgOwnerProjectByNanoId
    intent: Delete a project
    question: How do I delete a project I no longer use?
  - id: postOrgOwnerProjectByNanoIdRegenerateApiKey
    intent: Regenerate a project's API key
    question: How do I rotate the API key for a project?
  - id: postOrgConsumerProjectResolve
    intent: Get or create the consumer project
    question: How do I find my organization's consumer project?
  phrasing_ops: 8
  slug: composio-projects-api
- baseURL: https://backend.composio.dev/api/v3
  baseurl_source: declared
  description: (Labs) Tool router endpoints
  name: Composio Tool Router API
  phrasing_intents:
  - id: createSession
    intent: Create a tool router session (legacy)
    question: How do I create a tool router session with a connected account?
  - id: postLabsToolRouterSession
    intent: Create a tool router session (legacy)
    question: How do I create a tool router session for testing tool routing logic?
  - id: postToolRouterSession
    intent: Create a Tool Router session
    question: How do I start a new session for testing agent tool routing?
  - id: postToolRouterSessionBySessionIdExecute
    intent: Execute a tool in a tool router session
    question: How do I run a specific tool inside a tool router session?
  - id: postToolRouterSessionBySessionIdExecuteMeta
    intent: Execute a meta tool in a tool router session
    question: How do I run a COMPOSIO_* meta tool in a session?
  - id: getToolRouterSessionBySessionId
    intent: Get a tool router session
    question: What toolkit configuration does a tool router session have?
  - id: patchToolRouterSessionBySessionId
    intent: Update a Tool Router session
    question: How do I change the toolkits a live Tool Router session allows?
  - id: postToolRouterSessionBySessionIdLink
    intent: Start an OAuth link for a toolkit
    question: How do I connect an account to a toolkit in a session?
  phrasing_ops: 16
  slug: composio-tool-router-api
- baseURL: https://backend.composio.dev/api/v3
  baseurl_source: declared
  description: Toolkit and tool management
  name: Composio Toolkits API
  phrasing_intents:
  - id: listToolkits
    intent: List available application toolkits
    question: Which application toolkits can I integrate with?
  - id: getToolkit
    intent: Get a toolkit's details
    question: What tools and auth does a specific application toolkit include?
  - id: getToolkits
    intent: List the latest toolkits available to my project
    question: Which external service toolkits are available to my project right now?
  - id: getToolkitsCategories
    intent: List the toolkit categories
    question: What categories are toolkits grouped into?
  - id: getToolkitsBySlug
    intent: Get a toolkit's details by slug
    question: What tools and authentication does a particular toolkit provide?
  - id: postToolkitsMulti
    intent: Fetch several toolkits by slug
    question: Can I fetch multiple toolkits in one request by their slugs?
  - id: getToolkitsChangelog
    intent: Get the last 10 toolkit version changelogs
    question: What changed in the last 10 versions of every toolkit?
  phrasing_ops: 7
  slug: composio-toolkits-api
- baseURL: https://backend.composio.dev/api/v3
  baseurl_source: declared
  description: Tool execution endpoints
  name: Composio Tools API
  phrasing_intents:
  - id: listTools
    intent: List tools (legacy endpoint)
    question: Is there an older /tools list endpoint that filters by toolkit?
  - id: executeTool
    intent: Execute a tool action by ID
    question: How do I run a tool action on behalf of a connected user?
  - id: getTools
    intent: List available tools
    question: Which tools are available to connect to?
  - id: getToolsEnum
    intent: Get the list of tool slugs
    question: What tool slugs can I use in the execute endpoint?
  - id: getToolsByToolSlug
    intent: Get a tool's details by slug
    question: What input and output does a particular tool expect?
  - id: postToolsExecuteByToolSlug
    intent: Execute a tool with structured arguments
    question: How do I call a tool with specific arguments?
  - id: postToolsExecuteByToolSlugInput
    intent: Generate tool arguments from natural language
    question: Can an LLM turn a plain-language request into a tool's structured arguments?
  - id: postToolsExecuteProxy
    intent: Proxy an HTTP request to a third-party API
    question: How do I call an external API using a connected account's credentials?
  phrasing_ops: 8
  slug: composio-tools-api
- baseURL: https://backend.composio.dev/api/v3
  baseurl_source: declared
  description: Trigger management and execution
  name: Composio Triggers API
  phrasing_intents:
  - id: listTriggers
    intent: List webhook subscriptions
    question: Which webhook subscriptions are set up for a connected application?
  - id: createTrigger
    intent: Set up a webhook subscription
    question: How do I subscribe to event notifications from a connected application?
  - id: getCliRealtimeCredentials
    intent: Get Pusher credentials for CLI realtime events
    question: Where do I get the Pusher key and project ID the CLI needs for realtime trigger events?
  - id: postCliRealtimeAuth
    intent: Authenticate the CLI Pusher channel
    question: How does the CLI authenticate access to its private Pusher channel?
  - id: postTriggerInstancesBySlugUpsert
    intent: Create or update a trigger instance
    question: How do I create a trigger instance that listens for events from an external service?
  - id: getTriggerInstancesActive
    intent: List active trigger instances
    question: Which triggers are currently active in my project?
  - id: deleteTriggerInstancesManageByTriggerId
    intent: Permanently delete a trigger
    question: How do I permanently remove a trigger so it stops listening for events?
  - id: patchTriggerInstancesManageByTriggerId
    intent: Enable or disable a trigger
    question: How do I temporarily pause a trigger without deleting it?
  phrasing_ops: 11
  slug: composio-triggers-api
- baseURL: https://backend.composio.dev/api/v3
  baseurl_source: declared
  description: Per-OAuth-app webhook ingress endpoints. Inbound URLs the provider posts to, plus signing secret storage and verification.
  name: Composio Webhook Endpoints API
  phrasing_intents:
  - id: postWebhookEndpoints
    intent: Create a shared webhook endpoint
    question: How do I get the webhook URL for my OAuth app?
  - id: getWebhookEndpoints
    intent: List webhook endpoints for a toolkit
    question: Which webhook endpoints exist for my project?
  - id: getWebhookEndpointsByNanoId
    intent: Get a webhook endpoint
    question: What URL and settings does a webhook endpoint have?
  - id: postWebhookEndpointsByNanoId
    intent: Replace a webhook endpoint's configuration
    question: How do I fully replace a webhook endpoint's setup fields?
  - id: patchWebhookEndpointsByNanoId
    intent: Update a webhook endpoint's secrets
    question: How do I rotate the signing secret on an existing endpoint?
  phrasing_ops: 5
  slug: composio-webhook-endpoints-api
- baseURL: https://backend.composio.dev/api/v3
  baseurl_source: declared
  description: Webhook delivery subscriptions. Outbound URLs Composio posts trigger events to, plus signing secret rotation and event-type filters.
  name: Composio Webhook Subscriptions API
  phrasing_intents:
  - id: postWebhookSubscriptions
    intent: Subscribe a URL to webhook events
    question: How do I start receiving webhook events for my project?
  - id: getWebhookSubscriptions
    intent: List webhook subscriptions
    question: Which webhook URL is my project subscribed to?
  - id: getWebhookSubscriptionsById
    intent: Get a webhook subscription
    question: What URL and events does a particular webhook subscription use?
  - id: patchWebhookSubscriptionsById
    intent: Update a webhook subscription
    question: Can I change the URL a webhook subscription posts to?
  - id: deleteWebhookSubscriptionsById
    intent: Delete a webhook subscription
    question: How do I stop receiving webhook events for good?
  - id: postWebhookSubscriptionsByIdRotateSecret
    intent: Rotate a webhook subscription's signing secret
    question: How do I rotate the signing secret on a webhook subscription?
  - id: getWebhookSubscriptionsEventTypes
    intent: List webhook event types
    question: Which event types can I subscribe to?
  phrasing_ops: 7
  slug: composio-webhook-subscriptions-api
- baseURL: https://backend.composio.dev
  baseurl_source: declared
  description: API key management
  name: Composio API Keys API
  slug: composio-api-keys-api
- baseURL: https://backend.composio.dev
  baseurl_source: declared
  description: Organization management
  name: Composio Organization API
  slug: composio-organization-api
arazzos:
- description: Create an auth config for a toolkit, open a connection, and poll until it becomes active.
  name: Composio Connect an Account via a New Auth Config
  slug: composio-connect-account-via-auth-config-workflow
- description: Find a user's active trigger by name and disable it.
  name: Composio Disable an Active Trigger
  slug: composio-disable-active-trigger-workflow
- description: Browse toolkits, list the tools they expose, and execute one tool for a user.
  name: Composio Discover and Execute a Tool
  slug: composio-discover-and-execute-tool-workflow
- description: Resolve a user's active connected account for a toolkit and execute a tool against it.
  name: Composio Execute a Tool on a User's Connected Account
  slug: composio-execute-tool-on-connected-account-workflow
- description: Pick an existing auth config and mint a hosted OAuth link for a user, then wait for the account to connect.
  name: Composio Generate a Hosted Auth Link
  slug: composio-hosted-auth-link-workflow
- description: Turn a plain-English instruction into tool arguments and execute the tool.
  name: Composio Natural Language Tool Execution
  slug: composio-natural-language-tool-execution-workflow
- description: Create an auth config, stand up an MCP server bound to it, and create a per-user MCP instance.
  name: Composio Provision an MCP Server
  slug: composio-provision-mcp-server-workflow
- description: Detect an expired connected account and refresh its authentication, then confirm it is active again.
  name: Composio Refresh a Connected Account
  slug: composio-refresh-connected-account-workflow
- description: Discover a trigger type, create a trigger instance on a connected account, and confirm it is active.
  name: Composio Set Up a Trigger
  slug: composio-setup-trigger-workflow
- description: Open a tool router session, inspect its toolkits, and mint an auth link for an unconnected toolkit.
  name: Composio Tool Router Connect a Toolkit
  slug: composio-tool-router-connect-toolkit-workflow
- description: Open a tool router session, search for a tool by use case, and execute it.
  name: Composio Tool Router Session
  slug: composio-tool-router-session-workflow
artifact_total: 145
asyncapis:
- description: ''
  name: Composio Webhooks
  slug: composio-webhooks
collections:
- collection_type: postman
  name: Composio Platform API
  slug: postman-composio-openapi-original
- collection_type: open
  name: Composio Platform Account Management API
  slug: open-composio-account-management-api
- collection_type: open
  name: Composio Platform Account Management AI API
  slug: open-composio-ai-api
- collection_type: open
  name: Composio Platform Account Management API Keys API
  slug: open-composio-api-keys-api
- collection_type: open
  name: Composio Platform Account Management Applications API
  slug: open-composio-applications-api
- collection_type: open
  name: Composio Platform Account Management Auth Configs API
  slug: open-composio-auth-configs-api
- collection_type: open
  name: Composio Platform Account Management Authentication API
  slug: open-composio-authentication-api
- collection_type: open
  name: Composio Platform Account Management Categories API
  slug: open-composio-categories-api
- collection_type: open
  name: Composio Platform Account Management CLI API
  slug: open-composio-cli-api
- collection_type: open
  name: Composio Platform Account Management CLI Authentication API
  slug: open-composio-cli-authentication-api
- collection_type: open
  name: Composio Platform Account Management Configuration API
  slug: open-composio-configuration-api
- collection_type: open
  name: Composio Platform Account Management Connected Accounts API
  slug: open-composio-connected-accounts-api
- collection_type: open
  name: Composio Platform Account Management Custom API
  slug: open-composio-custom-api
- collection_type: open
  name: Composio Platform Account Management Execution API
  slug: open-composio-execution-api
- collection_type: open
  name: Composio Platform Account Management Files API
  slug: open-composio-files-api
- collection_type: open
  name: Composio Platform Account Management Instances API
  slug: open-composio-instances-api
- collection_type: open
  name: Composio Platform Account Management Integration API
  slug: open-composio-integration-api
- collection_type: open
  name: Composio Platform Account Management Logs API
  slug: open-composio-logs-api
- collection_type: open
  name: Composio Platform Account Management MCP API
  slug: open-composio-mcp-api
- collection_type: open
  name: Composio Platform Account Management Migration API
  slug: open-composio-migration-api
- collection_type: open
  name: Composio Platform Account Management Natural Language Processing API
  slug: open-composio-natural-language-processing-api
- collection_type: open
  name: Composio Platform API
  slug: open-composio-openapi-original
- collection_type: open
  name: Composio Platform Account Management Organization API
  slug: open-composio-organization-api
- collection_type: open
  name: Composio Platform Account Management Organization Management API
  slug: open-composio-organization-management-api
- collection_type: open
  name: Composio Platform Account Management Projects API
  slug: open-composio-projects-api
- collection_type: open
  name: Composio Platform Account Management Proxy API
  slug: open-composio-proxy-api
- collection_type: open
  name: Composio Platform Account Management Realtime API
  slug: open-composio-realtime-api
- collection_type: open
  name: Composio Platform Account Management Servers API
  slug: open-composio-servers-api
- collection_type: open
  name: Composio Platform Account Management Session API
  slug: open-composio-session-api
- collection_type: open
  name: Composio Platform Account Management Tool Router API
  slug: open-composio-tool-router-api
- collection_type: open
  name: Composio Platform Account Management Toolkits API
  slug: open-composio-toolkits-api
- collection_type: open
  name: Composio Platform Account Management Tools API
  slug: open-composio-tools-api
- collection_type: open
  name: Composio Platform Account Management Triggers API
  slug: open-composio-triggers-api
- collection_type: open
  name: Composio Platform Account Management Upload API
  slug: open-composio-upload-api
- collection_type: open
  name: Composio Platform Account Management URL Generation API
  slug: open-composio-url-generation-api
- collection_type: open
  name: Composio Platform Account Management User API
  slug: open-composio-user-api
- collection_type: open
  name: Composio Platform Account Management UUID Conversion API
  slug: open-composio-uuid-conversion-api
- collection_type: open
  name: Composio Platform Account Management Webhook Endpoints API
  slug: open-composio-webhook-endpoints-api
- collection_type: open
  name: Composio Platform Account Management Webhook Subscriptions API
  slug: open-composio-webhook-subscriptions-api
- collection_type: open
  name: Composio Platform Account Management x-internal API
  slug: open-composio-x-internal-api
common:
- group: design
  href: https://artifacts.apis.io/composio/rules/composio-rules.yml
  title: ''
  type: Spectral
  url: rules/composio-rules.yml
- group: design
  href: https://artifacts.apis.io/composio/rules/composio-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/composio-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/composio/vocabulary/composio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/composio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/composio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/composio/asyncapi/composio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/composio-webhooks.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.composio.dev/docs/changelog
- group: other
  href: https://artifacts.apis.io/composio/hosts/composio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/composio-hosts.yml
- group: build
  href: https://artifacts.apis.io/composio/integrations/composio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/composio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/composio/vendors/composio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/composio-vendors.yml
- group: build
  href: https://artifacts.apis.io/composio/packages/composio-packages.yml
  title: ''
  type: SDKs
  url: packages/composio-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.composio.dev/?cta_placement=home-enterprise-trust-center
- group: operate
  title: ''
  type: Support
  url: https://composio.dev/support
- group: start
  title: ''
  type: SignUp
  url: https://login.composio.dev/sign-up?state=Fe26.2%2A1%2A7e82d8e970aa3fda0eeb4242c172a4ea579037731928c16a4b0e72b892b4c369%2ADBtAWtJ5UwPqmX26VMeroQ%2AAT4Kze2Y7GKqeQprH0KvsLlY6-M5Zd6V2Tkarxj0qouBywkmhX_aI70G4Kc233MOeU4FY9MJYk9Q9745raoJz95tnONBWwx1CoA_0qm7lHFzNG_hxtxYjRvn1AEYEgRB4iaFN613ouRS-lc6wc4KPPiy9fLg_vDny_dxjhRN5zAULOAmb6Db-RZ5yURIM6RcVN5a6fYdlRYu7cHtcH302w%2A1796705363452%2A0ead58a810666759a42b6f148c37f36128cd040a292d3ce8a51894ba0641b985%2A5NKTCK2n8KS_YRFS-nBk_Ar-zanHJmXhvdNUheoB4Fk~2&redirect_uri=https%3A%2F%2Fdashboard.composio.dev%2Fauth%2Fcallback&authorization_session_id=01M99Z5ZTKRP4CPMQE0JXE427P
- group: agent
  href: https://artifacts.apis.io/composio/mcp/composio-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/composio-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/composio/plans/composio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/composio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/composio/rate-limits/composio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/composio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/composio/finops/composio-finops.yml
  title: ''
  type: FinOps
  url: finops/composio-finops.yml
- group: other
  href: https://artifacts.apis.io/composio/capabilities/composio-capability-edges.yml
  title: Composio Business Capability Map
  type: CapabilityMap
  url: capabilities/composio-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/composio/vendor-facets/composio-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/composio-vendor-facets.yml
- group: company
  title: ''
  type: Website
  url: https://www.composio.dev/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ComposioHQ/composio/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/ComposioHQ/composio/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/ComposioHQ/composio/blob/next/.github/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/ComposioHQ/composio/blob/next/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/ComposioHQ/composio/blob/next/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/ComposioHQ/composio/blob/next/LICENSE
- group: build
  href: https://artifacts.apis.io/composio/packages/composio-packages.yml
  title: ''
  type: Packages
  url: packages/composio-packages.yml
- group: agent
  href: https://artifacts.apis.io/composio/well-known/composio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/composio-well-known.yml
- group: agent
  href: https://artifacts.apis.io/composio/mcp/composio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/composio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/composio/llms/composio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/composio-llms.txt
- group: agent
  href: https://artifacts.apis.io/composio/llms/composio-llms-full.txt
  title: ''
  type: LLMsTxt
  url: llms/composio-llms-full.txt
- group: other
  href: https://artifacts.apis.io/composio/overlays/composio-openapi-original-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/composio-openapi-original-overlay.yaml
- group: design
  href: https://artifacts.apis.io/composio/conformance/composio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/composio-conformance.yml
- group: design
  href: https://artifacts.apis.io/composio/errors/composio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/composio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/composio/lifecycle/composio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/composio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/composio/conventions/composio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/composio-conventions.yml
- group: operate
  href: https://artifacts.apis.io/composio/changelog/composio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/composio-changelog.yml
- group: build
  href: https://artifacts.apis.io/composio/cli/composio-cli.yml
  title: ''
  type: CLI
  url: cli/composio-cli.yml
- group: design
  href: https://artifacts.apis.io/composio/data-model/composio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/composio-data-model.yml
- group: agent
  href: https://artifacts.apis.io/composio/agentic-access/composio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/composio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/composio/security/composio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/composio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/composio/security/composio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/composio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/composio/authentication/composio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/composio-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/composio/overview
- group: design
  href: https://artifacts.apis.io/composio/arazzo/composio-connect-account-via-auth-config-workflow.yml
  title: Composio Connect an Account via a New Auth Config
  type: Arazzo
  url: arazzo/composio-connect-account-via-auth-config-workflow.yml
- group: design
  href: https://artifacts.apis.io/composio/arazzo/composio-disable-active-trigger-workflow.yml
  title: Composio Disable an Active Trigger
  type: Arazzo
  url: arazzo/composio-disable-active-trigger-workflow.yml
- group: design
  href: https://artifacts.apis.io/composio/arazzo/composio-discover-and-execute-tool-workflow.yml
  title: Composio Discover and Execute a Tool
  type: Arazzo
  url: arazzo/composio-discover-and-execute-tool-workflow.yml
- group: design
  href: https://artifacts.apis.io/composio/arazzo/composio-execute-tool-on-connected-account-workflow.yml
  title: Composio Execute a Tool on a User's Connected Account
  type: Arazzo
  url: arazzo/composio-execute-tool-on-connected-account-workflow.yml
- group: design
  href: https://artifacts.apis.io/composio/arazzo/composio-hosted-auth-link-workflow.yml
  title: Composio Generate a Hosted Auth Link
  type: Arazzo
  url: arazzo/composio-hosted-auth-link-workflow.yml
- group: design
  href: https://artifacts.apis.io/composio/arazzo/composio-natural-language-tool-execution-workflow.yml
  title: Composio Natural Language Tool Execution
  type: Arazzo
  url: arazzo/composio-natural-language-tool-execution-workflow.yml
- group: design
  href: https://artifacts.apis.io/composio/arazzo/composio-provision-mcp-server-workflow.yml
  title: Composio Provision an MCP Server
  type: Arazzo
  url: arazzo/composio-provision-mcp-server-workflow.yml
- group: design
  href: https://artifacts.apis.io/composio/arazzo/composio-refresh-connected-account-workflow.yml
  title: Composio Refresh a Connected Account
  type: Arazzo
  url: arazzo/composio-refresh-connected-account-workflow.yml
- group: design
  href: https://artifacts.apis.io/composio/arazzo/composio-setup-trigger-workflow.yml
  title: Composio Set Up a Trigger
  type: Arazzo
  url: arazzo/composio-setup-trigger-workflow.yml
- group: design
  href: https://artifacts.apis.io/composio/arazzo/composio-tool-router-connect-toolkit-workflow.yml
  title: Composio Tool Router Connect a Toolkit
  type: Arazzo
  url: arazzo/composio-tool-router-connect-toolkit-workflow.yml
- group: design
  href: https://artifacts.apis.io/composio/arazzo/composio-tool-router-session-workflow.yml
  title: Composio Tool Router Session
  type: Arazzo
  url: arazzo/composio-tool-router-session-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/composiohq
- group: start
  title: ''
  type: Portal
  url: https://app.composio.dev/dashboard
- group: docs
  title: ''
  type: Documentation
  url: https://docs.composio.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.composio.dev/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.composio.dev/reference
- group: docs
  title: ''
  type: OpenAPI
  url: https://backend.composio.dev/api/v3/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://composio.dev/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.composio.dev
- group: commercial
  title: ''
  type: Pricing
  url: https://composio.dev/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.composio.dev/docs/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://composio.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://composio.dev/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ComposioHQ
- group: build
  title: ''
  type: GitHubRepo
  url: https://github.com/ComposioHQ/composio
- group: build
  title: ''
  type: Python SDK
  url: https://github.com/ComposioHQ/composio
- group: build
  title: ''
  type: Node.js SDK
  url: https://www.npmjs.com/package/@composio/client
- group: start
  title: ''
  type: Signup
  url: https://app.composio.dev/dashboard
- group: start
  title: ''
  type: Agent Sign Up
  url: https://agents.composio.dev
- group: build
  title: ''
  type: Toolkits Catalog
  url: https://composio.dev/toolkits
- group: design
  href: https://artifacts.apis.io/composio/json-ld/composio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/composio-context.jsonld
- group: docs
  href: https://artifacts.apis.io/composio/json-schema/composio-tool-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/composio-tool-schema.json
- group: docs
  href: https://artifacts.apis.io/composio/json-schema/composio-toolkit-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/composio-toolkit-schema.json
- group: docs
  href: https://artifacts.apis.io/composio/json-schema/composio-connected-account-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/composio-connected-account-schema.json
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.composio.dev/llms.txt
- group: commercial
  href: https://artifacts.apis.io/composio/terms/composio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/composio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/composio/privacy/composio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/composio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/composio/eligibility/composio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/composio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/composio/ai-preferences/composio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/composio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/composio/data-license/composio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/composio-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/composiohq/awesome-claude-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/composiohq/composio
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/composiohq/composio-mcp-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/composiohq/composio-plugin-openai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/composiohq/plugins
created: '2026-03-03'
description: Composio is an agent execution platform that bridges AI decision-making and real-world action across 1000+ apps through just-in-time tool calls, secure delegated auth, sandboxed environments, an MCP gateway, parallel execution, and context-aware sessions. Developers get managed OAuth, a tool router for runtime tool discovery, webhook triggers, and a CLI so agents turn intent into action without custom integration work.
examples:
- key_count: 6
  name: Composio Patchauthconfigsbynanoid Example
  slug: composio-patchauthconfigsbynanoid-example
- key_count: 6
  name: Composio Patchconnectedaccountsbynanoid Example
  slug: composio-patchconnectedaccountsbynanoid-example
- key_count: 6
  name: Composio Patchmcpbyid Example
  slug: composio-patchmcpbyid-example
- key_count: 6
  name: Composio Patchorgprojectconfig Example
  slug: composio-patchorgprojectconfig-example
- key_count: 6
  name: Composio Postclicodactfailures Example
  slug: composio-postclicodactfailures-example
- key_count: 6
  name: Composio Postfilesuploadrequest Example
  slug: composio-postfilesuploadrequest-example
- key_count: 6
  name: Composio Postlabstoolroutersession Example
  slug: composio-postlabstoolroutersession-example
- key_count: 6
  name: Composio Postmcpservers Example
  slug: composio-postmcpservers-example
- key_count: 6
  name: Composio Postmcpserversbyserveridinstances Example
  slug: composio-postmcpserversbyserveridinstances-example
- key_count: 6
  name: Composio Postmcpserverscustom Example
  slug: composio-postmcpserverscustom-example
- key_count: 6
  name: Composio Postmcpserversgenerate Example
  slug: composio-postmcpserversgenerate-example
- key_count: 6
  name: Composio Postorgownerprojectnew Example
  slug: composio-postorgownerprojectnew-example
- key_count: 6
  name: Composio Posttoolroutersession Example
  slug: composio-posttoolroutersession-example
finops:
- has_sources: true
  method: derived
  name: Composio Finops
  primary_unit: subscription
  service_category: ''
  slug: composio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/composio.png
json_schemas:
- name: AuthConfigListResponse
  property_count: 1
  slug: composio-auth-config-list-response
- name: AuthConfigResponse
  property_count: 5
  slug: composio-auth-config-response
- name: AuthConfigListResponse
  property_count: 1
  slug: composio-authconfiglistresponse
- name: AuthConfigResponse
  property_count: 5
  slug: composio-authconfigresponse
- name: ConnectedAccountListResponse
  property_count: 2
  slug: composio-connected-account-list-response
- name: ConnectedAccountResponse
  property_count: 4
  slug: composio-connected-account-response
- name: Composio Connected Account
  property_count: 6
  slug: composio-connected-account
- name: ConnectedAccountListResponse
  property_count: 2
  slug: composio-connectedaccountlistresponse
- name: ConnectedAccountResponse
  property_count: 4
  slug: composio-connectedaccountresponse
- name: CreateAuthConfigRequest
  property_count: 4
  slug: composio-create-auth-config-request
- name: CreateConnectedAccountRequest
  property_count: 3
  slug: composio-create-connected-account-request
- name: CreateTriggerRequest
  property_count: 4
  slug: composio-create-trigger-request
- name: CreateAuthConfigRequest
  property_count: 4
  slug: composio-createauthconfigrequest
- name: CreateConnectedAccountRequest
  property_count: 3
  slug: composio-createconnectedaccountrequest
- name: CreateTriggerRequest
  property_count: 4
  slug: composio-createtriggerrequest
- name: DeprecatedToolkitInfo
  property_count: 1
  slug: composio-deprecated-toolkit-info
- name: DeprecatedToolkitInfo
  property_count: 1
  slug: composio-deprecatedtoolkitinfo
- name: Error
  property_count: 1
  slug: composio-error
- name: ErrorResponse
  property_count: 3
  slug: composio-errorresponse
- name: ExecuteToolRequest
  property_count: 2
  slug: composio-execute-tool-request
- name: ExecuteToolResponse
  property_count: 3
  slug: composio-execute-tool-response
- name: ExecuteToolRequest
  property_count: 2
  slug: composio-executetoolrequest
- name: ExecuteToolResponse
  property_count: 3
  slug: composio-executetoolresponse
- name: PatchConnectedAccountBody
  property_count: 3
  slug: composio-patch-connected-account-body
- name: PatchConnectedAccountBody
  property_count: 3
  slug: composio-patchconnectedaccountbody
- name: SessionResponse
  property_count: 2
  slug: composio-session-response
- name: SessionResponse
  property_count: 2
  slug: composio-sessionresponse
- name: ToolListResponse
  property_count: 2
  slug: composio-tool-list-response
- name: ToolRouterToolkitsListResponse
  property_count: 5
  slug: composio-tool-router-toolkits-list-response
- name: Composio Tool
  property_count: 6
  slug: composio-tool
- name: ToolkitListResponse
  property_count: 2
  slug: composio-toolkit-list-response
- name: ToolkitResponse
  property_count: 7
  slug: composio-toolkit-response
- name: Composio Toolkit
  property_count: 7
  slug: composio-toolkit
- name: ToolkitListResponse
  property_count: 2
  slug: composio-toolkitlistresponse
- name: ToolkitResponse
  property_count: 7
  slug: composio-toolkitresponse
- name: ToolListResponse
  property_count: 2
  slug: composio-toollistresponse
- name: ToolRouterToolkitsListResponse
  property_count: 5
  slug: composio-toolroutertoolkitslistresponse
- name: ToolsPaginated
  property_count: 5
  slug: composio-tools-paginated
- name: ToolsPaginated
  property_count: 5
  slug: composio-toolspaginated
- name: TriggerListResponse
  property_count: 1
  slug: composio-trigger-list-response
- name: TriggerResponse
  property_count: 6
  slug: composio-trigger-response
- name: TriggerListResponse
  property_count: 1
  slug: composio-triggerlistresponse
- name: TriggerResponse
  property_count: 6
  slug: composio-triggerresponse
json_structures:
- name: Composio Structure
  property_count: 0
  slug: composio-structure
jsonld:
- class_count: 0
  name: Composio Context
  property_count: 7
  slug: composio-context
layout: provider
mcp_servers:
- description: 'Composio exposes its 1000+ toolkits over the Model Context Protocol as a hosted, per-session MCP server. The recommended path is the Tool Router: create a session with `mcp: true` and read the hosted '
  name: Composio MCP Server
  slug: composio-mcp-yml
modified: '2026-06-20'
name: Composio
nav: Providers
network: true
overview: 'Composio publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Auth Configs API, Authentication API, CLI API, and 16 more. Tagged areas include AI Agents, Authentication, Integration, MCP, and OAuth.


  The Composio catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Composio''s developer surface includes support, signup flow, changelog, CLI, authentication, developer portal, documentation, and 82 more developer resources.'
plans:
- name: Composio Plans Pricing
  plan_count: 3
  slug: composio-plans-pricing
- name: Composio Price Estimates
  plan_count: 0
  slug: composio-price-estimates
random_paper: 33
rate_limits:
- limit_count: 5
  name: Composio Rate Limits
  slug: composio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Composio — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: composio-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Composio API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 5
  slug: composio-rules
score:
  band: exemplar
  composite: 75.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: base
      contribution: 0.0
      facet: open_source
      score: 70.1
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 70.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.98
  coverage:
    artifact_dirs: 53
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 71.1
    developer_ergonomics: 72.7
    discoverability: 80.0
    operational_transparency: 61.9
  open_source:
    applies: true
    score: 70.1
  previous_composite: 75.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 26.3
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/composio/composio-2026-06-20T174834.png
security:
- kind: authentication
  name: Composio Authentication
  slug: composio-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Composio Domain Security
  slug: composio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Composio Vulnerability Disclosure
  slug: composio-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: composio-create-and-execute-tool-router-session
  slug: composio-create-and-execute-tool-router-session
  url: https://artifacts.apis.io/composio/skills/composio-create-and-execute-tool-router-session.md
- name: composio-create-and-list-connected-accounts
  slug: composio-create-and-list-connected-accounts
  url: https://artifacts.apis.io/composio/skills/composio-create-and-list-connected-accounts.md
- name: composio-create-and-list-webhook-endpoints
  slug: composio-create-and-list-webhook-endpoints
  url: https://artifacts.apis.io/composio/skills/composio-create-and-list-webhook-endpoints.md
- name: composio-execute-tool
  slug: composio-execute-tool
  url: https://artifacts.apis.io/composio/skills/composio-execute-tool.md
- name: composio-manage-webhook-subscriptions
  slug: composio-manage-webhook-subscriptions
  url: https://artifacts.apis.io/composio/skills/composio-manage-webhook-subscriptions.md
slug: composio
tags:
- AI Agents
- Authentication
- Integration
- MCP
- OAuth
- Sandbox
- Tools
- Triggers
- Unified API
- Webhook
website: https://www.composio.dev/
---
