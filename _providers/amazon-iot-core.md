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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 160
  human_in_the_loop: 2
  name: Amazon IoT Core Agentic Access
  operation_count: 301
  slug: amazon-iot-core-agentic-access
  summary_line: 301 operations · 160 acting · 2 human-in-the-loop
api_count: 90
apis:
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Accept Certificate Transfer API from Amazon IoT Core — 1 operation(s) for accept certificate transfer.
  name: Amazon IoT Core Accept Certificate Transfer API
  phrasing_intents:
  - id: AcceptCertificateTransfer
    intent: Accept a pending certificate transfer
    question: How do I accept a certificate transfer that is still pending?
  phrasing_ops: 1
  slug: amazon-iot-core-accept-certificate-transfer-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Active Violations API from Amazon IoT Core — 1 operation(s) for active violations.
  name: Amazon IoT Core Active Violations API
  phrasing_intents:
  - id: ListActiveViolations
    intent: List active IoT security profile violations
    question: Which devices are currently violating their security profile?
  phrasing_ops: 1
  slug: amazon-iot-core-active-violations-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Attached Policies API from Amazon IoT Core — 1 operation(s) for attached policies.
  name: Amazon IoT Core Attached Policies API
  phrasing_intents:
  - id: ListAttachedPolicies
    intent: List policies attached to a thing group
    question: Which AWS IoT Core policies are attached to a thing group?
  phrasing_ops: 1
  slug: amazon-iot-core-attached-policies-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Audit API from Amazon IoT Core — 19 operation(s) for audit.
  name: Amazon IoT Core Audit API
  phrasing_intents:
  - id: CreateAuditSuppression
    intent: Suppress an audit finding
    question: How do I suppress a Device Defender audit finding for a specific resource?
  - id: CreateScheduledAudit
    intent: Schedule a recurring audit
    question: How do I schedule a Device Defender audit to run every week?
  - id: DeleteScheduledAudit
    intent: Delete a scheduled audit
    question: How do I stop a scheduled audit from running?
  - id: DescribeScheduledAudit
    intent: Get a scheduled audit
    question: What checks and frequency does a scheduled audit run?
  - id: UpdateScheduledAudit
    intent: Change a scheduled audit
    question: How do I change which checks a scheduled audit runs?
  - id: DeleteAccountAuditConfiguration
    intent: Reset account audit settings
    question: How do I reset all Device Defender audit checks to their defaults?
  - id: DescribeAccountAuditConfiguration
    intent: Get account audit settings
    question: Which Device Defender audit checks are enabled for my account?
  - id: UpdateAccountAuditConfiguration
    intent: Change account audit settings
    question: How do I change which audit checks are enabled for my account?
  phrasing_ops: 25
  slug: amazon-iot-core-audit-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Authorizer API from Amazon IoT Core — 2 operation(s) for authorizer.
  name: Amazon IoT Core Authorizer API
  phrasing_intents:
  - id: CreateAuthorizer
    intent: Create a custom authorizer for IoT
    question: How do I register a Lambda function as an authorizer for my IoT devices?
  - id: DeleteAuthorizer
    intent: Delete an IoT custom authorizer
    question: How do I remove an IoT authorizer I no longer use?
  - id: DescribeAuthorizer
    intent: Get an IoT custom authorizer
    question: How do I check the Lambda function and signing keys of a custom authorizer?
  - id: UpdateAuthorizer
    intent: Update an IoT custom authorizer
    question: How do I change the Lambda function behind an existing IoT authorizer?
  - id: ListAuthorizers
    intent: List IoT custom authorizers
    question: Which custom authorizers are registered in my IoT account?
  - id: TestInvokeAuthorizer
    intent: Test a custom authorizer
    question: How do I debug a custom authorizer by simulating a device connection?
  phrasing_ops: 6
  slug: amazon-iot-core-authorizer-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Authorizers API from Amazon IoT Core — 1 operation(s) for authorizers.
  name: Amazon IoT Core Authorizers API
  phrasing_intents:
  - id: ListAuthorizers
    intent: List custom authorizers
    question: Which custom authorizers are registered in my account?
  phrasing_ops: 1
  slug: amazon-iot-core-authorizers-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Behavior Model Training API from Amazon IoT Core — 1 operation(s) for behavior model training.
  name: Amazon IoT Core Behavior Model Training API
  phrasing_intents:
  - id: GetBehaviorModelTrainingSummaries
    intent: Get ML detect model training status
    question: Has the ML detect model finished training for my security profile?
  phrasing_ops: 1
  slug: amazon-iot-core-behavior-model-training-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Billing Groups API from Amazon IoT Core — 5 operation(s) for billing groups.
  name: Amazon IoT Core Billing Groups API
  phrasing_intents:
  - id: AddThingToBillingGroup
    intent: Add a thing to a billing group
    question: How do I put a device into a billing group?
  - id: CreateBillingGroup
    intent: Create a billing group
    question: How do I create a billing group for my IoT devices?
  - id: DeleteBillingGroup
    intent: Delete a billing group
    question: How do I delete a billing group?
  - id: DescribeBillingGroup
    intent: Describe a billing group
    question: What properties does a billing group have?
  - id: UpdateBillingGroup
    intent: Update a billing group
    question: Can I change the properties of an existing billing group?
  - id: ListBillingGroups
    intent: List billing groups
    question: Which billing groups have I created?
  - id: RemoveThingFromBillingGroup
    intent: Remove a thing from a billing group
    question: How do I take a device out of a billing group?
  - id: ListThingsInBillingGroup
    intent: List the things in a billing group
    question: Which devices are in a particular billing group?
  phrasing_ops: 8
  slug: amazon-iot-core-billing-groups-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Cacertificate API from Amazon IoT Core — 2 operation(s) for cacertificate.
  name: Amazon IoT Core Cacertificate API
  phrasing_intents:
  - id: DeleteCACertificate
    intent: Delete a registered CA certificate
    question: How do I remove a CA certificate from IoT Core?
  - id: DescribeCACertificate
    intent: Get a registered CA certificate
    question: What status is a registered CA certificate in?
  - id: UpdateCACertificate
    intent: Update a registered CA certificate
    question: How do I change the status of a CA certificate I already registered?
  - id: RegisterCACertificate
    intent: Register a CA certificate
    question: How do I register a certificate authority certificate with IoT Core?
  phrasing_ops: 4
  slug: amazon-iot-core-cacertificate-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Cacertificates API from Amazon IoT Core — 1 operation(s) for cacertificates.
  name: Amazon IoT Core Cacertificates API
  phrasing_intents:
  - id: DeleteCACertificate
    intent: Delete a registered CA certificate
    question: How do I remove a CA certificate from IoT Core?
  - id: DescribeCACertificate
    intent: Get a registered CA certificate
    question: What status and settings does a CA certificate have registered in IoT Core?
  - id: UpdateCACertificate
    intent: Update a registered CA certificate
    question: How do I change the status of a CA certificate I already registered?
  - id: ListCACertificates
    intent: List registered CA certificates
    question: Which CA certificates are registered in my IoT Core account?
  - id: RegisterCACertificate
    intent: Register a CA certificate
    question: How do I register a certificate authority certificate with IoT Core?
  phrasing_ops: 5
  slug: amazon-iot-core-cacertificates-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Cancel Certificate Transfer API from Amazon IoT Core — 1 operation(s) for cancel certificate transfer.
  name: Amazon IoT Core Cancel Certificate Transfer API
  phrasing_intents:
  - id: CancelCertificateTransfer
    intent: Cancel a pending certificate transfer
    question: How do I stop a certificate transfer that hasn't been accepted yet?
  phrasing_ops: 1
  slug: amazon-iot-core-cancel-certificate-transfer-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Certificate API from Amazon IoT Core — 2 operation(s) for certificate.
  name: Amazon IoT Core Certificate API
  phrasing_intents:
  - id: RegisterCertificate
    intent: Register a certificate signed by a CA
    question: How do I register a device certificate that was signed by a certificate authority?
  - id: RegisterCertificateWithoutCA
    intent: Register a self-signed certificate
    question: How do I register a certificate that has no certificate authority?
  phrasing_ops: 2
  slug: amazon-iot-core-certificate-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Certificates API from Amazon IoT Core — 3 operation(s) for certificates.
  name: Amazon IoT Core Certificates API
  phrasing_intents:
  - id: CreateCertificateFromCsr
    intent: Create a certificate from a CSR
    question: How do I create an X.509 certificate from a certificate signing request?
  - id: ListCertificates
    intent: List X.509 certificates
    question: Which X.509 certificates are registered in my account?
  - id: DeleteCertificate
    intent: Delete a certificate
    question: Why can't I delete a certificate that is still active?
  - id: DescribeCertificate
    intent: Get a certificate's details
    question: What status and expiry does a given certificate have?
  - id: UpdateCertificate
    intent: Change a certificate's status
    question: How do I revoke a certificate so devices stop connecting?
  - id: RegisterCertificate
    intent: Register a certificate with a signing CA
    question: How do I register a device certificate when my CA signed it?
  - id: RegisterCertificateWithoutCA
    intent: Register a self-signed certificate
    question: How do I register a certificate that has no certificate authority?
  - id: AssociateWirelessGatewayWithCertificate
    intent: Attach a certificate to a gateway
    question: How do I attach a certificate to a wireless gateway?
  phrasing_ops: 10
  slug: amazon-iot-core-certificates-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Certificates By Ca API from Amazon IoT Core — 1 operation(s) for certificates by ca.
  name: Amazon IoT Core Certificates By Ca API
  phrasing_intents:
  - id: ListCertificatesByCA
    intent: List device certificates signed by a CA
    question: Which device certificates were signed by a given CA certificate?
  phrasing_ops: 1
  slug: amazon-iot-core-certificates-by-ca-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Certificates Out Going API from Amazon IoT Core — 1 operation(s) for certificates out going.
  name: Amazon IoT Core Certificates Out Going API
  phrasing_intents:
  - id: ListOutgoingCertificates
    intent: List certificates awaiting transfer acceptance
    question: Which certificates have been transferred but not yet accepted?
  phrasing_ops: 1
  slug: amazon-iot-core-certificates-out-going-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Confirmdestination API from Amazon IoT Core — 1 operation(s) for confirmdestination.
  name: Amazon IoT Core Confirmdestination API
  phrasing_intents:
  - id: ConfirmTopicRuleDestination
    intent: Confirm a topic rule destination
    question: How do I confirm a topic rule destination after receiving its confirmation message?
  phrasing_ops: 1
  slug: amazon-iot-core-confirmdestination-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Custom Metric API from Amazon IoT Core — 1 operation(s) for custom metric.
  name: Amazon IoT Core Custom Metric API
  phrasing_intents:
  - id: CreateCustomMetric
    intent: Create a Device Defender detect custom metric
    question: How do I define a custom metric my devices can publish to Device Defender detect?
  - id: DeleteCustomMetric
    intent: Delete a Device Defender detect custom metric
    question: How do I delete a custom metric I no longer use?
  - id: DescribeCustomMetric
    intent: Describe a Device Defender detect custom metric
    question: What type and display name does a custom metric have?
  - id: UpdateCustomMetric
    intent: Rename a Device Defender detect custom metric
    question: Can I change the display name of a custom metric?
  - id: ListCustomMetrics
    intent: List Device Defender detect custom metrics
    question: Which custom metrics have I defined for Device Defender detect?
  phrasing_ops: 5
  slug: amazon-iot-core-custom-metric-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Custom Metrics API from Amazon IoT Core — 1 operation(s) for custom metrics.
  name: Amazon IoT Core Custom Metrics API
  phrasing_intents:
  - id: ListCustomMetrics
    intent: List custom metrics for Device Defender detect
    question: Which custom metrics have I defined for IoT Device Defender detect?
  phrasing_ops: 1
  slug: amazon-iot-core-custom-metrics-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Default Authorizer API from Amazon IoT Core — 1 operation(s) for default authorizer.
  name: Amazon IoT Core Default Authorizer API
  phrasing_intents:
  - id: ClearDefaultAuthorizer
    intent: Clear the default authorizer
    question: How do I stop using a default authorizer?
  - id: DescribeDefaultAuthorizer
    intent: Describe the default authorizer
    question: Which authorizer is used by default for my IoT Core connections?
  - id: SetDefaultAuthorizer
    intent: Set the default authorizer
    question: How do I choose which authorizer runs when a client connects without one?
  phrasing_ops: 3
  slug: amazon-iot-core-default-authorizer-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Destinations API from Amazon IoT Core — 2 operation(s) for destinations.
  name: Amazon IoT Core Destinations API
  phrasing_intents:
  - id: CreateTopicRuleDestination
    intent: Create a topic rule destination
    question: How do I create a destination for IoT topic rules?
  - id: ListTopicRuleDestinations
    intent: List topic rule destinations
    question: Which topic rule destinations exist in my IoT account?
  - id: UpdateTopicRuleDestination
    intent: Update a topic rule destination
    question: Can I change the status of a topic rule destination?
  - id: DeleteTopicRuleDestination
    intent: Delete a topic rule destination by ARN
    question: Is there a way to delete a topic rule destination I no longer need?
  - id: GetTopicRuleDestination
    intent: Get a topic rule destination by ARN
    question: Where can I see the details of a topic rule destination by its ARN?
  - id: DeleteDestination
    intent: Delete a destination
    question: How do I delete a destination?
  - id: GetDestination
    intent: Get a destination
    question: What is configured on a destination?
  - id: UpdateDestination
    intent: Update a destination
    question: Can I change the role ARN on a destination?
  phrasing_ops: 8
  slug: amazon-iot-core-destinations-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Detect API from Amazon IoT Core — 4 operation(s) for detect.
  name: Amazon IoT Core Detect API
  phrasing_intents:
  - id: DescribeDetectMitigationActionsTask
    intent: Get a detect mitigation task
    question: What actions did a Device Defender ML Detect task take?
  - id: StartDetectMitigationActionsTask
    intent: Start a detect mitigation task
    question: How do I automatically apply mitigation actions to devices with unexpected behavior?
  - id: ListDetectMitigationActionsExecutions
    intent: List detect mitigation executions
    question: Which devices had a mitigation action applied?
  - id: ListDetectMitigationActionsTasks
    intent: List detect mitigation tasks
    question: What detect mitigation tasks ran between two dates?
  - id: CancelDetectMitigationActionsTask
    intent: Cancel a detect mitigation task
    question: How do I stop a detect mitigation task that is still running?
  phrasing_ops: 5
  slug: amazon-iot-core-detect-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Dimensions API from Amazon IoT Core — 2 operation(s) for dimensions.
  name: Amazon IoT Core Dimensions API
  phrasing_intents:
  - id: CreateDimension
    intent: Create a dimension for security profiles
    question: How do I create a dimension that limits a security profile metric?
  - id: DeleteDimension
    intent: Delete a dimension
    question: How do I remove a dimension I no longer use?
  - id: DescribeDimension
    intent: Get a security profile dimension
    question: What values does a given dimension cover?
  - id: UpdateDimension
    intent: Update a dimension's values
    question: Can I change the values of an existing dimension?
  - id: ListDimensions
    intent: List security profile dimensions
    question: Which dimensions are defined in my account?
  phrasing_ops: 5
  slug: amazon-iot-core-dimensions-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Dynamic Thing Groups API from Amazon IoT Core — 1 operation(s) for dynamic thing groups.
  name: Amazon IoT Core Dynamic Thing Groups API
  phrasing_intents:
  - id: CreateDynamicThingGroup
    intent: Create a dynamic thing group
    question: How do I group devices that match a search query?
  - id: DeleteDynamicThingGroup
    intent: Delete a dynamic thing group
    question: How do I remove a dynamic thing group?
  - id: UpdateDynamicThingGroup
    intent: Update a dynamic thing group
    question: Can I change the query of an existing dynamic thing group?
  phrasing_ops: 3
  slug: amazon-iot-core-dynamic-thing-groups-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Effective Policies API from Amazon IoT Core — 1 operation(s) for effective policies.
  name: Amazon IoT Core Effective Policies API
  phrasing_intents:
  - id: GetEffectivePolicies
    intent: See which policies apply to a device
    question: Which IoT policies actually apply to a device when it connects?
  phrasing_ops: 1
  slug: amazon-iot-core-effective-policies-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Endpoint API from Amazon IoT Core — 1 operation(s) for endpoint.
  name: Amazon IoT Core Endpoint API
  phrasing_intents:
  - id: DescribeEndpoint
    intent: Get the IoT Core endpoint
    question: What endpoint do I use to connect my devices to AWS IoT Core?
  phrasing_ops: 1
  slug: amazon-iot-core-endpoint-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Event Configurations API from Amazon IoT Core — 1 operation(s) for event configurations.
  name: Amazon IoT Core Event Configurations API
  phrasing_intents:
  - id: DescribeEventConfigurations
    intent: Describe event configurations
    question: What event configurations are set up for my IoT Events?
  - id: UpdateEventConfigurations
    intent: Update event configurations
    question: How do I change the global event configurations?
  - id: GetResourceEventConfiguration
    intent: Get a resource's event configuration
    question: Is a specific resource opted in to event messaging?
  - id: UpdateResourceEventConfiguration
    intent: Update a resource's event configuration
    question: How do I opt a single resource into event messaging?
  phrasing_ops: 4
  slug: amazon-iot-core-event-configurations-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Fleet Metric API from Amazon IoT Core — 1 operation(s) for fleet metric.
  name: Amazon IoT Core Fleet Metric API
  phrasing_intents:
  - id: CreateFleetMetric
    intent: Create a fleet metric
    question: How do I create a fleet metric that aggregates a search query over a period?
  - id: DeleteFleetMetric
    intent: Delete a fleet metric
    question: Can I delete a fleet metric I no longer need?
  - id: DescribeFleetMetric
    intent: Get a fleet metric definition
    question: What aggregation field and period does a given fleet metric use?
  - id: UpdateFleetMetric
    intent: Update a fleet metric
    question: Can I change the aggregation field of an existing fleet metric?
  - id: ListFleetMetrics
    intent: List fleet metrics
    question: Which fleet metrics have I defined?
  phrasing_ops: 5
  slug: amazon-iot-core-fleet-metric-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Fleet Metrics API from Amazon IoT Core — 1 operation(s) for fleet metrics.
  name: Amazon IoT Core Fleet Metrics API
  phrasing_intents:
  - id: ListFleetMetrics
    intent: List fleet metrics
    question: What fleet metrics are available for my IoT devices?
  phrasing_ops: 1
  slug: amazon-iot-core-fleet-metrics-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Indexing API from Amazon IoT Core — 1 operation(s) for indexing.
  name: Amazon IoT Core Indexing API
  phrasing_intents:
  - id: GetIndexingConfiguration
    intent: Get the thing indexing configuration
    question: What thing indexing configuration is my IoT Core account using?
  - id: UpdateIndexingConfiguration
    intent: Update the thing indexing configuration
    question: How do I change which thing types are indexed?
  phrasing_ops: 2
  slug: amazon-iot-core-indexing-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Indices API from Amazon IoT Core — 7 operation(s) for indices.
  name: Amazon IoT Core Indices API
  phrasing_intents:
  - id: DescribeIndex
    intent: Describe an IoT search index
    question: What is the schema of a search index in AWS IoT Core?
  - id: GetBucketsAggregation
    intent: Bucket IoT index data into ranges
    question: How do I group IoT index values into percentile buckets?
  - id: GetCardinality
    intent: Count unique values in an IoT index
    question: How many unique values match a query in an IoT index?
  - id: GetPercentiles
    intent: Get percentile groupings for IoT index values
    question: What value separates the lowest 25% of IoT index values from the rest?
  - id: GetStatistics
    intent: Get count, average and sum for IoT index values
    question: What is the average value of a field across all indexed IoT things?
  - id: ListIndices
    intent: List IoT search indices
    question: Which search indices exist in my IoT Core account?
  - id: SearchIndex
    intent: Search IoT Core device data
    question: Which IoT devices match a search query?
  phrasing_ops: 7
  slug: amazon-iot-core-indices-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Job Templates API from Amazon IoT Core — 2 operation(s) for job templates.
  name: Amazon IoT Core Job Templates API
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
    question: Which job templates exist in my account?
  phrasing_ops: 4
  slug: amazon-iot-core-job-templates-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Jobs API from Amazon IoT Core — 6 operation(s) for jobs.
  name: Amazon IoT Core Jobs API
  phrasing_intents:
  - id: CreateJob
    intent: Create an IoT job
    question: How do I send a firmware update to a group of devices?
  - id: DeleteJob
    intent: Delete an IoT job
    question: How do I delete a job and its executions?
  - id: DescribeJob
    intent: Describe an IoT job
    question: What is the status of a job I created for my devices?
  - id: UpdateJob
    intent: Update an IoT job
    question: Can I change the description or rollout settings of an existing job?
  - id: DescribeJobExecution
    intent: Describe a job execution on a device
    question: What is the status of a job execution on a specific device?
  - id: UpdateJobExecution
    intent: Update a job execution on a device
    question: How do I mark a job execution on a device as failed?
  - id: ListJobExecutionsForThing
    intent: List job executions for a device
    question: Which jobs are running on a particular device?
  - id: ListJobs
    intent: List IoT jobs
    question: What jobs are currently running across my fleet?
  phrasing_ops: 13
  slug: amazon-iot-core-jobs-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Keys And Certificate API from Amazon IoT Core — 1 operation(s) for keys and certificate.
  name: Amazon IoT Core Keys And Certificate API
  phrasing_intents:
  - id: CreateKeysAndCertificate
    intent: Create a certificate and key pair
    question: How do I get a certificate and private key for a device to connect to IoT Core?
  phrasing_ops: 1
  slug: amazon-iot-core-keys-and-certificate-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Managed Job Templates API from Amazon IoT Core — 2 operation(s) for managed job templates.
  name: Amazon IoT Core Managed Job Templates API
  phrasing_intents:
  - id: DescribeManagedJobTemplate
    intent: Get a managed job template
    question: What does a managed job template contain?
  - id: ListManagedJobTemplates
    intent: List managed job templates
    question: Which managed job templates exist?
  phrasing_ops: 2
  slug: amazon-iot-core-managed-job-templates-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Mitigationactions API from Amazon IoT Core — 2 operation(s) for mitigationactions.
  name: Amazon IoT Core Mitigationactions API
  phrasing_intents:
  - id: CreateMitigationAction
    intent: Define a mitigation action
    question: How do I define a new IoT security mitigation action?
  - id: DeleteMitigationAction
    intent: Delete a mitigation action
    question: How do I remove a mitigation action I no longer use?
  - id: DescribeMitigationAction
    intent: Get a defined mitigation action
    question: What does a specific IoT security mitigation action do?
  - id: UpdateMitigationAction
    intent: Update a mitigation action
    question: Can I change the role a mitigation action uses?
  - id: ListMitigationActions
    intent: List mitigation actions
    question: Which mitigation actions are defined in my account?
  phrasing_ops: 5
  slug: amazon-iot-core-mitigationactions-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Policies API from Amazon IoT Core — 4 operation(s) for policies.
  name: Amazon IoT Core Policies API
  phrasing_intents:
  - id: CreatePolicy
    intent: Create an IoT policy
    question: How do I create a new IoT policy with a JSON document?
  - id: DeletePolicy
    intent: Delete an IoT policy
    question: How do I delete an IoT policy?
  - id: GetPolicy
    intent: Get an IoT policy and its default version
    question: What does a given IoT policy allow, and which version is its default?
  - id: ListPolicies
    intent: List IoT policies
    question: Which IoT policies exist in my account?
  - id: CreatePolicyVersion
    intent: Create a new version of an IoT policy
    question: How do I add a new version to an existing IoT policy?
  - id: ListPolicyVersions
    intent: List versions of an IoT policy
    question: What versions exist for a given IoT policy?
  - id: DeletePolicyVersion
    intent: Delete a non-default IoT policy version
    question: How do I delete an old version of an IoT policy?
  - id: GetPolicyVersion
    intent: Get one version of an IoT policy
    question: What does a specific version of an IoT policy look like?
  phrasing_ops: 9
  slug: amazon-iot-core-policies-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Policy Targets API from Amazon IoT Core — 1 operation(s) for policy targets.
  name: Amazon IoT Core Policy Targets API
  phrasing_intents:
  - id: ListTargetsForPolicy
    intent: List the things a policy applies to
    question: Which things is a given IoT policy attached to?
  phrasing_ops: 1
  slug: amazon-iot-core-policy-targets-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Principal Policies API from Amazon IoT Core — 1 operation(s) for principal policies.
  name: Amazon IoT Core Principal Policies API
  phrasing_intents:
  - id: AttachPrincipalPolicy
    intent: Attach a policy to a principal (deprecated)
    question: How do I attach a policy to a certificate using the deprecated principal-policies endpoint?
  - id: DetachPrincipalPolicy
    intent: Detach a policy from a principal (deprecated)
    question: How do I detach a policy from a certificate with the deprecated principal-policies endpoint?
  - id: ListPrincipalPolicies
    intent: List policies on a principal (deprecated)
    question: Which policies are attached to a certificate using the deprecated principal-policies endpoint?
  phrasing_ops: 3
  slug: amazon-iot-core-principal-policies-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Principals API from Amazon IoT Core — 1 operation(s) for principals.
  name: Amazon IoT Core Principals API
  phrasing_intents:
  - id: AttachThingPrincipal
    intent: Attach a principal to a thing
    question: How do I attach a certificate to a thing?
  - id: DetachThingPrincipal
    intent: Detach a principal from a thing
    question: How do I detach a certificate from a thing?
  - id: ListThingPrincipals
    intent: List principals attached to a thing
    question: Which X.509 certificates or Cognito identities are attached to a thing?
  - id: ListPrincipalThings
    intent: List things a principal is attached to
    question: Which things is a given certificate attached to?
  - id: ListPrincipalThingsV2
    intent: List things associated with a principal
    question: Which IoT things is a given X.509 certificate or Cognito ID attached to?
  phrasing_ops: 5
  slug: amazon-iot-core-principals-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Provisioning Templates API from Amazon IoT Core — 5 operation(s) for provisioning templates.
  name: Amazon IoT Core Provisioning Templates API
  phrasing_intents:
  - id: CreateProvisioningTemplate
    intent: Create a fleet provisioning template
    question: How do I create a template that provisions new IoT devices?
  - id: ListProvisioningTemplates
    intent: List fleet provisioning templates
    question: Which fleet provisioning templates exist in my AWS account?
  - id: DeleteProvisioningTemplate
    intent: Delete a fleet provisioning template
    question: How do I delete a provisioning template I no longer need?
  - id: DescribeProvisioningTemplate
    intent: Get a fleet provisioning template
    question: What role and body does a provisioning template use?
  - id: UpdateProvisioningTemplate
    intent: Update a fleet provisioning template
    question: Can I change the role or description of an existing provisioning template?
  - id: CreateProvisioningTemplateVersion
    intent: Add a version to a provisioning template
    question: How do I add a new version to an existing fleet provisioning template?
  - id: ListProvisioningTemplateVersions
    intent: List versions of a provisioning template
    question: What versions exist for a fleet provisioning template?
  - id: DeleteProvisioningTemplateVersion
    intent: Delete a provisioning template version
    question: How do I remove an old version from a fleet provisioning template?
  phrasing_ops: 10
  slug: amazon-iot-core-provisioning-templates-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Registrationcode API from Amazon IoT Core — 1 operation(s) for registrationcode.
  name: Amazon IoT Core Registrationcode API
  phrasing_intents:
  - id: DeleteRegistrationCode
    intent: Delete a CA certificate registration code
    question: How do I delete a CA certificate registration code I no longer need?
  - id: GetRegistrationCode
    intent: Get a CA certificate registration code
    question: How do I get a registration code to register a CA certificate with IoT?
  phrasing_ops: 2
  slug: amazon-iot-core-registrationcode-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Reject Certificate Transfer API from Amazon IoT Core — 1 operation(s) for reject certificate transfer.
  name: Amazon IoT Core Reject Certificate Transfer API
  phrasing_intents:
  - id: RejectCertificateTransfer
    intent: Reject a pending certificate transfer
    question: Can I reject a certificate transfer I was offered?
  phrasing_ops: 1
  slug: amazon-iot-core-reject-certificate-transfer-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Role Aliases API from Amazon IoT Core — 2 operation(s) for role aliases.
  name: Amazon IoT Core Role Aliases API
  phrasing_intents:
  - id: CreateRoleAlias
    intent: Create an IoT role alias
    question: How do I let devices authenticate with a temporary role through an alias?
  - id: DeleteRoleAlias
    intent: Delete an IoT role alias
    question: How do I remove a role alias I no longer use?
  - id: DescribeRoleAlias
    intent: Describe an IoT role alias
    question: Which IAM role does a given role alias point to?
  - id: UpdateRoleAlias
    intent: Update an IoT role alias
    question: Can I change the IAM role a role alias points to?
  - id: ListRoleAliases
    intent: List IoT role aliases
    question: Which role aliases exist in my account?
  phrasing_ops: 5
  slug: amazon-iot-core-role-aliases-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Rules API from Amazon IoT Core — 4 operation(s) for rules.
  name: Amazon IoT Core Rules API
  phrasing_intents:
  - id: CreateTopicRule
    intent: Create an IoT topic rule
    question: How do I route messages from a topic to an action with SQL?
  - id: DeleteTopicRule
    intent: Delete an IoT topic rule
    question: Can I remove a topic rule I no longer need?
  - id: GetTopicRule
    intent: Get an IoT topic rule
    question: What SQL does a specific IoT topic rule use?
  - id: ReplaceTopicRule
    intent: Replace an IoT topic rule
    question: How do I change the SQL or actions of an existing rule?
  - id: ListTopicRules
    intent: List IoT topic rules
    question: Which IoT rules are currently disabled?
  - id: DisableTopicRule
    intent: Disable an IoT topic rule
    question: How do I stop a topic rule from running without deleting it?
  - id: EnableTopicRule
    intent: Enable an IoT topic rule
    question: How do I turn a disabled topic rule back on?
  phrasing_ops: 7
  slug: amazon-iot-core-rules-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Security Profile Behaviors API from Amazon IoT Core — 1 operation(s) for security profile behaviors.
  name: Amazon IoT Core Security Profile Behaviors API
  phrasing_intents:
  - id: ValidateSecurityProfileBehaviors
    intent: Validate a security profile's behaviors
    question: Can I check a security profile's behaviors for validity before saving it?
  phrasing_ops: 1
  slug: amazon-iot-core-security-profile-behaviors-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Security Profiles API from Amazon IoT Core — 4 operation(s) for security profiles.
  name: Amazon IoT Core Security Profiles API
  phrasing_intents:
  - id: CreateSecurityProfile
    intent: Create a Device Defender security profile
    question: How do I create a security profile that alerts when a device violates a behavior?
  - id: DeleteSecurityProfile
    intent: Delete a Device Defender security profile
    question: How do I delete a security profile I no longer use?
  - id: DescribeSecurityProfile
    intent: Get a Device Defender security profile
    question: What behaviors and alert targets does a Device Defender security profile define?
  - id: UpdateSecurityProfile
    intent: Update a Device Defender security profile
    question: How do I change the behaviors or alert targets on an existing security profile?
  - id: ListSecurityProfiles
    intent: List Device Defender security profiles
    question: Which Device Defender security profiles have I created?
  - id: AttachSecurityProfile
    intent: Attach a security profile to a thing group
    question: How do I attach a security profile to a thing group?
  - id: DetachSecurityProfile
    intent: Detach a security profile from a thing group
    question: How do I detach a security profile from a thing group?
  - id: ListTargetsForSecurityProfile
    intent: List thing groups a security profile is attached to
    question: Which thing groups is a given security profile attached to?
  phrasing_ops: 8
  slug: amazon-iot-core-security-profiles-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: Operations for managing device shadows
  name: Amazon IoT Core Shadows API
  phrasing_intents:
  - id: DeleteThingShadow
    intent: Delete a thing's shadow
    question: How do I remove the shadow from a thing?
  - id: GetThingShadow
    intent: Get a thing's shadow
    question: What does the current shadow of my IoT thing look like?
  - id: UpdateThingShadow
    intent: Update a thing's shadow
    question: How do I send a new reported state to my IoT thing?
  phrasing_ops: 3
  slug: amazon-iot-core-shadows-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Streams API from Amazon IoT Core — 2 operation(s) for streams.
  name: Amazon IoT Core Streams API
  phrasing_intents:
  - id: CreateStream
    intent: Create a stream for delivering large files over MQTT
    question: How do I stream large files from S3 to my devices over MQTT?
  - id: DeleteStream
    intent: Delete a file delivery stream
    question: How do I delete a stream I no longer need?
  - id: DescribeStream
    intent: Get details of a file delivery stream
    question: How do I see the files and role an IoT stream is using?
  - id: UpdateStream
    intent: Update a file delivery stream
    question: Can I change the description or role of an existing stream?
  - id: ListStreams
    intent: List file delivery streams
    question: Which streams exist in my account?
  phrasing_ops: 5
  slug: amazon-iot-core-streams-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon IoT Core — 1 operation(s) for tags.
  name: Amazon IoT Core Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on an IoT Core resource
    question: What tags are attached to an IoT Core thing or policy?
  - id: TagResource
    intent: Tag an IoT Core resource
    question: How do I add tags to an IoT Core thing or policy?
  - id: UntagResource
    intent: Remove tags from an IoT Core resource
    question: How do I remove tags from an IoT Core thing or policy?
  - id: ListTagsForResource
    intent: List tags on an IoT Device Advisor resource
    question: What tags are on an IoT Device Advisor suite definition or run?
  - id: TagResource
    intent: Tag an IoT Device Advisor resource
    question: How do I tag an IoT Device Advisor suite definition or run?
  - id: UntagResource
    intent: Remove tags from an IoT Device Advisor resource
    question: How do I remove tags from an IoT Device Advisor suite definition or run?
  - id: ListTagsForResource
    intent: List tags on a resource via the IoT Core JSON target
    question: Can I list tags on an IoT Core resource using the X-Amz-Target header?
  phrasing_ops: 7
  slug: amazon-iot-core-tags-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Target Policies API from Amazon IoT Core — 1 operation(s) for target policies.
  name: Amazon IoT Core Target Policies API
  phrasing_intents:
  - id: AttachPolicy
    intent: Attach a policy to a target
    question: How do I attach a policy to a certificate or thing group?
  - id: DetachPolicy
    intent: Detach a policy from a target
    question: How do I detach a policy from a certificate?
  phrasing_ops: 2
  slug: amazon-iot-core-target-policies-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Test Authorization API from Amazon IoT Core — 1 operation(s) for test authorization.
  name: Amazon IoT Core Test Authorization API
  phrasing_intents:
  - id: TestAuthorization
    intent: Test IoT authorization for a device
    question: Is my device allowed to publish or subscribe on an MQTT topic over IoT Core?
  phrasing_ops: 1
  slug: amazon-iot-core-test-authorization-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Thing Groups API from Amazon IoT Core — 6 operation(s) for thing groups.
  name: Amazon IoT Core Thing Groups API
  phrasing_intents:
  - id: AddThingToThingGroup
    intent: Add a thing to a thing group
    question: How do I put a device into a thing group?
  - id: CreateThingGroup
    intent: Create a thing group
    question: How do I create a thing group?
  - id: DeleteThingGroup
    intent: Delete a thing group
    question: How do I delete a thing group?
  - id: DescribeThingGroup
    intent: Describe a thing group
    question: What does a thing group contain?
  - id: UpdateThingGroup
    intent: Update a thing group's properties
    question: How do I change the properties of an existing thing group?
  - id: ListThingGroups
    intent: List thing groups
    question: Which thing groups exist in my account?
  - id: ListThingGroupsForThing
    intent: List thing groups a thing belongs to
    question: Which thing groups is a particular thing in?
  - id: RemoveThingFromThingGroup
    intent: Remove a thing from a thing group
    question: How do I take a device out of a thing group?
  phrasing_ops: 10
  slug: amazon-iot-core-thing-groups-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Thing Registration Tasks API from Amazon IoT Core — 4 operation(s) for thing registration tasks.
  name: Amazon IoT Core Thing Registration Tasks API
  phrasing_intents:
  - id: DescribeThingRegistrationTask
    intent: Get a bulk thing provisioning task
    question: How do I check the status of a bulk thing provisioning task?
  - id: ListThingRegistrationTasks
    intent: List bulk thing provisioning tasks
    question: Which bulk device provisioning tasks have I started?
  - id: StartThingRegistrationTask
    intent: Start a bulk thing provisioning task
    question: How do I provision many devices at once from an input file?
  - id: StopThingRegistrationTask
    intent: Cancel a bulk thing provisioning task
    question: Can I stop a bulk device provisioning task that is still running?
  - id: ListThingRegistrationTaskReports
    intent: Get reports from a provisioning task
    question: Where can I see the success and failure reports for a bulk registration task?
  phrasing_ops: 5
  slug: amazon-iot-core-thing-registration-tasks-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Thing Types API from Amazon IoT Core — 3 operation(s) for thing types.
  name: Amazon IoT Core Thing Types API
  phrasing_intents:
  - id: CreateThingType
    intent: Create a thing type
    question: How do I define a new thing type for my IoT devices?
  - id: DeleteThingType
    intent: Delete a thing type
    question: Can I delete a thing type that still has things using it?
  - id: DescribeThingType
    intent: Get a thing type's definition
    question: What properties does a thing type have?
  - id: UpdateThingType
    intent: Update a thing type's properties
    question: Can I change the properties of an existing thing type?
  - id: ListThingTypes
    intent: List thing types
    question: Which thing types exist in my account?
  - id: DeprecateThingType
    intent: Deprecate a thing type
    question: How do I stop new things from being created with a thing type?
  phrasing_ops: 6
  slug: amazon-iot-core-thing-types-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Things API from Amazon IoT Core — 9 operation(s) for things.
  name: Amazon IoT Core Things API
  phrasing_intents:
  - id: CreateThing
    intent: Create a thing in the registry
    question: How do I register a new device as a thing in IoT Core?
  - id: DeleteThing
    intent: Delete a thing
    question: How do I remove a thing from the registry?
  - id: DescribeThing
    intent: Get information about a thing
    question: What attributes and type does a particular thing have?
  - id: UpdateThing
    intent: Update a thing's attributes or type
    question: Can I change a thing's type or attributes after it's created?
  - id: ListJobExecutionsForJob
    intent: List job executions for a job
    question: Which devices have run a particular job?
  - id: ListThings
    intent: List things in the registry
    question: Which things are registered in my IoT Core registry?
  - id: RegisterThing
    intent: Provision a thing from a template
    question: How do I provision a new device into the registry using a provisioning template?
  - id: ListThingsInBillingGroup
    intent: List things in a billing group
    question: Which things belong to a given billing group?
  phrasing_ops: 21
  slug: amazon-iot-core-things-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Transfer Certificate API from Amazon IoT Core — 1 operation(s) for transfer certificate.
  name: Amazon IoT Core Transfer Certificate API
  phrasing_intents:
  - id: TransferCertificate
    intent: Transfer a certificate to another AWS account
    question: How do I transfer an IoT certificate to another AWS account?
  phrasing_ops: 1
  slug: amazon-iot-core-transfer-certificate-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Untag API from Amazon IoT Core — 1 operation(s) for untag.
  name: Amazon IoT Core Untag API
  phrasing_intents:
  - id: UntagResource
    intent: Remove tags from an IoT resource
    question: How do I remove metadata tags from an IoT Core thing or policy?
  phrasing_ops: 1
  slug: amazon-iot-core-untag-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Violations API from Amazon IoT Core — 1 operation(s) for violations.
  name: Amazon IoT Core Violations API
  phrasing_intents:
  - id: PutVerificationStateOnViolation
    intent: Verify a security violation
    question: How do I mark a detected security violation as verified?
  phrasing_ops: 1
  slug: amazon-iot-core-violations-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Metric Values API from Amazon IoT Core — 1 operation(s) for metric values.
  name: Amazon IoT Core Metric Values API
  phrasing_intents:
  - id: ListMetricValues
    intent: List metric values for a thing
    question: How do I see the values a thing reported for a security profile metric?
  phrasing_ops: 1
  slug: amazon-iot-core-metric-values-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Policy Principals API from Amazon IoT Core — 1 operation(s) for policy principals.
  name: Amazon IoT Core Policy Principals API
  phrasing_intents:
  - id: ListPolicyPrincipals
    intent: List principals attached to a policy
    question: Which principals are attached to a given policy?
  phrasing_ops: 1
  slug: amazon-iot-core-policy-principals-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Security Profiles For Target API from Amazon IoT Core — 1 operation(s) for security profiles for target.
  name: Amazon IoT Core Security Profiles For Target API
  phrasing_intents:
  - id: ListSecurityProfilesForTarget
    intent: List security profiles attached to a thing group
    question: Which Device Defender security profiles are attached to a thing group?
  phrasing_ops: 1
  slug: amazon-iot-core-security-profiles-for-target-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Violation Events API from Amazon IoT Core — 1 operation(s) for violation events.
  name: Amazon IoT Core Violation Events API
  phrasing_intents:
  - id: ListViolationEvents
    intent: List IoT security profile violations
    question: Which devices violated their security profiles last week?
  phrasing_ops: 1
  slug: amazon-iot-core-violation-events-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Certificate Providers API from Amazon IoT Core — 2 operation(s) for iot core certificate providers.
  name: Amazon IoT Core Iot Core Certificate Providers API
  phrasing_intents:
  - id: CreateCertificateProvider
    intent: Create a certificate provider
    question: How do I customize certificate signing for fleet provisioning with a Lambda function?
  - id: DeleteCertificateProvider
    intent: Delete a certificate provider
    question: What happens to fleet provisioning if I delete a certificate provider?
  - id: DescribeCertificateProvider
    intent: Describe an IoT certificate provider
    question: Which Lambda function is a certificate provider using to sign certificates?
  - id: UpdateCertificateProvider
    intent: Update a certificate provider
    question: Can I change the Lambda function a certificate provider uses?
  - id: ListCertificateProviders
    intent: List certificate providers
    question: Which certificate providers exist in my account?
  phrasing_ops: 5
  slug: amazon-iot-core-certificate-providers-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Command Executions API from Amazon IoT Core — 2 operation(s) for iot core command executions.
  name: Amazon IoT Core Iot Core Command Executions API
  phrasing_intents:
  - id: DeleteCommandExecution
    intent: Delete a finished command execution
    question: Can I remove a command execution from my account once it's done?
  - id: GetCommandExecution
    intent: Get one command execution on a device
    question: How do I see the result of a command I sent to a device?
  - id: ListCommandExecutions
    intent: List command executions on a device
    question: Which commands have been sent to a device and what state are they in?
  phrasing_ops: 3
  slug: amazon-iot-core-command-executions-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Commands API from Amazon IoT Core — 2 operation(s) for iot core commands.
  name: Amazon IoT Core Iot Core Commands API
  phrasing_intents:
  - id: CreateCommand
    intent: Create a reusable command for devices
    question: How do I create a command that can be sent to many devices at once?
  - id: DeleteCommand
    intent: Delete a command
    question: How do I delete a command I no longer send to devices?
  - id: GetCommand
    intent: Get an IoT command
    question: How do I see the details of a command I sent to devices?
  - id: UpdateCommand
    intent: Update a command or deprecate it
    question: How do I rename a command or mark it as deprecated?
  - id: ListCommands
    intent: List IoT commands
    question: Which commands have I created for my devices?
  phrasing_ops: 5
  slug: amazon-iot-core-commands-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Operations API from Amazon IoT Core — 13 operation(s) for iot core operations.
  name: Amazon IoT Core Iot Core Operations API
  phrasing_intents:
  - id: DeleteV2LoggingLevel
    intent: Remove a logging level for a resource
    question: How do I stop logging for a specific thing group?
  - id: ListV2LoggingLevels
    intent: List IoT Core logging levels
    question: What logging level is set for my IoT Core thing groups?
  - id: SetV2LoggingLevel
    intent: Set a logging level for a resource
    question: How do I turn on debug logging for my IoT Core thing groups?
  - id: GetV2LoggingOptions
    intent: Get IoT Core logging options
    question: Which event types does IoT Core's event-based logging support?
  - id: SetV2LoggingOptions
    intent: Set IoT Core logging options
    question: How do I change the default log level for my IoT Core account?
  - id: CloseTunnel
    intent: Close an IoT Secure Tunnel
    question: How do I close a secure tunnel and stop data transmission?
  - id: OpenTunnel
    intent: Open an IoT Secure Tunnel
    question: How do I create a new secure tunnel for my device?
  - id: AssociateSbomWithPackageVersion
    intent: Attach an SBOM to a package version
    question: How do I attach a software bill of materials to a package version?
  phrasing_ops: 52
  slug: amazon-iot-core-operations-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Packages API from Amazon IoT Core — 2 operation(s) for iot core packages.
  name: Amazon IoT Core Iot Core Packages API
  phrasing_intents:
  - id: CreatePackage
    intent: Create an IoT software package
    question: How do I create a new software package for my IoT fleet?
  - id: DeletePackage
    intent: Delete a package version
    question: How do I remove a version from a software package?
  - id: GetPackage
    intent: Get an IoT software package
    question: What does a specific IoT software package contain?
  - id: UpdatePackage
    intent: Update a software package
    question: How do I change the default version of an IoT software package?
  - id: ListPackages
    intent: List IoT software packages
    question: Which software packages exist in my account?
  phrasing_ops: 5
  slug: amazon-iot-core-packages-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Versions API from Amazon IoT Core — 2 operation(s) for iot core versions.
  name: Amazon IoT Core Iot Core Versions API
  phrasing_intents:
  - id: CreatePackageVersion
    intent: Create a version of a software package
    question: How do I add a new version to an IoT software package?
  - id: DeletePackageVersion
    intent: Delete a software package version
    question: How do I remove an old version from a software package?
  - id: GetPackageVersion
    intent: Get a software package version
    question: What does a specific version of a software package contain?
  - id: UpdatePackageVersion
    intent: Update a software package version
    question: Can I change the description or attributes of a package version?
  - id: CreatePolicyVersion
    intent: Create a version of an IoT policy
    question: How do I add a new version to an existing IoT policy?
  - id: ListPolicyVersions
    intent: List versions of an IoT policy
    question: Which versions exist for a given IoT policy?
  - id: CreateProvisioningTemplateVersion
    intent: Create a version of a provisioning template
    question: How do I add a new version to a fleet provisioning template?
  - id: ListProvisioningTemplateVersions
    intent: List versions of a provisioning template
    question: What versions of a fleet provisioning template exist?
  phrasing_ops: 14
  slug: amazon-iot-core-versions-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Data API from Amazon IoT Core — 2 operation(s) for iot core data.
  name: Amazon IoT Core Iot Core Data API
  phrasing_intents:
  - id: DeleteQueuedMessages
    intent: Clear downlink messages from a device
    question: How do I clear the downlink queue for a device?
  - id: ListQueuedMessages
    intent: List downlink messages queued for a device
    question: What messages are waiting to be sent to my LoRaWAN device?
  - id: SendDataToWirelessDevice
    intent: Send data to a wireless device
    question: How do I send an application data frame to a LoRaWAN device?
  - id: SendDataToMulticastGroup
    intent: Send data to a multicast group
    question: How do I send a message to every device in a multicast group?
  phrasing_ops: 4
  slug: amazon-iot-core-data-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Device Profiles API from Amazon IoT Core — 2 operation(s) for iot core device profiles.
  name: Amazon IoT Core Iot Core Device Profiles API
  phrasing_intents:
  - id: CreateDeviceProfile
    intent: Create a device profile
    question: How do I create a device profile for a LoRaWAN device?
  - id: ListDeviceProfiles
    intent: List device profiles
    question: Which device profiles are registered to my account?
  - id: DeleteDeviceProfile
    intent: Delete a device profile
    question: How do I delete a device profile?
  - id: GetDeviceProfile
    intent: Get a device profile
    question: What settings does a particular device profile have?
  phrasing_ops: 4
  slug: amazon-iot-core-device-profiles-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Fuota Tasks API from Amazon IoT Core — 2 operation(s) for iot core fuota tasks.
  name: Amazon IoT Core Iot Core Fuota Tasks API
  phrasing_intents:
  - id: CreateFuotaTask
    intent: Create a FUOTA task
    question: How do I push a new firmware image over the air to my devices?
  - id: ListFuotaTasks
    intent: List over-the-air firmware update tasks
    question: Which FUOTA tasks are registered to my account?
  - id: DeleteFuotaTask
    intent: Delete a FUOTA task
    question: Can I delete a FUOTA task I no longer need?
  - id: GetFuotaTask
    intent: Get a FUOTA task
    question: What firmware image and role does a particular FUOTA task use?
  - id: StartFuotaTask
    intent: Start a FUOTA task
    question: How do I kick off an over-the-air firmware update task?
  - id: UpdateFuotaTask
    intent: Update a FUOTA task
    question: Can I change the firmware image on a FUOTA task after creating it?
  phrasing_ops: 6
  slug: amazon-iot-core-fuota-tasks-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Log Levels API from Amazon IoT Core — 2 operation(s) for iot core log levels.
  name: Amazon IoT Core Iot Core Log Levels API
  phrasing_intents:
  - id: GetLogLevelsByResourceTypes
    intent: Get default and per-resource log levels
    question: What log level is set for wireless devices across my account?
  - id: ResetAllResourceLogLevels
    intent: Reset all resource log level overrides
    question: How do I clear every log level override I set?
  - id: UpdateLogLevelsByResourceTypes
    intent: Set default and per-resource log levels
    question: How do I raise the log level for all wireless devices?
  - id: GetResourceLogLevel
    intent: Get a resource's log level override
    question: What log level override is set for a specific wireless device?
  - id: PutResourceLogLevel
    intent: Set a resource's log level override
    question: How do I turn up logging for one wireless gateway?
  - id: ResetResourceLogLevel
    intent: Remove a resource's log level override
    question: How do I remove the log level override on one device?
  phrasing_ops: 6
  slug: amazon-iot-core-log-levels-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Multicast Groups API from Amazon IoT Core — 4 operation(s) for iot core multicast groups.
  name: Amazon IoT Core Iot Core Multicast Groups API
  phrasing_intents:
  - id: AssociateMulticastGroupWithFuotaTask
    intent: Associate a multicast group with a FUOTA task
    question: How do I send a multicast session to a FUOTA task?
  - id: CreateMulticastGroup
    intent: Create a multicast group
    question: How do I create a multicast group for a multicast session?
  - id: ListMulticastGroups
    intent: List multicast groups
    question: Which multicast groups exist in my account?
  - id: DeleteMulticastGroup
    intent: Delete a multicast group
    question: Can I delete a multicast group that is still in use by a FUOTA task?
  - id: GetMulticastGroup
    intent: Get a multicast group
    question: What LoRaWAN settings does a multicast group have?
  - id: UpdateMulticastGroup
    intent: Update a multicast group
    question: Can I change the description of an existing multicast group?
  - id: DisassociateMulticastGroupFromFuotaTask
    intent: Disassociate a multicast group from a FUOTA task
    question: How do I stop a multicast session from a FUOTA task?
  - id: ListMulticastGroupsByFuotaTask
    intent: List multicast groups attached to a FUOTA task
    question: Which multicast groups are attached to a FUOTA task?
  phrasing_ops: 8
  slug: amazon-iot-core-multicast-groups-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Network Analyzer Configurations API from Amazon IoT Core — 2 operation(s) for iot core network analyzer configurations.
  name: Amazon IoT Core Iot Core Network Analyzer Configurations API
  phrasing_intents:
  - id: CreateNetworkAnalyzerConfiguration
    intent: Create a network analyzer configuration
    question: How do I start tracing network traffic for my wireless devices?
  - id: ListNetworkAnalyzerConfigurations
    intent: List network analyzer configurations
    question: Which network analyzer configurations exist for my LoRaWAN network?
  - id: DeleteNetworkAnalyzerConfiguration
    intent: Delete a network analyzer configuration
    question: How do I stop tracing for a network analyzer configuration?
  - id: GetNetworkAnalyzerConfiguration
    intent: Get a network analyzer configuration
    question: What trace content does a specific network analyzer configuration use?
  - id: UpdateNetworkAnalyzerConfiguration
    intent: Update a network analyzer configuration
    question: How do I add wireless devices to an existing network analyzer configuration?
  phrasing_ops: 5
  slug: amazon-iot-core-network-analyzer-configurations-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Partner Accounts API from Amazon IoT Core — 2 operation(s) for iot core partner accounts.
  name: Amazon IoT Core Iot Core Partner Accounts API
  phrasing_intents:
  - id: AssociateAwsAccountWithPartnerAccount
    intent: Link a partner account to my AWS account
    question: How do I associate a partner account with my AWS account?
  - id: ListPartnerAccounts
    intent: List partner accounts
    question: Which partner accounts are linked to my AWS account?
  - id: DisassociateAwsAccountFromPartnerAccount
    intent: Unlink a partner account
    question: How do I unlink a partner account from my AWS account?
  - id: GetPartnerAccount
    intent: Get a partner account
    question: What is configured on a partner account?
  - id: UpdatePartnerAccount
    intent: Update a partner account
    question: How do I change the settings of a partner account?
  phrasing_ops: 5
  slug: amazon-iot-core-partner-accounts-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Position Configurations API from Amazon IoT Core — 2 operation(s) for iot core position configurations.
  name: Amazon IoT Core Iot Core Position Configurations API
  phrasing_intents:
  - id: GetPositionConfiguration
    intent: Get a device's position configuration
    question: How do I get the position configuration for a device?
  - id: PutPositionConfiguration
    intent: Set a device's position configuration
    question: How do I set a device's position configuration?
  - id: ListPositionConfigurations
    intent: List position configurations
    question: Which positioning solvers are configured for my devices?
  phrasing_ops: 3
  slug: amazon-iot-core-position-configurations-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Service Profiles API from Amazon IoT Core — 2 operation(s) for iot core service profiles.
  name: Amazon IoT Core Iot Core Service Profiles API
  phrasing_intents:
  - id: CreateServiceProfile
    intent: Create a service profile
    question: How do I create a service profile for my LoRaWAN devices?
  - id: ListServiceProfiles
    intent: List service profiles
    question: Which service profiles are registered to my AWS account?
  - id: DeleteServiceProfile
    intent: Delete a service profile
    question: How do I delete a service profile I no longer use?
  - id: GetServiceProfile
    intent: Get a service profile
    question: What LoRaWAN settings does a service profile use?
  phrasing_ops: 4
  slug: amazon-iot-core-service-profiles-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Session API from Amazon IoT Core — 1 operation(s) for iot core session.
  name: Amazon IoT Core Iot Core Session API
  phrasing_intents:
  - id: CancelMulticastGroupSession
    intent: Cancel a multicast group session
    question: How do I cancel a multicast session that is still running?
  - id: GetMulticastGroupSession
    intent: Get a multicast group's session
    question: What is the current session state of a multicast group?
  - id: StartMulticastGroupSession
    intent: Start a multicast group session
    question: How do I start a multicast session for a multicast group?
  phrasing_ops: 3
  slug: amazon-iot-core-session-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Suitedefinitions API from Amazon IoT Core — 2 operation(s) for iot core suitedefinitions.
  name: Amazon IoT Core Iot Core Suitedefinitions API
  phrasing_intents:
  - id: CreateSuiteDefinition
    intent: Create a Device Advisor test suite
    question: How do I create a new Device Advisor test suite?
  - id: ListSuiteDefinitions
    intent: List Device Advisor test suites
    question: Which Device Advisor test suites have I created?
  - id: DeleteSuiteDefinition
    intent: Delete a Device Advisor test suite
    question: How do I delete a Device Advisor test suite?
  - id: GetSuiteDefinition
    intent: Get a Device Advisor test suite
    question: What configuration does a specific Device Advisor test suite have?
  - id: UpdateSuiteDefinition
    intent: Update a Device Advisor test suite
    question: How do I change the configuration of an existing Device Advisor test suite?
  phrasing_ops: 5
  slug: amazon-iot-core-suitedefinitions-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Suiteruns API from Amazon IoT Core — 3 operation(s) for iot core suiteruns.
  name: Amazon IoT Core Iot Core Suiteruns API
  phrasing_intents:
  - id: GetSuiteRun
    intent: Get a Device Advisor suite run
    question: How do I check the result of a Device Advisor test suite run?
  - id: ListSuiteRuns
    intent: List Device Advisor suite runs
    question: Which Device Advisor test runs have been run on a suite definition?
  - id: StartSuiteRun
    intent: Start a Device Advisor suite run
    question: How do I kick off a Device Advisor test suite run?
  phrasing_ops: 3
  slug: amazon-iot-core-suiteruns-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Tasks API from Amazon IoT Core — 1 operation(s) for iot core tasks.
  name: Amazon IoT Core Iot Core Tasks API
  phrasing_intents:
  - id: CreateWirelessGatewayTask
    intent: Schedule a task on a wireless gateway
    question: How do I schedule a firmware update task on a wireless gateway?
  - id: DeleteWirelessGatewayTask
    intent: Delete a wireless gateway task
    question: Can I remove a scheduled task from a wireless gateway?
  - id: GetWirelessGatewayTask
    intent: Get a wireless gateway task
    question: What is the status of a scheduled task on my wireless gateway?
  phrasing_ops: 3
  slug: amazon-iot-core-tasks-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Wireless Device Import Task API from Amazon IoT Core — 2 operation(s) for iot core wireless device import task.
  name: Amazon IoT Core Iot Core Wireless Device Import Task API
  phrasing_intents:
  - id: DeleteWirelessDeviceImportTask
    intent: Delete a Sidewalk device import task
    question: Can I delete an import task I no longer need?
  - id: GetWirelessDeviceImportTask
    intent: Get a Sidewalk device import task
    question: How do I check the status of a Sidewalk device import task?
  - id: UpdateWirelessDeviceImportTask
    intent: Add devices to an import task
    question: How do I add more devices to an import task I already started?
  - id: ListDevicesForWirelessDeviceImportTask
    intent: List devices in an import task
    question: Which devices in an import task are still pending onboarding?
  - id: StartWirelessDeviceImportTask
    intent: Start a Sidewalk device import task
    question: How do I onboard Sidewalk devices in bulk from a CSV file?
  - id: ListWirelessDeviceImportTasks
    intent: List Sidewalk device import tasks
    question: What import tasks have I started for Sidewalk devices?
  phrasing_ops: 6
  slug: amazon-iot-core-wireless-device-import-task-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Wireless Devices API from Amazon IoT Core — 5 operation(s) for iot core wireless devices.
  name: Amazon IoT Core Iot Core Wireless Devices API
  phrasing_intents:
  - id: AssociateWirelessDeviceWithFuotaTask
    intent: Add a device to a FUOTA task
    question: How do I push a firmware update to a device over a FUOTA task?
  - id: AssociateWirelessDeviceWithMulticastGroup
    intent: Add a device to a multicast group
    question: How do I send a multicast message to a group of devices?
  - id: CreateWirelessDevice
    intent: Provision a new wireless device
    question: How do I provision a new LoRaWAN device for over-the-air updates?
  - id: ListWirelessDevices
    intent: List registered wireless devices
    question: Which wireless devices are registered to my account?
  - id: DeleteWirelessDevice
    intent: Delete a wireless device
    question: How do I remove a wireless device I no longer use?
  - id: UpdateWirelessDevice
    intent: Update a wireless device
    question: How do I rename a device or change its description?
  - id: DisassociateWirelessDeviceFromFuotaTask
    intent: Remove a device from a FUOTA task
    question: How do I stop a device from receiving a FUOTA update?
  - id: DisassociateWirelessDeviceFromMulticastGroup
    intent: Remove a device from a multicast group
    question: How do I stop a device from receiving multicast messages?
  phrasing_ops: 9
  slug: amazon-iot-core-wireless-devices-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Wireless Gateway Task Definitions API from Amazon IoT Core — 2 operation(s) for iot core wireless gateway task definitions.
  name: Amazon IoT Core Iot Core Wireless Gateway Task Definitions API
  phrasing_intents:
  - id: CreateWirelessGatewayTaskDefinition
    intent: Create a wireless gateway task definition
    question: How do I define a new task for my wireless gateways?
  - id: ListWirelessGatewayTaskDefinitions
    intent: List wireless gateway task definitions
    question: Which task definitions are registered for my wireless gateways?
  - id: DeleteWirelessGatewayTaskDefinition
    intent: Delete a wireless gateway task definition
    question: Can I delete a wireless gateway task definition I no longer use?
  - id: GetWirelessGatewayTaskDefinition
    intent: Get a wireless gateway task definition
    question: What type and settings does a specific gateway task definition have?
  phrasing_ops: 4
  slug: amazon-iot-core-wireless-gateway-task-definitions-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Iot Core Wireless Gateways API from Amazon IoT Core — 3 operation(s) for iot core wireless gateways.
  name: Amazon IoT Core Iot Core Wireless Gateways API
  phrasing_intents:
  - id: CreateWirelessGateway
    intent: Provision a wireless gateway
    question: How do I register a new LoRaWAN gateway?
  - id: ListWirelessGateways
    intent: List wireless gateways
    question: Which LoRaWAN gateways are registered to my account?
  - id: DeleteWirelessGateway
    intent: Delete a wireless gateway
    question: How do I remove a wireless gateway I no longer use?
  - id: UpdateWirelessGateway
    intent: Update a wireless gateway
    question: How do I change the join EUI filters on an existing gateway?
  - id: GetWirelessGateway
    intent: Get a wireless gateway
    question: What are the details of one of my wireless gateways?
  phrasing_ops: 5
  slug: amazon-iot-core-wireless-gateways-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Domain Configurations API from Amazon IoT Core — 2 operation(s) for domain configurations.
  name: Amazon IoT Core Domain Configurations API
  phrasing_intents:
  - id: CreateDomainConfiguration
    intent: Create a domain configuration
    question: How do I create a new domain configuration for my IoT domain?
  - id: DeleteDomainConfiguration
    intent: Delete a domain configuration
    question: How do I remove a domain configuration I no longer use?
  - id: DescribeDomainConfiguration
    intent: Get a domain configuration
    question: What authentication type and TLS settings does a domain configuration use?
  - id: UpdateDomainConfiguration
    intent: Update a domain configuration
    question: How do I change the authorizer or TLS settings on an IoT domain configuration?
  - id: ListDomainConfigurations
    intent: List domain configurations
    question: Which domain configurations exist in my region?
  phrasing_ops: 5
  slug: amazon-iot-core-domain-configurations-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The Logging Options API from Amazon IoT Core — 1 operation(s) for logging options.
  name: Amazon IoT Core Logging Options API
  phrasing_intents:
  - id: GetLoggingOptions
    intent: Get the current IoT logging options
    question: What logging options are currently set for my IoT Core account?
  - id: SetLoggingOptions
    intent: Set IoT logging options
    question: How do I turn on logging for my IoT Core account?
  phrasing_ops: 2
  slug: amazon-iot-core-logging-options-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The OTA Updates API from Amazon IoT Core — 2 operation(s) for ota updates.
  name: Amazon IoT Core OTA Updates API
  phrasing_intents:
  - id: CreateOTAUpdate
    intent: Create an OTA update
    question: How do I push a firmware update over the air to a group of devices?
  - id: DeleteOTAUpdate
    intent: Delete an OTA update
    question: How do I remove an OTA update I no longer need?
  - id: GetOTAUpdate
    intent: Get an OTA update
    question: What status is a particular OTA update in?
  - id: ListOTAUpdates
    intent: List OTA updates
    question: Which over-the-air updates have I created?
  phrasing_ops: 4
  slug: amazon-iot-core-ota-updates-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The V2 Logging Level API from Amazon IoT Core — 2 operation(s) for v2 logging level.
  name: Amazon IoT Core V2 Logging Level API
  phrasing_intents:
  - id: DeleteV2LoggingLevel
    intent: Delete an IoT Core logging level
    question: How do I reset the logging level for a thing group?
  - id: ListV2LoggingLevels
    intent: List IoT Core logging levels
    question: How do I see the current logging levels for IoT Core things?
  - id: SetV2LoggingLevel
    intent: Set IoT Core logging level
    question: How do I turn up logging for a thing group?
  phrasing_ops: 3
  slug: amazon-iot-core-v2-logging-level-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: The V2 Logging Options API from Amazon IoT Core — 1 operation(s) for v2 logging options.
  name: Amazon IoT Core V2 Logging Options API
  phrasing_intents:
  - id: GetV2LoggingOptions
    intent: Get the IoT Core V2 logging options
    question: What logging options are configured for my IoT Core account?
  - id: SetV2LoggingOptions
    intent: Set the IoT Core V2 logging options
    question: How do I turn off all IoT Core logging?
  phrasing_ops: 2
  slug: amazon-iot-core-v2-logging-options-api
