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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: AWS CloudWatch Agentic Access
  operation_count: 25
  slug: cloudwatch-agentic-access
  summary_line: 25 operations · 18 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: API for automatic instrumentation and monitoring of application services with service level objectives.
  name: Amazon CloudWatch Application Signals API
  slug: amazon-cloudwatch-application-signals-api
- description: API for active network monitoring to identify network issues within AWS or company networks using synthetic probes.
  name: Amazon CloudWatch Network Monitor API
  slug: amazon-cloudwatch-network-monitor-api
- baseURL: https://monitoring.amazonaws.com
  baseurl_source: declared
  description: Operations for creating, managing, and querying CloudWatch alarms
  name: AWS CloudWatch Alarms API
  phrasing_intents:
  - id: PutMetricAlarm
    intent: Create or update a CloudWatch alarm
    question: How do I create a CloudWatch alarm that triggers when a metric crosses a threshold?
  - id: DescribeAlarms
    intent: List CloudWatch alarms
    question: Which CloudWatch alarms are currently in the ALARM state?
  - id: DescribeAlarmsForMetric
    intent: List alarms for a metric
    question: Which alarms are watching a particular metric?
  - id: DescribeAlarmHistory
    intent: Get an alarm's history
    question: What state changes has an alarm gone through over the last week?
  - id: DeleteAlarms
    intent: Delete CloudWatch alarms
    question: How do I remove a CloudWatch alarm I no longer need?
  - id: SetAlarmState
    intent: Temporarily set an alarm's state
    question: Can I test my alarm actions by forcing an alarm into the ALARM state?
  - id: EnableAlarmActions
    intent: Enable actions on alarms
    question: How do I turn alarm actions back on after disabling them?
  - id: DisableAlarmActions
    intent: Disable actions on alarms
    question: How do I stop alarm actions from firing while I fix a problem?
  phrasing_ops: 8
  slug: cloudwatch-alarms-api
- baseURL: https://monitoring.amazonaws.com
  baseurl_source: declared
  description: Operations for CloudWatch anomaly detection models
  name: AWS CloudWatch Anomaly Detection API
  phrasing_intents:
  - id: PutAnomalyDetector
    intent: Create an anomaly detection model for a metric
    question: How do I train CloudWatch to spot anomalies in a metric?
  - id: DescribeAnomalyDetectors
    intent: List anomaly detection models
    question: Which anomaly detectors have I created?
  - id: DeleteAnomalyDetector
    intent: Delete an anomaly detection model
    question: How do I remove an anomaly detector I no longer need?
  phrasing_ops: 3
  slug: cloudwatch-anomaly-detection-api
- baseURL: https://monitoring.amazonaws.com
  baseurl_source: declared
  description: Operations for composite alarms that aggregate multiple alarm states
  name: AWS CloudWatch Composite Alarms API
  phrasing_intents:
  - id: PutCompositeAlarm
    intent: Create or update a composite alarm
    question: How do I combine several alarms into one composite alarm?
  phrasing_ops: 1
  slug: cloudwatch-composite-alarms-api
- baseURL: https://monitoring.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing CloudWatch dashboards
  name: AWS CloudWatch Dashboards API
  phrasing_intents:
  - id: PutDashboard
    intent: Create or update a CloudWatch dashboard
    question: How do I create a dashboard to show my EC2 instance metrics?
  - id: GetDashboard
    intent: Get a CloudWatch dashboard's definition
    question: How do I copy a dashboard's JSON definition to recreate it?
  - id: ListDashboards
    intent: List CloudWatch dashboards
    question: Which dashboards do I have in CloudWatch?
  - id: DeleteDashboards
    intent: Delete CloudWatch dashboards
    question: How do I delete several dashboards at once?
  phrasing_ops: 4
  slug: cloudwatch-dashboards-api
- baseURL: https://monitoring.amazonaws.com
  baseurl_source: declared
  description: Operations for managing metric streams
  name: AWS CloudWatch Metric Streams API
  phrasing_intents:
  - id: PutMetricStream
    intent: Stream CloudWatch metrics to Firehose
    question: How do I stream my CloudWatch metrics to a Kinesis Firehose delivery stream?
  - id: ListMetricStreams
    intent: List metric streams in the account
    question: Which metric streams exist in my account?
  phrasing_ops: 2
  slug: cloudwatch-metric-streams-api
- baseURL: https://monitoring.amazonaws.com
  baseurl_source: declared
  description: Operations for working with CloudWatch metrics and metric data
  name: AWS CloudWatch Metrics API
  phrasing_intents:
  - id: PutMetricData
    intent: Publish custom metric data points
    question: How do I send custom metric data into CloudWatch from my application?
  - id: GetMetricData
    intent: Retrieve aggregated metric values over time
    question: Can I pull back aggregated metric values for several metrics in one request?
  - id: GetMetricStatistics
    intent: Get statistics for a single metric
    question: How do I get average, minimum and maximum values for one metric over a period?
  - id: ListMetrics
    intent: List metrics in a namespace
    question: Which custom metrics have been published in a namespace?
  - id: TagResource
    intent: Tag a CloudWatch alarm or Contributor Insights rule
    question: How do I tag a CloudWatch alarm so I can group it by environment?
  - id: UntagResource
    intent: Remove tags from a CloudWatch resource
    question: How do I remove a tag key from a CloudWatch alarm?
  - id: ListTagsForResource
    intent: List tags on a CloudWatch resource
    question: What tags are attached to a CloudWatch alarm?
  phrasing_ops: 7
  slug: cloudwatch-metrics-api
artifact_total: 355
collections:
- collection_type: postman
  name: AWS CloudWatch Amazon CloudWatch Alarms API
  slug: postman-cloudwatch-alarms-api
- collection_type: postman
  name: AWS CloudWatch Amazon CloudWatch Alarms Anomaly Detection API
  slug: postman-cloudwatch-anomaly-detection-api
- collection_type: postman
  name: AWS CloudWatch Amazon CloudWatch Alarms Composite Alarms API
  slug: postman-cloudwatch-composite-alarms-api
