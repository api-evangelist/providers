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
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 210
  human_in_the_loop: 9
  name: Amazon CloudWatch Agentic Access
  operation_count: 310
  slug: amazon-cloudwatch-agentic-access
  summary_line: 310 operations · 210 acting · 9 human-in-the-loop
api_count: 48
apis:
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for creating, describing, and deleting metric alarms
  name: Amazon CloudWatch Alarms API
  phrasing_intents:
  - id: DeleteAlarms
    intent: Delete CloudWatch alarms
    question: How do I delete several CloudWatch alarms at once?
  - id: DescribeAlarms
    intent: Describe CloudWatch alarms
    question: Which alarms are in a particular state, like OK or ALARM?
  - id: DescribeAlarmsForMetric
    intent: List alarms for a metric
    question: Which alarms are watching a specific metric in CloudWatch?
  - id: PutMetricAlarm
    intent: Create or update a metric alarm
    question: How do I create a CloudWatch alarm that triggers when a metric crosses a threshold?
  phrasing_ops: 4
  slug: amazon-cloudwatch-alarms-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for creating, retrieving, and listing CloudWatch dashboards
  name: Amazon CloudWatch Dashboards API
  phrasing_intents:
  - id: DeleteDashboards
    intent: Delete CloudWatch dashboards
    question: How do I delete several CloudWatch dashboards at once?
  - id: GetDashboard
    intent: Get a CloudWatch dashboard
    question: How do I see the JSON definition of a CloudWatch dashboard?
  - id: ListDashboards
    intent: List CloudWatch dashboards
    question: Which CloudWatch dashboards exist in my account?
  - id: PutDashboard
    intent: Create or replace a CloudWatch dashboard
    question: How do I create a dashboard in CloudWatch?
  phrasing_ops: 4
  slug: amazon-cloudwatch-dashboards-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for publishing, retrieving, and listing CloudWatch metrics
  name: Amazon CloudWatch Metrics API
  phrasing_intents:
  - id: ListMetrics
    intent: List CloudWatch metrics
    question: Which metrics are available in a CloudWatch namespace?
  - id: BatchCreateRumMetricDefinitions
    intent: Send RUM metrics to a destination
    question: How do I send extended RUM metrics to Evidently?
  - id: BatchDeleteRumMetricDefinitions
    intent: Stop sending RUM metrics to a destination
    question: How do I stop a RUM app monitor from sending certain metrics to Evidently?
  - id: BatchGetRumMetricDefinitions
    intent: Get RUM app monitor metrics
    question: What metrics is my RUM app monitor sending to a destination?
  - id: UpdateRumMetricDefinition
    intent: Update a RUM metric definition
    question: How do I change the dimensions of an existing RUM metric?
  - id: GetMetricData
    intent: Get aggregated metric data
    question: How do I get aggregated metric values over a time range?
  - id: PutMetricData
    intent: Publish custom metric data
    question: How do I publish custom metric data to CloudWatch?
  - id: GetMetricStatistics
    intent: Get statistics for a metric
    question: What is the average value of a metric over a period?
  phrasing_ops: 8
  slug: amazon-cloudwatch-metrics-api