artifact_total: 1097
asyncapis:
- description: ''
  name: Amazon Iot Core Webhooks
  slug: amazon-iot-core-webhooks
collections:
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer API
  slug: postman-amazon-iot-core-accept-certificate-transfer-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Active Violations API
  slug: postman-amazon-iot-core-active-violations-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Attached Policies API
  slug: postman-amazon-iot-core-attached-policies-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Audit API
  slug: postman-amazon-iot-core-audit-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Authorizer API
  slug: postman-amazon-iot-core-authorizer-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Authorizers API
  slug: postman-amazon-iot-core-authorizers-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Behavior Model Training API
  slug: postman-amazon-iot-core-behavior-model-training-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Billing Groups API
  slug: postman-amazon-iot-core-billing-groups-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Cacertificate API
  slug: postman-amazon-iot-core-cacertificate-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Cacertificates API
  slug: postman-amazon-iot-core-cacertificates-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Cancel Certificate Transfer API
  slug: postman-amazon-iot-core-cancel-certificate-transfer-api
- collection_type: postman
  name: AWS IoT Accept Transfer Certificate API
  slug: postman-amazon-iot-core-certificate-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Certificates API
  slug: postman-amazon-iot-core-certificates-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Certificates By Ca API
  slug: postman-amazon-iot-core-certificates-by-ca-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Certificates Out Going API
  slug: postman-amazon-iot-core-certificates-out-going-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Confirmdestination API
  slug: postman-amazon-iot-core-confirmdestination-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Custom Metric API
  slug: postman-amazon-iot-core-custom-metric-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Custom Metrics API
  slug: postman-amazon-iot-core-custom-metrics-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Default Authorizer API
  slug: postman-amazon-iot-core-default-authorizer-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Destinations API
  slug: postman-amazon-iot-core-destinations-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Detect API
  slug: postman-amazon-iot-core-detect-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Dimensions API
  slug: postman-amazon-iot-core-dimensions-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer DomainConfigurations API
  slug: postman-amazon-iot-core-domainconfigurations-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Dynamic Thing Groups API
  slug: postman-amazon-iot-core-dynamic-thing-groups-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Effective Policies API
  slug: postman-amazon-iot-core-effective-policies-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Endpoint API
  slug: postman-amazon-iot-core-endpoint-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Event Configurations API
  slug: postman-amazon-iot-core-event-configurations-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Fleet Metric API
  slug: postman-amazon-iot-core-fleet-metric-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Fleet Metrics API
  slug: postman-amazon-iot-core-fleet-metrics-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Indexing API
  slug: postman-amazon-iot-core-indexing-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Indices API
  slug: postman-amazon-iot-core-indices-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Job Templates API
  slug: postman-amazon-iot-core-job-templates-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Jobs API
  slug: postman-amazon-iot-core-jobs-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Keys And Certificate API
  slug: postman-amazon-iot-core-keys-and-certificate-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer LoggingOptions API
  slug: postman-amazon-iot-core-loggingoptions-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Managed Job Templates API
  slug: postman-amazon-iot-core-managed-job-templates-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Metric Values#thingName&metricName&startTime&endTime API
  slug: postman-amazon-iot-core-metric-values-thingname-metricname-starttime-endtime-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Mitigationactions API
  slug: postman-amazon-iot-core-mitigationactions-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer OtaUpdates API
  slug: postman-amazon-iot-core-otaupdates-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Policies API
  slug: postman-amazon-iot-core-policies-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Policy Principals#x Amzn Iot Policy API
  slug: postman-amazon-iot-core-policy-principals-x-amzn-iot-policy-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Policy Targets API
  slug: postman-amazon-iot-core-policy-targets-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Principal Policies API
  slug: postman-amazon-iot-core-principal-policies-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Principal Policies#x Amzn Iot Principal API
  slug: postman-amazon-iot-core-principal-policies-x-amzn-iot-principal-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Principals API
  slug: postman-amazon-iot-core-principals-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Provisioning Templates API
  slug: postman-amazon-iot-core-provisioning-templates-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Registrationcode API
  slug: postman-amazon-iot-core-registrationcode-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Reject Certificate Transfer API
  slug: postman-amazon-iot-core-reject-certificate-transfer-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Role Aliases API
  slug: postman-amazon-iot-core-role-aliases-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Rules API
  slug: postman-amazon-iot-core-rules-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Security Profile Behaviors API
  slug: postman-amazon-iot-core-security-profile-behaviors-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Security Profiles API
  slug: postman-amazon-iot-core-security-profiles-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Security Profiles For Target#securityProfileTargetArn API
  slug: postman-amazon-iot-core-security-profiles-for-target-securityprofiletargetarn-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Shadows API
  slug: postman-amazon-iot-core-shadows-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Streams API
  slug: postman-amazon-iot-core-streams-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Tags API
  slug: postman-amazon-iot-core-tags-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Tags#resourceArn API
  slug: postman-amazon-iot-core-tags-resourcearn-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Target Policies API
  slug: postman-amazon-iot-core-target-policies-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Test Authorization API
  slug: postman-amazon-iot-core-test-authorization-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Thing Groups API
  slug: postman-amazon-iot-core-thing-groups-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Thing Registration Tasks API
  slug: postman-amazon-iot-core-thing-registration-tasks-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Thing Types API
  slug: postman-amazon-iot-core-thing-types-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Things API
  slug: postman-amazon-iot-core-things-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Transfer Certificate API
  slug: postman-amazon-iot-core-transfer-certificate-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Untag API
  slug: postman-amazon-iot-core-untag-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer V2LoggingLevel API
  slug: postman-amazon-iot-core-v2logginglevel-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer V2LoggingLevel#targetType&targetName API
  slug: postman-amazon-iot-core-v2logginglevel-targettype-targetname-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer V2LoggingOptions API
  slug: postman-amazon-iot-core-v2loggingoptions-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Violation Events#startTime&endTime API
  slug: postman-amazon-iot-core-violation-events-starttime-endtime-api
