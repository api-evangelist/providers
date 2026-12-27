---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 131
  human_in_the_loop: 5
  name: Chef Software Agentic Access
  operation_count: 256
  slug: chef-software-agentic-access
  summary_line: 256 operations · 131 acting · 5 human-in-the-loop
api_count: 26
apis:
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The Authorization API from Chef Software — 2 operation(s) for authorization.
  name: Chef Software Authorization API
  phrasing_intents:
  - id: Authorization_IntrospectAll
    intent: Check which paths a token can access
    question: Which API paths can my current access token reach?
  - id: Authorization_Introspect
    intent: Check access for a specific path
    question: Can my token read a particular path like /chef/organizations?
  - id: Authorization_IntrospectSome
    intent: Check authorization for a list of paths
    question: Can I introspect a subset of paths in one request?
  phrasing_ops: 3
  slug: chef-software-authorization-api
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The Cds API from Chef Software — 4 operation(s) for cds.
  name: Chef Software Cds API
  phrasing_intents:
  - id: Cds_SubmitCredentials
    intent: Submit credentials for content authorization
    question: How do I authorize a client to access content from Chef Automate?
  - id: Cds_IsContentEnabled
    intent: Check whether content is enabled
    question: Is content access enabled for my Automate instance?
  - id: Cds_InstallContentItem
    intent: Install a content item
    question: How do I install a cookbook or other content item from the content delivery service?
  - id: Cds_ListContentItems
    intent: List content items
    question: Which content items are available in the content delivery service?
  phrasing_ops: 4
  slug: chef-software-cds-api
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The ChefIngester API from Chef Software — 6 operation(s) for chefingester.
  name: Chef Software ChefIngester API
  phrasing_intents:
  - id: ChefIngester_ProcessChefAction
    intent: Ingest a Chef action message
    question: How does a Chef action get processed into the Chef ingester?
  - id: ChefIngester_ProcessLivenessPing
    intent: Ingest a Chef liveness ping
    question: How do I send a liveness ping for a Chef node?
  - id: ChefIngester_ProcessMultipleNodeDeletes
    intent: Delete several Chef nodes at once
    question: How do I delete many Chef nodes in one request?
  - id: ChefIngester_ProcessNodeDelete
    intent: Delete a Chef node
    question: How do I delete a single Chef node?
  - id: ChefIngester_ProcessChefRun
    intent: Ingest a Chef run event
    question: How do I send a Chef run start or converge event?
  - id: ChefIngester_GetVersion
    intent: Get the Chef ingester version
    question: Which version of the Chef ingester is running?
  phrasing_ops: 6
  slug: chef-software-chefingester-api
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The DatafeedService API from Chef Software — 6 operation(s) for datafeedservice.
  name: Chef Software DatafeedService API
  phrasing_intents:
  - id: DatafeedService_GlobalDataFeedConfig
    intent: Get the global data feed config
    question: What global data feed settings are configured for my data feeds?
  - id: DatafeedService_AddDestination
    intent: Add a data feed destination
    question: How do I send data feed events to a new URL?
  - id: DatafeedService_EnableDestination
    intent: Enable a data feed destination
    question: How do I turn on an existing data feed destination?
  - id: DatafeedService_GetDestination
    intent: Get a data feed destination
    question: What URL and settings does a particular data feed destination have?
  - id: DatafeedService_DeleteDestination
    intent: Delete a data feed destination
    question: How do I stop sending data feed events to a URL?
  - id: DatafeedService_UpdateDestination
    intent: Update a data feed destination
    question: How do I change the URL of an existing data feed destination?
  - id: DatafeedService_ListDestinations
    intent: List data feed destinations
    question: Which destinations are configured for data feed events?
  - id: DatafeedService_TestDestination
    intent: Test a data feed destination
    question: How do I check that a data feed destination URL accepts events?
  phrasing_ops: 8
  slug: chef-software-datafeedservice-api
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The DataLifecycle API from Chef Software — 15 operation(s) for datalifecycle.
  name: Chef Software DataLifecycle API
  phrasing_intents:
  - id: DataLifecycle_SetComplianceConfig
    intent: Configure the compliance data lifecycle
    question: How do I set up the compliance data lifecycle jobs?
  - id: DataLifecycle_RunCompliance
    intent: Run the compliance data lifecycle jobs
    question: How do I trigger the compliance data lifecycle jobs now?
  - id: DataLifecycle_GetComplianceStatus
    intent: Check the compliance data lifecycle status
    question: Is the compliance data lifecycle running?
  - id: DataLifecycle_SetConfig
    intent: Configure all data lifecycle jobs
    question: How do I set up the infra, compliance, event feed and services data lifecycle jobs in one call?
  - id: DataLifecycle_SetEventFeedConfig
    intent: Configure the event feed data lifecycle
    question: How do I set up the event feed data lifecycle jobs?
  - id: DataLifecycle_RunEventFeed
    intent: Run the event feed data lifecycle jobs
    question: How do I trigger the event feed data lifecycle jobs now?
  - id: DataLifecycle_GetEventFeedStatus
    intent: Check the event feed data lifecycle status
    question: Is the event feed data lifecycle running?
  - id: DataLifecycle_SetInfraConfig
    intent: Configure the infra data lifecycle
    question: How do I set up the infra data lifecycle jobs?
  phrasing_ops: 15
  slug: chef-software-datalifecycle-api
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The InfraProxy API from Chef Software — 36 operation(s) for infraproxy.
  name: Chef Software InfraProxy API
  phrasing_intents:
  - id: InfraProxy_GetServers
    intent: List servers the infra proxy knows about
    question: Which Chef Infra Servers does the infra proxy proxy for?
  - id: InfraProxy_CreateServer
    intent: Add a Chef Infra Server to the infra proxy
    question: How do I add a Chef Infra Server so the infra proxy can proxy it?
  - id: InfraProxy_GetServerStatus
    intent: Check the status of an infra proxy server
    question: Is a particular infra proxy server up and reachable?
  - id: InfraProxy_GetServer
    intent: Get an infra proxy server
    question: What FQDN and IP does a specific infra proxy server have?
  - id: InfraProxy_UpdateServer
    intent: Update an infra proxy server
    question: How do I change the IP address of an infra proxy server?
  - id: InfraProxy_DeleteServer
    intent: Delete an infra proxy server
    question: How do I remove an infra proxy server?
  - id: InfraProxy_GetOrgs
    intent: List organizations on an infra proxy server
    question: Which Chef organizations exist on a given infra proxy server?
  - id: InfraProxy_CreateOrg
    intent: Create an organization on an infra proxy server
    question: How do I create a new Chef organization on an infra proxy server?
  phrasing_ops: 57
  slug: chef-software-infraproxy-api
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The JobsService API from Chef Software — 4 operation(s) for jobsservice.
  name: Chef Software JobsService API
  phrasing_intents:
  - id: JobsService_Create
    intent: Create a compliance scan job
    question: How do I run a Chef InSpec scan against a set of nodes?
  - id: JobsService_Read
    intent: Get a compliance scan job
    question: What nodes and profiles does a particular scan job target?
  - id: JobsService_Update
    intent: Update a compliance scan job
    question: Can I change the nodes or profiles a scan job runs against?
  - id: JobsService_Delete
    intent: Delete a compliance scan job
    question: How do I remove a compliance scan job I no longer need?
  - id: JobsService_Rerun
    intent: Rerun a compliance scan job
    question: Can I re-run an existing compliance scan without creating a new job?
  - id: JobsService_List
    intent: List compliance scan jobs
    question: Which compliance scan jobs are still running?
  phrasing_ops: 6
  slug: chef-software-jobsservice-api
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The NodeManagerService API from Chef Software — 9 operation(s) for nodemanagerservice.
  name: Chef Software NodeManagerService API
  phrasing_intents:
  - id: NodeManagerService_Create
    intent: Create a node manager
    question: How do I connect Chef to a cloud provider like AWS or Azure?
  - id: NodeManagerService_Read
    intent: View a node manager
    question: What credential and status does a node manager use?
  - id: NodeManagerService_Update
    intent: Update a node manager
    question: Can I change the credential on an existing node manager?
  - id: NodeManagerService_Delete
    intent: Delete a node manager
    question: What happens to nodes when I delete a node manager?
  - id: NodeManagerService_DeleteWithNodeStateStopped
    intent: Delete a node manager and stop its nodes
    question: Can I delete a node manager and set its nodes to stopped?
  - id: NodeManagerService_DeleteWithNodeStateTerminated
    intent: Delete a node manager and terminate its nodes
    question: Can I delete a node manager and terminate its nodes?
  - id: NodeManagerService_DeleteWithNodes
    intent: Delete a node manager and its nodes
    question: Can I delete a node manager along with all of its nodes?
  - id: NodeManagerService_SearchNodeFields
    intent: Search values for a node field
    question: What regions or tags exist across nodes managed by a node manager?
  phrasing_ops: 11
  slug: chef-software-nodemanagerservice-api
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The NodesService API from Chef Software — 7 operation(s) for nodesservice.
  name: Chef Software NodesService API
  phrasing_intents:
  - id: NodesService_Create
    intent: Add a node to the node manager
    question: How do I add a new server to Chef Automate so I can run compliance scans on it?
  - id: NodesService_BulkCreate
    intent: Create many nodes at once
    question: How do I register a whole list of new nodes in one call?
  - id: NodesService_BulkDelete
    intent: Delete nodes matching a filter
    question: How do I remove every node that hasn't reported in a while?
  - id: NodesService_BulkDeleteById
    intent: Delete nodes by ID
    question: How do I remove specific nodes when I know their IDs?
  - id: NodesService_Read
    intent: Get a node's details
    question: What is the current status and last scan of a particular node?
  - id: NodesService_Update
    intent: Replace a node's details
    question: How do I change the target configuration of an existing node?
  - id: NodesService_Delete
    intent: Delete a node
    question: How do I remove a single node from the node manager?
  - id: NodesService_Rerun
    intent: Rerun a node's reachability check
    question: How do I force a node to be re-checked for reachability?
  phrasing_ops: 9
  slug: chef-software-nodesservice-api
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The ProfilesService API from Chef Software — 5 operation(s) for profilesservice.
  name: Chef Software ProfilesService API
  phrasing_intents:
  - id: ProfilesService_ReadFromMarket
    intent: Show an available compliance profile
    question: How do I see the details of a compliance profile that is not installed yet?
  - id: ProfilesService_MetaSearch
    intent: Check which profile metadata is missing
    question: Which of these profile SHA256 IDs are missing metadata?
  - id: ProfilesService_Read
    intent: Show an installed compliance profile
    question: What are the details of a compliance profile I already installed?
  - id: ProfilesService_List
    intent: List available compliance profiles
    question: Which compliance profiles are available in Chef Automate?
  - id: ProfilesService_Delete
    intent: Delete an installed compliance profile
    question: How do I uninstall a compliance profile I installed?
  phrasing_ops: 5
  slug: chef-software-profilesservice-api
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The ReportManagerService API from Chef Software — 1 operation(s) for reportmanagerservice.
  name: Chef Software ReportManagerService API
  phrasing_intents:
  - id: ReportManagerService_ListDownloadReportRequests
    intent: List my download report requests
    question: Which download report requests have I placed?
  phrasing_ops: 1
  slug: chef-software-reportmanagerservice-api
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The rules API from Chef Software — 4 operation(s) for rules.
  name: Chef Software Rules API
  phrasing_intents:
  - id: Rules_ApplyRulesStatus
    intent: Check a project update's progress
    question: How far along is the current project update?
  - id: Rules_ApplyRulesStart
    intent: Start applying project rules
    question: How do I apply all pending rule changes to projects at once?
  - id: Rules_ApplyRulesCancel
    intent: Cancel a project update
    question: Can I stop a project update that is in progress?
  - id: Rules_ListRulesForProject
    intent: List a project's rules
    question: Which rules move ingested resources into a project?
  - id: Rules_CreateRule
    intent: Create a project rule
    question: How do I move ingested resources into a project automatically?
  - id: Rules_GetRule
    intent: Get a project rule
    question: What conditions does a specific project rule use?
  - id: Rules_UpdateRule
    intent: Update a project rule
    question: How do I change the conditions of an existing project rule?
  - id: Rules_DeleteRule
    intent: Delete a project rule
    question: How do I remove a rule that moves resources into a project?
  phrasing_ops: 8
  slug: chef-software-rules-api
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The SecretsService API from Chef Software — 3 operation(s) for secretsservice.
  name: Chef Software SecretsService API
  phrasing_intents:
  - id: SecretsService_Create
    intent: Create a credential secret
    question: How do I store an SSH password in the secrets service?
  - id: SecretsService_Read
    intent: Read a secret's metadata
    question: Can I look up a secret by its ID without seeing its password?
  - id: SecretsService_Delete
    intent: Delete a secret
    question: How do I remove a secret so nodes stop using it?
  - id: SecretsService_Update
    intent: Update a secret's data
    question: Can I rotate just the password of a secret without resending everything?
  - id: SecretsService_List
    intent: List and filter secrets
    question: Which secrets of a given type exist in the service?
  phrasing_ops: 5
  slug: chef-software-secretsservice-api
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The StatsService API from Chef Software — 6 operation(s) for statsservice.
  name: Chef Software StatsService API
  phrasing_intents:
  - id: StatsService_ReadFailures
    intent: List the top failed compliance objects
    question: Which platforms or environments failed most in compliance reports?
  - id: StatsService_GetNodesUsageCount
    intent: Count nodes that sent compliance telemetry
    question: How many unique nodes sent compliance telemetry in a given time?
  - id: StatsService_UpdateTelemetryReported
    intent: Acknowledge the last compliance telemetry date
    question: How do I tell compliance reporting the last telemetry date?
  - id: StatsService_ReadProfiles
    intent: Get statistics for compliance profiles
    question: What are the statistics for a compliance profile?
  - id: StatsService_ReadSummary
    intent: Get summary statistics for compliance reports
    question: What are the overall summary statistics for compliance reports?
  - id: StatsService_ReadTrend
    intent: Get compliance trend statistics
    question: How has compliance failure rate trended over time?
  phrasing_ops: 6
  slug: chef-software-statsservice-api
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The teams API from Chef Software — 6 operation(s) for teams.
  name: Chef Software Teams API
  phrasing_intents:
  - id: Teams_ListTeams
    intent: List local teams
    question: Which local teams exist in my Chef account?
  - id: Teams_CreateTeam
    intent: Create a local team
    question: How do I create a team to group users for IAM policies?
  - id: Teams_GetTeam
    intent: Get a local team
    question: What are the details of a specific local team?
  - id: Teams_UpdateTeam
    intent: Update a local team
    question: How do I rename an existing local team?
  - id: Teams_DeleteTeam
    intent: Delete a local team
    question: How do I delete a local team and remove it from policies?
  - id: Teams_GetTeamMembership
    intent: List a team's members
    question: Who are the members of a local team?
  - id: Teams_AddTeamMembers
    intent: Add users to a local team
    question: How do I add several users to a local team at once?
  - id: Teams_RemoveTeamMembers
    intent: Remove users from a local team
    question: How do I take users off a local team?
  phrasing_ops: 9
  slug: chef-software-teams-api
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The tokens API from Chef Software — 2 operation(s) for tokens.
  name: Chef Software Tokens API
  phrasing_intents:
  - id: Tokens_ListTokens
    intent: List all API tokens
    question: Which API tokens exist in Chef Automate?
  - id: Tokens_CreateToken
    intent: Create a new API token
    question: How do I create a new API token for a service?
  - id: Tokens_GetToken
    intent: Get an API token
    question: What are the details of one API token?
  - id: Tokens_UpdateToken
    intent: Update an API token
    question: How do I rename an existing API token?
  - id: Tokens_DeleteToken
    intent: Delete an API token
    question: How do I revoke an API token?
  phrasing_ops: 5
  slug: chef-software-tokens-api
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The users API from Chef Software — 3 operation(s) for users.
  name: Chef Software Users API
  phrasing_intents:
  - id: Users_UpdateSelf
    intent: Update my own profile or password
    question: How do I change the display name on my own account?
  - id: Users_ListUsers
    intent: List all local users
    question: Who are the local users in my Chef Automate instance?
  - id: Users_CreateUser
    intent: Create a local user
    question: How do I add a new local user who can sign in?
  - id: Users_GetUser
    intent: Get a local user's details
    question: What are the details of a local user?
  - id: Users_UpdateUser
    intent: Update a local user's name or password
    question: How do I rename a local user or change their password?
  - id: Users_DeleteUser
    intent: Delete a local user
    question: How do I delete a local user?
  phrasing_ops: 6
  slug: chef-software-users-api
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The UserSettingsService API from Chef Software — 1 operation(s) for usersettingsservice.
  name: Chef Software UserSettingsService API
  phrasing_intents:
  - id: UserSettingsService_GetUserSettings
    intent: Get a user's preferences
    question: What preferences are saved for a user on a given connector?
  - id: UserSettingsService_PutUserSettings
    intent: Save a user's preferences
    question: How do I save a user's preferences for an integration?
  - id: UserSettingsService_DeleteUserSettings
    intent: Delete a user's preferences
    question: How do I clear all settings for a user on a connector?
  phrasing_ops: 3
  slug: chef-software-usersettingsservice-api