- description: Query API for publishing and retrieving metrics, managing alarms, and configuring dashboards in Amazon CloudWatch. Requests are authenticated with AWS Signature Version 4 (SigV4) using AWS access keys
  name: Amazon CloudWatch API
  slug: monitoring-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Amazon CloudWatch API API from Amazon CloudWatch — 1 operation(s) for amazon cloudwatch api.
  name: Amazon CloudWatch Amazon CloudWatch API
  phrasing_intents:
  - id: AssociateDatasetKmsKey
    intent: Encrypt a dataset with a customer KMS key
    question: How do I encrypt data published to a dataset with my own KMS key?
  - id: DisassociateDatasetKmsKey
    intent: Stop encrypting a dataset with a KMS key
    question: How do I stop encrypting a dataset with my KMS key?
  - id: DescribeAlarmContributors
    intent: List time series contributing to an alarm
    question: Which time series are currently contributing to an alarm's ALARM state?
  - id: DescribeAlarmHistory
    intent: Get an alarm's history
    question: What has happened with an alarm over time?
  - id: DisableAlarmActions
    intent: Disable actions on alarms
    question: How do I stop alarm actions from running when an alarm fires?
  - id: EnableAlarmActions
    intent: Re-enable actions on alarms
    question: How do I turn alarm actions back on?
  - id: GetDataset
    intent: Get a dataset's encryption key
    question: Which KMS key is a dataset currently encrypted with?
  - id: GetInsightRuleReport
    intent: Get contributor data for a log insight rule
    question: How many unique contributors does a log insight rule have?
  phrasing_ops: 28
  slug: amazon-cloudwatch-amazon-cloudwatch-api-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Alarm Mute Rule API from Amazon CloudWatch — 4 operation(s) for cloudwatch alarm mute rule.
  name: Amazon CloudWatch Cloudwatch Alarm Mute Rule API
  phrasing_intents:
  - id: DeleteAlarmMuteRule
    intent: Delete an alarm mute rule
    question: How do I stop a scheduled alarm mute rule from muting alarms?
  - id: GetAlarmMuteRule
    intent: Get an alarm mute rule's details
    question: What alarms does a given mute rule target and when does it expire?
  - id: ListAlarmMuteRules
    intent: List alarm mute rules
    question: Which alarm mute rules are currently active in my account?
  - id: PutAlarmMuteRule
    intent: Create or update an alarm mute rule
    question: How do I mute alarm actions during a maintenance window?
  phrasing_ops: 4
  slug: amazon-cloudwatch-alarm-mute-rule-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Anomaly Detector API from Amazon CloudWatch — 3 operation(s) for cloudwatch anomaly detector.
  name: Amazon CloudWatch Cloudwatch Anomaly Detector API
  phrasing_intents:
  - id: DeleteAnomalyDetector
    intent: Delete an anomaly detection model
    question: How do I remove an anomaly detection model I no longer use?
  - id: DescribeAnomalyDetectors
    intent: List anomaly detection models
    question: Which anomaly detection models exist in my account?
  - id: PutAnomalyDetector
    intent: Create an anomaly detection model
    question: How do I get CloudWatch to show a band of expected values for a metric?
  phrasing_ops: 3
  slug: amazon-cloudwatch-anomaly-detector-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Insight Rule API from Amazon CloudWatch — 5 operation(s) for cloudwatch insight rule.
  name: Amazon CloudWatch Cloudwatch Insight Rule API
  phrasing_intents:
  - id: DeleteInsightRules
    intent: Delete Contributor Insights rules
    question: How do I permanently delete a Contributor Insights rule?
  - id: DescribeInsightRules
    intent: List Contributor Insights rules
    question: Which Contributor Insights rules exist in my account?
  - id: DisableInsightRules
    intent: Disable Contributor Insights rules
    question: How do I stop Contributor Insights rules from analyzing logs?
  - id: EnableInsightRules
    intent: Enable Contributor Insights rules
    question: How do I start Contributor Insights rules analyzing logs again?
  - id: PutInsightRule
    intent: Create a Contributor Insights rule
    question: How do I create a rule that analyzes log events for contributors?
  phrasing_ops: 5
  slug: amazon-cloudwatch-insight-rule-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Metric Stream API from Amazon CloudWatch — 6 operation(s) for cloudwatch metric stream.
  name: Amazon CloudWatch Cloudwatch Metric Stream API
  phrasing_intents:
  - id: DeleteMetricStream
    intent: Delete a metric stream
    question: How do I permanently delete a metric stream?
  - id: GetMetricStream
    intent: Get a metric stream
    question: What are the settings of a metric stream?
  - id: ListMetricStreams
    intent: List metric streams
    question: Which metric streams exist in my account?
  - id: PutMetricStream
    intent: Create or update a metric stream
    question: How do I stream my CloudWatch metrics to a Kinesis Firehose delivery stream?
  - id: StartMetricStreams
    intent: Start streaming metrics for metric streams
    question: How do I start streaming metrics for several metric streams at once?
  - id: StopMetricStreams
    intent: Stop streaming metrics for metric streams
    question: How do I pause metric streaming for several metric streams?
  phrasing_ops: 6
  slug: amazon-cloudwatch-metric-stream-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch O Tel Enrichment API from Amazon CloudWatch — 4 operation(s) for cloudwatch o tel enrichment.
  name: Amazon CloudWatch Cloudwatch O Tel Enrichment API
  phrasing_intents:
  - id: GetOTelEnrichment
    intent: Check vended metric enrichment status
    question: Are my CloudWatch vended metrics currently enriched with resource ARN and tag labels?
  - id: StartOTelEnrichment
    intent: Enable OTel metric enrichment
    question: How do I turn on PromQL access for CloudWatch vended metrics?
  - id: StopOTelEnrichment
    intent: Disable vended metric enrichment
    question: How do I stop PromQL access for vended metrics?
  - id: UpdateOTelEnrichment
    intent: Replace OTel enrichment filters
    question: How do I change which metrics are enriched without restarting?
  phrasing_ops: 4
  slug: amazon-cloudwatch-o-tel-enrichment-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Resource Metrics Configuration API from Amazon CloudWatch — 4 operation(s) for cloudwatch resource metrics configuration.
  name: Amazon CloudWatch Cloudwatch Resource Metrics Configuration API
  phrasing_intents:
  - id: CreateResourceMetricsConfiguration
    intent: Enable detailed metrics for a resource
    question: How do I get detailed metrics for an EC2 instance or RDS instance?
  - id: DeleteResourceMetricsConfiguration
    intent: Disable detailed metrics for a resource
    question: How do I stop CloudWatch from collecting detailed metrics for a resource?
  - id: GetResourceMetricsConfiguration
    intent: Get a resource's detailed metrics configuration
    question: Which metrics are currently being collected for a resource?
  - id: UpdateResourceMetricsConfiguration
    intent: Change which metrics a resource sends
    question: How do I change which metrics CloudWatch collects for a resource?
  phrasing_ops: 4
  slug: amazon-cloudwatch-resource-metrics-configuration-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Account Policy API from Amazon CloudWatch — 3 operation(s) for cloudwatch account policy.
  name: Amazon CloudWatch Cloudwatch Account Policy API
  phrasing_intents:
  - id: DeleteAccountPolicy
    intent: Delete an account-wide log policy
    question: How do I stop a data protection or retention policy applying across my whole account?
  - id: DescribeAccountPolicies
    intent: List account-wide log policies
    question: Which data protection and retention policies are set at the account level?
  - id: PutAccountPolicy
    intent: Create an account-wide log policy
    question: How do I apply a retention policy across every log group in my account?
  phrasing_ops: 3
  slug: amazon-cloudwatch-account-policy-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Application API from Amazon CloudWatch — 5 operation(s) for cloudwatch application.
  name: Amazon CloudWatch Cloudwatch Application API
  phrasing_intents:
  - id: CreateApplication
    intent: Create an Application Insights application
    question: How do I create an Application Insights application from a resource group?
  - id: DeleteApplication
    intent: Remove an Application Insights application
    question: How do I stop monitoring an application without deleting it?
  - id: DescribeApplication
    intent: Describe an Application Insights application
    question: What are the settings of an Application Insights application?
  - id: ListApplications
    intent: List monitored Application Insights applications
    question: Which applications am I monitoring with Application Insights?
  - id: UpdateApplication
    intent: Update an Application Insights application
    question: How do I change the OpsCenter setting on an existing application?
  phrasing_ops: 5
  slug: amazon-cloudwatch-application-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Appmonitor API from Amazon CloudWatch — 2 operation(s) for cloudwatch appmonitor.
  name: Amazon CloudWatch Cloudwatch Appmonitor API
  phrasing_intents:
  - id: PutRumEvents
    intent: Send RUM telemetry events for a session
    question: How do I send browser performance telemetry from my web app to CloudWatch RUM?
  - id: CreateAppMonitor
    intent: Create a RUM app monitor
    question: How do I start collecting browser performance telemetry for my web app?
  - id: GetAppMonitor
    intent: Get a RUM app monitor's configuration
    question: What domains and settings does a specific RUM app monitor use?
  - id: UpdateAppMonitor
    intent: Update a RUM app monitor's settings
    question: How do I change the domains a RUM app monitor watches?
  - id: DeleteAppMonitor
    intent: Delete a RUM app monitor
    question: How do I stop RUM telemetry collection for an app monitor?
  - id: ListAppMonitors
    intent: List RUM app monitors
    question: Which RUM app monitors exist in my account?
  phrasing_ops: 6
  slug: amazon-cloudwatch-appmonitor-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Canary API from Amazon CloudWatch — 2 operation(s) for cloudwatch canary.
  name: Amazon CloudWatch Cloudwatch Canary API
  phrasing_intents:
  - id: CreateCanary
    intent: Create a canary
    question: How do I set up a canary to monitor my website's availability and latency?
  - id: DeleteCanary
    intent: Delete a canary
    question: How do I permanently delete a canary?
  - id: GetCanary
    intent: Get a canary's details
    question: What is the schedule and role of a specific canary?
  - id: UpdateCanary
    intent: Update a canary's configuration
    question: How do I change a canary's schedule or runtime version?
  - id: DescribeCanaries
    intent: List canaries
    question: Which canaries exist in my account?
  - id: DescribeCanariesLastRun
    intent: Get each canary's most recent run
    question: What was the result of each canary's most recent run?
  phrasing_ops: 6
  slug: amazon-cloudwatch-canary-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Component API from Amazon CloudWatch — 5 operation(s) for cloudwatch component.
  name: Amazon CloudWatch Cloudwatch Component API
  phrasing_intents:
  - id: CreateComponent
    intent: Create a custom component
    question: How do I group standalone instances into a custom component?
  - id: DeleteComponent
    intent: Ungroup a custom component
    question: What happens to monitors when I ungroup a component?
  - id: DescribeComponent
    intent: Describe a custom component
    question: Which resources belong to a custom component?
  - id: ListComponents
    intent: List components of an application
    question: What auto-grouped, standalone and custom components exist for my application?
  - id: UpdateComponent
    intent: Rename or reassign a custom component
    question: Can I rename a custom component?
  phrasing_ops: 5
  slug: amazon-cloudwatch-component-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Data Protection Policy API from Amazon CloudWatch — 3 operation(s) for cloudwatch data protection policy.
  name: Amazon CloudWatch Cloudwatch Data Protection Policy API
  phrasing_intents:
  - id: DeleteDataProtectionPolicy
    intent: Delete a log group's data protection policy
    question: How do I remove the data protection policy from a log group?
  - id: GetDataProtectionPolicy
    intent: Get a log group's data protection policy
    question: What data protection policy is applied to a log group?
  - id: PutDataProtectionPolicy
    intent: Create a log group data protection policy
    question: How do I mask sensitive data in a log group by setting a data protection policy?
  phrasing_ops: 3
  slug: amazon-cloudwatch-data-protection-policy-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Delivery API from Amazon CloudWatch — 4 operation(s) for cloudwatch delivery.
  name: Amazon CloudWatch Cloudwatch Delivery API
  phrasing_intents:
  - id: CreateDelivery
    intent: Create a log delivery connection
    question: How do I send logs from a service to a destination with log delivery?
  - id: DeleteDelivery
    intent: Delete a log delivery connection
    question: How do I stop logs going from a source to a destination without deleting either?
  - id: DescribeDeliveries
    intent: List log delivery connections
    question: Which log deliveries exist in my account?
  - id: GetDelivery
    intent: Get one log delivery connection
    question: What source and destination does a specific delivery use?
  phrasing_ops: 4
  slug: amazon-cloudwatch-delivery-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Delivery Destination API from Amazon CloudWatch — 4 operation(s) for cloudwatch delivery destination.
  name: Amazon CloudWatch Cloudwatch Delivery Destination API
  phrasing_intents:
  - id: DeleteDeliveryDestination
    intent: Delete a delivery destination
    question: How do I remove a delivery destination that no deliveries use?
  - id: DescribeDeliveryDestinations
    intent: List delivery destinations
    question: Which delivery destinations exist in my account?
  - id: GetDeliveryDestination
    intent: Get a delivery destination
    question: What configuration does one delivery destination have?
  - id: PutDeliveryDestination
    intent: Create or update a delivery destination
    question: How do I send logs to an S3 bucket through a delivery destination?
  phrasing_ops: 4
  slug: amazon-cloudwatch-delivery-destination-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Delivery Destination Policy API from Amazon CloudWatch — 3 operation(s) for cloudwatch delivery destination policy.
  name: Amazon CloudWatch Cloudwatch Delivery Destination Policy API
  phrasing_intents:
  - id: DeleteDeliveryDestinationPolicy
    intent: Delete a delivery destination policy
    question: How do I revoke the policy on a delivery destination?
  - id: GetDeliveryDestinationPolicy
    intent: Get a delivery destination policy
    question: What policy is assigned to a delivery destination?
  - id: PutDeliveryDestinationPolicy
    intent: Assign an IAM policy to a delivery destination
    question: How do I allow CloudWatch Logs to deliver logs to a destination in my account?
  phrasing_ops: 3
  slug: amazon-cloudwatch-delivery-destination-policy-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Delivery Source API from Amazon CloudWatch — 4 operation(s) for cloudwatch delivery source.
  name: Amazon CloudWatch Cloudwatch Delivery Source API
  phrasing_intents:
  - id: DeleteDeliverySource
    intent: Delete a delivery source
    question: How do I remove a delivery source that is no longer used?
  - id: DescribeDeliverySources
    intent: List delivery sources
    question: Which delivery sources have I created?
  - id: GetDeliverySource
    intent: Get a delivery source
    question: What configuration does one delivery source have?
  - id: PutDeliverySource
    intent: Create or update a delivery source
    question: How do I start sending logs from a resource to a destination?
  phrasing_ops: 4
  slug: amazon-cloudwatch-delivery-source-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Destination API from Amazon CloudWatch — 3 operation(s) for cloudwatch destination.
  name: Amazon CloudWatch Cloudwatch Destination API
  phrasing_intents:
  - id: DeleteDestination
    intent: Delete a log destination
    question: How do I stop subscription filters from publishing to a destination?
  - id: DescribeDestinations
    intent: List log destinations
    question: Which destinations do I have set up for cross-account log delivery?
  - id: PutDestination
    intent: Create or update a log destination
    question: How do I create a destination that forwards logs to a Kinesis stream?
  phrasing_ops: 3
  slug: amazon-cloudwatch-destination-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Export Task API from Amazon CloudWatch — 3 operation(s) for cloudwatch export task.
  name: Amazon CloudWatch Cloudwatch Export Task API
  phrasing_intents:
  - id: CancelExportTask
    intent: Cancel an export task
    question: How do I stop a log export task that's still running?
  - id: CreateExportTask
    intent: Export log data to S3
    question: How do I export log data from a log group to an S3 bucket?
  - id: DescribeExportTasks
    intent: List log export tasks
    question: Which log export tasks have I created?
  phrasing_ops: 3
  slug: amazon-cloudwatch-export-task-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Group API from Amazon CloudWatch — 2 operation(s) for cloudwatch group.
  name: Amazon CloudWatch Cloudwatch Group API
  phrasing_intents:
  - id: CreateGroup
    intent: Create a canary group
    question: How do I group canaries together so I can view their run results as a set?
  - id: DeleteGroup
    intent: Delete a canary group
    question: How do I delete a canary group?
  - id: GetGroup
    intent: Get a canary group
    question: What are the details of a canary group?
  - id: ListAssociatedGroups
    intent: List groups a canary belongs to
    question: Which groups is a given canary associated with?
  - id: ListGroups
    intent: List all canary groups
    question: What groups exist in my account?
  phrasing_ops: 5
  slug: amazon-cloudwatch-group-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Import Task API from Amazon CloudWatch — 3 operation(s) for cloudwatch import task.
  name: Amazon CloudWatch Cloudwatch Import Task API
  phrasing_intents:
  - id: CancelImportTask
    intent: Cancel a CloudWatch Logs import task
    question: How do I stop a CloudWatch Logs import task that is still importing?
  - id: CreateImportTask
    intent: Import data from a CloudTrail Lake Event Data Store
    question: How do I import CloudTrail Lake Event Data Store logs into CloudWatch Logs?
  - id: DescribeImportTasks
    intent: List and describe import tasks
    question: Which CloudWatch Logs import tasks are still in progress?
  phrasing_ops: 3
  slug: amazon-cloudwatch-import-task-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Index Policy API from Amazon CloudWatch — 3 operation(s) for cloudwatch index policy.
  name: Amazon CloudWatch Cloudwatch Index Policy API
  phrasing_intents:
  - id: DeleteIndexPolicy
    intent: Delete a log group's field index policy
    question: How do I stop field indexing for a log group?
  - id: DescribeIndexPolicies
    intent: Describe field index policies for log groups
    question: Which fields are indexed in a log group?
  - id: PutIndexPolicy
    intent: Create or update a log group field index policy
    question: How do I index fields in a log group so Insights queries run faster?
  phrasing_ops: 3
  slug: amazon-cloudwatch-index-policy-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Integration API from Amazon CloudWatch — 4 operation(s) for cloudwatch integration.
  name: Amazon CloudWatch Cloudwatch Integration API
  phrasing_intents:
  - id: DeleteIntegration
    intent: Delete a CloudWatch Logs to OpenSearch integration
    question: How do I remove the CloudWatch Logs to OpenSearch Service integration?
  - id: GetIntegration
    intent: Get a CloudWatch Logs to OpenSearch integration
    question: What type and status is my CloudWatch Logs to OpenSearch integration?
  - id: ListIntegrations
    intent: List CloudWatch Logs to OpenSearch integrations
    question: Which integrations exist between CloudWatch Logs and OpenSearch Service?
  - id: PutIntegration
    intent: Create a CloudWatch Logs to OpenSearch integration
    question: How do I connect CloudWatch Logs to OpenSearch Service?
  phrasing_ops: 4
  slug: amazon-cloudwatch-integration-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Log Anomaly Detector API from Amazon CloudWatch — 5 operation(s) for cloudwatch log anomaly detector.
  name: Amazon CloudWatch Cloudwatch Log Anomaly Detector API
  phrasing_intents:
  - id: CreateLogAnomalyDetector
    intent: Create a log anomaly detector
    question: How do I get CloudWatch Logs to automatically detect anomalies in my log groups?
  - id: DeleteLogAnomalyDetector
    intent: Delete a log anomaly detector
    question: How do I stop and remove a log anomaly detector?
  - id: GetLogAnomalyDetector
    intent: Get a log anomaly detector
    question: What log groups and frequency does an existing anomaly detector use?
  - id: ListLogAnomalyDetectors
    intent: List log anomaly detectors
    question: Which log anomaly detectors exist in my account?
  - id: UpdateLogAnomalyDetector
    intent: Update a log anomaly detector
    question: How do I change how often an existing anomaly detector runs?
  phrasing_ops: 5
  slug: amazon-cloudwatch-log-anomaly-detector-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Log Group API from Amazon CloudWatch — 7 operation(s) for cloudwatch log group.
  name: Amazon CloudWatch Cloudwatch Log Group API
  phrasing_intents:
  - id: CreateLogGroup
    intent: Create a log group
    question: How do I create a log group to collect application logs?
  - id: DeleteLogGroup
    intent: Delete a log group
    question: How do I permanently delete a log group and its archived events?
  - id: DescribeLogGroups
    intent: List CloudWatch log groups
    question: Which log groups ingest data into my account?
  - id: ListLogGroups
    intent: List log groups
    question: Which log groups exist in my account?
  - id: ListLogGroupsForQuery
    intent: List log groups a query analyzed
    question: Which log groups were analyzed by a CloudWatch Logs Insights query?
  - id: TagLogGroup
    intent: Tag a log group
    question: How do I tag a log group for cost allocation?
  - id: UntagLogGroup
    intent: Remove tags from a log group
    question: How do I remove tags from a log group?
  phrasing_ops: 7
  slug: amazon-cloudwatch-log-group-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Log Pattern API from Amazon CloudWatch — 5 operation(s) for cloudwatch log pattern.
  name: Amazon CloudWatch Cloudwatch Log Pattern API
  phrasing_intents:
  - id: CreateLogPattern
    intent: Add a log pattern to a LogPatternSet
    question: How do I add a new log pattern to a LogPatternSet?
  - id: DeleteLogPattern
    intent: Remove a log pattern from a LogPatternSet
    question: How do I remove a log pattern from a LogPatternSet?
  - id: DescribeLogPattern
    intent: Get one log pattern from a LogPatternSet
    question: What pattern and rank does a specific log pattern have?
  - id: ListLogPatterns
    intent: List log patterns in a LogPatternSet
    question: Which log patterns are in my LogPatternSet?
  - id: UpdateLogPattern
    intent: Change a log pattern in a LogPatternSet
    question: How do I change the pattern or rank of an existing log pattern?
  phrasing_ops: 5
  slug: amazon-cloudwatch-log-pattern-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Log Stream API from Amazon CloudWatch — 3 operation(s) for cloudwatch log stream.
  name: Amazon CloudWatch Cloudwatch Log Stream API
  phrasing_intents:
  - id: CreateLogStream
    intent: Create a log stream in a log group
    question: How do I start collecting logs from a new source by creating a log stream?
  - id: DeleteLogStream
    intent: Delete a log stream
    question: How do I permanently remove a log stream and its archived events?
  - id: DescribeLogStreams
    intent: List log streams in a log group
    question: Which log streams exist in a log group?
  phrasing_ops: 3
  slug: amazon-cloudwatch-log-stream-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Lookup Table API from Amazon CloudWatch — 5 operation(s) for cloudwatch lookup table.
  name: Amazon CloudWatch Cloudwatch Lookup Table API
  phrasing_intents:
  - id: CreateLookupTable
    intent: Create a lookup table from CSV or a log query
    question: How do I enrich CloudWatch Logs with a CSV of user details?
  - id: DeleteLookupTable
    intent: Delete a lookup table
    question: How do I permanently remove a lookup table?
  - id: DescribeLookupTables
    intent: List lookup tables
    question: Which lookup tables exist in my account?
  - id: GetLookupTable
    intent: Get a lookup table's full content
    question: How do I download the full CSV of a lookup table?
  - id: UpdateLookupTable
    intent: Replace a lookup table's content
    question: How do I refresh a lookup table with new CSV data?
  phrasing_ops: 5
  slug: amazon-cloudwatch-lookup-table-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Metric Filter API from Amazon CloudWatch — 4 operation(s) for cloudwatch metric filter.
  name: Amazon CloudWatch Cloudwatch Metric Filter API
  phrasing_intents:
  - id: DeleteMetricFilter
    intent: Delete a metric filter
    question: How do I remove a metric filter from a log group?
  - id: DescribeMetricFilters
    intent: List metric filters for a log group
    question: Which metric filters are attached to my log group?
  - id: PutMetricFilter
    intent: Create or update a metric filter
    question: How do I extract metric data from log events with a filter pattern?
  - id: TestMetricFilter
    intent: Test a metric filter pattern against log messages
    question: Can I check that a metric filter pattern matches my log events before saving it?
  phrasing_ops: 4
  slug: amazon-cloudwatch-metric-filter-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Metricsdestination API from Amazon CloudWatch — 1 operation(s) for cloudwatch metricsdestination.
  name: Amazon CloudWatch Cloudwatch Metricsdestination API
  phrasing_intents:
  - id: DeleteRumMetricsDestination
    intent: Stop sending RUM extended metrics to a destination
    question: How do I stop RUM extended metrics going to a destination?
  - id: ListRumMetricsDestinations
    intent: List RUM extended metrics destinations
    question: Which destinations are receiving extended metrics from my RUM app monitor?
  - id: PutRumMetricsDestination
    intent: Send RUM extended metrics to a destination
    question: How do I send extended metrics from RUM to CloudWatch?
  phrasing_ops: 3
  slug: amazon-cloudwatch-metricsdestination-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Monitors API from Amazon CloudWatch — 2 operation(s) for cloudwatch monitors.
  name: Amazon CloudWatch Cloudwatch Monitors API
  phrasing_intents:
  - id: CreateMonitor
    intent: Create an Internet Monitor monitor
    question: How do I start monitoring internet performance for my VPCs and CloudFront distributions?
  - id: ListMonitors
    intent: List Internet Monitor monitors
    question: Which monitors do I have set up in Internet Monitor?
  - id: GetMonitor
    intent: Get an Internet Monitor monitor
    question: What resources and status does a specific monitor have?
  - id: UpdateMonitor
    intent: Update an Internet Monitor monitor
    question: Can I add more resources to an existing monitor?
  - id: DeleteMonitor
    intent: Delete an Internet Monitor monitor
    question: How do I stop monitoring an application with Internet Monitor?
  phrasing_ops: 5
  slug: amazon-cloudwatch-monitors-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Operations API from Amazon CloudWatch — 91 operation(s) for cloudwatch operations.
  name: Amazon CloudWatch Cloudwatch Operations API
  phrasing_intents:
  - id: FilterLogEvents
    intent: Search log events in a log group
    question: How do I search the log events in a log group for a time range?
  - id: AssociateKmsKey
    intent: Encrypt log events with a KMS key
    question: How do I encrypt log events in a log group with a KMS key?
  - id: DisassociateKmsKey
    intent: Stop encrypting log events with a KMS key
    question: How do I stop encrypting a log group's future events with a KMS key?
  - id: DeleteRetentionPolicy
    intent: Delete a log group's retention policy
    question: How do I remove the retention policy from a log group?
  - id: PutRetentionPolicy
    intent: Set a log group's retention period
    question: How long do I keep log events in a log group before they expire?
  - id: DescribeConfigurationTemplates
    intent: List delivery configuration templates
    question: What default values are used when creating a delivery source or destination?
  - id: DescribeFieldIndexes
    intent: List field indexes in log groups
    question: Which fields are indexed in my log groups?
  - id: DescribeImportTaskBatches
    intent: Get status of log import batches
    question: How are the batches of a log import task doing?
  phrasing_ops: 94
  slug: amazon-cloudwatch-operations-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Policy API from Amazon CloudWatch — 1 operation(s) for cloudwatch policy.
  name: Amazon CloudWatch Cloudwatch Policy API
  phrasing_intents:
  - id: DeleteResourcePolicy
    intent: Remove an app monitor's resource policy
    question: How do I remove the access policy from an app monitor?
  - id: GetResourcePolicy
    intent: Get an app monitor's resource policy
    question: What resource-based policy is attached to my RUM app monitor?
  - id: PutResourcePolicy
    intent: Set an app monitor's resource policy
    question: How do I restrict who can access my RUM app monitor?
  phrasing_ops: 3
  slug: amazon-cloudwatch-policy-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Problem API from Amazon CloudWatch — 3 operation(s) for cloudwatch problem.
  name: Amazon CloudWatch Cloudwatch Problem API
  phrasing_intents:
  - id: DescribeProblem
    intent: Get details of an application problem
    question: What is the status and details of a specific application problem?
  - id: ListProblems
    intent: List application problems
    question: Which problems are affecting my application right now?
  - id: UpdateProblem
    intent: Resolve or hide a problem
    question: How do I mark an application problem as RESOLVED?
  phrasing_ops: 3
  slug: amazon-cloudwatch-problem-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Query API from Amazon CloudWatch — 3 operation(s) for cloudwatch query.
  name: Amazon CloudWatch Cloudwatch Query API
  phrasing_intents:
  - id: DescribeQueries
    intent: List recent Logs Insights queries
    question: Which CloudWatch Logs Insights queries are running or have run recently?
  - id: StartQuery
    intent: Run a Logs Insights query
    question: How do I run a CloudWatch Logs Insights query over a time range?
  - id: StopQuery
    intent: Stop a running Logs Insights query
    question: How do I cancel a Logs Insights query that is still running?
  - id: StartQuery
    intent: Query Internet Monitor data
    question: How do I get Internet Monitor measurements for a monitor over a time range?
  - id: StopQuery
    intent: Stop an Internet Monitor query
    question: How do I stop a query that is running on an Internet Monitor?
  phrasing_ops: 5
  slug: amazon-cloudwatch-query-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Query Definition API from Amazon CloudWatch — 3 operation(s) for cloudwatch query definition.
  name: Amazon CloudWatch Cloudwatch Query Definition API
  phrasing_intents:
  - id: DeleteQueryDefinition
    intent: Delete a saved Insights query definition
    question: How do I delete a saved CloudWatch Logs Insights query definition?
  - id: DescribeQueryDefinitions
    intent: List saved Insights query definitions
    question: Which saved CloudWatch Logs Insights queries do I have?
  - id: PutQueryDefinition
    intent: Save or update an Insights query definition
    question: How do I save a CloudWatch Logs Insights query so I can run it again?
  phrasing_ops: 3
  slug: amazon-cloudwatch-query-definition-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Resource Policy API from Amazon CloudWatch — 3 operation(s) for cloudwatch resource policy.
  name: Amazon CloudWatch Cloudwatch Resource Policy API
  phrasing_intents:
  - id: DeleteResourcePolicy
    intent: Delete a resource policy
    question: How do I revoke a service's permission to send logs to my account?
  - id: DescribeResourcePolicies
    intent: List resource policies
    question: Which resource policies exist in my account?
  - id: PutResourcePolicy
    intent: Create or update a resource policy
    question: How do I allow Route 53 to send logs to my account?
  phrasing_ops: 3
  slug: amazon-cloudwatch-resource-policy-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Scheduled Query API from Amazon CloudWatch — 5 operation(s) for cloudwatch scheduled query.
  name: Amazon CloudWatch Cloudwatch Scheduled Query API
  phrasing_intents:
  - id: CreateScheduledQuery
    intent: Schedule a recurring log query
    question: How do I run a CloudWatch Logs Insights query automatically every hour?
  - id: DeleteScheduledQuery
    intent: Delete a scheduled query
    question: How do I stop a scheduled query from running forever?
  - id: GetScheduledQuery
    intent: Get a scheduled query's configuration
    question: What log groups and schedule does a scheduled query use?
  - id: ListScheduledQueries
    intent: List scheduled queries
    question: Which scheduled queries are currently enabled?
  - id: UpdateScheduledQuery
    intent: Update a scheduled query
    question: How do I change the schedule of an existing scheduled query?
  phrasing_ops: 5
  slug: amazon-cloudwatch-scheduled-query-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Slo API from Amazon CloudWatch — 2 operation(s) for cloudwatch slo.
  name: Amazon CloudWatch Cloudwatch Slo API
  phrasing_intents:
  - id: CreateServiceLevelObjective
    intent: Create a service level objective
    question: How do I set a reliability target for a service with an SLO?
  - id: GetServiceLevelObjective
    intent: Get a service level objective
    question: What goal and SLI does a given SLO have?
  - id: UpdateServiceLevelObjective
    intent: Update an existing service level objective
    question: Can I raise the goal of an SLO I already created?
  - id: DeleteServiceLevelObjective
    intent: Delete a service level objective
    question: How do I remove an SLO I no longer track?
  - id: ListServiceLevelObjectives
    intent: List service level objectives
    question: Which SLOs exist in my account?
  phrasing_ops: 5
  slug: amazon-cloudwatch-slo-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Source API from Amazon CloudWatch — 3 operation(s) for cloudwatch source.
  name: Amazon CloudWatch Cloudwatch Source API
  phrasing_intents:
  - id: AssociateSourceToS3TableIntegration
    intent: Associate a data source with an S3 table integration
    question: How do I query my log data through an analytics engine by associating a data source with an S3 table integration?
  - id: DisassociateSourceFromS3TableIntegration
    intent: Disassociate a data source from an S3 table integration
    question: How do I stop querying a data source through an S3 table integration?
  - id: ListSourcesForS3TableIntegration
    intent: List data sources associated with an S3 table integration
    question: Which data sources are currently associated with my S3 table integration?
  phrasing_ops: 3
  slug: amazon-cloudwatch-source-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Subscription Filter API from Amazon CloudWatch — 3 operation(s) for cloudwatch subscription filter.
  name: Amazon CloudWatch Cloudwatch Subscription Filter API
  phrasing_intents:
  - id: DeleteSubscriptionFilter
    intent: Delete a subscription filter
    question: How do I stop a log group from sending its events to a destination?
  - id: DescribeSubscriptionFilters
    intent: List subscription filters on a log group
    question: Which destinations are my log group events being sent to?
  - id: PutSubscriptionFilter
    intent: Subscribe a log group to a destination
    question: How do I send all my log events to a Kinesis stream in real time?
  phrasing_ops: 3
  slug: amazon-cloudwatch-subscription-filter-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Syslog Configuration API from Amazon CloudWatch — 3 operation(s) for cloudwatch syslog configuration.
  name: Amazon CloudWatch Cloudwatch Syslog Configuration API
  phrasing_intents:
  - id: DeleteSyslogConfiguration
    intent: Delete a log group's syslog configuration
    question: How do I stop syslog data from being ingested into a log group?
  - id: ListSyslogConfigurations
    intent: List syslog configurations
    question: Which log groups have syslog configurations?
  - id: PutSyslogConfiguration
    intent: Enable syslog ingestion into a log group
    question: How do I start sending syslog data into a log group through a VPC endpoint?
  phrasing_ops: 3
  slug: amazon-cloudwatch-syslog-configuration-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Transformer API from Amazon CloudWatch — 4 operation(s) for cloudwatch transformer.
  name: Amazon CloudWatch Cloudwatch Transformer API
  phrasing_intents:
  - id: DeleteTransformer
    intent: Delete a log group transformer
    question: How do I stop transforming logs for one log group?
  - id: GetTransformer
    intent: Get a log group's transformer
    question: What transformation is applied to a specific log group?
  - id: PutTransformer
    intent: Create or update a log group transformer
    question: How do I transform incoming logs into a different format for one log group?
  - id: TestTransformer
    intent: Test a log transformer
    question: Can I preview how a transformer changes my log events before applying it?
  phrasing_ops: 4
  slug: amazon-cloudwatch-transformer-api
