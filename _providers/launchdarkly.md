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
  - rate-limits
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 234
  human_in_the_loop: 39
  name: LaunchDarkly Agentic Access
  operation_count: 470
  slug: launchdarkly-agentic-access
  summary_line: 470 operations · 234 acting · 39 human-in-the-loop
api_count: 4
apis:
- baseURL: https://app.launchdarkly.com/api/v2
  baseurl_source: declared
  description: The LaunchDarkly Webhooks API allows developers to build custom integrations that subscribe to activity events within LaunchDarkly. When actions occur such as flag changes, project creation, or enviro
  name: LaunchDarkly Webhooks API
  slug: webhooks-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Create and manage personal and service access tokens used to authenticate API requests.
  name: launchdarkly Access Tokens API
  phrasing_intents:
  - id: listAccessTokens
    intent: List personal and service access tokens
    question: Which API access tokens exist in my LaunchDarkly account?
  - id: createAccessToken
    intent: Create an API access token
    question: How do I generate a new API access token?
  phrasing_ops: 2
  slug: launchdarkly-access-tokens-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Manage team members, invitations, and member roles within a LaunchDarkly account.
  name: launchdarkly Account Members API
  phrasing_intents:
  - id: listMembers
    intent: List account members
    question: Who are the members of our LaunchDarkly account?
  - id: inviteMember
    intent: Invite a new member to the account
    question: How do I invite a teammate to join our account?
  phrasing_ops: 2
  slug: launchdarkly-account-members-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Manage approval requests and workflows for flag changes that require review before deployment.
  name: launchdarkly Approvals API
  phrasing_intents:
  - id: listApprovalRequests
    intent: List approval requests for a flag
    question: Which approval requests are open on this feature flag?
  - id: createApprovalRequest
    intent: Request approval for a flag change
    question: How do I ask for approval before changing a flag in production?
  phrasing_ops: 2
  slug: launchdarkly-approvals-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Access the change history of all modifications made to resources in the LaunchDarkly account.
  name: launchdarkly Audit Log API
  phrasing_intents:
  - id: listAuditLogEntries
    intent: Search the account audit log
    question: Who changed what in our LaunchDarkly account last week?
  - id: getAuditlogByAuditLogId
    intent: Get one audit log entry
    question: How can I see the full details of a single audit log entry?
  phrasing_ops: 2
  slug: launchdarkly-audit-log-api
- baseURL: https://app.launchdarkly.com/api/v2
  baseurl_source: declared
  description: Flag evaluation endpoints for client-side and mobile SDKs using environment IDs or mobile keys for authentication.
  name: launchdarkly Client-Side Evaluation API
  phrasing_intents:
  - id: evaluateAllFlagsClientSide
    intent: Evaluate client-side flags for a context
    question: How do I get all client-side flag values for a user from the browser?
  phrasing_ops: 1
  slug: launchdarkly-client-side-evaluation-api
- baseURL: https://app.launchdarkly.com/api/v2
  baseurl_source: declared
  description: Server-Sent Events streaming endpoints for client-side and mobile SDKs to receive real-time flag updates.
  name: launchdarkly Client-Side Streaming API
  phrasing_intents:
  - id: streamClientSideEval
    intent: Stream evaluated flags to a client
    question: How do I open a live stream of flag values for a browser client?
  phrasing_ops: 1
  slug: launchdarkly-client-side-streaming-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: View code references that show where feature flags are used in your codebase.
  name: launchdarkly Code References API
  phrasing_intents:
  - id: listCodeReferenceRepositories
    intent: List repositories scanned for code references
    question: Which repositories are connected for flag code reference scanning?
  phrasing_ops: 1
  slug: launchdarkly-code-references-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Define custom roles with fine-grained permissions using resource specifiers and actions.
  name: launchdarkly Custom Roles API
  phrasing_intents:
  - id: listCustomRoles
    intent: List custom roles
    question: What custom roles are defined in our account?
  - id: createCustomRole
    intent: Create a custom role with a policy
    question: How do I create a custom role with specific permissions?
  phrasing_ops: 2
  slug: launchdarkly-custom-roles-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Manage environments within projects such as production, staging, and development.
  name: launchdarkly Environments API
  phrasing_intents:
  - id: listEnvironments
    intent: List a project's environments
    question: What environments exist in this project?
  - id: createEnvironment
    intent: Create an environment in a project
    question: How do I add a new staging environment to a project?
  - id: getProjectsByProjectKeyEnvironmentsByEnvironmentKey
    intent: Get one environment's details
    question: How do I look up the settings of a specific environment?
  - id: patchProjectsByProjectKeyEnvironmentsByEnvironmentKey
    intent: Update an environment's settings
    question: How do I rename an environment or change its color?
  - id: deleteProjectsByProjectKeyEnvironmentsByEnvironmentKey
    intent: Delete an environment
    question: How do I permanently remove an environment from a project?
  phrasing_ops: 5
  slug: launchdarkly-environments-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Create and manage experiments to measure the impact of feature flag variations on metrics.
  name: launchdarkly Experiments API
  phrasing_intents:
  - id: listExperiments
    intent: List experiments in an environment
    question: What experiments are running in this project's production environment?
  - id: postProjectsByProjectKeyEnvironmentsByEnvironmentKeyExperiments
    intent: Create an experiment
    question: How do I set up a new experiment in LaunchDarkly?
  phrasing_ops: 2
  slug: launchdarkly-experiments-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Create, update, and manage feature flags and their targeting rules across projects and environments.
  name: launchdarkly Feature Flags API
  phrasing_intents:
  - id: listFeatureFlags
    intent: List a project's feature flags
    question: Which feature flags exist in this project?
  - id: createFeatureFlag
    intent: Create a feature flag
    question: How do I create a new feature flag with custom variations?
  - id: getFlagsByProjectKeyByFlagKey
    intent: Get a feature flag and its targeting
    question: How do I see a flag's targeting rules in each environment?
  - id: patchFlagsByProjectKeyByFlagKey
    intent: Update a flag's targeting or settings
    question: How do I turn a flag on or change its targeting rules?
  - id: deleteFlagsByProjectKeyByFlagKey
    intent: Delete a feature flag
    question: How do I permanently delete a flag we no longer use?
  phrasing_ops: 5
  slug: launchdarkly-feature-flags-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Create triggers that allow external services to toggle feature flags via unique webhook URLs.
  name: launchdarkly Flag Triggers API
  phrasing_intents:
  - id: listFlagTriggers
    intent: List triggers on a flag
    question: What triggers are set up to toggle this flag?
  - id: createFlagTrigger
    intent: Create a trigger URL that toggles a flag
    question: How can a monitoring tool turn a flag off automatically?
  phrasing_ops: 2
  slug: launchdarkly-flag-triggers-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Manage integrations that subscribe to audit log events and forward them to external tools.
  name: launchdarkly Integration Audit Log Subscriptions API
  phrasing_intents:
  - id: listIntegrationSubscriptions
    intent: List an integration's audit log subscriptions
    question: Which audit log subscriptions exist for a given integration?
  phrasing_ops: 1
  slug: launchdarkly-integration-audit-log-subscriptions-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Define and manage metrics used to measure experiment outcomes and feature flag impact.
  name: launchdarkly Metrics API
  phrasing_intents:
  - id: listMetrics
    intent: List a project's metrics
    question: What metrics are defined in this project?
  - id: createMetric
    intent: Create a metric for experiments
    question: How do I create a click metric to measure an experiment?
  phrasing_ops: 2
  slug: launchdarkly-metrics-api
- baseURL: https://app.launchdarkly.com/api/v2
  baseurl_source: declared
  description: Polling endpoints for PHP server-side SDKs which do not support streaming mode.
  name: launchdarkly PHP Polling API
  phrasing_intents:
  - id: getLatestAllFlags
    intent: Poll the latest flag data for PHP SDKs
    question: How does a PHP server SDK fetch flag data without streaming?
  phrasing_ops: 1
  slug: launchdarkly-php-polling-api
