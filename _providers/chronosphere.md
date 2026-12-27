---
access_model:
  confidence: high
  label: Enterprise · Sales-gated onboarding
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 163
  human_in_the_loop: 3
  name: Chronosphere Agentic Access
  operation_count: 267
  slug: chronosphere-agentic-access
  summary_line: 267 operations · 163 acting · 3 human-in-the-loop
api_count: 4
apis:
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The Bucket API from Chronosphere — 2 operation(s) for bucket.
  name: Chronosphere Bucket API
  phrasing_intents:
  - id: ListBuckets
    intent: List configuration buckets
    question: Which buckets are configured in my Chronosphere account?
  - id: CreateBucket
    intent: Create a configuration bucket
    question: How do I create a new bucket for my configuration?
  - id: DeleteBucket
    intent: Delete a configuration bucket
    question: How do I delete a bucket?
  - id: ReadBucket
    intent: Get a configuration bucket
    question: What are the settings of one bucket?
  - id: UpdateBucket
    intent: Update a configuration bucket
    question: How do I change an existing bucket's configuration?
  phrasing_ops: 5
  slug: chronosphere-bucket-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The ClassicDashboard API from Chronosphere — 2 operation(s) for classicdashboard.
  name: Chronosphere ClassicDashboard API
  phrasing_intents:
  - id: ListClassicDashboards
    intent: List classic dashboards
    question: Which classic dashboards are configured in my Chronosphere account?
  - id: CreateClassicDashboard
    intent: Create a classic dashboard
    question: How do I create a classic dashboard from a Grafana JSON config?
  - id: DeleteClassicDashboard
    intent: Delete a classic dashboard
    question: How do I delete a classic dashboard?
  - id: ReadClassicDashboard
    intent: Get a classic dashboard
    question: How do I read the configuration of one classic dashboard?
  - id: UpdateClassicDashboard
    intent: Update a classic dashboard
    question: How do I update an existing classic dashboard?
  phrasing_ops: 5
  slug: chronosphere-classicdashboard-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The Collection API from Chronosphere — 2 operation(s) for collection.
  name: Chronosphere Collection API
  phrasing_intents:
  - id: ListCollections
    intent: List configuration collections
    question: Which collections exist in my Chronosphere configuration?
  - id: CreateCollection
    intent: Create a configuration collection
    question: How do I create a new collection to group my configuration?
  - id: DeleteCollection
    intent: Delete a configuration collection
    question: How do I remove a collection from my configuration?
  - id: ReadCollection
    intent: Read a configuration collection
    question: What does a specific collection contain?
  - id: UpdateCollection
    intent: Update a configuration collection
    question: How do I change the configuration of an existing collection?
  phrasing_ops: 5
  slug: chronosphere-collection-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The Dashboard API from Chronosphere — 2 operation(s) for dashboard.
  name: Chronosphere Dashboard API
  phrasing_intents:
  - id: ListDashboards
    intent: List dashboards (unstable API)
    question: Which dashboards are configured in Chronosphere?
  - id: CreateDashboard
    intent: Create a dashboard (unstable API)
    question: How do I create a dashboard through the unstable config API?
  - id: DeleteDashboard
    intent: Delete a dashboard (unstable API)
    question: How do I delete a dashboard?
  - id: ReadDashboard
    intent: Read a dashboard (unstable API)
    question: What does a particular dashboard contain?
  - id: UpdateDashboard
    intent: Update a dashboard (unstable API)
    question: How do I update an existing dashboard?
  - id: getApiV1ConfigDashboards
    intent: List dashboards (v1 API)
    question: Which dashboards exist in the v1 config API?
  - id: postApiV1ConfigDashboards
    intent: Create a dashboard (v1 config)
    question: How do I add a brand new dashboard through the v1 config API?
  - id: deleteApiV1ConfigDashboardsBySlug
    intent: Delete a dashboard by slug (v1 config)
    question: How do I permanently delete a dashboard I no longer need from the v1 config API?
  phrasing_ops: 10
  slug: chronosphere-dashboard-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The Dataset API from Chronosphere — 2 operation(s) for dataset.
  name: Chronosphere Dataset API
  phrasing_intents:
  - id: ListDatasets
    intent: List datasets
    question: Which datasets are configured in my Chronosphere account?
  - id: CreateDataset
    intent: Create a dataset
    question: How do I add a new dataset to my account?
  - id: DeleteDataset
    intent: Delete a dataset
    question: How do I remove a dataset I no longer use?
  - id: ReadDataset
    intent: Get a dataset
    question: What are the details of one dataset?
  - id: UpdateDataset
    intent: Update a dataset
    question: How do I change the configuration of an existing dataset?
  phrasing_ops: 5
  slug: chronosphere-dataset-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The DerivedLabel API from Chronosphere — 2 operation(s) for derivedlabel.
  name: Chronosphere DerivedLabel API
  phrasing_intents:
  - id: ListDerivedLabels
    intent: List derived labels
    question: Which derived labels are configured in my Chronosphere account?
  - id: CreateDerivedLabel
    intent: Create a derived label
    question: How do I define a new derived label?
  - id: DeleteDerivedLabel
    intent: Delete a derived label
    question: How do I remove a derived label?
  - id: ReadDerivedLabel
    intent: Read a derived label
    question: What query expression does a derived label use?
  - id: UpdateDerivedLabel
    intent: Update a derived label
    question: How do I change the query of an existing derived label?
  phrasing_ops: 5
  slug: chronosphere-derivedlabel-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The DerivedMetric API from Chronosphere — 2 operation(s) for derivedmetric.
  name: Chronosphere DerivedMetric API
  phrasing_intents:
  - id: ListDerivedMetrics
    intent: List derived metrics
    question: Which derived metrics are defined in my configuration?
  - id: CreateDerivedMetric
    intent: Create a derived metric
    question: How do I define a new derived metric from a formula?
  - id: DeleteDerivedMetric
    intent: Delete a derived metric
    question: How do I remove a derived metric I no longer use?
  - id: ReadDerivedMetric
    intent: Get a derived metric
    question: What formula and settings does a derived metric use?
  - id: UpdateDerivedMetric
    intent: Update a derived metric
    question: How do I change the formula of an existing derived metric?
  phrasing_ops: 5
  slug: chronosphere-derivedmetric-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The DropRule API from Chronosphere — 2 operation(s) for droprule.
  name: Chronosphere DropRule API
  phrasing_intents:
  - id: ListDropRules
    intent: List drop rules
    question: Which drop rules are configured in my Chronosphere account?
  - id: CreateDropRule
    intent: Create a drop rule
    question: How do I add a new drop rule to drop metrics?
  - id: DeleteDropRule
    intent: Delete a drop rule
    question: How do I remove a drop rule?
  - id: ReadDropRule
    intent: Get a drop rule
    question: What does a particular drop rule do?
  - id: UpdateDropRule
    intent: Update a drop rule
    question: How do I change an existing drop rule?
  phrasing_ops: 5
  slug: chronosphere-droprule-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The GcpMetricsIntegration API from Chronosphere — 2 operation(s) for gcpmetricsintegration.
  name: Chronosphere GcpMetricsIntegration API
  phrasing_intents:
  - id: ListGcpMetricsIntegrations
    intent: List GCP metrics integrations
    question: Which Google Cloud metrics integrations are configured in Chronosphere?
  - id: CreateGcpMetricsIntegration
    intent: Create a GCP metrics integration
    question: How do I connect a GCP project's metrics to Chronosphere?
  - id: DeleteGcpMetricsIntegration
    intent: Delete a GCP metrics integration
    question: How do I stop collecting metrics from a GCP project by deleting its integration?
  - id: ReadGcpMetricsIntegration
    intent: Get a GCP metrics integration
    question: What project and credentials does a GCP metrics integration use?
  - id: UpdateGcpMetricsIntegration
    intent: Update a GCP metrics integration
    question: How do I change the credentials of an existing GCP metrics integration?
  phrasing_ops: 5
  slug: chronosphere-gcpmetricsintegration-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The LogAllocationConfig API from Chronosphere — 1 operation(s) for logallocationconfig.
  name: Chronosphere LogAllocationConfig API
  phrasing_intents:
  - id: DeleteLogAllocationConfig
    intent: Delete the log allocation config
    question: How do I remove the log allocation config?
  - id: ReadLogAllocationConfig
    intent: Get the log allocation config
    question: What log allocation settings are currently configured?
  - id: CreateLogAllocationConfig
    intent: Create the log allocation config
    question: How do I create a log allocation config for the first time?
  - id: UpdateLogAllocationConfig
    intent: Update the log allocation config
    question: How do I change the log allocation config?
  phrasing_ops: 4
  slug: chronosphere-logallocationconfig-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The LogIngestConfig API from Chronosphere — 1 operation(s) for logingestconfig.
  name: Chronosphere LogIngestConfig API
  phrasing_intents:
  - id: DeleteLogIngestConfig
    intent: Delete the log ingest configuration
    question: How do I remove the log ingest config from my account?
  - id: ReadLogIngestConfig
    intent: Read the log ingest configuration
    question: What log ingest configuration is currently set up for my account?
  - id: CreateLogIngestConfig
    intent: Create a log ingest configuration
    question: Can I create a log ingest config without first checking whether it exists?
  - id: UpdateLogIngestConfig
    intent: Update the log ingest configuration
    question: How do I change the log ingest config for my account?
  phrasing_ops: 4
  slug: chronosphere-logingestconfig-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The LogScaleAction API from Chronosphere — 2 operation(s) for logscaleaction.
  name: Chronosphere LogScaleAction API
  phrasing_intents:
  - id: ListLogScaleActions
    intent: List log scale actions
    question: Which log scale actions are configured in my account?
  - id: CreateLogScaleAction
    intent: Create a log scale action
    question: How do I create a new log scale action?
  - id: ReadLogScaleAction
    intent: Get a log scale action
    question: What does a particular log scale action do?
  - id: UpdateLogScaleAction
    intent: Update a log scale action
    question: How do I change an existing log scale action?
  - id: DeleteLogScaleAction
    intent: Delete a log scale action
    question: How do I remove a log scale action?
  phrasing_ops: 5
  slug: chronosphere-logscaleaction-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The LogScaleAlert API from Chronosphere — 2 operation(s) for logscalealert.
  name: Chronosphere LogScaleAlert API
  phrasing_intents:
  - id: ListLogScaleAlerts
    intent: List Log Scale alerts
    question: Which Log Scale alerts are configured in my account?
  - id: CreateLogScaleAlert
    intent: Create a Log Scale alert
    question: How do I create a Log Scale alert for log data?
  - id: ReadLogScaleAlert
    intent: Get a Log Scale alert
    question: What are the settings of one Log Scale alert?
  - id: UpdateLogScaleAlert
    intent: Update a Log Scale alert
    question: How do I change the settings of an existing Log Scale alert?
  - id: DeleteLogScaleAlert
    intent: Delete a Log Scale alert
    question: How do I delete a Log Scale alert?
  phrasing_ops: 5
  slug: chronosphere-logscalealert-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The MappingRule API from Chronosphere — 2 operation(s) for mappingrule.
  name: Chronosphere MappingRule API
  phrasing_intents:
  - id: ListMappingRules
    intent: List configuration mapping rules
    question: Which mapping rules are configured for my buckets?
  - id: CreateMappingRule
    intent: Create a configuration mapping rule
    question: How do I add a new mapping rule to the configuration?
  - id: DeleteMappingRule
    intent: Delete a configuration mapping rule
    question: How do I remove a mapping rule from the configuration?
  - id: ReadMappingRule
    intent: Get a configuration mapping rule
    question: What does one mapping rule contain?
  - id: UpdateMappingRule
    intent: Update a configuration mapping rule
    question: How do I change an existing mapping rule?
  phrasing_ops: 5
  slug: chronosphere-mappingrule-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The Monitor API from Chronosphere — 2 operation(s) for monitor.
  name: Chronosphere Monitor API
  phrasing_intents:
  - id: ListMonitors
    intent: List monitors
    question: Which monitors are configured in Chronosphere?
  - id: CreateMonitor
    intent: Create a monitor
    question: How do I add a new monitor to Chronosphere?
  - id: DeleteMonitor
    intent: Delete a monitor
    question: How do I remove a monitor?
  - id: ReadMonitor
    intent: Get a monitor
    question: What is configured on a specific monitor?
  - id: UpdateMonitor
    intent: Update a monitor
    question: How do I change the configuration of an existing monitor?
  phrasing_ops: 5
  slug: chronosphere-monitor-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The MutingRule API from Chronosphere — 2 operation(s) for mutingrule.
  name: Chronosphere MutingRule API
  phrasing_intents:
  - id: ListMutingRules
    intent: List muting rules
    question: Which muting rules are configured in my Chronosphere account?
  - id: CreateMutingRule
    intent: Create a muting rule
    question: How do I mute alerts for a service or team?
  - id: DeleteMutingRule
    intent: Delete a muting rule
    question: How do I remove a muting rule?
  - id: ReadMutingRule
    intent: Get a muting rule
    question: What conditions does a specific muting rule apply?
  - id: UpdateMutingRule
    intent: Update a muting rule
    question: How do I change the conditions of an existing muting rule?
  phrasing_ops: 5
  slug: chronosphere-mutingrule-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The Notifier API from Chronosphere — 2 operation(s) for notifier.
  name: Chronosphere Notifier API
  phrasing_intents:
  - id: ListNotifiers
    intent: List notification notifiers
    question: Which notification notifiers are configured in Chronosphere?
  - id: CreateNotifier
    intent: Create a notification notifier
    question: How do I add a new notification notifier?
  - id: DeleteNotifier
    intent: Delete a notification notifier
    question: How do I remove a notification notifier?
  - id: ReadNotifier
    intent: Get a notification notifier
    question: What are the settings of one notification notifier?
  - id: UpdateNotifier
    intent: Update a notification notifier
    question: How do I change an existing notification notifier?
  phrasing_ops: 5
  slug: chronosphere-notifier-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The OtelMetricsIngestion API from Chronosphere — 1 operation(s) for otelmetricsingestion.
  name: Chronosphere OtelMetricsIngestion API
  phrasing_intents:
  - id: DeleteOtelMetricsIngestion
    intent: Delete the OpenTelemetry metrics ingestion config
    question: How do I remove the OpenTelemetry metrics ingestion configuration?
  - id: ReadOtelMetricsIngestion
    intent: Get the OpenTelemetry metrics ingestion config
    question: What OpenTelemetry metrics ingestion configuration is currently set up?
  - id: CreateOtelMetricsIngestion
    intent: Create the OpenTelemetry metrics ingestion config
    question: How do I set up OpenTelemetry metrics ingestion for the first time?
  - id: UpdateOtelMetricsIngestion
    intent: Update the OpenTelemetry metrics ingestion config
    question: How do I change the OpenTelemetry metrics ingestion settings?
  phrasing_ops: 4
  slug: chronosphere-otelmetricsingestion-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The RecordingRule API from Chronosphere — 2 operation(s) for recordingrule.
  name: Chronosphere RecordingRule API
  phrasing_intents:
  - id: ListRecordingRules
    intent: List recording rules
    question: Which recording rules are configured for my buckets?
  - id: CreateRecordingRule
    intent: Create a recording rule
    question: How do I add a recording rule to capture custom metrics?
  - id: DeleteRecordingRule
    intent: Delete a recording rule
    question: How do I remove a recording rule I no longer need?
  - id: ReadRecordingRule
    intent: Get a recording rule
    question: What query and labels does a recording rule use?
  - id: UpdateRecordingRule
    intent: Update a recording rule
    question: How do I change the query of an existing recording rule?
  phrasing_ops: 5
  slug: chronosphere-recordingrule-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The RollupRule API from Chronosphere — 2 operation(s) for rolluprule.
  name: Chronosphere RollupRule API
  phrasing_intents:
  - id: ListRollupRules
    intent: List rollup rules
    question: Which rollup rules are configured for my buckets?
  - id: CreateRollupRule
    intent: Create a rollup rule
    question: How do I create a new rollup rule for a metric bucket?
  - id: DeleteRollupRule
    intent: Delete a rollup rule
    question: How do I remove a rollup rule?
  - id: ReadRollupRule
    intent: Get a rollup rule
    question: What does a specific rollup rule do?
  - id: UpdateRollupRule
    intent: Update a rollup rule
    question: How do I change an existing rollup rule?
  phrasing_ops: 5
  slug: chronosphere-rolluprule-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The Service API from Chronosphere — 1 operation(s) for service.
  name: Chronosphere Service API
  phrasing_intents:
  - id: ListServices
    intent: List services in the unstable config API
    question: Which services are configured in the unstable config API?
  - id: CreateService
    intent: Create a service in the unstable config API
    question: How do I add a new service through the unstable config API?
  - id: DeleteService
    intent: Delete a service in the unstable config API
    question: How do I delete a service from the unstable config API?
  - id: ReadService
    intent: Read a service in the unstable config API
    question: What are the details of a service in the unstable config API?
  - id: UpdateService
    intent: Update a service in the unstable config API
    question: How do I change an existing service through the unstable config API?
  - id: getApiV1ConfigServices
    intent: List services in the v1 config API
    question: Which services are configured in the v1 config API?
  - id: getApiV1ConfigServicesBySlug
    intent: Read a service in the v1 config API
    question: What are the details of a service in the v1 config API?
  phrasing_ops: 7
  slug: chronosphere-service-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The SLO API from Chronosphere — 2 operation(s) for slo.
  name: Chronosphere SLO API
  phrasing_intents:
  - id: ListSLOs
    intent: List SLOs
    question: Which service-level objectives are configured?
  - id: CreateSLO
    intent: Create an SLO
    question: How do I create a new service-level objective?
  - id: DeleteSLO
    intent: Delete an SLO
    question: How do I delete an SLO?
  - id: ReadSLO
    intent: Get an SLO
    question: What are the settings of one SLO?
  - id: UpdateSLO
    intent: Update an SLO
    question: How do I change an existing SLO?
  phrasing_ops: 5
  slug: chronosphere-slo-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The Team API from Chronosphere — 2 operation(s) for team.
  name: Chronosphere Team API
  phrasing_intents:
  - id: ListTeams
    intent: List teams
    question: Which teams are configured in my Chronosphere account?
  - id: CreateTeam
    intent: Create a team
    question: How do I create a new team for my organization?
  - id: DeleteTeam
    intent: Delete a team
    question: How do I remove a team from my account?
  - id: ReadTeam
    intent: Get a team
    question: What details are configured for a particular team?
  - id: UpdateTeam
    intent: Update a team
    question: How do I change the configuration of an existing team?
  phrasing_ops: 5
  slug: chronosphere-team-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The TraceBehavior API from Chronosphere — 2 operation(s) for tracebehavior.
  name: Chronosphere TraceBehavior API
  phrasing_intents:
  - id: ListTraceBehaviors
    intent: List trace behaviors
    question: Which trace behaviors are configured for my services?
  - id: CreateTraceBehavior
    intent: Create a trace behavior
    question: How do I define a new trace behavior for my services?
  - id: DeleteTraceBehavior
    intent: Delete a trace behavior
    question: How do I remove a trace behavior I no longer need?
  - id: ReadTraceBehavior
    intent: Read a trace behavior
    question: What settings does a particular trace behavior have?
  - id: UpdateTraceBehavior
    intent: Update a trace behavior
    question: How do I change an existing trace behavior?
  phrasing_ops: 5
  slug: chronosphere-tracebehavior-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The TraceBehaviorConfig API from Chronosphere — 1 operation(s) for tracebehaviorconfig.
  name: Chronosphere TraceBehaviorConfig API
  phrasing_intents:
  - id: DeleteTraceBehaviorConfig
    intent: Delete the trace behavior configuration
    question: How do I remove the trace behavior config?
  - id: ReadTraceBehaviorConfig
    intent: Get the trace behavior configuration
    question: What trace behavior settings are currently configured?
  - id: CreateTraceBehaviorConfig
    intent: Create the trace behavior configuration
    question: How do I set up trace behavior for the first time?
  - id: UpdateTraceBehaviorConfig
    intent: Update the trace behavior configuration
    question: How do I change the trace behavior settings?
  phrasing_ops: 4
  slug: chronosphere-tracebehaviorconfig-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The TraceJaegerRemoteSamplingStrategy API from Chronosphere — 2 operation(s) for tracejaegerremotesamplingstrategy.
  name: Chronosphere TraceJaegerRemoteSamplingStrategy API
  phrasing_intents:
  - id: ListTraceJaegerRemoteSamplingStrategies
    intent: List remote sampling strategies (unstable)
    question: Which remote sampling strategies are configured in the unstable API?
  - id: CreateTraceJaegerRemoteSamplingStrategy
    intent: Create a remote sampling strategy (unstable)
    question: How do I create a remote sampling strategy through the unstable API?
  - id: DeleteTraceJaegerRemoteSamplingStrategy
    intent: Delete a remote sampling strategy (unstable)
    question: How do I remove an unstable sampling strategy?
  - id: ReadTraceJaegerRemoteSamplingStrategy
    intent: Read a remote sampling strategy (unstable)
    question: What does a specific unstable sampling strategy contain?
  - id: UpdateTraceJaegerRemoteSamplingStrategy
    intent: Update a remote sampling strategy (unstable)
    question: How do I change an existing unstable sampling strategy?
  - id: getApiV1ConfigTraceJaegerRemoteSamplingStrategies
    intent: List remote sampling strategies (v1)
    question: Which sampling strategies exist in the v1 API?
  - id: postApiV1ConfigTraceJaegerRemoteSamplingStrategies
    intent: Create a remote sampling strategy (v1)
    question: How do I create a sampling strategy in the v1 API?
  - id: deleteApiV1ConfigTraceJaegerRemoteSamplingStrategiesBySlug
    intent: Delete a remote sampling strategy (v1)
    question: How do I delete a v1 sampling strategy?
  phrasing_ops: 10
  slug: chronosphere-tracejaegerremotesamplingstrategy-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The TraceMetricsRule API from Chronosphere — 2 operation(s) for tracemetricsrule.
  name: Chronosphere TraceMetricsRule API
  phrasing_intents:
  - id: ListTraceMetricsRules
    intent: List trace metrics rules
    question: Which trace metrics rules are configured for my service?
  - id: CreateTraceMetricsRule
    intent: Create a trace metrics rule
    question: How do I create a trace metrics rule from a configuration?
  - id: DeleteTraceMetricsRule
    intent: Delete a trace metrics rule
    question: How do I delete a trace metrics rule?
  - id: ReadTraceMetricsRule
    intent: Get a trace metrics rule
    question: What does a particular trace metrics rule do?
  - id: UpdateTraceMetricsRule
    intent: Update a trace metrics rule
    question: How do I change an existing trace metrics rule?
  phrasing_ops: 5
  slug: chronosphere-tracemetricsrule-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The TraceTailSamplingRules API from Chronosphere — 1 operation(s) for tracetailsamplingrules.
  name: Chronosphere TraceTailSamplingRules API
  phrasing_intents:
  - id: DeleteTraceTailSamplingRules
    intent: Delete trace tail sampling rules (unstable)
    question: How do I remove trace tail sampling rules from my tenant?
  - id: ReadTraceTailSamplingRules
    intent: Read trace tail sampling rules (unstable)
    question: What trace tail sampling rules are configured on my tenant?
  - id: CreateTraceTailSamplingRules
    intent: Create trace tail sampling rules (unstable)
    question: How do I set up trace tail sampling rules for the first time?
  - id: UpdateTraceTailSamplingRules
    intent: Update trace tail sampling rules (unstable)
    question: How do I change the trace tail sampling rules on my tenant?
  - id: deleteApiV1ConfigTraceTailSamplingRules
    intent: Delete trace tail sampling rules (v1)
    question: How do I remove trace tail sampling rules in the v1 API?
  - id: getApiV1ConfigTraceTailSamplingRules
    intent: Read trace tail sampling rules (v1)
    question: What trace tail sampling rules are configured in the v1 API?
  - id: postApiV1ConfigTraceTailSamplingRules
    intent: Set global trace tail sampling rules
    question: How do I install trace tail sampling behavior in the configuration?
  - id: putApiV1ConfigTraceTailSamplingRules
    intent: Update global trace tail sampling rules
    question: How do I change the global trace tail sampling rules?
  phrasing_ops: 8
  slug: chronosphere-tracetailsamplingrules-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The AzureMetricsIntegration API from Chronosphere — 2 operation(s) for azuremetricsintegration.
  name: Chronosphere Azure Metrics Integration API
  phrasing_intents:
  - id: ListAzureMetricsIntegrations
    intent: List Azure metrics integrations
    question: Which Azure metrics integrations are configured in Chronosphere?
  - id: CreateAzureMetricsIntegration
    intent: Create an Azure metrics integration
    question: How do I connect Azure metrics to Chronosphere?
  - id: DeleteAzureMetricsIntegration
    intent: Delete an Azure metrics integration
    question: How do I remove an Azure metrics integration?
  - id: ReadAzureMetricsIntegration
    intent: Get an Azure metrics integration
    question: What settings does a particular Azure metrics integration have?
  - id: UpdateAzureMetricsIntegration
    intent: Update an Azure metrics integration
    question: How do I change the settings of an existing Azure metrics integration?
  phrasing_ops: 5
  slug: chronosphere-azuremetricsintegration-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The CommandCenterGroup API from Chronosphere — 2 operation(s) for commandcentergroup.
  name: Chronosphere Command Center Group API
  phrasing_intents:
  - id: ListCommandCenterGroups
    intent: List command center groups
    question: Which command center groups are configured?
  - id: CreateCommandCenterGroup
    intent: Create a command center group
    question: How do I create a command center group?
  - id: DeleteCommandCenterGroup
    intent: Delete a command center group
    question: How do I remove a command center group?
  - id: ReadCommandCenterGroup
    intent: Read a command center group
    question: What signals does a command center group track?
  - id: UpdateCommandCenterGroup
    intent: Update a command center group
    question: How do I change the signals in a command center group?
  phrasing_ops: 5
  slug: chronosphere-commandcentergroup-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The ConfigUnstable API from Chronosphere — 1 operation(s) for configunstable.
  name: Chronosphere Config Unstable API
  phrasing_intents:
  - id: CreateDashboardFromClassic
    intent: Convert and create a classic Grafana dashboard
    question: How do I turn a raw Grafana dashboard JSON into a standard Chronosphere dashboard?
  phrasing_ops: 1
  slug: chronosphere-configunstable-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The ConsumptionBudget API from Chronosphere — 2 operation(s) for consumptionbudget.
  name: Chronosphere Consumption Budget API
  phrasing_intents:
  - id: ListConsumptionBudgets
    intent: List consumption budgets
    question: Which consumption budgets are configured for my partitions?
  - id: CreateConsumptionBudget
    intent: Create a consumption budget
    question: How do I set up a new consumption budget for a partition?
  - id: DeleteConsumptionBudget
    intent: Delete a consumption budget
    question: How do I remove a consumption budget I no longer need?
  - id: ReadConsumptionBudget
    intent: Read a consumption budget
    question: What is the current configuration of a consumption budget?
  - id: UpdateConsumptionBudget
    intent: Update a consumption budget
    question: How do I change the amount or thresholds of an existing budget?
  phrasing_ops: 5
  slug: chronosphere-consumptionbudget-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The ConsumptionConfig API from Chronosphere — 1 operation(s) for consumptionconfig.
  name: Chronosphere Consumption Config API
  phrasing_intents:
  - id: DeleteConsumptionConfig
    intent: Delete the consumption config
    question: How do I remove the consumption config?
  - id: ReadConsumptionConfig
    intent: Get the consumption config
    question: What consumption config is currently set?
  - id: CreateConsumptionConfig
    intent: Create the consumption config
    question: How do I create a consumption config?
  - id: UpdateConsumptionConfig
    intent: Update the consumption config
    question: How do I change the consumption config?
  phrasing_ops: 4
  slug: chronosphere-consumptionconfig-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The DataV1 API from Chronosphere — 6 operation(s) for datav1.
  name: Chronosphere Data V1 API
  phrasing_intents:
  - id: ListEvents
    intent: List events
    question: How do I list events that happened within a time range?
  - id: CreateEvent
    intent: Create an event
    question: How do I record a custom event in Chronosphere?
  - id: QueryLogsRange
    intent: Query logs over a time range
    question: How do I query logs for a specific time range?
  - id: ReadMetricMetadata
    intent: Get metadata for a metric
    question: How do I see the metadata for a metric?
  - id: ListPanelAnnotations
    intent: List panel annotations
    question: How do I list annotations on a panel?
  - id: CreatePanelAnnotation
    intent: Add an annotation to a panel
    question: How do I annotate a time range on a panel?
  - id: DeletePanelAnnotation
    intent: Delete a panel annotation
    question: How do I remove an annotation from a panel?
  - id: PutPanelAnnotation
    intent: Update a panel annotation
    question: How do I edit an existing panel annotation?
  phrasing_ops: 9
  slug: chronosphere-datav1-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The LinkTemplate API from Chronosphere — 2 operation(s) for linktemplate.
  name: Chronosphere Link Template API
  phrasing_intents:
  - id: ListLinkTemplates
    intent: List link templates
    question: Which link templates are configured for my UI components?
  - id: CreateLinkTemplate
    intent: Create a link template
    question: How do I define a new link template for a UI component?
  - id: DeleteLinkTemplate
    intent: Delete a link template
    question: How do I remove a link template?
  - id: ReadLinkTemplate
    intent: Read a link template
    question: What does a particular link template contain?
  - id: UpdateLinkTemplate
    intent: Update a link template
    question: How do I change an existing link template?
  phrasing_ops: 5
  slug: chronosphere-linktemplate-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The LogControlConfig API from Chronosphere — 1 operation(s) for logcontrolconfig.
  name: Chronosphere Log Control Config API
  phrasing_intents:
  - id: DeleteLogControlConfig
    intent: Delete the log control config
    question: How do I remove the log control config?
  - id: ReadLogControlConfig
    intent: Read the log control config
    question: What log control config is currently set for my account?
  - id: CreateLogControlConfig
    intent: Create the log control config
    question: How do I create a log control config?
  - id: UpdateLogControlConfig
    intent: Update the log control config
    question: How do I change the log control config?
  phrasing_ops: 4
  slug: chronosphere-logcontrolconfig-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The LogPrimaryKey API from Chronosphere — 2 operation(s) for logprimarykey.
  name: Chronosphere Log Primary Key API
  phrasing_intents:
  - id: ListLogPrimaryKeys
    intent: List log primary keys
    question: Which log primary keys are configured for my logs?
  - id: CreateLogPrimaryKey
    intent: Create a log primary key
    question: How do I add a new log primary key?
  - id: DeleteLogPrimaryKey
    intent: Delete a log primary key
    question: How do I remove a log primary key?
  - id: ReadLogPrimaryKey
    intent: Get a log primary key
    question: What does a particular log primary key contain?
  phrasing_ops: 4
  slug: chronosphere-logprimarykey-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The LogRetentionConfig API from Chronosphere — 2 operation(s) for logretentionconfig.
  name: Chronosphere Log Retention Config API
  phrasing_intents:
  - id: ListLogRetentionConfigs
    intent: List log retention configs
    question: Which log retention configs are configured for my account?
  - id: CreateLogRetentionConfig
    intent: Create a log retention config
    question: How do I set a log retention policy for a service?
  - id: DeleteLogRetentionConfig
    intent: Delete a log retention config
    question: How do I remove a log retention config?
  - id: ReadLogRetentionConfig
    intent: Get a log retention config
    question: What retention period does a particular log retention config use?
  - id: UpdateLogRetentionConfig
    intent: Update a log retention config
    question: How do I change the retention period on an existing config?
  phrasing_ops: 5
  slug: chronosphere-logretentionconfig-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The MetricUsagesByLabelName API from Chronosphere — 1 operation(s) for metricusagesbylabelname.
  name: Chronosphere Metric Usages By Label Name API
  phrasing_intents:
  - id: ListMetricUsagesByLabelName
    intent: List metric usages by label name
    question: Which metrics are using a given label name?
  phrasing_ops: 1
  slug: chronosphere-metricusagesbylabelname-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The MetricUsagesByMetricName API from Chronosphere — 1 operation(s) for metricusagesbymetricname.
  name: Chronosphere Metric Usages By Metric Name API
  phrasing_intents:
  - id: ListMetricUsagesByMetricName
    intent: List where metrics are used
    question: Which metrics are used in queries, and how many times?
  phrasing_ops: 1
  slug: chronosphere-metricusagesbymetricname-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The NoopEntity API from Chronosphere — 2 operation(s) for noopentity.
  name: Chronosphere Noop Entity API
  phrasing_intents:
  - id: CreateNoopEntity
    intent: Create a noop entity
    question: How do I add a noop entity to the config?
  - id: DeleteNoopEntity
    intent: Delete a noop entity
    question: How do I remove a noop entity from the config?
  - id: ReadNoopEntity
    intent: Read a noop entity
    question: What does a particular noop entity contain?
  - id: UpdateNoopEntity
    intent: Update a noop entity
    question: How do I change an existing noop entity?
  phrasing_ops: 4
  slug: chronosphere-noopentity-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The Notebook API from Chronosphere — 2 operation(s) for notebook.
  name: Chronosphere Notebook API
  phrasing_intents:
  - id: ListNotebooks
    intent: List notebooks
    question: Which notebooks are configured in Chronosphere?
  - id: CreateNotebook
    intent: Create a notebook
    question: How do I create a new notebook from a configuration?
  - id: DeleteNotebook
    intent: Delete a notebook
    question: How do I delete a notebook?
  - id: ReadNotebook
    intent: Read a notebook
    question: What is the configuration of a notebook?
  - id: UpdateNotebook
    intent: Update a notebook
    question: How do I update an existing notebook?
  phrasing_ops: 5
  slug: chronosphere-notebook-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The ObjectDiscoveryRule API from Chronosphere — 2 operation(s) for objectdiscoveryrule.
  name: Chronosphere Object Discovery Rule API
  phrasing_intents:
  - id: ListObjectDiscoveryRule
    intent: List object discovery rules
    question: Which object discovery rules are configured for my observability setup?
  - id: CreateObjectDiscoveryRule
    intent: Create an object discovery rule
    question: How do I add a rule that discovers objects automatically?
  - id: DeleteObjectDiscoveryRule
    intent: Delete an object discovery rule
    question: How do I remove an object discovery rule?
  - id: ReadObjectDiscoveryRule
    intent: Get an object discovery rule
    question: What does a specific object discovery rule contain?
  - id: UpdateObjectDiscoveryRule
    intent: Update an object discovery rule
    question: How do I change an existing object discovery rule?
  phrasing_ops: 5
  slug: chronosphere-objectdiscoveryrule-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The QueryResourcePools API from Chronosphere — 1 operation(s) for queryresourcepools.
  name: Chronosphere Query Resource Pools API
  phrasing_intents:
  - id: DeleteQueryResourcePools
    intent: Delete the query resource pools config
    question: How do I remove the query resource pools configuration?
  - id: ReadQueryResourcePools
    intent: Read the query resource pools config
    question: What query resource pools are configured for automated metrics queries?
  - id: CreateQueryResourcePools
    intent: Create the query resource pools config
    question: How do I create query resource pools for automated queries?
  - id: UpdateQueryResourcePools
    intent: Update the query resource pools config
    question: How do I change the query resource pools configuration?
  phrasing_ops: 4
  slug: chronosphere-queryresourcepools-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The RuleEvaluations API from Chronosphere — 1 operation(s) for ruleevaluations.
  name: Chronosphere Rule Evaluations API
  phrasing_intents:
  - id: ListRuleEvaluations
    intent: List rule evaluations
    question: Which rules are failing across my services right now?
  phrasing_ops: 1
  slug: chronosphere-ruleevaluations-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The SavedTraceSearch API from Chronosphere — 2 operation(s) for savedtracesearch.
  name: Chronosphere Saved Trace Search API
  phrasing_intents:
  - id: ListSavedTraceSearches
    intent: List saved trace searches
    question: Which saved trace searches have I saved?
  - id: CreateSavedTraceSearch
    intent: Save a trace search
    question: How do I save a trace search so I can run it later?
  - id: DeleteSavedTraceSearch
    intent: Delete a saved trace search
    question: How do I delete a saved trace search?
  - id: ReadSavedTraceSearch
    intent: Get a saved trace search
    question: What does a particular saved trace search contain?
  - id: UpdateSavedTraceSearch
    intent: Update a saved trace search
    question: How do I change the query of a saved trace search?
  phrasing_ops: 5
  slug: chronosphere-savedtracesearch-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The ServiceAttribute API from Chronosphere — 1 operation(s) for serviceattribute.
  name: Chronosphere Service Attribute API
  phrasing_intents:
  - id: ListServiceAttributes
    intent: List service attributes
    question: Which service attributes are configured in my account?
  phrasing_ops: 1
  slug: chronosphere-serviceattribute-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The SyncPrometheus API from Chronosphere — 1 operation(s) for syncprometheus.
  name: Chronosphere Sync Prometheus API
  phrasing_intents:
  - id: SyncPrometheus
    intent: Sync Prometheus configuration
    question: How do I push my Prometheus rules into Chronosphere?
  phrasing_ops: 1
  slug: chronosphere-syncprometheus-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The SyntheticTest API from Chronosphere — 2 operation(s) for synthetictest.
  name: Chronosphere Synthetic Test API
  phrasing_intents:
  - id: ListSyntheticTests
    intent: List synthetic tests
    question: Which synthetic tests are configured in my account?
  - id: CreateSyntheticTest
    intent: Create a synthetic test
    question: How do I create a new synthetic test?
  - id: DeleteSyntheticTest
    intent: Delete a synthetic test
    question: How do I delete a synthetic test?
  - id: ReadSyntheticTest
    intent: Get a synthetic test
    question: What type and schedule does a synthetic test have?
  - id: UpdateSyntheticTest
    intent: Update a synthetic test
    question: How do I change the schedule of an existing synthetic test?
  phrasing_ops: 5
  slug: chronosphere-synthetictest-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The TraceTopTagConfig API from Chronosphere — 1 operation(s) for tracetoptagconfig.
  name: Chronosphere Trace Top Tag Config API
  phrasing_intents:
  - id: DeleteTraceTopTagConfig
    intent: Delete the trace top tag config
    question: How do I remove the trace top tag config?
  - id: ReadTraceTopTagConfig
    intent: Read the trace top tag config
    question: What top tags are configured for tracing?
  - id: CreateTraceTopTagConfig
    intent: Create the trace top tag config
    question: How do I set up the trace top tag config for the first time?
  - id: UpdateTraceTopTagConfig
    intent: Update the trace top tag config
    question: How do I change the top tags used for tracing?
  phrasing_ops: 4
  slug: chronosphere-tracetoptagconfig-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The Cloud Integration API from Chronosphere — 2 operation(s) for cloud integration.
  name: Chronosphere Cloud Integration API
  phrasing_intents:
  - id: ListCloudIntegrations
    intent: List cloud integrations
    question: Which cloud integrations are configured in Chronosphere?
  - id: CreateCloudIntegration
    intent: Create a cloud integration
    question: How do I add a new cloud integration for my cloud provider?
  - id: DeleteCloudIntegration
    intent: Delete a cloud integration
    question: How do I remove a cloud integration I no longer use?
  - id: ReadCloudIntegration
    intent: Get a cloud integration
    question: What provider type and state is a given cloud integration in?
  - id: UpdateCloudIntegration
    intent: Update a cloud integration
    question: How do I change the configuration of an existing cloud integration?
  phrasing_ops: 5
  slug: chronosphere-cloud-integration-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The Config (v1) API from Chronosphere — 1 operation(s) for config (v1).
  name: Chronosphere Config (v1) API
  phrasing_intents:
  - id: DeleteServiceAttribute
    intent: Delete a service's attributes
    question: How do I remove all attributes from a service?
  - id: ReadServiceAttribute
    intent: Get a service's attributes
    question: What attributes are set on a service?
  - id: CreateServiceAttribute
    intent: Create a service attribute
    question: How do I add a new attribute to a service?
  - id: UpdateServiceAttribute
    intent: Update a service's attributes
    question: How do I change the attributes of a service?
  phrasing_ops: 4
  slug: chronosphere-config-v1-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The External Connection API from Chronosphere — 2 operation(s) for external connection.
  name: Chronosphere External Connection API
  phrasing_intents:
  - id: ListExternalConnections
    intent: List external connections
    question: Which external connections are configured for my account?
  - id: CreateExternalConnection
    intent: Create an external connection
    question: How do I add a new external connection to Chronosphere?
  - id: DeleteExternalConnection
    intent: Delete an external connection
    question: How do I remove an external connection?
  - id: ReadExternalConnection
    intent: Get an external connection
    question: What type and settings does a particular external connection have?
  - id: UpdateExternalConnection
    intent: Update an external connection
    question: How do I change the settings of an existing external connection?
  phrasing_ops: 5
  slug: chronosphere-external-connection-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The Grafana Dashboard API from Chronosphere — 2 operation(s) for grafana dashboard.
  name: Chronosphere Grafana Dashboard API
  phrasing_intents:
  - id: ListGrafanaDashboards
    intent: List Grafana dashboards
    question: Which Grafana dashboards are configured in a bucket?
  - id: CreateGrafanaDashboard
    intent: Create a Grafana dashboard
    question: How do I create a Grafana dashboard from a JSON config?
  - id: DeleteGrafanaDashboard
    intent: Delete a Grafana dashboard
    question: How do I delete a Grafana dashboard?
  - id: ReadGrafanaDashboard
    intent: Get a Grafana dashboard
    question: How do I read the JSON of one Grafana dashboard?
  - id: UpdateGrafanaDashboard
    intent: Update a Grafana dashboard
    question: How do I update an existing Grafana dashboard?
  phrasing_ops: 5
  slug: chronosphere-grafana-dashboard-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The Notification Policy API from Chronosphere — 2 operation(s) for notification policy.
  name: Chronosphere Notification Policy API
  phrasing_intents:
  - id: ListNotificationPolicies
    intent: List notification policies
    question: Which notification policies are configured in my account?
  - id: CreateNotificationPolicy
    intent: Create a notification policy
    question: How do I create a new notification policy?
  - id: DeleteNotificationPolicy
    intent: Delete a notification policy
    question: How do I delete a notification policy?
  - id: ReadNotificationPolicy
    intent: Get a notification policy
    question: What does one notification policy contain?
  - id: UpdateNotificationPolicy
    intent: Update a notification policy
    question: How do I change an existing notification policy?
  phrasing_ops: 5
  slug: chronosphere-notification-policy-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The Resource Pools API from Chronosphere — 1 operation(s) for resource pools.
  name: Chronosphere Resource Pools API
  phrasing_intents:
  - id: DeleteResourcePools
    intent: Delete resource pools
    question: How do I delete the resource pools configuration?
  - id: ReadResourcePools
    intent: List resource pools
    question: Which resource pools are configured in my account?
  - id: CreateResourcePools
    intent: Create resource pools
    question: How do I create resource pools for my account?
  - id: UpdateResourcePools
    intent: Update resource pools
    question: How do I change the resource pools configuration?
  phrasing_ops: 4
  slug: chronosphere-resource-pools-api