- baseURL: https://bldr.habitat.sh/v1
  baseurl_source: declared
  description: The Authenticate API from Chef Software, for authenticate.
  name: Chef Software Authenticate API
  slug: chef-software-authenticate-api
- baseURL: https://automate.chef.io
  baseurl_source: declared
  description: The Deployment API from Chef Software, for deployment.
  name: Chef Software Deployment API
  slug: chef-software-deployment-api
- baseURL: https://bldr.habitat.sh/v1
  baseurl_source: declared
  description: The Depot API from Chef Software, for depot.
  name: Chef Software Depot API
  slug: chef-software-depot-api
- baseURL: https://bldr.habitat.sh/v1
  baseurl_source: declared
  description: The Ext API from Chef Software, for ext.
  name: Chef Software Ext API
  slug: chef-software-ext-api
- baseURL: https://automate.chef.io
  baseurl_source: declared
  description: The Gateway API from Chef Software, for gateway.
  name: Chef Software Gateway API
  slug: chef-software-gateway-api
- baseURL: https://bldr.habitat.sh/v1
  baseurl_source: declared
  description: The Jobs API from Chef Software, for jobs.
  name: Chef Software Jobs API
  slug: chef-software-jobs-api
- baseURL: https://automate.chef.io
  baseurl_source: declared
  description: The LegacyDataCollector API from Chef Software, for legacydatacollector.
  name: Chef Software Legacy Data Collector API
  slug: chef-software-legacydatacollector-api