- collection_type: postman
  name: AWS IoT Accept Certificate Transfer Violations API
  slug: postman-amazon-iot-core-violations-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer API
  slug: open-amazon-iot-core-accept-certificate-transfer-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Active Violations API
  slug: open-amazon-iot-core-active-violations-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Attached Policies API
  slug: open-amazon-iot-core-attached-policies-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Audit API
  slug: open-amazon-iot-core-audit-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Authorizer API
  slug: open-amazon-iot-core-authorizer-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Authorizers API
  slug: open-amazon-iot-core-authorizers-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Behavior Model Training API
  slug: open-amazon-iot-core-behavior-model-training-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Billing Groups API
  slug: open-amazon-iot-core-billing-groups-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Cacertificate API
  slug: open-amazon-iot-core-cacertificate-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Cacertificates API
  slug: open-amazon-iot-core-cacertificates-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Cancel Certificate Transfer API
  slug: open-amazon-iot-core-cancel-certificate-transfer-api
- collection_type: open
  name: AWS IoT Accept Transfer Certificate API
  slug: open-amazon-iot-core-certificate-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Certificates API
  slug: open-amazon-iot-core-certificates-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Certificates By Ca API
  slug: open-amazon-iot-core-certificates-by-ca-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Certificates Out Going API
  slug: open-amazon-iot-core-certificates-out-going-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Confirmdestination API
  slug: open-amazon-iot-core-confirmdestination-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Custom Metric API
  slug: open-amazon-iot-core-custom-metric-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Custom Metrics API
  slug: open-amazon-iot-core-custom-metrics-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Default Authorizer API
  slug: open-amazon-iot-core-default-authorizer-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Destinations API
  slug: open-amazon-iot-core-destinations-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Detect API
  slug: open-amazon-iot-core-detect-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Dimensions API
  slug: open-amazon-iot-core-dimensions-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer DomainConfigurations API
  slug: open-amazon-iot-core-domainconfigurations-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Dynamic Thing Groups API
  slug: open-amazon-iot-core-dynamic-thing-groups-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Effective Policies API
  slug: open-amazon-iot-core-effective-policies-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Endpoint API
  slug: open-amazon-iot-core-endpoint-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Event Configurations API
  slug: open-amazon-iot-core-event-configurations-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Fleet Metric API
  slug: open-amazon-iot-core-fleet-metric-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Fleet Metrics API
  slug: open-amazon-iot-core-fleet-metrics-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Indexing API
  slug: open-amazon-iot-core-indexing-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Indices API
  slug: open-amazon-iot-core-indices-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Job Templates API
  slug: open-amazon-iot-core-job-templates-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Jobs API
  slug: open-amazon-iot-core-jobs-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Keys And Certificate API
  slug: open-amazon-iot-core-keys-and-certificate-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer LoggingOptions API
  slug: open-amazon-iot-core-loggingoptions-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Managed Job Templates API
  slug: open-amazon-iot-core-managed-job-templates-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Metric Values#thingName&metricName&startTime&endTime API
  slug: open-amazon-iot-core-metric-values-thingname-metricname-starttime-endtime-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Mitigationactions API
  slug: open-amazon-iot-core-mitigationactions-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer OtaUpdates API
  slug: open-amazon-iot-core-otaupdates-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Policies API
  slug: open-amazon-iot-core-policies-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Policy Principals#x Amzn Iot Policy API
  slug: open-amazon-iot-core-policy-principals-x-amzn-iot-policy-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Policy Targets API
  slug: open-amazon-iot-core-policy-targets-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Principal Policies API
  slug: open-amazon-iot-core-principal-policies-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Principal Policies#x Amzn Iot Principal API
  slug: open-amazon-iot-core-principal-policies-x-amzn-iot-principal-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Principals API
  slug: open-amazon-iot-core-principals-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Provisioning Templates API
  slug: open-amazon-iot-core-provisioning-templates-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Registrationcode API
  slug: open-amazon-iot-core-registrationcode-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Reject Certificate Transfer API
  slug: open-amazon-iot-core-reject-certificate-transfer-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Role Aliases API
  slug: open-amazon-iot-core-role-aliases-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Rules API
  slug: open-amazon-iot-core-rules-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Security Profile Behaviors API
  slug: open-amazon-iot-core-security-profile-behaviors-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Security Profiles API
  slug: open-amazon-iot-core-security-profiles-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Security Profiles For Target#securityProfileTargetArn API
  slug: open-amazon-iot-core-security-profiles-for-target-securityprofiletargetarn-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Shadows API
  slug: open-amazon-iot-core-shadows-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Streams API
  slug: open-amazon-iot-core-streams-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Tags API
  slug: open-amazon-iot-core-tags-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Tags#resourceArn API
  slug: open-amazon-iot-core-tags-resourcearn-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Target Policies API
  slug: open-amazon-iot-core-target-policies-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Test Authorization API
  slug: open-amazon-iot-core-test-authorization-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Thing Groups API
  slug: open-amazon-iot-core-thing-groups-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Thing Registration Tasks API
  slug: open-amazon-iot-core-thing-registration-tasks-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Thing Types API
  slug: open-amazon-iot-core-thing-types-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Things API
  slug: open-amazon-iot-core-things-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Transfer Certificate API
  slug: open-amazon-iot-core-transfer-certificate-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Untag API
  slug: open-amazon-iot-core-untag-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer V2LoggingLevel API
  slug: open-amazon-iot-core-v2logginglevel-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer V2LoggingLevel#targetType&targetName API
  slug: open-amazon-iot-core-v2logginglevel-targettype-targetname-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer V2LoggingOptions API
  slug: open-amazon-iot-core-v2loggingoptions-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Violation Events#startTime&endTime API
  slug: open-amazon-iot-core-violation-events-starttime-endtime-api