- baseURL: https://{tenant}.chronosphere.io
  baseurl_source: declared
  description: The Service Account API from Chronosphere — 2 operation(s) for service account.
  name: Chronosphere Service Account API
  phrasing_intents:
  - id: ListServiceAccounts
    intent: List service accounts
    question: Which service accounts exist in my Chronosphere config?
  - id: CreateServiceAccount
    intent: Create a service account
    question: How do I create a new service account for an integration?
  - id: DeleteServiceAccount
    intent: Delete a service account
    question: How do I remove a service account?
  - id: ReadServiceAccount
    intent: Get a service account
    question: What are the details of one service account?
  phrasing_ops: 4
  slug: chronosphere-service-account-api
artifact_total: 346
asyncapis:
- description: ''
  name: Chronosphere Webhooks
  slug: chronosphere-webhooks
collections:
- collection_type: open
  name: Config V1 Bucket API
  slug: open-chronosphere-bucket-api
- collection_type: open
  name: Config V1 Bucket ClassicDashboard API
  slug: open-chronosphere-classicdashboard-api
- collection_type: open
  name: Config V1 Bucket Collection API
  slug: open-chronosphere-collection-api
- collection_type: open
  name: Config V1 Bucket Dashboard API
  slug: open-chronosphere-dashboard-api
