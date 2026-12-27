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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: three_quarters
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 105
  human_in_the_loop: 14
  name: Kernel Agentic Access
  operation_count: 184
  slug: kernel-agentic-access
  summary_line: 184 operations · 105 acting · 14 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Create and manage API keys for organization and project-scoped access.
  name: Kernel API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List API keys
    question: Which API keys exist in my organization?
  - id: postApiKeys
    intent: Create an API key
    question: How do I create a new API key for my project?
  - id: deleteApiKeysById
    intent: Delete an API key
    question: How do I revoke an API key?
  - id: getApiKeysById
    intent: Get an API key
    question: What are the details of a specific API key?
  - id: patchApiKeysById
    intent: Rename an API key
    question: Can I rename an existing API key?
  - id: rotateApiKey
    intent: Rotate an API key
    question: How do I rotate an API key so old calls keep working?
  phrasing_ops: 6
  slug: kernel-api-keys-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: List applications and versions.
  name: Kernel Apps API
  phrasing_intents:
  - id: getApps
    intent: List my browser apps
    question: Which browser apps have I deployed?
  phrasing_ops: 1
  slug: kernel-apps-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Read audit log records for the authenticated organization.
  name: Kernel Audit Logs API
  phrasing_intents:
  - id: getAuditLogs
    intent: Search audit logs over a time range
    question: How do I find who deleted a record in the audit log?
  - id: getAuditLogsExportChunk
    intent: Download a chunk of audit logs for archival
    question: How do I download audit logs for compliance archival?
  - id: getAuditLogExportDestinations
    intent: List audit log export destinations
    question: Where are my audit logs being exported to?
  - id: postAuditLogExportDestinations
    intent: Create an audit log export destination
    question: How do I send audit logs to my own S3 bucket?
  - id: deleteAuditLogExportDestinationsById
    intent: Delete an audit log export destination
    question: How do I stop audit logs being exported to a destination?
  - id: getAuditLogExportDestinationsById
    intent: Get one audit log export destination
    question: What role and prefix does a specific audit log export destination use?
  - id: patchAuditLogExportDestinationsById
    intent: Update an audit log export destination
    question: Can I change the prefix on an existing audit log export destination?
  - id: testAuditLogExportDestinationById
    intent: Test an audit log export destination
    question: How do I confirm an audit log export destination is writable?
  phrasing_ops: 8
  slug: kernel-audit-logs-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Control mouse, keyboard, and screen on the browser instance.
  name: Kernel Browser Computer Controls API
  phrasing_intents:
  - id: batchComputerAction
    intent: Run a sequence of computer actions on a browser
    question: How do I send several mouse and keyboard actions to a browser in one request?
  - id: clickMouse
    intent: Click the mouse at a position
    question: How do I make the browser instance click a button at a given X,Y coordinate?
  - id: readClipboard
    intent: Read the browser clipboard
    question: What text is currently on the clipboard of a browser instance?
  - id: writeClipboard
    intent: Write text to the browser clipboard
    question: How do I paste text into the browser's clipboard?
  - id: setCursor
    intent: Show or hide the mouse cursor
    question: Can I hide the cursor on a browser instance?
  - id: dragMouse
    intent: Drag the mouse along a path
    question: How do I drag the mouse from point to point on a browser?
  - id: getMousePosition
    intent: Get the mouse cursor position
    question: Where is the mouse cursor on a browser instance?
  - id: moveMouse
    intent: Move the mouse cursor
    question: How do I move the mouse cursor to a coordinate on a browser?
  phrasing_ops: 12
  slug: kernel-browser-computer-controls-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Read, write, and manage files on the browser instance.
  name: Kernel Browser Filesystem API
  phrasing_intents:
  - id: createDirectory
    intent: Create a directory in a browser session
    question: How do I create a directory inside a browser session's filesystem?
  - id: deleteDirectory
    intent: Delete a directory in a browser session
    question: How do I delete a directory from a browser session's filesystem?
  - id: deleteFile
    intent: Delete a file in a browser session
    question: How do I delete a file from a browser session's filesystem?
  - id: downloadDirZip
    intent: Download a directory as a ZIP archive
    question: How do I download a directory from a browser session as a ZIP file?
  - id: fileInfo
    intent: Get information about a file or directory
    question: What are the size, mode and owner of a file or directory in a browser session?
  - id: listFiles
    intent: List files in a directory
    question: What files are in a directory of a browser session?
  - id: movePath
    intent: Move or rename a file or directory
    question: How do I move a file or directory in a browser session?
  - id: readFile
    intent: Read a file's contents
    question: How do I read the contents of a file in a browser session?
  phrasing_ops: 15
  slug: kernel-browser-filesystem-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Stream logs from the browser instance.
  name: Kernel Browser Logs API
  phrasing_intents:
  - id: logsStream
    intent: Stream browser log files over SSE
    question: How do I stream the browser's log output in real time?
  phrasing_ops: 1
  slug: kernel-browser-logs-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Execute Playwright code against the browser instance.
  name: Kernel Browser Playwright API
  phrasing_intents:
  - id: executePlaywrightCode
    intent: Run Playwright code in a browser session
    question: How do I run a Playwright script against a browser session?
  - id: listPlaywrightExecutors
    intent: List Playwright executors in a browser
    question: Which Playwright executors are running in my browser session?
  - id: deletePlaywrightExecutor
    intent: Delete a Playwright executor
    question: How do I stop and delete a Playwright executor?
  phrasing_ops: 3
  slug: kernel-browser-playwright-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Create and manage browser pools for acquiring and releasing browsers.
  name: Kernel Browser Pools API
  phrasing_intents:
  - id: getBrowserPools
    intent: List browser pools
    question: Which browser pools are available in my project?
  - id: postBrowserPools
    intent: Create a browser pool
    question: How do I create a pool of headless browsers for my agents?
  - id: deleteBrowserPoolsByIdOrName
    intent: Delete a browser pool
    question: How do I delete a browser pool and all its browsers?
  - id: getBrowserPoolsByIdOrName
    intent: Get a browser pool
    question: What size and region is a particular browser pool?
  - id: updateBrowserPoolsByIdOrName
    intent: Update a browser pool
    question: Can I change the size or timeout of an existing browser pool?
  - id: acquireFromBrowserPoolByIdOrName
    intent: Acquire a browser from a pool
    question: How do I get a browser from a pool for my agent?
  - id: flushBrowserPoolByIdOrName
    intent: Flush idle browsers in a pool
    question: How do I destroy all idle browsers in a pool?
  - id: releaseToBrowserPoolByIdOrName
    intent: Release a browser back to a pool
    question: How do I return a browser to its pool after my agent is done?
  phrasing_ops: 8
  slug: kernel-browser-pools-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Execute and manage processes on the browser instance.
  name: Kernel Browser Processes API
  phrasing_intents:
  - id: processExec
    intent: Run a shell command synchronously in a browser session
    question: How do I run a shell command inside a browser session and wait for it to finish?
  - id: processSpawn
    intent: Start a shell command in the background of a browser session
    question: How do I start a long-running shell command in a browser session without waiting for it?
  - id: processKill
    intent: Kill a process in a browser session
    question: How do I stop a process running inside a browser session?
  - id: processResize
    intent: Resize the terminal of a browser session process
    question: How do I resize the terminal window of a process running in a browser session?
  - id: processStatus
    intent: Get the status of a process in a browser session
    question: Is a process running inside a browser session still alive?
  - id: processStdin
    intent: Write to a process's stdin in a browser session
    question: How do I send input to a process running in a browser session?
  - id: processStdoutStream
    intent: Stream a process's stdout from a browser session
    question: How do I read the output of a process running in a browser session as it happens?
  phrasing_ops: 7
  slug: kernel-browser-processes-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Record and manage browser session video replays.
  name: Kernel Browser Replays API
  phrasing_intents:
  - id: listBrowsersReplays
    intent: List replays of a browser session
    question: Which recordings exist for a browser session?
  - id: startBrowserReplayRecording
    intent: Start recording a browser session replay
    question: How do I record a browser session as a replay?
  - id: getBrowsersReplaysById
    intent: Download a browser session replay
    question: How do I download a browser session replay?
  - id: stopBrowserReplayRecording
    intent: Stop a browser session replay recording
    question: How do I stop and save a browser session replay?
  phrasing_ops: 4
  slug: kernel-browser-replays-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Stream live telemetry events from a browser session.
  name: Kernel Browser Telemetry API
  phrasing_intents:
  - id: readBrowserTelemetryEvents
    intent: Read browser session telemetry events
    question: How do I read telemetry events from a browser session?
  - id: streamBrowserTelemetry
    intent: Stream browser session telemetry events
    question: How do I stream browser telemetry events in real time?
  - id: getTelemetryDestinations
    intent: List OTLP telemetry export destinations
    question: Which OTLP destinations are available for exporting telemetry?
  - id: postTelemetryDestinations
    intent: Create an OTLP telemetry destination
    question: How do I send browser telemetry to my own OTLP collector?
  - id: deleteTelemetryDestinationByIdOrName
    intent: Delete an OTLP telemetry destination
    question: How do I stop exporting telemetry by deleting a destination?
  - id: getTelemetryDestinationByIdOrName
    intent: Get an OTLP telemetry destination
    question: How do I look up a telemetry destination by name?
  - id: patchTelemetryDestinationByIdOrName
    intent: Update an OTLP telemetry destination
    question: How do I rotate credentials on an existing telemetry destination?
  phrasing_ops: 7
  slug: kernel-browser-telemetry-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Create and manage browser sessions.
  name: Kernel Browsers API
  phrasing_intents:
  - id: getBrowsers
    intent: List browser sessions
    question: Which browser sessions are running in my project?
  - id: postBrowsers
    intent: Create a browser session
    question: How do I launch a headless browser for an action?
  - id: deleteBrowsersByIdOrName
    intent: Delete a browser session
    question: How do I stop and delete a browser session?
  - id: getBrowsersByIdOrName
    intent: Get a browser session
    question: What are the details of a specific browser session?
  - id: patchBrowsersByIdOrName
    intent: Update a browser session
    question: How do I change the proxy on a running browser session?
  - id: browserCurl
    intent: Send an HTTP request through a browser
    question: How do I make a request through a browser's network stack?
  - id: uploadExtensionsToBrowser
    intent: Upload unpacked extensions to a browser
    question: How do I load unpacked extensions into a running browser?
  - id: postMppBrowsers
    intent: Buy a browser with a machine payment
    question: How do I buy a browser session without a Kernel account?
  phrasing_ops: 8
  slug: kernel-browsers-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Configure external credential providers like 1Password.
  name: Kernel Credential Providers API
  phrasing_intents:
  - id: getCredentialProviders
    intent: List credential providers
    question: Which external credential providers are configured for my organization?
  - id: postCredentialProviders
    intent: Configure a credential provider
    question: How do I connect a password manager like 1Password as a credential provider?
  - id: deleteCredentialProvidersById
    intent: Delete a credential provider
    question: How do I remove a credential provider from my org?
  - id: getCredentialProvidersById
    intent: Get a credential provider
    question: What type and token does a specific credential provider use?
  - id: patchCredentialProvidersById
    intent: Update a credential provider
    question: Can I rotate the service account token on a credential provider?
  - id: getCredentialProviderItems
    intent: List items from a credential provider
    question: What login items does my credential provider have?
  - id: testCredentialProviderById
    intent: Test a credential provider connection
    question: Does my credential provider's token still work?
  phrasing_ops: 7
  slug: kernel-credential-providers-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Create and manage credentials for authentication.
  name: Kernel Credentials API
  phrasing_intents:
  - id: getCredentials
    intent: List credentials in the project
    question: Which login credentials are stored in my project?
  - id: postCredentials
    intent: Create a credential for a login
    question: How do I store a username and password for a website?
  - id: deleteCredentialByIdOrName
    intent: Delete a credential
    question: How do I remove a stored login credential?
  - id: getCredentialByIdOrName
    intent: Get a credential
    question: What values are stored in a credential?
  - id: patchCredentialByIdOrName
    intent: Update a credential
    question: Can I change the username stored in a credential?
  - id: getCredentialTotpCodeByIdOrName
    intent: Get the current TOTP code
    question: What is the current 2FA code for a credential?
  phrasing_ops: 6
  slug: kernel-credentials-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Create and manage app deployments and stream deployment events.
  name: Kernel Deployments API
  phrasing_intents:
  - id: getDeployments
    intent: List browser deployments
    question: Which browser deployments have I created?
  - id: postDeployments
    intent: Deploy a browser application
    question: How do I deploy a browser application to a region?
  - id: deleteDeploymentsById
    intent: Stop and delete a browser deployment
    question: How do I stop a running browser deployment?
  - id: getDeploymentsById
    intent: Get a browser deployment's status
    question: Is my browser deployment running or failed?
  - id: getDeploymentsEventsById
    intent: Stream logs for a browser deployment
    question: Can I watch a browser deployment's logs in real time?
  phrasing_ops: 5
  slug: kernel-deployments-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Create, list, retrieve, and delete browser extensions.
  name: Kernel Extensions API
  phrasing_intents:
  - id: getExtensions
    intent: List browser extensions in the project
    question: Which browser extensions are installed in my project?
  - id: postExtensions
    intent: Upload a browser extension
    question: How do I add a browser extension to my project?
  - id: getExtensionsFromChromeStore
    intent: Download an unpacked extension from the Chrome Store
    question: Can I fetch a browser extension directly from the Chrome Web Store?
  - id: deleteExtensionByIdOrName
    intent: Delete a browser extension
    question: How do I remove a browser extension from my project?
  - id: getExtensionByIdOrName
    intent: Download a browser extension as a ZIP
    question: How do I download a browser extension as a ZIP archive?
  - id: getExtensionByIdOrNameMetadata
    intent: Get a browser extension's metadata
    question: What size and timestamps does a browser extension have?
  phrasing_ops: 6
  slug: kernel-extensions-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Invoke actions and stream or query invocation status and events.
  name: Kernel Invocations API
  phrasing_intents:
  - id: getInvocations
    intent: List browser invocations
    question: Which browser invocations have failed for my app?
  - id: postInvocations
    intent: Invoke a browser action
    question: How do I run a browser action from my agent?
  - id: getInvocationsById
    intent: Get an invocation's status and output
    question: Did my browser invocation succeed and what did it output?
  - id: patchInvocationsById
    intent: Update an invocation's status or output
    question: How do I mark a browser invocation as failed?
  - id: deleteInvocationsBrowsersById
    intent: Delete browser sessions in an invocation
    question: How do I clean up the browsers an invocation created?
  - id: getInvocationsBrowsersById
    intent: List browser sessions in an invocation
    question: Which browser sessions were created during an invocation?
  - id: getInvocationsEventsById
    intent: Stream real-time logs for an invocation
    question: Can I watch an invocation's logs in real time?
  phrasing_ops: 7
  slug: kernel-invocations-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Create and manage auth connections for automated credential capture and login.
  name: Kernel Managed Auth API
  phrasing_intents:
  - id: getAuthConnections
    intent: List managed auth connections
    question: Which browser profiles have managed auth connections set up?
  - id: postAuthConnections
    intent: Create a managed auth connection
    question: How do I set up managed auth for a browser profile and domain?
  - id: deleteAuthConnectionsById
    intent: Delete a managed auth connection
    question: How do I remove a managed auth connection and cancel its login flow?
  - id: getAuthConnectionsById
    intent: Get a managed auth connection
    question: What is the current login state of a managed auth connection?
  - id: patchAuthConnectionsById
    intent: Update a managed auth connection
    question: Can I change the health check interval on an existing auth connection?
  - id: getAuthConnectionsEventsById
    intent: Stream login flow events for an auth connection
    question: How do I watch a browser login flow in real time?
  - id: postAuthConnectionsExchange
    intent: Exchange a handoff code for a JWT
    question: How does the hosted login UI get a JWT after a user completes authentication?
  - id: postAuthConnectionsLogin
    intent: Start a browser login flow
    question: How do I kick off a browser login for a managed auth connection?
  phrasing_ops: 10
  slug: kernel-managed-auth-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Read and manage organization-level limits.
  name: Kernel Organization API
  phrasing_intents:
  - id: getOrgEntitlements
    intent: See what features my organization has
    question: Which features are enabled for my organization?
  - id: getOrgLimits
    intent: Check organization concurrency and vault usage
    question: How many concurrent sessions is my organization allowed?
  - id: patchOrgLimits
    intent: Change the default per-project concurrency cap
    question: How do I raise the default concurrency cap for projects?
  phrasing_ops: 3
  slug: kernel-organization-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Create, list, retrieve, and delete browser profiles.
  name: Kernel Profiles API
  phrasing_intents:
  - id: getProfiles
    intent: List browser profiles
    question: Which browser profiles exist in my project?
  - id: postProfiles
    intent: Create a browser profile
    question: How do I create a browser profile to load state into future sessions?
  - id: deleteProfileByIdOrName
    intent: Delete a browser profile
    question: How do I delete a browser profile?
  - id: getProfileByIdOrName
    intent: Get a browser profile
    question: What are the details of a particular browser profile?
  - id: patchProfileByIdOrName
    intent: Rename a browser profile
    question: Can I rename an existing browser profile?
  - id: downloadProfileByIdOrName
    intent: Download a browser profile archive
    question: How do I download a browser profile as a file?
  phrasing_ops: 6
  slug: kernel-profiles-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Create and manage projects for resource isolation within an organization.
  name: Kernel Projects API
  phrasing_intents:
  - id: getOrgProjects
    intent: List projects in the organization
    question: Which projects exist in my organization?
  - id: postOrgProjects
    intent: Create a project in the organization
    question: How do I create a new project for my organization?
  - id: deleteOrgProjectsId
    intent: Delete an organization project
    question: How do I delete a project from my organization?
  - id: getOrgProjectsId
    intent: Get an organization project
    question: How do I look up one project by name in my organization?
  - id: patchOrgProjectsId
    intent: Update an organization project
    question: Can I rename an organization project?
  - id: getOrgProjectLimits
    intent: Get an organization project's limits
    question: What resource limits are set on an organization project?
  - id: patchOrgProjectLimits
    intent: Update an organization project's limits
    question: How do I cap concurrent invocations on an organization project?
  - id: getProjects
    intent: List projects (legacy)
    question: Is the legacy /projects list still supported?
  phrasing_ops: 14
  slug: kernel-projects-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Create and manage proxy configurations for routing browser traffic.
  name: Kernel Proxies API
  phrasing_intents:
  - id: getProxies
    intent: List proxy configurations
    question: Which proxy configurations are available in my project?
  - id: postProxies
    intent: Create a proxy configuration
    question: How do I add a new proxy to my project?
  - id: deleteProxiesById
    intent: Delete a proxy
    question: How do I remove a proxy from my project?
  - id: getProxiesByIdOrName
    intent: Get a proxy by ID or name
    question: How do I look up a proxy by its name?
  - id: patchProxiesById
    intent: Rename a proxy
    question: Can I rename a proxy after creating it?
  - id: postProxiesByIdCheck
    intent: Check a proxy's health
    question: Is my proxy working, and can I test it against a specific URL?
  phrasing_ops: 6
  slug: kernel-proxies-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Inspect the identity and authorization context for the current request.
  name: Kernel Authentication API
  phrasing_intents:
  - id: getAuthContext
    intent: Get my authentication context
    question: Which organization and credential scope am I authenticated as?
  phrasing_ops: 1
  slug: kernel-authentication-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Execute JavaScript in the browser instance's persistent Browser REPL.
  name: Kernel Browser REPL API
  phrasing_intents:
  - id: executeBrowserRepl
    intent: Run JavaScript in a browser VM's persistent REPL
    question: How do I run JavaScript in a browser VM's persistent Node.js REPL?
  phrasing_ops: 1
  slug: kernel-browser-repl-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Discover and invoke native page tools across the browser instance.
  name: Kernel Browser WebMCP API
  phrasing_intents:
  - id: listCustomWebMCPTools
    intent: List custom WebMCP tools
    question: Which custom WebMCP tools have I registered in a browser session?
  - id: addCustomWebMCPTools
    intent: Add custom WebMCP tools
    question: How do I register my own WebMCP tools that run in the page or via CDP?
  - id: removeCustomWebMCPTool
    intent: Remove a custom WebMCP tool
    question: How do I unregister a custom WebMCP tool by its generated ID?
  - id: invokeWebMCPTool
    intent: Invoke a discovered WebMCP tool
    question: How do I run a WebMCP tool I discovered in the browser?
  - id: listWebMCPTools
    intent: Discover WebMCP tools across the browser
    question: What WebMCP tools are available in all tabs of a browser session?
  phrasing_ops: 5
  slug: kernel-browser-webmcp-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Resolve browser and proxy recommendations for bot-protected sites.
  name: Kernel Config Registry API
  phrasing_intents:
  - id: getConfigRegistry
    intent: List targets analyzed by the project
    question: Which URLs has my project already analyzed?
  - id: getConfigRegistryAnalyses
    intent: List config analyses
    question: What config analyses have been run on my project?
  - id: getConfigRegistryAnalysesById
    intent: Get a config analysis result
    question: What did a specific config analysis conclude?
  - id: postConfigRegistryAnalysesByIdCancel
    intent: Cancel a running config analysis
    question: Can I stop a config analysis that is still running?
  - id: postConfigRegistryLookup
    intent: Look up config knowledge without analyzing
    question: What does the config registry know about a URL without analyzing it?
  - id: postConfigRegistryResolve
    intent: Analyze a URL and refresh its config
    question: How do I get a fresh config analysis for a URL?
  phrasing_ops: 6
  slug: kernel-config-registry-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Search the web and retrieve content for selected results.
  name: Kernel Search API
  phrasing_intents:
  - id: postSearch
    intent: Search the web
    question: How do I search the web for a given query?
  - id: getSearchProviders
    intent: List web search providers
    question: Which web search providers does Kernel support?
  - id: getSearch
    intent: Retrieve a retained web search
    question: How do I look up a web search by its ID?
  - id: postSearchContents
    intent: Fetch content of retained search results
    question: How do I fetch the full page content behind search results?
  phrasing_ops: 4
  slug: kernel-search-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: The Vaults API from Kernel — 9 operation(s) for vaults.
  name: Kernel Vaults API
  phrasing_intents:
  - id: getVaultProviderConfigs
    intent: List provider configurations
    question: Which OAuth clients and provider configurations are registered in my organization?
  - id: postVaultProviderConfig
    intent: Register a provider configuration
    question: How do I register a new OAuth client configuration for my organization?
  - id: deleteVaultProviderConfig
    intent: Delete an unused provider configuration
    question: How do I remove a provider configuration I no longer use?
  - id: getVaultProviderConfig
    intent: Get a provider configuration
    question: What credentials does a particular provider configuration hold?
  - id: patchVaultProviderConfig
    intent: Update a provider configuration
    question: Can I rename an existing provider configuration?
  - id: getVaults
    intent: List vaults in the current project
    question: What vaults exist in my current project?
  - id: postVaults
    intent: Create or retrieve a vault
    question: How do I create a new vault for storing credentials?
  - id: deleteVaultByIdOrName
    intent: Delete a vault and its items
    question: How do I delete a vault and invalidate all of its stored credentials?
  phrasing_ops: 17
  slug: kernel-vaults-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Discover report types and submit typed reports against tasks.
  name: Kernel Reports API
  slug: kernel-reports-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: Define tasks that agents work toward and link the browsers they use.
  name: Kernel Tasks API
  slug: kernel-tasks-api
