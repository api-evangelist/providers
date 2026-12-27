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
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 80
  human_in_the_loop: 3
  name: Dash0 Agentic Access
  operation_count: 126
  slug: dash0-agentic-access
  summary_line: 126 operations · 80 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Edge Collectors API from Dash0 — 1 operation(s) for edge collectors.
  name: Dash0 Edge Collectors API
  phrasing_intents:
  - id: getApiEdgeSettings
    intent: Get edge settings for the organization
    question: What dataset settings, signal-to-metrics rules and telemetry transformation rules does my organization use?
  phrasing_ops: 1
  slug: dash0-edge-collectors-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Manage Agent0 Automations API from Dash0 — 2 operation(s) for manage agent0 automations.
  name: Dash0 Manage Agent0 Automations API
  phrasing_intents:
  - id: getApiAgenticWorkflows
    intent: List automations
    question: Which automations are configured for my organization?
  - id: postApiAgenticWorkflows
    intent: Create an automation
    question: How do I create a new automation for my organization?
  - id: deleteApiAgenticWorkflowsByOriginOrId
    intent: Delete an automation by origin or ID
    question: How do I delete an automation?
  - id: getApiAgenticWorkflowsByOriginOrId
    intent: Get an automation by origin or ID
    question: How do I look up an automation by its origin label?
  - id: putApiAgenticWorkflowsByOriginOrId
    intent: Update or create an automation by origin or ID
    question: How do I update an automation, or create it if it doesn't exist?
  phrasing_ops: 5
  slug: dash0-manage-agent0-automations-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Manage Alerting API from Dash0 — 5 operation(s) for manage alerting.
  name: Dash0 Manage Alerting API
  phrasing_intents:
  - id: getApiAlertingCheckRules
    intent: List check rules in a dataset
    question: Which check rules exist in my dataset?
  - id: postApiAlertingCheckRules
    intent: Create a check rule
    question: How do I create a new alerting check rule?
  - id: postApiAlertingCheckRulesBulk
    intent: Bulk create check rules
    question: Can I create up to 1000 check rules in one request?
  - id: deleteApiAlertingCheckRulesByOriginOrId
    intent: Delete a check rule by origin or id
    question: How do I delete a check rule I no longer need?
  - id: getApiAlertingCheckRulesByOriginOrId
    intent: Get a check rule by origin or id
    question: How do I look up one check rule by its origin or id?
  - id: putApiAlertingCheckRulesByOriginOrId
    intent: Update or insert a check rule by origin or id
    question: Can I update an existing check rule or insert a new one by origin or id?
  - id: postApiImportCheckRule
    intent: Import a check rule
    question: Can I import an existing check rule into my organization?
  - id: postApiImportCheckRules
    intent: Bulk import check rules
    question: Can I import many check rules in one batch?
  phrasing_ops: 8
  slug: dash0-manage-alerting-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Manage Dashboards API from Dash0 — 3 operation(s) for manage dashboards.
  name: Dash0 Manage Dashboards API
  phrasing_intents:
  - id: getApiDashboards
    intent: List dashboards
    question: Which dashboards exist in my organization?
  - id: postApiDashboards
    intent: Create a dashboard
    question: How do I create a new dashboard?
  - id: deleteApiDashboardsByOriginOrId
    intent: Delete a dashboard by origin or id
    question: How do I delete a dashboard?
  - id: getApiDashboardsByOriginOrId
    intent: Get a dashboard by origin or id
    question: How do I fetch a dashboard when I only have its origin?
  - id: putApiDashboardsByOriginOrId
    intent: Update or insert a dashboard by origin or id
    question: How do I update a dashboard I already created?
  - id: postApiImportDashboard
    intent: Import a dashboard
    question: How do I import an existing dashboard into my organization?
  phrasing_ops: 6
  slug: dash0-manage-dashboards-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Manage Notification Channels API from Dash0 — 2 operation(s) for manage notification channels.
  name: Dash0 Manage Notification Channels API
  phrasing_intents:
  - id: getApiNotificationChannels
    intent: List notification channels
    question: Which notification channels are configured for my organization?
  - id: postApiNotificationChannels
    intent: Create a notification channel
    question: How do I add a new notification channel to my organization?
  - id: deleteApiNotificationChannelsByOriginOrId
    intent: Delete a notification channel
    question: How do I remove a notification channel I no longer use?
  - id: getApiNotificationChannelsByOriginOrId
    intent: Get a notification channel
    question: How do I look up one notification channel by origin or UUID?
  - id: putApiNotificationChannelsByOriginOrId
    intent: Update a notification channel
    question: How do I change the spec of an existing notification channel?
  phrasing_ops: 5
  slug: dash0-manage-notification-channels-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Manage Recording Rules API from Dash0 — 2 operation(s) for manage recording rules.
  name: Dash0 Manage Recording Rules API
  phrasing_intents:
  - id: getApiRecordingRules
    intent: List recording rules
    question: Which recording rules are defined for my dataset?
  - id: postApiRecordingRules
    intent: Create a recording rule
    question: How do I define a new recording rule for Prometheus metrics?
  - id: deleteApiRecordingRulesByOriginOrId
    intent: Delete a recording rule
    question: How do I remove a recording rule?
  - id: getApiRecordingRulesByOriginOrId
    intent: Get a recording rule
    question: What does a specific recording rule contain?
  - id: putApiRecordingRulesByOriginOrId
    intent: Update a recording rule
    question: How do I change an existing recording rule?
  phrasing_ops: 5
  slug: dash0-manage-recording-rules-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Manage Sampling Rules API from Dash0 — 2 operation(s) for manage sampling rules.
  name: Dash0 Manage Sampling Rules API
  phrasing_intents:
  - id: getApiSamplingRules
    intent: List sampling rules
    question: Which sampling rules are configured for my organization?
  - id: postApiSamplingRules
    intent: Create a sampling rule
    question: How do I add a new sampling rule to my organization?
  - id: deleteApiSamplingRulesByOriginOrId
    intent: Delete a sampling rule
    question: How do I remove a sampling rule by its origin label?
  - id: getApiSamplingRulesByOriginOrId
    intent: Get a sampling rule
    question: How do I look up one sampling rule by its origin label?
  - id: putApiSamplingRulesByOriginOrId
    intent: Update or create a sampling rule by origin
    question: How do I create a sampling rule when I don't know its origin yet?
  phrasing_ops: 5
  slug: dash0-manage-sampling-rules-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Manage Spam Filters API from Dash0 — 2 operation(s) for manage spam filters.
  name: Dash0 Manage Spam Filters API
  phrasing_intents:
  - id: getApiSpamFilters
    intent: List spam filters
    question: Which spam filters are configured for my organization?
  - id: postApiSpamFilters
    intent: Create a spam filter
    question: How do I block messages from a particular sender?
  - id: deleteApiSpamFiltersByOriginOrId
    intent: Delete a spam filter
    question: How do I remove a spam filter?
  - id: getApiSpamFiltersByOriginOrId
    intent: Get a spam filter
    question: What are the criteria of a specific spam filter?
  - id: putApiSpamFiltersByOriginOrId
    intent: Update or create a spam filter
    question: How do I update a spam filter's criteria?
  phrasing_ops: 5
  slug: dash0-manage-spam-filters-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Manage Synthetic Checks API from Dash0 — 5 operation(s) for manage synthetic checks.
  name: Dash0 Manage Synthetic Checks API
  phrasing_intents:
  - id: postApiImportSyntheticCheck
    intent: Import a synthetic check from elsewhere
    question: How do I bring an existing synthetic check into my organization?
  - id: getApiSyntheticChecks
    intent: List synthetic checks
    question: Which synthetic checks does my organization have?
  - id: postApiSyntheticChecks
    intent: Create a synthetic check
    question: How do I create a new synthetic check?
  - id: getApiSyntheticChecksLocations
    intent: List synthetic check locations
    question: Which public and private locations can synthetic checks run from?
  - id: postApiSyntheticChecksTest
    intent: Run a test of a synthetic check
    question: How do I trigger a test run of a synthetic check?
  - id: deleteApiSyntheticChecksByOriginOrId
    intent: Delete a synthetic check by origin or id
    question: How do I delete a synthetic check?
  - id: getApiSyntheticChecksByOriginOrId
    intent: Get a synthetic check by origin or id
    question: How do I look up one synthetic check by its origin or id?
  - id: putApiSyntheticChecksByOriginOrId
    intent: Update or insert a synthetic check by origin or id
    question: How do I update a synthetic check that was created elsewhere?
  phrasing_ops: 8
  slug: dash0-manage-synthetic-checks-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Manage Teams and Members API from Dash0 — 7 operation(s) for manage teams and members.
  name: Dash0 Manage Teams and Members API
  phrasing_intents:
  - id: getApiMembers
    intent: List organization members
    question: Who are the members of my organization?
  - id: postApiMembers
    intent: Invite a member to the organization
    question: How do I invite a new person to join our organization?
  - id: getApiMembersInvitations
    intent: List pending member invitations
    question: Which invitations to our organization are still waiting to be accepted?
  - id: deleteApiMembersInvitationsByInvitationID
    intent: Revoke a pending member invitation
    question: How do I cancel an invitation that hasn't been accepted?
  - id: deleteApiMembersByMemberID
    intent: Remove a member from the organization
    question: How do I remove someone from our organization?
  - id: putApiMembersByMemberIDRole
    intent: Change a member's role
    question: How do I make someone an admin instead of a basic member?
  - id: getApiTeams
    intent: List organization teams
    question: What teams exist in our organization?
  - id: postApiTeams
    intent: Create a team
    question: How do I create a new team in the organization?
  phrasing_ops: 14
  slug: dash0-manage-teams-and-members-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Manage Views API from Dash0 — 3 operation(s) for manage views.
  name: Dash0 Manage Views API
  phrasing_intents:
  - id: postApiImportView
    intent: Import an existing view into the organization
    question: How do I bring an existing view into my organization in one go?
  - id: getApiViews
    intent: List views in a dataset
    question: Which views exist in my organization?
  - id: postApiViews
    intent: Create a view
    question: How do I create a new view?
  - id: deleteApiViewsByOriginOrId
    intent: Delete a view by origin or id
    question: How do I delete a view when I only have its origin or id?
  - id: getApiViewsByOriginOrId
    intent: Get a view by origin or id
    question: How do I fetch a view when I only know its origin or id?
  - id: putApiViewsByOriginOrId
    intent: Update or insert a view by origin or id
    question: How do I update a view when I know its origin or id?
  phrasing_ops: 6
  slug: dash0-manage-views-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  conformant_ops: 2
  description: The OAuth 2.0 API from Dash0 — 6 operation(s) for oauth 2.0.
  name: Dash0 OAuth 2.0 API
  phrasing_intents:
  - id: getWellKnownOauthAuthorizationServer
    intent: Get the OAuth authorization server metadata
    question: Where can a client discover the authorization server's endpoints and capabilities?
  - id: getWellKnownOauthProtectedResource
    intent: Get the OAuth protected resource metadata
    question: Which authorization server issues tokens accepted by this resource server?
  - id: getOauthAuthorize
    intent: Start an OAuth authorization code flow
    question: How do I start an OAuth authorization code flow with PKCE?
  - id: postOauthRegister
    intent: Register a new OAuth client
    question: How do I register a new OAuth client dynamically?
  - id: postOauthRevoke
    intent: Revoke an OAuth access or refresh token
    question: How do I revoke an access token that was leaked?
  - id: postOauthToken
    intent: Exchange an authorization code for tokens
    question: How do I exchange an authorization code for access and refresh tokens?
  phrasing_ops: 6
  slug: dash0-oauth-2-0-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Prometheus API API from Dash0 — 9 operation(s) for prometheus api.
  name: Dash0 Prometheus API
  phrasing_intents:
  - id: getApiPrometheusApiV1FormatQuery
    intent: Format a PromQL query
    question: How do I pretty-print a PromQL expression?
  - id: postApiPrometheusApiV1FormatQuery
    intent: Format a PromQL query (POST)
    question: Can I send a PromQL expression in a POST body to get it formatted?
  - id: getApiPrometheusApiV1LabelByLabelNameValues
    intent: List values for a label
    question: What values does a given label have in my data?
  - id: postApiPrometheusApiV1LabelByLabelNameValues
    intent: List values for a label (POST)
    question: Can I fetch label values by POSTing the time range and matchers?
  - id: getApiPrometheusApiV1Labels
    intent: List label names
    question: Which labels exist in my Prometheus data?
  - id: postApiPrometheusApiV1Labels
    intent: List label names (POST)
    question: Can I fetch the list of label names by POSTing a time range?
  - id: getApiPrometheusApiV1Metadata
    intent: Get scraped metric metadata
    question: What metrics are currently scraped from my targets?
  - id: postApiPrometheusApiV1Metadata
    intent: Get scraped metric metadata (POST)
    question: Can I fetch metric metadata by POSTing the time range?
  phrasing_ops: 16
  slug: dash0-prometheus-api-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Query SQL API from Dash0 — 1 operation(s) for query sql.
  name: Dash0 Query SQL API
  phrasing_intents:
  - id: postApiSql
    intent: Run a SQL query and return results
    question: How do I run a SQL query against a dataset and get the results back as JSON?
  phrasing_ops: 1
  slug: dash0-query-sql-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Query Telemetry API from Dash0 — 4 operation(s) for query telemetry.
  name: Dash0 Query Telemetry API
  phrasing_intents:
  - id: postApiLogs
    intent: Query OTLP log records
    question: How do I pull OTLP log records for a time range?
  - id: postApiLogsDownload
    intent: Download OTLP logs as a file
    question: How do I download log records as a CSV or NDJSON file?
  - id: postApiSpans
    intent: Query OTLP spans
    question: How do I pull OTLP spans for a time range?
  - id: postApiSpansDownload
    intent: Download OTLP spans as a file
    question: How do I download spans as a CSV or NDJSON file?
  - id: postApiTraceDetails
    intent: Get all spans and logs for a trace
    question: How do I see every span and log record in one trace?
  - id: postApiTraceIds
    intent: Find trace IDs matching a filter
    question: How do I get only the trace IDs that match a filter, without the spans?
  - id: postApiWebEventsDownload
    intent: Download web events as a file
    question: How do I download web events as a CSV or NDJSON file?
  phrasing_ops: 7
  slug: dash0-query-telemetry-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Manage Auth Tokens API from Dash0 — 2 operation(s) for manage auth tokens.
  name: Dash0 Manage Auth Tokens API
  phrasing_intents:
  - id: getApiAuthTokens
    intent: List all auth tokens
    question: Which API tokens exist in my organization?
  - id: postApiAuthTokens
    intent: Create an auth token for an origin
    question: How do I generate an API token for a new origin?
  - id: deleteApiAuthTokensByOriginOrId
    intent: Delete an auth token
    question: How do I delete an API token?
  - id: getApiAuthTokensByOriginOrId
    intent: Get an auth token
    question: What are the details of a specific auth token?
  - id: putApiAuthTokensByOriginOrId
    intent: Create or update an auth token
    question: Can I upsert an auth token by its origin name?
  phrasing_ops: 5
  slug: dash0-manage-auth-tokens-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Manage Datasets API from Dash0 — 2 operation(s) for manage datasets.
  name: Dash0 Manage Datasets API
  phrasing_intents:
  - id: getApiDatasets
    intent: List all datasets in the organization
    question: Which datasets exist in my organization?
  - id: postApiDatasets
    intent: Create a dataset
    question: How do I create a new dataset with a slug and spec?
  - id: deleteApiDatasetsByOriginOrId
    intent: Delete a dataset
    question: How do I delete a dataset?
  - id: getApiDatasetsByOriginOrId
    intent: Retrieve a dataset by origin or slug
    question: How do I fetch one dataset by its origin or slug?
  - id: putApiDatasetsByOriginOrId
    intent: Update a dataset
    question: How do I update an existing dataset's spec?
  phrasing_ops: 5
  slug: dash0-manage-datasets-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Manage Signal To Metrics API from Dash0 — 4 operation(s) for manage signal to metrics.
  name: Dash0 Manage Signal To Metrics API
  phrasing_intents:
  - id: putApiImportSignalToMetrics
    intent: Bulk upsert signal-to-metrics configs
    question: How do I deploy many signal-to-metrics rules in one request?
  - id: getApiSignalToMetrics
    intent: List signal-to-metrics configs
    question: Which signal-to-metrics rules exist in my organization?
  - id: postApiSignalToMetrics
    intent: Create a signal-to-metrics config
    question: How do I create a new signal-to-metrics rule for my organization?
  - id: postApiSignalToMetricsTest
    intent: Test a signal-to-metrics config
    question: How do I test a signal-to-metrics rule against real signals?
  - id: deleteApiSignalToMetricsByOriginOrId
    intent: Delete a signal-to-metrics config
    question: How do I delete a signal-to-metrics rule?
  - id: getApiSignalToMetricsByOriginOrId
    intent: Get a signal-to-metrics config
    question: How do I look up one signal-to-metrics rule by origin or ID?
  - id: putApiSignalToMetricsByOriginOrId
    intent: Update or create a signal-to-metrics config
    question: How do I update an existing signal-to-metrics rule or create it if missing?
  phrasing_ops: 7
  slug: dash0-manage-signal-to-metrics-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Manage SLOs API from Dash0 — 3 operation(s) for manage slos.
  name: Dash0 Manage SLOs API
  phrasing_intents:
  - id: getApiSlos
    intent: List SLOs
    question: Which service-level objectives are defined in my organization?
  - id: postApiSlos
    intent: Create an SLO
    question: How do I define a new service-level objective?
  - id: deleteApiSlosByOriginOrId
    intent: Delete an SLO
    question: Can I delete an SLO I no longer track?
  - id: getApiSlosByOriginOrId
    intent: Get an SLO
    question: What does a particular SLO define?
  - id: putApiSlosByOriginOrId
    intent: Update an SLO
    question: How do I change an existing SLO's definition?
  - id: postApiSlosByOriginOrIdReset
    intent: Reset an SLO's error budget window
    question: Can I start an SLO's error budget from zero again?
  phrasing_ops: 6
  slug: dash0-manage-slos-api
