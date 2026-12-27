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
  - rate-limits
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
    idempotency: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 130
  human_in_the_loop: 2
  name: Amazon IoT Device Defender Agentic Access
  operation_count: 238
  slug: amazon-iot-device-defender-agentic-access
  summary_line: 238 operations · 130 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Accept Certificate Transfer API from Amazon IoT Device Defender — 1 operation(s) for accept certificate transfer.
  name: Amazon IoT Device Defender Accept Certificate Transfer API
  phrasing_intents:
  - id: AcceptCertificateTransfer
    intent: Accept a pending certificate transfer
    question: How do I accept a certificate transfer I was offered?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-accept-certificate-transfer-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Active Violations API from Amazon IoT Device Defender — 1 operation(s) for active violations.
  name: Amazon IoT Device Defender Active Violations API
  phrasing_intents:
  - id: ListActiveViolations
    intent: List active security profile violations
    question: Which devices are currently violating a security profile?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-active-violations-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Attached Policies API from Amazon IoT Device Defender — 1 operation(s) for attached policies.
  name: Amazon IoT Device Defender Attached Policies API
  phrasing_intents:
  - id: ListAttachedPolicies
    intent: List policies attached to a thing group
    question: Which IAM policies are attached to a thing group?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-attached-policies-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Audit API from Amazon IoT Device Defender — 19 operation(s) for audit.
  name: Amazon IoT Device Defender Audit API
  phrasing_intents:
  - id: CancelAuditMitigationActionsTask
    intent: Cancel an in-progress audit mitigation task
    question: How do I stop a mitigation task that is still running?
  - id: CancelAuditTask
    intent: Cancel an in-progress audit
    question: Can I stop an audit that is currently running?
  - id: CreateAuditSuppression
    intent: Suppress an audit finding
    question: How do I suppress a finding so it stops showing up in audits?
  - id: CreateScheduledAudit
    intent: Schedule an audit
    question: How do I schedule a recurring audit of my devices?
  - id: DeleteScheduledAudit
    intent: Delete a scheduled audit
    question: How do I stop a scheduled audit from running?
  - id: DescribeScheduledAudit
    intent: Get a scheduled audit
    question: When does a particular scheduled audit run and which checks does it cover?
  - id: UpdateScheduledAudit
    intent: Change a scheduled audit
    question: Can I change the frequency or checks of an existing scheduled audit?
  - id: DeleteAccountAuditConfiguration
    intent: Reset account audit settings to defaults
    question: How do I reset all audit checks to their default disabled state?
  phrasing_ops: 25
  slug: amazon-iot-device-defender-audit-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Authorizer API from Amazon IoT Device Defender — 2 operation(s) for authorizer.
  name: Amazon IoT Device Defender Authorizer API
  phrasing_intents:
  - id: CreateAuthorizer
    intent: Create a custom authorizer
    question: How do I let devices authenticate with a Lambda function?
  - id: DeleteAuthorizer
    intent: Delete a custom authorizer
    question: How do I remove a custom authorizer I no longer use?
  - id: DescribeAuthorizer
    intent: Describe a custom authorizer
    question: What does a custom authorizer check before letting a device connect?
  - id: UpdateAuthorizer
    intent: Update a custom authorizer
    question: How do I change the Lambda function an authorizer calls?
  - id: TestInvokeAuthorizer
    intent: Test a custom authorizer
    question: Can I test my custom authorizer's behavior before devices use it?
  phrasing_ops: 5
  slug: amazon-iot-device-defender-authorizer-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Authorizers API from Amazon IoT Device Defender — 1 operation(s) for authorizers.
  name: Amazon IoT Device Defender Authorizers API
  phrasing_intents:
  - id: ListAuthorizers
    intent: List custom authorizers
    question: Which custom authorizers are registered in my account?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-authorizers-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Behavior Model Training API from Amazon IoT Device Defender — 1 operation(s) for behavior model training.
  name: Amazon IoT Device Defender Behavior Model Training API
  phrasing_intents:
  - id: GetBehaviorModelTrainingSummaries
    intent: Get a security profile's ML training status
    question: Has my security profile's ML Detect training finished?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-behavior-model-training-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Billing Groups API from Amazon IoT Device Defender — 5 operation(s) for billing groups.
  name: Amazon IoT Device Defender Billing Groups API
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
    intent: Update an IoT billing group
    question: Can I change the properties of an existing billing group?
  - id: ListBillingGroups
    intent: List billing groups
    question: Which billing groups have I created?
  - id: ListThingsInBillingGroup
    intent: List the things in a billing group
    question: Which devices are in a given billing group?
  - id: RemoveThingFromBillingGroup
    intent: Remove a thing from a billing group
    question: How do I take a device out of a billing group?
  phrasing_ops: 8
  slug: amazon-iot-device-defender-billing-groups-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Cacertificate API from Amazon IoT Device Defender — 2 operation(s) for cacertificate.
  name: Amazon IoT Device Defender Cacertificate API
  phrasing_intents:
  - id: DeleteCACertificate
    intent: Delete a CA certificate
    question: How do I remove a CA certificate from IoT Core?
  - id: DescribeCACertificate
    intent: Describe a CA certificate
    question: What status is a registered CA certificate in?
  - id: UpdateCACertificate
    intent: Update a CA certificate
    question: How do I set a registered CA certificate to active?
  - id: RegisterCACertificate
    intent: Register a CA certificate
    question: How do I register a certificate authority certificate with IoT Core?
  phrasing_ops: 4
  slug: amazon-iot-device-defender-cacertificate-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Cacertificates API from Amazon IoT Device Defender — 1 operation(s) for cacertificates.
  name: Amazon IoT Device Defender Cacertificates API
  phrasing_intents:
  - id: ListCACertificates
    intent: List registered CA certificates
    question: Which certificate authority certificates are registered on my account?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-cacertificates-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Cancel Certificate Transfer API from Amazon IoT Device Defender — 1 operation(s) for cancel certificate transfer.
  name: Amazon IoT Device Defender Cancel Certificate Transfer API
  phrasing_intents:
  - id: CancelCertificateTransfer
    intent: Cancel a pending certificate transfer
    question: Can I stop a certificate transfer that hasn't finished yet?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-cancel-certificate-transfer-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Certificate API from Amazon IoT Device Defender — 2 operation(s) for certificate.
  name: Amazon IoT Device Defender Certificate API
  phrasing_intents:
  - id: RegisterCertificate
    intent: Register a certificate signed by a CA
    question: How do I register a device certificate that was signed by a certificate authority?
  - id: RegisterCertificateWithoutCA
    intent: Register a certificate without a CA
    question: Can I register a certificate that wasn't signed by a certificate authority?
  phrasing_ops: 2
  slug: amazon-iot-device-defender-certificate-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Certificates API from Amazon IoT Device Defender — 3 operation(s) for certificates.
  name: Amazon IoT Device Defender Certificates API
  phrasing_intents:
  - id: CreateCertificateFromCsr
    intent: Create a certificate from a CSR
    question: How do I create an X.509 certificate from a certificate signing request?
  - id: ListCertificates
    intent: List X.509 certificates
    question: Which X.509 certificates are registered in my account?
  - id: DeleteCertificate
    intent: Delete a certificate
    question: How do I delete a certificate that is still attached to a thing?
  - id: DescribeCertificate
    intent: Describe a certificate
    question: What is the status of a specific certificate?
  - id: UpdateCertificate
    intent: Activate or deactivate a certificate
    question: How do I deactivate a certificate so devices stop connecting?
  phrasing_ops: 5
  slug: amazon-iot-device-defender-certificates-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Certificates By Ca API from Amazon IoT Device Defender — 1 operation(s) for certificates by ca.
  name: Amazon IoT Device Defender Certificates By Ca API
  phrasing_intents:
  - id: ListCertificatesByCA
    intent: List device certificates signed by a CA
    question: Which device certificates were signed by a particular CA certificate?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-certificates-by-ca-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Certificates Out Going API from Amazon IoT Device Defender — 1 operation(s) for certificates out going.
  name: Amazon IoT Device Defender Certificates Out Going API
  phrasing_intents:
  - id: ListOutgoingCertificates
    intent: List certificates awaiting transfer acceptance
    question: Which IoT certificates are being transferred but not yet accepted?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-certificates-out-going-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Confirmdestination API from Amazon IoT Device Defender — 1 operation(s) for confirmdestination.
  name: Amazon IoT Device Defender Confirmdestination API
  phrasing_intents:
  - id: ConfirmTopicRuleDestination
    intent: Confirm a topic rule destination
    question: How do I confirm I own the endpoint a topic rule sent a confirmation to?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-confirmdestination-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Custom Metric API from Amazon IoT Device Defender — 1 operation(s) for custom metric.
  name: Amazon IoT Device Defender Custom Metric API
  phrasing_intents:
  - id: CreateCustomMetric
    intent: Define a custom metric for Device Defender
    question: How do I define a custom metric my devices can report?
  - id: DeleteCustomMetric
    intent: Delete a custom metric
    question: How do I delete a custom metric I no longer use?
  - id: DescribeCustomMetric
    intent: Get a custom metric definition
    question: What type is a custom metric I defined for Device Defender?
  - id: UpdateCustomMetric
    intent: Rename a custom metric
    question: Can I change the display name of a custom metric?
  phrasing_ops: 4
  slug: amazon-iot-device-defender-custom-metric-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Custom Metrics API from Amazon IoT Device Defender — 1 operation(s) for custom metrics.
  name: Amazon IoT Device Defender Custom Metrics API
  phrasing_intents:
  - id: ListCustomMetrics
    intent: List custom metrics
    question: Which custom metrics have I defined for IoT Device Defender?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-custom-metrics-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Default Authorizer API from Amazon IoT Device Defender — 1 operation(s) for default authorizer.
  name: Amazon IoT Device Defender Default Authorizer API
  phrasing_intents:
  - id: ClearDefaultAuthorizer
    intent: Clear the default authorizer
    question: How do I stop using a default authorizer?
  - id: DescribeDefaultAuthorizer
    intent: Describe the default authorizer
    question: Which authorizer is used for connections that don't name one?
  - id: SetDefaultAuthorizer
    intent: Set the default authorizer
    question: How do I choose which authorizer runs when none is named?
  phrasing_ops: 3
  slug: amazon-iot-device-defender-default-authorizer-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Destinations API from Amazon IoT Device Defender — 2 operation(s) for destinations.
  name: Amazon IoT Device Defender Destinations API
  phrasing_intents:
  - id: CreateTopicRuleDestination
    intent: Create a topic rule destination
    question: How do I create a destination for IoT topic rules?
  - id: ListTopicRuleDestinations
    intent: List topic rule destinations
    question: Which topic rule destinations have I set up for IoT topic rules?
  - id: UpdateTopicRuleDestination
    intent: Update a topic rule destination
    question: Can I change the status of an existing topic rule destination?
  - id: DeleteTopicRuleDestination
    intent: Delete a topic rule destination
    question: How do I remove a topic rule destination I no longer use?
  - id: GetTopicRuleDestination
    intent: Get a topic rule destination
    question: What endpoint and status does one topic rule destination have?
  phrasing_ops: 5
  slug: amazon-iot-device-defender-destinations-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Detect API from Amazon IoT Device Defender — 4 operation(s) for detect.
  name: Amazon IoT Device Defender Detect API
  phrasing_intents:
  - id: CancelDetectMitigationActionsTask
    intent: Cancel a Device Defender ML Detect task
    question: How do I stop a Device Defender ML Detect mitigation action task?
  - id: DescribeDetectMitigationActionsTask
    intent: Describe a Device Defender ML Detect task
    question: What is the status of a Device Defender ML Detect task?
  - id: StartDetectMitigationActionsTask
    intent: Start a Device Defender ML Detect task
    question: How do I start a Device Defender ML Detect mitigation action task?
  - id: ListDetectMitigationActionsExecutions
    intent: List Detect mitigation actions executions
    question: Which mitigation actions were executed for a Detect violation?
  - id: ListDetectMitigationActionsTasks
    intent: List Device Defender ML Detect tasks
    question: Which Device Defender ML Detect tasks ran between two times?
  phrasing_ops: 5
  slug: amazon-iot-device-defender-detect-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Dimensions API from Amazon IoT Device Defender — 2 operation(s) for dimensions.
  name: Amazon IoT Device Defender Dimensions API
  phrasing_intents:
  - id: CreateDimension
    intent: Create a Device Defender dimension
    question: How do I limit a security profile metric to certain MQTT topics?
  - id: DeleteDimension
    intent: Delete an audit dimension
    question: How do I remove a dimension from my account?
  - id: DescribeDimension
    intent: Describe an audit dimension
    question: What values are defined for a dimension I use in Device Defender audits?
  - id: UpdateDimension
    intent: Update the values of a dimension
    question: Can I change the values of a dimension?
  - id: ListDimensions
    intent: List Device Defender dimensions
    question: Which dimensions are defined in my account?
  phrasing_ops: 5
  slug: amazon-iot-device-defender-dimensions-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Dynamic Thing Groups API from Amazon IoT Device Defender — 1 operation(s) for dynamic thing groups.
  name: Amazon IoT Device Defender Dynamic Thing Groups API
  phrasing_intents:
  - id: CreateDynamicThingGroup
    intent: Create a dynamic thing group
    question: How do I group devices together with a search query?
  - id: DeleteDynamicThingGroup
    intent: Delete a dynamic thing group
    question: How do I remove a dynamic thing group?
  - id: UpdateDynamicThingGroup
    intent: Update a dynamic thing group
    question: How do I change the query of an existing dynamic thing group?
  phrasing_ops: 3
  slug: amazon-iot-device-defender-dynamic-thing-groups-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Effective Policies API from Amazon IoT Device Defender — 1 operation(s) for effective policies.
  name: Amazon IoT Device Defender Effective Policies API
  phrasing_intents:
  - id: GetEffectivePolicies
    intent: See which policies apply to a device
    question: Which IoT policies actually govern a device's authorization when it connects?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-effective-policies-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Endpoint API from Amazon IoT Device Defender — 1 operation(s) for endpoint.
  name: Amazon IoT Device Defender Endpoint API
  phrasing_intents:
  - id: DescribeEndpoint
    intent: Get the IoT Core data endpoint
    question: What IoT Core endpoint do I need to connect my devices to?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-endpoint-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Event Configurations API from Amazon IoT Device Defender — 1 operation(s) for event configurations.
  name: Amazon IoT Device Defender Event Configurations API
  phrasing_intents:
  - id: DescribeEventConfigurations
    intent: Describe Device Defender event configurations
    question: What event configurations are set up for my IoT Device Defender?
  - id: UpdateEventConfigurations
    intent: Update Device Defender event configurations
    question: How do I change the event configurations for Device Defender?
  phrasing_ops: 2
  slug: amazon-iot-device-defender-event-configurations-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Fleet Metric API from Amazon IoT Device Defender — 1 operation(s) for fleet metric.
  name: Amazon IoT Device Defender Fleet Metric API
  phrasing_intents:
  - id: CreateFleetMetric
    intent: Create a fleet metric
    question: How do I create a fleet metric that counts devices matching a search query?
  - id: DeleteFleetMetric
    intent: Delete a fleet metric
    question: Can I delete a fleet metric I no longer need?
  - id: DescribeFleetMetric
    intent: Get a fleet metric
    question: What does a particular fleet metric measure and how often is it emitted?
  - id: UpdateFleetMetric
    intent: Update a fleet metric
    question: How do I change the search query of an existing fleet metric?
  phrasing_ops: 4
  slug: amazon-iot-device-defender-fleet-metric-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Fleet Metrics API from Amazon IoT Device Defender — 1 operation(s) for fleet metrics.
  name: Amazon IoT Device Defender Fleet Metrics API
  phrasing_intents:
  - id: ListFleetMetrics
    intent: List IoT Device Defender fleet metrics
    question: What fleet metrics does AWS IoT Device Defender track?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-fleet-metrics-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Indexing API from Amazon IoT Device Defender — 1 operation(s) for indexing.
  name: Amazon IoT Device Defender Indexing API
  phrasing_intents:
  - id: GetIndexingConfiguration
    intent: Get the thing indexing configuration
    question: Which thing attributes are currently being indexed?
  - id: UpdateIndexingConfiguration
    intent: Update the thing indexing configuration
    question: How do I start indexing thing attributes for search?
  phrasing_ops: 2
  slug: amazon-iot-device-defender-indexing-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Indices API from Amazon IoT Device Defender — 7 operation(s) for indices.
  name: Amazon IoT Device Defender Indices API
  phrasing_intents:
  - id: DescribeIndex
    intent: Describe an IoT Device Defender index
    question: What does a particular IoT Device Defender index contain?
  - id: GetBucketsAggregation
    intent: Bucket IoT Device Defender data by field
    question: How do I group IoT Device Defender results into buckets?
  - id: GetCardinality
    intent: Count unique values in IoT Device Defender data
    question: How many unique values match a search query in IoT Device Defender?
  - id: GetPercentiles
    intent: Get percentile groupings for IoT Device Defender data
    question: What values fall in the 95th percentile of my IoT Device Defender data?
  - id: GetStatistics
    intent: Get counts and statistics for IoT Device Defender data
    question: What is the average, sum and standard deviation of a field in IoT Device Defender?
  - id: ListIndices
    intent: List IoT Device Defender search indices
    question: Which search indices exist in IoT Device Defender?
  - id: SearchIndex
    intent: Search IoT Device Defender data
    question: How do I search IoT Device Defender for devices matching a query?
  phrasing_ops: 7
  slug: amazon-iot-device-defender-indices-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Job Templates API from Amazon IoT Device Defender — 2 operation(s) for job templates.
  name: Amazon IoT Device Defender Job Templates API
  phrasing_intents:
  - id: CreateJobTemplate
    intent: Create a job template
    question: How do I create a template for over-the-air firmware updates?
  - id: DeleteJobTemplate
    intent: Delete a job template
    question: How do I remove a job template I no longer use?
  - id: DescribeJobTemplate
    intent: Get a job template
    question: What does a particular job template contain?
  - id: ListJobTemplates
    intent: List job templates
    question: Which job templates have I created?
  phrasing_ops: 4
  slug: amazon-iot-device-defender-job-templates-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Jobs API from Amazon IoT Device Defender — 6 operation(s) for jobs.
  name: Amazon IoT Device Defender Jobs API
  phrasing_intents:
  - id: AssociateTargetsWithJob
    intent: Add thing groups to a continuous job
    question: How do I add a thing group to a continuous job that is already in progress?
  - id: CancelJob
    intent: Cancel a job
    question: How do I cancel a job that is still in progress?
  - id: CreateJob
    intent: Create a job to send to devices
    question: How do I send a job document to a group of devices?
  - id: DeleteJob
    intent: Delete a job and its executions
    question: How do I delete a job that is still in progress?
  - id: DescribeJob
    intent: Get a job's details
    question: What is the status of a particular job?
  - id: UpdateJob
    intent: Update a job's settings
    question: How do I change the rollout or timeout settings of an existing job?
  - id: GetJobDocument
    intent: Get a job's document
    question: Where can I download the job document a device received?
  - id: ListJobExecutionsForJob
    intent: List executions of a job
    question: Which devices have finished a particular job?
  phrasing_ops: 9
  slug: amazon-iot-device-defender-jobs-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Keys And Certificate API from Amazon IoT Device Defender — 1 operation(s) for keys and certificate.
  name: Amazon IoT Device Defender Keys And Certificate API
  phrasing_intents:
  - id: CreateKeysAndCertificate
    intent: Create a certificate and private key
    question: How do I issue a new X.509 certificate and private key for a device?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-keys-and-certificate-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Managed Job Templates API from Amazon IoT Device Defender — 2 operation(s) for managed job templates.
  name: Amazon IoT Device Defender Managed Job Templates API
  phrasing_intents:
  - id: DescribeManagedJobTemplate
    intent: Get a managed job template
    question: What does a managed job template contain?
  - id: ListManagedJobTemplates
    intent: List managed job templates
    question: Which managed job templates are available?
  phrasing_ops: 2
  slug: amazon-iot-device-defender-managed-job-templates-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Mitigationactions API from Amazon IoT Device Defender — 2 operation(s) for mitigationactions.
  name: Amazon IoT Device Defender Mitigationactions API
  phrasing_intents:
  - id: CreateMitigationAction
    intent: Define a mitigation action
    question: How do I define a mitigation action that can be applied to audit findings?
  - id: DeleteMitigationAction
    intent: Delete a mitigation action
    question: How do I remove a mitigation action I no longer need?
  - id: DescribeMitigationAction
    intent: Get a defined mitigation action
    question: How do I look up the parameters of a mitigation action I already defined?
  - id: UpdateMitigationAction
    intent: Update a mitigation action
    question: Can I change the role a mitigation action uses?
  - id: ListMitigationActions
    intent: List mitigation actions
    question: Which mitigation actions are defined in my account?
  phrasing_ops: 5
  slug: amazon-iot-device-defender-mitigationactions-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Policies API from Amazon IoT Device Defender — 4 operation(s) for policies.
  name: Amazon IoT Device Defender Policies API
  phrasing_intents:
  - id: CreatePolicy
    intent: Create an IoT policy
    question: How do I create a new IoT policy with a policy document?
  - id: DeletePolicy
    intent: Delete an IoT policy
    question: How do I delete an IoT policy?
  - id: GetPolicy
    intent: Get an IoT policy and its default version
    question: What does a particular IoT policy allow, and which version is the default?
  - id: CreatePolicyVersion
    intent: Create a new version of an IoT policy
    question: How do I add a new version to an existing IoT policy?
  - id: ListPolicyVersions
    intent: List versions of an IoT policy
    question: Which versions exist for a given IoT policy?
  - id: DeletePolicyVersion
    intent: Delete a non-default IoT policy version
    question: How do I remove an old version of an IoT policy?
  - id: GetPolicyVersion
    intent: Get one IoT policy version
    question: What does a specific version of an IoT policy look like?
  - id: SetDefaultPolicyVersion
    intent: Make a policy version the default
    question: How do I make a particular version of an IoT policy the operative one?
  phrasing_ops: 9
  slug: amazon-iot-device-defender-policies-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Policy Targets API from Amazon IoT Device Defender — 1 operation(s) for policy targets.
  name: Amazon IoT Device Defender Policy Targets API
  phrasing_intents:
  - id: ListTargetsForPolicy
    intent: List the targets of a security policy
    question: Which things does a given security policy apply to?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-policy-targets-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Principal Policies API from Amazon IoT Device Defender — 1 operation(s) for principal policies.
  name: Amazon IoT Device Defender Principal Policies API
  phrasing_intents:
  - id: AttachPrincipalPolicy
    intent: Attach a policy to a principal
    question: How do I attach a policy to a certificate or Cognito identity?
  - id: DetachPrincipalPolicy
    intent: Detach a policy from a principal
    question: How do I remove a policy from a certificate?
  - id: ListPrincipalPolicies
    intent: List policies attached to a principal
    question: Which policies are attached to a certificate?
  phrasing_ops: 3
  slug: amazon-iot-device-defender-principal-policies-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Principals API from Amazon IoT Device Defender — 1 operation(s) for principals.
  name: Amazon IoT Device Defender Principals API
  phrasing_intents:
  - id: ListPrincipalThings
    intent: List things attached to a principal
    question: Which IoT devices are registered to a given X.509 certificate or IAM role?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-principals-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Provisioning Templates API from Amazon IoT Device Defender — 5 operation(s) for provisioning templates.
  name: Amazon IoT Device Defender Provisioning Templates API
  phrasing_intents:
  - id: CreateProvisioningClaim
    intent: Create a claim for a provisioning template
    question: How do I get a temporary claim to provision a device with a template?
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
    intent: Describe a provisioning template
    question: What role and body does a provisioning template use?
  - id: UpdateProvisioningTemplate
    intent: Update a provisioning template
    question: How do I change the role or description of a provisioning template?
  phrasing_ops: 10
  slug: amazon-iot-device-defender-provisioning-templates-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Registrationcode API from Amazon IoT Device Defender — 1 operation(s) for registrationcode.
  name: Amazon IoT Device Defender Registrationcode API
  phrasing_intents:
  - id: DeleteRegistrationCode
    intent: Delete a CA certificate registration code
    question: How do I delete a CA certificate registration code I no longer need?
  - id: GetRegistrationCode
    intent: Get a CA certificate registration code
    question: How do I get a registration code to register a CA certificate with IoT Device Defender?
  phrasing_ops: 2
  slug: amazon-iot-device-defender-registrationcode-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Reject Certificate Transfer API from Amazon IoT Device Defender — 1 operation(s) for reject certificate transfer.
  name: Amazon IoT Device Defender Reject Certificate Transfer API
  phrasing_intents:
  - id: RejectCertificateTransfer
    intent: Reject a pending certificate transfer
    question: Can I turn down a certificate transfer that's waiting to be accepted?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-reject-certificate-transfer-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Role Aliases API from Amazon IoT Device Defender — 2 operation(s) for role aliases.
  name: Amazon IoT Device Defender Role Aliases API
  phrasing_intents:
  - id: CreateRoleAlias
    intent: Create an IoT role alias
    question: How do I create a role alias so my devices can assume a role without knowing its ARN?
  - id: DeleteRoleAlias
    intent: Delete an IoT role alias
    question: How do I remove a role alias I no longer use?
  - id: DescribeRoleAlias
    intent: Describe an IoT role alias
    question: Which IAM role does a given IoT role alias point to?
  - id: UpdateRoleAlias
    intent: Update an IoT role alias
    question: Can I point an existing role alias at a different IAM role?
  - id: ListRoleAliases
    intent: List IoT role aliases
    question: Which role aliases exist in my account?
  phrasing_ops: 5
  slug: amazon-iot-device-defender-role-aliases-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Rules API from Amazon IoT Device Defender — 4 operation(s) for rules.
  name: Amazon IoT Device Defender Rules API
  phrasing_intents:
  - id: CreateTopicRule
    intent: Create an IoT topic rule
    question: How do I route incoming MQTT messages to another service?
  - id: DeleteTopicRule
    intent: Delete an IoT topic rule
    question: How do I remove a topic rule I no longer need?
  - id: GetTopicRule
    intent: Get an IoT topic rule
    question: What does a specific IoT topic rule do?
  - id: ReplaceTopicRule
    intent: Replace an IoT topic rule
    question: How do I update an existing topic rule's payload?
  - id: DisableTopicRule
    intent: Disable an IoT topic rule
    question: How do I stop a topic rule from running without deleting it?
  - id: EnableTopicRule
    intent: Enable an IoT topic rule
    question: How do I turn a disabled topic rule back on?
  - id: ListTopicRules
    intent: List IoT topic rules
    question: Which IoT topic rules are configured on my account?
  phrasing_ops: 7
  slug: amazon-iot-device-defender-rules-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Security Profile Behaviors API from Amazon IoT Device Defender — 1 operation(s) for security profile behaviors.
  name: Amazon IoT Device Defender Security Profile Behaviors API
  phrasing_intents:
  - id: ValidateSecurityProfileBehaviors
    intent: Validate a security profile's behaviors
    question: Can I check a security profile's behaviors for validity before saving it?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-security-profile-behaviors-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Security Profiles API from Amazon IoT Device Defender — 4 operation(s) for security profiles.
  name: Amazon IoT Device Defender Security Profiles API
  phrasing_intents:
  - id: AttachSecurityProfile
    intent: Attach a security profile to a thing group
    question: How do I attach a Device Defender security profile to a thing group?
  - id: DetachSecurityProfile
    intent: Detach a security profile from a thing group
    question: How do I detach a security profile from a thing group?
  - id: CreateSecurityProfile
    intent: Create a security profile
    question: How do I create a security profile that alerts on device behavior violations?
  - id: DeleteSecurityProfile
    intent: Delete a security profile
    question: How do I delete a security profile I no longer use?
  - id: DescribeSecurityProfile
    intent: Get a security profile's details
    question: What behaviors and alert targets does a security profile have?
  - id: UpdateSecurityProfile
    intent: Update a security profile
    question: How do I change the alert targets on an existing security profile?
  - id: ListSecurityProfiles
    intent: List security profiles
    question: Which security profiles have I created for Device Defender?
  - id: ListTargetsForSecurityProfile
    intent: List thing groups a security profile is attached to
    question: Which thing groups is a given security profile attached to?
  phrasing_ops: 8
  slug: amazon-iot-device-defender-security-profiles-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Streams API from Amazon IoT Device Defender — 2 operation(s) for streams.
  name: Amazon IoT Device Defender Streams API
  phrasing_intents:
  - id: CreateStream
    intent: Create a stream for large file delivery
    question: How do I stream large files from S3 to devices over MQTT?
  - id: DeleteStream
    intent: Delete a file stream
    question: How do I delete a stream I no longer need?
  - id: DescribeStream
    intent: Get information about a file stream
    question: What files are associated with a file stream?
  - id: UpdateStream
    intent: Update a file stream
    question: How do I change the files on a stream?
  - id: ListStreams
    intent: List file streams
    question: Which streams exist in my account?
  phrasing_ops: 5
  slug: amazon-iot-device-defender-streams-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon IoT Device Defender — 1 operation(s) for tags.
  name: Amazon IoT Device Defender Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on an IoT Device Defender resource
    question: What tags are attached to my IoT Device Defender resource?
  - id: TagResource
    intent: Tag an IoT Device Defender resource
    question: How do I add tags to an IoT Device Defender resource?
  phrasing_ops: 2
  slug: amazon-iot-device-defender-tags-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Target Policies API from Amazon IoT Device Defender — 1 operation(s) for target policies.
  name: Amazon IoT Device Defender Target Policies API
  phrasing_intents:
  - id: AttachPolicy
    intent: Attach a Device Defender policy to a principal
    question: How do I attach a Device Defender security policy to a certificate?
  - id: DetachPolicy
    intent: Detach a Device Defender policy from a principal
    question: How do I detach a Device Defender policy from a certificate?
  phrasing_ops: 2
  slug: amazon-iot-device-defender-target-policies-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Test Authorization API from Amazon IoT Device Defender — 1 operation(s) for test authorization.
  name: Amazon IoT Device Defender Test Authorization API
  phrasing_intents:
  - id: TestAuthorization
    intent: Test whether a principal is authorized to act on a resource
    question: How do I check whether a certificate or thing group can perform an IoT action on a resource?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-test-authorization-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Thing Groups API from Amazon IoT Device Defender — 6 operation(s) for thing groups.
  name: Amazon IoT Device Defender Thing Groups API
  phrasing_intents:
  - id: AddThingToThingGroup
    intent: Add a thing to a thing group
    question: How do I put a device into a thing group?
  - id: CreateThingGroup
    intent: Create a thing group
    question: How do I create a group to organize my IoT devices?
  - id: DeleteThingGroup
    intent: Delete a thing group
    question: How do I delete a thing group?
  - id: DescribeThingGroup
    intent: Describe a thing group
    question: What properties does a thing group have?
  - id: UpdateThingGroup
    intent: Update a device thing group
    question: How do I change the properties of a group of IoT things?
  - id: ListThingGroups
    intent: List thing groups
    question: Which thing groups exist in my account?
  - id: ListThingsInThingGroup
    intent: List the things in a thing group
    question: Which devices are in a particular thing group?
  - id: RemoveThingFromThingGroup
    intent: Remove a thing from a thing group
    question: How do I take a device out of a thing group?
  phrasing_ops: 9
  slug: amazon-iot-device-defender-thing-groups-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Thing Registration Tasks API from Amazon IoT Device Defender — 4 operation(s) for thing registration tasks.
  name: Amazon IoT Device Defender Thing Registration Tasks API
  phrasing_intents:
  - id: DescribeThingRegistrationTask
    intent: Get a bulk thing provisioning task
    question: What is the status of a bulk thing provisioning task?
  - id: ListThingRegistrationTaskReports
    intent: Get a report for a thing provisioning task
    question: Can I get a report for a bulk thing provisioning task?
  - id: ListThingRegistrationTasks
    intent: List bulk thing provisioning tasks
    question: Which bulk thing provisioning tasks have I started?
  - id: StartThingRegistrationTask
    intent: Start a bulk thing provisioning task
    question: How do I provision many devices at once from an input file?
  - id: StopThingRegistrationTask
    intent: Cancel a bulk thing provisioning task
    question: Can I cancel a bulk thing provisioning task that is still running?
  phrasing_ops: 5
  slug: amazon-iot-device-defender-thing-registration-tasks-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Thing Types API from Amazon IoT Device Defender — 3 operation(s) for thing types.
  name: Amazon IoT Device Defender Thing Types API
  phrasing_intents:
  - id: CreateThingType
    intent: Create a thing type
    question: How do I define a new thing type for my IoT devices?
  - id: DeleteThingType
    intent: Delete a thing type
    question: How do I remove a thing type I no longer use?
  - id: DescribeThingType
    intent: Get information about a thing type
    question: What properties and description does a thing type have?
  - id: DeprecateThingType
    intent: Deprecate a thing type
    question: How do I stop new devices from being associated with a thing type?
  - id: ListThingTypes
    intent: List thing types
    question: Which thing types exist in my IoT account?
  phrasing_ops: 5
  slug: amazon-iot-device-defender-thing-types-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Things API from Amazon IoT Device Defender — 9 operation(s) for things.
  name: Amazon IoT Device Defender Things API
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
    intent: Create a thing
    question: How do I register a new device as a thing in the registry?
  - id: DeleteThing
    intent: Delete a thing
    question: How do I remove a thing from the registry?
  - id: DescribeThing
    intent: Describe a thing
    question: What attributes and type are set on a thing?
  - id: UpdateThing
    intent: Update a thing's attributes
    question: How do I change the attributes on an existing thing?
  - id: DeleteJobExecution
    intent: Delete a job execution on a thing
    question: How do I delete a specific job execution on a device?
  phrasing_ops: 14
  slug: amazon-iot-device-defender-things-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Transfer Certificate API from Amazon IoT Device Defender — 1 operation(s) for transfer certificate.
  name: Amazon IoT Device Defender Transfer Certificate API
  phrasing_intents:
  - id: TransferCertificate
    intent: Transfer a certificate to another account
    question: How do I hand over a certificate to a different AWS account?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-transfer-certificate-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Untag API from Amazon IoT Device Defender — 1 operation(s) for untag.
  name: Amazon IoT Device Defender Untag API
  phrasing_intents:
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove tags from an IoT Device Defender resource?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-untag-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Violations API from Amazon IoT Device Defender — 1 operation(s) for violations.
  name: Amazon IoT Device Defender Violations API
  phrasing_intents:
  - id: PutVerificationStateOnViolation
    intent: Mark a security violation as verified or ignored
    question: How do I mark a Device Defender alarm as verified?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-violations-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Metric Values API from Amazon IoT Device Defender — 1 operation(s) for metric values.
  name: Amazon IoT Device Defender Metric Values API
  phrasing_intents:
  - id: ListMetricValues
    intent: List IoT Device Defender metric values
    question: How has a thing's metric changed over a time period?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-metric-values-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Policy Principals API from Amazon IoT Device Defender — 1 operation(s) for policy principals.
  name: Amazon IoT Device Defender Policy Principals API
  phrasing_intents:
  - id: ListPolicyPrincipals
    intent: List principals attached to a policy
    question: Which principals are attached to a given IoT policy?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-policy-principals-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Security Profiles For Target API from Amazon IoT Device Defender — 1 operation(s) for security profiles for target.
  name: Amazon IoT Device Defender Security Profiles For Target API
  phrasing_intents:
  - id: ListSecurityProfilesForTarget
    intent: List security profiles attached to a target
    question: Which Device Defender security profiles are attached to a thing group?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-security-profiles-for-target-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Violation Events API from Amazon IoT Device Defender — 1 operation(s) for violation events.
  name: Amazon IoT Device Defender Violation Events API
  phrasing_intents:
  - id: ListViolationEvents
    intent: List Device Defender security profile violations
    question: Which devices violated their security profiles in a given time window?
  phrasing_ops: 1
  slug: amazon-iot-device-defender-violation-events-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Domain Configurations API from Amazon IoT Device Defender — 2 operation(s) for domain configurations.
  name: Amazon IoT Device Defender Domain Configurations API
  phrasing_intents:
  - id: CreateDomainConfiguration
    intent: Create a domain configuration
    question: How do I create a domain configuration for a custom domain?
  - id: DeleteDomainConfiguration
    intent: Delete a domain configuration
    question: Can I delete a domain configuration I no longer use?
  - id: DescribeDomainConfiguration
    intent: Get a domain configuration
    question: What authorizer and status does a domain configuration have?
  - id: UpdateDomainConfiguration
    intent: Update a domain configuration
    question: Can I change the status of a domain configuration?
  - id: ListDomainConfigurations
    intent: List domain configurations
    question: Which domain configurations exist in my region?
  phrasing_ops: 5
  slug: amazon-iot-device-defender-domain-configurations-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Logging Options API from Amazon IoT Device Defender — 1 operation(s) for logging options.
  name: Amazon IoT Device Defender Logging Options API
  phrasing_intents:
  - id: GetLoggingOptions
    intent: Get IoT Device Defender logging options
    question: What logging options are configured for Device Defender?
  - id: SetLoggingOptions
    intent: Set IoT Device Defender logging options
    question: How do I turn on Device Defender logging?
  phrasing_ops: 2
  slug: amazon-iot-device-defender-logging-options-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The OTA Updates API from Amazon IoT Device Defender — 2 operation(s) for ota updates.
  name: Amazon IoT Device Defender OTA Updates API
  phrasing_intents:
  - id: CreateOTAUpdate
    intent: Create an OTA update
    question: How do I push a firmware update to a group of devices over the air?
  - id: DeleteOTAUpdate
    intent: Delete an OTA update
    question: How do I delete an OTA update I no longer need?
  - id: GetOTAUpdate
    intent: Get an OTA update
    question: How do I look up an over-the-air firmware update I created?
  - id: ListOTAUpdates
    intent: List OTA updates
    question: Which over-the-air updates have I created?
  phrasing_ops: 4
  slug: amazon-iot-device-defender-ota-updates-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The V2 Logging Level API from Amazon IoT Device Defender — 2 operation(s) for v2 logging level.
  name: Amazon IoT Device Defender V2 Logging Level API
  phrasing_intents:
  - id: DeleteV2LoggingLevel
    intent: Delete a logging level for a thing group
    question: How do I turn off logging for a thing group?
  - id: ListV2LoggingLevels
    intent: List IoT Device Defender logging levels
    question: What logging levels are configured for my IoT Device Defender?
  - id: SetV2LoggingLevel
    intent: Set the logging level for a thing group
    question: How do I turn on logging for a thing group?
  phrasing_ops: 3
  slug: amazon-iot-device-defender-v2-logging-level-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The V2 Logging Options API from Amazon IoT Device Defender — 1 operation(s) for v2 logging options.
  name: Amazon IoT Device Defender V2 Logging Options API
  phrasing_intents:
  - id: GetV2LoggingOptions
    intent: Get IoT Device Defender logging options
    question: Which IAM role does IoT Device Defender use to write to CloudWatch logs?
  - id: SetV2LoggingOptions
    intent: Set IoT Device Defender logging options
    question: How do I turn off all Device Defender logs?
  phrasing_ops: 2
  slug: amazon-iot-device-defender-v2-logging-options-api
