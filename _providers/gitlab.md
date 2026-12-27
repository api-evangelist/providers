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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1078
  human_in_the_loop: 47
  name: GitLab Agentic Access
  operation_count: 1960
  slug: gitlab-agentic-access
  summary_line: 1960 operations · 1078 acting · 47 human-in-the-loop
api_count: 14
apis:
- description: GitLab Orbit knowledge graph gRPC service (package orbit.v1, OrbitService) that serves the Orbit dashboard, MCP agents and the glab CLI; published in GitLab's own gitlabhq/orbit-knowledge-graph reposi
  name: GitLab Orbit gRPC API
  slug: gitlab-orbit-grpc-api
- description: 'GraphQL is a query language for APIs. You can use it to request the exact data you need, and therefore limit the number of requests you need. GraphQL data is arranged in types, so your client can use '
  name: GitLab GraphQL API
  slug: gitlab-graphql-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Applications API from GitLab — 2 operation(s) for applications.
  name: GitLab Applications API
  phrasing_intents:
  - id: postApiV4Applications
    intent: Register a new OAuth application
    question: How do I register an instance-wide OAuth app so I get a client ID and secret?
  - id: getApiV4Applications
    intent: List registered OAuth applications
    question: Which OAuth applications are registered on my GitLab instance?
  - id: deleteApiV4ApplicationsId
    intent: Delete an OAuth application
    question: How do I remove an OAuth application registered on the instance?
  phrasing_ops: 3
  slug: gitlab-applications-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  description: Endpoints for initiating OAuth authorization flows.
  name: GitLab Authorization API
  phrasing_intents:
  - id: authorizeOAuth
    intent: Start the OAuth authorization code flow
    question: How do I send a user to GitLab to approve my app's access?
  - id: authorizeDevice
    intent: Start a device authorization grant
    question: How do I sign in a CLI or TV app that can't open a browser?
  phrasing_ops: 2
  slug: gitlab-authorization-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Broadcast Messages API from GitLab — 2 operation(s) for broadcast messages.
  name: GitLab Broadcast Messages API
  phrasing_intents:
  - id: getApiV4BroadcastMessages
    intent: List all broadcast messages
    question: What announcement banners are configured on the instance?
  - id: postApiV4BroadcastMessages
    intent: Create a broadcast message
    question: How do I post a maintenance banner to all users of my GitLab instance?
  - id: getApiV4BroadcastMessagesId
    intent: Get a broadcast message
    question: How do I view one broadcast banner and its schedule?
  - id: putApiV4BroadcastMessagesId
    intent: Update a broadcast message
    question: How do I change the wording or end date of an existing announcement banner?
  - id: deleteApiV4BroadcastMessagesId
    intent: Delete a broadcast message
    question: How do I take down an announcement banner from my GitLab instance?
  phrasing_ops: 5
  slug: gitlab-broadcast-messages-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Groups API from GitLab — 6 operation(s) for groups.
  name: GitLab Groups API
  slug: gitlab-groups-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Metadata API from GitLab — 1 operation(s) for metadata.
  name: GitLab Metadata API
  phrasing_intents:
  - id: getApiV4Metadata
    intent: Get metadata about the GitLab instance
    question: What version and revision is this GitLab instance running?
  phrasing_ops: 1
  slug: gitlab-metadata-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Manage webhooks for a specific project.
  name: GitLab Project Webhooks API
  phrasing_intents:
  - id: listProjectWebhooks
    intent: List a project's webhooks
    question: Which webhooks are configured on my GitLab project?
  - id: addProjectWebhook
    intent: Add a webhook to a project
    question: How do I send a notification to my server whenever someone pushes to a project?
  - id: getProjectWebhook
    intent: Get a project webhook's configuration
    question: How do I check which events a specific webhook is subscribed to?
  - id: updateProjectWebhook
    intent: Update a project webhook
    question: How do I change the delivery URL of an existing project webhook?
  - id: deleteProjectWebhook
    intent: Delete a project webhook
    question: How do I stop a project webhook from receiving deliveries altogether?
  phrasing_ops: 5
  slug: gitlab-project-webhooks-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Projects API from GitLab — 17 operation(s) for projects.
  name: GitLab Projects API
  slug: gitlab-projects-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  description: Endpoints for exchanging, refreshing, and revoking OAuth tokens.
  name: GitLab Tokens API
  phrasing_intents:
  - id: exchangeToken
    intent: Exchange a code or refresh token for an access token
    question: How do I turn an OAuth authorization code into an access token?
  - id: revokeToken
    intent: Revoke an OAuth access or refresh token
    question: How do I invalidate an OAuth token when a user logs out?
  - id: getTokenInfo
    intent: Inspect the current OAuth token
    question: What scopes does my current OAuth token have?
  phrasing_ops: 3
  slug: gitlab-tokens-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  description: Endpoints for retrieving authenticated user information via OAuth.
  name: GitLab User Info API
  phrasing_intents:
  - id: getUserInfo
    intent: Get the signed-in user's OpenID profile
    question: How do I get the name and email of the user who signed in with OpenID Connect?
  phrasing_ops: 1
  slug: gitlab-user-info-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Manage custom headers and URL variables for webhooks.
  name: GitLab Webhook Configuration API
  phrasing_intents:
  - id: setWebhookCustomHeader
    intent: Set a custom header on a webhook
    question: How do I add an authorization header to every delivery from a project webhook?
  - id: deleteWebhookCustomHeader
    intent: Remove a custom header from a webhook
    question: How do I stop a webhook from sending one of its custom headers?
  - id: setWebhookUrlVariable
    intent: Set a URL variable on a webhook
    question: How do I keep a secret out of a webhook URL by using a URL variable?
  - id: deleteWebhookUrlVariable
    intent: Remove a URL variable from a webhook
    question: How do I delete a URL variable I no longer substitute into a webhook URL?
  phrasing_ops: 4
  slug: gitlab-webhook-configuration-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Access webhook delivery history and resend events.
  name: GitLab Webhook Events API
  phrasing_intents:
  - id: listProjectWebhookEvents
    intent: List recent deliveries of a project webhook
    question: How do I see what a webhook sent and what my server answered over the last week?
  - id: resendWebhookEvent
    intent: Resend a past webhook delivery
    question: How do I retry a webhook delivery that failed?
  - id: testProjectWebhook
    intent: Send a test payload to a webhook
    question: How do I check my webhook endpoint is reachable before real events arrive?
  phrasing_ops: 3
  slug: gitlab-webhook-events-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to interact with access requests for groups and projects.
  name: GitLab Access requests API
  phrasing_intents:
  - id: getApiV4GroupsIdAccessRequests
    intent: List pending access requests to a group
    question: Which users are waiting for group access?
  - id: postApiV4GroupsIdAccessRequests
    intent: Request access to a group
    question: How do I request access to a group?
  - id: putApiV4GroupsIdAccessRequestsUserIdApprove
    intent: Approve a pending group access request
    question: How do I approve someone's request to join a group?
  - id: deleteApiV4GroupsIdAccessRequestsUserId
    intent: Deny a pending group access request
    question: How do I reject someone's request to join a group?
  - id: getApiV4ProjectsIdAccessRequests
    intent: List pending access requests to a project
    question: Which users are waiting for project access?
  - id: postApiV4ProjectsIdAccessRequests
    intent: Request access to a project
    question: How do I request access to a project?
  - id: putApiV4ProjectsIdAccessRequestsUserIdApprove
    intent: Approve a pending project access request
    question: How do I approve someone's request to join a project?
  - id: deleteApiV4ProjectsIdAccessRequestsUserId
    intent: Deny a pending project access request
    question: How do I reject someone's request to join a project?
  phrasing_ops: 8
  slug: gitlab-access-requests-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: 'Use this API to interact with access tokens including: - [Personal access tokens](https://docs.gitlab.com/user/profile/personal_access_tokens/). - [Group access tokens](https://docs.gitlab.com/user/gr'
  name: GitLab Access tokens API
  phrasing_intents:
  - id: getApiV4UsersUserIdImpersonationTokens
    intent: List impersonation tokens for a user
    question: Which impersonation tokens exist for a user?
  - id: postApiV4UsersUserIdImpersonationTokens
    intent: Create an impersonation token for a user
    question: How do I create an impersonation token for a user?
  - id: getApiV4UsersUserIdImpersonationTokensImpersonationTokenId
    intent: Get an impersonation token
    question: How do I look up an impersonation token for a user?
  - id: deleteApiV4UsersUserIdImpersonationTokensImpersonationTokenId
    intent: Revoke an impersonation token
    question: How do I revoke an impersonation token so someone can't impersonate a user?
  - id: postApiV4UsersUserIdPersonalAccessTokens
    intent: Create a personal access token for a user
    question: How do I create a personal access token for a user?
  - id: postApiV4UserPersonalAccessTokens
    intent: Create a personal access token for the current user
    question: How do I create a personal access token for my own account?
  - id: getApiV4ProjectsIdServiceAccountsUserIdPersonalAccessTokens
    intent: List a project service account's personal access tokens
    question: Which personal access tokens exist for a project service account?
  - id: postApiV4ProjectsIdServiceAccountsUserIdPersonalAccessTokens
    intent: Create a service account token
    question: How do I create a personal access token for a project service account?
  phrasing_ops: 34
  slug: gitlab-access-tokens-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to administer the ActiveContext indexing infrastructure, including its connections, collection options, the namespaces enabled for code indexing, and the dead queue. These endpoints requi
  name: GitLab Active context API
  phrasing_intents:
  - id: getApiV4AdminActiveContextConnections
    intent: List ActiveContext connections
    question: Which ActiveContext connections are configured on my instance?
  - id: putApiV4AdminActiveContextConnectionsActivate
    intent: Activate an ActiveContext connection
    question: How do I switch which ActiveContext connection is active?
  - id: putApiV4AdminActiveContextConnectionsDeactivate
    intent: Deactivate an ActiveContext connection
    question: How do I deactivate the currently active ActiveContext connection?
  - id: putApiV4AdminActiveContextCollectionsId
    intent: Change a collection's queue settings
    question: How do I change how many queue shards a collection uses?
  - id: deleteApiV4AdminActiveContextDeadQueue
    intent: Clear the ActiveContext dead queue
    question: How do I clear all items from the ActiveContext dead queue?
  - id: postApiV4AdminActiveContextDeadQueueReplay
    intent: Replay dead queue items into another queue
    question: How do I replay dead queue items into a retry queue?
  - id: putApiV4AdminActiveContextCodeEnabledNamespaces
    intent: Transition a namespace's indexing state
    question: How do I move an enabled namespace's indexing state to pending?
  phrasing_ops: 7
  slug: gitlab-active-context-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to retrieve, create, and update the [subscription add-on](https://docs.gitlab.com/subscriptions/subscription-add-ons/) purchases of a namespace.
  name: GitLab Add on purchases API
  phrasing_intents:
  - id: postApiV4NamespacesIdSubscriptionAddOnPurchaseAddOnName
    intent: Create an add-on purchase for a namespace
    question: How do I buy an add-on for a group or project?
  - id: getApiV4NamespacesIdSubscriptionAddOnPurchaseAddOnName
    intent: Get an add-on purchase for a namespace
    question: How do I check when an add-on purchase for my group expires?
  - id: putApiV4NamespacesIdSubscriptionAddOnPurchaseAddOnName
    intent: Update an add-on purchase for a namespace
    question: How do I change the expiry date of an existing add-on purchase?
  phrasing_ops: 3
  slug: gitlab-add-on-purchases-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to control what percentage of namespaces are indexed for [advanced search](https://docs.gitlab.com/integration/advanced_search/elasticsearch/), rolling indexing forward or back.
  name: GitLab Advanced search rollout API
  phrasing_intents:
  - id: putApiV4ElasticsearchIndexedNamespacesRollout
    intent: Roll out Elasticsearch indexing to namespaces
    question: How do I increase the percentage of namespaces indexed by Elasticsearch?
  - id: putApiV4ElasticsearchIndexedNamespacesRollback
    intent: Roll back Elasticsearch indexing of namespaces
    question: How do I reduce the number of namespaces indexed by Elasticsearch?
  phrasing_ops: 2
  slug: gitlab-advanced-search-rollout-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to retrieve the [GitLab agents for Kubernetes](https://docs.gitlab.com/user/clusters/agent/) that a CI/CD job is authorized to access.
  name: GitLab Agents API
  phrasing_intents:
  - id: getApiV4JobAllowedAgents
    intent: List Kubernetes agents allowed for a job
    question: Which GitLab agents for Kubernetes can a job token reach?
  phrasing_ops: 1
  slug: gitlab-agents-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to ai agent audit events.
  name: GitLab Ai agent audit events API
  phrasing_intents:
  - id: postApiV4ProjectsIdAiAgentAuditEvents
    intent: Ingest external agent audit events
    question: How do I send external agent audit events for a project?
  phrasing_ops: 1
  slug: gitlab-ai-agent-audit-events-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: 'Use this API to register an external agent identity for a project, so that agent sessions can be attributed to a user and a machine. Registration returns the existing record if one already exists, or '
  name: GitLab Ai agent identities API
  phrasing_intents:
  - id: postApiV4ProjectsIdAiAgentIdentities
    intent: Register an external agent identity
    question: How do I register an AI agent identity for my project?
  phrasing_ops: 1
  slug: gitlab-ai-agent-identities-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to ai agent sessions.
  name: GitLab Ai agent sessions API
  phrasing_intents:
  - id: postApiV4ProjectsIdAiAgentSessions
    intent: Start an external agent session in a project
    question: How do I start an AI agent session in a project?
  - id: getApiV4ProjectsIdAiAgentSessions
    intent: List a project's external agent sessions
    question: Which AI agent sessions have run in my project?
  - id: patchApiV4ProjectsIdAiAgentSessionsSessionId
    intent: Complete or fail an external agent session
    question: How do I mark an external agent session as completed or failed?
  phrasing_ops: 3
  slug: gitlab-ai-agent-sessions-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to interact with metric images for [alerts](https://docs.gitlab.com/operations/incident_management/alerts/). Additional endpoints are available with the [GraphQL API](https://docs.gitlab.
  name: GitLab Alert management API
  phrasing_intents:
  - id: postApiV4ProjectsIdAlertManagementAlertsAlertIidMetricImagesAuthorize
    intent: Authorize a metric image upload for an alert
    question: How do I get a pre-upload token for a metric image on an alert?
  - id: postApiV4ProjectsIdAlertManagementAlertsAlertIidMetricImages
    intent: Upload a metric image to an alert
    question: How do I attach a graph image to an alert?
  - id: getApiV4ProjectsIdAlertManagementAlertsAlertIidMetricImages
    intent: List metric images on an alert
    question: Which metric images are attached to an alert?
  - id: putApiV4ProjectsIdAlertManagementAlertsAlertIidMetricImagesMetricImageId
    intent: Update a metric image on an alert
    question: Can I change the link text on an existing metric image?
  - id: deleteApiV4ProjectsIdAlertManagementAlertsAlertIidMetricImagesMetricImageId
    intent: Delete a metric image from an alert
    question: How do I remove a graph image from an alert?
  phrasing_ops: 5
  slug: gitlab-alert-management-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to retrieve analytics about a group's activity, a project's deployment frequency, and product analytics data. For more information about the group metrics, see [group activity analytics](
  name: GitLab Analytics API
  phrasing_intents:
  - id: getApiV4ProjectsIdAnalyticsDeploymentFrequency
    intent: Get a project's deployment frequency
    question: How often does a project deploy to a given environment?
  - id: getApiV4AnalyticsGroupActivityIssuesCount
    intent: Count issues created in a group
    question: How many new issues has a group created recently?
  - id: getApiV4AnalyticsGroupActivityMergeRequestsCount
    intent: Count merge requests created in a group
    question: How many new merge requests has a group created recently?
  - id: getApiV4AnalyticsGroupActivityNewMembersCount
    intent: Count members added to a group
    question: How many new members has a group added recently?
  phrasing_ops: 4
  slug: gitlab-analytics-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Use this API to manage the [merge request approval rules](https://docs.gitlab.com/user/project/merge_requests/approvals/rules/) defined for a project or a group, where the rules of a group apply to th
  name: GitLab Approval rules API
  phrasing_intents:
  - id: getApiV4ProjectsIdApprovalSettings
    intent: Get a project's approval settings
    question: What approval rules are configured on a project?
  - id: postApiV4ProjectsIdApprovalSettingsRules
    intent: Create a merge request approval rule
    question: How do I require several people to approve merge requests in a project?
  - id: putApiV4ProjectsIdApprovalSettingsRulesApprovalRuleId
    intent: Update a project approval rule
    question: Can I change the number of approvals required on an existing rule?
  - id: deleteApiV4ProjectsIdApprovalSettingsRulesApprovalRuleId
    intent: Delete a project approval rule
    question: How do I remove an approval rule from a project?
  - id: getApiV4GroupsIdApprovalRules
    intent: List a group's approval rules
    question: Which approval rules exist at the group level?
  - id: postApiV4GroupsIdApprovalRules
    intent: Create a group approval rule
    question: How do I require approvals from specific users at the group level?
  - id: putApiV4GroupsIdApprovalRulesApprovalRuleId
    intent: Update a group approval rule
    question: Can I rename a group approval rule?
  - id: getApiV4ProjectsIdApprovalRules
    intent: List a project's approval rules
    question: What approval rules are set on a project?
  phrasing_ops: 12
  slug: gitlab-approval-rules-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to retrieve and download [provenance attestations](https://docs.gitlab.com/ci/pipeline_security/slsa/level_3/provenance_v1/) for a project. > [!note] > The availability of these endpoints
  name: GitLab Attestations API
  phrasing_intents:
  - id: getApiV4ProjectsIdAttestationsSubjectDigest
    intent: List attestation records for an artifact
    question: Which attestation records exist for a given artifact hash in my project?
  - id: getApiV4ProjectsIdAttestationsAttestationIidDownload
    intent: Download an attestation bundle
    question: How do I download the attestation bundle for an artifact?
  phrasing_ops: 2
  slug: gitlab-attestations-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to list and retrieve the [audit events](https://docs.gitlab.com/user/compliance/audit_events/) recorded for an instance or a group.
  name: GitLab Audit events API
  phrasing_intents:
  - id: getApiV4AuditEvents
    intent: List instance audit events
    question: Who changed settings on my GitLab instance and when?
  - id: getApiV4AuditEventsId
    intent: Get an instance audit event
    question: What exactly happened in a specific instance audit event?
  - id: getApiV4GroupsIdAuditEvents
    intent: List a group's audit events
    question: Who changed settings in one of my groups?
  phrasing_ops: 3
  slug: gitlab-audit-events-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to authn.
  name: GitLab Authn API
  phrasing_intents:
  - id: getApiV4IamUserinfo
    intent: Get OIDC claims for an IAM token
    question: Which OIDC claims does my IAM token carry?
  phrasing_ops: 1
  slug: gitlab-authn-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to retrieve and upload avatars for [users](https://docs.gitlab.com/user/profile/), [groups](https://docs.gitlab.com/user/group/), and [projects](https://docs.gitlab.com/user/project/).
  name: GitLab Avatars API
  phrasing_intents:
  - id: putApiV4UserAvatar
    intent: Upload an avatar for the current user
    question: How do I upload a new profile picture for myself?
  - id: getApiV4ProjectsIdAvatar
    intent: Download a project's avatar
    question: Can I download the logo image of a public project?
  - id: getApiV4GroupsIdAvatar
    intent: Download a group's avatar
    question: Can I download the logo image of a public group?
  - id: getApiV4Avatar
    intent: Get a user's Gravatar URL
    question: How do I get the Gravatar URL for a user's email?
  phrasing_ops: 4
  slug: gitlab-avatars-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [emoji reactions](https://docs.gitlab.com/user/emoji_reactions/). GitLab objects that accept emoji reactions are called awardables. You can react with emoji on the following res
  name: GitLab Award emoji API
  phrasing_intents:
  - id: getApiV4ProjectsIdIssuesIssueIidAwardEmoji
    intent: List emoji reactions on an issue
    question: Which emoji reactions have been left on an issue?
  - id: postApiV4ProjectsIdIssuesIssueIidAwardEmoji
    intent: React to an issue with an emoji
    question: How do I like an issue with an emoji?
  - id: getApiV4ProjectsIdIssuesIssueIidAwardEmojiAwardId
    intent: Get one emoji reaction on an issue
    question: Who reacted with a particular emoji on an issue?
  - id: deleteApiV4ProjectsIdIssuesIssueIidAwardEmojiAwardId
    intent: Remove an emoji reaction from an issue
    question: How do I take back an emoji reaction I left on an issue?
  - id: getApiV4ProjectsIdIssuesIssueIidNotesNoteIdAwardEmoji
    intent: List emoji reactions on an issue comment
    question: Which emoji reactions have been left on a comment on an issue?
  - id: postApiV4ProjectsIdIssuesIssueIidNotesNoteIdAwardEmoji
    intent: React to an issue comment with an emoji
    question: How do I react to a comment on an issue with an emoji?
  - id: getApiV4ProjectsIdIssuesIssueIidNotesNoteIdAwardEmojiAwardId
    intent: Get an emoji reaction on an issue comment
    question: Which emoji reaction was given to a comment on an issue?
  - id: deleteApiV4ProjectsIdIssuesIssueIidNotesNoteIdAwardEmojiAwardId
    intent: Remove an emoji reaction from an issue comment
    question: How do I take back the thumbs-up someone left on an issue comment?
  phrasing_ops: 32
  slug: gitlab-award-emoji-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: 'Use this API to manage badges for [projects](https://docs.gitlab.com/user/project/badges/) and [groups](https://docs.gitlab.com/user/project/badges/#group-badges). ## Placeholders Badges support place'
  name: GitLab Badges API
  phrasing_intents:
  - id: getApiV4GroupsIdBadges
    intent: List badges for a group
    question: What badges are shown on a group's overview page?
  - id: postApiV4GroupsIdBadges
    intent: Add a badge to a group
    question: How do I add a custom badge to a group?
  - id: getApiV4GroupsIdBadgesRender
    intent: Preview a group badge before adding it
    question: How do I see what a group badge will look like before I add it?
  - id: getApiV4GroupsIdBadgesBadgeId
    intent: Get one badge on a group
    question: What URL and image does a specific group badge use?
  - id: putApiV4GroupsIdBadgesBadgeId
    intent: Update a badge on a group
    question: How do I change the image of a badge already on a group?
  - id: deleteApiV4GroupsIdBadgesBadgeId
    intent: Remove a badge from a group
    question: How do I remove a badge from a group?
  - id: getApiV4ProjectsIdBadges
    intent: List badges for a project
    question: Which badges appear on a project's README?
  - id: postApiV4ProjectsIdBadges
    intent: Add a badge to a project
    question: How do I add a build status badge to a project?
  phrasing_ops: 12
  slug: gitlab-badges-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to list, retrieve, pause, and resume the [batched background migrations](https://docs.gitlab.com/update/background_migrations/) running on an instance. These endpoints require administrat
  name: GitLab Batched background migrations API
  phrasing_intents:
  - id: getApiV4AdminBatchedBackgroundMigrationsId
    intent: Get a batched background migration
    question: What progress has a background migration made on a given database?
  - id: getApiV4AdminBatchedBackgroundMigrations
    intent: List batched background migrations
    question: Which background migrations are running on a particular database?
  - id: putApiV4AdminBatchedBackgroundMigrationsIdResume
    intent: Resume a paused background migration
    question: How do I restart a background migration that was paused?
  - id: putApiV4AdminBatchedBackgroundMigrationsIdPause
    intent: Pause a background migration
    question: Can I temporarily stop a background migration that is still running?
  phrasing_ops: 4
  slug: gitlab-batched-background-migrations-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to list, retrieve, restart, and stop the batched background operations running on an instance. These endpoints require administrator access to the instance.
  name: GitLab Batched background operations API
  phrasing_intents:
  - id: getApiV4AdminBatchedBackgroundOperations
    intent: List batched background operations
    question: Which long-running background jobs are currently running across my GitLab instance?
  - id: getApiV4AdminBatchedBackgroundOperationsId
    intent: Get a batched background operation
    question: What is the status of one batched background operation?
  - id: putApiV4AdminBatchedBackgroundOperationsIdStop
    intent: Stop a batched background operation
    question: How do I cancel a background job that is taking too long?
  - id: putApiV4AdminBatchedBackgroundOperationsIdRestart
    intent: Restart a batched background operation
    question: Can I restart a background job that failed?
  phrasing_ops: 4
  slug: gitlab-batched-background-operations-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Use this API to manage [issue boards](https://docs.gitlab.com/user/project/issue_board/) and their lists, for both projects and [groups](https://docs.gitlab.com/user/project/issue_board/#group-issue-b
  name: GitLab Boards API
  phrasing_intents:
  - id: postApiV4GroupsIdBoards
    intent: Create a group issue board
    question: How do I create a new issue board for a group?
  - id: getApiV4GroupsIdBoards
    intent: List a group's issue boards
    question: What issue boards exist in a group?
  - id: deleteApiV4GroupsIdBoardsBoardId
    intent: Delete a group issue board
    question: How do I remove an issue board from a group?
  - id: getApiV4GroupsIdBoardsBoardId
    intent: Get a group issue board
    question: What are the settings of one group issue board?
  - id: putApiV4GroupsIdBoardsBoardId
    intent: Update a group issue board
    question: How do I hide the Open or Closed list on a group board?
  - id: getApiV4GroupsIdBoardsBoardIdLists
    intent: List a group board's lists
    question: Which lists are on a group issue board?
  - id: postApiV4GroupsIdBoardsBoardIdLists
    intent: Add a list to a group board
    question: How do I add a label-based list to a group issue board?
  - id: getApiV4GroupsIdBoardsBoardIdListsListId
    intent: Get a group board list
    question: What label or milestone does one group board list show?
  phrasing_ops: 20
  slug: gitlab-boards-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 1
  description: Use this API to manage [Git branches](https://docs.gitlab.com/user/project/repository/branches/). To change the branch protections configured for a project, use the [protected branches API](https://do
  name: GitLab Branches API
  phrasing_intents:
  - id: getApiV4ProjectsIdRepositoryBranches
    intent: List a project's branches
    question: Which branches exist in my GitLab project?
  - id: postApiV4ProjectsIdRepositoryBranches
    intent: Create a branch
    question: How do I create a new branch in a project?
  - id: headApiV4ProjectsIdRepositoryBranchesBranch
    intent: Check if a branch exists
    question: Does a branch exist in my project without fetching it?
  - id: getApiV4ProjectsIdRepositoryBranchesBranch
    intent: Get a branch's details
    question: What are the details of a specific branch?
  - id: deleteApiV4ProjectsIdRepositoryBranchesBranch
    intent: Delete a branch
    question: How do I delete a branch I no longer need?
  - id: putApiV4ProjectsIdRepositoryBranchesBranchProtect
    intent: Protect a branch
    question: How do I protect a branch so only maintainers can push to it?
  - id: putApiV4ProjectsIdRepositoryBranchesBranchUnprotect
    intent: Unprotect a branch
    question: How do I remove protection from a branch?
  - id: deleteApiV4ProjectsIdRepositoryMergedBranches
    intent: Delete merged branches
    question: How do I clean up branches that have been merged into the default branch?
  phrasing_ops: 8
  slug: gitlab-branches-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to publish a release of a component project to the [CI/CD catalog](https://docs.gitlab.com/ci/components/). This endpoint is intended for CLI tooling and must be authenticated with a [job
  name: GitLab CI catalog API
  phrasing_intents:
  - id: postApiV4ProjectsIdCatalogPublish
    intent: Publish a component release to the CI/CD catalog
    question: How do I publish a new release of a component project to the CI/CD catalog?
  phrasing_ops: 1
  slug: gitlab-ci-catalog-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Use this API to interact with [CI/CD jobs](https://docs.gitlab.com/ci/jobs/).
  name: GitLab CI jobs API
  phrasing_intents:
  - id: getApiV4ProjectsIdJobs
    intent: List a project's CI jobs
    question: Which jobs have run in my project?
  - id: getApiV4ProjectsIdJobsJobId
    intent: Get one CI job
    question: What is the status of a specific job?
  - id: getApiV4ProjectsIdJobsJobIdTrace
    intent: Get a job's log trace
    question: Where do I read the log output of a finished job?
  - id: postApiV4ProjectsIdJobsJobIdCancel
    intent: Cancel a running CI job
    question: How do I stop a job that is still running?
  - id: postApiV4ProjectsIdJobsJobIdRetry
    intent: Retry a failed CI job
    question: Can I rerun a job that failed?
  - id: postApiV4ProjectsIdJobsJobIdErase
    intent: Erase a job's artifacts and log
    question: How do I delete a job's artifacts and log?
  - id: postApiV4ProjectsIdJobsJobIdPlay
    intent: Run a manual CI job
    question: How do I trigger a manual job?
  - id: getApiV4Job
    intent: Get a job from a job token
    question: Can I look up a job by its job token?
  phrasing_ops: 8
  slug: gitlab-ci-jobs-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: 'Use this API to [validate a GitLab CI/CD configuration](https://docs.gitlab.com/ci/yaml/lint/). These endpoints take JSON-encoded YAML content. To preserve the formatting of your CI/CD configuration, '
  name: GitLab CI lint API
  phrasing_intents:
  - id: getApiV4ProjectsIdCiLint
    intent: Lint the project's CI/CD config
    question: Is the .gitlab-ci.yml in my project valid?
  - id: postApiV4ProjectsIdCiLint
    intent: Validate a provided CI/CD config
    question: Can I check a new .gitlab-ci.yml before committing it?
  phrasing_ops: 2
  slug: gitlab-ci-lint-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: '> [!warning] > These endpoints are [deprecated](https://gitlab.com/gitlab-org/gitlab/-/issues/515371) and were used > only by the GitLab subscription portal. Use this API to record a purchase of [comp'
  name: GitLab CI minutes API
  phrasing_intents:
  - id: postApiV4NamespacesIdMinutes
    intent: Purchase additional compute minutes for a namespace
    question: How do I buy more CI/CD compute minutes for a group or project?
  - id: patchApiV4NamespacesIdMinutesMoveTargetId
    intent: Move purchased compute minutes to another namespace
    question: Can I move my leftover compute minutes to a different group?
  phrasing_ops: 2
  slug: gitlab-ci-minutes-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to interact with [resource groups](https://docs.gitlab.com/ci/resource_groups/).
  name: GitLab CI resource groups API
  phrasing_intents:
  - id: getApiV4ProjectsIdResourceGroups
    intent: List a project's resource groups
    question: Which resource groups are defined in my project?
  - id: getApiV4ProjectsIdResourceGroupsKey
    intent: Get a resource group
    question: What are the properties of one resource group?
  - id: putApiV4ProjectsIdResourceGroupsKey
    intent: Update a resource group
    question: Can I change the process mode of a resource group?
  - id: getApiV4ProjectsIdResourceGroupsKeyCurrentJob
    intent: Get the job a resource group is running
    question: Which job is currently using a resource group?
  - id: getApiV4ProjectsIdResourceGroupsKeyUpcomingJobs
    intent: List upcoming jobs for a resource group
    question: Which jobs are queued to run on a resource group?
  phrasing_ops: 5
  slug: gitlab-ci-resource-groups-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: '> [!warning] > Registering a runner with a registration token is > [deprecated](https://gitlab.com/gitlab-org/gitlab/-/issues/380872) and disabled by default in > GitLab 17.0 and later. Use this API t'
  name: GitLab CI runners API
  phrasing_intents:
  - id: postApiV4Runners
    intent: Register a shared runner
    question: How do I register a shared runner with a registration token?
  - id: deleteApiV4Runners
    intent: Deregister a runner
    question: How do I deregister a runner from the instance?
  - id: deleteApiV4RunnersManagers
    intent: Deregister a runner manager
    question: How do I deregister a runner manager?
  - id: postApiV4RunnersVerify
    intent: Verify a runner's authentication
    question: Can I check that a runner's token is still valid?
  - id: postApiV4RunnersResetAuthenticationToken
    intent: Reset a runner's authentication token
    question: How do I rotate a runner's registration token?
  - id: getApiV4RunnersRouterDiscovery
    intent: Discover the job router for a runner
    question: Where does a runner send its job requests?
  phrasing_ops: 6
  slug: gitlab-ci-runners-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to [trigger pipelines](https://docs.gitlab.com/ci/triggers/).
  name: GitLab CI triggers API
  phrasing_intents:
  - id: postApiV4ProjectsIdTriggerPipeline
    intent: Trigger a pipeline with a token
    question: How do I kick off a pipeline using a trigger token?
  - id: postApiV4ProjectsIdRefRefTriggerPipeline
    intent: Trigger a pipeline on a branch or tag
    question: Can I trigger a pipeline on a specific branch or tag?
  - id: getApiV4ProjectsIdTriggers
    intent: List a project's trigger tokens
    question: Which trigger tokens exist for my project?
  - id: postApiV4ProjectsIdTriggers
    intent: Create a trigger token
    question: How do I create a new pipeline trigger token?
  - id: getApiV4ProjectsIdTriggersTriggerId
    intent: Get a trigger token
    question: What variables and expiry does a specific trigger token have?
  - id: putApiV4ProjectsIdTriggersTriggerId
    intent: Update a trigger token
    question: Can I rename a trigger token?
  - id: deleteApiV4ProjectsIdTriggersTriggerId
    intent: Delete a trigger token
    question: How do I revoke a trigger token?
  phrasing_ops: 7
  slug: gitlab-ci-triggers-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage CI/CD variables for a [project](https://docs.gitlab.com/ci/variables/#for-a-project), a [group](https://docs.gitlab.com/ci/variables/#for-a-group), or an [instance](https://docs
  name: GitLab CI variables API
  phrasing_intents:
  - id: getApiV4GroupsIdVariables
    intent: List a group's CI variables
    question: What CI variables are set on a group?
  - id: postApiV4GroupsIdVariables
    intent: Create a group CI variable
    question: How do I add a CI variable to a group?
  - id: getApiV4GroupsIdVariablesKey
    intent: Get one group variable
    question: What value does a specific group variable hold?
  - id: putApiV4GroupsIdVariablesKey
    intent: Update a group variable
    question: How do I change the value of a group variable?
  - id: deleteApiV4GroupsIdVariablesKey
    intent: Delete a group variable
    question: How do I remove a variable from a group?
  - id: getApiV4ProjectsIdVariables
    intent: List a project's CI variables
    question: Which CI variables are defined in a project?
  - id: postApiV4ProjectsIdVariables
    intent: Create a project variable
    question: How do I add a CI variable to a project?
  - id: getApiV4ProjectsIdVariablesKey
    intent: Get one project variable
    question: What value does a specific project variable have?
  phrasing_ops: 15
  slug: gitlab-ci-variables-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to interact with the [GitLab agent for Kubernetes](https://docs.gitlab.com/user/clusters/agent/).
  name: GitLab Cluster agents API
  phrasing_intents:
  - id: getApiV4ProjectsIdClusterAgentsAgentIdUrlConfigurations
    intent: List an agent's URL configurations
    question: Which URLs is my cluster agent configured to reach?
  - id: postApiV4ProjectsIdClusterAgentsAgentIdUrlConfigurations
    intent: Set an agent's URL configuration
    question: How do I tell a cluster agent which URL to use?
  - id: getApiV4ProjectsIdClusterAgentsAgentIdUrlConfigurationsUrlConfigurationId
    intent: Get one agent URL configuration
    question: What URL and TLS host does a specific agent configuration use?
  - id: deleteApiV4ProjectsIdClusterAgentsAgentIdUrlConfigurationsUrlConfigurationId
    intent: Delete an agent URL configuration
    question: How do I remove a URL configuration from an agent?
  - id: getApiV4ProjectsIdClusterAgents
    intent: List a project's cluster agents
    question: Which cluster agents are registered to my project?
  - id: postApiV4ProjectsIdClusterAgents
    intent: Create a cluster agent
    question: How do I register a new cluster agent for my project?
  - id: getApiV4ProjectsIdClusterAgentsAgentId
    intent: Get a cluster agent's details
    question: What details are stored for a specific cluster agent?
  - id: deleteApiV4ProjectsIdClusterAgentsAgentId
    intent: Delete a cluster agent
    question: How do I unregister a cluster agent from my project?
  phrasing_ops: 12
  slug: gitlab-cluster-agents-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: '> [!warning] > These certificate-based cluster endpoints are [deprecated](https://gitlab.com/groups/gitlab-org/configure/-/work_items/8). Use this API to manage and discover the certificate-based Kube'
  name: GitLab Clusters API
  phrasing_intents:
  - id: getApiV4ProjectsIdClusters
    intent: List a project's clusters
    question: Which Kubernetes clusters are connected to my project?
  - id: getApiV4ProjectsIdClustersClusterId
    intent: Get one cluster in a project
    question: How do I look up a single cluster in a project?
  - id: putApiV4ProjectsIdClustersClusterId
    intent: Update a project cluster
    question: Can I rename or re-enable a cluster already in a project?
  - id: deleteApiV4ProjectsIdClustersClusterId
    intent: Remove a cluster from a project
    question: How do I disconnect a cluster from a project without deleting its resources?
  - id: postApiV4ProjectsIdClustersUser
    intent: Add a cluster to a project
    question: How do I connect an existing Kubernetes cluster to a project?
  - id: getApiV4GroupsIdClusters
    intent: List a group's clusters
    question: Which clusters are attached to a group?
  - id: getApiV4GroupsIdClustersClusterId
    intent: Get one cluster in a group
    question: How do I look up a single cluster in a group?
  - id: putApiV4GroupsIdClustersClusterId
    intent: Update a group cluster
    question: Can I rename or re-enable a cluster already in a group?
  phrasing_ops: 16
  slug: gitlab-clusters-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to retrieve [code review analytics](https://docs.gitlab.com/user/analytics/code_review_analytics/) for a project.
  name: GitLab Code review analytics API
  phrasing_intents:
  - id: getApiV4AnalyticsCodeReview
    intent: Get code review analytics for a project
    question: How many merge requests in a project have been reviewed?
  phrasing_ops: 1
  slug: gitlab-code-review-analytics-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to administer the [Zoekt](https://docs.gitlab.com/integration/zoekt/) nodes that power [exact code search](https://docs.gitlab.com/user/search/exact_code_search/), including which namespa
  name: GitLab Code search API
  phrasing_intents:
  - id: putApiV4AdminZoektProjectsProjectIdIndex
    intent: Trigger Zoekt indexing for a project
    question: How do I make a project searchable with Zoekt?
  - id: patchApiV4AdminZoektNamespacesId
    intent: Override the Zoekt replica count for a namespace
    question: Can I change how many copies of a namespace's index a Zoekt node keeps?
  - id: getApiV4AdminZoektShards
    intent: List all Zoekt search nodes
    question: Which Zoekt search nodes are available in my instance?
  - id: getApiV4AdminZoektShardsNodeIdIndexedNamespaces
    intent: List namespaces indexed by a node
    question: Which namespaces does a particular Zoekt node index?
  - id: putApiV4AdminZoektShardsNodeIdIndexedNamespacesNamespaceId
    intent: Add a namespace to a Zoekt node
    question: How do I assign a namespace to a specific Zoekt node for indexing?
  - id: deleteApiV4AdminZoektShardsNodeIdIndexedNamespacesNamespaceId
    intent: Remove a namespace from a Zoekt node
    question: How do I stop a Zoekt node from indexing a namespace?
  phrasing_ops: 6
  slug: gitlab-code-search-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to Code Suggestions.
  name: GitLab Code Suggestions API
  phrasing_intents:
  - id: postApiV4CodeSuggestionsCompletions
    intent: Generate AI code completions
    question: How do I get AI-generated code suggestions for a file?
  - id: postApiV4CodeSuggestionsDirectAccess
    intent: Get direct access details for the AI Gateway
    question: Where do IDEs connect to send code suggestion requests directly?
  - id: postApiV4CodeSuggestionsEnabled
    intent: Check if Code Suggestions are enabled
    question: Is Code Suggestions enabled for this project?
  - id: postApiV4CodeSuggestionsConnectionDetails
    intent: Get connection details for telemetry
    question: What application ID and access token does my IDE need for telemetry?
  phrasing_ops: 4
  slug: gitlab-code-suggestions-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to list the statuses recorded against a [commit](https://docs.gitlab.com/user/project/repository/commits/), and to add or update the status that an external [CI/CD job](https://docs.gitla
  name: GitLab Commit statuses API
  phrasing_intents:
  - id: getApiV4ProjectsIdRepositoryCommitsShaStatuses
    intent: List a commit's CI statuses
    question: What CI statuses have been reported for a commit?
  - id: postApiV4ProjectsIdStatusesSha
    intent: Set a commit's CI status
    question: How do I report a job's status back to a commit?
  phrasing_ops: 2
  slug: gitlab-commit-statuses-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 1
  description: Use this API to manage [Git commits](https://docs.gitlab.com/user/project/repository/commits/).
  name: GitLab Commits API
  phrasing_intents:
  - id: getApiV4ProjectsIdRepositoryCommits
    intent: List commits in a project
    question: How do I list every commit in a GitLab repository?
  - id: postApiV4ProjectsIdRepositoryCommits
    intent: Create a commit in a project
    question: How do I commit a new file to a project through the API?
  - id: getApiV4ProjectsIdRepositoryCommitsSha
    intent: Get a commit by SHA
    question: How do I view the details of one commit in a project?
  - id: getApiV4ProjectsIdRepositoryCommitsShaDiff
    intent: Get a commit's diff
    question: How do I see the file changes in a single commit?
  - id: getApiV4ProjectsIdRepositoryCommitsShaComments
    intent: List comments on a commit
    question: How do I see all the comments left on a commit?
  - id: postApiV4ProjectsIdRepositoryCommitsShaComments
    intent: Comment on a line of a commit
    question: How do I leave a comment on a specific line of a commit?
  - id: getApiV4ProjectsIdRepositoryCommitsShaSequence
    intent: Get the commit sequence for a commit
    question: How do I see the commit history leading up to a specific commit?
  - id: postApiV4ProjectsIdRepositoryCommitsShaCherryPick
    intent: Cherry-pick a commit to a branch
    question: How do I copy a single commit onto a different branch?
  phrasing_ops: 12
  slug: gitlab-commits-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: 'Use this API to manage the security policy settings for an instance, and to set the status of compliance controls that are evaluated by an external service. Managing security policy settings requires '
  name: GitLab Compliance policy settings API
  phrasing_intents:
  - id: patchApiV4ProjectsIdComplianceExternalControlsControlIdStatus
    intent: Set the status of an external control
    question: How do I mark an external control as passed or failed?
  - id: getApiV4AdminSecurityCompliancePolicySettings
    intent: Get the instance's compliance policy settings
    question: What compliance policy settings are configured on this instance?
  - id: putApiV4AdminSecurityCompliancePolicySettings
    intent: Set the group that manages compliance centrally
    question: How do I designate a group to centrally manage compliance frameworks?
  phrasing_ops: 3
  slug: gitlab-compliance-policy-settings-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: 'Use this API to manage the [GitLab container registry](https://docs.gitlab.com/user/packages/container_registry/): list the registry repositories in a project or a group, retrieve or delete individual'
  name: GitLab Container registry API
  phrasing_intents:
  - id: getApiV4ProjectsIdRegistryRepositories
    intent: List a project's container registry repositories
    question: Which container images are stored in my project's registry?
  - id: deleteApiV4ProjectsIdRegistryRepositoriesRepositoryId
    intent: Delete a project registry repository
    question: How do I remove an old container registry repository from a project?
  - id: getApiV4ProjectsIdRegistryRepositoriesRepositoryIdTags
    intent: List tags of a project registry repository
    question: What image tags exist for a registry repository in my project?
  - id: deleteApiV4ProjectsIdRegistryRepositoriesRepositoryIdTags
    intent: Delete registry tags in a project
    question: How do I clean up old image tags in a project registry repository?
  - id: getApiV4ProjectsIdRegistryRepositoriesRepositoryIdTagsTagName
    intent: Get a registry tag's details
    question: What image digest and size does a specific registry tag have?
  - id: deleteApiV4ProjectsIdRegistryRepositoriesRepositoryIdTagsTagName
    intent: Delete one registry tag in a project
    question: How do I remove a single outdated image tag from a project registry repository?
  - id: getApiV4GroupsIdRegistryRepositories
    intent: List a group's container registry repositories
    question: Which container images are stored in my group's registry?
  - id: getApiV4RegistryRepositoriesId
    intent: Get a registry repository's details
    question: What is the size of a registry repository?
  phrasing_ops: 9
  slug: gitlab-container-registry-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage the custom attributes set on users, groups, and projects. These endpoints require administrator access to the instance.
  name: GitLab Custom attributes API
  phrasing_intents:
  - id: getApiV4UsersIdCustomAttributes
    intent: List a user's custom attributes
    question: What custom attributes are stored on a GitLab user?
  - id: getApiV4UsersIdCustomAttributesKey
    intent: Get one custom attribute on a user
    question: How do I read a single custom attribute on a user?
  - id: putApiV4UsersIdCustomAttributesKey
    intent: Set a custom attribute on a user
    question: How do I add or update a custom attribute on a user?
  - id: deleteApiV4UsersIdCustomAttributesKey
    intent: Delete a custom attribute from a user
    question: How do I remove a custom attribute from a user?
  - id: getApiV4ProjectsIdCustomAttributes
    intent: List a project's custom attributes
    question: What custom attributes are attached to a project?
  - id: getApiV4ProjectsIdCustomAttributesKey
    intent: Get one custom attribute on a project
    question: How do I read a single custom attribute on a project?
  - id: putApiV4ProjectsIdCustomAttributesKey
    intent: Set a custom attribute on a project
    question: How do I add or update a custom attribute on a project?
  - id: deleteApiV4ProjectsIdCustomAttributesKey
    intent: Delete a custom attribute from a project
    question: How do I remove a custom attribute from a project?
  phrasing_ops: 12
  slug: gitlab-custom-attributes-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: '> [!note] > These endpoints are an [experiment](https://docs.gitlab.com/policy/development_stages_support/). Use this API to inspect and checksum the records that an instance stores for a given model.'
  name: GitLab Data management API
  phrasing_intents:
  - id: getApiV4AdminDataManagementModelNameRecordIdentifier
    intent: Get a record's data management info
    question: Can I look up one record in a data model by its identifier?
  - id: putApiV4AdminDataManagementModelNameRecordIdentifierChecksum
    intent: Recalculate a record's checksum
    question: How do I recalculate the checksum of one record?
  - id: getApiV4AdminDataManagementModelName
    intent: Get information about a data model
    question: What does a data model contain and how many records does it have?
  - id: putApiV4AdminDataManagementModelNameChecksum
    intent: Recalculate checksums for a data model
    question: How do I recalculate checksums for all records in a data model?
  phrasing_ops: 4
  slug: gitlab-data-management-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: 'Use this API to list the tables in a GitLab database and retrieve the [database dictionary](https://docs.gitlab.com/development/database/database_dictionary/) entry for a single table. Retrieving the '
  name: GitLab Database dictionary API
  phrasing_intents:
  - id: getApiV4DatabasesDatabaseNameDictionaryTables
    intent: List a database's dictionary tables
    question: Which tables does the GitLab database dictionary list for a given database?
  - id: getApiV4AdminDatabasesDatabaseNameDictionaryTablesTableName
    intent: Get a dictionary table's schema
    question: What columns and schema does a dictionary table have?
  phrasing_ops: 2
  slug: gitlab-database-dictionary-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: 'Use this API to retrieve a project''s dependencies and to export [dependency lists](https://docs.gitlab.com/user/application_security/dependency_list/) for a project, group, or pipeline. Every call to '
  name: GitLab Dependency management API
  phrasing_intents:
  - id: postApiV4ProjectsIdDependencyListExports
    intent: Export a project's detected dependencies
    question: How do I get a CycloneDX report of all dependencies found in a project's pipeline?
  - id: postApiV4GroupsIdDependencyListExports
    intent: Export a group's detected dependencies
    question: How do I export the dependencies found in a group's pipelines as CycloneDX?
  - id: postApiV4PipelinesIdDependencyListExports
    intent: Export a pipeline's detected dependencies
    question: Can I generate a dependency list export from one pipeline?
  - id: getApiV4DependencyListExportsExportId
    intent: Check a dependency list export
    question: Has my dependency list export finished processing?
  - id: getApiV4DependencyListExportsExportIdDownload
    intent: Download a dependency list export
    question: How do I download the CycloneDX file of a dependency export?
  - id: getApiV4OccurrencesVulnerabilities
    intent: List vulnerabilities for an occurrence
    question: Which vulnerabilities are related to a particular occurrence?
  - id: getApiV4ProjectsIdDependencies
    intent: List a project's dependencies
    question: What dependencies does a project have?
  phrasing_ops: 7
  slug: gitlab-dependency-management-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to purge the cache of a group's [dependency proxy](https://docs.gitlab.com/user/packages/dependency_proxy/).
  name: GitLab Dependency proxy API
  phrasing_intents:
  - id: getApiV4ProjectsIdDependencyProxyPackagesNpmPackageNameDashFileName
    intent: Proxy a download of an npm package
    question: How do I download an npm package from the dependency proxy?
  - id: getApiV4ProjectsIdDependencyProxyPackagesMavenPathFileName
    intent: Proxy a download of a Maven package
    question: How do I download a Maven package file from the dependency proxy?
  - id: deleteApiV4GroupsIdDependencyProxyCache
    intent: Purge a group's dependency proxy cache
    question: How do I clear the dependency proxy cache for a group?
  phrasing_ops: 3
  slug: gitlab-dependency-proxy-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Use this API to manage [deploy keys](https://docs.gitlab.com/user/project/deploy_keys/), [deploy tokens](https://docs.gitlab.com/user/project/deploy_tokens/), and [code deployments](https://docs.gitla
  name: GitLab Deploy resources API
  phrasing_intents:
  - id: getApiV4UsersUserIdProjectDeployKeys
    intent: List a user's project deploy keys
    question: Which project deploy keys can a user access?
  - id: getApiV4ProjectsIdDeployments
    intent: List a project's deployments
    question: What deployments have been made to my project?
  - id: postApiV4ProjectsIdDeployments
    intent: Create a deployment
    question: How do I record a new deployment to a project?
  - id: getApiV4ProjectsIdDeploymentsDeploymentId
    intent: Get a deployment
    question: What is the status of a specific deployment?
  - id: putApiV4ProjectsIdDeploymentsDeploymentId
    intent: Update a deployment's status
    question: Can I change the status of an existing deployment?
  - id: deleteApiV4ProjectsIdDeploymentsDeploymentId
    intent: Delete a deployment
    question: Can I delete a deployment that is still running?
  - id: getApiV4ProjectsIdDeploymentsDeploymentIdMergeRequests
    intent: List merge requests shipped with a deployment
    question: Which merge requests were included in a deployment?
  - id: postApiV4ProjectsIdDeploymentsDeploymentIdApproval
    intent: Approve or reject a deployment
    question: How do I approve a deployment that is waiting on approval?
  phrasing_ops: 25
  slug: gitlab-deploy-resources-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [discussions](https://docs.gitlab.com/user/discussions/). This includes [comments, threads](https://docs.gitlab.com/user/discussions/), and system notes about changes to an obje
  name: GitLab Discussions API
  phrasing_intents:
  - id: getApiV4ProjectsIdIssuesNoteableIdDiscussions
    intent: List discussions on an issue
    question: What comments have been posted on a particular issue?
  - id: postApiV4ProjectsIdIssuesNoteableIdDiscussions
    intent: Start a discussion on an issue
    question: How do I open a discussion thread on an issue?
  - id: getApiV4ProjectsIdIssuesNoteableIdDiscussionsDiscussionId
    intent: Get one discussion on an issue
    question: What is in a specific discussion thread on an issue?
  - id: putApiV4ProjectsIdIssuesNoteableIdDiscussionsDiscussionId
    intent: Resolve or reopen an issue discussion
    question: How do I resolve a discussion on an issue?
  - id: getApiV4ProjectsIdIssuesNoteableIdDiscussionsDiscussionIdNotes
    intent: List comments in an issue discussion
    question: What replies are in a discussion on an issue?
  - id: postApiV4ProjectsIdIssuesNoteableIdDiscussionsDiscussionIdNotes
    intent: Reply to a discussion on an issue
    question: How do I reply to a discussion on an issue?
  - id: getApiV4ProjectsIdIssuesNoteableIdDiscussionsDiscussionIdNotesNoteId
    intent: Get a comment on an issue discussion
    question: Can I read one comment from a discussion on an issue?
  - id: putApiV4ProjectsIdIssuesNoteableIdDiscussionsDiscussionIdNotesNoteId
    intent: Edit or resolve a comment in an issue discussion
    question: How do I edit a reply in an issue discussion?
  phrasing_ops: 43
  slug: gitlab-discussions-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to retrieve [DORA metrics](https://docs.gitlab.com/user/analytics/dora_metrics/) for groups and projects. Additional metrics are available through the [GraphQL API](https://docs.gitlab.co
  name: GitLab DORA metrics API
  phrasing_intents:
  - id: getApiV4ProjectsIdDoraMetrics
    intent: Get DORA metrics for a project
    question: What is a project's deployment frequency over a date range?
  - id: getApiV4GroupsIdDoraMetrics
    intent: Get DORA metrics for a group
    question: What is a group's lead time for changes over time?
  phrasing_ops: 2
  slug: gitlab-dora-metrics-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage draft notes. These notes are pending, unpublished comments on merge requests. Draft notes can start a discussion, or continue an existing discussion as a reply. Before publishin
  name: GitLab Draft notes API
  phrasing_intents:
  - id: getApiV4ProjectsIdMergeRequestsMergeRequestIidDraftNotes
    intent: List a merge request's draft notes
    question: Which draft notes have I left on a merge request?
  - id: postApiV4ProjectsIdMergeRequestsMergeRequestIidDraftNotes
    intent: Create a draft note on a merge request
    question: How do I leave a draft comment on a merge request?
  - id: getApiV4ProjectsIdMergeRequestsMergeRequestIidDraftNotesDraftNoteId
    intent: Retrieve a draft note
    question: What does a specific draft note on my merge request say?
  - id: putApiV4ProjectsIdMergeRequestsMergeRequestIidDraftNotesDraftNoteId
    intent: Update a draft note
    question: Can I edit a draft note I already wrote on a merge request?
  - id: deleteApiV4ProjectsIdMergeRequestsMergeRequestIidDraftNotesDraftNoteId
    intent: Delete a draft note
    question: How do I remove a draft note I left on a merge request?
  - id: putApiV4ProjectsIdMergeRequestsMergeRequestIidDraftNotesDraftNoteIdPublish
    intent: Publish a draft note
    question: How do I turn a draft note into a real comment on a merge request?
  - id: postApiV4ProjectsIdMergeRequestsMergeRequestIidDraftNotesBulkPublish
    intent: Publish all my pending draft notes
    question: How do I publish every draft note I left on a merge request at once?
  phrasing_ops: 7
  slug: gitlab-draft-notes-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage the [enterprise users](https://docs.gitlab.com/user/enterprise_user/) of a top-level group, including disabling two-factor authentication for them. These endpoints work only for
  name: GitLab Enterprise users API
  phrasing_intents:
  - id: getApiV4GroupsIdEnterpriseUsers
    intent: List enterprise users in a group
    question: Which enterprise users belong to a top-level group?
  - id: getApiV4GroupsIdEnterpriseUsersUserId
    intent: Get an enterprise user
    question: What are the details of one enterprise user in a group?
  - id: patchApiV4GroupsIdEnterpriseUsersUserId
    intent: Update an enterprise user
    question: Can I change an enterprise user's name or email?
  - id: deleteApiV4GroupsIdEnterpriseUsersUserId
    intent: Remove an enterprise user
    question: How do I remove an enterprise user from a group?
  - id: patchApiV4GroupsIdEnterpriseUsersUserIdDisableTwoFactor
    intent: Disable two-factor for an enterprise user
    question: How do I turn off two-factor authentication for an enterprise user?
  phrasing_ops: 5
  slug: gitlab-enterprise-users-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Use this API to interact with [GitLab environments](https://docs.gitlab.com/ci/environments/).
  name: GitLab Environments API
  phrasing_intents:
  - id: getApiV4ProjectsIdEnvironments
    intent: List a project's environments
    question: Which environments exist in my project?
  - id: postApiV4ProjectsIdEnvironments
    intent: Create an environment
    question: How do I create a new environment for a project?
  - id: putApiV4ProjectsIdEnvironmentsEnvironmentId
    intent: Update an environment
    question: How do I change an environment's external URL?
  - id: deleteApiV4ProjectsIdEnvironmentsEnvironmentId
    intent: Delete an environment
    question: How do I delete an environment from a project?
  - id: getApiV4ProjectsIdEnvironmentsEnvironmentId
    intent: Get an environment
    question: What are the details of one environment?
  - id: deleteApiV4ProjectsIdEnvironmentsReviewApps
    intent: Delete stopped review apps
    question: How do I clean up review apps that are no longer needed?
  - id: postApiV4ProjectsIdEnvironmentsEnvironmentIdStop
    intent: Stop an environment
    question: How do I stop a running environment?
  - id: postApiV4ProjectsIdEnvironmentsStopStale
    intent: Stop environments last deployed to before a date
    question: How do I stop environments that haven't been touched in a while?
  phrasing_ops: 8
  slug: gitlab-environments-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: '> [!warning] > The Epics REST API was [deprecated](https://gitlab.com/gitlab-org/gitlab/-/issues/460668) in GitLab 17.0 > and is planned for removal in v5 of the API. From GitLab 17.4 to 18.0, if > [t'
  name: GitLab Epics API
  phrasing_intents:
  - id: getApiV4GroupsIdRelatedEpicLinks
    intent: List related epic links for a group
    question: Which epics are linked to each other in a group?
  - id: getApiV4GroupsIdEpicsEpicIidRelatedEpics
    intent: List epics linked to an epic
    question: What epics are linked to a given epic?
  - id: postApiV4GroupsIdEpicsEpicIidRelatedEpics
    intent: Link two epics together
    question: How do I relate two epics so they are linked?
  - id: deleteApiV4GroupsIdEpicsEpicIidRelatedEpicsRelatedEpicLinkId
    intent: Remove an epic from an epic
    question: Can I delete the related-epic link between two epics?
  - id: getApiV4GroupsIdEpicBoards
    intent: List a group's epic boards
    question: What epic boards exist in a group?
  - id: getApiV4GroupsIdEpicBoardsBoardId
    intent: Get an epic board
    question: What are the settings of one epic board?
  - id: getApiV4GroupsIdEpicBoardsBoardIdLists
    intent: List the lists on an epic board
    question: Which lists make up an epic board?
  - id: getApiV4GroupsIdEpicBoardsBoardIdListsListId
    intent: Get an epic board list
    question: What does one list on an epic board contain?
  phrasing_ops: 26
  slug: gitlab-epics-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [error tracking](https://docs.gitlab.com/operations/error_tracking/) settings and client keys for a project. These endpoints require the Maintainer or Owner role.
  name: GitLab Error tracking API
  phrasing_intents:
  - id: getApiV4ProjectsIdErrorTrackingSettings
    intent: Get a project's error tracking settings
    question: Is error tracking enabled for my project?
  - id: patchApiV4ProjectsIdErrorTrackingSettings
    intent: Update a project's error tracking settings
    question: Can I disable error tracking on a project without changing the backend?
  - id: putApiV4ProjectsIdErrorTrackingSettings
    intent: Enable error tracking on a project
    question: How do I turn on error tracking for a project?
  - id: getApiV4ProjectsIdErrorTrackingClientKeys
    intent: List a project's error tracking client keys
    question: Which client keys exist for error tracking in my project?
  - id: postApiV4ProjectsIdErrorTrackingClientKeys
    intent: Create an error tracking client key
    question: How do I generate a new client key for error tracking?
  - id: deleteApiV4ProjectsIdErrorTrackingClientKeysKeyId
    intent: Delete an error tracking client key
    question: How do I revoke an error tracking client key?
  phrasing_ops: 6
  slug: gitlab-error-tracking-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Use this API to review event activity for a user, a project, or an instance. Events cover a wide range of actions, such as joining a project, commenting on an issue, pushing changes to a merge request
  name: GitLab Events API
  phrasing_intents:
  - id: getApiV4ProjectsIdEvents
    intent: List a project's contribution events
    question: What did a particular project contribute to on the GitLab contribution calendar?
  - id: getApiV4Events
    intent: List my own contribution events
    question: What has my own GitLab account contributed to?
  - id: getApiV4UsersIdEvents
    intent: List a user's contribution events
    question: What has a specific user contributed to on the contribution calendar?
  phrasing_ops: 3
  slug: gitlab-events-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to retrieve the A/B experiments running on an instance. This API is for internal use only, requires you to be a [GitLab team member](https://gitlab.com/groups/gitlab-com/-/group_members),
  name: GitLab Experiments API
  phrasing_intents:
  - id: getApiV4Experiments
    intent: List all experiments
    question: Which experiments are enabled on my GitLab instance?
  - id: deleteApiV4ExperimentsNameCache
    intent: Clear cached variant assignments for an experiment
    question: How do I clean up cached variant assignments for an experiment I've removed?
  - id: getApiV4ExperimentsExperimentNameAssignments
    intent: Get an experiment's current variant assignment
    question: Which variant is a given user currently assigned to in an experiment?
  - id: postApiV4ExperimentsExperimentNameAssignments
    intent: Force a variant assignment for an experiment
    question: How do I force a specific variant on a user for an experiment?
  - id: deleteApiV4ExperimentsExperimentNameAssignments
    intent: Clear an experiment's variant assignment
    question: How do I remove a forced variant assignment so the user rolls back to normal?
  phrasing_ops: 5
  slug: gitlab-experiments-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [external status checks](https://docs.gitlab.com/user/project/merge_requests/status_checks/).
  name: GitLab External status checks API
  phrasing_intents:
  - id: postApiV4ProjectsIdExternalStatusChecks
    intent: Add an external status check service
    question: How do I connect an external CI service to my project's merge requests?
  - id: getApiV4ProjectsIdExternalStatusChecks
    intent: List external status checks on a project
    question: Which external status check services are configured on my project?
  - id: putApiV4ProjectsIdExternalStatusChecksCheckId
    intent: Update an external status check service
    question: Can I change the URL or name of an existing external status check?
  - id: deleteApiV4ProjectsIdExternalStatusChecksCheckId
    intent: Delete an external status check service
    question: How do I remove an external status check from my project?
  - id: postApiV4ProjectsIdMergeRequestsMergeRequestIidStatusCheckResponses
    intent: Report a merge request's external check status
    question: How does an external service tell GitLab a merge request passed a check?
  - id: getApiV4ProjectsIdMergeRequestsMergeRequestIidStatusChecks
    intent: List external status checks on a merge request
    question: Which external checks have run on a merge request?
  - id: postApiV4ProjectsIdMergeRequestsMergeRequestIidStatusChecksExternalStatusCheckIdRetry
    intent: Retry a failed external status check
    question: Can I resend a failed external check to the external service?
  phrasing_ops: 7
  slug: gitlab-external-status-checks-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: 'Use this API to manage a project''s [feature flags](https://docs.gitlab.com/operations/feature_flags/) and the [user lists](https://docs.gitlab.com/operations/feature_flags/#user-list) that scope them '
  name: GitLab Feature flags API
  phrasing_intents:
  - id: getApiV4ProjectsIdFeatureFlagsUserLists
    intent: List feature flag user lists
    question: Which user lists are set up for feature flags in my project?
  - id: postApiV4ProjectsIdFeatureFlagsUserLists
    intent: Create a feature flag user list
    question: How do I target specific users with a feature flag?
  - id: getApiV4ProjectsIdFeatureFlagsUserListsIid
    intent: Get a feature flag user list
    question: What users are in a particular feature flag user list?
  - id: putApiV4ProjectsIdFeatureFlagsUserListsIid
    intent: Update a feature flag user list
    question: How do I change which users a feature flag user list covers?
  - id: deleteApiV4ProjectsIdFeatureFlagsUserListsIid
    intent: Delete a feature flag user list
    question: How do I remove a feature flag user list?
  - id: getApiV4ProjectsIdFeatureFlags
    intent: List a project's feature flags
    question: Which feature flags are defined in my project?
  - id: postApiV4ProjectsIdFeatureFlags
    intent: Create a feature flag
    question: How do I create a new feature flag for my project?
  - id: getApiV4ProjectsIdFeatureFlagsSettings
    intent: Get a project's feature flag settings
    question: What role is required to toggle feature flags in my project?
  phrasing_ops: 12
  slug: gitlab-feature-flags-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage the Flipper-based feature flags used in the development of GitLab itself. These endpoints support only boolean and percentage-of-time gate values, and require administrator auth
  name: GitLab Features API
  phrasing_intents:
  - id: getApiV4Features
    intent: List all feature flags
    question: Which feature flags are enabled on my GitLab instance?
  - id: getApiV4FeaturesDefinitions
    intent: List feature flag definitions
    question: What feature flags are defined in the instance?
  - id: postApiV4FeaturesName
    intent: Enable or disable a feature flag
    question: How do I turn a feature on or off for everyone?
  - id: deleteApiV4FeaturesName
    intent: Delete a feature flag
    question: How do I remove a feature flag I no longer need?
  phrasing_ops: 4
  slug: gitlab-features-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [repository files](https://docs.gitlab.com/user/project/repository/). You can also [configure rate limits](https://docs.gitlab.com/administration/settings/files_api_rate_limits/
  name: GitLab Files API
  phrasing_intents:
  - id: headApiV4ProjectsIdRepositoryFilesFilePathBlame
    intent: Check blame metadata for lines
    question: Is blame information available for lines in a file?
  - id: getApiV4ProjectsIdRepositoryFilesFilePathBlame
    intent: Blame lines in a file
    question: Who committed each line of a file in a branch?
  - id: getApiV4ProjectsIdRepositoryFilesFilePathRaw
    intent: Download raw file contents
    question: How do I download the raw content of a file in a branch?
  - id: headApiV4ProjectsIdRepositoryFilesFilePath
    intent: Get metadata for a repository file
    question: What are the metadata for a file in a repository?
  - id: getApiV4ProjectsIdRepositoryFilesFilePath
    intent: Get a file's info and content
    question: What is the name, size and content of a file in a branch?
  - id: postApiV4ProjectsIdRepositoryFilesFilePath
    intent: Create a new file in a repository
    question: How do I add a brand-new file to a GitLab repository?
  - id: putApiV4ProjectsIdRepositoryFilesFilePath
    intent: Update a file
    question: How do I change an existing file's content?
  - id: deleteApiV4ProjectsIdRepositoryFilesFilePath
    intent: Delete a file
    question: How do I remove a file from a repository?
  phrasing_ops: 8
  slug: gitlab-files-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to interact with deployment [freeze periods](https://docs.gitlab.com/user/project/releases/#prevent-unintentional-releases-by-setting-a-deploy-freeze).
  name: GitLab Freeze periods API
  phrasing_intents:
  - id: getApiV4ProjectsIdFreezePeriods
    intent: List a project's freeze periods
    question: Which time windows are set as freeze periods on a project?
  - id: postApiV4ProjectsIdFreezePeriods
    intent: Create a freeze period
    question: How do I block changes to a project during a scheduled freeze?
  - id: getApiV4ProjectsIdFreezePeriodsFreezePeriodId
    intent: Get one freeze period
    question: What start and end does a specific freeze period have?
  - id: putApiV4ProjectsIdFreezePeriodsFreezePeriodId
    intent: Update a freeze period
    question: Can I change the start or end of an existing freeze period?
  - id: deleteApiV4ProjectsIdFreezePeriodsFreezePeriodId
    intent: Delete a freeze period
    question: How do I remove a freeze period from a project?
  phrasing_ops: 5
  slug: gitlab-freeze-periods-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [Geo sites](https://docs.gitlab.com/administration/geo/). All of these endpoints require administrator access. > [!warning] > The Geo Nodes endpoints are [deprecated](https://gi
  name: GitLab Geo API
  phrasing_intents:
  - id: postApiV4GeoSites
    intent: Create a Geo site
    question: How do I add a new Geo site to my instance?
  - id: getApiV4GeoSites
    intent: List Geo sites
    question: Which Geo sites exist in my GitLab instance?
  - id: getApiV4GeoSitesStatus
    intent: List Geo site statuses
    question: What is the replication status of each Geo site?
  - id: getApiV4GeoSitesId
    intent: Get a Geo site
    question: How do I look up one Geo site by ID?
  - id: putApiV4GeoSitesId
    intent: Update a Geo site
    question: How do I change the URL or capacity of an existing Geo site?
  - id: deleteApiV4GeoSitesId
    intent: Delete a Geo site
    question: How do I remove a Geo site from my instance?
  - id: getApiV4GeoSitesIdStatus
    intent: Get a Geo site's status
    question: Is a particular Geo site up to date?
  - id: postApiV4GeoSitesIdRepair
    intent: Repair a Geo site's OAuth sync
    question: My Geo site lost OAuth sync with the primary, how do I fix it?
  phrasing_ops: 26
  slug: gitlab-geo-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to generate responses for [GitLab Duo Chat](https://docs.gitlab.com/user/gitlab_duo_chat/) and other GitLab Duo features. On GitLab.com, these endpoints are for internal use only. On GitL
  name: GitLab GitLab Duo API
  phrasing_intents:
  - id: postApiV4DuoCodeReviewEvaluations
    intent: Evaluate a merge request with GitLab Duo
    question: How do I get GitLab Duo to review my merge request diffs?
  - id: postApiV4ChatCompletions
    intent: Ask GitLab Duo Chat a question
    question: Can GitLab Duo explain a commit or a file in my project?
  - id: postApiV4AiThirdPartyAgentsDirectAccess
    intent: Get tokens for third-party agents
    question: How do I get connection tokens for third-party AI agents?
  - id: postApiV4AiLlmGitCommand
    intent: Generate Git commands from natural language
    question: Can I turn a plain-language request into Git commands?
  phrasing_ops: 4
  slug: gitlab-gitlab-duo-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Use this API to create and manage [flows](https://docs.gitlab.com/user/duo_agent_platform/flows/) in the [GitLab Duo Agent Platform](https://docs.gitlab.com/user/duo_agent_platform/). Flows are combin
  name: GitLab GitLab Duo workflows API
  phrasing_intents:
  - id: postApiV4AiDuoWorkflowsWorkflowsIdAuditEvents
    intent: Ingest AI audit events from Duo Workflows
    question: How does the Duo Workflows service send audit events back to GitLab?
  - id: postApiV4AiDuoWorkflowsToolsRiskAssessmentResults
    intent: Submit a risk assessment for a merge request
    question: How do I report the risk assessment claims a tool made on a merge request?
  - id: postApiV4AiDuoWorkflowsToolsRiskClassificationResults
    intent: Submit a risk classification for a merge request
    question: How do I report a risk classification a tool made on a merge request?
  - id: postApiV4AiDuoWorkflowsCodeReviewAddComments
    intent: Add AI review comments to a merge request
    question: How do I post review comments generated by Duo Workflows to a merge request?
  - id: getApiV4AiDuoWorkflowsCodeReviewCustomInstructions
    intent: Get custom instructions for a merge request
    question: What custom instructions has Duo Workflows set for a merge request?
  - id: postApiV4AiDuoWorkflowsAgentWorkflows
    intent: Create a workflow persistence (agent-initiated)
    question: How does an agent-initiated workflow create persistence in a project?
  - id: postApiV4AiDuoWorkflowsRevokeToken
    intent: Revoke a Duo Workflows token
    question: How do I revoke an active Duo Workflows authentication token?
  - id: getApiV4AiDuoWorkflowsWorkflowsId
    intent: Get a workflow's details
    question: What is the status and details of a specific workflow?
  phrasing_ops: 27
  slug: gitlab-gitlab-duo-workflows-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to [administer](https://docs.gitlab.com/administration/pages/) and [use](https://docs.gitlab.com/user/project/pages/) GitLab Pages, including managing [custom domains](https://docs.gitlab
  name: GitLab GitLab Pages API
  phrasing_intents:
  - id: getApiV4PagesDomains
    intent: List all Pages domains on the instance
    question: Which custom domains are configured for Pages across the whole GitLab instance?
  - id: getApiV4ProjectsIdPagesDomains
    intent: List a project's Pages domains
    question: What custom domains are set up for Pages in a particular project?
  - id: postApiV4ProjectsIdPagesDomains
    intent: Add a custom domain to a project's Pages
    question: How do I point my own domain at a project's Pages site?
  - id: getApiV4ProjectsIdPagesDomainsDomain
    intent: Get a Pages domain in a project
    question: Is a specific custom domain already configured for a project's Pages?
  - id: putApiV4ProjectsIdPagesDomainsDomain
    intent: Update a Pages domain in a project
    question: How do I change the certificate on a project's Pages domain?
  - id: deleteApiV4ProjectsIdPagesDomainsDomain
    intent: Remove a Pages domain from a project
    question: How do I stop serving a project's Pages site from a custom domain?
  - id: putApiV4ProjectsIdPagesDomainsDomainVerify
    intent: Verify a Pages domain
    question: How do I confirm DNS ownership of a custom domain for Pages?
  - id: deleteApiV4ProjectsIdPages
    intent: Unpublish Pages from a project
    question: How do I take a project's Pages site offline?
  phrasing_ops: 10
  slug: gitlab-gitlab-pages-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to create and update the [subscription](https://docs.gitlab.com/subscriptions/) attached to a namespace.
  name: GitLab GitLab subscriptions API
  phrasing_intents:
  - id: postApiV4NamespacesIdGitlabSubscription
    intent: Create a namespace's GitLab subscription
    question: How do I provision a new GitLab subscription for a group or project namespace?
  - id: putApiV4NamespacesIdGitlabSubscription
    intent: Update a namespace's GitLab subscription
    question: How do I change the plan or seats on a namespace subscription?
  phrasing_ops: 2
  slug: gitlab-gitlab-subscriptions-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Use this API to execute [GitLab Query Language (GLQL)](https://docs.gitlab.com/user/glql/) queries programmatically. GLQL provides a simplified query language to search and filter [GitLab resources](h
  name: GitLab GLQL API
  phrasing_intents:
  - id: postApiV4Glql
    intent: Run a GLQL search query
    question: How do I search GitLab resources with a GLQL query?
  - id: getApiV4GlqlSchema
    intent: Get the GLQL schema
    question: What fields and functions does GLQL support?
  phrasing_ops: 2
  slug: gitlab-glql-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage the credentials that members of a top-level group hold, including their personal access tokens, resource access tokens, and SSH keys. You can list these credentials, revoke them
  name: GitLab Group credentials inventory API
  phrasing_intents:
  - id: getApiV4GroupsIdManagePersonalAccessTokens
    intent: List a group's enterprise personal access tokens
    question: Which personal access tokens do enterprise users in my group have?
  - id: deleteApiV4GroupsIdManagePersonalAccessTokensPatId
    intent: Revoke an enterprise user's personal access token
    question: How do I revoke a personal access token for an enterprise user?
  - id: postApiV4GroupsIdManagePersonalAccessTokensPatIdRotate
    intent: Rotate an enterprise user's personal access token
    question: How do I rotate a personal access token for an enterprise user?
  - id: getApiV4GroupsIdManageResourceAccessTokens
    intent: List a group's group and project access tokens
    question: What group and project access tokens exist for my group?
  - id: deleteApiV4GroupsIdManageResourceAccessTokensPratId
    intent: Revoke a group or project access token
    question: How do I revoke a group or project access token?
  - id: postApiV4GroupsIdManageResourceAccessTokensPratIdRotate
    intent: Rotate a group or project access token
    question: How do I rotate a group or project access token?
  - id: getApiV4GroupsIdManageSshKeys
    intent: List a group's enterprise SSH keys
    question: Which SSH public keys do enterprise users in my group have?
  - id: deleteApiV4GroupsIdManageSshKeysKeyId
    intent: Delete an enterprise user's SSH key
    question: How do I delete an SSH public key for an enterprise user?
  phrasing_ops: 8
  slug: gitlab-group-credentials-inventory-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to [migrate a group structure](https://docs.gitlab.com/user/group/import/) by exporting and importing a file. When you use it with the [project import and export API](https://docs.gitlab.
  name: GitLab Group import and export API
  phrasing_intents:
  - id: postApiV4GroupsImportAuthorize
    intent: Authorize a group import upload
    question: How do I authorize a file upload before importing a group?
  - id: postApiV4GroupsImport
    intent: Import a group from a file
    question: How do I import a group from an export file?
  - id: getApiV4GroupsIdExportDownload
    intent: Download a group export archive
    question: Where do I download the archive of an exported group?
  - id: postApiV4GroupsIdExport
    intent: Export a group
    question: How do I export a group to a file?
  - id: postApiV4GroupsIdExportRelations
    intent: Schedule a relations export for a group
    question: Can I export a group's relations in batches?
  - id: getApiV4GroupsIdExportRelationsDownload
    intent: Download a group relations export
    question: How do I download a batched relations export for a group?
  - id: getApiV4GroupsIdExportRelationsStatus
    intent: Check a group relation export status
    question: Is the relations export for my group still running or done?
  phrasing_ops: 7
  slug: gitlab-group-import-and-export-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: 'Use this API to manage the hooks that GitLab uses to notify external services about events: - [Project webhooks](https://docs.gitlab.com/user/project/integrations/webhooks/) are limited to a single pr'
  name: GitLab Hooks API
  phrasing_intents:
  - id: getApiV4GroupsIdHooks
    intent: List a group's webhooks
    question: Which webhooks are configured on a group?
  - id: postApiV4GroupsIdHooks
    intent: Create a group webhook
    question: How do I send a group's push events to my own server?
  - id: getApiV4GroupsIdHooksHookId
    intent: Get a group webhook
    question: What URL and events does a specific group webhook send to?
  - id: putApiV4GroupsIdHooksHookId
    intent: Update a group webhook
    question: How do I change the URL of a group webhook?
  - id: deleteApiV4GroupsIdHooksHookId
    intent: Delete a group webhook
    question: How do I stop a group from sending events to a webhook?
  - id: getApiV4GroupsIdHooksHookIdEvents
    intent: List a group webhook's events
    question: Did my group webhook succeed or fail on recent events?
  - id: putApiV4GroupsIdHooksHookIdUrlVariablesKey
    intent: Update a group webhook URL variable
    question: How do I change one URL variable on a group webhook?
  - id: deleteApiV4GroupsIdHooksHookIdUrlVariablesKey
    intent: Delete a group webhook URL variable
    question: How do I remove a URL variable from a group webhook?
  phrasing_ops: 34
  slug: gitlab-hooks-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: 'Use this API to migrate groups and projects by using [direct transfer](https://docs.gitlab.com/user/group/import/direct_transfer_migrations/), and to [import repositories from external sources](https:'
  name: GitLab Imports API
  phrasing_intents:
  - id: postApiV4ImportGithubGists
    intent: Import GitHub gists as snippets
    question: How do I bring my personal GitHub gists into GitLab as snippets?
  - id: postApiV4BulkImports
    intent: Start a group or project migration
    question: How do I migrate a project from another GitLab instance?
  - id: getApiV4BulkImports
    intent: List group and project migrations
    question: Which group and project migrations are in progress?
  - id: getApiV4BulkImportsEntities
    intent: List migration entities
    question: Which entities are part of my migrations?
  - id: getApiV4BulkImportsImportId
    intent: Get a migration
    question: How do I check the status of a migration?
  - id: getApiV4BulkImportsImportIdEntities
    intent: List entities of a migration
    question: Which entities were imported in a migration?
  - id: getApiV4BulkImportsImportIdEntitiesEntityId
    intent: Get a group or project import entity
    question: What does a single group or project migration entity look like?
  - id: getApiV4BulkImportsImportIdEntitiesEntityIdFailures
    intent: List failed records for an entity
    question: Why did a particular entity fail to import?
  phrasing_ops: 9
  slug: gitlab-imports-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage an instance's [appearance](https://docs.gitlab.com/administration/appearance/) and [application settings](https://docs.gitlab.com/api/settings/#available-settings), and to retri
  name: GitLab Instance API
  phrasing_intents:
  - id: getApiV4ApplicationSettings
    intent: Get instance application settings
    question: What application settings are configured on this GitLab instance?
  - id: putApiV4ApplicationSettings
    intent: Update instance-wide application settings
    question: How do I change the default branch name for new projects?
  - id: getApiV4ApplicationStatistics
    intent: Get instance statistics
    question: How busy is my GitLab instance right now?
  - id: getApiV4ApplicationAppearance
    intent: Get instance branding and appearance
    question: What branding and appearance settings does my instance use?
  - id: putApiV4ApplicationAppearance
    intent: Change instance branding and appearance
    question: How do I change the instance's logo and colors?
  phrasing_ops: 5
  slug: gitlab-instance-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [integrations](https://docs.gitlab.com/user/project/integrations/) for a project, or for a group and its subgroups. Managing integrations requires the Maintainer or Owner role f
  name: GitLab Integrations API
  slug: gitlab-integrations-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: The Internal API from GitLab — 1 operation(s) for internal.
  name: GitLab Internal API
  phrasing_intents:
  - id: getApiV4InternalGitalyObjectPoolMembers
    intent: List Gitaly object pool members
    question: Which Gitaly object pool members exist for a storage shard?
  phrasing_ops: 1
  slug: gitlab-internal-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to internal operations.
  name: GitLab Internal operations API
  phrasing_intents:
  - id: postApiV4AiDuoWorkflowsWorkflowsIdAuditEvents
    intent: Ingest AI audit events for a workflow
    question: How does the Duo Workflow Service send audit events for an AI workflow?
  - id: postApiV4AiDuoWorkflowsRevokeToken
    intent: Revoke an AI workflows token
    question: How do I revoke an active Duo Workflows authentication token?
  - id: getApiV4AiDuoWorkflowsWorkflowsId
    intent: Get a workflow's details
    question: What is the status and details of a specific AI workflow?
  - id: patchApiV4AiDuoWorkflowsWorkflowsId
    intent: Update a workflow's execution status
    question: How do I mark an AI workflow as finished or dropped?
  - id: postApiV4AiDuoWorkflowsWorkflowsIdCheckpoints
    intent: Create a workflow checkpoint
    question: How do I save a new checkpoint for an AI workflow?
  - id: getApiV4AiDuoWorkflowsWorkflowsIdCheckpoints
    intent: List a workflow's checkpoints
    question: What checkpoints exist for an AI workflow?
  - id: getApiV4AiDuoWorkflowsWorkflowsIdCheckpointsByThreadTs
    intent: Reconstruct a workflow checkpoint from blobs
    question: How do I get a full workflow checkpoint built from incremental blobs?
  - id: getApiV4AiDuoWorkflowsWorkflowsIdCheckpointsCheckpointId
    intent: Get a workflow checkpoint
    question: What are the details of one workflow checkpoint?
  phrasing_ops: 18
  slug: gitlab-internal-operations-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage invitations and add users to a [group](https://docs.gitlab.com/user/group/#add-users-to-a-group) or [project](https://docs.gitlab.com/user/project/members/).
  name: GitLab Invitations API
  phrasing_intents:
  - id: postApiV4GroupsIdInvitations
    intent: Invite a user to a group
    question: How do I add someone to a group by email?
  - id: getApiV4GroupsIdInvitations
    intent: List pending group invitations
    question: Who is still waiting to accept an invitation to my group?
  - id: putApiV4GroupsIdInvitationsEmail
    intent: Update a pending group invitation
    question: Can I change the access level of a pending group invitation?
  - id: deleteApiV4GroupsIdInvitationsEmail
    intent: Revoke a pending group invitation
    question: How do I withdraw an invitation sent to a wrong email?
  - id: postApiV4ProjectsIdInvitations
    intent: Invite a user to a project
    question: How do I invite a teammate to a project by email?
  - id: getApiV4ProjectsIdInvitations
    intent: List pending project invitations
    question: Which invitations are still open for a project?
  - id: putApiV4ProjectsIdInvitationsEmail
    intent: Update a pending project invitation
    question: Can I raise the access level of a pending project invite?
  - id: deleteApiV4ProjectsIdInvitationsEmail
    intent: Revoke a pending project invitation
    question: How do I withdraw an invitation sent to a wrong email in a project?
  phrasing_ops: 8
  slug: gitlab-invitations-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Use this API to manage [issues](https://docs.gitlab.com/user/project/issues/), their [links to related issues](https://docs.gitlab.com/user/project/issues/related_issues/), and issue statistics. You c
  name: GitLab Issues API
  phrasing_intents:
  - id: getApiV4IssuesStatistics
    intent: Get issue statistics for me
    question: How many of my issues are in each state?
  - id: getApiV4Issues
    intent: List my issues
    question: What issues have I created?
  - id: getApiV4IssuesId
    intent: Get an issue by ID
    question: Can an administrator retrieve any issue by its ID?
  - id: postApiV4ProjectsIdIssuesIssueIidTimeEstimate
    intent: Set an issue's estimated time
    question: How do I record how long I think an issue will take?
  - id: postApiV4ProjectsIdIssuesIssueIidResetTimeEstimate
    intent: Reset an issue's estimated time
    question: How do I clear the estimated time on an issue?
  - id: postApiV4ProjectsIdIssuesIssueIidAddSpentTime
    intent: Add time spent on an issue
    question: How do I record time I've already spent on an issue?
  - id: postApiV4ProjectsIdIssuesIssueIidResetSpentTime
    intent: Reset an issue's spent time
    question: How do I clear the total time spent on an issue?
  - id: getApiV4ProjectsIdIssuesIssueIidTimeStats
    intent: Get time tracking stats for an issue
    question: How much time have I estimated versus spent on an issue?
  phrasing_ops: 15
  slug: gitlab-issues-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to retrieve [iterations](https://docs.gitlab.com/user/group/iterations/) for a group or a project. Projects no longer have their own iterations, but you can use the project endpoint to re
  name: GitLab Iterations API
  phrasing_intents:
  - id: getApiV4ProjectsIdIterations
    intent: List a project's iterations
    question: What iterations have been planned for my project?
  - id: getApiV4GroupsIdIterations
    intent: List a group's iterations
    question: What iterations are planned across a group and its subgroups?
  phrasing_ops: 2
  slug: gitlab-iterations-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to subscribe a namespace to an installation of the [GitLab for Jira Cloud app](https://docs.gitlab.com/integration/jira/connect-app/).
  name: GitLab Jira Connect subscriptions API
  phrasing_intents:
  - id: postApiV4IntegrationsJiraConnectSubscriptions
    intent: Subscribe a namespace to Jira Connect
    question: How do I connect a GitLab project to a Jira site?
  phrasing_ops: 1
  slug: gitlab-jira-connect-subscriptions-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to configure a GitLab for Jira (Forge) installation, by setting the GitLab instance URL it points to and registering the system token it uses to synchronize development information. For m
  name: GitLab Jira forge installation API
  phrasing_intents:
  - id: putApiV4IntegrationsJiraForgeInstallation
    intent: Point the Jira Forge app at a GitLab instance
    question: How do I point the GitLab for Jira Forge app at my self-managed GitLab instance?
  - id: deleteApiV4IntegrationsJiraForgeInstallation
    intent: Uninstall the Jira Forge app
    question: What happens to the Jira Forge app when the user uninstalls it?
  - id: postApiV4IntegrationsJiraForgeInstallationForgeToken
    intent: Register the Forge system token for dev-info sync
    question: How does GitLab push development info directly to Jira?
  phrasing_ops: 3
  slug: gitlab-jira-forge-installation-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to list, create, and delete the namespace subscriptions of a GitLab for Jira (Forge) installation. For more information, see the [Jira integrations](https://docs.gitlab.com/integration/ji
  name: GitLab Jira forge subscriptions API
  phrasing_intents:
  - id: postApiV4IntegrationsJiraForgeSubscriptions
    intent: Subscribe a namespace to Jira Forge
    question: How do I sync a GitLab namespace's development data to Jira?
  - id: getApiV4IntegrationsJiraForgeSubscriptions
    intent: List Jira Forge namespace subscriptions
    question: Which GitLab namespaces are subscribed to the Jira Forge installation?
  - id: deleteApiV4IntegrationsJiraForgeSubscriptionsId
    intent: Unsubscribe a namespace from Jira Forge
    question: How do I stop a namespace from syncing to Jira Forge?
  phrasing_ops: 3
  slug: gitlab-jira-forge-subscriptions-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to jira forge user delegation.
  name: GitLab Jira forge user delegation API
  phrasing_intents:
  - id: postApiV4IntegrationsJiraForgeUserDelegation
    intent: Create a Jira Forge user delegation token
    question: How does the Jira Forge app get a signed token for the GitLab user?
  phrasing_ops: 1
  slug: gitlab-jira-forge-user-delegation-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to download, keep, and delete [job artifacts](https://docs.gitlab.com/ci/jobs/job_artifacts/).
  name: GitLab Job artifacts API
  phrasing_intents:
  - id: getApiV4ProjectsIdJobsArtifactsRefNameDownload
    intent: Download the artifacts archive of a job
    question: How do I download the zip archive of artifacts from the latest successful job on a branch?
  - id: getApiV4ProjectsIdJobsArtifactsRefNameRawArtifactPath
    intent: Download a file from a ref's artifacts
    question: How do I download a file from an artifact archive on a branch?
  - id: getApiV4ProjectsIdJobsJobIdArtifacts
    intent: Download a job's artifacts archive
    question: How do I download the full artifacts archive of a specific job?
  - id: deleteApiV4ProjectsIdJobsJobIdArtifacts
    intent: Delete a job's artifacts
    question: How do I delete the artifacts from a job that failed or was replaced?
  - id: getApiV4ProjectsIdJobsJobIdArtifactsTree
    intent: List files in a job's artifacts archive
    question: What files are inside a job's artifacts archive without downloading it?
  - id: getApiV4ProjectsIdJobsJobIdArtifactsArtifactPath
    intent: Download an artifact file from a job
    question: What's the way to grab a file from an artifact archive of a finished job?
  - id: postApiV4ProjectsIdJobsJobIdArtifactsKeep
    intent: Retain a job's artifacts past their expiry
    question: How do I prevent a job's artifacts from being automatically deleted?
  - id: deleteApiV4ProjectsIdArtifacts
    intent: Delete all artifacts in a project
    question: How do I clear every job's artifacts from a project?
  phrasing_ops: 8
  slug: gitlab-job-artifacts-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: 'Use this API to run CI/CD jobs on a [runner](https://docs.gitlab.com/ci/runners/): request the next job, update its state, append to its log, and transfer its artifacts. GitLab Runner uses these endpo'
  name: GitLab Jobs API
  phrasing_intents:
  - id: getApiV4RunnersIdJobs
    intent: List jobs a runner processed
    question: Which jobs has a specific runner finished or is still processing?
  - id: postApiV4JobsRequest
    intent: Request a job for a runner
    question: How does a runner ask GitLab for a job to execute?
  - id: putApiV4JobsId
    intent: Update a job's state
    question: How does a runner report a job as running, success or failed?
  - id: getApiV4JobsIdRuntimeEnvironmentKey
    intent: Get a job's runtime environment key
    question: How does a runner resume a suspended job?
  - id: patchApiV4JobsIdTrace
    intent: Append a chunk of job trace
    question: How does a runner send build log output for a job?
  - id: postApiV4JobsIdArtifactsAuthorize
    intent: Authorize uploading job artifacts
    question: How does a runner get permission to upload artifacts for a job?
  - id: postApiV4JobsIdArtifacts
    intent: Upload job artifacts
    question: How does a runner upload the artifacts a job produced?
  - id: getApiV4JobsIdArtifacts
    intent: Download job artifacts
    question: How do I download the artifacts a job produced?
  phrasing_ops: 8
  slug: gitlab-jobs-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Use this API to retrieve information about [SSH keys](https://docs.gitlab.com/user/ssh/), manage a user's SSH and [GPG keys](https://docs.gitlab.com/user/project/repository/signed_commits/gpg/), and m
  name: GitLab Keys API
  phrasing_intents:
  - id: postApiV4UsersUserIdKeys
    intent: Add an SSH key to a user
    question: How do I add a new SSH key to a user's account?
  - id: getApiV4UsersUserIdKeys
    intent: List a user's SSH keys
    question: Which SSH keys are set up on a user's account?
  - id: getApiV4UsersIdKeysKeyId
    intent: Get one SSH key on a user
    question: What are the details of a single SSH key on a user?
  - id: deleteApiV4UsersIdKeysKeyId
    intent: Delete an SSH key from a user
    question: How do I remove an SSH key from a user's account?
  - id: postApiV4UsersIdGpgKeys
    intent: Add a GPG key to a user
    question: How do I add a GPG key to a user's account?
  - id: getApiV4UsersIdGpgKeys
    intent: List a user's GPG keys
    question: Which GPG keys are on a user's account?
  - id: getApiV4UsersIdGpgKeysKeyId
    intent: Get one GPG key on a user
    question: What are the details of a single GPG key on a user?
  - id: deleteApiV4UsersIdGpgKeysKeyId
    intent: Delete a GPG key from a user
    question: How do I remove a GPG key from a user's account?
  phrasing_ops: 23
  slug: gitlab-keys-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to list the namespaces enabled for the knowledge graph, and to enable or disable an individual namespace. These endpoints require administrator access to the instance.
  name: GitLab Knowledge graph API
  phrasing_intents:
  - id: getApiV4AdminKnowledgeGraphNamespaces
    intent: List namespaces with Knowledge Graph enabled
    question: Which namespaces have the Knowledge Graph feature turned on?
  - id: putApiV4AdminKnowledgeGraphNamespacesId
    intent: Enable Knowledge Graph for a namespace
    question: How do I turn on Knowledge Graph for a project namespace?
  - id: deleteApiV4AdminKnowledgeGraphNamespacesId
    intent: Disable Knowledge Graph for a namespace
    question: How do I stop Knowledge Graph indexing for a namespace?
  phrasing_ops: 3
  slug: gitlab-knowledge-graph-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Use this API to manage [labels](https://docs.gitlab.com/user/project/labels/) for both projects and groups. For the difference between the two, see [types of labels](https://docs.gitlab.com/user/proje
  name: GitLab Labels API
  phrasing_intents:
  - id: getApiV4ProjectsIdLabels
    intent: List a project's labels
    question: What labels exist in my GitLab project?
  - id: postApiV4ProjectsIdLabels
    intent: Create a project label
    question: How do I create a new label in a project?
  - id: putApiV4ProjectsIdLabels
    intent: Rename or recolor a project label (deprecated)
    question: Can I rename a project label by its ID instead of its name?
  - id: deleteApiV4ProjectsIdLabels
    intent: Delete a project label by name (deprecated)
    question: Can I delete a project label by its name instead of its ID?
  - id: getApiV4ProjectsIdLabelsName
    intent: Get a project label
    question: What color and priority does a specific project label have?
  - id: putApiV4ProjectsIdLabelsName
    intent: Update a project label's name, color or priority
    question: Can I change the color of a label that belongs to a single project?
  - id: deleteApiV4ProjectsIdLabelsName
    intent: Delete a project label
    question: How do I delete a label from a project by name?
  - id: putApiV4ProjectsIdLabelsPromote
    intent: Promote a project label to a group label (deprecated)
    question: Can I promote a project label to a group label by name?
  phrasing_ops: 16
  slug: gitlab-labels-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to search the LDAP groups available to an instance, and to [manage group memberships with LDAP](https://docs.gitlab.com/user/group/access_and_permissions/#manage-group-memberships-with-ld
  name: GitLab LDAP API
  phrasing_intents:
  - id: getApiV4GroupsIdLdapGroupLinks
    intent: List LDAP group links for a group
    question: Which LDAP groups are linked to a GitLab group?
  - id: postApiV4GroupsIdLdapGroupLinks
    intent: Link an LDAP group to a group
    question: How do I sync an LDAP group with a GitLab group?
  - id: deleteApiV4GroupsIdLdapGroupLinks
    intent: Unlink an LDAP group from a group
    question: How do I unlink an LDAP group from a GitLab group?
  - id: deleteApiV4GroupsIdLdapGroupLinksCn
    intent: Unlink an LDAP group (deprecated)
    question: Is the older per-CN LDAP group unlink still supported?
  - id: deleteApiV4GroupsIdLdapGroupLinksProviderCn
    intent: Unlink an LDAP group for one provider (deprecated)
    question: Can I unlink an LDAP group for a specific provider with the deprecated endpoint?
  - id: getApiV4LdapGroups
    intent: List all LDAP groups
    question: What LDAP groups exist on my GitLab instance?
  - id: getApiV4LdapProviderGroups
    intent: List LDAP groups for one provider
    question: Which LDAP groups does a particular LDAP provider have?
  - id: postApiV4GroupsIdLdapSync
    intent: Sync a group with its LDAP group
    question: How do I sync a group with its linked LDAP group?
  phrasing_ops: 8
  slug: gitlab-ldap-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: 'Use this API to add, retrieve, and delete the license that [activates GitLab Enterprise Edition](https://docs.gitlab.com/administration/license_file/). These endpoints require administrator access to '
  name: GitLab Licenses API
  phrasing_intents:
  - id: getApiV4ProjectsIdManagedLicenses
    intent: List a project's software license policies
    question: Which open source licenses are allowed in my project?
  - id: postApiV4ProjectsIdManagedLicenses
    intent: Create a software license policy in a project
    question: How do I add a new allowed license to a project?
  - id: getApiV4ProjectsIdManagedLicensesManagedLicenseId
    intent: Get one software license policy
    question: What approval status does a particular license policy have?
  - id: patchApiV4ProjectsIdManagedLicensesManagedLicenseId
    intent: Update a software license policy
    question: Can I change the approval status of an existing license policy?
  - id: deleteApiV4ProjectsIdManagedLicensesManagedLicenseId
    intent: Delete a software license policy
    question: How do I remove a license policy from a project?
  - id: getApiV4License
    intent: Get the current license
    question: What GitLab license is currently installed?
  - id: postApiV4License
    intent: Create a license
    question: How do I upload a new GitLab license?
  - id: getApiV4LicenseUsageExport
    intent: Download license usage data
    question: Can I download usage data for my current license?
  phrasing_ops: 12
  slug: gitlab-licenses-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to render [Markdown](https://docs.gitlab.com/user/markdown/) content as HTML. All requests to this API must be [authenticated](https://docs.gitlab.com/api/rest/authentication/). > [!note]
  name: GitLab Markdown API
  phrasing_intents:
  - id: postApiV4Markdown
    intent: Render Markdown to HTML
    question: How do I turn a Markdown snippet into HTML?
  phrasing_ops: 1
  slug: gitlab-markdown-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to connect Model Context Protocol (MCP) clients to the GitLab MCP server.
  name: GitLab MCP API
  phrasing_intents:
  - id: postApiV4Mcp
    intent: Handle Model Context Protocol requests
    question: How do I send a Model Context Protocol request to the server?
  - id: getApiV4Mcp
    intent: Listen for Model Context Protocol responses
    question: How does my agent receive responses from the Model Context Protocol server?
  phrasing_ops: 2
  slug: gitlab-mcp-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to interact with member roles for your GitLab.com groups or entire GitLab Self-Managed instance.
  name: GitLab Member roles API
  phrasing_intents:
  - id: getApiV4GroupsIdMemberRoles
    intent: List a group's member roles
    question: Which member roles are defined in a particular group?
  - id: postApiV4GroupsIdMemberRoles
    intent: Add a member role to a group
    question: How do I add a custom role to a group?
  - id: deleteApiV4GroupsIdMemberRolesMemberRoleId
    intent: Remove a member role from a group
    question: How do I remove a custom role from a group?
  - id: getApiV4MemberRoles
    intent: List instance member roles
    question: What member roles exist across the whole GitLab instance?
  - id: postApiV4MemberRoles
    intent: Create an instance member role
    question: How do I create a custom role for the whole instance?
  - id: deleteApiV4MemberRolesMemberRoleId
    intent: Delete an instance member role
    question: How do I delete a custom role from the instance?
  - id: getApiV4AdminMemberRoles
    intent: List custom admin roles
    question: Which custom admin roles are configured on the instance?
  - id: postApiV4AdminMemberRoles
    intent: Create a custom admin role
    question: How do I create a custom admin role with read-only admin access?
  phrasing_ops: 9
  slug: gitlab-member-roles-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Use this API to manage the [members](https://docs.gitlab.com/user/project/members/) of a group or a project, including inherited memberships, membership approvals, and the billable members of a group.
  name: GitLab Members API
  phrasing_intents:
  - id: getApiV4GroupsIdMembers
    intent: List direct members of a group
    question: Who are the direct members of a group, not counting inherited members?
  - id: postApiV4GroupsIdMembers
    intent: Add a member to a group
    question: How do I add a user to a group by username?
  - id: getApiV4GroupsIdMembersAll
    intent: List all members of a group
    question: Which users are members of a group, including inherited and invited members?
  - id: getApiV4GroupsIdMembersUserId
    intent: Get a direct member of a group
    question: What access level does a specific user have as a direct member of a group?
  - id: putApiV4GroupsIdMembersUserId
    intent: Change a group member's access level
    question: How do I promote a user to a higher access level in a group?
  - id: deleteApiV4GroupsIdMembersUserId
    intent: Remove a direct member from a group
    question: How do I remove a user from a group they are a direct member of?
  - id: getApiV4GroupsIdMembersAllUserId
    intent: Get any member of a group
    question: What access level does a user hold in a group, including inherited membership?
  - id: getApiV4ProjectsIdMembers
    intent: List direct members of a project
    question: Who are the direct members of a project?
  phrasing_ops: 23
  slug: gitlab-members-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [merge request approvals](https://docs.gitlab.com/user/project/merge_requests/approvals/) and the group and project [approval settings](https://docs.gitlab.com/user/project/merg
  name: GitLab Merge request approvals API
  phrasing_intents:
  - id: getApiV4ProjectsIdMergeRequestsMergeRequestIidApprovalRules
    intent: List approval rules on a merge request
    question: Which approval rules are set on a merge request?
  - id: postApiV4ProjectsIdMergeRequestsMergeRequestIidApprovalRules
    intent: Add an approval rule to a merge request
    question: How do I require a certain number of approvals on a merge request?
  - id: getApiV4ProjectsIdMergeRequestsMergeRequestIidApprovalRulesApprovalRuleId
    intent: Get one approval rule on a merge request
    question: Who is required to approve a specific rule on a merge request?
  - id: putApiV4ProjectsIdMergeRequestsMergeRequestIidApprovalRulesApprovalRuleId
    intent: Update an approval rule on a merge request
    question: How do I change the number of approvals a merge request rule needs?
  - id: deleteApiV4ProjectsIdMergeRequestsMergeRequestIidApprovalRulesApprovalRuleId
    intent: Delete an approval rule from a merge request
    question: How do I remove an approval rule from a merge request?
  - id: getApiV4ProjectsIdMergeRequestApprovalSetting
    intent: Get a project's merge request approval settings
    question: What approval settings does a project have?
  - id: putApiV4ProjectsIdMergeRequestApprovalSetting
    intent: Update a project's merge request approval settings
    question: How do I require a password to approve a merge request?
  - id: getApiV4GroupsIdMergeRequestApprovalSetting
    intent: Get a group's merge request approval settings
    question: What approval settings does a group have?
  phrasing_ops: 15
  slug: gitlab-merge-request-approvals-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: 'Use this API to manage [merge requests](https://docs.gitlab.com/user/project/merge_requests/) in a project, and to list the merge requests across a group or an entire instance. You can: - Automate any'
  name: GitLab Merge requests API
  phrasing_intents:
  - id: getApiV4ProjectsIdMergeRequestsMergeRequestIidBlocks
    intent: List merge requests that block a merge request
    question: Which merge requests block a given merge request?
  - id: postApiV4ProjectsIdMergeRequestsMergeRequestIidBlocks
    intent: Block a merge request on another
    question: How do I make a merge request wait for another to merge?
  - id: getApiV4ProjectsIdMergeRequestsMergeRequestIidBlocksBlockId
    intent: Get one merge request dependency
    question: What does a specific merge request dependency say?
  - id: deleteApiV4ProjectsIdMergeRequestsMergeRequestIidBlocksBlockId
    intent: Unblock a merge request
    question: How do I remove a dependency that's blocking a merge request?
  - id: getApiV4ProjectsIdMergeRequestsMergeRequestIidBlockees
    intent: List merge requests blocked by a merge request
    question: Which merge requests are waiting on a given merge request?
  - id: getApiV4ProjectsIdMergeRequestsMergeRequestIidVersions
    intent: List a merge request's diff versions
    question: What diff versions exist for a merge request?
  - id: getApiV4ProjectsIdMergeRequestsMergeRequestIidVersionsVersionId
    intent: Get one diff version of a merge request
    question: Can I see the unified diff for one version of a merge request?
  - id: postApiV4ProjectsIdCreateCiConfig
    intent: Create a merge request to add CI config
    question: How do I add a CI configuration file to a project with a merge request?
  phrasing_ops: 38
  slug: gitlab-merge-requests-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to retrieve the [merge trains](https://docs.gitlab.com/ci/pipelines/merge_trains/) of a project. These endpoints require the Developer, Maintainer, or Owner role, and support [offset-base
  name: GitLab Merge trains API
  phrasing_intents:
  - id: getApiV4ProjectsIdMergeTrains
    intent: List a project's merge trains
    question: Which merge trains exist in my project?
  - id: getApiV4ProjectsIdMergeTrainsTargetBranch
    intent: List merge requests in a merge train
    question: What merge requests are queued in a merge train for a branch?
  - id: getApiV4ProjectsIdMergeTrainsMergeRequestsMergeRequestIid
    intent: Check a merge request's train status
    question: Is a particular merge request in a merge train?
  - id: postApiV4ProjectsIdMergeTrainsMergeRequestsMergeRequestIid
    intent: Add a merge request to a merge train
    question: How do I queue a merge request into a merge train?
  phrasing_ops: 4
  slug: gitlab-merge-trains-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to upload, list, update, and delete the metric images attached to an issue, such as the charts attached to an [incident](https://docs.gitlab.com/operations/incident_management/incidents/)
  name: GitLab Metric images API
  phrasing_intents:
  - id: postApiV4ProjectsIdIssuesIssueIidMetricImagesAuthorize
    intent: Authorize an incident metric image upload
    question: How do I get a link to upload a metric chart screenshot for an incident?
  - id: postApiV4ProjectsIdIssuesIssueIidMetricImages
    intent: Upload a metric chart screenshot to an incident
    question: How do I attach a screenshot of metric charts to an incident?
  - id: getApiV4ProjectsIdIssuesIssueIidMetricImages
    intent: List metric images on an incident
    question: Which metric chart screenshots are attached to an incident?
  - id: putApiV4ProjectsIdIssuesIssueIidMetricImagesMetricImageId
    intent: Update a metric image on an incident
    question: Can I change the link on a metric image already attached to an incident?
  - id: deleteApiV4ProjectsIdIssuesIssueIidMetricImagesMetricImageId
    intent: Delete a metric image from an incident
    question: How do I remove a chart screenshot from an incident?
  phrasing_ops: 5
  slug: gitlab-metric-images-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to retrieve the definitions of the metrics that GitLab collects for [Service Ping](https://docs.gitlab.com/development/internal_analytics/service_ping/).
  name: GitLab Metrics API
  phrasing_intents:
  - id: getApiV4UsageDataMetricDefinitions
    intent: Download metric definitions
    question: Where can I get the metric definitions GitLab uses for usage data?
  phrasing_ops: 1
  slug: gitlab-metrics-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to mark GitLab database migrations as successful, so that a deployment can proceed without re-running them. These endpoints are available for GitLab Self-Managed and require administrator
  name: GitLab Migrations API
  phrasing_intents:
  - id: getApiV4AdminMigrationsPending
    intent: List pending database migrations
    question: Which database migrations are still pending on my instance?
  - id: postApiV4AdminMigrationsTimestampMark
    intent: Mark a migration as skipped
    question: How do I skip a failing migration so it isn't run by db:migrate?
  phrasing_ops: 2
  slug: gitlab-migrations-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [milestones](https://docs.gitlab.com/user/project/milestones/) for both projects and groups.
  name: GitLab Milestones API
  phrasing_intents:
  - id: getApiV4ProjectsIdMilestones
    intent: List a project's milestones
    question: What milestones are set for a project?
  - id: postApiV4ProjectsIdMilestones
    intent: Create a project milestone
    question: How do I add a due date to a milestone in a project?
  - id: getApiV4ProjectsIdMilestonesMilestoneId
    intent: Get a project milestone
    question: What are the dates and description of one project milestone?
  - id: putApiV4ProjectsIdMilestonesMilestoneId
    intent: Update a project milestone
    question: How do I change the due date of a project milestone?
  - id: deleteApiV4ProjectsIdMilestonesMilestoneId
    intent: Delete a project milestone
    question: How do I delete a milestone from a project?
  - id: getApiV4ProjectsIdMilestonesMilestoneIdIssues
    intent: List issues assigned to a project milestone
    question: Which issues are assigned to a project milestone?
  - id: getApiV4ProjectsIdMilestonesMilestoneIdMergeRequests
    intent: List merge requests assigned to a project milestone
    question: Which merge requests are in a project milestone?
  - id: postApiV4ProjectsIdMilestonesMilestoneIdPromote
    intent: Promote a project milestone to a group milestone
    question: How do I promote a project milestone to the group level?
  phrasing_ops: 17
  slug: gitlab-milestones-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to upload and download the files attached to a version of a machine learning model in the [model registry](https://docs.gitlab.com/user/project/ml/model_registry/). To create models and m
  name: GitLab ML Model Registry API
  phrasing_intents:
  - id: putApiV4ProjectsIdPackagesMlModelsModelVersionIdFilesFileNameAuthorize
    intent: Authorize a model package file upload
    question: How do I authorize a model package file before uploading it?
  - id: putApiV4ProjectsIdPackagesMlModelsModelVersionIdFilesPathFileNameAuthorize
    intent: Authorize a model package file
    question: How do I authorize a model package file once it's staged?
  - id: putApiV4ProjectsIdPackagesMlModelsModelVersionIdFilesFileName
    intent: Upload a model package file
    question: How do I upload a model package file to a model version?
  - id: getApiV4ProjectsIdPackagesMlModelsModelVersionIdFilesFileName
    intent: Download a model package file
    question: How do I download a model package file from a model version?
  - id: putApiV4ProjectsIdPackagesMlModelsModelVersionIdFilesPathFileName
    intent: Upload a model package file
    question: How do I upload a model file into a packaged model version?
  - id: getApiV4ProjectsIdPackagesMlModelsModelVersionIdFilesPathFileName
    intent: Download a nested model package file
    question: Can I download a model package file from a subdirectory of a model version?
  phrasing_ops: 6
  slug: gitlab-ml-model-registry-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to track machine learning experiments, runs, and metrics, and to manage the [model registry](https://docs.gitlab.com/user/project/ml/model_registry/). These endpoints implement the MLflow
  name: GitLab ML Ops API
  phrasing_intents:
  - id: getApiV4ProjectsIdMlMlflowApi20MlflowArtifactsArtifacts
    intent: List MLflow artifacts in a project
    question: Which MLflow artifacts are stored in my GitLab project?
  - id: getApiV4ProjectsIdMlMlflowApi20MlflowArtifactsArtifactsModelVersionFilePath
    intent: Download an MLflow artifact file
    question: How do I download a specific file from an MLflow model version?
  - id: postApiV4ProjectsIdMlMlflowApi20MlflowRegisteredModelsCreate
    intent: Create a registered ML model
    question: How do I register a new ML model in my project?
  - id: getApiV4ProjectsIdMlMlflowApi20MlflowRegisteredModelsGet
    intent: Get a registered ML model
    question: What details are stored for a registered ML model?
  - id: patchApiV4ProjectsIdMlMlflowApi20MlflowRegisteredModelsUpdate
    intent: Update a registered ML model
    question: How do I change the description of an existing registered model?
  - id: postApiV4ProjectsIdMlMlflowApi20MlflowRegisteredModelsGetLatestVersions
    intent: Get the latest version of a registered model
    question: What is the most recent version of a registered ML model?
  - id: deleteApiV4ProjectsIdMlMlflowApi20MlflowRegisteredModelsDelete
    intent: Delete a registered ML model
    question: How do I delete a registered ML model?
  - id: getApiV4ProjectsIdMlMlflowApi20MlflowRegisteredModelsSearch
    intent: Search registered ML models
    question: Which registered models exist in my project?
  phrasing_ops: 30
  slug: gitlab-mlops-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to mobile push subscriptions.
  name: GitLab Mobile push subscriptions API
  phrasing_intents:
  - id: postApiV4UserPushSubscriptions
    intent: Register a device for push notifications
    question: How do I register my phone's APNs token so I get GitLab push notifications?
  - id: deleteApiV4UserPushSubscriptions
    intent: Unregister a device from push notifications
    question: How do I stop push notifications going to a device I no longer use?
  phrasing_ops: 2
  slug: gitlab-mobile-push-subscriptions-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to namespace projects.
  name: GitLab Namespace projects API
  phrasing_intents:
  - id: getApiV4InternalGitlabSubscriptionsNamespacesIdProjects
    intent: List a namespace's projects with license data
    question: Which open-source projects belong to a namespace, with license data?
  phrasing_ops: 1
  slug: gitlab-namespace-projects-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: 'Use this API to interact with namespaces, a special resource category used to organize users and groups. For more information, see [namespaces](https://docs.gitlab.com/user/namespace/). This API uses '
  name: GitLab Namespaces API
  phrasing_intents:
  - id: getApiV4NamespacesIdGitlabSubscription
    intent: Get a namespace's GitLab subscription
    question: What GitLab subscription details are on a namespace?
  - id: putApiV4NamespacesId
    intent: Update a namespace's limits and subscription
    question: How do I change a namespace's shared runners minutes limit?
  - id: getApiV4NamespacesId
    intent: Get a namespace's details
    question: What are the details of a particular namespace?
  - id: postApiV4NamespacesIdStorageLimitExclusion
    intent: Exclude a namespace from storage limits
    question: How do I exempt a namespace from its storage limit?
  - id: deleteApiV4NamespacesIdStorageLimitExclusion
    intent: Remove a namespace's storage limit exclusion
    question: How do I reinstate storage limits on a namespace I excluded?
  - id: getApiV4NamespacesStorageLimitExclusions
    intent: List all storage limit exclusions
    question: Which namespaces are excluded from storage limits?
  - id: getApiV4Namespaces
    intent: List namespaces
    question: Which namespaces exist on my GitLab instance?
  - id: getApiV4NamespacesIdExists
    intent: Check if a namespace path is available
    question: Is a namespace path still free to use?
  phrasing_ops: 8
  slug: gitlab-namespaces-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: 'Use this API to manage the comments and system records attached to GitLab content. You can: - Create and modify comments on issues, merge requests, epics, snippets, commits, and wiki pages. - Retrieve'
  name: GitLab Notes API
  phrasing_intents:
  - id: getApiV4ProjectsIdIssuesNoteableIdNotes
    intent: List notes on an issue
    question: What comments have been left on a particular issue?
  - id: postApiV4ProjectsIdIssuesNoteableIdNotes
    intent: Comment on an issue
    question: How do I leave a comment on a GitLab issue?
  - id: getApiV4ProjectsIdIssuesNoteableIdNotesNoteId
    intent: Get one issue note
    question: What does a specific comment on an issue say?
  - id: putApiV4ProjectsIdIssuesNoteableIdNotesNoteId
    intent: Edit an issue note
    question: How do I edit a comment I already left on an issue?
  - id: deleteApiV4ProjectsIdIssuesNoteableIdNotesNoteId
    intent: Delete an issue note
    question: How do I delete a comment from an issue?
  - id: getApiV4ProjectsIdMergeRequestsNoteableIdNotes
    intent: List notes on a merge request
    question: What comments have been left on a merge request?
  - id: postApiV4ProjectsIdMergeRequestsNoteableIdNotes
    intent: Comment on a merge request
    question: How do I leave a comment on a merge request?
  - id: getApiV4ProjectsIdMergeRequestsNoteableIdNotesNoteId
    intent: Get one merge request note
    question: What does a specific comment on a merge request say?
  phrasing_ops: 35
  slug: gitlab-notes-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 1
  description: Use this API to retrieve and update [notification settings](https://docs.gitlab.com/user/profile/notifications/) globally for your account, or for an individual group or project, which overrides the g
  name: GitLab Notification settings API
  phrasing_intents:
  - id: getApiV4NotificationSettings
    intent: Get global notification settings
    question: What global notification level and email address are set for my account?
  - id: putApiV4NotificationSettings
    intent: Update global notification settings
    question: How do I change the global notification level for my account?
  - id: getApiV4GroupsIdNotificationSettings
    intent: Get a group's notification settings
    question: What notification level is set for a specific group?
  - id: putApiV4GroupsIdNotificationSettings
    intent: Update a group's notification settings
    question: How do I change the notification level for a group?
  - id: getApiV4ProjectsIdNotificationSettings
    intent: Get a project's notification settings
    question: What notification level is set for a specific project?
  - id: putApiV4ProjectsIdNotificationSettings
    intent: Update a project's notification settings
    question: How do I change the notification level for a project?
  phrasing_ops: 6
  slug: gitlab-notification-settings-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to retrieve the server configuration that the workspaces agent requires. This endpoint is internal and used by GitLab components.
  name: GitLab OAuth applications API
  phrasing_intents:
  - id: getApiV4InternalAgentsAgentwServerConfig
    intent: Get the Workspaces server config
    question: What configuration does the Workspaces HTTP server use?
  phrasing_ops: 1
  slug: gitlab-oauth-applications-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to start and track offline transfer exports and imports, which migrate data between GitLab instances that cannot reach each other over a network.
  name: GitLab Offline transfers API
  phrasing_intents:
  - id: postApiV4OfflineExports
    intent: Start an offline export to object storage
    question: How do I export a group to an S3 bucket for an offline migration?
  - id: getApiV4OfflineExports
    intent: List offline transfer exports
    question: Which offline exports have been started for a group migration?
  - id: getApiV4OfflineExportsId
    intent: Get an offline export's details
    question: What is the status of a specific offline export?
  - id: postApiV4OfflineImports
    intent: Import an offline export into a group
    question: How do I import a group from an offline export in object storage?
  phrasing_ops: 4
  slug: gitlab-offline-transfers-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to query [GitLab Orbit](https://docs.gitlab.com/orbit/), which indexes a group's software development lifecycle. > [!note] > The availability of these endpoints is controlled by a feature
  name: GitLab Orbit API
  phrasing_intents:
  - id: postApiV4OrbitQuery
    intent: Run a raw Orbit query
    question: How do I run a GraphQL query against the Orbit gRPC service?
  - id: postApiV4OrbitQueryName
    intent: Run a named Orbit query
    question: How do I run a server-defined Orbit query by name?
  - id: postApiV4OrbitContext
    intent: Get entity context from Orbit
    question: How do I get a PostgreSQL summary for a GitLab entity?
  - id: getApiV4OrbitQueryTemplates
    intent: List Orbit named query templates
    question: What named queries are available to me in Orbit?
  - id: getApiV4OrbitSchema
    intent: Get the Orbit schema
    question: What types and fields does the Orbit gRPC service expose?
  - id: getApiV4OrbitStatus
    intent: Check Orbit access and health
    question: Is Orbit available to me right now?
  - id: getApiV4OrbitSkills
    intent: List deployed Orbit skills
    question: Which Orbit skills are deployed on my instance?
  - id: getApiV4OrbitSkillsName
    intent: Get a deployed Orbit skill
    question: How do I see the full tree of a deployed Orbit skill?
  phrasing_ops: 10
  slug: gitlab-orbit-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to interact with GitLab organizations. For more information, see [organizations](https://docs.gitlab.com/user/organization/).
  name: GitLab Organizations API
  phrasing_intents:
  - id: getApiV4InternalOrgMoverMaintenanceState
    intent: Check an organization's maintenance state
    question: Is the organization currently in maintenance?
  - id: getApiV4InternalOrgMoverMaintenanceReadiness
    intent: Check if an organization is ready to go into maintenance
    question: Is an organization drained and safe to enter maintenance?
  - id: postApiV4InternalOrgMoverStartMaintenance
    intent: Start maintenance on an organization
    question: How do I start maintenance on an organization?
  - id: postApiV4InternalOrgMoverConfirmMaintenance
    intent: Confirm maintenance on an organization
    question: How do I confirm an organization is drained and move it into maintenance?
  - id: postApiV4InternalOrgMoverCancelMaintenance
    intent: Cancel maintenance on an organization
    question: How do I abort maintenance initialization before an organization goes into maintenance?
  - id: postApiV4InternalOrgMoverExitMaintenance
    intent: Exit maintenance on an organization
    question: How do I bring an organization back from maintenance to active?
  - id: postApiV4Organizations
    intent: Create an organization
    question: How do I create a new organization?
  - id: deleteApiV4OrganizationsId
    intent: Soft-delete an organization
    question: How do I soft-delete an organization?
  phrasing_ops: 9
  slug: gitlab-organizations-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage the [packages](https://docs.gitlab.com/user/packages/package_registry/) stored in a project or a group.
  name: GitLab Packages API
  phrasing_intents:
  - id: getApiV4ProjectsIdPackages
    intent: List packages in a project
    question: Which packages are published in my project?
  - id: getApiV4ProjectsIdPackagesPackageId
    intent: Get a project package
    question: What is the status of one package in my project?
  - id: deleteApiV4ProjectsIdPackagesPackageId
    intent: Delete a project package
    question: How do I remove a package from my GitLab project?
  - id: getApiV4ProjectsIdPackagesPackageIdPipelines
    intent: List pipelines that built a package
    question: Which pipelines built a particular package?
  - id: getApiV4ProjectsIdPackagesPackageIdPackageFiles
    intent: List files in a package
    question: What files make up a package?
  - id: deleteApiV4ProjectsIdPackagesPackageIdPackageFilesPackageFileId
    intent: Delete a package file
    question: How do I delete just one file inside a package?
  - id: getApiV4ProjectsIdPackagesPackageIdPackageFilesPackageFileIdDownload
    intent: Download a package file
    question: How do I download a file inside a package?
  - id: getApiV4PackagesMavenPathFileName
    intent: Download a Maven package file
    question: How do I download a Maven package file from the instance?
  phrasing_ops: 23
  slug: gitlab-packages-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: 'Use this API to interact with the Cargo package registry, including its sparse index, registry configuration, and crate downloads. Generally these endpoints are used by Cargo itself and are not meant '
  name: 'GitLab Packages: Cargo API'
  phrasing_intents:
  - id: getApiV4ProjectsIdPackagesCargoConfigJson
    intent: Get the Cargo config.json for a project
    question: Where does Cargo get its configuration for a GitLab Packages registry?
  - id: getApiV4ProjectsIdPackagesCargo1PackageName
    intent: Get a 1-character Cargo crate's sparse index
    question: How do I list the versions of a short-named Cargo crate?
  - id: getApiV4ProjectsIdPackagesCargo2PackageName
    intent: Get a Cargo crate's sparse index
    question: What versions of a cargo package are published in a project?
  - id: getApiV4ProjectsIdPackagesCargo3FirstCharPackageName
    intent: Get a 3-character Cargo crate's sparse index
    question: How do I read the version list for a crate whose name starts with three characters?
  - id: getApiV4ProjectsIdPackagesCargoPrefix1Prefix2PackageName
    intent: Get a long-named Cargo crate's sparse index
    question: How does Cargo read the version list for a crate with a long name?
  - id: getApiV4ProjectsIdPackagesCargoPackageNamePackageVersionDownload
    intent: Download a Cargo crate
    question: How do I download a specific version of a Cargo crate from GitLab Packages?
  - id: putApiV4ProjectsIdPackagesCargoApiV1CratesNew
    intent: Publish a Cargo crate
    question: How do I publish a new Cargo crate to a project's package registry?
  phrasing_ops: 7
  slug: gitlab-packages-cargo-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to interact with the [Composer package manager client](https://docs.gitlab.com/user/packages/composer_repository/). > [!warning] > This API is used by the [Composer package manager client
  name: 'GitLab Packages: Composer API'
  phrasing_intents:
  - id: getApiV4GroupIdDashPackagesComposerPackages
    intent: Get Composer repository URL templates for a group
    question: How do I get the repository URL templates for a group's Composer packages?
  - id: getApiV4GroupIdDashPackagesComposerPSha
    intent: List all Composer packages for a group
    question: Which Composer packages exist in a group?
  - id: getApiV4GroupIdDashPackagesComposerP2PackageName
    intent: Get Composer v2 package metadata for a group
    question: What versions of a Composer package exist in a group?
  - id: getApiV4GroupIdDashPackagesComposerPackageName
    intent: Get Composer package metadata for a group
    question: What versions of a Composer package are available in a group?
  - id: postApiV4ProjectsIdPackagesComposer
    intent: Create a Composer package from a branch or tag
    question: How do I package a project's branch or tag as a Composer package?
  - id: getApiV4ProjectsIdPackagesComposerArchivesPackageName
    intent: Download a Composer package archive
    question: How do I download a Composer package archive for a project?
  phrasing_ops: 6
  slug: gitlab-packages-composer-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: '> [!warning] > The Conan registry is not FIPS compliant and is disabled when FIPS mode is enabled. These > endpoints all return `404 Not Found`. Use this API to interact with the Conan package manager'
  name: 'GitLab Packages: Conan API'
  phrasing_intents:
  - id: getApiV4ProjectsIdPackagesConanV2UsersAuthenticate
    intent: Get a Conan registry JWT
    question: How do I get a bearer token to authenticate Conan package requests?
  - id: getApiV4ProjectsIdPackagesConanV2UsersCheckCredentials
    intent: Check Conan credentials
    question: Is my Conan username and password still valid for this project?
  - id: getApiV4ProjectsIdPackagesConanV2ConansSearch
    intent: Search Conan packages
    question: How do I search Conan packages in a project?
  - id: getApiV4ProjectsIdPackagesConanV2ConansPackageNamePackageVersionPackageUsernamePackageChannelSearch
    intent: List Conan package references
    question: Which package references exist for a Conan package?
  - id: getApiV4ProjectsIdPackagesConanV2ConansPackageNamePackageVersionPackageUsernamePackageChannelLatest
    intent: Get the latest Conan recipe revision
    question: When was the latest Conan recipe revision created?
  - id: getApiV4ProjectsIdPackagesConanV2ConansPackageNamePackageVersionPackageUsernamePackageChannelRevisions
    intent: List Conan recipe revisions
    question: What recipe revisions exist for a Conan package?
  - id: deleteApiV4ProjectsIdPackagesConanV2ConansPackageNamePackageVersionPackageUsernamePackageChannelRevisionsRecipeRevision
    intent: Delete a Conan recipe revision
    question: How do I delete an old Conan recipe revision?
  - id: getApiV4ProjectsIdPackagesConanV2ConansPackageNamePackageVersionPackageUsernamePackageChannelRevisionsRecipeRevisionFiles
    intent: List Conan recipe files
    question: Which files make up a Conan recipe revision?
  phrasing_ops: 59
  slug: gitlab-packages-conan-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: '> [!warning] > These endpoints are under development and are not ready for production use due to limited > functionality. The package endpoints are used by Debian package clients such as > [dput](http'
  name: 'GitLab Packages: Debian API'
  phrasing_intents:
  - id: postApiV4ProjectsIdDebianDistributions
    intent: Create a Debian distribution in a project
    question: How do I publish a Debian package repository for a project?
  - id: getApiV4ProjectsIdDebianDistributions
    intent: List Debian distributions in a project
    question: Which Debian distributions exist for a project?
  - id: getApiV4ProjectsIdDebianDistributionsCodename
    intent: Get a Debian distribution in a project
    question: What suite and components does a project's Debian distribution have?
  - id: putApiV4ProjectsIdDebianDistributionsCodename
    intent: Update a Debian distribution in a project
    question: Can I change the components of a project's Debian distribution?
  - id: deleteApiV4ProjectsIdDebianDistributionsCodename
    intent: Delete a Debian distribution from a project
    question: How do I remove a Debian distribution from a project?
  - id: getApiV4ProjectsIdDebianDistributionsCodenameKeyAsc
    intent: Download a Debian distribution key for a project
    question: Where do I get the GPG key for a project's Debian distribution?
  - id: postApiV4GroupsIdDashDebianDistributions
    intent: Create a Debian distribution in a group
    question: How do I publish a Debian package repository for a group?
  - id: getApiV4GroupsIdDashDebianDistributions
    intent: List Debian distributions in a group
    question: Which Debian distributions exist for a group?
  phrasing_ops: 34
  slug: gitlab-packages-debian-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to interact with [Helm package clients](https://docs.gitlab.com/user/packages/helm_repository/). > [!warning] > This API is used by the Helm-related package clients such as [Helm](https:/
  name: 'GitLab Packages: Helm API'
  phrasing_intents:
  - id: getApiV4ProjectsIdPackagesHelmChannelIndexYaml
    intent: Download a Helm chart index
    question: How do I download the Helm chart index for a project channel?
  - id: getApiV4ProjectsIdPackagesHelmChannelChartsFileNameTgz
    intent: Download a Helm chart
    question: How do I download a Helm chart from a project's Helm repository?
  - id: postApiV4ProjectsIdPackagesHelmApiChannelChartsAuthorize
    intent: Authorize a Helm chart upload
    question: How do I authorize a Helm chart upload from Workhorse?
  - id: postApiV4ProjectsIdPackagesHelmApiChannelCharts
    intent: Upload a Helm chart
    question: How do I publish a Helm chart to a project's Helm repository?
  phrasing_ops: 4
  slug: gitlab-packages-helm-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to interact with the [npm package manager client](https://docs.gitlab.com/user/packages/npm_registry/). > [!warning] > This API is used by the [npm package manager client](https://docs.np
  name: 'GitLab Packages: NPM API'
  phrasing_intents:
  - id: getApiV4ProjectsIdPackagesNpmDashPackagePackageNameDistTags
    intent: List a project's NPM dist tags
    question: Which dist tags point to which versions of an NPM package in my project?
  - id: putApiV4ProjectsIdPackagesNpmDashPackagePackageNameDistTagsTag
    intent: Set a project NPM dist tag
    question: How do I make a project package's latest tag point at a specific version?
  - id: deleteApiV4ProjectsIdPackagesNpmDashPackagePackageNameDistTagsTag
    intent: Remove a project NPM dist tag
    question: How do I delete a dist tag from a package in my project?
  - id: postApiV4ProjectsIdPackagesNpmDashNpmV1SecurityAdvisoriesBulk
    intent: Bulk publish NPM advisories for a project
    question: Can I push many NPM security advisories into a project at once?
  - id: postApiV4ProjectsIdPackagesNpmDashNpmV1SecurityAuditsQuick
    intent: Run a quick NPM audit on a project
    question: How do I run a fast security audit on the packages in a project?
  - id: getApiV4ProjectsIdPackagesNpmPackageNameDashFileName
    intent: Download an NPM package tarball
    question: How do I download the tarball of an NPM package from a project?
  - id: putApiV4ProjectsIdPackagesNpmPackageName
    intent: Publish or deprecate an NPM package in a project
    question: How do I publish a new NPM package to a project?
  - id: getApiV4ProjectsIdPackagesNpmPackageName
    intent: Get NPM package metadata for a project
    question: What metadata is stored for an NPM package in my project?
  phrasing_ops: 20
  slug: gitlab-packages-npm-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to interact with the [NuGet package manager client](https://docs.gitlab.com/user/packages/nuget_repository/). > [!warning] > This API is used by the [NuGet package manager client](https:/
  name: 'GitLab Packages: NuGet API'
  phrasing_intents:
  - id: getApiV4ProjectsIdPackagesNugetIndex
    intent: Get the NuGet V3 feed index for a project
    question: Where is the NuGet V3 feed index for my project?
  - id: getApiV4ProjectsIdPackagesNugetSymbolfilesFileNameSignatureSameFileName
    intent: Download a NuGet symbol file
    question: How do I download the PDB symbol file for a NuGet package in GitLab?
  - id: getApiV4ProjectsIdPackagesNugetV2
    intent: Get the NuGet V2 feed index for a project
    question: Where is the NuGet V2 feed index for a project?
  - id: putApiV4ProjectsIdPackagesNugetV2
    intent: Upload a NuGet v2 package to a project
    question: How do I publish a NuGet v2 package to a project?
  - id: getApiV4ProjectsIdPackagesNugetV2Metadata
    intent: Get the NuGet V2 feed metadata
    question: What does the NuGet V2 feed metadata look like?
  - id: getApiV4ProjectsIdPackagesNugetMetadataPackageNameIndex
    intent: Get NuGet metadata for a package name
    question: What versions exist for a NuGet package name in a project?
  - id: getApiV4ProjectsIdPackagesNugetMetadataPackageNamePackageVersion
    intent: Get NuGet metadata for a package version
    question: What details are stored for one version of a NuGet package?
  - id: getApiV4ProjectsIdPackagesNugetQuery
    intent: Search NuGet packages in a project
    question: How do I search NuGet packages in a project?
  phrasing_ops: 26
  slug: gitlab-packages-nuget-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to interact with the [PyPI package manager client](https://docs.gitlab.com/user/packages/pypi_repository/). > [!warning] > This API is used by the [PyPI package manager client](https://py
  name: 'GitLab Packages: PyPi API'
  phrasing_intents:
  - id: getApiV4GroupsIdDashPackagesPypiFilesSha256FileIdentifier
    intent: Download a group package file by SHA256
    question: How do I download a PyPI package file from a group using its SHA256 hash?
  - id: getApiV4GroupsIdDashPackagesPypiSimple
    intent: List a group's PyPI packages
    question: Which PyPI packages are published in a group?
  - id: getApiV4GroupsIdDashPackagesPypiSimplePackageName
    intent: Get a group package's simple index
    question: What does the simple index of one package in a group look like?
  - id: getApiV4ProjectsIdPackagesPypiFilesSha256FileIdentifier
    intent: Download a PyPI package file
    question: How do I download a package file from a package registry by sha256?
  - id: getApiV4ProjectsIdPackagesPypiForwardPackageNameUpstreamPath
    intent: Download a proxied PyPI package file
    question: How do I download a package I've proxied from upstream PyPI?
  - id: getApiV4ProjectsIdPackagesPypiSimple
    intent: List a project's PyPI packages
    question: Which PyPI packages are published in a project?
  - id: getApiV4ProjectsIdPackagesPypiSimplePackageName
    intent: Get a simplified PyPI listing
    question: Is there a simple index that lists PyPI packages for my project?
  - id: postApiV4ProjectsIdPackagesPypi
    intent: Upload a PyPI package to a project
    question: How do I publish a Python package to a project's PyPI repository?
  phrasing_ops: 9
  slug: gitlab-packages-pypi-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to upload RPM packages to the [package registry](https://docs.gitlab.com/user/packages/package_registry/).
  name: 'GitLab Packages: RPM API'
  phrasing_intents:
  - id: getApiV4ProjectsIdPackagesRpmRepodataFileName
    intent: Download RPM repository metadata
    question: How do I download a repomd.xml file for an RPM repository?
  - id: getApiV4ProjectsIdPackagesRpmPackageFileIdFileName
    intent: Download an RPM package file
    question: How do I download an RPM package file from a project's package registry?
  - id: postApiV4ProjectsIdPackagesRpm
    intent: Upload an RPM package
    question: How do I upload an RPM package to a project's package registry?
  - id: postApiV4ProjectsIdPackagesRpmAuthorize
    intent: Authorize an RPM upload
    question: How do I authorize a package upload from the workhorse?
  phrasing_ops: 4
  slug: gitlab-packages-rpm-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to interact with the [Ruby gems and Bundler package manager clients](https://docs.gitlab.com/user/packages/rubygems_registry/). > [!warning] > This API is used by the Ruby gems and Bundle
  name: 'GitLab Packages: RubyGem API'
  phrasing_intents:
  - id: getApiV4ProjectsIdPackagesRubygemsFileName
    intent: Download a RubyGems spec index file
    question: How do I download the specs.4.8.gz index for a package project?
  - id: getApiV4ProjectsIdPackagesRubygemsQuickMarshal48FileName
    intent: Download a gemspec file
    question: How do I download a gemspec file for a gem version in Marshal format?
  - id: getApiV4ProjectsIdPackagesRubygemsGemsFileName
    intent: Download a gem file
    question: How do I download a published gem file from a package project?
  - id: postApiV4ProjectsIdPackagesRubygemsApiV1GemsAuthorize
    intent: Authorize a gem upload
    question: How do I get an upload authorization before pushing a gem?
  - id: postApiV4ProjectsIdPackagesRubygemsApiV1Gems
    intent: Upload a gem
    question: How do I publish a gem to a package project?
  - id: getApiV4ProjectsIdPackagesRubygemsApiV1Dependencies
    intent: Get gem dependencies for a project
    question: How do I get the dependency list for gems in a package project?
  phrasing_ops: 6
  slug: gitlab-packages-rubygem-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to interact with [pipeline schedules](https://docs.gitlab.com/ci/pipelines/schedules/).
  name: GitLab Pipeline schedules API
  phrasing_intents:
  - id: getApiV4ProjectsIdPipelineSchedules
    intent: List a project's pipeline schedules
    question: Which recurring pipelines are set up in my project?
  - id: postApiV4ProjectsIdPipelineSchedules
    intent: Create a pipeline schedule
    question: How do I schedule a recurring pipeline on a branch?
  - id: getApiV4ProjectsIdPipelineSchedulesPipelineScheduleId
    intent: Get a pipeline schedule
    question: What cron and branch does a given pipeline schedule use?
  - id: putApiV4ProjectsIdPipelineSchedulesPipelineScheduleId
    intent: Update a pipeline schedule
    question: Can I change the cron of an existing pipeline schedule?
  - id: deleteApiV4ProjectsIdPipelineSchedulesPipelineScheduleId
    intent: Delete a pipeline schedule
    question: How do I stop a recurring pipeline schedule?
  - id: getApiV4ProjectsIdPipelineSchedulesPipelineScheduleIdPipelines
    intent: List pipelines triggered by a schedule
    question: Which pipelines has a pipeline schedule triggered?
  - id: postApiV4ProjectsIdPipelineSchedulesPipelineScheduleIdTakeOwnership
    intent: Take ownership of a pipeline schedule
    question: How do I claim ownership of a pipeline schedule?
  - id: postApiV4ProjectsIdPipelineSchedulesPipelineScheduleIdPlay
    intent: Run a pipeline schedule now
    question: Can I trigger a pipeline schedule immediately instead of waiting for its cron?
  phrasing_ops: 12
  slug: gitlab-pipeline-schedules-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Use this API to manage [CI/CD pipelines](https://docs.gitlab.com/ci/pipelines/) and the [jobs](https://docs.gitlab.com/ci/jobs/) they run.
  name: GitLab Pipelines API
  phrasing_intents:
  - id: getApiV4Pipelines
    intent: List pipelines triggered by me
    question: Which pipelines have I triggered across all my projects?
  - id: getApiV4ProjectsIdPipelines
    intent: List a project's pipelines
    question: Which pipelines ran in my project?
  - id: postApiV4ProjectsIdPipeline
    intent: Create a pipeline in a project
    question: How do I trigger a new pipeline on a branch in a project?
  - id: getApiV4ProjectsIdPipelinesLatest
    intent: Get the latest pipeline on a branch
    question: What was the last pipeline that ran on my branch?
  - id: getApiV4ProjectsIdPipelinesPipelineId
    intent: Get a pipeline's details
    question: What are the details of a specific pipeline?
  - id: deleteApiV4ProjectsIdPipelinesPipelineId
    intent: Delete a pipeline
    question: How do I delete a pipeline from a project?
  - id: getApiV4ProjectsIdPipelinesPipelineIdJobs
    intent: List a pipeline's jobs
    question: Which jobs ran in a pipeline?
  - id: getApiV4ProjectsIdPipelinesPipelineIdBridges
    intent: List a pipeline's bridge jobs (deprecated)
    question: How do I list the bridge jobs of a pipeline with the deprecated endpoint?
  phrasing_ops: 15
  slug: gitlab-pipelines-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to retrieve and change the application limits of a subscription plan. The available plans depend on the GitLab edition. In the Community Edition, only the `default` plan exists. The Enter
  name: GitLab Plan limits API
  phrasing_intents:
  - id: getApiV4ApplicationPlanLimits
    intent: Get the limits of a plan
    question: What is the maximum number of CI jobs allowed on my GitLab plan?
  - id: putApiV4ApplicationPlanLimits
    intent: Change a plan's limits
    question: How do I raise the maximum file size for packages on a plan?
  phrasing_ops: 2
  slug: gitlab-plan-limits-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [project aliases](https://docs.gitlab.com/user/project/working_with_projects/#project-aliases). After you create an alias for a project, users can clone the repository with that
  name: GitLab Project alias API
  phrasing_intents:
  - id: getApiV4ProjectAliases
    intent: List project aliases
    question: Which project aliases exist on my GitLab instance?
  - id: postApiV4ProjectAliases
    intent: Create a project alias
    question: How do I alias a project so it can be reached by another name?
  - id: getApiV4ProjectAliasesName
    intent: Get a project alias
    question: What project does a given alias point to?
  - id: deleteApiV4ProjectAliasesName
    intent: Delete a project alias
    question: How do I remove a project alias I no longer need?
  phrasing_ops: 4
  slug: gitlab-project-alias-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to retrieve and change a project's [merge request approval configuration](https://docs.gitlab.com/user/project/merge_requests/approvals/settings/), such as the number of approvals a merge
  name: GitLab Project approvals API
  phrasing_intents:
  - id: getApiV4ProjectsIdApprovals
    intent: Get a project's approval settings
    question: How many approvals does a merge request need in my project?
  - id: postApiV4ProjectsIdApprovals
    intent: Set a project's approval settings
    question: How do I require a certain number of approvals before a merge request can be merged?
  phrasing_ops: 2
  slug: gitlab-project-approvals-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to interact with the Google Cloud integration. For more information, see [GitLab and Google Cloud integration](https://docs.gitlab.com/ci/gitlab_google_cloud_integration/).
  name: GitLab Project Google Cloud integration API
  phrasing_intents:
  - id: getApiV4ProjectsIdGoogleCloudSetupIntegrationsSh
    intent: Get the Google Cloud integration setup script
    question: How do I get the script to set up Google Cloud integration for my project?
  - id: getApiV4ProjectsIdGoogleCloudSetupRunnerDeploymentProjectSh
    intent: Get the script to deploy runners on Google Cloud
    question: How do I provision GitLab runners on a Google Cloud project?
  phrasing_ops: 2
  slug: gitlab-project-google-cloud-integration-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to [import repositories from external sources](https://docs.gitlab.com/user/import/) and to [migrate a project](https://docs.gitlab.com/user/project/settings/import_export/) between GitLa
  name: GitLab Project import API
  phrasing_intents:
  - id: postApiV4ProjectsImportAuthorize
    intent: Authorize a project import upload
    question: How do I authorize a file upload before importing a project?
  - id: postApiV4ProjectsImport
    intent: Import a project from a local archive
    question: How do I import a project from a local .tar.gz file?
  - id: getApiV4ProjectsIdImport
    intent: Check a project's import status
    question: Has my project import finished?
  - id: postApiV4ProjectsIdImportGit
    intent: Import a project from a Git URL
    question: How do I import a project from a Git repository URL?
  - id: postApiV4ProjectsRemoteImport
    intent: Import a project from a remote archive
    question: How do I import a project from a file on a remote server?
  - id: postApiV4ProjectsImportRelationAuthorize
    intent: Authorize a project relation import file
    question: How do I authorize a file upload for importing project relations?
  - id: postApiV4ProjectsImportRelation
    intent: Import project relations from an archive
    question: How do I import issues or merge requests from a project archive?
  - id: getApiV4ProjectsIdRelationImports
    intent: Check a scheduled relation import
    question: Has the relation import I scheduled for this project finished?
  phrasing_ops: 20
  slug: gitlab-project-import-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage project [pull mirroring](https://docs.gitlab.com/user/project/repository/mirror/pull/).
  name: GitLab Project mirrors API
  phrasing_intents:
  - id: postApiV4ProjectsIdMirrorPull
    intent: Start a project pull mirror sync
    question: How do I kick off a pull mirror sync for a project?
  - id: putApiV4ProjectsIdMirrorPull
    intent: Update a project's pull mirror settings
    question: How do I turn on pull mirroring for a project?
  - id: getApiV4ProjectsIdMirrorPull
    intent: Get a project's pull mirror settings
    question: Is pull mirroring enabled on my project?
  phrasing_ops: 3
  slug: gitlab-project-mirrors-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to download a snapshot of a project's repository, for use in salvaging a corrupt repository. These endpoints require administrator access to the instance.
  name: GitLab Project snapshots API
  phrasing_intents:
  - id: getApiV4ProjectsIdSnapshot
    intent: Download a project snapshot
    question: How do I download a zip of a GitLab repository?
  phrasing_ops: 1
  slug: gitlab-project-snapshots-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: 'Use this API to retrieve project-specific templates, in addition to the templates common to the entire instance: - [Dockerfile templates](https://docs.gitlab.com/api/templates/dockerfiles/) - [Gitigno'
  name: GitLab Project templates API
  phrasing_intents:
  - id: getApiV4ProjectsIdTemplatesType
    intent: List a project's templates of one type
    question: What boilerplate templates are available for my project?
  - id: getApiV4ProjectsIdTemplatesTypeName
    intent: Get one template of a type in a project
    question: How do I fetch a single template from my project?
  phrasing_ops: 2
  slug: gitlab-project-templates-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Use this API to interact with project topics. For more information, see [project topics](https://docs.gitlab.com/user/project/project_topics/).
  name: GitLab Project topics API
  phrasing_intents:
  - id: getApiV4Topics
    intent: List project topics
    question: Which topics are used across my projects?
  - id: postApiV4Topics
    intent: Create a project topic
    question: How do I create a new topic for organizing projects?
  - id: getApiV4TopicsId
    intent: Get a project topic
    question: What are the details of one topic?
  - id: putApiV4TopicsId
    intent: Update a project topic
    question: Can I rename or retitle an existing topic?
  - id: deleteApiV4TopicsId
    intent: Delete a project topic
    question: How do I remove a topic that is no longer used?
  - id: postApiV4TopicsMerge
    intent: Merge two topics
    question: Can I combine two topics and move all projects to one?
  phrasing_ops: 6
  slug: gitlab-project-topics-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: 'Use this API to interact with [CI/CD job token](https://docs.gitlab.com/ci/jobs/ci_job_token/) scopes. > [!note] > All requests to the CI/CD job token scope API endpoint must be [authenticated](https:'
  name: GitLab Projects job token scope API
  phrasing_intents:
  - id: getApiV4ProjectsIdJobTokenScope
    intent: Get a project's job token scope
    question: Which projects can generate CI/CD job tokens that access this project?
  - id: patchApiV4ProjectsIdJobTokenScope
    intent: Set a project's job token scope
    question: How do I restrict which projects can access this one with job tokens?
  - id: getApiV4ProjectsIdJobTokenScopeAllowlist
    intent: List projects allowed to generate job tokens for a project
    question: Which projects are on the job token allowlist of this project?
  - id: postApiV4ProjectsIdJobTokenScopeAllowlist
    intent: Add a project to a job token allowlist
    question: How do I let another project generate job tokens that access this one?
  - id: getApiV4ProjectsIdJobTokenScopeGroupsAllowlist
    intent: List groups allowed to generate job tokens for a project
    question: Which groups are on the job token allowlist of this project?
  - id: postApiV4ProjectsIdJobTokenScopeGroupsAllowlist
    intent: Add a group to a project's job token allowlist
    question: How do I let a group read a project's CI/CD job token?
  - id: deleteApiV4ProjectsIdJobTokenScopeGroupsAllowlistTargetGroupId
    intent: Remove a group from a job token allowlist
    question: How do I stop a group from generating job tokens for this project?
  - id: deleteApiV4ProjectsIdJobTokenScopeAllowlistTargetProjectId
    intent: Remove a project from a job token allowlist
    question: How do I stop a project from being allowed to read my job tokens?
  phrasing_ops: 8
  slug: gitlab-projects-job-token-scope-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [protected branches](https://docs.gitlab.com/user/project/repository/branches/protected/) for a project, and the [protected branch settings](https://docs.gitlab.com/user/project
  name: GitLab Protected branches API
  phrasing_intents:
  - id: getApiV4GroupsIdProtectedBranches
    intent: List a group's protected branches
    question: Which branches are protected in my GitLab group?
  - id: postApiV4GroupsIdProtectedBranches
    intent: Protect a branch in a group
    question: How do I protect the main branch in a group?
  - id: getApiV4GroupsIdProtectedBranchesName
    intent: Get a protected branch in a group
    question: What access levels protect a branch in a group?
  - id: patchApiV4GroupsIdProtectedBranchesName
    intent: Update a protected branch in a group
    question: How do I allow force pushes to a protected branch in a group?
  - id: deleteApiV4GroupsIdProtectedBranchesName
    intent: Unprotect a branch in a group
    question: How do I unprotect the main branch in a group?
  - id: getApiV4ProjectsIdProtectedBranches
    intent: List a project's protected branches
    question: Which branches are protected in my project?
  - id: postApiV4ProjectsIdProtectedBranches
    intent: Protect a branch or wildcard
    question: How do I protect the main branch so only maintainers can push?
  - id: getApiV4ProjectsIdProtectedBranchesName
    intent: Get a protected branch or wildcard
    question: What access levels does a protected branch have?
  phrasing_ops: 10
  slug: gitlab-protected-branches-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [protected environments](https://docs.gitlab.com/ci/environments/protected_environments/) for a project, and [protected environments for a group](https://docs.gitlab.com/ci/envi
  name: GitLab Protected environments API
  phrasing_intents:
  - id: getApiV4ProjectsIdProtectedEnvironments
    intent: List a project's protected environments
    question: Which environments are protected in my project?
  - id: postApiV4ProjectsIdProtectedEnvironments
    intent: Protect an environment in a project
    question: How do I protect a staging environment in a project?
  - id: getApiV4ProjectsIdProtectedEnvironmentsName
    intent: Get a protected environment in a project
    question: What deploy access levels does one protected environment in my project have?
  - id: putApiV4ProjectsIdProtectedEnvironmentsName
    intent: Update a protected environment in a project
    question: Can I change the deploy access levels of an existing protected environment?
  - id: deleteApiV4ProjectsIdProtectedEnvironmentsName
    intent: Unprotect an environment in a project
    question: How do I remove protection from a project environment?
  - id: getApiV4GroupsIdProtectedEnvironments
    intent: List a group's protected environments
    question: Which environments are protected across all projects in a group?
  - id: postApiV4GroupsIdProtectedEnvironments
    intent: Protect an environment for a group
    question: How do I protect a deployment environment for my group?
  - id: getApiV4GroupsIdProtectedEnvironmentsName
    intent: Get a protected environment
    question: What's the approval rule on a protected environment?
  phrasing_ops: 10
  slug: gitlab-protected-environments-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [protected tags](https://docs.gitlab.com/user/project/protected_tags/).
  name: GitLab Protected tags API
  phrasing_intents:
  - id: getApiV4ProjectsIdProtectedTags
    intent: List protected tags
    question: Which tags are protected in my project?
  - id: postApiV4ProjectsIdProtectedTags
    intent: Protect a tag with a wildcard
    question: How do I protect a tag so only maintainers can push it?
  - id: getApiV4ProjectsIdProtectedTagsName
    intent: Get a protected tag
    question: What access level does a particular protected tag require?
  - id: deleteApiV4ProjectsIdProtectedTagsName
    intent: Unprotect a tag
    question: How do I lift the protection on a tag?
  phrasing_ops: 4
  slug: gitlab-protected-tags-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: 'Use this API to manage the SAML and SCIM identities linked to users in a group. Prerequisites for the SCIM endpoints: - You must enable [group SSO](https://docs.gitlab.com/user/group/saml_sso/). - You'
  name: GitLab Provider identities API
  phrasing_intents:
  - id: getApiV4GroupsIdSamlIdentities
    intent: List SAML identities in a group
    question: Which SAML identities exist for a group?
  - id: getApiV4GroupsIdSamlUid
    intent: Get one SAML identity in a group
    question: How do I look up a single SAML identity by external UID?
  - id: patchApiV4GroupsIdSamlUid
    intent: Update a SAML identity's external UID
    question: How do I change the external UID of a SAML identity?
  - id: deleteApiV4GroupsIdSamlUid
    intent: Delete a SAML identity from a group
    question: How do I unlink a SSO identity from a group?
  - id: getApiV4GroupsIdScimIdentities
    intent: List SCIM identities in a group
    question: Which SCIM identities exist for a group?
  - id: getApiV4GroupsIdScimUid
    intent: Get one SCIM identity in a group
    question: How do I look up a single SCIM identity by external UID?
  - id: patchApiV4GroupsIdScimUid
    intent: Update a SCIM identity's external UID
    question: How do I change the external UID of a provisioned identity?
  - id: deleteApiV4GroupsIdScimUid
    intent: Delete a SCIM identity from a group
    question: How do I unlink a provisioned identity from a group?
  phrasing_ops: 8
  slug: gitlab-provider-identities-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [push rules](https://docs.gitlab.com/user/project/repository/push_rules/) for a project, and [group push rules](https://docs.gitlab.com/user/project/repository/push_rules/#group
  name: GitLab Push rules API
  phrasing_intents:
  - id: getApiV4GroupsIdPushRule
    intent: Get a group's push rules
    question: What push rules are set on a group?
  - id: postApiV4GroupsIdPushRule
    intent: Add push rules to a group
    question: How do I set the first push rules on a group?
  - id: putApiV4GroupsIdPushRule
    intent: Update a group's push rules
    question: How do I change the push rules on a group?
  - id: deleteApiV4GroupsIdPushRule
    intent: Delete a group's push rules
    question: How do I remove all push rules from a group?
  - id: getApiV4ProjectsIdPushRule
    intent: Get a project's push rules
    question: What branch and commit rules does a project have?
  - id: postApiV4ProjectsIdPushRule
    intent: Add push rules to a project
    question: How do I set the first push rules on a project?
  - id: putApiV4ProjectsIdPushRule
    intent: Update a project's push rules
    question: How do I change the push rules on a project?
  - id: deleteApiV4ProjectsIdPushRule
    intent: Delete a project's push rules
    question: How do I remove all push rules from a project?
  phrasing_ops: 8
  slug: gitlab-push-rules-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [releases](https://docs.gitlab.com/user/project/releases/) for a project, list the releases across a group, and manage the asset links attached to a release. Asset links support
  name: GitLab Releases API
  phrasing_intents:
  - id: getApiV4ProjectsIdReleasesTagNameAssetsLinks
    intent: List the download links on a release
    question: Which download links are attached to a release?
  - id: postApiV4ProjectsIdReleasesTagNameAssetsLinks
    intent: Add a download link to a release
    question: How do I add a download link to a release?
  - id: getApiV4ProjectsIdReleasesTagNameAssetsLinksLinkId
    intent: Get one download link on a release
    question: Can I fetch a single asset link from a release?
  - id: putApiV4ProjectsIdReleasesTagNameAssetsLinksLinkId
    intent: Update a download link on a release
    question: How do I change the URL of a link on a release?
  - id: deleteApiV4ProjectsIdReleasesTagNameAssetsLinksLinkId
    intent: Delete a download link from a release
    question: How do I remove a download link from a release?
  - id: getApiV4GroupsIdReleases
    intent: List releases across a group's projects
    question: Which releases exist across all projects in a group?
  - id: getApiV4ProjectsIdReleases
    intent: List a project's releases
    question: What releases have been cut for this project?
  - id: postApiV4ProjectsIdReleases
    intent: Create a release
    question: How do I create a release from a tag?
  phrasing_ops: 15
  slug: gitlab-releases-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [remote mirrors](https://docs.gitlab.com/user/project/repository/mirror/push/). You can query and modify the state of these mirrors. For security reasons, the `url` attribute in
  name: GitLab Remote mirrors API
  phrasing_intents:
  - id: getApiV4ProjectsIdRemoteMirrors
    intent: List a project's push mirrors
    question: Which remote mirrors push to my project?
  - id: postApiV4ProjectsIdRemoteMirrors
    intent: Create a push mirror
    question: How do I push my project's changes to another GitLab instance?
  - id: getApiV4ProjectsIdRemoteMirrorsMirrorId
    intent: Get one remote mirror
    question: What URL and auth method does a specific mirror use?
  - id: putApiV4ProjectsIdRemoteMirrorsMirrorId
    intent: Update a remote mirror
    question: How do I change the auth method of an existing mirror?
  - id: deleteApiV4ProjectsIdRemoteMirrorsMirrorId
    intent: Delete a remote mirror
    question: How do I stop mirroring a project to a remote instance?
  - id: postApiV4ProjectsIdRemoteMirrorsMirrorIdSync
    intent: Force a push mirror update
    question: How do I push changes to a mirror right now?
  - id: getApiV4ProjectsIdRemoteMirrorsMirrorIdPublicKey
    intent: Get a mirror's SSH public key
    question: Where do I get the public key to add to my mirror's known hosts?
  phrasing_ops: 7
  slug: gitlab-remote-mirrors-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [Git repositories](https://docs.gitlab.com/user/project/repository/).
  name: GitLab Repositories API
  phrasing_intents:
  - id: getApiV4ProjectsIdRepositoryTree
    intent: List a project's file tree
    question: How do I see every file and folder in a GitLab project?
  - id: getApiV4ProjectsIdRepositoryBlobsShaRaw
    intent: Get raw file contents by blob SHA
    question: How do I download the raw content of a file from a GitLab repo by its blob SHA?
  - id: getApiV4ProjectsIdRepositoryBlobsSha
    intent: Get a blob's info and content
    question: How do I see the size and Base64 content of a file blob in a repo?
  - id: getApiV4ProjectsIdRepositoryArchive
    intent: Download a project archive
    question: How do I download a whole GitLab project as a zip or tarball?
  - id: getApiV4ProjectsIdRepositoryCompare
    intent: Compare two branches, tags or commits
    question: How do I see what changed between two Git branches or tags?
  - id: getApiV4ProjectsIdRepositoryHealth
    intent: Get a repository's health statistics
    question: How do I check the health of a GitLab repository?
  - id: getApiV4ProjectsIdRepositoryContributors
    intent: List contributors to a repository
    question: Who are the contributors to a GitLab repository?
  - id: getApiV4ProjectsIdRepositoryMergeBase
    intent: Find the merge base of two commits
    question: How do I find the common ancestor commit of two branches?
  phrasing_ops: 14
  slug: gitlab-repositories-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: 'Use this API to retrieve the events that track changes to issues, merge requests, and epics: - [Label](https://docs.gitlab.com/user/project/labels/) events record who added or removed a label, and whe'
  name: GitLab Resource events API
  phrasing_intents:
  - id: getApiV4ProjectsIdIssuesEventableIdResourceIterationEvents
    intent: List an issue's iteration events
    question: What changed on an issue's iteration over time?
  - id: getApiV4ProjectsIdIssuesEventableIdResourceIterationEventsEventId
    intent: Get one issue iteration event
    question: How do I read a single iteration event on an issue?
  - id: getApiV4ProjectsIdIssuesEventableIdResourceWeightEvents
    intent: List an issue's weight events
    question: How has an issue's weight changed over time?
  - id: getApiV4ProjectsIdIssuesEventableIdResourceWeightEventsEventId
    intent: Get one issue weight event
    question: How do I read a single weight event on an issue?
  - id: getApiV4ProjectsIdIssuesEventableIdResourceStateEvents
    intent: List an issue's state events
    question: What state changes has an issue gone through?
  - id: getApiV4ProjectsIdIssuesEventableIdResourceStateEventsEventId
    intent: Get one issue state event
    question: How do I read a single state event on an issue?
  - id: getApiV4ProjectsIdMergeRequestsEventableIdResourceStateEvents
    intent: List a merge request's state events
    question: What state changes has a merge request gone through?
  - id: getApiV4ProjectsIdMergeRequestsEventableIdResourceStateEventsEventId
    intent: Get one merge request state event
    question: How do I read a single state event on a merge request?
  phrasing_ops: 20
  slug: gitlab-resource-events-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to subscribe to and unsubscribe from [issues](https://docs.gitlab.com/user/project/issues/), [merge requests](https://docs.gitlab.com/user/project/merge_requests/), and [labels](https://d
  name: GitLab Resource subscriptions API
  phrasing_intents:
  - id: postApiV4ProjectsIdMergeRequestsSubscribableIdSubscribe
    intent: Subscribe to a merge request
    question: How do I get notified about changes to a merge request?
  - id: postApiV4ProjectsIdMergeRequestsSubscribableIdUnsubscribe
    intent: Unsubscribe from a merge request
    question: How do I stop getting notifications on a merge request?
  - id: postApiV4ProjectsIdIssuesSubscribableIdSubscribe
    intent: Subscribe to an issue
    question: How do I follow an issue so I get notified of updates?
  - id: postApiV4ProjectsIdIssuesSubscribableIdUnsubscribe
    intent: Unsubscribe from an issue
    question: How do I stop being notified about an issue?
  - id: postApiV4ProjectsIdLabelsSubscribableIdSubscribe
    intent: Subscribe to a project label
    question: How do I get notified when a project label is changed?
  - id: postApiV4ProjectsIdLabelsSubscribableIdUnsubscribe
    intent: Unsubscribe from a project label
    question: How do I stop being notified about a project label?
  - id: postApiV4GroupsIdLabelsSubscribableIdSubscribe
    intent: Subscribe to a group label
    question: How do I get notified when a group label is changed?
  - id: postApiV4GroupsIdLabelsSubscribableIdUnsubscribe
    intent: Unsubscribe from a group label
    question: How do I stop being notified about a group label?
  phrasing_ops: 8
  slug: gitlab-resource-subscriptions-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to rollouts.
  name: GitLab Rollouts API
  phrasing_intents:
  - id: postApiV4RolloutsId
    intent: Report a rollout workflow event
    question: How does my CD orchestrator report progress through a rollout?
  phrasing_ops: 1
  slug: gitlab-rollouts-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: 'Use this API to create, list, rotate, and revoke the authentication tokens that runner controllers use to authenticate with a GitLab instance and manage runners. These endpoints require administrator '
  name: GitLab Runner controller tokens API
  phrasing_intents:
  - id: postApiV4RunnerControllersRunnerControllerIdTokens
    intent: Create a runner controller token
    question: How do I issue a new token for a runner controller?
  - id: getApiV4RunnerControllersRunnerControllerIdTokensId
    intent: Get a runner controller token
    question: What are the details of one runner controller token?
  - id: deleteApiV4RunnerControllersRunnerControllerIdTokensId
    intent: Revoke a runner controller token
    question: How do I revoke a runner controller token?
  - id: postApiV4RunnerControllersRunnerControllerIdTokensIdRotate
    intent: Rotate a runner controller token
    question: How do I rotate a runner controller token to replace it?
  phrasing_ops: 4
  slug: gitlab-runner-controller-tokens-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage the runner controllers that handle CI/CD job admission control, and the scopes assigned to them. Runner controllers connect to the job router and evaluate jobs against custom po
  name: GitLab Runner controllers API
  phrasing_intents:
  - id: getApiV4RunnerControllersIdScopes
    intent: List scopes of a runner controller
    question: Which scopes does a runner controller have?
  - id: postApiV4RunnerControllersIdScopesInstance
    intent: Give a runner controller instance scope
    question: How do I make a runner controller evaluate jobs for every runner in the instance?
  - id: deleteApiV4RunnerControllersIdScopesInstance
    intent: Remove a runner controller's instance scope
    question: How do I stop a runner controller from evaluating jobs for the whole instance?
  - id: postApiV4RunnerControllersIdScopesRunnersRunnerId
    intent: Give a runner controller a runner scope
    question: How do I make a runner controller evaluate jobs only for one runner?
  - id: deleteApiV4RunnerControllersIdScopesRunnersRunnerId
    intent: Remove a runner controller's runner scope
    question: How do I stop a runner controller from evaluating a single runner?
  - id: postApiV4RunnerControllers
    intent: Register a runner controller
    question: How do I register a new runner controller?
  - id: getApiV4RunnerControllersId
    intent: Get a runner controller
    question: What are the details of a runner controller?
  - id: putApiV4RunnerControllersId
    intent: Update a runner controller
    question: How do I change the description of a runner controller?
  phrasing_ops: 9
  slug: gitlab-runner-controllers-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Use this API to manage the [runners](https://docs.gitlab.com/ci/runners/) already registered to an instance, group, or project. To create a runner, use the [`POST /user/runners`](https://docs.gitlab.c
  name: GitLab Runners API
  phrasing_intents:
  - id: getApiV4RunnerControllersRunnerControllerIdTokens
    intent: List tokens for a runner controller
    question: What registration tokens does a runner controller have?
  - id: getApiV4RunnerControllers
    intent: List runner controllers
    question: Which runner controllers exist in my instance?
  - id: postApiV4UserRunners
    intent: Create a runner owned by me
    question: How do I create a runner that belongs to my user account?
  - id: getApiV4Runners
    intent: List runners available to me
    question: Which runners can I use for my own projects?
  - id: getApiV4RunnersAll
    intent: List every runner in the instance
    question: Can an auditor list all runners across the instance?
  - id: getApiV4RunnersId
    intent: Get a runner's details
    question: What are the details of a specific runner?
  - id: putApiV4RunnersId
    intent: Update a runner
    question: How do I pause a runner or change its tags?
  - id: deleteApiV4RunnersId
    intent: Delete a runner
    question: How do I remove a runner I no longer use?
  phrasing_ops: 19
  slug: gitlab-runners-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage the [SAML group links](https://docs.gitlab.com/user/group/saml_sso/group_sync/) that map a group in your identity provider to a GitLab group, and to the role its members receive
  name: GitLab SAML group links API
  phrasing_intents:
  - id: getApiV4GroupsIdSamlGroupLinks
    intent: List SAML group links for a group
    question: Which SAML groups are linked to my group?
  - id: postApiV4GroupsIdSamlGroupLinks
    intent: Link a SAML group to a group
    question: How do I map an external SAML group to a GitLab group?
  - id: getApiV4GroupsIdSamlGroupLinksSamlGroupName
    intent: Get a SAML group link
    question: What access level does a particular SAML group link grant?
  - id: deleteApiV4GroupsIdSamlGroupLinksSamlGroupName
    intent: Unlink a SAML group from a group
    question: How do I stop a SAML group from syncing into a group?
  phrasing_ops: 4
  slug: gitlab-saml-group-links-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to [search across GitLab](https://docs.gitlab.com/user/search/) in an instance, a group, or a project, and to retrieve information about [advanced search migrations](https://docs.gitlab.c
  name: GitLab Search API
  phrasing_intents:
  - id: getApiV4ProjectsIdDashSearchSemantic
    intent: Semantic code search in a project
    question: How do I find where a behavior is implemented in a project without knowing the symbol name?
  - id: getApiV4AdminSearchMigrations
    intent: List advanced search migrations
    question: Which advanced search migrations have been run on my instance?
  - id: getApiV4AdminSearchMigrationsMigrationId
    intent: Get an advanced search migration
    question: What does a specific search migration do?
  - id: getApiV4Search
    intent: Search across the whole instance
    question: How do I search the entire GitLab instance for a term?
  - id: getApiV4GroupsIdDashSearch
    intent: Search a group
    question: How do I search a group's projects for a term?
  - id: getApiV4ProjectsIdDashSearch
    intent: Search a project
    question: How do I search one project's code for a term?
  phrasing_ops: 6
  slug: gitlab-search-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [secure files](https://docs.gitlab.com/ci/secure_files/) for a project.
  name: GitLab Secure files API
  phrasing_intents:
  - id: getApiV4ProjectsIdSecureFiles
    intent: List a project's secure files
    question: Which secure files are stored in my project?
  - id: postApiV4ProjectsIdSecureFiles
    intent: Upload a secure file to a project
    question: How do I upload a secret file to a project?
  - id: getApiV4ProjectsIdSecureFilesSecureFileId
    intent: Get a secure file's details
    question: What are the details of one secure file in a project?
  - id: deleteApiV4ProjectsIdSecureFilesSecureFileId
    intent: Delete a secure file from a project
    question: How do I remove a secure file from a project?
  - id: getApiV4ProjectsIdSecureFilesSecureFileIdDownload
    intent: Download a secure file
    question: How do I download the contents of a secure file?
  phrasing_ops: 5
  slug: gitlab-secure-files-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to scan a single file for vulnerabilities and return the [SAST](https://docs.gitlab.com/user/application_security/sast/) results in real time.
  name: GitLab Security scans API
  phrasing_intents:
  - id: postApiV4ProjectsIdSecurityScansSastSastEndpoint
    intent: Scan a file for SAST vulnerabilities
    question: How do I check a file for security flaws with SAST?
  phrasing_ops: 1
  slug: gitlab-security-scans-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: 'Use this API to interact with [service accounts](https://docs.gitlab.com/user/profile/service_accounts/). The number of service accounts you can create depends on your subscription and offering: - On '
  name: GitLab Service accounts API
  phrasing_intents:
  - id: postApiV4ServiceAccounts
    intent: Create an instance service account
    question: How do I create a service account that can act across the whole instance?
  - id: getApiV4ServiceAccounts
    intent: List instance service accounts
    question: Which service accounts exist across the whole GitLab instance?
  - id: patchApiV4ServiceAccountsUserId
    intent: Update an instance service account
    question: Can I rename an instance service account?
  - id: postApiV4ProjectsIdServiceAccounts
    intent: Create a project service account
    question: How do I grant a service account access to one project?
  - id: getApiV4ProjectsIdServiceAccounts
    intent: List a project's service accounts
    question: Which service accounts are set up for a particular project?
  - id: getApiV4ProjectsIdServiceAccountsUserId
    intent: Get one project service account
    question: What are the details of a single service account in a project?
  - id: deleteApiV4ProjectsIdServiceAccountsUserId
    intent: Delete a project service account
    question: How do I remove a service account from a project?
  - id: patchApiV4ProjectsIdServiceAccountsUserId
    intent: Update a project service account
    question: Can I rename a service account that lives inside a project?
  phrasing_ops: 21
  slug: gitlab-service-accounts-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to retrieve information about the current state of Sidekiq, including its jobs, queues, and processes, and to delete jobs from a queue.
  name: GitLab Sidekiq API
  phrasing_intents:
  - id: getApiV4SidekiqQueueMetrics
    intent: List Sidekiq job queue metrics
    question: How many jobs are waiting in each Sidekiq queue?
  - id: getApiV4SidekiqProcessMetrics
    intent: List Sidekiq worker processes
    question: Which Sidekiq worker processes are running and how many queues does each handle?
  - id: getApiV4SidekiqJobStats
    intent: Get Sidekiq job completion statistics
    question: How many Sidekiq jobs have completed, failed or been retried?
  - id: getApiV4SidekiqCompoundMetrics
    intent: List all Sidekiq metrics
    question: Can I get queue, process and job completion metrics in one list?
  - id: deleteApiV4AdminSidekiqQueuesQueueName
    intent: Delete jobs from a Sidekiq queue
    question: How do I clear jobs from a Sidekiq queue that match a user or project?
  phrasing_ops: 5
  slug: gitlab-sidekiq-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Use this API to manage personal and project [snippets](https://docs.gitlab.com/user/snippets/). To move snippets between storages, use the [snippet repository storage moves API](https://docs.gitlab.co
  name: GitLab Snippets API
  phrasing_intents:
  - id: getApiV4Snippets
    intent: List my personal snippets
    question: What snippets have I created?
  - id: postApiV4Snippets
    intent: Create a personal snippet
    question: How do I save a code snippet I wrote?
  - id: getApiV4SnippetsPublic
    intent: List public snippets
    question: What public snippets can I see?
  - id: getApiV4SnippetsAll
    intent: List all snippets (admin)
    question: As an admin, how do I see every snippet?
  - id: getApiV4SnippetsId
    intent: Get a personal snippet
    question: How do I read one of my personal snippets?
  - id: putApiV4SnippetsId
    intent: Update a personal snippet
    question: How do I edit the content of a personal snippet?
  - id: deleteApiV4SnippetsId
    intent: Delete a personal snippet
    question: How do I delete a personal snippet?
  - id: getApiV4SnippetsIdRaw
    intent: Download a personal snippet as plain text
    question: How do I get the raw text of a personal snippet?
  phrasing_ops: 18
  slug: gitlab-snippets-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to upload the SBOM produced by a CI/CD job, download the resulting scan, and reuse a scan that already exists for the same SBOM.
  name: GitLab Software composition analysis API
  phrasing_intents:
  - id: postApiV4JobsIdSbomScansAuthorize
    intent: Authorize an SBOM upload for a job
    question: How do I authorize an SBOM file upload for a job?
  - id: postApiV4JobsIdSbomScans
    intent: Upload an SBOM file for a job
    question: How do I upload an SBOM file to be scanned for a job?
  - id: postApiV4JobsIdSbomScansSbomDigest
    intent: Reuse existing SBOM scan results
    question: Can I reuse SBOM scan results that already exist for a digest?
  - id: getApiV4JobsIdSbomScansSbomScanId
    intent: Download an SBOM scan result
    question: Where do I download the SBOM scan results for a job?
  phrasing_ops: 4
  slug: gitlab-software-composition-analysis-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to schedule and track [repository storage moves](https://docs.gitlab.com/administration/operations/moving_repositories/) for groups, projects, and snippets. Project moves cover wiki and d
  name: GitLab Storage moves API
  phrasing_intents:
  - id: getApiV4GroupRepositoryStorageMoves
    intent: List group repository storage moves
    question: Which groups have had their repository storage moved?
  - id: postApiV4GroupRepositoryStorageMoves
    intent: Move all group repositories off a storage shard
    question: How do I move every group repository off a storage shard?
  - id: getApiV4GroupRepositoryStorageMovesRepositoryStorageMoveId
    intent: Get a group repository storage move
    question: What is the status of one group storage move?
  - id: getApiV4GroupsIdRepositoryStorageMoves
    intent: List a group's repository storage moves
    question: Which storage moves have been scheduled for one group?
  - id: postApiV4GroupsIdRepositoryStorageMoves
    intent: Move a group's wiki repositories to another storage
    question: How do I move only a group's wiki repositories to another shard?
  - id: getApiV4GroupsIdRepositoryStorageMovesRepositoryStorageMoveId
    intent: Get a group's repository storage move
    question: What is the status of one storage move for a group?
  - id: getApiV4SnippetRepositoryStorageMoves
    intent: List snippet repository storage moves
    question: Which snippets have had their repository storage moved?
  - id: postApiV4SnippetRepositoryStorageMoves
    intent: Move all snippet repositories off a storage shard
    question: How do I move every snippet repository off a storage shard?
  phrasing_ops: 18
  slug: gitlab-storage-moves-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to update [Git submodules](https://git-scm.com/book/en/v2/Git-Tools-Submodules).
  name: GitLab Submodules API
  phrasing_intents:
  - id: putApiV4ProjectsIdRepositorySubmodulesSubmodule
    intent: Update a submodule reference
    question: How do I point a submodule at a new commit?
  phrasing_ops: 1
  slug: gitlab-submodules-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: 'Use this API to manage [code suggestions](https://docs.gitlab.com/user/project/merge_requests/reviews/suggestions/). Suggestions provide a way to propose specific changes that can be directly applied '
  name: GitLab Suggestions API
  phrasing_intents:
  - id: putApiV4SuggestionsIdApply
    intent: Apply one suggestion to a merge request
    question: How do I accept a single suggested patch on a merge request?
  - id: putApiV4SuggestionsBatchApply
    intent: Apply several suggestions to a merge request
    question: Can I apply many suggested patches to a merge request at once?
  phrasing_ops: 2
  slug: gitlab-suggestions-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: The Swagger Doc API from GitLab — 2 operation(s) for swagger doc.
  name: GitLab Swagger Doc API
  phrasing_intents:
  - id: getApiV4SwaggerDoc
    intent: Get the full API description
    question: Where is the complete Swagger API description for GitLab?
  - id: getApiV4SwaggerDocName
    intent: Get the API description for one API
    question: Can I get the API description for just one mounted API?
  phrasing_ops: 2
  slug: gitlab-swagger-doc-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [Git tags](https://docs.gitlab.com/user/project/repository/tags/). This API also returns X.509 signature information from signed tags.
  name: GitLab Tags API
  phrasing_intents:
  - id: getApiV4ProjectsIdRepositoryTags
    intent: List a project's repository tags
    question: Which Git tags exist in my project's repository?
  - id: postApiV4ProjectsIdRepositoryTags
    intent: Create a repository tag
    question: How do I create a tag pointing at a commit or branch?
  - id: getApiV4ProjectsIdRepositoryTagsTagName
    intent: Get one repository tag
    question: What commit does a specific tag point at?
  - id: deleteApiV4ProjectsIdRepositoryTagsTagName
    intent: Delete a repository tag
    question: How do I remove a tag from my repository?
  - id: getApiV4ProjectsIdRepositoryTagsTagNameSignature
    intent: Get a signed tag's signature
    question: Where can I verify the signature on a signed tag?
  phrasing_ops: 5
  slug: gitlab-tags-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: 'Use this API to retrieve the file templates available to an entire instance: - [Dockerfile templates](https://gitlab.com/gitlab-org/gitlab-foss/-/tree/master/vendor/Dockerfile) - [`.gitignore` templat'
  name: GitLab Templates API
  phrasing_intents:
  - id: getApiV4TemplatesLicenses
    intent: List license templates
    question: What open source license templates are available for a new project?
  - id: getApiV4TemplatesLicensesName
    intent: Get a license template
    question: How do I get the text of a specific license template?
  - id: getApiV4TemplatesGitignores
    intent: List .gitignore templates
    question: Which .gitignore templates come with GitLab?
  - id: getApiV4TemplatesGitignoresName
    intent: Get a .gitignore template
    question: How do I fetch the text of a specific .gitignore template?
  - id: getApiV4TemplatesGitlabCiYmls
    intent: List GitLab CI/CD YAML templates
    question: What GitLab CI/CD YAML templates are available for a new pipeline?
  - id: getApiV4TemplatesGitlabCiYmlsName
    intent: Get a GitLab CI/CD YAML template
    question: How do I fetch the text of a specific GitLab CI/CD template?
  - id: getApiV4TemplatesDockerfiles
    intent: List Dockerfile templates
    question: Which Dockerfile templates are available for a new container image?
  - id: getApiV4TemplatesDockerfilesName
    intent: Get a Dockerfile template
    question: How do I fetch the text of a specific Dockerfile template?
  phrasing_ops: 8
  slug: gitlab-templates-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to interact with the [Terraform CLI](https://docs.gitlab.com/user/packages/terraform_module_registry/). > [!warning] > This API is used by the [Terraform CLI](https://developer.hashicorp.
  name: GitLab Terraform API
  phrasing_intents:
  - id: getApiV4ProjectsIdTerraformStateNameVersionsSerial
    intent: Get a Terraform state version
    question: How do I read a specific version of a Terraform state?
  - id: deleteApiV4ProjectsIdTerraformStateNameVersionsSerial
    intent: Delete a Terraform state version
    question: How do I delete an old version of a Terraform state?
  - id: getApiV4ProjectsIdTerraformStateName
    intent: Get a Terraform state
    question: How do I read the current Terraform state for a workspace?
  - id: postApiV4ProjectsIdTerraformStateName
    intent: Upload a Terraform state
    question: How do I upload a Terraform state file to a project?
  - id: deleteApiV4ProjectsIdTerraformStateName
    intent: Delete a Terraform state
    question: How do I delete a Terraform state from a project?
  - id: postApiV4ProjectsIdTerraformStateNameAuthorize
    intent: Authorize a Terraform state upload
    question: How do I authorize a Terraform state upload before uploading?
  - id: postApiV4ProjectsIdTerraformStateNameLock
    intent: Lock a Terraform state
    question: How do I lock a Terraform state so no one else can change it?
  - id: deleteApiV4ProjectsIdTerraformStateNameLock
    intent: Unlock a Terraform state
    question: How do I unlock a Terraform state so others can edit it?
  phrasing_ops: 18
  slug: gitlab-terraform-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Use this API to list [to-do items](https://docs.gitlab.com/user/todos/), mark them as done, and create a to-do item for an issue or a merge request.
  name: GitLab To Dos API
  phrasing_intents:
  - id: postApiV4ProjectsIdMergeRequestsMergeRequestIidTodo
    intent: Mark a merge request as todo
    question: How do I add a merge request to my to-do list?
  - id: postApiV4ProjectsIdIssuesIssueIidTodo
    intent: Mark an issue as todo
    question: How do I add an issue to my to-do list?
  - id: getApiV4Todos
    intent: List my to-do items
    question: What todos do I have waiting on me?
  - id: postApiV4TodosIdMarkAsDone
    intent: Mark one todo as done
    question: How do I mark a single todo as done?
  - id: postApiV4TodosMarkAsDone
    intent: Mark all todos as done
    question: How do I clear every todo from my list at once?
  phrasing_ops: 5
  slug: gitlab-to-dos-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to exchange a token for a short-lived JWT that is scoped to a single GitLab service audience.
  name: GitLab Token exchange API
  phrasing_intents:
  - id: postApiV4TokenExchange
    intent: Exchange a token for a short-lived JWT
    question: How do I get a short-lived JWT for a modular service like the Artifact Registry?
  phrasing_ops: 1
  slug: gitlab-token-exchange-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to serve [feature flags](https://docs.gitlab.com/operations/feature_flags/) to an Unleash-compatible client, and to register that client and receive its metrics. Generally these endpoints
  name: GitLab Unleash API
  phrasing_intents:
  - id: getApiV4FeatureFlagsUnleashProjectId
    intent: Get the Unleash feature flag endpoint
    question: Is there a legacy Unleash endpoint for feature flags in a project?
  - id: getApiV4FeatureFlagsUnleashProjectIdFeatures
    intent: List Unleash feature flags (deprecated)
    question: Can I still list Unleash feature flags with the older endpoint?
  - id: getApiV4FeatureFlagsUnleashProjectIdClientFeatures
    intent: Get Unleash feature flags in client format
    question: How do I get feature flags in the Unleash client format?
  - id: postApiV4FeatureFlagsUnleashProjectIdClientRegister
    intent: Register an Unleash client
    question: How do I register an Unleash client with a project?
  - id: postApiV4FeatureFlagsUnleashProjectIdClientMetrics
    intent: Report Unleash client metrics
    question: How do I report Unleash client metrics to a project?
  phrasing_ops: 5
  slug: gitlab-unleash-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to track internal events and to retrieve the [Service Ping](https://docs.gitlab.com/development/internal_analytics/service_ping/) payload that GitLab collects, including its non-SQL metri
  name: GitLab Usage data API
  phrasing_intents:
  - id: getApiV4UsageDataQueries
    intent: List Service Ping SQL queries
    question: Which SQL queries does Service Ping run?
  - id: getApiV4UsageDataNonSqlMetrics
    intent: List non-SQL Service Ping metrics
    question: What non-SQL metrics does Service Ping collect?
  - id: postApiV4UsageDataIncrementCounter
    intent: Track a usage data event
    question: How do I record a usage event for Service Ping?
  - id: postApiV4UsageDataIncrementUniqueUsers
    intent: Track a unique-user event
    question: How do I record that a unique user performed an action?
  - id: postApiV4UsageDataTrackEvents
    intent: Track many internal events at once
    question: Can I send several internal GitLab events in one request?
  - id: getApiV4UsageDataServicePing
    intent: Get the cached Service Ping payload
    question: What Service Ping payload is cached right now?
  - id: postApiV4UsageDataTrackEvent
    intent: Track one internal GitLab event
    question: How do I track a single internal GitLab event?
  phrasing_ops: 7
  slug: gitlab-usage-data-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 1
  description: Use this API to interact with user accounts on GitLab. These endpoints can help manage [your account](https://docs.gitlab.com/user/profile/), manage [accounts for other users](https://docs.gitlab.com/
  name: GitLab Users API
  phrasing_intents:
  - id: getApiV4UsersIdSupportPin
    intent: Get a user's Support PIN
    question: How do I get a Support PIN for a user?
  - id: postApiV4UsersIdSupportPinRevoke
    intent: Revoke a user's Support PIN
    question: How do I revoke a Support PIN for a user?
  - id: getApiV4Users
    intent: List users
    question: How do I list every user on the instance?
  - id: postApiV4Users
    intent: Create a user
    question: How do I create a new user account?
  - id: getApiV4UsersId
    intent: Get a user's profile
    question: How do I view one user's profile?
  - id: putApiV4UsersId
    intent: Update a user's profile
    question: How do I change a user's email or name?
  - id: deleteApiV4UsersId
    intent: Delete a user
    question: How do I delete a user account?
  - id: getApiV4UsersUserIdStatus
    intent: Check a user's status
    question: Is a user online or offline?
  phrasing_ops: 43
  slug: gitlab-users-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to synchronize Visual Studio Code settings, so that a user's editor preferences follow them between VS Code and the [Web IDE](https://docs.gitlab.com/user/project/web_ide/).
  name: GitLab VS Code API
  phrasing_intents:
  - id: getApiV4VscodeSettingsSyncV1Manifest
    intent: Get the VS Code Settings Sync manifest
    question: What settings does VS Code Settings Sync store for me?
  - id: getApiV4VscodeSettingsSyncSettingsContextHashV1Manifest
    intent: Get the Settings Sync manifest for a context hash
    question: How do I fetch the Settings Sync manifest for a specific context hash?
  - id: getApiV4VscodeSettingsSyncV1ResourceResourceNameId
    intent: Get a VS Code setting resource
    question: How do I read one VS Code setting resource by name and ID?
  - id: getApiV4VscodeSettingsSyncSettingsContextHashV1ResourceResourceNameId
    intent: Get a setting resource for a context hash
    question: Can I read a VS Code setting resource when I know its context hash?
  - id: getApiV4VscodeSettingsSyncV1ResourceResourceName
    intent: List references to a setting resource
    question: Which stored versions exist for a VS Code setting resource?
  - id: postApiV4VscodeSettingsSyncV1ResourceResourceName
    intent: Create or update a VS Code setting resource
    question: How do I save a VS Code setting resource for my user?
  - id: getApiV4VscodeSettingsSyncSettingsContextHashV1ResourceResourceName
    intent: List VS Code setting references
    question: Which stored versions refer to a given VS Code setting resource?
  - id: postApiV4VscodeSettingsSyncSettingsContextHashV1ResourceResourceName
    intent: Create or update a setting resource for a context hash
    question: How do I save a VS Code setting resource for a specific context hash?
  phrasing_ops: 10
  slug: gitlab-vscode-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: '> [!warning] > These endpoints are in the process of being deprecated and are considered unstable. > The response payload may be subject to change or breakage across GitLab releases. Use the > [GraphQ'
  name: GitLab Vulnerabilities API
  phrasing_intents:
  - id: postApiV4SecurityProjectsIdVulnerabilityExports
    intent: Export a project's vulnerabilities
    question: How do I export all vulnerabilities found in one project?
  - id: postApiV4SecurityGroupsIdVulnerabilityExports
    intent: Export a group's vulnerabilities
    question: Can I export the vulnerabilities across every project in a group?
  - id: postApiV4SecurityVulnerabilityExports
    intent: Export the user's selected projects' vulnerabilities
    question: How do I export the vulnerabilities from the projects I chose in the Security Dashboard?
  - id: getApiV4SecurityVulnerabilityExportsId
    intent: Check a vulnerability export
    question: Has my vulnerability export finished processing?
  - id: getApiV4SecurityVulnerabilityExportsIdDownload
    intent: Download a vulnerability export
    question: How do I download the file from a finished vulnerability export?
  - id: postApiV4SecurityProjectsIdVulnerabilityArchiveExports
    intent: Export archived vulnerabilities in a project
    question: Can I export vulnerabilities that were closed or resolved in a project?
  - id: getApiV4SecurityVulnerabilityArchiveExportsId
    intent: Check an archived vulnerability export
    question: Has my archived vulnerability export finished?
  - id: getApiV4SecurityVulnerabilityArchiveExportsIdDownload
    intent: Download an archived vulnerability export file
    question: How do I get the file from a finished archived vulnerability export?
  phrasing_ops: 20
  slug: gitlab-vulnerabilities-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Use this API to retrieve the public key that GitLab uses to sign the commits created with the [web editor](https://docs.gitlab.com/user/project/repository/web_editor/).
  name: GitLab Web commits API
  phrasing_intents:
  - id: getApiV4WebCommitsPublicKey
    intent: Get the web commit signing public key
    question: Where do I get the public key to verify signed web commits?
  phrasing_ops: 1
  slug: gitlab-web-commits-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to manage [group wikis](https://docs.gitlab.com/user/project/wiki/group/). An API for [project wikis](https://docs.gitlab.com/api/wikis/) is also available. Comments on a wiki page are ca
  name: GitLab Wikis API
  phrasing_intents:
  - id: getApiV4GroupsIdWikis
    intent: List a group's wiki pages
    question: What pages exist in a group's wiki?
  - id: postApiV4GroupsIdWikis
    intent: Create a wiki page in a group
    question: How do I add a new page to a group's wiki?
  - id: getApiV4GroupsIdWikisSlug
    intent: Get a group wiki page
    question: How do I read one page from a group's wiki?
  - id: putApiV4GroupsIdWikisSlug
    intent: Update a group wiki page
    question: How do I edit an existing page in a group's wiki?
  - id: deleteApiV4GroupsIdWikisSlug
    intent: Delete a group wiki page
    question: How do I remove a page from a group's wiki?
  - id: postApiV4GroupsIdWikisAttachments
    intent: Upload an attachment to a group wiki
    question: How do I upload an image or file into a group's wiki?
  - id: getApiV4ProjectsIdWikis
    intent: List a project's wiki pages
    question: What pages are in a project's wiki?
  - id: postApiV4ProjectsIdWikis
    intent: Create a wiki page in a project
    question: How do I create a new page in a project's wiki?
  phrasing_ops: 12
  slug: gitlab-wikis-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Use this API to retrieve agent information and authorize user access for the agent that runs [workspaces](https://docs.gitlab.com/user/workspace/). These endpoints are internal and used by GitLab comp
  name: GitLab Workspaces API
  phrasing_intents:
  - id: getApiV4InternalAgentsAgentwAgentInfo
    intent: Get agent info for agentw
    question: What does agentw report about itself?
  - id: getApiV4InternalAgentsAgentwAuthorizeUserAccess
    intent: Check if a user is authorized to access agentw
    question: Is this user allowed to access the workspace through agentw?
  phrasing_ops: 2
  slug: gitlab-workspaces-api
- baseURL: https://www.gitlab.com/api/
  baseurl_source: declared
  description: The Admin API from GitLab, for admin.
  name: GitLab Admin API
  phrasing_intents:
  - id: getApiV4AdminBatchedBackgroundMigrationsId
    intent: Get a batched background migration
    question: How do I check the progress of one batched background migration on my instance?
  - id: getApiV4AdminBatchedBackgroundMigrations
    intent: List batched background migrations
    question: Which batched background migrations are running or queued on my self-managed GitLab?
  - id: putApiV4AdminBatchedBackgroundMigrationsIdResume
    intent: Resume a paused background migration
    question: How do I restart a batched background migration I paused?
  - id: putApiV4AdminBatchedBackgroundMigrationsIdPause
    intent: Pause a batched background migration
    question: How do I temporarily halt a batched background migration that is loading the database?
  - id: getApiV4AdminCiVariablesKey
    intent: Get an instance-level CI variable
    question: How do I read the value and settings of one instance-wide CI/CD variable?
  - id: putApiV4AdminCiVariablesKey
    intent: Update an instance-level CI variable
    question: How do I change the value of an existing instance-wide CI variable?
  - id: deleteApiV4AdminCiVariablesKey
    intent: Delete an instance-level CI variable
    question: How do I remove a CI/CD variable that applies to every project on the instance?
  - id: getApiV4AdminCiVariables
    intent: List instance-level CI variables
    question: What CI/CD variables are defined at the instance level?
  phrasing_ops: 16
  slug: gitlab-admin-api
- baseURL: https://www.gitlab.com/api/
  baseurl_source: declared
  description: The Application API from GitLab, for application.
  name: GitLab Application API
  phrasing_intents:
  - id: getApiV4ApplicationAppearance
    intent: Get the instance's appearance settings
    question: What title, logo and header message is my GitLab instance currently using?
  - id: putApiV4ApplicationAppearance
    intent: Change the instance's branding and appearance
    question: How do I set a custom logo and sign-in title for my self-managed GitLab?
  - id: getApiV4ApplicationPlanLimits
    intent: Get a plan's limits
    question: What limits apply to a plan on my GitLab instance, like max pipeline size?
  - id: putApiV4ApplicationPlanLimits
    intent: Change a plan's limits
    question: How do I raise the maximum npm package size for a plan?
  phrasing_ops: 4
  slug: gitlab-application-api
- baseURL: https://www.gitlab.com/api/
  baseurl_source: declared
  description: The Avatar API from GitLab, for avatar.
  name: GitLab Avatar API
  phrasing_intents:
  - id: getApiV4Avatar
    intent: Look up a user's avatar URL by email
    question: How do I get the profile picture URL for someone from their email address?
  phrasing_ops: 1
  slug: gitlab-avatar-api
- baseURL: https://www.gitlab.com/api/
  baseurl_source: declared
  description: Operations about bulk_imports
  name: GitLab Bulk Imports API
  phrasing_intents:
  - id: getApiV4BulkImportsImportIdEntitiesEntityId
    intent: Get one entity from a group migration
    question: How do I check the status of a single group or project inside a migration?
  - id: getApiV4BulkImportsImportIdEntities
    intent: List entities in one migration
    question: Which groups and projects are part of a specific migration?
  - id: getApiV4BulkImportsImportId
    intent: Get a group migration
    question: How do I check whether a GitLab-to-GitLab migration has finished?
  - id: getApiV4BulkImportsEntities
    intent: List entities across all migrations
    question: Can I see every group and project I've migrated, across all my imports?
  - id: getApiV4BulkImports
    intent: List all group migrations
    question: What GitLab migrations have I started?
  - id: postApiV4BulkImports
    intent: Start a group or project migration
    question: How do I migrate a group from another GitLab instance by direct transfer?
  phrasing_ops: 6
  slug: gitlab-bulk-imports-api
- baseURL: https://www.gitlab.com/api/
  baseurl_source: declared
  description: The Version API from GitLab, for version.
  name: GitLab Version API
  phrasing_intents:
  - id: getApiV4Version
    intent: Get the instance version (deprecated)
    question: Which GitLab version is my server on, using the older version endpoint?
  phrasing_ops: 1
  slug: gitlab-version-api
arazzos:
- description: Render a group badge preview, add it to the group, and confirm the list.
  name: GitLab Add and Preview a Group Badge
  slug: gitlab-add-group-badge-workflow
- description: Render a badge preview, then add it to a project and confirm the list.
  name: GitLab Add and Preview a Project Badge
  slug: gitlab-add-project-badge-workflow
- description: List a group's access requests and approve the first pending requester.
  name: GitLab Approve a Pending Group Access Request
  slug: gitlab-approve-group-access-request-workflow
- description: List a project's access requests and approve the first pending requester.
  name: GitLab Approve a Pending Project Access Request
  slug: gitlab-approve-project-access-request-workflow
- description: Authorize an upload, attach a metric image to an alert, then list images.
  name: GitLab Attach a Metric Image to an Alert
  slug: gitlab-attach-alert-metric-image-workflow
- description: Verify a branch has been merged, then unprotect and delete it.
  name: GitLab Clean Up a Merged Branch
  slug: gitlab-cleanup-merged-branch-workflow
- description: Cut a new branch from a ref and immediately apply push/merge protection.
  name: GitLab Create and Protect a Release Branch
  slug: gitlab-create-and-protect-branch-workflow
- description: Resolve the default branch tip and cut a new feature branch from it.
  name: GitLab Create a Feature Branch from the Default Branch
  slug: gitlab-create-branch-from-default-workflow
- description: Check whether a branch exists and create it from a ref only when missing.
  name: GitLab Ensure a Branch Exists
  slug: gitlab-ensure-branch-exists-workflow
- description: List project jobs, pick the first manual job, and trigger it.
  name: GitLab Find and Run a Pending Manual Job
  slug: gitlab-find-and-run-manual-job-workflow
- description: List failed jobs in a project and fetch full detail for the first one.
  name: GitLab Inspect a Failed CI Job
  slug: gitlab-inspect-failed-jobs-workflow
- description: Survey the branch list, then bulk-delete all merged branches.
  name: GitLab Prune Stale Merged Branches
  slug: gitlab-prune-stale-branches-workflow
- description: Create a broadcast banner, then read it back to confirm it was stored.
  name: GitLab Publish and Verify a Broadcast Message
  slug: gitlab-publish-broadcast-message-workflow
- description: Add an existing Kubernetes cluster, then confirm it in the cluster list.
  name: GitLab Register an Existing Instance Cluster
  slug: gitlab-register-instance-cluster-workflow
- description: Request access to a project, then approve that same requester.
  name: GitLab Request and Approve Project Access
  slug: gitlab-request-and-self-approve-project-access-workflow
- description: Confirm an instance CI variable exists, then delete it.
  name: GitLab Retire an Instance-Level CI Variable
  slug: gitlab-retire-instance-ci-variable-workflow
- description: Find a project badge by name and remove it when present.
  name: GitLab Retire a Project Badge by Name
  slug: gitlab-retire-project-badge-workflow
- description: Retire the current broadcast message and publish a replacement.
  name: GitLab Rotate the Active Broadcast Message
  slug: gitlab-rotate-broadcast-message-workflow
- description: Find an existing project badge by name and update its link and image.
  name: GitLab Rotate a Project Badge by Name
  slug: gitlab-rotate-project-badge-workflow
- description: Kick off a direct-transfer migration, then poll the import until it finishes.
  name: GitLab Start a Migration and Poll to Completion
  slug: gitlab-start-migration-and-poll-workflow
- description: Read a migration's summary, then drill into a specific entity's detail.
  name: GitLab Track a Migration's Entities
  slug: gitlab-track-migration-entities-workflow
- description: Start a manual CI job, then poll its status until it finishes.
  name: GitLab Trigger a Manual CI Job and Poll to Completion
  slug: gitlab-trigger-manual-job-and-poll-workflow
- description: Read an existing broadcast message, then update its window and text.
  name: GitLab Reschedule a Broadcast Message
  slug: gitlab-update-broadcast-message-workflow
- description: Look up an instance CI variable and update it or create it if missing.
  name: GitLab Upsert an Instance-Level CI Variable
  slug: gitlab-upsert-instance-ci-variable-workflow
artifact_total: 488
asyncapis:
- description: GitLab Webhooks deliver HTTP POST payloads to a configured URL whenever specified events occur in a GitLab project or group, such as pushes, merge requests, issues, pipeline status changes, and deploy
  name: GitLab Webhooks
  slug: gitlab-webhooks-asyncapi
collections:
- collection_type: postman
  name: GitLab api/v4/admin
  slug: postman-gitlab-api-v4-admin-openapi-original
- collection_type: postman
  name: GitLab api/v4/application
  slug: postman-gitlab-api-v4-application-openapi-original
- collection_type: postman
  name: GitLab api/v4/applications
  slug: postman-gitlab-api-v4-applications-openapi-original
- collection_type: postman
  name: GitLab api/v4/avatar
  slug: postman-gitlab-api-v4-avatar-openapi-original
- collection_type: postman
  name: GitLab api/v4/broadcast messages
  slug: postman-gitlab-api-v4-broadcast-messages-openapi-original
- collection_type: postman
  name: GitLab api/v4/bulk imports
  slug: postman-gitlab-api-v4-bulk-imports-openapi-original
- collection_type: postman
  name: GitLab api/v4/groups
  slug: postman-gitlab-api-v4-groups-openapi-original
- collection_type: postman
  name: GitLab api/v4/metadata
  slug: postman-gitlab-api-v4-metadata-openapi-original
- collection_type: postman
  name: GitLab api/v4/projects
  slug: postman-gitlab-api-v4-projects-openapi-original
- collection_type: postman
  name: GitLab api/v4/version
  slug: postman-gitlab-api-v4-version-openapi-original
- collection_type: postman
  name: GitLab OAuth 2.0 API
  slug: postman-gitlab-oauth2
- collection_type: postman
  name: GitLab API
  slug: postman-gitlab-openapi-original
- collection_type: postman
  name: GitLab Webhooks API
  slug: postman-gitlab-webhooks
- collection_type: open
  name: GitLab api/v4/ Admin API
  slug: open-gitlab-admin-api
- collection_type: open
  name: GitLab api/v4/ Admin Application API
  slug: open-gitlab-application-api
- collection_type: open
  name: GitLab api/v4/ Admin Applications API
  slug: open-gitlab-applications-api
- collection_type: open
  name: GitLab api/v4/ Admin Authorization API
  slug: open-gitlab-authorization-api
- collection_type: open
  name: GitLab api/v4/ Admin Avatar API
  slug: open-gitlab-avatar-api
- collection_type: open
  name: GitLab api/v4/ Admin Broadcast Messages API
  slug: open-gitlab-broadcast-messages-api
- collection_type: open
  name: GitLab api/v4/ Admin Bulk Imports API
  slug: open-gitlab-bulk-imports-api
- collection_type: open
  name: GitLab api/v4/ Admin Groups API
  slug: open-gitlab-groups-api
- collection_type: open
  name: GitLab api/v4/ Admin Metadata API
  slug: open-gitlab-metadata-api
- collection_type: open
  name: GitLab OAuth 2.0 API
  slug: open-gitlab-oauth2
- collection_type: open
  name: GitLab api/v4/ Admin Project Webhooks API
  slug: open-gitlab-project-webhooks-api
- collection_type: open
  name: GitLab api/v4/ Admin Projects API
  slug: open-gitlab-projects-api
- collection_type: open
  name: GitLab api/v4/ Admin Tokens API
  slug: open-gitlab-tokens-api
- collection_type: open
  name: GitLab api/v4/ Admin User Info API
  slug: open-gitlab-user-info-api
- collection_type: open
  name: GitLab api/v4/ Admin Version API
  slug: open-gitlab-version-api
- collection_type: open
  name: GitLab api/v4/ Admin Webhook Configuration API
  slug: open-gitlab-webhook-configuration-api
- collection_type: open
  name: GitLab api/v4/ Admin Webhook Events API
  slug: open-gitlab-webhook-events-api
- collection_type: open
  name: GitLab Webhooks API
  slug: open-gitlab-webhooks
common:
- group: design
  href: https://artifacts.apis.io/gitlab/conventions/gitlab-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gitlab-conventions.yml
- group: agent
  href: https://artifacts.apis.io/gitlab/llms/gitlab-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gitlab-docs-llms.txt
- group: build
  href: https://artifacts.apis.io/gitlab/mcp/gitlab-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gitlab-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/gitlab/integrations/gitlab-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gitlab-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/gitlab/finops/gitlab-finops.yml
  title: ''
  type: FinOps
  url: finops/gitlab-finops.yml
- group: design
  href: https://artifacts.apis.io/gitlab/rules/gitlab-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/gitlab-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/gitlab/rules/gitlab-rules.yml
  title: ''
  type: Spectral
  url: rules/gitlab-rules.yml
- group: design
  href: https://artifacts.apis.io/gitlab/rules/gitlab-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/gitlab-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/gitlab/rules/gitlab-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/gitlab-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/gitlab/vocabulary/gitlab-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gitlab-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gitlab/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gitlab/asyncapi/gitlab-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/gitlab-webhooks-asyncapi.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.gitlab.com/
- group: other
  href: https://artifacts.apis.io/gitlab/hosts/gitlab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gitlab-hosts.yml
- group: other
  href: https://artifacts.apis.io/gitlab/vendors/gitlab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gitlab-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://docs.gitlab.com/user/project/integrations/webhooks/
- group: operate
  title: ''
  type: Roadmap
  url: https://handbook.gitlab.com/handbook/engineering/architecture/roadmap/
- group: company
  title: ''
  type: Newsroom
  url: https://about.gitlab.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://handbook.gitlab.com/handbook/leadership/
- group: operate
  href: https://artifacts.apis.io/gitlab/rate-limits/gitlab-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gitlab-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gitlab/plans/gitlab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gitlab-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/gitlab/capabilities/gitlab-capability-edges.yml
  title: GitLab Business Capability Map
  type: CapabilityMap
  url: capabilities/gitlab-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/gitlab/overlays/gitlab-api-v4-admin-openapi-search.yml
  title: ''
  type: Overlay
  url: overlays/gitlab-api-v4-admin-openapi-search.yml
- group: agent
  href: https://artifacts.apis.io/gitlab/agentic-access/gitlab-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gitlab-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gitlab/security/gitlab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gitlab-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gitlab/security/gitlab-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gitlab-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gitlab/security/gitlab-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gitlab-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gitlab/authentication/gitlab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gitlab-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gitlab/scopes/gitlab-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gitlab-scopes.yml
- group: build
  href: https://artifacts.apis.io/gitlab/packages/gitlab-packages.yml
  title: ''
  type: Packages
  url: packages/gitlab-packages.yml
- group: agent
  href: https://artifacts.apis.io/gitlab/well-known/gitlab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gitlab-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gitlab/well-known/gitlab-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gitlab-security.txt
- group: agent
  href: https://artifacts.apis.io/gitlab/mcp/gitlab-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gitlab-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gitlab/llms/gitlab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gitlab-llms.txt
- group: design
  href: https://artifacts.apis.io/gitlab/conformance/gitlab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gitlab-conformance.yml
- group: design
  href: https://artifacts.apis.io/gitlab/errors/gitlab-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gitlab-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gitlab/lifecycle/gitlab-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gitlab-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gitlab/conventions/gitlab-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gitlab-conventions.yml
- group: operate
  href: https://artifacts.apis.io/gitlab/changelog/gitlab-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gitlab-changelog.yml
- group: build
  href: https://artifacts.apis.io/gitlab/cli/gitlab-cli.yml
  title: ''
  type: CLI
  url: cli/gitlab-cli.yml
- group: design
  href: https://artifacts.apis.io/gitlab/data-model/gitlab-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gitlab-data-model.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/gitlab/overview
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-add-group-badge-workflow.yml
  title: GitLab Add and Preview a Group Badge
  type: Arazzo
  url: arazzo/gitlab-add-group-badge-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-add-project-badge-workflow.yml
  title: GitLab Add and Preview a Project Badge
  type: Arazzo
  url: arazzo/gitlab-add-project-badge-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-approve-group-access-request-workflow.yml
  title: GitLab Approve a Pending Group Access Request
  type: Arazzo
  url: arazzo/gitlab-approve-group-access-request-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-approve-project-access-request-workflow.yml
  title: GitLab Approve a Pending Project Access Request
  type: Arazzo
  url: arazzo/gitlab-approve-project-access-request-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-attach-alert-metric-image-workflow.yml
  title: GitLab Attach a Metric Image to an Alert
  type: Arazzo
  url: arazzo/gitlab-attach-alert-metric-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-cleanup-merged-branch-workflow.yml
  title: GitLab Clean Up a Merged Branch
  type: Arazzo
  url: arazzo/gitlab-cleanup-merged-branch-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-create-and-protect-branch-workflow.yml
  title: GitLab Create and Protect a Release Branch
  type: Arazzo
  url: arazzo/gitlab-create-and-protect-branch-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-create-branch-from-default-workflow.yml
  title: GitLab Create a Feature Branch from the Default Branch
  type: Arazzo
  url: arazzo/gitlab-create-branch-from-default-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-ensure-branch-exists-workflow.yml
  title: GitLab Ensure a Branch Exists
  type: Arazzo
  url: arazzo/gitlab-ensure-branch-exists-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-find-and-run-manual-job-workflow.yml
  title: GitLab Find and Run a Pending Manual Job
  type: Arazzo
  url: arazzo/gitlab-find-and-run-manual-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-inspect-failed-jobs-workflow.yml
  title: GitLab Inspect a Failed CI Job
  type: Arazzo
  url: arazzo/gitlab-inspect-failed-jobs-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-prune-stale-branches-workflow.yml
  title: GitLab Prune Stale Merged Branches
  type: Arazzo
  url: arazzo/gitlab-prune-stale-branches-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-publish-broadcast-message-workflow.yml
  title: GitLab Publish and Verify a Broadcast Message
  type: Arazzo
  url: arazzo/gitlab-publish-broadcast-message-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-register-instance-cluster-workflow.yml
  title: GitLab Register an Existing Instance Cluster
  type: Arazzo
  url: arazzo/gitlab-register-instance-cluster-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-request-and-self-approve-project-access-workflow.yml
  title: GitLab Request and Approve Project Access
  type: Arazzo
  url: arazzo/gitlab-request-and-self-approve-project-access-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-retire-instance-ci-variable-workflow.yml
  title: GitLab Retire an Instance-Level CI Variable
  type: Arazzo
  url: arazzo/gitlab-retire-instance-ci-variable-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-retire-project-badge-workflow.yml
  title: GitLab Retire a Project Badge by Name
  type: Arazzo
  url: arazzo/gitlab-retire-project-badge-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-rotate-broadcast-message-workflow.yml
  title: GitLab Rotate the Active Broadcast Message
  type: Arazzo
  url: arazzo/gitlab-rotate-broadcast-message-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-rotate-project-badge-workflow.yml
  title: GitLab Rotate a Project Badge by Name
  type: Arazzo
  url: arazzo/gitlab-rotate-project-badge-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-start-migration-and-poll-workflow.yml
  title: GitLab Start a Migration and Poll to Completion
  type: Arazzo
  url: arazzo/gitlab-start-migration-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-track-migration-entities-workflow.yml
  title: GitLab Track a Migration's Entities
  type: Arazzo
  url: arazzo/gitlab-track-migration-entities-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-trigger-manual-job-and-poll-workflow.yml
  title: GitLab Trigger a Manual CI Job and Poll to Completion
  type: Arazzo
  url: arazzo/gitlab-trigger-manual-job-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-update-broadcast-message-workflow.yml
  title: GitLab Reschedule a Broadcast Message
  type: Arazzo
  url: arazzo/gitlab-update-broadcast-message-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitlab/arazzo/gitlab-upsert-instance-ci-variable-workflow.yml
  title: GitLab Upsert an Instance-Level CI Variable
  type: Arazzo
  url: arazzo/gitlab-upsert-instance-ci-variable-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gitlab-com
- group: company
  title: ''
  type: Website
  url: https://about.gitlab.com/
- group: start
  title: ''
  type: Portal
  url: https://docs.gitlab.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gitlab.com/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.gitlab.com/api/rest/authentication/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gitlabhq
- group: company
  title: ''
  type: Blog
  url: https://about.gitlab.com/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gitlab.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://about.gitlab.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://about.gitlab.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://about.gitlab.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://about.gitlab.com/company/contact/
- group: operate
  title: ''
  type: IDESupport
  url: https://docs.gitlab.com/ee/editor_extensions/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://about.gitlab.com/releases/categories/releases/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.gitlab.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://about.gitlab.com/get-started/
- group: start
  title: ''
  type: SignUp
  url: https://gitlab.com/users/sign_up
- group: operate
  title: ''
  type: Support
  url: https://about.gitlab.com/support/
- group: operate
  title: ''
  type: ChangeLog
  url: https://gitlab.com/gitlab-org/gitlab/blob/master/CHANGELOG.md
- group: build
  title: ''
  type: SDKs
  url: https://docs.gitlab.com/api/rest/third_party_clients/
- group: operate
  title: ''
  type: Support
  url: https://forum.gitlab.com/
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.gitlab.com/security/rate_limits/
- group: design
  href: https://artifacts.apis.io/gitlab/json-ld/gitlab-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gitlab-context.jsonld
- group: docs
  href: https://artifacts.apis.io/gitlab/json-schema/gitlab-project-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/gitlab-project-schema.json
- group: docs
  href: https://artifacts.apis.io/gitlab/json-schema/gitlab-merge-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/gitlab-merge-request-schema.json
- group: docs
  href: https://artifacts.apis.io/gitlab/json-schema/gitlab-issue-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/gitlab-issue-schema.json
- group: docs
  href: https://artifacts.apis.io/gitlab/json-schema/gitlab-pipeline-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/gitlab-pipeline-schema.json
- group: auth
  title: ''
  type: Security
  url: https://about.gitlab.com/security/
- group: auth
  title: ''
  type: Security
  url: https://about.gitlab.com/security/disclosure/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://about.gitlab.com/whats-new/
- group: build
  title: ''
  type: Integrations
  url: https://about.gitlab.com/integrations/
- group: company
  title: ''
  type: Partners
  url: https://about.gitlab.com/partners/technology-partners/
- group: docs
  title: ''
  type: Documentation
  url: https://about.gitlab.com/solutions/open-source/
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.gitlab.com/
- group: build
  title: ''
  type: Tools
  url: https://docs.gitlab.com/api/openapi/openapi_interactive/
- group: build
  title: ''
  type: GitHubRepository
  url: https://gitlab.com/gitlab-org/gitlab
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.gitlab.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gitlab.com/api/api_resources/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gitlab.com/api/rest/
- group: other
  href: https://artifacts.apis.io/gitlab/privacy/gitlab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gitlab-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/gitlab/deprecation/gitlab-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/gitlab-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/gitlab/eligibility/gitlab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gitlab-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gitlabhq/gitlab-duo-setup-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gitlabhq/orbit-knowledge-graph
created: '2023-11-10'
description: GitLab Inc. is an open-core company that develops GitLab, a DevOps software platform for building, securing, and managing applications. Created by Ukrainian developer Dmytro Zaporozhets and Dutch developer Sytse Sijbrandij, GitLab became the first partly-Ukrainian unicorn in 2018. Known for promoting remote work, it is one of the largest all-remote companies globally. GitLab has approximately 30 million registered users, including 1 million active licensed users.
examples:
- key_count: 6
  name: GitLab Api V4 Admin Api_Entities_Batched Background Migration Example
  slug: gitlab-api-v4-admin-api_entities_batched-background-migration-example
- key_count: 7
  name: GitLab Api V4 Admin Api_Entities_Ci_Variable Example
  slug: gitlab-api-v4-admin-api_entities_ci_variable-example
- key_count: 10
  name: GitLab Api V4 Admin Api_Entities_Cluster Example
  slug: gitlab-api-v4-admin-api_entities_cluster-example
- key_count: 2
  name: GitLab Api V4 Admin Api_Entities_Dictionary_Table Example
  slug: gitlab-api-v4-admin-api_entities_dictionary_table-example
- key_count: 10
  name: GitLab Api V4 Application Api_Entities_Appearance Example
  slug: gitlab-api-v4-application-api_entities_appearance-example
- key_count: 6
  name: GitLab Api V4 Application Api_Entities_Application With Secret Example
  slug: gitlab-api-v4-application-api_entities_application-with-secret-example
- key_count: 10
  name: GitLab Api V4 Application Api_Entities_Plan Limit Example
  slug: gitlab-api-v4-application-api_entities_plan-limit-example
- key_count: 6
  name: GitLab Api V4 Applications Api_Entities_Application With Secret Example
  slug: gitlab-api-v4-applications-api_entities_application-with-secret-example
- key_count: 1
  name: GitLab Api V4 Avatar Api_Entities_Avatar Example
  slug: gitlab-api-v4-avatar-api_entities_avatar-example
- key_count: 10
  name: GitLab Api V4 Broadcast Messages Api_Entities_Broadcast Message Example
  slug: gitlab-api-v4-broadcast-messages-api_entities_broadcast-message-example
- key_count: 5
  name: GitLab Api V4 Bulk Imports Api_Entities_Bulk Import Example
  slug: gitlab-api-v4-bulk-imports-api_entities_bulk-import-example
- key_count: 10
  name: GitLab Api V4 Bulk Imports Api_Entities_Bulk Imports Example
  slug: gitlab-api-v4-bulk-imports-api_entities_bulk-imports-example
- key_count: 10
  name: GitLab Api V4 Groups Api_Entities_Access Requester Example
  slug: gitlab-api-v4-groups-api_entities_access-requester-example
- key_count: 7
  name: GitLab Api V4 Groups Api_Entities_Badge Example
  slug: gitlab-api-v4-groups-api_entities_badge-example
- key_count: 5
  name: GitLab Api V4 Groups Api_Entities_Basic Badge Details Example
  slug: gitlab-api-v4-groups-api_entities_basic-badge-details-example
- key_count: 4
  name: GitLab Api V4 Metadata Api_Entities_Metadata Example
  slug: gitlab-api-v4-metadata-api_entities_metadata-example
- key_count: 10
  name: GitLab Api V4 Projects Api_Entities_Access Requester Example
  slug: gitlab-api-v4-projects-api_entities_access-requester-example
- key_count: 7
  name: GitLab Api V4 Projects Api_Entities_Badge Example
  slug: gitlab-api-v4-projects-api_entities_badge-example
- key_count: 5
  name: GitLab Api V4 Projects Api_Entities_Basic Badge Details Example
  slug: gitlab-api-v4-projects-api_entities_basic-badge-details-example
- key_count: 9
  name: GitLab Api V4 Projects Api_Entities_Branch Example
  slug: gitlab-api-v4-projects-api_entities_branch-example
- key_count: 10
  name: GitLab Api V4 Projects Api_Entities_Job Example
  slug: gitlab-api-v4-projects-api_entities_job-example
- key_count: 6
  name: GitLab Api V4 Projects Api_Entities_Metric Image Example
  slug: gitlab-api-v4-projects-api_entities_metric-image-example
- key_count: 4
  name: GitLab Api V4 Version Api_Entities_Metadata Example
  slug: gitlab-api-v4-version-api_entities_metadata-example
- key_count: 10
  name: GitLab Issue Example
  slug: gitlab-issue-example
- key_count: 10
  name: GitLab Merge Request Example
  slug: gitlab-merge-request-example
- key_count: 2
  name: GitLab Oauth2 Device Authorization Request Example
  slug: gitlab-oauth2-device-authorization-request-example
- key_count: 6
  name: GitLab Oauth2 Device Authorization Response Example
  slug: gitlab-oauth2-device-authorization-response-example
- key_count: 3
  name: GitLab Oauth2 Revoke Token Request Example
  slug: gitlab-oauth2-revoke-token-request-example
- key_count: 5
  name: GitLab Oauth2 Token Info Example
  slug: gitlab-oauth2-token-info-example
- key_count: 10
  name: GitLab Oauth2 Token Request Example
  slug: gitlab-oauth2-token-request-example
- key_count: 6
  name: GitLab Oauth2 Token Response Example
  slug: gitlab-oauth2-token-response-example
- key_count: 8
  name: GitLab Oauth2 User Info Example
  slug: gitlab-oauth2-user-info-example
- key_count: 10
  name: GitLab Openapi Original Api_Entities_Access Requester Example
  slug: gitlab-openapi-original-api_entities_access-requester-example
- key_count: 7
  name: GitLab Openapi Original Api_Entities_Badge Example
  slug: gitlab-openapi-original-api_entities_badge-example
- key_count: 5
  name: GitLab Openapi Original Api_Entities_Basic Badge Details Example
  slug: gitlab-openapi-original-api_entities_basic-badge-details-example
- key_count: 6
  name: GitLab Openapi Original Api_Entities_Batched Background Migration Example
  slug: gitlab-openapi-original-api_entities_batched-background-migration-example
- key_count: 9
  name: GitLab Openapi Original Api_Entities_Branch Example
  slug: gitlab-openapi-original-api_entities_branch-example
- key_count: 7
  name: GitLab Openapi Original Api_Entities_Ci_Variable Example
  slug: gitlab-openapi-original-api_entities_ci_variable-example
- key_count: 10
  name: GitLab Openapi Original Api_Entities_Cluster Example
  slug: gitlab-openapi-original-api_entities_cluster-example
- key_count: 10
  name: GitLab Openapi Original Api_Entities_Commit Example
  slug: gitlab-openapi-original-api_entities_commit-example
- key_count: 2
  name: GitLab Openapi Original Api_Entities_Custom Attribute Example
  slug: gitlab-openapi-original-api_entities_custom-attribute-example
- key_count: 2
  name: GitLab Openapi Original Api_Entities_Dictionary_Table Example
  slug: gitlab-openapi-original-api_entities_dictionary_table-example
- key_count: 6
  name: GitLab Openapi Original Api_Entities_Metric Image Example
  slug: gitlab-openapi-original-api_entities_metric-image-example
- key_count: 4
  name: GitLab Openapi Original Api_Entities_Platform_Kubernetes Example
  slug: gitlab-openapi-original-api_entities_platform_kubernetes-example
- key_count: 7
  name: GitLab Openapi Original Api_Entities_Project Identity Example
  slug: gitlab-openapi-original-api_entities_project-identity-example
- key_count: 7
  name: GitLab Openapi Original Api_Entities_Provider_Gcp Example
  slug: gitlab-openapi-original-api_entities_provider_gcp-example
- key_count: 9
  name: GitLab Openapi Original Api_Entities_User Basic Example
  slug: gitlab-openapi-original-api_entities_user-basic-example
- key_count: 10
  name: GitLab Pipeline Example
  slug: gitlab-pipeline-example
- key_count: 10
  name: GitLab Project Example
  slug: gitlab-project-example
- key_count: 10
  name: GitLab Webhooks Webhook Event Example
  slug: gitlab-webhooks-webhook-event-example
- key_count: 10
  name: GitLab Webhooks Webhook Example
  slug: gitlab-webhooks-webhook-example
- key_count: 10
  name: GitLab Webhooks Webhook Input Example
  slug: gitlab-webhooks-webhook-input-example
features:
- 'Free: 5 users, 400 compute minutes/mo, 10 GiB storage'
- 'Premium $29/user/mo: 10K compute minutes, $12 GitLab Credits/user'
- 'Ultimate custom: 50K compute minutes, $24 Credits/user, security testing'
- REST and GraphQL APIs
- 'Authenticated API: 2,000 req/min/user'
- 'Unauthenticated API: 500 req/min/IP'
- 'Search API: 30 req/min/user'
- Self-hosted Community Edition (free OSS)
- Self-hosted Enterprise Edition (paid)
- GitLab Runner for shared/dedicated runners
- OAuth 2.0 + personal access tokens + project access tokens
- Webhooks for project, group, and system events
- GitLab Duo AI assistant (separate add-on)
- Container Registry, Package Registry, Helm Chart Registry
- GitLab Pages static site hosting
- 'Application Security Testing (Ultimate): SAST, DAST, secret detection'
finops:
- has_sources: true
  method: derived
  name: GitLab Finops
  primary_unit: user
  service_category: ''
  slug: gitlab-finops
  template: false
graphqls:
- description: 'GraphQL is a query language for APIs. You can use it to request the exact data you need, and therefore limit the number of requests you need. GraphQL data is arranged in types, so your client can use '
  name: GitLab GraphQL API
  slug: gitlab-graphql
image: /assets/icons/gitlab.png
json_schemas:
- name: API_Entities_AccessRequester
  property_count: 10
  slug: gitlab-api-entities-access-requester
- name: API_Entities_Appearance
  property_count: 16
  slug: gitlab-api-entities-appearance
- name: API_Entities_Application
  property_count: 5
  slug: gitlab-api-entities-application
- name: API_Entities_ApplicationWithSecret
  property_count: 6
  slug: gitlab-api-entities-application-with-secret
- name: API_Entities_Avatar
  property_count: 1
  slug: gitlab-api-entities-avatar
- name: API_Entities_Badge
  property_count: 7
  slug: gitlab-api-entities-badge
- name: API_Entities_BasicBadgeDetails
  property_count: 5
  slug: gitlab-api-entities-basic-badge-details
- name: API_Entities_BatchedBackgroundMigration
  property_count: 6
  slug: gitlab-api-entities-batched-background-migration
- name: API_Entities_Branch
  property_count: 9
  slug: gitlab-api-entities-branch
- name: API_Entities_BroadcastMessage
  property_count: 11
  slug: gitlab-api-entities-broadcast-message
- name: API_Entities_BulkImport
  property_count: 5
  slug: gitlab-api-entities-bulk-import
- name: API_Entities_BulkImports
  property_count: 16
  slug: gitlab-api-entities-bulk-imports
- name: API_Entities_Ci_Variable
  property_count: 7
  slug: gitlab-api-entities-ci-variable
- name: API_Entities_Cluster
  property_count: 15
  slug: gitlab-api-entities-cluster
- name: API_Entities_Dictionary_Table
  property_count: 2
  slug: gitlab-api-entities-dictionary-table
- name: API_Entities_Job
  property_count: 19
  slug: gitlab-api-entities-job
- name: API_Entities_Metadata
  property_count: 4
  slug: gitlab-api-entities-metadata
- name: API_Entities_MetricImage
  property_count: 6
  slug: gitlab-api-entities-metric-image
- name: API_Entities_PlanLimit
  property_count: 20
  slug: gitlab-api-entities-plan-limit
- name: API_Entities_BatchedBackgroundMigration
  property_count: 6
  slug: gitlab-api-v4-admin-api_entities_batched-background-migration
- name: API_Entities_Ci_Variable
  property_count: 7
  slug: gitlab-api-v4-admin-api_entities_ci_variable
- name: API_Entities_Cluster
  property_count: 15
  slug: gitlab-api-v4-admin-api_entities_cluster
- name: API_Entities_Dictionary_Table
  property_count: 2
  slug: gitlab-api-v4-admin-api_entities_dictionary_table
- name: API_Entities_Appearance
  property_count: 16
  slug: gitlab-api-v4-application-api_entities_appearance
- name: API_Entities_ApplicationWithSecret
  property_count: 6
  slug: gitlab-api-v4-application-api_entities_application-with-secret
- name: API_Entities_PlanLimit
  property_count: 20
  slug: gitlab-api-v4-application-api_entities_plan-limit
- name: API_Entities_ApplicationWithSecret
  property_count: 6
  slug: gitlab-api-v4-applications-api_entities_application-with-secret
- name: API_Entities_Avatar
  property_count: 1
  slug: gitlab-api-v4-avatar-api_entities_avatar
- name: API_Entities_BroadcastMessage
  property_count: 11
  slug: gitlab-api-v4-broadcast-messages-api_entities_broadcast-message
- name: API_Entities_BulkImport
  property_count: 5
  slug: gitlab-api-v4-bulk-imports-api_entities_bulk-import
- name: API_Entities_BulkImports
  property_count: 16
  slug: gitlab-api-v4-bulk-imports-api_entities_bulk-imports
- name: API_Entities_AccessRequester
  property_count: 10
  slug: gitlab-api-v4-groups-api_entities_access-requester
- name: API_Entities_Badge
  property_count: 7
  slug: gitlab-api-v4-groups-api_entities_badge
- name: API_Entities_BasicBadgeDetails
  property_count: 5
  slug: gitlab-api-v4-groups-api_entities_basic-badge-details
- name: API_Entities_Metadata
  property_count: 4
  slug: gitlab-api-v4-metadata-api_entities_metadata
- name: API_Entities_AccessRequester
  property_count: 10
  slug: gitlab-api-v4-projects-api_entities_access-requester
- name: API_Entities_Badge
  property_count: 7
  slug: gitlab-api-v4-projects-api_entities_badge
- name: API_Entities_BasicBadgeDetails
  property_count: 5
  slug: gitlab-api-v4-projects-api_entities_basic-badge-details
- name: API_Entities_Branch
  property_count: 9
  slug: gitlab-api-v4-projects-api_entities_branch
- name: API_Entities_Job
  property_count: 19
  slug: gitlab-api-v4-projects-api_entities_job
- name: API_Entities_MetricImage
  property_count: 6
  slug: gitlab-api-v4-projects-api_entities_metric-image
- name: API_Entities_Metadata
  property_count: 4
  slug: gitlab-api-v4-version-api_entities_metadata
- name: APIEntitiesApplicationSetting
  property_count: 690
  slug: gitlab-apientities-application-setting
- name: APIEntitiesGeoNodeStatus
  property_count: 605
  slug: gitlab-apientities-geo-node-status
- name: APIEntitiesGeoSiteStatus
  property_count: 605
  slug: gitlab-apientities-geo-site-status
- name: DeviceAuthorizationRequest
  property_count: 2
  slug: gitlab-device-authorization-request
- name: DeviceAuthorizationResponse
  property_count: 6
  slug: gitlab-device-authorization-response
- name: GitLab Issue
  property_count: 29
  slug: gitlab-issue
- name: GitLab Merge Request
  property_count: 33
  slug: gitlab-merge-request
- name: DeviceAuthorizationRequest
  property_count: 2
  slug: gitlab-oauth2-device-authorization-request
- name: DeviceAuthorizationResponse
  property_count: 6
  slug: gitlab-oauth2-device-authorization-response
- name: RevokeTokenRequest
  property_count: 3
  slug: gitlab-oauth2-revoke-token-request
- name: TokenInfo
  property_count: 5
  slug: gitlab-oauth2-token-info
- name: TokenRequest
  property_count: 10
  slug: gitlab-oauth2-token-request
- name: TokenResponse
  property_count: 6
  slug: gitlab-oauth2-token-response
- name: UserInfo
  property_count: 8
  slug: gitlab-oauth2-user-info
- name: API_Entities_AccessRequester
  property_count: 10
  slug: gitlab-openapi-original-api_entities_access-requester
- name: API_Entities_Badge
  property_count: 7
  slug: gitlab-openapi-original-api_entities_badge
- name: API_Entities_BasicBadgeDetails
  property_count: 5
  slug: gitlab-openapi-original-api_entities_basic-badge-details
- name: API_Entities_BatchedBackgroundMigration
  property_count: 6
  slug: gitlab-openapi-original-api_entities_batched-background-migration
- name: API_Entities_Branch
  property_count: 9
  slug: gitlab-openapi-original-api_entities_branch
- name: API_Entities_Ci_Variable
  property_count: 7
  slug: gitlab-openapi-original-api_entities_ci_variable
- name: API_Entities_Cluster
  property_count: 15
  slug: gitlab-openapi-original-api_entities_cluster
- name: API_Entities_Commit
  property_count: 14
  slug: gitlab-openapi-original-api_entities_commit
- name: API_Entities_CustomAttribute
  property_count: 2
  slug: gitlab-openapi-original-api_entities_custom-attribute
- name: API_Entities_Dictionary_Table
  property_count: 2
  slug: gitlab-openapi-original-api_entities_dictionary_table
- name: API_Entities_MetricImage
  property_count: 6
  slug: gitlab-openapi-original-api_entities_metric-image
- name: API_Entities_Platform_Kubernetes
  property_count: 4
  slug: gitlab-openapi-original-api_entities_platform_kubernetes
- name: API_Entities_ProjectIdentity
  property_count: 7
  slug: gitlab-openapi-original-api_entities_project-identity
- name: API_Entities_Provider_Gcp
  property_count: 7
  slug: gitlab-openapi-original-api_entities_provider_gcp
- name: API_Entities_UserBasic
  property_count: 9
  slug: gitlab-openapi-original-api_entities_user-basic
- name: GitLab Pipeline
  property_count: 22
  slug: gitlab-pipeline
- name: postApiV4GeoStatusRequest
  property_count: 1
  slug: gitlab-post-api-v4-geo-status-request
- name: GitLab Project
  property_count: 33
  slug: gitlab-project
- name: putApiV4ApplicationSettingsRequest
  property_count: 687
  slug: gitlab-put-api-v4-application-settings-request
- name: putApiV4ProjectsIdRequest
  property_count: 124
  slug: gitlab-put-api-v4-projects-id-request
- name: RevokeTokenRequest
  property_count: 3
  slug: gitlab-revoke-token-request
- name: TokenInfo
  property_count: 5
  slug: gitlab-token-info
- name: TokenRequest
  property_count: 10
  slug: gitlab-token-request
- name: TokenResponse
  property_count: 6
  slug: gitlab-token-response
- name: UserInfo
  property_count: 8
  slug: gitlab-user-info
- name: WebhookEvent
  property_count: 10
  slug: gitlab-webhook-event
- name: WebhookInput
  property_count: 19
  slug: gitlab-webhook-input
- name: Webhook
  property_count: 24
  slug: gitlab-webhook
- name: WebhookEvent
  property_count: 10
  slug: gitlab-webhooks-webhook-event
- name: WebhookInput
  property_count: 19
  slug: gitlab-webhooks-webhook-input
- name: Webhook
  property_count: 24
  slug: gitlab-webhooks-webhook
json_structures:
- name: GitLab Api V4 Admin Api_Entities_Batched Background Migration Structure
  property_count: 6
  slug: gitlab-api-v4-admin-api_entities_batched-background-migration-structure
- name: GitLab Api V4 Admin Api_Entities_Ci_Variable Structure
  property_count: 7
  slug: gitlab-api-v4-admin-api_entities_ci_variable-structure
- name: GitLab Api V4 Admin Api_Entities_Cluster Structure
  property_count: 15
  slug: gitlab-api-v4-admin-api_entities_cluster-structure
- name: GitLab Api V4 Admin Api_Entities_Dictionary_Table Structure
  property_count: 2
  slug: gitlab-api-v4-admin-api_entities_dictionary_table-structure
- name: GitLab Api V4 Application Api_Entities_Appearance Structure
  property_count: 16
  slug: gitlab-api-v4-application-api_entities_appearance-structure
- name: GitLab Api V4 Application Api_Entities_Application With Secret Structure
  property_count: 6
  slug: gitlab-api-v4-application-api_entities_application-with-secret-structure
- name: GitLab Api V4 Application Api_Entities_Plan Limit Structure
  property_count: 20
  slug: gitlab-api-v4-application-api_entities_plan-limit-structure
- name: GitLab Api V4 Applications Api_Entities_Application With Secret Structure
  property_count: 6
  slug: gitlab-api-v4-applications-api_entities_application-with-secret-structure
- name: GitLab Api V4 Avatar Api_Entities_Avatar Structure
  property_count: 1
  slug: gitlab-api-v4-avatar-api_entities_avatar-structure
- name: GitLab Api V4 Broadcast Messages Api_Entities_Broadcast Message Structure
  property_count: 11
  slug: gitlab-api-v4-broadcast-messages-api_entities_broadcast-message-structure
- name: GitLab Api V4 Bulk Imports Api_Entities_Bulk Import Structure
  property_count: 5
  slug: gitlab-api-v4-bulk-imports-api_entities_bulk-import-structure
- name: GitLab Api V4 Bulk Imports Api_Entities_Bulk Imports Structure
  property_count: 16
  slug: gitlab-api-v4-bulk-imports-api_entities_bulk-imports-structure
- name: GitLab Api V4 Groups Api_Entities_Access Requester Structure
  property_count: 10
  slug: gitlab-api-v4-groups-api_entities_access-requester-structure
- name: GitLab Api V4 Groups Api_Entities_Badge Structure
  property_count: 7
  slug: gitlab-api-v4-groups-api_entities_badge-structure
- name: GitLab Api V4 Groups Api_Entities_Basic Badge Details Structure
  property_count: 5
  slug: gitlab-api-v4-groups-api_entities_basic-badge-details-structure
- name: GitLab Api V4 Metadata Api_Entities_Metadata Structure
  property_count: 4
  slug: gitlab-api-v4-metadata-api_entities_metadata-structure
- name: GitLab Api V4 Projects Api_Entities_Access Requester Structure
  property_count: 10
  slug: gitlab-api-v4-projects-api_entities_access-requester-structure
- name: GitLab Api V4 Projects Api_Entities_Badge Structure
  property_count: 7
  slug: gitlab-api-v4-projects-api_entities_badge-structure
- name: GitLab Api V4 Projects Api_Entities_Basic Badge Details Structure
  property_count: 5
  slug: gitlab-api-v4-projects-api_entities_basic-badge-details-structure
- name: GitLab Api V4 Projects Api_Entities_Branch Structure
  property_count: 9
  slug: gitlab-api-v4-projects-api_entities_branch-structure
- name: GitLab Api V4 Projects Api_Entities_Job Structure
  property_count: 19
  slug: gitlab-api-v4-projects-api_entities_job-structure
- name: GitLab Api V4 Projects Api_Entities_Metric Image Structure
  property_count: 6
  slug: gitlab-api-v4-projects-api_entities_metric-image-structure
- name: GitLab Api V4 Version Api_Entities_Metadata Structure
  property_count: 4
  slug: gitlab-api-v4-version-api_entities_metadata-structure
- name: GitLab Issue Structure
  property_count: 29
  slug: gitlab-issue-structure
- name: GitLab Merge Request Structure
  property_count: 33
  slug: gitlab-merge-request-structure
- name: GitLab Oauth2 Device Authorization Request Structure
  property_count: 2
  slug: gitlab-oauth2-device-authorization-request-structure
- name: GitLab Oauth2 Device Authorization Response Structure
  property_count: 6
  slug: gitlab-oauth2-device-authorization-response-structure
- name: GitLab Oauth2 Revoke Token Request Structure
  property_count: 3
  slug: gitlab-oauth2-revoke-token-request-structure
- name: GitLab Oauth2 Token Info Structure
  property_count: 5
  slug: gitlab-oauth2-token-info-structure
- name: GitLab Oauth2 Token Request Structure
  property_count: 10
  slug: gitlab-oauth2-token-request-structure
- name: GitLab Oauth2 Token Response Structure
  property_count: 6
  slug: gitlab-oauth2-token-response-structure
- name: GitLab Oauth2 User Info Structure
  property_count: 8
  slug: gitlab-oauth2-user-info-structure
- name: GitLab Openapi Original Api_Entities_Access Requester Structure
  property_count: 10
  slug: gitlab-openapi-original-api_entities_access-requester-structure
- name: GitLab Openapi Original Api_Entities_Badge Structure
  property_count: 7
  slug: gitlab-openapi-original-api_entities_badge-structure
- name: GitLab Openapi Original Api_Entities_Basic Badge Details Structure
  property_count: 5
  slug: gitlab-openapi-original-api_entities_basic-badge-details-structure
- name: GitLab Openapi Original Api_Entities_Batched Background Migration Structure
  property_count: 6
  slug: gitlab-openapi-original-api_entities_batched-background-migration-structure
- name: GitLab Openapi Original Api_Entities_Branch Structure
  property_count: 9
  slug: gitlab-openapi-original-api_entities_branch-structure
- name: GitLab Openapi Original Api_Entities_Ci_Variable Structure
  property_count: 7
  slug: gitlab-openapi-original-api_entities_ci_variable-structure
- name: GitLab Openapi Original Api_Entities_Cluster Structure
  property_count: 15
  slug: gitlab-openapi-original-api_entities_cluster-structure
- name: GitLab Openapi Original Api_Entities_Commit Structure
  property_count: 14
  slug: gitlab-openapi-original-api_entities_commit-structure
- name: GitLab Openapi Original Api_Entities_Custom Attribute Structure
  property_count: 2
  slug: gitlab-openapi-original-api_entities_custom-attribute-structure
- name: GitLab Openapi Original Api_Entities_Dictionary_Table Structure
  property_count: 2
  slug: gitlab-openapi-original-api_entities_dictionary_table-structure
- name: GitLab Openapi Original Api_Entities_Metric Image Structure
  property_count: 6
  slug: gitlab-openapi-original-api_entities_metric-image-structure
- name: GitLab Openapi Original Api_Entities_Platform_Kubernetes Structure
  property_count: 4
  slug: gitlab-openapi-original-api_entities_platform_kubernetes-structure
- name: GitLab Openapi Original Api_Entities_Project Identity Structure
  property_count: 7
  slug: gitlab-openapi-original-api_entities_project-identity-structure
- name: GitLab Openapi Original Api_Entities_Provider_Gcp Structure
  property_count: 7
  slug: gitlab-openapi-original-api_entities_provider_gcp-structure
- name: GitLab Openapi Original Api_Entities_User Basic Structure
  property_count: 9
  slug: gitlab-openapi-original-api_entities_user-basic-structure
- name: GitLab Pipeline Structure
  property_count: 22
  slug: gitlab-pipeline-structure
- name: GitLab Project Structure
  property_count: 33
  slug: gitlab-project-structure
- name: GitLab Webhooks Webhook Event Structure
  property_count: 10
  slug: gitlab-webhooks-webhook-event-structure
- name: GitLab Webhooks Webhook Input Structure
  property_count: 19
  slug: gitlab-webhooks-webhook-input-structure
- name: GitLab Webhooks Webhook Structure
  property_count: 24
  slug: gitlab-webhooks-webhook-structure
jsonld:
- class_count: 38
  name: Gitlab Context
  property_count: 268
  slug: gitlab-context
layout: provider
mcp_servers:
- description: Remote MCP server at gitlab.com over HTTP requiring OAuth; 59 tools listed.
  name: GitLab MCP Server
  slug: gitlab
modified: '2026-11-05'
name: GitLab
nav: Providers
network: true
overview: 'GitLab publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 189 APIs, including Applications API, Authorization API, Broadcast Messages API, and 186 more. Tagged areas include Code, Developer Tools, Platform, Software Development, and Version Control.


  The GitLab catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  GitLab''s developer surface includes authentication, changelog, CLI, developer portal, documentation, engineering blog, pricing, and 103 more developer resources.'
plans:
- name: GitLab Plans Pricing
  plan_count: 9
  slug: gitlab-plans-pricing
- name: GitLab Price Estimates
  plan_count: 0
  slug: gitlab-price-estimates
random_paper: 27
rate_limits:
- limit_count: 67
  name: GitLab Rate Limits
  slug: gitlab-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: GitLab — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: gitlab-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: GitLab — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: gitlab-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 118
  extends:
  - spectral:oas
  name: GitLab API Rules
  rule_count: 77
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 18
  slug: gitlab-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: GitLab API Rules
  rule_count: 26
  severity_counts:
    error: 14
    hint: 0
    info: 3
    warn: 9
  slug: gitlab-spectral-rules
scopes:
- name: GitLab Scopes
  scope_count: 25
  slug: gitlab-scopes
  summary_line: 25 scopes · authorizationCode/clientCredentials/deviceCode
score:
  band: exemplar
  composite: 83.7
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
    base: 76.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 83.7
  coverage:
    artifact_dirs: 52
    catalog_earned: 91.0
    catalog_earned_first_party: 24.0
    catalog_gap: 24.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 45.5
    contract_quality: 74.7
    developer_ergonomics: 75.0
    discoverability: 75.0
    operational_transparency: 95.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 83.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 187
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
screenshot: https://apis.io/screenshots/gitlab/gitlab-2026-06-20T181844.png
security:
- kind: authentication
  name: GitLab Authentication
  slug: gitlab-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: GitLab Domain Security
  slug: gitlab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GitLab Vulnerability Disclosure
  slug: gitlab-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: GitLab Trust Center
  slug: gitlab-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, GDPR, CSA STAR
skill_count: 7
skills:
- name: gitlab-commit-and-open-merge-request
  slug: gitlab-commit-and-open-merge-request
  url: https://artifacts.apis.io/gitlab/skills/gitlab-commit-and-open-merge-request.md
- name: gitlab-create-protect-branch
  slug: gitlab-create-protect-branch
  url: https://artifacts.apis.io/gitlab/skills/gitlab-create-protect-branch.md
- name: gitlab-debug-failed-pipeline
  slug: gitlab-debug-failed-pipeline
  url: https://artifacts.apis.io/gitlab/skills/gitlab-debug-failed-pipeline.md
- name: gitlab-manage-group-badges
  slug: gitlab-manage-group-badges
  url: https://artifacts.apis.io/gitlab/skills/gitlab-manage-group-badges.md
- name: gitlab-manage-project-webhooks
  slug: gitlab-manage-project-webhooks
  url: https://artifacts.apis.io/gitlab/skills/gitlab-manage-project-webhooks.md
- name: gitlab-review-and-merge-merge-request
  slug: gitlab-review-and-merge-merge-request
  url: https://artifacts.apis.io/gitlab/skills/gitlab-review-and-merge-merge-request.md
- name: gitlab-run-manual-job
  slug: gitlab-run-manual-job
  url: https://artifacts.apis.io/gitlab/skills/gitlab-run-manual-job.md
slug: gitlab
solutions:
- description: Core DevOps platform with unlimited repositories, CI/CD, issue tracking, and API access.
  name: GitLab Free
- description: Advanced DevOps with merge request approvals, code owners, and priority support.
  name: GitLab Premium
- description: Enterprise DevOps with security scanning, compliance, and advanced API features.
  name: GitLab Ultimate
- description: Single-tenant SaaS deployment with dedicated infrastructure and enhanced security.
  name: GitLab Dedicated
tags:
- Code
- Developer Tools
- Platform
- Software Development
- Version Control
- GitLab
use_cases:
- description: Automate CI/CD pipeline creation, runner management, and deployment workflows.
  name: DevOps Automation
- description: Programmatically manage issues, milestones, boards, and merge requests.
  name: Project Management
- description: Manage GitLab configuration, groups, projects, and settings through APIs.
  name: Infrastructure as Code
- description: Access vulnerability reports, security scan results, and compliance data.
  name: Security and Compliance
- description: Bulk import projects, users, and data from other platforms.
  name: Migration and Integration
- description: Build custom developer tools, dashboards, and bots for GitLab workflows.
  name: Custom Tooling
- description: Manage Docker images, Kubernetes clusters, and container deployments.
  name: Container Management
- description: Extract project analytics, contribution data, and productivity metrics.
  name: Analytics and Reporting
website: https://about.gitlab.com/
---