- baseURL: https://api.eu-west-1.aws.dash0.com
  baseurl_source: declared
  description: The Manage Time Series Aggregations API from Dash0 — 2 operation(s) for manage time series aggregations.
  name: Dash0 Manage Time Series Aggregations API
  phrasing_intents:
  - id: getApiTimeSeriesAggregations
    intent: List time series aggregations
    question: Which time series aggregations are configured for my organization?
  - id: postApiTimeSeriesAggregations
    intent: Create a time series aggregation
    question: How do I create a new aggregation rule for my time series data?
  - id: deleteApiTimeSeriesAggregationsByOriginOrId
    intent: Delete a time series aggregation
    question: How do I remove a time series aggregation rule?
  - id: getApiTimeSeriesAggregationsByOriginOrId
    intent: Get a time series aggregation
    question: What does a specific time series aggregation rule look like?
  - id: putApiTimeSeriesAggregationsByOriginOrId
    intent: Update or create a time series aggregation
    question: Can I create an aggregation if it doesn't exist yet?
  phrasing_ops: 5
  slug: dash0-manage-time-series-aggregations-api
artifact_total: 53
asyncapis:
- description: ''
  name: Dash0 Webhooks
  slug: dash0-webhooks
collections:
- collection_type: open
  name: Dash0 Edge Collectors API
  slug: open-dash0-edge-collectors-api
