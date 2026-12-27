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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 83
  human_in_the_loop: 3
  name: SigNoz Agentic Access
  operation_count: 162
  slug: signoz-agentic-access
  summary_line: 162 operations · 83 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The alerts API from SigNoz — 1 operation(s) for alerts.
  name: SigNoz Alerts API
  phrasing_intents:
  - id: GetAlerts
    intent: List my organization's alerts
    question: What alerts are firing in my organization right now?
  phrasing_ops: 1
  slug: signoz-alerts-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The authdomains API from SigNoz — 2 operation(s) for authdomains.
  name: SigNoz Authdomains API
  phrasing_intents:
  - id: ListAuthDomains
    intent: List auth domains
    question: Which auth domains are configured for my tenant?
  - id: CreateAuthDomain
    intent: Create an auth domain
    question: How do I add a new OIDC auth domain?
  - id: DeleteAuthDomain
    intent: Delete an auth domain
    question: How do I remove an auth domain?
  - id: UpdateAuthDomain
    intent: Update an auth domain configuration
    question: Can I change the certificate or host of an auth domain?
  phrasing_ops: 4
  slug: signoz-authdomains-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The authz API from SigNoz — 2 operation(s) for authz.
  name: SigNoz Authz API
  phrasing_intents:
  - id: AuthzCheck
    intent: Check whether I have permissions for a transaction
    question: Can I check whether the current user is allowed to perform a given transaction?
  - id: AuthzResources
    intent: List available authorization resources
    question: What resources can I request permissions for?
  phrasing_ops: 2
  slug: signoz-authz-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The channels API from SigNoz — 4 operation(s) for channels.
  name: SigNoz Channels API
  phrasing_intents:
  - id: ListChannels
    intent: List notification channels
    question: Which notification channels are set up for my organization?
  - id: CreateChannel
    intent: Create a notification channel
    question: How do I send alerts to Slack when a service goes down?
  - id: DeleteChannelByID
    intent: Delete a notification channel
    question: How do I remove an alert channel I no longer use?
  - id: GetChannelByID
    intent: Get a notification channel
    question: How do I look up one notification channel by ID?
  - id: UpdateChannelByID
    intent: Update a notification channel
    question: How do I change the Slack webhook on an existing channel?
  - id: TestChannel
    intent: Test a notification channel
    question: How do I send a test alert to a channel before going live?
  - id: TestChannelDeprecated
    intent: Test a notification channel (legacy)
    question: Is there an older endpoint for testing a notification channel?
  phrasing_ops: 7
  slug: signoz-channels-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The dashboard API from SigNoz — 3 operation(s) for dashboard.
  name: SigNoz Dashboard API
  phrasing_intents:
  - id: DeletePublicDashboard
    intent: Disable public sharing on a dashboard
    question: How do I stop a dashboard from being publicly shared?
  - id: GetPublicDashboard
    intent: Get a dashboard's public sharing config
    question: How do I see the public sharing settings of a dashboard?
  - id: CreatePublicDashboard
    intent: Enable public sharing on a dashboard
    question: How do I make a dashboard publicly shareable?
  - id: UpdatePublicDashboard
    intent: Update a dashboard's public sharing config
    question: How do I change the default time range on a public dashboard?
  - id: GetPublicDashboardData
    intent: Get sanitized data for a public dashboard
    question: How do I fetch the sanitized dashboard data for public sharing?
  - id: GetPublicDashboardWidgetQueryRange
    intent: Get a public dashboard widget's query range
    question: How do I get the query range result for a widget on a public dashboard?
  phrasing_ops: 6
  slug: signoz-dashboard-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The downtimeschedules API from SigNoz — 2 operation(s) for downtimeschedules.
  name: SigNoz Downtimeschedules API
  phrasing_intents:
  - id: ListDowntimeSchedules
    intent: List planned maintenance schedules
    question: Which planned maintenance windows are scheduled?
  - id: CreateDowntimeSchedule
    intent: Create a planned maintenance schedule
    question: How do I schedule planned maintenance for a set of alerts?
  - id: DeleteDowntimeScheduleByID
    intent: Delete a downtime schedule
    question: How do I remove a planned maintenance window?
  - id: GetDowntimeScheduleByID
    intent: Get a downtime schedule
    question: What schedule is set up for a particular downtime ID?
  - id: UpdateDowntimeScheduleByID
    intent: Update a downtime schedule
    question: Can I change the schedule of an existing downtime window?
  phrasing_ops: 5
  slug: signoz-downtimeschedules-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The features API from SigNoz — 1 operation(s) for features.
  name: SigNoz Features API
  phrasing_intents:
  - id: GetFeatures
    intent: List supported features
    question: Which features does SigNoz support?
  phrasing_ops: 1
  slug: signoz-features-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The fields API from SigNoz — 2 operation(s) for fields.
  name: SigNoz Fields API
  phrasing_intents:
  - id: GetFieldsKeys
    intent: List field keys for a signal
    question: Which field keys are available for a given metric or log signal?
  - id: GetFieldsValues
    intent: List values for a field
    question: What values exist for a particular field key?
  phrasing_ops: 2
  slug: signoz-fields-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The gateway API from SigNoz — 5 operation(s) for gateway.
  name: SigNoz Gateway API
  phrasing_intents:
  - id: GetIngestionKeys
    intent: List ingestion keys for a workspace
    question: Which ingestion keys are set up for my workspace?
  - id: CreateIngestionKey
    intent: Create an ingestion key
    question: How do I generate a new ingestion key for my workspace?
  - id: DeleteIngestionKey
    intent: Delete an ingestion key
    question: How do I revoke an ingestion key?
  - id: UpdateIngestionKey
    intent: Rename or expire an ingestion key
    question: Can I rename an existing ingestion key?
  - id: CreateIngestionKeyLimit
    intent: Set a limit on an ingestion key
    question: How do I cap how much data an ingestion key can send?
  - id: DeleteIngestionKeyLimit
    intent: Remove a limit from an ingestion key
    question: How do I remove a data limit from an ingestion key?
  - id: UpdateIngestionKeyLimit
    intent: Change an ingestion key's limit
    question: Can I change the config of an existing ingestion key limit?
  - id: SearchIngestionKeys
    intent: Find ingestion keys by name
    question: Which ingestion key is named for a particular service?
  phrasing_ops: 8
  slug: signoz-gateway-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The global API from SigNoz — 1 operation(s) for global.
  name: SigNoz Global API
  phrasing_intents:
  - id: GetGlobalConfig
    intent: Get the global configuration
    question: What global configuration is currently set for SigNoz?
  phrasing_ops: 1
  slug: signoz-global-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The health API from SigNoz — 3 operation(s) for health.
  name: SigNoz Health API
  phrasing_intents:
  - id: Healthz
    intent: Check the SigNoz API health
    question: Is the SigNoz API up and responding?
  - id: Livez
    intent: Check liveness of the SigNoz API
    question: Is the SigNoz API process still alive?
  - id: Readyz
    intent: Check readiness of the SigNoz API
    question: Is the SigNoz API ready to accept traces and logs?
  phrasing_ops: 3
  slug: signoz-health-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The inframonitoring API from SigNoz — 2 operation(s) for inframonitoring.
  name: SigNoz Inframonitoring API
  phrasing_intents:
  - id: ListHosts
    intent: List infrastructure hosts with metrics
    question: Which servers are reporting infrastructure metrics right now?
  - id: ListPods
    intent: List Kubernetes pods with metrics
    question: Which Kubernetes pods are running in my clusters?
  phrasing_ops: 2
  slug: signoz-inframonitoring-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The llmpricingrules API from SigNoz — 2 operation(s) for llmpricingrules.
  name: SigNoz Llmpricingrules API
  phrasing_intents:
  - id: ListLLMPricingRules
    intent: List LLM pricing rules
    question: What LLM pricing rules are configured for my organization?
  - id: CreateOrUpdateLLMPricingRules
    intent: Create or update LLM pricing rules
    question: How do I upload a batch of LLM pricing rules?
  - id: DeleteLLMPricingRule
    intent: Delete an LLM pricing rule
    question: How do I remove an LLM pricing rule?
  - id: GetLLMPricingRule
    intent: Get an LLM pricing rule
    question: What does one LLM pricing rule contain?
  phrasing_ops: 4
  slug: signoz-llmpricingrules-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The logs API from SigNoz — 2 operation(s) for logs.
  name: SigNoz Logs API
  phrasing_intents:
  - id: HandleExportRawDataPOST
    intent: Export raw trace or log data
    question: How do I export raw logs for a time range so I can load them into a data warehouse?
  - id: ListPromotedAndIndexedPaths
    intent: List promoted and indexed log paths
    question: Which log paths are promoted and indexed?
  - id: HandlePromoteAndIndexPaths
    intent: Promote and index log paths
    question: How do I make a log path searchable by name?
  phrasing_ops: 3
  slug: signoz-logs-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The metrics API from SigNoz — 10 operation(s) for metrics.
  name: SigNoz Metrics API
  phrasing_intents:
  - id: ListMetrics
    intent: List metric names
    question: Which metric names have been recorded in SigNoz?
  - id: GetMetricAlerts
    intent: List alerts for a metric
    question: What alerts are configured for a particular metric?
  - id: GetMetricAttributes
    intent: List attribute keys and values for a metric
    question: What unique attribute values exist for a metric?
  - id: GetMetricDashboards
    intent: List dashboards a metric is on
    question: Which dashboards include a given metric?
  - id: GetMetricHighlights
    intent: Get a metric's data highlights
    question: How many data points and time series does a metric have?
  - id: GetMetricMetadata
    intent: Get a metric's description, unit and type
    question: What is the description and unit of a metric?
  - id: UpdateMetricMetadata
    intent: Update a metric's metadata
    question: How do I change a metric's description or unit?
  - id: InspectMetrics
    intent: Inspect raw metric data points
    question: Can I see the raw data points of a metric within a time range?
  phrasing_ops: 11
  slug: signoz-metrics-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The orgs API from SigNoz — 1 operation(s) for orgs.
  name: SigNoz Orgs API
  phrasing_intents:
  - id: GetMyOrganization
    intent: Get my organization
    question: Which organization does my user belong to?
  - id: UpdateMyOrganization
    intent: Update my organization
    question: Can I change the display name of the organization I belong to?
  phrasing_ops: 2
  slug: signoz-orgs-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The preferences API from SigNoz — 4 operation(s) for preferences.
  name: SigNoz Preferences API
  phrasing_intents:
  - id: ListOrgPreferences
    intent: List organization preferences
    question: What preferences are set for my organization?
  - id: GetOrgPreference
    intent: Get an organization preference
    question: What value does a specific org preference have?
  - id: UpdateOrgPreference
    intent: Update an organization preference
    question: How do I change an organization preference?
  - id: ListUserPreferences
    intent: List user preferences
    question: What preferences are set for the current user?
  - id: GetUserPreference
    intent: Get a user preference
    question: What value does a specific user preference have?
  - id: UpdateUserPreference
    intent: Update a user preference
    question: How do I change my personal preference?
  phrasing_ops: 6
  slug: signoz-preferences-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The querier API from SigNoz — 2 operation(s) for querier.
  name: SigNoz Querier API
  phrasing_intents:
  - id: QueryRangeV5
    intent: Query logs, metrics and traces over a time range
    question: How do I run a PromQL or ClickHouse SQL query over a time range?
  - id: ReplaceVariables
    intent: Substitute variables into a query
    question: How do I resolve variables in a query before running it?
  phrasing_ops: 2
  slug: signoz-querier-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The role API from SigNoz — 3 operation(s) for role.
  name: SigNoz Role API
  phrasing_intents:
  - id: ListRoles
    intent: List roles
    question: Which roles are defined in SigNoz?
  - id: CreateRole
    intent: Create a role
    question: How do I create a new role?
  - id: DeleteRole
    intent: Delete a role
    question: How do I delete a role?
  - id: GetRole
    intent: Get a role
    question: What does a particular role define?
  - id: PatchRole
    intent: Update a role's description
    question: How do I change a role's description?
  - id: GetObjects
    intent: List objects connected to a role
    question: Which objects are connected to a role through a relation?
  - id: PatchObjects
    intent: Add or remove objects from a role
    question: How do I add objects to a role?
  phrasing_ops: 7
  slug: signoz-role-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The routepolicies API from SigNoz — 2 operation(s) for routepolicies.
  name: SigNoz Routepolicies API
  phrasing_intents:
  - id: GetAllRoutePolicies
    intent: List route policies
    question: Which route policies exist in my organization?
  - id: CreateRoutePolicy
    intent: Create a route policy
    question: How do I route logs to a channel with a condition?
  - id: DeleteRoutePolicyByID
    intent: Delete a route policy
    question: How do I remove a routing rule?
  - id: GetRoutePolicyByID
    intent: Get a route policy
    question: What channels and expression does a given route policy use?
  - id: UpdateRoutePolicy
    intent: Update a route policy
    question: How do I change the channels a route policy routes to?
  phrasing_ops: 5
  slug: signoz-routepolicies-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The rules API from SigNoz — 9 operation(s) for rules.
  name: SigNoz Rules API
  phrasing_intents:
  - id: ListRules
    intent: List alert rules
    question: Which alert rules are configured in SigNoz?
  - id: CreateRule
    intent: Create an alert rule
    question: How do I create a new alert rule?
  - id: DeleteRuleByID
    intent: Delete an alert rule
    question: How do I delete an alert rule?
  - id: GetRuleByID
    intent: Get an alert rule by ID
    question: How do I look up one alert rule by its ID?
  - id: PatchRuleByID
    intent: Partially update an alert rule
    question: Can I change just the condition of an existing rule without resending the rest?
  - id: UpdateRuleByID
    intent: Replace an alert rule
    question: How do I overwrite an existing alert rule's condition and settings?
  - id: GetRuleHistoryFilterKeys
    intent: List label keys in rule history
    question: Which label keys appear in a rule's history?
  - id: GetRuleHistoryFilterValues
    intent: List label values for a key in rule history
    question: What values does a particular label take in a rule's history?
  phrasing_ops: 13
  slug: signoz-rules-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The sessions API from SigNoz — 7 operation(s) for sessions.
  name: SigNoz Sessions API
  phrasing_intents:
  - id: CreateSessionByGoogleCallback
    intent: Create a session from a Google callback
    question: How do I create a session after a user signs in with Google?
  - id: CreateSessionByOIDCCallback
    intent: Create a session from an OIDC callback
    question: How do I create a session after a user signs in with an OIDC provider?
  - id: CreateSessionBySAMLCallback
    intent: Create a session from a SAML callback
    question: How do I create a session after a user signs in with SAML?
  - id: DeleteSession
    intent: Delete the current session
    question: How do I sign out the current user?
  - id: GetSessionContext
    intent: Get the current session context
    question: What context is attached to my current session?
  - id: CreateSessionByEmailPassword
    intent: Create a session with email and password
    question: How do I create a session by logging in with an email and password?
  - id: RotateSession
    intent: Rotate the current session
    question: How do I refresh a session with a refresh token?
  phrasing_ops: 7
  slug: signoz-sessions-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The spanmapper API from SigNoz — 4 operation(s) for spanmapper.
  name: SigNoz Spanmapper API
  phrasing_intents:
  - id: ListSpanMapperGroups
    intent: List span attribute mapping groups
    question: Which span attribute mapping groups exist in my org?
  - id: CreateSpanMapperGroup
    intent: Create a span attribute mapping group
    question: How do I group span attributes so they map to the same field?
  - id: DeleteSpanMapperGroup
    intent: Delete a span attribute mapping group
    question: What happens to the mappers when I delete a mapping group?
  - id: UpdateSpanMapperGroup
    intent: Update a span attribute mapping group
    question: Can I rename an existing span mapping group?
  - id: ListSpanMappers
    intent: List span mappers in a group
    question: Which span mappers belong to a particular mapping group?
  - id: CreateSpanMapper
    intent: Add a span mapper to a group
    question: How do I map a span attribute to a field context?
  - id: DeleteSpanMapper
    intent: Delete a span mapper
    question: Can I remove one mapper from a mapping group?
  - id: UpdateSpanMapper
    intent: Update a span mapper
    question: Can I change the field context of an existing span mapper?
  phrasing_ops: 8
  slug: signoz-spanmapper-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The tracedetail API from SigNoz — 1 operation(s) for tracedetail.
  name: SigNoz Tracedetail API
  phrasing_intents:
  - id: GetWaterfall
    intent: Get the waterfall view of a trace
    question: How do I see the waterfall view of spans for a trace?
  phrasing_ops: 1
  slug: signoz-tracedetail-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The traces API from SigNoz — 1 operation(s) for traces.
  name: SigNoz Traces API
  phrasing_intents:
  - id: HandleExportRawDataPOST
    intent: Export raw trace and log data
    question: How do I export raw trace and log data for a time range?
  phrasing_ops: 1
  slug: signoz-traces-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The users API from SigNoz — 16 operation(s) for users.
  name: SigNoz Users API
  phrasing_intents:
  - id: GetResetPasswordTokenDeprecated
    intent: Get a legacy reset password token
    question: How do I get a reset password token by id with the older v1 endpoint?
  - id: CreateInvite
    intent: Invite another user to the organization
    question: How do I invite a colleague to join my SigNoz organization?
  - id: CreateBulkInvite
    intent: Invite several users at once
    question: Can I invite a whole team of users in one request?
  - id: ResetPassword
    intent: Reset a password with a token
    question: How do I set a new password after receiving a reset token?
  - id: ListUsersDeprecated
    intent: List users (legacy v1)
    question: How do I list all users with the older v1 endpoint?
  - id: DeleteUser
    intent: Delete a user
    question: How do I remove a user from my organization?
  - id: GetUserDeprecated
    intent: Get a user (legacy v1)
    question: How do I look up one user by id with the older v1 endpoint?
  - id: UpdateUserDeprecated
    intent: Update a user (legacy v1)
    question: How do I change a user's email or role with the older v1 endpoint?
  phrasing_ops: 22
  slug: signoz-users-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The zeus API from SigNoz — 2 operation(s) for zeus.
  name: SigNoz Zeus API
  phrasing_intents:
  - id: GetHosts
    intent: Get host info from Zeus
    question: Which hosts are registered in Zeus?
  - id: PutHost
    intent: Register a host in Zeus
    question: How do I register a host with Zeus for a deployment?
  - id: PutProfile
    intent: Save a deployment profile in Zeus
    question: How do I save a deployment's profile in Zeus?
  phrasing_ops: 3
  slug: signoz-zeus-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The Cloud Integration API from SigNoz, for cloud integration.
  name: SigNoz Cloud Integration API
  phrasing_intents:
  - id: AgentCheckInDeprecated
    intent: Check in a deprecated cloud agent (v1)
    question: How do I send a legacy check-in from a cloud agent to SigNoz?
  - id: ListAccounts
    intent: List cloud integration accounts
    question: Which cloud accounts are connected to SigNoz?
  - id: CreateAccount
    intent: Connect a cloud account
    question: How do I connect my AWS or GCP account to SigNoz?
  - id: DisconnectAccount
    intent: Disconnect a cloud account
    question: How do I disconnect a cloud account from SigNoz?
  - id: GetAccount
    intent: Get a cloud integration account
    question: What are the details of one connected cloud account?
  - id: UpdateAccount
    intent: Update a cloud integration account
    question: Can I change the config of an existing cloud account?
  - id: UpdateService
    intent: Update a service in a cloud account
    question: Can I change the config of a service in a connected cloud account?
  - id: AgentCheckIn
    intent: Check in a cloud agent
    question: How does a deployed cloud agent check in?
  phrasing_ops: 11
  slug: signoz-cloud-integration-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The Service Account API from SigNoz, for service account.
  name: SigNoz Service Account API
  phrasing_intents:
  - id: ListServiceAccounts
    intent: List service accounts
    question: Which service accounts exist in my organisation?
  - id: CreateServiceAccount
    intent: Create a service account
    question: How do I create a service account for a bot or CI process?
  - id: DeleteServiceAccount
    intent: Delete a service account
    question: How do I delete a service account I no longer use?
  - id: GetServiceAccount
    intent: Get a service account
    question: What are the details of one service account?
  - id: UpdateServiceAccount
    intent: Rename a service account
    question: Can I rename an existing service account?
  - id: ListServiceAccountKeys
    intent: List a service account's keys
    question: What API keys does a service account have?
  - id: CreateServiceAccountKey
    intent: Create a key for a service account
    question: How do I generate a new API key for a service account?
  - id: RevokeServiceAccountKey
    intent: Revoke a service account key
    question: How do I revoke an API key a service account uses?
  phrasing_ops: 14
  slug: signoz-service-account-api