- baseURL: https://monitoring.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudwatch Workload API from Amazon CloudWatch — 5 operation(s) for cloudwatch workload.
  name: Amazon CloudWatch Cloudwatch Workload API
  phrasing_intents:
  - id: AddWorkload
    intent: Add a workload to a component
    question: How do I add a new workload to a component?
  - id: DescribeWorkload
    intent: Describe a workload
    question: What configuration does a workload have?
  - id: ListWorkloads
    intent: List workloads on a component
    question: Which workloads are configured on a component?
  - id: RemoveWorkload
    intent: Remove a workload from a component
    question: How do I remove a workload from a component?
  - id: UpdateWorkload
    intent: Update a workload on a component
    question: How do I change a workload's configuration?
  phrasing_ops: 5
  slug: amazon-cloudwatch-workload-api
artifact_total: 354
collections:
- collection_type: postman
  name: Amazon CloudWatch Alarms API
  slug: postman-amazon-cloudwatch-alarms-api
- collection_type: postman
  name: Amazon CloudWatch Alarms Dashboards API
  slug: postman-amazon-cloudwatch-dashboards-api
- collection_type: postman
  name: Amazon CloudWatch Alarms Metrics API
  slug: postman-amazon-cloudwatch-metrics-api
- collection_type: open
  name: Amazon CloudWatch Alarms API
  slug: open-amazon-cloudwatch-alarms-api