- collection_type: open
  name: Dash0 Edge Collectors Manage Agent0 Automations API
  slug: open-dash0-manage-agent0-automations-api
- collection_type: open
  name: Dash0 Edge Collectors Manage Alerting API
  slug: open-dash0-manage-alerting-api
- collection_type: open
  name: Dash0 Edge Collectors Manage Dashboards API
  slug: open-dash0-manage-dashboards-api
- collection_type: open
  name: Dash0 Edge Collectors Manage Notification Channels API
  slug: open-dash0-manage-notification-channels-api
- collection_type: open
  name: Dash0 Edge Collectors Manage Recording Rules API
  slug: open-dash0-manage-recording-rules-api
- collection_type: open
  name: Dash0 Edge Collectors Manage Sampling Rules API
  slug: open-dash0-manage-sampling-rules-api
- collection_type: open
  name: Dash0 Edge Collectors Manage Signal To Metrics (BETA) API
  slug: open-dash0-manage-signal-to-metrics-beta-api
- collection_type: open
  name: Dash0 Edge Collectors Manage SLOs (Private BETA) API
  slug: open-dash0-manage-slos-private-beta-api
- collection_type: open
  name: Dash0 Edge Collectors Manage Spam Filters API
  slug: open-dash0-manage-spam-filters-api