- baseURL: https://api.onkernel.com
  baseurl_source: declared
  description: The Workload Identity API from Kernel, for workload identity.
  name: Kernel Workload Identity API
  slug: kernel-workload-identity-api
arazzos:
- description: End-to-end cloud browser automation on Kernel.
  name: Kernel - create a browser, run Playwright, screenshot, tear down
  slug: kernel-browser-automate
artifact_total: 195
collections:
- collection_type: open
  name: Kernel API Keys API
  slug: open-kernel-api-keys-api
- collection_type: open
  name: Kernel API Keys Apps API
  slug: open-kernel-apps-api
- collection_type: open
  name: Kernel API Keys Audit Logs API
  slug: open-kernel-audit-logs-api
- collection_type: open
  name: Kernel API Keys Browser Computer Controls API
  slug: open-kernel-browser-computer-controls-api
- collection_type: open
  name: Kernel API Keys Browser Filesystem API
  slug: open-kernel-browser-filesystem-api
- collection_type: open
  name: Kernel API Keys Browser Logs API
  slug: open-kernel-browser-logs-api
- collection_type: open
  name: Kernel API Keys Browser Playwright API
  slug: open-kernel-browser-playwright-api
- collection_type: open
  name: Kernel API Keys Browser Pools API
  slug: open-kernel-browser-pools-api