artifact_total: 205
collections:
- collection_type: postman
  name: SigNoz alerts API
  slug: postman-signoz-alerts-api
- collection_type: postman
  name: SigNoz alerts authdomains API
  slug: postman-signoz-authdomains-api
- collection_type: postman
  name: SigNoz alerts authz API
  slug: postman-signoz-authz-api
- collection_type: postman
  name: SigNoz alerts channels API
  slug: postman-signoz-channels-api
- collection_type: postman
  name: SigNoz alerts cloudintegration API
  slug: postman-signoz-cloudintegration-api
- collection_type: postman
  name: SigNoz alerts dashboard API
  slug: postman-signoz-dashboard-api
- collection_type: postman
  name: SigNoz alerts downtimeschedules API
  slug: postman-signoz-downtimeschedules-api
- collection_type: postman
  name: SigNoz alerts features API
  slug: postman-signoz-features-api
- collection_type: postman
  name: SigNoz alerts fields API
  slug: postman-signoz-fields-api
- collection_type: postman
  name: SigNoz alerts gateway API
  slug: postman-signoz-gateway-api
- collection_type: postman
  name: SigNoz alerts global API
  slug: postman-signoz-global-api
- collection_type: postman
  name: SigNoz alerts health API
  slug: postman-signoz-health-api
