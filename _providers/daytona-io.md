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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 172
  human_in_the_loop: 8
  name: Daytona Agentic Access
  operation_count: 329
  slug: daytona-io-agentic-access
  summary_line: 329 operations · 172 acting · 8 human-in-the-loop
api_count: 4
apis:
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The api-keys API from Daytona — 4 operation(s) for api-keys.
  name: Daytona API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List API keys
    question: Which API keys exist in my organization?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for my organization?
  - id: getCurrentApiKey
    intent: Get the current API key
    question: What are the details of the API key my client is using?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I revoke an API key I no longer need?
  - id: getApiKey
    intent: Get an API key
    question: How do I look up one API key by name?
  - id: deleteApiKeyForUser
    intent: Delete an API key for a user
    question: How do I revoke a user's API key?
  phrasing_ops: 6
  slug: daytona-io-api-keys-api
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The audit API from Daytona — 1 operation(s) for audit.
  name: Daytona Audit API
  phrasing_intents:
  - id: getOrganizationAuditLogs
    intent: List audit logs for an organization
    question: Who changed what in my organization recently?
  - id: getAuditScenarios
    intent: List supported audit log scenarios
    question: What actions and targets can appear in the audit log?
  phrasing_ops: 2
  slug: daytona-io-audit-api
- baseURL: https://proxy.app.daytona.io/toolbox
  baseurl_source: contract
  description: The computer-use API from Daytona — 32 operation(s) for computer-use.
  name: Daytona Computer Use API
  phrasing_intents:
  - id: FindAccessibilityNodes
    intent: Find accessibility nodes by role or name
    question: How do I find a button or text field in an application's accessibility tree?
  - id: FocusAccessibilityNode
    intent: Focus an accessibility node
    question: How do I move keyboard focus to a specific element in an application?
  - id: InvokeAccessibilityNode
    intent: Invoke an action on an accessibility node
    question: How do I click a button or activate a menu item through its accessibility node?
  - id: SetAccessibilityNodeValue
    intent: Set the value of an accessibility node
    question: How do I type text into an editable field through its accessibility node?
  - id: GetAccessibilityTree
    intent: Get the accessibility tree for an application
    question: What does the accessibility tree of the focused application look like?
  - id: GetDisplayInfo
    intent: Get information about all displays
    question: What displays are connected and what are their resolutions?
  - id: GetWindows
    intent: List open windows
    question: Which windows are currently open on the desktop?
  - id: PressHotkey
    intent: Press a keyboard hotkey combination
    question: How do I simulate pressing Ctrl+C or Cmd+V?
  phrasing_ops: 33
  slug: daytona-io-computer-use-api
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The config API from Daytona — 1 operation(s) for config.
  name: Daytona Config API
  phrasing_intents:
  - id: ConfigController_getConfig
    intent: Get the platform configuration
    question: What is the current platform configuration?
  phrasing_ops: 1
  slug: daytona-io-config-api
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The docker-registry API from Daytona — 3 operation(s) for docker-registry.
  name: Daytona Docker Registry API
  phrasing_intents:
  - id: listRegistries
    intent: List Docker registries
    question: Which Docker registries are configured for my organization?
  - id: createRegistry
    intent: Add a Docker registry
    question: How do I add a private Docker registry for my organization?
  - id: getTransientPushAccess
    intent: Get temporary push access to a registry
    question: How do I get temporary credentials to push a snapshot to a Docker registry?
  - id: deleteRegistry
    intent: Delete a Docker registry
    question: How do I remove a Docker registry from my organization?
  - id: getRegistry
    intent: Get a Docker registry
    question: What URL and credentials are stored for one Docker registry?
  - id: updateRegistry
    intent: Update a Docker registry
    question: How do I change the URL or credentials of an existing Docker registry?
  phrasing_ops: 6
  slug: daytona-io-docker-registry-api
- baseURL: https://proxy.app.daytona.io/toolbox
  baseurl_source: contract
  description: The git API from Daytona — 9 operation(s) for git.
  name: Daytona Git API
  phrasing_intents:
  - id: AddFiles
    intent: Add files to Git staging
    question: How do I stage files for commit in a sandbox repository?
  - id: ListBranches
    intent: List branches in a repository
    question: What branches exist in my sandbox repository?
  - id: CreateBranch
    intent: Create a new branch
    question: How do I create a new Git branch in a sandbox repo?
  - id: DeleteBranch
    intent: Delete a branch
    question: How do I delete a branch from a sandbox repository?
  - id: CheckoutBranch
    intent: Switch to a branch or commit
    question: How do I switch to a different branch in my sandbox repository?
  - id: CloneRepository
    intent: Clone a Git repository
    question: How do I clone a Git repository into a sandbox path?
  - id: CommitChanges
    intent: Commit staged changes
    question: How do I commit staged changes in a sandbox repository?
  - id: GetCommitHistory
    intent: Get commit history
    question: What commits have been made in my sandbox repository?
  phrasing_ops: 11
  slug: daytona-io-git-api
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The Health API from Daytona — 2 operation(s) for health.
  name: Daytona Health API
  phrasing_intents:
  - id: HealthController_live
    intent: Check the server is live
    question: Is the server up and responding?
  - id: HealthController_check
    intent: Check the server is ready
    question: Is the server ready to accept requests?
  phrasing_ops: 2
  slug: daytona-io-health-api
- baseURL: https://proxy.app.daytona.io/toolbox
  baseurl_source: contract
  description: The info API from Daytona — 3 operation(s) for info.
  name: Daytona Info API
  phrasing_intents:
  - id: GetUserHomeDir
    intent: Get the current user home directory
    question: Where is the home directory for the user I am logged in as?
  - id: GetVersion
    intent: Get the daemon version
    question: Which version of the Daytona daemon is running?
  - id: GetWorkDir
    intent: Get the current working directory
    question: What is the default working directory for running commands?
  phrasing_ops: 3
  slug: daytona-io-info-api
- baseURL: https://proxy.app.daytona.io/toolbox
  baseurl_source: contract
  description: The interpreter API from Daytona — 3 operation(s) for interpreter.
  name: Daytona Interpreter API
  phrasing_intents:
  - id: ListInterpreterContexts
    intent: List my interpreter contexts
    question: Which interpreter contexts have I created?
  - id: CreateInterpreterContext
    intent: Create an interpreter context
    question: How do I create a new isolated interpreter context?
  - id: DeleteInterpreterContext
    intent: Delete an interpreter context
    question: How do I delete an interpreter context and stop its worker?
  - id: ExecuteInterpreterCode
    intent: Run code in an interpreter context
    question: How do I execute code in an interpreter context over WebSocket?
  phrasing_ops: 4
  slug: daytona-io-interpreter-api
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The jobs API from Daytona — 4 operation(s) for jobs.
  name: Daytona Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List jobs for a runner
    question: Which jobs has my runner finished or failed?
  - id: pollJobs
    intent: Wait for pending jobs
    question: How does a runner fetch pending jobs without polling?
  - id: getJob
    intent: Get a job's details
    question: What status and result does a specific job have?
  - id: updateJobStatus
    intent: Report a job's status
    question: How does a runner report a job as finished?
  phrasing_ops: 4
  slug: daytona-io-jobs-api