- collection_type: open
  name: Dash0 Edge Collectors Manage Synthetic Checks API
  slug: open-dash0-manage-synthetic-checks-api
- collection_type: open
  name: Dash0 Edge Collectors Manage Teams and Members API
  slug: open-dash0-manage-teams-and-members-api
- collection_type: open
  name: Dash0 Edge Collectors Manage Time Series Aggregations (Private BETA) API
  slug: open-dash0-manage-time-series-aggregations-private-beta-api
- collection_type: open
  name: Dash0 Edge Collectors Manage Views API
  slug: open-dash0-manage-views-api
- collection_type: open
  name: Dash0 Edge Collectors OAuth 2.0 API
  slug: open-dash0-oauth-2-0-api
- collection_type: open
  name: Dash0 Edge Collectors Prometheus API API
  slug: open-dash0-prometheus-api-api
- collection_type: open
  name: Dash0 Edge Collectors Query SQL API
  slug: open-dash0-query-sql-api
- collection_type: open
  name: Dash0 Edge Collectors Query Telemetry API
  slug: open-dash0-query-telemetry-api
common:
- group: commercial
  href: https://artifacts.apis.io/dash0/plans/dash0-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dash0-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dash0/overview
- group: other
  href: https://artifacts.apis.io/dash0/capabilities/dash0-capability-edges.yml
  title: Dash0 Business Capability Map
  type: CapabilityMap
  url: capabilities/dash0-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/dash0/overlays/dash0-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dash0-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dash0/a2a/dash0-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/dash0-a2a.yml
