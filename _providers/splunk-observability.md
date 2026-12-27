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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 137
  human_in_the_loop: 2
  name: Splunk Observability Cloud Agentic Access
  operation_count: 242
  slug: splunk-observability-agentic-access
  summary_line: 242 operations · 137 acting · 2 human-in-the-loop
api_count: 48
apis:
- description: Hosted Model Context Protocol server for Splunk Observability Cloud, using the streamable HTTP transport. Twelve tools across metrics/SignalFlow, APM and alerting. Authenticated with X-SF-REALM and X-
  name: Splunk Observability Cloud MCP Server
  slug: splunk-observability-mcp
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The APM service topology API from Splunk Observability Cloud — 2 operation(s) for apm service topology.
  name: Splunk Observability Cloud APM service topology API
  phrasing_intents:
  - id: postApmTopology
    intent: Get the full service topology for a time range
    question: How do I get the complete service dependency graph for a time window?
  - id: postApmTopologyByServiceName
    intent: Get a service's inbound and outbound dependencies
    question: What services call a given service, and which services does it call?
  phrasing_ops: 2
  slug: splunk-observability-apm-service-topology-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The APM visibility filters API from Splunk Observability Cloud — 3 operation(s) for apm visibility filters.
  name: Splunk Observability Cloud APM visibility filters API
  phrasing_intents:
  - id: getApmVisibilityFilter
    intent: List APM visibility filters
    question: Which span tag values are hidden from the APM UI?
  - id: postApmVisibilityFilter
    intent: Create an APM visibility filter
    question: How do I hide sensitive values from span tags in APM?
  - id: getApmVisibilityFilterByFilterId
    intent: Get an APM visibility filter
    question: What does a specific visibility filter match?
  - id: deleteApmVisibilityFilterByFilterId
    intent: Delete an APM visibility filter
    question: How do I permanently remove a visibility filter?
  - id: putApmVisibilityFilterByFilterIdEnabled
    intent: Enable or disable an APM visibility filter
    question: How do I turn a sensitive-data visibility filter on or off in Splunk APM?
  phrasing_ops: 5
  slug: splunk-observability-apm-visibility-filters-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Automated archival API from Splunk Observability Cloud — 3 operation(s) for automated archival.
  name: Splunk Observability Cloud Automated archival API
  phrasing_intents:
  - id: getAutomatedArchivalExemptMetrics
    intent: List metrics exempt from automated archival
    question: Which metrics are excluded from automated archival?
  - id: postAutomatedArchivalExemptMetrics
    intent: Add metrics to the archival exempt list
    question: How do I stop certain metrics from being archived automatically?
  - id: deleteAutomatedArchivalExemptMetrics
    intent: Remove metrics from the archival exempt list
    question: Can I take metrics out of the automated archival exemption list?
  - id: getAutomatedArchivalPreview
    intent: Preview metric usage for archival
    question: What would automated archival archive based on my current usage?
  - id: getAutomatedArchivalSettings
    intent: Get the automated archival rule configuration
    question: What is the current configuration of my org's automated archival rule?
  - id: putAutomatedArchivalSettings
    intent: Create or update the automated archival config
    question: How do I turn on automated archival for unused metrics?
  phrasing_ops: 6
  slug: splunk-observability-automated-archival-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Backfill API from Splunk Observability Cloud — 1 operation(s) for backfill.
  name: Splunk Observability Cloud Backfill API
  phrasing_intents:
  - id: postBackfill
    intent: Backfill historical metric data
    question: How do I send old metric data points into Observability Cloud?
  phrasing_ops: 1
  slug: splunk-observability-backfill-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Charts API from Splunk Observability Cloud — 2 operation(s) for charts.
  name: Splunk Observability Cloud Charts API
  phrasing_intents:
  - id: getChart
    intent: Search charts by name or tag
    question: How do I find a chart by name across my organization?
  - id: postChart
    intent: Create a chart from a SignalFlow program
    question: How do I create a new chart from a SignalFlow program?
  - id: getChartById
    intent: Get a chart by ID
    question: How do I fetch a single chart's definition by its ID?
  - id: putChartById
    intent: Update a chart
    question: How do I change the program text of an existing chart?
  - id: deleteChartById
    intent: Delete a chart
    question: How do I delete a chart I no longer need?
  phrasing_ops: 5
  slug: splunk-observability-charts-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Client Inventory API from Splunk Observability Cloud — 5 operation(s) for client inventory.
  name: Splunk Observability Cloud Client Inventory API
  phrasing_intents:
  - id: getClients
    intent: List clients
    question: Which clients are reporting to OpAMP?
  - id: getClientsById
    intent: Get a client
    question: What metadata and health does a client report?
  - id: getClientsByIdConfig
    intent: Get a client's effective config
    question: What config is a client actually running?
  - id: postClientsConfigs:batch
    intent: Get configs for many clients
    question: Can I fetch effective configs for a batch of clients at once?
  - id: getClientsMetadataValues
    intent: List distinct metadata values
    question: What values does the env metadata key take across my clients?
  phrasing_ops: 5
  slug: splunk-observability-client-inventory-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Dashboard groups API from Splunk Observability Cloud — 3 operation(s) for dashboard groups.
  name: Splunk Observability Cloud Dashboard groups API
  phrasing_intents:
  - id: getDashboardgroup
    intent: Search dashboard groups
    question: Which dashboard groups contain a particular dashboard?
  - id: postDashboardgroup
    intent: Create a dashboard group
    question: How do I create a dashboard group with a description?
  - id: getDashboardgroupById
    intent: Get a dashboard group
    question: What dashboards are in a given dashboard group?
  - id: putDashboardgroupById
    intent: Update a dashboard group
    question: How do I rename an existing dashboard group?
  - id: deleteDashboardgroupById
    intent: Delete a dashboard group
    question: What happens to the dashboards when I delete a dashboard group?
  - id: postDashboardgroupByIdDashboard
    intent: Clone a dashboard into a group
    question: How do I copy an existing dashboard into a dashboard group?
  phrasing_ops: 6
  slug: splunk-observability-dashboard-groups-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Dashboards API from Splunk Observability Cloud — 3 operation(s) for dashboards.
  name: Splunk Observability Cloud Dashboards API
  phrasing_intents:
  - id: getDashboard
    intent: Search dashboards by name or chart ID
    question: How do I find dashboards by name?
  - id: postDashboard
    intent: Create a dashboard with charts and filters
    question: How do I create a dashboard from a list of charts?
  - id: getDashboardById
    intent: Get a dashboard by ID
    question: How do I fetch one dashboard's settings?
  - id: putDashboardById
    intent: Update a dashboard's charts or filters
    question: How do I change the charts on an existing dashboard?
  - id: deleteDashboardById
    intent: Delete a dashboard
    question: How do I delete a dashboard?
  - id: postDashboardSimple
    intent: Create a dashboard from existing charts
    question: How do I create a dashboard from charts I already have?
  phrasing_ops: 6
  slug: splunk-observability-dashboards-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Data links API from Splunk Observability Cloud — 2 operation(s) for data links.
  name: Splunk Observability Cloud Data links API
  phrasing_intents:
  - id: getCrosslink
    intent: Search data links
    question: How do I find the data links that point at a particular dashboard?
  - id: postCrosslink
    intent: Create data links
    question: How do I create a data link that opens a dashboard when a metric is clicked?
  - id: getCrosslinkById
    intent: Get a data link
    question: What targets and context does a specific data link have?
  - id: putCrosslinkById
    intent: Update a data link
    question: How do I change the targets of an existing data link?
  - id: deleteCrosslinkById
    intent: Delete a data link
    question: How do I remove a data link I no longer need?
  phrasing_ops: 5
  slug: splunk-observability-data-links-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Detectors API from Splunk Observability Cloud — 7 operation(s) for detectors.
  name: Splunk Observability Cloud Detectors API
  phrasing_intents:
  - id: getDetector
    intent: List detectors
    question: Which detectors are defined in Splunk Observability Cloud?
  - id: postDetector
    intent: Create a detector
    question: How do I define a detector that alerts on anomalies?
  - id: getDetectorById
    intent: Get a detector
    question: What are the properties of one detector?
  - id: putDetectorById
    intent: Update a detector
    question: How do I change the SignalFlow program of an existing detector?
  - id: deleteDetectorById
    intent: Delete a detector
    question: How do I delete a detector?
  - id: putDetectorByIdDisable
    intent: Disable a detector's detect blocks
    question: How do I pause a detector's alerting without deleting it?
  - id: putDetectorByIdEnable
    intent: Enable a detector's detect blocks
    question: How do I turn alerting back on for a disabled detector?
  - id: getDetectorByIdEvents
    intent: List a detector's events
    question: What events has a detector generated?
  phrasing_ops: 10
  slug: splunk-observability-detectors-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Download APM traces API from Splunk Observability Cloud — 3 operation(s) for download apm traces.
  name: Splunk Observability Cloud Download APM traces API
  phrasing_intents:
  - id: getApmTraceByTraceIdBySegmentTimestamp
    intent: Get one segment of a trace
    question: How do I fetch the spans for a single segment of a trace?
  - id: getApmTraceByTraceIdLatest
    intent: Get the latest segment of a trace
    question: Can I get all spans from the most recent segment of a trace?
  - id: getApmTraceByTraceIdSegments
    intent: List segment timestamps for a trace
    question: What segment timestamps exist for a trace?
  phrasing_ops: 3
  slug: splunk-observability-download-apm-traces-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Incidents and alerts API from Splunk Observability Cloud — 7 operation(s) for incidents and alerts.
  name: Splunk Observability Cloud Incidents and alerts API
  phrasing_intents:
  - id: getAlertmuting
    intent: List alert muting rules
    question: Which alert muting rules are scheduled to expire?
  - id: postAlertmuting
    intent: Create an alert muting rule
    question: How do I mute alerts for a detector during a maintenance window?
  - id: getAlertmutingById
    intent: Get an alert muting rule
    question: What filters and times does a specific muting rule use?
  - id: putAlertmutingById
    intent: Update an alert muting rule
    question: How do I extend the end time of an existing muting rule?
  - id: deleteAlertmutingById
    intent: Delete an alert muting rule
    question: How do I remove a muting rule I no longer need?
  - id: putAlertmutingByIdUnmute
    intent: End the active muting period
    question: How do I stop muting alerts for a detector right now?
  - id: getIncident
    intent: List latest incidents
    question: What are the latest incidents across my organization?
  - id: getIncidentById
    intent: Get an incident
    question: What happened in a specific incident?
  phrasing_ops: 10
  slug: splunk-observability-incidents-and-alerts-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Integrations API from Splunk Observability Cloud — 3 operation(s) for integrations.
  name: Splunk Observability Cloud Integrations API
  phrasing_intents:
  - id: getIntegration
    intent: List integrations
    question: Which integrations are configured in my Observability Cloud organization?
  - id: postIntegration
    intent: Create an integration
    question: How do I connect a monitoring or alerting service to Observability Cloud?
  - id: getIntegrationById
    intent: Get one integration
    question: What are the details of a specific integration?
  - id: putIntegrationById
    intent: Update an integration
    question: How do I change the settings of an existing integration?
  - id: deleteIntegrationById
    intent: Delete an integration
    question: How do I remove an integration I no longer use?
  - id: getIntegrationValidateById
    intent: Validate an integration's credentials
    question: Are the credentials of my existing integration still valid?
  phrasing_ops: 6
  slug: splunk-observability-integrations-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Metric ruleset API from Splunk Observability Cloud — 4 operation(s) for metric ruleset.
  name: Splunk Observability Cloud Metric ruleset API
  phrasing_intents:
  - id: getMetricruleset
    intent: List metric rulesets
    question: Which metric rulesets exist in my organization?
  - id: postMetricruleset
    intent: Create a metric ruleset
    question: How do I route a metric's raw data to real time?
  - id: getMetricrulesetById
    intent: Get a metric ruleset
    question: What routing and aggregation rules does one metric ruleset have?
  - id: putMetricrulesetById
    intent: Update a metric ruleset
    question: How do I change the routing of an existing metric ruleset?
  - id: deleteMetricrulesetById
    intent: Delete a metric ruleset
    question: Can I delete a metric ruleset I no longer need?
  - id: postMetricrulesetGenerateAggregationMetricName
    intent: Suggest an aggregated metric name
    question: How do I generate a new metric name for aggregation?
  - id: getMetricrulesetRestorationById
    intent: Check an archived data restoration job
    question: Has my archived metric data been restored to real time?
  phrasing_ops: 7
  slug: splunk-observability-metric-ruleset-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Metrics metadata API from Splunk Observability Cloud — 8 operation(s) for metrics metadata.
  name: Splunk Observability Cloud Metrics metadata API
  phrasing_intents:
  - id: getDimension
    intent: Search dimension metadata
    question: How do I find dimensions that match a dimension name or value?
  - id: getDimensionByKeyByValue
    intent: Get metadata for one dimension value
    question: What metadata exists for a specific dimension name and value?
  - id: putDimensionByKeyByValue
    intent: Update metadata for one dimension value
    question: How do I change the description or tags on a single dimension value?
  - id: getMetric
    intent: Search metric metadata
    question: How do I find metrics whose names match a string?
  - id: getMetricByName
    intent: Get metadata for one metric
    question: What metadata is stored for a single metric by name?
  - id: getMetrictimeseries
    intent: Search metric timeseries metadata
    question: How do I find the timeseries of a metric that match certain dimensions?
  - id: getMetrictimeseriesById
    intent: Get metadata for one metric timeseries
    question: What metadata is stored for a single metric timeseries by ID?
  - id: getTag
    intent: Search tag metadata
    question: How do I find tags whose names match a string?
  phrasing_ops: 11
  slug: splunk-observability-metrics-metadata-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Navigators API from Splunk Observability Cloud — 5 operation(s) for navigators.
  name: Splunk Observability Cloud Navigators API
  phrasing_intents:
  - id: getNavigator
    intent: List navigators
    question: Which navigators have been created in my Observability Cloud organization?
  - id: postNavigator
    intent: Create a navigator
    question: How do I create a new navigator for a custom integration?
  - id: getNavigatorById
    intent: Get a navigator
    question: What metrics and properties does a specific navigator show?
  - id: putNavigatorById
    intent: Update a navigator
    question: How do I change the metrics shown in an existing navigator?
  - id: deleteNavigatorById
    intent: Delete a navigator
    question: How do I delete a navigator I no longer use?
  - id: getNavigatorByIdDashboards
    intent: List a navigator's dashboards
    question: Which dashboards are included in a navigator?
  - id: getNavigatorByIdNavigatorcustomization
    intent: List a navigator's customizations
    question: What customizations exist for a built-in navigator?
  - id: postNavigatorByIdNavigatorcustomization
    intent: Customize a navigator's dashboards
    question: How do I reorder the dashboards in a built-in navigator?
  phrasing_ops: 11
  slug: splunk-observability-navigators-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Org tokens API from Splunk Observability Cloud — 3 operation(s) for org tokens.
  name: Splunk Observability Cloud Org tokens API
  phrasing_intents:
  - id: getToken
    intent: Search organization tokens
    question: How do I find an organization access token by name?
  - id: postToken
    intent: Create an organization token
    question: How do I create a new organization access token?
  - id: getTokenByName
    intent: Get an organization token
    question: What permissions and expiry does a specific organization token have?
  - id: putTokenByName
    intent: Update an organization token
    question: How do I disable an organization token or change its permissions?
  - id: deleteTokenByName
    intent: Delete an organization token
    question: How do I delete an organization access token?
  - id: postTokenByNameRotate
    intent: Rotate an organization token's secret
    question: How do I rotate an organization token's secret and keep the old one working for a while?
  phrasing_ops: 6
  slug: splunk-observability-org-tokens-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Organizations API from Splunk Observability Cloud — 6 operation(s) for organizations.
  name: Splunk Observability Cloud Organizations API
  phrasing_intents:
  - id: getOrganization
    intent: Get my organization
    question: Which organization does my access token belong to?
  - id: getOrganizationCustomCategories
    intent: List all custom categories
    question: What custom categories exist in my organization?
  - id: patchOrganizationCustomCategories
    intent: Replace, create or delete custom categories
    question: How do I add a new custom category to my organization?
  - id: getOrganizationMember
    intent: Search organization members
    question: Who are the members of my organization?
  - id: postOrganizationMember
    intent: Invite a user to the organization
    question: How do I invite a new person to my organization?
  - id: getOrganizationMemberById
    intent: Get an organization member
    question: What are the details of a specific organization member?
  - id: putOrganizationMemberById
    intent: Change a member's admin access
    question: How do I make an existing member an admin?
  - id: deleteOrganizationMemberById
    intent: Remove a member from the organization
    question: How do I remove someone from my organization?
  phrasing_ops: 10
  slug: splunk-observability-organizations-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Passwords API from Splunk Observability Cloud — 1 operation(s) for passwords.
  name: Splunk Observability Cloud Passwords API
  phrasing_intents:
  - id: postPasswordUpdate
    intent: Change a user's password
    question: How do I reset a user's password to a new value?
  phrasing_ops: 1
  slug: splunk-observability-passwords-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Retrieve events V1 API from Splunk Observability Cloud — 1 operation(s) for retrieve events v1.
  name: Splunk Observability Cloud Retrieve events V1 API
  phrasing_intents:
  - id: getEvent
    intent: Retrieve custom events with the deprecated API
    question: Can I still fetch custom events with the older v1 event endpoint?
  phrasing_ops: 1
  slug: splunk-observability-retrieve-events-v1-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Retrieve events V2 API from Splunk Observability Cloud — 1 operation(s) for retrieve events v2.
  name: Splunk Observability Cloud Retrieve events V2 API
  phrasing_intents:
  - id: getEventFind
    intent: Search custom and detector events
    question: How do I find custom events that match a query?
  phrasing_ops: 1
  slug: splunk-observability-retrieve-events-v2-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Retrieve metric time series (MTS) API from Splunk Observability Cloud — 1 operation(s) for retrieve metric time series (mts).
  name: Splunk Observability Cloud Retrieve metric time series (MTS) API
  phrasing_intents:
  - id: getTimeserieswindow
    intent: Get time series data points for a time window
    question: How do I pull time series data for a custom time range?
  phrasing_ops: 1
  slug: splunk-observability-retrieve-metric-time-series-mts-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Role API from Splunk Observability Cloud — 4 operation(s) for role.
  name: Splunk Observability Cloud Role API
  phrasing_intents:
  - id: getRole
    intent: List the roles defined for the organization
    question: What roles are defined for our organization?
  - id: getRoleByRoleId
    intent: Get a role by ID
    question: What does a specific role grant?
  - id: patchRoleAssign
    intent: Assign roles to users or tokens
    question: How do I give a user a role?
  - id: patchRoleDismiss
    intent: Remove roles from users or tokens
    question: How do I take a role away from a user?
  phrasing_ops: 4
  slug: splunk-observability-role-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Send traces, metrics and events API from Splunk Observability Cloud — 5 operation(s) for send traces, metrics and events.
  name: Splunk Observability Cloud Send traces, metrics and events API
  phrasing_intents:
  - id: postDatapoint
    intent: Send metric data points
    question: How do I send custom metric data points to Observability Cloud?
  - id: postDatapointOtlp
    intent: Send metric data points in OTLP
    question: Can I send metrics as OTLP Protobuf?
  - id: postEvent
    intent: Send custom events
    question: How do I send a custom event like a deployment to Observability Cloud?
  - id: postTrace
    intent: Send APM traces
    question: How do I send application traces to Observability Cloud?
  - id: postTraceOtlp
    intent: Send traces in OTLP
    question: Can I send traces as OTLP Protobuf?
  phrasing_ops: 5
  slug: splunk-observability-send-traces-metrics-and-events-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Session tokens API from Splunk Observability Cloud — 1 operation(s) for session tokens.
  name: Splunk Observability Cloud Session tokens API
  phrasing_intents:
  - id: postSession
    intent: Create a session token
    question: How do I get a session token to call other APIs?
  - id: deleteSession
    intent: Delete a session token
    question: How do I invalidate a session token?
  phrasing_ops: 2
  slug: splunk-observability-session-tokens-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The SignalFlow API from Splunk Observability Cloud — 6 operation(s) for signalflow.
  name: Splunk Observability Cloud Signal Flow API
  phrasing_intents:
  - id: getByIdFeedback
    intent: Get feedback on a SignalFlow computation
    question: What status and feedback messages does a SignalFlow computation have?
  - id: postByIdStop
    intent: Stop a SignalFlow computation
    question: How do I stop a background SignalFlow computation?
  - id: getConnect
    intent: Connect to the SignalFlow WebSocket
    question: How do I send SignalFlow programs over a WebSocket?
  - id: postExecute
    intent: Run a SignalFlow program and return results
    question: Can I run a SignalFlow program and get its results back right away?
  - id: postPreflight
    intent: Preview how many alerts a detector would generate
    question: How many alerts would a detector generate in a given time window?
  - id: postStart
    intent: Start a SignalFlow program in the background
    question: How do I start a SignalFlow program so it runs in the background?
  phrasing_ops: 6
  slug: splunk-observability-signalflow-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Splunk Observability Cloud Audit Events API from Splunk Observability Cloud — 1 operation(s) for splunk observability cloud audit events.
  name: Splunk Observability Cloud Splunk Observability Cloud Audit Events API
  phrasing_intents:
  - id: getV2AuditEvents
    intent: List audit events
    question: Who changed a dashboard or detector in my organization recently?
  phrasing_ops: 1
  slug: splunk-observability-splunk-observability-cloud-audit-events-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics API tests (V1) API from Splunk Observability Cloud — 5 operation(s) for synthetics api tests (v1).
  name: Splunk Observability Cloud Synthetics API tests (V1) API
  phrasing_intents:
  - id: postTestsApi
    intent: Create an API test
    question: How do I create a new API test to monitor a URL?
  - id: getTestsApiById
    intent: Get an API test
    question: How do I look up one API test by its ID?
  - id: putTestsApiById
    intent: Update an API test
    question: How do I change the URL or schedule of an existing API test?
  - id: deleteTestsApiById
    intent: Delete an API test
    question: How do I delete an API test?
  - id: putTestsApiByIdValidate
    intent: Validate an API test
    question: How do I check an API test's configuration before saving it?
  - id: postTestsApiTryNow
    intent: Run a one-off test run
    question: How do I run a test right now from a specific location?
  - id: postTestsApiValidate
    intent: Validate an API test configuration
    question: How do I validate an API test's configuration without saving it?
  phrasing_ops: 7
  slug: splunk-observability-synthetics-api-tests-v1-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics API tests V2 API from Splunk Observability Cloud — 5 operation(s) for synthetics api tests v2.
  name: Splunk Observability Cloud Synthetics API tests V2 API
  phrasing_intents:
  - id: postV2TestsApi
    intent: Create an API test
    question: How do I create a new API test for Synthetics monitoring?
  - id: getV2TestsApiById
    intent: Get an API test
    question: What are the specifications of an existing API test?
  - id: putV2TestsApiById
    intent: Update an API test
    question: How do I change an existing API test?
  - id: deleteV2TestsApiById
    intent: Delete an API test
    question: How do I delete an API test?
  - id: putV2TestsApiByIdValidate
    intent: Validate an API test
    question: Can I check an API test's configuration before saving it?
  - id: postV2TestsApiTryNow
    intent: Run a one-off API test try now
    question: Can I run a test against a location right now without saving it?
  - id: postV2TestsApiValidate
    intent: Validate an API test definition
    question: How do I validate a test definition before creating it?
  phrasing_ops: 7
  slug: splunk-observability-synthetics-api-tests-v2-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics artifacts API from Splunk Observability Cloud — 3 operation(s) for synthetics artifacts.
  name: Splunk Observability Cloud Synthetics artifacts API
  phrasing_intents:
  - id: getTestsByIdArtifacts
    intent: List artifacts from a synthetic test run
    question: What screenshots and logs were captured in a synthetic test run?
  - id: getTestsByIdArtifactsByLocationIdByTimestampByRunIdByFilename
    intent: Get one artifact from a synthetic test run
    question: How do I fetch a single screenshot from a synthetic test run?
  - id: getTestsByIdArtifactsByLocationIdByTimestampByRunIdByFilenameDownload
    intent: Download a synthetic test artifact in the browser
    question: Can I download a synthetic test artifact straight into my browser?
  phrasing_ops: 3
  slug: splunk-observability-synthetics-artifacts-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics audit API from Splunk Observability Cloud — 1 operation(s) for synthetics audit.
  name: Splunk Observability Cloud Synthetics audit API
  phrasing_intents:
  - id: getAudits
    intent: List audit log entries
    question: Who changed my Synthetic tests recently?
  phrasing_ops: 1
  slug: splunk-observability-synthetics-audit-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics Browser tests (V1) API from Splunk Observability Cloud — 5 operation(s) for synthetics browser tests (v1).
  name: Splunk Observability Cloud Synthetics Browser tests (V1) API
  phrasing_intents:
  - id: postTestsBrowser
    intent: Create a browser test
    question: How do I create a browser test with a URL and steps?
  - id: getTestsBrowserById
    intent: Get a browser test
    question: What URL and steps does a browser test have?
  - id: putTestsBrowserById
    intent: Update a browser test
    question: How do I change the URL or steps of an existing browser test?
  - id: deleteTestsBrowserById
    intent: Delete a browser test
    question: How do I delete a browser test I no longer need?
  - id: putTestsBrowserByIdValidate
    intent: Validate a browser test
    question: Can I validate a browser test's steps before saving it?
  - id: postTestsBrowserTryNow
    intent: Run a test once from a location
    question: Can I run a browser test from a specific location once to check it?
  - id: postTestsBrowserValidate
    intent: Validate a browser test
    question: How do I validate a browser test without creating it?
  phrasing_ops: 7
  slug: splunk-observability-synthetics-browser-tests-v1-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics Browser tests V2 API from Splunk Observability Cloud — 5 operation(s) for synthetics browser tests v2.
  name: Splunk Observability Cloud Synthetics Browser tests V2 API
  phrasing_intents:
  - id: postV2TestsBrowser
    intent: Create a browser test
    question: How do I create a browser test that opens a page and clicks a button?
  - id: getV2TestsBrowserById
    intent: Get a browser test
    question: What URL and steps does a browser test contain?
  - id: putV2TestsBrowserById
    intent: Update a browser test
    question: How do I change the URL or steps of an existing browser test?
  - id: deleteV2TestsBrowserById
    intent: Delete a browser test
    question: How do I delete a browser test I no longer need?
  - id: putV2TestsBrowserByIdValidate
    intent: Validate a browser test
    question: Can I check a browser test for errors before saving it?
  - id: postV2TestsBrowserTryNow
    intent: Run a test once from a location
    question: Can I run a browser test once from a specific location to check it works?
  - id: postV2TestsBrowserValidate
    intent: Validate a browser test
    question: How do I validate a browser test without saving it?
  phrasing_ops: 7
  slug: splunk-observability-synthetics-browser-tests-v2-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics CA certificates API from Splunk Observability Cloud — 2 operation(s) for synthetics ca certificates.
  name: Splunk Observability Cloud Synthetics CA certificates API
  phrasing_intents:
  - id: getCacerts
    intent: List all CA certificates
    question: Which Certificate Authority certificates are configured for my Synthetics agents?
  - id: postCacerts
    intent: Create a CA certificate
    question: How do I add a new Certificate Authority certificate for my monitors?
  - id: getCacertsById
    intent: Get one CA certificate
    question: What details are stored for a specific CA certificate?
  - id: putCacertsById
    intent: Update a CA certificate
    question: How do I replace an existing CA certificate?
  - id: deleteCacertsById
    intent: Delete a CA certificate
    question: How do I remove a CA certificate I no longer trust?
  phrasing_ops: 5
  slug: splunk-observability-synthetics-ca-certificates-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics certificates API from Splunk Observability Cloud — 2 operation(s) for synthetics certificates.
  name: Splunk Observability Cloud Synthetics certificates API
  phrasing_intents:
  - id: getCertificates
    intent: List all client certificates
    question: Which client certificates exist in my Splunk Observability Synthetics account?
  - id: postCertificates
    intent: Create a client certificate
    question: How do I create a new client certificate for an API client?
  - id: getCertificatesById
    intent: Get a client certificate
    question: What domain and public key does a specific client certificate have?
  - id: putCertificatesById
    intent: Update a client certificate
    question: How do I rotate the private key on an existing client certificate?
  - id: deleteCertificatesById
    intent: Delete a client certificate
    question: How do I revoke a client certificate I no longer use?
  phrasing_ops: 5
  slug: splunk-observability-synthetics-certificates-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics Chrome flags API from Splunk Observability Cloud — 1 operation(s) for synthetics chrome flags.
  name: Splunk Observability Cloud Synthetics Chrome flags API
  phrasing_intents:
  - id: getChromeFlags
    intent: List Chrome flags for browser tests
    question: Which Chrome flags can I use to customize browser tests in Splunk Synthetic Monitoring?
  phrasing_ops: 1
  slug: splunk-observability-synthetics-chrome-flags-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics devices API from Splunk Observability Cloud — 1 operation(s) for synthetics devices.
  name: Splunk Observability Cloud Synthetics devices API
  phrasing_intents:
  - id: getDevices
    intent: List device profiles for synthetic tests
    question: What desktop and mobile device configurations can I use in synthetic tests?
  phrasing_ops: 1
  slug: splunk-observability-synthetics-devices-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics downtime configurations API from Splunk Observability Cloud — 3 operation(s) for synthetics downtime configurations.
  name: Splunk Observability Cloud Synthetics downtime configurations API
  phrasing_intents:
  - id: getDowntimeConfigurations
    intent: List downtime configurations
    question: Which synthetic tests are currently in downtime?
  - id: postDowntimeConfigurations
    intent: Create a downtime configuration
    question: How do I schedule downtime for my synthetic tests?
  - id: getDowntimeConfigurationsById
    intent: Get a downtime configuration
    question: What are the details of one downtime configuration?
  - id: putDowntimeConfigurationsById
    intent: Update a downtime configuration
    question: Can I change an existing downtime configuration?
  - id: deleteDowntimeConfigurationsById
    intent: Delete a downtime configuration
    question: How do I permanently remove a downtime configuration?
  - id: putDowntimeConfigurationsByIdEnd
    intent: End a downtime configuration early
    question: Can I end a downtime configuration before its scheduled end?
  phrasing_ops: 6
  slug: splunk-observability-synthetics-downtime-configurations-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics excluded files API from Splunk Observability Cloud — 1 operation(s) for synthetics excluded files.
  name: Splunk Observability Cloud Synthetics excluded files API
  phrasing_intents:
  - id: getExcludedFileTypes
    intent: List file types Synthetics excludes
    question: Which file types does Synthetics exclude automatically?
  phrasing_ops: 1
  slug: splunk-observability-synthetics-excluded-files-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics global variables API from Splunk Observability Cloud — 2 operation(s) for synthetics global variables.
  name: Splunk Observability Cloud Synthetics global variables API
  phrasing_intents:
  - id: getVariables
    intent: List all global variables
    question: Which global variables are defined for my synthetic checks?
  - id: postVariables
    intent: Create a global variable
    question: How do I add a new global variable for my Synthetics tests?
  - id: getVariablesById
    intent: Get a global variable
    question: What value is stored in a specific global variable?
  - id: putVariablesById
    intent: Update a global variable
    question: How do I change the value of an existing global variable?
  - id: deleteVariablesById
    intent: Delete a global variable
    question: How do I remove a global variable I no longer need?
  phrasing_ops: 5
  slug: splunk-observability-synthetics-global-variables-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics HTTP tests API from Splunk Observability Cloud — 5 operation(s) for synthetics http tests.
  name: Splunk Observability Cloud Synthetics HTTP tests API
  phrasing_intents:
  - id: postTestsHttp
    intent: Create an HTTP test
    question: How do I create a new HTTP test to monitor a website?
  - id: getTestsHttpById
    intent: Get an HTTP test
    question: How do I view the configuration of one HTTP test?
  - id: putTestsHttpById
    intent: Update an HTTP test
    question: How do I change the URL or schedule of an existing HTTP test?
  - id: deleteTestsHttpById
    intent: Delete an HTTP test
    question: How do I delete a web test I no longer monitor?
  - id: putTestsHttpByIdValidate
    intent: Validate an HTTP test
    question: How do I check that an HTTP test would pass before saving it?
  - id: postTestsHttpTryNow
    intent: Run a one-off test from a location
    question: How do I run a test right now from a specific location?
  - id: postTestsHttpValidate
    intent: Validate an HTTP test definition
    question: How do I validate an HTTP test definition without creating it?
  phrasing_ops: 7
  slug: splunk-observability-synthetics-http-tests-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics locations API from Splunk Observability Cloud — 4 operation(s) for synthetics locations.
  name: Splunk Observability Cloud Synthetics locations API
  phrasing_intents:
  - id: getLocations
    intent: List locations available for synthetic tests
    question: Which locations can I run my synthetic tests from?
  - id: postLocations
    intent: Create a private location
    question: How do I add a private location for Synthetics tests?
  - id: getLocationsById
    intent: Get a private location
    question: What are the details of one private location?
  - id: deleteLocationsById
    intent: Delete a private location
    question: How do I remove a private location?
  - id: getLocationsByLocationIdRunnerTokens
    intent: List runner tokens for a private location
    question: Which runner tokens exist for a private location?
  - id: postLocationsByLocationIdRunnerTokens
    intent: Rotate a runner token for a private location
    question: How do I rotate the runner token of a private location?
  - id: getLocationsByLocationIdRunnerTokensById
    intent: Get a runner token for a private location
    question: How do I retrieve one specific runner token for a private location?
  - id: deleteLocationsByLocationIdRunnerTokensById
    intent: Revoke a runner token
    question: How do I revoke a runner token for a private location?
  phrasing_ops: 8
  slug: splunk-observability-synthetics-locations-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics Port tests API from Splunk Observability Cloud — 5 operation(s) for synthetics port tests.
  name: Splunk Observability Cloud Synthetics Port tests API
  phrasing_intents:
  - id: postTestsPort
    intent: Create a Port test
    question: How do I check that a port is open on a host with a Port test?
  - id: getTestsPortById
    intent: Get a port test
    question: What host and port does a specific port test check?
  - id: putTestsPortById
    intent: Update a port test
    question: How do I change the host or port on an existing port test?
  - id: deleteTestsPortById
    intent: Delete a port test
    question: How do I delete a port test I no longer need?
  - id: putTestsPortByIdValidate
    intent: Validate a port test
    question: How do I check that a port test's settings are valid before saving?
  - id: postTestsPortTryNow
    intent: Try a port test live
    question: Can I run a port test live from a specific location to see if it passes?
  - id: postTestsPortValidate
    intent: Validate a port test
    question: How do I validate a port test's settings before creating it?
  phrasing_ops: 7
  slug: splunk-observability-synthetics-port-tests-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics runs API from Splunk Observability Cloud — 1 operation(s) for synthetics runs.
  name: Splunk Observability Cloud Synthetics runs API
  phrasing_intents:
  - id: getRunsById
    intent: Get a synthetic run
    question: How do I look up one synthetic run by its ID?
  phrasing_ops: 1
  slug: splunk-observability-synthetics-runs-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics SSL Certificate Tests API from Splunk Observability Cloud — 2 operation(s) for synthetics ssl certificate tests.
  name: Splunk Observability Cloud Synthetics SSL Certificate Tests API
  phrasing_intents:
  - id: postTestsSsl
    intent: Create an SSL certificate test
    question: How do I add a new SSL certificate test to monitor a domain?
  - id: getTestsSslById
    intent: Get an SSL certificate test
    question: What domain and schedule does an SSL certificate test check?
  - id: putTestsSslById
    intent: Update an SSL certificate test
    question: How do I change the schedule of an existing SSL certificate test?
  - id: deleteTestsSslById
    intent: Delete an SSL certificate test
    question: How do I remove an SSL certificate test?
  phrasing_ops: 4
  slug: splunk-observability-synthetics-ssl-certificate-tests-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Synthetics tests API from Splunk Observability Cloud — 7 operation(s) for synthetics tests.
  name: Splunk Observability Cloud Synthetics tests API
  phrasing_intents:
  - id: getTests
    intent: List synthetic tests
    question: Which synthetic tests are configured in my organization?
  - id: deleteTestsById
    intent: Delete a synthetic test
    question: How do I delete one synthetic test?
  - id: postTestsByIdRunNow
    intent: Run a synthetic test now
    question: Can I trigger a synthetic test immediately instead of waiting for its schedule?
  - id: getTestsByIdRuns
    intent: List runs of a synthetic test
    question: What were the results of a synthetic test's recent runs?
  - id: postTestsBulkDelete
    intent: Delete several synthetic tests at once
    question: Can I delete up to 500 synthetic tests in one request?
  - id: putTestsPause
    intent: Pause several synthetic tests
    question: Can I pause many synthetic tests at once?
  - id: putTestsPlay
    intent: Activate several synthetic tests
    question: Can I reactivate several synthetic tests in one request?
  phrasing_ops: 7
  slug: splunk-observability-synthetics-tests-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The Teams API from Splunk Observability Cloud — 4 operation(s) for teams.
  name: Splunk Observability Cloud Teams API
  phrasing_intents:
  - id: getTeam
    intent: Find teams by name
    question: How do I look up a team by its name?
  - id: postTeam
    intent: Create a team
    question: How do I create a new team?
  - id: getTeamByTid
    intent: Get a team by ID
    question: How do I see who is on a team?
  - id: putTeamByTid
    intent: Update a team
    question: How do I rename a team or change its description?
  - id: deleteTeamByTid
    intent: Delete a team
    question: How do I delete a team?
  - id: putTeamByTidMemberByUid
    intent: Add a user to a team
    question: How do I add a user to a team?
  - id: deleteTeamByTidMemberByUid
    intent: Remove a user from a team
    question: How do I take a user off a team?
  - id: putTeamByTidMembers
    intent: Add several users to a team
    question: How do I bulk add users to a team?
  phrasing_ops: 9
  slug: splunk-observability-teams-api