- collection_type: open
  name: AWS IoT Accept Certificate Transfer Violations API
  slug: open-amazon-iot-core-violations-api
- collection_type: open
  name: Amazon IoT Core API
  slug: open-amazon-iot-core
common:
- group: design
  href: https://artifacts.apis.io/amazon-iot-core/rules/amazon-iot-core-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-iot-core-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-core/rules/amazon-iot-core-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-iot-core-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-core/rules/amazon-iot-core-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-iot-core-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-core/vocabulary/amazon-iot-core-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-iot-core-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-core/asyncapi/amazon-iot-core-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/amazon-iot-core-webhooks.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-core/data-model/amazon-iot-core-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-iot-core-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-iot-core/errors/amazon-iot-core-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-iot-core-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-core/errors/amazon-iot-core-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-iot-core-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-core/conformance/amazon-iot-core-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-iot-core-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-iot-core/llms/amazon-iot-core-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-iot-core-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-iot-core/well-known/amazon-iot-core-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-iot-core-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-iot-core/well-known/amazon-iot-core-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-iot-core-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-core/hosts/amazon-iot-core-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-iot-core-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-core/vendors/amazon-iot-core-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-iot-core-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-iot-core/packages/amazon-iot-core-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-iot-core-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-iot-core/packages/amazon-iot-core-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-iot-core-packages.yml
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
  href: https://artifacts.apis.io/amazon-iot-core/rate-limits/amazon-iot-core-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-iot-core-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-iot-core/finops/amazon-iot-core-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-iot-core-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/iot-core/pricing/
- group: commercial
  href: https://artifacts.apis.io/amazon-iot-core/plans/amazon-iot-core-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-iot-core-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-core/capabilities/amazon-iot-core-capability-edges.yml
  title: Amazon IoT Core Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-iot-core-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-iot-core/overview
- group: agent
  href: https://artifacts.apis.io/amazon-iot-core/agentic-access/amazon-iot-core-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-iot-core-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iot-core/security/amazon-iot-core-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-iot-core-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iot-core/security/amazon-iot-core-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-iot-core-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iot-core/security/amazon-iot-core-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-iot-core-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iot-core/authentication/amazon-iot-core-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-iot-core-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/iot-core/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/iot-core/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/iot/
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
  href: https://artifacts.apis.io/amazon-iot-core/rules/amazon-iot-core-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-iot-core-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-core/vocabulary/amazon-iot-core-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-iot-core-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-iot-core/json-ld/amazon-iot-core-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-iot-core-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/amazon-iot-core/terms/amazon-iot-core-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-iot-core-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-core/compliance/amazon-iot-core-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-iot-core-compliance.yml
created: '2026-03-16'
description: AWS IoT Core is a managed cloud service that lets connected devices easily and securely interact with cloud applications and other devices. It can support billions of devices and trillions of messages, routing those messages to AWS endpoints and other devices reliably and securely.
examples:
- key_count: 12
  name: Amazon IoT Core Example
  slug: amazon-iot-core-example
- key_count: 0
  name: Iot Core Abort Criteria List Example
  slug: iot-core-abort-criteria-list-example
- key_count: 23
  name: Iot Core Action Example
  slug: iot-core-action-example
- key_count: 0
  name: Iot Core Action List Example
  slug: iot-core-action-list-example
- key_count: 0
  name: Iot Core Add Thing To Billing Group Response Example
  slug: iot-core-add-thing-to-billing-group-response-example
- key_count: 0
  name: Iot Core Add Thing To Thing Group Response Example
  slug: iot-core-add-thing-to-thing-group-response-example
- key_count: 2
  name: Iot Core Add Things To Thing Group Params Example
  slug: iot-core-add-things-to-thing-group-params-example
- key_count: 0
  name: Iot Core Aggregation Type Values Example
  slug: iot-core-aggregation-type-values-example
- key_count: 2
  name: Iot Core Alert Target Example
  slug: iot-core-alert-target-example
- key_count: 3
  name: Iot Core Associate Targets With Job Response Example
  slug: iot-core-associate-targets-with-job-response-example
- key_count: 0
  name: Iot Core Attach Security Profile Response Example
  slug: iot-core-attach-security-profile-response-example
- key_count: 0
  name: Iot Core Attach Thing Principal Response Example
  slug: iot-core-attach-thing-principal-response-example
- key_count: 2
  name: Iot Core Attribute Payload Example
  slug: iot-core-attribute-payload-example
- key_count: 0
  name: Iot Core Attributes Example
  slug: iot-core-attributes-example
- key_count: 0
  name: Iot Core Aws Job Abort Criteria List Example
  slug: iot-core-aws-job-abort-criteria-list-example
- key_count: 3
  name: Iot Core Aws Job Exponential Rollout Rate Example
  slug: iot-core-aws-job-exponential-rollout-rate-example
- key_count: 5
  name: Iot Core Behavior Example
  slug: iot-core-behavior-example
- key_count: 0
  name: Iot Core Cancel Audit Mitigation Actions Task Response Example
  slug: iot-core-cancel-audit-mitigation-actions-task-response-example
- key_count: 0
  name: Iot Core Cancel Audit Task Response Example
  slug: iot-core-cancel-audit-task-response-example
- key_count: 0
  name: Iot Core Cancel Detect Mitigation Actions Task Response Example
  slug: iot-core-cancel-detect-mitigation-actions-task-response-example
- key_count: 3
  name: Iot Core Cancel Job Response Example
  slug: iot-core-cancel-job-response-example
- key_count: 0
  name: Iot Core Clear Default Authorizer Response Example
  slug: iot-core-clear-default-authorizer-response-example
- key_count: 0
  name: Iot Core Confirm Topic Rule Destination Response Example
  slug: iot-core-confirm-topic-rule-destination-response-example
- key_count: 0
  name: Iot Core Create Audit Suppression Response Example
  slug: iot-core-create-audit-suppression-response-example
- key_count: 2
  name: Iot Core Create Authorizer Response Example
  slug: iot-core-create-authorizer-response-example
- key_count: 3
  name: Iot Core Create Billing Group Response Example
  slug: iot-core-create-billing-group-response-example
- key_count: 3
  name: Iot Core Create Certificate From Csr Response Example
  slug: iot-core-create-certificate-from-csr-response-example
- key_count: 2
  name: Iot Core Create Custom Metric Response Example
  slug: iot-core-create-custom-metric-response-example
- key_count: 2
  name: Iot Core Create Dimension Response Example
  slug: iot-core-create-dimension-response-example
- key_count: 2
  name: Iot Core Create Domain Configuration Response Example
  slug: iot-core-create-domain-configuration-response-example
- key_count: 6
  name: Iot Core Create Dynamic Thing Group Response Example
  slug: iot-core-create-dynamic-thing-group-response-example
- key_count: 2
  name: Iot Core Create Fleet Metric Response Example
  slug: iot-core-create-fleet-metric-response-example
- key_count: 3
  name: Iot Core Create Job Response Example
  slug: iot-core-create-job-response-example
- key_count: 2
  name: Iot Core Create Job Template Response Example
  slug: iot-core-create-job-template-response-example
- key_count: 4
  name: Iot Core Create Keys And Certificate Response Example
  slug: iot-core-create-keys-and-certificate-response-example
- key_count: 2
  name: Iot Core Create Mitigation Action Response Example
  slug: iot-core-create-mitigation-action-response-example
- key_count: 5
  name: Iot Core Create O T A Update Response Example
  slug: iot-core-create-o-t-a-update-response-example
- key_count: 4
  name: Iot Core Create Policy Response Example
  slug: iot-core-create-policy-response-example
- key_count: 4
  name: Iot Core Create Policy Version Response Example
  slug: iot-core-create-policy-version-response-example
- key_count: 4
  name: Iot Core Create Provisioning Claim Response Example
  slug: iot-core-create-provisioning-claim-response-example
- key_count: 3
  name: Iot Core Create Provisioning Template Response Example
  slug: iot-core-create-provisioning-template-response-example
- key_count: 4
  name: Iot Core Create Provisioning Template Version Response Example
  slug: iot-core-create-provisioning-template-version-response-example
- key_count: 2
  name: Iot Core Create Role Alias Response Example
  slug: iot-core-create-role-alias-response-example
- key_count: 1
  name: Iot Core Create Scheduled Audit Response Example
  slug: iot-core-create-scheduled-audit-response-example
- key_count: 2
  name: Iot Core Create Security Profile Response Example
  slug: iot-core-create-security-profile-response-example
- key_count: 4
  name: Iot Core Create Stream Response Example
  slug: iot-core-create-stream-response-example
- key_count: 3
  name: Iot Core Create Thing Group Response Example
  slug: iot-core-create-thing-group-response-example
- key_count: 3
  name: Iot Core Create Thing Response Example
  slug: iot-core-create-thing-response-example
- key_count: 3
  name: Iot Core Create Thing Type Response Example
  slug: iot-core-create-thing-type-response-example
- key_count: 1
  name: Iot Core Create Topic Rule Destination Response Example
  slug: iot-core-create-topic-rule-destination-response-example
- key_count: 0
  name: Iot Core Delete Account Audit Configuration Response Example
  slug: iot-core-delete-account-audit-configuration-response-example
- key_count: 0
  name: Iot Core Delete Audit Suppression Response Example
  slug: iot-core-delete-audit-suppression-response-example
- key_count: 0
  name: Iot Core Delete Authorizer Response Example
  slug: iot-core-delete-authorizer-response-example
- key_count: 0
  name: Iot Core Delete Billing Group Response Example
  slug: iot-core-delete-billing-group-response-example
- key_count: 0
  name: Iot Core Delete C A Certificate Response Example
  slug: iot-core-delete-c-a-certificate-response-example
- key_count: 0
  name: Iot Core Delete Custom Metric Response Example
  slug: iot-core-delete-custom-metric-response-example
- key_count: 0
  name: Iot Core Delete Dimension Response Example
  slug: iot-core-delete-dimension-response-example
- key_count: 0
  name: Iot Core Delete Domain Configuration Response Example
  slug: iot-core-delete-domain-configuration-response-example
- key_count: 0
  name: Iot Core Delete Dynamic Thing Group Response Example
  slug: iot-core-delete-dynamic-thing-group-response-example
- key_count: 0
  name: Iot Core Delete Mitigation Action Response Example
  slug: iot-core-delete-mitigation-action-response-example
- key_count: 0
  name: Iot Core Delete O T A Update Response Example
  slug: iot-core-delete-o-t-a-update-response-example
- key_count: 0
  name: Iot Core Delete Provisioning Template Response Example
  slug: iot-core-delete-provisioning-template-response-example
- key_count: 0
  name: Iot Core Delete Provisioning Template Version Response Example
  slug: iot-core-delete-provisioning-template-version-response-example
- key_count: 0
  name: Iot Core Delete Registration Code Response Example
  slug: iot-core-delete-registration-code-response-example
- key_count: 0
  name: Iot Core Delete Role Alias Response Example
  slug: iot-core-delete-role-alias-response-example
- key_count: 0
  name: Iot Core Delete Scheduled Audit Response Example
  slug: iot-core-delete-scheduled-audit-response-example
- key_count: 0
  name: Iot Core Delete Security Profile Response Example
  slug: iot-core-delete-security-profile-response-example
- key_count: 0
  name: Iot Core Delete Stream Response Example
  slug: iot-core-delete-stream-response-example
- key_count: 0
  name: Iot Core Delete Thing Group Response Example
  slug: iot-core-delete-thing-group-response-example
- key_count: 0
  name: Iot Core Delete Thing Response Example
  slug: iot-core-delete-thing-response-example
- key_count: 0
  name: Iot Core Delete Thing Type Response Example
  slug: iot-core-delete-thing-type-response-example
- key_count: 0
  name: Iot Core Delete Topic Rule Destination Response Example
  slug: iot-core-delete-topic-rule-destination-response-example
- key_count: 0
  name: Iot Core Deprecate Thing Type Response Example
  slug: iot-core-deprecate-thing-type-response-example
- key_count: 3
  name: Iot Core Describe Account Audit Configuration Response Example
  slug: iot-core-describe-account-audit-configuration-response-example
- key_count: 1
  name: Iot Core Describe Audit Finding Response Example
  slug: iot-core-describe-audit-finding-response-example
- key_count: 7
  name: Iot Core Describe Audit Mitigation Actions Task Response Example
  slug: iot-core-describe-audit-mitigation-actions-task-response-example
- key_count: 5
  name: Iot Core Describe Audit Suppression Response Example
  slug: iot-core-describe-audit-suppression-response-example
- key_count: 6
  name: Iot Core Describe Audit Task Response Example
  slug: iot-core-describe-audit-task-response-example
- key_count: 1
  name: Iot Core Describe Authorizer Response Example
  slug: iot-core-describe-authorizer-response-example
- key_count: 6
  name: Iot Core Describe Billing Group Response Example
  slug: iot-core-describe-billing-group-response-example
- key_count: 2
  name: Iot Core Describe C A Certificate Response Example
  slug: iot-core-describe-c-a-certificate-response-example
- key_count: 1
  name: Iot Core Describe Certificate Response Example
  slug: iot-core-describe-certificate-response-example
- key_count: 6
  name: Iot Core Describe Custom Metric Response Example
  slug: iot-core-describe-custom-metric-response-example
- key_count: 1
  name: Iot Core Describe Default Authorizer Response Example
  slug: iot-core-describe-default-authorizer-response-example
- key_count: 1
  name: Iot Core Describe Detect Mitigation Actions Task Response Example
  slug: iot-core-describe-detect-mitigation-actions-task-response-example
- key_count: 6
  name: Iot Core Describe Dimension Response Example
  slug: iot-core-describe-dimension-response-example
- key_count: 9
  name: Iot Core Describe Domain Configuration Response Example
  slug: iot-core-describe-domain-configuration-response-example
- key_count: 1
  name: Iot Core Describe Endpoint Response Example
  slug: iot-core-describe-endpoint-response-example
- key_count: 3
  name: Iot Core Describe Event Configurations Response Example
  slug: iot-core-describe-event-configurations-response-example
- key_count: 13
  name: Iot Core Describe Fleet Metric Response Example
  slug: iot-core-describe-fleet-metric-response-example
- key_count: 3
  name: Iot Core Describe Index Response Example
  slug: iot-core-describe-index-response-example
- key_count: 1
  name: Iot Core Describe Job Execution Response Example
  slug: iot-core-describe-job-execution-response-example
- key_count: 2
  name: Iot Core Describe Job Response Example
  slug: iot-core-describe-job-response-example
- key_count: 12
  name: Iot Core Describe Job Template Response Example
  slug: iot-core-describe-job-template-response-example
- key_count: 7
  name: Iot Core Describe Managed Job Template Response Example
  slug: iot-core-describe-managed-job-template-response-example
- key_count: 8
  name: Iot Core Describe Mitigation Action Response Example
  slug: iot-core-describe-mitigation-action-response-example
- key_count: 11
  name: Iot Core Describe Provisioning Template Response Example
  slug: iot-core-describe-provisioning-template-response-example
- key_count: 4
  name: Iot Core Describe Provisioning Template Version Response Example
  slug: iot-core-describe-provisioning-template-version-response-example
- key_count: 1
  name: Iot Core Describe Role Alias Response Example
  slug: iot-core-describe-role-alias-response-example
- key_count: 6
  name: Iot Core Describe Scheduled Audit Response Example
  slug: iot-core-describe-scheduled-audit-response-example