- baseURL: https://proxy.app.daytona.io/toolbox
  baseurl_source: contract
  description: The lsp API from Daytona — 7 operation(s) for lsp.
  name: Daytona Lsp API
  phrasing_intents:
  - id: Completions
    intent: Get code completion suggestions
    question: How do I get autocomplete suggestions for a line of code in my sandbox?
  - id: DidClose
    intent: Notify the LSP server a document was closed
    question: How do I tell the LSP server a file was closed in my sandbox?
  - id: DidOpen
    intent: Notify the LSP server a document was opened
    question: How do I tell the LSP server that a file was opened?
  - id: DocumentSymbols
    intent: List symbols in a document
    question: What functions and classes are in a single file in my sandbox?
  - id: Start
    intent: Start an LSP server for a language
    question: How do I start a language server for a language in my sandbox?
  - id: Stop
    intent: Stop an LSP server
    question: How do I stop the language server running in my sandbox?
  - id: WorkspaceSymbols
    intent: Search symbols across the workspace
    question: Can I search for a function across every file in my sandbox?
  phrasing_ops: 7
  slug: daytona-io-lsp-api
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The object-storage API from Daytona — 1 operation(s) for object-storage.
  name: Daytona Object Storage API
  phrasing_intents:
  - id: getPushAccess
    intent: Get temporary access to push objects
    question: Can I get temporary credentials to push files into object storage?
  phrasing_ops: 1
  slug: daytona-io-object-storage-api
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The organizations API from Daytona — 30 operation(s) for organizations.
  name: Daytona Organizations API
  phrasing_intents:
  - id: listOrganizationInvitationsForAuthenticatedUser
    intent: List organization invitations I have received
    question: Which organizations have invited me to join?
  - id: getOrganizationInvitationsCountForAuthenticatedUser
    intent: Count my pending organization invitations
    question: How many organization invitations am I waiting on?
  - id: acceptOrganizationInvitation
    intent: Accept an organization invitation
    question: How do I join an organization that invited me?
  - id: declineOrganizationInvitation
    intent: Decline an organization invitation
    question: Can I turn down an organization invitation?
  - id: listOrganizations
    intent: List the organizations I belong to
    question: Which organizations am I a member of?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization?
  - id: setOrganizationDefaultRegion
    intent: Set an organization's default region
    question: How do I change which region new workspaces are created in for an organization?
  - id: updateOrganizationDefaultQueueTimeout
    intent: Set an organization's default sandbox queue timeout
    question: How long does a new sandbox wait before the creation is cancelled?
  phrasing_ops: 47
  slug: daytona-io-organizations-api
- baseURL: https://proxy.app.daytona.io/toolbox
  baseurl_source: contract
  description: The port API from Daytona — 2 operation(s) for port.
  name: Daytona Port API
  phrasing_intents:
  - id: GetPorts
    intent: List active ports
    question: Which ports are currently in use in my sandbox?
  - id: IsPortInUse
    intent: Check if a port is in use
    question: Is port 3000 currently in use?
  phrasing_ops: 2
  slug: daytona-io-port-api
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The preview API from Daytona — 4 operation(s) for preview.
  name: Daytona Preview API
  phrasing_intents:
  - id: isSandboxPublic
    intent: Check whether a preview sandbox is public
    question: Is this preview sandbox publicly accessible?
  - id: isPreviewWarningEnabled
    intent: Check whether the preview warning is shown
    question: Is the preview warning page turned on for my sandbox?
  - id: isValidAuthToken
    intent: Validate a preview sandbox auth token
    question: Is this preview sandbox auth token still valid?
  - id: getSigningKey
    intent: Get the signing key for a preview sandbox
    question: Where do I get the signing key to verify preview tokens?
  - id: hasSandboxAccess
    intent: Check whether I can access a preview sandbox
    question: Do I have access to this preview sandbox?
  - id: getSandboxIdFromSignedPreviewUrlToken
    intent: Resolve a signed preview URL token to a sandbox ID
    question: Which sandbox does a signed preview URL token belong to?
  phrasing_ops: 6
  slug: daytona-io-preview-api
- baseURL: https://proxy.app.daytona.io/toolbox
  baseurl_source: contract
  description: The process API from Daytona — 14 operation(s) for process.
  name: Daytona Process API
  phrasing_intents:
  - id: CodeRun
    intent: Run Python, JavaScript or TypeScript code
    question: How do I run a Python script in a sandboxed environment?
  - id: ExecuteCommand
    intent: Run a shell command in a sandbox
    question: How do I run a shell command inside a sandboxed session?
  - id: ListPtySessions
    intent: List active pseudo-terminal sessions
    question: Which pseudo-terminal sessions are currently active?
  - id: CreatePtySession
    intent: Create a pseudo-terminal session
    question: How do I open a new terminal session in a sandbox?
  - id: GetPtySession
    intent: Get a pseudo-terminal session
    question: What are the details of a specific PTY session?
  - id: DeletePtySession
    intent: Delete a pseudo-terminal session
    question: How do I close and terminate a terminal session?
  - id: ConnectPtySession
    intent: Connect to a pseudo-terminal session over WebSocket
    question: How do I attach to a terminal session in real time?
  - id: ResizePtySession
    intent: Resize a pseudo-terminal session
    question: How do I change the terminal size of a running session?
  phrasing_ops: 18
  slug: daytona-io-process-api
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The regions API from Daytona — 1 operation(s) for regions.
  name: Daytona Regions API
  phrasing_intents:
  - id: listSharedRegions
    intent: List shared regions
    question: Which regions are shared across my Daytona AI workspace?
  phrasing_ops: 1
  slug: daytona-io-regions-api
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The runners API from Daytona — 9 operation(s) for runners.
  name: Daytona Runners API
  phrasing_intents:
  - id: listRunners
    intent: List runners in an organization
    question: Which runners are available in my organization?
  - id: createRunner
    intent: Create a runner in a region
    question: How do I spin up a new runner in a specific region?
  - id: getInfoForAuthenticatedRunner
    intent: Get info for the runner I'm running on
    question: What details does the runner I'm on report about itself?
  - id: getSnapshotRefsForAuthenticatedRunner
    intent: List snapshot refs my runner has
    question: Which snapshot refs does the runner I'm on have access to?
  - id: getRunnerBySandboxId
    intent: Find the runner a sandbox runs on
    question: Which runner is a given sandbox running on?
  - id: getRunnersBySnapshotRef
    intent: Find runners that use a snapshot ref
    question: Which runners are using a particular snapshot reference?
  - id: deleteRunner
    intent: Delete a runner
    question: How do I delete a runner that is no longer needed?
  - id: getRunnerById
    intent: Get a runner by ID
    question: How do I look up a runner's details from its ID?
  phrasing_ops: 12
  slug: daytona-io-runners-api
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The sandbox API from Daytona — 37 operation(s) for sandbox.
  name: Daytona Sandbox API
  slug: daytona-io-sandbox-api