- baseURL: https://automate.chef.io
  baseurl_source: declared
  description: The License API from Chef Software, for license.
  name: Chef Software License API
  slug: chef-software-license-api
- baseURL: https://automate.chef.io
  baseurl_source: declared
  description: The Notifications API from Chef Software, for notifications.
  name: Chef Software Notifications API
  slug: chef-software-notifications-api
- baseURL: https://bldr.habitat.sh/v1
  baseurl_source: declared
  description: The Notify API from Chef Software, for notify.
  name: Chef Software Notify API
  slug: chef-software-notify-api
- baseURL: https://bldr.habitat.sh/v1
  baseurl_source: declared
  description: The Profile API from Chef Software, for profile.
  name: Chef Software Profile API
  slug: chef-software-profile-api
- baseURL: https://bldr.habitat.sh/v1
  baseurl_source: declared
  description: The Rdeps API from Chef Software, for rdeps.
  name: Chef Software Rdeps API
  slug: chef-software-rdeps-api
- baseURL: https://bldr.habitat.sh/v1
  baseurl_source: declared
  description: The Settings API from Chef Software, for settings.
  name: Chef Software Settings API
  slug: chef-software-settings-api
- baseURL: https://bldr.habitat.sh/v1
  baseurl_source: declared
  description: The Status API from Chef Software, for status.
  name: Chef Software Status API
  slug: chef-software-status-api
- baseURL: https://automate.chef.io
  baseurl_source: declared
  description: The Telemetry API from Chef Software, for telemetry.
  name: Chef Software Telemetry API
  slug: chef-software-telemetry-api
- baseURL: https://bldr.habitat.sh/v1
  baseurl_source: declared
  description: The User API from Chef Software, for user.
  name: Chef Software User API
  slug: chef-software-user-api
- baseURL: https://automate.chef.io
  baseurl_source: declared
  description: The ApplicationsService API from Chef Software, for applicationsservice.
  name: Chef Software Applications Service API
  phrasing_intents:
  - id: ApplicationsService_GetServicesUsageCount
    intent: Get the count of services using telemetry
    question: How many services have telemetry enabled?
  - id: ApplicationsService_UpdateTelemetryReported
    intent: Record when telemetry was last reported
    question: How do I tell the applications service when telemetry was last reported?
  phrasing_ops: 2
  slug: chef-software-applicationsservice-api
- baseURL: https://automate.chef.io
  baseurl_source: declared
  description: The Comp_Assets API from Chef Software, for comp_assets.
  name: Chef Software Comp Assets API
  phrasing_intents:
  - id: ReportingService_SetAssetConfig
    intent: Set the unreachable assets policy
    question: How do I set how many days an asset is unreachable before it counts as missing?
  - id: ReportingService_GetAssetConfig
    intent: Get the unreachable assets policy
    question: What unreachable asset policy is currently set?
  - id: ReportingService_AssetCount
    intent: Count unreachable assets
    question: How many assets are unreachable right now?
  - id: ReportingService_ListAsset
    intent: List unreachable assets
    question: Which assets are unreachable?
  phrasing_ops: 4
  slug: chef-software-comp-assets-api
- baseURL: https://automate.chef.io
  baseurl_source: declared
  description: The ConfigMgmt API from Chef Software, for configmgmt.
  name: Chef Software Config Mgmt API
  phrasing_intents:
  - id: ConfigMgmt_CreateRollout
    intent: Start a rollout of a policy revision
    question: How do I kick off a rollout of a new policy revision to a policy group?
  - id: ConfigMgmt_GetRolloutForChefRun
    intent: Find the rollout a Chef run belongs to
    question: Which rollout did a particular Chef run come from?
  - id: ConfigMgmt_GetRollouts
    intent: List rollout records
    question: What rollout records exist in my Chef Automate setup?
  - id: ConfigMgmt_ListNodeSegmentsWithRolloutProgress
    intent: Show rollout progress per node segment
    question: How far along are each of my node segments in a rollout?
  - id: ConfigMgmt_GetRolloutById
    intent: Get a rollout by ID
    question: Can I fetch one rollout record by its ID?
  - id: ConfigMgmt_CreateRolloutTest
    intent: Test connectivity for rollout creation
    question: Is my client able to create rollouts, and can I test that without pushing a real rollout?
  - id: ConfigMgmt_GetErrors
    intent: List common node run errors
    question: What are the most common errors from recent Chef Infra Client runs?
  - id: ConfigMgmt_GetNodeMetadataCounts
    intent: Count node values for a field
    question: How many nodes run each platform or status?
  phrasing_ops: 23
  slug: chef-software-configmgmt-api
- baseURL: https://automate.chef.io
  baseurl_source: declared
  description: The EventFeedService API from Chef Software, for eventfeedservice.
  name: Chef Software Event Feed Service API
  phrasing_intents:
  - id: EventFeedService_GetEventTaskCounts
    intent: Count update, create and delete actions
    question: How many update, create and delete actions happened in a time window?
  - id: EventFeedService_GetEventTypeCounts
    intent: Count role, cookbook and org events
    question: How many role, cookbook and organization events were recorded?
  - id: EventFeedService_GetEventFeed
    intent: List recorded events
    question: What cookbook, policyfile and node events were recorded?
  - id: EventFeedService_GetEventStringBuckets
    intent: Get guitar string summary buckets
    question: How are events distributed over time for the guitar strings chart?
  phrasing_ops: 4
  slug: chef-software-eventfeedservice-api
- baseURL: https://automate.chef.io/api/v0
  baseurl_source: declared
  description: The hidden API from Chef Software, for hidden.
  name: Chef Software Hidden API
  phrasing_intents:
  - id: ApplicationsService_GetVersion
    intent: Get the applications service version
    question: Which version of the applications service is running?
  - id: ConfigMgmt_GetVersion
    intent: Get the config management service version
    question: What version of the config management service is deployed?
  - id: ReportingService_GetVersion
    intent: Get the compliance reporting service version
    question: Which version of the compliance reporting service is deployed?
  - id: EventFeedService_EventExport
    intent: Export the event feed
    question: Can I export the event feed as CSV or JSON?
  - id: Policies_IntrospectAllProjects
    intent: List all projects a user has access to
    question: Which projects can I see across all my policy projects?
  phrasing_ops: 5
  slug: chef-software-hidden-api
- baseURL: https://automate.chef.io
  baseurl_source: declared
  description: The Job Scheduler API from Chef Software, for job scheduler.
  name: Chef Software Job Scheduler API
  phrasing_intents:
  - id: JobScheduler_ConfigureDeleteNodesScheduler
    intent: Configure the delete-nodes retention job
    question: How do I schedule nodes to be deleted after a retention period?
  - id: JobScheduler_ConfigureMissingNodesForDeletionScheduler
    intent: Configure the missing-nodes deletion job
    question: How do I schedule nodes that were missing for a while to be deleted?
  - id: JobScheduler_ConfigureNodesMissingScheduler
    intent: Configure retention for nodes missing a scheduler
    question: How do I tell the Job Scheduler to keep a node's data even when the scheduler is missing?
  - id: JobScheduler_GetStatusJobScheduler
    intent: Get the status of the nodes retention jobs
    question: Are the node retention jobs running?
  phrasing_ops: 4
  slug: chef-software-job-scheduler-api
- baseURL: https://automate.chef.io
  baseurl_source: declared
  description: A policy defines permissions for who may perform what action on which resources, based on the project. The 'who' is a user, a team, or a system. A policy has three components, the agent, the action, a
  name: Chef Software Policies API
  phrasing_intents:
  - id: Policies_ListPolicies
    intent: List all IAM policies
    question: Which custom policies are defined in Chef Automate?
  - id: Policies_CreatePolicy
    intent: Create a custom IAM policy
    question: How do I create a custom policy to control who can access which projects?
  - id: Policies_GetPolicy
    intent: Get a custom policy
    question: What statements and members does a particular policy have?
  - id: Policies_UpdatePolicy
    intent: Replace a custom policy
    question: Does updating a policy overwrite fields I leave out of the request?
  - id: Policies_DeletePolicy
    intent: Delete a custom policy
    question: How do I delete a custom policy I no longer need?
  - id: Policies_ListPolicyMembers
    intent: List the members of a policy
    question: Who is included in a given policy?
  - id: Policies_ReplacePolicyMembers
    intent: Replace a policy's member list
    question: How do I overwrite a policy's entire member list?
  - id: Policies_AddPolicyMembers
    intent: Add members to a policy
    question: How do I add new users to an existing policy?
  phrasing_ops: 10
  slug: chef-software-policies-api