- collection_type: open
  name: Config V1 Bucket Dataset API
  slug: open-chronosphere-dataset-api
- collection_type: open
  name: Config V1 Bucket DerivedLabel API
  slug: open-chronosphere-derivedlabel-api
- collection_type: open
  name: Config V1 Bucket DerivedMetric API
  slug: open-chronosphere-derivedmetric-api
- collection_type: open
  name: Config V1 Bucket DropRule API
  slug: open-chronosphere-droprule-api
- collection_type: open
  name: Config V1 Bucket GcpMetricsIntegration API
  slug: open-chronosphere-gcpmetricsintegration-api
- collection_type: open
  name: Config V1 Bucket GrafanaDashboard API
  slug: open-chronosphere-grafanadashboard-api
- collection_type: open
  name: Config V1 Bucket LogAllocationConfig API
  slug: open-chronosphere-logallocationconfig-api
- collection_type: open
  name: Config V1 Bucket LogIngestConfig API
  slug: open-chronosphere-logingestconfig-api
- collection_type: open
  name: Config V1 Bucket LogScaleAction API
  slug: open-chronosphere-logscaleaction-api
- collection_type: open
  name: Config V1 Bucket LogScaleAlert API
  slug: open-chronosphere-logscalealert-api
- collection_type: open
  name: Config V1 Bucket MappingRule API
  slug: open-chronosphere-mappingrule-api