- collection_type: postman
  name: SigNoz alerts inframonitoring API
  slug: postman-signoz-inframonitoring-api
- collection_type: postman
  name: SigNoz alerts llmpricingrules API
  slug: postman-signoz-llmpricingrules-api
- collection_type: postman
  name: SigNoz alerts logs API
  slug: postman-signoz-logs-api
- collection_type: postman
  name: SigNoz alerts metrics API
  slug: postman-signoz-metrics-api
- collection_type: postman
  name: SigNoz alerts orgs API
  slug: postman-signoz-orgs-api
- collection_type: postman
  name: SigNoz alerts preferences API
  slug: postman-signoz-preferences-api
- collection_type: postman
  name: SigNoz alerts querier API
  slug: postman-signoz-querier-api
- collection_type: postman
  name: SigNoz alerts role API
  slug: postman-signoz-role-api
- collection_type: postman
  name: SigNoz alerts routepolicies API
  slug: postman-signoz-routepolicies-api
- collection_type: postman
  name: SigNoz alerts rules API
  slug: postman-signoz-rules-api
- collection_type: postman
  name: SigNoz alerts serviceaccount API
  slug: postman-signoz-serviceaccount-api
- collection_type: postman
  name: SigNoz alerts sessions API
  slug: postman-signoz-sessions-api
