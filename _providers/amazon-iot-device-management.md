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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 130
  human_in_the_loop: 2
  name: Amazon IoT Device Management Agentic Access
  operation_count: 238
  slug: amazon-iot-device-management-agentic-access
  summary_line: 238 operations · 130 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Accept Certificate Transfer API from Amazon IoT Device Management — 1 operation(s) for accept certificate transfer.
  name: Amazon IoT Device Management Accept Certificate Transfer API
  phrasing_intents:
  - id: AcceptCertificateTransfer
    intent: Accept a pending certificate transfer
    question: How do I accept a certificate transfer that's waiting on me?
  phrasing_ops: 1
  slug: amazon-iot-device-management-accept-certificate-transfer-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Active Violations API from Amazon IoT Device Management — 1 operation(s) for active violations.
  name: Amazon IoT Device Management Active Violations API
  phrasing_intents:
  - id: ListActiveViolations
    intent: List active security profile violations
    question: Which security profiles are currently violating their rules?
  phrasing_ops: 1
  slug: amazon-iot-device-management-active-violations-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Attached Policies API from Amazon IoT Device Management — 1 operation(s) for attached policies.
  name: Amazon IoT Device Management Attached Policies API
  phrasing_intents:
  - id: ListAttachedPolicies
    intent: List policies attached to a thing group
    question: Which IAM policies are attached to a thing group?
  phrasing_ops: 1
  slug: amazon-iot-device-management-attached-policies-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Audit API from Amazon IoT Device Management — 19 operation(s) for audit.
  name: Amazon IoT Device Management Audit API
  phrasing_intents:
  - id: CancelAuditMitigationActionsTask
    intent: Cancel an in-progress audit mitigation task
    question: How do I stop a mitigation task that is already applying actions to findings?
  - id: CancelAuditTask
    intent: Cancel an in-progress audit
    question: How do I stop an audit that is currently running?
  - id: CreateAuditSuppression
    intent: Suppress an audit finding
    question: How do I tell IoT Device Defender to ignore a finding for a while?
  - id: CreateScheduledAudit
    intent: Create a scheduled audit
    question: How do I schedule an audit to run automatically on a recurring basis?
  - id: DeleteScheduledAudit
    intent: Delete a scheduled audit
    question: How do I stop a scheduled audit from running again?
  - id: DescribeScheduledAudit
    intent: Get a scheduled audit
    question: When does a particular scheduled audit run and which checks does it cover?
  - id: UpdateScheduledAudit
    intent: Update a scheduled audit
    question: How do I change the frequency or checks of an existing scheduled audit?
  - id: DeleteAccountAuditConfiguration
    intent: Reset account audit settings to defaults
    question: How do I restore the default audit settings for my account?
  phrasing_ops: 25
  slug: amazon-iot-device-management-audit-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Authorizer API from Amazon IoT Device Management — 2 operation(s) for authorizer.
  name: Amazon IoT Device Management Authorizer API
  phrasing_intents:
  - id: CreateAuthorizer
    intent: Create an authorizer
    question: How do I create a custom authorizer that validates device tokens?
  - id: DeleteAuthorizer
    intent: Delete an authorizer
    question: How do I remove a custom authorizer?
  - id: DescribeAuthorizer
    intent: Describe an authorizer
    question: What Lambda function and signing keys does an authorizer use?
  - id: UpdateAuthorizer
    intent: Update an authorizer
    question: How do I change the Lambda function an authorizer calls?
  - id: TestInvokeAuthorizer
    intent: Test a custom authorizer
    question: Can I test my custom authorizer's behavior before devices connect?
  phrasing_ops: 5
  slug: amazon-iot-device-management-authorizer-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Authorizers API from Amazon IoT Device Management — 1 operation(s) for authorizers.
  name: Amazon IoT Device Management Authorizers API
  phrasing_intents:
  - id: ListAuthorizers
    intent: List custom authorizers
    question: Which custom authorizers are registered in my account?
  phrasing_ops: 1
  slug: amazon-iot-device-management-authorizers-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Behavior Model Training API from Amazon IoT Device Management — 1 operation(s) for behavior model training.
  name: Amazon IoT Device Management Behavior Model Training API
  phrasing_intents:
  - id: GetBehaviorModelTrainingSummaries
    intent: Get ML Detect training status for a security profile
    question: Has the ML Detect model finished training for my security profile?
  phrasing_ops: 1
  slug: amazon-iot-device-management-behavior-model-training-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Billing Groups API from Amazon IoT Device Management — 5 operation(s) for billing groups.
  name: Amazon IoT Device Management Billing Groups API
  phrasing_intents:
  - id: AddThingToBillingGroup
    intent: Add a thing to a billing group
    question: How do I put a device into a billing group?
  - id: CreateBillingGroup
    intent: Create a billing group
    question: How do I create a billing group for grouping devices?
  - id: DeleteBillingGroup
    intent: Delete a billing group
    question: How do I delete a billing group?
  - id: DescribeBillingGroup
    intent: Describe a billing group
    question: What properties does a billing group have?
  - id: UpdateBillingGroup
    intent: Update a billing group
    question: How do I change the description or tags of a billing group?
  - id: ListBillingGroups
    intent: List billing groups
    question: Which billing groups have I created?
  - id: ListThingsInBillingGroup
    intent: List the things in a billing group
    question: Which devices are in a particular billing group?
  - id: RemoveThingFromBillingGroup
    intent: Remove a thing from a billing group
    question: How do I take a device out of a billing group?
  phrasing_ops: 8
  slug: amazon-iot-device-management-billing-groups-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Cacertificate API from Amazon IoT Device Management — 2 operation(s) for cacertificate.
  name: Amazon IoT Device Management Cacertificate API
  phrasing_intents:
  - id: DeleteCACertificate
    intent: Delete a registered CA certificate
    question: How do I remove a CA certificate I no longer use?
  - id: DescribeCACertificate
    intent: Get a registered CA certificate
    question: What status and expiry does a registered CA certificate have?
  - id: UpdateCACertificate
    intent: Update a registered CA certificate
    question: How do I activate a CA certificate that is inactive?
  - id: RegisterCACertificate
    intent: Register a CA certificate
    question: How do I register a certificate authority certificate with IoT Core?
  phrasing_ops: 4
  slug: amazon-iot-device-management-cacertificate-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Cacertificates API from Amazon IoT Device Management — 1 operation(s) for cacertificates.
  name: Amazon IoT Device Management Cacertificates API
  phrasing_intents:
  - id: ListCACertificates
    intent: List CA certificates
    question: Which certificate authorities are registered for my account?
  phrasing_ops: 1
  slug: amazon-iot-device-management-cacertificates-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Cancel Certificate Transfer API from Amazon IoT Device Management — 1 operation(s) for cancel certificate transfer.
  name: Amazon IoT Device Management Cancel Certificate Transfer API
  phrasing_intents:
  - id: CancelCertificateTransfer
    intent: Cancel a pending certificate transfer
    question: Can I stop a certificate transfer that hasn't finished yet?
  phrasing_ops: 1
  slug: amazon-iot-device-management-cancel-certificate-transfer-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Certificate API from Amazon IoT Device Management — 2 operation(s) for certificate.
  name: Amazon IoT Device Management Certificate API
  phrasing_intents:
  - id: RegisterCertificate
    intent: Register a certificate signed by a CA
    question: How do I register a device certificate that was signed by a certificate authority?
  - id: RegisterCertificateWithoutCA
    intent: Register a certificate without a CA
    question: Can I register a certificate that wasn't signed by a certificate authority?
  phrasing_ops: 2
  slug: amazon-iot-device-management-certificate-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Certificates API from Amazon IoT Device Management — 3 operation(s) for certificates.
  name: Amazon IoT Device Management Certificates API
  phrasing_intents:
  - id: CreateCertificateFromCsr
    intent: Create a certificate from a CSR
    question: How do I register a new device certificate from a certificate signing request?
  - id: ListCertificates
    intent: List X.509 certificates
    question: Which X.509 certificates are registered in my account?
  - id: DeleteCertificate
    intent: Delete a certificate
    question: How do I remove a certificate I no longer use?
  - id: DescribeCertificate
    intent: Get a certificate's details
    question: What status and expiry does a specific certificate have?
  - id: UpdateCertificate
    intent: Activate or deactivate a certificate
    question: How do I deactivate a certificate so devices stop connecting?
  phrasing_ops: 5
  slug: amazon-iot-device-management-certificates-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Certificates By Ca API from Amazon IoT Device Management — 1 operation(s) for certificates by ca.
  name: Amazon IoT Device Management Certificates By Ca API
  phrasing_intents:
  - id: ListCertificatesByCA
    intent: List device certificates signed by a CA
    question: Which IoT device certificates were issued by a particular CA certificate?
  phrasing_ops: 1
  slug: amazon-iot-device-management-certificates-by-ca-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Certificates Out Going API from Amazon IoT Device Management — 1 operation(s) for certificates out going.
  name: Amazon IoT Device Management Certificates Out Going API
  phrasing_intents:
  - id: ListOutgoingCertificates
    intent: List certificates awaiting transfer acceptance
    question: Which certificates are being transferred but not yet accepted?
  phrasing_ops: 1
  slug: amazon-iot-device-management-certificates-out-going-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Confirmdestination API from Amazon IoT Device Management — 1 operation(s) for confirmdestination.
  name: Amazon IoT Device Management Confirmdestination API
  phrasing_intents:
  - id: ConfirmTopicRuleDestination
    intent: Confirm a topic rule destination
    question: How do I confirm that I own the endpoint a topic rule destination points to?
  phrasing_ops: 1
  slug: amazon-iot-device-management-confirmdestination-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Custom Metric API from Amazon IoT Device Management — 1 operation(s) for custom metric.
  name: Amazon IoT Device Management Custom Metric API
  phrasing_intents:
  - id: CreateCustomMetric
    intent: Create a Device Defender custom metric
    question: How do I define a custom metric my devices can report to Device Defender?
  - id: DeleteCustomMetric
    intent: Delete a Device Defender custom metric
    question: How do I remove a custom metric from Device Defender?
  - id: DescribeCustomMetric
    intent: Get a Device Defender custom metric
    question: What type is a custom metric I defined for Device Defender?
  - id: UpdateCustomMetric
    intent: Rename a Device Defender custom metric
    question: Can I change the display name of a custom metric?
  phrasing_ops: 4
  slug: amazon-iot-device-management-custom-metric-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Custom Metrics API from Amazon IoT Device Management — 1 operation(s) for custom metrics.
  name: Amazon IoT Device Management Custom Metrics API
  phrasing_intents:
  - id: ListCustomMetrics
    intent: List custom metrics
    question: Which custom metrics have I defined for Device Defender detect?
  phrasing_ops: 1
  slug: amazon-iot-device-management-custom-metrics-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Default Authorizer API from Amazon IoT Device Management — 1 operation(s) for default authorizer.
  name: Amazon IoT Device Management Default Authorizer API
  phrasing_intents:
  - id: ClearDefaultAuthorizer
    intent: Clear the default authorizer
    question: How do I remove the default authorizer so every connection must name one?
  - id: DescribeDefaultAuthorizer
    intent: Get the current default authorizer
    question: Which authorizer is used for MQTT connections that don't name one?
  - id: SetDefaultAuthorizer
    intent: Set the default authorizer
    question: How do I make a particular authorizer the default for all connections?
  phrasing_ops: 3
  slug: amazon-iot-device-management-default-authorizer-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Destinations API from Amazon IoT Device Management — 2 operation(s) for destinations.
  name: Amazon IoT Device Management Destinations API
  phrasing_intents:
  - id: CreateTopicRuleDestination
    intent: Create a topic rule destination
    question: How do I create a destination for IoT topic rules, like an HTTP endpoint?
  - id: ListTopicRuleDestinations
    intent: List topic rule destinations
    question: Which topic rule destinations have I configured for IoT rules?
  - id: UpdateTopicRuleDestination
    intent: Update a topic rule destination
    question: How do I confirm a topic rule destination so it can be used?
  - id: DeleteTopicRuleDestination
    intent: Delete a topic rule destination
    question: How do I remove a topic rule destination I no longer use?
  - id: GetTopicRuleDestination
    intent: Get a topic rule destination
    question: What endpoint and status does a particular topic rule destination have?
  phrasing_ops: 5
  slug: amazon-iot-device-management-destinations-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Detect API from Amazon IoT Device Management — 4 operation(s) for detect.
  name: Amazon IoT Device Management Detect API
  phrasing_intents:
  - id: CancelDetectMitigationActionsTask
    intent: Cancel a Device Defender ML Detect task
    question: How do I stop a Device Defender ML Detect mitigation task I started?
  - id: DescribeDetectMitigationActionsTask
    intent: Get a Detect mitigation actions task
    question: What is the status of a Device Defender ML Detect mitigation task?
  - id: StartDetectMitigationActionsTask
    intent: Start a Detect mitigation actions task
    question: How do I have Device Defender ML Detect take actions on devices with unexpected behavior?
  - id: ListDetectMitigationActionsExecutions
    intent: List Detect mitigation actions executions
    question: Which devices had Detect mitigation actions executed?
  - id: ListDetectMitigationActionsTasks
    intent: List Detect mitigation actions tasks
    question: Which Device Defender ML Detect tasks ran in a time range?
  phrasing_ops: 5
  slug: amazon-iot-device-management-detect-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Dimensions API from Amazon IoT Device Management — 2 operation(s) for dimensions.
  name: Amazon IoT Device Management Dimensions API
  phrasing_intents:
  - id: CreateDimension
    intent: Create a dimension for security profiles
    question: How do I create a dimension so I can limit a security profile metric to certain MQTT topics?
  - id: DeleteDimension
    intent: Delete a dimension
    question: How do I remove a dimension I no longer use?
  - id: DescribeDimension
    intent: Get a dimension definition
    question: What type and values does a given dimension have?
  - id: UpdateDimension
    intent: Update a dimension's values
    question: How do I change the values of an existing dimension?
  - id: ListDimensions
    intent: List all dimensions
    question: Which dimensions are defined in my account?
  phrasing_ops: 5
  slug: amazon-iot-device-management-dimensions-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Dynamic Thing Groups API from Amazon IoT Device Management — 1 operation(s) for dynamic thing groups.
  name: Amazon IoT Device Management Dynamic Thing Groups API
  phrasing_intents:
  - id: CreateDynamicThingGroup
    intent: Create a dynamic thing group
    question: How do I group devices together with a query so they are added automatically?
  - id: DeleteDynamicThingGroup
    intent: Delete a dynamic thing group
    question: How do I remove a dynamic thing group I no longer use?
  - id: UpdateDynamicThingGroup
    intent: Update a dynamic thing group
    question: How do I change the query of a dynamic thing group?
  phrasing_ops: 3
  slug: amazon-iot-device-management-dynamic-thing-groups-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Effective Policies API from Amazon IoT Device Management — 1 operation(s) for effective policies.
  name: Amazon IoT Device Management Effective Policies API
  phrasing_intents:
  - id: GetEffectivePolicies
    intent: See which policies apply to a device
    question: Which IoT policies actually apply to a device when it connects?
  phrasing_ops: 1
  slug: amazon-iot-device-management-effective-policies-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Endpoint API from Amazon IoT Device Management — 1 operation(s) for endpoint.
  name: Amazon IoT Device Management Endpoint API
  phrasing_intents:
  - id: DescribeEndpoint
    intent: Get the IoT data endpoint
    question: What IoT data endpoint should my devices connect to?
  phrasing_ops: 1
  slug: amazon-iot-device-management-endpoint-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Event Configurations API from Amazon IoT Device Management — 1 operation(s) for event configurations.
  name: Amazon IoT Device Management Event Configurations API
  phrasing_intents:
  - id: DescribeEventConfigurations
    intent: Describe IoT event configurations
    question: What event configurations are currently set up for my IoT devices?
  - id: UpdateEventConfigurations
    intent: Update IoT event configurations
    question: How do I change the event configurations for my IoT devices?
  phrasing_ops: 2
  slug: amazon-iot-device-management-event-configurations-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Fleet Metric API from Amazon IoT Device Management — 1 operation(s) for fleet metric.
  name: Amazon IoT Device Management Fleet Metric API
  phrasing_intents:
  - id: CreateFleetMetric
    intent: Create a fleet metric
    question: How do I create a fleet metric that runs every hour?
  - id: DeleteFleetMetric
    intent: Delete a fleet metric
    question: How do I delete a fleet metric I no longer need?
  - id: DescribeFleetMetric
    intent: Get a fleet metric definition
    question: What aggregation type and period does a given fleet metric use?
  - id: UpdateFleetMetric
    intent: Update a fleet metric
    question: Can I change the aggregation field of an existing fleet metric?
  phrasing_ops: 4
  slug: amazon-iot-device-management-fleet-metric-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Fleet Metrics API from Amazon IoT Device Management — 1 operation(s) for fleet metrics.
  name: Amazon IoT Device Management Fleet Metrics API
  phrasing_intents:
  - id: ListFleetMetrics
    intent: List fleet metrics
    question: What fleet metrics are available for my IoT devices?
  phrasing_ops: 1
  slug: amazon-iot-device-management-fleet-metrics-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Indexing API from Amazon IoT Device Management — 1 operation(s) for indexing.
  name: Amazon IoT Device Management Indexing API
  phrasing_intents:
  - id: GetIndexingConfiguration
    intent: Get the thing indexing configuration
    question: Which thing attributes are currently being indexed?
  - id: UpdateIndexingConfiguration
    intent: Update thing indexing configuration
    question: How do I start indexing thing attributes?
  phrasing_ops: 2
  slug: amazon-iot-device-management-indexing-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Indices API from Amazon IoT Device Management — 7 operation(s) for indices.
  name: Amazon IoT Device Management Indices API
  phrasing_intents:
  - id: DescribeIndex
    intent: Describe an IoT search index
    question: What fields does a particular IoT search index contain?
  - id: GetBucketsAggregation
    intent: Bucket IoT index values into ranges
    question: How do I group IoT device data into value ranges for a field?
  - id: GetCardinality
    intent: Count unique values in an IoT index
    question: How many distinct values match a given IoT query?
  - id: GetPercentiles
    intent: Get percentile values for IoT index data
    question: What value is at the 95th percentile of my IoT device data?
  - id: GetStatistics
    intent: Get statistics for IoT index data
    question: What is the average, sum and standard deviation of an IoT field?
  - id: ListIndices
    intent: List IoT search indices
    question: Which search indices exist in my IoT account?
  - id: SearchIndex
    intent: Search IoT device data in a search index
    question: How do I find devices in a search index that match a query?
  phrasing_ops: 7
  slug: amazon-iot-device-management-indices-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Job Templates API from Amazon IoT Device Management — 2 operation(s) for job templates.
  name: Amazon IoT Device Management Job Templates API
  phrasing_intents:
  - id: CreateJobTemplate
    intent: Create a job template
    question: How do I create a template for over-the-air firmware updates?
  - id: DeleteJobTemplate
    intent: Delete a job template
    question: Can I delete a job template I no longer use?
  - id: DescribeJobTemplate
    intent: Get a job template
    question: What does a particular job template contain?
  - id: ListJobTemplates
    intent: List job templates
    question: Which job templates exist in my account?
  phrasing_ops: 4
  slug: amazon-iot-device-management-job-templates-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Jobs API from Amazon IoT Device Management — 6 operation(s) for jobs.
  name: Amazon IoT Device Management Jobs API
  phrasing_intents:
  - id: AssociateTargetsWithJob
    intent: Add thing groups to a continuous job
    question: How do I add a thing group to a continuous job?
  - id: CancelJob
    intent: Cancel a job
    question: How do I cancel a job that is still in progress?
  - id: CreateJob
    intent: Create a job for devices
    question: How do I send a job document to a group of devices?
  - id: DeleteJob
    intent: Delete a job and its executions
    question: How do I delete a job that is still in progress?
  - id: DescribeJob
    intent: Get a job's details
    question: What is the status and description of a job?
  - id: UpdateJob
    intent: Update a job's settings
    question: Can I change the rollout or timeout settings of an existing job?
  - id: GetJobDocument
    intent: Get a job's document
    question: Where is the document a job is sending to devices?
  - id: ListJobExecutionsForJob
    intent: List executions of a job
    question: Which devices have finished a job, and which are still running it?
  phrasing_ops: 9
  slug: amazon-iot-device-management-jobs-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Keys And Certificate API from Amazon IoT Device Management — 1 operation(s) for keys and certificate.
  name: Amazon IoT Device Management Keys And Certificate API
  phrasing_intents:
  - id: CreateKeysAndCertificate
    intent: Create a certificate and private key
    question: How do I get a private key and certificate for a device to connect to IoT Core?
  phrasing_ops: 1
  slug: amazon-iot-device-management-keys-and-certificate-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Managed Job Templates API from Amazon IoT Device Management — 2 operation(s) for managed job templates.
  name: Amazon IoT Device Management Managed Job Templates API
  phrasing_intents:
  - id: DescribeManagedJobTemplate
    intent: Get a managed job template
    question: What does a managed job template contain?
  - id: ListManagedJobTemplates
    intent: List managed job templates
    question: Which managed job templates are available?
  phrasing_ops: 2
  slug: amazon-iot-device-management-managed-job-templates-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Mitigationactions API from Amazon IoT Device Management — 2 operation(s) for mitigationactions.
  name: Amazon IoT Device Management Mitigationactions API
  phrasing_intents:
  - id: CreateMitigationAction
    intent: Define a mitigation action
    question: How do I define a mitigation action that IoT Core can apply to audit findings?
  - id: DeleteMitigationAction
    intent: Delete a mitigation action
    question: How do I remove a mitigation action I no longer use?
  - id: DescribeMitigationAction
    intent: Get a defined mitigation action
    question: What role and parameters does a particular mitigation action use?
  - id: UpdateMitigationAction
    intent: Update a mitigation action's definition
    question: Can I change the role or parameters of an existing mitigation action?
  - id: ListMitigationActions
    intent: List mitigation actions
    question: Which mitigation actions are defined in my account?
  phrasing_ops: 5
  slug: amazon-iot-device-management-mitigationactions-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Policies API from Amazon IoT Device Management — 4 operation(s) for policies.
  name: Amazon IoT Device Management Policies API
  phrasing_intents:
  - id: CreatePolicy
    intent: Create an IoT policy with a policy document
    question: How do I create a new IoT policy that devices can be attached to?
  - id: DeletePolicy
    intent: Delete an IoT policy
    question: Can I delete an IoT policy that is still attached to certificates?
  - id: GetPolicy
    intent: Get an IoT policy and its default version
    question: What does a given IoT policy allow, and which version is its default?
  - id: CreatePolicyVersion
    intent: Create a new version of an IoT policy
    question: How do I add a new version to an existing IoT policy?
  - id: ListPolicyVersions
    intent: List the versions of an IoT policy
    question: Which versions exist for a given IoT policy?
  - id: DeletePolicyVersion
    intent: Delete a non-default IoT policy version
    question: Can I delete the default version of a policy with this call?
  - id: GetPolicyVersion
    intent: Get one version of an IoT policy
    question: What does a specific version of an IoT policy look like?
  - id: SetDefaultPolicyVersion
    intent: Make a policy version the default
    question: How do I change which version of a policy is in effect?
  phrasing_ops: 9
  slug: amazon-iot-device-management-policies-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Policy Targets API from Amazon IoT Device Management — 1 operation(s) for policy targets.
  name: Amazon IoT Device Management Policy Targets API
  phrasing_intents:
  - id: ListTargetsForPolicy
    intent: List the targets of an IoT policy
    question: Which things, like devices or jobs, are attached to a given IoT policy?
  phrasing_ops: 1
  slug: amazon-iot-device-management-policy-targets-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Principal Policies API from Amazon IoT Device Management — 1 operation(s) for principal policies.
  name: Amazon IoT Device Management Principal Policies API
  phrasing_intents:
  - id: AttachPrincipalPolicy
    intent: Attach a policy to a principal
    question: How do I attach an IoT policy to a certificate or Cognito identity?
  - id: DetachPrincipalPolicy
    intent: Detach a policy from a principal
    question: How do I detach an IoT policy from a certificate?
  - id: ListPrincipalPolicies
    intent: List policies attached to a principal
    question: Which IoT policies are attached to a given certificate?
  phrasing_ops: 3
  slug: amazon-iot-device-management-principal-policies-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Principals API from Amazon IoT Device Management — 1 operation(s) for principals.
  name: Amazon IoT Device Management Principals API
  phrasing_intents:
  - id: ListPrincipalThings
    intent: List things associated with a principal
    question: Which IoT devices are registered to a given X.509 certificate or IAM principal?
  phrasing_ops: 1
  slug: amazon-iot-device-management-principals-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Provisioning Templates API from Amazon IoT Device Management — 5 operation(s) for provisioning templates.
  name: Amazon IoT Device Management Provisioning Templates API
  phrasing_intents:
  - id: CreateProvisioningClaim
    intent: Create a claim for a device provisioning template
    question: How do I get a temporary claim to provision a device using a provisioning template?
  - id: CreateProvisioningTemplate
    intent: Create a provisioning template
    question: How do I create a template that provisions devices with a role and body?
  - id: ListProvisioningTemplates
    intent: List provisioning templates
    question: Which provisioning templates exist in my account?
  - id: CreateProvisioningTemplateVersion
    intent: Create a version of a provisioning template
    question: How do I add a new version to an existing provisioning template?
  - id: ListProvisioningTemplateVersions
    intent: List versions of a provisioning template
    question: What versions exist for a provisioning template?
  - id: DeleteProvisioningTemplate
    intent: Delete a provisioning template
    question: How do I delete a provisioning template I no longer need?
  - id: DescribeProvisioningTemplate
    intent: Get a provisioning template
    question: What role and body does a provisioning template use?
  - id: UpdateProvisioningTemplate
    intent: Update a provisioning template
    question: How do I change the role a provisioning template uses?
  phrasing_ops: 10
  slug: amazon-iot-device-management-provisioning-templates-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Registrationcode API from Amazon IoT Device Management — 1 operation(s) for registrationcode.
  name: Amazon IoT Device Management Registrationcode API
  phrasing_intents:
  - id: DeleteRegistrationCode
    intent: Delete a CA certificate registration code
    question: Can I delete a CA certificate registration code I no longer need?
  - id: GetRegistrationCode
    intent: Get a CA certificate registration code
    question: How do I get a registration code to register a CA certificate with IoT Core?
  phrasing_ops: 2
  slug: amazon-iot-device-management-registrationcode-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Reject Certificate Transfer API from Amazon IoT Device Management — 1 operation(s) for reject certificate transfer.
  name: Amazon IoT Device Management Reject Certificate Transfer API
  phrasing_intents:
  - id: RejectCertificateTransfer
    intent: Reject a pending certificate transfer
    question: How do I reject a certificate transfer that was sent to me?
  phrasing_ops: 1
  slug: amazon-iot-device-management-reject-certificate-transfer-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Role Aliases API from Amazon IoT Device Management — 2 operation(s) for role aliases.
  name: Amazon IoT Device Management Role Aliases API
  phrasing_intents:
  - id: CreateRoleAlias
    intent: Create an IoT role alias
    question: How do I create a role alias so my devices can assume a role without hardcoding the ARN?
  - id: DeleteRoleAlias
    intent: Delete an IoT role alias
    question: How do I remove a role alias I no longer use?
  - id: DescribeRoleAlias
    intent: Describe an IoT role alias
    question: Which IAM role does a given IoT role alias point to?
  - id: UpdateRoleAlias
    intent: Update an IoT role alias
    question: How do I point an existing role alias at a different IAM role?
  - id: ListRoleAliases
    intent: List IoT role aliases
    question: What role aliases exist in my account?
  phrasing_ops: 5
  slug: amazon-iot-device-management-role-aliases-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Rules API from Amazon IoT Device Management — 4 operation(s) for rules.
  name: Amazon IoT Device Management Rules API
  phrasing_intents:
  - id: CreateTopicRule
    intent: Create an IoT topic rule
    question: How do I route incoming device messages to another service?
  - id: DeleteTopicRule
    intent: Delete an IoT topic rule
    question: How do I remove a topic rule I no longer need?
  - id: GetTopicRule
    intent: Get an IoT topic rule
    question: What does a particular IoT topic rule do and where is it routed?
  - id: ReplaceTopicRule
    intent: Replace an IoT topic rule
    question: How do I change the actions of an existing topic rule?
  - id: DisableTopicRule
    intent: Disable an IoT topic rule
    question: How do I stop a topic rule from running without deleting it?
  - id: EnableTopicRule
    intent: Enable an IoT topic rule
    question: How do I turn an IoT rule back on after disabling it?
  - id: ListTopicRules
    intent: List IoT topic rules
    question: Which topic rules are configured in my IoT account?
  phrasing_ops: 7
  slug: amazon-iot-device-management-rules-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Security Profile Behaviors API from Amazon IoT Device Management — 1 operation(s) for security profile behaviors.
  name: Amazon IoT Device Management Security Profile Behaviors API
  phrasing_intents:
  - id: ValidateSecurityProfileBehaviors
    intent: Validate a security profile's behaviors
    question: Can I check a Device Defender security profile's behaviors before saving it?
  phrasing_ops: 1
  slug: amazon-iot-device-management-security-profile-behaviors-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Security Profiles API from Amazon IoT Device Management — 4 operation(s) for security profiles.
  name: Amazon IoT Device Management Security Profiles API
  phrasing_intents:
  - id: AttachSecurityProfile
    intent: Attach a security profile to a thing group
    question: How do I attach a Device Defender security profile to a thing group?
  - id: DetachSecurityProfile
    intent: Detach a security profile from a thing group
    question: How do I detach a security profile from a thing group?
  - id: CreateSecurityProfile
    intent: Create a Device Defender security profile
    question: How do I create a security profile that alerts when a device violates a behavior?
  - id: DeleteSecurityProfile
    intent: Delete a security profile
    question: How do I delete a Device Defender security profile?
  - id: DescribeSecurityProfile
    intent: Get a security profile's details
    question: What behaviors and alert targets does a security profile have?
  - id: UpdateSecurityProfile
    intent: Update a security profile's behaviors or alert targets
    question: How do I change the alert targets on an existing security profile?
  - id: ListSecurityProfiles
    intent: List security profiles
    question: Which Device Defender security profiles have I created?
  - id: ListTargetsForSecurityProfile
    intent: List thing groups a security profile is attached to
    question: Which thing groups carry a given security profile?
  phrasing_ops: 8
  slug: amazon-iot-device-management-security-profiles-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Streams API from Amazon IoT Device Management — 2 operation(s) for streams.
  name: Amazon IoT Device Management Streams API
  phrasing_intents:
  - id: CreateStream
    intent: Create a stream to deliver large files over MQTT
    question: How do I stream large files from S3 to devices over MQTT?
  - id: DeleteStream
    intent: Delete a file stream
    question: Can I delete a stream I no longer need?
  - id: DescribeStream
    intent: Get information about a file stream
    question: What files and role are attached to a file stream?
  - id: UpdateStream
    intent: Update a file stream
    question: Can I change the description or role of an existing stream?
  - id: ListStreams
    intent: List file streams
    question: Which file streams exist in my account?
  phrasing_ops: 5
  slug: amazon-iot-device-management-streams-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon IoT Device Management — 1 operation(s) for tags.
  name: Amazon IoT Device Management Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on an IoT resource
    question: Which tags are attached to an IoT thing or policy?
  - id: TagResource
    intent: Add or change tags on an IoT resource
    question: How do I add tags to an IoT thing or policy?
  phrasing_ops: 2
  slug: amazon-iot-device-management-tags-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Target Policies API from Amazon IoT Device Management — 1 operation(s) for target policies.
  name: Amazon IoT Device Management Target Policies API
  phrasing_intents:
  - id: AttachPolicy
    intent: Attach a target policy to a principal
    question: How do I attach a policy to a certificate or thing group?
  - id: DetachPolicy
    intent: Detach a target policy from a principal
    question: How do I detach a policy from a principal?
  phrasing_ops: 2
  slug: amazon-iot-device-management-target-policies-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Test Authorization API from Amazon IoT Device Management — 1 operation(s) for test authorization.
  name: Amazon IoT Device Management Test Authorization API
  phrasing_intents:
  - id: TestAuthorization
    intent: Test whether a principal is authorized to act on a resource
    question: Can I check whether a certificate or thing group is allowed to publish to a topic?
  phrasing_ops: 1
  slug: amazon-iot-device-management-test-authorization-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Thing Groups API from Amazon IoT Device Management — 6 operation(s) for thing groups.
  name: Amazon IoT Device Management Thing Groups API
  phrasing_intents:
  - id: AddThingToThingGroup
    intent: Add a thing to a thing group
    question: How do I put a device into a thing group?
  - id: CreateThingGroup
    intent: Create a thing group
    question: How do I create a group to organize my IoT devices?
  - id: DeleteThingGroup
    intent: Delete a thing group
    question: How do I remove a thing group I no longer use?
  - id: DescribeThingGroup
    intent: Describe a thing group
    question: What properties does a thing group have?
  - id: UpdateThingGroup
    intent: Update a thing group's properties
    question: How do I change the properties of an existing thing group?
  - id: ListThingGroups
    intent: List thing groups
    question: Which thing groups exist in my account?
  - id: ListThingsInThingGroup
    intent: List the things in a thing group
    question: Which devices are members of a particular thing group?
  - id: RemoveThingFromThingGroup
    intent: Remove a thing from a thing group
    question: How do I take a device out of a thing group?
  phrasing_ops: 9
  slug: amazon-iot-device-management-thing-groups-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Thing Registration Tasks API from Amazon IoT Device Management — 4 operation(s) for thing registration tasks.
  name: Amazon IoT Device Management Thing Registration Tasks API
  phrasing_intents:
  - id: DescribeThingRegistrationTask
    intent: Get a bulk thing provisioning task
    question: How do I check the status of a bulk thing provisioning task?
  - id: ListThingRegistrationTaskReports
    intent: Get a report for a provisioning task
    question: Where can I see the success and failure counts for a bulk provisioning task?
  - id: ListThingRegistrationTasks
    intent: List bulk thing provisioning tasks
    question: Which bulk provisioning tasks are still running?
  - id: StartThingRegistrationTask
    intent: Start a bulk thing provisioning task
    question: How do I provision thousands of devices in one batch?
  - id: StopThingRegistrationTask
    intent: Cancel a bulk thing provisioning task
    question: How do I stop a bulk provisioning task that's taking too long?
  phrasing_ops: 5
  slug: amazon-iot-device-management-thing-registration-tasks-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Thing Types API from Amazon IoT Device Management — 3 operation(s) for thing types.
  name: Amazon IoT Device Management Thing Types API
  phrasing_intents:
  - id: CreateThingType
    intent: Create a thing type
    question: How do I define a new thing type for my IoT devices?
  - id: DeleteThingType
    intent: Delete a thing type
    question: How do I remove a thing type I no longer use?
  - id: DescribeThingType
    intent: Get a thing type's properties
    question: What does a particular thing type describe, such as its searchable attributes?
  - id: DeprecateThingType
    intent: Deprecate a thing type
    question: How do I stop new things from being created with a thing type?
  - id: ListThingTypes
    intent: List thing types
    question: Which thing types are defined in my IoT account?
  phrasing_ops: 5
  slug: amazon-iot-device-management-thing-types-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Things API from Amazon IoT Device Management — 9 operation(s) for things.
  name: Amazon IoT Device Management Things API
  phrasing_intents:
  - id: AttachThingPrincipal
    intent: Attach a principal to a thing
    question: How do I attach a certificate to a thing so it can authenticate?
  - id: DetachThingPrincipal
    intent: Detach a principal from a thing
    question: How do I detach a certificate from a thing?
  - id: CancelJobExecution
    intent: Cancel a job execution on a thing
    question: How do I cancel a job that is still in progress on a device?
  - id: CreateThing
    intent: Create a thing in the registry
    question: How do I register a new device as a thing?
  - id: DeleteThing
    intent: Delete a thing
    question: How do I remove a device from the registry?
  - id: DescribeThing
    intent: Get information about a thing
    question: What attributes and type does a thing have?
  - id: UpdateThing
    intent: Update a thing's attributes or type
    question: How do I change the attributes of an existing thing?
  - id: DeleteJobExecution
    intent: Delete a job execution on a thing
    question: How do I delete a job execution that is still in progress?
  phrasing_ops: 14
  slug: amazon-iot-device-management-things-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Transfer Certificate API from Amazon IoT Device Management — 1 operation(s) for transfer certificate.
  name: Amazon IoT Device Management Transfer Certificate API
  phrasing_intents:
  - id: TransferCertificate
    intent: Transfer a certificate to another AWS account
    question: How do I hand over a certificate to a different AWS account?
  phrasing_ops: 1
  slug: amazon-iot-device-management-transfer-certificate-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Untag API from Amazon IoT Device Management — 1 operation(s) for untag.
  name: Amazon IoT Device Management Untag API
  phrasing_intents:
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove tags from an IoT device or thing?
  phrasing_ops: 1
  slug: amazon-iot-device-management-untag-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Violations API from Amazon IoT Device Management — 1 operation(s) for violations.
  name: Amazon IoT Device Management Violations API
  phrasing_intents:
  - id: PutVerificationStateOnViolation
    intent: Mark a security violation as verified or ignored
    question: How do I mark a detected security violation as verified?
  phrasing_ops: 1
  slug: amazon-iot-device-management-violations-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Metric Values API from Amazon IoT Device Management — 1 operation(s) for metric values.
  name: Amazon IoT Device Management Metric Values API
  phrasing_intents:
  - id: ListMetricValues
    intent: List metric values for a thing
    question: How do I see the values a thing reported for a custom metric?
  phrasing_ops: 1
  slug: amazon-iot-device-management-metric-values-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Policy Principals API from Amazon IoT Device Management — 1 operation(s) for policy principals.
  name: Amazon IoT Device Management Policy Principals API
  phrasing_intents:
  - id: ListPolicyPrincipals
    intent: List principals attached to a policy
    question: Which principals are attached to a given IoT policy?
  phrasing_ops: 1
  slug: amazon-iot-device-management-policy-principals-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Security Profiles For Target API from Amazon IoT Device Management — 1 operation(s) for security profiles for target.
  name: Amazon IoT Device Management Security Profiles For Target API
  phrasing_intents:
  - id: ListSecurityProfilesForTarget
    intent: List security profiles attached to a target
    question: Which IoT Device Defender security profiles are attached to a thing group?
  phrasing_ops: 1
  slug: amazon-iot-device-management-security-profiles-for-target-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Violation Events API from Amazon IoT Device Management — 1 operation(s) for violation events.
  name: Amazon IoT Device Management Violation Events API
  phrasing_intents:
  - id: ListViolationEvents
    intent: List Device Defender security profile violations
    question: Which devices violated their security profiles over a time period?
  phrasing_ops: 1
  slug: amazon-iot-device-management-violation-events-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Domain Configurations API from Amazon IoT Device Management — 2 operation(s) for domain configurations.
  name: Amazon IoT Device Management Domain Configurations API
  phrasing_intents:
  - id: CreateDomainConfiguration
    intent: Create a domain configuration
    question: How do I create a domain configuration for a custom domain?
  - id: DeleteDomainConfiguration
    intent: Delete a domain configuration
    question: How do I delete a domain configuration?
  - id: DescribeDomainConfiguration
    intent: Get a domain configuration
    question: What authorizer and status does a domain configuration have?
  - id: UpdateDomainConfiguration
    intent: Update a domain configuration
    question: How do I change the authorizer on a domain configuration?
  - id: ListDomainConfigurations
    intent: List domain configurations
    question: Which domain configurations exist in my region?
  phrasing_ops: 5
  slug: amazon-iot-device-management-domain-configurations-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The Logging Options API from Amazon IoT Device Management — 1 operation(s) for logging options.
  name: Amazon IoT Device Management Logging Options API
  phrasing_intents:
  - id: GetLoggingOptions
    intent: Get the IoT logging options
    question: What logging options are currently set for my IoT devices?
  - id: SetLoggingOptions
    intent: Set the IoT logging options
    question: How do I turn on logging for my IoT devices?
  phrasing_ops: 2
  slug: amazon-iot-device-management-logging-options-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The OTA Updates API from Amazon IoT Device Management — 2 operation(s) for ota updates.
  name: Amazon IoT Device Management OTA Updates API
  phrasing_intents:
  - id: CreateOTAUpdate
    intent: Create an over-the-air update
    question: How do I push a firmware update to a group of devices over the air?
  - id: DeleteOTAUpdate
    intent: Delete an over-the-air update
    question: How do I remove an OTA update I no longer need?
  - id: GetOTAUpdate
    intent: Get an over-the-air update
    question: How do I check the status of an OTA update?
  - id: ListOTAUpdates
    intent: List over-the-air updates
    question: Which OTA updates have been created for my devices?
  phrasing_ops: 4
  slug: amazon-iot-device-management-ota-updates-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The V2 Logging Level API from Amazon IoT Device Management — 2 operation(s) for v2 logging level.
  name: Amazon IoT Device Management V2 Logging Level API
  phrasing_intents:
  - id: DeleteV2LoggingLevel
    intent: Delete a logging level
    question: How do I turn off logging for a thing group?
  - id: ListV2LoggingLevels
    intent: List IoT Core logging levels
    question: What logging level is configured for my IoT Things or ThingGroups?
  - id: SetV2LoggingLevel
    intent: Set a logging level
    question: How do I turn on debug logging for a thing group?
  phrasing_ops: 3
  slug: amazon-iot-device-management-v2-logging-level-api