- collection_type: open
  name: Config V1 Bucket Monitor API
  slug: open-chronosphere-monitor-api
- collection_type: open
  name: Config V1 Bucket MutingRule API
  slug: open-chronosphere-mutingrule-api
- collection_type: open
  name: Config V1 Bucket NotificationPolicy API
  slug: open-chronosphere-notificationpolicy-api
- collection_type: open
  name: Config V1 Bucket Notifier API
  slug: open-chronosphere-notifier-api
- collection_type: open
  name: Config V1 Bucket OtelMetricsIngestion API
  slug: open-chronosphere-otelmetricsingestion-api
- collection_type: open
  name: Config V1 Bucket RecordingRule API
  slug: open-chronosphere-recordingrule-api
- collection_type: open
  name: Config V1 Bucket ResourcePools API
  slug: open-chronosphere-resourcepools-api
- collection_type: open
  name: Config V1 Bucket RollupRule API
  slug: open-chronosphere-rolluprule-api
- collection_type: open
  name: Config V1 Bucket Service API
  slug: open-chronosphere-service-api
- collection_type: open
  name: Config V1 Bucket ServiceAccount API
  slug: open-chronosphere-serviceaccount-api
- collection_type: open
  name: Config V1 Bucket SLO API
  slug: open-chronosphere-slo-api
