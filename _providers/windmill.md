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
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: most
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
  score: 29.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 350
  human_in_the_loop: 6
  name: Windmill Agentic Access
  operation_count: 721
  slug: windmill-agentic-access
  summary_line: 721 operations · 350 acting · 6 human-in-the-loop
api_count: 3
apis:
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The admin API from Windmill — 6 operation(s) for admin.
  name: Windmill Admin API
  phrasing_intents:
  - id: getUser
    intent: Get a workspace user
    question: How do I look up a user's profile in my workspace?
  - id: updateUser
    intent: Update a workspace user
    question: How do I make a user an admin or disable them?
  - id: deleteUser
    intent: Delete a workspace user
    question: How do I permanently remove a user from my workspace?
  - id: offboardPreview
    intent: Preview offboarding a user
    question: What would happen to a user's objects if I offboard them?
  - id: offboardWorkspaceUser
    intent: Offboard a user and reassign their objects
    question: How do I offboard a departing employee and reassign their objects?
  - id: convertUserToGroup
    intent: Convert a manual user to a group user
    question: How do I turn a manual user into a group user?
  phrasing_ops: 6
  slug: windmill-admin-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The agent_workers API from Windmill — 5 operation(s) for agent_workers.
  name: Windmill Agent Workers API
  phrasing_intents:
  - id: createAgentToken
    intent: Create an agent worker token
    question: How do I issue a new token for an agent worker group?
  - id: blacklistAgentToken
    intent: Blacklist an agent worker token
    question: How do I revoke an agent worker token?
  - id: removeBlacklistAgentToken
    intent: Unblacklist an agent worker token
    question: How do I lift the blacklist on an agent worker token?
  - id: listBlacklistedAgentTokens
    intent: List blacklisted agent worker tokens
    question: Which agent worker tokens have been blacklisted?
  - id: getMinVersion
    intent: Get the minimum agent worker version
    question: What is the oldest agent worker version across all workers?
  phrasing_ops: 5
  slug: windmill-agent-workers-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The app API from Windmill — 30 operation(s) for app.
  name: Windmill App API
  phrasing_intents:
  - id: listHubApps
    intent: List apps from the app hub
    question: Which apps are available in the Windmill app hub?
  - id: getHubAppById
    intent: Get an app from the app hub
    question: How do I fetch one app from the app hub by its ID?
  - id: getHubRawAppById
    intent: Get raw app data from the hub
    question: Can I get the raw JavaScript and CSS of an app from the hub?
  - id: getPublicAppByCustomPath
    intent: Get a public app by its custom path
    question: How do I open a public app using its custom path?
  - id: getRawAppData
    intent: Get raw app data by secret
    question: How do I fetch the raw JavaScript and CSS of an app using its secret?
  - id: listSearchApp
    intent: List apps for the app search
    question: Which apps are returned when I search for an app in a workspace?
  - id: listApps
    intent: List apps in a workspace
    question: What apps exist in my workspace?
  - id: createApp
    intent: Create an app in a workspace
    question: How do I create a new app in my workspace?
  phrasing_ops: 30
  slug: windmill-app-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The asset API from Windmill — 3 operation(s) for asset.
  name: Windmill Asset API
  phrasing_intents:
  - id: listAssets
    intent: List assets in a workspace
    question: Which assets are stored in my workspace?
  - id: listAssetsByUsage
    intent: List assets used by given usage paths
    question: Which assets are used by a given set of usage paths?
  - id: listFavoriteAssets
    intent: List my favorite assets
    question: What assets have I marked as favorites?
  phrasing_ops: 3
  slug: windmill-asset-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The audit API from Windmill — 2 operation(s) for audit.
  name: Windmill Audit API
  phrasing_intents:
  - id: getAuditLog
    intent: Get one audit log entry
    question: What happened in a specific audit log entry?
  - id: listAuditLogs
    intent: List audit log entries
    question: Who changed what in my workspace recently?
  phrasing_ops: 2
  slug: windmill-audit-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The azure_trigger API from Windmill — 13 operation(s) for azure_trigger.
  name: Windmill Azure Trigger API
  phrasing_intents:
  - id: createAzureTrigger
    intent: Create an Azure Event Grid trigger
    question: How do I get Azure Event Grid events delivered to a script running on Windmill?
  - id: updateAzureTrigger
    intent: Update an Azure Event Grid trigger
    question: Can I change which script an existing Azure Event Grid trigger runs in response to events?
  - id: deleteAzureTrigger
    intent: Delete an Azure Event Grid trigger
    question: How do I stop an Azure Event Grid trigger from running?
  - id: getAzureTrigger
    intent: Get an Azure Event Grid trigger
    question: How do I read the configuration of an Azure Event Grid trigger?
  - id: listAzureTriggers
    intent: List Azure Event Grid triggers
    question: Which Azure Event Grid triggers exist in my workspace?
  - id: existsAzureTrigger
    intent: Check if an Azure Event Grid trigger exists
    question: Is there already an Azure Event Grid trigger at a given path?
  - id: setAzureTriggerMode
    intent: Set an Azure Event Grid trigger mode
    question: Can I disable an Azure Event Grid trigger without deleting it?
  - id: testAzureConnection
    intent: Test the Azure service principal connection
    question: How can I check my Azure service principal credentials work before creating a trigger?
  phrasing_ops: 13
  slug: windmill-azure-trigger-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The capture API from Windmill — 6 operation(s) for capture.
  name: Windmill Capture API
  phrasing_intents:
  - id: setCaptureConfig
    intent: Set a capture config for a script or flow
    question: How do I capture a script's output when it runs?
  - id: pingCaptureConfig
    intent: Ping a capture config
    question: Can I test a capture config before running the script?
  - id: getCaptureConfigs
    intent: Get capture configs for a script or flow
    question: Which capture configs exist for a script or flow?
  - id: listCaptures
    intent: List captures for a script or flow
    question: What captures have been taken for a script?
  - id: moveCapturesAndConfigs
    intent: Move captures and configs
    question: How do I move a script's captures to another folder?
  - id: getCapture
    intent: Get a capture
    question: Can I fetch one capture by its ID?
  - id: deleteCapture
    intent: Delete a capture
    question: How do I delete a capture I no longer need?
  phrasing_ops: 7
  slug: windmill-capture-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The concurrencyGroups API from Windmill — 4 operation(s) for concurrencygroups.
  name: Windmill Concurrency Groups API
  phrasing_intents:
  - id: listConcurrencyGroups
    intent: List concurrency groups
    question: Which concurrency groups are defined in my workspace?
  - id: deleteConcurrencyGroup
    intent: Delete a concurrency group
    question: How do I remove a concurrency group?
  - id: getConcurrencyKey
    intent: Get the concurrency key for a job
    question: What concurrency key does a job need to respect its concurrency limits?
  - id: listExtendedJobs
    intent: Get concurrency intervals for jobs
    question: What was the runtime concurrency for my jobs over a time window?
  phrasing_ops: 4
  slug: windmill-concurrencygroups-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The config API from Windmill — 9 operation(s) for config.
  name: Windmill Config API
  phrasing_intents:
  - id: listWorkerGroups
    intent: List worker groups
    question: Which worker groups are configured in my Windmill setup?
  - id: getConfig
    intent: Get a config value
    question: How do I read the value of a named config key?
  - id: updateConfig
    intent: Update a config value
    question: How do I change the value of an existing config key?
  - id: deleteConfig
    intent: Delete a config value
    question: How do I remove a config key I no longer need?
  - id: listConfigs
    intent: List all config keys
    question: Which config keys are defined in my workspace?
  - id: listAutoscalingEvents
    intent: List autoscaling events for a worker group
    question: What autoscaling events happened for a worker group?
  - id: nativeKubernetesAutoscalingHealthcheck
    intent: Check Kubernetes autoscaling health
    question: Is Kubernetes autoscaling working for my worker groups?
  - id: listAvailablePythonVersions
    intent: List Python versions available to UV
    question: Which Python versions does UV provide?
  phrasing_ops: 10
  slug: windmill-config-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The documentation API from Windmill — 1 operation(s) for documentation.
  name: Windmill Documentation API
  phrasing_intents:
  - id: queryDocumentation
    intent: Ask the Windmill AI documentation assistant
    question: Can my agent ask the Windmill AI assistant a question about the docs?
  phrasing_ops: 1
  slug: windmill-documentation-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The draft API from Windmill — 2 operation(s) for draft.
  name: Windmill Draft API
  phrasing_intents:
  - id: createDraft
    intent: Create a draft
    question: How do I save a draft of a script or workflow before running it?
  - id: deleteDraft
    intent: Delete a draft
    question: How do I remove a draft I saved earlier?
  phrasing_ops: 2
  slug: windmill-draft-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The email_trigger API from Windmill — 8 operation(s) for email_trigger.
  name: Windmill Email Trigger API
  phrasing_intents:
  - id: createEmailTrigger
    intent: Create an email-triggered job
    question: How do I make an email trigger that runs a script when an email arrives?
  - id: updateEmailTrigger
    intent: Update an existing email trigger
    question: Can I change the script an email trigger runs?
  - id: deleteEmailTrigger
    intent: Delete an email trigger
    question: How do I stop an email trigger from running?
  - id: getEmailTrigger
    intent: Get an email trigger
    question: What script and error handler does an email trigger use?
  - id: listEmailTriggers
    intent: List email triggers in a workspace
    question: Which email triggers exist in my workspace?
  - id: existsEmailTrigger
    intent: Check whether an email trigger exists
    question: Is there already an email trigger at this path?
  - id: existsEmailLocalPart
    intent: Check whether an email local part is taken
    question: Is an email local part already used by another trigger?
  - id: setEmailTriggerMode
    intent: Enable or disable an email trigger
    question: How do I pause an email trigger without deleting it?
  phrasing_ops: 8
  slug: windmill-email-trigger-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The favorite API from Windmill — 2 operation(s) for favorite.
  name: Windmill Favorite API
  phrasing_intents:
  - id: star
    intent: Star an item in a workspace
    question: How do I star a script or folder in a workspace?
  - id: unstar
    intent: Unstar an item in a workspace
    question: How do I remove a star from an item?
  phrasing_ops: 2
  slug: windmill-favorite-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The flow API from Windmill — 21 operation(s) for flow.
  name: Windmill Flow API
  phrasing_intents:
  - id: listHubFlows
    intent: List flows from the public hub
    question: Which public flows are available in the Windmill hub?
  - id: getHubFlowById
    intent: Get a hub flow by id
    question: How do I fetch a single public flow from the hub by its id?
  - id: listFlowPaths
    intent: List flow paths in a workspace
    question: What flow paths exist in my workspace?
  - id: listSearchFlow
    intent: List flows for the search bar
    question: Which flows show up in the workspace search bar?
  - id: listFlows
    intent: List flows in a workspace
    question: How do I list all the flows in my workspace?
  - id: getFlowHistory
    intent: Get a flow's version history
    question: How do I see the version history of a flow?
  - id: getFlowLatestVersion
    intent: Get the latest version of a flow
    question: How do I get the most recent deployed version of a flow?
  - id: listFlowPathsFromWorkspaceRunnable
    intent: List flow paths under a workspace runnable
    question: Which prompt runner paths exist under a flow in my workspace?
  phrasing_ops: 21
  slug: windmill-flow-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The flow_conversations API from Windmill — 3 operation(s) for flow_conversations.
  name: Windmill Flow Conversations API
  phrasing_intents:
  - id: listFlowConversations
    intent: List conversations in a flow workspace
    question: Which conversations have been recorded in a flow workspace?
  - id: deleteFlowConversation
    intent: Delete a flow conversation
    question: How do I delete a conversation from a flow workspace?
  - id: listConversationMessages
    intent: List messages in a flow conversation
    question: What messages were exchanged in a flow conversation?
  phrasing_ops: 3
  slug: windmill-flow-conversations-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The folder API from Windmill — 11 operation(s) for folder.
  name: Windmill Folder API
  phrasing_intents:
  - id: listFolders
    intent: List folders in a workspace
    question: Which folders exist in my Windmill workspace?
  - id: listFolderNames
    intent: List folder names in a workspace
    question: What folder names are in my workspace?
  - id: createFolder
    intent: Create a folder
    question: How do I create a new folder in a workspace?
  - id: updateFolder
    intent: Update a folder's settings
    question: Can I change the owners or summary of an existing folder?
  - id: deleteFolder
    intent: Delete a folder
    question: How do I delete a folder from a workspace?
  - id: getFolder
    intent: Get a folder's details
    question: What are the details of a specific folder?
  - id: existsFolder
    intent: Check if a folder exists
    question: Does a folder with a given name exist in my workspace?
  - id: getFolderUsage
    intent: Get a folder's usage
    question: How many items are in a folder?
  phrasing_ops: 11
  slug: windmill-folder-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The gcp_trigger API from Windmill — 11 operation(s) for gcp_trigger.
  name: Windmill Gcp Trigger API
  phrasing_intents:
  - id: createGcpTrigger
    intent: Subscribe a script to a Pub/Sub topic
    question: How do I run a Windmill script every time a Google Cloud Pub/Sub message arrives?
  - id: updateGcpTrigger
    intent: Update a GCP-triggered script
    question: Can I change which script a Pub/Sub trigger runs?
  - id: deleteGcpTrigger
    intent: Delete a GCP-triggered script
    question: How do I stop a script from running in response to Pub/Sub messages?
  - id: getGcpTrigger
    intent: Get a GCP-triggered script
    question: What script and topic does a given trigger use?
  - id: listGcpTriggers
    intent: List GCP-triggered scripts
    question: Which scripts are triggered by Pub/Sub topics in my workspace?
  - id: existsGcpTrigger
    intent: Check if a GCP trigger exists
    question: Is there already a trigger at a given path?
  - id: setGcpTriggerMode
    intent: Enable or disable a GCP trigger
    question: How do I pause a script that runs on Pub/Sub messages?
  - id: testGcpConnection
    intent: Test a GCP trigger connection
    question: Can I verify my service account credentials work before creating a trigger?
  phrasing_ops: 11
  slug: windmill-gcp-trigger-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The Git Sync API from Windmill — 7 operation(s) for git sync.
  name: Windmill Git Sync API
  phrasing_intents:
  - id: getGlobalConnectedRepositories
    intent: List GitHub installations across the instance
    question: Which GitHub installations are connected to my Windmill instance?
  - id: installFromWorkspace
    intent: Copy a GitHub installation from another workspace
    question: How do I copy a GitHub installation from one workspace to another?
  - id: deleteFromWorkspace
    intent: Remove a GitHub installation from a workspace
    question: How do I remove a GitHub installation from a workspace?
  - id: exportInstallation
    intent: Get a JWT token for a GitHub installation
    question: How do I get a JWT token for a GitHub App installation in my workspace?
  - id: importInstallation
    intent: Import a GitHub installation from a JWT token
    question: How do I import a GitHub App installation from a JWT token?
  - id: ghesInstallationCallback
    intent: Register a GHES installation callback
    question: How do I register a self-managed GitHub Enterprise Server installation?
  - id: getGhesConfig
    intent: Get the GHES app configuration
    question: What app configuration do I need to build the installation URL for a GHES app?
  phrasing_ops: 7
  slug: windmill-git-sync-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The granular_acl API from Windmill — 3 operation(s) for granular_acl.
  name: Windmill Granular Acl API
  phrasing_intents:
  - id: getGranularAcls
    intent: Get granular ACLs for a path
    question: Who has access to a given path in my workspace?
  - id: addGranularAcls
    intent: Grant granular access to a path
    question: How do I give someone owner access to a folder?
  - id: removeGranularAcls
    intent: Revoke granular access to a path
    question: How do I revoke someone's access to a folder?
  phrasing_ops: 3
  slug: windmill-granular-acl-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The group API from Windmill — 19 operation(s) for group.
  name: Windmill Group API
  phrasing_intents:
  - id: listInstanceGroups
    intent: List instance groups
    question: Which instance groups exist in my Windmill deployment?
  - id: listInstanceGroupsWithWorkspaces
    intent: List instance groups with workspace info
    question: Which instance groups belong to which workspaces?
  - id: getInstanceGroup
    intent: Get an instance group
    question: What is the summary of a particular instance group?
  - id: createInstanceGroup
    intent: Create an instance group
    question: How do I create a new instance group?
  - id: updateInstanceGroup
    intent: Update an instance group's summary
    question: How do I change the summary of an instance group?
  - id: deleteInstanceGroup
    intent: Delete an instance group
    question: How do I delete an instance group?
  - id: addUserToInstanceGroup
    intent: Add a user to an instance group
    question: How do I add a user to an instance group?
  - id: removeUserFromInstanceGroup
    intent: Remove a user from an instance group
    question: How do I remove a user from an instance group?
  phrasing_ops: 19
  slug: windmill-group-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The health API from Windmill — 2 operation(s) for health.
  name: Windmill Health API
  phrasing_intents:
  - id: getHealthStatus
    intent: Check cached health status
    question: Is the Windmill instance up and connected to the database?
  - id: getHealthDetailed
    intent: Get detailed health metrics
    question: What are the database pool stats, worker counts and queue status right now?
  phrasing_ops: 2
  slug: windmill-health-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The helpers API from Windmill — 22 operation(s) for helpers.
  name: Windmill Helpers API
  phrasing_intents:
  - id: duckdbConnectionSettings
    intent: Generate DuckDB connection settings for an S3 path
    question: How do I connect DuckDB to an S3 path so I can query it?
  - id: duckdbConnectionSettingsV2
    intent: Generate DuckDB connection settings for an S3 path (v2)
    question: Can I get DuckDB connection settings for an S3 path using the v2 helper?
  - id: polarsConnectionSettings
    intent: Generate Polars connection arguments for an S3 path
    question: How do I connect Polars to an S3 path so I can read it?
  - id: polarsConnectionSettingsV2
    intent: Get args to read an S3 file in Polars
    question: How do I connect Polars to a file on S3?
  - id: s3ResourceInfo
    intent: Look up the S3 resource behind a path
    question: Which S3 resource is a given path mapped to?
  - id: datasetStorageTestConnection
    intent: Test the workspace object storage connection
    question: Is my workspace's object storage reachable?
  - id: listStoredFiles
    intent: List file keys in object storage
    question: What files are stored in my workspace's object storage?
  - id: loadFileMetadata
    intent: Load metadata of a stored file
    question: What is the size and last modified date of a stored file?
  phrasing_ops: 22
  slug: windmill-helpers-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The http_trigger API from Windmill — 9 operation(s) for http_trigger.
  name: Windmill HTTP Trigger API
  phrasing_intents:
  - id: createHttpTriggers
    intent: Create many HTTP triggers at once
    question: Can I create several HTTP triggers in one request?
  - id: createHttpTrigger
    intent: Create an HTTP trigger
    question: How do I expose a script or flow as an HTTP endpoint?
  - id: updateHttpTrigger
    intent: Update an existing HTTP trigger
    question: Can I change the script a trigger runs after it's created?
  - id: deleteHttpTrigger
    intent: Delete an HTTP trigger
    question: How do I remove an HTTP trigger I no longer need?
  - id: getHttpTrigger
    intent: Get an HTTP trigger's details
    question: What script and method does a given trigger use?
  - id: listHttpTriggers
    intent: List HTTP triggers in a workspace
    question: Which HTTP triggers exist in my workspace?
  - id: existsHttpTrigger
    intent: Check if an HTTP trigger exists
    question: Is a particular HTTP trigger path already taken?
  - id: existsRoute
    intent: Check if a route path is taken
    question: Is a given route path already taken by another trigger?
  phrasing_ops: 9
  slug: windmill-http-trigger-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The indexSearch API from Windmill — 7 operation(s) for indexsearch.
  name: Windmill Index Search API
  phrasing_intents:
  - id: searchJobsIndex
    intent: Search the job index
    question: How do I search the job index for a keyword?
  - id: searchLogsIndex
    intent: Search the service log index
    question: How do I search service logs for a keyword?
  - id: countSearchLogsIndex
    intent: Count log hits across hosts
    question: How many log lines match a keyword across all hosts?
  - id: getIndexDiskStorageSizes
    intent: Get index disk storage sizes
    question: How much disk space is used by the index?
  - id: clearIndex
    intent: Clear an index and restart the indexer
    question: How do I clear an index and restart the indexer?
  - id: getIndexStorageSizes
    intent: Get index storage sizes
    question: What are the index storage sizes on disk and S3?
  - id: getIndexerStatus
    intent: Get the indexer status
    question: Is the indexer live and how much storage does it use?
  phrasing_ops: 7
  slug: windmill-indexsearch-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The input API from Windmill — 6 operation(s) for input.
  name: Windmill Input API
  phrasing_intents:
  - id: getInputHistory
    intent: List inputs used in past jobs
    question: Which inputs did my completed jobs use?
  - id: getArgsFromHistoryOrSavedInput
    intent: Get the args of a job or saved input
    question: What arguments did a past job pass?
  - id: listInputs
    intent: List saved inputs for a runnable
    question: What saved inputs exist for a runnable?
  - id: createInput
    intent: Create a saved input
    question: How do I save input args for reuse?
  - id: updateInput
    intent: Update an input's name and visibility
    question: How do I rename an input in a workspace?
  - id: deleteInput
    intent: Delete a saved input
    question: How do I delete a saved input?
  phrasing_ops: 6
  slug: windmill-input-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The integration API from Windmill — 1 operation(s) for integration.
  name: Windmill Integration API
  phrasing_intents:
  - id: listHubIntegrations
    intent: List integrations from the integration hub
    question: Which integrations are available in the Windmill integration hub?
  phrasing_ops: 1
  slug: windmill-integration-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The job API from Windmill — 77 operation(s) for job.
  name: Windmill Job API
  phrasing_intents:
  - id: listSelectedJobGroups
    intent: List job groups by kind and path
    question: Which job scripts and flows are grouped together by kind and path?
  - id: runScriptByPath
    intent: Run a script by path
    question: How do I run a script by its path?
  - id: runWaitResultScriptByPath
    intent: Run a script and wait for its result
    question: How do I run a script by path and wait for the result?
  - id: runWaitResultScriptByPathGet
    intent: Run a script by path and wait for its result
    question: Can I run a script by path and wait for its result in a GET request?
  - id: runWaitResultFlowByPath
    intent: Run a flow by path and wait for its result
    question: How do I run a flow by path and wait until it finishes?
  - id: runWaitResultFlowByVersion
    intent: Run a flow version and wait for completion
    question: How do I invoke a flow version and block until it finishes?
  - id: runWaitResultFlowByVersionGet
    intent: Run a flow version with a GET request
    question: Can I use a GET request to run a flow version and wait for completion?
  - id: runAndStreamFlowByPath
    intent: Run a flow by path and stream updates via SSE
    question: How do I start a flow by path and stream its updates over SSE?
  phrasing_ops: 86
  slug: windmill-job-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The kafka_trigger API from Windmill — 10 operation(s) for kafka_trigger.
  name: Windmill Kafka Trigger API
  phrasing_intents:
  - id: createKafkaTrigger
    intent: Create a Kafka trigger
    question: How do I start a flow every time a message arrives on a Kafka topic?
  - id: updateKafkaTrigger
    intent: Update a Kafka trigger
    question: Can I change which topics a Kafka trigger listens to?
  - id: deleteKafkaTrigger
    intent: Delete a Kafka trigger
    question: How do I stop a Kafka trigger from running?
  - id: getKafkaTrigger
    intent: Get a Kafka trigger
    question: What topics and filters does a Kafka trigger use?
  - id: listKafkaTriggers
    intent: List Kafka triggers
    question: Which Kafka triggers exist in my workspace?
  - id: existsKafkaTrigger
    intent: Check if a Kafka trigger exists
    question: Does a Kafka trigger with this path already exist?
  - id: setKafkaTriggerMode
    intent: Enable or disable a Kafka trigger
    question: How do I pause a Kafka trigger without deleting it?
  - id: testKafkaConnection
    intent: Test a Kafka connection
    question: Can I check that a Kafka connection works before creating a trigger?
  phrasing_ops: 10
  slug: windmill-kafka-trigger-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The mcp API from Windmill — 1 operation(s) for mcp.
  name: Windmill MCP API
  phrasing_intents:
  - id: listMcpTools
    intent: List MCP tools available to a workspace
    question: Which MCP tools are available to my workspace?
  phrasing_ops: 1
  slug: windmill-mcp-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The mcp_oauth API from Windmill — 3 operation(s) for mcp_oauth.
  name: Windmill MCP OAUTH API
  phrasing_intents:
  - id: discoverMcpOAuth
    intent: Discover an MCP server's OAuth metadata
    question: What OAuth metadata does an MCP server advertise for login?
  - id: startMcpOAuthPopup
    intent: Start an MCP OAuth popup login
    question: How do I open a popup that starts an MCP server OAuth flow?
  - id: mcpOAuthCallback
    intent: Complete an MCP OAuth callback
    question: What happens after the user approves an MCP OAuth login?
  phrasing_ops: 3
  slug: windmill-mcp-oauth-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The metrics API from Windmill — 3 operation(s) for metrics.
  name: Windmill Metrics API
  phrasing_intents:
  - id: getJobMetrics
    intent: Get a job's metrics over time
    question: Can I pull a job's metrics as a time series over a date range?
  - id: setJobProgress
    intent: Report a job's progress percentage
    question: How do I report a job's progress as a percentage?
  - id: getJobProgress
    intent: Get a job's progress percentage
    question: What percentage has a job completed?
  phrasing_ops: 3
  slug: windmill-metrics-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The mqtt_trigger API from Windmill — 8 operation(s) for mqtt_trigger.
  name: Windmill Mqtt Trigger API
  phrasing_intents:
  - id: createMqttTrigger
    intent: Subscribe a script to MQTT topics
    question: How do I run a script every time a message arrives on an MQTT topic?
  - id: updateMqttTrigger
    intent: Change an existing MQTT trigger
    question: How do I point an existing MQTT trigger at a different script?
  - id: deleteMqttTrigger
    intent: Delete an MQTT trigger
    question: How do I stop a script from running on MQTT messages?
  - id: getMqttTrigger
    intent: Get an MQTT trigger's settings
    question: What topics and QoS does a given MQTT trigger subscribe to?
  - id: listMqttTriggers
    intent: List MQTT triggers
    question: Which MQTT triggers exist in my workspace?
  - id: existsMqttTrigger
    intent: Check if an MQTT trigger exists
    question: Does an MQTT trigger with a given path exist?
  - id: setMqttTriggerMode
    intent: Enable or disable an MQTT trigger
    question: How do I pause an MQTT trigger without deleting it?
  - id: testMqttConnection
    intent: Test an MQTT broker connection
    question: How do I check that a broker connection works before creating an MQTT trigger?
  phrasing_ops: 8
  slug: windmill-mqtt-trigger-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The native_trigger API from Windmill — 13 operation(s) for native_trigger.
  name: Windmill Native Trigger API
  phrasing_intents:
  - id: createNativeTrigger
    intent: Create a native trigger for an external service
    question: How do I set up a native trigger that runs a script when an external event happens?
  - id: updateNativeTrigger
    intent: Update an existing native trigger
    question: Can I change the event types a native trigger listens for?
  - id: getNativeTrigger
    intent: Get a native trigger by external ID
    question: What script and config does a given native trigger use?
  - id: deleteNativeTrigger
    intent: Delete a native trigger
    question: How do I remove a native trigger I no longer need?
  - id: listNativeTriggers
    intent: List native triggers for an external service
    question: Which native triggers are set up for a given service in my workspace?
  - id: existsNativeTrigger
    intent: Check whether a native trigger exists
    question: Is a native trigger with a given external ID already set up?
  - id: syncNativeTriggers
    intent: Sync native triggers with an external service
    question: How do I refresh my native triggers to match what the external service reports?
  - id: listNextCloudEvents
    intent: List NextCloud events available for triggers
    question: Which NextCloud events can I trigger on?
  phrasing_ops: 13
  slug: windmill-native-trigger-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The nats_trigger API from Windmill — 8 operation(s) for nats_trigger.
  name: Windmill Nats Trigger API
  phrasing_intents:
  - id: createNatsTrigger
    intent: Create a NATS message trigger
    question: How do I run a script automatically when a NATS message arrives?
  - id: updateNatsTrigger
    intent: Update an existing NATS trigger
    question: Can I change which NATS subjects a trigger listens to?
  - id: deleteNatsTrigger
    intent: Delete a NATS trigger
    question: How do I stop a script from running on NATS messages?
  - id: getNatsTrigger
    intent: Get a NATS trigger
    question: What subjects and script does a NATS trigger use?
  - id: listNatsTriggers
    intent: List NATS triggers
    question: Which NATS triggers exist in my workspace?
  - id: existsNatsTrigger
    intent: Check if a NATS trigger exists
    question: Is there already a NATS trigger at a given path?
  - id: setNatsTriggerMode
    intent: Enable or disable a NATS trigger
    question: How do I disable a NATS trigger so it stops running?
  - id: testNatsConnection
    intent: Test a NATS connection
    question: Can I verify a NATS connection configuration works before using it?
  phrasing_ops: 8
  slug: windmill-nats-trigger-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The npm_proxy API from Windmill — 4 operation(s) for npm_proxy.
  name: Windmill Npm Proxy API
  phrasing_intents:
  - id: getNpmPackageMetadata
    intent: Get metadata for an npm package
    question: What version and dependencies does a private npm package have?
  - id: resolveNpmPackageVersion
    intent: Resolve an npm package version
    question: Which version does a tagged npm package resolve to?
  - id: getNpmPackageFiletree
    intent: Get the file tree of an npm package
    question: What files does a private npm package contain?
  - id: getNpmPackageFile
    intent: Get a file from an npm package
    question: Can I fetch a single file from a private npm package?
  phrasing_ops: 4
  slug: windmill-npm-proxy-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The oidc API from Windmill — 1 operation(s) for oidc.
  name: Windmill Oidc API
  phrasing_intents:
  - id: getOidcToken
    intent: Get an OIDC token for a workspace
    question: How do I get an OIDC token for my Windmill workspace?
  phrasing_ops: 1
  slug: windmill-oidc-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The path_autocomplete API from Windmill — 1 operation(s) for path_autocomplete.
  name: Windmill Path Autocomplete API
  phrasing_intents:
  - id: listPathAutocompletePaths
    intent: List all paths for client autocomplete
    question: How do I get every script, flow, app and resource path in a workspace for a client-side autocomplete?
  phrasing_ops: 1
  slug: windmill-path-autocomplete-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The postgres_trigger API from Windmill — 20 operation(s) for postgres_trigger.
  name: Windmill Postgres Trigger API
  phrasing_intents:
  - id: getPostgresVersion
    intent: Get the version of the connected PostgreSQL database
    question: Which version of PostgreSQL is my Windmill workspace connected to?
  - id: isValidPostgresConfiguration
    intent: Check if the Postgres connection uses logical replication
    question: Is my PostgreSQL connection configured for logical replication?
  - id: createTemplateScript
    intent: Generate a template script for Postgres triggers
    question: How do I generate a starter script for a Postgres trigger?
  - id: getTemplateScript
    intent: Get a Postgres template script
    question: What does a specific Postgres template script contain?
  - id: listPostgresReplicationSlot
    intent: List replication slots on a Postgres connection
    question: Which replication slots exist on my PostgreSQL connection?
  - id: createPostgresReplicationSlot
    intent: Create a replication slot on a Postgres connection
    question: How do I create a new replication slot on a PostgreSQL connection?
  - id: deletePostgresReplicationSlot
    intent: Delete a replication slot on a Postgres connection
    question: How do I drop a replication slot from a PostgreSQL connection?
  - id: listPostgresPublication
    intent: List publications on a Postgres connection
    question: Which publications exist on my PostgreSQL connection?
  phrasing_ops: 20
  slug: windmill-postgres-trigger-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The raw_app API from Windmill — 1 operation(s) for raw_app.
  name: Windmill Raw App API
  phrasing_intents:
  - id: listRawApps
    intent: List raw apps in a workspace
    question: Which raw apps exist in my workspace?
  phrasing_ops: 1
  slug: windmill-raw-app-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The resource API from Windmill — 23 operation(s) for resource.
  name: Windmill Resource API
  phrasing_intents:
  - id: createResource
    intent: Create a resource
    question: How do I add a JSON or scriptable value to a workspace?
  - id: deleteResource
    intent: Delete a resource
    question: How do I delete one resource?
  - id: deleteResourcesBulk
    intent: Delete several resources at once
    question: Can I delete many resources in one call?
  - id: updateResource
    intent: Update a resource's value and metadata
    question: How do I change a resource's value and description?
  - id: updateResourceValue
    intent: Update only a resource's value
    question: Can I change just a resource's value without touching its path or type?
  - id: getResource
    intent: Get a resource's metadata
    question: What type and description does a resource have?
  - id: getResourceValueInterpolated
    intent: Get a resource's value with interpolation
    question: Can I get a resource's value with variables and resources fully unrolled?
  - id: getResourceValue
    intent: Get a resource's raw value
    question: What raw value is stored in a resource?
  phrasing_ops: 23
  slug: windmill-resource-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The schedule API from Windmill — 10 operation(s) for schedule.
  name: Windmill Schedule API
  phrasing_intents:
  - id: previewSchedule
    intent: Preview a cron schedule
    question: How do I see what a cron schedule would run before I create it?
  - id: createSchedule
    intent: Schedule a script or flow to run on a cron
    question: How do I run a script every night at midnight?
  - id: updateSchedule
    intent: Update an existing cron schedule
    question: How do I change the cron expression of a schedule I already created?
  - id: setScheduleEnabled
    intent: Enable or disable a cron schedule
    question: How do I pause a schedule without deleting it?
  - id: deleteSchedule
    intent: Delete a cron schedule
    question: How do I remove a schedule I no longer need?
  - id: getSchedule
    intent: Get a cron schedule
    question: What cron and timezone does a schedule use?
  - id: existsSchedule
    intent: Check whether a cron schedule exists
    question: Does a schedule with this path already exist?
  - id: listSchedules
    intent: List cron schedules in a workspace
    question: Which cron schedules are defined in my workspace?
  phrasing_ops: 10
  slug: windmill-schedule-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The script API from Windmill — 34 operation(s) for script.
  name: Windmill Script API
  phrasing_intents:
  - id: getHubScriptContentByPath
    intent: Get a script's content from the Hub
    question: Can I read just the content of a script from the Windmill Hub?
  - id: getHubScriptByPath
    intent: Get a Hub script with its full record
    question: How do I fetch a Hub script including its full record?
  - id: pickHubScriptByPath
    intent: Record a Hub script pick
    question: Can I record that I picked a Hub script?
  - id: getTopHubScripts
    intent: List the top Hub scripts
    question: Which Hub scripts are the most popular?
  - id: queryHubScripts
    intent: Find Hub scripts by similarity
    question: Can I find Hub scripts similar to a text?
  - id: listSearchScript
    intent: List scripts for search
    question: What scripts are available for search in a workspace?
  - id: listScripts
    intent: List scripts in a workspace
    question: Which scripts exist in my workspace?
  - id: listScriptPaths
    intent: List script paths in a workspace
    question: What script paths exist in my workspace?
  phrasing_ops: 34
  slug: windmill-script-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The service_logs API from Windmill — 2 operation(s) for service_logs.
  name: Windmill Service Logs API
  phrasing_intents:
  - id: listLogFiles
    intent: List service log files by time
    question: Which service log files were created between two timestamps?
  - id: getLogFile
    intent: Get a service log file by path
    question: How do I read the raw log file at a given path?
  phrasing_ops: 2
  slug: windmill-service-logs-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The setting API from Windmill — 43 operation(s) for setting.
  name: Windmill Setting API
  phrasing_intents:
  - id: refreshCustomInstanceUserPwd
    intent: Reset the custom instance user password
    question: How do I rotate the password of the custom instance user?
  - id: listCustomInstanceDbs
    intent: List custom instance databases
    question: Which custom instance databases exist?
  - id: setupCustomInstanceDb
    intent: Create a custom instance database
    question: How do I create a new database for my custom instance?
  - id: dropCustomInstanceDb
    intent: Drop a custom instance database
    question: How do I drop a custom instance database?
  - id: getGlobal
    intent: Get a global setting
    question: What is the value of a global setting?
  - id: setGlobal
    intent: Set a global setting
    question: How do I change a global setting?
  - id: getRuffConfig
    intent: Get the instance Ruff config
    question: What is the instance-level Ruff config?
  - id: getLocal
    intent: Get local settings
    question: What are my local settings?
  phrasing_ops: 46
  slug: windmill-setting-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The settings API from Windmill — 4 operation(s) for settings.
  name: Windmill Settings API
  phrasing_intents:
  - id: backendVersion
    intent: Get the Windmill backend version
    question: Which version of the Windmill backend is running?
  - id: backendUptodate
    intent: Check whether the backend is up to date
    question: Is my Windmill backend up to date with the latest release?
  - id: getLicenseId
    intent: Get the enterprise license ID
    question: What is my Windmill enterprise license ID?
  - id: getOpenApiYaml
    intent: Download the OpenAPI spec
    question: Where can I download the OpenAPI YAML specification for the backend?
  phrasing_ops: 4
  slug: windmill-settings-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The sqs_trigger API from Windmill — 8 operation(s) for sqs_trigger.
  name: Windmill Sqs Trigger API
  phrasing_intents:
  - id: createSqsTrigger
    intent: Poll an SQS queue and run a script on messages
    question: How do I get Windmill to run a script every time a message arrives on an SQS queue?
  - id: updateSqsTrigger
    intent: Change an existing SQS trigger's settings
    question: Can I point an existing SQS trigger at a different script or flow?
  - id: deleteSqsTrigger
    intent: Delete an SQS trigger
    question: How do I stop an SQS trigger from polling a queue?
  - id: getSqsTrigger
    intent: Get an SQS trigger's details
    question: Which AWS queue does a given SQS trigger poll?
  - id: listSqsTriggers
    intent: List SQS triggers in a workspace
    question: Which SQS triggers exist in my workspace?
  - id: existsSqsTrigger
    intent: Check whether an SQS trigger exists
    question: Is there already an SQS trigger at a given path?
  - id: setSqsTriggerMode
    intent: Enable or disable an SQS trigger
    question: How do I temporarily disable an SQS trigger without deleting it?
  - id: testSqsConnection
    intent: Test an SQS trigger connection
    question: Can I test that an SQS trigger can actually reach the queue?
  phrasing_ops: 8
  slug: windmill-sqs-trigger-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The teams API from Windmill — 1 operation(s) for teams.
  name: Windmill Teams API
  phrasing_intents:
  - id: sendMessageToConversation
    intent: Send a card back to a Teams activity
    question: How do I reply to a Microsoft Teams activity with a card?
  phrasing_ops: 1
  slug: windmill-teams-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The token API from Windmill — 1 operation(s) for token.
  name: Windmill Token API
  phrasing_intents:
  - id: ListAvailableScopes
    intent: List the scopes available for tokens
    question: Which scopes can I assign to a new token?
  phrasing_ops: 1
  slug: windmill-token-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The trigger API from Windmill — 2 operation(s) for trigger.
  name: Windmill Trigger API
  phrasing_intents:
  - id: resumeSuspendedTriggerJobs
    intent: Resume suspended jobs for a trigger
    question: How do I restart the suspended jobs of a trigger?
  - id: cancelSuspendedTriggerJobs
    intent: Cancel suspended jobs for a trigger
    question: How do I cancel the suspended jobs of a trigger?
  phrasing_ops: 2
  slug: windmill-trigger-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The user API from Windmill — 53 operation(s) for user.
  name: Windmill User API
  phrasing_intents:
  - id: login
    intent: Log in with email and password
    question: How do I sign a user in with their email and password?
  - id: logout
    intent: Log out the current user
    question: How do I sign out the user I'm logged in as?
  - id: isSmtpConfigured
    intent: Check if password reset emails can be sent
    question: Is SMTP configured so password reset emails can go out?
  - id: isPasswordLoginDisabled
    intent: Check if password login is disabled for the instance
    question: Is password login turned off for the whole instance?
  - id: requestPasswordReset
    intent: Request a password reset email
    question: How do I send a user a password reset email?
  - id: resetPassword
    intent: Reset a password with a reset token
    question: How do I set a new password using the token from a reset email?
  - id: getUser
    intent: Get a user's profile
    question: How do I look up a user's profile by username?
  - id: updateUser
    intent: Update a user's admin status or operator
    question: How do I make a user an admin or operator?
  phrasing_ops: 54
  slug: windmill-user-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The variable API from Windmill — 10 operation(s) for variable.
  name: Windmill Variable API
  phrasing_intents:
  - id: createVariable
    intent: Create a workspace variable
    question: How do I store a secret value as a variable in my workspace?
  - id: encryptValue
    intent: Encrypt a variable's value
    question: How do I encrypt a value that was already stored as plain text?
  - id: deleteVariable
    intent: Delete a variable
    question: How do I delete one variable by its path?
  - id: deleteVariablesBulk
    intent: Delete several variables at once
    question: Can I delete many variables in one request?
  - id: updateVariable
    intent: Update a variable's value or description
    question: How do I change the value of an existing variable?
  - id: getVariable
    intent: Get a variable's details
    question: What is stored in a given variable path?
  - id: getVariableValue
    intent: Get a variable's decrypted value
    question: How do I read the decrypted value of a secret variable?
  - id: existsVariable
    intent: Check if a variable exists
    question: Does a variable at this path exist?
  phrasing_ops: 10
  slug: windmill-variable-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The volume API from Windmill — 4 operation(s) for volume.
  name: Windmill Volume API
  phrasing_intents:
  - id: listVolumes
    intent: List volumes in a workspace
    question: Which volumes exist in my workspace?
  - id: getVolumeStorage
    intent: Get a workspace's volume storage name
    question: Which storage name is used for a workspace's volumes?
  - id: createVolume
    intent: Create a volume in a workspace
    question: How do I create a new volume in a workspace?
  - id: deleteVolume
    intent: Delete a volume from a workspace
    question: Can an admin delete a volume from a workspace?
  phrasing_ops: 4
  slug: windmill-volume-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The websocket_trigger API from Windmill — 8 operation(s) for websocket_trigger.
  name: Windmill Websocket Trigger API
  phrasing_intents:
  - id: createWebsocketTrigger
    intent: Connect a WebSocket URL to a script
    question: How do I connect a WebSocket server to a script or flow?
  - id: updateWebsocketTrigger
    intent: Update a WebSocket trigger
    question: How do I change the URL or filters of an existing WebSocket trigger?
  - id: deleteWebsocketTrigger
    intent: Delete a WebSocket trigger
    question: How do I remove a WebSocket trigger?
  - id: getWebsocketTrigger
    intent: Get a WebSocket trigger
    question: What URL and filters does a WebSocket trigger use?
  - id: listWebsocketTriggers
    intent: List WebSocket triggers
    question: Which WebSocket triggers exist in my workspace?
  - id: existsWebsocketTrigger
    intent: Check if a WebSocket trigger exists
    question: Does a WebSocket trigger with this path exist?
  - id: setWebsocketTriggerMode
    intent: Enable or disable a WebSocket trigger
    question: How do I turn a WebSocket trigger on or off?
  - id: testWebsocketConnection
    intent: Test a WebSocket URL connection
    question: Can I test a WebSocket URL before creating a trigger?
  phrasing_ops: 8
  slug: windmill-websocket-trigger-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The worker API from Windmill — 9 operation(s) for worker.
  name: Windmill Worker API
  phrasing_intents:
  - id: getCustomTags
    intent: List instance-wide custom tags
    question: Which custom tags are available across the whole Windmill instance?
  - id: getCustomTagsForWorkspace
    intent: List custom tags for a workspace
    question: What custom tags can I use in a specific workspace?
  - id: geDefaultTags
    intent: List instance-wide default tags
    question: What default tags does the instance use?
  - id: isDefaultTagsPerWorkspace
    intent: Check whether default tags are per workspace
    question: Are default tags scoped per workspace?
  - id: listWorkers
    intent: List workers
    question: Which workers are registered and running?
  - id: existsWorkersWithTags
    intent: Check whether workers have certain tags
    question: Are there any workers tagged with a given set of tags?
  - id: getQueueMetrics
    intent: Get worker queue metrics
    question: How many jobs are waiting and running across all workers?
  - id: getCountsOfJobsWaitingPerTag
    intent: Count jobs queued by tag
    question: How many jobs are waiting for an executor, grouped by tag?
  phrasing_ops: 9
  slug: windmill-worker-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The workspace API from Windmill — 96 operation(s) for workspace.
  name: Windmill Workspace API
  slug: windmill-workspace-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The workspace_dependencies API from Windmill — 5 operation(s) for workspace_dependencies.
  name: Windmill Workspace Dependencies API
  phrasing_intents:
  - id: createWorkspaceDependencies
    intent: Create a workspace dependency
    question: How do I add a new dependency to my workspace?
  - id: archiveWorkspaceDependencies
    intent: Archive a workspace dependency
    question: How do I archive a workspace dependency?
  - id: deleteWorkspaceDependencies
    intent: Delete a workspace dependency
    question: How do I delete a workspace dependency?
  - id: listWorkspaceDependencies
    intent: List all workspace dependencies
    question: What dependencies exist in my workspace?
  - id: getLatestWorkspaceDependencies
    intent: Get the latest workspace dependency for a language
    question: What is the latest version of a dependency in a language?
  phrasing_ops: 5
  slug: windmill-workspace-dependencies-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The workspace_integration API from Windmill — 8 operation(s) for workspace_integration.
  name: Windmill Workspace Integration API
  phrasing_intents:
  - id: listNativeTriggerServices
    intent: List native trigger integrations
    question: Which OAuth services can I set up native triggers for?
  - id: checkIfNativeTriggersServiceExists
    intent: Check a trigger integration exists
    question: Is there already a native trigger integration for a service?
  - id: createNativeTriggerService
    intent: Create a native trigger integration
    question: How do I set up a native trigger integration for a service?
  - id: generateNativeTriggerServiceConnectUrl
    intent: Generate a connect URL for a trigger integration
    question: How do I get a connect URL for a native trigger integration?
  - id: checkInstanceSharingAvailable
    intent: Check instance-level sharing for a trigger service
    question: Can I share instance-level credentials for a trigger service?
  - id: generateInstanceConnectUrl
    intent: Generate an instance-level connect URL
    question: How do I generate a connection link using instance-level credentials?
  - id: deleteNativeTriggerService
    intent: Delete a native trigger integration
    question: How do I remove a native trigger integration?
  - id: nativeTriggerServiceCallback
    intent: Handle a trigger service OAuth callback
    question: What happens when a user completes the OAuth flow for a trigger service?
  phrasing_ops: 8
  slug: windmill-workspace-integration-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The oauth API from Windmill — 13 operation(s) for oauth.
  name: Windmill OAUTH API
  phrasing_intents:
  - id: connectSlackCallback
    intent: Complete the OAuth callback for a workspace
    question: How does a user finish the OAuth flow for a specific workspace after logging in?
  - id: connectSlackCallbackInstance
    intent: Complete the instance-level Slack OAuth callback
    question: Can I finish the Slack OAuth callback from an instance without a workspace path?
  - id: connectSlackInstance
    intent: Connect a Slack workspace with a pre-minted bot token
    question: Can I connect a Slack workspace using a bot token I already minted?
  - id: connectCallback
    intent: Exchange an OAuth code for the client's token
    question: How do I turn an OAuth authorization code into a token for a connected OAuth app?
  - id: createAccount
    intent: Create an OAuth account for a workspace
    question: How do I create an OAuth account for a workspace using a refresh token?
  - id: connectClientCredentials
    intent: Connect using client credentials
    question: How do I connect a client using its client ID and secret?
  - id: refreshToken
    intent: Refresh an OAuth token
    question: How do I refresh an OAuth token for a workspace?
  - id: disconnectAccount
    intent: Disconnect an OAuth account
    question: How do I disconnect an OAuth account from a workspace?
  phrasing_ops: 13
  slug: windmill-oauth-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The ai API from Windmill, for ai.
  name: Windmill AI API
  slug: windmill-ai-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The ai_evals API from Windmill, for ai_evals.
  name: Windmill AI Evals API
  slug: windmill-ai-evals-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The amqp_trigger API from Windmill, for amqp_trigger.
  name: Windmill Amqp Trigger API
  slug: windmill-amqp-trigger-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The data_metric API from Windmill, for data_metric.
  name: Windmill Data Metric API
  slug: windmill-data-metric-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The dbt API from Windmill, for dbt.
  name: Windmill Dbt API
  slug: windmill-dbt-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The hubPublish API from Windmill, for hubpublish.
  name: Windmill Hub Publish API
  slug: windmill-hubpublish-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The slack_agents API from Windmill, for slack_agents.
  name: Windmill Slack Agents API
  slug: windmill-slack-agents-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The trash API from Windmill, for trash.
  name: Windmill Trash API
  slug: windmill-trash-api