- collection_type: open
  name: Amazon CloudWatch Alarms Dashboards API
  slug: open-amazon-cloudwatch-dashboards-api
- collection_type: open
  name: Amazon CloudWatch Alarms Metrics API
  slug: open-amazon-cloudwatch-metrics-api
common:
- group: commercial
  href: https://artifacts.apis.io/amazon-cloudwatch/finops/amazon-cloudwatch-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-cloudwatch-finops.yml
- group: operate
  href: https://artifacts.apis.io/amazon-cloudwatch/rate-limits/amazon-cloudwatch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-cloudwatch-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudwatch/rules/amazon-cloudwatch-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloudwatch-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudwatch/rules/amazon-cloudwatch-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloudwatch-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudwatch/rules/amazon-cloudwatch-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloudwatch-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudwatch/vocabulary/amazon-cloudwatch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-cloudwatch-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-cloudwatch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudwatch/data-model/amazon-cloudwatch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-cloudwatch-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-cloudwatch/cli/amazon-cloudwatch-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-cloudwatch-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudwatch/conventions/amazon-cloudwatch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-cloudwatch-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/
- group: other
  href: https://artifacts.apis.io/amazon-cloudwatch/hosts/amazon-cloudwatch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-cloudwatch-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-cloudwatch/integrations/amazon-cloudwatch-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-cloudwatch-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudwatch/vendors/amazon-cloudwatch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-cloudwatch-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-cloudwatch/packages/amazon-cloudwatch-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-cloudwatch-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: commercial
  href: https://artifacts.apis.io/amazon-cloudwatch/plans/amazon-cloudwatch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-cloudwatch-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudwatch/capabilities/amazon-cloudwatch-capability-edges.yml
  title: Amazon CloudWatch Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-cloudwatch-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-cloudwatch/mcp/amazon-cloudwatch-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-cloudwatch-mcp.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudwatch/overlays/amazon-cloudwatch-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-cloudwatch-openapi-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-cloudwatch/overview