- collection_type: open
  name: Config V1 Bucket Team API
  slug: open-chronosphere-team-api
- collection_type: open
  name: Config V1 Bucket TraceBehavior API
  slug: open-chronosphere-tracebehavior-api
- collection_type: open
  name: Config V1 Bucket TraceBehaviorConfig API
  slug: open-chronosphere-tracebehaviorconfig-api
- collection_type: open
  name: Config V1 Bucket TraceJaegerRemoteSamplingStrategy API
  slug: open-chronosphere-tracejaegerremotesamplingstrategy-api
- collection_type: open
  name: Config V1 Bucket TraceMetricsRule API
  slug: open-chronosphere-tracemetricsrule-api
- collection_type: open
  name: Config V1 Bucket TraceTailSamplingRules API
  slug: open-chronosphere-tracetailsamplingrules-api
- collection_type: open
  name: Config V1 API
  slug: open-chronosphere
common:
- group: commercial
  href: https://artifacts.apis.io/chronosphere/finops/chronosphere-finops.yml
  title: ''
  type: FinOps
  url: finops/chronosphere-finops.yml
- group: design
  href: https://artifacts.apis.io/chronosphere/rules/chronosphere-rules.yml
  title: ''
  type: Spectral
  url: rules/chronosphere-rules.yml
- group: design
  href: https://artifacts.apis.io/chronosphere/json-ld/chronosphere-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chronosphere-context.jsonld
- group: design
  href: https://artifacts.apis.io/chronosphere/vocabulary/chronosphere-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chronosphere-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/chronosphere/lifecycle/chronosphere-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/chronosphere-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/chronosphere/hosts/chronosphere-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chronosphere-hosts.yml
- group: other
  href: https://artifacts.apis.io/chronosphere/vendors/chronosphere-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chronosphere-vendors.yml
- group: other
  href: https://artifacts.apis.io/chronosphere/overlays/chronosphere-grafanadashboard-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chronosphere-grafanadashboard-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/chronosphere/overlays/chronosphere-notificationpolicy-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chronosphere-notificationpolicy-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/chronosphere/overlays/chronosphere-resourcepools-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chronosphere-resourcepools-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/chronosphere/overlays/chronosphere-serviceaccount-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chronosphere-serviceaccount-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/chronosphere/overlays/chronosphere-data-v1-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chronosphere-data-v1-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/chronosphere/overlays/chronosphere-state-v1-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chronosphere-state-v1-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/chronosphere/authentication/chronosphere-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chronosphere-authentication.yml
- group: other
  href: https://artifacts.apis.io/chronosphere/capabilities/chronosphere-capability-edges.yml
  title: Chronosphere Business Capability Map
  type: CapabilityMap
  url: capabilities/chronosphere-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/chronosphere/agentic-access/chronosphere-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chronosphere-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chronosphere/security/chronosphere-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/chronosphere-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/chronosphere/security/chronosphere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chronosphere-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chronosphereio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chronosphereio
- group: company
  title: ''
  type: Website
  url: https://chronosphere.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chronosphere.io
- group: build
  title: ''
  type: Integrations
  url: https://chronosphere.io/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.chronosphere.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://chronosphere.io/blog/
- group: build
  href: https://artifacts.apis.io/chronosphere/packages/chronosphere-packages.yml
  title: Chronosphere first-party packages and SDK currency
  type: Packages
  url: packages/chronosphere-packages.yml
- group: build
  href: https://artifacts.apis.io/chronosphere/packages/chronosphere-packages.yml
  title: ''
  type: SDKs
  url: packages/chronosphere-packages.yml
- group: build
  href: https://artifacts.apis.io/chronosphere/cli/chronosphere-cli.yml
  title: Chronoctl
  type: CLI
  url: cli/chronosphere-cli.yml
- group: agent
  href: https://artifacts.apis.io/chronosphere/well-known/chronosphere-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chronosphere-well-known.yml
- group: agent
  href: https://artifacts.apis.io/chronosphere/mcp/chronosphere-mcp.yml
  title: Chronosphere MCP server
  type: MCPServer
  url: mcp/chronosphere-mcp.yml
- group: build
  href: https://artifacts.apis.io/chronosphere/mcp/chronosphere-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/chronosphere-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/chronosphere/a2a/chronosphere-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/chronosphere-a2a.yml
- group: agent
  href: https://artifacts.apis.io/chronosphere/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/chronosphere/llms/chronosphere-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chronosphere-llms.txt
- group: design
  href: https://artifacts.apis.io/chronosphere/conformance/chronosphere-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chronosphere-conformance.yml
- group: auth
  href: https://artifacts.apis.io/chronosphere/security/chronosphere-trust-center.yml
  title: ''
  type: Compliance
  url: security/chronosphere-trust-center.yml
- group: design
  href: https://artifacts.apis.io/chronosphere/errors/chronosphere-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chronosphere-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chronosphere/lifecycle/chronosphere-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chronosphere-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/chronosphere/lifecycle/chronosphere-lifecycle.yml
  title: ''
  type: StatusPage
  url: lifecycle/chronosphere-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chronosphere/conventions/chronosphere-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chronosphere-conventions.yml
- group: design
  href: https://artifacts.apis.io/chronosphere/conventions/chronosphere-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chronosphere-conventions.yml
- group: design
  href: https://artifacts.apis.io/chronosphere/asyncapi/chronosphere-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/chronosphere-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/chronosphere/changelog/chronosphere-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chronosphere-changelog.yml
- group: design
  href: https://artifacts.apis.io/chronosphere/data-model/chronosphere-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chronosphere-data-model.yml
- group: docs
  href: https://artifacts.apis.io/chronosphere/json-schema/chronosphere-dashboard-schema.json
  title: Standard Dashboard Configuration schema
  type: JSONSchema
  url: json-schema/chronosphere-dashboard-schema.json
- group: commercial
  href: https://artifacts.apis.io/chronosphere/plans/chronosphere-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chronosphere-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chronosphere/rate-limits/chronosphere-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chronosphere-rate-limits.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.chronosphere.io/tooling/api-info/definition
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.chronosphere.io/tooling/api-info
- group: operate
  title: ''
  type: Support
  url: https://docs.chronosphere.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chronosphere.io/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://chronosphere.io/newsroom/
- group: company
  title: ''
  type: Careers
  url: https://chronosphere.io/careers/
- group: company
  title: ''
  type: Partners
  url: https://chronosphere.io/partners/
- group: other
  title: ''
  type: X
  url: https://x.com/chronosphereio
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@chronosphere-observability
- group: auth
  href: https://artifacts.apis.io/chronosphere/scopes/chronosphere-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chronosphere-scopes.yml
- group: operate
  title: ''
  type: Contact
  url: mailto:support@chronosphere.io
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.chronosphere.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.chronosphere.io/.well-known/skills/index.json
created: '2026-03-27'
description: 'Chronosphere is a cloud-native observability platform for controlling the cost and volume of telemetry data at scale, spanning metrics, logs, traces and change events. It ships an Observability Platform (dashboards, monitors, SLOs, differential diagnosis, PromQL querying and metrics shaping) and a Telemetry Pipeline built on Fluent Bit, acquired with Calyptia. Its APIs are per-tenant HTTP/JSON: a Config API for resources as code, a Data API for events, logs and traces, and a State API for usage and rule health, with Prometheus-compatible query endpoints, an open-source MCP server, a Terraform provider and the Chronoctl CLI. Palo Alto Networks completed its acquisition of Chronosphere in 2026.'
finops:
- has_sources: true
  method: derived
  name: Chronosphere Finops
  primary_unit: ''
  service_category: ''
  slug: chronosphere-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chronosphere.png
json_schemas:
- name: ConfigUnstableUpdateCommandCenterGroupBody
  property_count: 3
  slug: chronosphere-config-unstable-update-command-center-group-body
- name: ConfigUnstableUpdateDashboardBody
  property_count: 2
  slug: chronosphere-config-unstable-update-dashboard-body
- name: ConfigUnstableUpdateLinkTemplateBody
  property_count: 3
  slug: chronosphere-config-unstable-update-link-template-body
- name: ConfigUnstableUpdateNoopEntityBody
  property_count: 2
  slug: chronosphere-config-unstable-update-noop-entity-body
- name: ConfigUnstableUpdateNotebookBody
  property_count: 3
  slug: chronosphere-config-unstable-update-notebook-body
- name: ConfigUnstableUpdateObjectDiscoveryRuleBody
  property_count: 2
  slug: chronosphere-config-unstable-update-object-discovery-rule-body
- name: ConfigUnstableUpdateServiceBody
  property_count: 3
  slug: chronosphere-config-unstable-update-service-body
- name: ConfigUnstableUpdateTraceJaegerRemoteSamplingStrategyBody
  property_count: 3
  slug: chronosphere-config-unstable-update-trace-jaeger-remote-sampling-strategy-body