- baseURL: https://api.{REALM}.observability.splunkcloud.com/v2
  baseurl_source: declared
  description: The SLOs API from Splunk Observability Cloud — 4 operation(s) for slos.
  name: Splunk Observability Cloud SLOs API
  phrasing_intents:
  - id: postSlo
    intent: Create a service level objective
    question: How do I create a new SLO to track my service's uptime?
  - id: getSloById
    intent: Get an SLO by ID
    question: What are the targets and inputs of a particular SLO?
  - id: putSloById
    intent: Update an existing SLO
    question: How do I change the targets of an SLO I already created?
  - id: deleteSloById
    intent: Delete an SLO
    question: How do I delete an SLO I no longer track?
  - id: postSloSearch
    intent: Search SLOs
    question: Which SLOs have breach alerts triggered?
  - id: postSloValidate
    intent: Validate an SLO definition
    question: Is this SLO definition valid without creating the SLO?
  phrasing_ops: 6
  slug: splunk-observability-slos-api
artifact_total: 67
asyncapis:
- description: The SignalFlow streaming analytics service. A client opens a WebSocket connection, authenticates with a session token within 5 seconds, then starts computations on named channels and receives control,
  name: Splunk Observability Cloud — SignalFlow streaming
  slug: splunk-observability-signalflow-asyncapi