- baseURL: https://proxy.app.daytona.io/toolbox
  baseurl_source: contract
  description: The server API from Daytona — 1 operation(s) for server.
  name: Daytona Server API
  phrasing_intents:
  - id: Initialize
    intent: Initialize the toolbox server
    question: How do I set the auth token for the toolbox server?
  phrasing_ops: 1
  slug: daytona-io-server-api
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The snapshots API from Daytona — 6 operation(s) for snapshots.
  name: Daytona Snapshots API
  phrasing_intents:
  - id: getAllSnapshots
    intent: List snapshots
    question: Which saved snapshots of my sandboxes exist?
  - id: createSnapshot
    intent: Create a snapshot
    question: How do I save a sandbox's state as a reusable snapshot?
  - id: removeSnapshot
    intent: Delete a snapshot
    question: How do I delete a snapshot I no longer need?
  - id: getSnapshot
    intent: Get a snapshot
    question: What are the details of one snapshot?
  - id: getSnapshotBuildLogs
    intent: Get a snapshot's build logs (deprecated)
    question: Can I still read a snapshot's build logs with the older endpoint?
  - id: getSnapshotBuildLogsUrl
    intent: Get a snapshot's build logs URL
    question: Where can I download a snapshot's build logs?
  - id: activateSnapshot
    intent: Activate a snapshot
    question: How do I make a snapshot available for creating sandboxes?
  - id: deactivateSnapshot
    intent: Deactivate a snapshot
    question: How do I stop a snapshot from being used to create sandboxes?
  phrasing_ops: 8
  slug: daytona-io-snapshots-api
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The toolbox API from Daytona — 61 operation(s) for toolbox.
  name: Daytona Toolbox API
  phrasing_intents:
  - id: getProjectDir_deprecated
    intent: Get a sandbox's project directory (deprecated)
    question: How do I find the project root path inside a sandbox with the old toolbox?
  - id: getUserHomeDir_deprecated
    intent: Get a sandbox's user home directory (deprecated)
    question: Where is the user home directory inside a sandbox with the old toolbox?
  - id: getWorkDir_deprecated
    intent: Get a sandbox's work directory (deprecated)
    question: What is the work directory of a sandbox according to the deprecated toolbox?
  - id: listFiles_deprecated
    intent: List files in a sandbox directory (deprecated)
    question: How do I list files inside a sandbox directory with the old toolbox?
  - id: deleteFile_deprecated
    intent: Delete a file in a sandbox (deprecated)
    question: How do I delete a file inside a sandbox with the old toolbox?
  - id: downloadFile_deprecated
    intent: Download a file from a sandbox (deprecated)
    question: How do I download a single file from a sandbox with the old toolbox?
  - id: downloadFiles_deprecated
    intent: Download several files from a sandbox (deprecated)
    question: How do I download multiple sandbox files at once with the old toolbox?
  - id: findInFiles_deprecated
    intent: Search a pattern inside sandbox files (deprecated)
    question: How do I search a pattern inside files in a sandbox with the old toolbox?
  phrasing_ops: 68
  slug: daytona-io-toolbox-api
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The users API from Daytona — 5 operation(s) for users.
  name: Daytona Users API
  phrasing_intents:
  - id: getAuthenticatedUser
    intent: Get the signed-in user
    question: Who am I logged in as on the Daytona platform?
  - id: recordLogin
    intent: Record a sign-in event
    question: How does the dashboard report a completed login to analytics?
  - id: acceptPrivacyPolicies
    intent: Accept the current privacy policies
    question: How do I accept the privacy policies the platform shows me?
  - id: getAccountProviders
    intent: List social sign-in providers
    question: Which social sign-in providers are enabled in my environment?
  - id: linkAccount
    intent: Link a secondary account (withdrawn)
    question: Can I still link a secondary account through this endpoint?
  - id: listPendingSsoLinks
    intent: List pending SSO account links
    question: Which SSO account links are waiting for me to confirm?
  - id: confirmPendingSsoLink
    intent: Confirm a pending SSO account link
    question: How do I confirm a pending SSO link?
  - id: dismissPendingSsoLink
    intent: Dismiss a pending SSO account link
    question: Can I dismiss a pending SSO link I don't want?
  phrasing_ops: 8
  slug: daytona-io-users-api
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The volumes API from Daytona — 3 operation(s) for volumes.
  name: Daytona Volumes API
  phrasing_intents:
  - id: listVolumes
    intent: List volumes
    question: Which data volumes exist in my Daytona organization?
  - id: createVolume
    intent: Create a data volume
    question: How do I create a new volume for my data?
  - id: deleteVolume
    intent: Delete a volume
    question: How do I delete a volume I no longer need?
  - id: getVolume
    intent: Get a volume's details
    question: What is the size and status of a specific volume?
  - id: getVolumeByName
    intent: Get a volume by name
    question: Can I find a volume when I only know its name?
  phrasing_ops: 5
  slug: daytona-io-volumes-api
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The webhooks API from Daytona — 3 operation(s) for webhooks.
  name: Daytona Webhooks API
  phrasing_intents:
  - id: WebhookController_getAppPortalAccess
    intent: Get the app portal access URL for webhooks
    question: Where do I get the Svix app portal link for my organization's webhooks?
  - id: WebhookController_getInitializationStatus
    intent: Check webhook initialization status
    question: Has webhook initialization finished for my organization?
  - id: WebhookController_initializeWebhooks
    intent: Initialize webhooks for an organization
    question: How do I set up webhooks for my organization?
  - id: WebhookController_refreshEndpoints
    intent: Refresh cached webhook endpoint flags
    question: Can I force a refresh of cached webhook endpoint presence flags?
  phrasing_ops: 4
  slug: daytona-io-webhooks-api
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The secret API from Daytona — 3 operation(s) for secret.
  name: Daytona Secret API
  phrasing_intents:
  - id: listSecrets
    intent: List secrets (deprecated)
    question: Is there an older deprecated endpoint for listing secrets?
  - id: createSecret
    intent: Create a secret
    question: How do I store a password or API key as a secret?
  - id: listSecretsPaginated
    intent: List secrets with pagination
    question: How do I page through secrets when there are many?
  - id: deleteSecret
    intent: Delete a secret
    question: How do I remove a secret?
  - id: getSecret
    intent: Get a secret
    question: How do I read the value of a secret?
  - id: updateSecret
    intent: Update a secret
    question: How do I rotate a secret's value?
  phrasing_ops: 6
  slug: daytona-io-secret-api