- baseURL: https://iot.{region}.amazonaws.com
  baseurl_source: declared
  description: The V2 Logging Options API from Amazon IoT Device Management — 1 operation(s) for v2 logging options.
  name: Amazon IoT Device Management V2 Logging Options API
  phrasing_intents:
  - id: GetV2LoggingOptions
    intent: Get the IoT Core V2 logging options
    question: Which role ARN and default log level are set for IoT Core logging?
  - id: SetV2LoggingOptions
    intent: Set the IoT Core V2 logging options
    question: How do I turn off all IoT Core logs?
  phrasing_ops: 2
  slug: amazon-iot-device-management-v2-logging-options-api
artifact_total: 1003
collections:
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer API
  slug: postman-amazon-iot-device-management-accept-certificate-transfer-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Active Violations API
  slug: postman-amazon-iot-device-management-active-violations-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Attached Policies API
  slug: postman-amazon-iot-device-management-attached-policies-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Audit API
  slug: postman-amazon-iot-device-management-audit-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Authorizer API
  slug: postman-amazon-iot-device-management-authorizer-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Authorizers API
  slug: postman-amazon-iot-device-management-authorizers-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Behavior Model Training API
  slug: postman-amazon-iot-device-management-behavior-model-training-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Billing Groups API
  slug: postman-amazon-iot-device-management-billing-groups-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Cacertificate API
  slug: postman-amazon-iot-device-management-cacertificate-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Cacertificates API
  slug: postman-amazon-iot-device-management-cacertificates-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Cancel Certificate Transfer API
  slug: postman-amazon-iot-device-management-cancel-certificate-transfer-api