- group: agent
  href: https://artifacts.apis.io/amazon-cloudwatch/agentic-access/amazon-cloudwatch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-cloudwatch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudwatch/security/amazon-cloudwatch-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-cloudwatch-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudwatch/security/amazon-cloudwatch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-cloudwatch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudwatch/security/amazon-cloudwatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-cloudwatch-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudwatch/authentication/amazon-cloudwatch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-cloudwatch-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/cloudwatch/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/mt/
- group: company
  title: ''
  type: BlogRSS
  url: https://aws.amazon.com/blogs/mt/tag/amazon-cloudwatch/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/cloudwatch/
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-cloudwatch
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-cloudwatch/rules/amazon-cloudwatch-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-cloudwatch-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudwatch/vocabulary/amazon-cloudwatch-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-cloudwatch-vocabulary.yaml
- group: build
  href: https://artifacts.apis.io/amazon-cloudwatch/packages/amazon-cloudwatch-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-cloudwatch-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-cloudwatch/well-known/amazon-cloudwatch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-cloudwatch-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudwatch/well-known/amazon-cloudwatch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-cloudwatch-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-cloudwatch/llms/amazon-cloudwatch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-cloudwatch-llms.txt
- group: commercial
  href: https://artifacts.apis.io/amazon-cloudwatch/terms/amazon-cloudwatch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-cloudwatch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudwatch/privacy/amazon-cloudwatch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-cloudwatch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudwatch/compliance/amazon-cloudwatch-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-cloudwatch-compliance.yml
- group: docs
  href: https://artifacts.apis.io/amazon-cloudwatch/ai-preferences/amazon-cloudwatch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-cloudwatch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-cloudwatch/data-license/amazon-cloudwatch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-cloudwatch-data-license.yml
created: '2024-01-15'
description: Amazon CloudWatch is an intelligent observability platform providing complete visibility into performance, availability, and security across your entire technology stack. Monitor applications, infrastructure, and workloads with unified metrics, logs, and traces plus AI-powered insights.
examples:
- key_count: 19
  name: Cloudwatch Alarm Example
  slug: cloudwatch-alarm-example
- key_count: 4
  name: Cloudwatch Dashboard Example
  slug: cloudwatch-dashboard-example
- key_count: 2
  name: Cloudwatch Describe Alarms Response Example
  slug: cloudwatch-describe-alarms-response-example
- key_count: 3
  name: Cloudwatch Get Dashboard Response Example
  slug: cloudwatch-get-dashboard-response-example
- key_count: 2
  name: Cloudwatch Get Metric Data Response Example
  slug: cloudwatch-get-metric-data-response-example
- key_count: 2
  name: Cloudwatch Get Metric Statistics Response Example
  slug: cloudwatch-get-metric-statistics-response-example
- key_count: 2
  name: Cloudwatch List Dashboards Response Example
  slug: cloudwatch-list-dashboards-response-example
- key_count: 2
  name: Cloudwatch List Metrics Response Example
  slug: cloudwatch-list-metrics-response-example
- key_count: 3
  name: Cloudwatch Metric Example
  slug: cloudwatch-metric-example
- key_count: 1
  name: Cloudwatch Put Dashboard Response Example
  slug: cloudwatch-put-dashboard-response-example
features:
- description: Monitor metrics, logs, and traces in one interface for complete system visibility.
  name: Unified Observability
- description: Detect anomalies and investigate issues using AI-powered CloudWatch Investigations.
  name: AI-Powered Insights
- description: Create custom dashboards with pre-built and customizable metric visualizations.
  name: Dashboards
- description: Set threshold-based alarms on any metric to trigger automated actions.
  name: Alarms
- description: Analyze log data with SQL and natural language queries using CloudWatch Logs Insights.
  name: Log Insights
- description: Ingest OpenTelemetry data alongside native AWS metrics and traces.
  name: OpenTelemetry Integration
finops:
- has_sources: true
  method: derived
  name: Amazon CloudWatch Finops
  primary_unit: gb ingested
  service_category: ''
  slug: amazon-cloudwatch-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-cloudwatch.png
integrations:
- description: Monitor EC2 instance performance metrics including CPU, network, and disk.
  name: Amazon EC2
- description: Monitor Lambda invocations, errors, and duration metrics automatically.
  name: AWS Lambda
- description: Ingest Prometheus metrics into CloudWatch for unified monitoring.
  name: Amazon Prometheus
- description: Connect CloudWatch data sources to Grafana dashboards.
  name: Grafana
- description: Correlate traces from X-Ray with CloudWatch metrics and logs.
  name: AWS X-Ray
json_schemas:
- name: Amazon CloudWatch Alarm
  property_count: 25
  slug: amazon-cloudwatch-alarm
- name: AssociateSourceToS3TableIntegrationRequest
  property_count: 2
  slug: amazon-cloudwatch-associate-source-to-s3-table-integration-request
- name: AssociateSourceToS3TableIntegrationResponse
  property_count: 1
  slug: amazon-cloudwatch-associate-source-to-s3-table-integration-response
- name: CancelExportTaskRequest
  property_count: 1
  slug: amazon-cloudwatch-cancel-export-task-request
- name: CancelImportTaskResponse
  property_count: 5
  slug: amazon-cloudwatch-cancel-import-task-response
- name: CreateAppMonitorRequest
  property_count: 9
  slug: amazon-cloudwatch-create-app-monitor-request
- name: CreateAppMonitorResponse
  property_count: 1
  slug: amazon-cloudwatch-create-app-monitor-response
- name: CreateApplicationRequest
  property_count: 10
  slug: amazon-cloudwatch-create-application-request
- name: CreateCanaryRequest
  property_count: 17
  slug: amazon-cloudwatch-create-canary-request
- name: CreateCanaryResponse
  property_count: 1
  slug: amazon-cloudwatch-create-canary-response
- name: CreateComponentRequest
  property_count: 3
  slug: amazon-cloudwatch-create-component-request
- name: CreateDeliveryRequest
  property_count: 6
  slug: amazon-cloudwatch-create-delivery-request
- name: CreateDeliveryResponse
  property_count: 1
  slug: amazon-cloudwatch-create-delivery-response
- name: CreateExportTaskRequest
  property_count: 7
  slug: amazon-cloudwatch-create-export-task-request
- name: CreateExportTaskResponse
  property_count: 1
  slug: amazon-cloudwatch-create-export-task-response
- name: CreateGroupRequest
  property_count: 2
  slug: amazon-cloudwatch-create-group-request
- name: CreateGroupResponse
  property_count: 1
  slug: amazon-cloudwatch-create-group-response
- name: CreateImportTaskRequest
  property_count: 3
  slug: amazon-cloudwatch-create-import-task-request
- name: CreateImportTaskResponse
  property_count: 3
  slug: amazon-cloudwatch-create-import-task-response
- name: CreateLogAnomalyDetectorRequest
  property_count: 7
  slug: amazon-cloudwatch-create-log-anomaly-detector-request
- name: CreateLogGroupRequest
  property_count: 5
  slug: amazon-cloudwatch-create-log-group-request
- name: CreateLogPatternRequest
  property_count: 5
  slug: amazon-cloudwatch-create-log-pattern-request
- name: CreateLogStreamRequest
  property_count: 2
  slug: amazon-cloudwatch-create-log-stream-request
- name: CreateLookupTableRequest
  property_count: 6
  slug: amazon-cloudwatch-create-lookup-table-request
- name: CreateMonitorInput
  property_count: 8
  slug: amazon-cloudwatch-create-monitor-input
- name: CreateResourceMetricsConfigurationInput
  property_count: 2
  slug: amazon-cloudwatch-create-resource-metrics-configuration-input
- name: CreateResourceMetricsConfigurationOutput
  property_count: 1
  slug: amazon-cloudwatch-create-resource-metrics-configuration-output
- name: CreateScheduledQueryRequest
  property_count: 15
  slug: amazon-cloudwatch-create-scheduled-query-request
- name: CreateScheduledQueryResponse
  property_count: 2
  slug: amazon-cloudwatch-create-scheduled-query-response
- name: CreateServiceLevelObjectiveInput
  property_count: 9
  slug: amazon-cloudwatch-create-service-level-objective-input
- name: DeleteAccountPolicyRequest
  property_count: 3
  slug: amazon-cloudwatch-delete-account-policy-request
- name: DeleteAccountPolicyResponse
  property_count: 1
  slug: amazon-cloudwatch-delete-account-policy-response
- name: DeleteAlarmMuteRuleInput
  property_count: 1
  slug: amazon-cloudwatch-delete-alarm-mute-rule-input
- name: DeleteAnomalyDetectorInput
  property_count: 7
  slug: amazon-cloudwatch-delete-anomaly-detector-input
- name: DeleteAnomalyDetectorOutput
  property_count: 0
  slug: amazon-cloudwatch-delete-anomaly-detector-output
- name: DeleteAppMonitorRequest
  property_count: 1
  slug: amazon-cloudwatch-delete-app-monitor-request
- name: DeleteApplicationRequest
  property_count: 1
  slug: amazon-cloudwatch-delete-application-request
- name: DeleteCanaryRequest
  property_count: 2
  slug: amazon-cloudwatch-delete-canary-request