- baseURL: https://app.windmill.dev/api
  baseurl_source: declared
  description: The Open API API from Windmill, for open api.
  name: Windmill Open API
  phrasing_intents:
  - id: generateOpenapiSpec
    intent: Generate an OpenAPI spec from routes or webhooks
    question: Can I generate an OpenAPI spec from my workspace's HTTP routes?
  - id: DownloadOpenapiSpec
    intent: Download the OpenAPI spec as a file
    question: Can I download the OpenAPI spec for my workspace as a file?
  phrasing_ops: 2
  slug: windmill-open-api-api
arazzos:
- description: Create a workspace, confirm it exists, then read back its display name.
  name: Windmill Bootstrap a Workspace
  slug: windmill-bootstrap-workspace-workflow
- description: Deploy a new script from source, confirm it deployed, then run it.
  name: Windmill Create and Run a Script
  slug: windmill-create-and-run-script-workflow
- description: Create a typed resource, verify its value, then run a script that consumes it.
  name: Windmill Provision a Resource and Run a Consuming Script
  slug: windmill-provision-resource-and-run-script-workflow
- description: Create a variable, verify its value, then run a script that reads it.
  name: Windmill Provision a Variable and Run a Consuming Script
  slug: windmill-provision-variable-and-run-script-workflow