- collection_type: postman
  name: AWS IoT Accept Transfer Certificate API
  slug: postman-amazon-iot-device-management-certificate-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Certificates API
  slug: postman-amazon-iot-device-management-certificates-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Certificates By Ca API
  slug: postman-amazon-iot-device-management-certificates-by-ca-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Certificates Out Going API
  slug: postman-amazon-iot-device-management-certificates-out-going-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Confirmdestination API
  slug: postman-amazon-iot-device-management-confirmdestination-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Custom Metric API
  slug: postman-amazon-iot-device-management-custom-metric-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Custom Metrics API
  slug: postman-amazon-iot-device-management-custom-metrics-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Default Authorizer API
  slug: postman-amazon-iot-device-management-default-authorizer-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Destinations API
  slug: postman-amazon-iot-device-management-destinations-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Detect API
  slug: postman-amazon-iot-device-management-detect-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Dimensions API
  slug: postman-amazon-iot-device-management-dimensions-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer DomainConfigurations API
  slug: postman-amazon-iot-device-management-domainconfigurations-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Dynamic Thing Groups API
  slug: postman-amazon-iot-device-management-dynamic-thing-groups-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Effective Policies API
  slug: postman-amazon-iot-device-management-effective-policies-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Endpoint API
  slug: postman-amazon-iot-device-management-endpoint-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Event Configurations API
  slug: postman-amazon-iot-device-management-event-configurations-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Fleet Metric API
  slug: postman-amazon-iot-device-management-fleet-metric-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Fleet Metrics API
  slug: postman-amazon-iot-device-management-fleet-metrics-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Indexing API
  slug: postman-amazon-iot-device-management-indexing-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Indices API
  slug: postman-amazon-iot-device-management-indices-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Job Templates API
  slug: postman-amazon-iot-device-management-job-templates-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Jobs API
  slug: postman-amazon-iot-device-management-jobs-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Keys And Certificate API
  slug: postman-amazon-iot-device-management-keys-and-certificate-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer LoggingOptions API
  slug: postman-amazon-iot-device-management-loggingoptions-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Managed Job Templates API
  slug: postman-amazon-iot-device-management-managed-job-templates-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Metric Values#thingName&metricName&startTime&endTime API
  slug: postman-amazon-iot-device-management-metric-values-thingname-metricname-starttime-endtime-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Mitigationactions API
  slug: postman-amazon-iot-device-management-mitigationactions-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer OtaUpdates API
  slug: postman-amazon-iot-device-management-otaupdates-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Policies API
  slug: postman-amazon-iot-device-management-policies-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Policy Principals#x Amzn Iot Policy API
  slug: postman-amazon-iot-device-management-policy-principals-x-amzn-iot-policy-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Policy Targets API
  slug: postman-amazon-iot-device-management-policy-targets-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Principal Policies API
  slug: postman-amazon-iot-device-management-principal-policies-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Principal Policies#x Amzn Iot Principal API
  slug: postman-amazon-iot-device-management-principal-policies-x-amzn-iot-principal-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Principals API
  slug: postman-amazon-iot-device-management-principals-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Provisioning Templates API
  slug: postman-amazon-iot-device-management-provisioning-templates-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Registrationcode API
  slug: postman-amazon-iot-device-management-registrationcode-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Reject Certificate Transfer API
  slug: postman-amazon-iot-device-management-reject-certificate-transfer-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Role Aliases API
  slug: postman-amazon-iot-device-management-role-aliases-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Rules API
  slug: postman-amazon-iot-device-management-rules-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Security Profile Behaviors API
  slug: postman-amazon-iot-device-management-security-profile-behaviors-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Security Profiles API
  slug: postman-amazon-iot-device-management-security-profiles-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Security Profiles For Target#securityProfileTargetArn API
  slug: postman-amazon-iot-device-management-security-profiles-for-target-securityprofiletargetarn-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Streams API
  slug: postman-amazon-iot-device-management-streams-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Tags API
  slug: postman-amazon-iot-device-management-tags-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Tags#resourceArn API
  slug: postman-amazon-iot-device-management-tags-resourcearn-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Target Policies API
  slug: postman-amazon-iot-device-management-target-policies-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Test Authorization API
  slug: postman-amazon-iot-device-management-test-authorization-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Thing Groups API
  slug: postman-amazon-iot-device-management-thing-groups-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Thing Registration Tasks API
  slug: postman-amazon-iot-device-management-thing-registration-tasks-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Thing Types API
  slug: postman-amazon-iot-device-management-thing-types-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Things API
  slug: postman-amazon-iot-device-management-things-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Transfer Certificate API
  slug: postman-amazon-iot-device-management-transfer-certificate-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Untag API
  slug: postman-amazon-iot-device-management-untag-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer V2LoggingLevel API
  slug: postman-amazon-iot-device-management-v2logginglevel-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer V2LoggingLevel#targetType&targetName API
  slug: postman-amazon-iot-device-management-v2logginglevel-targettype-targetname-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer V2LoggingOptions API
  slug: postman-amazon-iot-device-management-v2loggingoptions-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Violation Events#startTime&endTime API
  slug: postman-amazon-iot-device-management-violation-events-starttime-endtime-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Violations API
  slug: postman-amazon-iot-device-management-violations-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer API
  slug: open-amazon-iot-device-management-accept-certificate-transfer-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Active Violations API
  slug: open-amazon-iot-device-management-active-violations-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Attached Policies API
  slug: open-amazon-iot-device-management-attached-policies-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Audit API
  slug: open-amazon-iot-device-management-audit-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Authorizer API
  slug: open-amazon-iot-device-management-authorizer-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Authorizers API
  slug: open-amazon-iot-device-management-authorizers-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Behavior Model Training API
  slug: open-amazon-iot-device-management-behavior-model-training-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Billing Groups API
  slug: open-amazon-iot-device-management-billing-groups-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Cacertificate API
  slug: open-amazon-iot-device-management-cacertificate-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Cacertificates API
  slug: open-amazon-iot-device-management-cacertificates-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Cancel Certificate Transfer API
  slug: open-amazon-iot-device-management-cancel-certificate-transfer-api
- collection_type: open
  name: AWS IoT Accept Transfer Certificate API
  slug: open-amazon-iot-device-management-certificate-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Certificates API
  slug: open-amazon-iot-device-management-certificates-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Certificates By Ca API
  slug: open-amazon-iot-device-management-certificates-by-ca-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Certificates Out Going API
  slug: open-amazon-iot-device-management-certificates-out-going-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Confirmdestination API
  slug: open-amazon-iot-device-management-confirmdestination-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Custom Metric API
  slug: open-amazon-iot-device-management-custom-metric-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Custom Metrics API
  slug: open-amazon-iot-device-management-custom-metrics-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Default Authorizer API
  slug: open-amazon-iot-device-management-default-authorizer-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Destinations API
  slug: open-amazon-iot-device-management-destinations-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Detect API
  slug: open-amazon-iot-device-management-detect-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Dimensions API
  slug: open-amazon-iot-device-management-dimensions-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer DomainConfigurations API
  slug: open-amazon-iot-device-management-domainconfigurations-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Dynamic Thing Groups API
  slug: open-amazon-iot-device-management-dynamic-thing-groups-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Effective Policies API
  slug: open-amazon-iot-device-management-effective-policies-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Endpoint API
  slug: open-amazon-iot-device-management-endpoint-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Event Configurations API
  slug: open-amazon-iot-device-management-event-configurations-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Fleet Metric API
  slug: open-amazon-iot-device-management-fleet-metric-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Fleet Metrics API
  slug: open-amazon-iot-device-management-fleet-metrics-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Indexing API
  slug: open-amazon-iot-device-management-indexing-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Indices API
  slug: open-amazon-iot-device-management-indices-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Job Templates API
  slug: open-amazon-iot-device-management-job-templates-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Jobs API
  slug: open-amazon-iot-device-management-jobs-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Keys And Certificate API
  slug: open-amazon-iot-device-management-keys-and-certificate-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer LoggingOptions API
  slug: open-amazon-iot-device-management-loggingoptions-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Managed Job Templates API
  slug: open-amazon-iot-device-management-managed-job-templates-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Metric Values#thingName&metricName&startTime&endTime API
  slug: open-amazon-iot-device-management-metric-values-thingname-metricname-starttime-endtime-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Mitigationactions API
  slug: open-amazon-iot-device-management-mitigationactions-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer OtaUpdates API
  slug: open-amazon-iot-device-management-otaupdates-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Policies API
  slug: open-amazon-iot-device-management-policies-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Policy Principals#x Amzn Iot Policy API
  slug: open-amazon-iot-device-management-policy-principals-x-amzn-iot-policy-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Policy Targets API
  slug: open-amazon-iot-device-management-policy-targets-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Principal Policies API
  slug: open-amazon-iot-device-management-principal-policies-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Principal Policies#x Amzn Iot Principal API
  slug: open-amazon-iot-device-management-principal-policies-x-amzn-iot-principal-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Principals API
  slug: open-amazon-iot-device-management-principals-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Provisioning Templates API
  slug: open-amazon-iot-device-management-provisioning-templates-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Registrationcode API
  slug: open-amazon-iot-device-management-registrationcode-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Reject Certificate Transfer API
  slug: open-amazon-iot-device-management-reject-certificate-transfer-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Role Aliases API
  slug: open-amazon-iot-device-management-role-aliases-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Rules API
  slug: open-amazon-iot-device-management-rules-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Security Profile Behaviors API
  slug: open-amazon-iot-device-management-security-profile-behaviors-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Security Profiles API
  slug: open-amazon-iot-device-management-security-profiles-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Security Profiles For Target#securityProfileTargetArn API
  slug: open-amazon-iot-device-management-security-profiles-for-target-securityprofiletargetarn-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Streams API
  slug: open-amazon-iot-device-management-streams-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Tags API
  slug: open-amazon-iot-device-management-tags-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Tags#resourceArn API
  slug: open-amazon-iot-device-management-tags-resourcearn-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Target Policies API
  slug: open-amazon-iot-device-management-target-policies-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Test Authorization API
  slug: open-amazon-iot-device-management-test-authorization-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Thing Groups API
  slug: open-amazon-iot-device-management-thing-groups-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Thing Registration Tasks API
  slug: open-amazon-iot-device-management-thing-registration-tasks-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Thing Types API
  slug: open-amazon-iot-device-management-thing-types-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Things API
  slug: open-amazon-iot-device-management-things-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Transfer Certificate API
  slug: open-amazon-iot-device-management-transfer-certificate-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Untag API
  slug: open-amazon-iot-device-management-untag-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer V2LoggingLevel API
  slug: open-amazon-iot-device-management-v2logginglevel-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer V2LoggingLevel#targetType&targetName API
  slug: open-amazon-iot-device-management-v2logginglevel-targettype-targetname-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer V2LoggingOptions API
  slug: open-amazon-iot-device-management-v2loggingoptions-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Violation Events#startTime&endTime API
  slug: open-amazon-iot-device-management-violation-events-starttime-endtime-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Violations API
  slug: open-amazon-iot-device-management-violations-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-management/rules/amazon-iot-device-management-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-iot-device-management-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-management/rules/amazon-iot-device-management-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-iot-device-management-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-management/rules/amazon-iot-device-management-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-iot-device-management-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-management/vocabulary/amazon-iot-device-management-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-iot-device-management-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-management/data-model/amazon-iot-device-management-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-iot-device-management-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-iot-device-management/cli/amazon-iot-device-management-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-iot-device-management-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-management/conventions/amazon-iot-device-management-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-iot-device-management-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-management/conventions/amazon-iot-device-management-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-iot-device-management-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-management/errors/amazon-iot-device-management-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-iot-device-management-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-management/conformance/amazon-iot-device-management-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-iot-device-management-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-iot-device-management/llms/amazon-iot-device-management-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-iot-device-management-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-iot-device-management/well-known/amazon-iot-device-management-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-iot-device-management-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-iot-device-management/well-known/amazon-iot-device-management-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-iot-device-management-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-device-management/hosts/amazon-iot-device-management-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-iot-device-management-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-device-management/vendors/amazon-iot-device-management-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-iot-device-management-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-iot-device-management/packages/amazon-iot-device-management-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-iot-device-management-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-iot-device-management/packages/amazon-iot-device-management-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-iot-device-management-packages.yml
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
  url: https://developer.amazon.com/frustration-free-setup
- group: operate
  href: https://artifacts.apis.io/amazon-iot-device-management/rate-limits/amazon-iot-device-management-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-iot-device-management-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-iot-device-management/finops/amazon-iot-device-management-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-iot-device-management-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/iot-device-management/pricing/
- group: commercial
  href: https://artifacts.apis.io/amazon-iot-device-management/plans/amazon-iot-device-management-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-iot-device-management-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-device-management/capabilities/amazon-iot-device-management-capability-edges.yml
  title: Amazon IoT Device Management Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-iot-device-management-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-iot-device-management/overview
- group: agent
  href: https://artifacts.apis.io/amazon-iot-device-management/agentic-access/amazon-iot-device-management-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-iot-device-management-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iot-device-management/security/amazon-iot-device-management-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-iot-device-management-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iot-device-management/security/amazon-iot-device-management-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-iot-device-management-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iot-device-management/security/amazon-iot-device-management-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-iot-device-management-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iot-device-management/authentication/amazon-iot-device-management-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-iot-device-management-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/iot-device-management/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/iot-device-management/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/iot/latest/developerguide/iot-thing-management.html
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
  url: https://aws.amazon.com/blogs/iot/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/iot/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-management/rules/amazon-iot-device-management-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-iot-device-management-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-management/vocabulary/amazon-iot-device-management-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-iot-device-management-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-management/json-ld/amazon-iot-device-management-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-iot-device-management-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: other
  href: https://artifacts.apis.io/amazon-iot-device-management/compliance/amazon-iot-device-management-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-iot-device-management-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-iot-device-management/terms/amazon-iot-device-management-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-iot-device-management-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-device-management/privacy/amazon-iot-device-management-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-iot-device-management-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-device-management/eligibility/amazon-iot-device-management-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-iot-device-management-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-iot-device-management/ai-preferences/amazon-iot-device-management-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-iot-device-management-ai-preferences.yml
created: '2026-03-16'
description: AWS IoT Device Management makes it easy to securely onboard, organize, monitor, and remotely manage your IoT devices at scale. You can register your connected devices individually or in bulk, and easily manage permissions so your devices remain secure throughout their lifecycle.
examples:
- key_count: 0
  name: Iot Device Management Abort Criteria List Example
  slug: iot-device-management-abort-criteria-list-example
- key_count: 23
  name: Iot Device Management Action Example
  slug: iot-device-management-action-example
- key_count: 0
  name: Iot Device Management Action List Example
  slug: iot-device-management-action-list-example
- key_count: 0
  name: Iot Device Management Add Thing To Billing Group Response Example
  slug: iot-device-management-add-thing-to-billing-group-response-example
- key_count: 0
  name: Iot Device Management Add Thing To Thing Group Response Example
  slug: iot-device-management-add-thing-to-thing-group-response-example
- key_count: 2
  name: Iot Device Management Add Things To Thing Group Params Example
  slug: iot-device-management-add-things-to-thing-group-params-example
- key_count: 0
  name: Iot Device Management Aggregation Type Values Example
  slug: iot-device-management-aggregation-type-values-example
- key_count: 2
  name: Iot Device Management Alert Target Example
  slug: iot-device-management-alert-target-example
- key_count: 3
  name: Iot Device Management Associate Targets With Job Response Example
  slug: iot-device-management-associate-targets-with-job-response-example
- key_count: 0
  name: Iot Device Management Attach Security Profile Response Example
  slug: iot-device-management-attach-security-profile-response-example
- key_count: 0
  name: Iot Device Management Attach Thing Principal Response Example
  slug: iot-device-management-attach-thing-principal-response-example
- key_count: 2
  name: Iot Device Management Attribute Payload Example
  slug: iot-device-management-attribute-payload-example
- key_count: 0
  name: Iot Device Management Attributes Example
  slug: iot-device-management-attributes-example
- key_count: 0
  name: Iot Device Management Aws Job Abort Criteria List Example
  slug: iot-device-management-aws-job-abort-criteria-list-example
- key_count: 3
  name: Iot Device Management Aws Job Exponential Rollout Rate Example
  slug: iot-device-management-aws-job-exponential-rollout-rate-example
- key_count: 5
  name: Iot Device Management Behavior Example
  slug: iot-device-management-behavior-example
- key_count: 0
  name: Iot Device Management Cancel Audit Mitigation Actions Task Response Example
  slug: iot-device-management-cancel-audit-mitigation-actions-task-response-example