- baseURL: https://app.daytona.io/api
  baseurl_source: declared
  description: The warm-pools API from Daytona — 2 operation(s) for warm-pools.
  name: Daytona Warm Pools API
  phrasing_intents:
  - id: listWarmPools
    intent: List warm pools
    question: Which warm pools does my organization have?
  - id: createWarmPool
    intent: Keep a snapshot warm
    question: How do I keep a snapshot's sandboxes warm for faster launches?
  - id: deleteWarmPool
    intent: Delete a warm pool
    question: How do I remove a warm pool I no longer need?
  - id: updateWarmPool
    intent: Resize a warm pool
    question: Can I shrink a warm pool to zero without deleting it?
  phrasing_ops: 4
  slug: daytona-io-warm-pools-api
- baseURL: https://proxy.app.daytona.io/toolbox
  baseurl_source: declared
  description: The Filesystem API from Daytona — 12 operation(s) for filesystem.
  name: Daytona Filesystem API
  phrasing_intents:
  - id: ListFiles
    intent: List files and directories
    question: What files are in a directory?
  - id: DeleteFile
    intent: Delete a file or directory
    question: How do I delete a file from my sandbox?
  - id: DownloadFiles
    intent: Download several files at once
    question: Can I download multiple files in one request?
  - id: UploadFiles
    intent: Upload several files at once
    question: Can I upload many files to my sandbox in one call?
  - id: DownloadFile
    intent: Download a file
    question: How do I download a single file from my sandbox?
  - id: FindInFiles
    intent: Search text across files in a directory
    question: Can I search a pattern across all files in a folder?
  - id: CreateFolder
    intent: Create a folder
    question: How do I create a new directory in my sandbox?
  - id: GetFileInfo
    intent: Get information about a file or directory
    question: What are the size, permissions and owner of a file?
  phrasing_ops: 13
  slug: daytona-io-filesystem-api
arazzos:
- description: Register a snapshot from a container image, poll until it builds, and activate it if it lands inactive.
  name: Daytona Build and Activate a Snapshot
  slug: daytona-io-build-and-activate-snapshot-workflow
- description: Snapshot a live sandbox into a reusable image and wait for the sandbox to return to running.
  name: Daytona Capture a Sandbox as a Snapshot
  slug: daytona-io-capture-sandbox-snapshot-workflow
- description: Fork an existing sandbox into a new independent copy and wait until the fork is running.
  name: Daytona Fork a Sandbox
  slug: daytona-io-fork-sandbox-workflow
- description: Build a snapshot from an image, wait for it to build, then launch and run a sandbox from it.
  name: Daytona From Container Image to Running Sandbox
  slug: daytona-io-image-to-running-sandbox-workflow
- description: Create a sandbox from a snapshot, poll until it reaches the started state, then read its details.
  name: Daytona Provision a Sandbox
  slug: daytona-io-provision-sandbox-workflow
- description: Create a persistent volume, wait until it is ready, then launch a sandbox with the volume mounted.
  name: Daytona Provision a Volume and Attach It to a New Sandbox
  slug: daytona-io-provision-volume-and-sandbox-workflow
- description: Start an archived or stopped sandbox and wait until it is running again.
  name: Daytona Restore an Archived Sandbox
  slug: daytona-io-restore-archived-sandbox-workflow
- description: Stop a running sandbox, wait until it is fully stopped, then archive it to cold storage.
  name: Daytona Stop and Archive a Sandbox
  slug: daytona-io-stop-and-archive-sandbox-workflow
artifact_total: 243
asyncapis:
- description: ''
  name: Daytona Io Webhooks
  slug: daytona-io-webhooks
collections:
- collection_type: postman
  name: Daytona Admin API
  slug: postman-daytona-admin-api
- collection_type: postman
  name: Daytona Api Keys API
  slug: postman-daytona-api-keys-api
- collection_type: postman
  name: Daytona Health API
  slug: postman-daytona-health-api
- collection_type: postman
  name: Daytona Organizations API
  slug: postman-daytona-organizations-api
- collection_type: postman
  name: Daytona Preview API
  slug: postman-daytona-preview-api
- collection_type: postman
  name: Daytona Sandbox API
  slug: postman-daytona-sandbox-api
- collection_type: postman
  name: Daytona Sandbox Toolbox API
  slug: postman-daytona-sandbox-toolbox-api
- collection_type: postman
  name: Daytona Snapshots API
  slug: postman-daytona-snapshots-api
- collection_type: postman
  name: Daytona Toolbox API
  slug: postman-daytona-toolbox-api
- collection_type: postman
  name: Daytona Users API
  slug: postman-daytona-users-api
- collection_type: postman
  name: Daytona Volumes API
  slug: postman-daytona-volumes-api
- collection_type: postman
  name: Daytona Webhooks API
  slug: postman-daytona-webhooks-api
- collection_type: open
  name: Daytona Admin API
  slug: open-daytona-admin-api
- collection_type: open
  name: Daytona Api Keys API
  slug: open-daytona-api-keys-api
- collection_type: open
  name: Daytona Health API
  slug: open-daytona-health-api
- collection_type: open
  name: Daytona admin API
  slug: open-daytona-io-admin-api
- collection_type: open
  name: Daytona admin api-keys API
  slug: open-daytona-io-api-keys-api
- collection_type: open
  name: Daytona admin audit API
  slug: open-daytona-io-audit-api
- collection_type: open
  name: Daytona admin computer-use API
  slug: open-daytona-io-computer-use-api
- collection_type: open
  name: Daytona admin config API
  slug: open-daytona-io-config-api
- collection_type: open
  name: Daytona admin docker-registry API
  slug: open-daytona-io-docker-registry-api
- collection_type: open
  name: Daytona admin file-system API
  slug: open-daytona-io-file-system-api
- collection_type: open
  name: Daytona admin git API
  slug: open-daytona-io-git-api
- collection_type: open
  name: Daytona admin Health API
  slug: open-daytona-io-health-api
- collection_type: open
  name: Daytona admin info API
  slug: open-daytona-io-info-api
- collection_type: open
  name: Daytona admin interpreter API
  slug: open-daytona-io-interpreter-api
- collection_type: open
  name: Daytona admin jobs API
  slug: open-daytona-io-jobs-api
- collection_type: open
  name: Daytona admin lsp API
  slug: open-daytona-io-lsp-api
- collection_type: open
  name: Daytona admin object-storage API
  slug: open-daytona-io-object-storage-api
- collection_type: open
  name: Daytona admin organizations API
  slug: open-daytona-io-organizations-api