- description: ''
  name: Splunk Observability Webhooks
  slug: splunk-observability-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/splunk-observability/agentic-access/splunk-observability-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/splunk-observability-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/splunk-observability/finops/splunk-observability-finops.yml
  title: ''
  type: FinOps
  url: finops/splunk-observability-finops.yml
- group: design
  href: https://artifacts.apis.io/splunk-observability/rules/splunk-observability-rules.yml
  title: ''
  type: Spectral
  url: rules/splunk-observability-rules.yml
- group: design
  href: https://artifacts.apis.io/splunk-observability/vocabulary/splunk-observability-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/splunk-observability-vocabulary.yml
- group: start
  href: https://artifacts.apis.io/splunk-observability/sandbox/splunk-observability-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/splunk-observability-sandbox.yml
- group: other
  href: https://artifacts.apis.io/splunk-observability/hosts/splunk-observability-hosts.yml
  title: ''
  type: Hosts
  url: hosts/splunk-observability-hosts.yml
- group: build
  href: https://artifacts.apis.io/splunk-observability/integrations/splunk-observability-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/splunk-observability-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/splunk-observability/vendors/splunk-observability-vendors.yml
  title: ''
  type: Vendors
  url: vendors/splunk-observability-vendors.yml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-apm-service-topology-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-apm-service-topology-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-apm-visibility-filters-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-apm-visibility-filters-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-audit-events-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-audit-events-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-automatedarchival-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-automatedarchival-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-backfill-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-backfill-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-charts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-charts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-client-inventory-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-client-inventory-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-dashboard-groups-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-dashboard-groups-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-dashboards-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-dashboards-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-datalinks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-datalinks-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-detectors-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-detectors-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-incidents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-incidents-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-ingest-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-ingest-data-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-integrations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-integrations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-metric-ruleset-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-metric-ruleset-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-metrics-metadata-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-metrics-metadata-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-navigator-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-navigator-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-org-tokens-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-org-tokens-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-organizations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-organizations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-passwords-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-passwords-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-retrieve-events-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-retrieve-events-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-retrieve-events-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-retrieve-events-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-retrieve-timeserieswindow-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-retrieve-timeserieswindow-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-roles-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-roles-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-sessiontokens-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-sessiontokens-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-signalflow-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-signalflow-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-slo-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-slo-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-api-tests-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-api-tests-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-api-tests-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-api-tests-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-artifacts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-artifacts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-audits-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-audits-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-browser-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-browser-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-browser-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-browser-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-ca-certs-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-ca-certs-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-certificates-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-certificates-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-chrome-flags-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-chrome-flags-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-devices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-devices-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-downtime-configurations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-downtime-configurations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-excluded-files-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-excluded-files-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-global-variables-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-global-variables-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-http-tests-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-http-tests-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-locations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-locations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-ports-tests-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-ports-tests-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-runs-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-runs-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-ssl-tests-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-ssl-tests-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-synthetics-tests-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-synthetics-tests-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-teams-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-teams-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splunk-observability/overlays/splunk-observability-trace-id-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-observability-trace-id-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/splunk-observability/security/splunk-observability-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/splunk-observability-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/splunk-observability/security/splunk-observability-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/splunk-observability-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/splunk-observability/security/splunk-observability-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/splunk-observability-domain-security.yml