- key_count: 0
  name: Iot Device Management Cancel Audit Task Response Example
  slug: iot-device-management-cancel-audit-task-response-example
- key_count: 0
  name: Iot Device Management Cancel Detect Mitigation Actions Task Response Example
  slug: iot-device-management-cancel-detect-mitigation-actions-task-response-example
- key_count: 3
  name: Iot Device Management Cancel Job Response Example
  slug: iot-device-management-cancel-job-response-example
- key_count: 0
  name: Iot Device Management Clear Default Authorizer Response Example
  slug: iot-device-management-clear-default-authorizer-response-example
- key_count: 0
  name: Iot Device Management Confirm Topic Rule Destination Response Example
  slug: iot-device-management-confirm-topic-rule-destination-response-example
- key_count: 0
  name: Iot Device Management Create Audit Suppression Response Example
  slug: iot-device-management-create-audit-suppression-response-example
- key_count: 2
  name: Iot Device Management Create Authorizer Response Example
  slug: iot-device-management-create-authorizer-response-example
- key_count: 3
  name: Iot Device Management Create Billing Group Response Example
  slug: iot-device-management-create-billing-group-response-example
- key_count: 3
  name: Iot Device Management Create Certificate From Csr Response Example
  slug: iot-device-management-create-certificate-from-csr-response-example
- key_count: 2
  name: Iot Device Management Create Custom Metric Response Example
  slug: iot-device-management-create-custom-metric-response-example
- key_count: 2
  name: Iot Device Management Create Dimension Response Example
  slug: iot-device-management-create-dimension-response-example
- key_count: 2
  name: Iot Device Management Create Domain Configuration Response Example
  slug: iot-device-management-create-domain-configuration-response-example
- key_count: 6
  name: Iot Device Management Create Dynamic Thing Group Response Example
  slug: iot-device-management-create-dynamic-thing-group-response-example
- key_count: 2
  name: Iot Device Management Create Fleet Metric Response Example
  slug: iot-device-management-create-fleet-metric-response-example
- key_count: 3
  name: Iot Device Management Create Job Response Example
  slug: iot-device-management-create-job-response-example
- key_count: 2
  name: Iot Device Management Create Job Template Response Example
  slug: iot-device-management-create-job-template-response-example
- key_count: 4
  name: Iot Device Management Create Keys And Certificate Response Example
  slug: iot-device-management-create-keys-and-certificate-response-example
- key_count: 2
  name: Iot Device Management Create Mitigation Action Response Example
  slug: iot-device-management-create-mitigation-action-response-example
- key_count: 5
  name: Iot Device Management Create O T A Update Response Example
  slug: iot-device-management-create-o-t-a-update-response-example
- key_count: 4
  name: Iot Device Management Create Policy Response Example
  slug: iot-device-management-create-policy-response-example
- key_count: 4
  name: Iot Device Management Create Policy Version Response Example
  slug: iot-device-management-create-policy-version-response-example
- key_count: 4
  name: Iot Device Management Create Provisioning Claim Response Example
  slug: iot-device-management-create-provisioning-claim-response-example
- key_count: 3
  name: Iot Device Management Create Provisioning Template Response Example
  slug: iot-device-management-create-provisioning-template-response-example
- key_count: 4
  name: Iot Device Management Create Provisioning Template Version Response Example
  slug: iot-device-management-create-provisioning-template-version-response-example
- key_count: 2
  name: Iot Device Management Create Role Alias Response Example
  slug: iot-device-management-create-role-alias-response-example
- key_count: 1
  name: Iot Device Management Create Scheduled Audit Response Example
  slug: iot-device-management-create-scheduled-audit-response-example
- key_count: 2
  name: Iot Device Management Create Security Profile Response Example
  slug: iot-device-management-create-security-profile-response-example
- key_count: 4
  name: Iot Device Management Create Stream Response Example
  slug: iot-device-management-create-stream-response-example
- key_count: 3
  name: Iot Device Management Create Thing Group Response Example
  slug: iot-device-management-create-thing-group-response-example
- key_count: 3
  name: Iot Device Management Create Thing Response Example
  slug: iot-device-management-create-thing-response-example
- key_count: 3
  name: Iot Device Management Create Thing Type Response Example
  slug: iot-device-management-create-thing-type-response-example
- key_count: 1
  name: Iot Device Management Create Topic Rule Destination Response Example
  slug: iot-device-management-create-topic-rule-destination-response-example
- key_count: 0
  name: Iot Device Management Delete Account Audit Configuration Response Example
  slug: iot-device-management-delete-account-audit-configuration-response-example
- key_count: 0
  name: Iot Device Management Delete Audit Suppression Response Example
  slug: iot-device-management-delete-audit-suppression-response-example
- key_count: 0
  name: Iot Device Management Delete Authorizer Response Example
  slug: iot-device-management-delete-authorizer-response-example
- key_count: 0
  name: Iot Device Management Delete Billing Group Response Example
  slug: iot-device-management-delete-billing-group-response-example
- key_count: 0
  name: Iot Device Management Delete C A Certificate Response Example
  slug: iot-device-management-delete-c-a-certificate-response-example
- key_count: 0
  name: Iot Device Management Delete Custom Metric Response Example
  slug: iot-device-management-delete-custom-metric-response-example
- key_count: 0
  name: Iot Device Management Delete Dimension Response Example
  slug: iot-device-management-delete-dimension-response-example
- key_count: 0
  name: Iot Device Management Delete Domain Configuration Response Example
  slug: iot-device-management-delete-domain-configuration-response-example
- key_count: 0
  name: Iot Device Management Delete Dynamic Thing Group Response Example
  slug: iot-device-management-delete-dynamic-thing-group-response-example
- key_count: 0
  name: Iot Device Management Delete Mitigation Action Response Example
  slug: iot-device-management-delete-mitigation-action-response-example
- key_count: 0
  name: Iot Device Management Delete O T A Update Response Example
  slug: iot-device-management-delete-o-t-a-update-response-example
- key_count: 0
  name: Iot Device Management Delete Provisioning Template Response Example
  slug: iot-device-management-delete-provisioning-template-response-example
- key_count: 0
  name: Iot Device Management Delete Provisioning Template Version Response Example
  slug: iot-device-management-delete-provisioning-template-version-response-example
- key_count: 0
  name: Iot Device Management Delete Registration Code Response Example
  slug: iot-device-management-delete-registration-code-response-example
- key_count: 0
  name: Iot Device Management Delete Role Alias Response Example
  slug: iot-device-management-delete-role-alias-response-example
- key_count: 0
  name: Iot Device Management Delete Scheduled Audit Response Example
  slug: iot-device-management-delete-scheduled-audit-response-example
- key_count: 0
  name: Iot Device Management Delete Security Profile Response Example
  slug: iot-device-management-delete-security-profile-response-example
- key_count: 0
  name: Iot Device Management Delete Stream Response Example
  slug: iot-device-management-delete-stream-response-example
- key_count: 0
  name: Iot Device Management Delete Thing Group Response Example
  slug: iot-device-management-delete-thing-group-response-example
- key_count: 0
  name: Iot Device Management Delete Thing Response Example
  slug: iot-device-management-delete-thing-response-example
- key_count: 0
  name: Iot Device Management Delete Thing Type Response Example
  slug: iot-device-management-delete-thing-type-response-example
- key_count: 0
  name: Iot Device Management Delete Topic Rule Destination Response Example
  slug: iot-device-management-delete-topic-rule-destination-response-example
- key_count: 0
  name: Iot Device Management Deprecate Thing Type Response Example
  slug: iot-device-management-deprecate-thing-type-response-example
- key_count: 3
  name: Iot Device Management Describe Account Audit Configuration Response Example
  slug: iot-device-management-describe-account-audit-configuration-response-example
- key_count: 1
  name: Iot Device Management Describe Audit Finding Response Example
  slug: iot-device-management-describe-audit-finding-response-example
- key_count: 7
  name: Iot Device Management Describe Audit Mitigation Actions Task Response Example
  slug: iot-device-management-describe-audit-mitigation-actions-task-response-example
- key_count: 5
  name: Iot Device Management Describe Audit Suppression Response Example
  slug: iot-device-management-describe-audit-suppression-response-example
- key_count: 6
  name: Iot Device Management Describe Audit Task Response Example
  slug: iot-device-management-describe-audit-task-response-example
- key_count: 1
  name: Iot Device Management Describe Authorizer Response Example
  slug: iot-device-management-describe-authorizer-response-example
- key_count: 6
  name: Iot Device Management Describe Billing Group Response Example
  slug: iot-device-management-describe-billing-group-response-example
- key_count: 2
  name: Iot Device Management Describe C A Certificate Response Example
  slug: iot-device-management-describe-c-a-certificate-response-example
- key_count: 1
  name: Iot Device Management Describe Certificate Response Example
  slug: iot-device-management-describe-certificate-response-example
- key_count: 6
  name: Iot Device Management Describe Custom Metric Response Example
  slug: iot-device-management-describe-custom-metric-response-example
- key_count: 1
  name: Iot Device Management Describe Default Authorizer Response Example
  slug: iot-device-management-describe-default-authorizer-response-example
- key_count: 1
  name: Iot Device Management Describe Detect Mitigation Actions Task Response Example
  slug: iot-device-management-describe-detect-mitigation-actions-task-response-example
- key_count: 6
  name: Iot Device Management Describe Dimension Response Example
  slug: iot-device-management-describe-dimension-response-example
- key_count: 9
  name: Iot Device Management Describe Domain Configuration Response Example
  slug: iot-device-management-describe-domain-configuration-response-example
- key_count: 1
  name: Iot Device Management Describe Endpoint Response Example
  slug: iot-device-management-describe-endpoint-response-example
- key_count: 3
  name: Iot Device Management Describe Event Configurations Response Example
  slug: iot-device-management-describe-event-configurations-response-example
- key_count: 13
  name: Iot Device Management Describe Fleet Metric Response Example
  slug: iot-device-management-describe-fleet-metric-response-example
- key_count: 3
  name: Iot Device Management Describe Index Response Example
  slug: iot-device-management-describe-index-response-example
- key_count: 1
  name: Iot Device Management Describe Job Execution Response Example
  slug: iot-device-management-describe-job-execution-response-example
- key_count: 2
  name: Iot Device Management Describe Job Response Example
  slug: iot-device-management-describe-job-response-example
- key_count: 12
  name: Iot Device Management Describe Job Template Response Example
  slug: iot-device-management-describe-job-template-response-example
- key_count: 7
  name: Iot Device Management Describe Managed Job Template Response Example
  slug: iot-device-management-describe-managed-job-template-response-example
- key_count: 8
  name: Iot Device Management Describe Mitigation Action Response Example
  slug: iot-device-management-describe-mitigation-action-response-example
- key_count: 11
  name: Iot Device Management Describe Provisioning Template Response Example
  slug: iot-device-management-describe-provisioning-template-response-example
- key_count: 4
  name: Iot Device Management Describe Provisioning Template Version Response Example
  slug: iot-device-management-describe-provisioning-template-version-response-example
- key_count: 1
  name: Iot Device Management Describe Role Alias Response Example
  slug: iot-device-management-describe-role-alias-response-example
- key_count: 6
  name: Iot Device Management Describe Scheduled Audit Response Example
  slug: iot-device-management-describe-scheduled-audit-response-example
- key_count: 10
  name: Iot Device Management Describe Security Profile Response Example
  slug: iot-device-management-describe-security-profile-response-example
- key_count: 1
  name: Iot Device Management Describe Stream Response Example
  slug: iot-device-management-describe-stream-response-example
- key_count: 10
  name: Iot Device Management Describe Thing Group Response Example
  slug: iot-device-management-describe-thing-group-response-example
- key_count: 12
  name: Iot Device Management Describe Thing Registration Task Response Example
  slug: iot-device-management-describe-thing-registration-task-response-example
- key_count: 8
  name: Iot Device Management Describe Thing Response Example
  slug: iot-device-management-describe-thing-response-example
- key_count: 5
  name: Iot Device Management Describe Thing Type Response Example
  slug: iot-device-management-describe-thing-type-response-example
- key_count: 0
  name: Iot Device Management Detach Security Profile Response Example
  slug: iot-device-management-detach-security-profile-response-example
- key_count: 0
  name: Iot Device Management Detach Thing Principal Response Example
  slug: iot-device-management-detach-thing-principal-response-example
- key_count: 2
  name: Iot Device Management Enable Io T Logging Params Example
  slug: iot-device-management-enable-io-t-logging-params-example
- key_count: 3
  name: Iot Device Management Exponential Rollout Rate Example
  slug: iot-device-management-exponential-rollout-rate-example
- key_count: 2
  name: Iot Device Management Get Behavior Model Training Summaries Response Example
  slug: iot-device-management-get-behavior-model-training-summaries-response-example
- key_count: 2
  name: Iot Device Management Get Buckets Aggregation Response Example
  slug: iot-device-management-get-buckets-aggregation-response-example
- key_count: 1
  name: Iot Device Management Get Cardinality Response Example
  slug: iot-device-management-get-cardinality-response-example
- key_count: 1
  name: Iot Device Management Get Effective Policies Response Example
  slug: iot-device-management-get-effective-policies-response-example
- key_count: 2
  name: Iot Device Management Get Indexing Configuration Response Example
  slug: iot-device-management-get-indexing-configuration-response-example
- key_count: 1
  name: Iot Device Management Get Job Document Response Example
  slug: iot-device-management-get-job-document-response-example
- key_count: 2
  name: Iot Device Management Get Logging Options Response Example
  slug: iot-device-management-get-logging-options-response-example
- key_count: 1
  name: Iot Device Management Get O T A Update Response Example
  slug: iot-device-management-get-o-t-a-update-response-example
- key_count: 1
  name: Iot Device Management Get Percentiles Response Example
  slug: iot-device-management-get-percentiles-response-example
- key_count: 7
  name: Iot Device Management Get Policy Response Example
  slug: iot-device-management-get-policy-response-example
- key_count: 8
  name: Iot Device Management Get Policy Version Response Example
  slug: iot-device-management-get-policy-version-response-example
- key_count: 1
  name: Iot Device Management Get Registration Code Response Example
  slug: iot-device-management-get-registration-code-response-example
- key_count: 1
  name: Iot Device Management Get Statistics Response Example
  slug: iot-device-management-get-statistics-response-example
- key_count: 1
  name: Iot Device Management Get Topic Rule Destination Response Example
  slug: iot-device-management-get-topic-rule-destination-response-example
- key_count: 2
  name: Iot Device Management Get Topic Rule Response Example
  slug: iot-device-management-get-topic-rule-response-example
- key_count: 3
  name: Iot Device Management Get V2 Logging Options Response Example
  slug: iot-device-management-get-v2-logging-options-response-example
- key_count: 1
  name: Iot Device Management Http Url Destination Configuration Example
  slug: iot-device-management-http-url-destination-configuration-example
- key_count: 3
  name: Iot Device Management Issuer Certificate Identifier Example
  slug: iot-device-management-issuer-certificate-identifier-example
- key_count: 2
  name: Iot Device Management List Active Violations Response Example
  slug: iot-device-management-list-active-violations-response-example
- key_count: 2
  name: Iot Device Management List Attached Policies Response Example
  slug: iot-device-management-list-attached-policies-response-example
- key_count: 2
  name: Iot Device Management List Audit Findings Response Example
  slug: iot-device-management-list-audit-findings-response-example
- key_count: 2
  name: Iot Device Management List Audit Mitigation Actions Executions Response Example
  slug: iot-device-management-list-audit-mitigation-actions-executions-response-example
- key_count: 2
  name: Iot Device Management List Audit Mitigation Actions Tasks Response Example
  slug: iot-device-management-list-audit-mitigation-actions-tasks-response-example
- key_count: 2
  name: Iot Device Management List Audit Suppressions Response Example
  slug: iot-device-management-list-audit-suppressions-response-example
- key_count: 2
  name: Iot Device Management List Audit Tasks Response Example
  slug: iot-device-management-list-audit-tasks-response-example
- key_count: 2
  name: Iot Device Management List Authorizers Response Example
  slug: iot-device-management-list-authorizers-response-example
- key_count: 2
  name: Iot Device Management List Billing Groups Response Example
  slug: iot-device-management-list-billing-groups-response-example
- key_count: 2
  name: Iot Device Management List C A Certificates Response Example
  slug: iot-device-management-list-c-a-certificates-response-example
- key_count: 2
  name: Iot Device Management List Certificates By C A Response Example
  slug: iot-device-management-list-certificates-by-c-a-response-example
- key_count: 2
  name: Iot Device Management List Certificates Response Example
  slug: iot-device-management-list-certificates-response-example
- key_count: 2
  name: Iot Device Management List Custom Metrics Response Example
  slug: iot-device-management-list-custom-metrics-response-example
- key_count: 2
  name: Iot Device Management List Detect Mitigation Actions Executions Response Example
  slug: iot-device-management-list-detect-mitigation-actions-executions-response-example
- key_count: 2
  name: Iot Device Management List Detect Mitigation Actions Tasks Response Example
  slug: iot-device-management-list-detect-mitigation-actions-tasks-response-example
- key_count: 2
  name: Iot Device Management List Dimensions Response Example
  slug: iot-device-management-list-dimensions-response-example
- key_count: 2
  name: Iot Device Management List Domain Configurations Response Example
  slug: iot-device-management-list-domain-configurations-response-example
- key_count: 2
  name: Iot Device Management List Fleet Metrics Response Example
  slug: iot-device-management-list-fleet-metrics-response-example
- key_count: 2
  name: Iot Device Management List Indices Response Example
  slug: iot-device-management-list-indices-response-example
- key_count: 2
  name: Iot Device Management List Job Executions For Job Response Example
  slug: iot-device-management-list-job-executions-for-job-response-example
- key_count: 2
  name: Iot Device Management List Job Executions For Thing Response Example
  slug: iot-device-management-list-job-executions-for-thing-response-example
- key_count: 2
  name: Iot Device Management List Job Templates Response Example
  slug: iot-device-management-list-job-templates-response-example
- key_count: 2
  name: Iot Device Management List Jobs Response Example
  slug: iot-device-management-list-jobs-response-example
- key_count: 2
  name: Iot Device Management List Managed Job Templates Response Example
  slug: iot-device-management-list-managed-job-templates-response-example
- key_count: 2
  name: Iot Device Management List Metric Values Response Example
  slug: iot-device-management-list-metric-values-response-example
- key_count: 2
  name: Iot Device Management List Mitigation Actions Response Example
  slug: iot-device-management-list-mitigation-actions-response-example
- key_count: 2
  name: Iot Device Management List O T A Updates Response Example
  slug: iot-device-management-list-o-t-a-updates-response-example
- key_count: 2
  name: Iot Device Management List Outgoing Certificates Response Example
  slug: iot-device-management-list-outgoing-certificates-response-example
- key_count: 2
  name: Iot Device Management List Policies Response Example
  slug: iot-device-management-list-policies-response-example
- key_count: 2
  name: Iot Device Management List Policy Principals Response Example
  slug: iot-device-management-list-policy-principals-response-example
- key_count: 1
  name: Iot Device Management List Policy Versions Response Example
  slug: iot-device-management-list-policy-versions-response-example
- key_count: 2
  name: Iot Device Management List Principal Policies Response Example
  slug: iot-device-management-list-principal-policies-response-example
- key_count: 2
  name: Iot Device Management List Principal Things Response Example
  slug: iot-device-management-list-principal-things-response-example
- key_count: 2
  name: Iot Device Management List Provisioning Template Versions Response Example
  slug: iot-device-management-list-provisioning-template-versions-response-example
- key_count: 2
  name: Iot Device Management List Provisioning Templates Response Example
  slug: iot-device-management-list-provisioning-templates-response-example
- key_count: 2
  name: Iot Device Management List Related Resources For Audit Finding Response Example
  slug: iot-device-management-list-related-resources-for-audit-finding-response-example
- key_count: 2
  name: Iot Device Management List Role Aliases Response Example
  slug: iot-device-management-list-role-aliases-response-example