- name: DeleteComponentRequest
  property_count: 2
  slug: amazon-cloudwatch-delete-component-request
- name: DeleteDataProtectionPolicyRequest
  property_count: 1
  slug: amazon-cloudwatch-delete-data-protection-policy-request
- name: DeleteDeliveryDestinationPolicyRequest
  property_count: 1
  slug: amazon-cloudwatch-delete-delivery-destination-policy-request
- name: DeleteDeliveryDestinationRequest
  property_count: 1
  slug: amazon-cloudwatch-delete-delivery-destination-request
- name: DeleteDeliveryRequest
  property_count: 1
  slug: amazon-cloudwatch-delete-delivery-request
- name: DeleteDeliverySourceRequest
  property_count: 1
  slug: amazon-cloudwatch-delete-delivery-source-request
- name: DeleteDestinationRequest
  property_count: 1
  slug: amazon-cloudwatch-delete-destination-request
- name: DeleteGroupRequest
  property_count: 1
  slug: amazon-cloudwatch-delete-group-request
- name: DeleteGroupResponse
  property_count: 0
  slug: amazon-cloudwatch-delete-group-response
- name: DeleteIndexPolicyRequest
  property_count: 1
  slug: amazon-cloudwatch-delete-index-policy-request
- name: DeleteIndexPolicyResponse
  property_count: 0
  slug: amazon-cloudwatch-delete-index-policy-response
- name: DeleteInsightRulesInput
  property_count: 1
  slug: amazon-cloudwatch-delete-insight-rules-input
- name: DeleteIntegrationRequest
  property_count: 2
  slug: amazon-cloudwatch-delete-integration-request
- name: DeleteLogPatternRequest
  property_count: 3
  slug: amazon-cloudwatch-delete-log-pattern-request
- name: DeleteLogStreamRequest
  property_count: 2
  slug: amazon-cloudwatch-delete-log-stream-request
- name: DeleteMetricFilterRequest
  property_count: 2
  slug: amazon-cloudwatch-delete-metric-filter-request
- name: DeleteQueryDefinitionRequest
  property_count: 1
  slug: amazon-cloudwatch-delete-query-definition-request
- name: DeleteQueryDefinitionResponse
  property_count: 1
  slug: amazon-cloudwatch-delete-query-definition-response
- name: DeleteResourceMetricsConfigurationInput
  property_count: 1
  slug: amazon-cloudwatch-delete-resource-metrics-configuration-input
- name: DeleteResourcePolicyRequest
  property_count: 3
  slug: amazon-cloudwatch-delete-resource-policy-request
- name: DeleteResourcePolicyResponse
  property_count: 1
  slug: amazon-cloudwatch-delete-resource-policy-response
- name: DeleteRumMetricsDestinationRequest
  property_count: 3
  slug: amazon-cloudwatch-delete-rum-metrics-destination-request
- name: DeleteRumMetricsDestinationResponse
  property_count: 0
  slug: amazon-cloudwatch-delete-rum-metrics-destination-response
- name: DeleteServiceLevelObjectiveInput
  property_count: 1
  slug: amazon-cloudwatch-delete-service-level-objective-input
- name: DeleteSubscriptionFilterRequest
  property_count: 2
  slug: amazon-cloudwatch-delete-subscription-filter-request
- name: DeleteSyslogConfigurationRequest
  property_count: 2
  slug: amazon-cloudwatch-delete-syslog-configuration-request
- name: DeleteTransformerRequest
  property_count: 1
  slug: amazon-cloudwatch-delete-transformer-request
- name: DescribeAccountPoliciesRequest
  property_count: 4
  slug: amazon-cloudwatch-describe-account-policies-request
- name: DescribeAccountPoliciesResponse
  property_count: 2
  slug: amazon-cloudwatch-describe-account-policies-response
- name: DescribeAnomalyDetectorsInput
  property_count: 7
  slug: amazon-cloudwatch-describe-anomaly-detectors-input
- name: DescribeAnomalyDetectorsOutput
  property_count: 2
  slug: amazon-cloudwatch-describe-anomaly-detectors-output
- name: DescribeApplicationRequest
  property_count: 2
  slug: amazon-cloudwatch-describe-application-request
- name: DescribeComponentRequest
  property_count: 3
  slug: amazon-cloudwatch-describe-component-request
- name: DescribeDeliveriesRequest
  property_count: 3
  slug: amazon-cloudwatch-describe-deliveries-request
- name: DescribeDeliveriesResponse
  property_count: 2
  slug: amazon-cloudwatch-describe-deliveries-response
- name: DescribeDeliveryDestinationsRequest
  property_count: 3
  slug: amazon-cloudwatch-describe-delivery-destinations-request
- name: DescribeDeliveryDestinationsResponse
  property_count: 2
  slug: amazon-cloudwatch-describe-delivery-destinations-response
- name: DescribeDeliverySourcesRequest
  property_count: 3
  slug: amazon-cloudwatch-describe-delivery-sources-request
- name: DescribeDeliverySourcesResponse
  property_count: 2
  slug: amazon-cloudwatch-describe-delivery-sources-response
- name: DescribeDestinationsRequest
  property_count: 3
  slug: amazon-cloudwatch-describe-destinations-request
- name: DescribeDestinationsResponse
  property_count: 2
  slug: amazon-cloudwatch-describe-destinations-response
- name: DescribeExportTasksRequest
  property_count: 4
  slug: amazon-cloudwatch-describe-export-tasks-request
- name: DescribeExportTasksResponse
  property_count: 2
  slug: amazon-cloudwatch-describe-export-tasks-response
- name: DescribeImportTasksRequest
  property_count: 5
  slug: amazon-cloudwatch-describe-import-tasks-request
- name: DescribeIndexPoliciesRequest
  property_count: 2
  slug: amazon-cloudwatch-describe-index-policies-request
- name: DescribeIndexPoliciesResponse
  property_count: 2
  slug: amazon-cloudwatch-describe-index-policies-response
- name: DescribeInsightRulesInput
  property_count: 2
  slug: amazon-cloudwatch-describe-insight-rules-input
- name: DescribeInsightRulesOutput
  property_count: 2
  slug: amazon-cloudwatch-describe-insight-rules-output
- name: DescribeLogGroupsRequest
  property_count: 8
  slug: amazon-cloudwatch-describe-log-groups-request
- name: DescribeLogPatternRequest
  property_count: 4
  slug: amazon-cloudwatch-describe-log-pattern-request
- name: DescribeLogStreamsRequest
  property_count: 7
  slug: amazon-cloudwatch-describe-log-streams-request
- name: DescribeLogStreamsResponse
  property_count: 2
  slug: amazon-cloudwatch-describe-log-streams-response
- name: DescribeLookupTablesRequest
  property_count: 3
  slug: amazon-cloudwatch-describe-lookup-tables-request
- name: DescribeLookupTablesResponse
  property_count: 2
  slug: amazon-cloudwatch-describe-lookup-tables-response
- name: DescribeMetricFiltersRequest
  property_count: 6
  slug: amazon-cloudwatch-describe-metric-filters-request
- name: DescribeMetricFiltersResponse
  property_count: 2
  slug: amazon-cloudwatch-describe-metric-filters-response
- name: DescribeProblemRequest
  property_count: 2
  slug: amazon-cloudwatch-describe-problem-request
- name: DescribeProblemResponse
  property_count: 2
  slug: amazon-cloudwatch-describe-problem-response
- name: DescribeQueriesRequest
  property_count: 5
  slug: amazon-cloudwatch-describe-queries-request
- name: DescribeQueriesResponse
  property_count: 2
  slug: amazon-cloudwatch-describe-queries-response
- name: DescribeQueryDefinitionsRequest
  property_count: 4
  slug: amazon-cloudwatch-describe-query-definitions-request
- name: DescribeQueryDefinitionsResponse
  property_count: 2
  slug: amazon-cloudwatch-describe-query-definitions-response
- name: DescribeResourcePoliciesRequest
  property_count: 4
  slug: amazon-cloudwatch-describe-resource-policies-request
- name: DescribeResourcePoliciesResponse
  property_count: 2
  slug: amazon-cloudwatch-describe-resource-policies-response
- name: DescribeSubscriptionFiltersRequest
  property_count: 4
  slug: amazon-cloudwatch-describe-subscription-filters-request
- name: DescribeSubscriptionFiltersResponse
  property_count: 2
  slug: amazon-cloudwatch-describe-subscription-filters-response
- name: DisableInsightRulesInput
  property_count: 1
  slug: amazon-cloudwatch-disable-insight-rules-input
- name: DisassociateSourceFromS3TableIntegrationRequest
  property_count: 1
  slug: amazon-cloudwatch-disassociate-source-from-s3-table-integration-request
- name: DisassociateSourceFromS3TableIntegrationResponse
  property_count: 1
  slug: amazon-cloudwatch-disassociate-source-from-s3-table-integration-response
- name: EnableInsightRulesInput
  property_count: 1
  slug: amazon-cloudwatch-enable-insight-rules-input
- name: FilterLogEventsRequest
  property_count: 12
  slug: amazon-cloudwatch-filter-log-events-request
- name: GetAlarmMuteRuleInput
  property_count: 1
  slug: amazon-cloudwatch-get-alarm-mute-rule-input
- name: GetAlarmMuteRuleOutput
  property_count: 10
  slug: amazon-cloudwatch-get-alarm-mute-rule-output
- name: GetAppMonitorRequest
  property_count: 1
  slug: amazon-cloudwatch-get-app-monitor-request
- name: GetAppMonitorResponse
  property_count: 1
  slug: amazon-cloudwatch-get-app-monitor-response
- name: GetCanaryRequest
  property_count: 2
  slug: amazon-cloudwatch-get-canary-request
- name: GetCanaryResponse
  property_count: 1
  slug: amazon-cloudwatch-get-canary-response
- name: GetDataProtectionPolicyRequest
  property_count: 1
  slug: amazon-cloudwatch-get-data-protection-policy-request
- name: GetDataProtectionPolicyResponse
  property_count: 3
  slug: amazon-cloudwatch-get-data-protection-policy-response
- name: GetDeliveryDestinationPolicyRequest
  property_count: 1
  slug: amazon-cloudwatch-get-delivery-destination-policy-request