- collection_type: open
  name: Kernel API Keys Browser Processes API
  slug: open-kernel-browser-processes-api
- collection_type: open
  name: Kernel API Keys Browser Replays API
  slug: open-kernel-browser-replays-api
- collection_type: open
  name: Kernel API Keys Browser Telemetry API
  slug: open-kernel-browser-telemetry-api
- collection_type: open
  name: Kernel API Keys Browsers API
  slug: open-kernel-browsers-api
- collection_type: open
  name: Kernel API Keys Credential Providers API
  slug: open-kernel-credential-providers-api
- collection_type: open
  name: Kernel API Keys Credentials API
  slug: open-kernel-credentials-api
- collection_type: open
  name: Kernel API Keys Deployments API
  slug: open-kernel-deployments-api
- collection_type: open
  name: Kernel API Keys Extensions API
  slug: open-kernel-extensions-api
- collection_type: open
  name: Kernel API Keys Invocations API
  slug: open-kernel-invocations-api
- collection_type: open
  name: Kernel API Keys Managed Auth API
  slug: open-kernel-managed-auth-api
- collection_type: open
  name: Kernel API Keys Organization API
  slug: open-kernel-organization-api
- collection_type: open
  name: Kernel API Keys Profiles API
  slug: open-kernel-profiles-api