- key_count: 10
  name: Iot Core Describe Security Profile Response Example
  slug: iot-core-describe-security-profile-response-example
- key_count: 1
  name: Iot Core Describe Stream Response Example
  slug: iot-core-describe-stream-response-example
- key_count: 10
  name: Iot Core Describe Thing Group Response Example
  slug: iot-core-describe-thing-group-response-example
- key_count: 12
  name: Iot Core Describe Thing Registration Task Response Example
  slug: iot-core-describe-thing-registration-task-response-example
- key_count: 8
  name: Iot Core Describe Thing Response Example
  slug: iot-core-describe-thing-response-example
- key_count: 5
  name: Iot Core Describe Thing Type Response Example
  slug: iot-core-describe-thing-type-response-example
- key_count: 0
  name: Iot Core Detach Security Profile Response Example
  slug: iot-core-detach-security-profile-response-example
- key_count: 0
  name: Iot Core Detach Thing Principal Response Example
  slug: iot-core-detach-thing-principal-response-example
- key_count: 2
  name: Iot Core Enable Io T Logging Params Example
  slug: iot-core-enable-io-t-logging-params-example
- key_count: 3
  name: Iot Core Exponential Rollout Rate Example
  slug: iot-core-exponential-rollout-rate-example
- key_count: 2
  name: Iot Core Get Behavior Model Training Summaries Response Example
  slug: iot-core-get-behavior-model-training-summaries-response-example
- key_count: 2
  name: Iot Core Get Buckets Aggregation Response Example
  slug: iot-core-get-buckets-aggregation-response-example
- key_count: 1
  name: Iot Core Get Cardinality Response Example
  slug: iot-core-get-cardinality-response-example
- key_count: 1
  name: Iot Core Get Effective Policies Response Example
  slug: iot-core-get-effective-policies-response-example
- key_count: 2
  name: Iot Core Get Indexing Configuration Response Example
  slug: iot-core-get-indexing-configuration-response-example
- key_count: 1
  name: Iot Core Get Job Document Response Example
  slug: iot-core-get-job-document-response-example
- key_count: 2
  name: Iot Core Get Logging Options Response Example
  slug: iot-core-get-logging-options-response-example
- key_count: 1
  name: Iot Core Get O T A Update Response Example
  slug: iot-core-get-o-t-a-update-response-example
- key_count: 1
  name: Iot Core Get Percentiles Response Example
  slug: iot-core-get-percentiles-response-example
- key_count: 7
  name: Iot Core Get Policy Response Example
  slug: iot-core-get-policy-response-example
- key_count: 8
  name: Iot Core Get Policy Version Response Example
  slug: iot-core-get-policy-version-response-example
- key_count: 1
  name: Iot Core Get Registration Code Response Example
  slug: iot-core-get-registration-code-response-example
- key_count: 1
  name: Iot Core Get Statistics Response Example
  slug: iot-core-get-statistics-response-example
- key_count: 1
  name: Iot Core Get Topic Rule Destination Response Example
  slug: iot-core-get-topic-rule-destination-response-example
- key_count: 2
  name: Iot Core Get Topic Rule Response Example
  slug: iot-core-get-topic-rule-response-example
- key_count: 3
  name: Iot Core Get V2 Logging Options Response Example
  slug: iot-core-get-v2-logging-options-response-example
- key_count: 1
  name: Iot Core Http Url Destination Configuration Example
  slug: iot-core-http-url-destination-configuration-example
- key_count: 3
  name: Iot Core Issuer Certificate Identifier Example
  slug: iot-core-issuer-certificate-identifier-example
- key_count: 2
  name: Iot Core List Active Violations Response Example
  slug: iot-core-list-active-violations-response-example
- key_count: 2
  name: Iot Core List Attached Policies Response Example
  slug: iot-core-list-attached-policies-response-example
- key_count: 2
  name: Iot Core List Audit Findings Response Example
  slug: iot-core-list-audit-findings-response-example
- key_count: 2
  name: Iot Core List Audit Mitigation Actions Executions Response Example
  slug: iot-core-list-audit-mitigation-actions-executions-response-example
- key_count: 2
  name: Iot Core List Audit Mitigation Actions Tasks Response Example
  slug: iot-core-list-audit-mitigation-actions-tasks-response-example
- key_count: 2
  name: Iot Core List Audit Suppressions Response Example
  slug: iot-core-list-audit-suppressions-response-example
- key_count: 2
  name: Iot Core List Audit Tasks Response Example
  slug: iot-core-list-audit-tasks-response-example
- key_count: 2
  name: Iot Core List Authorizers Response Example
  slug: iot-core-list-authorizers-response-example
- key_count: 2
  name: Iot Core List Billing Groups Response Example
  slug: iot-core-list-billing-groups-response-example
- key_count: 2
  name: Iot Core List C A Certificates Response Example
  slug: iot-core-list-c-a-certificates-response-example
- key_count: 2
  name: Iot Core List Certificates By C A Response Example
  slug: iot-core-list-certificates-by-c-a-response-example
- key_count: 2
  name: Iot Core List Certificates Response Example
  slug: iot-core-list-certificates-response-example
- key_count: 2
  name: Iot Core List Custom Metrics Response Example
  slug: iot-core-list-custom-metrics-response-example
- key_count: 2
  name: Iot Core List Detect Mitigation Actions Executions Response Example
  slug: iot-core-list-detect-mitigation-actions-executions-response-example
- key_count: 2
  name: Iot Core List Detect Mitigation Actions Tasks Response Example
  slug: iot-core-list-detect-mitigation-actions-tasks-response-example
- key_count: 2
  name: Iot Core List Dimensions Response Example
  slug: iot-core-list-dimensions-response-example
- key_count: 2
  name: Iot Core List Domain Configurations Response Example
  slug: iot-core-list-domain-configurations-response-example
- key_count: 2
  name: Iot Core List Fleet Metrics Response Example
  slug: iot-core-list-fleet-metrics-response-example
- key_count: 2
  name: Iot Core List Indices Response Example
  slug: iot-core-list-indices-response-example
- key_count: 2
  name: Iot Core List Job Executions For Job Response Example
  slug: iot-core-list-job-executions-for-job-response-example
- key_count: 2
  name: Iot Core List Job Executions For Thing Response Example
  slug: iot-core-list-job-executions-for-thing-response-example
- key_count: 2
  name: Iot Core List Job Templates Response Example
  slug: iot-core-list-job-templates-response-example
- key_count: 2
  name: Iot Core List Jobs Response Example
  slug: iot-core-list-jobs-response-example
- key_count: 2
  name: Iot Core List Managed Job Templates Response Example
  slug: iot-core-list-managed-job-templates-response-example
- key_count: 2
  name: Iot Core List Metric Values Response Example
  slug: iot-core-list-metric-values-response-example
- key_count: 2
  name: Iot Core List Mitigation Actions Response Example
  slug: iot-core-list-mitigation-actions-response-example
- key_count: 2
  name: Iot Core List O T A Updates Response Example
  slug: iot-core-list-o-t-a-updates-response-example
- key_count: 2
  name: Iot Core List Outgoing Certificates Response Example
  slug: iot-core-list-outgoing-certificates-response-example
- key_count: 2
  name: Iot Core List Policies Response Example
  slug: iot-core-list-policies-response-example
- key_count: 2
  name: Iot Core List Policy Principals Response Example
  slug: iot-core-list-policy-principals-response-example
- key_count: 1
  name: Iot Core List Policy Versions Response Example
  slug: iot-core-list-policy-versions-response-example
- key_count: 2
  name: Iot Core List Principal Policies Response Example
  slug: iot-core-list-principal-policies-response-example
- key_count: 2
  name: Iot Core List Principal Things Response Example
  slug: iot-core-list-principal-things-response-example
- key_count: 2
  name: Iot Core List Provisioning Template Versions Response Example
  slug: iot-core-list-provisioning-template-versions-response-example
- key_count: 2
  name: Iot Core List Provisioning Templates Response Example
  slug: iot-core-list-provisioning-templates-response-example
- key_count: 2
  name: Iot Core List Related Resources For Audit Finding Response Example
  slug: iot-core-list-related-resources-for-audit-finding-response-example
- key_count: 2
  name: Iot Core List Role Aliases Response Example
  slug: iot-core-list-role-aliases-response-example
- key_count: 2
  name: Iot Core List Scheduled Audits Response Example
  slug: iot-core-list-scheduled-audits-response-example
- key_count: 2
  name: Iot Core List Security Profiles For Target Response Example
  slug: iot-core-list-security-profiles-for-target-response-example
- key_count: 2
  name: Iot Core List Security Profiles Response Example
  slug: iot-core-list-security-profiles-response-example
- key_count: 2
  name: Iot Core List Streams Response Example
  slug: iot-core-list-streams-response-example
- key_count: 2
  name: Iot Core List Tags For Resource Response Example
  slug: iot-core-list-tags-for-resource-response-example
- key_count: 2
  name: Iot Core List Targets For Policy Response Example
  slug: iot-core-list-targets-for-policy-response-example
- key_count: 2
  name: Iot Core List Targets For Security Profile Response Example
  slug: iot-core-list-targets-for-security-profile-response-example
- key_count: 2
  name: Iot Core List Thing Groups For Thing Response Example
  slug: iot-core-list-thing-groups-for-thing-response-example
- key_count: 2
  name: Iot Core List Thing Groups Response Example
  slug: iot-core-list-thing-groups-response-example
- key_count: 2
  name: Iot Core List Thing Principals Response Example
  slug: iot-core-list-thing-principals-response-example
- key_count: 3
  name: Iot Core List Thing Registration Task Reports Response Example
  slug: iot-core-list-thing-registration-task-reports-response-example
- key_count: 2
  name: Iot Core List Thing Registration Tasks Response Example
  slug: iot-core-list-thing-registration-tasks-response-example
- key_count: 2
  name: Iot Core List Thing Types Response Example
  slug: iot-core-list-thing-types-response-example
- key_count: 2
  name: Iot Core List Things In Billing Group Response Example
  slug: iot-core-list-things-in-billing-group-response-example
- key_count: 2
  name: Iot Core List Things In Thing Group Response Example
  slug: iot-core-list-things-in-thing-group-response-example
- key_count: 2
  name: Iot Core List Things Response Example
  slug: iot-core-list-things-response-example
- key_count: 2
  name: Iot Core List Topic Rule Destinations Response Example
  slug: iot-core-list-topic-rule-destinations-response-example
- key_count: 2
  name: Iot Core List Topic Rules Response Example
  slug: iot-core-list-topic-rules-response-example
- key_count: 2
  name: Iot Core Maintenance Window Example
  slug: iot-core-maintenance-window-example
- key_count: 0
  name: Iot Core Maintenance Windows Example
  slug: iot-core-maintenance-windows-example
- key_count: 2
  name: Iot Core Metric To Retain Example
  slug: iot-core-metric-to-retain-example
- key_count: 6
  name: Iot Core O T A Update File Example
  slug: iot-core-o-t-a-update-file-example
- key_count: 2
  name: Iot Core Policy Version Identifier Example
  slug: iot-core-policy-version-identifier-example
- key_count: 1
  name: Iot Core Publish Finding To Sns Params Example
  slug: iot-core-publish-finding-to-sns-params-example
- key_count: 1
  name: Iot Core Replace Default Policy Version Params Example
  slug: iot-core-replace-default-policy-version-params-example
- key_count: 0
  name: Iot Core Retry Criteria List Example
  slug: iot-core-retry-criteria-list-example
- key_count: 0
  name: Iot Core Searchable Attributes Example
  slug: iot-core-searchable-attributes-example
- key_count: 2
  name: Iot Core Stream File Example
  slug: iot-core-stream-file-example
- key_count: 2
  name: Iot Core Tag Example
  slug: iot-core-tag-example
- key_count: 1
  name: Iot Core Terms Aggregation Example
  slug: iot-core-terms-aggregation-example
- key_count: 1
  name: Iot Core Update C A Certificate Params Example
  slug: iot-core-update-c-a-certificate-params-example
- key_count: 1
  name: Iot Core Update Device Certificate Params Example
  slug: iot-core-update-device-certificate-params-example
- key_count: 4
  name: Iot Core Vpc Destination Configuration Example
  slug: iot-core-vpc-destination-configuration-example
features:
- description: Connects IoT devices to AWS using MQTT, HTTPS, and WebSocket protocols with mutual TLS authentication.
  name: Secure Device Connectivity
- description: Scales to billions of messages per day with a fully managed MQTT message broker.
  name: Message Broker
- description: Routes device messages to 15+ AWS services based on SQL-like rules.
  name: Rules Engine
- description: Maintains a persistent virtual representation of each device for state management.
  name: Device Shadow
- description: Index and search all IoT things and their attributes at scale.
  name: Fleet Indexing
finops:
- has_sources: true
  method: derived
  name: Amazon IoT Core Finops
  primary_unit: 1,000,000 messages
  service_category: ''
  slug: amazon-iot-core-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-iot-core.png
integrations:
- description: Trigger serverless functions from IoT device messages with Rules Engine.
  name: AWS Lambda
- description: Stream IoT telemetry data to Kinesis for real-time analytics.
  name: Amazon Kinesis
- description: Store device messages and data in S3 using IoT Rules.
  name: Amazon S3
- description: Write device state data to DynamoDB tables with IoT Rules.
  name: Amazon DynamoDB
json_schemas:
- name: AcceptCertificateTransferRequest
  property_count: 2
  slug: amazon-iot-core-accept-certificate-transfer-request
- name: AddThingToBillingGroupRequest
  property_count: 4
  slug: amazon-iot-core-add-thing-to-billing-group-request
- name: AddThingToThingGroupRequest
  property_count: 5
  slug: amazon-iot-core-add-thing-to-thing-group-request
- name: ApiIotdeviceadvisorTagResourceRequest
  property_count: 2
  slug: amazon-iot-core-api-iotdeviceadvisor-tag-resource-request
- name: ApiIotdeviceadvisorUntagResourceRequest
  property_count: 2
  slug: amazon-iot-core-api-iotdeviceadvisor-untag-resource-request
- name: ApiIotwirelessUntagResourceRequest
  property_count: 2
  slug: amazon-iot-core-api-iotwireless-untag-resource-request
- name: AttachPolicyRequest
  property_count: 2
  slug: amazon-iot-core-attach-policy-request
- name: AttachPrincipalPolicyRequest
  property_count: 2
  slug: amazon-iot-core-attach-principal-policy-request
- name: AttachThingPrincipalRequest
  property_count: 3
  slug: amazon-iot-core-attach-thing-principal-request
- name: CancelCertificateTransferRequest
  property_count: 1
  slug: amazon-iot-core-cancel-certificate-transfer-request
- name: CancelDetectMitigationActionsTaskRequest
  property_count: 1
  slug: amazon-iot-core-cancel-detect-mitigation-actions-task-request
- name: CancelJobExecutionRequest
  property_count: 5
  slug: amazon-iot-core-cancel-job-execution-request
- name: ClearDefaultAuthorizerRequest
  property_count: 0
  slug: amazon-iot-core-clear-default-authorizer-request
- name: ClearDefaultAuthorizerResponse
  property_count: 0
  slug: amazon-iot-core-clear-default-authorizer-response
- name: ConfirmTopicRuleDestinationRequest
  property_count: 1
  slug: amazon-iot-core-confirm-topic-rule-destination-request
- name: ConfirmTopicRuleDestinationResponse
  property_count: 0
  slug: amazon-iot-core-confirm-topic-rule-destination-response
- name: CreateAuthorizerRequest
  property_count: 8
  slug: amazon-iot-core-create-authorizer-request
- name: CreateCertificateFromCsrResponse
  property_count: 3
  slug: amazon-iot-core-create-certificate-from-csr-response
- name: CreateCustomMetricRequest
  property_count: 5
  slug: amazon-iot-core-create-custom-metric-request
- name: CreateCustomMetricResponse
  property_count: 2
  slug: amazon-iot-core-create-custom-metric-response
- name: CreateDimensionRequest
  property_count: 5
  slug: amazon-iot-core-create-dimension-request
- name: CreateDynamicThingGroupRequest
  property_count: 6
  slug: amazon-iot-core-create-dynamic-thing-group-request
- name: CreateDynamicThingGroupResponse
  property_count: 6
  slug: amazon-iot-core-create-dynamic-thing-group-response
- name: CreateFleetMetricRequest
  property_count: 10
  slug: amazon-iot-core-create-fleet-metric-request
- name: CreateJobRequest
  property_count: 17
  slug: amazon-iot-core-create-job-request
- name: CreateJobTemplateRequest
  property_count: 13
  slug: amazon-iot-core-create-job-template-request
- name: CreateJobTemplateResponse
  property_count: 2
  slug: amazon-iot-core-create-job-template-response
- name: CreateKeysAndCertificateRequest
  property_count: 1
  slug: amazon-iot-core-create-keys-and-certificate-request
- name: CreateKeysAndCertificateResponse
  property_count: 4
  slug: amazon-iot-core-create-keys-and-certificate-response
- name: CreateMitigationActionRequest
  property_count: 4
  slug: amazon-iot-core-create-mitigation-action-request
- name: CreateMitigationActionResponse
  property_count: 2
  slug: amazon-iot-core-create-mitigation-action-response
- name: CreatePolicyRequest
  property_count: 3
  slug: amazon-iot-core-create-policy-request
- name: CreatePolicyResponse
  property_count: 4
  slug: amazon-iot-core-create-policy-response
- name: CreatePolicyVersionRequest
  property_count: 3
  slug: amazon-iot-core-create-policy-version-request
- name: CreatePolicyVersionResponse
  property_count: 4
  slug: amazon-iot-core-create-policy-version-response
- name: CreateProvisioningTemplateRequest
  property_count: 8
  slug: amazon-iot-core-create-provisioning-template-request
- name: CreateProvisioningTemplateVersionRequest
  property_count: 3
  slug: amazon-iot-core-create-provisioning-template-version-request
- name: CreateProvisioningTemplateVersionResponse
  property_count: 4
  slug: amazon-iot-core-create-provisioning-template-version-response
- name: CreateRoleAliasRequest
  property_count: 4
  slug: amazon-iot-core-create-role-alias-request
- name: CreateRoleAliasResponse
  property_count: 2
  slug: amazon-iot-core-create-role-alias-response
- name: CreateScheduledAuditRequest
  property_count: 6
  slug: amazon-iot-core-create-scheduled-audit-request
- name: CreateSecurityProfileRequest
  property_count: 8
  slug: amazon-iot-core-create-security-profile-request
- name: CreateStreamRequest
  property_count: 5
  slug: amazon-iot-core-create-stream-request
- name: CreateStreamResponse
  property_count: 4
  slug: amazon-iot-core-create-stream-response
- name: CreateThingGroupRequest
  property_count: 4
  slug: amazon-iot-core-create-thing-group-request
- name: CreateThingTypeRequest
  property_count: 3
  slug: amazon-iot-core-create-thing-type-request
- name: CreateThingTypeResponse
  property_count: 3
  slug: amazon-iot-core-create-thing-type-response
- name: CreateTopicRuleDestinationRequest
  property_count: 1
  slug: amazon-iot-core-create-topic-rule-destination-request
- name: CreateTopicRuleRequest
  property_count: 3
  slug: amazon-iot-core-create-topic-rule-request
- name: DeleteBillingGroupRequest
  property_count: 2
  slug: amazon-iot-core-delete-billing-group-request
- name: DeleteCACertificateRequest
  property_count: 1
  slug: amazon-iot-core-delete-cacertificate-request
- name: DeleteCertificateRequest
  property_count: 2
  slug: amazon-iot-core-delete-certificate-request
- name: DeleteDynamicThingGroupRequest
  property_count: 2
  slug: amazon-iot-core-delete-dynamic-thing-group-request
- name: DeleteDynamicThingGroupResponse
  property_count: 0
  slug: amazon-iot-core-delete-dynamic-thing-group-response
- name: DeleteFleetMetricRequest
  property_count: 2
  slug: amazon-iot-core-delete-fleet-metric-request
- name: DeleteJobExecutionRequest
  property_count: 5
  slug: amazon-iot-core-delete-job-execution-request
- name: DeleteJobRequest
  property_count: 3
  slug: amazon-iot-core-delete-job-request
- name: DeleteJobTemplateRequest
  property_count: 1
  slug: amazon-iot-core-delete-job-template-request
- name: DeleteRegistrationCodeRequest
  property_count: 0
  slug: amazon-iot-core-delete-registration-code-request
- name: DeleteRegistrationCodeResponse
  property_count: 0
  slug: amazon-iot-core-delete-registration-code-response
- name: DeleteThingShadowRequest
  property_count: 2
  slug: amazon-iot-core-delete-thing-shadow-request
- name: DeleteThingShadowResponse
  property_count: 1
  slug: amazon-iot-core-delete-thing-shadow-response
- name: DeprecateThingTypeRequest
  property_count: 2
  slug: amazon-iot-core-deprecate-thing-type-request
- name: DescribeAuditMitigationActionsTaskResponse
  property_count: 7
  slug: amazon-iot-core-describe-audit-mitigation-actions-task-response
- name: DescribeBillingGroupResponse
  property_count: 6
  slug: amazon-iot-core-describe-billing-group-response
- name: DescribeCACertificateRequest
  property_count: 1
  slug: amazon-iot-core-describe-cacertificate-request
- name: DescribeCACertificateResponse
  property_count: 2
  slug: amazon-iot-core-describe-cacertificate-response
- name: DescribeCustomMetricResponse
  property_count: 6
  slug: amazon-iot-core-describe-custom-metric-response
- name: DescribeDefaultAuthorizerResponse
  property_count: 1
  slug: amazon-iot-core-describe-default-authorizer-response
- name: DescribeDimensionResponse
  property_count: 6
  slug: amazon-iot-core-describe-dimension-response
- name: DescribeEndpointRequest
  property_count: 1
  slug: amazon-iot-core-describe-endpoint-request
- name: DescribeEndpointResponse
  property_count: 1
  slug: amazon-iot-core-describe-endpoint-response
- name: DescribeEventConfigurationsRequest
  property_count: 0
  slug: amazon-iot-core-describe-event-configurations-request
- name: DescribeEventConfigurationsResponse
  property_count: 3
  slug: amazon-iot-core-describe-event-configurations-response
- name: DescribeFleetMetricResponse
  property_count: 13
  slug: amazon-iot-core-describe-fleet-metric-response
- name: DescribeIndexResponse
  property_count: 3
  slug: amazon-iot-core-describe-index-response
- name: DescribeJobTemplateResponse
  property_count: 13
  slug: amazon-iot-core-describe-job-template-response
- name: DescribeManagedJobTemplateRequest
  property_count: 2
  slug: amazon-iot-core-describe-managed-job-template-request
- name: DescribeManagedJobTemplateResponse
  property_count: 7
  slug: amazon-iot-core-describe-managed-job-template-response
- name: DescribeMitigationActionResponse
  property_count: 8
  slug: amazon-iot-core-describe-mitigation-action-response
- name: DescribeProvisioningTemplateResponse
  property_count: 11
  slug: amazon-iot-core-describe-provisioning-template-response