artifact_total: 1000
collections:
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer API
  slug: postman-amazon-iot-device-defender-accept-certificate-transfer-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Active Violations API
  slug: postman-amazon-iot-device-defender-active-violations-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Attached Policies API
  slug: postman-amazon-iot-device-defender-attached-policies-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Audit API
  slug: postman-amazon-iot-device-defender-audit-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Authorizer API
  slug: postman-amazon-iot-device-defender-authorizer-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Authorizers API
  slug: postman-amazon-iot-device-defender-authorizers-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Behavior Model Training API
  slug: postman-amazon-iot-device-defender-behavior-model-training-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Billing Groups API
  slug: postman-amazon-iot-device-defender-billing-groups-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Cacertificate API
  slug: postman-amazon-iot-device-defender-cacertificate-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Cacertificates API
  slug: postman-amazon-iot-device-defender-cacertificates-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Cancel Certificate Transfer API
  slug: postman-amazon-iot-device-defender-cancel-certificate-transfer-api
- collection_type: postman
  name: AWS IoT Accept Transfer Certificate API
  slug: postman-amazon-iot-device-defender-certificate-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Certificates API
  slug: postman-amazon-iot-device-defender-certificates-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Certificates By Ca API
  slug: postman-amazon-iot-device-defender-certificates-by-ca-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Certificates Out Going API
  slug: postman-amazon-iot-device-defender-certificates-out-going-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Confirmdestination API
  slug: postman-amazon-iot-device-defender-confirmdestination-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Custom Metric API
  slug: postman-amazon-iot-device-defender-custom-metric-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Custom Metrics API
  slug: postman-amazon-iot-device-defender-custom-metrics-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Default Authorizer API
  slug: postman-amazon-iot-device-defender-default-authorizer-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Destinations API
  slug: postman-amazon-iot-device-defender-destinations-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Detect API
  slug: postman-amazon-iot-device-defender-detect-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Dimensions API
  slug: postman-amazon-iot-device-defender-dimensions-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer DomainConfigurations API
  slug: postman-amazon-iot-device-defender-domainconfigurations-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Dynamic Thing Groups API
  slug: postman-amazon-iot-device-defender-dynamic-thing-groups-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Effective Policies API
  slug: postman-amazon-iot-device-defender-effective-policies-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Endpoint API
  slug: postman-amazon-iot-device-defender-endpoint-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Event Configurations API
  slug: postman-amazon-iot-device-defender-event-configurations-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Fleet Metric API
  slug: postman-amazon-iot-device-defender-fleet-metric-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Fleet Metrics API
  slug: postman-amazon-iot-device-defender-fleet-metrics-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Indexing API
  slug: postman-amazon-iot-device-defender-indexing-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Indices API
  slug: postman-amazon-iot-device-defender-indices-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Job Templates API
  slug: postman-amazon-iot-device-defender-job-templates-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Jobs API
  slug: postman-amazon-iot-device-defender-jobs-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Keys And Certificate API
  slug: postman-amazon-iot-device-defender-keys-and-certificate-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer LoggingOptions API
  slug: postman-amazon-iot-device-defender-loggingoptions-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Managed Job Templates API
  slug: postman-amazon-iot-device-defender-managed-job-templates-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Metric Values#thingName&metricName&startTime&endTime API
  slug: postman-amazon-iot-device-defender-metric-values-thingname-metricname-starttime-endtime-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Mitigationactions API
  slug: postman-amazon-iot-device-defender-mitigationactions-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer OtaUpdates API
  slug: postman-amazon-iot-device-defender-otaupdates-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Policies API
  slug: postman-amazon-iot-device-defender-policies-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Policy Principals#x Amzn Iot Policy API
  slug: postman-amazon-iot-device-defender-policy-principals-x-amzn-iot-policy-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Policy Targets API
  slug: postman-amazon-iot-device-defender-policy-targets-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Principal Policies API
  slug: postman-amazon-iot-device-defender-principal-policies-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Principal Policies#x Amzn Iot Principal API
  slug: postman-amazon-iot-device-defender-principal-policies-x-amzn-iot-principal-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Principals API
  slug: postman-amazon-iot-device-defender-principals-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Provisioning Templates API
  slug: postman-amazon-iot-device-defender-provisioning-templates-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Registrationcode API
  slug: postman-amazon-iot-device-defender-registrationcode-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Reject Certificate Transfer API
  slug: postman-amazon-iot-device-defender-reject-certificate-transfer-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Role Aliases API
  slug: postman-amazon-iot-device-defender-role-aliases-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Rules API
  slug: postman-amazon-iot-device-defender-rules-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Security Profile Behaviors API
  slug: postman-amazon-iot-device-defender-security-profile-behaviors-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Security Profiles API
  slug: postman-amazon-iot-device-defender-security-profiles-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Security Profiles For Target#securityProfileTargetArn API
  slug: postman-amazon-iot-device-defender-security-profiles-for-target-securityprofiletargetarn-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Streams API
  slug: postman-amazon-iot-device-defender-streams-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Tags API
  slug: postman-amazon-iot-device-defender-tags-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Tags#resourceArn API
  slug: postman-amazon-iot-device-defender-tags-resourcearn-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Target Policies API
  slug: postman-amazon-iot-device-defender-target-policies-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Test Authorization API
  slug: postman-amazon-iot-device-defender-test-authorization-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Thing Groups API
  slug: postman-amazon-iot-device-defender-thing-groups-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Thing Registration Tasks API
  slug: postman-amazon-iot-device-defender-thing-registration-tasks-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Thing Types API
  slug: postman-amazon-iot-device-defender-thing-types-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Things API
  slug: postman-amazon-iot-device-defender-things-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Transfer Certificate API
  slug: postman-amazon-iot-device-defender-transfer-certificate-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Untag API
  slug: postman-amazon-iot-device-defender-untag-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer V2LoggingLevel API
  slug: postman-amazon-iot-device-defender-v2logginglevel-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer V2LoggingLevel#targetType&targetName API
  slug: postman-amazon-iot-device-defender-v2logginglevel-targettype-targetname-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer V2LoggingOptions API
  slug: postman-amazon-iot-device-defender-v2loggingoptions-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Violation Events#startTime&endTime API
  slug: postman-amazon-iot-device-defender-violation-events-starttime-endtime-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Violations API
  slug: postman-amazon-iot-device-defender-violations-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer API
  slug: open-amazon-iot-device-defender-accept-certificate-transfer-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Active Violations API
  slug: open-amazon-iot-device-defender-active-violations-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Attached Policies API
  slug: open-amazon-iot-device-defender-attached-policies-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Audit API
  slug: open-amazon-iot-device-defender-audit-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Authorizer API
  slug: open-amazon-iot-device-defender-authorizer-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Authorizers API
  slug: open-amazon-iot-device-defender-authorizers-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Behavior Model Training API
  slug: open-amazon-iot-device-defender-behavior-model-training-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Billing Groups API
  slug: open-amazon-iot-device-defender-billing-groups-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Cacertificate API
  slug: open-amazon-iot-device-defender-cacertificate-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Cacertificates API
  slug: open-amazon-iot-device-defender-cacertificates-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Cancel Certificate Transfer API
  slug: open-amazon-iot-device-defender-cancel-certificate-transfer-api