- collection_type: postman
  name: AWS CloudWatch Amazon CloudWatch Alarms Dashboards API
  slug: postman-cloudwatch-dashboards-api
- collection_type: postman
  name: AWS CloudWatch Amazon CloudWatch Alarms Metric Streams API
  slug: postman-cloudwatch-metric-streams-api
- collection_type: postman
  name: AWS CloudWatch Amazon CloudWatch Alarms Metrics API
  slug: postman-cloudwatch-metrics-api
- collection_type: open
  name: AWS CloudWatch Amazon CloudWatch Alarms API
  slug: open-cloudwatch-alarms-api
- collection_type: open
  name: AWS CloudWatch Amazon CloudWatch Alarms Anomaly Detection API
  slug: open-cloudwatch-anomaly-detection-api
- collection_type: open
  name: AWS CloudWatch Amazon CloudWatch Alarms Composite Alarms API
  slug: open-cloudwatch-composite-alarms-api
- collection_type: open
  name: AWS CloudWatch Amazon CloudWatch Alarms Dashboards API
  slug: open-cloudwatch-dashboards-api
- collection_type: open
  name: AWS CloudWatch Amazon CloudWatch Alarms Metric Streams API
  slug: open-cloudwatch-metric-streams-api
- collection_type: open
  name: AWS CloudWatch Amazon CloudWatch Alarms Metrics API
  slug: open-cloudwatch-metrics-api
- collection_type: open
  name: AWS CloudWatch Amazon CloudWatch API
  slug: open-cloudwatch
common:
- group: commercial
  href: https://artifacts.apis.io/cloudwatch/plans/cloudwatch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudwatch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudwatch/rate-limits/cloudwatch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudwatch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudwatch/finops/cloudwatch-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudwatch-finops.yml
- group: other
  href: https://artifacts.apis.io/cloudwatch/capabilities/cloudwatch-capability-edges.yml
  title: AWS CloudWatch Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudwatch-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/aws-cloudwatch/overview
- group: agent
  href: https://artifacts.apis.io/cloudwatch/agentic-access/cloudwatch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudwatch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloudwatch/security/cloudwatch-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cloudwatch-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cloudwatch/security/cloudwatch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cloudwatch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloudwatch/security/cloudwatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudwatch-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cloudwatch/authentication/cloudwatch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudwatch-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/aws/category/management-tools/amazon-cloudwatch/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/cloudwatch/faqs/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aws.amazon.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: operate
  title: ''
  type: ChangeLog
  url: https://aws.amazon.com/releasenotes/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/cloudwatch/pricing/
- group: other
  title: ''
  type: Features
  url: https://aws.amazon.com/cloudwatch/features/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/cloudwatch/
- group: build
  title: ''
  type: SDKs
  url: https://aws.amazon.com/tools/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/cloudwatch/
- group: docs
  href: https://artifacts.apis.io/cloudwatch/openapi/_original/cloudwatch-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/cloudwatch-openapi.yml
- group: docs
  href: https://artifacts.apis.io/cloudwatch/json-schema/cloudwatch-alarm-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cloudwatch-alarm-schema.json
- group: design
  href: https://artifacts.apis.io/cloudwatch/json-ld/cloudwatch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudwatch-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudwatch/rules/cloudwatch-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/cloudwatch-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudwatch/vocabulary/cloudwatch-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudwatch-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/cloudwatch/terms/cloudwatch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudwatch-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/cloudwatch/ai-preferences/cloudwatch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloudwatch-ai-preferences.yml
created: '2024-01-15'
description: Amazon CloudWatch is a monitoring and observability service that provides data and actionable insights for AWS, hybrid, and on-premises applications and infrastructure resources.
examples:
- key_count: 6
  name: AWS CloudWatch Alarm History Item Example
  slug: cloudwatch-alarm-history-item-example
- key_count: 2
  name: AWS CloudWatch Anomaly Detector Configuration Example
  slug: cloudwatch-anomaly-detector-configuration-example
- key_count: 5
  name: AWS CloudWatch Anomaly Detector Example
  slug: cloudwatch-anomaly-detector-example
- key_count: 0
  name: AWS CloudWatch Comparison Operator Example
  slug: cloudwatch-comparison-operator-example
- key_count: 18
  name: AWS CloudWatch Composite Alarm Example
  slug: cloudwatch-composite-alarm-example
- key_count: 1
  name: AWS CloudWatch Dashboard Body Example
  slug: cloudwatch-dashboard-body-example
- key_count: 4
  name: AWS CloudWatch Dashboard Entry Example
  slug: cloudwatch-dashboard-entry-example
- key_count: 2
  name: AWS CloudWatch Dashboard Validation Message Example
  slug: cloudwatch-dashboard-validation-message-example
- key_count: 6
  name: AWS CloudWatch Dashboard Widget Example
  slug: cloudwatch-dashboard-widget-example
- key_count: 7
  name: AWS CloudWatch Datapoint Example
  slug: cloudwatch-datapoint-example
- key_count: 1
  name: AWS CloudWatch Delete Alarms Input Example
  slug: cloudwatch-delete-alarms-input-example
- key_count: 4
  name: AWS CloudWatch Delete Anomaly Detector Input Example
  slug: cloudwatch-delete-anomaly-detector-input-example
- key_count: 1
  name: AWS CloudWatch Delete Dashboards Input Example
  slug: cloudwatch-delete-dashboards-input-example
- key_count: 6
  name: AWS CloudWatch Deletealarms Example
  slug: cloudwatch-deletealarms-example
- key_count: 6
  name: AWS CloudWatch Deleteanomalydetector Example
  slug: cloudwatch-deleteanomalydetector-example
- key_count: 6
  name: AWS CloudWatch Deletedashboards Example
  slug: cloudwatch-deletedashboards-example
- key_count: 8
  name: AWS CloudWatch Describe Alarm History Input Example
  slug: cloudwatch-describe-alarm-history-input-example
- key_count: 2
  name: AWS CloudWatch Describe Alarm History Output Example
  slug: cloudwatch-describe-alarm-history-output-example
- key_count: 5
  name: AWS CloudWatch Describe Alarms For Metric Input Example
  slug: cloudwatch-describe-alarms-for-metric-input-example