- collection_type: open
  name: Kernel API Keys Projects API
  slug: open-kernel-projects-api
- collection_type: open
  name: Kernel API Keys Proxies API
  slug: open-kernel-proxies-api
common:
- group: commercial
  href: https://artifacts.apis.io/kernel/finops/kernel-finops.yml
  title: ''
  type: FinOps
  url: finops/kernel-finops.yml
- group: design
  href: https://artifacts.apis.io/kernel/rules/kernel-rules.yml
  title: ''
  type: Spectral
  url: rules/kernel-rules.yml
- group: design
  href: https://artifacts.apis.io/kernel/json-ld/kernel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kernel-context.jsonld
- group: design
  href: https://artifacts.apis.io/kernel/vocabulary/kernel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kernel-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kernel/conventions/kernel-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kernel-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kernel/security/kernel-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kernel-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kernel/security/kernel-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kernel-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/kernel/overlays/kernel-api-keys-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kernel-api-keys-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kernel/hosts/kernel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kernel-hosts.yml
- group: build
  href: https://artifacts.apis.io/kernel/integrations/kernel-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kernel-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kernel/vendors/kernel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kernel-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kernel.sh/docs/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kernel.sh/docs/privacy
- group: auth
  href: https://artifacts.apis.io/kernel/security/kernel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kernel-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/kernel/plans/kernel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kernel-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/kernel/capabilities/kernel-capability-edges.yml
  title: Kernel Business Capability Map
  type: CapabilityMap
  url: capabilities/kernel-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/kernel/compliance/kernel-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kernel-compliance.yml