- name: GetDeliveryDestinationPolicyResponse
  property_count: 1
  slug: amazon-cloudwatch-get-delivery-destination-policy-response
- name: GetDeliveryDestinationRequest
  property_count: 1
  slug: amazon-cloudwatch-get-delivery-destination-request
- name: GetDeliveryDestinationResponse
  property_count: 1
  slug: amazon-cloudwatch-get-delivery-destination-response
- name: GetDeliveryRequest
  property_count: 1
  slug: amazon-cloudwatch-get-delivery-request
- name: GetDeliverySourceRequest
  property_count: 1
  slug: amazon-cloudwatch-get-delivery-source-request
- name: GetDeliverySourceResponse
  property_count: 1
  slug: amazon-cloudwatch-get-delivery-source-response
- name: GetGroupRequest
  property_count: 1
  slug: amazon-cloudwatch-get-group-request
- name: GetGroupResponse
  property_count: 1
  slug: amazon-cloudwatch-get-group-response
- name: GetInsightRuleReportInput
  property_count: 7
  slug: amazon-cloudwatch-get-insight-rule-report-input
- name: GetIntegrationResponse
  property_count: 4
  slug: amazon-cloudwatch-get-integration-response
- name: GetLogAnomalyDetectorRequest
  property_count: 1
  slug: amazon-cloudwatch-get-log-anomaly-detector-request
- name: GetLogAnomalyDetectorResponse
  property_count: 9
  slug: amazon-cloudwatch-get-log-anomaly-detector-response
- name: GetLookupTableResponse
  property_count: 7
  slug: amazon-cloudwatch-get-lookup-table-response
- name: GetMetricDataInput
  property_count: 7
  slug: amazon-cloudwatch-get-metric-data-input
- name: GetMetricStatisticsInput
  property_count: 9
  slug: amazon-cloudwatch-get-metric-statistics-input
- name: GetMetricStreamOutput
  property_count: 12
  slug: amazon-cloudwatch-get-metric-stream-output
- name: GetMonitorInput
  property_count: 2
  slug: amazon-cloudwatch-get-monitor-input
- name: GetMonitorOutput
  property_count: 13
  slug: amazon-cloudwatch-get-monitor-output
- name: GetOTelEnrichmentInput
  property_count: 0
  slug: amazon-cloudwatch-get-otel-enrichment-input
- name: GetOTelEnrichmentOutput
  property_count: 5
  slug: amazon-cloudwatch-get-otel-enrichment-output
- name: GetResourceMetricsConfigurationInput
  property_count: 1
  slug: amazon-cloudwatch-get-resource-metrics-configuration-input
- name: GetResourceMetricsConfigurationOutput
  property_count: 1
  slug: amazon-cloudwatch-get-resource-metrics-configuration-output
- name: GetResourcePolicyRequest
  property_count: 1
  slug: amazon-cloudwatch-get-resource-policy-request
- name: GetResourcePolicyResponse
  property_count: 2
  slug: amazon-cloudwatch-get-resource-policy-response
- name: GetScheduledQueryResponse
  property_count: 20
  slug: amazon-cloudwatch-get-scheduled-query-response
- name: GetServiceLevelObjectiveInput
  property_count: 1
  slug: amazon-cloudwatch-get-service-level-objective-input
- name: GetTransformerRequest
  property_count: 1
  slug: amazon-cloudwatch-get-transformer-request
- name: GetTransformerResponse
  property_count: 4
  slug: amazon-cloudwatch-get-transformer-response
- name: ListAlarmMuteRulesInput
  property_count: 4
  slug: amazon-cloudwatch-list-alarm-mute-rules-input
- name: ListAlarmMuteRulesOutput
  property_count: 2
  slug: amazon-cloudwatch-list-alarm-mute-rules-output
- name: ListApplicationsRequest
  property_count: 3
  slug: amazon-cloudwatch-list-applications-request
- name: ListApplicationsResponse
  property_count: 2
  slug: amazon-cloudwatch-list-applications-response
- name: ListComponentsRequest
  property_count: 4
  slug: amazon-cloudwatch-list-components-request
- name: ListComponentsResponse
  property_count: 2
  slug: amazon-cloudwatch-list-components-response
- name: ListIntegrationsRequest
  property_count: 3
  slug: amazon-cloudwatch-list-integrations-request
- name: ListIntegrationsResponse
  property_count: 1
  slug: amazon-cloudwatch-list-integrations-response
- name: ListLogAnomalyDetectorsRequest
  property_count: 3
  slug: amazon-cloudwatch-list-log-anomaly-detectors-request
- name: ListLogAnomalyDetectorsResponse
  property_count: 2
  slug: amazon-cloudwatch-list-log-anomaly-detectors-response
- name: ListLogGroupsForQueryRequest
  property_count: 3
  slug: amazon-cloudwatch-list-log-groups-for-query-request
- name: ListLogGroupsRequest
  property_count: 9
  slug: amazon-cloudwatch-list-log-groups-request
- name: ListLogPatternsRequest
  property_count: 5
  slug: amazon-cloudwatch-list-log-patterns-request
- name: ListLogPatternsResponse
  property_count: 4
  slug: amazon-cloudwatch-list-log-patterns-response
- name: ListMetricStreamsInput
  property_count: 2
  slug: amazon-cloudwatch-list-metric-streams-input
- name: ListMetricStreamsOutput
  property_count: 2
  slug: amazon-cloudwatch-list-metric-streams-output
- name: ListMonitorsInput
  property_count: 4
  slug: amazon-cloudwatch-list-monitors-input
- name: ListMonitorsOutput
  property_count: 2
  slug: amazon-cloudwatch-list-monitors-output
- name: ListProblemsRequest
  property_count: 8
  slug: amazon-cloudwatch-list-problems-request
- name: ListProblemsResponse
  property_count: 4
  slug: amazon-cloudwatch-list-problems-response
- name: ListRumMetricsDestinationsRequest
  property_count: 3
  slug: amazon-cloudwatch-list-rum-metrics-destinations-request
- name: ListRumMetricsDestinationsResponse
  property_count: 2
  slug: amazon-cloudwatch-list-rum-metrics-destinations-response
- name: ListScheduledQueriesRequest
  property_count: 4
  slug: amazon-cloudwatch-list-scheduled-queries-request
- name: ListServiceLevelObjectivesInput
  property_count: 9
  slug: amazon-cloudwatch-list-service-level-objectives-input
- name: ListServiceLevelObjectivesOutput
  property_count: 2
  slug: amazon-cloudwatch-list-service-level-objectives-output
- name: ListSourcesForS3TableIntegrationRequest
  property_count: 3
  slug: amazon-cloudwatch-list-sources-for-s3-table-integration-request
- name: ListSourcesForS3TableIntegrationResponse
  property_count: 2
  slug: amazon-cloudwatch-list-sources-for-s3-table-integration-response
- name: ListSyslogConfigurationsRequest
  property_count: 4
  slug: amazon-cloudwatch-list-syslog-configurations-request
- name: ListSyslogConfigurationsResponse
  property_count: 2
  slug: amazon-cloudwatch-list-syslog-configurations-response
- name: PutAccountPolicyRequest
  property_count: 6
  slug: amazon-cloudwatch-put-account-policy-request
- name: PutAccountPolicyResponse
  property_count: 2
  slug: amazon-cloudwatch-put-account-policy-response
- name: PutAlarmMuteRuleInput
  property_count: 7
  slug: amazon-cloudwatch-put-alarm-mute-rule-input
- name: PutAnomalyDetectorInput
  property_count: 8
  slug: amazon-cloudwatch-put-anomaly-detector-input
- name: PutAnomalyDetectorOutput
  property_count: 1
  slug: amazon-cloudwatch-put-anomaly-detector-output
- name: PutCompositeAlarmInput
  property_count: 12
  slug: amazon-cloudwatch-put-composite-alarm-input
- name: PutDataProtectionPolicyRequest
  property_count: 2
  slug: amazon-cloudwatch-put-data-protection-policy-request
- name: PutDataProtectionPolicyResponse
  property_count: 3
  slug: amazon-cloudwatch-put-data-protection-policy-response
- name: PutDeliveryDestinationPolicyRequest
  property_count: 2
  slug: amazon-cloudwatch-put-delivery-destination-policy-request
- name: PutDeliveryDestinationPolicyResponse
  property_count: 1
  slug: amazon-cloudwatch-put-delivery-destination-policy-response
- name: PutDeliveryDestinationRequest
  property_count: 6
  slug: amazon-cloudwatch-put-delivery-destination-request
- name: PutDeliverySourceRequest
  property_count: 5
  slug: amazon-cloudwatch-put-delivery-source-request
- name: PutDestinationRequest
  property_count: 4
  slug: amazon-cloudwatch-put-destination-request
- name: PutDestinationResponse
  property_count: 1
  slug: amazon-cloudwatch-put-destination-response
- name: PutIndexPolicyRequest
  property_count: 2
  slug: amazon-cloudwatch-put-index-policy-request
- name: PutIndexPolicyResponse
  property_count: 1
  slug: amazon-cloudwatch-put-index-policy-response
- name: PutInsightRuleInput
  property_count: 5
  slug: amazon-cloudwatch-put-insight-rule-input
- name: PutIntegrationRequest
  property_count: 3
  slug: amazon-cloudwatch-put-integration-request
- name: PutIntegrationResponse
  property_count: 2
  slug: amazon-cloudwatch-put-integration-response
- name: PutLogAlarmInput
  property_count: 17
  slug: amazon-cloudwatch-put-log-alarm-input
- name: PutMetricAlarmInput
  property_count: 27
  slug: amazon-cloudwatch-put-metric-alarm-input
- name: PutMetricFilterRequest
  property_count: 7
  slug: amazon-cloudwatch-put-metric-filter-request
- name: PutMetricStreamInput
  property_count: 9
  slug: amazon-cloudwatch-put-metric-stream-input
- name: PutQueryDefinitionRequest
  property_count: 7
  slug: amazon-cloudwatch-put-query-definition-request
- name: PutQueryDefinitionResponse
  property_count: 1
  slug: amazon-cloudwatch-put-query-definition-response
- name: PutResourcePolicyRequest
  property_count: 4
  slug: amazon-cloudwatch-put-resource-policy-request