- baseURL: https://app.launchdarkly.com/api/v2
  baseurl_source: declared
  description: Manage projects that organize feature flags and other resources.
  name: launchdarkly Projects API
  phrasing_intents:
  - id: getProjects
    intent: List projects on the dev server
    question: Which projects are configured on my local dev server?
  - id: createProject
    intent: Create a new project
    question: How do I create a new project with its own environments?
  - id: getProject
    intent: Get a dev server project's sync configuration
    question: How do I see how a project is configured to sync on the dev server?
  - id: patchProject
    intent: Update or resync a dev server project
    question: How do I force the dev server to resync a project?
  - id: deleteProject
    intent: Remove a project from the dev server
    question: How do I remove a project from the local dev server?
  - id: postAddProject
    intent: Add a project to the dev server
    question: How do I add a project to my local dev server?
  - id: postImportProject
    intent: Import a project from exported JSON
    question: How do I load a previously exported project into the dev server?
  - id: deleteOverrides
    intent: Clear all flag overrides for a project
    question: How do I reset every local flag override in a project?
  phrasing_ops: 11
  slug: launchdarkly-projects-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Manage automatic configuration entries for LaunchDarkly Relay Proxy instances.
  name: launchdarkly Relay Proxy Configurations API
  phrasing_intents:
  - id: listRelayProxyConfigs
    intent: List Relay Proxy auto-configurations
    question: What Relay Proxy automatic configurations do we have?
  - id: createRelayProxyConfig
    intent: Create a Relay Proxy auto-configuration
    question: How do I generate a key for a new Relay Proxy instance?
  phrasing_ops: 2
  slug: launchdarkly-relay-proxy-configurations-api
- baseURL: https://app.launchdarkly.com/api/v2
  baseurl_source: declared
  description: Manage release pipelines for coordinating feature flag rollouts across environments.
  name: launchdarkly Releases API
  phrasing_intents:
  - id: listReleasePipelines
    intent: List a project's release pipelines
    question: What release pipelines are defined in this project?
  - id: createReleasePipeline
    intent: Create a release pipeline
    question: How do I set up a pipeline that promotes flags through environments?
  phrasing_ops: 2
  slug: launchdarkly-releases-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Create and manage user segments for targeting groups of contexts with feature flags.
  name: launchdarkly Segments API
  phrasing_intents:
  - id: listSegments
    intent: List segments in an environment
    question: What user segments exist in this environment?
  - id: createSegment
    intent: Create a user segment
    question: How do I create a segment of beta users?
  - id: getSegmentsByProjectKeyByEnvironmentKeyBySegmentKey
    intent: Get one segment
    question: How do I see who is included in a specific segment?
  - id: patchSegmentsByProjectKeyByEnvironmentKeyBySegmentKey
    intent: Update a segment
    question: How do I add users to an existing segment?
  - id: deleteSegmentsByProjectKeyByEnvironmentKeyBySegmentKey
    intent: Delete a segment
    question: How do I permanently delete a segment?
  phrasing_ops: 5
  slug: launchdarkly-segments-api
- baseURL: https://app.launchdarkly.com/api/v2
  baseurl_source: declared
  description: Flag evaluation endpoints for server-side SDKs using SDK keys for authentication.
  name: launchdarkly Server-Side Evaluation API
  phrasing_intents:
  - id: evaluateAllFlagsForContext
    intent: Evaluate all flags for a context server-side
    question: How do I evaluate every flag for a context using my SDK key?
  phrasing_ops: 1
  slug: launchdarkly-server-side-evaluation-api
- baseURL: https://app.launchdarkly.com/api/v2
  baseurl_source: declared
  description: Server-Sent Events streaming endpoints for server-side SDKs to receive real-time flag updates.
  name: launchdarkly Server-Side Streaming API
  phrasing_intents:
  - id: streamAllFlags
    intent: Stream all flag and segment data to a server
    question: How does a server SDK get real-time updates for flags and segments together?
  - id: streamFlagsOnly
    intent: Stream only flag updates to a server
    question: Can I stream just flag changes without segment data?
  phrasing_ops: 2
  slug: launchdarkly-server-side-streaming-api
- baseURL: https://app.launchdarkly.com/api/v2
  baseurl_source: declared
  description: Health and status monitoring endpoints for the Relay Proxy. No authentication is required for these endpoints.
  name: launchdarkly Status API
  phrasing_intents:
  - id: getRelayProxyStatus
    intent: Check Relay Proxy health
    question: Is my Relay Proxy healthy or degraded?
  phrasing_ops: 1
  slug: launchdarkly-status-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: The Tags API from launchdarkly — 1 operation(s) for tags.
  name: launchdarkly Tags API
  phrasing_intents:
  - id: listTags
    intent: List tags used across the account
    question: What tags are in use across our LaunchDarkly resources?
  phrasing_ops: 1
  slug: launchdarkly-tags-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Organize account members into teams for collaborative flag management and permissions.
  name: launchdarkly Teams API
  phrasing_intents:
  - id: listTeams
    intent: List teams
    question: What teams exist in our account?
  - id: createTeam
    intent: Create a team
    question: How do I create a team and add members to it?
  phrasing_ops: 2
  slug: launchdarkly-teams-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Configure webhooks to receive HTTP POST notifications when changes occur in LaunchDarkly.
  name: launchdarkly Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are configured in our account?
  - id: createWebhook
    intent: Create a webhook
    question: How do I get notified at my own URL when something changes?
  - id: getWebhooksByWebhookId
    intent: Get one webhook
    question: How do I look up the settings of a specific webhook?
  - id: patchWebhooksByWebhookId
    intent: Update a webhook
    question: How do I change a webhook's URL or turn it off?
  - id: deleteWebhooksByWebhookId
    intent: Delete a webhook
    question: How do I permanently remove a webhook subscription?
  phrasing_ops: 5
  slug: launchdarkly-webhooks-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Create and manage automated workflows for scheduling and orchestrating flag changes.
  name: launchdarkly Workflows API
  phrasing_intents:
  - id: listWorkflows
    intent: List workflows on a flag
    question: What workflows are scheduled for this flag?
  phrasing_ops: 1
  slug: launchdarkly-workflows-api
- description: LaunchDarkly operates a first-party hosted Model Context Protocol server at https://mcp.launchdarkly.com/mcp/launchdarkly, reachable by any MCP client over streamable HTTP and authorized with OAuth 2.
  name: LaunchDarkly MCP Server
  slug: launchdarkly-mcp-server
- baseURL: https://app.launchdarkly.com/api/v2
  baseurl_source: declared
  description: The Backup API from LaunchDarkly — 1 operation(s) for backup.
  name: LaunchDarkly Backup API
  phrasing_intents:
  - id: getBackup
    intent: Download the backup
    question: How do I download the current backup?
  - id: restoreBackup
    intent: Restore from a backup
    question: How do I restore data from a backup?
  phrasing_ops: 2
  slug: launchdarkly-backup-api