- group: agent
  href: https://artifacts.apis.io/kernel/agentic-access/kernel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kernel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kernel/security/kernel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kernel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kernel/authentication/kernel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kernel-authentication.yml
- group: build
  href: https://artifacts.apis.io/kernel/packages/kernel-packages.yml
  title: ''
  type: Packages
  url: packages/kernel-packages.yml
- group: build
  href: https://artifacts.apis.io/kernel/packages/kernel-packages.yml
  title: ''
  type: SDKs
  url: packages/kernel-packages.yml
- group: build
  href: https://artifacts.apis.io/kernel/cli/kernel-cli.yml
  title: ''
  type: CLI
  url: cli/kernel-cli.yml
- group: agent
  href: https://artifacts.apis.io/kernel/mcp/kernel-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kernel-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kernel/well-known/kernel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kernel-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kernel/scopes/kernel-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kernel-scopes.yml
- group: design
  href: https://artifacts.apis.io/kernel/conventions/kernel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kernel-conventions.yml
- group: design
  href: https://artifacts.apis.io/kernel/conformance/kernel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kernel-conformance.yml
- group: design
  href: https://artifacts.apis.io/kernel/errors/kernel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kernel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kernel/lifecycle/kernel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kernel-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/kernel/lifecycle/kernel-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/kernel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kernel/data-model/kernel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kernel-data-model.yml