- key_count: 2
  name: Iot Device Management List Scheduled Audits Response Example
  slug: iot-device-management-list-scheduled-audits-response-example
- key_count: 2
  name: Iot Device Management List Security Profiles For Target Response Example
  slug: iot-device-management-list-security-profiles-for-target-response-example
- key_count: 2
  name: Iot Device Management List Security Profiles Response Example
  slug: iot-device-management-list-security-profiles-response-example
- key_count: 2
  name: Iot Device Management List Streams Response Example
  slug: iot-device-management-list-streams-response-example
- key_count: 2
  name: Iot Device Management List Tags For Resource Response Example
  slug: iot-device-management-list-tags-for-resource-response-example
- key_count: 2
  name: Iot Device Management List Targets For Policy Response Example
  slug: iot-device-management-list-targets-for-policy-response-example
- key_count: 2
  name: Iot Device Management List Targets For Security Profile Response Example
  slug: iot-device-management-list-targets-for-security-profile-response-example
- key_count: 2
  name: Iot Device Management List Thing Groups For Thing Response Example
  slug: iot-device-management-list-thing-groups-for-thing-response-example
- key_count: 2
  name: Iot Device Management List Thing Groups Response Example
  slug: iot-device-management-list-thing-groups-response-example
- key_count: 2
  name: Iot Device Management List Thing Principals Response Example
  slug: iot-device-management-list-thing-principals-response-example
- key_count: 3
  name: Iot Device Management List Thing Registration Task Reports Response Example
  slug: iot-device-management-list-thing-registration-task-reports-response-example
- key_count: 2
  name: Iot Device Management List Thing Registration Tasks Response Example
  slug: iot-device-management-list-thing-registration-tasks-response-example
- key_count: 2
  name: Iot Device Management List Thing Types Response Example
  slug: iot-device-management-list-thing-types-response-example
- key_count: 2
  name: Iot Device Management List Things In Billing Group Response Example
  slug: iot-device-management-list-things-in-billing-group-response-example
- key_count: 2
  name: Iot Device Management List Things In Thing Group Response Example
  slug: iot-device-management-list-things-in-thing-group-response-example
- key_count: 2
  name: Iot Device Management List Things Response Example
  slug: iot-device-management-list-things-response-example
- key_count: 2
  name: Iot Device Management List Topic Rule Destinations Response Example
  slug: iot-device-management-list-topic-rule-destinations-response-example
- key_count: 2
  name: Iot Device Management List Topic Rules Response Example
  slug: iot-device-management-list-topic-rules-response-example
- key_count: 2
  name: Iot Device Management Maintenance Window Example
  slug: iot-device-management-maintenance-window-example
- key_count: 0
  name: Iot Device Management Maintenance Windows Example
  slug: iot-device-management-maintenance-windows-example
- key_count: 2
  name: Iot Device Management Metric To Retain Example
  slug: iot-device-management-metric-to-retain-example
- key_count: 6
  name: Iot Device Management O T A Update File Example
  slug: iot-device-management-o-t-a-update-file-example
- key_count: 2
  name: Iot Device Management Policy Version Identifier Example
  slug: iot-device-management-policy-version-identifier-example
- key_count: 1
  name: Iot Device Management Publish Finding To Sns Params Example
  slug: iot-device-management-publish-finding-to-sns-params-example
- key_count: 1
  name: Iot Device Management Replace Default Policy Version Params Example
  slug: iot-device-management-replace-default-policy-version-params-example
- key_count: 0
  name: Iot Device Management Retry Criteria List Example
  slug: iot-device-management-retry-criteria-list-example
- key_count: 0
  name: Iot Device Management Searchable Attributes Example
  slug: iot-device-management-searchable-attributes-example
- key_count: 2
  name: Iot Device Management Stream File Example
  slug: iot-device-management-stream-file-example
- key_count: 2
  name: Iot Device Management Tag Example
  slug: iot-device-management-tag-example
- key_count: 1
  name: Iot Device Management Terms Aggregation Example
  slug: iot-device-management-terms-aggregation-example
- key_count: 1
  name: Iot Device Management Update C A Certificate Params Example
  slug: iot-device-management-update-c-a-certificate-params-example
- key_count: 1
  name: Iot Device Management Update Device Certificate Params Example
  slug: iot-device-management-update-device-certificate-params-example
- key_count: 4
  name: Iot Device Management Vpc Destination Configuration Example
  slug: iot-device-management-vpc-destination-configuration-example
features:
- description: Register thousands of devices simultaneously using bulk registration templates.
  name: Bulk Device Registration
- description: Search and query your entire device fleet based on attributes and shadow state.
  name: Fleet Indexing
- description: Deploy firmware updates, configuration changes, and software remotely at scale.
  name: Remote Jobs
- description: Organize devices into hierarchical groups for policies and bulk operations.
  name: Thing Groups
- description: Create secure bidirectional tunnels to devices behind firewalls for remote troubleshooting.
  name: Tunnel Secure
finops:
- has_sources: true
  method: derived
  name: Amazon IoT Device Management Finops
  primary_unit: device
  service_category: ''
  slug: amazon-iot-device-management-finops
  template: false
graphqls:
- description: This GraphQL schema models the AWS IoT Device Management fleet management REST API. It covers device registration, fleet indexing and search, job orchestration for remote management, thing groups, bil
  name: AWS IoT Device Management GraphQL Schema
  slug: amazon-iot-device-management-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-iot-device-management.png
integrations:
- description: All device management operations integrate with IoT Core connectivity.
  name: AWS IoT Core
- description: Trigger automation workflows based on job status changes.
  name: AWS Lambda
- description: Store firmware and configuration files for remote deployment.
  name: Amazon S3
json_schemas:
- name: ActionList
  property_count: 0
  slug: amazon-iot-device-management-action-list
- name: Action
  property_count: 23
  slug: amazon-iot-device-management-action
- name: AddThingsToThingGroupParams
  property_count: 2
  slug: amazon-iot-device-management-add-things-to-thing-group-params
- name: AggregationTypeName
  property_count: 0
  slug: amazon-iot-device-management-aggregation-type-name
- name: AggregationTypeValues
  property_count: 0
  slug: amazon-iot-device-management-aggregation-type-values
- name: AlertTarget
  property_count: 2
  slug: amazon-iot-device-management-alert-target
- name: AssociateTargetsWithJobResponse
  property_count: 3
  slug: amazon-iot-device-management-associate-targets-with-job-response
- name: AttributePayload
  property_count: 2
  slug: amazon-iot-device-management-attribute-payload
- name: AuditNotificationTarget
  property_count: 3
  slug: amazon-iot-device-management-audit-notification-target
- name: AuthInfo
  property_count: 2
  slug: amazon-iot-device-management-auth-info
- name: AwsIotSqlVersion
  property_count: 0
  slug: amazon-iot-device-management-aws-iot-sql-version
- name: BehaviorName
  property_count: 0
  slug: amazon-iot-device-management-behavior-name
- name: Behavior
  property_count: 5
  slug: amazon-iot-device-management-behavior
- name: CancelJobResponse
  property_count: 3
  slug: amazon-iot-device-management-cancel-job-response
- name: ClearDefaultAuthorizerResponse
  property_count: 0
  slug: amazon-iot-device-management-clear-default-authorizer-response
- name: Configuration
  property_count: 1
  slug: amazon-iot-device-management-configuration
- name: ConfirmTopicRuleDestinationResponse
  property_count: 0
  slug: amazon-iot-device-management-confirm-topic-rule-destination-response
- name: CreateAuthorizerResponse
  property_count: 2
  slug: amazon-iot-device-management-create-authorizer-response
- name: CreateBillingGroupResponse
  property_count: 3
  slug: amazon-iot-device-management-create-billing-group-response
- name: CreateCertificateFromCsrResponse
  property_count: 3
  slug: amazon-iot-device-management-create-certificate-from-csr-response
- name: CreateCustomMetricResponse
  property_count: 2
  slug: amazon-iot-device-management-create-custom-metric-response
- name: CreateDimensionResponse
  property_count: 2
  slug: amazon-iot-device-management-create-dimension-response
- name: CreateDynamicThingGroupResponse
  property_count: 6
  slug: amazon-iot-device-management-create-dynamic-thing-group-response
- name: CreateFleetMetricResponse
  property_count: 2
  slug: amazon-iot-device-management-create-fleet-metric-response
- name: CreateJobResponse
  property_count: 3
  slug: amazon-iot-device-management-create-job-response
- name: CreateJobTemplateResponse
  property_count: 2
  slug: amazon-iot-device-management-create-job-template-response
- name: CreateKeysAndCertificateResponse
  property_count: 4
  slug: amazon-iot-device-management-create-keys-and-certificate-response
- name: CreatePolicyResponse
  property_count: 4
  slug: amazon-iot-device-management-create-policy-response
- name: CreatePolicyVersionResponse
  property_count: 4
  slug: amazon-iot-device-management-create-policy-version-response
- name: CreateProvisioningClaimResponse
  property_count: 4
  slug: amazon-iot-device-management-create-provisioning-claim-response
- name: CreateProvisioningTemplateResponse
  property_count: 3
  slug: amazon-iot-device-management-create-provisioning-template-response
- name: CreateProvisioningTemplateVersionResponse
  property_count: 4
  slug: amazon-iot-device-management-create-provisioning-template-version-response
- name: CreateRoleAliasResponse
  property_count: 2
  slug: amazon-iot-device-management-create-role-alias-response
- name: CreateStreamResponse
  property_count: 4
  slug: amazon-iot-device-management-create-stream-response
- name: CreateThingGroupResponse
  property_count: 3
  slug: amazon-iot-device-management-create-thing-group-response
- name: CreateThingResponse
  property_count: 3
  slug: amazon-iot-device-management-create-thing-response
- name: CreateThingTypeResponse
  property_count: 3
  slug: amazon-iot-device-management-create-thing-type-response
- name: CreateTopicRuleDestinationResponse
  property_count: 1
  slug: amazon-iot-device-management-create-topic-rule-destination-response
- name: DeleteCACertificateResponse
  property_count: 0
  slug: amazon-iot-device-management-delete-cacertificate-response
- name: DeleteCustomMetricResponse
  property_count: 0
  slug: amazon-iot-device-management-delete-custom-metric-response
- name: DeleteDynamicThingGroupResponse
  property_count: 0
  slug: amazon-iot-device-management-delete-dynamic-thing-group-response
- name: DeleteRoleAliasResponse
  property_count: 0
  slug: amazon-iot-device-management-delete-role-alias-response
- name: DeleteThingTypeResponse
  property_count: 0
  slug: amazon-iot-device-management-delete-thing-type-response
- name: DeleteTopicRuleDestinationResponse
  property_count: 0
  slug: amazon-iot-device-management-delete-topic-rule-destination-response
- name: DeprecateThingTypeResponse
  property_count: 0
  slug: amazon-iot-device-management-deprecate-thing-type-response
- name: DescribeAccountAuditConfigurationResponse
  property_count: 3
  slug: amazon-iot-device-management-describe-account-audit-configuration-response
- name: DescribeAuditMitigationActionsTaskResponse
  property_count: 7
  slug: amazon-iot-device-management-describe-audit-mitigation-actions-task-response
- name: DescribeAuditSuppressionResponse
  property_count: 5
  slug: amazon-iot-device-management-describe-audit-suppression-response
- name: DescribeAuditTaskResponse
  property_count: 6
  slug: amazon-iot-device-management-describe-audit-task-response
- name: DescribeAuthorizerResponse
  property_count: 1
  slug: amazon-iot-device-management-describe-authorizer-response
- name: DescribeBillingGroupResponse
  property_count: 6
  slug: amazon-iot-device-management-describe-billing-group-response
- name: DescribeCACertificateResponse
  property_count: 2
  slug: amazon-iot-device-management-describe-cacertificate-response
- name: DescribeCertificateResponse
  property_count: 1
  slug: amazon-iot-device-management-describe-certificate-response
- name: DescribeCustomMetricResponse
  property_count: 6
  slug: amazon-iot-device-management-describe-custom-metric-response
- name: DescribeDefaultAuthorizerResponse
  property_count: 1
  slug: amazon-iot-device-management-describe-default-authorizer-response
- name: DescribeDetectMitigationActionsTaskResponse
  property_count: 1
  slug: amazon-iot-device-management-describe-detect-mitigation-actions-task-response
- name: DescribeDimensionResponse
  property_count: 6
  slug: amazon-iot-device-management-describe-dimension-response
- name: DescribeDomainConfigurationResponse
  property_count: 9
  slug: amazon-iot-device-management-describe-domain-configuration-response
- name: DescribeEndpointResponse
  property_count: 1
  slug: amazon-iot-device-management-describe-endpoint-response
- name: DescribeEventConfigurationsResponse
  property_count: 3
  slug: amazon-iot-device-management-describe-event-configurations-response
- name: DescribeFleetMetricResponse
  property_count: 13
  slug: amazon-iot-device-management-describe-fleet-metric-response
- name: DescribeIndexResponse
  property_count: 3
  slug: amazon-iot-device-management-describe-index-response
- name: DescribeJobTemplateResponse
  property_count: 12
  slug: amazon-iot-device-management-describe-job-template-response
- name: DescribeManagedJobTemplateResponse
  property_count: 7
  slug: amazon-iot-device-management-describe-managed-job-template-response
- name: DescribeMitigationActionResponse
  property_count: 8
  slug: amazon-iot-device-management-describe-mitigation-action-response
- name: DescribeProvisioningTemplateResponse
  property_count: 11
  slug: amazon-iot-device-management-describe-provisioning-template-response
- name: DescribeProvisioningTemplateVersionResponse
  property_count: 4
  slug: amazon-iot-device-management-describe-provisioning-template-version-response
- name: DescribeRoleAliasResponse
  property_count: 1
  slug: amazon-iot-device-management-describe-role-alias-response
- name: DescribeScheduledAuditResponse
  property_count: 6
  slug: amazon-iot-device-management-describe-scheduled-audit-response
- name: DescribeSecurityProfileResponse
  property_count: 10
  slug: amazon-iot-device-management-describe-security-profile-response
- name: DescribeStreamResponse
  property_count: 1
  slug: amazon-iot-device-management-describe-stream-response
- name: DescribeThingGroupResponse
  property_count: 10
  slug: amazon-iot-device-management-describe-thing-group-response
- name: DescribeThingRegistrationTaskResponse
  property_count: 12
  slug: amazon-iot-device-management-describe-thing-registration-task-response
- name: DescribeThingResponse
  property_count: 8
  slug: amazon-iot-device-management-describe-thing-response
- name: DescribeThingTypeResponse
  property_count: 5
  slug: amazon-iot-device-management-describe-thing-type-response
- name: DeviceDefenderIndexingMode
  property_count: 0
  slug: amazon-iot-device-management-device-defender-indexing-mode
- name: DimensionStringValue
  property_count: 0
  slug: amazon-iot-device-management-dimension-string-value
- name: EnableIoTLoggingParams
  property_count: 2
  slug: amazon-iot-device-management-enable-io-tlogging-params
- name: ExponentialRolloutRate
  property_count: 3
  slug: amazon-iot-device-management-exponential-rollout-rate
- name: Fields
  property_count: 0
  slug: amazon-iot-device-management-fields
- name: GetBehaviorModelTrainingSummariesResponse
  property_count: 2
  slug: amazon-iot-device-management-get-behavior-model-training-summaries-response
- name: GetBucketsAggregationResponse
  property_count: 2
  slug: amazon-iot-device-management-get-buckets-aggregation-response
- name: GetEffectivePoliciesResponse
  property_count: 1
  slug: amazon-iot-device-management-get-effective-policies-response
- name: GetIndexingConfigurationResponse
  property_count: 2
  slug: amazon-iot-device-management-get-indexing-configuration-response
- name: GetPolicyResponse
  property_count: 7
  slug: amazon-iot-device-management-get-policy-response
- name: GetPolicyVersionResponse
  property_count: 8
  slug: amazon-iot-device-management-get-policy-version-response
- name: GetRegistrationCodeResponse
  property_count: 1
  slug: amazon-iot-device-management-get-registration-code-response
- name: GetStatisticsResponse
  property_count: 1
  slug: amazon-iot-device-management-get-statistics-response
- name: GetTopicRuleDestinationResponse
  property_count: 1
  slug: amazon-iot-device-management-get-topic-rule-destination-response
- name: GetTopicRuleResponse
  property_count: 2
  slug: amazon-iot-device-management-get-topic-rule-response
- name: HttpHeaders
  property_count: 0
  slug: amazon-iot-device-management-http-headers
- name: HttpUrlDestinationConfiguration
  property_count: 1
  slug: amazon-iot-device-management-http-url-destination-configuration
- name: IndexingFilter
  property_count: 1
  slug: amazon-iot-device-management-indexing-filter
- name: IsDisabled
  property_count: 0
  slug: amazon-iot-device-management-is-disabled
- name: ListActiveViolationsResponse
  property_count: 2
  slug: amazon-iot-device-management-list-active-violations-response
- name: ListAttachedPoliciesResponse
  property_count: 2
  slug: amazon-iot-device-management-list-attached-policies-response
- name: ListAuthorizersResponse
  property_count: 2
  slug: amazon-iot-device-management-list-authorizers-response
- name: ListBillingGroupsResponse
  property_count: 2
  slug: amazon-iot-device-management-list-billing-groups-response
- name: ListCACertificatesResponse
  property_count: 2
  slug: amazon-iot-device-management-list-cacertificates-response
- name: ListCertificatesByCAResponse
  property_count: 2
  slug: amazon-iot-device-management-list-certificates-by-caresponse
- name: ListCertificatesResponse
  property_count: 2
  slug: amazon-iot-device-management-list-certificates-response
- name: ListCustomMetricsResponse
  property_count: 2
  slug: amazon-iot-device-management-list-custom-metrics-response
- name: ListDetectMitigationActionsExecutionsResponse
  property_count: 2
  slug: amazon-iot-device-management-list-detect-mitigation-actions-executions-response
- name: ListDetectMitigationActionsTasksResponse
  property_count: 2
  slug: amazon-iot-device-management-list-detect-mitigation-actions-tasks-response
- name: ListDimensionsResponse
  property_count: 2
  slug: amazon-iot-device-management-list-dimensions-response
- name: ListFleetMetricsResponse
  property_count: 2
  slug: amazon-iot-device-management-list-fleet-metrics-response
- name: ListIndicesResponse
  property_count: 2
  slug: amazon-iot-device-management-list-indices-response
- name: ListJobExecutionsForJobResponse
  property_count: 2
  slug: amazon-iot-device-management-list-job-executions-for-job-response
- name: ListJobExecutionsForThingResponse
  property_count: 2
  slug: amazon-iot-device-management-list-job-executions-for-thing-response
- name: ListJobTemplatesResponse
  property_count: 2
  slug: amazon-iot-device-management-list-job-templates-response
- name: ListManagedJobTemplatesResponse
  property_count: 2
  slug: amazon-iot-device-management-list-managed-job-templates-response
- name: ListMetricValuesResponse
  property_count: 2
  slug: amazon-iot-device-management-list-metric-values-response
- name: ListOutgoingCertificatesResponse
  property_count: 2
  slug: amazon-iot-device-management-list-outgoing-certificates-response
- name: ListPoliciesResponse
  property_count: 2
  slug: amazon-iot-device-management-list-policies-response
- name: ListPolicyPrincipalsResponse
  property_count: 2
  slug: amazon-iot-device-management-list-policy-principals-response
- name: ListPrincipalPoliciesResponse
  property_count: 2
  slug: amazon-iot-device-management-list-principal-policies-response
- name: ListPrincipalThingsResponse
  property_count: 2
  slug: amazon-iot-device-management-list-principal-things-response
- name: ListRoleAliasesResponse
  property_count: 2
  slug: amazon-iot-device-management-list-role-aliases-response
- name: ListSecurityProfilesForTargetResponse
  property_count: 2
  slug: amazon-iot-device-management-list-security-profiles-for-target-response