- baseURL: https://bldr.habitat.sh/v1
  baseurl_source: declared
  description: Projects are used to group and permission Chef Automate resources as well as ingested data, specifically Compliance reports, Chef Infra Server events, and Infrastructure nodes.
  name: Chef Software Projects API
  phrasing_intents:
  - id: Policies_ListProjects
    intent: List projects
    question: Which projects exist in my Automate instance?
  - id: Policies_CreateProject
    intent: Create a project
    question: How do I create a project to scope my policies?
  - id: Policies_GetProject
    intent: Get a project
    question: What are the details of a project?
  - id: Policies_UpdateProject
    intent: Rename a project
    question: How do I rename an existing project?
  - id: Policies_DeleteProject
    intent: Delete a project
    question: How do I delete a project?
  phrasing_ops: 5
  slug: chef-software-projects-api
- baseURL: https://automate.chef.io
  baseurl_source: declared
  description: The ReportingService API from Chef Software, for reportingservice.
  name: Chef Software Reporting Service API
  phrasing_intents:
  - id: ReportingService_ListControlItems
    intent: List compliance controls from the last run
    question: Which controls failed in the last compliance run?
  - id: ReportingService_ListControlItemsRange
    intent: List compliance control results from the last scan
    question: How do I get the summary of the compliance controls from the last scan?
  - id: ReportingService_ReadNodeHeader
    intent: Show node, report and metadata for a report ID
    question: What node and report details are stored for a compliance report ID?
  - id: ReportingService_ReadNode
    intent: Show a compliance report node
    question: Can I see the compliance status of one node?
  - id: ReportingService_ListNodes
    intent: List compliance report nodes
    question: Which nodes failed compliance in their latest report?
  - id: ReportingService_ListProfiles
    intent: List compliance profiles
    question: What compliance profiles are in use?
  - id: ReportingService_ListReportIds
    intent: List latest report IDs for each node
    question: Which nodes have a latest compliance report?
  - id: ReportingService_ListControlInfo
    intent: List controls in a compliance report
    question: What controls were run in a specific compliance report?
  phrasing_ops: 12
  slug: chef-software-reportingservice-api
- baseURL: https://automate.chef.io
  baseurl_source: declared
  description: The Retention API from Chef Software, for retention.
  name: Chef Software Retention API
  phrasing_intents:
  - id: ApplicationsService_GetDeleteDisconnectedServicesConfig
    intent: Get the disconnected services deletion config
    question: How long does Chef Automate wait before deleting a service that has been disconnected?
  - id: ApplicationsService_UpdateDeleteDisconnectedServicesConfig
    intent: Change the disconnected services deletion config
    question: Can I change how often disconnected services are deleted?
  - id: ApplicationsService_RunDeleteDisconnectedServicesJob
    intent: Run the disconnected services deletion job now
    question: Can I delete disconnected services right away instead of waiting for the next scheduled run?
  - id: ApplicationsService_GetDisconnectedServicesConfig
    intent: Get the disconnected services marking config
    question: How long does a node have to stop reporting before it is marked disconnected?
  - id: ApplicationsService_UpdateDisconnectedServicesConfig
    intent: Change the disconnected services marking config
    question: Can I change how often services are checked for disconnection?
  - id: ApplicationsService_RunDisconnectedServicesJob
    intent: Mark services as disconnected immediately
    question: Can I mark services as disconnected right now instead of waiting for the next scheduled run?
  phrasing_ops: 6
  slug: chef-software-retention-api
- baseURL: https://automate.chef.io
  baseurl_source: declared
  description: A role encapsulates a list of actions. Chef Automate provides several default Chef-managed roles that cannot be altered but you may also define and use your own Custom roles.
  name: Chef Software Roles API
  phrasing_intents:
  - id: Policies_ListRoles
    intent: List custom and Chef-managed roles
    question: Which roles exist in Chef Automate, including the built-in Chef-managed ones?
  - id: Policies_CreateRole
    intent: Create a custom role
    question: How do I define a new role for use in IAM policies?
  - id: Policies_GetRole
    intent: Get a role's details
    question: What actions and projects does a given role cover?
  - id: Policies_UpdateRole
    intent: Replace a custom role's actions
    question: How do I change the actions a custom role covers?
  - id: Policies_DeleteRole
    intent: Delete a custom role
    question: How do I remove a custom role I no longer use?
  phrasing_ops: 5
  slug: chef-software-roles-api
- baseURL: https://automate.chef.io
  baseurl_source: declared
  description: The Service Groups API from Chef Software, for service groups.
  name: Chef Software Service Groups API
  phrasing_intents:
  - id: ApplicationsService_DeleteDisconnectedServices
    intent: Remove services marked disconnected
    question: How do I clean up services that have been disconnected for a while?
  - id: ApplicationsService_DeleteServicesByID
    intent: Delete services by ID
    question: How do I delete specific services by their IDs?
  - id: ApplicationsService_GetDisconnectedServices
    intent: Mark services as disconnected
    question: Which services are currently marked disconnected?
  - id: ApplicationsService_GetServiceGroups
    intent: List service groups with health
    question: Which service groups are healthy, and which are critical?
  - id: ApplicationsService_GetServicesBySG
    intent: List services in a service group
    question: What services belong to a particular service group?
  - id: ApplicationsService_GetServiceGroupsHealthCounts
    intent: Count service groups by health status
    question: How many service groups are critical, warning, ok or unknown?
  - id: ApplicationsService_GetServices
    intent: List services with health status
    question: Which services are reporting critical health?
  - id: ApplicationsService_GetServicesDistinctValues
    intent: List possible filter values for services
    question: What values can I use to filter services by origin?
  phrasing_ops: 9
  slug: chef-software-service-groups-api
artifact_total: 311
asyncapis:
- description: ''
  name: Chef Software Data Feed Webhooks
  slug: chef-software-data-feed-webhooks
collections:
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService API
  slug: postman-chef-software-applicationsservice-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService Authorization API
  slug: postman-chef-software-authorization-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService Cds API
  slug: postman-chef-software-cds-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService ChefIngester API
  slug: postman-chef-software-chefingester-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService Comp_Assets API
  slug: postman-chef-software-comp-assets-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService ConfigMgmt API
  slug: postman-chef-software-configmgmt-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService DatafeedService API
  slug: postman-chef-software-datafeedservice-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService DataLifecycle API
  slug: postman-chef-software-datalifecycle-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService EventFeedService API
  slug: postman-chef-software-eventfeedservice-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService hidden API
  slug: postman-chef-software-hidden-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService InfraProxy API
  slug: postman-chef-software-infraproxy-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService JobScheduler API
  slug: postman-chef-software-jobscheduler-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService JobsService API
  slug: postman-chef-software-jobsservice-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService NodeManagerService API
  slug: postman-chef-software-nodemanagerservice-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService NodesService API
  slug: postman-chef-software-nodesservice-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService policies API
  slug: postman-chef-software-policies-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService ProfilesService API
  slug: postman-chef-software-profilesservice-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService projects API
  slug: postman-chef-software-projects-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService ReportingService API
  slug: postman-chef-software-reportingservice-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService ReportManagerService API
  slug: postman-chef-software-reportmanagerservice-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService retention API
  slug: postman-chef-software-retention-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService roles API
  slug: postman-chef-software-roles-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService rules API
  slug: postman-chef-software-rules-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService SecretsService API
  slug: postman-chef-software-secretsservice-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService service_groups API
  slug: postman-chef-software-service-groups-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService StatsService API
  slug: postman-chef-software-statsservice-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService teams API
  slug: postman-chef-software-teams-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService tokens API
  slug: postman-chef-software-tokens-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService users API
  slug: postman-chef-software-users-api
- collection_type: postman
  name: external/applications/applications.proto ApplicationsService UserSettingsService API
  slug: postman-chef-software-usersettingsservice-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService API
  slug: open-chef-software-applicationsservice-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService Authorization API
  slug: open-chef-software-authorization-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService Cds API
  slug: open-chef-software-cds-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService ChefIngester API
  slug: open-chef-software-chefingester-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService Comp_Assets API
  slug: open-chef-software-comp-assets-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService ConfigMgmt API
  slug: open-chef-software-configmgmt-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService DatafeedService API
  slug: open-chef-software-datafeedservice-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService DataLifecycle API
  slug: open-chef-software-datalifecycle-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService EventFeedService API
  slug: open-chef-software-eventfeedservice-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService hidden API
  slug: open-chef-software-hidden-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService InfraProxy API
  slug: open-chef-software-infraproxy-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService JobScheduler API
  slug: open-chef-software-jobscheduler-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService JobsService API
  slug: open-chef-software-jobsservice-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService NodeManagerService API
  slug: open-chef-software-nodemanagerservice-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService NodesService API
  slug: open-chef-software-nodesservice-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService policies API
  slug: open-chef-software-policies-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService ProfilesService API
  slug: open-chef-software-profilesservice-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService projects API
  slug: open-chef-software-projects-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService ReportingService API
  slug: open-chef-software-reportingservice-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService ReportManagerService API
  slug: open-chef-software-reportmanagerservice-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService retention API
  slug: open-chef-software-retention-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService roles API
  slug: open-chef-software-roles-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService rules API
  slug: open-chef-software-rules-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService SecretsService API
  slug: open-chef-software-secretsservice-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService service_groups API
  slug: open-chef-software-service-groups-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService StatsService API
  slug: open-chef-software-statsservice-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService teams API
  slug: open-chef-software-teams-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService tokens API
  slug: open-chef-software-tokens-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService users API
  slug: open-chef-software-users-api