- baseURL: https://app.launchdarkly.com/api/v2
  baseurl_source: declared
  description: The Debug Sessions API from LaunchDarkly — 3 operation(s) for debug sessions.
  name: LaunchDarkly Debug Sessions API
  phrasing_intents:
  - id: getDebugSessions
    intent: List debug sessions with event counts
    question: What debug sessions do I have and how many events does each hold?
  - id: deleteDebugSession
    intent: Delete a debug session and its events
    question: How do I delete a debug session I no longer need?
  - id: getDebugSessionEvents
    intent: Get events from a debug session
    question: How can I see the events captured in a specific debug session?
  phrasing_ops: 3
  slug: launchdarkly-debug-sessions-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Account usage (beta) API
  phrasing_intents:
  - id: getAIRunsUsage
    intent: Get AI runs usage
    question: How many AI runs has my account made?
  - id: getContextsClientsideUsage
    intent: Get client-side context usage
    question: How many client-side contexts were reported?
  - id: getMAUClientsideUsage
    intent: Get client-side monthly active users
    question: How many client-side monthly active users do I have?
  - id: getDataExportEventsUsage
    intent: Get data export events usage
    question: How many data export events has my account generated?
  - id: getEvaluationsUsage
    intent: Get flag evaluation usage
    question: How often was a flag evaluated in a given environment?
  - id: getEventsUsage
    intent: Get flag evaluation usage over time
    question: How many times were my flags evaluated per hour over the last day?
  - id: getExperimentationEventsUsage
    intent: Get experimentation events usage
    question: How many experimentation events has my account recorded?
  - id: getExperimentationKeysUsage
    intent: Get experimentation keys usage
    question: How many experimentation keys has my account used?
  phrasing_ops: 28
  slug: launchdarkly-account-usage-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Adaptive triggers automatically update the targeting of a feature flag or AgentControl config when a trigger source, such as an observability alert, fires. Each adaptive trigger pairs a trigger source
  name: LaunchDarkly Adaptive triggers API
  phrasing_intents:
  - id: listAdaptiveTriggers
    intent: List adaptive triggers for a resource
    question: What adaptive triggers are set up for a particular metric or feature flag?
  - id: postAdaptiveTrigger
    intent: Create an adaptive trigger
    question: How do I create an adaptive trigger that runs a task when a metric crosses a threshold?
  - id: deleteAdaptiveTrigger
    intent: Delete an adaptive trigger
    question: How do I remove an adaptive trigger I no longer need?
  - id: getAdaptiveTrigger
    intent: Get an adaptive trigger
    question: What task and source does a specific adaptive trigger use?
  - id: patchAdaptiveTrigger
    intent: Update an adaptive trigger
    question: How do I rename an adaptive trigger in an environment?
  - id: postEnableAdaptiveTrigger
    intent: Enable an adaptive trigger
    question: How do I turn on an adaptive trigger that is currently disabled?
  - id: postDisableAdaptiveTrigger
    intent: Disable an adaptive trigger
    question: How do I pause an adaptive trigger without deleting it?
  phrasing_ops: 7
  slug: launchdarkly-adaptive-triggers-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: The AgentControl API allows you to create, retrieve, and edit AgentControl configs, config variations, and AI model configurations. **This product name has changed, but the API has not.** AgentControl
  name: LaunchDarkly Agent Control API
  phrasing_intents:
  - id: getAIConfigTargeting
    intent: Get an AI Config's targeting
    question: Which users and groups is an AI Config targeting?
  - id: patchAIConfigTargeting
    intent: Update an AI Config's targeting
    question: How do I change who an AI Config targets?
  - id: getAIConfigs
    intent: List AI Configs in a project
    question: Which AI Configs exist in my project?
  - id: postAIConfig
    intent: Create an AI Config
    question: How do I create a new AI Config?
  - id: deleteAIConfig
    intent: Delete an AI Config
    question: How do I delete an AI Config?
  - id: getAIConfig
    intent: Get an AI Config
    question: What are the settings of one AI Config?
  - id: patchAIConfig
    intent: Update an AI Config
    question: How do I rename an AI Config or change its description?
  - id: postAIConfigVariation
    intent: Create a variation of an AI Config
    question: How do I add a new variation to an AI Config?
  phrasing_ops: 60
  slug: launchdarkly-agentcontrol-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: The announcements API lets you create and update a custom announcement banner that appears in the LaunchDarkly user interface for everyone in your organization. You can use the banner to display organ
  name: LaunchDarkly Announcements API
  phrasing_intents:
  - id: getAnnouncementsPublic
    intent: List product announcements
    question: What product announcements are currently live?
  - id: createAnnouncementPublic
    intent: Post a product announcement
    question: How do I post a banner announcement to all users?
  - id: deleteAnnouncementPublic
    intent: Delete a product announcement
    question: Can I remove an old announcement from the banner?
  - id: updateAnnouncementPublic
    intent: Edit a product announcement
    question: Can I change the message of an announcement that is already live?
  phrasing_ops: 4
  slug: launchdarkly-announcements-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Applications (beta) API
  phrasing_intents:
  - id: getApplications
    intent: List applications
    question: Which applications are configured in my account?
  - id: getApplication
    intent: Get an application
    question: What kind and description does a particular application have?
  - id: patchApplication
    intent: Update an application
    question: Can I change the description or kind of an application?
  - id: deleteApplication
    intent: Delete an application
    question: How do I delete an application I no longer use?
  - id: getApplicationVersions
    intent: List an application's versions
    question: What versions exist for a given application?
  - id: patchApplicationVersion
    intent: Set an application version as supported
    question: How do I mark an application version as supported without changing its properties?
  - id: deleteApplicationVersion
    intent: Delete an application version
    question: How do I delete a version of an application?
  phrasing_ops: 7
  slug: launchdarkly-applications-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Approvals (beta) API
  phrasing_intents:
  - id: patchApprovalRequest
    intent: Update an approval request
    question: How do I add reviewers to an approval request?
  - id: patchFlagConfigApprovalRequest
    intent: Update a flag's approval request
    question: How do I change the reviewers on a flag approval request?
  - id: getApprovalRequestSettings
    intent: Get approval request settings
    question: What approval settings are configured for a project?
  - id: patchApprovalRequestSettings
    intent: Update approval settings for an environment
    question: How do I require at least two approvals before a flag change goes live in LaunchDarkly?
  phrasing_ops: 4
  slug: launchdarkly-approvals-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: You can use the context settings API to assign a context to a specific variation for any feature flag. To learn more, read [View and manage contexts](https://launchdarkly.com/docs/home/observability/c
  name: LaunchDarkly Context settings API
  phrasing_intents:
  - id: putContextFlagSetting
    intent: Set a flag variation for a context
    question: How do I turn a flag on or off for one user or account?
  phrasing_ops: 1
  slug: launchdarkly-context-settings-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Contexts are people, services, machines, or other resources that encounter feature flags in your product. Contexts are identified by their `kind`, which describes the type of resources encountering fl
  name: LaunchDarkly Contexts API
  phrasing_intents:
  - id: getContextKindsByProjectKey
    intent: List context kinds in a project
    question: What context kinds are defined in my LaunchDarkly project?
  - id: putContextKind
    intent: Create or update a context kind
    question: How do I add a new kind of context, like a customer or account?
  - id: getContextAttributeNames
    intent: List context attribute names in an environment
    question: Which context attributes are available in an environment?
  - id: getContextAttributeValues
    intent: List values of a context attribute
    question: What values have been reported for a context attribute?
  - id: searchContexts
    intent: Search contexts across an environment
    question: How do I find contexts that match a filter, like a user email?
  - id: getContexts
    intent: Get contexts by kind and key
    question: Which applications have a context of a given kind and key?
  - id: evaluateContextInstance
    intent: Evaluate flags for a context instance
    question: How do I see which flag variations a context would get without using an SDK?
  phrasing_ops: 7
  slug: launchdarkly-contexts-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### Data Export is an add-on feature > > Data Export is available as an add-on for customers on a Foundation or Enterprise plan. To learn more, [read about our pricing](https://launchdarkly.com/pric'
  name: LaunchDarkly Data Export destinations API
  phrasing_intents:
  - id: getDestinations
    intent: List all data export destinations
    question: Which data export destinations are configured across all my projects and environments?
  - id: postGenerateWarehouseDestinationKeyPair
    intent: Generate a key pair for a warehouse destination
    question: How do I generate a new key pair for a warehouse destination?
  - id: postGenerateTrustPolicy
    intent: Generate an AWS trust policy for a warehouse
    question: How do I generate a trust policy so a warehouse can assume an AWS role?
  - id: postGenerateProjectEnvWarehouseDestinationKeyPair
    intent: Generate a warehouse destination key pair
    question: How do I get a key pair to authenticate Data Export into a Snowflake warehouse?
  - id: postCompleteWarehouseDestinationSetup
    intent: Complete warehouse destination setup
    question: How do I finish setting up a warehouse destination with its host and public keys?
  - id: postGenerateWarehouseDestinationSetupScript
    intent: Generate a warehouse setup script
    question: How do I generate the SQL setup script for a warehouse destination?
  - id: postDestination
    intent: Create a data export destination
    question: How do I create a new data export destination for my project?
  - id: getDestination
    intent: Get a data export destination
    question: How do I look up one data export destination by ID?
  phrasing_ops: 10
  slug: launchdarkly-data-export-destinations-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Feature flags (beta) API
  phrasing_intents:
  - id: getDependentFlagsByEnv
    intent: List flags that depend on a flag in one environment
    question: Which flags in a single environment use a given flag as a prerequisite?
  - id: getDependentFlags
    intent: List flags that depend on a flag across all environments
    question: What flags across every environment use a given flag as a prerequisite?
  phrasing_ops: 2
  slug: launchdarkly-feature-flags-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Flag import configurations (beta) API
  phrasing_intents:
  - id: getFlagImportConfigurations
    intent: List flag import configurations
    question: Which integrations are set up to import flags?
  - id: createFlagImportConfiguration
    intent: Create a flag import configuration
    question: How do I import flags from a feature management system into LaunchDarkly?
  - id: getFlagImportConfiguration
    intent: Get a flag import configuration
    question: How do I view one flag import configuration?
  - id: patchFlagImportConfiguration
    intent: Update a flag import configuration
    question: How do I change the settings of an existing flag import configuration?
  - id: deleteFlagImportConfiguration
    intent: Delete a flag import configuration
    question: How do I stop flag import from a feature management system?
  - id: triggerFlagImportJob
    intent: Run a flag import immediately
    question: How do I kick off a flag import right now instead of waiting for the schedule?
  phrasing_ops: 6
  slug: launchdarkly-flag-import-configurations-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Flag links (beta) API
  phrasing_intents:
  - id: getFlagLinks
    intent: List flag links for a flag
    question: What external links are attached to a feature flag?
  - id: createFlagLink
    intent: Link an external resource to a flag
    question: How do I attach a documentation link to a feature flag?
  - id: updateFlagLink
    intent: Update an existing flag link
    question: Can I edit a flag link I already added to a feature flag?
  - id: deleteFlagLink
    intent: Delete a flag link
    question: How do I remove an external link from a flag?
  phrasing_ops: 4
  slug: launchdarkly-flag-links-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Follow flags to receive email updates about targeting changes to a flag in a project and environment. Several of the endpoints in the follow flags API require a member ID. The member ID is returned as
  name: LaunchDarkly Follow flags API
  phrasing_intents:
  - id: getFollowersByProjEnv
    intent: List all flag followers in a project and environment
    question: Who is following every flag in a project's environment?
  - id: getFlagFollowers
    intent: List followers of one flag
    question: Who is following a specific flag in an environment?
  - id: putFlagFollower
    intent: Follow a flag
    question: How do I start following a flag so I get notified of changes?
  - id: deleteFlagFollower
    intent: Stop following a flag
    question: How do I stop being notified of a flag's changes?
  phrasing_ops: 4
  slug: launchdarkly-follow-flags-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### Available for customers using Experimentation > > Holdouts are available to customers using [Experimentation](https://launchdarkly.com/docs/api/experiments). Holdouts let you exclude a percentag'
  name: LaunchDarkly Holdouts API
  phrasing_intents:
  - id: getAllHoldouts
    intent: List holdout experiments
    question: What holdout experiments are running in my environment?
  - id: postHoldout
    intent: Create a holdout experiment
    question: How do I create a holdout experiment to test a new feature?
  - id: getHoldoutById
    intent: Get a holdout by ID
    question: How do I look up a holdout experiment by its ID?
  - id: getHoldout
    intent: Get a holdout experiment by its key
    question: How do I see the configuration of an existing holdout experiment using its key?
  - id: patchHoldout
    intent: End or update a holdout experiment
    question: How do I end a holdout experiment early?
  phrasing_ops: 5
  slug: launchdarkly-holdouts-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Insights charts (beta) API
  phrasing_intents:
  - id: getDeploymentFrequencyChart
    intent: Get deployment frequency chart data
    question: How often are deployments happening in my project?
  - id: getStaleFlagsChart
    intent: Get stale flags chart data
    question: Which feature flags have been unused for a while?
  - id: getFlagStatusChart
    intent: Get flag status chart data
    question: What are the current flag statuses across my project?
  - id: getLeadTimeChart
    intent: Get lead time chart data
    question: How long does it take to get a change from commit to production?
  - id: getReleaseFrequencyChart
    intent: Get release frequency chart data
    question: How frequently are releases going out in my project?
  phrasing_ops: 5
  slug: launchdarkly-insights-charts-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Insights deployments (beta) API
  phrasing_intents:
  - id: createDeploymentEvent
    intent: Send a deployment event to Engineering Insights
    question: How do I record a deployment event for my application in Engineering Insights?
  - id: getDeployments
    intent: List deployments
    question: Which deployments happened in a project and environment over a time range?
  - id: getDeployment
    intent: Get a deployment
    question: How do I look up one deployment by its ID?
  - id: updateDeployment
    intent: Update a deployment
    question: How do I change the status of a deployment after it's recorded?
  phrasing_ops: 4
  slug: launchdarkly-insights-deployments-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Insights flag events (beta) API
  phrasing_intents:
  - id: getFlagEvents
    intent: List flag events
    question: Which flag events ran in a project's environment?
  phrasing_ops: 1
  slug: launchdarkly-insights-flag-events-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Insights pull requests (beta) API
  phrasing_intents:
  - id: getPullRequests
    intent: List engineering pull requests
    question: Which pull requests were opened in a project over a date range?
  phrasing_ops: 1
  slug: launchdarkly-insights-pull-requests-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Insights repositories (beta) API
  phrasing_intents:
  - id: getInsightsRepositories
    intent: List repositories with engineering insights
    question: Which repositories have engineering insights enabled?
  - id: associateRepositoriesAndProjects
    intent: Associate repositories with projects
    question: How do I link a repository to a LaunchDarkly project?
  - id: deleteRepositoryProject
    intent: Remove a repository from a project
    question: How do I unlink a repository from a project?
  phrasing_ops: 3
  slug: launchdarkly-insights-repositories-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Insights scores (beta) API
  phrasing_intents:
  - id: createInsightGroup
    intent: Create an engineering insights group
    question: How do I group environments together for engineering insights?
  - id: getInsightGroups
    intent: List engineering insights groups
    question: Which insight groups have I set up?
  - id: getInsightGroup
    intent: Get an engineering insights group
    question: What applications and environments does one insight group cover?
  - id: patchInsightGroup
    intent: Update an engineering insights group
    question: Can I change the applications an insight group covers?
  - id: deleteInsightGroup
    intent: Delete an engineering insights group
    question: How do I remove an insight group?
  - id: getInsightsScores
    intent: Get engineering insights scores
    question: What are the engineering insights scores for a project and environment?
  phrasing_ops: 6
  slug: launchdarkly-insights-scores-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Integration delivery configurations (beta) API
  phrasing_intents:
  - id: getIntegrationDeliveryConfigurations
    intent: List feature store delivery configurations
    question: Which integrations are configured to deliver feature flags to my feature store?
  - id: getIntegrationDeliveryConfigurationByEnvironment
    intent: List feature store configs for one environment
    question: How do I see which feature store integrations are set up for a single environment?
  - id: createIntegrationDeliveryConfiguration
    intent: Create a feature store delivery configuration
    question: How do I send feature flags to a feature store like Amazon DynamoDB?
  - id: getIntegrationDeliveryConfigurationById
    intent: Get a feature store delivery configuration
    question: What settings does one feature store delivery configuration have?
  - id: patchIntegrationDeliveryConfiguration
    intent: Update a feature store delivery configuration
    question: How do I change the settings of an existing feature store delivery configuration?
  - id: deleteIntegrationDeliveryConfiguration
    intent: Delete a feature store delivery configuration
    question: How do I remove a feature store delivery configuration?
  - id: validateIntegrationDeliveryConfiguration
    intent: Validate a feature store delivery configuration
    question: How do I check that a feature store delivery configuration is valid before saving it?
  phrasing_ops: 7
  slug: launchdarkly-integration-delivery-configurations-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Integrations (beta) API
  phrasing_intents:
  - id: getAllIntegrationConfigurations
    intent: List configurations for an integration
    question: What configurations exist for a third-party integration like Mezmo?
  - id: createIntegrationConfiguration
    intent: Create an integration configuration
    question: How do I set up a new Mezmo integration configuration?
  - id: getIntegrationConfiguration
    intent: Get an integration configuration
    question: How do I view one integration configuration's settings?
  - id: updateIntegrationConfiguration
    intent: Update an integration configuration
    question: How do I change the config values of an existing integration configuration?
  - id: deleteIntegrationConfiguration
    intent: Delete an integration configuration
    question: How do I remove an integration configuration?
  phrasing_ops: 5
  slug: launchdarkly-integrations-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly IP Allowlist (beta) API
  phrasing_intents:
  - id: getIpAllowlist
    intent: Get the IP allowlist
    question: Which IP addresses are on my account's allowlist?
  - id: patchIpAllowlistConfig
    intent: Enable or disable IP allowlist settings
    question: Can I require API tokens to come from the allowlist?
  - id: createIpAllowlistEntry
    intent: Add an IP to the allowlist
    question: How do I restrict access to my account to certain IP addresses?
  - id: deleteIpAllowlistEntry
    intent: Remove an IP allowlist entry
    question: How do I remove an IP address from the allowlist?
  - id: patchIpAllowlistEntry
    intent: Change an allowlist entry's description
    question: Can I change the description on an IP allowlist entry?
  phrasing_ops: 5
  slug: launchdarkly-ip-allowlist-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### Available for customers using Experimentation > > Layers are available to customers using [Experimentation](https://launchdarkly.com/docs/api/experiments). There are some cases in which you may '
  name: LaunchDarkly Layers API
  phrasing_intents:
  - id: getLayers
    intent: List experiment layers in a project
    question: What experiment layers exist in my LaunchDarkly project?
  - id: createLayer
    intent: Create an experiment layer
    question: How do I group experiments so they can't share traffic?
  - id: updateLayer
    intent: Update an experiment layer
    question: How do I change the name of an experiment layer?
  phrasing_ops: 3
  slug: launchdarkly-layers-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Metrics (beta) API
  phrasing_intents:
  - id: getMetricGroups
    intent: List metric groups in a project
    question: Which metric groups exist in my LaunchDarkly project?
  - id: createMetricGroup
    intent: Create a metric group
    question: How do I group several metrics together for an experiment?
  - id: getMetricGroup
    intent: Get a metric group
    question: What metrics are in a particular metric group?
  - id: patchMetricGroup
    intent: Update a metric group
    question: Can I change the metrics in an existing metric group?
  - id: deleteMetricGroup
    intent: Delete a metric group
    question: How do I remove a metric group I no longer use?
  phrasing_ops: 5
  slug: launchdarkly-metrics-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: 'The OAuth2 client API allows you to register a LaunchDarkly OAuth client for use in your own custom integrations. Registering a LaunchDarkly OAuth client allows you to use LaunchDarkly as an identity '
  name: LaunchDarkly OAuth2 Clients API
  phrasing_intents:
  - id: getOAuthClients
    intent: List OAuth 2.0 clients
    question: Which OAuth 2.0 clients are registered on my account?
  - id: createOAuth2Client
    intent: Register an OAuth 2.0 client
    question: How do I register a custom OAuth 2.0 client for my integration?
  - id: getOAuthClientById
    intent: Get an OAuth 2.0 client
    question: What are the details of one registered OAuth 2.0 client?
  - id: patchOAuthClient
    intent: Update an OAuth 2.0 client
    question: Can I change the redirect URI of an existing OAuth 2.0 client?
  - id: deleteOAuthClient
    intent: Delete an OAuth 2.0 client
    question: How do I remove an OAuth 2.0 client I no longer use?
  phrasing_ops: 5
  slug: launchdarkly-oauth2-clients-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: Other requests available in the LaunchDarkly API.
  name: LaunchDarkly Other API
  phrasing_intents:
  - id: getRoot
    intent: List the API's resource categories
    question: What resource categories does the LaunchDarkly API support?
  - id: getCallerIdentity
    intent: Identify the API caller
    question: Which identity is my API token or session cookie mapped to?
  - id: getOpenapiSpec
    intent: Get the API's OpenAPI spec
    question: Where can I download the OpenAPI specification for the LaunchDarkly API?
  - id: getIps
    intent: Get the LaunchDarkly IP ranges
    question: Which IP ranges does LaunchDarkly use for its service?
  - id: getVersions
    intent: Get API version information
    question: What API version is my request using?
  phrasing_ops: 5
  slug: launchdarkly-other-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Persistent store integrations (beta) API
  phrasing_intents:
  - id: getBigSegmentStoreIntegrations
    intent: List big segment store integrations
    question: Which Redis or DynamoDB persistent stores are configured for big segments?
  - id: createBigSegmentStoreIntegration
    intent: Create a big segment store integration
    question: How do I sync large segments with Redis or DynamoDB?
  - id: getBigSegmentStoreIntegration
    intent: Get a big segment store integration
    question: How do I look up one big segment store integration by ID?
  - id: patchBigSegmentStoreIntegration
    intent: Update a big segment store integration
    question: How do I change the config of an existing big segment store integration?
  - id: deleteBigSegmentStoreIntegration
    intent: Delete a big segment store integration
    question: How do I remove a big segment store integration?
  phrasing_ops: 5
  slug: launchdarkly-persistent-store-integrations-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Release pipelines (beta) API
  phrasing_intents:
  - id: getAllReleasePipelines
    intent: List release pipelines in a project
    question: What release pipelines exist in my project?
  - id: postReleasePipeline
    intent: Create a release pipeline
    question: How do I create a new release pipeline?
  - id: getReleasePipelineByKey
    intent: Get a release pipeline
    question: What phases and tags does a release pipeline have?
  - id: putReleasePipeline
    intent: Update a release pipeline
    question: How do I rename a release pipeline or change its phases?
  - id: deleteReleasePipeline
    intent: Delete a release pipeline
    question: Can I delete a release pipeline?
  - id: getAllReleaseProgressionsForReleasePipeline
    intent: Track flag releases across a pipeline
    question: Which flag releases have moved through each phase of a pipeline?
  phrasing_ops: 6
  slug: launchdarkly-release-pipelines-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Release policies (beta) API
  phrasing_intents:
  - id: GetReleasePolicies
    intent: List release policies for a project
    question: Which release policies guard my feature flag changes in a project?
  - id: PostReleasePolicy
    intent: Create a release policy
    question: How do I create a new release policy for a project?
  - id: PostReleasePoliciesOrder
    intent: Reorder release policies
    question: How do I change the order of release policies in a project?
  - id: DeleteReleasePolicy
    intent: Delete a release policy
    question: How do I delete a release policy?
  - id: GetReleasePolicy
    intent: Get a release policy
    question: How do I look up one release policy by its key?
  - id: PutReleasePolicy
    intent: Update a release policy
    question: How do I change the release method of an existing policy?
  phrasing_ops: 6
  slug: launchdarkly-release-policies-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Releases (beta) API
  phrasing_intents:
  - id: getReleaseByFlagKey
    intent: Get a flag's active release
    question: Which release is currently active for a flag?
  - id: patchReleaseByFlagKey
    intent: Complete or reopen a phase in a legacy release
    question: How do I mark a phase in a legacy release as complete?
  - id: deleteReleaseByFlagKey
    intent: Delete a flag's release
    question: How do I remove a release from a flag?
  - id: createReleaseForFlag
    intent: Add a flag to a release pipeline
    question: How do I add a flag to a release pipeline?
  - id: updatePhaseStatus
    intent: Update a release phase's execution status
    question: How do I mark a release phase as executed?
  phrasing_ops: 5
  slug: launchdarkly-releases-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### Scheduled flag changes is an Enterprise feature > > Scheduled flag changes is available to customers on an Enterprise plan. To learn more, [read about our pricing](https://launchdarkly.com/prici'
  name: LaunchDarkly Scheduled changes API
  phrasing_intents:
  - id: getFlagConfigScheduledChanges
    intent: List scheduled changes for a flag
    question: What changes are scheduled for a feature flag in an environment?
  - id: postFlagConfigScheduledChanges
    intent: Schedule changes for a flag
    question: How do I roll out a flag change at a specific time?
  - id: getFeatureFlagScheduledChange
    intent: Get one scheduled change
    question: What instructions are in a specific scheduled change?
  - id: patchFlagConfigScheduledChange
    intent: Update a scheduled change
    question: Can I change the instructions of a scheduled flag change?
  - id: deleteFlagConfigScheduledChanges
    intent: Delete a scheduled change
    question: How do I cancel a scheduled flag change?
  phrasing_ops: 5
  slug: launchdarkly-scheduled-changes-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly SDK Keys (beta) API
  phrasing_intents:
  - id: getProjectSdkKeys
    intent: List all SDK keys across environments
    question: Which SDK keys exist across every environment of a project?
  - id: getSdkKeys
    intent: List an environment's SDK keys
    question: Which SDK keys do I need to seed my app with?
  - id: postSdkKey
    intent: Create an SDK key
    question: How do I create a server-side SDK key for an environment?
  - id: deleteSdkKeyByKey
    intent: Delete an SDK key
    question: How do I delete an SDK key I no longer need?
  - id: getSdkKeyByKey
    intent: Get one SDK key
    question: What are the details of a single SDK key?
  - id: patchSdkKeyByKey
    intent: Update an SDK key
    question: Can I rename an existing SDK key?
  - id: putSdkKeyViews
    intent: Replace the views on an SDK key
    question: How do I attach a set of views to an SDK key?
  phrasing_ops: 7
  slug: launchdarkly-sdk-keys-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### This feature is in beta > > To use this feature, pass in a header including the `LD-API-Version` key with value set to `beta`. Use this header with each call. To learn more, read [Beta resources'
  name: LaunchDarkly Teams (beta) API
  phrasing_intents:
  - id: patchTeams
    intent: Update teams with a semantic patch
    question: How do I add members to several teams at once?
  phrasing_ops: 1
  slug: launchdarkly-teams-beta-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### Contexts are now available > > After you have upgraded your LaunchDarkly SDK to use contexts instead of users, you should use [Contexts](https://launchdarkly.com/docs/api/contexts) instead of th'
  name: LaunchDarkly User settings API
  phrasing_intents:
  - id: getUserFlagSettings
    intent: List a user's flag settings
    question: Which feature flag variations is a particular user receiving?
  - id: getUserFlagSetting
    intent: Get one flag setting for a user
    question: What variation is a specific user getting for one flag?
  - id: putFlagSetting
    intent: Enable or disable a flag for a user
    question: How do I turn a feature flag on or off for one user?
  - id: getExpiringFlagsForUser
    intent: List flags a user is scheduled to leave
    question: Which flags is a user scheduled to be removed from?
  - id: patchExpiringFlagsForUser
    intent: Schedule a user for removal from flags
    question: How do I schedule a user to stop being targeted on a flag?
  phrasing_ops: 5
  slug: launchdarkly-user-settings-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### Contexts are now available > > After you have upgraded your LaunchDarkly SDK to use contexts instead of users, you should use [Contexts](https://launchdarkly.com/docs/api/contexts) instead of th'
  name: LaunchDarkly Users API
  phrasing_intents:
  - id: getSearchUsers
    intent: Search users in an environment
    question: How do I find users by name or email in a project?
  - id: getUsers
    intent: List all users in an environment
    question: How do I export every user in an environment?
  - id: getUser
    intent: Get a user by key
    question: How do I look up one user's attributes?
  phrasing_ops: 3
  slug: launchdarkly-users-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: The views API allows you to create, retrieve, and edit views, and link other resources to views. A view is a resource in LaunchDarkly that you can use to logically group other resources within a proje
  name: LaunchDarkly Views API
  phrasing_intents:
  - id: getViews
    intent: List views in a project
    question: Which views are defined in my LaunchDarkly project?
  - id: createView
    intent: Create a view
    question: How do I create a new view to group flags?
  - id: deleteView
    intent: Delete a view
    question: How do I remove a view I no longer use?
  - id: getView
    intent: Get a view
    question: What are the details of one view?
  - id: updateView
    intent: Update a view
    question: Can I rename an existing view?
  - id: unlinkResource
    intent: Unlink flags, segments or AI configs from a view
    question: How do I take flags out of a view?
  - id: linkResource
    intent: Link flags, segments or AI configs to a view
    question: How do I put flags into a view?
  - id: getLinkedResources
    intent: List resources linked to a view
    question: Which flags are linked to a view?
  phrasing_ops: 9
  slug: launchdarkly-views-api
- baseURL: https://app.launchdarkly.com
  baseurl_source: contract
  description: '> ### Workflows are in maintenance mode > > The workflows feature is in maintenance mode, and is planned for future deprecation at a date not yet specified. We will work with existing customers using '
  name: LaunchDarkly Workflow templates API
  phrasing_intents:
  - id: getWorkflowTemplates
    intent: List workflow templates
    question: Which workflow templates exist in my account?
  - id: createWorkflowTemplate
    intent: Create a workflow template
    question: How do I create a template for a feature flag workflow?
  - id: deleteWorkflowTemplate
    intent: Delete a workflow template
    question: How do I delete a workflow template?
  phrasing_ops: 3
  slug: launchdarkly-workflow-templates-api
artifact_total: 200
asyncapis:
- description: LaunchDarkly sends webhook notifications as HTTP POST requests when changes occur within the platform. The webhook payload format is identical to audit log entries and includes details about what chan
  name: LaunchDarkly Webhooks Events
  slug: launchdarkly-webhooks-asyncapi
collections:
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens API
  slug: open-launchdarkly-access-tokens-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Account Members API
  slug: open-launchdarkly-account-members-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Approvals API
  slug: open-launchdarkly-approvals-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Audit Log API
  slug: open-launchdarkly-audit-log-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Client-Side Evaluation API
  slug: open-launchdarkly-client-side-evaluation-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Client-Side Streaming API
  slug: open-launchdarkly-client-side-streaming-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Code References API
  slug: open-launchdarkly-code-references-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Custom Roles API
  slug: open-launchdarkly-custom-roles-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Environments API
  slug: open-launchdarkly-environments-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Experiments API
  slug: open-launchdarkly-experiments-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Feature Flags API
  slug: open-launchdarkly-feature-flags-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Flag Triggers API
  slug: open-launchdarkly-flag-triggers-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Integration Audit Log Subscriptions API
  slug: open-launchdarkly-integration-audit-log-subscriptions-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Metrics API
  slug: open-launchdarkly-metrics-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens PHP Polling API
  slug: open-launchdarkly-php-polling-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Projects API
  slug: open-launchdarkly-projects-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Relay Proxy Configurations API
  slug: open-launchdarkly-relay-proxy-configurations-api
- collection_type: open
  name: LaunchDarkly Relay Proxy
  slug: open-launchdarkly-relay-proxy
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Releases API
  slug: open-launchdarkly-releases-api
- collection_type: open
  name: LaunchDarkly REST API
  slug: open-launchdarkly-rest-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Segments API
  slug: open-launchdarkly-segments-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Server-Side Evaluation API
  slug: open-launchdarkly-server-side-evaluation-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Server-Side Streaming API
  slug: open-launchdarkly-server-side-streaming-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Status API
  slug: open-launchdarkly-status-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Tags API
  slug: open-launchdarkly-tags-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Teams API
  slug: open-launchdarkly-teams-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Webhooks API
  slug: open-launchdarkly-webhooks-api
- collection_type: open
  name: LaunchDarkly Relay Proxy Access Tokens Workflows API
  slug: open-launchdarkly-workflows-api
common:
- group: commercial
  href: https://artifacts.apis.io/launchdarkly/finops/launchdarkly-finops.yml
  title: ''
  type: FinOps
  url: finops/launchdarkly-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.launchdarkly.com/
- group: other
  href: https://artifacts.apis.io/launchdarkly/capabilities/launchdarkly-capability-edges.yml
  title: LaunchDarkly Business Capability Map
  type: CapabilityMap
  url: capabilities/launchdarkly-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/launchdarkly/security/launchdarkly-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/launchdarkly-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/launchdarkly/agentic-access/launchdarkly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/launchdarkly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/launchdarkly/security/launchdarkly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchdarkly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/launchdarkly/authentication/launchdarkly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/launchdarkly-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/launchdarkly
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/launchdarkly
- group: docs
  href: https://artifacts.apis.io/launchdarkly/json-schema/launchdarkly-feature-flag-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/launchdarkly-feature-flag-schema.json
- group: docs
  href: https://artifacts.apis.io/launchdarkly/json-schema/launchdarkly-webhook-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/launchdarkly-webhook-event-schema.json
- group: design
  href: https://artifacts.apis.io/launchdarkly/json-ld/launchdarkly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/launchdarkly-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://launchdarkly.com/blog/feed/
- group: agent
  href: https://artifacts.apis.io/launchdarkly/llms/launchdarkly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/launchdarkly-llms.txt
- group: build
  href: https://artifacts.apis.io/launchdarkly/packages/launchdarkly-packages.yml
  title: ''
  type: Packages
  url: packages/launchdarkly-packages.yml
- group: build
  href: https://artifacts.apis.io/launchdarkly/packages/launchdarkly-packages.yml
  title: ''
  type: SDKs
  url: packages/launchdarkly-packages.yml
- group: build
  href: https://artifacts.apis.io/launchdarkly/cli/launchdarkly-cli.yml
  title: ''
  type: CLI
  url: cli/launchdarkly-cli.yml
- group: agent
  href: https://artifacts.apis.io/launchdarkly/well-known/launchdarkly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/launchdarkly-well-known.yml
- group: agent
  href: https://artifacts.apis.io/launchdarkly/mcp/launchdarkly-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/launchdarkly-mcp.yml
- group: build
  href: https://artifacts.apis.io/launchdarkly/mcp/launchdarkly-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/launchdarkly-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/launchdarkly/conventions/launchdarkly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/launchdarkly-conventions.yml
- group: design
  href: https://artifacts.apis.io/launchdarkly/conformance/launchdarkly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/launchdarkly-conformance.yml
- group: auth
  href: https://artifacts.apis.io/launchdarkly/conformance/launchdarkly-conformance.yml
  title: ''
  type: Compliance
  url: conformance/launchdarkly-conformance.yml
- group: design
  href: https://artifacts.apis.io/launchdarkly/errors/launchdarkly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/launchdarkly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/launchdarkly/lifecycle/launchdarkly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/launchdarkly-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.launchdarkly.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://launchdarkly.com/policies/end-of-life-policy/
- group: auth
  href: https://artifacts.apis.io/launchdarkly/scopes/launchdarkly-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/launchdarkly-scopes.yml
- group: design
  href: https://artifacts.apis.io/launchdarkly/data-model/launchdarkly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/launchdarkly-data-model.yml
- group: operate
  href: https://artifacts.apis.io/launchdarkly/changelog/launchdarkly-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/launchdarkly-changelog.yml
- group: start
  href: https://artifacts.apis.io/launchdarkly/sandbox/launchdarkly-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/launchdarkly-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/launchdarkly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/launchdarkly/overlays/launchdarkly-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/launchdarkly-rest-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/launchdarkly/asyncapi/launchdarkly-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/launchdarkly-webhooks-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/launchdarkly/asyncapi/launchdarkly-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/launchdarkly-webhooks-asyncapi.yml
- group: commercial
  href: https://artifacts.apis.io/launchdarkly/plans/launchdarkly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/launchdarkly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/launchdarkly/rate-limits/launchdarkly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/launchdarkly-rate-limits.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://launchdarkly.com/docs/home
- group: docs
  title: ''
  type: Documentation
  url: https://launchdarkly.com/docs/home
- group: docs
  title: ''
  type: APIReference
  url: https://launchdarkly.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://launchdarkly.com/docs/home/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.launchdarkly.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://launchdarkly.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.launchdarkly.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://launchdarkly.com/policies/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://launchdarkly.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://launchdarkly.com/blog/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/launchdarkly/ldcli
- group: auth
  href: https://artifacts.apis.io/launchdarkly/security/launchdarkly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/launchdarkly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/launchdarkly/security/launchdarkly-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/launchdarkly-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/launchdarkly/terms/launchdarkly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/launchdarkly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/launchdarkly/privacy/launchdarkly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/launchdarkly-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/launchdarkly/deprecation/launchdarkly-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/launchdarkly-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/launchdarkly/compliance/launchdarkly-compliance.yml
  title: ''
  type: Attestations
  url: compliance/launchdarkly-compliance.yml
- group: other
  href: https://artifacts.apis.io/launchdarkly/eligibility/launchdarkly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/launchdarkly-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/launchdarkly/ai-tooling
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/launchdarkly/experimental-agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/launchdarkly/launchdarkly-github-agent
created: 2024/04/14
description: LaunchDarkly is a feature management and runtime control platform. Development teams use it to wrap releases in feature flags, target variations at specific users, contexts, segments and environments, run experiments and guarded rollouts, and turn a change back off without shipping new code. The platform now extends the same targeting, approval and audit machinery to AI through AgentControl, where prompts, models, tools and agent graphs are versioned and rolled out as configs, and to observability through session replay, errors, logs and traces. LaunchDarkly publishes a 401-operation REST API, more than thirty SDKs across thirteen client-side, thirteen server-side and four edge runtimes, a self-hosted Relay Proxy, a CLI, and a hosted MCP server exposing 125 tools to AI clients. LaunchDarkly is operated by Catamorphic Co.
features:
- 'Developer free: unlimited flags, seats, 30 SDKs, 5K replays, 10M logs'
- 'Foundation: $12/mo per Service Connection + $10 per 1k client MAU'
- 'Enterprise custom: SAML/SCIM, custom roles, release automation'
- 'Guardian custom: release monitoring, auto rollback, guardrails'
- REST API for projects, environments, flags, segments
- Per-route rate limits + global 200 req/10s
- Server-side, client-side, mobile SDKs (30+ languages)
- Streaming SDK for real-time flag updates
- Webhooks for flag and audit events
- OAuth 2.0 + Personal API tokens + service accounts
- Experimentation with statistical analysis
- Code references (find flag usage in code)
- Workflows with scheduling and approvals (Enterprise)
- Release pipelines and progressive rollouts
- Observability (Errors + Logs + Traces + Replays)
- Galaxy AI features for flag governance
finops:
- has_sources: true
  method: derived
  name: LaunchDarkly Finops
  primary_unit: account
  service_category: ''
  slug: launchdarkly-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/launchdarkly.png
json_schemas:
- name: AccessToken
  property_count: 10
  slug: launchdarkly-accesstoken
- name: AccessTokenBody
  property_count: 5
  slug: launchdarkly-accesstokenbody
- name: AccessTokens
  property_count: 2
  slug: launchdarkly-accesstokens
- name: ApprovalRequest
  property_count: 6
  slug: launchdarkly-approvalrequest
- name: ApprovalRequestBody
  property_count: 4
  slug: launchdarkly-approvalrequestbody
- name: ApprovalRequests
  property_count: 2
  slug: launchdarkly-approvalrequests
- name: AuditLogEntries
  property_count: 2
  slug: launchdarkly-auditlogentries
- name: AuditLogEntry
  property_count: 9
  slug: launchdarkly-auditlogentry
- name: Clause
  property_count: 5
  slug: launchdarkly-clause
- name: CodeReferenceRepositories
  property_count: 1
  slug: launchdarkly-codereferencerepositories
- name: CustomRole
  property_count: 6
  slug: launchdarkly-customrole
- name: CustomRoleBody
  property_count: 4
  slug: launchdarkly-customrolebody
- name: CustomRoles
  property_count: 2
  slug: launchdarkly-customroles
- name: Environment
  property_count: 10
  slug: launchdarkly-environment
- name: EnvironmentBody
  property_count: 6
  slug: launchdarkly-environmentbody
- name: Environments
  property_count: 3
  slug: launchdarkly-environments
- name: EnvironmentStatus
  property_count: 8
  slug: launchdarkly-environmentstatus
- name: EvaluationContext
  property_count: 4
  slug: launchdarkly-evaluationcontext
- name: Experiment
  property_count: 7
  slug: launchdarkly-experiment
- name: ExperimentBody
  property_count: 4
  slug: launchdarkly-experimentbody
- name: Experiments
  property_count: 3
  slug: launchdarkly-experiments
- name: LaunchDarkly Feature Flag
  property_count: 14
  slug: launchdarkly-feature-flag
- name: FeatureFlag
  property_count: 12
  slug: launchdarkly-featureflag
- name: FeatureFlagBody
  property_count: 8
  slug: launchdarkly-featureflagbody
- name: FeatureFlags
  property_count: 3
  slug: launchdarkly-featureflags
- name: FlagData
  property_count: 2
  slug: launchdarkly-flagdata
- name: FlagEnvironment
  property_count: 10
  slug: launchdarkly-flagenvironment
- name: FlagEvaluation
  property_count: 6
  slug: launchdarkly-flagevaluation
- name: FlagEvaluations
  property_count: 0
  slug: launchdarkly-flagevaluations
- name: FlagTrigger
  property_count: 6
  slug: launchdarkly-flagtrigger
- name: FlagTriggerBody
  property_count: 2
  slug: launchdarkly-flagtriggerbody
- name: FlagTriggers
  property_count: 2
  slug: launchdarkly-flagtriggers
- name: IntegrationSubscriptions
  property_count: 1
  slug: launchdarkly-integrationsubscriptions
- name: Links
  property_count: 1
  slug: launchdarkly-links
- name: Member
  property_count: 8
  slug: launchdarkly-member
- name: MemberInviteBody
  property_count: 3
  slug: launchdarkly-memberinvitebody
- name: Members
  property_count: 3
  slug: launchdarkly-members
- name: MemberSummary
  property_count: 5
  slug: launchdarkly-membersummary
- name: Metric
  property_count: 8
  slug: launchdarkly-metric
- name: MetricBody
  property_count: 7
  slug: launchdarkly-metricbody
- name: Metrics
  property_count: 2
  slug: launchdarkly-metrics
- name: PatchOperation
  property_count: 2
  slug: launchdarkly-patchoperation
- name: Project
  property_count: 6
  slug: launchdarkly-project
- name: ProjectBody
  property_count: 4
  slug: launchdarkly-projectbody
- name: Projects
  property_count: 3
  slug: launchdarkly-projects
- name: RelayProxyConfig
  property_count: 8
  slug: launchdarkly-relayproxyconfig
- name: RelayProxyConfigBody
  property_count: 2
  slug: launchdarkly-relayproxyconfigbody
- name: RelayProxyConfigs
  property_count: 1
  slug: launchdarkly-relayproxyconfigs
- name: RelayProxyStatus
  property_count: 3
  slug: launchdarkly-relayproxystatus
- name: ReleasePipeline
  property_count: 5
  slug: launchdarkly-releasepipeline
- name: ReleasePipelineBody
  property_count: 4
  slug: launchdarkly-releasepipelinebody
- name: ReleasePipelines
  property_count: 1
  slug: launchdarkly-releasepipelines
- name: Rollout
  property_count: 3
  slug: launchdarkly-rollout
- name: Rule
  property_count: 5
  slug: launchdarkly-rule
- name: Segment
  property_count: 10
  slug: launchdarkly-segment
- name: SegmentBody
  property_count: 4
  slug: launchdarkly-segmentbody
- name: SegmentRule
  property_count: 4
  slug: launchdarkly-segmentrule
- name: Segments
  property_count: 3
  slug: launchdarkly-segments
- name: Statement
  property_count: 5
  slug: launchdarkly-statement
- name: TagCollection
  property_count: 2
  slug: launchdarkly-tagcollection
- name: Target
  property_count: 3
  slug: launchdarkly-target
- name: Team
  property_count: 7
  slug: launchdarkly-team
- name: TeamBody
  property_count: 5
  slug: launchdarkly-teambody
- name: Teams
  property_count: 3
  slug: launchdarkly-teams
- name: Variation
  property_count: 4
  slug: launchdarkly-variation
- name: LaunchDarkly Webhook Event
  property_count: 13
  slug: launchdarkly-webhook-event
- name: Webhook
  property_count: 8
  slug: launchdarkly-webhook
- name: WebhookBody
  property_count: 6
  slug: launchdarkly-webhookbody
- name: Webhooks
  property_count: 2
  slug: launchdarkly-webhooks
- name: Workflows
  property_count: 1
  slug: launchdarkly-workflows
json_structures:
- name: LaunchDarkly Structure
  property_count: 0
  slug: launchdarkly-structure
jsonld:
- class_count: 0
  name: Launchdarkly Context
  property_count: 15
  slug: launchdarkly-context
layout: provider
mcp_servers:
- description: LaunchDarkly operates a first-party hosted MCP server covering feature management, AgentControl and observability, and also publishes a local stdio server for the federal and EU instances where the ho
  name: LaunchDarkly MCP Server
  slug: launchdarkly-mcp-server
modified: '2026-08-27'
name: LaunchDarkly
nav: Providers
network: true
overview: 'LaunchDarkly publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 68 APIs, including Webhooks API, Access Tokens API, Account Members API, and 65 more. Tagged areas include Feature Flags, Feature Management, Experimentation, Observability, and Continuous Delivery.


  The LaunchDarkly catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  LaunchDarkly''s developer surface includes authentication, engineering blog, CLI, changelog, sandbox, documentation, API reference, and 51 more developer resources.'
plans:
- name: LaunchDarkly Plans Pricing
  plan_count: 4
  slug: launchdarkly-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 4
  name: LaunchDarkly Rate Limits
  slug: launchdarkly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: LaunchDarkly — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: launchdarkly-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: LaunchDarkly — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: launchdarkly-jsonschema-spectral-rules
scopes:
- name: LaunchDarkly Scopes
  scope_count: 4
  slug: launchdarkly-scopes
  summary_line: 4 scopes
score:
  band: exemplar
  composite: 85.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 77.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 85.03
  coverage:
    artifact_dirs: 46
    catalog_earned: 79.5
    catalog_earned_first_party: 24.0
    catalog_gap: 35.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 75.6
    developer_ergonomics: 80.8
    discoverability: 80.0
    operational_transparency: 90.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 85.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 57.6
      total: 66
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/launchdarkly/launchdarkly-2026-06-20T184335.png
security:
- kind: authentication
  name: LaunchDarkly Authentication
  slug: launchdarkly-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: LaunchDarkly Domain Security
  slug: launchdarkly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LaunchDarkly Vulnerability Disclosure
  slug: launchdarkly-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: LaunchDarkly Trust Center
  slug: launchdarkly-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, FedRAMP, GDPR
skill_count: 3
skills:
- name: launchdarkly-audit-and-clean-up-flags
  slug: launchdarkly-audit-and-clean-up-flags
  url: https://artifacts.apis.io/launchdarkly/skills/launchdarkly-audit-and-clean-up-flags.md
- name: launchdarkly-governed-flag-change
  slug: launchdarkly-governed-flag-change
  url: https://artifacts.apis.io/launchdarkly/skills/launchdarkly-governed-flag-change.md
- name: launchdarkly-ship-a-feature-flag
  slug: launchdarkly-ship-a-feature-flag
  url: https://artifacts.apis.io/launchdarkly/skills/launchdarkly-ship-a-feature-flag.md
slug: launchdarkly
tags:
- Feature Flags
- Feature Management
- Experimentation
- Observability
- Continuous Delivery
- DevOps
- AI Agents
- Release Management
- Developer Tools
- T1
website: https://www.launchdarkly.com/
---