- collection_type: open
  name: AWS IoT Accept Transfer Certificate API
  slug: open-amazon-iot-device-defender-certificate-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Certificates API
  slug: open-amazon-iot-device-defender-certificates-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Certificates By Ca API
  slug: open-amazon-iot-device-defender-certificates-by-ca-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Certificates Out Going API
  slug: open-amazon-iot-device-defender-certificates-out-going-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Confirmdestination API
  slug: open-amazon-iot-device-defender-confirmdestination-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Custom Metric API
  slug: open-amazon-iot-device-defender-custom-metric-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Custom Metrics API
  slug: open-amazon-iot-device-defender-custom-metrics-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Default Authorizer API
  slug: open-amazon-iot-device-defender-default-authorizer-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Destinations API
  slug: open-amazon-iot-device-defender-destinations-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Detect API
  slug: open-amazon-iot-device-defender-detect-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Dimensions API
  slug: open-amazon-iot-device-defender-dimensions-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer DomainConfigurations API
  slug: open-amazon-iot-device-defender-domainconfigurations-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Dynamic Thing Groups API
  slug: open-amazon-iot-device-defender-dynamic-thing-groups-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Effective Policies API
  slug: open-amazon-iot-device-defender-effective-policies-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Endpoint API
  slug: open-amazon-iot-device-defender-endpoint-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Event Configurations API
  slug: open-amazon-iot-device-defender-event-configurations-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Fleet Metric API
  slug: open-amazon-iot-device-defender-fleet-metric-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Fleet Metrics API
  slug: open-amazon-iot-device-defender-fleet-metrics-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Indexing API
  slug: open-amazon-iot-device-defender-indexing-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Indices API
  slug: open-amazon-iot-device-defender-indices-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Job Templates API
  slug: open-amazon-iot-device-defender-job-templates-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Jobs API
  slug: open-amazon-iot-device-defender-jobs-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Keys And Certificate API
  slug: open-amazon-iot-device-defender-keys-and-certificate-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer LoggingOptions API
  slug: open-amazon-iot-device-defender-loggingoptions-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Managed Job Templates API
  slug: open-amazon-iot-device-defender-managed-job-templates-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Metric Values#thingName&metricName&startTime&endTime API
  slug: open-amazon-iot-device-defender-metric-values-thingname-metricname-starttime-endtime-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Mitigationactions API
  slug: open-amazon-iot-device-defender-mitigationactions-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer OtaUpdates API
  slug: open-amazon-iot-device-defender-otaupdates-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Policies API
  slug: open-amazon-iot-device-defender-policies-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Policy Principals#x Amzn Iot Policy API
  slug: open-amazon-iot-device-defender-policy-principals-x-amzn-iot-policy-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Policy Targets API
  slug: open-amazon-iot-device-defender-policy-targets-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Principal Policies API
  slug: open-amazon-iot-device-defender-principal-policies-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Principal Policies#x Amzn Iot Principal API
  slug: open-amazon-iot-device-defender-principal-policies-x-amzn-iot-principal-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Principals API
  slug: open-amazon-iot-device-defender-principals-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Provisioning Templates API
  slug: open-amazon-iot-device-defender-provisioning-templates-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Registrationcode API
  slug: open-amazon-iot-device-defender-registrationcode-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Reject Certificate Transfer API
  slug: open-amazon-iot-device-defender-reject-certificate-transfer-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Role Aliases API
  slug: open-amazon-iot-device-defender-role-aliases-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Rules API
  slug: open-amazon-iot-device-defender-rules-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Security Profile Behaviors API
  slug: open-amazon-iot-device-defender-security-profile-behaviors-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Security Profiles API
  slug: open-amazon-iot-device-defender-security-profiles-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Security Profiles For Target#securityProfileTargetArn API
  slug: open-amazon-iot-device-defender-security-profiles-for-target-securityprofiletargetarn-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Streams API
  slug: open-amazon-iot-device-defender-streams-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Tags API
  slug: open-amazon-iot-device-defender-tags-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Tags#resourceArn API
  slug: open-amazon-iot-device-defender-tags-resourcearn-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Target Policies API
  slug: open-amazon-iot-device-defender-target-policies-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Test Authorization API
  slug: open-amazon-iot-device-defender-test-authorization-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Thing Groups API
  slug: open-amazon-iot-device-defender-thing-groups-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Thing Registration Tasks API
  slug: open-amazon-iot-device-defender-thing-registration-tasks-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Thing Types API
  slug: open-amazon-iot-device-defender-thing-types-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Things API
  slug: open-amazon-iot-device-defender-things-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Transfer Certificate API
  slug: open-amazon-iot-device-defender-transfer-certificate-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Untag API
  slug: open-amazon-iot-device-defender-untag-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer V2LoggingLevel API
  slug: open-amazon-iot-device-defender-v2logginglevel-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer V2LoggingLevel#targetType&targetName API
  slug: open-amazon-iot-device-defender-v2logginglevel-targettype-targetname-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer V2LoggingOptions API
  slug: open-amazon-iot-device-defender-v2loggingoptions-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Violation Events#startTime&endTime API
  slug: open-amazon-iot-device-defender-violation-events-starttime-endtime-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Violations API
  slug: open-amazon-iot-device-defender-violations-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-defender/rules/amazon-iot-device-defender-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-iot-device-defender-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-defender/rules/amazon-iot-device-defender-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-iot-device-defender-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-defender/rules/amazon-iot-device-defender-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-iot-device-defender-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-defender/vocabulary/amazon-iot-device-defender-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-iot-device-defender-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-defender/data-model/amazon-iot-device-defender-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-iot-device-defender-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-iot-device-defender/cli/amazon-iot-device-defender-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-iot-device-defender-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-defender/conventions/amazon-iot-device-defender-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-iot-device-defender-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-defender/lifecycle/amazon-iot-device-defender-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-iot-device-defender-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-defender/errors/amazon-iot-device-defender-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-iot-device-defender-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-defender/conformance/amazon-iot-device-defender-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-iot-device-defender-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-iot-device-defender/llms/amazon-iot-device-defender-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-iot-device-defender-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-iot-device-defender/well-known/amazon-iot-device-defender-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-iot-device-defender-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-iot-device-defender/well-known/amazon-iot-device-defender-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-iot-device-defender-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-device-defender/hosts/amazon-iot-device-defender-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-iot-device-defender-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-device-defender/vendors/amazon-iot-device-defender-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-iot-device-defender-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-iot-device-defender/packages/amazon-iot-device-defender-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-iot-device-defender-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-iot-device-defender/packages/amazon-iot-device-defender-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-iot-device-defender-packages.yml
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
  href: https://artifacts.apis.io/amazon-iot-device-defender/rate-limits/amazon-iot-device-defender-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-iot-device-defender-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-iot-device-defender/finops/amazon-iot-device-defender-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-iot-device-defender-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/iot-device-defender/pricing/
- group: commercial
  href: https://artifacts.apis.io/amazon-iot-device-defender/plans/amazon-iot-device-defender-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-iot-device-defender-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-device-defender/capabilities/amazon-iot-device-defender-capability-edges.yml
  title: Amazon IoT Device Defender Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-iot-device-defender-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-iot-device-defender/overview
- group: agent
  href: https://artifacts.apis.io/amazon-iot-device-defender/agentic-access/amazon-iot-device-defender-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-iot-device-defender-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iot-device-defender/security/amazon-iot-device-defender-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-iot-device-defender-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iot-device-defender/security/amazon-iot-device-defender-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-iot-device-defender-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iot-device-defender/security/amazon-iot-device-defender-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-iot-device-defender-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iot-device-defender/authentication/amazon-iot-device-defender-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-iot-device-defender-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/iot-device-defender/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/iot-device-defender/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/iot/latest/developerguide/device-defender.html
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
  url: https://aws.amazon.com/blogs/iot/tag/aws-iot-device-defender/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/iot/home#/devicedefender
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
  href: https://artifacts.apis.io/amazon-iot-device-defender/rules/amazon-iot-device-defender-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-iot-device-defender-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-defender/vocabulary/amazon-iot-device-defender-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-iot-device-defender-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-iot-device-defender/json-ld/amazon-iot-device-defender-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-iot-device-defender-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/amazon-iot-device-defender/terms/amazon-iot-device-defender-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-iot-device-defender-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-device-defender/privacy/amazon-iot-device-defender-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-iot-device-defender-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-device-defender/eligibility/amazon-iot-device-defender-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-iot-device-defender-eligibility.yml
created: '2026-03-16'
description: AWS IoT Device Defender is a security service that lets you continuously audit your IoT configurations to detect deviations from security best practices. It also lets you detect abnormal device behavior through ML-based anomaly detection and take actions to mitigate security risks.
examples:
- key_count: 0
  name: Iot Device Defender Abort Criteria List Example
  slug: iot-device-defender-abort-criteria-list-example
- key_count: 23
  name: Iot Device Defender Action Example
  slug: iot-device-defender-action-example
- key_count: 0
  name: Iot Device Defender Action List Example
  slug: iot-device-defender-action-list-example
- key_count: 0
  name: Iot Device Defender Add Thing To Billing Group Response Example
  slug: iot-device-defender-add-thing-to-billing-group-response-example
- key_count: 0
  name: Iot Device Defender Add Thing To Thing Group Response Example
  slug: iot-device-defender-add-thing-to-thing-group-response-example
- key_count: 2
  name: Iot Device Defender Add Things To Thing Group Params Example
  slug: iot-device-defender-add-things-to-thing-group-params-example
- key_count: 0
  name: Iot Device Defender Aggregation Type Values Example
  slug: iot-device-defender-aggregation-type-values-example
- key_count: 2
  name: Iot Device Defender Alert Target Example
  slug: iot-device-defender-alert-target-example
- key_count: 3
  name: Iot Device Defender Associate Targets With Job Response Example
  slug: iot-device-defender-associate-targets-with-job-response-example
- key_count: 0
  name: Iot Device Defender Attach Security Profile Response Example
  slug: iot-device-defender-attach-security-profile-response-example
- key_count: 0
  name: Iot Device Defender Attach Thing Principal Response Example
  slug: iot-device-defender-attach-thing-principal-response-example
- key_count: 2
  name: Iot Device Defender Attribute Payload Example
  slug: iot-device-defender-attribute-payload-example
- key_count: 0
  name: Iot Device Defender Attributes Example
  slug: iot-device-defender-attributes-example
- key_count: 0
  name: Iot Device Defender Aws Job Abort Criteria List Example
  slug: iot-device-defender-aws-job-abort-criteria-list-example
- key_count: 3
  name: Iot Device Defender Aws Job Exponential Rollout Rate Example
  slug: iot-device-defender-aws-job-exponential-rollout-rate-example
- key_count: 5
  name: Iot Device Defender Behavior Example
  slug: iot-device-defender-behavior-example
- key_count: 0
  name: Iot Device Defender Cancel Audit Mitigation Actions Task Response Example
  slug: iot-device-defender-cancel-audit-mitigation-actions-task-response-example
- key_count: 0
  name: Iot Device Defender Cancel Audit Task Response Example
  slug: iot-device-defender-cancel-audit-task-response-example
- key_count: 0
  name: Iot Device Defender Cancel Detect Mitigation Actions Task Response Example
  slug: iot-device-defender-cancel-detect-mitigation-actions-task-response-example
- key_count: 3
  name: Iot Device Defender Cancel Job Response Example
  slug: iot-device-defender-cancel-job-response-example
- key_count: 0
  name: Iot Device Defender Clear Default Authorizer Response Example
  slug: iot-device-defender-clear-default-authorizer-response-example
- key_count: 0
  name: Iot Device Defender Confirm Topic Rule Destination Response Example
  slug: iot-device-defender-confirm-topic-rule-destination-response-example
- key_count: 0
  name: Iot Device Defender Create Audit Suppression Response Example
  slug: iot-device-defender-create-audit-suppression-response-example
- key_count: 2
  name: Iot Device Defender Create Authorizer Response Example
  slug: iot-device-defender-create-authorizer-response-example
- key_count: 3
  name: Iot Device Defender Create Billing Group Response Example
  slug: iot-device-defender-create-billing-group-response-example
- key_count: 3
  name: Iot Device Defender Create Certificate From Csr Response Example
  slug: iot-device-defender-create-certificate-from-csr-response-example
- key_count: 2
  name: Iot Device Defender Create Custom Metric Response Example
  slug: iot-device-defender-create-custom-metric-response-example