- description: Trigger a flow by path, poll job updates until completion, then read the result.
  name: Windmill Run a Flow and Await its Result
  slug: windmill-run-flow-and-await-result-workflow
- description: Trigger a script by path, poll the job until it completes, then read the result.
  name: Windmill Run a Script and Await its Result
  slug: windmill-run-script-and-await-result-workflow
- description: Run a script, await its result, capture it, then delete the completed job record.
  name: Windmill Run a Script and Clean up its Job
  slug: windmill-run-script-and-cleanup-job-workflow
- description: Run a script, inspect the job, and cancel it if it is still queued or running.
  name: Windmill Run a Script with a Cancel Guard
  slug: windmill-run-script-with-timeout-cancel-workflow
- description: Resolve a flow, create a cron schedule for it, then read the schedule back.
  name: Windmill Schedule a Flow
  slug: windmill-schedule-flow-workflow
- description: Resolve a script, create a cron schedule for it, then read the schedule back.
  name: Windmill Schedule a Script
  slug: windmill-schedule-script-workflow
artifact_total: 404
collections:
- collection_type: postman
  name: Windmill admin API
  slug: postman-windmill-admin-api
- collection_type: postman
  name: Windmill admin agent_workers API
  slug: postman-windmill-agent-workers-api
- collection_type: postman
  name: Windmill admin app API
  slug: postman-windmill-app-api