- collection_type: open
  name: Daytona admin port API
  slug: open-daytona-io-port-api
- collection_type: open
  name: Daytona admin process API
  slug: open-daytona-io-process-api
- collection_type: open
  name: Daytona admin regions API
  slug: open-daytona-io-regions-api
- collection_type: open
  name: Daytona admin runners API
  slug: open-daytona-io-runners-api
- collection_type: open
  name: Daytona admin sandbox API
  slug: open-daytona-io-sandbox-api
- collection_type: open
  name: Daytona admin server API
  slug: open-daytona-io-server-api
- collection_type: open
  name: Daytona admin snapshots API
  slug: open-daytona-io-snapshots-api
- collection_type: open
  name: Daytona admin toolbox API
  slug: open-daytona-io-toolbox-api
- collection_type: open
  name: Daytona admin users API
  slug: open-daytona-io-users-api
- collection_type: open
  name: Daytona admin volumes API
  slug: open-daytona-io-volumes-api
- collection_type: open
  name: Daytona admin webhooks API
  slug: open-daytona-io-webhooks-api
- collection_type: open
  name: Daytona admin workspace API
  slug: open-daytona-io-workspace-api
- collection_type: open
  name: Daytona Organizations API
  slug: open-daytona-organizations-api
- collection_type: open
  name: Daytona Sandbox API
  slug: open-daytona-sandbox-api
- collection_type: open
  name: Daytona Sandbox Toolbox API
  slug: open-daytona-sandbox-toolbox-api
- collection_type: open
  name: Daytona Snapshots API
  slug: open-daytona-snapshots-api
- collection_type: open
  name: Daytona Toolbox API
  slug: open-daytona-toolbox-api
- collection_type: open
  name: Daytona Users API
  slug: open-daytona-users-api
- collection_type: open
  name: Daytona Volumes API
  slug: open-daytona-volumes-api
- collection_type: open
  name: Daytona Webhooks API
  slug: open-daytona-webhooks-api
common:
- group: design
  href: https://artifacts.apis.io/daytona-io/rules/daytona-rules.yml
  title: ''
  type: Spectral
  url: rules/daytona-rules.yml
- group: design
  href: https://artifacts.apis.io/daytona-io/rules/daytona-io-rules.yml
  title: ''
  type: Spectral
  url: rules/daytona-io-rules.yml
- group: design
  href: https://artifacts.apis.io/daytona-io/rules/daytona-io-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/daytona-io-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/daytona-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/daytona-io/asyncapi/daytona-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/daytona-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/daytona-io/data-model/daytona-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/daytona-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/daytona-io/cli/daytona-io-cli.yml
  title: ''
  type: CLI
  url: cli/daytona-io-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.daytona.io/
- group: design
  href: https://artifacts.apis.io/daytona-io/errors/daytona-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/daytona-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/daytona-io/conformance/daytona-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/daytona-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/daytona-io/overlays/daytona-io-api-keys-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/daytona-io-api-keys-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/daytona-io/llms/daytona-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/daytona-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/daytona-io/well-known/daytona-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/daytona-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/daytona-io/hosts/daytona-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/daytona-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/daytona-io/integrations/daytona-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/daytona-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/daytona-io/vendors/daytona-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/daytona-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/daytona-io/packages/daytona-io-packages.yml
  title: ''
  type: Packages
  url: packages/daytona-io-packages.yml
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.daytona.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.daytona.io/pricing
- group: company
  title: ''
  type: Website
  url: https://www.daytona.io/
- group: other
  href: https://artifacts.apis.io/daytona-io/capabilities/daytona-io-capability-edges.yml
  title: Daytona Business Capability Map
  type: CapabilityMap
  url: capabilities/daytona-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/daytona-io/agentic-access/daytona-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/daytona-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/daytona-io/security/daytona-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/daytona-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/daytona-io/security/daytona-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daytona-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/daytona-io/authentication/daytona-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/daytona-io-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/daytona/overview
- group: design
  href: https://artifacts.apis.io/daytona-io/arazzo/daytona-io-build-and-activate-snapshot-workflow.yml
  title: Daytona Build and Activate a Snapshot
  type: Arazzo
  url: arazzo/daytona-io-build-and-activate-snapshot-workflow.yml
- group: design
  href: https://artifacts.apis.io/daytona-io/arazzo/daytona-io-capture-sandbox-snapshot-workflow.yml
  title: Daytona Capture a Sandbox as a Snapshot
  type: Arazzo
  url: arazzo/daytona-io-capture-sandbox-snapshot-workflow.yml
- group: design
  href: https://artifacts.apis.io/daytona-io/arazzo/daytona-io-fork-sandbox-workflow.yml
  title: Daytona Fork a Sandbox
  type: Arazzo
  url: arazzo/daytona-io-fork-sandbox-workflow.yml
- group: design
  href: https://artifacts.apis.io/daytona-io/arazzo/daytona-io-image-to-running-sandbox-workflow.yml
  title: Daytona From Container Image to Running Sandbox
  type: Arazzo
  url: arazzo/daytona-io-image-to-running-sandbox-workflow.yml
- group: design
  href: https://artifacts.apis.io/daytona-io/arazzo/daytona-io-provision-sandbox-workflow.yml
  title: Daytona Provision a Sandbox
  type: Arazzo
  url: arazzo/daytona-io-provision-sandbox-workflow.yml
- group: design
  href: https://artifacts.apis.io/daytona-io/arazzo/daytona-io-provision-volume-and-sandbox-workflow.yml
  title: Daytona Provision a Volume and Attach It to a New Sandbox
  type: Arazzo
  url: arazzo/daytona-io-provision-volume-and-sandbox-workflow.yml
- group: design
  href: https://artifacts.apis.io/daytona-io/arazzo/daytona-io-restore-archived-sandbox-workflow.yml
  title: Daytona Restore an Archived Sandbox
  type: Arazzo
  url: arazzo/daytona-io-restore-archived-sandbox-workflow.yml
- group: design
  href: https://artifacts.apis.io/daytona-io/arazzo/daytona-io-stop-and-archive-sandbox-workflow.yml
  title: Daytona Stop and Archive a Sandbox
  type: Arazzo
  url: arazzo/daytona-io-stop-and-archive-sandbox-workflow.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.daytona.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.daytona.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.daytona.io/docs/en/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://www.daytona.io/docs/en
- group: docs
  title: ''
  type: APIReference
  url: https://www.daytona.io/docs/en/tools/api/
- group: start
  title: ''
  type: Console
  url: https://app.daytona.io/
- group: start
  title: ''
  type: Signup
  url: https://app.daytona.io/
- group: start
  title: ''
  type: Login
  url: https://app.daytona.io/
- group: auth
  title: ''
  type: Authentication
  url: https://www.daytona.io/docs/en/account-management/api-keys