- collection_type: postman
  name: SigNoz alerts spanmapper API
  slug: postman-signoz-spanmapper-api
- collection_type: postman
  name: SigNoz alerts tracedetail API
  slug: postman-signoz-tracedetail-api
- collection_type: postman
  name: SigNoz alerts traces API
  slug: postman-signoz-traces-api
- collection_type: postman
  name: SigNoz alerts users API
  slug: postman-signoz-users-api
- collection_type: postman
  name: SigNoz alerts zeus API
  slug: postman-signoz-zeus-api
- collection_type: open
  name: SigNoz alerts API
  slug: open-signoz-alerts-api
- collection_type: open
  name: SigNoz alerts authdomains API
  slug: open-signoz-authdomains-api
- collection_type: open
  name: SigNoz alerts authz API
  slug: open-signoz-authz-api
- collection_type: open
  name: SigNoz alerts channels API
  slug: open-signoz-channels-api
- collection_type: open
  name: SigNoz alerts cloudintegration API
  slug: open-signoz-cloudintegration-api
- collection_type: open
  name: SigNoz alerts dashboard API
  slug: open-signoz-dashboard-api
- collection_type: open
  name: SigNoz alerts downtimeschedules API
  slug: open-signoz-downtimeschedules-api
- collection_type: open
  name: SigNoz alerts features API
  slug: open-signoz-features-api