- name: PutResourcePolicyResponse
  property_count: 2
  slug: amazon-cloudwatch-put-resource-policy-response
- name: PutRumMetricsDestinationRequest
  property_count: 4
  slug: amazon-cloudwatch-put-rum-metrics-destination-request
- name: PutRumMetricsDestinationResponse
  property_count: 0
  slug: amazon-cloudwatch-put-rum-metrics-destination-response
- name: PutSubscriptionFilterRequest
  property_count: 9
  slug: amazon-cloudwatch-put-subscription-filter-request
- name: PutSyslogConfigurationRequest
  property_count: 2
  slug: amazon-cloudwatch-put-syslog-configuration-request
- name: PutTransformerRequest
  property_count: 2
  slug: amazon-cloudwatch-put-transformer-request
- name: RumDeleteResourcePolicyRequest
  property_count: 2
  slug: amazon-cloudwatch-rum-delete-resource-policy-request
- name: RumPutResourcePolicyRequest
  property_count: 3
  slug: amazon-cloudwatch-rum-put-resource-policy-request
- name: RumPutResourcePolicyResponse
  property_count: 2
  slug: amazon-cloudwatch-rum-put-resource-policy-response
- name: StartCanaryDryRunRequest
  property_count: 14
  slug: amazon-cloudwatch-start-canary-dry-run-request
- name: StartMetricStreamsInput
  property_count: 1
  slug: amazon-cloudwatch-start-metric-streams-input
- name: StartOTelEnrichmentInput
  property_count: 2
  slug: amazon-cloudwatch-start-otel-enrichment-input
- name: StartOTelEnrichmentOutput
  property_count: 4
  slug: amazon-cloudwatch-start-otel-enrichment-output
- name: StartQueryInput
  property_count: 6
  slug: amazon-cloudwatch-start-query-input
- name: StartQueryRequest
  property_count: 8
  slug: amazon-cloudwatch-start-query-request
- name: StopMetricStreamsInput
  property_count: 1
  slug: amazon-cloudwatch-stop-metric-streams-input
- name: StopQueryInput
  property_count: 2
  slug: amazon-cloudwatch-stop-query-input
- name: StopQueryRequest
  property_count: 1
  slug: amazon-cloudwatch-stop-query-request
- name: TagLogGroupRequest
  property_count: 2
  slug: amazon-cloudwatch-tag-log-group-request
- name: TestMetricFilterRequest
  property_count: 2
  slug: amazon-cloudwatch-test-metric-filter-request
- name: TestMetricFilterResponse
  property_count: 1
  slug: amazon-cloudwatch-test-metric-filter-response
- name: TestTransformerRequest
  property_count: 2
  slug: amazon-cloudwatch-test-transformer-request
- name: UntagLogGroupRequest
  property_count: 2
  slug: amazon-cloudwatch-untag-log-group-request
- name: UpdateAppMonitorRequest
  property_count: 7
  slug: amazon-cloudwatch-update-app-monitor-request
- name: UpdateApplicationRequest
  property_count: 8
  slug: amazon-cloudwatch-update-application-request
- name: UpdateCanaryRequest
  property_count: 19
  slug: amazon-cloudwatch-update-canary-request
- name: UpdateComponentRequest
  property_count: 4
  slug: amazon-cloudwatch-update-component-request
- name: UpdateLogAnomalyDetectorRequest
  property_count: 5
  slug: amazon-cloudwatch-update-log-anomaly-detector-request
- name: UpdateLogPatternRequest
  property_count: 5
  slug: amazon-cloudwatch-update-log-pattern-request
- name: UpdateLookupTableRequest
  property_count: 5
  slug: amazon-cloudwatch-update-lookup-table-request
- name: UpdateLookupTableResponse
  property_count: 2
  slug: amazon-cloudwatch-update-lookup-table-response
- name: UpdateMonitorInput
  property_count: 9
  slug: amazon-cloudwatch-update-monitor-input
- name: UpdateOTelEnrichmentInput
  property_count: 2
  slug: amazon-cloudwatch-update-otel-enrichment-input
- name: UpdateOTelEnrichmentOutput
  property_count: 4
  slug: amazon-cloudwatch-update-otel-enrichment-output
- name: UpdateProblemRequest
  property_count: 3
  slug: amazon-cloudwatch-update-problem-request
- name: UpdateProblemResponse
  property_count: 0
  slug: amazon-cloudwatch-update-problem-response
- name: UpdateResourceMetricsConfigurationInput
  property_count: 2
  slug: amazon-cloudwatch-update-resource-metrics-configuration-input
- name: UpdateScheduledQueryRequest
  property_count: 14
  slug: amazon-cloudwatch-update-scheduled-query-request
- name: UpdateScheduledQueryResponse
  property_count: 20
  slug: amazon-cloudwatch-update-scheduled-query-response
- name: UpdateServiceLevelObjectiveInput
  property_count: 7
  slug: amazon-cloudwatch-update-service-level-objective-input
- name: Alarm
  property_count: 19
  slug: cloudwatch-alarm
- name: Dashboard
  property_count: 4
  slug: cloudwatch-dashboard
- name: DescribeAlarmsResponse
  property_count: 2
  slug: cloudwatch-describe-alarms-response
- name: GetDashboardResponse
  property_count: 3
  slug: cloudwatch-get-dashboard-response
- name: GetMetricDataResponse
  property_count: 2
  slug: cloudwatch-get-metric-data-response
- name: GetMetricStatisticsResponse
  property_count: 2
  slug: cloudwatch-get-metric-statistics-response
- name: ListDashboardsResponse
  property_count: 2
  slug: cloudwatch-list-dashboards-response
- name: ListMetricsResponse
  property_count: 2
  slug: cloudwatch-list-metrics-response
- name: Metric
  property_count: 3
  slug: cloudwatch-metric
- name: PutDashboardResponse
  property_count: 1
  slug: cloudwatch-put-dashboard-response
json_structures:
- name: Cloudwatch Alarm Structure
  property_count: 19
  slug: cloudwatch-alarm-structure
- name: Cloudwatch Dashboard Structure
  property_count: 4
  slug: cloudwatch-dashboard-structure
- name: Cloudwatch Describe Alarms Response Structure
  property_count: 2
  slug: cloudwatch-describe-alarms-response-structure
- name: Cloudwatch Get Dashboard Response Structure
  property_count: 3
  slug: cloudwatch-get-dashboard-response-structure
- name: Cloudwatch Get Metric Data Response Structure
  property_count: 2
  slug: cloudwatch-get-metric-data-response-structure
- name: Cloudwatch Get Metric Statistics Response Structure
  property_count: 2
  slug: cloudwatch-get-metric-statistics-response-structure
- name: Cloudwatch List Dashboards Response Structure
  property_count: 2
  slug: cloudwatch-list-dashboards-response-structure
- name: Cloudwatch List Metrics Response Structure
  property_count: 2
  slug: cloudwatch-list-metrics-response-structure
- name: Cloudwatch Metric Structure
  property_count: 3
  slug: cloudwatch-metric-structure
- name: Cloudwatch Put Dashboard Response Structure
  property_count: 1
  slug: cloudwatch-put-dashboard-response-structure
jsonld:
- class_count: 10
  name: Amazon Cloudwatch Context
  property_count: 32
  slug: amazon-cloudwatch-context
layout: provider
mcp_servers:
- description: Official AWS Labs CloudWatch MCP server. Runs locally (stdio) on the same host as the LLM client and uses the caller's AWS credentials to expose CloudWatch metrics, PromQL, alarms, and Logs Insights f
  name: Amazon CloudWatch MCP Server
  slug: awslabs-cloudwatch-mcp-server
modified: '2026-09-16'
name: Amazon CloudWatch
nav: Providers
network: true
overview: 'Amazon CloudWatch is listed with 48 APIs on the [APIs.io](https://apis.io/) network, including Alarms API, Dashboards API, Metrics API, and 45 more. Tagged areas include Amazon Web Services, CloudWatch, Monitoring, Observability, and Metrics.


  The Amazon CloudWatch catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon CloudWatch''s developer surface includes CLI, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 48 more developer resources.'
plans:
- name: Amazon CloudWatch Plans Pricing
  plan_count: 16
  slug: amazon-cloudwatch-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 7
  name: Amazon CloudWatch Rate Limits
  slug: amazon-cloudwatch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon CloudWatch — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-cloudwatch-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon CloudWatch API Rules
  rule_count: 62
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 4
  slug: amazon-cloudwatch-rules
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Amazon CloudWatch API Rules
  rule_count: 25
  severity_counts:
    error: 12
    hint: 0
    info: 3
    warn: 10
  slug: amazon-cloudwatch-spectral-rules
score:
  band: exemplar
  composite: 79.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 76.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.84
  coverage:
    artifact_dirs: 47
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 81.5
    developer_ergonomics: 82.0
    discoverability: 78.3
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 79.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 47
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-cloudwatch/amazon-cloudwatch-2026-07-25T195951.png
security:
- kind: authentication
  name: Amazon CloudWatch Authentication
  slug: amazon-cloudwatch-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon CloudWatch Domain Security
  slug: amazon-cloudwatch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon CloudWatch Vulnerability Disclosure
  slug: amazon-cloudwatch-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon CloudWatch Trust Center
  slug: amazon-cloudwatch-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 1
skills:
- name: publish-and-alarm-on-metric
  slug: amazon-cloudwatch-publish-and-alarm-on-metric
  url: https://artifacts.apis.io/amazon-cloudwatch/skills/amazon-cloudwatch-publish-and-alarm-on-metric.md
slug: amazon-cloudwatch
tags:
- Amazon Web Services
- CloudWatch
- Monitoring
- Observability
- Metrics
- Logs
use_cases:
- description: Monitor EC2, RDS, Lambda, and other AWS resources with built-in metrics.
  name: Infrastructure Monitoring
- description: Track application performance metrics and detect latency or error rate spikes.
  name: Application Performance
- description: Aggregate and query application logs for troubleshooting and analytics.
  name: Log Analysis
- description: Trigger auto-scaling, Lambda functions, or SNS alerts based on metric alarms.
  name: Automated Remediation
website: https://aws.amazon.com/cloudwatch/
---