- name: ListSecurityProfilesResponse
  property_count: 2
  slug: amazon-iot-device-management-list-security-profiles-response
- name: ListStreamsResponse
  property_count: 2
  slug: amazon-iot-device-management-list-streams-response
- name: ListTagsForResourceResponse
  property_count: 2
  slug: amazon-iot-device-management-list-tags-for-resource-response
- name: ListTargetsForPolicyResponse
  property_count: 2
  slug: amazon-iot-device-management-list-targets-for-policy-response
- name: ListThingGroupsForThingResponse
  property_count: 2
  slug: amazon-iot-device-management-list-thing-groups-for-thing-response
- name: ListThingGroupsResponse
  property_count: 2
  slug: amazon-iot-device-management-list-thing-groups-response
- name: ListThingPrincipalsResponse
  property_count: 2
  slug: amazon-iot-device-management-list-thing-principals-response
- name: ListThingRegistrationTaskReportsResponse
  property_count: 3
  slug: amazon-iot-device-management-list-thing-registration-task-reports-response
- name: ListThingRegistrationTasksResponse
  property_count: 2
  slug: amazon-iot-device-management-list-thing-registration-tasks-response
- name: ListThingTypesResponse
  property_count: 2
  slug: amazon-iot-device-management-list-thing-types-response
- name: ListThingsInBillingGroupResponse
  property_count: 2
  slug: amazon-iot-device-management-list-things-in-billing-group-response
- name: ListThingsInThingGroupResponse
  property_count: 2
  slug: amazon-iot-device-management-list-things-in-thing-group-response
- name: ListThingsResponse
  property_count: 2
  slug: amazon-iot-device-management-list-things-response
- name: ListTopicRuleDestinationsResponse
  property_count: 2
  slug: amazon-iot-device-management-list-topic-rule-destinations-response
- name: ListTopicRulesResponse
  property_count: 2
  slug: amazon-iot-device-management-list-topic-rules-response
- name: ListViolationEventsResponse
  property_count: 2
  slug: amazon-iot-device-management-list-violation-events-response
- name: MaintenanceWindow
  property_count: 2
  slug: amazon-iot-device-management-maintenance-window
- name: MetricToRetain
  property_count: 2
  slug: amazon-iot-device-management-metric-to-retain
- name: PolicyName
  property_count: 0
  slug: amazon-iot-device-management-policy-name
- name: PublishFindingToSnsParams
  property_count: 1
  slug: amazon-iot-device-management-publish-finding-to-sns-params
- name: PutVerificationStateOnViolationResponse
  property_count: 0
  slug: amazon-iot-device-management-put-verification-state-on-violation-response
- name: RegisterCACertificateResponse
  property_count: 2
  slug: amazon-iot-device-management-register-cacertificate-response
- name: RegisterCertificateResponse
  property_count: 2
  slug: amazon-iot-device-management-register-certificate-response
- name: RegisterCertificateWithoutCAResponse
  property_count: 2
  slug: amazon-iot-device-management-register-certificate-without-caresponse
- name: SearchIndexResponse
  property_count: 3
  slug: amazon-iot-device-management-search-index-response
- name: SetDefaultAuthorizerResponse
  property_count: 2
  slug: amazon-iot-device-management-set-default-authorizer-response
- name: StartDetectMitigationActionsTaskResponse
  property_count: 1
  slug: amazon-iot-device-management-start-detect-mitigation-actions-task-response
- name: StartThingRegistrationTaskResponse
  property_count: 1
  slug: amazon-iot-device-management-start-thing-registration-task-response
- name: StopThingRegistrationTaskResponse
  property_count: 0
  slug: amazon-iot-device-management-stop-thing-registration-task-response
- name: StreamFile
  property_count: 2
  slug: amazon-iot-device-management-stream-file
- name: TagKey
  property_count: 0
  slug: amazon-iot-device-management-tag-key
- name: TagResourceResponse
  property_count: 0
  slug: amazon-iot-device-management-tag-resource-response
- name: Tag
  property_count: 2
  slug: amazon-iot-device-management-tag
- name: TargetViolationIdsForDetectMitigationActions
  property_count: 0
  slug: amazon-iot-device-management-target-violation-ids-for-detect-mitigation-actions
- name: TemplateBody
  property_count: 0
  slug: amazon-iot-device-management-template-body
- name: TemplateName
  property_count: 0
  slug: amazon-iot-device-management-template-name
- name: TermsAggregation
  property_count: 1
  slug: amazon-iot-device-management-terms-aggregation
- name: TestAuthorizationResponse
  property_count: 1
  slug: amazon-iot-device-management-test-authorization-response
- name: TestInvokeAuthorizerResponse
  property_count: 5
  slug: amazon-iot-device-management-test-invoke-authorizer-response
- name: ThingConnectivityIndexingMode
  property_count: 0
  slug: amazon-iot-device-management-thing-connectivity-indexing-mode
- name: ThingGroupDescription
  property_count: 0
  slug: amazon-iot-device-management-thing-group-description
- name: ThingIndexingMode
  property_count: 0
  slug: amazon-iot-device-management-thing-indexing-mode
- name: TransferCertificateResponse
  property_count: 1
  slug: amazon-iot-device-management-transfer-certificate-response
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-iot-device-management-untag-resource-response
- name: UpdateAuthorizerResponse
  property_count: 2
  slug: amazon-iot-device-management-update-authorizer-response
- name: UpdateBillingGroupResponse
  property_count: 1
  slug: amazon-iot-device-management-update-billing-group-response
- name: UpdateCACertificateParams
  property_count: 1
  slug: amazon-iot-device-management-update-cacertificate-params
- name: UpdateCustomMetricResponse
  property_count: 6
  slug: amazon-iot-device-management-update-custom-metric-response
- name: UpdateDeviceCertificateParams
  property_count: 1
  slug: amazon-iot-device-management-update-device-certificate-params
- name: UpdateDimensionResponse
  property_count: 6
  slug: amazon-iot-device-management-update-dimension-response
- name: UpdateDomainConfigurationResponse
  property_count: 2
  slug: amazon-iot-device-management-update-domain-configuration-response
- name: UpdateDynamicThingGroupResponse
  property_count: 1
  slug: amazon-iot-device-management-update-dynamic-thing-group-response
- name: UpdateEventConfigurationsResponse
  property_count: 0
  slug: amazon-iot-device-management-update-event-configurations-response
- name: UpdateRoleAliasResponse
  property_count: 2
  slug: amazon-iot-device-management-update-role-alias-response
- name: UpdateSecurityProfileResponse
  property_count: 10
  slug: amazon-iot-device-management-update-security-profile-response
- name: UpdateStreamResponse
  property_count: 4
  slug: amazon-iot-device-management-update-stream-response
- name: ValidateSecurityProfileBehaviorsResponse
  property_count: 2
  slug: amazon-iot-device-management-validate-security-profile-behaviors-response
- name: VpcDestinationConfiguration
  property_count: 4
  slug: amazon-iot-device-management-vpc-destination-configuration
- name: AbortCriteriaList
  property_count: 0
  slug: iot-device-management-abort-criteria-list
- name: ActionList
  property_count: 0
  slug: iot-device-management-action-list
- name: Action
  property_count: 23
  slug: iot-device-management-action
- name: AddThingToBillingGroupResponse
  property_count: 0
  slug: iot-device-management-add-thing-to-billing-group-response
- name: AddThingToThingGroupResponse
  property_count: 0
  slug: iot-device-management-add-thing-to-thing-group-response
- name: AddThingsToThingGroupParams
  property_count: 2
  slug: iot-device-management-add-things-to-thing-group-params
- name: AggregationTypeName
  property_count: 0
  slug: iot-device-management-aggregation-type-name
- name: AggregationTypeValues
  property_count: 0
  slug: iot-device-management-aggregation-type-values
- name: AlertTarget
  property_count: 2
  slug: iot-device-management-alert-target
- name: AssociateTargetsWithJobResponse
  property_count: 3
  slug: iot-device-management-associate-targets-with-job-response
- name: AttachSecurityProfileResponse
  property_count: 0
  slug: iot-device-management-attach-security-profile-response
- name: AttachThingPrincipalResponse
  property_count: 0
  slug: iot-device-management-attach-thing-principal-response
- name: AttributePayload
  property_count: 2
  slug: iot-device-management-attribute-payload
- name: Attributes
  property_count: 0
  slug: iot-device-management-attributes
- name: AwsJobAbortCriteriaList
  property_count: 0
  slug: iot-device-management-aws-job-abort-criteria-list
- name: AwsJobExponentialRolloutRate
  property_count: 3
  slug: iot-device-management-aws-job-exponential-rollout-rate
- name: Behavior
  property_count: 5
  slug: iot-device-management-behavior
- name: CancelAuditMitigationActionsTaskResponse
  property_count: 0
  slug: iot-device-management-cancel-audit-mitigation-actions-task-response
- name: CancelAuditTaskResponse
  property_count: 0
  slug: iot-device-management-cancel-audit-task-response
- name: CancelDetectMitigationActionsTaskResponse
  property_count: 0
  slug: iot-device-management-cancel-detect-mitigation-actions-task-response
- name: CancelJobResponse
  property_count: 3
  slug: iot-device-management-cancel-job-response
- name: ClearDefaultAuthorizerResponse
  property_count: 0
  slug: iot-device-management-clear-default-authorizer-response
- name: ConfirmTopicRuleDestinationResponse
  property_count: 0
  slug: iot-device-management-confirm-topic-rule-destination-response
- name: CreateAuditSuppressionResponse
  property_count: 0
  slug: iot-device-management-create-audit-suppression-response
- name: CreateAuthorizerResponse
  property_count: 2
  slug: iot-device-management-create-authorizer-response
- name: CreateBillingGroupResponse
  property_count: 3
  slug: iot-device-management-create-billing-group-response
- name: CreateCertificateFromCsrResponse
  property_count: 3
  slug: iot-device-management-create-certificate-from-csr-response
- name: CreateCustomMetricResponse
  property_count: 2
  slug: iot-device-management-create-custom-metric-response
- name: CreateDimensionResponse
  property_count: 2
  slug: iot-device-management-create-dimension-response
- name: CreateDomainConfigurationResponse
  property_count: 2
  slug: iot-device-management-create-domain-configuration-response
- name: CreateDynamicThingGroupResponse
  property_count: 6
  slug: iot-device-management-create-dynamic-thing-group-response
- name: CreateFleetMetricResponse
  property_count: 2
  slug: iot-device-management-create-fleet-metric-response
- name: CreateJobResponse
  property_count: 3
  slug: iot-device-management-create-job-response
- name: CreateJobTemplateResponse
  property_count: 2
  slug: iot-device-management-create-job-template-response
- name: CreateKeysAndCertificateResponse
  property_count: 4
  slug: iot-device-management-create-keys-and-certificate-response
- name: CreateMitigationActionResponse
  property_count: 2
  slug: iot-device-management-create-mitigation-action-response
- name: CreateOTAUpdateResponse
  property_count: 5
  slug: iot-device-management-create-o-t-a-update-response
- name: CreatePolicyResponse
  property_count: 4
  slug: iot-device-management-create-policy-response
- name: CreatePolicyVersionResponse
  property_count: 4
  slug: iot-device-management-create-policy-version-response
- name: CreateProvisioningClaimResponse
  property_count: 4
  slug: iot-device-management-create-provisioning-claim-response
- name: CreateProvisioningTemplateResponse
  property_count: 3
  slug: iot-device-management-create-provisioning-template-response
- name: CreateProvisioningTemplateVersionResponse
  property_count: 4
  slug: iot-device-management-create-provisioning-template-version-response
- name: CreateRoleAliasResponse
  property_count: 2
  slug: iot-device-management-create-role-alias-response
- name: CreateScheduledAuditResponse
  property_count: 1
  slug: iot-device-management-create-scheduled-audit-response
- name: CreateSecurityProfileResponse
  property_count: 2
  slug: iot-device-management-create-security-profile-response
- name: CreateStreamResponse
  property_count: 4
  slug: iot-device-management-create-stream-response
- name: CreateThingGroupResponse
  property_count: 3
  slug: iot-device-management-create-thing-group-response
- name: CreateThingResponse
  property_count: 3
  slug: iot-device-management-create-thing-response
- name: CreateThingTypeResponse
  property_count: 3
  slug: iot-device-management-create-thing-type-response
- name: CreateTopicRuleDestinationResponse
  property_count: 1
  slug: iot-device-management-create-topic-rule-destination-response
- name: DeleteAccountAuditConfigurationResponse
  property_count: 0
  slug: iot-device-management-delete-account-audit-configuration-response
- name: DeleteAuditSuppressionResponse
  property_count: 0
  slug: iot-device-management-delete-audit-suppression-response
- name: DeleteAuthorizerResponse
  property_count: 0
  slug: iot-device-management-delete-authorizer-response
- name: DeleteBillingGroupResponse
  property_count: 0
  slug: iot-device-management-delete-billing-group-response
- name: DeleteCACertificateResponse
  property_count: 0
  slug: iot-device-management-delete-c-a-certificate-response
- name: DeleteCustomMetricResponse
  property_count: 0
  slug: iot-device-management-delete-custom-metric-response
- name: DeleteDimensionResponse
  property_count: 0
  slug: iot-device-management-delete-dimension-response
- name: DeleteDomainConfigurationResponse
  property_count: 0
  slug: iot-device-management-delete-domain-configuration-response
- name: DeleteDynamicThingGroupResponse
  property_count: 0
  slug: iot-device-management-delete-dynamic-thing-group-response
- name: DeleteMitigationActionResponse
  property_count: 0
  slug: iot-device-management-delete-mitigation-action-response
- name: DeleteOTAUpdateResponse
  property_count: 0
  slug: iot-device-management-delete-o-t-a-update-response
- name: DeleteProvisioningTemplateResponse
  property_count: 0
  slug: iot-device-management-delete-provisioning-template-response
- name: DeleteProvisioningTemplateVersionResponse
  property_count: 0
  slug: iot-device-management-delete-provisioning-template-version-response
- name: DeleteRegistrationCodeResponse
  property_count: 0
  slug: iot-device-management-delete-registration-code-response
- name: DeleteRoleAliasResponse
  property_count: 0
  slug: iot-device-management-delete-role-alias-response
- name: DeleteScheduledAuditResponse
  property_count: 0
  slug: iot-device-management-delete-scheduled-audit-response
- name: DeleteSecurityProfileResponse
  property_count: 0
  slug: iot-device-management-delete-security-profile-response
- name: DeleteStreamResponse
  property_count: 0
  slug: iot-device-management-delete-stream-response
- name: DeleteThingGroupResponse
  property_count: 0
  slug: iot-device-management-delete-thing-group-response
- name: DeleteThingResponse
  property_count: 0
  slug: iot-device-management-delete-thing-response
- name: DeleteThingTypeResponse
  property_count: 0
  slug: iot-device-management-delete-thing-type-response
- name: DeleteTopicRuleDestinationResponse
  property_count: 0
  slug: iot-device-management-delete-topic-rule-destination-response
- name: DeprecateThingTypeResponse
  property_count: 0
  slug: iot-device-management-deprecate-thing-type-response
- name: DescribeAccountAuditConfigurationResponse
  property_count: 3
  slug: iot-device-management-describe-account-audit-configuration-response
- name: DescribeAuditFindingResponse
  property_count: 1
  slug: iot-device-management-describe-audit-finding-response
- name: DescribeAuditMitigationActionsTaskResponse
  property_count: 7
  slug: iot-device-management-describe-audit-mitigation-actions-task-response
- name: DescribeAuditSuppressionResponse
  property_count: 5
  slug: iot-device-management-describe-audit-suppression-response
- name: DescribeAuditTaskResponse
  property_count: 6
  slug: iot-device-management-describe-audit-task-response
- name: DescribeAuthorizerResponse
  property_count: 1
  slug: iot-device-management-describe-authorizer-response
- name: DescribeBillingGroupResponse
  property_count: 6
  slug: iot-device-management-describe-billing-group-response
- name: DescribeCACertificateResponse
  property_count: 2
  slug: iot-device-management-describe-c-a-certificate-response
- name: DescribeCertificateResponse
  property_count: 1
  slug: iot-device-management-describe-certificate-response
- name: DescribeCustomMetricResponse
  property_count: 6
  slug: iot-device-management-describe-custom-metric-response
- name: DescribeDefaultAuthorizerResponse
  property_count: 1
  slug: iot-device-management-describe-default-authorizer-response
- name: DescribeDetectMitigationActionsTaskResponse
  property_count: 1
  slug: iot-device-management-describe-detect-mitigation-actions-task-response
- name: DescribeDimensionResponse
  property_count: 6
  slug: iot-device-management-describe-dimension-response
- name: DescribeDomainConfigurationResponse
  property_count: 9
  slug: iot-device-management-describe-domain-configuration-response
- name: DescribeEndpointResponse
  property_count: 1
  slug: iot-device-management-describe-endpoint-response
- name: DescribeEventConfigurationsResponse
  property_count: 3
  slug: iot-device-management-describe-event-configurations-response
- name: DescribeFleetMetricResponse
  property_count: 13
  slug: iot-device-management-describe-fleet-metric-response
- name: DescribeIndexResponse
  property_count: 3
  slug: iot-device-management-describe-index-response
- name: DescribeJobExecutionResponse
  property_count: 1
  slug: iot-device-management-describe-job-execution-response
- name: DescribeJobResponse
  property_count: 2
  slug: iot-device-management-describe-job-response
- name: DescribeJobTemplateResponse
  property_count: 12
  slug: iot-device-management-describe-job-template-response
- name: DescribeManagedJobTemplateResponse
  property_count: 7
  slug: iot-device-management-describe-managed-job-template-response
- name: DescribeMitigationActionResponse
  property_count: 8
  slug: iot-device-management-describe-mitigation-action-response
- name: DescribeProvisioningTemplateResponse
  property_count: 11
  slug: iot-device-management-describe-provisioning-template-response
- name: DescribeProvisioningTemplateVersionResponse
  property_count: 4
  slug: iot-device-management-describe-provisioning-template-version-response
- name: DescribeRoleAliasResponse
  property_count: 1
  slug: iot-device-management-describe-role-alias-response
- name: DescribeScheduledAuditResponse
  property_count: 6
  slug: iot-device-management-describe-scheduled-audit-response
- name: DescribeSecurityProfileResponse
  property_count: 10
  slug: iot-device-management-describe-security-profile-response
- name: DescribeStreamResponse
  property_count: 1
  slug: iot-device-management-describe-stream-response
- name: DescribeThingGroupResponse
  property_count: 10
  slug: iot-device-management-describe-thing-group-response
- name: DescribeThingRegistrationTaskResponse
  property_count: 12
  slug: iot-device-management-describe-thing-registration-task-response
- name: DescribeThingResponse
  property_count: 8
  slug: iot-device-management-describe-thing-response
- name: DescribeThingTypeResponse
  property_count: 5
  slug: iot-device-management-describe-thing-type-response
- name: DetachSecurityProfileResponse
  property_count: 0
  slug: iot-device-management-detach-security-profile-response
- name: DetachThingPrincipalResponse
  property_count: 0
  slug: iot-device-management-detach-thing-principal-response
- name: EnableIoTLoggingParams
  property_count: 2
  slug: iot-device-management-enable-io-t-logging-params
- name: ExponentialRolloutRate
  property_count: 3
  slug: iot-device-management-exponential-rollout-rate
- name: GetBehaviorModelTrainingSummariesResponse
  property_count: 2
  slug: iot-device-management-get-behavior-model-training-summaries-response
- name: GetBucketsAggregationResponse
  property_count: 2
  slug: iot-device-management-get-buckets-aggregation-response
- name: GetCardinalityResponse
  property_count: 1
  slug: iot-device-management-get-cardinality-response
- name: GetEffectivePoliciesResponse
  property_count: 1
  slug: iot-device-management-get-effective-policies-response
- name: GetIndexingConfigurationResponse
  property_count: 2
  slug: iot-device-management-get-indexing-configuration-response