- group: other
  title: Splunk
  type: ParentCompany
  url: https://apis.io/providers/splunk/
- group: start
  title: ''
  type: Portal
  url: https://dev.splunk.com/observability/reference/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.splunk.com/observability/reference/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.splunk.com/observability/docs/apibasics/api_list/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/splunk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoDevNet
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.splunk.com/observability/
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.splunk.com/observability/docs/apibasics/
- group: company
  title: ''
  type: Website
  url: https://www.splunk.com/en_us/products/observability.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.splunk.com/en_us/products/pricing/observability.html
- group: commercial
  href: https://artifacts.apis.io/splunk-observability/plans/splunk-observability-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/splunk-observability-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/splunk-observability/rate-limits/splunk-observability-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/splunk-observability-rate-limits.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.splunk.com/en_us/download/o11y-cloud-free-trial.html
- group: start
  title: ''
  type: Login
  url: https://login.signalfx.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.splunk.com/en_us/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.splunk.com/en_us/legal/privacy-policy.html
- group: operate
  title: ''
  type: Support
  url: https://www.splunk.com/en_us/support-and-services.html
- group: company
  title: ''
  type: Blog
  url: https://www.splunk.com/en_us/blog/observability.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.splunk.com/en/splunk-observability-cloud/release-notes
- group: operate
  href: https://artifacts.apis.io/splunk-observability/changelog/splunk-observability-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/splunk-observability-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.signalfx.com