- collection_type: open
  name: external/applications/applications.proto ApplicationsService UserSettingsService API
  slug: open-chef-software-usersettingsservice-api
common:
- group: operate
  href: https://artifacts.apis.io/chef-software/changelog/chef-software-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chef-software-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.chef.io/changelog
- group: commercial
  href: https://artifacts.apis.io/chef-software/finops/chef-software-finops.yml
  title: ''
  type: FinOps
  url: finops/chef-software-finops.yml
- group: design
  href: https://artifacts.apis.io/chef-software/rules/chef-software-rules.yml
  title: ''
  type: Spectral
  url: rules/chef-software-rules.yml
- group: design
  href: https://artifacts.apis.io/chef-software/json-ld/chef-software-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chef-software-context.jsonld
- group: design
  href: https://artifacts.apis.io/chef-software/vocabulary/chef-software-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chef-software-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/chef-software/grpc/chef-software-secrets-secrets.proto
  title: ''
  type: Protobuf
  url: grpc/chef-software-secrets-secrets.proto
- group: other
  href: https://artifacts.apis.io/chef-software/grpc/chef-software-nodes-nodes.proto
  title: ''
  type: Protobuf
  url: grpc/chef-software-nodes-nodes.proto
- group: other
  href: https://artifacts.apis.io/chef-software/grpc/chef-software-iam-v2-users.proto
  title: ''
  type: Protobuf
  url: grpc/chef-software-iam-v2-users.proto
- group: other
  href: https://artifacts.apis.io/chef-software/grpc/chef-software-iam-v2-policy.proto
  title: ''
  type: Protobuf
  url: grpc/chef-software-iam-v2-policy.proto
- group: other
  href: https://artifacts.apis.io/chef-software/grpc/chef-software-event_feed-event_feed.proto
  title: ''
  type: Protobuf
  url: grpc/chef-software-event_feed-event_feed.proto
- group: other
  href: https://artifacts.apis.io/chef-software/grpc/chef-software-data_feed-data_feed.proto
  title: ''
  type: Protobuf
  url: grpc/chef-software-data_feed-data_feed.proto
- group: other
  href: https://artifacts.apis.io/chef-software/grpc/chef-software-compliance-reporting-reporting.proto
  title: ''
  type: Protobuf
  url: grpc/chef-software-compliance-reporting-reporting.proto
- group: other
  href: https://artifacts.apis.io/chef-software/grpc/chef-software-cfgmgmt-cfgmgmt.proto
  title: ''
  type: Protobuf
  url: grpc/chef-software-cfgmgmt-cfgmgmt.proto
- group: other
  href: https://artifacts.apis.io/chef-software/grpc/chef-software-applications-applications.proto
  title: ''
  type: Protobuf
  url: grpc/chef-software-applications-applications.proto
- group: agent
  href: https://artifacts.apis.io/chef-software/well-known/chef-software-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chef-software-well-known.yml
- group: other
  href: https://artifacts.apis.io/chef-software/hosts/chef-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chef-software-hosts.yml
- group: build
  href: https://artifacts.apis.io/chef-software/integrations/chef-software-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chef-software-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chef-software/vendors/chef-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chef-software-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.chef.io/news
- group: commercial
  href: https://artifacts.apis.io/chef-software/plans/chef-software-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chef-software-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.chef.io/
- group: other
  href: https://artifacts.apis.io/chef-software/capabilities/chef-software-capability-edges.yml
  title: Chef Software Business Capability Map
  type: CapabilityMap
  url: capabilities/chef-software-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/chef-software/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.chef.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chef.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.chef.io/automate/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.chef.io/automate/install/
- group: auth
  href: https://artifacts.apis.io/chef-software/authentication/chef-software-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chef-software-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.chef.io/blog
- group: operate
  title: ''
  type: Support
  url: https://community.chef.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chef
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chef.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.chef.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chef.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chef.io/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chef.io
- group: auth
  title: ''
  type: Compliance
  url: https://www.progress.com/trust-center
- group: auth
  href: https://artifacts.apis.io/chef-software/security/chef-software-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/chef-software-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/chef-software/security/chef-software-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/chef-software-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chef-software/security/chef-software-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chef-software-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/chef-software/packages/chef-software-packages.yml
  title: ''
  type: Packages
  url: packages/chef-software-packages.yml
- group: build
  href: https://artifacts.apis.io/chef-software/packages/chef-software-packages.yml
  title: ''
  type: SDKs
  url: packages/chef-software-packages.yml
- group: agent
  href: https://artifacts.apis.io/chef-software/mcp/chef-software-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/chef-software-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chef-software/llms/chef-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chef-software-llms.txt
- group: other
  href: https://artifacts.apis.io/chef-software/grpc/chef-software-iam-v2-tokens.proto
  title: ''
  type: Protobuf
  url: grpc/chef-software-iam-v2-tokens.proto
- group: design
  href: https://artifacts.apis.io/chef-software/conventions/chef-software-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chef-software-conventions.yml
- group: design
  href: https://artifacts.apis.io/chef-software/errors/chef-software-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chef-software-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chef-software/lifecycle/chef-software-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chef-software-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/chef-software/lifecycle/chef-software-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/chef-software-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chef-software/conformance/chef-software-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chef-software-conformance.yml
- group: design
  href: https://artifacts.apis.io/chef-software/data-model/chef-software-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chef-software-data-model.yml
- group: auth
  href: https://artifacts.apis.io/chef-software/security/chef-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chef-software-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/chef-software/agentic-access/chef-software-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chef-software-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/chef-software/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chef-software/asyncapi/chef-software-data-feed-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/chef-software-data-feed-webhooks.yml
- group: other
  href: https://artifacts.apis.io/chef-software/overlays/chef-software-iam-v2-tokens-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chef-software-iam-v2-tokens-overlay.yaml
- group: other
  href: https://artifacts.apis.io/chef-software/privacy/chef-software-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chef-software-privacy-policy.yml
created: '2026-07-17'
description: Chef Software is the DevOps automation company behind Chef Infra, Chef InSpec, Chef Habitat, and Chef Automate, now part of Progress Software. Chef pioneered infrastructure-as-code, letting teams define, deploy, and continuously enforce the configuration, compliance, and security posture of servers and applications across data centers and cloud at any scale. Chef Automate exposes a REST API (generated from gRPC service definitions via grpc-gateway) for managing compliance reporting, node management, configuration management, secrets, data feeds, event feeds, IAM (users, teams, tokens, policies, rules), and the application service catalog. Authentication is via API tokens presented in the api-token HTTP header. Chef also ships a deep open-source ecosystem of Ruby client tooling (chef-client, InSpec, Ohai, Berkshelf, chef-cli, knife) distributed on RubyGems, all developed in the open on the chef GitHub org.
finops:
- has_sources: true
  method: derived
  name: Chef Software Finops
  primary_unit: node
  service_category: ''
  slug: chef-software-finops
  template: false
image: https://www.chef.io/hubfs/chef-logo.svg
json_schemas:
- name: accountTokens
  property_count: 1
  slug: chef-software-account-tokens
- name: chef.automate.api.applications.GetServicesUsageCountResponse
  property_count: 2
  slug: chef-software-chef-automate-api-applications-get-services-usage-count-response
- name: chef.automate.api.applications.HealthCounts
  property_count: 6
  slug: chef-software-chef-automate-api-applications-health-counts
- name: chef.automate.api.applications.PeriodicJobConfig
  property_count: 4
  slug: chef-software-chef-automate-api-applications-periodic-job-config
- name: chef.automate.api.applications.PeriodicMandatoryJobConfig
  property_count: 4
  slug: chef-software-chef-automate-api-applications-periodic-mandatory-job-config
- name: chef.automate.api.applications.RunDeleteDisconnectedServicesJobReq
  property_count: 0
  slug: chef-software-chef-automate-api-applications-run-delete-disconnected-services-job-req
- name: chef.automate.api.applications.RunDeleteDisconnectedServicesJobResponse
  property_count: 0
  slug: chef-software-chef-automate-api-applications-run-delete-disconnected-services-job-response
- name: chef.automate.api.applications.RunDisconnectedServicesJobReq
  property_count: 0
  slug: chef-software-chef-automate-api-applications-run-disconnected-services-job-req
- name: chef.automate.api.applications.RunDisconnectedServicesJobResponse
  property_count: 0
  slug: chef-software-chef-automate-api-applications-run-disconnected-services-job-response
- name: chef.automate.api.applications.ServiceGroups
  property_count: 1
  slug: chef-software-chef-automate-api-applications-service-groups
- name: chef.automate.api.applications.ServicesBySGRes
  property_count: 3
  slug: chef-software-chef-automate-api-applications-services-by-sgres
- name: chef.automate.api.applications.ServicesDistinctValuesRes
  property_count: 1
  slug: chef-software-chef-automate-api-applications-services-distinct-values-res
- name: chef.automate.api.applications.ServicesRes
  property_count: 1
  slug: chef-software-chef-automate-api-applications-services-res