- group: operate
  title: ''
  type: RateLimits
  url: https://www.daytona.io/docs/en/account-management/limits
- group: other
  title: ''
  type: Regions
  url: https://www.daytona.io/docs/en/sandbox/regions
- group: company
  title: ''
  type: Blog
  url: https://www.daytona.io/dotfiles
- group: company
  title: ''
  type: Newsletter
  url: https://www.daytona.io/dotfiles
- group: learn
  title: ''
  type: YouTube
  url: https://youtube.com/@daytonaio
- group: operate
  title: ''
  type: Support
  url: https://go.daytona.io/slack
- group: operate
  title: ''
  type: Contact
  url: https://www.daytona.io/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.app.daytona.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.daytona.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.daytona.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.daytona.io/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.daytona.io/docs/en/security/security-exhibit
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/daytonaio
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/daytonaio/daytona
- group: other
  title: ''
  type: X
  url: https://twitter.com/daytonaio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/daytonaio/
- group: build
  title: Daytona Python SDK
  type: SDKs
  url: https://pypi.org/project/daytona/
- group: build
  title: Daytona TypeScript SDK
  type: SDKs
  url: https://www.npmjs.com/package/@daytonaio/sdk
- group: build
  title: Daytona Ruby SDK
  type: SDKs
  url: https://rubygems.org/gems/daytona
- group: build
  title: Daytona Go SDK
  type: SDKs
  url: https://pkg.go.dev/github.com/daytonaio/daytona
- group: build
  title: Daytona Java SDK
  type: SDKs
  url: https://central.sonatype.com/artifact/io.daytona/daytona-sdk
- group: build
  title: ''
  type: CLI
  url: https://www.daytona.io/docs/en/tools/cli
- group: build
  title: Daytona Homebrew CLI Formula
  type: CLI
  url: https://github.com/daytonaio/homebrew-cli
- group: other
  title: Daytona Helm Charts
  type: Resources
  url: https://github.com/daytonaio/helm-charts
- group: other
  title: Daytona Terraform Modules
  type: Resources
  url: https://github.com/daytonaio/terraform-modules
- group: design
  href: https://artifacts.apis.io/daytona-io/rules/daytona-rules.yml
  title: ''
  type: SpectralRules
  url: rules/daytona-rules.yml
- group: design
  href: https://artifacts.apis.io/daytona-io/vocabulary/daytona-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/daytona-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/daytona-io/json-ld/daytona-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/daytona-io-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/daytona-io/plans/daytona-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/daytona-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/daytona-io/rate-limits/daytona-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/daytona-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/daytona-io/finops/daytona-io-finops.yml
  title: ''
  type: FinOps
  url: finops/daytona-io-finops.yml
- group: commercial
  href: https://artifacts.apis.io/daytona-io/terms/daytona-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/daytona-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/daytona-io/privacy/daytona-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/daytona-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/daytona-io/eligibility/daytona-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/daytona-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/daytona-io/ai-preferences/daytona-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/daytona-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/daytona-io/data-license/daytona-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/daytona-io-data-license.yml
created: '2026-05-25'
description: Daytona is open-source, secure, and elastic infrastructure for running AI-generated code. Daytona sandboxes spin up in under 90 milliseconds and provide isolated Linux, Windows, and macOS environments where autonomous agents and developer workflows can execute untrusted code, perform file system and Git operations, run language servers, drive virtual desktops, and persist state via snapshots and volumes. The platform exposes a control-plane REST API (sandboxes, snapshots, volumes, organizations, runners, webhooks) and an in-sandbox Toolbox API (file system, Git, LSP, process execution, PTY, computer use, interpreter), with official SDKs for TypeScript, Python, Ruby, Go, and Java, plus a Go CLI and Homebrew/Windows installers.
examples:
- key_count: 8
  name: Daytona Sandbox Create Example
  slug: daytona-sandbox-create-example
- key_count: 13
  name: Daytona Sandbox Response Example
  slug: daytona-sandbox-response-example
- key_count: 3
  name: Daytona Snapshot Create Example
  slug: daytona-snapshot-create-example
- key_count: 3
  name: Daytona Toolbox Filesystem Write Example
  slug: daytona-toolbox-filesystem-write-example
- key_count: 3
  name: Daytona Toolbox Process Execute Example
  slug: daytona-toolbox-process-execute-example
- key_count: 3
  name: Daytona Volume Create Example
  slug: daytona-volume-create-example
- key_count: 2
  name: Daytona Webhook Create Example
  slug: daytona-webhook-create-example
features:
- description: Sandboxes boot in under 90 milliseconds, enabling per-request isolation for agents at scale.
  name: Sub-90ms cold start
- description: Spin up thousands of concurrent sandboxes for parallel agent runs, evaluation harnesses, and batch code execution.
  name: Massive parallelism
- description: Persist file system, process, and environment state via snapshots, and share data across sandboxes via volumes.
  name: Snapshots and volumes
- description: Programmatically drive Linux, Windows, and macOS GUI desktops via a built-in computer-use API for agent control.
  name: Computer Use desktops
- description: Native support for Python, TypeScript, Ruby, Go, and Java with built-in package management.
  name: Multi-language runtimes
- description: Language Server Protocol bridging and Git operations are first-class agent tools, not bolted-on shell calls.
  name: Built-in LSP and Git
- description: The Daytona platform is AGPL-3.0 open source and self-hostable on Kubernetes via official Helm charts.
  name: Open-source core
- description: Run the Daytona control plane against your own compute pools for data-residency and cost control.
  name: Customer-managed compute
- description: Humans can drop into any sandbox via SSH, web terminal, VNC, or VS Code Browser for debugging.
  name: SSH and VS Code Browser
- description: Subscribe to sandbox lifecycle events and emit OpenTelemetry traces for observability.
  name: Webhooks and OpenTelemetry
finops:
- has_sources: true
  method: derived
  name: Daytona Finops
  primary_unit: gpu hour
  service_category: ''
  slug: daytona-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/daytona-io.png
integrations:
- description: Daytona is integrated as a code execution tool in the LangChain ecosystem.
  name: LangChain
- description: Daytona is supported as a sandbox host for Anthropic Claude Managed Agents.
  name: Anthropic Claude Managed Agents
- description: Daytona plugin for Google's Agent Development Kit enables ADK agents to run code in Daytona sandboxes.
  name: Google ADK
- description: Coding agent reference powered by Daytona using Inngest AgentKit.
  name: Inngest AgentKit
- description: Run Codex, Gemini CLI, and Claude Code in Daytona sandboxes via VibeKit.
  name: VibeKit
- description: Daytona sandboxes are available through Stripe Projects.
  name: Stripe Projects
- description: OpenHands open-source agent runtime uses Daytona for sandboxed code execution.
  name: OpenHands