- name: ConfigV1UpdateAzureMetricsIntegrationBody
  property_count: 3
  slug: chronosphere-config-v1-update-azure-metrics-integration-body
- name: ConfigV1UpdateBucketBody
  property_count: 3
  slug: chronosphere-config-v1-update-bucket-body
- name: ConfigV1UpdateClassicDashboardBody
  property_count: 3
  slug: chronosphere-config-v1-update-classic-dashboard-body
- name: ConfigV1UpdateCollectionBody
  property_count: 3
  slug: chronosphere-config-v1-update-collection-body
- name: ConfigV1UpdateConsumptionBudgetBody
  property_count: 3
  slug: chronosphere-config-v1-update-consumption-budget-body
- name: ConfigV1UpdateDashboardBody
  property_count: 3
  slug: chronosphere-config-v1-update-dashboard-body
- name: ConfigV1UpdateDatasetBody
  property_count: 3
  slug: chronosphere-config-v1-update-dataset-body
- name: ConfigV1UpdateDerivedLabelBody
  property_count: 3
  slug: chronosphere-config-v1-update-derived-label-body
- name: ConfigV1UpdateDerivedMetricBody
  property_count: 3
  slug: chronosphere-config-v1-update-derived-metric-body
- name: ConfigV1UpdateDropRuleBody
  property_count: 3
  slug: chronosphere-config-v1-update-drop-rule-body
- name: ConfigV1UpdateGcpMetricsIntegrationBody
  property_count: 3
  slug: chronosphere-config-v1-update-gcp-metrics-integration-body
- name: ConfigV1UpdateLogRetentionConfigBody
  property_count: 3
  slug: chronosphere-config-v1-update-log-retention-config-body
- name: ConfigV1UpdateLogScaleActionBody
  property_count: 3
  slug: chronosphere-config-v1-update-log-scale-action-body
- name: ConfigV1UpdateLogScaleAlertBody
  property_count: 3
  slug: chronosphere-config-v1-update-log-scale-alert-body
- name: ConfigV1UpdateMappingRuleBody
  property_count: 3
  slug: chronosphere-config-v1-update-mapping-rule-body
- name: ConfigV1UpdateMonitorBody
  property_count: 3
  slug: chronosphere-config-v1-update-monitor-body
- name: ConfigV1UpdateMutingRuleBody
  property_count: 3
  slug: chronosphere-config-v1-update-muting-rule-body
- name: ConfigV1UpdateNotifierBody
  property_count: 3
  slug: chronosphere-config-v1-update-notifier-body
- name: ConfigV1UpdateRecordingRuleBody
  property_count: 3
  slug: chronosphere-config-v1-update-recording-rule-body
- name: ConfigV1UpdateRollupRuleBody
  property_count: 3
  slug: chronosphere-config-v1-update-rollup-rule-body
- name: ConfigV1UpdateSLOBody
  property_count: 3
  slug: chronosphere-config-v1-update-slobody
- name: ConfigV1UpdateTeamBody
  property_count: 3
  slug: chronosphere-config-v1-update-team-body
- name: ConfigV1UpdateTraceBehaviorBody
  property_count: 3
  slug: chronosphere-config-v1-update-trace-behavior-body
- name: ConfigV1UpdateTraceJaegerRemoteSamplingStrategyBody
  property_count: 3
  slug: chronosphere-config-v1-update-trace-jaeger-remote-sampling-strategy-body
- name: ConfigV1UpdateTraceMetricsRuleBody
  property_count: 3
  slug: chronosphere-config-v1-update-trace-metrics-rule-body
- name: configunstableCreateCommandCenterGroupRequest
  property_count: 2
  slug: chronosphere-configunstable-create-command-center-group-request
- name: configunstableCreateCommandCenterGroupResponse
  property_count: 1
  slug: chronosphere-configunstable-create-command-center-group-response
- name: configunstableCreateDashboardFromClassicRequest
  property_count: 5
  slug: chronosphere-configunstable-create-dashboard-from-classic-request
- name: configunstableCreateDashboardFromClassicResponse
  property_count: 2
  slug: chronosphere-configunstable-create-dashboard-from-classic-response
- name: configunstableCreateDashboardRequest
  property_count: 1
  slug: chronosphere-configunstable-create-dashboard-request
- name: configunstableCreateLinkTemplateRequest
  property_count: 2
  slug: chronosphere-configunstable-create-link-template-request
- name: configunstableCreateLinkTemplateResponse
  property_count: 1
  slug: chronosphere-configunstable-create-link-template-response
- name: configunstableCreateLogPrimaryKeyRequest
  property_count: 2
  slug: chronosphere-configunstable-create-log-primary-key-request
- name: configunstableCreateLogPrimaryKeyResponse
  property_count: 1
  slug: chronosphere-configunstable-create-log-primary-key-response
- name: configunstableCreateNoopEntityRequest
  property_count: 1
  slug: chronosphere-configunstable-create-noop-entity-request
- name: configunstableCreateNoopEntityResponse
  property_count: 1
  slug: chronosphere-configunstable-create-noop-entity-response
- name: configunstableCreateNotebookRequest
  property_count: 2
  slug: chronosphere-configunstable-create-notebook-request
- name: configunstableCreateNotebookResponse
  property_count: 1
  slug: chronosphere-configunstable-create-notebook-response
- name: configunstableCreateObjectDiscoveryRuleRequest
  property_count: 1
  slug: chronosphere-configunstable-create-object-discovery-rule-request
- name: configunstableCreateServiceRequest
  property_count: 2
  slug: chronosphere-configunstable-create-service-request
- name: configunstableCreateServiceResponse
  property_count: 1
  slug: chronosphere-configunstable-create-service-response
- name: configunstableCreateTraceJaegerRemoteSamplingStrategyRequest
  property_count: 2
  slug: chronosphere-configunstable-create-trace-jaeger-remote-sampling-strategy-request
- name: configunstableCreateTraceTailSamplingRulesRequest
  property_count: 2
  slug: chronosphere-configunstable-create-trace-tail-sampling-rules-request
- name: configunstableCreateTraceTailSamplingRulesResponse
  property_count: 1
  slug: chronosphere-configunstable-create-trace-tail-sampling-rules-response
- name: configunstableDeleteLogPrimaryKeyResponse
  property_count: 0
  slug: chronosphere-configunstable-delete-log-primary-key-response
- name: configunstableDeleteNoopEntityResponse
  property_count: 1
  slug: chronosphere-configunstable-delete-noop-entity-response
- name: configunstableListCommandCenterGroupsResponse
  property_count: 2
  slug: chronosphere-configunstable-list-command-center-groups-response
- name: configunstableListDashboardsResponse
  property_count: 2
  slug: chronosphere-configunstable-list-dashboards-response
- name: configunstableListLinkTemplatesResponse
  property_count: 2
  slug: chronosphere-configunstable-list-link-templates-response
- name: configunstableListLogPrimaryKeysResponse
  property_count: 2
  slug: chronosphere-configunstable-list-log-primary-keys-response
- name: configunstableListNotebooksResponse
  property_count: 2
  slug: chronosphere-configunstable-list-notebooks-response
- name: configunstableListObjectDiscoveryRulesResponse
  property_count: 2
  slug: chronosphere-configunstable-list-object-discovery-rules-response
- name: configunstableListServicesResponse
  property_count: 2
  slug: chronosphere-configunstable-list-services-response
- name: configunstableListTraceJaegerRemoteSamplingStrategiesResponse
  property_count: 2
  slug: chronosphere-configunstable-list-trace-jaeger-remote-sampling-strategies-response
- name: configunstableReadCommandCenterGroupResponse
  property_count: 1
  slug: chronosphere-configunstable-read-command-center-group-response
- name: configunstableReadLinkTemplateResponse
  property_count: 1
  slug: chronosphere-configunstable-read-link-template-response
- name: configunstableReadLogPrimaryKeyResponse
  property_count: 1
  slug: chronosphere-configunstable-read-log-primary-key-response
- name: configunstableReadNoopEntityResponse
  property_count: 1
  slug: chronosphere-configunstable-read-noop-entity-response
- name: configunstableReadNotebookResponse
  property_count: 1
  slug: chronosphere-configunstable-read-notebook-response
- name: configunstableReadServiceResponse
  property_count: 1
  slug: chronosphere-configunstable-read-service-response
- name: configunstableReadTraceTailSamplingRulesResponse
  property_count: 1
  slug: chronosphere-configunstable-read-trace-tail-sampling-rules-response
- name: configunstableUpdateCommandCenterGroupResponse
  property_count: 1
  slug: chronosphere-configunstable-update-command-center-group-response
- name: configunstableUpdateLinkTemplateResponse
  property_count: 1
  slug: chronosphere-configunstable-update-link-template-response
- name: configunstableUpdateNoopEntityResponse
  property_count: 1
  slug: chronosphere-configunstable-update-noop-entity-response
- name: configunstableUpdateNotebookResponse
  property_count: 1
  slug: chronosphere-configunstable-update-notebook-response
- name: configunstableUpdateTraceTailSamplingRulesRequest
  property_count: 3
  slug: chronosphere-configunstable-update-trace-tail-sampling-rules-request
- name: configv1CreateAzureMetricsIntegrationRequest
  property_count: 2
  slug: chronosphere-configv1-create-azure-metrics-integration-request
- name: configv1CreateAzureMetricsIntegrationResponse
  property_count: 1
  slug: chronosphere-configv1-create-azure-metrics-integration-response
- name: configv1CreateBucketRequest
  property_count: 2
  slug: chronosphere-configv1-create-bucket-request
- name: configv1CreateBucketResponse
  property_count: 1
  slug: chronosphere-configv1-create-bucket-response
- name: configv1CreateClassicDashboardRequest
  property_count: 2
  slug: chronosphere-configv1-create-classic-dashboard-request
- name: configv1CreateClassicDashboardResponse
  property_count: 1
  slug: chronosphere-configv1-create-classic-dashboard-response
- name: configv1CreateCollectionRequest
  property_count: 2
  slug: chronosphere-configv1-create-collection-request
- name: configv1CreateCollectionResponse
  property_count: 1
  slug: chronosphere-configv1-create-collection-response
- name: configv1CreateConsumptionBudgetRequest
  property_count: 2
  slug: chronosphere-configv1-create-consumption-budget-request
- name: configv1CreateConsumptionBudgetResponse
  property_count: 1
  slug: chronosphere-configv1-create-consumption-budget-response
- name: configv1CreateConsumptionConfigRequest
  property_count: 2
  slug: chronosphere-configv1-create-consumption-config-request
- name: configv1CreateConsumptionConfigResponse
  property_count: 1
  slug: chronosphere-configv1-create-consumption-config-response
- name: configv1CreateDashboardRequest
  property_count: 2
  slug: chronosphere-configv1-create-dashboard-request
- name: configv1CreateDatasetRequest
  property_count: 2
  slug: chronosphere-configv1-create-dataset-request
- name: configv1CreateDatasetResponse
  property_count: 1
  slug: chronosphere-configv1-create-dataset-response
- name: configv1CreateDerivedLabelRequest
  property_count: 2
  slug: chronosphere-configv1-create-derived-label-request
- name: configv1CreateDerivedLabelResponse
  property_count: 1
  slug: chronosphere-configv1-create-derived-label-response