- key_count: 2
  name: Iot Device Defender Create Dimension Response Example
  slug: iot-device-defender-create-dimension-response-example
- key_count: 2
  name: Iot Device Defender Create Domain Configuration Response Example
  slug: iot-device-defender-create-domain-configuration-response-example
- key_count: 6
  name: Iot Device Defender Create Dynamic Thing Group Response Example
  slug: iot-device-defender-create-dynamic-thing-group-response-example
- key_count: 2
  name: Iot Device Defender Create Fleet Metric Response Example
  slug: iot-device-defender-create-fleet-metric-response-example
- key_count: 3
  name: Iot Device Defender Create Job Response Example
  slug: iot-device-defender-create-job-response-example
- key_count: 2
  name: Iot Device Defender Create Job Template Response Example
  slug: iot-device-defender-create-job-template-response-example
- key_count: 4
  name: Iot Device Defender Create Keys And Certificate Response Example
  slug: iot-device-defender-create-keys-and-certificate-response-example
- key_count: 2
  name: Iot Device Defender Create Mitigation Action Response Example
  slug: iot-device-defender-create-mitigation-action-response-example
- key_count: 5
  name: Iot Device Defender Create O T A Update Response Example
  slug: iot-device-defender-create-o-t-a-update-response-example
- key_count: 4
  name: Iot Device Defender Create Policy Response Example
  slug: iot-device-defender-create-policy-response-example
- key_count: 4
  name: Iot Device Defender Create Policy Version Response Example
  slug: iot-device-defender-create-policy-version-response-example
- key_count: 4
  name: Iot Device Defender Create Provisioning Claim Response Example
  slug: iot-device-defender-create-provisioning-claim-response-example
- key_count: 3
  name: Iot Device Defender Create Provisioning Template Response Example
  slug: iot-device-defender-create-provisioning-template-response-example
- key_count: 4
  name: Iot Device Defender Create Provisioning Template Version Response Example
  slug: iot-device-defender-create-provisioning-template-version-response-example
- key_count: 2
  name: Iot Device Defender Create Role Alias Response Example
  slug: iot-device-defender-create-role-alias-response-example
- key_count: 1
  name: Iot Device Defender Create Scheduled Audit Response Example
  slug: iot-device-defender-create-scheduled-audit-response-example
- key_count: 2
  name: Iot Device Defender Create Security Profile Response Example
  slug: iot-device-defender-create-security-profile-response-example
- key_count: 4
  name: Iot Device Defender Create Stream Response Example
  slug: iot-device-defender-create-stream-response-example
- key_count: 3
  name: Iot Device Defender Create Thing Group Response Example
  slug: iot-device-defender-create-thing-group-response-example
- key_count: 3
  name: Iot Device Defender Create Thing Response Example
  slug: iot-device-defender-create-thing-response-example
- key_count: 3
  name: Iot Device Defender Create Thing Type Response Example
  slug: iot-device-defender-create-thing-type-response-example
- key_count: 1
  name: Iot Device Defender Create Topic Rule Destination Response Example
  slug: iot-device-defender-create-topic-rule-destination-response-example
- key_count: 0
  name: Iot Device Defender Delete Account Audit Configuration Response Example
  slug: iot-device-defender-delete-account-audit-configuration-response-example
- key_count: 0
  name: Iot Device Defender Delete Audit Suppression Response Example
  slug: iot-device-defender-delete-audit-suppression-response-example
- key_count: 0
  name: Iot Device Defender Delete Authorizer Response Example
  slug: iot-device-defender-delete-authorizer-response-example
- key_count: 0
  name: Iot Device Defender Delete Billing Group Response Example
  slug: iot-device-defender-delete-billing-group-response-example
- key_count: 0
  name: Iot Device Defender Delete C A Certificate Response Example
  slug: iot-device-defender-delete-c-a-certificate-response-example
- key_count: 0
  name: Iot Device Defender Delete Custom Metric Response Example
  slug: iot-device-defender-delete-custom-metric-response-example
- key_count: 0
  name: Iot Device Defender Delete Dimension Response Example
  slug: iot-device-defender-delete-dimension-response-example
- key_count: 0
  name: Iot Device Defender Delete Domain Configuration Response Example
  slug: iot-device-defender-delete-domain-configuration-response-example
- key_count: 0
  name: Iot Device Defender Delete Dynamic Thing Group Response Example
  slug: iot-device-defender-delete-dynamic-thing-group-response-example
- key_count: 0
  name: Iot Device Defender Delete Mitigation Action Response Example
  slug: iot-device-defender-delete-mitigation-action-response-example
- key_count: 0
  name: Iot Device Defender Delete O T A Update Response Example
  slug: iot-device-defender-delete-o-t-a-update-response-example
- key_count: 0
  name: Iot Device Defender Delete Provisioning Template Response Example
  slug: iot-device-defender-delete-provisioning-template-response-example
- key_count: 0
  name: Iot Device Defender Delete Provisioning Template Version Response Example
  slug: iot-device-defender-delete-provisioning-template-version-response-example
- key_count: 0
  name: Iot Device Defender Delete Registration Code Response Example
  slug: iot-device-defender-delete-registration-code-response-example
- key_count: 0
  name: Iot Device Defender Delete Role Alias Response Example
  slug: iot-device-defender-delete-role-alias-response-example
- key_count: 0
  name: Iot Device Defender Delete Scheduled Audit Response Example
  slug: iot-device-defender-delete-scheduled-audit-response-example
- key_count: 0
  name: Iot Device Defender Delete Security Profile Response Example
  slug: iot-device-defender-delete-security-profile-response-example
- key_count: 0
  name: Iot Device Defender Delete Stream Response Example
  slug: iot-device-defender-delete-stream-response-example
- key_count: 0
  name: Iot Device Defender Delete Thing Group Response Example
  slug: iot-device-defender-delete-thing-group-response-example
- key_count: 0
  name: Iot Device Defender Delete Thing Response Example
  slug: iot-device-defender-delete-thing-response-example
- key_count: 0
  name: Iot Device Defender Delete Thing Type Response Example
  slug: iot-device-defender-delete-thing-type-response-example
- key_count: 0
  name: Iot Device Defender Delete Topic Rule Destination Response Example
  slug: iot-device-defender-delete-topic-rule-destination-response-example
- key_count: 0
  name: Iot Device Defender Deprecate Thing Type Response Example
  slug: iot-device-defender-deprecate-thing-type-response-example
- key_count: 3
  name: Iot Device Defender Describe Account Audit Configuration Response Example
  slug: iot-device-defender-describe-account-audit-configuration-response-example
- key_count: 1
  name: Iot Device Defender Describe Audit Finding Response Example
  slug: iot-device-defender-describe-audit-finding-response-example
- key_count: 7
  name: Iot Device Defender Describe Audit Mitigation Actions Task Response Example
  slug: iot-device-defender-describe-audit-mitigation-actions-task-response-example
- key_count: 5
  name: Iot Device Defender Describe Audit Suppression Response Example
  slug: iot-device-defender-describe-audit-suppression-response-example
- key_count: 6
  name: Iot Device Defender Describe Audit Task Response Example
  slug: iot-device-defender-describe-audit-task-response-example
- key_count: 1
  name: Iot Device Defender Describe Authorizer Response Example
  slug: iot-device-defender-describe-authorizer-response-example
- key_count: 6
  name: Iot Device Defender Describe Billing Group Response Example
  slug: iot-device-defender-describe-billing-group-response-example
- key_count: 2
  name: Iot Device Defender Describe C A Certificate Response Example
  slug: iot-device-defender-describe-c-a-certificate-response-example
- key_count: 1
  name: Iot Device Defender Describe Certificate Response Example
  slug: iot-device-defender-describe-certificate-response-example
- key_count: 6
  name: Iot Device Defender Describe Custom Metric Response Example
  slug: iot-device-defender-describe-custom-metric-response-example
- key_count: 1
  name: Iot Device Defender Describe Default Authorizer Response Example
  slug: iot-device-defender-describe-default-authorizer-response-example
- key_count: 1
  name: Iot Device Defender Describe Detect Mitigation Actions Task Response Example
  slug: iot-device-defender-describe-detect-mitigation-actions-task-response-example
- key_count: 6
  name: Iot Device Defender Describe Dimension Response Example
  slug: iot-device-defender-describe-dimension-response-example
- key_count: 9
  name: Iot Device Defender Describe Domain Configuration Response Example
  slug: iot-device-defender-describe-domain-configuration-response-example
- key_count: 1
  name: Iot Device Defender Describe Endpoint Response Example
  slug: iot-device-defender-describe-endpoint-response-example
- key_count: 3
  name: Iot Device Defender Describe Event Configurations Response Example
  slug: iot-device-defender-describe-event-configurations-response-example
- key_count: 13
  name: Iot Device Defender Describe Fleet Metric Response Example
  slug: iot-device-defender-describe-fleet-metric-response-example
- key_count: 3
  name: Iot Device Defender Describe Index Response Example
  slug: iot-device-defender-describe-index-response-example
- key_count: 1
  name: Iot Device Defender Describe Job Execution Response Example
  slug: iot-device-defender-describe-job-execution-response-example
- key_count: 2
  name: Iot Device Defender Describe Job Response Example
  slug: iot-device-defender-describe-job-response-example
- key_count: 12
  name: Iot Device Defender Describe Job Template Response Example
  slug: iot-device-defender-describe-job-template-response-example
- key_count: 7
  name: Iot Device Defender Describe Managed Job Template Response Example
  slug: iot-device-defender-describe-managed-job-template-response-example
- key_count: 8
  name: Iot Device Defender Describe Mitigation Action Response Example
  slug: iot-device-defender-describe-mitigation-action-response-example
- key_count: 11
  name: Iot Device Defender Describe Provisioning Template Response Example
  slug: iot-device-defender-describe-provisioning-template-response-example
- key_count: 4
  name: Iot Device Defender Describe Provisioning Template Version Response Example
  slug: iot-device-defender-describe-provisioning-template-version-response-example
- key_count: 1
  name: Iot Device Defender Describe Role Alias Response Example
  slug: iot-device-defender-describe-role-alias-response-example
- key_count: 6
  name: Iot Device Defender Describe Scheduled Audit Response Example
  slug: iot-device-defender-describe-scheduled-audit-response-example
- key_count: 10
  name: Iot Device Defender Describe Security Profile Response Example
  slug: iot-device-defender-describe-security-profile-response-example
- key_count: 1
  name: Iot Device Defender Describe Stream Response Example
  slug: iot-device-defender-describe-stream-response-example
- key_count: 10
  name: Iot Device Defender Describe Thing Group Response Example
  slug: iot-device-defender-describe-thing-group-response-example
- key_count: 12
  name: Iot Device Defender Describe Thing Registration Task Response Example
  slug: iot-device-defender-describe-thing-registration-task-response-example
- key_count: 8
  name: Iot Device Defender Describe Thing Response Example
  slug: iot-device-defender-describe-thing-response-example
- key_count: 5
  name: Iot Device Defender Describe Thing Type Response Example
  slug: iot-device-defender-describe-thing-type-response-example
- key_count: 0
  name: Iot Device Defender Detach Security Profile Response Example
  slug: iot-device-defender-detach-security-profile-response-example
- key_count: 0
  name: Iot Device Defender Detach Thing Principal Response Example
  slug: iot-device-defender-detach-thing-principal-response-example
- key_count: 2
  name: Iot Device Defender Enable Io T Logging Params Example
  slug: iot-device-defender-enable-io-t-logging-params-example
- key_count: 3
  name: Iot Device Defender Exponential Rollout Rate Example
  slug: iot-device-defender-exponential-rollout-rate-example
- key_count: 2
  name: Iot Device Defender Get Behavior Model Training Summaries Response Example
  slug: iot-device-defender-get-behavior-model-training-summaries-response-example
- key_count: 2
  name: Iot Device Defender Get Buckets Aggregation Response Example
  slug: iot-device-defender-get-buckets-aggregation-response-example
- key_count: 1
  name: Iot Device Defender Get Cardinality Response Example
  slug: iot-device-defender-get-cardinality-response-example
- key_count: 1
  name: Iot Device Defender Get Effective Policies Response Example
  slug: iot-device-defender-get-effective-policies-response-example
- key_count: 2
  name: Iot Device Defender Get Indexing Configuration Response Example
  slug: iot-device-defender-get-indexing-configuration-response-example
- key_count: 1
  name: Iot Device Defender Get Job Document Response Example
  slug: iot-device-defender-get-job-document-response-example
- key_count: 2
  name: Iot Device Defender Get Logging Options Response Example
  slug: iot-device-defender-get-logging-options-response-example
- key_count: 1
  name: Iot Device Defender Get O T A Update Response Example
  slug: iot-device-defender-get-o-t-a-update-response-example
- key_count: 1
  name: Iot Device Defender Get Percentiles Response Example
  slug: iot-device-defender-get-percentiles-response-example
- key_count: 7
  name: Iot Device Defender Get Policy Response Example
  slug: iot-device-defender-get-policy-response-example
- key_count: 8
  name: Iot Device Defender Get Policy Version Response Example
  slug: iot-device-defender-get-policy-version-response-example
- key_count: 1
  name: Iot Device Defender Get Registration Code Response Example
  slug: iot-device-defender-get-registration-code-response-example
- key_count: 1
  name: Iot Device Defender Get Statistics Response Example
  slug: iot-device-defender-get-statistics-response-example
- key_count: 1
  name: Iot Device Defender Get Topic Rule Destination Response Example
  slug: iot-device-defender-get-topic-rule-destination-response-example
- key_count: 2
  name: Iot Device Defender Get Topic Rule Response Example
  slug: iot-device-defender-get-topic-rule-response-example
- key_count: 3
  name: Iot Device Defender Get V2 Logging Options Response Example
  slug: iot-device-defender-get-v2-logging-options-response-example
- key_count: 1
  name: Iot Device Defender Http Url Destination Configuration Example
  slug: iot-device-defender-http-url-destination-configuration-example
- key_count: 3
  name: Iot Device Defender Issuer Certificate Identifier Example
  slug: iot-device-defender-issuer-certificate-identifier-example
- key_count: 2
  name: Iot Device Defender List Active Violations Response Example
  slug: iot-device-defender-list-active-violations-response-example
- key_count: 2
  name: Iot Device Defender List Attached Policies Response Example
  slug: iot-device-defender-list-attached-policies-response-example
- key_count: 2
  name: Iot Device Defender List Audit Findings Response Example
  slug: iot-device-defender-list-audit-findings-response-example
- key_count: 2
  name: Iot Device Defender List Audit Mitigation Actions Executions Response Example
  slug: iot-device-defender-list-audit-mitigation-actions-executions-response-example
- key_count: 2
  name: Iot Device Defender List Audit Mitigation Actions Tasks Response Example
  slug: iot-device-defender-list-audit-mitigation-actions-tasks-response-example
- key_count: 2
  name: Iot Device Defender List Audit Suppressions Response Example
  slug: iot-device-defender-list-audit-suppressions-response-example
- key_count: 2
  name: Iot Device Defender List Audit Tasks Response Example
  slug: iot-device-defender-list-audit-tasks-response-example
- key_count: 2
  name: Iot Device Defender List Authorizers Response Example
  slug: iot-device-defender-list-authorizers-response-example
- key_count: 2
  name: Iot Device Defender List Billing Groups Response Example
  slug: iot-device-defender-list-billing-groups-response-example
- key_count: 2
  name: Iot Device Defender List C A Certificates Response Example
  slug: iot-device-defender-list-c-a-certificates-response-example
- key_count: 2
  name: Iot Device Defender List Certificates By C A Response Example
  slug: iot-device-defender-list-certificates-by-c-a-response-example
- key_count: 2
  name: Iot Device Defender List Certificates Response Example
  slug: iot-device-defender-list-certificates-response-example
- key_count: 2
  name: Iot Device Defender List Custom Metrics Response Example
  slug: iot-device-defender-list-custom-metrics-response-example
- key_count: 2
  name: Iot Device Defender List Detect Mitigation Actions Executions Response Example
  slug: iot-device-defender-list-detect-mitigation-actions-executions-response-example
- key_count: 2
  name: Iot Device Defender List Detect Mitigation Actions Tasks Response Example
  slug: iot-device-defender-list-detect-mitigation-actions-tasks-response-example
- key_count: 2
  name: Iot Device Defender List Dimensions Response Example
  slug: iot-device-defender-list-dimensions-response-example
- key_count: 2
  name: Iot Device Defender List Domain Configurations Response Example
  slug: iot-device-defender-list-domain-configurations-response-example
- key_count: 2
  name: Iot Device Defender List Fleet Metrics Response Example
  slug: iot-device-defender-list-fleet-metrics-response-example
- key_count: 2
  name: Iot Device Defender List Indices Response Example
  slug: iot-device-defender-list-indices-response-example
- key_count: 2
  name: Iot Device Defender List Job Executions For Job Response Example
  slug: iot-device-defender-list-job-executions-for-job-response-example
- key_count: 2
  name: Iot Device Defender List Job Executions For Thing Response Example
  slug: iot-device-defender-list-job-executions-for-thing-response-example
- key_count: 2
  name: Iot Device Defender List Job Templates Response Example
  slug: iot-device-defender-list-job-templates-response-example
- key_count: 2
  name: Iot Device Defender List Jobs Response Example
  slug: iot-device-defender-list-jobs-response-example
- key_count: 2
  name: Iot Device Defender List Managed Job Templates Response Example
  slug: iot-device-defender-list-managed-job-templates-response-example
- key_count: 2
  name: Iot Device Defender List Metric Values Response Example
  slug: iot-device-defender-list-metric-values-response-example
- key_count: 2
  name: Iot Device Defender List Mitigation Actions Response Example
  slug: iot-device-defender-list-mitigation-actions-response-example
- key_count: 2
  name: Iot Device Defender List O T A Updates Response Example
  slug: iot-device-defender-list-o-t-a-updates-response-example
- key_count: 2
  name: Iot Device Defender List Outgoing Certificates Response Example
  slug: iot-device-defender-list-outgoing-certificates-response-example
- key_count: 2
  name: Iot Device Defender List Policies Response Example
  slug: iot-device-defender-list-policies-response-example
- key_count: 2
  name: Iot Device Defender List Policy Principals Response Example
  slug: iot-device-defender-list-policy-principals-response-example
- key_count: 1
  name: Iot Device Defender List Policy Versions Response Example
  slug: iot-device-defender-list-policy-versions-response-example
- key_count: 2
  name: Iot Device Defender List Principal Policies Response Example
  slug: iot-device-defender-list-principal-policies-response-example
- key_count: 2
  name: Iot Device Defender List Principal Things Response Example
  slug: iot-device-defender-list-principal-things-response-example
- key_count: 2
  name: Iot Device Defender List Provisioning Template Versions Response Example
  slug: iot-device-defender-list-provisioning-template-versions-response-example
- key_count: 2
  name: Iot Device Defender List Provisioning Templates Response Example
  slug: iot-device-defender-list-provisioning-templates-response-example
- key_count: 2
  name: Iot Device Defender List Related Resources For Audit Finding Response Example
  slug: iot-device-defender-list-related-resources-for-audit-finding-response-example
- key_count: 2
  name: Iot Device Defender List Role Aliases Response Example
  slug: iot-device-defender-list-role-aliases-response-example
- key_count: 2
  name: Iot Device Defender List Scheduled Audits Response Example
  slug: iot-device-defender-list-scheduled-audits-response-example
- key_count: 2
  name: Iot Device Defender List Security Profiles For Target Response Example
  slug: iot-device-defender-list-security-profiles-for-target-response-example
- key_count: 2
  name: Iot Device Defender List Security Profiles Response Example
  slug: iot-device-defender-list-security-profiles-response-example