- collection_type: postman
  name: Windmill admin asset API
  slug: postman-windmill-asset-api
- collection_type: postman
  name: Windmill admin audit API
  slug: postman-windmill-audit-api
- collection_type: postman
  name: Windmill admin azure_trigger API
  slug: postman-windmill-azure-trigger-api
- collection_type: postman
  name: Windmill admin capture API
  slug: postman-windmill-capture-api
- collection_type: postman
  name: Windmill admin concurrencyGroups API
  slug: postman-windmill-concurrencygroups-api
- collection_type: postman
  name: Windmill admin config API
  slug: postman-windmill-config-api
- collection_type: postman
  name: Windmill admin documentation API
  slug: postman-windmill-documentation-api
- collection_type: postman
  name: Windmill admin draft API
  slug: postman-windmill-draft-api
- collection_type: postman
  name: Windmill admin email_trigger API
  slug: postman-windmill-email-trigger-api
- collection_type: postman
  name: Windmill admin favorite API
  slug: postman-windmill-favorite-api
- collection_type: postman
  name: Windmill admin flow API
  slug: postman-windmill-flow-api
- collection_type: postman
  name: Windmill admin flow_conversations API
  slug: postman-windmill-flow-conversations-api
- collection_type: postman
  name: Windmill admin folder API
  slug: postman-windmill-folder-api