- name: configv1CreateDerivedMetricRequest
  property_count: 2
  slug: chronosphere-configv1-create-derived-metric-request
- name: configv1CreateDerivedMetricResponse
  property_count: 1
  slug: chronosphere-configv1-create-derived-metric-response
- name: configv1CreateDropRuleRequest
  property_count: 2
  slug: chronosphere-configv1-create-drop-rule-request
- name: configv1CreateDropRuleResponse
  property_count: 1
  slug: chronosphere-configv1-create-drop-rule-response
- name: configv1CreateGcpMetricsIntegrationRequest
  property_count: 2
  slug: chronosphere-configv1-create-gcp-metrics-integration-request
- name: configv1CreateGcpMetricsIntegrationResponse
  property_count: 1
  slug: chronosphere-configv1-create-gcp-metrics-integration-response
- name: configv1CreateLogAllocationConfigRequest
  property_count: 2
  slug: chronosphere-configv1-create-log-allocation-config-request
- name: configv1CreateLogAllocationConfigResponse
  property_count: 1
  slug: chronosphere-configv1-create-log-allocation-config-response
- name: configv1CreateLogControlConfigRequest
  property_count: 2
  slug: chronosphere-configv1-create-log-control-config-request
- name: configv1CreateLogControlConfigResponse
  property_count: 1
  slug: chronosphere-configv1-create-log-control-config-response
- name: configv1CreateLogIngestConfigRequest
  property_count: 2
  slug: chronosphere-configv1-create-log-ingest-config-request
- name: configv1CreateLogIngestConfigResponse
  property_count: 1
  slug: chronosphere-configv1-create-log-ingest-config-response
- name: configv1CreateLogRetentionConfigRequest
  property_count: 2
  slug: chronosphere-configv1-create-log-retention-config-request
- name: configv1CreateLogRetentionConfigResponse
  property_count: 1
  slug: chronosphere-configv1-create-log-retention-config-response
- name: configv1CreateLogScaleActionRequest
  property_count: 2
  slug: chronosphere-configv1-create-log-scale-action-request
- name: configv1CreateLogScaleActionResponse
  property_count: 1
  slug: chronosphere-configv1-create-log-scale-action-response
- name: configv1CreateLogScaleAlertRequest
  property_count: 2
  slug: chronosphere-configv1-create-log-scale-alert-request
- name: configv1CreateLogScaleAlertResponse
  property_count: 1
  slug: chronosphere-configv1-create-log-scale-alert-response
- name: configv1CreateMappingRuleRequest
  property_count: 2
  slug: chronosphere-configv1-create-mapping-rule-request
- name: configv1CreateMappingRuleResponse
  property_count: 1
  slug: chronosphere-configv1-create-mapping-rule-response
- name: configv1CreateMonitorRequest
  property_count: 2
  slug: chronosphere-configv1-create-monitor-request
- name: configv1CreateMonitorResponse
  property_count: 1
  slug: chronosphere-configv1-create-monitor-response
- name: configv1CreateMutingRuleRequest
  property_count: 2
  slug: chronosphere-configv1-create-muting-rule-request
- name: configv1CreateMutingRuleResponse
  property_count: 1
  slug: chronosphere-configv1-create-muting-rule-response
- name: configv1CreateNotifierRequest
  property_count: 2
  slug: chronosphere-configv1-create-notifier-request
- name: configv1CreateNotifierResponse
  property_count: 1
  slug: chronosphere-configv1-create-notifier-response
- name: configv1CreateOtelMetricsIngestionRequest
  property_count: 2
  slug: chronosphere-configv1-create-otel-metrics-ingestion-request
- name: configv1CreateOtelMetricsIngestionResponse
  property_count: 1
  slug: chronosphere-configv1-create-otel-metrics-ingestion-response
- name: configv1CreateRecordingRuleRequest
  property_count: 2
  slug: chronosphere-configv1-create-recording-rule-request
- name: configv1CreateRecordingRuleResponse
  property_count: 1
  slug: chronosphere-configv1-create-recording-rule-response
- name: configv1CreateRollupRuleRequest
  property_count: 2
  slug: chronosphere-configv1-create-rollup-rule-request
- name: configv1CreateRollupRuleResponse
  property_count: 1
  slug: chronosphere-configv1-create-rollup-rule-response
- name: configv1CreateSLORequest
  property_count: 2
  slug: chronosphere-configv1-create-slorequest
- name: configv1CreateSLOResponse
  property_count: 1
  slug: chronosphere-configv1-create-sloresponse
- name: configv1CreateTeamRequest
  property_count: 2
  slug: chronosphere-configv1-create-team-request
- name: configv1CreateTeamResponse
  property_count: 1
  slug: chronosphere-configv1-create-team-response
- name: configv1CreateTraceBehaviorConfigRequest
  property_count: 2
  slug: chronosphere-configv1-create-trace-behavior-config-request
- name: configv1CreateTraceBehaviorConfigResponse
  property_count: 1
  slug: chronosphere-configv1-create-trace-behavior-config-response
- name: configv1CreateTraceBehaviorRequest
  property_count: 2
  slug: chronosphere-configv1-create-trace-behavior-request
- name: configv1CreateTraceBehaviorResponse
  property_count: 1
  slug: chronosphere-configv1-create-trace-behavior-response
- name: configv1CreateTraceJaegerRemoteSamplingStrategyRequest
  property_count: 2
  slug: chronosphere-configv1-create-trace-jaeger-remote-sampling-strategy-request
- name: configv1CreateTraceMetricsRuleRequest
  property_count: 2
  slug: chronosphere-configv1-create-trace-metrics-rule-request
- name: configv1CreateTraceMetricsRuleResponse
  property_count: 1
  slug: chronosphere-configv1-create-trace-metrics-rule-response
- name: configv1CreateTraceTailSamplingRulesRequest
  property_count: 2
  slug: chronosphere-configv1-create-trace-tail-sampling-rules-request
- name: configv1DeleteBucketResponse
  property_count: 1
  slug: chronosphere-configv1-delete-bucket-response
- name: configv1DeleteConsumptionConfigResponse
  property_count: 0
  slug: chronosphere-configv1-delete-consumption-config-response
- name: configv1DeleteLogAllocationConfigResponse
  property_count: 0
  slug: chronosphere-configv1-delete-log-allocation-config-response
- name: configv1DeleteLogControlConfigResponse
  property_count: 0
  slug: chronosphere-configv1-delete-log-control-config-response
- name: configv1DeleteLogIngestConfigResponse
  property_count: 0
  slug: chronosphere-configv1-delete-log-ingest-config-response
- name: configv1DeleteOtelMetricsIngestionResponse
  property_count: 0
  slug: chronosphere-configv1-delete-otel-metrics-ingestion-response
- name: configv1DeleteTraceBehaviorConfigResponse
  property_count: 0
  slug: chronosphere-configv1-delete-trace-behavior-config-response
- name: configv1ListAzureMetricsIntegrationsResponse
  property_count: 2
  slug: chronosphere-configv1-list-azure-metrics-integrations-response
- name: configv1ListBucketsResponse
  property_count: 2
  slug: chronosphere-configv1-list-buckets-response
- name: configv1ListClassicDashboardsResponse
  property_count: 2
  slug: chronosphere-configv1-list-classic-dashboards-response
- name: configv1ListCollectionsResponse
  property_count: 2
  slug: chronosphere-configv1-list-collections-response
- name: configv1ListConsumptionBudgetsResponse
  property_count: 2
  slug: chronosphere-configv1-list-consumption-budgets-response
- name: configv1ListDashboardsResponse
  property_count: 2
  slug: chronosphere-configv1-list-dashboards-response
- name: configv1ListDatasetsResponse
  property_count: 2
  slug: chronosphere-configv1-list-datasets-response
- name: configv1ListDerivedLabelsResponse
  property_count: 2
  slug: chronosphere-configv1-list-derived-labels-response
- name: configv1ListDerivedMetricsResponse
  property_count: 2
  slug: chronosphere-configv1-list-derived-metrics-response
- name: configv1ListDropRulesResponse
  property_count: 2
  slug: chronosphere-configv1-list-drop-rules-response
- name: configv1ListGcpMetricsIntegrationsResponse
  property_count: 2
  slug: chronosphere-configv1-list-gcp-metrics-integrations-response
- name: configv1ListLogRetentionConfigsResponse
  property_count: 2
  slug: chronosphere-configv1-list-log-retention-configs-response
- name: configv1ListLogScaleActionsResponse
  property_count: 2
  slug: chronosphere-configv1-list-log-scale-actions-response
- name: configv1ListLogScaleAlertsResponse
  property_count: 2
  slug: chronosphere-configv1-list-log-scale-alerts-response
- name: configv1ListMappingRulesResponse
  property_count: 2
  slug: chronosphere-configv1-list-mapping-rules-response
- name: configv1ListMonitorsResponse
  property_count: 2
  slug: chronosphere-configv1-list-monitors-response
- name: configv1ListMutingRulesResponse
  property_count: 2
  slug: chronosphere-configv1-list-muting-rules-response
- name: configv1ListNotifiersResponse
  property_count: 2
  slug: chronosphere-configv1-list-notifiers-response
- name: configv1ListRecordingRulesResponse
  property_count: 2
  slug: chronosphere-configv1-list-recording-rules-response
- name: configv1ListRollupRulesResponse
  property_count: 2
  slug: chronosphere-configv1-list-rollup-rules-response
- name: configv1ListServicesResponse
  property_count: 2
  slug: chronosphere-configv1-list-services-response
- name: configv1ListSLOsResponse
  property_count: 2
  slug: chronosphere-configv1-list-slos-response
- name: configv1ListTeamsResponse
  property_count: 2
  slug: chronosphere-configv1-list-teams-response
- name: configv1ListTraceBehaviorsResponse
  property_count: 2
  slug: chronosphere-configv1-list-trace-behaviors-response
- name: configv1ListTraceJaegerRemoteSamplingStrategiesResponse
  property_count: 2
  slug: chronosphere-configv1-list-trace-jaeger-remote-sampling-strategies-response
- name: configv1ListTraceMetricsRulesResponse
  property_count: 2
  slug: chronosphere-configv1-list-trace-metrics-rules-response
- name: configv1ReadAzureMetricsIntegrationResponse
  property_count: 1
  slug: chronosphere-configv1-read-azure-metrics-integration-response
- name: configv1ReadBucketResponse
  property_count: 1
  slug: chronosphere-configv1-read-bucket-response
- name: configv1ReadClassicDashboardResponse
  property_count: 1
  slug: chronosphere-configv1-read-classic-dashboard-response
- name: configv1ReadCollectionResponse
  property_count: 1
  slug: chronosphere-configv1-read-collection-response
- name: configv1ReadConsumptionBudgetResponse
  property_count: 1
  slug: chronosphere-configv1-read-consumption-budget-response
- name: configv1ReadConsumptionConfigResponse
  property_count: 1
  slug: chronosphere-configv1-read-consumption-config-response
- name: configv1ReadDatasetResponse
  property_count: 1
  slug: chronosphere-configv1-read-dataset-response
- name: configv1ReadDerivedLabelResponse
  property_count: 1
  slug: chronosphere-configv1-read-derived-label-response
- name: configv1ReadDerivedMetricResponse
  property_count: 1
  slug: chronosphere-configv1-read-derived-metric-response