- key_count: 1
  name: AWS CloudWatch Describe Alarms For Metric Output Example
  slug: cloudwatch-describe-alarms-for-metric-output-example
- key_count: 8
  name: AWS CloudWatch Describe Alarms Input Example
  slug: cloudwatch-describe-alarms-input-example
- key_count: 3
  name: AWS CloudWatch Describe Alarms Output Example
  slug: cloudwatch-describe-alarms-output-example
- key_count: 6
  name: AWS CloudWatch Describe Anomaly Detectors Input Example
  slug: cloudwatch-describe-anomaly-detectors-input-example
- key_count: 2
  name: AWS CloudWatch Describe Anomaly Detectors Output Example
  slug: cloudwatch-describe-anomaly-detectors-output-example
- key_count: 6
  name: AWS CloudWatch Describealarmhistory Example
  slug: cloudwatch-describealarmhistory-example
- key_count: 6
  name: AWS CloudWatch Describealarms Example
  slug: cloudwatch-describealarms-example
- key_count: 6
  name: AWS CloudWatch Describealarmsformetric Example
  slug: cloudwatch-describealarmsformetric-example
- key_count: 6
  name: AWS CloudWatch Describeanomalydetectors Example
  slug: cloudwatch-describeanomalydetectors-example
- key_count: 2
  name: AWS CloudWatch Dimension Example
  slug: cloudwatch-dimension-example
- key_count: 2
  name: AWS CloudWatch Dimension Filter Example
  slug: cloudwatch-dimension-filter-example
- key_count: 1
  name: AWS CloudWatch Disable Alarm Actions Input Example
  slug: cloudwatch-disable-alarm-actions-input-example
- key_count: 6
  name: AWS CloudWatch Disablealarmactions Example
  slug: cloudwatch-disablealarmactions-example
- key_count: 1
  name: AWS CloudWatch Enable Alarm Actions Input Example
  slug: cloudwatch-enable-alarm-actions-input-example
- key_count: 6
  name: AWS CloudWatch Enablealarmactions Example
  slug: cloudwatch-enablealarmactions-example
- key_count: 2
  name: AWS CloudWatch Error Response Example
  slug: cloudwatch-error-response-example
- key_count: 1
  name: AWS CloudWatch Get Dashboard Input Example
  slug: cloudwatch-get-dashboard-input-example
- key_count: 3
  name: AWS CloudWatch Get Dashboard Output Example
  slug: cloudwatch-get-dashboard-output-example
- key_count: 7
  name: AWS CloudWatch Get Metric Data Input Example
  slug: cloudwatch-get-metric-data-input-example
- key_count: 3
  name: AWS CloudWatch Get Metric Data Output Example
  slug: cloudwatch-get-metric-data-output-example
- key_count: 8
  name: AWS CloudWatch Get Metric Statistics Input Example
  slug: cloudwatch-get-metric-statistics-input-example
- key_count: 2
  name: AWS CloudWatch Get Metric Statistics Output Example
  slug: cloudwatch-get-metric-statistics-output-example
- key_count: 6
  name: AWS CloudWatch Getdashboard Example
  slug: cloudwatch-getdashboard-example
- key_count: 6
  name: AWS CloudWatch Getmetricdata Example
  slug: cloudwatch-getmetricdata-example
- key_count: 6
  name: AWS CloudWatch Getmetricstatistics Example
  slug: cloudwatch-getmetricstatistics-example
- key_count: 2
  name: AWS CloudWatch List Dashboards Input Example
  slug: cloudwatch-list-dashboards-input-example
- key_count: 2
  name: AWS CloudWatch List Dashboards Output Example
  slug: cloudwatch-list-dashboards-output-example
- key_count: 2
  name: AWS CloudWatch List Metric Streams Input Example
  slug: cloudwatch-list-metric-streams-input-example
- key_count: 2
  name: AWS CloudWatch List Metric Streams Output Example
  slug: cloudwatch-list-metric-streams-output-example
- key_count: 7
  name: AWS CloudWatch List Metrics Input Example
  slug: cloudwatch-list-metrics-input-example
- key_count: 3
  name: AWS CloudWatch List Metrics Output Example
  slug: cloudwatch-list-metrics-output-example
- key_count: 1
  name: AWS CloudWatch List Tags For Resource Input Example
  slug: cloudwatch-list-tags-for-resource-input-example
- key_count: 1
  name: AWS CloudWatch List Tags For Resource Output Example
  slug: cloudwatch-list-tags-for-resource-output-example
- key_count: 6
  name: AWS CloudWatch Listdashboards Example
  slug: cloudwatch-listdashboards-example
- key_count: 6
  name: AWS CloudWatch Listmetrics Example
  slug: cloudwatch-listmetrics-example
- key_count: 6
  name: AWS CloudWatch Listmetricstreams Example
  slug: cloudwatch-listmetricstreams-example
- key_count: 6
  name: AWS CloudWatch Listtagsforresource Example
  slug: cloudwatch-listtagsforresource-example
- key_count: 2
  name: AWS CloudWatch Message Data Example
  slug: cloudwatch-message-data-example
- key_count: 24
  name: AWS CloudWatch Metric Alarm Example
  slug: cloudwatch-metric-alarm-example
- key_count: 1
  name: AWS CloudWatch Metric Characteristics Example
  slug: cloudwatch-metric-characteristics-example
- key_count: 6
  name: AWS CloudWatch Metric Data Query Example
  slug: cloudwatch-metric-data-query-example
- key_count: 6
  name: AWS CloudWatch Metric Data Result Example
  slug: cloudwatch-metric-data-result-example
- key_count: 7
  name: AWS CloudWatch Metric Datum Example
  slug: cloudwatch-metric-datum-example
- key_count: 3
  name: AWS CloudWatch Metric Example
  slug: cloudwatch-metric-example
- key_count: 1
  name: AWS CloudWatch Metric Math Anomaly Detector Example
  slug: cloudwatch-metric-math-anomaly-detector-example
- key_count: 2
  name: AWS CloudWatch Metric Stat Example
  slug: cloudwatch-metric-stat-example