- collection_type: open
  name: SigNoz alerts fields API
  slug: open-signoz-fields-api
- collection_type: open
  name: SigNoz alerts gateway API
  slug: open-signoz-gateway-api
- collection_type: open
  name: SigNoz alerts global API
  slug: open-signoz-global-api
- collection_type: open
  name: SigNoz alerts health API
  slug: open-signoz-health-api
- collection_type: open
  name: SigNoz alerts inframonitoring API
  slug: open-signoz-inframonitoring-api
- collection_type: open
  name: SigNoz alerts llmpricingrules API
  slug: open-signoz-llmpricingrules-api
- collection_type: open
  name: SigNoz alerts logs API
  slug: open-signoz-logs-api
- collection_type: open
  name: SigNoz alerts metrics API
  slug: open-signoz-metrics-api
- collection_type: open
  name: SigNoz alerts orgs API
  slug: open-signoz-orgs-api
- collection_type: open
  name: SigNoz alerts preferences API
  slug: open-signoz-preferences-api
- collection_type: open
  name: SigNoz alerts querier API
  slug: open-signoz-querier-api
- collection_type: open
  name: SigNoz alerts role API
  slug: open-signoz-role-api
- collection_type: open
  name: SigNoz alerts routepolicies API
  slug: open-signoz-routepolicies-api
- collection_type: open
  name: SigNoz alerts rules API
  slug: open-signoz-rules-api
- collection_type: open
  name: SigNoz alerts serviceaccount API
  slug: open-signoz-serviceaccount-api
- collection_type: open
  name: SigNoz alerts sessions API
  slug: open-signoz-sessions-api
- collection_type: open
  name: SigNoz alerts spanmapper API
  slug: open-signoz-spanmapper-api
- collection_type: open
  name: SigNoz alerts tracedetail API
  slug: open-signoz-tracedetail-api
- collection_type: open
  name: SigNoz alerts traces API
  slug: open-signoz-traces-api
- collection_type: open
  name: SigNoz alerts users API
  slug: open-signoz-users-api
- collection_type: open
  name: SigNoz alerts zeus API
  slug: open-signoz-zeus-api
- collection_type: open
  name: SigNoz
  slug: open-signoz
common:
- group: design
  href: https://artifacts.apis.io/signoz/rules/signoz-rules.yml
  title: ''
  type: Spectral
  url: rules/signoz-rules.yml
- group: design
  href: https://artifacts.apis.io/signoz/rules/signoz-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/signoz-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/signoz/json-ld/signoz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signoz-context.jsonld
- group: design
  href: https://artifacts.apis.io/signoz/vocabulary/signoz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signoz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/signoz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/signoz/data-model/signoz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signoz-data-model.yml
- group: design
  href: https://artifacts.apis.io/signoz/errors/signoz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signoz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signoz/conformance/signoz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signoz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signoz/llms/signoz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signoz-llms.txt