- key_count: 2
  name: Iot Device Defender List Streams Response Example
  slug: iot-device-defender-list-streams-response-example
- key_count: 2
  name: Iot Device Defender List Tags For Resource Response Example
  slug: iot-device-defender-list-tags-for-resource-response-example
- key_count: 2
  name: Iot Device Defender List Targets For Policy Response Example
  slug: iot-device-defender-list-targets-for-policy-response-example
- key_count: 2
  name: Iot Device Defender List Targets For Security Profile Response Example
  slug: iot-device-defender-list-targets-for-security-profile-response-example
- key_count: 2
  name: Iot Device Defender List Thing Groups For Thing Response Example
  slug: iot-device-defender-list-thing-groups-for-thing-response-example
- key_count: 2
  name: Iot Device Defender List Thing Groups Response Example
  slug: iot-device-defender-list-thing-groups-response-example
- key_count: 2
  name: Iot Device Defender List Thing Principals Response Example
  slug: iot-device-defender-list-thing-principals-response-example
- key_count: 3
  name: Iot Device Defender List Thing Registration Task Reports Response Example
  slug: iot-device-defender-list-thing-registration-task-reports-response-example
- key_count: 2
  name: Iot Device Defender List Thing Registration Tasks Response Example
  slug: iot-device-defender-list-thing-registration-tasks-response-example
- key_count: 2
  name: Iot Device Defender List Thing Types Response Example
  slug: iot-device-defender-list-thing-types-response-example
- key_count: 2
  name: Iot Device Defender List Things In Billing Group Response Example
  slug: iot-device-defender-list-things-in-billing-group-response-example
- key_count: 2
  name: Iot Device Defender List Things In Thing Group Response Example
  slug: iot-device-defender-list-things-in-thing-group-response-example
- key_count: 2
  name: Iot Device Defender List Things Response Example
  slug: iot-device-defender-list-things-response-example
- key_count: 2
  name: Iot Device Defender List Topic Rule Destinations Response Example
  slug: iot-device-defender-list-topic-rule-destinations-response-example
- key_count: 2
  name: Iot Device Defender List Topic Rules Response Example
  slug: iot-device-defender-list-topic-rules-response-example
- key_count: 2
  name: Iot Device Defender Maintenance Window Example
  slug: iot-device-defender-maintenance-window-example
- key_count: 0
  name: Iot Device Defender Maintenance Windows Example
  slug: iot-device-defender-maintenance-windows-example
- key_count: 2
  name: Iot Device Defender Metric To Retain Example
  slug: iot-device-defender-metric-to-retain-example
- key_count: 6
  name: Iot Device Defender O T A Update File Example
  slug: iot-device-defender-o-t-a-update-file-example
- key_count: 2
  name: Iot Device Defender Policy Version Identifier Example
  slug: iot-device-defender-policy-version-identifier-example
- key_count: 1
  name: Iot Device Defender Publish Finding To Sns Params Example
  slug: iot-device-defender-publish-finding-to-sns-params-example
- key_count: 1
  name: Iot Device Defender Replace Default Policy Version Params Example
  slug: iot-device-defender-replace-default-policy-version-params-example
- key_count: 0
  name: Iot Device Defender Retry Criteria List Example
  slug: iot-device-defender-retry-criteria-list-example
- key_count: 0
  name: Iot Device Defender Searchable Attributes Example
  slug: iot-device-defender-searchable-attributes-example
- key_count: 2
  name: Iot Device Defender Stream File Example
  slug: iot-device-defender-stream-file-example
- key_count: 2
  name: Iot Device Defender Tag Example
  slug: iot-device-defender-tag-example
- key_count: 1
  name: Iot Device Defender Terms Aggregation Example
  slug: iot-device-defender-terms-aggregation-example
- key_count: 1
  name: Iot Device Defender Update C A Certificate Params Example
  slug: iot-device-defender-update-c-a-certificate-params-example
- key_count: 1
  name: Iot Device Defender Update Device Certificate Params Example
  slug: iot-device-defender-update-device-certificate-params-example
- key_count: 4
  name: Iot Device Defender Vpc Destination Configuration Example
  slug: iot-device-defender-vpc-destination-configuration-example
features:
- description: Continuously audit IoT configurations against security best practices.
  name: Configuration Audit
- description: Detect abnormal device behavior using machine learning models.
  name: ML Anomaly Detection
- description: Define expected behaviors for device metrics and receive alerts on violations.
  name: Security Profiles
- description: Automatically take actions to mitigate security violations.
  name: Automated Mitigation
finops:
- has_sources: true
  method: derived
  name: Amazon IoT Device Defender Finops
  primary_unit: 100k metric datapoints
  service_category: ''
  slug: amazon-iot-device-defender-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-iot-device-defender.png
integrations:
- description: Monitors all IoT Core device connections and policies.
  name: AWS IoT Core
- description: Sends security metrics and alerts to CloudWatch.
  name: Amazon CloudWatch
- description: Publishes IoT security findings to Security Hub.
  name: AWS Security Hub
json_schemas:
- name: ActionList
  property_count: 0
  slug: amazon-iot-device-defender-action-list
- name: Action
  property_count: 23
  slug: amazon-iot-device-defender-action
- name: AddThingsToThingGroupParams
  property_count: 2
  slug: amazon-iot-device-defender-add-things-to-thing-group-params
- name: AggregationTypeName
  property_count: 0
  slug: amazon-iot-device-defender-aggregation-type-name
- name: AggregationTypeValues
  property_count: 0
  slug: amazon-iot-device-defender-aggregation-type-values
- name: AlertTarget
  property_count: 2
  slug: amazon-iot-device-defender-alert-target
- name: AssociateTargetsWithJobResponse
  property_count: 3
  slug: amazon-iot-device-defender-associate-targets-with-job-response
- name: AttributePayload
  property_count: 2
  slug: amazon-iot-device-defender-attribute-payload
- name: AuditNotificationTarget
  property_count: 3
  slug: amazon-iot-device-defender-audit-notification-target
- name: AuthInfo
  property_count: 2
  slug: amazon-iot-device-defender-auth-info
- name: AwsIotSqlVersion
  property_count: 0
  slug: amazon-iot-device-defender-aws-iot-sql-version
- name: BehaviorName
  property_count: 0
  slug: amazon-iot-device-defender-behavior-name
- name: Behavior
  property_count: 5
  slug: amazon-iot-device-defender-behavior
- name: CancelJobResponse
  property_count: 3
  slug: amazon-iot-device-defender-cancel-job-response
- name: ClearDefaultAuthorizerResponse
  property_count: 0
  slug: amazon-iot-device-defender-clear-default-authorizer-response
- name: Configuration
  property_count: 1
  slug: amazon-iot-device-defender-configuration
- name: ConfirmTopicRuleDestinationResponse
  property_count: 0
  slug: amazon-iot-device-defender-confirm-topic-rule-destination-response
- name: CreateAuthorizerResponse
  property_count: 2
  slug: amazon-iot-device-defender-create-authorizer-response
- name: CreateBillingGroupResponse
  property_count: 3
  slug: amazon-iot-device-defender-create-billing-group-response
- name: CreateCertificateFromCsrResponse
  property_count: 3
  slug: amazon-iot-device-defender-create-certificate-from-csr-response
- name: CreateCustomMetricResponse
  property_count: 2
  slug: amazon-iot-device-defender-create-custom-metric-response
- name: CreateDimensionResponse
  property_count: 2
  slug: amazon-iot-device-defender-create-dimension-response
- name: CreateDynamicThingGroupResponse
  property_count: 6
  slug: amazon-iot-device-defender-create-dynamic-thing-group-response
- name: CreateFleetMetricResponse
  property_count: 2
  slug: amazon-iot-device-defender-create-fleet-metric-response
- name: CreateJobResponse
  property_count: 3
  slug: amazon-iot-device-defender-create-job-response
- name: CreateJobTemplateResponse
  property_count: 2
  slug: amazon-iot-device-defender-create-job-template-response
- name: CreateKeysAndCertificateResponse
  property_count: 4
  slug: amazon-iot-device-defender-create-keys-and-certificate-response
- name: CreatePolicyResponse
  property_count: 4
  slug: amazon-iot-device-defender-create-policy-response
- name: CreatePolicyVersionResponse
  property_count: 4
  slug: amazon-iot-device-defender-create-policy-version-response
- name: CreateProvisioningClaimResponse
  property_count: 4
  slug: amazon-iot-device-defender-create-provisioning-claim-response
- name: CreateProvisioningTemplateResponse
  property_count: 3
  slug: amazon-iot-device-defender-create-provisioning-template-response
- name: CreateProvisioningTemplateVersionResponse
  property_count: 4
  slug: amazon-iot-device-defender-create-provisioning-template-version-response
- name: CreateRoleAliasResponse
  property_count: 2
  slug: amazon-iot-device-defender-create-role-alias-response
- name: CreateStreamResponse
  property_count: 4
  slug: amazon-iot-device-defender-create-stream-response
- name: CreateThingGroupResponse
  property_count: 3
  slug: amazon-iot-device-defender-create-thing-group-response
- name: CreateThingResponse
  property_count: 3
  slug: amazon-iot-device-defender-create-thing-response
- name: CreateThingTypeResponse
  property_count: 3
  slug: amazon-iot-device-defender-create-thing-type-response
- name: CreateTopicRuleDestinationResponse
  property_count: 1
  slug: amazon-iot-device-defender-create-topic-rule-destination-response
- name: DeleteCACertificateResponse
  property_count: 0
  slug: amazon-iot-device-defender-delete-cacertificate-response
- name: DeleteCustomMetricResponse
  property_count: 0
  slug: amazon-iot-device-defender-delete-custom-metric-response
- name: DeleteDynamicThingGroupResponse
  property_count: 0
  slug: amazon-iot-device-defender-delete-dynamic-thing-group-response
- name: DeleteRoleAliasResponse
  property_count: 0
  slug: amazon-iot-device-defender-delete-role-alias-response
- name: DeleteThingTypeResponse
  property_count: 0
  slug: amazon-iot-device-defender-delete-thing-type-response
- name: DeleteTopicRuleDestinationResponse
  property_count: 0
  slug: amazon-iot-device-defender-delete-topic-rule-destination-response
- name: DeprecateThingTypeResponse
  property_count: 0
  slug: amazon-iot-device-defender-deprecate-thing-type-response
- name: DescribeAccountAuditConfigurationResponse
  property_count: 3
  slug: amazon-iot-device-defender-describe-account-audit-configuration-response
- name: DescribeAuditMitigationActionsTaskResponse
  property_count: 7
  slug: amazon-iot-device-defender-describe-audit-mitigation-actions-task-response
- name: DescribeAuditSuppressionResponse
  property_count: 5
  slug: amazon-iot-device-defender-describe-audit-suppression-response
- name: DescribeAuditTaskResponse
  property_count: 6
  slug: amazon-iot-device-defender-describe-audit-task-response
- name: DescribeAuthorizerResponse
  property_count: 1
  slug: amazon-iot-device-defender-describe-authorizer-response
- name: DescribeBillingGroupResponse
  property_count: 6
  slug: amazon-iot-device-defender-describe-billing-group-response
- name: DescribeCACertificateResponse
  property_count: 2
  slug: amazon-iot-device-defender-describe-cacertificate-response
- name: DescribeCertificateResponse
  property_count: 1
  slug: amazon-iot-device-defender-describe-certificate-response
- name: DescribeCustomMetricResponse
  property_count: 6
  slug: amazon-iot-device-defender-describe-custom-metric-response
- name: DescribeDefaultAuthorizerResponse
  property_count: 1
  slug: amazon-iot-device-defender-describe-default-authorizer-response
- name: DescribeDetectMitigationActionsTaskResponse
  property_count: 1
  slug: amazon-iot-device-defender-describe-detect-mitigation-actions-task-response
- name: DescribeDimensionResponse
  property_count: 6
  slug: amazon-iot-device-defender-describe-dimension-response
- name: DescribeDomainConfigurationResponse
  property_count: 9
  slug: amazon-iot-device-defender-describe-domain-configuration-response
- name: DescribeEndpointResponse
  property_count: 1
  slug: amazon-iot-device-defender-describe-endpoint-response
- name: DescribeEventConfigurationsResponse
  property_count: 3
  slug: amazon-iot-device-defender-describe-event-configurations-response
- name: DescribeFleetMetricResponse
  property_count: 13
  slug: amazon-iot-device-defender-describe-fleet-metric-response
- name: DescribeIndexResponse
  property_count: 3
  slug: amazon-iot-device-defender-describe-index-response
- name: DescribeJobTemplateResponse
  property_count: 12
  slug: amazon-iot-device-defender-describe-job-template-response
- name: DescribeManagedJobTemplateResponse
  property_count: 7
  slug: amazon-iot-device-defender-describe-managed-job-template-response
- name: DescribeMitigationActionResponse
  property_count: 8
  slug: amazon-iot-device-defender-describe-mitigation-action-response
- name: DescribeProvisioningTemplateResponse
  property_count: 11
  slug: amazon-iot-device-defender-describe-provisioning-template-response
- name: DescribeProvisioningTemplateVersionResponse
  property_count: 4
  slug: amazon-iot-device-defender-describe-provisioning-template-version-response
- name: DescribeRoleAliasResponse
  property_count: 1
  slug: amazon-iot-device-defender-describe-role-alias-response
- name: DescribeScheduledAuditResponse
  property_count: 6
  slug: amazon-iot-device-defender-describe-scheduled-audit-response
- name: DescribeSecurityProfileResponse
  property_count: 10
  slug: amazon-iot-device-defender-describe-security-profile-response
- name: DescribeStreamResponse
  property_count: 1
  slug: amazon-iot-device-defender-describe-stream-response
- name: DescribeThingGroupResponse
  property_count: 10
  slug: amazon-iot-device-defender-describe-thing-group-response
- name: DescribeThingRegistrationTaskResponse
  property_count: 12
  slug: amazon-iot-device-defender-describe-thing-registration-task-response
- name: DescribeThingResponse
  property_count: 8
  slug: amazon-iot-device-defender-describe-thing-response
- name: DescribeThingTypeResponse
  property_count: 5
  slug: amazon-iot-device-defender-describe-thing-type-response
- name: DeviceDefenderIndexingMode
  property_count: 0
  slug: amazon-iot-device-defender-device-defender-indexing-mode
- name: DimensionStringValue
  property_count: 0
  slug: amazon-iot-device-defender-dimension-string-value
- name: EnableIoTLoggingParams
  property_count: 2
  slug: amazon-iot-device-defender-enable-io-tlogging-params
- name: ExponentialRolloutRate
  property_count: 3
  slug: amazon-iot-device-defender-exponential-rollout-rate
- name: Fields
  property_count: 0
  slug: amazon-iot-device-defender-fields
- name: GetBehaviorModelTrainingSummariesResponse
  property_count: 2
  slug: amazon-iot-device-defender-get-behavior-model-training-summaries-response
- name: GetBucketsAggregationResponse
  property_count: 2
  slug: amazon-iot-device-defender-get-buckets-aggregation-response
- name: GetEffectivePoliciesResponse
  property_count: 1
  slug: amazon-iot-device-defender-get-effective-policies-response
- name: GetIndexingConfigurationResponse
  property_count: 2
  slug: amazon-iot-device-defender-get-indexing-configuration-response
- name: GetPolicyResponse
  property_count: 7
  slug: amazon-iot-device-defender-get-policy-response
- name: GetPolicyVersionResponse
  property_count: 8
  slug: amazon-iot-device-defender-get-policy-version-response
- name: GetRegistrationCodeResponse
  property_count: 1
  slug: amazon-iot-device-defender-get-registration-code-response
- name: GetStatisticsResponse
  property_count: 1
  slug: amazon-iot-device-defender-get-statistics-response
- name: GetTopicRuleDestinationResponse
  property_count: 1
  slug: amazon-iot-device-defender-get-topic-rule-destination-response
- name: GetTopicRuleResponse
  property_count: 2
  slug: amazon-iot-device-defender-get-topic-rule-response
- name: HttpHeaders
  property_count: 0
  slug: amazon-iot-device-defender-http-headers
- name: HttpUrlDestinationConfiguration
  property_count: 1
  slug: amazon-iot-device-defender-http-url-destination-configuration
- name: IndexingFilter
  property_count: 1
  slug: amazon-iot-device-defender-indexing-filter
- name: IsDisabled
  property_count: 0
  slug: amazon-iot-device-defender-is-disabled
- name: ListActiveViolationsResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-active-violations-response
- name: ListAttachedPoliciesResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-attached-policies-response
- name: ListAuthorizersResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-authorizers-response
- name: ListBillingGroupsResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-billing-groups-response
- name: ListCACertificatesResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-cacertificates-response
- name: ListCertificatesByCAResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-certificates-by-caresponse
- name: ListCertificatesResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-certificates-response
- name: ListCustomMetricsResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-custom-metrics-response
- name: ListDetectMitigationActionsExecutionsResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-detect-mitigation-actions-executions-response
- name: ListDetectMitigationActionsTasksResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-detect-mitigation-actions-tasks-response
- name: ListDimensionsResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-dimensions-response
- name: ListFleetMetricsResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-fleet-metrics-response
- name: ListIndicesResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-indices-response
- name: ListJobExecutionsForJobResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-job-executions-for-job-response
- name: ListJobExecutionsForThingResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-job-executions-for-thing-response
- name: ListJobTemplatesResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-job-templates-response
- name: ListManagedJobTemplatesResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-managed-job-templates-response
- name: ListMetricValuesResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-metric-values-response
- name: ListOutgoingCertificatesResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-outgoing-certificates-response
- name: ListPoliciesResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-policies-response
- name: ListPolicyPrincipalsResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-policy-principals-response
- name: ListPrincipalPoliciesResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-principal-policies-response
- name: ListPrincipalThingsResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-principal-things-response
- name: ListRoleAliasesResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-role-aliases-response
- name: ListSecurityProfilesForTargetResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-security-profiles-for-target-response
- name: ListSecurityProfilesResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-security-profiles-response
- name: ListStreamsResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-streams-response
- name: ListTagsForResourceResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-tags-for-resource-response
- name: ListTargetsForPolicyResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-targets-for-policy-response
- name: ListThingGroupsForThingResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-thing-groups-for-thing-response
- name: ListThingGroupsResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-thing-groups-response
- name: ListThingPrincipalsResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-thing-principals-response
- name: ListThingRegistrationTaskReportsResponse
  property_count: 3
  slug: amazon-iot-device-defender-list-thing-registration-task-reports-response
- name: ListThingRegistrationTasksResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-thing-registration-tasks-response
- name: ListThingTypesResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-thing-types-response
- name: ListThingsInBillingGroupResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-things-in-billing-group-response
- name: ListThingsInThingGroupResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-things-in-thing-group-response
- name: ListThingsResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-things-response
- name: ListTopicRuleDestinationsResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-topic-rule-destinations-response
- name: ListTopicRulesResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-topic-rules-response
- name: ListViolationEventsResponse
  property_count: 2
  slug: amazon-iot-device-defender-list-violation-events-response
- name: MaintenanceWindow
  property_count: 2
  slug: amazon-iot-device-defender-maintenance-window
- name: MetricToRetain
  property_count: 2
  slug: amazon-iot-device-defender-metric-to-retain
- name: PolicyName
  property_count: 0
  slug: amazon-iot-device-defender-policy-name
- name: PublishFindingToSnsParams
  property_count: 1
  slug: amazon-iot-device-defender-publish-finding-to-sns-params