- collection_type: postman
  name: Windmill admin gcp_trigger API
  slug: postman-windmill-gcp-trigger-api
- collection_type: postman
  name: Windmill admin Git Sync API
  slug: postman-windmill-git-sync-api
- collection_type: postman
  name: Windmill admin granular_acl API
  slug: postman-windmill-granular-acl-api
- collection_type: postman
  name: Windmill admin group API
  slug: postman-windmill-group-api
- collection_type: postman
  name: Windmill admin health API
  slug: postman-windmill-health-api
- collection_type: postman
  name: Windmill admin helpers API
  slug: postman-windmill-helpers-api
- collection_type: postman
  name: Windmill admin http_trigger API
  slug: postman-windmill-http-trigger-api
- collection_type: postman
  name: Windmill admin indexSearch API
  slug: postman-windmill-indexsearch-api
- collection_type: postman
  name: Windmill admin input API
  slug: postman-windmill-input-api
- collection_type: postman
  name: Windmill admin integration API
  slug: postman-windmill-integration-api
- collection_type: postman
  name: Windmill admin job API
  slug: postman-windmill-job-api
- collection_type: postman
  name: Windmill admin kafka_trigger API
  slug: postman-windmill-kafka-trigger-api
- collection_type: postman
  name: Windmill admin mcp API
  slug: postman-windmill-mcp-api
- collection_type: postman
  name: Windmill admin mcp_oauth API
  slug: postman-windmill-mcp-oauth-api
- collection_type: postman
  name: Windmill admin metrics API
  slug: postman-windmill-metrics-api
- collection_type: postman
  name: Windmill admin mqtt_trigger API
  slug: postman-windmill-mqtt-trigger-api
- collection_type: postman
  name: Windmill admin native_trigger API
  slug: postman-windmill-native-trigger-api
- collection_type: postman
  name: Windmill admin nats_trigger API
  slug: postman-windmill-nats-trigger-api
- collection_type: postman
  name: Windmill admin npm_proxy API
  slug: postman-windmill-npm-proxy-api
- collection_type: postman
  name: Windmill admin oauth API
  slug: postman-windmill-oauth-api
- collection_type: postman
  name: Windmill admin oidc API
  slug: postman-windmill-oidc-api
- collection_type: postman
  name: Windmill admin openapi API
  slug: postman-windmill-openapi-api
- collection_type: postman
  name: Windmill admin path_autocomplete API
  slug: postman-windmill-path-autocomplete-api
- collection_type: postman
  name: Windmill admin postgres_trigger API
  slug: postman-windmill-postgres-trigger-api
- collection_type: postman
  name: Windmill admin raw_app API
  slug: postman-windmill-raw-app-api
- collection_type: postman
  name: Windmill admin resource API
  slug: postman-windmill-resource-api
- collection_type: postman
  name: Windmill admin schedule API
  slug: postman-windmill-schedule-api
- collection_type: postman
  name: Windmill admin script API
  slug: postman-windmill-script-api
- collection_type: postman
  name: Windmill admin service_logs API
  slug: postman-windmill-service-logs-api
- collection_type: postman
  name: Windmill admin setting API
  slug: postman-windmill-setting-api
- collection_type: postman
  name: Windmill admin settings API
  slug: postman-windmill-settings-api
- collection_type: postman
  name: Windmill admin sqs_trigger API
  slug: postman-windmill-sqs-trigger-api
- collection_type: postman
  name: Windmill admin teams API
  slug: postman-windmill-teams-api
- collection_type: postman
  name: Windmill admin token API
  slug: postman-windmill-token-api
- collection_type: postman
  name: Windmill admin trigger API
  slug: postman-windmill-trigger-api