- name: chef.automate.api.applications.ServicesStatsRes
  property_count: 4
  slug: chef-software-chef-automate-api-applications-services-stats-res
- name: Telemetry
  property_count: 1
  slug: chef-software-chef-automate-api-applications-update-telemetry-reported-request
- name: chef.automate.api.applications.UpdateTelemetryReportedResponse
  property_count: 0
  slug: chef-software-chef-automate-api-applications-update-telemetry-reported-response
- name: chef.automate.api.cds.request.Credentials
  property_count: 3
  slug: chef-software-chef-automate-api-cds-request-credentials
- name: chef.automate.api.cds.request.InstallContentItem
  property_count: 2
  slug: chef-software-chef-automate-api-cds-request-install-content-item
- name: chef.automate.api.cds.response.ContentEnabled
  property_count: 1
  slug: chef-software-chef-automate-api-cds-response-content-enabled
- name: chef.automate.api.cds.response.ContentItems
  property_count: 1
  slug: chef-software-chef-automate-api-cds-response-content-items
- name: chef.automate.api.cds.response.Credentials
  property_count: 0
  slug: chef-software-chef-automate-api-cds-response-credentials
- name: chef.automate.api.cds.response.InstallContentItem
  property_count: 0
  slug: chef-software-chef-automate-api-cds-response-install-content-item
- name: chef.automate.api.cfgmgmt.request.CreateRollout
  property_count: 15
  slug: chef-software-chef-automate-api-cfgmgmt-request-create-rollout
- name: chef.automate.api.cfgmgmt.response.NodeAttribute
  property_count: 13
  slug: chef-software-chef-automate-api-cfgmgmt-response-node-attribute
- name: NodeSegmentsWithRolloutProgress
  property_count: 1
  slug: chef-software-chef-automate-api-cfgmgmt-response-node-segments-with-rollout-progress
- name: chef.automate.api.cfgmgmt.response.NodesCounts
  property_count: 4
  slug: chef-software-chef-automate-api-cfgmgmt-response-nodes-counts
- name: chef.automate.api.cfgmgmt.response.Rollout
  property_count: 18
  slug: chef-software-chef-automate-api-cfgmgmt-response-rollout
- name: chef.automate.api.cfgmgmt.response.Run
  property_count: 48
  slug: chef-software-chef-automate-api-cfgmgmt-response-run
- name: chef.automate.api.common.version.VersionInfo
  property_count: 4
  slug: chef-software-chef-automate-api-common-version-version-info
- name: chef.automate.api.compliance.profiles.v1.Missing
  property_count: 1
  slug: chef-software-chef-automate-api-compliance-profiles-v1-missing
- name: chef.automate.api.compliance.profiles.v1.Profile
  property_count: 16
  slug: chef-software-chef-automate-api-compliance-profiles-v1-profile
- name: chef.automate.api.compliance.profiles.v1.Profiles
  property_count: 2
  slug: chef-software-chef-automate-api-compliance-profiles-v1-profiles
- name: chef.automate.api.compliance.profiles.v1.Query
  property_count: 8
  slug: chef-software-chef-automate-api-compliance-profiles-v1-query
- name: chef.automate.api.compliance.profiles.v1.Sha256
  property_count: 1
  slug: chef-software-chef-automate-api-compliance-profiles-v1-sha256
- name: chef.automate.api.compliance.reporting.stats.v1.Failures
  property_count: 4
  slug: chef-software-chef-automate-api-compliance-reporting-stats-v1-failures
- name: chef.automate.api.compliance.reporting.stats.v1.GetNodesUsageCountResponse
  property_count: 2
  slug: chef-software-chef-automate-api-compliance-reporting-stats-v1-get-nodes-usage-count-response
- name: chef.automate.api.compliance.reporting.stats.v1.Profile
  property_count: 3
  slug: chef-software-chef-automate-api-compliance-reporting-stats-v1-profile
- name: chef.automate.api.compliance.reporting.stats.v1.Query
  property_count: 9
  slug: chef-software-chef-automate-api-compliance-reporting-stats-v1-query
- name: chef.automate.api.compliance.reporting.stats.v1.Summary
  property_count: 3
  slug: chef-software-chef-automate-api-compliance-reporting-stats-v1-summary
- name: chef.automate.api.compliance.reporting.stats.v1.Trends
  property_count: 1
  slug: chef-software-chef-automate-api-compliance-reporting-stats-v1-trends
- name: chef.automate.api.compliance.reporting.v1.AssetListRequest
  property_count: 5
  slug: chef-software-chef-automate-api-compliance-reporting-v1-asset-list-request
- name: chef.automate.api.compliance.reporting.v1.AssetListResponse
  property_count: 1
  slug: chef-software-chef-automate-api-compliance-reporting-v1-asset-list-response
- name: chef.automate.api.compliance.reporting.v1.AssetSummary
  property_count: 3
  slug: chef-software-chef-automate-api-compliance-reporting-v1-asset-summary
- name: ComplianceConfigRequest to update no of days in the config
  property_count: 1
  slug: chef-software-chef-automate-api-compliance-reporting-v1-compliance-config-request
- name: ComplianceConfigResponse to get the policy name and no of days
  property_count: 2
  slug: chef-software-chef-automate-api-compliance-reporting-v1-compliance-config-response
- name: chef.automate.api.compliance.reporting.v1.ControlItemRequest
  property_count: 4
  slug: chef-software-chef-automate-api-compliance-reporting-v1-control-item-request
- name: chef.automate.api.compliance.reporting.v1.ListFilters
  property_count: 1
  slug: chef-software-chef-automate-api-compliance-reporting-v1-list-filters
- name: chef.automate.api.compliance.reporting.v1.NodeHeaderInfo
  property_count: 10
  slug: chef-software-chef-automate-api-compliance-reporting-v1-node-header-info
- name: chef.automate.api.compliance.reporting.v1.Node
  property_count: 7
  slug: chef-software-chef-automate-api-compliance-reporting-v1-node
- name: chef.automate.api.compliance.reporting.v1.Nodes
  property_count: 6
  slug: chef-software-chef-automate-api-compliance-reporting-v1-nodes
- name: chef.automate.api.compliance.reporting.v1.Query
  property_count: 7
  slug: chef-software-chef-automate-api-compliance-reporting-v1-query
- name: chef.automate.api.compliance.reporting.v1.Report
  property_count: 20
  slug: chef-software-chef-automate-api-compliance-reporting-v1-report
- name: chef.automate.api.compliance.scanner.jobs.v1.Id
  property_count: 2
  slug: chef-software-chef-automate-api-compliance-scanner-jobs-v1-id
- name: chef.automate.api.compliance.scanner.jobs.v1.Job
  property_count: 21
  slug: chef-software-chef-automate-api-compliance-scanner-jobs-v1-job
- name: chef.automate.api.compliance.scanner.jobs.v1.Jobs
  property_count: 2
  slug: chef-software-chef-automate-api-compliance-scanner-jobs-v1-jobs
- name: chef.automate.api.compliance.scanner.jobs.v1.Query
  property_count: 5
  slug: chef-software-chef-automate-api-compliance-scanner-jobs-v1-query
- name: chef.automate.api.compliance.scanner.jobs.v1.RerunResponse
  property_count: 0
  slug: chef-software-chef-automate-api-compliance-scanner-jobs-v1-rerun-response
- name: chef.automate.api.data_lifecycle.GetStatusResponse
  property_count: 4
  slug: chef-software-chef-automate-api-data-lifecycle-get-status-response
- name: chef.automate.api.data_lifecycle.SetComplianceConfigRequest
  property_count: 1
  slug: chef-software-chef-automate-api-data-lifecycle-set-compliance-config-request
- name: chef.automate.api.data_lifecycle.SetConfigRequest
  property_count: 4
  slug: chef-software-chef-automate-api-data-lifecycle-set-config-request
- name: chef.automate.api.data_lifecycle.SetEventFeedConfigRequest
  property_count: 1
  slug: chef-software-chef-automate-api-data-lifecycle-set-event-feed-config-request
- name: chef.automate.api.data_lifecycle.SetInfraConfigRequest
  property_count: 1
  slug: chef-software-chef-automate-api-data-lifecycle-set-infra-config-request
- name: chef.automate.api.data_lifecycle.SetServicesConfigRequest
  property_count: 1
  slug: chef-software-chef-automate-api-data-lifecycle-set-services-config-request
- name: chef.automate.api.datafeed.AddDestinationRequest
  property_count: 8
  slug: chef-software-chef-automate-api-datafeed-add-destination-request
- name: chef.automate.api.datafeed.AddDestinationResponse
  property_count: 8
  slug: chef-software-chef-automate-api-datafeed-add-destination-response
- name: chef.automate.api.datafeed.DeleteDestinationResponse
  property_count: 8
  slug: chef-software-chef-automate-api-datafeed-delete-destination-response
- name: chef.automate.api.datafeed.GetDestinationResponse
  property_count: 8
  slug: chef-software-chef-automate-api-datafeed-get-destination-response
- name: chef.automate.api.datafeed.UpdateDestinationResponse
  property_count: 8
  slug: chef-software-chef-automate-api-datafeed-update-destination-response