- group: design
  href: https://artifacts.apis.io/splunk-observability/lifecycle/splunk-observability-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/splunk-observability-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://help.splunk.com/en/splunk-observability-cloud/administer/org-reference-info/view-your-realm-api-endpoints-and-organization
- group: auth
  href: https://artifacts.apis.io/splunk-observability/authentication/splunk-observability-authentication.yml
  title: ''
  type: Authentication
  url: authentication/splunk-observability-authentication.yml
- group: design
  href: https://artifacts.apis.io/splunk-observability/conventions/splunk-observability-conventions.yml
  title: ''
  type: Conventions
  url: conventions/splunk-observability-conventions.yml
- group: design
  href: https://artifacts.apis.io/splunk-observability/errors/splunk-observability-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/splunk-observability-problem-types.yml
- group: design
  href: https://artifacts.apis.io/splunk-observability/data-model/splunk-observability-data-model.yml
  title: ''
  type: DataModel
  url: data-model/splunk-observability-data-model.yml
- group: design
  href: https://artifacts.apis.io/splunk-observability/conformance/splunk-observability-conformance.yml
  title: ''
  type: Conformance
  url: conformance/splunk-observability-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.splunk.com/en_us/about-splunk/splunk-data-security-and-privacy/compliance-at-splunk.html