- name: DescribeProvisioningTemplateVersionResponse
  property_count: 4
  slug: amazon-iot-core-describe-provisioning-template-version-response
- name: DescribeScheduledAuditResponse
  property_count: 6
  slug: amazon-iot-core-describe-scheduled-audit-response
- name: DescribeSecurityProfileResponse
  property_count: 11
  slug: amazon-iot-core-describe-security-profile-response
- name: DescribeThingGroupResponse
  property_count: 10
  slug: amazon-iot-core-describe-thing-group-response
- name: DescribeThingRegistrationTaskResponse
  property_count: 12
  slug: amazon-iot-core-describe-thing-registration-task-response
- name: DescribeThingResponse
  property_count: 8
  slug: amazon-iot-core-describe-thing-response
- name: DescribeThingTypeResponse
  property_count: 5
  slug: amazon-iot-core-describe-thing-type-response
- name: DetachPolicyRequest
  property_count: 2
  slug: amazon-iot-core-detach-policy-request
- name: DetachPrincipalPolicyRequest
  property_count: 2
  slug: amazon-iot-core-detach-principal-policy-request
- name: DetachThingPrincipalRequest
  property_count: 2
  slug: amazon-iot-core-detach-thing-principal-request
- name: EnableTopicRuleRequest
  property_count: 1
  slug: amazon-iot-core-enable-topic-rule-request
- name: GetBehaviorModelTrainingSummariesRequest
  property_count: 3
  slug: amazon-iot-core-get-behavior-model-training-summaries-request
- name: GetBehaviorModelTrainingSummariesResponse
  property_count: 2
  slug: amazon-iot-core-get-behavior-model-training-summaries-response
- name: GetBucketsAggregationRequest
  property_count: 5
  slug: amazon-iot-core-get-buckets-aggregation-request
- name: GetDestinationResponse
  property_count: 6
  slug: amazon-iot-core-get-destination-response
- name: GetEffectivePoliciesRequest
  property_count: 3
  slug: amazon-iot-core-get-effective-policies-request
- name: GetEffectivePoliciesResponse
  property_count: 1
  slug: amazon-iot-core-get-effective-policies-response
- name: GetIndexingConfigurationRequest
  property_count: 0
  slug: amazon-iot-core-get-indexing-configuration-request
- name: GetIndexingConfigurationResponse
  property_count: 2
  slug: amazon-iot-core-get-indexing-configuration-response
- name: GetPercentilesRequest
  property_count: 5
  slug: amazon-iot-core-get-percentiles-request
- name: GetPolicyResponse
  property_count: 7
  slug: amazon-iot-core-get-policy-response
- name: GetPolicyVersionResponse
  property_count: 8
  slug: amazon-iot-core-get-policy-version-response
- name: GetRegistrationCodeRequest
  property_count: 0
  slug: amazon-iot-core-get-registration-code-request
- name: GetRegistrationCodeResponse
  property_count: 1
  slug: amazon-iot-core-get-registration-code-response
- name: GetResourceEventConfigurationRequest
  property_count: 3
  slug: amazon-iot-core-get-resource-event-configuration-request
- name: GetResourceEventConfigurationResponse
  property_count: 5
  slug: amazon-iot-core-get-resource-event-configuration-response
- name: GetStatisticsRequest
  property_count: 4
  slug: amazon-iot-core-get-statistics-request
- name: GetThingShadowRequest
  property_count: 2
  slug: amazon-iot-core-get-thing-shadow-request
- name: GetThingShadowResponse
  property_count: 1
  slug: amazon-iot-core-get-thing-shadow-response
- name: GetTopicRuleResponse
  property_count: 2
  slug: amazon-iot-core-get-topic-rule-response
- name: ListActiveViolationsRequest
  property_count: 7
  slug: amazon-iot-core-list-active-violations-request
- name: ListActiveViolationsResponse
  property_count: 2
  slug: amazon-iot-core-list-active-violations-response
- name: ListAttachedPoliciesRequest
  property_count: 4
  slug: amazon-iot-core-list-attached-policies-request
- name: ListAttachedPoliciesResponse
  property_count: 2
  slug: amazon-iot-core-list-attached-policies-response
- name: ListAuditFindingsRequest
  property_count: 8
  slug: amazon-iot-core-list-audit-findings-request
- name: ListAuthorizersRequest
  property_count: 4
  slug: amazon-iot-core-list-authorizers-request
- name: ListAuthorizersResponse
  property_count: 2
  slug: amazon-iot-core-list-authorizers-response
- name: ListBillingGroupsRequest
  property_count: 3
  slug: amazon-iot-core-list-billing-groups-request
- name: ListCACertificatesRequest
  property_count: 4
  slug: amazon-iot-core-list-cacertificates-request
- name: ListCACertificatesResponse
  property_count: 2
  slug: amazon-iot-core-list-cacertificates-response
- name: ListCertificatesByCARequest
  property_count: 4
  slug: amazon-iot-core-list-certificates-by-carequest
- name: ListCertificatesByCAResponse
  property_count: 2
  slug: amazon-iot-core-list-certificates-by-caresponse
- name: ListCertificatesRequest
  property_count: 3
  slug: amazon-iot-core-list-certificates-request
- name: ListCustomMetricsRequest
  property_count: 2
  slug: amazon-iot-core-list-custom-metrics-request
- name: ListCustomMetricsResponse
  property_count: 2
  slug: amazon-iot-core-list-custom-metrics-response
- name: ListDetectMitigationActionsExecutionsRequest
  property_count: 7
  slug: amazon-iot-core-list-detect-mitigation-actions-executions-request
- name: ListDetectMitigationActionsExecutionsResponse
  property_count: 2
  slug: amazon-iot-core-list-detect-mitigation-actions-executions-response
- name: ListDetectMitigationActionsTasksRequest
  property_count: 4
  slug: amazon-iot-core-list-detect-mitigation-actions-tasks-request
- name: ListDetectMitigationActionsTasksResponse
  property_count: 2
  slug: amazon-iot-core-list-detect-mitigation-actions-tasks-response
- name: ListDimensionsRequest
  property_count: 2
  slug: amazon-iot-core-list-dimensions-request
- name: ListDimensionsResponse
  property_count: 2
  slug: amazon-iot-core-list-dimensions-response
- name: ListFleetMetricsRequest
  property_count: 2
  slug: amazon-iot-core-list-fleet-metrics-request
- name: ListFleetMetricsResponse
  property_count: 2
  slug: amazon-iot-core-list-fleet-metrics-response
- name: ListJobExecutionsForThingRequest
  property_count: 6
  slug: amazon-iot-core-list-job-executions-for-thing-request
- name: ListJobTemplatesRequest
  property_count: 2
  slug: amazon-iot-core-list-job-templates-request
- name: ListJobTemplatesResponse
  property_count: 2
  slug: amazon-iot-core-list-job-templates-response
- name: ListJobsRequest
  property_count: 7
  slug: amazon-iot-core-list-jobs-request
- name: ListManagedJobTemplatesRequest
  property_count: 3
  slug: amazon-iot-core-list-managed-job-templates-request
- name: ListManagedJobTemplatesResponse
  property_count: 2
  slug: amazon-iot-core-list-managed-job-templates-response
- name: ListMetricValuesRequest
  property_count: 8
  slug: amazon-iot-core-list-metric-values-request
- name: ListMetricValuesResponse
  property_count: 2
  slug: amazon-iot-core-list-metric-values-response
- name: ListMitigationActionsRequest
  property_count: 3
  slug: amazon-iot-core-list-mitigation-actions-request
- name: ListMitigationActionsResponse
  property_count: 2
  slug: amazon-iot-core-list-mitigation-actions-response
- name: ListOutgoingCertificatesRequest
  property_count: 3
  slug: amazon-iot-core-list-outgoing-certificates-request
- name: ListOutgoingCertificatesResponse
  property_count: 2
  slug: amazon-iot-core-list-outgoing-certificates-response
- name: ListPolicyPrincipalsRequest
  property_count: 4
  slug: amazon-iot-core-list-policy-principals-request
- name: ListPolicyPrincipalsResponse
  property_count: 2
  slug: amazon-iot-core-list-policy-principals-response
- name: ListPrincipalPoliciesRequest
  property_count: 4
  slug: amazon-iot-core-list-principal-policies-request
- name: ListPrincipalPoliciesResponse
  property_count: 2
  slug: amazon-iot-core-list-principal-policies-response
- name: ListPrincipalThingsRequest
  property_count: 3
  slug: amazon-iot-core-list-principal-things-request
- name: ListPrincipalThingsV2Request
  property_count: 4
  slug: amazon-iot-core-list-principal-things-v2-request
- name: ListPrincipalThingsV2Response
  property_count: 2
  slug: amazon-iot-core-list-principal-things-v2-response
- name: ListRoleAliasesRequest
  property_count: 3
  slug: amazon-iot-core-list-role-aliases-request
- name: ListRoleAliasesResponse
  property_count: 2
  slug: amazon-iot-core-list-role-aliases-response
- name: ListSecurityProfilesForTargetRequest
  property_count: 4
  slug: amazon-iot-core-list-security-profiles-for-target-request
- name: ListSecurityProfilesForTargetResponse
  property_count: 2
  slug: amazon-iot-core-list-security-profiles-for-target-response
- name: ListSecurityProfilesRequest
  property_count: 4
  slug: amazon-iot-core-list-security-profiles-request
- name: ListStreamsRequest
  property_count: 3
  slug: amazon-iot-core-list-streams-request
- name: ListStreamsResponse
  property_count: 2
  slug: amazon-iot-core-list-streams-response
- name: ListTagsForResourceRequest
  property_count: 2
  slug: amazon-iot-core-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 2
  slug: amazon-iot-core-list-tags-for-resource-response
- name: ListTargetsForPolicyRequest
  property_count: 3
  slug: amazon-iot-core-list-targets-for-policy-request
- name: ListTargetsForPolicyResponse
  property_count: 2
  slug: amazon-iot-core-list-targets-for-policy-response
- name: ListThingGroupsRequest
  property_count: 5
  slug: amazon-iot-core-list-thing-groups-request
- name: ListThingPrincipalsRequest
  property_count: 3
  slug: amazon-iot-core-list-thing-principals-request
- name: ListThingRegistrationTaskReportsRequest
  property_count: 4
  slug: amazon-iot-core-list-thing-registration-task-reports-request
- name: ListThingRegistrationTaskReportsResponse
  property_count: 3
  slug: amazon-iot-core-list-thing-registration-task-reports-response
- name: ListThingRegistrationTasksRequest
  property_count: 3
  slug: amazon-iot-core-list-thing-registration-tasks-request
- name: ListThingRegistrationTasksResponse
  property_count: 2
  slug: amazon-iot-core-list-thing-registration-tasks-response
- name: ListThingTypesRequest
  property_count: 3
  slug: amazon-iot-core-list-thing-types-request
- name: ListThingTypesResponse
  property_count: 2
  slug: amazon-iot-core-list-thing-types-response
- name: ListThingsInBillingGroupRequest
  property_count: 3
  slug: amazon-iot-core-list-things-in-billing-group-request
- name: ListThingsInThingGroupRequest
  property_count: 4
  slug: amazon-iot-core-list-things-in-thing-group-request
- name: ListThingsRequest
  property_count: 6
  slug: amazon-iot-core-list-things-request
- name: ListTopicRuleDestinationsRequest
  property_count: 2
  slug: amazon-iot-core-list-topic-rule-destinations-request
- name: ListTopicRuleDestinationsResponse
  property_count: 2
  slug: amazon-iot-core-list-topic-rule-destinations-response
- name: ListTopicRulesRequest
  property_count: 4
  slug: amazon-iot-core-list-topic-rules-request
- name: ListTopicRulesResponse
  property_count: 2
  slug: amazon-iot-core-list-topic-rules-response
- name: ListViolationEventsRequest
  property_count: 9
  slug: amazon-iot-core-list-violation-events-request
- name: ListViolationEventsResponse
  property_count: 2
  slug: amazon-iot-core-list-violation-events-response
- name: PutVerificationStateOnViolationRequest
  property_count: 3
  slug: amazon-iot-core-put-verification-state-on-violation-request
- name: PutVerificationStateOnViolationResponse
  property_count: 0
  slug: amazon-iot-core-put-verification-state-on-violation-response
- name: RegisterCACertificateRequest
  property_count: 7
  slug: amazon-iot-core-register-cacertificate-request
- name: RegisterCACertificateResponse
  property_count: 2
  slug: amazon-iot-core-register-cacertificate-response
- name: RegisterCertificateRequest
  property_count: 4
  slug: amazon-iot-core-register-certificate-request
- name: RegisterCertificateResponse
  property_count: 2
  slug: amazon-iot-core-register-certificate-response
- name: RegisterCertificateWithoutCARequest
  property_count: 2
  slug: amazon-iot-core-register-certificate-without-carequest
- name: RegisterCertificateWithoutCAResponse
  property_count: 2
  slug: amazon-iot-core-register-certificate-without-caresponse
- name: RejectCertificateTransferRequest
  property_count: 2
  slug: amazon-iot-core-reject-certificate-transfer-request
- name: ReplaceTopicRuleRequest
  property_count: 2
  slug: amazon-iot-core-replace-topic-rule-request
- name: Amazon IoT Core Thing Definition
  property_count: 12
  slug: amazon-iot-core
- name: SearchIndexRequest
  property_count: 5
  slug: amazon-iot-core-search-index-request
- name: SearchIndexResponse
  property_count: 3
  slug: amazon-iot-core-search-index-response
- name: SetDefaultAuthorizerRequest
  property_count: 1
  slug: amazon-iot-core-set-default-authorizer-request
- name: SetDefaultAuthorizerResponse
  property_count: 2
  slug: amazon-iot-core-set-default-authorizer-response
- name: StartDetectMitigationActionsTaskRequest
  property_count: 7
  slug: amazon-iot-core-start-detect-mitigation-actions-task-request
- name: StartThingRegistrationTaskRequest
  property_count: 4
  slug: amazon-iot-core-start-thing-registration-task-request
- name: TagResourceRequest
  property_count: 2
  slug: amazon-iot-core-tag-resource-request
- name: TestAuthorizationRequest
  property_count: 6
  slug: amazon-iot-core-test-authorization-request
- name: TestAuthorizationResponse
  property_count: 1
  slug: amazon-iot-core-test-authorization-response
- name: TestInvokeAuthorizerRequest
  property_count: 6
  slug: amazon-iot-core-test-invoke-authorizer-request
- name: TestInvokeAuthorizerResponse
  property_count: 5
  slug: amazon-iot-core-test-invoke-authorizer-response
- name: TransferCertificateRequest
  property_count: 3
  slug: amazon-iot-core-transfer-certificate-request
- name: TransferCertificateResponse
  property_count: 1
  slug: amazon-iot-core-transfer-certificate-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-iot-core-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-iot-core-untag-resource-response
- name: UpdateAccountAuditConfigurationRequest
  property_count: 3
  slug: amazon-iot-core-update-account-audit-configuration-request
- name: UpdateAuthorizerRequest
  property_count: 6
  slug: amazon-iot-core-update-authorizer-request
- name: UpdateBillingGroupRequest
  property_count: 3
  slug: amazon-iot-core-update-billing-group-request
- name: UpdateCACertificateRequest
  property_count: 5
  slug: amazon-iot-core-update-cacertificate-request
- name: UpdateCertificateRequest
  property_count: 2
  slug: amazon-iot-core-update-certificate-request
- name: UpdateCustomMetricRequest
  property_count: 2
  slug: amazon-iot-core-update-custom-metric-request
- name: UpdateCustomMetricResponse
  property_count: 6
  slug: amazon-iot-core-update-custom-metric-response
- name: UpdateDestinationRequest
  property_count: 5
  slug: amazon-iot-core-update-destination-request
- name: UpdateDimensionRequest
  property_count: 2
  slug: amazon-iot-core-update-dimension-request
- name: UpdateDimensionResponse
  property_count: 6
  slug: amazon-iot-core-update-dimension-response
- name: UpdateDynamicThingGroupRequest
  property_count: 6
  slug: amazon-iot-core-update-dynamic-thing-group-request
- name: UpdateDynamicThingGroupResponse
  property_count: 1
  slug: amazon-iot-core-update-dynamic-thing-group-response
- name: UpdateEventConfigurationsRequest
  property_count: 1
  slug: amazon-iot-core-update-event-configurations-request
- name: UpdateFleetMetricRequest
  property_count: 10
  slug: amazon-iot-core-update-fleet-metric-request
- name: UpdateIndexingConfigurationRequest
  property_count: 2
  slug: amazon-iot-core-update-indexing-configuration-request
- name: UpdateIndexingConfigurationResponse
  property_count: 0
  slug: amazon-iot-core-update-indexing-configuration-response
- name: UpdateJobExecutionRequest
  property_count: 9
  slug: amazon-iot-core-update-job-execution-request
- name: UpdateMitigationActionRequest
  property_count: 3
  slug: amazon-iot-core-update-mitigation-action-request
- name: UpdateProvisioningTemplateRequest
  property_count: 7
  slug: amazon-iot-core-update-provisioning-template-request
- name: UpdateResourceEventConfigurationRequest
  property_count: 8
  slug: amazon-iot-core-update-resource-event-configuration-request
- name: UpdateRoleAliasRequest
  property_count: 3
  slug: amazon-iot-core-update-role-alias-request
- name: UpdateRoleAliasResponse
  property_count: 2
  slug: amazon-iot-core-update-role-alias-response
- name: UpdateScheduledAuditRequest
  property_count: 5
  slug: amazon-iot-core-update-scheduled-audit-request
- name: UpdateSecurityProfileRequest
  property_count: 12
  slug: amazon-iot-core-update-security-profile-request
- name: UpdateSecurityProfileResponse
  property_count: 11
  slug: amazon-iot-core-update-security-profile-response
- name: UpdateStreamRequest
  property_count: 4
  slug: amazon-iot-core-update-stream-request
- name: UpdateStreamResponse
  property_count: 4
  slug: amazon-iot-core-update-stream-response
- name: UpdateThingGroupsForThingRequest
  property_count: 4
  slug: amazon-iot-core-update-thing-groups-for-thing-request
- name: UpdateThingRequest
  property_count: 5
  slug: amazon-iot-core-update-thing-request
- name: UpdateThingShadowRequest
  property_count: 3
  slug: amazon-iot-core-update-thing-shadow-request
- name: UpdateThingShadowResponse
  property_count: 1
  slug: amazon-iot-core-update-thing-shadow-response
- name: UpdateTopicRuleDestinationRequest
  property_count: 2
  slug: amazon-iot-core-update-topic-rule-destination-request
- name: ValidateSecurityProfileBehaviorsRequest
  property_count: 1
  slug: amazon-iot-core-validate-security-profile-behaviors-request
- name: ValidateSecurityProfileBehaviorsResponse
  property_count: 2
  slug: amazon-iot-core-validate-security-profile-behaviors-response
- name: AbortCriteriaList
  property_count: 0
  slug: iot-core-abort-criteria-list
- name: ActionList
  property_count: 0
  slug: iot-core-action-list
- name: Action
  property_count: 23
  slug: iot-core-action
- name: AddThingToBillingGroupResponse
  property_count: 0
  slug: iot-core-add-thing-to-billing-group-response
- name: AddThingToThingGroupResponse
  property_count: 0
  slug: iot-core-add-thing-to-thing-group-response
- name: AddThingsToThingGroupParams
  property_count: 2
  slug: iot-core-add-things-to-thing-group-params
- name: AggregationTypeName
  property_count: 0
  slug: iot-core-aggregation-type-name
- name: AggregationTypeValues
  property_count: 0
  slug: iot-core-aggregation-type-values
- name: AlertTarget
  property_count: 2
  slug: iot-core-alert-target
- name: AssociateTargetsWithJobResponse
  property_count: 3
  slug: iot-core-associate-targets-with-job-response
- name: AttachSecurityProfileResponse
  property_count: 0
  slug: iot-core-attach-security-profile-response
- name: AttachThingPrincipalResponse
  property_count: 0
  slug: iot-core-attach-thing-principal-response
- name: AttributePayload
  property_count: 2
  slug: iot-core-attribute-payload
- name: Attributes
  property_count: 0
  slug: iot-core-attributes
- name: AwsJobAbortCriteriaList
  property_count: 0
  slug: iot-core-aws-job-abort-criteria-list
- name: AwsJobExponentialRolloutRate
  property_count: 3
  slug: iot-core-aws-job-exponential-rollout-rate
- name: Behavior
  property_count: 5
  slug: iot-core-behavior
- name: CancelAuditMitigationActionsTaskResponse
  property_count: 0
  slug: iot-core-cancel-audit-mitigation-actions-task-response
- name: CancelAuditTaskResponse
  property_count: 0
  slug: iot-core-cancel-audit-task-response
- name: CancelDetectMitigationActionsTaskResponse
  property_count: 0
  slug: iot-core-cancel-detect-mitigation-actions-task-response
- name: CancelJobResponse
  property_count: 3
  slug: iot-core-cancel-job-response
- name: ClearDefaultAuthorizerResponse
  property_count: 0
  slug: iot-core-clear-default-authorizer-response
- name: ConfirmTopicRuleDestinationResponse
  property_count: 0
  slug: iot-core-confirm-topic-rule-destination-response
- name: CreateAuditSuppressionResponse
  property_count: 0
  slug: iot-core-create-audit-suppression-response
- name: CreateAuthorizerResponse
  property_count: 2
  slug: iot-core-create-authorizer-response
- name: CreateBillingGroupResponse
  property_count: 3
  slug: iot-core-create-billing-group-response
- name: CreateCertificateFromCsrResponse
  property_count: 3
  slug: iot-core-create-certificate-from-csr-response
- name: CreateCustomMetricResponse
  property_count: 2
  slug: iot-core-create-custom-metric-response
- name: CreateDimensionResponse
  property_count: 2
  slug: iot-core-create-dimension-response
- name: CreateDomainConfigurationResponse
  property_count: 2
  slug: iot-core-create-domain-configuration-response
- name: CreateDynamicThingGroupResponse
  property_count: 6
  slug: iot-core-create-dynamic-thing-group-response
- name: CreateFleetMetricResponse
  property_count: 2
  slug: iot-core-create-fleet-metric-response
- name: CreateJobResponse
  property_count: 3
  slug: iot-core-create-job-response
- name: CreateJobTemplateResponse
  property_count: 2
  slug: iot-core-create-job-template-response
- name: CreateKeysAndCertificateResponse
  property_count: 4
  slug: iot-core-create-keys-and-certificate-response
- name: CreateMitigationActionResponse
  property_count: 2
  slug: iot-core-create-mitigation-action-response
- name: CreateOTAUpdateResponse
  property_count: 5
  slug: iot-core-create-o-t-a-update-response
- name: CreatePolicyResponse
  property_count: 4
  slug: iot-core-create-policy-response
- name: CreatePolicyVersionResponse
  property_count: 4
  slug: iot-core-create-policy-version-response