- group: operate
  title: ''
  type: Contact
  url: mailto:hi@dash0.com
- group: company
  title: ''
  type: Website
  url: https://www.dash0.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.dash0.com/docs/dash0
- group: docs
  title: ''
  type: Documentation
  url: https://www.dash0.com/docs/dash0
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.dash0.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dash0.com/docs/dash0/get-started
- group: operate
  title: ''
  type: Support
  url: https://www.dash0.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.dash0.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dash0hq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dash0.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.dash0.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.dash0.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dash0.com/policies/terms-product
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dash0.com/policies/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://dash0status.com/
- group: auth
  title: ''
  type: Security
  url: https://www.dash0.com/policies/vulnerability-disclosure.pdf
- group: auth
  title: ''
  type: Compliance
  url: https://trust.dash0.com
- group: agent
  href: https://artifacts.apis.io/dash0/llms/dash0-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dash0-llms.txt
- group: build
  href: https://artifacts.apis.io/dash0/packages/dash0-packages.yml
  title: ''
  type: Packages
  url: packages/dash0-packages.yml
- group: build
  href: https://artifacts.apis.io/dash0/packages/dash0-packages.yml
  title: ''
  type: SDKs
  url: packages/dash0-packages.yml
- group: build
  href: https://artifacts.apis.io/dash0/cli/dash0-cli.yml
  title: ''
  type: CLI
  url: cli/dash0-cli.yml