- group: other
  href: https://artifacts.apis.io/signoz/hosts/signoz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signoz-hosts.yml
- group: build
  href: https://artifacts.apis.io/signoz/integrations/signoz-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/signoz-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/signoz/vendors/signoz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signoz-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.signoz.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signoz.io/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signoz.io/legal/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://signoz.io/docs/install/
- group: commercial
  href: https://artifacts.apis.io/signoz/plans/signoz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signoz-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/signoz/rate-limits/signoz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signoz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/signoz/finops/signoz-finops.yml
  title: ''
  type: FinOps
  url: finops/signoz-finops.yml
- group: other
  href: https://artifacts.apis.io/signoz/capabilities/signoz-capability-edges.yml
  title: SigNoz Business Capability Map
  type: CapabilityMap
  url: capabilities/signoz-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/SigNoz/signoz/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/SigNoz/signoz/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/SigNoz/signoz/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/SigNoz/signoz/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/SigNoz/signoz/blob/main/CONTRIBUTING.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/signoz/overview
- group: agent
  href: https://artifacts.apis.io/signoz/agentic-access/signoz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signoz-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/signoz/security/signoz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signoz-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/signoz/authentication/signoz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signoz-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/signozio
- group: company
  title: ''
  type: Website
  url: https://signoz.io
- group: docs
  title: ''
  type: Documentation
  url: https://signoz.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://signoz.io/api-reference/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SigNoz
- group: company
  title: ''
  type: Blog
  url: https://signoz.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://signoz.io/pricing/
- group: operate
  title: ''
  type: Support
  url: https://signoz.io/support/
- group: operate
  title: ''
  type: Community
  url: https://signoz.io/slack/
- group: other
  title: ''
  type: Enterprise
  url: https://signoz.io/enterprise/
- group: operate
  title: ''
  type: ChangeLog
  url: https://signoz.io/changelog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.signoz.io/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/SigNoz/signoz-mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/SigNoz/agent-skills
- group: agent
  title: ''
  type: LlmsText
  url: https://signoz.io/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/signoz/signoz
created: '2026-03-25'
description: SigNoz is an open source observability platform with logs, traces, and metrics in a single pane, built natively on OpenTelemetry. It is a full-stack open-source APM and observability tool that serves as an open-source alternative to DataDog, NewRelic, and other proprietary monitoring solutions. SigNoz provides distributed tracing, log management, infrastructure monitoring, and alerting capabilities unified under a single interface.
examples:
- key_count: 3
  name: SigNoz Create Alert Example
  slug: signoz-create-alert-example
- key_count: 3
  name: SigNoz List Ingestion Keys Example
  slug: signoz-list-ingestion-keys-example
- key_count: 3
  name: SigNoz Query Traces Example
  slug: signoz-query-traces-example
finops:
- has_sources: true
  method: derived
  name: SigNoz Finops
  primary_unit: account
  service_category: ''
  slug: signoz-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/signoz.png
json_schemas:
- name: SigNoz Alert
  property_count: 15
  slug: signoz-alert
- name: AlertmanagertypesChannel
  property_count: 7
  slug: signoz-alertmanagertypes-channel
- name: AlertmanagertypesDeprecatedGettableAlert
  property_count: 8
  slug: signoz-alertmanagertypes-deprecated-gettable-alert
- name: AlertmanagertypesGettableRoutePolicy
  property_count: 11
  slug: signoz-alertmanagertypes-gettable-route-policy
- name: AlertmanagertypesPostableRoutePolicy
  property_count: 6
  slug: signoz-alertmanagertypes-postable-route-policy
- name: AuthtypesGettableAuthDomain
  property_count: 12
  slug: signoz-authtypes-gettable-auth-domain
- name: AuthtypesGettableObjects
  property_count: 2
  slug: signoz-authtypes-gettable-objects
- name: AuthtypesGettableResources
  property_count: 2
  slug: signoz-authtypes-gettable-resources
- name: AuthtypesGettableToken
  property_count: 4
  slug: signoz-authtypes-gettable-token
- name: AuthtypesGettableTransaction
  property_count: 3
  slug: signoz-authtypes-gettable-transaction
- name: AuthtypesPatchableObjects
  property_count: 2
  slug: signoz-authtypes-patchable-objects
- name: AuthtypesPatchableRole
  property_count: 1
  slug: signoz-authtypes-patchable-role
- name: AuthtypesPostableAuthDomain
  property_count: 2
  slug: signoz-authtypes-postable-auth-domain
- name: AuthtypesPostableRole
  property_count: 2
  slug: signoz-authtypes-postable-role
- name: AuthtypesRole
  property_count: 7
  slug: signoz-authtypes-role
- name: AuthtypesSessionContext
  property_count: 2
  slug: signoz-authtypes-session-context
- name: AuthtypesTransaction
  property_count: 2
  slug: signoz-authtypes-transaction
- name: AuthtypesUpdateableAuthDomain
  property_count: 1
  slug: signoz-authtypes-updateable-auth-domain
- name: AuthtypesUserWithRoles
  property_count: 9
  slug: signoz-authtypes-user-with-roles
- name: CloudintegrationtypesAccount
  property_count: 9
  slug: signoz-cloudintegrationtypes-account
- name: CloudintegrationtypesCredentials
  property_count: 4
  slug: signoz-cloudintegrationtypes-credentials
- name: CloudintegrationtypesGettableAgentCheckIn
  property_count: 8
  slug: signoz-cloudintegrationtypes-gettable-agent-check-in
- name: CloudintegrationtypesPostableAccount
  property_count: 2
  slug: signoz-cloudintegrationtypes-postable-account