- collection_type: postman
  name: Windmill admin user API
  slug: postman-windmill-user-api
- collection_type: postman
  name: Windmill admin variable API
  slug: postman-windmill-variable-api
- collection_type: postman
  name: Windmill admin volume API
  slug: postman-windmill-volume-api
- collection_type: postman
  name: Windmill admin websocket_trigger API
  slug: postman-windmill-websocket-trigger-api
- collection_type: postman
  name: Windmill admin worker API
  slug: postman-windmill-worker-api
- collection_type: postman
  name: Windmill admin workspace API
  slug: postman-windmill-workspace-api
- collection_type: postman
  name: Windmill admin workspace_dependencies API
  slug: postman-windmill-workspace-dependencies-api
- collection_type: postman
  name: Windmill admin workspace_integration API
  slug: postman-windmill-workspace-integration-api
- collection_type: open
  name: Windmill admin API
  slug: open-windmill-admin-api
- collection_type: open
  name: Windmill admin agent_workers API
  slug: open-windmill-agent-workers-api
- collection_type: open
  name: Windmill API
  slug: open-windmill-api
- collection_type: open
  name: Windmill admin app API
  slug: open-windmill-app-api
- collection_type: open
  name: Windmill admin asset API
  slug: open-windmill-asset-api
- collection_type: open
  name: Windmill admin audit API
  slug: open-windmill-audit-api
- collection_type: open
  name: Windmill admin azure_trigger API
  slug: open-windmill-azure-trigger-api
- collection_type: open
  name: Windmill admin capture API
  slug: open-windmill-capture-api
- collection_type: open
  name: Windmill admin concurrencyGroups API
  slug: open-windmill-concurrencygroups-api
- collection_type: open
  name: Windmill admin config API
  slug: open-windmill-config-api
- collection_type: open
  name: Windmill admin documentation API
  slug: open-windmill-documentation-api
- collection_type: open
  name: Windmill admin draft API
  slug: open-windmill-draft-api
- collection_type: open
  name: Windmill admin email_trigger API
  slug: open-windmill-email-trigger-api
- collection_type: open
  name: Windmill admin favorite API
  slug: open-windmill-favorite-api
- collection_type: open
  name: Windmill admin flow API
  slug: open-windmill-flow-api
- collection_type: open
  name: Windmill admin flow_conversations API
  slug: open-windmill-flow-conversations-api
- collection_type: open
  name: Windmill admin folder API
  slug: open-windmill-folder-api
- collection_type: open
  name: Windmill admin gcp_trigger API
  slug: open-windmill-gcp-trigger-api
- collection_type: open
  name: Windmill admin Git Sync API
  slug: open-windmill-git-sync-api
- collection_type: open
  name: Windmill admin granular_acl API
  slug: open-windmill-granular-acl-api
- collection_type: open
  name: Windmill admin group API
  slug: open-windmill-group-api
- collection_type: open
  name: Windmill admin health API
  slug: open-windmill-health-api
- collection_type: open
  name: Windmill admin helpers API
  slug: open-windmill-helpers-api
- collection_type: open
  name: Windmill admin http_trigger API
  slug: open-windmill-http-trigger-api
- collection_type: open
  name: Windmill admin indexSearch API
  slug: open-windmill-indexsearch-api
- collection_type: open
  name: Windmill admin input API
  slug: open-windmill-input-api
- collection_type: open
  name: Windmill admin integration API
  slug: open-windmill-integration-api
- collection_type: open
  name: Windmill admin job API
  slug: open-windmill-job-api
- collection_type: open
  name: Windmill admin kafka_trigger API
  slug: open-windmill-kafka-trigger-api
- collection_type: open
  name: Windmill admin mcp API
  slug: open-windmill-mcp-api
- collection_type: open
  name: Windmill admin mcp_oauth API
  slug: open-windmill-mcp-oauth-api
- collection_type: open
  name: Windmill admin metrics API
  slug: open-windmill-metrics-api
- collection_type: open
  name: Windmill admin mqtt_trigger API
  slug: open-windmill-mqtt-trigger-api
- collection_type: open
  name: Windmill admin native_trigger API
  slug: open-windmill-native-trigger-api
- collection_type: open
  name: Windmill admin nats_trigger API
  slug: open-windmill-nats-trigger-api
- collection_type: open
  name: Windmill admin npm_proxy API
  slug: open-windmill-npm-proxy-api
- collection_type: open
  name: Windmill admin oauth API
  slug: open-windmill-oauth-api
- collection_type: open
  name: Windmill admin oidc API
  slug: open-windmill-oidc-api
- collection_type: open
  name: Windmill admin openapi API
  slug: open-windmill-openapi-api
- collection_type: open
  name: Windmill admin path_autocomplete API
  slug: open-windmill-path-autocomplete-api
- collection_type: open
  name: Windmill admin postgres_trigger API
  slug: open-windmill-postgres-trigger-api
- collection_type: open
  name: Windmill admin raw_app API
  slug: open-windmill-raw-app-api
- collection_type: open
  name: Windmill admin resource API
  slug: open-windmill-resource-api
- collection_type: open
  name: Windmill admin schedule API
  slug: open-windmill-schedule-api
- collection_type: open
  name: Windmill admin script API
  slug: open-windmill-script-api
- collection_type: open
  name: Windmill admin service_logs API
  slug: open-windmill-service-logs-api
- collection_type: open
  name: Windmill admin setting API
  slug: open-windmill-setting-api
- collection_type: open
  name: Windmill admin settings API
  slug: open-windmill-settings-api
- collection_type: open
  name: Windmill admin sqs_trigger API
  slug: open-windmill-sqs-trigger-api
- collection_type: open
  name: Windmill admin teams API
  slug: open-windmill-teams-api
- collection_type: open
  name: Windmill admin token API
  slug: open-windmill-token-api
- collection_type: open
  name: Windmill admin trigger API
  slug: open-windmill-trigger-api
- collection_type: open
  name: Windmill admin user API
  slug: open-windmill-user-api
- collection_type: open
  name: Windmill admin variable API
  slug: open-windmill-variable-api
- collection_type: open
  name: Windmill admin volume API
  slug: open-windmill-volume-api
- collection_type: open
  name: Windmill admin websocket_trigger API
  slug: open-windmill-websocket-trigger-api
- collection_type: open
  name: Windmill admin worker API
  slug: open-windmill-worker-api
- collection_type: open
  name: Windmill admin workspace API
  slug: open-windmill-workspace-api
- collection_type: open
  name: Windmill admin workspace_dependencies API
  slug: open-windmill-workspace-dependencies-api
- collection_type: open
  name: Windmill admin workspace_integration API
  slug: open-windmill-workspace-integration-api
common:
- group: design
  href: https://artifacts.apis.io/windmill/rules/windmill-rules.yml
  title: ''
  type: Spectral
  url: rules/windmill-rules.yml
- group: design
  href: https://artifacts.apis.io/windmill/rules/windmill-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/windmill-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/windmill/rules/windmill-api-rules.yml
  title: ''
  type: Spectral
  url: rules/windmill-api-rules.yml
- group: design
  href: https://artifacts.apis.io/windmill/json-ld/windmill-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/windmill-context.jsonld
- group: design
  href: https://artifacts.apis.io/windmill/vocabulary/windmill-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/windmill-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/windmill/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/windmill/data-model/windmill-data-model.yml
  title: ''
  type: DataModel
  url: data-model/windmill-data-model.yml
- group: design
  href: https://artifacts.apis.io/windmill/errors/windmill-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/windmill-problem-types.yml
- group: design
  href: https://artifacts.apis.io/windmill/conformance/windmill-conformance.yml
  title: ''
  type: Conformance
  url: conformance/windmill-conformance.yml
- group: other
  href: https://artifacts.apis.io/windmill/overlays/windmill-admin-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/windmill-admin-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/windmill/llms/windmill-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/windmill-llms.txt
- group: other
  href: https://artifacts.apis.io/windmill/hosts/windmill-hosts.yml
  title: ''
  type: Hosts
  url: hosts/windmill-hosts.yml
- group: build
  href: https://artifacts.apis.io/windmill/integrations/windmill-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/windmill-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/windmill/vendors/windmill-vendors.yml
  title: ''
  type: Vendors
  url: vendors/windmill-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.windmill.dev/blog/tags/support
- group: auth
  title: ''
  type: Security
  url: https://www.windmill.dev/blog/tags/security
- group: commercial
  href: https://artifacts.apis.io/windmill/finops/windmill-finops.yml
  title: ''
  type: FinOps
  url: finops/windmill-finops.yml
- group: operate
  href: https://artifacts.apis.io/windmill/rate-limits/windmill-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/windmill-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/windmill/plans/windmill-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/windmill-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.windmill.dev/
- group: other
  href: https://artifacts.apis.io/windmill/capabilities/windmill-capability-edges.yml
  title: Windmill Business Capability Map
  type: CapabilityMap
  url: capabilities/windmill-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/windmill-labs/windmill/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/windmill-labs/windmill/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/windmill-labs/windmill/blob/main/CONTRIBUTING.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/windmill/overview
- group: agent
  href: https://artifacts.apis.io/windmill/agentic-access/windmill-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/windmill-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/windmill/security/windmill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/windmill-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/windmill/authentication/windmill-authentication.yml
  title: ''
  type: Authentication
  url: authentication/windmill-authentication.yml
- group: design
  href: https://artifacts.apis.io/windmill/arazzo/windmill-bootstrap-workspace-workflow.yml
  title: Windmill Bootstrap a Workspace
  type: Arazzo
  url: arazzo/windmill-bootstrap-workspace-workflow.yml
- group: design
  href: https://artifacts.apis.io/windmill/arazzo/windmill-create-and-run-script-workflow.yml
  title: Windmill Create and Run a Script
  type: Arazzo
  url: arazzo/windmill-create-and-run-script-workflow.yml
- group: design
  href: https://artifacts.apis.io/windmill/arazzo/windmill-provision-resource-and-run-script-workflow.yml
  title: Windmill Provision a Resource and Run a Consuming Script
  type: Arazzo
  url: arazzo/windmill-provision-resource-and-run-script-workflow.yml
- group: design
  href: https://artifacts.apis.io/windmill/arazzo/windmill-provision-variable-and-run-script-workflow.yml
  title: Windmill Provision a Variable and Run a Consuming Script
  type: Arazzo
  url: arazzo/windmill-provision-variable-and-run-script-workflow.yml
- group: design
  href: https://artifacts.apis.io/windmill/arazzo/windmill-run-flow-and-await-result-workflow.yml
  title: Windmill Run a Flow and Await its Result
  type: Arazzo
  url: arazzo/windmill-run-flow-and-await-result-workflow.yml
- group: design
  href: https://artifacts.apis.io/windmill/arazzo/windmill-run-script-and-await-result-workflow.yml
  title: Windmill Run a Script and Await its Result
  type: Arazzo
  url: arazzo/windmill-run-script-and-await-result-workflow.yml
- group: design
  href: https://artifacts.apis.io/windmill/arazzo/windmill-run-script-and-cleanup-job-workflow.yml
  title: Windmill Run a Script and Clean up its Job
  type: Arazzo
  url: arazzo/windmill-run-script-and-cleanup-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/windmill/arazzo/windmill-run-script-with-timeout-cancel-workflow.yml
  title: Windmill Run a Script with a Cancel Guard
  type: Arazzo
  url: arazzo/windmill-run-script-with-timeout-cancel-workflow.yml