- group: agent
  href: https://artifacts.apis.io/dash0/mcp/dash0-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dash0-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dash0/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/dash0/well-known/dash0-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dash0-well-known.yml
- group: auth
  href: https://artifacts.apis.io/dash0/well-known/dash0-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dash0-security.txt
- group: auth
  href: https://artifacts.apis.io/dash0/authentication/dash0-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dash0-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dash0/scopes/dash0-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dash0-scopes.yml
- group: design
  href: https://artifacts.apis.io/dash0/conventions/dash0-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dash0-conventions.yml
- group: design
  href: https://artifacts.apis.io/dash0/conventions/dash0-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dash0-conventions.yml
- group: design
  href: https://artifacts.apis.io/dash0/errors/dash0-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dash0-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dash0/lifecycle/dash0-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dash0-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/dash0/changelog/dash0-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dash0-changelog.yml
- group: design
  href: https://artifacts.apis.io/dash0/conformance/dash0-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dash0-conformance.yml
- group: design
  href: https://artifacts.apis.io/dash0/data-model/dash0-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dash0-data-model.yml
- group: design
  href: https://artifacts.apis.io/dash0/asyncapi/dash0-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dash0-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/dash0/agentic-access/dash0-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dash0-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dash0/security/dash0-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dash0-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dash0/security/dash0-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dash0-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dash0/security/dash0-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dash0-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/dash0/terms/dash0-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dash0-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dash0/privacy/dash0-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dash0-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dash0/eligibility/dash0-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dash0-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dash0/ai-preferences/dash0-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dash0-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dash0/data-license/dash0-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dash0-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dash0hq/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dash0hq/dash0-agent-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dash0hq/ditt0-cli-design-system
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.dash0.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://dash0.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Dash0 is an OpenTelemetry-native observability platform for engineering teams who want full visibility into logs, metrics, traces, profiles and events without operating complex pipelines or proprietary agents. Founded in 2023 (Series B, $110M, 2026), Dash0 ingests OTLP natively, correlates signals automatically, and offers dashboards, PromQL-based alerting, SLOs, synthetic and website monitoring, a service map, transparent cost controls, and Agent0 AI SRE agents. Its public API is a 108-operation OpenAPI 3.1 surface (regional AWS/GCP hosts) covering Observability-as-Code (dashboards, check/recording/ sampling rules, views, spam filters, notification channels, synthetic checks, automations), telemetry query (spans/logs/traces/SQL), and a Prometheus HTTP API, plus an OAuth-protected MCP server, a Go CLI and a Terraform provider.
finops:
- has_sources: true
  method: derived
  name: Dash0 Finops
  primary_unit: million
  service_category: ''
  slug: dash0-finops
  template: false