- name: CloudintegrationtypesPostableAgentCheckIn
  property_count: 5
  slug: signoz-cloudintegrationtypes-postable-agent-check-in
- name: CloudintegrationtypesService
  property_count: 9
  slug: signoz-cloudintegrationtypes-service
- name: ConfigReceiver
  property_count: 19
  slug: signoz-config-receiver
- name: SigNoz Dashboard
  property_count: 9
  slug: signoz-dashboard
- name: DashboardtypesGettablePublicDasbhboard
  property_count: 3
  slug: signoz-dashboardtypes-gettable-public-dasbhboard
- name: DashboardtypesGettablePublicDashboardData
  property_count: 2
  slug: signoz-dashboardtypes-gettable-public-dashboard-data
- name: DashboardtypesPostablePublicDashboard
  property_count: 2
  slug: signoz-dashboardtypes-postable-public-dashboard
- name: DashboardtypesUpdatablePublicDashboard
  property_count: 2
  slug: signoz-dashboardtypes-updatable-public-dashboard
- name: FactoryResponse
  property_count: 2
  slug: signoz-factory-response
- name: FeaturetypesGettableFeature
  property_count: 7
  slug: signoz-featuretypes-gettable-feature
- name: GatewaytypesGettableCreatedIngestionKeyLimit
  property_count: 1
  slug: signoz-gatewaytypes-gettable-created-ingestion-key-limit
- name: GatewaytypesGettableCreatedIngestionKey
  property_count: 2
  slug: signoz-gatewaytypes-gettable-created-ingestion-key
- name: GatewaytypesGettableIngestionKeys
  property_count: 2
  slug: signoz-gatewaytypes-gettable-ingestion-keys
- name: GatewaytypesPostableIngestionKeyLimit
  property_count: 3
  slug: signoz-gatewaytypes-postable-ingestion-key-limit
- name: GatewaytypesPostableIngestionKey
  property_count: 3
  slug: signoz-gatewaytypes-postable-ingestion-key
- name: GatewaytypesUpdatableIngestionKeyLimit
  property_count: 2
  slug: signoz-gatewaytypes-updatable-ingestion-key-limit
- name: GlobaltypesConfig
  property_count: 4
  slug: signoz-globaltypes-config
- name: InframonitoringtypesHosts
  property_count: 6
  slug: signoz-inframonitoringtypes-hosts
- name: InframonitoringtypesPods
  property_count: 6
  slug: signoz-inframonitoringtypes-pods
- name: InframonitoringtypesPostableHosts
  property_count: 7
  slug: signoz-inframonitoringtypes-postable-hosts
- name: InframonitoringtypesPostablePods
  property_count: 7
  slug: signoz-inframonitoringtypes-postable-pods
- name: SigNoz Ingestion Key
  property_count: 7
  slug: signoz-ingestion-key
- name: LlmpricingruletypesGettablePricingRules
  property_count: 4
  slug: signoz-llmpricingruletypes-gettable-pricing-rules
- name: LlmpricingruletypesLLMPricingRule
  property_count: 15
  slug: signoz-llmpricingruletypes-llmpricing-rule
- name: LlmpricingruletypesUpdatableLLMPricingRules
  property_count: 1
  slug: signoz-llmpricingruletypes-updatable-llmpricing-rules
- name: MetricsexplorertypesMetricHighlightsResponse
  property_count: 4
  slug: signoz-metricsexplorertypes-metric-highlights-response
- name: MetricsexplorertypesMetricMetadata
  property_count: 5
  slug: signoz-metricsexplorertypes-metric-metadata
- name: MetricsexplorertypesStatsRequest
  property_count: 6
  slug: signoz-metricsexplorertypes-stats-request
- name: MetricsexplorertypesTreemapRequest
  property_count: 5
  slug: signoz-metricsexplorertypes-treemap-request
- name: MetricsexplorertypesTreemapResponse
  property_count: 2
  slug: signoz-metricsexplorertypes-treemap-response
- name: MetricsexplorertypesUpdateMetricMetadataRequest
  property_count: 6
  slug: signoz-metricsexplorertypes-update-metric-metadata-request
- name: PreferencetypesPreference
  property_count: 7
  slug: signoz-preferencetypes-preference
- name: PreferencetypesUpdatablePreference
  property_count: 1
  slug: signoz-preferencetypes-updatable-preference
- name: PromotetypesPromotePath
  property_count: 3
  slug: signoz-promotetypes-promote-path
- name: Querybuildertypesv5QueryRangeRequest
  property_count: 8
  slug: signoz-querybuildertypesv5-query-range-request
- name: Querybuildertypesv5QueryRangeResponse
  property_count: 4
  slug: signoz-querybuildertypesv5-query-range-response
- name: RulestatehistorytypesGettableRuleStateHistoryContributor
  property_count: 5
  slug: signoz-rulestatehistorytypes-gettable-rule-state-history-contributor
- name: RulestatehistorytypesGettableRuleStateHistoryStats
  property_count: 8
  slug: signoz-rulestatehistorytypes-gettable-rule-state-history-stats
- name: RulestatehistorytypesGettableRuleStateTimeline
  property_count: 3
  slug: signoz-rulestatehistorytypes-gettable-rule-state-timeline
- name: RuletypesPlannedMaintenance
  property_count: 11
  slug: signoz-ruletypes-planned-maintenance
- name: RuletypesPostablePlannedMaintenance
  property_count: 4
  slug: signoz-ruletypes-postable-planned-maintenance
- name: RuletypesPostableRule
  property_count: 16
  slug: signoz-ruletypes-postable-rule