- key_count: 7
  name: AWS CloudWatch Metric Stream Entry Example
  slug: cloudwatch-metric-stream-entry-example
- key_count: 2
  name: AWS CloudWatch Metric Stream Filter Example
  slug: cloudwatch-metric-stream-filter-example
- key_count: 4
  name: AWS CloudWatch Put Anomaly Detector Input Example
  slug: cloudwatch-put-anomaly-detector-input-example
- key_count: 11
  name: AWS CloudWatch Put Composite Alarm Input Example
  slug: cloudwatch-put-composite-alarm-input-example
- key_count: 2
  name: AWS CloudWatch Put Dashboard Input Example
  slug: cloudwatch-put-dashboard-input-example
- key_count: 1
  name: AWS CloudWatch Put Dashboard Output Example
  slug: cloudwatch-put-dashboard-output-example
- key_count: 19
  name: AWS CloudWatch Put Metric Alarm Input Example
  slug: cloudwatch-put-metric-alarm-input-example
- key_count: 2
  name: AWS CloudWatch Put Metric Data Input Example
  slug: cloudwatch-put-metric-data-input-example
- key_count: 8
  name: AWS CloudWatch Put Metric Stream Input Example
  slug: cloudwatch-put-metric-stream-input-example
- key_count: 1
  name: AWS CloudWatch Put Metric Stream Output Example
  slug: cloudwatch-put-metric-stream-output-example
- key_count: 6
  name: AWS CloudWatch Putanomalydetector Example
  slug: cloudwatch-putanomalydetector-example
- key_count: 6
  name: AWS CloudWatch Putcompositealarm Example
  slug: cloudwatch-putcompositealarm-example
- key_count: 6
  name: AWS CloudWatch Putdashboard Example
  slug: cloudwatch-putdashboard-example
- key_count: 6
  name: AWS CloudWatch Putmetricalarm Example
  slug: cloudwatch-putmetricalarm-example
- key_count: 6
  name: AWS CloudWatch Putmetricdata Example
  slug: cloudwatch-putmetricdata-example
- key_count: 6
  name: AWS CloudWatch Putmetricstream Example
  slug: cloudwatch-putmetricstream-example
- key_count: 2
  name: AWS CloudWatch Range Example
  slug: cloudwatch-range-example
- key_count: 3
  name: AWS CloudWatch Set Alarm State Input Example
  slug: cloudwatch-set-alarm-state-input-example
- key_count: 6
  name: AWS CloudWatch Setalarmstate Example
  slug: cloudwatch-setalarmstate-example
- key_count: 5
  name: AWS CloudWatch Single Metric Anomaly Detector Example
  slug: cloudwatch-single-metric-anomaly-detector-example
- key_count: 0
  name: AWS CloudWatch Standard Unit Example
  slug: cloudwatch-standard-unit-example
- key_count: 0
  name: AWS CloudWatch State Value Example
  slug: cloudwatch-state-value-example
- key_count: 0
  name: AWS CloudWatch Statistic Example
  slug: cloudwatch-statistic-example
- key_count: 4
  name: AWS CloudWatch Statistic Set Example
  slug: cloudwatch-statistic-set-example
- key_count: 2
  name: AWS CloudWatch Tag Example
  slug: cloudwatch-tag-example
- key_count: 2
  name: AWS CloudWatch Tag Resource Input Example
  slug: cloudwatch-tag-resource-input-example
- key_count: 6
  name: AWS CloudWatch Tagresource Example
  slug: cloudwatch-tagresource-example
- key_count: 2
  name: AWS CloudWatch Untag Resource Input Example
  slug: cloudwatch-untag-resource-input-example
- key_count: 6
  name: AWS CloudWatch Untagresource Example
  slug: cloudwatch-untagresource-example
features:
- Unified monitoring across AWS resources with automatic dashboards
- Metric collection and custom metrics publishing
- CloudWatch Alarms with composite alarm support and anomaly detection
- CloudWatch Logs Insights for interactive log analytics
- Synthetics canaries for endpoint and API monitoring
- Real User Monitoring (RUM) for client-side performance
- Internet Monitor for availability and latency tracking
- Application Signals for automatic service instrumentation and SLOs
- Cross-account observability with Observability Access Manager
- Network Monitor for hybrid connectivity health
finops:
- has_sources: true
  method: derived
  name: AWS CloudWatch Finops
  primary_unit: gb ingested
  service_category: ''
  slug: cloudwatch-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- Amazon SNS for alarm notifications
- AWS Lambda for automated remediation
- Amazon EventBridge for event-driven architectures
- AWS X-Ray for distributed tracing
- Amazon Managed Grafana for visualization
- AWS Systems Manager for operational automation
- PagerDuty and Slack via SNS topic subscriptions
- Terraform and CloudFormation for infrastructure as code
json_schemas:
- name: AlarmHistoryItem
  property_count: 6
  slug: cloudwatch-alarm-history-item
- name: Amazon CloudWatch Alarm
  property_count: 29
  slug: cloudwatch-alarm
- name: AlarmHistoryItem
  property_count: 6
  slug: cloudwatch-alarmhistoryitem
- name: AnomalyDetectorConfiguration
  property_count: 2
  slug: cloudwatch-anomaly-detector-configuration
- name: AnomalyDetector
  property_count: 5
  slug: cloudwatch-anomaly-detector
- name: AnomalyDetector
  property_count: 9
  slug: cloudwatch-anomalydetector
- name: AnomalyDetectorConfiguration
  property_count: 2
  slug: cloudwatch-anomalydetectorconfiguration
- name: ComparisonOperator
  property_count: 0
  slug: cloudwatch-comparison-operator
- name: ComparisonOperator
  property_count: 0
  slug: cloudwatch-comparisonoperator
- name: CompositeAlarm
  property_count: 18
  slug: cloudwatch-composite-alarm
- name: CompositeAlarm
  property_count: 19
  slug: cloudwatch-compositealarm
- name: DashboardBody
  property_count: 1
  slug: cloudwatch-dashboard-body
- name: DashboardEntry
  property_count: 4
  slug: cloudwatch-dashboard-entry