- description: Sandboxed code execution backend for SWE-agent powered in part by Daytona.
  name: SWE-ReX
- description: Self-host the Daytona control plane on Kubernetes via official Helm charts.
  name: Kubernetes
- description: Provision Daytona infrastructure using official Terraform modules.
  name: Terraform
- description: Daytona exposes an MCP server so MCP-compatible agents and IDEs can invoke sandbox tools natively.
  name: MCP
- description: Connect to a running sandbox from VS Code via the VS Code Browser, SSH, or official extension.
  name: VS Code
- description: Connect to a running sandbox from JetBrains IDEs via the official JetBrains plugin.
  name: JetBrains
json_schemas:
- name: ApiKeyResponse
  property_count: 5
  slug: daytona-api-key
- name: AccessibilityNodesResponse
  property_count: 2
  slug: daytona-io-accessibility-nodes-response
- name: AccountProvider
  property_count: 3
  slug: daytona-io-account-provider
- name: ApiKeyList
  property_count: 8
  slug: daytona-io-api-key-list
- name: ApiKeyResponse
  property_count: 5
  slug: daytona-io-api-key-response
- name: AuditScenarios
  property_count: 1
  slug: daytona-io-audit-scenarios
- name: CodeRunRequest
  property_count: 5
  slug: daytona-io-code-run-request
- name: CompletionList
  property_count: 2
  slug: daytona-io-completion-list
- name: CompressedScreenshotResponse
  property_count: 3
  slug: daytona-io-compressed-screenshot-response
- name: ComputerUseStartResponse
  property_count: 2
  slug: daytona-io-computer-use-start-response
- name: ComputerUseStopResponse
  property_count: 2
  slug: daytona-io-computer-use-stop-response
- name: CreateApiKey
  property_count: 3
  slug: daytona-io-create-api-key
- name: CreateContextRequest
  property_count: 2
  slug: daytona-io-create-context-request
- name: CreateDockerRegistry
  property_count: 5
  slug: daytona-io-create-docker-registry
- name: CreateIdentityProvider
  property_count: 7
  slug: daytona-io-create-identity-provider
- name: CreateLinkedAccount
  property_count: 2
  slug: daytona-io-create-linked-account
- name: CreateRunnerResponse
  property_count: 2
  slug: daytona-io-create-runner-response
- name: CreateRunner
  property_count: 4
  slug: daytona-io-create-runner
- name: CreateSecret
  property_count: 4
  slug: daytona-io-create-secret
- name: CreateSnapshot
  property_count: 11
  slug: daytona-io-create-snapshot
- name: CreateVolume
  property_count: 1
  slug: daytona-io-create-volume
- name: CreateWarmPool
  property_count: 3
  slug: daytona-io-create-warm-pool
- name: DaytonaConfiguration
  property_count: 26
  slug: daytona-io-daytona-configuration
- name: DockerRegistry
  property_count: 8
  slug: daytona-io-docker-registry
- name: ExecuteRequest
  property_count: 4
  slug: daytona-io-execute-request
- name: FileInfo
  property_count: 8
  slug: daytona-io-file-info
- name: FilesDownloadRequest
  property_count: 1
  slug: daytona-io-files-download-request
- name: FindAccessibilityNodesRequest
  property_count: 7
  slug: daytona-io-find-accessibility-nodes-request
- name: GitAddRequest
  property_count: 2
  slug: daytona-io-git-add-request
- name: GitCloneRequest
  property_count: 6
  slug: daytona-io-git-clone-request
- name: GitCommitInfo
  property_count: 5
  slug: daytona-io-git-commit-info
- name: GitCommitRequest
  property_count: 5
  slug: daytona-io-git-commit-request
- name: GitRepoRequest
  property_count: 3
  slug: daytona-io-git-repo-request
- name: GitStatus
  property_count: 5
  slug: daytona-io-git-status
- name: HealthController_check_200_response
  property_count: 4
  slug: daytona-io-health-controller-check-200-response
- name: IdentityProvider
  property_count: 11
  slug: daytona-io-identity-provider
- name: InitializeRequest
  property_count: 1
  slug: daytona-io-initialize-request
- name: InterpreterContext
  property_count: 5
  slug: daytona-io-interpreter-context
- name: IsPortInUseResponse
  property_count: 1
  slug: daytona-io-is-port-in-use-response
- name: Job
  property_count: 10
  slug: daytona-io-job
- name: ListContextsResponse
  property_count: 1
  slug: daytona-io-list-contexts-response
- name: ListSecretsResponse
  property_count: 3
  slug: daytona-io-list-secrets-response
- name: LspCompletionParams
  property_count: 5
  slug: daytona-io-lsp-completion-params
- name: LspDocumentRequest
  property_count: 3
  slug: daytona-io-lsp-document-request
- name: LspServerRequest
  property_count: 2
  slug: daytona-io-lsp-server-request
- name: LspSymbol
  property_count: 3
  slug: daytona-io-lsp-symbol
- name: Match
  property_count: 3
  slug: daytona-io-match
- name: MouseClickRequest
  property_count: 4
  slug: daytona-io-mouse-click-request
- name: MouseDragRequest
  property_count: 5
  slug: daytona-io-mouse-drag-request
- name: MouseScrollRequest
  property_count: 4
  slug: daytona-io-mouse-scroll-request
- name: Organization
  property_count: 35
  slug: daytona-io-organization
- name: OrganizationUsageOverview
  property_count: 5
  slug: daytona-io-organization-usage-overview
- name: PaginatedAuditLogs
  property_count: 5
  slug: daytona-io-paginated-audit-logs
- name: PaginatedJobs
  property_count: 4
  slug: daytona-io-paginated-jobs
- name: PaginatedSnapshots
  property_count: 4
  slug: daytona-io-paginated-snapshots
- name: PendingSsoLink
  property_count: 6
  slug: daytona-io-pending-sso-link
- name: PollJobsResponse
  property_count: 1
  slug: daytona-io-poll-jobs-response
- name: PortList
  property_count: 1
  slug: daytona-io-port-list
- name: PreviewWarning
  property_count: 1
  slug: daytona-io-preview-warning
- name: PtyCreateRequest
  property_count: 6
  slug: daytona-io-pty-create-request
- name: PtySessionInfo
  property_count: 8
  slug: daytona-io-pty-session-info
- name: Recording
  property_count: 8
  slug: daytona-io-recording
- name: Region
  property_count: 10
  slug: daytona-io-region
- name: RegistryPushAccessDto
  property_count: 6
  slug: daytona-io-registry-push-access-dto
- name: ReplaceRequest
  property_count: 3
  slug: daytona-io-replace-request
- name: ReplaceResult
  property_count: 3
  slug: daytona-io-replace-result
- name: RunnerFull
  property_count: 34
  slug: daytona-io-runner-full