- group: auth
  title: ''
  type: Security
  url: https://advisory.splunk.com/report
- group: auth
  href: https://artifacts.apis.io/splunk-observability/well-known/splunk-observability-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/splunk-observability-security.txt
- group: agent
  href: https://artifacts.apis.io/splunk-observability/well-known/splunk-observability-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/splunk-observability-well-known.yml
- group: build
  href: https://artifacts.apis.io/splunk-observability/packages/splunk-observability-packages.yml
  title: ''
  type: Packages
  url: packages/splunk-observability-packages.yml
- group: build
  href: https://artifacts.apis.io/splunk-observability/packages/splunk-observability-packages.yml
  title: ''
  type: SDKs
  url: packages/splunk-observability-packages.yml
- group: build
  href: https://artifacts.apis.io/splunk-observability/cli/splunk-observability-cli.yml
  title: ''
  type: CLI
  url: cli/splunk-observability-cli.yml
- group: agent
  href: https://artifacts.apis.io/splunk-observability/mcp/splunk-observability-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/splunk-observability-mcp.yml
- group: build
  href: https://artifacts.apis.io/splunk-observability/mcp/splunk-observability-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/splunk-observability-tool-crosswalk.yml
- group: docs
  href: https://artifacts.apis.io/splunk-observability/asyncapi/splunk-observability-signalflow-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/splunk-observability-signalflow-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/splunk-observability/asyncapi/splunk-observability-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/splunk-observability-webhooks.yml
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.splunk.com/en/splunk-observability-cloud
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/signalfx
- group: other
  href: https://artifacts.apis.io/splunk-observability/compliance/splunk-observability-compliance.yml
  title: ''
  type: Attestations
  url: compliance/splunk-observability-compliance.yml