- name: DashboardValidationMessage
  property_count: 2
  slug: cloudwatch-dashboard-validation-message
- name: DashboardWidget
  property_count: 6
  slug: cloudwatch-dashboard-widget
- name: DashboardBody
  property_count: 1
  slug: cloudwatch-dashboardbody
- name: DashboardEntry
  property_count: 4
  slug: cloudwatch-dashboardentry
- name: DashboardValidationMessage
  property_count: 2
  slug: cloudwatch-dashboardvalidationmessage
- name: DashboardWidget
  property_count: 6
  slug: cloudwatch-dashboardwidget
- name: Datapoint
  property_count: 7
  slug: cloudwatch-datapoint
- name: DeleteAlarmsInput
  property_count: 1
  slug: cloudwatch-delete-alarms-input
- name: DeleteAnomalyDetectorInput
  property_count: 4
  slug: cloudwatch-delete-anomaly-detector-input
- name: DeleteDashboardsInput
  property_count: 1
  slug: cloudwatch-delete-dashboards-input
- name: DeleteAlarmsInput
  property_count: 1
  slug: cloudwatch-deletealarmsinput
- name: DeleteAnomalyDetectorInput
  property_count: 6
  slug: cloudwatch-deleteanomalydetectorinput
- name: DeleteDashboardsInput
  property_count: 1
  slug: cloudwatch-deletedashboardsinput
- name: DescribeAlarmHistoryInput
  property_count: 8
  slug: cloudwatch-describe-alarm-history-input
- name: DescribeAlarmHistoryOutput
  property_count: 2
  slug: cloudwatch-describe-alarm-history-output
- name: DescribeAlarmsForMetricInput
  property_count: 5
  slug: cloudwatch-describe-alarms-for-metric-input
- name: DescribeAlarmsForMetricOutput
  property_count: 1
  slug: cloudwatch-describe-alarms-for-metric-output
- name: DescribeAlarmsInput
  property_count: 8
  slug: cloudwatch-describe-alarms-input
- name: DescribeAlarmsOutput
  property_count: 3
  slug: cloudwatch-describe-alarms-output
- name: DescribeAnomalyDetectorsInput
  property_count: 6
  slug: cloudwatch-describe-anomaly-detectors-input
- name: DescribeAnomalyDetectorsOutput
  property_count: 2
  slug: cloudwatch-describe-anomaly-detectors-output
- name: DescribeAlarmHistoryInput
  property_count: 8
  slug: cloudwatch-describealarmhistoryinput
- name: DescribeAlarmHistoryOutput
  property_count: 2
  slug: cloudwatch-describealarmhistoryoutput
- name: DescribeAlarmsForMetricInput
  property_count: 7
  slug: cloudwatch-describealarmsformetricinput
- name: DescribeAlarmsForMetricOutput
  property_count: 1
  slug: cloudwatch-describealarmsformetricoutput
- name: DescribeAlarmsInput
  property_count: 9
  slug: cloudwatch-describealarmsinput
- name: DescribeAlarmsOutput
  property_count: 3
  slug: cloudwatch-describealarmsoutput
- name: DescribeAnomalyDetectorsInput
  property_count: 6
  slug: cloudwatch-describeanomalydetectorsinput
- name: DescribeAnomalyDetectorsOutput
  property_count: 2
  slug: cloudwatch-describeanomalydetectorsoutput
- name: DimensionFilter
  property_count: 2
  slug: cloudwatch-dimension-filter
- name: Dimension
  property_count: 2
  slug: cloudwatch-dimension
- name: DimensionFilter
  property_count: 2
  slug: cloudwatch-dimensionfilter
- name: DisableAlarmActionsInput
  property_count: 1
  slug: cloudwatch-disable-alarm-actions-input
- name: DisableAlarmActionsInput
  property_count: 1
  slug: cloudwatch-disablealarmactionsinput
- name: EnableAlarmActionsInput
  property_count: 1
  slug: cloudwatch-enable-alarm-actions-input
- name: EnableAlarmActionsInput
  property_count: 1
  slug: cloudwatch-enablealarmactionsinput
- name: ErrorResponse
  property_count: 2
  slug: cloudwatch-error-response
- name: ErrorResponse
  property_count: 2
  slug: cloudwatch-errorresponse
- name: GetDashboardInput
  property_count: 1
  slug: cloudwatch-get-dashboard-input
- name: GetDashboardOutput
  property_count: 3
  slug: cloudwatch-get-dashboard-output
- name: GetMetricDataInput
  property_count: 7
  slug: cloudwatch-get-metric-data-input
- name: GetMetricDataOutput
  property_count: 3
  slug: cloudwatch-get-metric-data-output
- name: GetMetricStatisticsInput
  property_count: 8
  slug: cloudwatch-get-metric-statistics-input
- name: GetMetricStatisticsOutput
  property_count: 2
  slug: cloudwatch-get-metric-statistics-output
- name: GetDashboardInput
  property_count: 1
  slug: cloudwatch-getdashboardinput
- name: GetDashboardOutput
  property_count: 3
  slug: cloudwatch-getdashboardoutput
- name: GetMetricDataInput
  property_count: 7
  slug: cloudwatch-getmetricdatainput
- name: GetMetricDataOutput
  property_count: 3
  slug: cloudwatch-getmetricdataoutput
- name: GetMetricStatisticsInput
  property_count: 9
  slug: cloudwatch-getmetricstatisticsinput
- name: GetMetricStatisticsOutput
  property_count: 2
  slug: cloudwatch-getmetricstatisticsoutput
- name: ListDashboardsInput
  property_count: 2
  slug: cloudwatch-list-dashboards-input
- name: ListDashboardsOutput
  property_count: 2
  slug: cloudwatch-list-dashboards-output
- name: ListMetricStreamsInput
  property_count: 2
  slug: cloudwatch-list-metric-streams-input
- name: ListMetricStreamsOutput
  property_count: 2
  slug: cloudwatch-list-metric-streams-output
- name: ListMetricsInput
  property_count: 7
  slug: cloudwatch-list-metrics-input