- group: design
  href: https://artifacts.apis.io/windmill/arazzo/windmill-schedule-flow-workflow.yml
  title: Windmill Schedule a Flow
  type: Arazzo
  url: arazzo/windmill-schedule-flow-workflow.yml
- group: design
  href: https://artifacts.apis.io/windmill/arazzo/windmill-schedule-script-workflow.yml
  title: Windmill Schedule a Script
  type: Arazzo
  url: arazzo/windmill-schedule-script-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/windmill-dev
- group: start
  title: ''
  type: Portal
  url: https://www.windmill.dev
- group: docs
  title: ''
  type: Documentation
  url: https://www.windmill.dev/docs/intro
- group: start
  title: ''
  type: GettingStarted
  url: https://www.windmill.dev/docs/getting_started/how_to_use_windmill
- group: commercial
  title: ''
  type: Pricing
  url: https://www.windmill.dev/pricing
- group: commercial
  title: ''
  type: Plans
  url: https://www.windmill.dev/docs/misc/plans_details
- group: company
  title: ''
  type: Blog
  url: https://www.windmill.dev/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.windmill.dev/changelog
- group: operate
  title: ''
  type: RoadMap
  url: https://www.windmill.dev/roadmap
- group: start
  title: ''
  type: Login
  url: https://app.windmill.dev/user/login
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/windmill-labs
- group: build
  title: ''
  type: GitHubRepo
  url: https://github.com/windmill-labs/windmill
- group: build
  title: ''
  type: IntegrationHub
  url: https://hub.windmill.dev
- group: operate
  title: ''
  type: StatusPage
  url: https://windmill.betteruptime.com/
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/V7PM2YHsPB
- group: operate
  title: ''
  type: CommunityForum
  url: https://questions.windmill.dev/
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/windmill-labs/windmill/main/backend/windmill-api/openapi.yaml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.windmill.dev/terms_of_service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.windmill.dev/privacy_policy
- group: commercial
  title: ''
  type: LicenseTerms
  url: https://www.windmill.dev/terms
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.windmill.dev
- group: company
  title: ''
  type: Careers
  url: https://www.windmill.dev/careers
- group: company
  title: ''
  type: Partners
  url: https://www.windmill.dev/partners
- group: other
  title: ''
  type: CaseStudies
  url: https://www.windmill.dev/case-studies
- group: other
  title: ''
  type: Brand
  url: https://www.windmill.dev/brand
- group: build
  title: ''
  type: Integrations
  url: https://www.windmill.dev/integrations
- group: commercial
  href: https://artifacts.apis.io/windmill/terms/windmill-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/windmill-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/windmill/privacy/windmill-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/windmill-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/windmill/compliance/windmill-compliance.yml
  title: ''
  type: Attestations
  url: compliance/windmill-compliance.yml
- group: other
  href: https://artifacts.apis.io/windmill/eligibility/windmill-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/windmill-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/windmill/ai-preferences/windmill-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/windmill-ai-preferences.yml