- group: operate
  href: https://artifacts.apis.io/kernel/changelog/kernel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kernel-changelog.yml
- group: agent
  href: https://artifacts.apis.io/kernel/llms/kernel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kernel-llms.txt
- group: agent
  href: https://artifacts.apis.io/kernel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kernel/arazzo/kernel-browser-automate.yml
  title: Create a browser, run Playwright, screenshot, tear down
  type: Arazzo
  url: arazzo/kernel-browser-automate.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.kernel.sh
- group: auth
  title: ''
  type: Compliance
  url: https://www.kernel.sh/security
- group: company
  title: ''
  type: Website
  url: https://www.kernel.sh
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kernel.sh/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://kernel.sh/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://kernel.sh/docs/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://kernel.sh/docs/introduction/
- group: operate
  title: ''
  type: Support
  url: https://kernel.sh/docs/info/support
- group: company
  title: ''
  type: Blog
  url: https://www.kernel.sh/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kernel
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kernel.sh/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.onkernel.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kernel.sh
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kernel/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kernel/pi-skillopt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kernel/bb-ide-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kernel/browser-agent-gepa
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kernel/cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kernel/just-html
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kernel/browser-loop
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kernel/xwebmcp
created: '2026-07-17'
description: Kernel is browser infrastructure for AI agents and automations. It runs sandboxed cloud Chromium browsers that spin up in under 30ms, with Playwright execution, computer-use controls, managed authentication into third-party sites, reusable browser profiles, proxies, pre-warmed browser pools, session replays, live telemetry, and a serverless App platform for deploying and invoking agent actions. Kernel exposes a REST API (OpenAPI 3.1, 135 operations across 22 tags), first-party TypeScript, Python and Go SDKs, a CLI, and a centrally hosted MCP server so agents can drive real browsers. Backed by General Catalyst.
finops:
- has_sources: true
  method: derived
  name: Kernel Finops
  primary_unit: subscription
  service_category: ''
  slug: kernel-finops
  template: false
image: https://www.kernel.sh/favicon.ico
json_schemas:
- name: AddCustomWebMCPToolsRequest
  property_count: 3
  slug: kernel-add-custom-web-mcptools-request
- name: ApiKey
  property_count: 10
  slug: kernel-api-key
- name: AppVersionSummary
  property_count: 7
  slug: kernel-app-version-summary
- name: AuditLogEntry
  property_count: 12
  slug: kernel-audit-log-entry
- name: AuditLogExportDestination
  property_count: 19
  slug: kernel-audit-log-export-destination
- name: AuditLogExportDestinationTestResult
  property_count: 3
  slug: kernel-audit-log-export-destination-test-result
- name: AuthContext
  property_count: 4
  slug: kernel-auth-context
- name: BatchComputerActionRequest
  property_count: 1
  slug: kernel-batch-computer-action-request
- name: BrowserCurlRequest
  property_count: 6
  slug: kernel-browser-curl-request
- name: BrowserCurlResult
  property_count: 4
  slug: kernel-browser-curl-result
- name: BrowserPoolAcquireRequest
  property_count: 6
  slug: kernel-browser-pool-acquire-request
- name: BrowserPoolCreateRequest
  property_count: 18
  slug: kernel-browser-pool-create-request
- name: BrowserPoolReleaseRequest
  property_count: 2
  slug: kernel-browser-pool-release-request
- name: BrowserPool
  property_count: 9
  slug: kernel-browser-pool
- name: BrowserPoolUpdateRequest
  property_count: 19
  slug: kernel-browser-pool-update-request
- name: BrowserReplRequest
  property_count: 3
  slug: kernel-browser-repl-request
- name: BrowserReplResult
  property_count: 8
  slug: kernel-browser-repl-result
- name: BrowserReplay
  property_count: 4
  slug: kernel-browser-replay
- name: BrowserRequest
  property_count: 21
  slug: kernel-browser-request
- name: Browser
  property_count: 30
  slug: kernel-browser
- name: BrowserTelemetryEventEnvelope
  property_count: 2
  slug: kernel-browser-telemetry-event-envelope
- name: BrowserUpdateRequest
  property_count: 10
  slug: kernel-browser-update-request
- name: ClickMouseRequest
  property_count: 6
  slug: kernel-click-mouse-request
- name: ConfigRegistryAnalysisSummary
  property_count: 2
  slug: kernel-config-registry-analysis-summary
- name: ConfigRegistryLookupRequest
  property_count: 2
  slug: kernel-config-registry-lookup-request
- name: ConfigRegistryLookupResponse
  property_count: 4
  slug: kernel-config-registry-lookup-response
- name: ConfigRegistryRecommendationSummary
  property_count: 7
  slug: kernel-config-registry-recommendation-summary
- name: ConfigRegistryResolveRequest
  property_count: 3
  slug: kernel-config-registry-resolve-request
- name: ConfigRegistryResponse
  property_count: 6
  slug: kernel-config-registry-response
- name: CreateApiKeyRequest
  property_count: 5
  slug: kernel-create-api-key-request
- name: CreateAuditLogExportDestinationRequest
  property_count: 7
  slug: kernel-create-audit-log-export-destination-request