- name: ListMetricsOutput
  property_count: 3
  slug: cloudwatch-list-metrics-output
- name: ListTagsForResourceInput
  property_count: 1
  slug: cloudwatch-list-tags-for-resource-input
- name: ListTagsForResourceOutput
  property_count: 1
  slug: cloudwatch-list-tags-for-resource-output
- name: ListDashboardsInput
  property_count: 2
  slug: cloudwatch-listdashboardsinput
- name: ListDashboardsOutput
  property_count: 2
  slug: cloudwatch-listdashboardsoutput
- name: ListMetricsInput
  property_count: 7
  slug: cloudwatch-listmetricsinput
- name: ListMetricsOutput
  property_count: 3
  slug: cloudwatch-listmetricsoutput
- name: ListMetricStreamsInput
  property_count: 2
  slug: cloudwatch-listmetricstreamsinput
- name: ListMetricStreamsOutput
  property_count: 2
  slug: cloudwatch-listmetricstreamsoutput
- name: ListTagsForResourceInput
  property_count: 1
  slug: cloudwatch-listtagsforresourceinput
- name: ListTagsForResourceOutput
  property_count: 1
  slug: cloudwatch-listtagsforresourceoutput
- name: MessageData
  property_count: 2
  slug: cloudwatch-message-data
- name: MessageData
  property_count: 2
  slug: cloudwatch-messagedata
- name: MetricAlarm
  property_count: 24
  slug: cloudwatch-metric-alarm
- name: MetricCharacteristics
  property_count: 1
  slug: cloudwatch-metric-characteristics
- name: MetricDataQuery
  property_count: 6
  slug: cloudwatch-metric-data-query
- name: MetricDataResult
  property_count: 6
  slug: cloudwatch-metric-data-result
- name: MetricDatum
  property_count: 7
  slug: cloudwatch-metric-datum
- name: MetricMathAnomalyDetector
  property_count: 1
  slug: cloudwatch-metric-math-anomaly-detector
- name: Metric
  property_count: 3
  slug: cloudwatch-metric
- name: MetricStat
  property_count: 2
  slug: cloudwatch-metric-stat
- name: MetricStreamEntry
  property_count: 7
  slug: cloudwatch-metric-stream-entry
- name: MetricStreamFilter
  property_count: 2
  slug: cloudwatch-metric-stream-filter
- name: MetricAlarm
  property_count: 28
  slug: cloudwatch-metricalarm
- name: MetricCharacteristics
  property_count: 1
  slug: cloudwatch-metriccharacteristics
- name: MetricDataQuery
  property_count: 7
  slug: cloudwatch-metricdataquery
- name: MetricDataResult
  property_count: 6
  slug: cloudwatch-metricdataresult
- name: MetricDatum
  property_count: 9
  slug: cloudwatch-metricdatum
- name: MetricMathAnomalyDetector
  property_count: 1
  slug: cloudwatch-metricmathanomalydetector
- name: MetricStat
  property_count: 4
  slug: cloudwatch-metricstat
- name: MetricStreamEntry
  property_count: 7
  slug: cloudwatch-metricstreamentry
- name: MetricStreamFilter
  property_count: 2
  slug: cloudwatch-metricstreamfilter
- name: PutAnomalyDetectorInput
  property_count: 4
  slug: cloudwatch-put-anomaly-detector-input
- name: PutCompositeAlarmInput
  property_count: 11
  slug: cloudwatch-put-composite-alarm-input
- name: PutDashboardInput
  property_count: 2
  slug: cloudwatch-put-dashboard-input
- name: PutDashboardOutput
  property_count: 1
  slug: cloudwatch-put-dashboard-output
- name: PutMetricAlarmInput
  property_count: 19
  slug: cloudwatch-put-metric-alarm-input
- name: PutMetricDataInput
  property_count: 2
  slug: cloudwatch-put-metric-data-input
- name: PutMetricStreamInput
  property_count: 8
  slug: cloudwatch-put-metric-stream-input
- name: PutMetricStreamOutput
  property_count: 1
  slug: cloudwatch-put-metric-stream-output
- name: PutAnomalyDetectorInput
  property_count: 8
  slug: cloudwatch-putanomalydetectorinput
- name: PutCompositeAlarmInput
  property_count: 11
  slug: cloudwatch-putcompositealarminput
- name: PutDashboardInput
  property_count: 2
  slug: cloudwatch-putdashboardinput
- name: PutDashboardOutput
  property_count: 1
  slug: cloudwatch-putdashboardoutput
- name: PutMetricAlarmInput
  property_count: 22
  slug: cloudwatch-putmetricalarminput
- name: PutMetricDataInput
  property_count: 2
  slug: cloudwatch-putmetricdatainput
- name: PutMetricStreamInput
  property_count: 8
  slug: cloudwatch-putmetricstreaminput
- name: PutMetricStreamOutput
  property_count: 1
  slug: cloudwatch-putmetricstreamoutput
- name: Range
  property_count: 2
  slug: cloudwatch-range
- name: SetAlarmStateInput
  property_count: 3
  slug: cloudwatch-set-alarm-state-input
- name: SetAlarmStateInput
  property_count: 4
  slug: cloudwatch-setalarmstateinput
- name: SingleMetricAnomalyDetector
  property_count: 5
  slug: cloudwatch-single-metric-anomaly-detector
- name: SingleMetricAnomalyDetector
  property_count: 5
  slug: cloudwatch-singlemetricanomalydetector
- name: StandardUnit
  property_count: 0
  slug: cloudwatch-standard-unit
- name: StandardUnit
  property_count: 0
  slug: cloudwatch-standardunit
- name: StateValue
  property_count: 0
  slug: cloudwatch-state-value
- name: StateValue
  property_count: 0
  slug: cloudwatch-statevalue
- name: Statistic
  property_count: 0
  slug: cloudwatch-statistic
- name: StatisticSet
  property_count: 4
  slug: cloudwatch-statistic-set
- name: StatisticSet
  property_count: 4
  slug: cloudwatch-statisticset
- name: TagResourceInput
  property_count: 2
  slug: cloudwatch-tag-resource-input