- name: GetJobDocumentResponse
  property_count: 1
  slug: iot-device-management-get-job-document-response
- name: GetLoggingOptionsResponse
  property_count: 2
  slug: iot-device-management-get-logging-options-response
- name: GetOTAUpdateResponse
  property_count: 1
  slug: iot-device-management-get-o-t-a-update-response
- name: GetPercentilesResponse
  property_count: 1
  slug: iot-device-management-get-percentiles-response
- name: GetPolicyResponse
  property_count: 7
  slug: iot-device-management-get-policy-response
- name: GetPolicyVersionResponse
  property_count: 8
  slug: iot-device-management-get-policy-version-response
- name: GetRegistrationCodeResponse
  property_count: 1
  slug: iot-device-management-get-registration-code-response
- name: GetStatisticsResponse
  property_count: 1
  slug: iot-device-management-get-statistics-response
- name: GetTopicRuleDestinationResponse
  property_count: 1
  slug: iot-device-management-get-topic-rule-destination-response
- name: GetTopicRuleResponse
  property_count: 2
  slug: iot-device-management-get-topic-rule-response
- name: GetV2LoggingOptionsResponse
  property_count: 3
  slug: iot-device-management-get-v2-logging-options-response
- name: HttpUrlDestinationConfiguration
  property_count: 1
  slug: iot-device-management-http-url-destination-configuration
- name: IssuerCertificateIdentifier
  property_count: 3
  slug: iot-device-management-issuer-certificate-identifier
- name: JobEndBehavior
  property_count: 0
  slug: iot-device-management-job-end-behavior
- name: ListActiveViolationsResponse
  property_count: 2
  slug: iot-device-management-list-active-violations-response
- name: ListAttachedPoliciesResponse
  property_count: 2
  slug: iot-device-management-list-attached-policies-response
- name: ListAuditFindingsResponse
  property_count: 2
  slug: iot-device-management-list-audit-findings-response
- name: ListAuditMitigationActionsExecutionsResponse
  property_count: 2
  slug: iot-device-management-list-audit-mitigation-actions-executions-response
- name: ListAuditMitigationActionsTasksResponse
  property_count: 2
  slug: iot-device-management-list-audit-mitigation-actions-tasks-response
- name: ListAuditSuppressionsResponse
  property_count: 2
  slug: iot-device-management-list-audit-suppressions-response
- name: ListAuditTasksResponse
  property_count: 2
  slug: iot-device-management-list-audit-tasks-response
- name: ListAuthorizersResponse
  property_count: 2
  slug: iot-device-management-list-authorizers-response
- name: ListBillingGroupsResponse
  property_count: 2
  slug: iot-device-management-list-billing-groups-response
- name: ListCACertificatesResponse
  property_count: 2
  slug: iot-device-management-list-c-a-certificates-response
- name: ListCertificatesByCAResponse
  property_count: 2
  slug: iot-device-management-list-certificates-by-c-a-response
- name: ListCertificatesResponse
  property_count: 2
  slug: iot-device-management-list-certificates-response
- name: ListCustomMetricsResponse
  property_count: 2
  slug: iot-device-management-list-custom-metrics-response
- name: ListDetectMitigationActionsExecutionsResponse
  property_count: 2
  slug: iot-device-management-list-detect-mitigation-actions-executions-response
- name: ListDetectMitigationActionsTasksResponse
  property_count: 2
  slug: iot-device-management-list-detect-mitigation-actions-tasks-response
- name: ListDimensionsResponse
  property_count: 2
  slug: iot-device-management-list-dimensions-response
- name: ListDomainConfigurationsResponse
  property_count: 2
  slug: iot-device-management-list-domain-configurations-response
- name: ListFleetMetricsResponse
  property_count: 2
  slug: iot-device-management-list-fleet-metrics-response
- name: ListIndicesResponse
  property_count: 2
  slug: iot-device-management-list-indices-response
- name: ListJobExecutionsForJobResponse
  property_count: 2
  slug: iot-device-management-list-job-executions-for-job-response
- name: ListJobExecutionsForThingResponse
  property_count: 2
  slug: iot-device-management-list-job-executions-for-thing-response
- name: ListJobTemplatesResponse
  property_count: 2
  slug: iot-device-management-list-job-templates-response
- name: ListJobsResponse
  property_count: 2
  slug: iot-device-management-list-jobs-response
- name: ListManagedJobTemplatesResponse
  property_count: 2
  slug: iot-device-management-list-managed-job-templates-response
- name: ListMetricValuesResponse
  property_count: 2
  slug: iot-device-management-list-metric-values-response
- name: ListMitigationActionsResponse
  property_count: 2
  slug: iot-device-management-list-mitigation-actions-response
- name: ListOTAUpdatesResponse
  property_count: 2
  slug: iot-device-management-list-o-t-a-updates-response
- name: ListOutgoingCertificatesResponse
  property_count: 2
  slug: iot-device-management-list-outgoing-certificates-response
- name: ListPoliciesResponse
  property_count: 2
  slug: iot-device-management-list-policies-response
- name: ListPolicyPrincipalsResponse
  property_count: 2
  slug: iot-device-management-list-policy-principals-response
- name: ListPolicyVersionsResponse
  property_count: 1
  slug: iot-device-management-list-policy-versions-response
- name: ListPrincipalPoliciesResponse
  property_count: 2
  slug: iot-device-management-list-principal-policies-response
- name: ListPrincipalThingsResponse
  property_count: 2
  slug: iot-device-management-list-principal-things-response
- name: ListProvisioningTemplateVersionsResponse
  property_count: 2
  slug: iot-device-management-list-provisioning-template-versions-response
- name: ListProvisioningTemplatesResponse
  property_count: 2
  slug: iot-device-management-list-provisioning-templates-response
- name: ListRelatedResourcesForAuditFindingResponse
  property_count: 2
  slug: iot-device-management-list-related-resources-for-audit-finding-response
- name: ListRoleAliasesResponse
  property_count: 2
  slug: iot-device-management-list-role-aliases-response
- name: ListScheduledAuditsResponse
  property_count: 2
  slug: iot-device-management-list-scheduled-audits-response
- name: ListSecurityProfilesForTargetResponse
  property_count: 2
  slug: iot-device-management-list-security-profiles-for-target-response
- name: ListSecurityProfilesResponse
  property_count: 2
  slug: iot-device-management-list-security-profiles-response
- name: ListStreamsResponse
  property_count: 2
  slug: iot-device-management-list-streams-response
- name: ListTagsForResourceResponse
  property_count: 2
  slug: iot-device-management-list-tags-for-resource-response
- name: ListTargetsForPolicyResponse
  property_count: 2
  slug: iot-device-management-list-targets-for-policy-response
- name: ListTargetsForSecurityProfileResponse
  property_count: 2
  slug: iot-device-management-list-targets-for-security-profile-response
- name: ListThingGroupsForThingResponse
  property_count: 2
  slug: iot-device-management-list-thing-groups-for-thing-response
- name: ListThingGroupsResponse
  property_count: 2
  slug: iot-device-management-list-thing-groups-response
- name: ListThingPrincipalsResponse
  property_count: 2
  slug: iot-device-management-list-thing-principals-response
- name: ListThingRegistrationTaskReportsResponse
  property_count: 3
  slug: iot-device-management-list-thing-registration-task-reports-response
- name: ListThingRegistrationTasksResponse
  property_count: 2
  slug: iot-device-management-list-thing-registration-tasks-response
- name: ListThingTypesResponse
  property_count: 2
  slug: iot-device-management-list-thing-types-response
- name: ListThingsInBillingGroupResponse
  property_count: 2
  slug: iot-device-management-list-things-in-billing-group-response
- name: ListThingsInThingGroupResponse
  property_count: 2
  slug: iot-device-management-list-things-in-thing-group-response
- name: ListThingsResponse
  property_count: 2
  slug: iot-device-management-list-things-response
- name: ListTopicRuleDestinationsResponse
  property_count: 2
  slug: iot-device-management-list-topic-rule-destinations-response
- name: ListTopicRulesResponse
  property_count: 2
  slug: iot-device-management-list-topic-rules-response
- name: MaintenanceWindow
  property_count: 2
  slug: iot-device-management-maintenance-window
- name: MaintenanceWindows
  property_count: 0
  slug: iot-device-management-maintenance-windows
- name: MetricToRetain
  property_count: 2
  slug: iot-device-management-metric-to-retain
- name: OTAUpdateFile
  property_count: 6
  slug: iot-device-management-o-t-a-update-file
- name: PolicyVersionIdentifier
  property_count: 2
  slug: iot-device-management-policy-version-identifier
- name: Protocol
  property_count: 0
  slug: iot-device-management-protocol
- name: PublishFindingToSnsParams
  property_count: 1
  slug: iot-device-management-publish-finding-to-sns-params
- name: ReplaceDefaultPolicyVersionParams
  property_count: 1
  slug: iot-device-management-replace-default-policy-version-params
- name: RetryCriteriaList
  property_count: 0
  slug: iot-device-management-retry-criteria-list
- name: SearchableAttributes
  property_count: 0
  slug: iot-device-management-searchable-attributes
- name: StreamFile
  property_count: 2
  slug: iot-device-management-stream-file
- name: Tag
  property_count: 2
  slug: iot-device-management-tag
- name: TermsAggregation
  property_count: 1
  slug: iot-device-management-terms-aggregation
- name: UpdateCACertificateParams
  property_count: 1
  slug: iot-device-management-update-c-a-certificate-params
- name: UpdateDeviceCertificateParams
  property_count: 1
  slug: iot-device-management-update-device-certificate-params
- name: VpcDestinationConfiguration
  property_count: 4
  slug: iot-device-management-vpc-destination-configuration
json_structures:
- name: Iot Device Management Abort Criteria List Structure
  property_count: 0
  slug: iot-device-management-abort-criteria-list-structure
- name: Iot Device Management Action List Structure
  property_count: 0
  slug: iot-device-management-action-list-structure
- name: Iot Device Management Action Structure
  property_count: 23
  slug: iot-device-management-action-structure
- name: Iot Device Management Add Thing To Billing Group Response Structure
  property_count: 0
  slug: iot-device-management-add-thing-to-billing-group-response-structure
- name: Iot Device Management Add Thing To Thing Group Response Structure
  property_count: 0
  slug: iot-device-management-add-thing-to-thing-group-response-structure
- name: Iot Device Management Add Things To Thing Group Params Structure
  property_count: 2
  slug: iot-device-management-add-things-to-thing-group-params-structure
- name: Iot Device Management Aggregation Type Name Structure
  property_count: 0
  slug: iot-device-management-aggregation-type-name-structure
- name: Iot Device Management Aggregation Type Values Structure
  property_count: 0
  slug: iot-device-management-aggregation-type-values-structure
- name: Iot Device Management Alert Target Structure
  property_count: 2
  slug: iot-device-management-alert-target-structure
- name: Iot Device Management Associate Targets With Job Response Structure
  property_count: 3
  slug: iot-device-management-associate-targets-with-job-response-structure
- name: Iot Device Management Attach Security Profile Response Structure
  property_count: 0
  slug: iot-device-management-attach-security-profile-response-structure
- name: Iot Device Management Attach Thing Principal Response Structure
  property_count: 0
  slug: iot-device-management-attach-thing-principal-response-structure
- name: Iot Device Management Attribute Payload Structure
  property_count: 2
  slug: iot-device-management-attribute-payload-structure
- name: Iot Device Management Attributes Structure
  property_count: 0
  slug: iot-device-management-attributes-structure
- name: Iot Device Management Aws Job Abort Criteria List Structure
  property_count: 0
  slug: iot-device-management-aws-job-abort-criteria-list-structure
- name: Iot Device Management Aws Job Exponential Rollout Rate Structure
  property_count: 3
  slug: iot-device-management-aws-job-exponential-rollout-rate-structure
- name: Iot Device Management Behavior Structure
  property_count: 5
  slug: iot-device-management-behavior-structure
- name: Iot Device Management Cancel Audit Mitigation Actions Task Response Structure
  property_count: 0
  slug: iot-device-management-cancel-audit-mitigation-actions-task-response-structure
- name: Iot Device Management Cancel Audit Task Response Structure
  property_count: 0
  slug: iot-device-management-cancel-audit-task-response-structure
- name: Iot Device Management Cancel Detect Mitigation Actions Task Response Structure
  property_count: 0
  slug: iot-device-management-cancel-detect-mitigation-actions-task-response-structure
- name: Iot Device Management Cancel Job Response Structure
  property_count: 3
  slug: iot-device-management-cancel-job-response-structure
- name: Iot Device Management Clear Default Authorizer Response Structure
  property_count: 0
  slug: iot-device-management-clear-default-authorizer-response-structure
- name: Iot Device Management Confirm Topic Rule Destination Response Structure
  property_count: 0
  slug: iot-device-management-confirm-topic-rule-destination-response-structure
- name: Iot Device Management Create Audit Suppression Response Structure
  property_count: 0
  slug: iot-device-management-create-audit-suppression-response-structure
- name: Iot Device Management Create Authorizer Response Structure
  property_count: 2
  slug: iot-device-management-create-authorizer-response-structure
- name: Iot Device Management Create Billing Group Response Structure
  property_count: 3
  slug: iot-device-management-create-billing-group-response-structure
- name: Iot Device Management Create Certificate From Csr Response Structure
  property_count: 3
  slug: iot-device-management-create-certificate-from-csr-response-structure
- name: Iot Device Management Create Custom Metric Response Structure
  property_count: 2
  slug: iot-device-management-create-custom-metric-response-structure
- name: Iot Device Management Create Dimension Response Structure
  property_count: 2
  slug: iot-device-management-create-dimension-response-structure
- name: Iot Device Management Create Domain Configuration Response Structure
  property_count: 2
  slug: iot-device-management-create-domain-configuration-response-structure
- name: Iot Device Management Create Dynamic Thing Group Response Structure
  property_count: 6
  slug: iot-device-management-create-dynamic-thing-group-response-structure
- name: Iot Device Management Create Fleet Metric Response Structure
  property_count: 2
  slug: iot-device-management-create-fleet-metric-response-structure
- name: Iot Device Management Create Job Response Structure
  property_count: 3
  slug: iot-device-management-create-job-response-structure
- name: Iot Device Management Create Job Template Response Structure
  property_count: 2
  slug: iot-device-management-create-job-template-response-structure
- name: Iot Device Management Create Keys And Certificate Response Structure
  property_count: 4
  slug: iot-device-management-create-keys-and-certificate-response-structure
- name: Iot Device Management Create Mitigation Action Response Structure
  property_count: 2
  slug: iot-device-management-create-mitigation-action-response-structure
- name: Iot Device Management Create O T A Update Response Structure
  property_count: 5
  slug: iot-device-management-create-o-t-a-update-response-structure
- name: Iot Device Management Create Policy Response Structure
  property_count: 4
  slug: iot-device-management-create-policy-response-structure
- name: Iot Device Management Create Policy Version Response Structure
  property_count: 4
  slug: iot-device-management-create-policy-version-response-structure
- name: Iot Device Management Create Provisioning Claim Response Structure
  property_count: 4
  slug: iot-device-management-create-provisioning-claim-response-structure
- name: Iot Device Management Create Provisioning Template Response Structure
  property_count: 3
  slug: iot-device-management-create-provisioning-template-response-structure
- name: Iot Device Management Create Provisioning Template Version Response Structure
  property_count: 4
  slug: iot-device-management-create-provisioning-template-version-response-structure
- name: Iot Device Management Create Role Alias Response Structure
  property_count: 2
  slug: iot-device-management-create-role-alias-response-structure
- name: Iot Device Management Create Scheduled Audit Response Structure
  property_count: 1
  slug: iot-device-management-create-scheduled-audit-response-structure
- name: Iot Device Management Create Security Profile Response Structure
  property_count: 2
  slug: iot-device-management-create-security-profile-response-structure
- name: Iot Device Management Create Stream Response Structure
  property_count: 4
  slug: iot-device-management-create-stream-response-structure
- name: Iot Device Management Create Thing Group Response Structure
  property_count: 3
  slug: iot-device-management-create-thing-group-response-structure
- name: Iot Device Management Create Thing Response Structure
  property_count: 3
  slug: iot-device-management-create-thing-response-structure
- name: Iot Device Management Create Thing Type Response Structure
  property_count: 3
  slug: iot-device-management-create-thing-type-response-structure
- name: Iot Device Management Create Topic Rule Destination Response Structure
  property_count: 1
  slug: iot-device-management-create-topic-rule-destination-response-structure
- name: Iot Device Management Delete Account Audit Configuration Response Structure
  property_count: 0
  slug: iot-device-management-delete-account-audit-configuration-response-structure
- name: Iot Device Management Delete Audit Suppression Response Structure
  property_count: 0
  slug: iot-device-management-delete-audit-suppression-response-structure
- name: Iot Device Management Delete Authorizer Response Structure
  property_count: 0
  slug: iot-device-management-delete-authorizer-response-structure
- name: Iot Device Management Delete Billing Group Response Structure
  property_count: 0
  slug: iot-device-management-delete-billing-group-response-structure
- name: Iot Device Management Delete C A Certificate Response Structure
  property_count: 0
  slug: iot-device-management-delete-c-a-certificate-response-structure
- name: Iot Device Management Delete Custom Metric Response Structure
  property_count: 0
  slug: iot-device-management-delete-custom-metric-response-structure
- name: Iot Device Management Delete Dimension Response Structure
  property_count: 0
  slug: iot-device-management-delete-dimension-response-structure
- name: Iot Device Management Delete Domain Configuration Response Structure
  property_count: 0
  slug: iot-device-management-delete-domain-configuration-response-structure
- name: Iot Device Management Delete Dynamic Thing Group Response Structure
  property_count: 0
  slug: iot-device-management-delete-dynamic-thing-group-response-structure
- name: Iot Device Management Delete Mitigation Action Response Structure
  property_count: 0
  slug: iot-device-management-delete-mitigation-action-response-structure
- name: Iot Device Management Delete O T A Update Response Structure
  property_count: 0
  slug: iot-device-management-delete-o-t-a-update-response-structure
- name: Iot Device Management Delete Provisioning Template Response Structure
  property_count: 0
  slug: iot-device-management-delete-provisioning-template-response-structure
- name: Iot Device Management Delete Provisioning Template Version Response Structure
  property_count: 0
  slug: iot-device-management-delete-provisioning-template-version-response-structure
- name: Iot Device Management Delete Registration Code Response Structure
  property_count: 0
  slug: iot-device-management-delete-registration-code-response-structure
- name: Iot Device Management Delete Role Alias Response Structure
  property_count: 0
  slug: iot-device-management-delete-role-alias-response-structure
- name: Iot Device Management Delete Scheduled Audit Response Structure
  property_count: 0
  slug: iot-device-management-delete-scheduled-audit-response-structure
- name: Iot Device Management Delete Security Profile Response Structure
  property_count: 0
  slug: iot-device-management-delete-security-profile-response-structure
- name: Iot Device Management Delete Stream Response Structure
  property_count: 0
  slug: iot-device-management-delete-stream-response-structure
- name: Iot Device Management Delete Thing Group Response Structure
  property_count: 0
  slug: iot-device-management-delete-thing-group-response-structure
- name: Iot Device Management Delete Thing Response Structure
  property_count: 0
  slug: iot-device-management-delete-thing-response-structure
- name: Iot Device Management Delete Thing Type Response Structure
  property_count: 0
  slug: iot-device-management-delete-thing-type-response-structure
- name: Iot Device Management Delete Topic Rule Destination Response Structure
  property_count: 0
  slug: iot-device-management-delete-topic-rule-destination-response-structure
- name: Iot Device Management Deprecate Thing Type Response Structure
  property_count: 0
  slug: iot-device-management-deprecate-thing-type-response-structure
- name: Iot Device Management Describe Account Audit Configuration Response Structure
  property_count: 3
  slug: iot-device-management-describe-account-audit-configuration-response-structure