- name: CreateCredentialProviderRequest
  property_count: 4
  slug: kernel-create-credential-provider-request
- name: CreateCredentialRequest
  property_count: 8
  slug: kernel-create-credential-request
- name: CreateDirectoryRequest
  property_count: 2
  slug: kernel-create-directory-request
- name: CreateProjectRequest
  property_count: 1
  slug: kernel-create-project-request
- name: CreateReportRequest
  property_count: 6
  slug: kernel-create-report-request
- name: CreateTaskRequest
  property_count: 5
  slug: kernel-create-task-request
- name: CreatedApiKey
  property_count: 11
  slug: kernel-created-api-key
- name: CredentialProviderItem
  property_count: 6
  slug: kernel-credential-provider-item
- name: CredentialProvider
  property_count: 7
  slug: kernel-credential-provider
- name: CredentialProviderTestResult
  property_count: 3
  slug: kernel-credential-provider-test-result
- name: Credential
  property_count: 14
  slug: kernel-credential
- name: CustomWebMCPToolsResponse
  property_count: 1
  slug: kernel-custom-web-mcptools-response
- name: DeploymentEvent
  property_count: 0
  slug: kernel-deployment-event
- name: DeploymentRequest
  property_count: 7
  slug: kernel-deployment-request
- name: Deployment
  property_count: 13
  slug: kernel-deployment
- name: DragMouseRequest
  property_count: 8
  slug: kernel-drag-mouse-request
- name: ExecutePlaywrightRequest
  property_count: 3
  slug: kernel-execute-playwright-request
- name: ExecutePlaywrightResult
  property_count: 6
  slug: kernel-execute-playwright-result
- name: Extension
  property_count: 6
  slug: kernel-extension
- name: FileInfo
  property_count: 6
  slug: kernel-file-info
- name: FileSystemEvent
  property_count: 4
  slug: kernel-file-system-event
- name: InvocationEvent
  property_count: 0
  slug: kernel-invocation-event
- name: Invocation
  property_count: 10
  slug: kernel-invocation
- name: InvocationUpdateRequest
  property_count: 2
  slug: kernel-invocation-update-request
- name: InvokeResponse
  property_count: 5
  slug: kernel-invoke-response
- name: LinkTaskBrowsersRequest
  property_count: 1
  slug: kernel-link-task-browsers-request
- name: LogEvent
  property_count: 3
  slug: kernel-log-event
- name: LoginRequest
  property_count: 5
  slug: kernel-login-request
- name: ManagedAuthCreateRequest
  property_count: 13
  slug: kernel-managed-auth-create-request
- name: ManagedAuth
  property_count: 40
  slug: kernel-managed-auth
- name: ManagedAuthTimelineEvent
  property_count: 14
  slug: kernel-managed-auth-timeline-event
- name: ManagedAuthUpdateRequest
  property_count: 11
  slug: kernel-managed-auth-update-request
- name: MoveMouseRequest
  property_count: 5
  slug: kernel-move-mouse-request
- name: MovePathRequest
  property_count: 2
  slug: kernel-move-path-request
- name: OrgEntitlements
  property_count: 3
  slug: kernel-org-entitlements
- name: OrgLimits
  property_count: 9
  slug: kernel-org-limits
- name: OTLPDestinationCreateRequest
  property_count: 4
  slug: kernel-otlpdestination-create-request
- name: OTLPDestination
  property_count: 11
  slug: kernel-otlpdestination
- name: OTLPDestinationUpdateRequest
  property_count: 4
  slug: kernel-otlpdestination-update-request
- name: PlaywrightExecutorList
  property_count: 1
  slug: kernel-playwright-executor-list
- name: PressKeyRequest
  property_count: 3
  slug: kernel-press-key-request
- name: ProcessExecRequest
  property_count: 7
  slug: kernel-process-exec-request
- name: ProcessExecResult
  property_count: 4
  slug: kernel-process-exec-result
- name: ProcessSpawnRequest
  property_count: 10
  slug: kernel-process-spawn-request
- name: ProcessSpawnResult
  property_count: 3
  slug: kernel-process-spawn-result
- name: ProcessStatus
  property_count: 4
  slug: kernel-process-status
- name: ProcessStreamEvent
  property_count: 4
  slug: kernel-process-stream-event
- name: ProfileRequest
  property_count: 1
  slug: kernel-profile-request
- name: Profile
  property_count: 5
  slug: kernel-profile
- name: ProfileUpdateRequest
  property_count: 1
  slug: kernel-profile-update-request
- name: ProjectLimits
  property_count: 3
  slug: kernel-project-limits
- name: Project
  property_count: 5
  slug: kernel-project
- name: ProxyCheckRequest
  property_count: 1
  slug: kernel-proxy-check-request
- name: ProxyCreateRequest
  property_count: 5
  slug: kernel-proxy-create-request
- name: Proxy
  property_count: 9
  slug: kernel-proxy
- name: ProxyUpdateRequest
  property_count: 1
  slug: kernel-proxy-update-request
- name: QueryReportsRequest
  property_count: 9
  slug: kernel-query-reports-request
- name: Report
  property_count: 8
  slug: kernel-report
- name: ReportType
  property_count: 5
  slug: kernel-report-type
- name: ReportTypeSummary
  property_count: 3
  slug: kernel-report-type-summary
- name: ReportTypeVersion
  property_count: 4
  slug: kernel-report-type-version
- name: RotateApiKeyRequest
  property_count: 2
  slug: kernel-rotate-api-key-request
- name: ScrollRequest
  property_count: 5
  slug: kernel-scroll-request
- name: SearchContentsRequest
  property_count: 4
  slug: kernel-search-contents-request
- name: SearchContentsResponse
  property_count: 4
  slug: kernel-search-contents-response