created: '2026-08-19'
description: 'Splunk Observability Cloud is the observability platform Splunk built on SignalFx and now runs as part of Cisco: infrastructure monitoring, APM, real user monitoring, synthetics, Log Observer and incident response over OpenTelemetry-native ingest. Its control plane is the largest API surface Splunk operates — 48 OpenAPI documents and 242 operations covering charts, dashboards, detectors, incidents and muting rules, metrics and dimension metadata, SignalFlow, SLOs, org and session tokens, teams, integrations and twenty distinct Synthetics services — alongside a SignalFlow WebSocket/SSE streaming interface and a hosted MCP server for agents. Authentication is a single X-SF-TOKEN header, the realm is part of the hostname, and Splunk publishes no downloadable spec file: the contract is embedded in its own reference pages.'
finops:
- has_sources: true
  method: derived
  name: Splunk Observability Cloud Finops
  primary_unit: host
  service_category: ''
  slug: splunk-observability-finops
  template: false
image: https://www.splunk.com/content/dam/splunk2/images/icons/favicons/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at region-pdx10.api.scs.splunk.com over HTTP requiring an API key; 12 tools listed.
  name: Splunk MCP server (Splunk AI Assistant in Observability Cloud)
  slug: splunk-mcp-server-splunk-ai-assistant-in-observability-cloud