- name: configv1ReadDropRuleResponse
  property_count: 1
  slug: chronosphere-configv1-read-drop-rule-response
- name: configv1ReadGcpMetricsIntegrationResponse
  property_count: 1
  slug: chronosphere-configv1-read-gcp-metrics-integration-response
- name: configv1ReadLogAllocationConfigResponse
  property_count: 1
  slug: chronosphere-configv1-read-log-allocation-config-response
- name: configv1ReadLogControlConfigResponse
  property_count: 1
  slug: chronosphere-configv1-read-log-control-config-response
- name: configv1ReadLogIngestConfigResponse
  property_count: 1
  slug: chronosphere-configv1-read-log-ingest-config-response
- name: configv1ReadLogRetentionConfigResponse
  property_count: 1
  slug: chronosphere-configv1-read-log-retention-config-response
- name: configv1ReadLogScaleActionResponse
  property_count: 1
  slug: chronosphere-configv1-read-log-scale-action-response
- name: configv1ReadLogScaleAlertResponse
  property_count: 1
  slug: chronosphere-configv1-read-log-scale-alert-response
- name: configv1ReadMappingRuleResponse
  property_count: 1
  slug: chronosphere-configv1-read-mapping-rule-response
- name: configv1ReadMonitorResponse
  property_count: 1
  slug: chronosphere-configv1-read-monitor-response
- name: configv1ReadMutingRuleResponse
  property_count: 1
  slug: chronosphere-configv1-read-muting-rule-response
- name: configv1ReadNotifierResponse
  property_count: 1
  slug: chronosphere-configv1-read-notifier-response
- name: configv1ReadOtelMetricsIngestionResponse
  property_count: 1
  slug: chronosphere-configv1-read-otel-metrics-ingestion-response
- name: configv1ReadRecordingRuleResponse
  property_count: 1
  slug: chronosphere-configv1-read-recording-rule-response
- name: configv1ReadRollupRuleResponse
  property_count: 1
  slug: chronosphere-configv1-read-rollup-rule-response
- name: configv1ReadSLOResponse
  property_count: 1
  slug: chronosphere-configv1-read-sloresponse
- name: configv1ReadTeamResponse
  property_count: 1
  slug: chronosphere-configv1-read-team-response
- name: configv1ReadTraceBehaviorConfigResponse
  property_count: 1
  slug: chronosphere-configv1-read-trace-behavior-config-response
- name: configv1ReadTraceBehaviorResponse
  property_count: 1
  slug: chronosphere-configv1-read-trace-behavior-response
- name: configv1ReadTraceMetricsRuleResponse
  property_count: 1
  slug: chronosphere-configv1-read-trace-metrics-rule-response
- name: configv1UpdateAzureMetricsIntegrationResponse
  property_count: 1
  slug: chronosphere-configv1-update-azure-metrics-integration-response
- name: configv1UpdateClassicDashboardResponse
  property_count: 1
  slug: chronosphere-configv1-update-classic-dashboard-response
- name: configv1UpdateCollectionResponse
  property_count: 1
  slug: chronosphere-configv1-update-collection-response
- name: configv1UpdateConsumptionBudgetResponse
  property_count: 1
  slug: chronosphere-configv1-update-consumption-budget-response
- name: configv1UpdateConsumptionConfigRequest
  property_count: 3
  slug: chronosphere-configv1-update-consumption-config-request
- name: configv1UpdateConsumptionConfigResponse
  property_count: 1
  slug: chronosphere-configv1-update-consumption-config-response
- name: configv1UpdateDatasetResponse
  property_count: 1
  slug: chronosphere-configv1-update-dataset-response
- name: configv1UpdateDerivedLabelResponse
  property_count: 1
  slug: chronosphere-configv1-update-derived-label-response
- name: configv1UpdateDerivedMetricResponse
  property_count: 1
  slug: chronosphere-configv1-update-derived-metric-response
- name: configv1UpdateDropRuleResponse
  property_count: 1
  slug: chronosphere-configv1-update-drop-rule-response
- name: configv1UpdateGcpMetricsIntegrationResponse
  property_count: 1
  slug: chronosphere-configv1-update-gcp-metrics-integration-response
- name: configv1UpdateLogAllocationConfigRequest
  property_count: 3
  slug: chronosphere-configv1-update-log-allocation-config-request
- name: configv1UpdateLogAllocationConfigResponse
  property_count: 1
  slug: chronosphere-configv1-update-log-allocation-config-response
- name: configv1UpdateLogControlConfigRequest
  property_count: 3
  slug: chronosphere-configv1-update-log-control-config-request
- name: configv1UpdateLogControlConfigResponse
  property_count: 1
  slug: chronosphere-configv1-update-log-control-config-response
- name: configv1UpdateLogIngestConfigRequest
  property_count: 3
  slug: chronosphere-configv1-update-log-ingest-config-request
- name: configv1UpdateLogIngestConfigResponse
  property_count: 1
  slug: chronosphere-configv1-update-log-ingest-config-response
- name: configv1UpdateLogRetentionConfigResponse
  property_count: 1
  slug: chronosphere-configv1-update-log-retention-config-response
- name: configv1UpdateLogScaleActionResponse
  property_count: 1
  slug: chronosphere-configv1-update-log-scale-action-response
- name: configv1UpdateLogScaleAlertResponse
  property_count: 1
  slug: chronosphere-configv1-update-log-scale-alert-response
- name: configv1UpdateMappingRuleResponse
  property_count: 1
  slug: chronosphere-configv1-update-mapping-rule-response
- name: configv1UpdateMonitorResponse
  property_count: 1
  slug: chronosphere-configv1-update-monitor-response
- name: configv1UpdateMutingRuleResponse
  property_count: 1
  slug: chronosphere-configv1-update-muting-rule-response
- name: configv1UpdateNotifierResponse
  property_count: 1
  slug: chronosphere-configv1-update-notifier-response
- name: configv1UpdateOtelMetricsIngestionRequest
  property_count: 3
  slug: chronosphere-configv1-update-otel-metrics-ingestion-request
- name: configv1UpdateOtelMetricsIngestionResponse
  property_count: 1
  slug: chronosphere-configv1-update-otel-metrics-ingestion-response
- name: configv1UpdateRecordingRuleResponse
  property_count: 1
  slug: chronosphere-configv1-update-recording-rule-response
- name: configv1UpdateRollupRuleResponse
  property_count: 1
  slug: chronosphere-configv1-update-rollup-rule-response
- name: configv1UpdateSLOResponse
  property_count: 1
  slug: chronosphere-configv1-update-sloresponse
- name: configv1UpdateTeamResponse
  property_count: 1
  slug: chronosphere-configv1-update-team-response
- name: configv1UpdateTraceBehaviorConfigRequest
  property_count: 3
  slug: chronosphere-configv1-update-trace-behavior-config-request
- name: configv1UpdateTraceBehaviorConfigResponse
  property_count: 1
  slug: chronosphere-configv1-update-trace-behavior-config-response
- name: configv1UpdateTraceBehaviorResponse
  property_count: 1
  slug: chronosphere-configv1-update-trace-behavior-response
- name: configv1UpdateTraceMetricsRuleResponse
  property_count: 1
  slug: chronosphere-configv1-update-trace-metrics-rule-response
- name: configv1UpdateTraceTailSamplingRulesRequest
  property_count: 3
  slug: chronosphere-configv1-update-trace-tail-sampling-rules-request
- name: Chronosphere Dashboard
  property_count: 0
  slug: chronosphere-dashboard
- name: DataV1PutPanelAnnotationBody
  property_count: 3
  slug: chronosphere-data-v1-put-panel-annotation-body
- name: datav1CreatePanelAnnotationRequest
  property_count: 5
  slug: chronosphere-datav1-create-panel-annotation-request
- name: datav1ListTracesRequest
  property_count: 7
  slug: chronosphere-datav1-list-traces-request
- name: datav1PanelAnnotationResponse
  property_count: 7
  slug: chronosphere-datav1-panel-annotation-response
- name: datav1QueryLogsRangeResponse
  property_count: 3
  slug: chronosphere-datav1-query-logs-range-response
- name: datav1ReadMetricMetadataResponse
  property_count: 1
  slug: chronosphere-datav1-read-metric-metadata-response
- name: statev1ListMetricUsagesByLabelNameResponse
  property_count: 2
  slug: chronosphere-statev1-list-metric-usages-by-label-name-response
- name: statev1ListMetricUsagesByMetricNameResponse
  property_count: 2
  slug: chronosphere-statev1-list-metric-usages-by-metric-name-response
jsonld:
- class_count: 120
  name: Chronosphere Context
  property_count: 103
  slug: chronosphere-context
layout: provider
mcp_servers:
- description: Chronosphere ships two Model Context Protocol surfaces. The product MCP server exposes the Observability Platform itself — metrics, logs, traces, events, monitor status and the Config API — and is rea
  name: Chronosphere MCP server
  slug: chronosphere-mcp-server
modified: '2026-08-29'
name: Chronosphere
nav: Providers
network: true
overview: 'Chronosphere publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 57 APIs, including Bucket API, ClassicDashboard API, Collection API, and 54 more. Tagged areas include Observability, AIOps, Monitoring, Metrics, and Logging.


  The Chronosphere catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Chronosphere''s developer surface includes authentication, documentation, engineering blog, CLI, changelog, API reference, getting-started guide, and 53 more developer resources.'
plans:
- name: Chronosphere Plans Pricing
  plan_count: 0
  slug: chronosphere-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Chronosphere Rate Limits
  slug: chronosphere-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Chronosphere API Rules
  rule_count: 11
  severity_counts:
    error: 7
    hint: 0
    info: 2
    warn: 2
  slug: chronosphere-rules
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 57.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.67
  coverage:
    artifact_dirs: 44
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 35.6
    contract_quality: 72.5
    developer_ergonomics: 69.8
    discoverability: 66.7
    operational_transparency: 76.2
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 77.2
      derived: 0
      marker_coverage: 86.0
      total: 57
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/chronosphere/chronosphere-2026-06-20T174330.png
security:
- kind: authentication
  name: Chronosphere Authentication
  slug: chronosphere-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Chronosphere Domain Security
  slug: chronosphere-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Chronosphere Trust Center
  slug: chronosphere-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
skill_count: 4
skills:
- name: chronosphere-alerting-setup
  slug: chronosphere-alerting-setup
  url: https://artifacts.apis.io/chronosphere/skills/chronosphere-alerting-setup.md
- name: chronosphere-metrics-cost-control
  slug: chronosphere-metrics-cost-control
  url: https://artifacts.apis.io/chronosphere/skills/chronosphere-metrics-cost-control.md
- name: Chronosphere
  slug: chronosphere-observability-platform
  url: https://artifacts.apis.io/chronosphere/skills/chronosphere-observability-platform.md
- name: chronosphere-safe-config-change
  slug: chronosphere-safe-config-change
  url: https://artifacts.apis.io/chronosphere/skills/chronosphere-safe-config-change.md
slug: chronosphere
tags:
- Observability
- AIOps
- Monitoring
- Metrics
- Logging
- Distributed Tracing
- Telemetry
- OpenTelemetry
- Prometheus
- Alerting
- SLO
- Infrastructure as Code
- MCP
- A2A
website: https://chronosphere.io
---