- name: Tag
  property_count: 2
  slug: cloudwatch-tag
- name: TagResourceInput
  property_count: 2
  slug: cloudwatch-tagresourceinput
- name: UntagResourceInput
  property_count: 2
  slug: cloudwatch-untag-resource-input
- name: UntagResourceInput
  property_count: 2
  slug: cloudwatch-untagresourceinput
json_structures:
- name: AWS CloudWatch Alarm History Item Structure
  property_count: 6
  slug: cloudwatch-alarm-history-item-structure
- name: AWS CloudWatch Anomaly Detector Configuration Structure
  property_count: 2
  slug: cloudwatch-anomaly-detector-configuration-structure
- name: AWS CloudWatch Anomaly Detector Structure
  property_count: 5
  slug: cloudwatch-anomaly-detector-structure
- name: AWS CloudWatch Comparison Operator Structure
  property_count: 0
  slug: cloudwatch-comparison-operator-structure
- name: AWS CloudWatch Composite Alarm Structure
  property_count: 18
  slug: cloudwatch-composite-alarm-structure
- name: AWS CloudWatch Dashboard Body Structure
  property_count: 1
  slug: cloudwatch-dashboard-body-structure
- name: AWS CloudWatch Dashboard Entry Structure
  property_count: 4
  slug: cloudwatch-dashboard-entry-structure
- name: AWS CloudWatch Dashboard Validation Message Structure
  property_count: 2
  slug: cloudwatch-dashboard-validation-message-structure
- name: AWS CloudWatch Dashboard Widget Structure
  property_count: 6
  slug: cloudwatch-dashboard-widget-structure
- name: AWS CloudWatch Datapoint Structure
  property_count: 7
  slug: cloudwatch-datapoint-structure
- name: AWS CloudWatch Delete Alarms Input Structure
  property_count: 1
  slug: cloudwatch-delete-alarms-input-structure
- name: AWS CloudWatch Delete Anomaly Detector Input Structure
  property_count: 4
  slug: cloudwatch-delete-anomaly-detector-input-structure
- name: AWS CloudWatch Delete Dashboards Input Structure
  property_count: 1
  slug: cloudwatch-delete-dashboards-input-structure
- name: AWS CloudWatch Describe Alarm History Input Structure
  property_count: 8
  slug: cloudwatch-describe-alarm-history-input-structure
- name: AWS CloudWatch Describe Alarm History Output Structure
  property_count: 2
  slug: cloudwatch-describe-alarm-history-output-structure
- name: AWS CloudWatch Describe Alarms For Metric Input Structure
  property_count: 5
  slug: cloudwatch-describe-alarms-for-metric-input-structure
- name: AWS CloudWatch Describe Alarms For Metric Output Structure
  property_count: 1
  slug: cloudwatch-describe-alarms-for-metric-output-structure
- name: AWS CloudWatch Describe Alarms Input Structure
  property_count: 8
  slug: cloudwatch-describe-alarms-input-structure
- name: AWS CloudWatch Describe Alarms Output Structure
  property_count: 3
  slug: cloudwatch-describe-alarms-output-structure
- name: AWS CloudWatch Describe Anomaly Detectors Input Structure
  property_count: 6
  slug: cloudwatch-describe-anomaly-detectors-input-structure
- name: AWS CloudWatch Describe Anomaly Detectors Output Structure
  property_count: 2
  slug: cloudwatch-describe-anomaly-detectors-output-structure
- name: AWS CloudWatch Dimension Filter Structure
  property_count: 2
  slug: cloudwatch-dimension-filter-structure
- name: AWS CloudWatch Dimension Structure
  property_count: 2
  slug: cloudwatch-dimension-structure
- name: AWS CloudWatch Disable Alarm Actions Input Structure
  property_count: 1
  slug: cloudwatch-disable-alarm-actions-input-structure
- name: AWS CloudWatch Enable Alarm Actions Input Structure
  property_count: 1
  slug: cloudwatch-enable-alarm-actions-input-structure
- name: AWS CloudWatch Error Response Structure
  property_count: 2
  slug: cloudwatch-error-response-structure
- name: AWS CloudWatch Get Dashboard Input Structure
  property_count: 1
  slug: cloudwatch-get-dashboard-input-structure
- name: AWS CloudWatch Get Dashboard Output Structure
  property_count: 3
  slug: cloudwatch-get-dashboard-output-structure
- name: AWS CloudWatch Get Metric Data Input Structure
  property_count: 7
  slug: cloudwatch-get-metric-data-input-structure
- name: AWS CloudWatch Get Metric Data Output Structure
  property_count: 3
  slug: cloudwatch-get-metric-data-output-structure
- name: AWS CloudWatch Get Metric Statistics Input Structure
  property_count: 8
  slug: cloudwatch-get-metric-statistics-input-structure
- name: AWS CloudWatch Get Metric Statistics Output Structure
  property_count: 2
  slug: cloudwatch-get-metric-statistics-output-structure
- name: AWS CloudWatch List Dashboards Input Structure
  property_count: 2
  slug: cloudwatch-list-dashboards-input-structure
- name: AWS CloudWatch List Dashboards Output Structure
  property_count: 2
  slug: cloudwatch-list-dashboards-output-structure
- name: AWS CloudWatch List Metric Streams Input Structure
  property_count: 2
  slug: cloudwatch-list-metric-streams-input-structure
- name: AWS CloudWatch List Metric Streams Output Structure
  property_count: 2
  slug: cloudwatch-list-metric-streams-output-structure
- name: AWS CloudWatch List Metrics Input Structure
  property_count: 7
  slug: cloudwatch-list-metrics-input-structure
- name: AWS CloudWatch List Metrics Output Structure
  property_count: 3
  slug: cloudwatch-list-metrics-output-structure
- name: AWS CloudWatch List Tags For Resource Input Structure
  property_count: 1
  slug: cloudwatch-list-tags-for-resource-input-structure
- name: AWS CloudWatch List Tags For Resource Output Structure
  property_count: 1
  slug: cloudwatch-list-tags-for-resource-output-structure
- name: AWS CloudWatch Message Data Structure
  property_count: 2
  slug: cloudwatch-message-data-structure