modified: '2026-08-19'
name: Splunk Observability Cloud
nav: Providers
network: true
overview: 'Splunk Observability Cloud publishes 48 API contracts, indexed on the [APIs.io](https://apis.io/) network as 49 APIs, including APM service topology API, APM visibility filters API, Automated archival API, and 46 more. Tagged areas include Observability, APM, Monitoring, Telemetry, and OpenTelemetry.


  The Splunk Observability Cloud catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Splunk Observability Cloud''s developer surface includes sandbox, developer portal, documentation, API reference, getting-started guide, pricing, signup flow, and 94 more developer resources.'
plans:
- name: Splunk Observability Cloud Plans Pricing
  plan_count: 9
  slug: splunk-observability-plans-pricing
- name: Splunk Observability Cloud Price Estimates
  plan_count: 0
  slug: splunk-observability-price-estimates
random_paper: 1
rate_limits:
- limit_count: 2
  name: Splunk Observability Cloud Rate Limits
  slug: splunk-observability-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Splunk Observability Cloud API Rules
  rule_count: 55
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 22
  slug: splunk-observability-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 53.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.45
  coverage:
    artifact_dirs: 40
    catalog_earned: 68.8
    catalog_earned_first_party: 20.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 35.6
    contract_quality: 24.9
    developer_ergonomics: 41.9
    discoverability: 80.0
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 48
      marker_coverage: 100.0
      total: 48
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/splunk-observability/splunk-observability-2026-09-02T160527.png
security:
- kind: authentication
  name: Splunk Observability Cloud Authentication
  slug: splunk-observability-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Splunk Observability Cloud Domain Security
  slug: splunk-observability-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Splunk Observability Cloud Vulnerability Disclosure
  slug: splunk-observability-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Splunk Observability Cloud Trust Center
  slug: splunk-observability-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
skill_count: 5
skills:
- name: Build a Splunk Observability Cloud dashboard from charts
  slug: splunk-observability-build-dashboard
  url: https://artifacts.apis.io/splunk-observability/skills/splunk-observability-build-dashboard.md
- name: Create a Splunk Observability Cloud detector and route its alerts
  slug: splunk-observability-create-detector-and-notify
  url: https://artifacts.apis.io/splunk-observability/skills/splunk-observability-create-detector-and-notify.md
- name: Manage Splunk Observability Cloud authentication tokens
  slug: splunk-observability-manage-tokens
  url: https://artifacts.apis.io/splunk-observability/skills/splunk-observability-manage-tokens.md
- name: Find metrics and run a SignalFlow computation
  slug: splunk-observability-query-metrics-signalflow
  url: https://artifacts.apis.io/splunk-observability/skills/splunk-observability-query-metrics-signalflow.md
- name: Triage Splunk Observability Cloud incidents and mute noisy alerts
  slug: splunk-observability-triage-incidents
  url: https://artifacts.apis.io/splunk-observability/skills/splunk-observability-triage-incidents.md
slug: splunk-observability
tags:
- Observability
- APM
- Monitoring
- Telemetry
- OpenTelemetry
- Synthetics
- Alerting
- Metrics
- Tracing
- Real User Monitoring
- Incident Response
- Dashboards
- Logging
- Signal Flow
- MCP
- Real-Time
- Incident Management
website: https://www.splunk.com/en_us/products/observability.html
---