- name: chef.automate.api.datafeed.URLValidationRequest
  property_count: 6
  slug: chef-software-chef-automate-api-datafeed-urlvalidation-request
- name: chef.automate.api.deployment.ServiceVersionsResponse
  property_count: 1
  slug: chef-software-chef-automate-api-deployment-service-versions-response
- name: Version message
  property_count: 1
  slug: chef-software-chef-automate-api-deployment-version
- name: chef.automate.api.event_feed.response.EventExportResponse
  property_count: 1
  slug: chef-software-chef-automate-api-event-feed-response-event-export-response
- name: chef.automate.api.event_feed.response.GetEventFeedResponse
  property_count: 2
  slug: chef-software-chef-automate-api-event-feed-response-get-event-feed-response
- name: chef.automate.api.event_feed.response.GetEventStringBucketsResponse
  property_count: 4
  slug: chef-software-chef-automate-api-event-feed-response-get-event-string-buckets-response
- name: chef.automate.api.event_feed.response.GetEventTaskCountsResponse
  property_count: 2
  slug: chef-software-chef-automate-api-event-feed-response-get-event-task-counts-response
- name: chef.automate.api.event_feed.response.GetEventTypeCountsResponse
  property_count: 2
  slug: chef-software-chef-automate-api-event-feed-response-get-event-type-counts-response
- name: Health message
  property_count: 1
  slug: chef-software-chef-automate-api-health
- name: chef.automate.api.iam.v2.AddTeamMembersReq
  property_count: 2
  slug: chef-software-chef-automate-api-iam-v2-add-team-members-req
- name: chef.automate.api.iam.v2.ApplyRulesStatusResp
  property_count: 6
  slug: chef-software-chef-automate-api-iam-v2-apply-rules-status-resp
- name: chef.automate.api.iam.v2.CreatePolicyReq
  property_count: 5
  slug: chef-software-chef-automate-api-iam-v2-create-policy-req
- name: chef.automate.api.iam.v2.CreatePolicyResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-create-policy-resp
- name: chef.automate.api.iam.v2.CreateProjectReq
  property_count: 3
  slug: chef-software-chef-automate-api-iam-v2-create-project-req
- name: chef.automate.api.iam.v2.CreateProjectResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-create-project-resp
- name: chef.automate.api.iam.v2.CreateRoleReq
  property_count: 4
  slug: chef-software-chef-automate-api-iam-v2-create-role-req
- name: chef.automate.api.iam.v2.CreateRoleResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-create-role-resp
- name: chef.automate.api.iam.v2.CreateRuleReq
  property_count: 5
  slug: chef-software-chef-automate-api-iam-v2-create-rule-req
- name: chef.automate.api.iam.v2.CreateRuleResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-create-rule-resp
- name: chef.automate.api.iam.v2.CreateTeamReq
  property_count: 3
  slug: chef-software-chef-automate-api-iam-v2-create-team-req
- name: chef.automate.api.iam.v2.CreateTokenReq
  property_count: 5
  slug: chef-software-chef-automate-api-iam-v2-create-token-req
- name: chef.automate.api.iam.v2.CreateTokenResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-create-token-resp
- name: chef.automate.api.iam.v2.CreateUserReq
  property_count: 3
  slug: chef-software-chef-automate-api-iam-v2-create-user-req
- name: chef.automate.api.iam.v2.CreateUserResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-create-user-resp
- name: chef.automate.api.iam.v2.GetPolicyResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-get-policy-resp
- name: chef.automate.api.iam.v2.GetProjectResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-get-project-resp
- name: chef.automate.api.iam.v2.GetRoleResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-get-role-resp
- name: chef.automate.api.iam.v2.GetRuleResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-get-rule-resp
- name: chef.automate.api.iam.v2.GetTeamsForMemberResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-get-teams-for-member-resp
- name: chef.automate.api.iam.v2.GetTokenResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-get-token-resp
- name: chef.automate.api.iam.v2.GetUserResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-get-user-resp
- name: chef.automate.api.iam.v2.IntrospectReq
  property_count: 2
  slug: chef-software-chef-automate-api-iam-v2-introspect-req
- name: chef.automate.api.iam.v2.IntrospectResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-introspect-resp
- name: chef.automate.api.iam.v2.IntrospectSomeReq
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-introspect-some-req
- name: chef.automate.api.iam.v2.ListPoliciesResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-list-policies-resp
- name: chef.automate.api.iam.v2.ListProjectsResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-list-projects-resp
- name: chef.automate.api.iam.v2.ListRolesResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-list-roles-resp
- name: chef.automate.api.iam.v2.ListRulesForProjectResp
  property_count: 2
  slug: chef-software-chef-automate-api-iam-v2-list-rules-for-project-resp
- name: chef.automate.api.iam.v2.ListTeamsResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-list-teams-resp
- name: chef.automate.api.iam.v2.ListTokensResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-list-tokens-resp
- name: chef.automate.api.iam.v2.ListUsersResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-list-users-resp
- name: chef.automate.api.iam.v2.RemoveTeamMembersReq
  property_count: 2
  slug: chef-software-chef-automate-api-iam-v2-remove-team-members-req
- name: chef.automate.api.iam.v2.UpdatePolicyReq
  property_count: 5
  slug: chef-software-chef-automate-api-iam-v2-update-policy-req
- name: chef.automate.api.iam.v2.UpdatePolicyResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-update-policy-resp
- name: chef.automate.api.iam.v2.UpdateProjectReq
  property_count: 2
  slug: chef-software-chef-automate-api-iam-v2-update-project-req
- name: chef.automate.api.iam.v2.UpdateProjectResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-update-project-resp
- name: chef.automate.api.iam.v2.UpdateRoleReq
  property_count: 4
  slug: chef-software-chef-automate-api-iam-v2-update-role-req
- name: chef.automate.api.iam.v2.UpdateRoleResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-update-role-resp
- name: chef.automate.api.iam.v2.UpdateRuleReq
  property_count: 5
  slug: chef-software-chef-automate-api-iam-v2-update-rule-req
- name: chef.automate.api.iam.v2.UpdateSelfReq
  property_count: 4
  slug: chef-software-chef-automate-api-iam-v2-update-self-req
- name: chef.automate.api.iam.v2.UpdateTeamReq
  property_count: 3
  slug: chef-software-chef-automate-api-iam-v2-update-team-req
- name: chef.automate.api.iam.v2.UpdateTokenReq
  property_count: 4
  slug: chef-software-chef-automate-api-iam-v2-update-token-req
- name: chef.automate.api.iam.v2.UpdateTokenResp
  property_count: 1
  slug: chef-software-chef-automate-api-iam-v2-update-token-resp
- name: chef.automate.api.iam.v2.UpdateUserReq
  property_count: 3
  slug: chef-software-chef-automate-api-iam-v2-update-user-req
- name: chef.automate.api.infra_proxy.request.CreateRole
  property_count: 8
  slug: chef-software-chef-automate-api-infra-proxy-request-create-role
- name: chef.automate.api.infra_proxy.request.NodeDetails
  property_count: 11
  slug: chef-software-chef-automate-api-infra-proxy-request-node-details
- name: chef.automate.api.infra_proxy.request.UpdateRole
  property_count: 8
  slug: chef-software-chef-automate-api-infra-proxy-request-update-role
- name: chef.automate.api.infra_proxy.response.Cookbook
  property_count: 17
  slug: chef-software-chef-automate-api-infra-proxy-response-cookbook
- name: chef.automate.api.infra_proxy.response.Node
  property_count: 11
  slug: chef-software-chef-automate-api-infra-proxy-response-node
- name: chef.automate.api.infra_proxy.response.Policyfile
  property_count: 11
  slug: chef-software-chef-automate-api-infra-proxy-response-policyfile
- name: chef.automate.api.ingest.request.Action
  property_count: 21
  slug: chef-software-chef-automate-api-ingest-request-action
- name: chef.automate.api.ingest.request.Delete
  property_count: 6
  slug: chef-software-chef-automate-api-ingest-request-delete
- name: chef.automate.api.ingest.request.Liveness
  property_count: 7
  slug: chef-software-chef-automate-api-ingest-request-liveness
- name: chef.automate.api.ingest.request.MultipleNodeDeleteRequest
  property_count: 1
  slug: chef-software-chef-automate-api-ingest-request-multiple-node-delete-request
- name: chef.automate.api.ingest.request.Run
  property_count: 24
  slug: chef-software-chef-automate-api-ingest-request-run
- name: chef.automate.api.ingest.request.SchedulerConfig
  property_count: 3
  slug: chef-software-chef-automate-api-ingest-request-scheduler-config
- name: chef.automate.api.ingest.response.ConfigureDeleteNodesScheduler
  property_count: 0
  slug: chef-software-chef-automate-api-ingest-response-configure-delete-nodes-scheduler
- name: chef.automate.api.ingest.response.ConfigureMissingNodesForDeletionScheduler
  property_count: 0
  slug: chef-software-chef-automate-api-ingest-response-configure-missing-nodes-for-deletion-scheduler
- name: chef.automate.api.ingest.response.ConfigureNodesMissingScheduler
  property_count: 0
  slug: chef-software-chef-automate-api-ingest-response-configure-nodes-missing-scheduler