- name: PutVerificationStateOnViolationResponse
  property_count: 0
  slug: amazon-iot-device-defender-put-verification-state-on-violation-response
- name: RegisterCACertificateResponse
  property_count: 2
  slug: amazon-iot-device-defender-register-cacertificate-response
- name: RegisterCertificateResponse
  property_count: 2
  slug: amazon-iot-device-defender-register-certificate-response
- name: RegisterCertificateWithoutCAResponse
  property_count: 2
  slug: amazon-iot-device-defender-register-certificate-without-caresponse
- name: SearchIndexResponse
  property_count: 3
  slug: amazon-iot-device-defender-search-index-response
- name: SetDefaultAuthorizerResponse
  property_count: 2
  slug: amazon-iot-device-defender-set-default-authorizer-response
- name: StartDetectMitigationActionsTaskResponse
  property_count: 1
  slug: amazon-iot-device-defender-start-detect-mitigation-actions-task-response
- name: StartThingRegistrationTaskResponse
  property_count: 1
  slug: amazon-iot-device-defender-start-thing-registration-task-response
- name: StopThingRegistrationTaskResponse
  property_count: 0
  slug: amazon-iot-device-defender-stop-thing-registration-task-response
- name: StreamFile
  property_count: 2
  slug: amazon-iot-device-defender-stream-file
- name: TagKey
  property_count: 0
  slug: amazon-iot-device-defender-tag-key
- name: TagResourceResponse
  property_count: 0
  slug: amazon-iot-device-defender-tag-resource-response
- name: Tag
  property_count: 2
  slug: amazon-iot-device-defender-tag
- name: TargetViolationIdsForDetectMitigationActions
  property_count: 0
  slug: amazon-iot-device-defender-target-violation-ids-for-detect-mitigation-actions
- name: TemplateBody
  property_count: 0
  slug: amazon-iot-device-defender-template-body
- name: TemplateName
  property_count: 0
  slug: amazon-iot-device-defender-template-name
- name: TermsAggregation
  property_count: 1
  slug: amazon-iot-device-defender-terms-aggregation
- name: TestAuthorizationResponse
  property_count: 1
  slug: amazon-iot-device-defender-test-authorization-response
- name: TestInvokeAuthorizerResponse
  property_count: 5
  slug: amazon-iot-device-defender-test-invoke-authorizer-response
- name: ThingConnectivityIndexingMode
  property_count: 0
  slug: amazon-iot-device-defender-thing-connectivity-indexing-mode
- name: ThingGroupDescription
  property_count: 0
  slug: amazon-iot-device-defender-thing-group-description
- name: ThingIndexingMode
  property_count: 0
  slug: amazon-iot-device-defender-thing-indexing-mode
- name: TransferCertificateResponse
  property_count: 1
  slug: amazon-iot-device-defender-transfer-certificate-response
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-iot-device-defender-untag-resource-response
- name: UpdateAuthorizerResponse
  property_count: 2
  slug: amazon-iot-device-defender-update-authorizer-response
- name: UpdateBillingGroupResponse
  property_count: 1
  slug: amazon-iot-device-defender-update-billing-group-response
- name: UpdateCACertificateParams
  property_count: 1
  slug: amazon-iot-device-defender-update-cacertificate-params
- name: UpdateCustomMetricResponse
  property_count: 6
  slug: amazon-iot-device-defender-update-custom-metric-response
- name: UpdateDeviceCertificateParams
  property_count: 1
  slug: amazon-iot-device-defender-update-device-certificate-params
- name: UpdateDimensionResponse
  property_count: 6
  slug: amazon-iot-device-defender-update-dimension-response
- name: UpdateDomainConfigurationResponse
  property_count: 2
  slug: amazon-iot-device-defender-update-domain-configuration-response
- name: UpdateDynamicThingGroupResponse
  property_count: 1
  slug: amazon-iot-device-defender-update-dynamic-thing-group-response
- name: UpdateEventConfigurationsResponse
  property_count: 0
  slug: amazon-iot-device-defender-update-event-configurations-response
- name: UpdateRoleAliasResponse
  property_count: 2
  slug: amazon-iot-device-defender-update-role-alias-response
- name: UpdateSecurityProfileResponse
  property_count: 10
  slug: amazon-iot-device-defender-update-security-profile-response
- name: UpdateStreamResponse
  property_count: 4
  slug: amazon-iot-device-defender-update-stream-response
- name: ValidateSecurityProfileBehaviorsResponse
  property_count: 2
  slug: amazon-iot-device-defender-validate-security-profile-behaviors-response
- name: VpcDestinationConfiguration
  property_count: 4
  slug: amazon-iot-device-defender-vpc-destination-configuration
- name: AbortCriteriaList
  property_count: 0
  slug: iot-device-defender-abort-criteria-list
- name: ActionList
  property_count: 0
  slug: iot-device-defender-action-list
- name: Action
  property_count: 23
  slug: iot-device-defender-action
- name: AddThingToBillingGroupResponse
  property_count: 0
  slug: iot-device-defender-add-thing-to-billing-group-response
- name: AddThingToThingGroupResponse
  property_count: 0
  slug: iot-device-defender-add-thing-to-thing-group-response
- name: AddThingsToThingGroupParams
  property_count: 2
  slug: iot-device-defender-add-things-to-thing-group-params
- name: AggregationTypeName
  property_count: 0
  slug: iot-device-defender-aggregation-type-name
- name: AggregationTypeValues
  property_count: 0
  slug: iot-device-defender-aggregation-type-values
- name: AlertTarget
  property_count: 2
  slug: iot-device-defender-alert-target
- name: AssociateTargetsWithJobResponse
  property_count: 3
  slug: iot-device-defender-associate-targets-with-job-response
- name: AttachSecurityProfileResponse
  property_count: 0
  slug: iot-device-defender-attach-security-profile-response
- name: AttachThingPrincipalResponse
  property_count: 0
  slug: iot-device-defender-attach-thing-principal-response
- name: AttributePayload
  property_count: 2
  slug: iot-device-defender-attribute-payload
- name: Attributes
  property_count: 0
  slug: iot-device-defender-attributes
- name: AwsJobAbortCriteriaList
  property_count: 0
  slug: iot-device-defender-aws-job-abort-criteria-list
- name: AwsJobExponentialRolloutRate
  property_count: 3
  slug: iot-device-defender-aws-job-exponential-rollout-rate
- name: Behavior
  property_count: 5
  slug: iot-device-defender-behavior
- name: CancelAuditMitigationActionsTaskResponse
  property_count: 0
  slug: iot-device-defender-cancel-audit-mitigation-actions-task-response
- name: CancelAuditTaskResponse
  property_count: 0
  slug: iot-device-defender-cancel-audit-task-response
- name: CancelDetectMitigationActionsTaskResponse
  property_count: 0
  slug: iot-device-defender-cancel-detect-mitigation-actions-task-response
- name: CancelJobResponse
  property_count: 3
  slug: iot-device-defender-cancel-job-response
- name: ClearDefaultAuthorizerResponse
  property_count: 0
  slug: iot-device-defender-clear-default-authorizer-response
- name: ConfirmTopicRuleDestinationResponse
  property_count: 0
  slug: iot-device-defender-confirm-topic-rule-destination-response
- name: CreateAuditSuppressionResponse
  property_count: 0
  slug: iot-device-defender-create-audit-suppression-response
- name: CreateAuthorizerResponse
  property_count: 2
  slug: iot-device-defender-create-authorizer-response
- name: CreateBillingGroupResponse
  property_count: 3
  slug: iot-device-defender-create-billing-group-response
- name: CreateCertificateFromCsrResponse
  property_count: 3
  slug: iot-device-defender-create-certificate-from-csr-response
- name: CreateCustomMetricResponse
  property_count: 2
  slug: iot-device-defender-create-custom-metric-response
- name: CreateDimensionResponse
  property_count: 2
  slug: iot-device-defender-create-dimension-response
- name: CreateDomainConfigurationResponse
  property_count: 2
  slug: iot-device-defender-create-domain-configuration-response
- name: CreateDynamicThingGroupResponse
  property_count: 6
  slug: iot-device-defender-create-dynamic-thing-group-response
- name: CreateFleetMetricResponse
  property_count: 2
  slug: iot-device-defender-create-fleet-metric-response
- name: CreateJobResponse
  property_count: 3
  slug: iot-device-defender-create-job-response
- name: CreateJobTemplateResponse
  property_count: 2
  slug: iot-device-defender-create-job-template-response
- name: CreateKeysAndCertificateResponse
  property_count: 4
  slug: iot-device-defender-create-keys-and-certificate-response
- name: CreateMitigationActionResponse
  property_count: 2
  slug: iot-device-defender-create-mitigation-action-response
- name: CreateOTAUpdateResponse
  property_count: 5
  slug: iot-device-defender-create-o-t-a-update-response
- name: CreatePolicyResponse
  property_count: 4
  slug: iot-device-defender-create-policy-response
- name: CreatePolicyVersionResponse
  property_count: 4
  slug: iot-device-defender-create-policy-version-response
- name: CreateProvisioningClaimResponse
  property_count: 4
  slug: iot-device-defender-create-provisioning-claim-response
- name: CreateProvisioningTemplateResponse
  property_count: 3
  slug: iot-device-defender-create-provisioning-template-response
- name: CreateProvisioningTemplateVersionResponse
  property_count: 4
  slug: iot-device-defender-create-provisioning-template-version-response
- name: CreateRoleAliasResponse
  property_count: 2
  slug: iot-device-defender-create-role-alias-response
- name: CreateScheduledAuditResponse
  property_count: 1
  slug: iot-device-defender-create-scheduled-audit-response
- name: CreateSecurityProfileResponse
  property_count: 2
  slug: iot-device-defender-create-security-profile-response
- name: CreateStreamResponse
  property_count: 4
  slug: iot-device-defender-create-stream-response
- name: CreateThingGroupResponse
  property_count: 3
  slug: iot-device-defender-create-thing-group-response
- name: CreateThingResponse
  property_count: 3
  slug: iot-device-defender-create-thing-response
- name: CreateThingTypeResponse
  property_count: 3
  slug: iot-device-defender-create-thing-type-response
- name: CreateTopicRuleDestinationResponse
  property_count: 1
  slug: iot-device-defender-create-topic-rule-destination-response
- name: DeleteAccountAuditConfigurationResponse
  property_count: 0
  slug: iot-device-defender-delete-account-audit-configuration-response
- name: DeleteAuditSuppressionResponse
  property_count: 0
  slug: iot-device-defender-delete-audit-suppression-response
- name: DeleteAuthorizerResponse
  property_count: 0
  slug: iot-device-defender-delete-authorizer-response
- name: DeleteBillingGroupResponse
  property_count: 0
  slug: iot-device-defender-delete-billing-group-response
- name: DeleteCACertificateResponse
  property_count: 0
  slug: iot-device-defender-delete-c-a-certificate-response
- name: DeleteCustomMetricResponse
  property_count: 0
  slug: iot-device-defender-delete-custom-metric-response
- name: DeleteDimensionResponse
  property_count: 0
  slug: iot-device-defender-delete-dimension-response
- name: DeleteDomainConfigurationResponse
  property_count: 0
  slug: iot-device-defender-delete-domain-configuration-response
- name: DeleteDynamicThingGroupResponse
  property_count: 0
  slug: iot-device-defender-delete-dynamic-thing-group-response
- name: DeleteMitigationActionResponse
  property_count: 0
  slug: iot-device-defender-delete-mitigation-action-response
- name: DeleteOTAUpdateResponse
  property_count: 0
  slug: iot-device-defender-delete-o-t-a-update-response
- name: DeleteProvisioningTemplateResponse
  property_count: 0
  slug: iot-device-defender-delete-provisioning-template-response
- name: DeleteProvisioningTemplateVersionResponse
  property_count: 0
  slug: iot-device-defender-delete-provisioning-template-version-response
- name: DeleteRegistrationCodeResponse
  property_count: 0
  slug: iot-device-defender-delete-registration-code-response
- name: DeleteRoleAliasResponse
  property_count: 0
  slug: iot-device-defender-delete-role-alias-response
- name: DeleteScheduledAuditResponse
  property_count: 0
  slug: iot-device-defender-delete-scheduled-audit-response
- name: DeleteSecurityProfileResponse
  property_count: 0
  slug: iot-device-defender-delete-security-profile-response
- name: DeleteStreamResponse
  property_count: 0
  slug: iot-device-defender-delete-stream-response
- name: DeleteThingGroupResponse
  property_count: 0
  slug: iot-device-defender-delete-thing-group-response
- name: DeleteThingResponse
  property_count: 0
  slug: iot-device-defender-delete-thing-response
- name: DeleteThingTypeResponse
  property_count: 0
  slug: iot-device-defender-delete-thing-type-response
- name: DeleteTopicRuleDestinationResponse
  property_count: 0
  slug: iot-device-defender-delete-topic-rule-destination-response
- name: DeprecateThingTypeResponse
  property_count: 0
  slug: iot-device-defender-deprecate-thing-type-response
- name: DescribeAccountAuditConfigurationResponse
  property_count: 3
  slug: iot-device-defender-describe-account-audit-configuration-response
- name: DescribeAuditFindingResponse
  property_count: 1
  slug: iot-device-defender-describe-audit-finding-response
- name: DescribeAuditMitigationActionsTaskResponse
  property_count: 7
  slug: iot-device-defender-describe-audit-mitigation-actions-task-response
- name: DescribeAuditSuppressionResponse
  property_count: 5
  slug: iot-device-defender-describe-audit-suppression-response
- name: DescribeAuditTaskResponse
  property_count: 6
  slug: iot-device-defender-describe-audit-task-response
- name: DescribeAuthorizerResponse
  property_count: 1
  slug: iot-device-defender-describe-authorizer-response
- name: DescribeBillingGroupResponse
  property_count: 6
  slug: iot-device-defender-describe-billing-group-response
- name: DescribeCACertificateResponse
  property_count: 2
  slug: iot-device-defender-describe-c-a-certificate-response
- name: DescribeCertificateResponse
  property_count: 1
  slug: iot-device-defender-describe-certificate-response
- name: DescribeCustomMetricResponse
  property_count: 6
  slug: iot-device-defender-describe-custom-metric-response
- name: DescribeDefaultAuthorizerResponse
  property_count: 1
  slug: iot-device-defender-describe-default-authorizer-response
- name: DescribeDetectMitigationActionsTaskResponse
  property_count: 1
  slug: iot-device-defender-describe-detect-mitigation-actions-task-response
- name: DescribeDimensionResponse
  property_count: 6
  slug: iot-device-defender-describe-dimension-response
- name: DescribeDomainConfigurationResponse
  property_count: 9
  slug: iot-device-defender-describe-domain-configuration-response
- name: DescribeEndpointResponse
  property_count: 1
  slug: iot-device-defender-describe-endpoint-response
- name: DescribeEventConfigurationsResponse
  property_count: 3
  slug: iot-device-defender-describe-event-configurations-response
- name: DescribeFleetMetricResponse
  property_count: 13
  slug: iot-device-defender-describe-fleet-metric-response
- name: DescribeIndexResponse
  property_count: 3
  slug: iot-device-defender-describe-index-response
- name: DescribeJobExecutionResponse
  property_count: 1
  slug: iot-device-defender-describe-job-execution-response
- name: DescribeJobResponse
  property_count: 2
  slug: iot-device-defender-describe-job-response
- name: DescribeJobTemplateResponse
  property_count: 12
  slug: iot-device-defender-describe-job-template-response
- name: DescribeManagedJobTemplateResponse
  property_count: 7
  slug: iot-device-defender-describe-managed-job-template-response
- name: DescribeMitigationActionResponse
  property_count: 8
  slug: iot-device-defender-describe-mitigation-action-response
- name: DescribeProvisioningTemplateResponse
  property_count: 11
  slug: iot-device-defender-describe-provisioning-template-response
- name: DescribeProvisioningTemplateVersionResponse
  property_count: 4
  slug: iot-device-defender-describe-provisioning-template-version-response
- name: DescribeRoleAliasResponse
  property_count: 1
  slug: iot-device-defender-describe-role-alias-response
- name: DescribeScheduledAuditResponse
  property_count: 6
  slug: iot-device-defender-describe-scheduled-audit-response
- name: DescribeSecurityProfileResponse
  property_count: 10
  slug: iot-device-defender-describe-security-profile-response
- name: DescribeStreamResponse
  property_count: 1
  slug: iot-device-defender-describe-stream-response
- name: DescribeThingGroupResponse
  property_count: 10
  slug: iot-device-defender-describe-thing-group-response
- name: DescribeThingRegistrationTaskResponse
  property_count: 12
  slug: iot-device-defender-describe-thing-registration-task-response
- name: DescribeThingResponse
  property_count: 8
  slug: iot-device-defender-describe-thing-response
- name: DescribeThingTypeResponse
  property_count: 5
  slug: iot-device-defender-describe-thing-type-response
- name: DetachSecurityProfileResponse
  property_count: 0
  slug: iot-device-defender-detach-security-profile-response
- name: DetachThingPrincipalResponse
  property_count: 0
  slug: iot-device-defender-detach-thing-principal-response
- name: EnableIoTLoggingParams
  property_count: 2
  slug: iot-device-defender-enable-io-t-logging-params
- name: ExponentialRolloutRate
  property_count: 3
  slug: iot-device-defender-exponential-rollout-rate
- name: GetBehaviorModelTrainingSummariesResponse
  property_count: 2
  slug: iot-device-defender-get-behavior-model-training-summaries-response
- name: GetBucketsAggregationResponse
  property_count: 2
  slug: iot-device-defender-get-buckets-aggregation-response
- name: GetCardinalityResponse
  property_count: 1
  slug: iot-device-defender-get-cardinality-response
- name: GetEffectivePoliciesResponse
  property_count: 1
  slug: iot-device-defender-get-effective-policies-response
- name: GetIndexingConfigurationResponse
  property_count: 2
  slug: iot-device-defender-get-indexing-configuration-response
- name: GetJobDocumentResponse
  property_count: 1
  slug: iot-device-defender-get-job-document-response
- name: GetLoggingOptionsResponse
  property_count: 2
  slug: iot-device-defender-get-logging-options-response
- name: GetOTAUpdateResponse
  property_count: 1
  slug: iot-device-defender-get-o-t-a-update-response
- name: GetPercentilesResponse
  property_count: 1
  slug: iot-device-defender-get-percentiles-response
- name: GetPolicyResponse
  property_count: 7
  slug: iot-device-defender-get-policy-response
- name: GetPolicyVersionResponse
  property_count: 8
  slug: iot-device-defender-get-policy-version-response
- name: GetRegistrationCodeResponse
  property_count: 1
  slug: iot-device-defender-get-registration-code-response
- name: GetStatisticsResponse
  property_count: 1
  slug: iot-device-defender-get-statistics-response
- name: GetTopicRuleDestinationResponse
  property_count: 1
  slug: iot-device-defender-get-topic-rule-destination-response
- name: GetTopicRuleResponse
  property_count: 2
  slug: iot-device-defender-get-topic-rule-response
- name: GetV2LoggingOptionsResponse
  property_count: 3
  slug: iot-device-defender-get-v2-logging-options-response
- name: HttpUrlDestinationConfiguration
  property_count: 1
  slug: iot-device-defender-http-url-destination-configuration
- name: IssuerCertificateIdentifier
  property_count: 3
  slug: iot-device-defender-issuer-certificate-identifier
- name: JobEndBehavior
  property_count: 0
  slug: iot-device-defender-job-end-behavior
- name: ListActiveViolationsResponse
  property_count: 2
  slug: iot-device-defender-list-active-violations-response
- name: ListAttachedPoliciesResponse
  property_count: 2
  slug: iot-device-defender-list-attached-policies-response