- name: CreateProvisioningClaimResponse
  property_count: 4
  slug: iot-core-create-provisioning-claim-response
- name: CreateProvisioningTemplateResponse
  property_count: 3
  slug: iot-core-create-provisioning-template-response
- name: CreateProvisioningTemplateVersionResponse
  property_count: 4
  slug: iot-core-create-provisioning-template-version-response
- name: CreateRoleAliasResponse
  property_count: 2
  slug: iot-core-create-role-alias-response
- name: CreateScheduledAuditResponse
  property_count: 1
  slug: iot-core-create-scheduled-audit-response
- name: CreateSecurityProfileResponse
  property_count: 2
  slug: iot-core-create-security-profile-response
- name: CreateStreamResponse
  property_count: 4
  slug: iot-core-create-stream-response
- name: CreateThingGroupResponse
  property_count: 3
  slug: iot-core-create-thing-group-response
- name: CreateThingResponse
  property_count: 3
  slug: iot-core-create-thing-response
- name: CreateThingTypeResponse
  property_count: 3
  slug: iot-core-create-thing-type-response
- name: CreateTopicRuleDestinationResponse
  property_count: 1
  slug: iot-core-create-topic-rule-destination-response
- name: DeleteAccountAuditConfigurationResponse
  property_count: 0
  slug: iot-core-delete-account-audit-configuration-response
- name: DeleteAuditSuppressionResponse
  property_count: 0
  slug: iot-core-delete-audit-suppression-response
- name: DeleteAuthorizerResponse
  property_count: 0
  slug: iot-core-delete-authorizer-response
- name: DeleteBillingGroupResponse
  property_count: 0
  slug: iot-core-delete-billing-group-response
- name: DeleteCACertificateResponse
  property_count: 0
  slug: iot-core-delete-c-a-certificate-response
- name: DeleteCustomMetricResponse
  property_count: 0
  slug: iot-core-delete-custom-metric-response
- name: DeleteDimensionResponse
  property_count: 0
  slug: iot-core-delete-dimension-response
- name: DeleteDomainConfigurationResponse
  property_count: 0
  slug: iot-core-delete-domain-configuration-response
- name: DeleteDynamicThingGroupResponse
  property_count: 0
  slug: iot-core-delete-dynamic-thing-group-response
- name: DeleteMitigationActionResponse
  property_count: 0
  slug: iot-core-delete-mitigation-action-response
- name: DeleteOTAUpdateResponse
  property_count: 0
  slug: iot-core-delete-o-t-a-update-response
- name: DeleteProvisioningTemplateResponse
  property_count: 0
  slug: iot-core-delete-provisioning-template-response
- name: DeleteProvisioningTemplateVersionResponse
  property_count: 0
  slug: iot-core-delete-provisioning-template-version-response
- name: DeleteRegistrationCodeResponse
  property_count: 0
  slug: iot-core-delete-registration-code-response
- name: DeleteRoleAliasResponse
  property_count: 0
  slug: iot-core-delete-role-alias-response
- name: DeleteScheduledAuditResponse
  property_count: 0
  slug: iot-core-delete-scheduled-audit-response
- name: DeleteSecurityProfileResponse
  property_count: 0
  slug: iot-core-delete-security-profile-response
- name: DeleteStreamResponse
  property_count: 0
  slug: iot-core-delete-stream-response
- name: DeleteThingGroupResponse
  property_count: 0
  slug: iot-core-delete-thing-group-response
- name: DeleteThingResponse
  property_count: 0
  slug: iot-core-delete-thing-response
- name: DeleteThingTypeResponse
  property_count: 0
  slug: iot-core-delete-thing-type-response
- name: DeleteTopicRuleDestinationResponse
  property_count: 0
  slug: iot-core-delete-topic-rule-destination-response
- name: DeprecateThingTypeResponse
  property_count: 0
  slug: iot-core-deprecate-thing-type-response
- name: DescribeAccountAuditConfigurationResponse
  property_count: 3
  slug: iot-core-describe-account-audit-configuration-response
- name: DescribeAuditFindingResponse
  property_count: 1
  slug: iot-core-describe-audit-finding-response
- name: DescribeAuditMitigationActionsTaskResponse
  property_count: 7
  slug: iot-core-describe-audit-mitigation-actions-task-response
- name: DescribeAuditSuppressionResponse
  property_count: 5
  slug: iot-core-describe-audit-suppression-response
- name: DescribeAuditTaskResponse
  property_count: 6
  slug: iot-core-describe-audit-task-response
- name: DescribeAuthorizerResponse
  property_count: 1
  slug: iot-core-describe-authorizer-response
- name: DescribeBillingGroupResponse
  property_count: 6
  slug: iot-core-describe-billing-group-response
- name: DescribeCACertificateResponse
  property_count: 2
  slug: iot-core-describe-c-a-certificate-response
- name: DescribeCertificateResponse
  property_count: 1
  slug: iot-core-describe-certificate-response
- name: DescribeCustomMetricResponse
  property_count: 6
  slug: iot-core-describe-custom-metric-response
- name: DescribeDefaultAuthorizerResponse
  property_count: 1
  slug: iot-core-describe-default-authorizer-response
- name: DescribeDetectMitigationActionsTaskResponse
  property_count: 1
  slug: iot-core-describe-detect-mitigation-actions-task-response
- name: DescribeDimensionResponse
  property_count: 6
  slug: iot-core-describe-dimension-response
- name: DescribeDomainConfigurationResponse
  property_count: 9
  slug: iot-core-describe-domain-configuration-response
- name: DescribeEndpointResponse
  property_count: 1
  slug: iot-core-describe-endpoint-response
- name: DescribeEventConfigurationsResponse
  property_count: 3
  slug: iot-core-describe-event-configurations-response
- name: DescribeFleetMetricResponse
  property_count: 13
  slug: iot-core-describe-fleet-metric-response
- name: DescribeIndexResponse
  property_count: 3
  slug: iot-core-describe-index-response
- name: DescribeJobExecutionResponse
  property_count: 1
  slug: iot-core-describe-job-execution-response
- name: DescribeJobResponse
  property_count: 2
  slug: iot-core-describe-job-response
- name: DescribeJobTemplateResponse
  property_count: 12
  slug: iot-core-describe-job-template-response
- name: DescribeManagedJobTemplateResponse
  property_count: 7
  slug: iot-core-describe-managed-job-template-response
- name: DescribeMitigationActionResponse
  property_count: 8
  slug: iot-core-describe-mitigation-action-response
- name: DescribeProvisioningTemplateResponse
  property_count: 11
  slug: iot-core-describe-provisioning-template-response
- name: DescribeProvisioningTemplateVersionResponse
  property_count: 4
  slug: iot-core-describe-provisioning-template-version-response
- name: DescribeRoleAliasResponse
  property_count: 1
  slug: iot-core-describe-role-alias-response
- name: DescribeScheduledAuditResponse
  property_count: 6
  slug: iot-core-describe-scheduled-audit-response
- name: DescribeSecurityProfileResponse
  property_count: 10
  slug: iot-core-describe-security-profile-response
- name: DescribeStreamResponse
  property_count: 1
  slug: iot-core-describe-stream-response
- name: DescribeThingGroupResponse
  property_count: 10
  slug: iot-core-describe-thing-group-response
- name: DescribeThingRegistrationTaskResponse
  property_count: 12
  slug: iot-core-describe-thing-registration-task-response
- name: DescribeThingResponse
  property_count: 8
  slug: iot-core-describe-thing-response
- name: DescribeThingTypeResponse
  property_count: 5
  slug: iot-core-describe-thing-type-response
- name: DetachSecurityProfileResponse
  property_count: 0
  slug: iot-core-detach-security-profile-response
- name: DetachThingPrincipalResponse
  property_count: 0
  slug: iot-core-detach-thing-principal-response
- name: EnableIoTLoggingParams
  property_count: 2
  slug: iot-core-enable-io-t-logging-params
- name: ExponentialRolloutRate
  property_count: 3
  slug: iot-core-exponential-rollout-rate
- name: GetBehaviorModelTrainingSummariesResponse
  property_count: 2
  slug: iot-core-get-behavior-model-training-summaries-response
- name: GetBucketsAggregationResponse
  property_count: 2
  slug: iot-core-get-buckets-aggregation-response
- name: GetCardinalityResponse
  property_count: 1
  slug: iot-core-get-cardinality-response
- name: GetEffectivePoliciesResponse
  property_count: 1
  slug: iot-core-get-effective-policies-response
- name: GetIndexingConfigurationResponse
  property_count: 2
  slug: iot-core-get-indexing-configuration-response
- name: GetJobDocumentResponse
  property_count: 1
  slug: iot-core-get-job-document-response
- name: GetLoggingOptionsResponse
  property_count: 2
  slug: iot-core-get-logging-options-response
- name: GetOTAUpdateResponse
  property_count: 1
  slug: iot-core-get-o-t-a-update-response
- name: GetPercentilesResponse
  property_count: 1
  slug: iot-core-get-percentiles-response
- name: GetPolicyResponse
  property_count: 7
  slug: iot-core-get-policy-response
- name: GetPolicyVersionResponse
  property_count: 8
  slug: iot-core-get-policy-version-response
- name: GetRegistrationCodeResponse
  property_count: 1
  slug: iot-core-get-registration-code-response
- name: GetStatisticsResponse
  property_count: 1
  slug: iot-core-get-statistics-response
- name: GetTopicRuleDestinationResponse
  property_count: 1
  slug: iot-core-get-topic-rule-destination-response
- name: GetTopicRuleResponse
  property_count: 2
  slug: iot-core-get-topic-rule-response
- name: GetV2LoggingOptionsResponse
  property_count: 3
  slug: iot-core-get-v2-logging-options-response
- name: HttpUrlDestinationConfiguration
  property_count: 1
  slug: iot-core-http-url-destination-configuration
- name: IssuerCertificateIdentifier
  property_count: 3
  slug: iot-core-issuer-certificate-identifier
- name: JobEndBehavior
  property_count: 0
  slug: iot-core-job-end-behavior
- name: ListActiveViolationsResponse
  property_count: 2
  slug: iot-core-list-active-violations-response
- name: ListAttachedPoliciesResponse
  property_count: 2
  slug: iot-core-list-attached-policies-response
- name: ListAuditFindingsResponse
  property_count: 2
  slug: iot-core-list-audit-findings-response
- name: ListAuditMitigationActionsExecutionsResponse
  property_count: 2
  slug: iot-core-list-audit-mitigation-actions-executions-response
- name: ListAuditMitigationActionsTasksResponse
  property_count: 2
  slug: iot-core-list-audit-mitigation-actions-tasks-response
- name: ListAuditSuppressionsResponse
  property_count: 2
  slug: iot-core-list-audit-suppressions-response
- name: ListAuditTasksResponse
  property_count: 2
  slug: iot-core-list-audit-tasks-response
- name: ListAuthorizersResponse
  property_count: 2
  slug: iot-core-list-authorizers-response
- name: ListBillingGroupsResponse
  property_count: 2
  slug: iot-core-list-billing-groups-response
- name: ListCACertificatesResponse
  property_count: 2
  slug: iot-core-list-c-a-certificates-response
- name: ListCertificatesByCAResponse
  property_count: 2
  slug: iot-core-list-certificates-by-c-a-response
- name: ListCertificatesResponse
  property_count: 2
  slug: iot-core-list-certificates-response
- name: ListCustomMetricsResponse
  property_count: 2
  slug: iot-core-list-custom-metrics-response
- name: ListDetectMitigationActionsExecutionsResponse
  property_count: 2
  slug: iot-core-list-detect-mitigation-actions-executions-response
- name: ListDetectMitigationActionsTasksResponse
  property_count: 2
  slug: iot-core-list-detect-mitigation-actions-tasks-response
- name: ListDimensionsResponse
  property_count: 2
  slug: iot-core-list-dimensions-response
- name: ListDomainConfigurationsResponse
  property_count: 2
  slug: iot-core-list-domain-configurations-response
- name: ListFleetMetricsResponse
  property_count: 2
  slug: iot-core-list-fleet-metrics-response
- name: ListIndicesResponse
  property_count: 2
  slug: iot-core-list-indices-response
- name: ListJobExecutionsForJobResponse
  property_count: 2
  slug: iot-core-list-job-executions-for-job-response
- name: ListJobExecutionsForThingResponse
  property_count: 2
  slug: iot-core-list-job-executions-for-thing-response
- name: ListJobTemplatesResponse
  property_count: 2
  slug: iot-core-list-job-templates-response
- name: ListJobsResponse
  property_count: 2
  slug: iot-core-list-jobs-response
- name: ListManagedJobTemplatesResponse
  property_count: 2
  slug: iot-core-list-managed-job-templates-response
- name: ListMetricValuesResponse
  property_count: 2
  slug: iot-core-list-metric-values-response
- name: ListMitigationActionsResponse
  property_count: 2
  slug: iot-core-list-mitigation-actions-response
- name: ListOTAUpdatesResponse
  property_count: 2
  slug: iot-core-list-o-t-a-updates-response
- name: ListOutgoingCertificatesResponse
  property_count: 2
  slug: iot-core-list-outgoing-certificates-response
- name: ListPoliciesResponse
  property_count: 2
  slug: iot-core-list-policies-response
- name: ListPolicyPrincipalsResponse
  property_count: 2
  slug: iot-core-list-policy-principals-response
- name: ListPolicyVersionsResponse
  property_count: 1
  slug: iot-core-list-policy-versions-response
- name: ListPrincipalPoliciesResponse
  property_count: 2
  slug: iot-core-list-principal-policies-response
- name: ListPrincipalThingsResponse
  property_count: 2
  slug: iot-core-list-principal-things-response
- name: ListProvisioningTemplateVersionsResponse
  property_count: 2
  slug: iot-core-list-provisioning-template-versions-response
- name: ListProvisioningTemplatesResponse
  property_count: 2
  slug: iot-core-list-provisioning-templates-response
- name: ListRelatedResourcesForAuditFindingResponse
  property_count: 2
  slug: iot-core-list-related-resources-for-audit-finding-response
- name: ListRoleAliasesResponse
  property_count: 2
  slug: iot-core-list-role-aliases-response
- name: ListScheduledAuditsResponse
  property_count: 2
  slug: iot-core-list-scheduled-audits-response
- name: ListSecurityProfilesForTargetResponse
  property_count: 2
  slug: iot-core-list-security-profiles-for-target-response
- name: ListSecurityProfilesResponse
  property_count: 2
  slug: iot-core-list-security-profiles-response
- name: ListStreamsResponse
  property_count: 2
  slug: iot-core-list-streams-response
- name: ListTagsForResourceResponse
  property_count: 2
  slug: iot-core-list-tags-for-resource-response
- name: ListTargetsForPolicyResponse
  property_count: 2
  slug: iot-core-list-targets-for-policy-response
- name: ListTargetsForSecurityProfileResponse
  property_count: 2
  slug: iot-core-list-targets-for-security-profile-response
- name: ListThingGroupsForThingResponse
  property_count: 2
  slug: iot-core-list-thing-groups-for-thing-response
- name: ListThingGroupsResponse
  property_count: 2
  slug: iot-core-list-thing-groups-response
- name: ListThingPrincipalsResponse
  property_count: 2
  slug: iot-core-list-thing-principals-response
- name: ListThingRegistrationTaskReportsResponse
  property_count: 3
  slug: iot-core-list-thing-registration-task-reports-response
- name: ListThingRegistrationTasksResponse
  property_count: 2
  slug: iot-core-list-thing-registration-tasks-response
- name: ListThingTypesResponse
  property_count: 2
  slug: iot-core-list-thing-types-response
- name: ListThingsInBillingGroupResponse
  property_count: 2
  slug: iot-core-list-things-in-billing-group-response
- name: ListThingsInThingGroupResponse
  property_count: 2
  slug: iot-core-list-things-in-thing-group-response
- name: ListThingsResponse
  property_count: 2
  slug: iot-core-list-things-response
- name: ListTopicRuleDestinationsResponse
  property_count: 2
  slug: iot-core-list-topic-rule-destinations-response
- name: ListTopicRulesResponse
  property_count: 2
  slug: iot-core-list-topic-rules-response
- name: MaintenanceWindow
  property_count: 2
  slug: iot-core-maintenance-window
- name: MaintenanceWindows
  property_count: 0
  slug: iot-core-maintenance-windows
- name: MetricToRetain
  property_count: 2
  slug: iot-core-metric-to-retain
- name: OTAUpdateFile
  property_count: 6
  slug: iot-core-o-t-a-update-file
- name: PolicyVersionIdentifier
  property_count: 2
  slug: iot-core-policy-version-identifier
- name: Protocol
  property_count: 0
  slug: iot-core-protocol
- name: PublishFindingToSnsParams
  property_count: 1
  slug: iot-core-publish-finding-to-sns-params
- name: ReplaceDefaultPolicyVersionParams
  property_count: 1
  slug: iot-core-replace-default-policy-version-params
- name: RetryCriteriaList
  property_count: 0
  slug: iot-core-retry-criteria-list
- name: SearchableAttributes
  property_count: 0
  slug: iot-core-searchable-attributes
- name: StreamFile
  property_count: 2
  slug: iot-core-stream-file
- name: Tag
  property_count: 2
  slug: iot-core-tag
- name: TermsAggregation
  property_count: 1
  slug: iot-core-terms-aggregation
- name: UpdateCACertificateParams
  property_count: 1
  slug: iot-core-update-c-a-certificate-params
- name: UpdateDeviceCertificateParams
  property_count: 1
  slug: iot-core-update-device-certificate-params
- name: VpcDestinationConfiguration
  property_count: 4
  slug: iot-core-vpc-destination-configuration
json_structures:
- name: Amazon IoT Core Structure
  property_count: 12
  slug: amazon-iot-core-structure
- name: Iot Core Abort Criteria List Structure
  property_count: 0
  slug: iot-core-abort-criteria-list-structure
- name: Iot Core Action List Structure
  property_count: 0
  slug: iot-core-action-list-structure
- name: Iot Core Action Structure
  property_count: 23
  slug: iot-core-action-structure
- name: Iot Core Add Thing To Billing Group Response Structure
  property_count: 0
  slug: iot-core-add-thing-to-billing-group-response-structure
- name: Iot Core Add Thing To Thing Group Response Structure
  property_count: 0
  slug: iot-core-add-thing-to-thing-group-response-structure
- name: Iot Core Add Things To Thing Group Params Structure
  property_count: 2
  slug: iot-core-add-things-to-thing-group-params-structure
- name: Iot Core Aggregation Type Name Structure
  property_count: 0
  slug: iot-core-aggregation-type-name-structure
- name: Iot Core Aggregation Type Values Structure
  property_count: 0
  slug: iot-core-aggregation-type-values-structure
- name: Iot Core Alert Target Structure
  property_count: 2
  slug: iot-core-alert-target-structure
- name: Iot Core Associate Targets With Job Response Structure
  property_count: 3
  slug: iot-core-associate-targets-with-job-response-structure
- name: Iot Core Attach Security Profile Response Structure
  property_count: 0
  slug: iot-core-attach-security-profile-response-structure
- name: Iot Core Attach Thing Principal Response Structure
  property_count: 0
  slug: iot-core-attach-thing-principal-response-structure
- name: Iot Core Attribute Payload Structure
  property_count: 2
  slug: iot-core-attribute-payload-structure
- name: Iot Core Attributes Structure
  property_count: 0
  slug: iot-core-attributes-structure
- name: Iot Core Aws Job Abort Criteria List Structure
  property_count: 0
  slug: iot-core-aws-job-abort-criteria-list-structure
- name: Iot Core Aws Job Exponential Rollout Rate Structure
  property_count: 3
  slug: iot-core-aws-job-exponential-rollout-rate-structure
- name: Iot Core Behavior Structure
  property_count: 5
  slug: iot-core-behavior-structure
- name: Iot Core Cancel Audit Mitigation Actions Task Response Structure
  property_count: 0
  slug: iot-core-cancel-audit-mitigation-actions-task-response-structure
- name: Iot Core Cancel Audit Task Response Structure
  property_count: 0
  slug: iot-core-cancel-audit-task-response-structure
- name: Iot Core Cancel Detect Mitigation Actions Task Response Structure
  property_count: 0
  slug: iot-core-cancel-detect-mitigation-actions-task-response-structure
- name: Iot Core Cancel Job Response Structure
  property_count: 3
  slug: iot-core-cancel-job-response-structure
- name: Iot Core Clear Default Authorizer Response Structure
  property_count: 0
  slug: iot-core-clear-default-authorizer-response-structure
- name: Iot Core Confirm Topic Rule Destination Response Structure
  property_count: 0
  slug: iot-core-confirm-topic-rule-destination-response-structure
- name: Iot Core Create Audit Suppression Response Structure
  property_count: 0
  slug: iot-core-create-audit-suppression-response-structure
- name: Iot Core Create Authorizer Response Structure
  property_count: 2
  slug: iot-core-create-authorizer-response-structure
- name: Iot Core Create Billing Group Response Structure
  property_count: 3
  slug: iot-core-create-billing-group-response-structure
- name: Iot Core Create Certificate From Csr Response Structure
  property_count: 3
  slug: iot-core-create-certificate-from-csr-response-structure
- name: Iot Core Create Custom Metric Response Structure
  property_count: 2
  slug: iot-core-create-custom-metric-response-structure
- name: Iot Core Create Dimension Response Structure
  property_count: 2
  slug: iot-core-create-dimension-response-structure
- name: Iot Core Create Domain Configuration Response Structure
  property_count: 2
  slug: iot-core-create-domain-configuration-response-structure
- name: Iot Core Create Dynamic Thing Group Response Structure
  property_count: 6
  slug: iot-core-create-dynamic-thing-group-response-structure
- name: Iot Core Create Fleet Metric Response Structure
  property_count: 2
  slug: iot-core-create-fleet-metric-response-structure
- name: Iot Core Create Job Response Structure
  property_count: 3
  slug: iot-core-create-job-response-structure
- name: Iot Core Create Job Template Response Structure
  property_count: 2
  slug: iot-core-create-job-template-response-structure
- name: Iot Core Create Keys And Certificate Response Structure
  property_count: 4
  slug: iot-core-create-keys-and-certificate-response-structure
- name: Iot Core Create Mitigation Action Response Structure
  property_count: 2
  slug: iot-core-create-mitigation-action-response-structure
- name: Iot Core Create O T A Update Response Structure
  property_count: 5
  slug: iot-core-create-o-t-a-update-response-structure
- name: Iot Core Create Policy Response Structure
  property_count: 4
  slug: iot-core-create-policy-response-structure
- name: Iot Core Create Policy Version Response Structure
  property_count: 4
  slug: iot-core-create-policy-version-response-structure
- name: Iot Core Create Provisioning Claim Response Structure
  property_count: 4
  slug: iot-core-create-provisioning-claim-response-structure
- name: Iot Core Create Provisioning Template Response Structure
  property_count: 3
  slug: iot-core-create-provisioning-template-response-structure