image: https://www.dash0.com/images/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.<region>.aws.dash0.com over HTTP.
  name: Dash0 MCP Server
  slug: dash0
modified: '2026-09-16'
name: Dash0
nav: Providers
network: true
overview: 'Dash0 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Edge Collectors API, Manage Agent0 Automations API, Manage Alerting API, and 17 more. Tagged areas include Observability, OpenTelemetry, Monitoring, Logs, and Metrics.


  The Dash0 catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Dash0''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 47 more developer resources.'
plans:
- name: Dash0 Plans Pricing
  plan_count: 11
  slug: dash0-plans-pricing
- name: Dash0 Price Estimates
  plan_count: 0
  slug: dash0-price-estimates
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Dash0 API Rules
  rule_count: 47
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 12
  slug: dash0-rules
scopes:
- name: Dash0 Scopes
  scope_count: 1
  slug: dash0-scopes
  summary_line: 1 scope · authorizationCode/refreshToken
score:
  band: exemplar
  composite: 73.9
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
    base: 66.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.87
  coverage:
    artifact_dirs: 44
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 61.8
    developer_ergonomics: 68.0
    discoverability: 75.0
    operational_transparency: 54.8
  previous_composite: 73.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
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
    score: 33.3
screenshot: https://apis.io/screenshots/dash0/dash0-2026-07-25T211225.png
security:
- kind: authentication
  name: Dash0 Authentication
  slug: dash0-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Dash0 Domain Security
  slug: dash0-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dash0 Vulnerability Disclosure
  slug: dash0-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Dash0 Trust Center
  slug: dash0-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
skill_count: 3
skills:
- name: Create Dash0 alerting check rules
  slug: dash0-alerting-check-rules
  url: https://artifacts.apis.io/dash0/skills/dash0-alerting-check-rules.md
- name: Manage Dash0 dashboards as code
  slug: dash0-manage-dashboards-as-code
  url: https://artifacts.apis.io/dash0/skills/dash0-manage-dashboards-as-code.md
- name: Query Dash0 telemetry
  slug: dash0-query-telemetry
  url: https://artifacts.apis.io/dash0/skills/dash0-query-telemetry.md
slug: dash0
tags:
- Observability
- OpenTelemetry
- Monitoring
- Logs
- Metrics
- Tracing
- APM
- Prometheus
- DevOps
- Company
- A2A
website: https://www.dash0.com/
---