- name: RuletypesRule
  property_count: 22
  slug: signoz-ruletypes-rule
- name: ServiceaccounttypesGettableFactorAPIKey
  property_count: 7
  slug: signoz-serviceaccounttypes-gettable-factor-apikey
- name: ServiceaccounttypesPostableFactorAPIKey
  property_count: 2
  slug: signoz-serviceaccounttypes-postable-factor-apikey
- name: ServiceaccounttypesServiceAccount
  property_count: 7
  slug: signoz-serviceaccounttypes-service-account
- name: ServiceaccounttypesServiceAccountWithRoles
  property_count: 8
  slug: signoz-serviceaccounttypes-service-account-with-roles
- name: ServiceaccounttypesUpdatableFactorAPIKey
  property_count: 2
  slug: signoz-serviceaccounttypes-updatable-factor-apikey
- name: SpantypesPostableSpanMapperGroup
  property_count: 4
  slug: signoz-spantypes-postable-span-mapper-group
- name: SpantypesPostableSpanMapper
  property_count: 4
  slug: signoz-spantypes-postable-span-mapper
- name: SpantypesSpanMapperGroup
  property_count: 10
  slug: signoz-spantypes-span-mapper-group
- name: SpantypesSpanMapper
  property_count: 10
  slug: signoz-spantypes-span-mapper
- name: SpantypesUpdatableSpanMapperGroup
  property_count: 3
  slug: signoz-spantypes-updatable-span-mapper-group
- name: SpantypesUpdatableSpanMapper
  property_count: 3
  slug: signoz-spantypes-updatable-span-mapper
- name: TelemetrytypesGettableFieldKeys
  property_count: 2
  slug: signoz-telemetrytypes-gettable-field-keys
- name: TelemetrytypesGettableFieldValues
  property_count: 2
  slug: signoz-telemetrytypes-gettable-field-values
- name: TracedetailtypesGettableWaterfallTrace
  property_count: 12
  slug: signoz-tracedetailtypes-gettable-waterfall-trace
- name: TracedetailtypesPostableWaterfall
  property_count: 4
  slug: signoz-tracedetailtypes-postable-waterfall
- name: TypesDeprecatedUser
  property_count: 9
  slug: signoz-types-deprecated-user
- name: TypesIdentifiable
  property_count: 1
  slug: signoz-types-identifiable
- name: TypesInvite
  property_count: 9
  slug: signoz-types-invite
- name: TypesOrganization
  property_count: 7
  slug: signoz-types-organization
- name: TypesResetPasswordToken
  property_count: 4
  slug: signoz-types-reset-password-token
- name: TypesUser
  property_count: 8
  slug: signoz-types-user
- name: ZeustypesGettableHost
  property_count: 4
  slug: signoz-zeustypes-gettable-host
- name: ZeustypesPostableHost
  property_count: 1
  slug: signoz-zeustypes-postable-host
- name: ZeustypesPostableProfile
  property_count: 9
  slug: signoz-zeustypes-postable-profile
json_structures:
- name: SigNoz Alert Structure
  property_count: 0
  slug: signoz-alert-structure
- name: SigNoz Dashboard Structure
  property_count: 0
  slug: signoz-dashboard-structure
jsonld:
- class_count: 35
  name: Signoz Context
  property_count: 3
  slug: signoz-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: SigNoz
nav: Providers
network: true
overview: 'SigNoz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Alerts API, Authdomains API, Authz API, and 26 more. Tagged areas include APM, Alerting, Cloud Monitoring, Dashboards, and Distributed Tracing.


  The SigNoz catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SigNoz''s developer surface includes getting-started guide, authentication, documentation, API reference, engineering blog, pricing, support, and 38 more developer resources.'
plans:
- name: SigNoz Plans Pricing
  plan_count: 4
  slug: signoz-plans-pricing
- name: SigNoz Price Estimates
  plan_count: 0
  slug: signoz-price-estimates
random_paper: 26
rate_limits:
- limit_count: 5
  name: SigNoz Rate Limits
  slug: signoz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SigNoz — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: signoz-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: SigNoz API Rules
  rule_count: 8
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 6
  slug: signoz-rules
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.06
  coverage:
    artifact_dirs: 41
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 72.5
    developer_ergonomics: 49.4
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 62.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/signoz/signoz-2026-06-20T193914.png
security:
- kind: authentication
  name: SigNoz Authentication
  slug: signoz-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: SigNoz Domain Security
  slug: signoz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 11
skills:
- name: signoz-creating-alerts
  slug: signoz-creating-alerts
- name: signoz-creating-dashboards
  slug: signoz-creating-dashboards
- name: signoz-explaining-alerts
  slug: signoz-explaining-alerts
- name: signoz-explaining-dashboards
  slug: signoz-explaining-dashboards
- name: signoz-generating-queries
  slug: signoz-generating-queries
- name: signoz-investigating-alerts
  slug: signoz-investigating-alerts
- name: signoz-managing-views
  slug: signoz-managing-views
- name: signoz-mcp-setup
  slug: signoz-mcp-setup
- name: signoz-modifying-dashboards
  slug: signoz-modifying-dashboards
- name: signoz-searching-docs
  slug: signoz-searching-docs
- name: signoz-writing-clickhouse-queries
  slug: signoz-writing-clickhouse-queries
slug: signoz
tags:
- APM
- Alerting
- Cloud Monitoring
- Dashboards
- Distributed Tracing
- Infrastructure Monitoring
- Logs
- Metrics
- Observability
- OpenTelemetry
- Open Source
- Monitoring
website: https://signoz.io
---