created: '2026-03-03'
description: Windmill is an open-source, code‑first platform that lets developers build scripts, workflows, applications, AI agents and data pipelines directly in code or with AI assistance. It provides a self‑hostable orchestration engine with a rich UI, supporting many languages (TypeScript, Python, Go, PHP, Bash, C#, SQL, Rust) and integrates with databases, APIs, and cloud services. Windmill aims to replace complex internal‑tool stacks like Retool, Airflow, and Temporal, offering a unified solution for building internal tools, automations, and AI‑driven applications.
examples:
- key_count: 6
  name: Windmill Create Script Example
  slug: windmill-create-script-example
- key_count: 6
  name: Windmill Get Workspace Example
  slug: windmill-get-workspace-example
- key_count: 6
  name: Windmill List Completed Jobs Example
  slug: windmill-list-completed-jobs-example
- key_count: 6
  name: Windmill Run Script Example
  slug: windmill-run-script-example
finops:
- has_sources: true
  method: derived
  name: Windmill Finops
  primary_unit: developer
  service_category: ''
  slug: windmill-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/windmill.png
json_schemas:
- name: AISessionBackupPush
  property_count: 12
  slug: windmill-aisession-backup-push
- name: AISessionBackup
  property_count: 8
  slug: windmill-aisession-backup
- name: AITokenUsageBucket
  property_count: 11
  slug: windmill-aitoken-usage-bucket
- name: AITokenUsageEvent
  property_count: 9
  slug: windmill-aitoken-usage-event
- name: AmqpTrigger
  property_count: 22
  slug: windmill-amqp-trigger
- name: AppHistory
  property_count: 2
  slug: windmill-app-history
- name: AppWithLastVersion
  property_count: 15
  slug: windmill-app-with-last-version
- name: AppWithLastVersionWDraft
  property_count: 17
  slug: windmill-app-with-last-version-wdraft
- name: AssetGraph
  property_count: 9
  slug: windmill-asset-graph
- name: AssetKind
  property_count: 0
  slug: windmill-asset-kind
- name: AssetUsageAccessType
  property_count: 0
  slug: windmill-asset-usage-access-type
- name: AssetUsageKind
  property_count: 0
  slug: windmill-asset-usage-kind
- name: AuditLog
  property_count: 9
  slug: windmill-audit-log
- name: AutoscalingEvent
  property_count: 6
  slug: windmill-autoscaling-event
- name: AwsSecretsManagerSettings
  property_count: 5
  slug: windmill-aws-secrets-manager-settings
- name: AzureArmResource
  property_count: 4
  slug: windmill-azure-arm-resource
- name: AzureDeleteSubscription
  property_count: 4
  slug: windmill-azure-delete-subscription
- name: AzureKeyVaultSettings
  property_count: 5
  slug: windmill-azure-key-vault-settings
- name: AzureListSubscriptions
  property_count: 2
  slug: windmill-azure-list-subscriptions
- name: AzureTriggerData
  property_count: 17
  slug: windmill-azure-trigger-data
- name: AzureTrigger
  property_count: 22
  slug: windmill-azure-trigger
- name: CaptureConfig
  property_count: 4
  slug: windmill-capture-config
- name: Capture
  property_count: 5
  slug: windmill-capture
- name: CaptureTriggerKind
  property_count: 0
  slug: windmill-capture-trigger-kind
- name: CiTestResult
  property_count: 4
  slug: windmill-ci-test-result
- name: CompletedJob
  property_count: 38
  slug: windmill-completed-job
- name: CompletedJob
  property_count: 38
  slug: windmill-completedjob
- name: ConcurrencyGroup
  property_count: 2
  slug: windmill-concurrency-group
- name: Config
  property_count: 2
  slug: windmill-config
- name: Configs
  property_count: 1
  slug: windmill-configs
- name: ContextualVariable
  property_count: 4
  slug: windmill-contextual-variable
- name: CreateInput
  property_count: 2
  slug: windmill-create-input
- name: CreateResource
  property_count: 5
  slug: windmill-create-resource
- name: CreateTriggerResponse
  property_count: 1
  slug: windmill-create-trigger-response
- name: CreateVariable
  property_count: 8
  slug: windmill-create-variable
- name: CreateVariable
  property_count: 8
  slug: windmill-createvariable
- name: CriticalAlert
  property_count: 6
  slug: windmill-critical-alert
- name: DataMetric
  property_count: 6
  slug: windmill-data-metric
- name: DatatableAclInfo
  property_count: 8
  slug: windmill-datatable-acl-info
- name: DatatableMigrationWithStatus
  property_count: 8
  slug: windmill-datatable-migration-with-status
- name: DatatablePermissions
  property_count: 10
  slug: windmill-datatable-permissions
- name: DbtWarehouseConnection
  property_count: 3
  slug: windmill-dbt-warehouse-connection
- name: DeleteGcpSubscription
  property_count: 1
  slug: windmill-delete-gcp-subscription
- name: DetailedHealthResponse
  property_count: 4
  slug: windmill-detailed-health-response
- name: DraftItemRef
  property_count: 2
  slug: windmill-draft-item-ref
- name: DynamicInputData
  property_count: 3
  slug: windmill-dynamic-input-data
- name: EditAmqpTrigger
  property_count: 14
  slug: windmill-edit-amqp-trigger
- name: EditEmailTrigger
  property_count: 11
  slug: windmill-edit-email-trigger
- name: EditHttpTrigger
  property_count: 23
  slug: windmill-edit-http-trigger
- name: EditKafkaTrigger
  property_count: 16
  slug: windmill-edit-kafka-trigger
- name: EditMqttTrigger
  property_count: 16
  slug: windmill-edit-mqtt-trigger
- name: EditNatsTrigger
  property_count: 14
  slug: windmill-edit-nats-trigger
- name: EditPostgresTrigger
  property_count: 14
  slug: windmill-edit-postgres-trigger
- name: EditResource
  property_count: 5
  slug: windmill-edit-resource
- name: EditResourceType
  property_count: 3
  slug: windmill-edit-resource-type
- name: EditSchedule
  property_count: 24
  slug: windmill-edit-schedule
- name: EditSqsTrigger
  property_count: 14
  slug: windmill-edit-sqs-trigger
- name: EditVariable
  property_count: 5
  slug: windmill-edit-variable
- name: EditWebsocketTrigger
  property_count: 17
  slug: windmill-edit-websocket-trigger
- name: EditWorkspaceUser
  property_count: 3
  slug: windmill-edit-workspace-user
- name: EmailTrigger
  property_count: 15
  slug: windmill-email-trigger
- name: EndpointTool
  property_count: 8
  slug: windmill-endpoint-tool
- name: EvalDataset
  property_count: 7
  slug: windmill-eval-dataset
- name: EvalExperiment
  property_count: 10
  slug: windmill-eval-experiment
- name: EvalSubject
  property_count: 5
  slug: windmill-eval-subject
- name: ExperimentRow
  property_count: 9
  slug: windmill-experiment-row
- name: ExportableCompletedJob
  property_count: 45
  slug: windmill-exportable-completed-job
- name: ExportableQueuedJob
  property_count: 42
  slug: windmill-exportable-queued-job
- name: ExportedInstanceGroup
  property_count: 7
  slug: windmill-exported-instance-group
- name: ExtendedJobs
  property_count: 3
  slug: windmill-extended-jobs
- name: ExternalJwtToken
  property_count: 9
  slug: windmill-external-jwt-token
- name: FlowConversationMessage
  property_count: 9
  slug: windmill-flow-conversation-message
- name: FlowConversation
  property_count: 7
  slug: windmill-flow-conversation
- name: Flow
  property_count: 2
  slug: windmill-flow
- name: FlowVersion
  property_count: 3
  slug: windmill-flow-version
- name: FolderDefaultPermissionedAs
  property_count: 0
  slug: windmill-folder-default-permissioned-as
- name: Folder
  property_count: 7
  slug: windmill-folder
- name: GcpTriggerData
  property_count: 19
  slug: windmill-gcp-trigger-data
- name: GcpTrigger
  property_count: 22
  slug: windmill-gcp-trigger
- name: GenerateOpenapiSpec
  property_count: 5
  slug: windmill-generate-openapi-spec
- name: GetAllTopicSubscription
  property_count: 1
  slug: windmill-get-all-topic-subscription
- name: GithubInstallations
  property_count: 0
  slug: windmill-github-installations
- name: GithubRepoEntry
  property_count: 4
  slug: windmill-github-repo-entry
- name: GlobalUserInfo
  property_count: 12
  slug: windmill-global-user-info
- name: Group
  property_count: 4
  slug: windmill-group
- name: GuestUsage
  property_count: 7
  slug: windmill-guest-usage
- name: HealthStatusResponse
  property_count: 4
  slug: windmill-health-status-response
- name: Input
  property_count: 6
  slug: windmill-input
- name: InstanceConfig
  property_count: 2
  slug: windmill-instance-config
- name: InstanceGroup
  property_count: 4
  slug: windmill-instance-group
- name: InstanceGroupWithWorkspaces
  property_count: 5
  slug: windmill-instance-group-with-workspaces
- name: Job
  property_count: 0
  slug: windmill-job
- name: JobSearchHit
  property_count: 1
  slug: windmill-job-search-hit
- name: KafkaTrigger
  property_count: 23
  slug: windmill-kafka-trigger
- name: ListableApp
  property_count: 11
  slug: windmill-listable-app
- name: ListableRawApp
  property_count: 8
  slug: windmill-listable-raw-app
- name: ListableResource
  property_count: 15
  slug: windmill-listable-resource
- name: ListableVariable
  property_count: 14
  slug: windmill-listable-variable
- name: LogSearchHit
  property_count: 1
  slug: windmill-log-search-hit
- name: McpWorkspaceAccess
  property_count: 6
  slug: windmill-mcp-workspace-access
- name: MetricMetadata
  property_count: 2
  slug: windmill-metric-metadata
- name: MqttTrigger
  property_count: 22
  slug: windmill-mqtt-trigger
- name: NativeServiceName
  property_count: 0
  slug: windmill-native-service-name
- name: NativeTriggerConnection
  property_count: 5
  slug: windmill-native-trigger-connection
- name: NativeTriggerData
  property_count: 4
  slug: windmill-native-trigger-data
- name: NativeTrigger
  property_count: 8
  slug: windmill-native-trigger
- name: NativeTriggerWithExternal
  property_count: 9
  slug: windmill-native-trigger-with-external
- name: NatsTrigger
  property_count: 21
  slug: windmill-nats-trigger
- name: NewAmqpTrigger
  property_count: 14
  slug: windmill-new-amqp-trigger
- name: NewEmailTrigger
  property_count: 12
  slug: windmill-new-email-trigger
- name: NewHttpTrigger
  property_count: 23
  slug: windmill-new-http-trigger
- name: NewKafkaTrigger
  property_count: 17
  slug: windmill-new-kafka-trigger
- name: NewMqttTrigger
  property_count: 16
  slug: windmill-new-mqtt-trigger
- name: NewNatsTrigger
  property_count: 15
  slug: windmill-new-nats-trigger
- name: NewPostgresTrigger
  property_count: 14
  slug: windmill-new-postgres-trigger
- name: NewSchedule
  property_count: 28
  slug: windmill-new-schedule
- name: NewScript
  property_count: 39
  slug: windmill-new-script
- name: NewWebsocketTrigger
  property_count: 18
  slug: windmill-new-websocket-trigger
- name: NewWorkspaceDependencies
  property_count: 5
  slug: windmill-new-workspace-dependencies
- name: NextCloudEventType
  property_count: 5
  slug: windmill-next-cloud-event-type
- name: OffboardPreview
  property_count: 6
  slug: windmill-offboard-preview
- name: OffboardRequest
  property_count: 3
  slug: windmill-offboard-request
- name: OffboardResponse
  property_count: 2
  slug: windmill-offboard-response
- name: OpenFlowWPath
  property_count: 10
  slug: windmill-open-flow-wpath
- name: OperatorSettings
  property_count: 10
  slug: windmill-operator-settings
- name: PolarsClientKwargs
  property_count: 1
  slug: windmill-polars-client-kwargs
- name: Policy
  property_count: 7
  slug: windmill-policy
- name: PostgresTrigger
  property_count: 19
  slug: windmill-postgres-trigger
- name: Preview
  property_count: 11
  slug: windmill-preview
- name: PrincipalAccess
  property_count: 5
  slug: windmill-principal-access
- name: PublicationData
  property_count: 2
  slug: windmill-publication-data
- name: PublishScriptBody
  property_count: 11
  slug: windmill-publish-script-body
- name: QueuedJob
  property_count: 35
  slug: windmill-queued-job
- name: QueuedJob
  property_count: 35
  slug: windmill-queuedjob
- name: RedirectUri
  property_count: 1
  slug: windmill-redirect-uri
- name: Resource
  property_count: 10
  slug: windmill-resource
- name: ResourceType
  property_count: 8
  slug: windmill-resource-type
- name: RunnableStats
  property_count: 9
  slug: windmill-runnable-stats
- name: S3Object
  property_count: 4
  slug: windmill-s3-object
- name: S3Resource
  property_count: 7
  slug: windmill-s3-resource
- name: ScalarMetric
  property_count: 2
  slug: windmill-scalar-metric
- name: Schedule
  property_count: 32
  slug: windmill-schedule
- name: ScheduleWJobs
  property_count: 33
  slug: windmill-schedule-wjobs
- name: ScopeDomain
  property_count: 3
  slug: windmill-scope-domain
- name: ScorerMean
  property_count: 8
  slug: windmill-scorer-mean
- name: Scorer
  property_count: 5
  slug: windmill-scorer
- name: ScriptArgs
  property_count: 0
  slug: windmill-script-args
- name: ScriptLang
  property_count: 0
  slug: windmill-script-lang
- name: Script
  property_count: 45
  slug: windmill-script
- name: SecretMigrationReport
  property_count: 4
  slug: windmill-secret-migration-report
- name: SharedAiArtifactInfo
  property_count: 7
  slug: windmill-shared-ai-artifact-info
- name: SharedAiSessionInfo
  property_count: 6
  slug: windmill-shared-ai-session-info
- name: SlackAgentChannel
  property_count: 4
  slug: windmill-slack-agent-channel
- name: TemplateScript
  property_count: 3
  slug: windmill-template-script
- name: TestAzureConnection
  property_count: 1
  slug: windmill-test-azure-connection
- name: TimeseriesMetric
  property_count: 2
  slug: windmill-timeseries-metric
- name: TokenAdminReliance
  property_count: 8
  slug: windmill-token-admin-reliance
- name: TokenForReview
  property_count: 10
  slug: windmill-token-for-review
- name: TokenIntrospection
  property_count: 17
  slug: windmill-token-introspection
- name: TokenResponse_2
  property_count: 8
  slug: windmill-token-response-2
- name: TokenResponse
  property_count: 5
  slug: windmill-token-response
- name: TrashItem
  property_count: 7
  slug: windmill-trash-item
- name: TrashItemWithData
  property_count: 8
  slug: windmill-trash-item-with-data
- name: TriggerHistoryEntry
  property_count: 8
  slug: windmill-trigger-history-entry
- name: TriggerMode
  property_count: 0
  slug: windmill-trigger-mode
- name: TriggersCount
  property_count: 17
  slug: windmill-triggers-count
- name: TruncatedToken
  property_count: 8
  slug: windmill-truncated-token
- name: UpdateInput
  property_count: 3
  slug: windmill-update-input
- name: UserDraftItemKind
  property_count: 0
  slug: windmill-user-draft-item-kind
- name: UserDraftOverlay
  property_count: 6
  slug: windmill-user-draft-overlay
- name: User
  property_count: 13
  slug: windmill-user
- name: VaultSettings
  property_count: 6
  slug: windmill-vault-settings
- name: Volume
  property_count: 8
  slug: windmill-volume
- name: WebsocketTrigger
  property_count: 24
  slug: windmill-websocket-trigger
- name: WindmillFileMetadata
  property_count: 5
  slug: windmill-windmill-file-metadata
- name: WindmillFilePreview
  property_count: 3
  slug: windmill-windmill-file-preview
- name: WindmillLargeFile
  property_count: 1
  slug: windmill-windmill-large-file
- name: WorkerPing
  property_count: 21
  slug: windmill-worker-ping
- name: WorkspaceDependencies
  property_count: 8
  slug: windmill-workspace-dependencies
- name: WorkspaceIntegrations
  property_count: 3
  slug: windmill-workspace-integrations
- name: WorkspaceOAuthConfig
  property_count: 4
  slug: windmill-workspace-oauth-config
- name: WorkspaceRoles
  property_count: 7
  slug: windmill-workspace-roles
- name: Workspace
  property_count: 6
  slug: windmill-workspace
json_structures:
- name: Windmill Flow Structure
  property_count: 0
  slug: windmill-flow-structure
- name: Windmill Job Structure
  property_count: 0
  slug: windmill-job-structure
- name: Windmill Resource Structure
  property_count: 0
  slug: windmill-resource-structure
- name: Windmill Schedule Structure
  property_count: 0
  slug: windmill-schedule-structure
- name: Windmill Script Structure
  property_count: 0
  slug: windmill-script-structure
- name: Windmill User Structure
  property_count: 0
  slug: windmill-user-structure
- name: Windmill Workspace Structure
  property_count: 0
  slug: windmill-workspace-structure
jsonld:
- class_count: 17
  name: Windmill Context
  property_count: 16
  slug: windmill-context
layout: provider
modified: '2026-05-19'
name: Windmill
nav: Providers
network: true
overview: 'Windmill publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 67 APIs, including Admin API, Agent Workers API, App API, and 64 more. Tagged areas include Automation, Internal Tools, Open Source, Pro-Code-API-Composition, and Scripts.


  The Windmill catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Windmill''s developer surface includes support, authentication, developer portal, documentation, getting-started guide, pricing, engineering blog, and 62 more developer resources.'
plans:
- name: Windmill Plans Pricing
  plan_count: 8
  slug: windmill-plans-pricing
- name: Windmill Price Estimates
  plan_count: 0
  slug: windmill-price-estimates
random_paper: 24
rate_limits:
- limit_count: 0
  name: Windmill Rate Limits
  slug: windmill-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Windmill — api rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 5
  slug: windmill-api-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Windmill — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: windmill-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Windmill API Rules
  rule_count: 60
  severity_counts:
    error: 39
    hint: 0
    info: 5
    warn: 16
  slug: windmill-rules
score:
  band: exemplar
  composite: 66.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 59.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.86
  coverage:
    artifact_dirs: 48
    catalog_earned: 79.5
    catalog_earned_first_party: 12.0
    catalog_gap: 35.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 63.4
    developer_ergonomics: 61.0
    discoverability: 78.6
    operational_transparency: 38.1
  previous_composite: 66.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 43.3
      total: 67
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/windmill/windmill-2026-06-20T201510.png
security:
- kind: authentication
  name: Windmill Authentication
  slug: windmill-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Windmill Domain Security
  slug: windmill-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: windmill-create-and-fetch-resource
  slug: windmill-create-and-fetch-resource
  url: https://artifacts.apis.io/windmill/skills/windmill-create-and-fetch-resource.md
- name: windmill-create-and-retrieve-flow
  slug: windmill-create-and-retrieve-flow
  url: https://artifacts.apis.io/windmill/skills/windmill-create-and-retrieve-flow.md
- name: windmill-get-app-embed-token
  slug: windmill-get-app-embed-token
  url: https://artifacts.apis.io/windmill/skills/windmill-get-app-embed-token.md
slug: windmill
tags:
- Automation
- Internal Tools
- Open Source
- Pro-Code-API-Composition
- Scripts
- Webhook
- Workflow Engine
- Workflows
website: https://www.windmill.dev/
---