- name: chef.automate.api.ingest.response.JobSchedulerStatus
  property_count: 2
  slug: chef-software-chef-automate-api-ingest-response-job-scheduler-status
- name: chef.automate.api.legacy.StatusResponse
  property_count: 1
  slug: chef-software-chef-automate-api-legacy-status-response
- name: chef.automate.api.license.ApplyLicenseReq
  property_count: 1
  slug: chef-software-chef-automate-api-license-apply-license-req
- name: chef.automate.api.license.ApplyLicenseResp
  property_count: 1
  slug: chef-software-chef-automate-api-license-apply-license-resp
- name: chef.automate.api.license.GetStatusResp
  property_count: 6
  slug: chef-software-chef-automate-api-license-get-status-resp
- name: chef.automate.api.license.RequestLicenseReq
  property_count: 4
  slug: chef-software-chef-automate-api-license-request-license-req
- name: chef.automate.api.license.RequestLicenseResp
  property_count: 2
  slug: chef-software-chef-automate-api-license-request-license-resp
- name: chef.automate.api.nodes.manager.v1.FieldQuery
  property_count: 3
  slug: chef-software-chef-automate-api-nodes-manager-v1-field-query
- name: chef.automate.api.nodes.manager.v1.NodeManager
  property_count: 9
  slug: chef-software-chef-automate-api-nodes-manager-v1-node-manager
- name: chef.automate.api.nodes.manager.v1.NodeManagers
  property_count: 2
  slug: chef-software-chef-automate-api-nodes-manager-v1-node-managers
- name: chef.automate.api.nodes.manager.v1.NodeQuery
  property_count: 2
  slug: chef-software-chef-automate-api-nodes-manager-v1-node-query
- name: chef.automate.api.nodes.manager.v1.Nodes
  property_count: 2
  slug: chef-software-chef-automate-api-nodes-manager-v1-nodes
- name: chef.automate.api.nodes.manager.v1.Query
  property_count: 5
  slug: chef-software-chef-automate-api-nodes-manager-v1-query
- name: chef.automate.api.nodes.v1.BulkDeleteResponse
  property_count: 1
  slug: chef-software-chef-automate-api-nodes-v1-bulk-delete-response
- name: chef.automate.api.nodes.v1.Id
  property_count: 1
  slug: chef-software-chef-automate-api-nodes-v1-id
- name: chef.automate.api.nodes.v1.Ids
  property_count: 1
  slug: chef-software-chef-automate-api-nodes-v1-ids
- name: chef.automate.api.nodes.v1.Node
  property_count: 17
  slug: chef-software-chef-automate-api-nodes-v1-node
- name: chef.automate.api.nodes.v1.Nodes
  property_count: 5
  slug: chef-software-chef-automate-api-nodes-v1-nodes
- name: chef.automate.api.nodes.v1.Query
  property_count: 5
  slug: chef-software-chef-automate-api-nodes-v1-query
- name: chef.automate.api.notifications.RuleAddRequest
  property_count: 1
  slug: chef-software-chef-automate-api-notifications-rule-add-request
- name: chef.automate.api.notifications.RuleAddResponse
  property_count: 4
  slug: chef-software-chef-automate-api-notifications-rule-add-response
- name: chef.automate.api.notifications.RuleGetResponse
  property_count: 2
  slug: chef-software-chef-automate-api-notifications-rule-get-response
- name: chef.automate.api.notifications.RuleListResponse
  property_count: 2
  slug: chef-software-chef-automate-api-notifications-rule-list-response
- name: chef.automate.api.notifications.RuleUpdateRequest
  property_count: 2
  slug: chef-software-chef-automate-api-notifications-rule-update-request
- name: chef.automate.api.notifications.URLValidationRequest
  property_count: 4
  slug: chef-software-chef-automate-api-notifications-urlvalidation-request
- name: chef.automate.api.report_manager.ListDownloadReportRequestsResponse
  property_count: 1
  slug: chef-software-chef-automate-api-report-manager-list-download-report-requests-response
- name: chef.automate.api.secrets.DeleteResponse
  property_count: 0
  slug: chef-software-chef-automate-api-secrets-delete-response
- name: chef.automate.api.secrets.Id
  property_count: 1
  slug: chef-software-chef-automate-api-secrets-id
- name: chef.automate.api.secrets.Query
  property_count: 5
  slug: chef-software-chef-automate-api-secrets-query
- name: chef.automate.api.secrets.Secret
  property_count: 6
  slug: chef-software-chef-automate-api-secrets-secret
- name: chef.automate.api.secrets.Secrets
  property_count: 2
  slug: chef-software-chef-automate-api-secrets-secrets
- name: chef.automate.api.secrets.UpdateResponse
  property_count: 0
  slug: chef-software-chef-automate-api-secrets-update-response
- name: chef.automate.api.telemetry.TelemetryResponse
  property_count: 9
  slug: chef-software-chef-automate-api-telemetry-telemetry-response
- name: chef.automate.api.user_settings.GetUserSettingsResponse
  property_count: 2
  slug: chef-software-chef-automate-api-user-settings-get-user-settings-response
- name: chef.automate.api.user_settings.PutUserSettingsRequest
  property_count: 2
  slug: chef-software-chef-automate-api-user-settings-put-user-settings-request
- name: chef.automate.api.user_settings.PutUserSettingsResponse
  property_count: 1
  slug: chef-software-chef-automate-api-user-settings-put-user-settings-response
- name: Version message
  property_count: 4
  slug: chef-software-chef-automate-api-version
- name: content
  property_count: 9
  slug: chef-software-content
- name: grpc.gateway.runtime.StreamError
  property_count: 5
  slug: chef-software-grpc-gateway-runtime-stream-error
- name: jobGroup
  property_count: 6
  slug: chef-software-job-group
- name: jobLog
  property_count: 4
  slug: chef-software-job-log
- name: job
  property_count: 10
  slug: chef-software-job
- name: originIntegration
  property_count: 7
  slug: chef-software-origin-integration
- name: originInvitationList
  property_count: 2
  slug: chef-software-origin-invitation-list
- name: originInvitation
  property_count: 8
  slug: chef-software-origin-invitation
- name: origin
  property_count: 4
  slug: chef-software-origin
- name: packageSettings
  property_count: 7
  slug: chef-software-package-settings
- name: packageSettingsUpdate
  property_count: 1
  slug: chef-software-package-settings-update
- name: secret_key
  property_count: 6
  slug: chef-software-secret-key
- name: session
  property_count: 6
  slug: chef-software-session
- name: stringList
  property_count: 1
  slug: chef-software-string-list
- name: userProfile
  property_count: 3
  slug: chef-software-user-profile
- name: userProfileUpdate
  property_count: 1
  slug: chef-software-user-profile-update
jsonld:
- class_count: 120
  name: Chef Software Context
  property_count: 253
  slug: chef-software-context
layout: provider
modified: '2026-07-18'
name: Chef Software
nav: Providers
network: true
overview: 'Chef Software publishes 26 API contracts, indexed on the [APIs.io](https://apis.io/) network as 46 APIs, including Authorization API, Cds API, ChefIngester API, and 43 more. Tagged areas include Company, DevOps, Infrastructure Automation, Configuration Management, and Compliance.


  The Chef Software catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Chef Software''s developer surface includes changelog, documentation, API reference, getting-started guide, authentication, engineering blog, support, and 51 more developer resources.'
plans:
- name: Chef Software Plans Pricing
  plan_count: 3
  slug: chef-software-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Chef Software API Rules
  rule_count: 57
  severity_counts:
    error: 38
    hint: 0
    info: 5
    warn: 14
  slug: chef-software-rules
scopes:
- name: Chef Software Scopes
  scope_count: 0
  slug: chef-software-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 71.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 65.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.77
  coverage:
    artifact_dirs: 46
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 65.7
    discoverability: 80.4
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 71.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 97.9
      derived: 0
      marker_coverage: 23.4
      total: 47
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/chef-software/chef-software-2026-07-25T205137.png
security:
- kind: authentication
  name: Chef Software Authentication
  slug: chef-software-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Chef Software Domain Security
  slug: chef-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Chef Software Vulnerability Disclosure
  slug: chef-software-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Chef Software Trust Center
  slug: chef-software-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
skill_count: 4
skills:
- name: configure-a-chef-automate-data-feed-destination
  slug: chef-software-configure-data-feed
  url: https://artifacts.apis.io/chef-software/skills/chef-software-configure-data-feed.md
- name: manage-chef-automate-api-tokens
  slug: chef-software-manage-api-tokens
  url: https://artifacts.apis.io/chef-software/skills/chef-software-manage-api-tokens.md
- name: read-chef-automate-compliance-reports
  slug: chef-software-read-compliance-reports
  url: https://artifacts.apis.io/chef-software/skills/chef-software-read-compliance-reports.md
- name: schedule-a-chef-automate-compliance-scan
  slug: chef-software-schedule-compliance-scan
  url: https://artifacts.apis.io/chef-software/skills/chef-software-schedule-compliance-scan.md
slug: chef-software
tags:
- Company
- DevOps
- Infrastructure Automation
- Configuration Management
- Compliance
- Security
- Infrastructure as Code
- Cloud
- Continuous Compliance
- Node Management
website: https://www.chef.io/
---