- name: RunnerHealthcheck
  property_count: 6
  slug: daytona-io-runner-healthcheck
- name: Runner
  property_count: 32
  slug: daytona-io-runner
- name: RunnerSnapshotDto
  property_count: 3
  slug: daytona-io-runner-snapshot-dto
- name: SearchFilesResponse
  property_count: 1
  slug: daytona-io-search-files-response
- name: Secret
  property_count: 7
  slug: daytona-io-secret
- name: SessionExecuteRequest
  property_count: 4
  slug: daytona-io-session-execute-request
- name: SessionExecuteResponse
  property_count: 5
  slug: daytona-io-session-execute-response
- name: SnapshotDto
  property_count: 23
  slug: daytona-io-snapshot-dto
- name: StorageAccessDto
  property_count: 7
  slug: daytona-io-storage-access-dto
- name: UpdateDockerRegistry
  property_count: 5
  slug: daytona-io-update-docker-registry
- name: UpdateIdentityProvider
  property_count: 7
  slug: daytona-io-update-identity-provider
- name: UpdateJobStatus
  property_count: 3
  slug: daytona-io-update-job-status
- name: UpdateSecret
  property_count: 3
  slug: daytona-io-update-secret
- name: UpdateWarmPool
  property_count: 1
  slug: daytona-io-update-warm-pool
- name: Url
  property_count: 1
  slug: daytona-io-url
- name: UserHomeDirResponse
  property_count: 1
  slug: daytona-io-user-home-dir-response
- name: User
  property_count: 8
  slug: daytona-io-user
- name: VolumeDto
  property_count: 8
  slug: daytona-io-volume-dto
- name: WarmPool
  property_count: 14
  slug: daytona-io-warm-pool
- name: WebhookAppPortalAccess
  property_count: 2
  slug: daytona-io-webhook-app-portal-access
- name: WebhookInitializationStatus
  property_count: 6
  slug: daytona-io-webhook-initialization-status
- name: WorkDirResponse
  property_count: 1
  slug: daytona-io-work-dir-response
- name: Organization
  property_count: 25
  slug: daytona-organization
- name: Sandbox
  property_count: 33
  slug: daytona-sandbox
- name: SnapshotDto
  property_count: 20
  slug: daytona-snapshot
- name: User
  property_count: 5
  slug: daytona-user
- name: VolumeDto
  property_count: 8
  slug: daytona-volume
- name: WebhookEvent
  property_count: 0
  slug: daytona-webhook
json_structures:
- name: Daytona Api Key Structure
  property_count: 5
  slug: daytona-api-key-structure
- name: Daytona Organization Structure
  property_count: 25
  slug: daytona-organization-structure
- name: Daytona Sandbox Structure
  property_count: 33
  slug: daytona-sandbox-structure
- name: Daytona Snapshot Structure
  property_count: 20
  slug: daytona-snapshot-structure
- name: Daytona User Structure
  property_count: 5
  slug: daytona-user-structure
- name: Daytona Volume Structure
  property_count: 8
  slug: daytona-volume-structure
- name: Daytona Webhook Structure
  property_count: 0
  slug: daytona-webhook-structure
jsonld:
- class_count: 30
  name: Daytona Io Context
  property_count: 10
  slug: daytona-io-context
layout: provider
modified: '2026-09-16'
name: Daytona
nav: Providers
network: true
overview: 'Daytona publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including API Keys API, Audit API, Computer Use API, and 25 more. Tagged areas include Artificial Intelligence, Agents, Cloud, Code Execution, and Computer Use.


  The Daytona catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Daytona''s developer surface includes CLI, changelog, pricing, authentication, documentation, getting-started guide, API reference, and 73 more developer resources.'
plans:
- name: Daytona Plans Pricing
  plan_count: 21
  slug: daytona-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 8
  name: Daytona Rate Limits
  slug: daytona-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Daytona — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: daytona-io-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Daytona API Rules
  rule_count: 53
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 8
  slug: daytona-io-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Daytona — daytona rules
  rule_count: 10
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 4
  slug: daytona-rules
score:
  band: exemplar
  composite: 80.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 78.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 80.36
  coverage:
    artifact_dirs: 48
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 73.5
    developer_ergonomics: 94.8
    discoverability: 78.6
    operational_transparency: 83.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 80.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 28
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/daytona-io/daytona-io-2026-06-20T175734.png
security:
- kind: authentication
  name: Daytona Authentication
  slug: daytona-io-authentication
  summary_line: http/openIdConnect · 2 schemes
- kind: domain-security
  name: Daytona Domain Security
  slug: daytona-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Daytona Trust Center
  slug: daytona-io-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 2
skills:
- name: daytona-io-create-and-activate-snapshot
  slug: daytona-io-create-and-activate-snapshot
  url: https://artifacts.apis.io/daytona-io/skills/daytona-io-create-and-activate-snapshot.md
- name: daytona-io-create-organization-with-defaults
  slug: daytona-io-create-organization-with-defaults
  url: https://artifacts.apis.io/daytona-io/skills/daytona-io-create-organization-with-defaults.md
slug: daytona-io
solutions:
- description: Fully managed sandbox infrastructure at app.daytona.io with pay-as-you-go pricing and $200 free credit.
  name: Daytona Cloud
- description: Run Daytona's managed control plane against your own VPC/Kubernetes compute for residency and cost control.
  name: Customer-Managed Compute
- description: Deploy the full Daytona platform on your own Kubernetes via Helm for fully air-gapped deployments.
  name: Self-Hosted Open Source
- description: Up to $50k in free Daytona compute credits for qualifying startups building agent infrastructure.
  name: Startups Program
tags:
- Artificial Intelligence
- Agents
- Cloud
- Code Execution
- Computer Use
- Developer Tools
- Infrastructure
- Open Source
- Sandbox
- Secure Execution
use_cases:
- description: Give every agent its own isolated computer to run, test, and iterate on generated code safely.
  name: AI coding agents
- description: Back chatbot code-execution features (Python interpreter, data analysis, plotting) with disposable sandboxes.
  name: Code interpreter for LLM apps
- description: Drive headless and headed Linux/Windows/macOS desktops for browser automation and GUI-driven workflows.
  name: Computer-use agents
- description: Run SWE-bench-style benchmarks and agent evaluations in massively parallel sandboxes with reproducible state.
  name: Evaluation harnesses
- description: Execute untrusted PRs from autonomous agents in isolated environments without risking host infrastructure.
  name: CI for AI-generated code
- description: Provide cloud dev environments for engineers with persistent volumes, snapshots, and SSH/VS Code access.
  name: Hosted developer environments
- description: Run user-uploaded notebooks and scripts safely with built-in Python and TypeScript interpreters.
  name: Sandboxed data analysis
website: https://www.daytona.io/
---