- name: ListAuditFindingsResponse
  property_count: 2
  slug: iot-device-defender-list-audit-findings-response
- name: ListAuditMitigationActionsExecutionsResponse
  property_count: 2
  slug: iot-device-defender-list-audit-mitigation-actions-executions-response
- name: ListAuditMitigationActionsTasksResponse
  property_count: 2
  slug: iot-device-defender-list-audit-mitigation-actions-tasks-response
- name: ListAuditSuppressionsResponse
  property_count: 2
  slug: iot-device-defender-list-audit-suppressions-response
- name: ListAuditTasksResponse
  property_count: 2
  slug: iot-device-defender-list-audit-tasks-response
- name: ListAuthorizersResponse
  property_count: 2
  slug: iot-device-defender-list-authorizers-response
- name: ListBillingGroupsResponse
  property_count: 2
  slug: iot-device-defender-list-billing-groups-response
- name: ListCACertificatesResponse
  property_count: 2
  slug: iot-device-defender-list-c-a-certificates-response
- name: ListCertificatesByCAResponse
  property_count: 2
  slug: iot-device-defender-list-certificates-by-c-a-response
- name: ListCertificatesResponse
  property_count: 2
  slug: iot-device-defender-list-certificates-response
- name: ListCustomMetricsResponse
  property_count: 2
  slug: iot-device-defender-list-custom-metrics-response
- name: ListDetectMitigationActionsExecutionsResponse
  property_count: 2
  slug: iot-device-defender-list-detect-mitigation-actions-executions-response
- name: ListDetectMitigationActionsTasksResponse
  property_count: 2
  slug: iot-device-defender-list-detect-mitigation-actions-tasks-response
- name: ListDimensionsResponse
  property_count: 2
  slug: iot-device-defender-list-dimensions-response
- name: ListDomainConfigurationsResponse
  property_count: 2
  slug: iot-device-defender-list-domain-configurations-response
- name: ListFleetMetricsResponse
  property_count: 2
  slug: iot-device-defender-list-fleet-metrics-response
- name: ListIndicesResponse
  property_count: 2
  slug: iot-device-defender-list-indices-response
- name: ListJobExecutionsForJobResponse
  property_count: 2
  slug: iot-device-defender-list-job-executions-for-job-response
- name: ListJobExecutionsForThingResponse
  property_count: 2
  slug: iot-device-defender-list-job-executions-for-thing-response
- name: ListJobTemplatesResponse
  property_count: 2
  slug: iot-device-defender-list-job-templates-response
- name: ListJobsResponse
  property_count: 2
  slug: iot-device-defender-list-jobs-response
- name: ListManagedJobTemplatesResponse
  property_count: 2
  slug: iot-device-defender-list-managed-job-templates-response
- name: ListMetricValuesResponse
  property_count: 2
  slug: iot-device-defender-list-metric-values-response
- name: ListMitigationActionsResponse
  property_count: 2
  slug: iot-device-defender-list-mitigation-actions-response
- name: ListOTAUpdatesResponse
  property_count: 2
  slug: iot-device-defender-list-o-t-a-updates-response
- name: ListOutgoingCertificatesResponse
  property_count: 2
  slug: iot-device-defender-list-outgoing-certificates-response
- name: ListPoliciesResponse
  property_count: 2
  slug: iot-device-defender-list-policies-response
- name: ListPolicyPrincipalsResponse
  property_count: 2
  slug: iot-device-defender-list-policy-principals-response
- name: ListPolicyVersionsResponse
  property_count: 1
  slug: iot-device-defender-list-policy-versions-response
- name: ListPrincipalPoliciesResponse
  property_count: 2
  slug: iot-device-defender-list-principal-policies-response
- name: ListPrincipalThingsResponse
  property_count: 2
  slug: iot-device-defender-list-principal-things-response
- name: ListProvisioningTemplateVersionsResponse
  property_count: 2
  slug: iot-device-defender-list-provisioning-template-versions-response
- name: ListProvisioningTemplatesResponse
  property_count: 2
  slug: iot-device-defender-list-provisioning-templates-response
- name: ListRelatedResourcesForAuditFindingResponse
  property_count: 2
  slug: iot-device-defender-list-related-resources-for-audit-finding-response
- name: ListRoleAliasesResponse
  property_count: 2
  slug: iot-device-defender-list-role-aliases-response
- name: ListScheduledAuditsResponse
  property_count: 2
  slug: iot-device-defender-list-scheduled-audits-response
- name: ListSecurityProfilesForTargetResponse
  property_count: 2
  slug: iot-device-defender-list-security-profiles-for-target-response
- name: ListSecurityProfilesResponse
  property_count: 2
  slug: iot-device-defender-list-security-profiles-response
- name: ListStreamsResponse
  property_count: 2
  slug: iot-device-defender-list-streams-response
- name: ListTagsForResourceResponse
  property_count: 2
  slug: iot-device-defender-list-tags-for-resource-response
- name: ListTargetsForPolicyResponse
  property_count: 2
  slug: iot-device-defender-list-targets-for-policy-response
- name: ListTargetsForSecurityProfileResponse
  property_count: 2
  slug: iot-device-defender-list-targets-for-security-profile-response
- name: ListThingGroupsForThingResponse
  property_count: 2
  slug: iot-device-defender-list-thing-groups-for-thing-response
- name: ListThingGroupsResponse
  property_count: 2
  slug: iot-device-defender-list-thing-groups-response
- name: ListThingPrincipalsResponse
  property_count: 2
  slug: iot-device-defender-list-thing-principals-response
- name: ListThingRegistrationTaskReportsResponse
  property_count: 3
  slug: iot-device-defender-list-thing-registration-task-reports-response
- name: ListThingRegistrationTasksResponse
  property_count: 2
  slug: iot-device-defender-list-thing-registration-tasks-response
- name: ListThingTypesResponse
  property_count: 2
  slug: iot-device-defender-list-thing-types-response
- name: ListThingsInBillingGroupResponse
  property_count: 2
  slug: iot-device-defender-list-things-in-billing-group-response
- name: ListThingsInThingGroupResponse
  property_count: 2
  slug: iot-device-defender-list-things-in-thing-group-response
- name: ListThingsResponse
  property_count: 2
  slug: iot-device-defender-list-things-response
- name: ListTopicRuleDestinationsResponse
  property_count: 2
  slug: iot-device-defender-list-topic-rule-destinations-response
- name: ListTopicRulesResponse
  property_count: 2
  slug: iot-device-defender-list-topic-rules-response
- name: MaintenanceWindow
  property_count: 2
  slug: iot-device-defender-maintenance-window
- name: MaintenanceWindows
  property_count: 0
  slug: iot-device-defender-maintenance-windows
- name: MetricToRetain
  property_count: 2
  slug: iot-device-defender-metric-to-retain
- name: OTAUpdateFile
  property_count: 6
  slug: iot-device-defender-o-t-a-update-file
- name: PolicyVersionIdentifier
  property_count: 2
  slug: iot-device-defender-policy-version-identifier
- name: Protocol
  property_count: 0
  slug: iot-device-defender-protocol
- name: PublishFindingToSnsParams
  property_count: 1
  slug: iot-device-defender-publish-finding-to-sns-params
- name: ReplaceDefaultPolicyVersionParams
  property_count: 1
  slug: iot-device-defender-replace-default-policy-version-params
- name: RetryCriteriaList
  property_count: 0
  slug: iot-device-defender-retry-criteria-list
- name: SearchableAttributes
  property_count: 0
  slug: iot-device-defender-searchable-attributes
- name: StreamFile
  property_count: 2
  slug: iot-device-defender-stream-file
- name: Tag
  property_count: 2
  slug: iot-device-defender-tag
- name: TermsAggregation
  property_count: 1
  slug: iot-device-defender-terms-aggregation
- name: UpdateCACertificateParams
  property_count: 1
  slug: iot-device-defender-update-c-a-certificate-params
- name: UpdateDeviceCertificateParams
  property_count: 1
  slug: iot-device-defender-update-device-certificate-params
- name: VpcDestinationConfiguration
  property_count: 4
  slug: iot-device-defender-vpc-destination-configuration
json_structures:
- name: Iot Device Defender Abort Criteria List Structure
  property_count: 0
  slug: iot-device-defender-abort-criteria-list-structure
- name: Iot Device Defender Action List Structure
  property_count: 0
  slug: iot-device-defender-action-list-structure
- name: Iot Device Defender Action Structure
  property_count: 23
  slug: iot-device-defender-action-structure
- name: Iot Device Defender Add Thing To Billing Group Response Structure
  property_count: 0
  slug: iot-device-defender-add-thing-to-billing-group-response-structure
- name: Iot Device Defender Add Thing To Thing Group Response Structure
  property_count: 0
  slug: iot-device-defender-add-thing-to-thing-group-response-structure
- name: Iot Device Defender Add Things To Thing Group Params Structure
  property_count: 2
  slug: iot-device-defender-add-things-to-thing-group-params-structure
- name: Iot Device Defender Aggregation Type Name Structure
  property_count: 0
  slug: iot-device-defender-aggregation-type-name-structure
- name: Iot Device Defender Aggregation Type Values Structure
  property_count: 0
  slug: iot-device-defender-aggregation-type-values-structure
- name: Iot Device Defender Alert Target Structure
  property_count: 2
  slug: iot-device-defender-alert-target-structure
- name: Iot Device Defender Associate Targets With Job Response Structure
  property_count: 3
  slug: iot-device-defender-associate-targets-with-job-response-structure
- name: Iot Device Defender Attach Security Profile Response Structure
  property_count: 0
  slug: iot-device-defender-attach-security-profile-response-structure
- name: Iot Device Defender Attach Thing Principal Response Structure
  property_count: 0
  slug: iot-device-defender-attach-thing-principal-response-structure
- name: Iot Device Defender Attribute Payload Structure
  property_count: 2
  slug: iot-device-defender-attribute-payload-structure
- name: Iot Device Defender Attributes Structure
  property_count: 0
  slug: iot-device-defender-attributes-structure
- name: Iot Device Defender Aws Job Abort Criteria List Structure
  property_count: 0
  slug: iot-device-defender-aws-job-abort-criteria-list-structure
- name: Iot Device Defender Aws Job Exponential Rollout Rate Structure
  property_count: 3
  slug: iot-device-defender-aws-job-exponential-rollout-rate-structure
- name: Iot Device Defender Behavior Structure
  property_count: 5
  slug: iot-device-defender-behavior-structure
- name: Iot Device Defender Cancel Audit Mitigation Actions Task Response Structure
  property_count: 0
  slug: iot-device-defender-cancel-audit-mitigation-actions-task-response-structure
- name: Iot Device Defender Cancel Audit Task Response Structure
  property_count: 0
  slug: iot-device-defender-cancel-audit-task-response-structure
- name: Iot Device Defender Cancel Detect Mitigation Actions Task Response Structure
  property_count: 0
  slug: iot-device-defender-cancel-detect-mitigation-actions-task-response-structure
- name: Iot Device Defender Cancel Job Response Structure
  property_count: 3
  slug: iot-device-defender-cancel-job-response-structure
- name: Iot Device Defender Clear Default Authorizer Response Structure
  property_count: 0
  slug: iot-device-defender-clear-default-authorizer-response-structure
- name: Iot Device Defender Confirm Topic Rule Destination Response Structure
  property_count: 0
  slug: iot-device-defender-confirm-topic-rule-destination-response-structure
- name: Iot Device Defender Create Audit Suppression Response Structure
  property_count: 0
  slug: iot-device-defender-create-audit-suppression-response-structure
- name: Iot Device Defender Create Authorizer Response Structure
  property_count: 2
  slug: iot-device-defender-create-authorizer-response-structure
- name: Iot Device Defender Create Billing Group Response Structure
  property_count: 3
  slug: iot-device-defender-create-billing-group-response-structure
- name: Iot Device Defender Create Certificate From Csr Response Structure
  property_count: 3
  slug: iot-device-defender-create-certificate-from-csr-response-structure
- name: Iot Device Defender Create Custom Metric Response Structure
  property_count: 2
  slug: iot-device-defender-create-custom-metric-response-structure
- name: Iot Device Defender Create Dimension Response Structure
  property_count: 2
  slug: iot-device-defender-create-dimension-response-structure
- name: Iot Device Defender Create Domain Configuration Response Structure
  property_count: 2
  slug: iot-device-defender-create-domain-configuration-response-structure
- name: Iot Device Defender Create Dynamic Thing Group Response Structure
  property_count: 6
  slug: iot-device-defender-create-dynamic-thing-group-response-structure
- name: Iot Device Defender Create Fleet Metric Response Structure
  property_count: 2
  slug: iot-device-defender-create-fleet-metric-response-structure
- name: Iot Device Defender Create Job Response Structure
  property_count: 3
  slug: iot-device-defender-create-job-response-structure
- name: Iot Device Defender Create Job Template Response Structure
  property_count: 2
  slug: iot-device-defender-create-job-template-response-structure
- name: Iot Device Defender Create Keys And Certificate Response Structure
  property_count: 4
  slug: iot-device-defender-create-keys-and-certificate-response-structure
- name: Iot Device Defender Create Mitigation Action Response Structure
  property_count: 2
  slug: iot-device-defender-create-mitigation-action-response-structure
- name: Iot Device Defender Create O T A Update Response Structure
  property_count: 5
  slug: iot-device-defender-create-o-t-a-update-response-structure
- name: Iot Device Defender Create Policy Response Structure
  property_count: 4
  slug: iot-device-defender-create-policy-response-structure
- name: Iot Device Defender Create Policy Version Response Structure
  property_count: 4
  slug: iot-device-defender-create-policy-version-response-structure
- name: Iot Device Defender Create Provisioning Claim Response Structure
  property_count: 4
  slug: iot-device-defender-create-provisioning-claim-response-structure
- name: Iot Device Defender Create Provisioning Template Response Structure
  property_count: 3
  slug: iot-device-defender-create-provisioning-template-response-structure
- name: Iot Device Defender Create Provisioning Template Version Response Structure
  property_count: 4
  slug: iot-device-defender-create-provisioning-template-version-response-structure
- name: Iot Device Defender Create Role Alias Response Structure
  property_count: 2
  slug: iot-device-defender-create-role-alias-response-structure
- name: Iot Device Defender Create Scheduled Audit Response Structure
  property_count: 1
  slug: iot-device-defender-create-scheduled-audit-response-structure
- name: Iot Device Defender Create Security Profile Response Structure
  property_count: 2
  slug: iot-device-defender-create-security-profile-response-structure
- name: Iot Device Defender Create Stream Response Structure
  property_count: 4
  slug: iot-device-defender-create-stream-response-structure
- name: Iot Device Defender Create Thing Group Response Structure
  property_count: 3
  slug: iot-device-defender-create-thing-group-response-structure
- name: Iot Device Defender Create Thing Response Structure
  property_count: 3
  slug: iot-device-defender-create-thing-response-structure
- name: Iot Device Defender Create Thing Type Response Structure
  property_count: 3
  slug: iot-device-defender-create-thing-type-response-structure
- name: Iot Device Defender Create Topic Rule Destination Response Structure
  property_count: 1
  slug: iot-device-defender-create-topic-rule-destination-response-structure
- name: Iot Device Defender Delete Account Audit Configuration Response Structure
  property_count: 0
  slug: iot-device-defender-delete-account-audit-configuration-response-structure
- name: Iot Device Defender Delete Audit Suppression Response Structure
  property_count: 0
  slug: iot-device-defender-delete-audit-suppression-response-structure
- name: Iot Device Defender Delete Authorizer Response Structure
  property_count: 0
  slug: iot-device-defender-delete-authorizer-response-structure
- name: Iot Device Defender Delete Billing Group Response Structure
  property_count: 0
  slug: iot-device-defender-delete-billing-group-response-structure
- name: Iot Device Defender Delete C A Certificate Response Structure
  property_count: 0
  slug: iot-device-defender-delete-c-a-certificate-response-structure
- name: Iot Device Defender Delete Custom Metric Response Structure
  property_count: 0
  slug: iot-device-defender-delete-custom-metric-response-structure
- name: Iot Device Defender Delete Dimension Response Structure
  property_count: 0
  slug: iot-device-defender-delete-dimension-response-structure
- name: Iot Device Defender Delete Domain Configuration Response Structure
  property_count: 0
  slug: iot-device-defender-delete-domain-configuration-response-structure
- name: Iot Device Defender Delete Dynamic Thing Group Response Structure
  property_count: 0
  slug: iot-device-defender-delete-dynamic-thing-group-response-structure
- name: Iot Device Defender Delete Mitigation Action Response Structure
  property_count: 0
  slug: iot-device-defender-delete-mitigation-action-response-structure
- name: Iot Device Defender Delete O T A Update Response Structure
  property_count: 0
  slug: iot-device-defender-delete-o-t-a-update-response-structure
- name: Iot Device Defender Delete Provisioning Template Response Structure
  property_count: 0
  slug: iot-device-defender-delete-provisioning-template-response-structure
- name: Iot Device Defender Delete Provisioning Template Version Response Structure
  property_count: 0
  slug: iot-device-defender-delete-provisioning-template-version-response-structure
- name: Iot Device Defender Delete Registration Code Response Structure
  property_count: 0
  slug: iot-device-defender-delete-registration-code-response-structure
- name: Iot Device Defender Delete Role Alias Response Structure
  property_count: 0
  slug: iot-device-defender-delete-role-alias-response-structure
- name: Iot Device Defender Delete Scheduled Audit Response Structure
  property_count: 0
  slug: iot-device-defender-delete-scheduled-audit-response-structure
- name: Iot Device Defender Delete Security Profile Response Structure
  property_count: 0
  slug: iot-device-defender-delete-security-profile-response-structure
- name: Iot Device Defender Delete Stream Response Structure
  property_count: 0
  slug: iot-device-defender-delete-stream-response-structure
- name: Iot Device Defender Delete Thing Group Response Structure
  property_count: 0
  slug: iot-device-defender-delete-thing-group-response-structure
- name: Iot Device Defender Delete Thing Response Structure
  property_count: 0
  slug: iot-device-defender-delete-thing-response-structure
- name: Iot Device Defender Delete Thing Type Response Structure
  property_count: 0
  slug: iot-device-defender-delete-thing-type-response-structure
- name: Iot Device Defender Delete Topic Rule Destination Response Structure
  property_count: 0
  slug: iot-device-defender-delete-topic-rule-destination-response-structure
- name: Iot Device Defender Deprecate Thing Type Response Structure
  property_count: 0
  slug: iot-device-defender-deprecate-thing-type-response-structure
- name: Iot Device Defender Describe Account Audit Configuration Response Structure
  property_count: 3
  slug: iot-device-defender-describe-account-audit-configuration-response-structure
- name: Iot Device Defender Describe Audit Finding Response Structure
  property_count: 1
  slug: iot-device-defender-describe-audit-finding-response-structure
- name: Iot Device Defender Describe Audit Mitigation Actions Task Response Structure
  property_count: 7
  slug: iot-device-defender-describe-audit-mitigation-actions-task-response-structure
- name: Iot Device Defender Describe Audit Suppression Response Structure
  property_count: 5
  slug: iot-device-defender-describe-audit-suppression-response-structure
- name: Iot Device Defender Describe Audit Task Response Structure
  property_count: 6
  slug: iot-device-defender-describe-audit-task-response-structure
- name: Iot Device Defender Describe Authorizer Response Structure
  property_count: 1
  slug: iot-device-defender-describe-authorizer-response-structure
- name: Iot Device Defender Describe Billing Group Response Structure
  property_count: 6
  slug: iot-device-defender-describe-billing-group-response-structure