- name: Iot Core Create Provisioning Template Version Response Structure
  property_count: 4
  slug: iot-core-create-provisioning-template-version-response-structure
- name: Iot Core Create Role Alias Response Structure
  property_count: 2
  slug: iot-core-create-role-alias-response-structure
- name: Iot Core Create Scheduled Audit Response Structure
  property_count: 1
  slug: iot-core-create-scheduled-audit-response-structure
- name: Iot Core Create Security Profile Response Structure
  property_count: 2
  slug: iot-core-create-security-profile-response-structure
- name: Iot Core Create Stream Response Structure
  property_count: 4
  slug: iot-core-create-stream-response-structure
- name: Iot Core Create Thing Group Response Structure
  property_count: 3
  slug: iot-core-create-thing-group-response-structure
- name: Iot Core Create Thing Response Structure
  property_count: 3
  slug: iot-core-create-thing-response-structure
- name: Iot Core Create Thing Type Response Structure
  property_count: 3
  slug: iot-core-create-thing-type-response-structure
- name: Iot Core Create Topic Rule Destination Response Structure
  property_count: 1
  slug: iot-core-create-topic-rule-destination-response-structure
- name: Iot Core Delete Account Audit Configuration Response Structure
  property_count: 0
  slug: iot-core-delete-account-audit-configuration-response-structure
- name: Iot Core Delete Audit Suppression Response Structure
  property_count: 0
  slug: iot-core-delete-audit-suppression-response-structure
- name: Iot Core Delete Authorizer Response Structure
  property_count: 0
  slug: iot-core-delete-authorizer-response-structure
- name: Iot Core Delete Billing Group Response Structure
  property_count: 0
  slug: iot-core-delete-billing-group-response-structure
- name: Iot Core Delete C A Certificate Response Structure
  property_count: 0
  slug: iot-core-delete-c-a-certificate-response-structure
- name: Iot Core Delete Custom Metric Response Structure
  property_count: 0
  slug: iot-core-delete-custom-metric-response-structure
- name: Iot Core Delete Dimension Response Structure
  property_count: 0
  slug: iot-core-delete-dimension-response-structure
- name: Iot Core Delete Domain Configuration Response Structure
  property_count: 0
  slug: iot-core-delete-domain-configuration-response-structure
- name: Iot Core Delete Dynamic Thing Group Response Structure
  property_count: 0
  slug: iot-core-delete-dynamic-thing-group-response-structure
- name: Iot Core Delete Mitigation Action Response Structure
  property_count: 0
  slug: iot-core-delete-mitigation-action-response-structure
- name: Iot Core Delete O T A Update Response Structure
  property_count: 0
  slug: iot-core-delete-o-t-a-update-response-structure
- name: Iot Core Delete Provisioning Template Response Structure
  property_count: 0
  slug: iot-core-delete-provisioning-template-response-structure
- name: Iot Core Delete Provisioning Template Version Response Structure
  property_count: 0
  slug: iot-core-delete-provisioning-template-version-response-structure
- name: Iot Core Delete Registration Code Response Structure
  property_count: 0
  slug: iot-core-delete-registration-code-response-structure
- name: Iot Core Delete Role Alias Response Structure
  property_count: 0
  slug: iot-core-delete-role-alias-response-structure
- name: Iot Core Delete Scheduled Audit Response Structure
  property_count: 0
  slug: iot-core-delete-scheduled-audit-response-structure
- name: Iot Core Delete Security Profile Response Structure
  property_count: 0
  slug: iot-core-delete-security-profile-response-structure
- name: Iot Core Delete Stream Response Structure
  property_count: 0
  slug: iot-core-delete-stream-response-structure
- name: Iot Core Delete Thing Group Response Structure
  property_count: 0
  slug: iot-core-delete-thing-group-response-structure
- name: Iot Core Delete Thing Response Structure
  property_count: 0
  slug: iot-core-delete-thing-response-structure
- name: Iot Core Delete Thing Type Response Structure
  property_count: 0
  slug: iot-core-delete-thing-type-response-structure
- name: Iot Core Delete Topic Rule Destination Response Structure
  property_count: 0
  slug: iot-core-delete-topic-rule-destination-response-structure
- name: Iot Core Deprecate Thing Type Response Structure
  property_count: 0
  slug: iot-core-deprecate-thing-type-response-structure
- name: Iot Core Describe Account Audit Configuration Response Structure
  property_count: 3
  slug: iot-core-describe-account-audit-configuration-response-structure
- name: Iot Core Describe Audit Finding Response Structure
  property_count: 1
  slug: iot-core-describe-audit-finding-response-structure
- name: Iot Core Describe Audit Mitigation Actions Task Response Structure
  property_count: 7
  slug: iot-core-describe-audit-mitigation-actions-task-response-structure
- name: Iot Core Describe Audit Suppression Response Structure
  property_count: 5
  slug: iot-core-describe-audit-suppression-response-structure
- name: Iot Core Describe Audit Task Response Structure
  property_count: 6
  slug: iot-core-describe-audit-task-response-structure
- name: Iot Core Describe Authorizer Response Structure
  property_count: 1
  slug: iot-core-describe-authorizer-response-structure
- name: Iot Core Describe Billing Group Response Structure
  property_count: 6
  slug: iot-core-describe-billing-group-response-structure
- name: Iot Core Describe C A Certificate Response Structure
  property_count: 2
  slug: iot-core-describe-c-a-certificate-response-structure
- name: Iot Core Describe Certificate Response Structure
  property_count: 1
  slug: iot-core-describe-certificate-response-structure
- name: Iot Core Describe Custom Metric Response Structure
  property_count: 6
  slug: iot-core-describe-custom-metric-response-structure
- name: Iot Core Describe Default Authorizer Response Structure
  property_count: 1
  slug: iot-core-describe-default-authorizer-response-structure
- name: Iot Core Describe Detect Mitigation Actions Task Response Structure
  property_count: 1
  slug: iot-core-describe-detect-mitigation-actions-task-response-structure
- name: Iot Core Describe Dimension Response Structure
  property_count: 6
  slug: iot-core-describe-dimension-response-structure
- name: Iot Core Describe Domain Configuration Response Structure
  property_count: 9
  slug: iot-core-describe-domain-configuration-response-structure
- name: Iot Core Describe Endpoint Response Structure
  property_count: 1
  slug: iot-core-describe-endpoint-response-structure
- name: Iot Core Describe Event Configurations Response Structure
  property_count: 3
  slug: iot-core-describe-event-configurations-response-structure
- name: Iot Core Describe Fleet Metric Response Structure
  property_count: 13
  slug: iot-core-describe-fleet-metric-response-structure
- name: Iot Core Describe Index Response Structure
  property_count: 3
  slug: iot-core-describe-index-response-structure
- name: Iot Core Describe Job Execution Response Structure
  property_count: 1
  slug: iot-core-describe-job-execution-response-structure
- name: Iot Core Describe Job Response Structure
  property_count: 2
  slug: iot-core-describe-job-response-structure
- name: Iot Core Describe Job Template Response Structure
  property_count: 12
  slug: iot-core-describe-job-template-response-structure
- name: Iot Core Describe Managed Job Template Response Structure
  property_count: 7
  slug: iot-core-describe-managed-job-template-response-structure
- name: Iot Core Describe Mitigation Action Response Structure
  property_count: 8
  slug: iot-core-describe-mitigation-action-response-structure
- name: Iot Core Describe Provisioning Template Response Structure
  property_count: 11
  slug: iot-core-describe-provisioning-template-response-structure
- name: Iot Core Describe Provisioning Template Version Response Structure
  property_count: 4
  slug: iot-core-describe-provisioning-template-version-response-structure
- name: Iot Core Describe Role Alias Response Structure
  property_count: 1
  slug: iot-core-describe-role-alias-response-structure
- name: Iot Core Describe Scheduled Audit Response Structure
  property_count: 6
  slug: iot-core-describe-scheduled-audit-response-structure
- name: Iot Core Describe Security Profile Response Structure
  property_count: 10
  slug: iot-core-describe-security-profile-response-structure
- name: Iot Core Describe Stream Response Structure
  property_count: 1
  slug: iot-core-describe-stream-response-structure
- name: Iot Core Describe Thing Group Response Structure
  property_count: 10
  slug: iot-core-describe-thing-group-response-structure
- name: Iot Core Describe Thing Registration Task Response Structure
  property_count: 12
  slug: iot-core-describe-thing-registration-task-response-structure
- name: Iot Core Describe Thing Response Structure
  property_count: 8
  slug: iot-core-describe-thing-response-structure
- name: Iot Core Describe Thing Type Response Structure
  property_count: 5
  slug: iot-core-describe-thing-type-response-structure
- name: Iot Core Detach Security Profile Response Structure
  property_count: 0
  slug: iot-core-detach-security-profile-response-structure
- name: Iot Core Detach Thing Principal Response Structure
  property_count: 0
  slug: iot-core-detach-thing-principal-response-structure
- name: Iot Core Enable Io T Logging Params Structure
  property_count: 2
  slug: iot-core-enable-io-t-logging-params-structure
- name: Iot Core Exponential Rollout Rate Structure
  property_count: 3
  slug: iot-core-exponential-rollout-rate-structure
- name: Iot Core Get Behavior Model Training Summaries Response Structure
  property_count: 2
  slug: iot-core-get-behavior-model-training-summaries-response-structure
- name: Iot Core Get Buckets Aggregation Response Structure
  property_count: 2
  slug: iot-core-get-buckets-aggregation-response-structure
- name: Iot Core Get Cardinality Response Structure
  property_count: 1
  slug: iot-core-get-cardinality-response-structure
- name: Iot Core Get Effective Policies Response Structure
  property_count: 1
  slug: iot-core-get-effective-policies-response-structure
- name: Iot Core Get Indexing Configuration Response Structure
  property_count: 2
  slug: iot-core-get-indexing-configuration-response-structure
- name: Iot Core Get Job Document Response Structure
  property_count: 1
  slug: iot-core-get-job-document-response-structure
- name: Iot Core Get Logging Options Response Structure
  property_count: 2
  slug: iot-core-get-logging-options-response-structure
- name: Iot Core Get O T A Update Response Structure
  property_count: 1
  slug: iot-core-get-o-t-a-update-response-structure
- name: Iot Core Get Percentiles Response Structure
  property_count: 1
  slug: iot-core-get-percentiles-response-structure
- name: Iot Core Get Policy Response Structure
  property_count: 7
  slug: iot-core-get-policy-response-structure
- name: Iot Core Get Policy Version Response Structure
  property_count: 8
  slug: iot-core-get-policy-version-response-structure
- name: Iot Core Get Registration Code Response Structure
  property_count: 1
  slug: iot-core-get-registration-code-response-structure
- name: Iot Core Get Statistics Response Structure
  property_count: 1
  slug: iot-core-get-statistics-response-structure
- name: Iot Core Get Topic Rule Destination Response Structure
  property_count: 1
  slug: iot-core-get-topic-rule-destination-response-structure
- name: Iot Core Get Topic Rule Response Structure
  property_count: 2
  slug: iot-core-get-topic-rule-response-structure
- name: Iot Core Get V2 Logging Options Response Structure
  property_count: 3
  slug: iot-core-get-v2-logging-options-response-structure
- name: Iot Core Http Url Destination Configuration Structure
  property_count: 1
  slug: iot-core-http-url-destination-configuration-structure
- name: Iot Core Issuer Certificate Identifier Structure
  property_count: 3
  slug: iot-core-issuer-certificate-identifier-structure
- name: Iot Core Job End Behavior Structure
  property_count: 0
  slug: iot-core-job-end-behavior-structure
- name: Iot Core List Active Violations Response Structure
  property_count: 2
  slug: iot-core-list-active-violations-response-structure
- name: Iot Core List Attached Policies Response Structure
  property_count: 2
  slug: iot-core-list-attached-policies-response-structure
- name: Iot Core List Audit Findings Response Structure
  property_count: 2
  slug: iot-core-list-audit-findings-response-structure
- name: Iot Core List Audit Mitigation Actions Executions Response Structure
  property_count: 2
  slug: iot-core-list-audit-mitigation-actions-executions-response-structure
- name: Iot Core List Audit Mitigation Actions Tasks Response Structure
  property_count: 2
  slug: iot-core-list-audit-mitigation-actions-tasks-response-structure
- name: Iot Core List Audit Suppressions Response Structure
  property_count: 2
  slug: iot-core-list-audit-suppressions-response-structure
- name: Iot Core List Audit Tasks Response Structure
  property_count: 2
  slug: iot-core-list-audit-tasks-response-structure
- name: Iot Core List Authorizers Response Structure
  property_count: 2
  slug: iot-core-list-authorizers-response-structure
- name: Iot Core List Billing Groups Response Structure
  property_count: 2
  slug: iot-core-list-billing-groups-response-structure
- name: Iot Core List C A Certificates Response Structure
  property_count: 2
  slug: iot-core-list-c-a-certificates-response-structure
- name: Iot Core List Certificates By C A Response Structure
  property_count: 2
  slug: iot-core-list-certificates-by-c-a-response-structure
- name: Iot Core List Certificates Response Structure
  property_count: 2
  slug: iot-core-list-certificates-response-structure
- name: Iot Core List Custom Metrics Response Structure
  property_count: 2
  slug: iot-core-list-custom-metrics-response-structure
- name: Iot Core List Detect Mitigation Actions Executions Response Structure
  property_count: 2
  slug: iot-core-list-detect-mitigation-actions-executions-response-structure
- name: Iot Core List Detect Mitigation Actions Tasks Response Structure
  property_count: 2
  slug: iot-core-list-detect-mitigation-actions-tasks-response-structure
- name: Iot Core List Dimensions Response Structure
  property_count: 2
  slug: iot-core-list-dimensions-response-structure
- name: Iot Core List Domain Configurations Response Structure
  property_count: 2
  slug: iot-core-list-domain-configurations-response-structure
- name: Iot Core List Fleet Metrics Response Structure
  property_count: 2
  slug: iot-core-list-fleet-metrics-response-structure
- name: Iot Core List Indices Response Structure
  property_count: 2
  slug: iot-core-list-indices-response-structure
- name: Iot Core List Job Executions For Job Response Structure
  property_count: 2
  slug: iot-core-list-job-executions-for-job-response-structure
- name: Iot Core List Job Executions For Thing Response Structure
  property_count: 2
  slug: iot-core-list-job-executions-for-thing-response-structure
- name: Iot Core List Job Templates Response Structure
  property_count: 2
  slug: iot-core-list-job-templates-response-structure
- name: Iot Core List Jobs Response Structure
  property_count: 2
  slug: iot-core-list-jobs-response-structure
- name: Iot Core List Managed Job Templates Response Structure
  property_count: 2
  slug: iot-core-list-managed-job-templates-response-structure
- name: Iot Core List Metric Values Response Structure
  property_count: 2
  slug: iot-core-list-metric-values-response-structure
- name: Iot Core List Mitigation Actions Response Structure
  property_count: 2
  slug: iot-core-list-mitigation-actions-response-structure
- name: Iot Core List O T A Updates Response Structure
  property_count: 2
  slug: iot-core-list-o-t-a-updates-response-structure
- name: Iot Core List Outgoing Certificates Response Structure
  property_count: 2
  slug: iot-core-list-outgoing-certificates-response-structure
- name: Iot Core List Policies Response Structure
  property_count: 2
  slug: iot-core-list-policies-response-structure
- name: Iot Core List Policy Principals Response Structure
  property_count: 2
  slug: iot-core-list-policy-principals-response-structure
- name: Iot Core List Policy Versions Response Structure
  property_count: 1
  slug: iot-core-list-policy-versions-response-structure
- name: Iot Core List Principal Policies Response Structure
  property_count: 2
  slug: iot-core-list-principal-policies-response-structure
- name: Iot Core List Principal Things Response Structure
  property_count: 2
  slug: iot-core-list-principal-things-response-structure
- name: Iot Core List Provisioning Template Versions Response Structure
  property_count: 2
  slug: iot-core-list-provisioning-template-versions-response-structure
- name: Iot Core List Provisioning Templates Response Structure
  property_count: 2
  slug: iot-core-list-provisioning-templates-response-structure
- name: Iot Core List Related Resources For Audit Finding Response Structure
  property_count: 2
  slug: iot-core-list-related-resources-for-audit-finding-response-structure
- name: Iot Core List Role Aliases Response Structure
  property_count: 2
  slug: iot-core-list-role-aliases-response-structure
- name: Iot Core List Scheduled Audits Response Structure
  property_count: 2
  slug: iot-core-list-scheduled-audits-response-structure
- name: Iot Core List Security Profiles For Target Response Structure
  property_count: 2
  slug: iot-core-list-security-profiles-for-target-response-structure
- name: Iot Core List Security Profiles Response Structure
  property_count: 2
  slug: iot-core-list-security-profiles-response-structure
- name: Iot Core List Streams Response Structure
  property_count: 2
  slug: iot-core-list-streams-response-structure
- name: Iot Core List Tags For Resource Response Structure
  property_count: 2
  slug: iot-core-list-tags-for-resource-response-structure
- name: Iot Core List Targets For Policy Response Structure
  property_count: 2
  slug: iot-core-list-targets-for-policy-response-structure
- name: Iot Core List Targets For Security Profile Response Structure
  property_count: 2
  slug: iot-core-list-targets-for-security-profile-response-structure
- name: Iot Core List Thing Groups For Thing Response Structure
  property_count: 2
  slug: iot-core-list-thing-groups-for-thing-response-structure
- name: Iot Core List Thing Groups Response Structure
  property_count: 2
  slug: iot-core-list-thing-groups-response-structure
- name: Iot Core List Thing Principals Response Structure
  property_count: 2
  slug: iot-core-list-thing-principals-response-structure
- name: Iot Core List Thing Registration Task Reports Response Structure
  property_count: 3
  slug: iot-core-list-thing-registration-task-reports-response-structure
- name: Iot Core List Thing Registration Tasks Response Structure
  property_count: 2
  slug: iot-core-list-thing-registration-tasks-response-structure
- name: Iot Core List Thing Types Response Structure
  property_count: 2
  slug: iot-core-list-thing-types-response-structure
- name: Iot Core List Things In Billing Group Response Structure
  property_count: 2
  slug: iot-core-list-things-in-billing-group-response-structure
- name: Iot Core List Things In Thing Group Response Structure
  property_count: 2
  slug: iot-core-list-things-in-thing-group-response-structure
- name: Iot Core List Things Response Structure
  property_count: 2
  slug: iot-core-list-things-response-structure
- name: Iot Core List Topic Rule Destinations Response Structure
  property_count: 2
  slug: iot-core-list-topic-rule-destinations-response-structure
- name: Iot Core List Topic Rules Response Structure
  property_count: 2
  slug: iot-core-list-topic-rules-response-structure
- name: Iot Core Maintenance Window Structure
  property_count: 2
  slug: iot-core-maintenance-window-structure
- name: Iot Core Maintenance Windows Structure
  property_count: 0
  slug: iot-core-maintenance-windows-structure
- name: Iot Core Metric To Retain Structure
  property_count: 2
  slug: iot-core-metric-to-retain-structure
- name: Iot Core O T A Update File Structure
  property_count: 6
  slug: iot-core-o-t-a-update-file-structure
- name: Iot Core Policy Version Identifier Structure
  property_count: 2
  slug: iot-core-policy-version-identifier-structure
- name: Iot Core Protocol Structure
  property_count: 0
  slug: iot-core-protocol-structure
- name: Iot Core Publish Finding To Sns Params Structure
  property_count: 1
  slug: iot-core-publish-finding-to-sns-params-structure
- name: Iot Core Replace Default Policy Version Params Structure
  property_count: 1
  slug: iot-core-replace-default-policy-version-params-structure
- name: Iot Core Retry Criteria List Structure
  property_count: 0
  slug: iot-core-retry-criteria-list-structure
- name: Iot Core Searchable Attributes Structure
  property_count: 0
  slug: iot-core-searchable-attributes-structure
- name: Iot Core Stream File Structure
  property_count: 2
  slug: iot-core-stream-file-structure
- name: Iot Core Tag Structure
  property_count: 2
  slug: iot-core-tag-structure
- name: Iot Core Terms Aggregation Structure
  property_count: 1
  slug: iot-core-terms-aggregation-structure
- name: Iot Core Update C A Certificate Params Structure
  property_count: 1
  slug: iot-core-update-c-a-certificate-params-structure
- name: Iot Core Update Device Certificate Params Structure
  property_count: 1
  slug: iot-core-update-device-certificate-params-structure
- name: Iot Core Vpc Destination Configuration Structure
  property_count: 4
  slug: iot-core-vpc-destination-configuration-structure
jsonld:
- class_count: 102
  name: Amazon Iot Core Context
  property_count: 267
  slug: amazon-iot-core-context
layout: provider
modified: '2026-05-19'
name: Amazon IoT Core
nav: Providers
network: true
overview: 'Amazon IoT Core is listed with 90 APIs on the [APIs.io](https://apis.io/) network, including Accept Certificate Transfer API, Active Violations API, Attached Policies API, and 87 more. Tagged areas include Amazon Web Services, Device Management, IoT, MQTT, and Message Routing.


  The Amazon IoT Core catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Amazon IoT Core''s developer surface includes getting-started guide, pricing, authentication, developer portal, documentation, support, engineering blog, and 42 more developer resources.'
plans:
- name: Amazon IoT Core Plans Pricing
  plan_count: 10
  slug: amazon-iot-core-plans-pricing
- name: Amazon IoT Core Price Estimates
  plan_count: 0
  slug: amazon-iot-core-price-estimates
random_paper: 13
rate_limits:
- limit_count: 5
  name: Amazon IoT Core Rate Limits
  slug: amazon-iot-core-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon IoT Core — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-iot-core-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Amazon IoT Core API Rules
  rule_count: 63
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 5
  slug: amazon-iot-core-rules
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Amazon IoT Core API Rules
  rule_count: 20
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 10
  slug: amazon-iot-core-spectral-rules
score:
  band: exemplar
  composite: 72.9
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
    base: 70.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.89
  coverage:
    artifact_dirs: 41
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 84.7
    developer_ergonomics: 64.0
    discoverability: 91.1
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 72.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 90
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
screenshot: https://apis.io/screenshots/amazon-iot-core/amazon-iot-core-2026-06-20T171706.png
security:
- kind: authentication
  name: Amazon IoT Core Authentication
  slug: amazon-iot-core-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon IoT Core Domain Security
  slug: amazon-iot-core-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon IoT Core Vulnerability Disclosure
  slug: amazon-iot-core-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon IoT Core Trust Center
  slug: amazon-iot-core-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-iot-core
tags:
- Amazon Web Services
- Device Management
- IoT
- MQTT
- Message Routing
use_cases:
- description: Connect factory equipment to AWS for real-time monitoring and predictive maintenance.
  name: Industrial IoT
- description: Build connected home devices with secure two-way communication.
  name: Smart Home
- description: Track vehicles, equipment, and assets with GPS and sensor data.
  name: Asset Tracking
website: https://aws.amazon.com/iot-core/
---