- name: Iot Device Management Describe Audit Finding Response Structure
  property_count: 1
  slug: iot-device-management-describe-audit-finding-response-structure
- name: Iot Device Management Describe Audit Mitigation Actions Task Response Structure
  property_count: 7
  slug: iot-device-management-describe-audit-mitigation-actions-task-response-structure
- name: Iot Device Management Describe Audit Suppression Response Structure
  property_count: 5
  slug: iot-device-management-describe-audit-suppression-response-structure
- name: Iot Device Management Describe Audit Task Response Structure
  property_count: 6
  slug: iot-device-management-describe-audit-task-response-structure
- name: Iot Device Management Describe Authorizer Response Structure
  property_count: 1
  slug: iot-device-management-describe-authorizer-response-structure
- name: Iot Device Management Describe Billing Group Response Structure
  property_count: 6
  slug: iot-device-management-describe-billing-group-response-structure
- name: Iot Device Management Describe C A Certificate Response Structure
  property_count: 2
  slug: iot-device-management-describe-c-a-certificate-response-structure
- name: Iot Device Management Describe Certificate Response Structure
  property_count: 1
  slug: iot-device-management-describe-certificate-response-structure
- name: Iot Device Management Describe Custom Metric Response Structure
  property_count: 6
  slug: iot-device-management-describe-custom-metric-response-structure
- name: Iot Device Management Describe Default Authorizer Response Structure
  property_count: 1
  slug: iot-device-management-describe-default-authorizer-response-structure
- name: Iot Device Management Describe Detect Mitigation Actions Task Response Structure
  property_count: 1
  slug: iot-device-management-describe-detect-mitigation-actions-task-response-structure
- name: Iot Device Management Describe Dimension Response Structure
  property_count: 6
  slug: iot-device-management-describe-dimension-response-structure
- name: Iot Device Management Describe Domain Configuration Response Structure
  property_count: 9
  slug: iot-device-management-describe-domain-configuration-response-structure
- name: Iot Device Management Describe Endpoint Response Structure
  property_count: 1
  slug: iot-device-management-describe-endpoint-response-structure
- name: Iot Device Management Describe Event Configurations Response Structure
  property_count: 3
  slug: iot-device-management-describe-event-configurations-response-structure
- name: Iot Device Management Describe Fleet Metric Response Structure
  property_count: 13
  slug: iot-device-management-describe-fleet-metric-response-structure
- name: Iot Device Management Describe Index Response Structure
  property_count: 3
  slug: iot-device-management-describe-index-response-structure
- name: Iot Device Management Describe Job Execution Response Structure
  property_count: 1
  slug: iot-device-management-describe-job-execution-response-structure
- name: Iot Device Management Describe Job Response Structure
  property_count: 2
  slug: iot-device-management-describe-job-response-structure
- name: Iot Device Management Describe Job Template Response Structure
  property_count: 12
  slug: iot-device-management-describe-job-template-response-structure
- name: Iot Device Management Describe Managed Job Template Response Structure
  property_count: 7
  slug: iot-device-management-describe-managed-job-template-response-structure
- name: Iot Device Management Describe Mitigation Action Response Structure
  property_count: 8
  slug: iot-device-management-describe-mitigation-action-response-structure
- name: Iot Device Management Describe Provisioning Template Response Structure
  property_count: 11
  slug: iot-device-management-describe-provisioning-template-response-structure
- name: Iot Device Management Describe Provisioning Template Version Response Structure
  property_count: 4
  slug: iot-device-management-describe-provisioning-template-version-response-structure
- name: Iot Device Management Describe Role Alias Response Structure
  property_count: 1
  slug: iot-device-management-describe-role-alias-response-structure
- name: Iot Device Management Describe Scheduled Audit Response Structure
  property_count: 6
  slug: iot-device-management-describe-scheduled-audit-response-structure
- name: Iot Device Management Describe Security Profile Response Structure
  property_count: 10
  slug: iot-device-management-describe-security-profile-response-structure
- name: Iot Device Management Describe Stream Response Structure
  property_count: 1
  slug: iot-device-management-describe-stream-response-structure
- name: Iot Device Management Describe Thing Group Response Structure
  property_count: 10
  slug: iot-device-management-describe-thing-group-response-structure
- name: Iot Device Management Describe Thing Registration Task Response Structure
  property_count: 12
  slug: iot-device-management-describe-thing-registration-task-response-structure
- name: Iot Device Management Describe Thing Response Structure
  property_count: 8
  slug: iot-device-management-describe-thing-response-structure
- name: Iot Device Management Describe Thing Type Response Structure
  property_count: 5
  slug: iot-device-management-describe-thing-type-response-structure
- name: Iot Device Management Detach Security Profile Response Structure
  property_count: 0
  slug: iot-device-management-detach-security-profile-response-structure
- name: Iot Device Management Detach Thing Principal Response Structure
  property_count: 0
  slug: iot-device-management-detach-thing-principal-response-structure
- name: Iot Device Management Enable Io T Logging Params Structure
  property_count: 2
  slug: iot-device-management-enable-io-t-logging-params-structure
- name: Iot Device Management Exponential Rollout Rate Structure
  property_count: 3
  slug: iot-device-management-exponential-rollout-rate-structure
- name: Iot Device Management Get Behavior Model Training Summaries Response Structure
  property_count: 2
  slug: iot-device-management-get-behavior-model-training-summaries-response-structure
- name: Iot Device Management Get Buckets Aggregation Response Structure
  property_count: 2
  slug: iot-device-management-get-buckets-aggregation-response-structure
- name: Iot Device Management Get Cardinality Response Structure
  property_count: 1
  slug: iot-device-management-get-cardinality-response-structure
- name: Iot Device Management Get Effective Policies Response Structure
  property_count: 1
  slug: iot-device-management-get-effective-policies-response-structure
- name: Iot Device Management Get Indexing Configuration Response Structure
  property_count: 2
  slug: iot-device-management-get-indexing-configuration-response-structure
- name: Iot Device Management Get Job Document Response Structure
  property_count: 1
  slug: iot-device-management-get-job-document-response-structure
- name: Iot Device Management Get Logging Options Response Structure
  property_count: 2
  slug: iot-device-management-get-logging-options-response-structure
- name: Iot Device Management Get O T A Update Response Structure
  property_count: 1
  slug: iot-device-management-get-o-t-a-update-response-structure
- name: Iot Device Management Get Percentiles Response Structure
  property_count: 1
  slug: iot-device-management-get-percentiles-response-structure
- name: Iot Device Management Get Policy Response Structure
  property_count: 7
  slug: iot-device-management-get-policy-response-structure
- name: Iot Device Management Get Policy Version Response Structure
  property_count: 8
  slug: iot-device-management-get-policy-version-response-structure
- name: Iot Device Management Get Registration Code Response Structure
  property_count: 1
  slug: iot-device-management-get-registration-code-response-structure
- name: Iot Device Management Get Statistics Response Structure
  property_count: 1
  slug: iot-device-management-get-statistics-response-structure
- name: Iot Device Management Get Topic Rule Destination Response Structure
  property_count: 1
  slug: iot-device-management-get-topic-rule-destination-response-structure
- name: Iot Device Management Get Topic Rule Response Structure
  property_count: 2
  slug: iot-device-management-get-topic-rule-response-structure
- name: Iot Device Management Get V2 Logging Options Response Structure
  property_count: 3
  slug: iot-device-management-get-v2-logging-options-response-structure
- name: Iot Device Management Http Url Destination Configuration Structure
  property_count: 1
  slug: iot-device-management-http-url-destination-configuration-structure
- name: Iot Device Management Issuer Certificate Identifier Structure
  property_count: 3
  slug: iot-device-management-issuer-certificate-identifier-structure
- name: Iot Device Management Job End Behavior Structure
  property_count: 0
  slug: iot-device-management-job-end-behavior-structure
- name: Iot Device Management List Active Violations Response Structure
  property_count: 2
  slug: iot-device-management-list-active-violations-response-structure
- name: Iot Device Management List Attached Policies Response Structure
  property_count: 2
  slug: iot-device-management-list-attached-policies-response-structure
- name: Iot Device Management List Audit Findings Response Structure
  property_count: 2
  slug: iot-device-management-list-audit-findings-response-structure
- name: Iot Device Management List Audit Mitigation Actions Executions Response Structure
  property_count: 2
  slug: iot-device-management-list-audit-mitigation-actions-executions-response-structure
- name: Iot Device Management List Audit Mitigation Actions Tasks Response Structure
  property_count: 2
  slug: iot-device-management-list-audit-mitigation-actions-tasks-response-structure
- name: Iot Device Management List Audit Suppressions Response Structure
  property_count: 2
  slug: iot-device-management-list-audit-suppressions-response-structure
- name: Iot Device Management List Audit Tasks Response Structure
  property_count: 2
  slug: iot-device-management-list-audit-tasks-response-structure
- name: Iot Device Management List Authorizers Response Structure
  property_count: 2
  slug: iot-device-management-list-authorizers-response-structure
- name: Iot Device Management List Billing Groups Response Structure
  property_count: 2
  slug: iot-device-management-list-billing-groups-response-structure
- name: Iot Device Management List C A Certificates Response Structure
  property_count: 2
  slug: iot-device-management-list-c-a-certificates-response-structure
- name: Iot Device Management List Certificates By C A Response Structure
  property_count: 2
  slug: iot-device-management-list-certificates-by-c-a-response-structure
- name: Iot Device Management List Certificates Response Structure
  property_count: 2
  slug: iot-device-management-list-certificates-response-structure
- name: Iot Device Management List Custom Metrics Response Structure
  property_count: 2
  slug: iot-device-management-list-custom-metrics-response-structure
- name: Iot Device Management List Detect Mitigation Actions Executions Response Structure
  property_count: 2
  slug: iot-device-management-list-detect-mitigation-actions-executions-response-structure
- name: Iot Device Management List Detect Mitigation Actions Tasks Response Structure
  property_count: 2
  slug: iot-device-management-list-detect-mitigation-actions-tasks-response-structure
- name: Iot Device Management List Dimensions Response Structure
  property_count: 2
  slug: iot-device-management-list-dimensions-response-structure
- name: Iot Device Management List Domain Configurations Response Structure
  property_count: 2
  slug: iot-device-management-list-domain-configurations-response-structure
- name: Iot Device Management List Fleet Metrics Response Structure
  property_count: 2
  slug: iot-device-management-list-fleet-metrics-response-structure
- name: Iot Device Management List Indices Response Structure
  property_count: 2
  slug: iot-device-management-list-indices-response-structure
- name: Iot Device Management List Job Executions For Job Response Structure
  property_count: 2
  slug: iot-device-management-list-job-executions-for-job-response-structure
- name: Iot Device Management List Job Executions For Thing Response Structure
  property_count: 2
  slug: iot-device-management-list-job-executions-for-thing-response-structure
- name: Iot Device Management List Job Templates Response Structure
  property_count: 2
  slug: iot-device-management-list-job-templates-response-structure
- name: Iot Device Management List Jobs Response Structure
  property_count: 2
  slug: iot-device-management-list-jobs-response-structure
- name: Iot Device Management List Managed Job Templates Response Structure
  property_count: 2
  slug: iot-device-management-list-managed-job-templates-response-structure
- name: Iot Device Management List Metric Values Response Structure
  property_count: 2
  slug: iot-device-management-list-metric-values-response-structure
- name: Iot Device Management List Mitigation Actions Response Structure
  property_count: 2
  slug: iot-device-management-list-mitigation-actions-response-structure
- name: Iot Device Management List O T A Updates Response Structure
  property_count: 2
  slug: iot-device-management-list-o-t-a-updates-response-structure
- name: Iot Device Management List Outgoing Certificates Response Structure
  property_count: 2
  slug: iot-device-management-list-outgoing-certificates-response-structure
- name: Iot Device Management List Policies Response Structure
  property_count: 2
  slug: iot-device-management-list-policies-response-structure
- name: Iot Device Management List Policy Principals Response Structure
  property_count: 2
  slug: iot-device-management-list-policy-principals-response-structure
- name: Iot Device Management List Policy Versions Response Structure
  property_count: 1
  slug: iot-device-management-list-policy-versions-response-structure
- name: Iot Device Management List Principal Policies Response Structure
  property_count: 2
  slug: iot-device-management-list-principal-policies-response-structure
- name: Iot Device Management List Principal Things Response Structure
  property_count: 2
  slug: iot-device-management-list-principal-things-response-structure
- name: Iot Device Management List Provisioning Template Versions Response Structure
  property_count: 2
  slug: iot-device-management-list-provisioning-template-versions-response-structure
- name: Iot Device Management List Provisioning Templates Response Structure
  property_count: 2
  slug: iot-device-management-list-provisioning-templates-response-structure
- name: Iot Device Management List Related Resources For Audit Finding Response Structure
  property_count: 2
  slug: iot-device-management-list-related-resources-for-audit-finding-response-structure
- name: Iot Device Management List Role Aliases Response Structure
  property_count: 2
  slug: iot-device-management-list-role-aliases-response-structure
- name: Iot Device Management List Scheduled Audits Response Structure
  property_count: 2
  slug: iot-device-management-list-scheduled-audits-response-structure
- name: Iot Device Management List Security Profiles For Target Response Structure
  property_count: 2
  slug: iot-device-management-list-security-profiles-for-target-response-structure
- name: Iot Device Management List Security Profiles Response Structure
  property_count: 2
  slug: iot-device-management-list-security-profiles-response-structure
- name: Iot Device Management List Streams Response Structure
  property_count: 2
  slug: iot-device-management-list-streams-response-structure
- name: Iot Device Management List Tags For Resource Response Structure
  property_count: 2
  slug: iot-device-management-list-tags-for-resource-response-structure
- name: Iot Device Management List Targets For Policy Response Structure
  property_count: 2
  slug: iot-device-management-list-targets-for-policy-response-structure
- name: Iot Device Management List Targets For Security Profile Response Structure
  property_count: 2
  slug: iot-device-management-list-targets-for-security-profile-response-structure
- name: Iot Device Management List Thing Groups For Thing Response Structure
  property_count: 2
  slug: iot-device-management-list-thing-groups-for-thing-response-structure
- name: Iot Device Management List Thing Groups Response Structure
  property_count: 2
  slug: iot-device-management-list-thing-groups-response-structure
- name: Iot Device Management List Thing Principals Response Structure
  property_count: 2
  slug: iot-device-management-list-thing-principals-response-structure
- name: Iot Device Management List Thing Registration Task Reports Response Structure
  property_count: 3
  slug: iot-device-management-list-thing-registration-task-reports-response-structure
- name: Iot Device Management List Thing Registration Tasks Response Structure
  property_count: 2
  slug: iot-device-management-list-thing-registration-tasks-response-structure
- name: Iot Device Management List Thing Types Response Structure
  property_count: 2
  slug: iot-device-management-list-thing-types-response-structure
- name: Iot Device Management List Things In Billing Group Response Structure
  property_count: 2
  slug: iot-device-management-list-things-in-billing-group-response-structure
- name: Iot Device Management List Things In Thing Group Response Structure
  property_count: 2
  slug: iot-device-management-list-things-in-thing-group-response-structure
- name: Iot Device Management List Things Response Structure
  property_count: 2
  slug: iot-device-management-list-things-response-structure
- name: Iot Device Management List Topic Rule Destinations Response Structure
  property_count: 2
  slug: iot-device-management-list-topic-rule-destinations-response-structure
- name: Iot Device Management List Topic Rules Response Structure
  property_count: 2
  slug: iot-device-management-list-topic-rules-response-structure
- name: Iot Device Management Maintenance Window Structure
  property_count: 2
  slug: iot-device-management-maintenance-window-structure
- name: Iot Device Management Maintenance Windows Structure
  property_count: 0
  slug: iot-device-management-maintenance-windows-structure
- name: Iot Device Management Metric To Retain Structure
  property_count: 2
  slug: iot-device-management-metric-to-retain-structure
- name: Iot Device Management O T A Update File Structure
  property_count: 6
  slug: iot-device-management-o-t-a-update-file-structure
- name: Iot Device Management Policy Version Identifier Structure
  property_count: 2
  slug: iot-device-management-policy-version-identifier-structure
- name: Iot Device Management Protocol Structure
  property_count: 0
  slug: iot-device-management-protocol-structure
- name: Iot Device Management Publish Finding To Sns Params Structure
  property_count: 1
  slug: iot-device-management-publish-finding-to-sns-params-structure
- name: Iot Device Management Replace Default Policy Version Params Structure
  property_count: 1
  slug: iot-device-management-replace-default-policy-version-params-structure
- name: Iot Device Management Retry Criteria List Structure
  property_count: 0
  slug: iot-device-management-retry-criteria-list-structure
- name: Iot Device Management Searchable Attributes Structure
  property_count: 0
  slug: iot-device-management-searchable-attributes-structure
- name: Iot Device Management Stream File Structure
  property_count: 2
  slug: iot-device-management-stream-file-structure
- name: Iot Device Management Tag Structure
  property_count: 2
  slug: iot-device-management-tag-structure
- name: Iot Device Management Terms Aggregation Structure
  property_count: 1
  slug: iot-device-management-terms-aggregation-structure
- name: Iot Device Management Update C A Certificate Params Structure
  property_count: 1
  slug: iot-device-management-update-c-a-certificate-params-structure
- name: Iot Device Management Update Device Certificate Params Structure
  property_count: 1
  slug: iot-device-management-update-device-certificate-params-structure
- name: Iot Device Management Vpc Destination Configuration Structure
  property_count: 4
  slug: iot-device-management-vpc-destination-configuration-structure
jsonld:
- class_count: 102
  name: Amazon Iot Device Management Context
  property_count: 266
  slug: amazon-iot-device-management-context
layout: provider
modified: '2026-05-19'
name: Amazon IoT Device Management
nav: Providers
network: true
overview: 'Amazon IoT Device Management publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 66 APIs, including Accept Certificate Transfer API, Active Violations API, Attached Policies API, and 63 more. Tagged areas include Amazon Web Services, Device Management, Fleet Management, IoT, and OTA Updates.


  The Amazon IoT Device Management catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon IoT Device Management''s developer surface includes CLI, getting-started guide, pricing, authentication, developer portal, documentation, support, and 47 more developer resources.'
plans:
- name: Amazon IoT Device Management Plans Pricing
  plan_count: 12
  slug: amazon-iot-device-management-plans-pricing
- name: Amazon IoT Device Management Price Estimates
  plan_count: 0
  slug: amazon-iot-device-management-price-estimates
random_paper: 30
rate_limits:
- limit_count: 5
  name: Amazon IoT Device Management Rate Limits
  slug: amazon-iot-device-management-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon IoT Device Management — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-iot-device-management-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Amazon IoT Device Management API Rules
  rule_count: 69
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 12
  slug: amazon-iot-device-management-rules
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Amazon IoT Device Management API Rules
  rule_count: 20
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 10
  slug: amazon-iot-device-management-spectral-rules
score:
  band: exemplar
  composite: 72.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.23
  coverage:
    artifact_dirs: 45
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 73.7
    developer_ergonomics: 73.3
    discoverability: 85.7
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 72.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 66
    mcp: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-iot-device-management/amazon-iot-device-management-2026-06-20T171712.png
security:
- kind: authentication
  name: Amazon IoT Device Management Authentication
  slug: amazon-iot-device-management-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon IoT Device Management Domain Security
  slug: amazon-iot-device-management-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon IoT Device Management Vulnerability Disclosure
  slug: amazon-iot-device-management-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon IoT Device Management Trust Center
  slug: amazon-iot-device-management-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-iot-device-management
tags:
- Amazon Web Services
- Device Management
- Fleet Management
- IoT
- OTA Updates
use_cases:
- description: Deploy firmware updates to thousands of devices simultaneously with rollback.
  name: OTA Firmware Updates
- description: Automate device provisioning and certificate management at manufacturing.
  name: Device Onboarding
- description: Monitor device connectivity, metadata, and shadow state across the entire fleet.
  name: Fleet Monitoring
website: https://aws.amazon.com/iot-device-management/
---