- name: Iot Device Defender Describe C A Certificate Response Structure
  property_count: 2
  slug: iot-device-defender-describe-c-a-certificate-response-structure
- name: Iot Device Defender Describe Certificate Response Structure
  property_count: 1
  slug: iot-device-defender-describe-certificate-response-structure
- name: Iot Device Defender Describe Custom Metric Response Structure
  property_count: 6
  slug: iot-device-defender-describe-custom-metric-response-structure
- name: Iot Device Defender Describe Default Authorizer Response Structure
  property_count: 1
  slug: iot-device-defender-describe-default-authorizer-response-structure
- name: Iot Device Defender Describe Detect Mitigation Actions Task Response Structure
  property_count: 1
  slug: iot-device-defender-describe-detect-mitigation-actions-task-response-structure
- name: Iot Device Defender Describe Dimension Response Structure
  property_count: 6
  slug: iot-device-defender-describe-dimension-response-structure
- name: Iot Device Defender Describe Domain Configuration Response Structure
  property_count: 9
  slug: iot-device-defender-describe-domain-configuration-response-structure
- name: Iot Device Defender Describe Endpoint Response Structure
  property_count: 1
  slug: iot-device-defender-describe-endpoint-response-structure
- name: Iot Device Defender Describe Event Configurations Response Structure
  property_count: 3
  slug: iot-device-defender-describe-event-configurations-response-structure
- name: Iot Device Defender Describe Fleet Metric Response Structure
  property_count: 13
  slug: iot-device-defender-describe-fleet-metric-response-structure
- name: Iot Device Defender Describe Index Response Structure
  property_count: 3
  slug: iot-device-defender-describe-index-response-structure
- name: Iot Device Defender Describe Job Execution Response Structure
  property_count: 1
  slug: iot-device-defender-describe-job-execution-response-structure
- name: Iot Device Defender Describe Job Response Structure
  property_count: 2
  slug: iot-device-defender-describe-job-response-structure
- name: Iot Device Defender Describe Job Template Response Structure
  property_count: 12
  slug: iot-device-defender-describe-job-template-response-structure
- name: Iot Device Defender Describe Managed Job Template Response Structure
  property_count: 7
  slug: iot-device-defender-describe-managed-job-template-response-structure
- name: Iot Device Defender Describe Mitigation Action Response Structure
  property_count: 8
  slug: iot-device-defender-describe-mitigation-action-response-structure
- name: Iot Device Defender Describe Provisioning Template Response Structure
  property_count: 11
  slug: iot-device-defender-describe-provisioning-template-response-structure
- name: Iot Device Defender Describe Provisioning Template Version Response Structure
  property_count: 4
  slug: iot-device-defender-describe-provisioning-template-version-response-structure
- name: Iot Device Defender Describe Role Alias Response Structure
  property_count: 1
  slug: iot-device-defender-describe-role-alias-response-structure
- name: Iot Device Defender Describe Scheduled Audit Response Structure
  property_count: 6
  slug: iot-device-defender-describe-scheduled-audit-response-structure
- name: Iot Device Defender Describe Security Profile Response Structure
  property_count: 10
  slug: iot-device-defender-describe-security-profile-response-structure
- name: Iot Device Defender Describe Stream Response Structure
  property_count: 1
  slug: iot-device-defender-describe-stream-response-structure
- name: Iot Device Defender Describe Thing Group Response Structure
  property_count: 10
  slug: iot-device-defender-describe-thing-group-response-structure
- name: Iot Device Defender Describe Thing Registration Task Response Structure
  property_count: 12
  slug: iot-device-defender-describe-thing-registration-task-response-structure
- name: Iot Device Defender Describe Thing Response Structure
  property_count: 8
  slug: iot-device-defender-describe-thing-response-structure
- name: Iot Device Defender Describe Thing Type Response Structure
  property_count: 5
  slug: iot-device-defender-describe-thing-type-response-structure
- name: Iot Device Defender Detach Security Profile Response Structure
  property_count: 0
  slug: iot-device-defender-detach-security-profile-response-structure
- name: Iot Device Defender Detach Thing Principal Response Structure
  property_count: 0
  slug: iot-device-defender-detach-thing-principal-response-structure
- name: Iot Device Defender Enable Io T Logging Params Structure
  property_count: 2
  slug: iot-device-defender-enable-io-t-logging-params-structure
- name: Iot Device Defender Exponential Rollout Rate Structure
  property_count: 3
  slug: iot-device-defender-exponential-rollout-rate-structure
- name: Iot Device Defender Get Behavior Model Training Summaries Response Structure
  property_count: 2
  slug: iot-device-defender-get-behavior-model-training-summaries-response-structure
- name: Iot Device Defender Get Buckets Aggregation Response Structure
  property_count: 2
  slug: iot-device-defender-get-buckets-aggregation-response-structure
- name: Iot Device Defender Get Cardinality Response Structure
  property_count: 1
  slug: iot-device-defender-get-cardinality-response-structure
- name: Iot Device Defender Get Effective Policies Response Structure
  property_count: 1
  slug: iot-device-defender-get-effective-policies-response-structure
- name: Iot Device Defender Get Indexing Configuration Response Structure
  property_count: 2
  slug: iot-device-defender-get-indexing-configuration-response-structure
- name: Iot Device Defender Get Job Document Response Structure
  property_count: 1
  slug: iot-device-defender-get-job-document-response-structure
- name: Iot Device Defender Get Logging Options Response Structure
  property_count: 2
  slug: iot-device-defender-get-logging-options-response-structure
- name: Iot Device Defender Get O T A Update Response Structure
  property_count: 1
  slug: iot-device-defender-get-o-t-a-update-response-structure
- name: Iot Device Defender Get Percentiles Response Structure
  property_count: 1
  slug: iot-device-defender-get-percentiles-response-structure
- name: Iot Device Defender Get Policy Response Structure
  property_count: 7
  slug: iot-device-defender-get-policy-response-structure
- name: Iot Device Defender Get Policy Version Response Structure
  property_count: 8
  slug: iot-device-defender-get-policy-version-response-structure
- name: Iot Device Defender Get Registration Code Response Structure
  property_count: 1
  slug: iot-device-defender-get-registration-code-response-structure
- name: Iot Device Defender Get Statistics Response Structure
  property_count: 1
  slug: iot-device-defender-get-statistics-response-structure
- name: Iot Device Defender Get Topic Rule Destination Response Structure
  property_count: 1
  slug: iot-device-defender-get-topic-rule-destination-response-structure
- name: Iot Device Defender Get Topic Rule Response Structure
  property_count: 2
  slug: iot-device-defender-get-topic-rule-response-structure
- name: Iot Device Defender Get V2 Logging Options Response Structure
  property_count: 3
  slug: iot-device-defender-get-v2-logging-options-response-structure
- name: Iot Device Defender Http Url Destination Configuration Structure
  property_count: 1
  slug: iot-device-defender-http-url-destination-configuration-structure
- name: Iot Device Defender Issuer Certificate Identifier Structure
  property_count: 3
  slug: iot-device-defender-issuer-certificate-identifier-structure
- name: Iot Device Defender Job End Behavior Structure
  property_count: 0
  slug: iot-device-defender-job-end-behavior-structure
- name: Iot Device Defender List Active Violations Response Structure
  property_count: 2
  slug: iot-device-defender-list-active-violations-response-structure
- name: Iot Device Defender List Attached Policies Response Structure
  property_count: 2
  slug: iot-device-defender-list-attached-policies-response-structure
- name: Iot Device Defender List Audit Findings Response Structure
  property_count: 2
  slug: iot-device-defender-list-audit-findings-response-structure
- name: Iot Device Defender List Audit Mitigation Actions Executions Response Structure
  property_count: 2
  slug: iot-device-defender-list-audit-mitigation-actions-executions-response-structure
- name: Iot Device Defender List Audit Mitigation Actions Tasks Response Structure
  property_count: 2
  slug: iot-device-defender-list-audit-mitigation-actions-tasks-response-structure
- name: Iot Device Defender List Audit Suppressions Response Structure
  property_count: 2
  slug: iot-device-defender-list-audit-suppressions-response-structure
- name: Iot Device Defender List Audit Tasks Response Structure
  property_count: 2
  slug: iot-device-defender-list-audit-tasks-response-structure
- name: Iot Device Defender List Authorizers Response Structure
  property_count: 2
  slug: iot-device-defender-list-authorizers-response-structure
- name: Iot Device Defender List Billing Groups Response Structure
  property_count: 2
  slug: iot-device-defender-list-billing-groups-response-structure
- name: Iot Device Defender List C A Certificates Response Structure
  property_count: 2
  slug: iot-device-defender-list-c-a-certificates-response-structure
- name: Iot Device Defender List Certificates By C A Response Structure
  property_count: 2
  slug: iot-device-defender-list-certificates-by-c-a-response-structure
- name: Iot Device Defender List Certificates Response Structure
  property_count: 2
  slug: iot-device-defender-list-certificates-response-structure
- name: Iot Device Defender List Custom Metrics Response Structure
  property_count: 2
  slug: iot-device-defender-list-custom-metrics-response-structure
- name: Iot Device Defender List Detect Mitigation Actions Executions Response Structure
  property_count: 2
  slug: iot-device-defender-list-detect-mitigation-actions-executions-response-structure
- name: Iot Device Defender List Detect Mitigation Actions Tasks Response Structure
  property_count: 2
  slug: iot-device-defender-list-detect-mitigation-actions-tasks-response-structure
- name: Iot Device Defender List Dimensions Response Structure
  property_count: 2
  slug: iot-device-defender-list-dimensions-response-structure
- name: Iot Device Defender List Domain Configurations Response Structure
  property_count: 2
  slug: iot-device-defender-list-domain-configurations-response-structure
- name: Iot Device Defender List Fleet Metrics Response Structure
  property_count: 2
  slug: iot-device-defender-list-fleet-metrics-response-structure
- name: Iot Device Defender List Indices Response Structure
  property_count: 2
  slug: iot-device-defender-list-indices-response-structure
- name: Iot Device Defender List Job Executions For Job Response Structure
  property_count: 2
  slug: iot-device-defender-list-job-executions-for-job-response-structure
- name: Iot Device Defender List Job Executions For Thing Response Structure
  property_count: 2
  slug: iot-device-defender-list-job-executions-for-thing-response-structure
- name: Iot Device Defender List Job Templates Response Structure
  property_count: 2
  slug: iot-device-defender-list-job-templates-response-structure
- name: Iot Device Defender List Jobs Response Structure
  property_count: 2
  slug: iot-device-defender-list-jobs-response-structure
- name: Iot Device Defender List Managed Job Templates Response Structure
  property_count: 2
  slug: iot-device-defender-list-managed-job-templates-response-structure
- name: Iot Device Defender List Metric Values Response Structure
  property_count: 2
  slug: iot-device-defender-list-metric-values-response-structure
- name: Iot Device Defender List Mitigation Actions Response Structure
  property_count: 2
  slug: iot-device-defender-list-mitigation-actions-response-structure
- name: Iot Device Defender List O T A Updates Response Structure
  property_count: 2
  slug: iot-device-defender-list-o-t-a-updates-response-structure
- name: Iot Device Defender List Outgoing Certificates Response Structure
  property_count: 2
  slug: iot-device-defender-list-outgoing-certificates-response-structure
- name: Iot Device Defender List Policies Response Structure
  property_count: 2
  slug: iot-device-defender-list-policies-response-structure
- name: Iot Device Defender List Policy Principals Response Structure
  property_count: 2
  slug: iot-device-defender-list-policy-principals-response-structure
- name: Iot Device Defender List Policy Versions Response Structure
  property_count: 1
  slug: iot-device-defender-list-policy-versions-response-structure
- name: Iot Device Defender List Principal Policies Response Structure
  property_count: 2
  slug: iot-device-defender-list-principal-policies-response-structure
- name: Iot Device Defender List Principal Things Response Structure
  property_count: 2
  slug: iot-device-defender-list-principal-things-response-structure
- name: Iot Device Defender List Provisioning Template Versions Response Structure
  property_count: 2
  slug: iot-device-defender-list-provisioning-template-versions-response-structure
- name: Iot Device Defender List Provisioning Templates Response Structure
  property_count: 2
  slug: iot-device-defender-list-provisioning-templates-response-structure
- name: Iot Device Defender List Related Resources For Audit Finding Response Structure
  property_count: 2
  slug: iot-device-defender-list-related-resources-for-audit-finding-response-structure
- name: Iot Device Defender List Role Aliases Response Structure
  property_count: 2
  slug: iot-device-defender-list-role-aliases-response-structure
- name: Iot Device Defender List Scheduled Audits Response Structure
  property_count: 2
  slug: iot-device-defender-list-scheduled-audits-response-structure
- name: Iot Device Defender List Security Profiles For Target Response Structure
  property_count: 2
  slug: iot-device-defender-list-security-profiles-for-target-response-structure
- name: Iot Device Defender List Security Profiles Response Structure
  property_count: 2
  slug: iot-device-defender-list-security-profiles-response-structure
- name: Iot Device Defender List Streams Response Structure
  property_count: 2
  slug: iot-device-defender-list-streams-response-structure
- name: Iot Device Defender List Tags For Resource Response Structure
  property_count: 2
  slug: iot-device-defender-list-tags-for-resource-response-structure
- name: Iot Device Defender List Targets For Policy Response Structure
  property_count: 2
  slug: iot-device-defender-list-targets-for-policy-response-structure
- name: Iot Device Defender List Targets For Security Profile Response Structure
  property_count: 2
  slug: iot-device-defender-list-targets-for-security-profile-response-structure
- name: Iot Device Defender List Thing Groups For Thing Response Structure
  property_count: 2
  slug: iot-device-defender-list-thing-groups-for-thing-response-structure
- name: Iot Device Defender List Thing Groups Response Structure
  property_count: 2
  slug: iot-device-defender-list-thing-groups-response-structure
- name: Iot Device Defender List Thing Principals Response Structure
  property_count: 2
  slug: iot-device-defender-list-thing-principals-response-structure
- name: Iot Device Defender List Thing Registration Task Reports Response Structure
  property_count: 3
  slug: iot-device-defender-list-thing-registration-task-reports-response-structure
- name: Iot Device Defender List Thing Registration Tasks Response Structure
  property_count: 2
  slug: iot-device-defender-list-thing-registration-tasks-response-structure
- name: Iot Device Defender List Thing Types Response Structure
  property_count: 2
  slug: iot-device-defender-list-thing-types-response-structure
- name: Iot Device Defender List Things In Billing Group Response Structure
  property_count: 2
  slug: iot-device-defender-list-things-in-billing-group-response-structure
- name: Iot Device Defender List Things In Thing Group Response Structure
  property_count: 2
  slug: iot-device-defender-list-things-in-thing-group-response-structure
- name: Iot Device Defender List Things Response Structure
  property_count: 2
  slug: iot-device-defender-list-things-response-structure
- name: Iot Device Defender List Topic Rule Destinations Response Structure
  property_count: 2
  slug: iot-device-defender-list-topic-rule-destinations-response-structure
- name: Iot Device Defender List Topic Rules Response Structure
  property_count: 2
  slug: iot-device-defender-list-topic-rules-response-structure
- name: Iot Device Defender Maintenance Window Structure
  property_count: 2
  slug: iot-device-defender-maintenance-window-structure
- name: Iot Device Defender Maintenance Windows Structure
  property_count: 0
  slug: iot-device-defender-maintenance-windows-structure
- name: Iot Device Defender Metric To Retain Structure
  property_count: 2
  slug: iot-device-defender-metric-to-retain-structure
- name: Iot Device Defender O T A Update File Structure
  property_count: 6
  slug: iot-device-defender-o-t-a-update-file-structure
- name: Iot Device Defender Policy Version Identifier Structure
  property_count: 2
  slug: iot-device-defender-policy-version-identifier-structure
- name: Iot Device Defender Protocol Structure
  property_count: 0
  slug: iot-device-defender-protocol-structure
- name: Iot Device Defender Publish Finding To Sns Params Structure
  property_count: 1
  slug: iot-device-defender-publish-finding-to-sns-params-structure
- name: Iot Device Defender Replace Default Policy Version Params Structure
  property_count: 1
  slug: iot-device-defender-replace-default-policy-version-params-structure
- name: Iot Device Defender Retry Criteria List Structure
  property_count: 0
  slug: iot-device-defender-retry-criteria-list-structure
- name: Iot Device Defender Searchable Attributes Structure
  property_count: 0
  slug: iot-device-defender-searchable-attributes-structure
- name: Iot Device Defender Stream File Structure
  property_count: 2
  slug: iot-device-defender-stream-file-structure
- name: Iot Device Defender Tag Structure
  property_count: 2
  slug: iot-device-defender-tag-structure
- name: Iot Device Defender Terms Aggregation Structure
  property_count: 1
  slug: iot-device-defender-terms-aggregation-structure
- name: Iot Device Defender Update C A Certificate Params Structure
  property_count: 1
  slug: iot-device-defender-update-c-a-certificate-params-structure
- name: Iot Device Defender Update Device Certificate Params Structure
  property_count: 1
  slug: iot-device-defender-update-device-certificate-params-structure
- name: Iot Device Defender Vpc Destination Configuration Structure
  property_count: 4
  slug: iot-device-defender-vpc-destination-configuration-structure
jsonld:
- class_count: 102
  name: Amazon Iot Device Defender Context
  property_count: 266
  slug: amazon-iot-device-defender-context
layout: provider
modified: '2026-05-19'
name: Amazon IoT Device Defender
nav: Providers
network: true
overview: 'Amazon IoT Device Defender publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 66 APIs, including Accept Certificate Transfer API, Active Violations API, Attached Policies API, and 63 more. Tagged areas include Amazon Web Services, Compliance, IoT, Security, and Vulnerability Management.


  The Amazon IoT Device Defender catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon IoT Device Defender''s developer surface includes CLI, getting-started guide, pricing, authentication, developer portal, documentation, support, and 44 more developer resources.'
plans:
- name: Amazon IoT Device Defender Plans Pricing
  plan_count: 4
  slug: amazon-iot-device-defender-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 75
  name: Amazon IoT Device Defender Rate Limits
  slug: amazon-iot-device-defender-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon IoT Device Defender — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-iot-device-defender-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Amazon IoT Device Defender API Rules
  rule_count: 69
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 12
  slug: amazon-iot-device-defender-rules
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Amazon IoT Device Defender API Rules
  rule_count: 20
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 10
  slug: amazon-iot-device-defender-spectral-rules
score:
  band: exemplar
  composite: 73.5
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
    base: 70.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.53
  coverage:
    artifact_dirs: 42
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 72.9
    developer_ergonomics: 73.3
    discoverability: 85.7
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 73.5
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
screenshot: https://apis.io/screenshots/amazon-iot-device-defender/amazon-iot-device-defender-2026-06-20T171707.png
security:
- kind: authentication
  name: Amazon IoT Device Defender Authentication
  slug: amazon-iot-device-defender-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon IoT Device Defender Domain Security
  slug: amazon-iot-device-defender-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon IoT Device Defender Vulnerability Disclosure
  slug: amazon-iot-device-defender-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon IoT Device Defender Trust Center
  slug: amazon-iot-device-defender-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-iot-device-defender
tags:
- Amazon Web Services
- Compliance
- IoT
- Security
- Vulnerability Management
use_cases:
- description: Ensure IoT deployments meet security compliance requirements.
  name: IoT Compliance
- description: Detect compromised devices exhibiting abnormal communication patterns.
  name: Threat Detection
- description: Audit IoT policies and certificates against security best practices.
  name: Security Auditing
website: https://aws.amazon.com/iot-device-defender/
---