- name: AWS CloudWatch Metric Alarm Structure
  property_count: 24
  slug: cloudwatch-metric-alarm-structure
- name: AWS CloudWatch Metric Characteristics Structure
  property_count: 1
  slug: cloudwatch-metric-characteristics-structure
- name: AWS CloudWatch Metric Data Query Structure
  property_count: 6
  slug: cloudwatch-metric-data-query-structure
- name: AWS CloudWatch Metric Data Result Structure
  property_count: 6
  slug: cloudwatch-metric-data-result-structure
- name: AWS CloudWatch Metric Datum Structure
  property_count: 7
  slug: cloudwatch-metric-datum-structure
- name: AWS CloudWatch Metric Math Anomaly Detector Structure
  property_count: 1
  slug: cloudwatch-metric-math-anomaly-detector-structure
- name: AWS CloudWatch Metric Stat Structure
  property_count: 2
  slug: cloudwatch-metric-stat-structure
- name: AWS CloudWatch Metric Stream Entry Structure
  property_count: 7
  slug: cloudwatch-metric-stream-entry-structure
- name: AWS CloudWatch Metric Stream Filter Structure
  property_count: 2
  slug: cloudwatch-metric-stream-filter-structure
- name: AWS CloudWatch Metric Structure
  property_count: 3
  slug: cloudwatch-metric-structure
- name: AWS CloudWatch Put Anomaly Detector Input Structure
  property_count: 4
  slug: cloudwatch-put-anomaly-detector-input-structure
- name: AWS CloudWatch Put Composite Alarm Input Structure
  property_count: 11
  slug: cloudwatch-put-composite-alarm-input-structure
- name: AWS CloudWatch Put Dashboard Input Structure
  property_count: 2
  slug: cloudwatch-put-dashboard-input-structure
- name: AWS CloudWatch Put Dashboard Output Structure
  property_count: 1
  slug: cloudwatch-put-dashboard-output-structure
- name: AWS CloudWatch Put Metric Alarm Input Structure
  property_count: 19
  slug: cloudwatch-put-metric-alarm-input-structure
- name: AWS CloudWatch Put Metric Data Input Structure
  property_count: 2
  slug: cloudwatch-put-metric-data-input-structure
- name: AWS CloudWatch Put Metric Stream Input Structure
  property_count: 8
  slug: cloudwatch-put-metric-stream-input-structure
- name: AWS CloudWatch Put Metric Stream Output Structure
  property_count: 1
  slug: cloudwatch-put-metric-stream-output-structure
- name: AWS CloudWatch Range Structure
  property_count: 2
  slug: cloudwatch-range-structure
- name: AWS CloudWatch Set Alarm State Input Structure
  property_count: 3
  slug: cloudwatch-set-alarm-state-input-structure
- name: AWS CloudWatch Single Metric Anomaly Detector Structure
  property_count: 5
  slug: cloudwatch-single-metric-anomaly-detector-structure
- name: AWS CloudWatch Standard Unit Structure
  property_count: 0
  slug: cloudwatch-standard-unit-structure
- name: AWS CloudWatch State Value Structure
  property_count: 0
  slug: cloudwatch-state-value-structure
- name: AWS CloudWatch Statistic Set Structure
  property_count: 4
  slug: cloudwatch-statistic-set-structure
- name: AWS CloudWatch Statistic Structure
  property_count: 0
  slug: cloudwatch-statistic-structure
- name: AWS CloudWatch Structure
  property_count: 0
  slug: cloudwatch-structure
- name: AWS CloudWatch Tag Resource Input Structure
  property_count: 2
  slug: cloudwatch-tag-resource-input-structure
- name: AWS CloudWatch Tag Structure
  property_count: 2
  slug: cloudwatch-tag-structure
- name: AWS CloudWatch Untag Resource Input Structure
  property_count: 2
  slug: cloudwatch-untag-resource-input-structure
jsonld:
- class_count: 0
  name: Cloudwatch Context
  property_count: 0
  slug: cloudwatch-context
layout: provider
modified: '2026-05-19'
name: AWS CloudWatch
nav: Providers
network: true
overview: 'AWS CloudWatch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Alarms API, Anomaly Detection API, Composite Alarms API, and 5 more. Tagged areas include Alarms, Amazon Web Services, Dashboards, Logs, and Metrics.


  The AWS CloudWatch catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  AWS CloudWatch''s developer surface includes authentication, engineering blog, FAQ, support, changelog, pricing, developer console, and 22 more developer resources.'
plans:
- name: AWS CloudWatch Plans Pricing
  plan_count: 15
  slug: cloudwatch-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 10
  name: AWS CloudWatch Rate Limits
  slug: cloudwatch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: AWS CloudWatch — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: cloudwatch-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: AWS CloudWatch API Rules
  rule_count: 15
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 7
  slug: cloudwatch-spectral-rules
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.01
  coverage:
    artifact_dirs: 25
    catalog_earned: 73.0
    catalog_earned_first_party: 12.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 27.3
    contract_quality: 72.7
    developer_ergonomics: 61.6
    discoverability: 57.1
    operational_transparency: 45.2
  previous_composite: 63.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/cloudwatch/cloudwatch-2026-06-20T174619.png
security:
- kind: authentication
  name: AWS CloudWatch Authentication
  slug: cloudwatch-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AWS CloudWatch Domain Security
  slug: cloudwatch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AWS CloudWatch Vulnerability Disclosure
  slug: cloudwatch-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: AWS CloudWatch Trust Center
  slug: cloudwatch-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: cloudwatch
tags:
- Alarms
- Amazon Web Services
- Dashboards
- Logs
- Metrics
- Monitoring
- Observability
use_cases:
- Monitoring application health and setting automated alarms
- Centralized log aggregation and analysis across AWS services
- Tracking end-user experience with real user monitoring
- Proactively detecting API and endpoint issues with synthetic monitoring
- Managing SLOs across microservices architectures
- Monitoring network performance for Direct Connect and VPN
- Cross-account observability for multi-account AWS organizations
- Anomaly detection on metrics to identify unexpected behavior
---