- name: SearchProvider
  property_count: 6
  slug: kernel-search-provider
- name: SearchRequest
  property_count: 15
  slug: kernel-search-request
- name: Search
  property_count: 10
  slug: kernel-search
- name: ServiceAccount
  property_count: 10
  slug: kernel-service-account
- name: SetFilePermissionsRequest
  property_count: 4
  slug: kernel-set-file-permissions-request
- name: StartFsWatchRequest
  property_count: 2
  slug: kernel-start-fs-watch-request
- name: SubmitFieldsRequest
  property_count: 8
  slug: kernel-submit-fields-request
- name: Task
  property_count: 7
  slug: kernel-task
- name: UpdateApiKeyRequest
  property_count: 1
  slug: kernel-update-api-key-request
- name: UpdateAuditLogExportDestinationRequest
  property_count: 6
  slug: kernel-update-audit-log-export-destination-request
- name: UpdateCredentialProviderRequest
  property_count: 5
  slug: kernel-update-credential-provider-request
- name: UpdateCredentialRequest
  property_count: 8
  slug: kernel-update-credential-request
- name: UpdateOrgLimitsRequest
  property_count: 1
  slug: kernel-update-org-limits-request
- name: UpdateProjectLimitsRequest
  property_count: 3
  slug: kernel-update-project-limits-request
- name: UpdateProjectRequest
  property_count: 2
  slug: kernel-update-project-request
- name: UpdateWorkloadIdentityIssuerRequest
  property_count: 8
  slug: kernel-update-workload-identity-issuer-request
- name: VaultEncryptionKey
  property_count: 4
  slug: kernel-vault-encryption-key
- name: VaultItemOperationRequest
  property_count: 0
  slug: kernel-vault-item-operation-request
- name: VaultItemOperationResponse
  property_count: 0
  slug: kernel-vault-item-operation-response
- name: VaultItemRequest
  property_count: 0
  slug: kernel-vault-item-request
- name: VaultItem
  property_count: 0
  slug: kernel-vault-item
- name: VaultProviderConfigUpdateRequest
  property_count: 2
  slug: kernel-vault-provider-config-update-request
- name: WebMCPInvocationResult
  property_count: 4
  slug: kernel-web-mcpinvocation-result
- name: WebMCPInvokeRequest
  property_count: 3
  slug: kernel-web-mcpinvoke-request
- name: WebMCPToolsResponse
  property_count: 1
  slug: kernel-web-mcptools-response
- name: WorkloadIdentityFederationRuleConfig
  property_count: 8
  slug: kernel-workload-identity-federation-rule-config
- name: WorkloadIdentityFederationRule
  property_count: 16
  slug: kernel-workload-identity-federation-rule
- name: WorkloadIdentityIssuerConfig
  property_count: 7
  slug: kernel-workload-identity-issuer-config
- name: WorkloadIdentityIssuer
  property_count: 14
  slug: kernel-workload-identity-issuer
jsonld:
- class_count: 120
  name: Kernel Context
  property_count: 235
  slug: kernel-context
layout: provider
mcp_servers:
- description: Centrally hosted, authenticated remote MCP server that lets any MCP-compatible model or agent launch Chromium browsers, execute Playwright code, capture video replays, manage profiles/proxies/pools, a
  name: Kernel MCP Server
  slug: kernel
modified: '2026-07-19'
name: Kernel
nav: Providers
network: true
overview: 'Kernel publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including API Keys API, Apps API, Audit Logs API, and 28 more. Tagged areas include Company, Browser Automation, Web Agents, Browser Infrastructure, and AI Agents.


  The Kernel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kernel''s developer surface includes authentication, CLI, changelog, documentation, API reference, getting-started guide, support, and 50 more developer resources.'
plans:
- name: Kernel Plans Pricing
  plan_count: 4
  slug: kernel-plans-pricing
- name: Kernel Price Estimates
  plan_count: 0
  slug: kernel-price-estimates
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Kernel API Rules
  rule_count: 65
  severity_counts:
    error: 37
    hint: 0
    info: 7
    warn: 21
  slug: kernel-rules
scopes:
- name: Kernel Scopes
  scope_count: 2
  slug: kernel-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 78.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 69.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.5
  coverage:
    artifact_dirs: 42
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 86.7
    developer_ergonomics: 78.4
    discoverability: 80.0
    operational_transparency: 50.0
  previous_composite: 78.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 80.6
      total: 31
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/kernel/kernel-2026-07-25T223632.png
security:
- kind: authentication
  name: Kernel Authentication
  slug: kernel-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kernel Domain Security
  slug: kernel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kernel Vulnerability Disclosure
  slug: kernel-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Kernel Trust Center
  slug: kernel-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, PCI, GDPR
skill_count: 4
skills:
- name: acquire-and-release-browsers-from-a-pre-warmed-pool
  slug: kernel-browser-pool
  url: https://artifacts.apis.io/kernel/skills/kernel-browser-pool.md
- name: create-a-cloud-browser-and-automate-it-with-playwright
  slug: kernel-create-browser-and-automate
  url: https://artifacts.apis.io/kernel/skills/kernel-create-browser-and-automate.md
- name: deploy-a-kernel-app-and-invoke-an-action
  slug: kernel-deploy-and-invoke-app
  url: https://artifacts.apis.io/kernel/skills/kernel-deploy-and-invoke-app.md
- name: log-a-browser-into-a-site-with-managed-auth
  slug: kernel-managed-auth-login
  url: https://artifacts.apis.io/kernel/skills/kernel-managed-auth-login.md
slug: kernel
tags:
- Company
- Browser Automation
- Web Agents
- Browser Infrastructure
- AI Agents
- Playwright
- Cloud Browser
- Computer Use
- MCP
- Managed Auth
website: https://www.kernel.sh
---
