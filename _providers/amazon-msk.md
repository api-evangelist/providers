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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 1
  name: Amazon MSK Agentic Access
  operation_count: 66
  slug: amazon-msk-agentic-access
  summary_line: 66 operations · 36 acting · 1 human-in-the-loop
api_count: 14
apis:
- baseURL: https://kafka.{region}.amazonaws.com
  baseurl_source: declared
  description: The Clusters API from Amazon MSK — 18 operation(s) for clusters.
  name: Amazon MSK Clusters API
  phrasing_intents:
  - id: CreateCluster
    intent: Create an MSK cluster (v1)
    question: How do I create a provisioned MSK cluster with a specific Kafka version?
  - id: ListClusters
    intent: List MSK clusters (v1)
    question: Which Apache Kafka clusters exist in my current AWS region?
  - id: DeleteCluster
    intent: Delete an MSK cluster (v1)
    question: How do I delete a provisioned MSK cluster?
  - id: DescribeCluster
    intent: Describe an MSK cluster (v1)
    question: What is the status and bootstrap brokers of a provisioned MSK cluster?
  - id: BatchAssociateScramSecret
    intent: Associate SCRAM secrets with an MSK cluster
    question: How do I attach several SCRAM secrets to an MSK cluster at once?
  - id: BatchDisassociateScramSecret
    intent: Disassociate SCRAM secrets from an MSK cluster
    question: How do I detach SCRAM secrets from an MSK cluster?
  - id: ListScramSecrets
    intent: List SCRAM secrets on an MSK cluster
    question: Which SCRAM secrets are attached to my MSK cluster?
  - id: CreateClusterV2
    intent: Create an MSK cluster (v2)
    question: How do I create a provisioned or serverless MSK cluster with the v2 API?
  phrasing_ops: 23
  slug: amazon-msk-clusters-api
- baseURL: https://kafka.{region}.amazonaws.com
  baseurl_source: declared
  description: The Compatible Kafka Versions API from Amazon MSK — 1 operation(s) for compatible kafka versions.
  name: Amazon MSK Compatible Kafka Versions API
  phrasing_intents:
  - id: GetCompatibleKafkaVersions
    intent: List Kafka versions a cluster can upgrade to
    question: Which Apache Kafka versions can I upgrade my MSK cluster to?
  phrasing_ops: 1
  slug: amazon-msk-compatible-kafka-versions-api
- baseURL: https://kafka.{region}.amazonaws.com
  baseurl_source: declared
  description: The Configurations API from Amazon MSK — 4 operation(s) for configurations.
  name: Amazon MSK Configurations API
  phrasing_intents:
  - id: CreateConfiguration
    intent: Create an MSK configuration
    question: How do I create a new configuration for my MSK clusters?
  - id: ListConfigurations
    intent: List all MSK configurations
    question: Which Apache Kafka configurations exist in my region?
  - id: DeleteConfiguration
    intent: Delete an MSK configuration
    question: How do I delete an MSK configuration I no longer use?
  - id: DescribeConfiguration
    intent: Describe an MSK configuration
    question: What does a particular MSK configuration contain?
  - id: UpdateConfiguration
    intent: Update an MSK configuration
    question: How do I change the server properties of an existing MSK configuration?
  - id: UpdateClusterConfiguration
    intent: Point a cluster at a configuration
    question: How do I attach a configuration to an existing MSK cluster?
  - id: DescribeConfigurationRevision
    intent: Describe one revision of a configuration
    question: What changed in a specific revision of an MSK configuration?
  - id: ListConfigurationRevisions
    intent: List revisions of a configuration
    question: Which revisions exist for an MSK configuration?
  phrasing_ops: 8
  slug: amazon-msk-configurations-api
- baseURL: https://kafka.{region}.amazonaws.com
  baseurl_source: declared
  description: The Kafka Versions API from Amazon MSK — 1 operation(s) for kafka versions.
  name: Amazon MSK Kafka Versions API
  phrasing_intents:
  - id: ListKafkaVersions
    intent: List Apache Kafka versions
    question: Which Apache Kafka versions can I use with MSK?
  phrasing_ops: 1
  slug: amazon-msk-kafka-versions-api
- baseURL: https://kafka.{region}.amazonaws.com
  baseurl_source: declared
  description: The Operations API from Amazon MSK — 1 operation(s) for operations.
  name: Amazon MSK Operations API
  phrasing_intents:
  - id: DescribeClusterOperation
    intent: Describe an MSK cluster operation
    question: What is the status of a cluster operation I started?
  - id: ListClusterOperations
    intent: List operations on an MSK cluster (v1)
    question: What operations have been performed on my MSK cluster?
  - id: ListClusterOperationsV2
    intent: List operations on an MSK cluster (v2)
    question: Can I list a cluster's operations with the v2 API?
  - id: ListConnectorOperations
    intent: List operations on an MSK connector
    question: What operations have been run on my MSK connector?
  - id: DescribeClusterOperationV2
    intent: Get details of a cluster operation by ARN (v2)
    question: How can I check the progress of an MSK cluster operation using the v2 describe API?
  - id: ListVpcConnections
    intent: List VPC connections in the region
    question: Which VPC connections exist in my AWS Region?
  - id: DescribeTopicPartitions
    intent: Describe partitions of a topic on an MSK cluster
    question: Which brokers host each partition of a topic on my MSK cluster?
  - id: ListClientVpcConnections
    intent: List VPC connections to an MSK cluster
    question: Which VPC connections are attached to my MSK cluster?
  phrasing_ops: 15
  slug: amazon-msk-operations-api
- baseURL: https://kafka.{region}.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon MSK — 2 operation(s) for tags.
  name: Amazon MSK Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on an MSK resource
    question: Which tags are attached to my MSK cluster?
  - id: TagResource
    intent: Tag an MSK resource
    question: How do I add tags to an MSK cluster?
  - id: UntagResource
    intent: Remove tags from an MSK resource
    question: How do I remove a tag from an MSK cluster?
  - id: ListTagsForResource
    intent: List the tags on a resource
    question: Which tags are attached to a Kafka cluster ARN?
  - id: TagResource
    intent: Attach tags to a resource
    question: How do I label a Kafka cluster with tags?
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove a tag from a Kafka cluster?
  phrasing_ops: 6
  slug: amazon-msk-tags-api
- baseURL: https://kafka.{region}.amazonaws.com
  baseurl_source: declared
  description: The Msk Channels API from Amazon MSK — 2 operation(s) for msk channels.
  name: Amazon MSK Msk Channels API
  phrasing_intents:
  - id: CreateChannel
    intent: Stream a cluster topic to S3 or Iceberg
    question: How do I stream records from an MSK Express topic to S3?
  - id: ListChannels
    intent: List channels in an MSK Express cluster
    question: Which channels are streaming records from my MSK Express cluster?
  - id: DeleteChannel
    intent: Delete a channel from a cluster
    question: How do I stop a channel from streaming and remove it from a cluster?
  - id: DescribeChannel
    intent: Get a channel's configuration and state
    question: What is the current state of a channel in my MSK Express cluster?
  - id: UpdateChannel
    intent: Change a channel's destination
    question: How do I change where an existing channel streams its records?
  phrasing_ops: 5
  slug: amazon-msk-channels-api
- baseURL: https://kafka.{region}.amazonaws.com
  baseurl_source: declared
  description: The Msk Policy API from Amazon MSK — 1 operation(s) for msk policy.
  name: Amazon MSK Msk Policy API
  phrasing_intents:
  - id: DeleteClusterPolicy
    intent: Remove a cluster's access policy
    question: How do I remove the access policy from an MSK cluster?
  - id: GetClusterPolicy
    intent: Get a cluster's access policy
    question: What access policy is attached to my MSK cluster?
  - id: PutClusterPolicy
    intent: Set or update a cluster's access policy
    question: How do I attach a resource-based policy to an MSK cluster?
  phrasing_ops: 3
  slug: amazon-msk-policy-api
- baseURL: https://kafka.{region}.amazonaws.com
  baseurl_source: declared
  description: The Msk Replication API from Amazon MSK — 2 operation(s) for msk replication.
  name: Amazon MSK Msk Replication API
  phrasing_intents:
  - id: CreateReplicator
    intent: Create a replication cluster
    question: How do I set up a replication cluster between two MSK clusters?
  - id: ListReplicators
    intent: List MSK replication clusters
    question: Which replication clusters are set up for cross-cluster replication?
  - id: DeleteReplicator
    intent: Delete a replication cluster
    question: How do I remove a replication cluster I no longer need?
  - id: DescribeReplicator
    intent: Describe a replication cluster
    question: What are the settings of a specific replication cluster?
  phrasing_ops: 4
  slug: amazon-msk-replication-api
- baseURL: https://kafka.{region}.amazonaws.com
  baseurl_source: declared
  description: The Msk Topics API from Amazon MSK — 2 operation(s) for msk topics.
  name: Amazon MSK Msk Topics API
  phrasing_intents:
  - id: CreateTopic
    intent: Create a topic in an MSK cluster
    question: How do I create a new topic in an Amazon MSK cluster?
  - id: ListTopics
    intent: List topics in an MSK cluster
    question: Which topics exist in my Amazon MSK cluster?
  - id: DeleteTopic
    intent: Delete a topic from an MSK cluster
    question: How do I delete a topic from my Amazon MSK cluster?
  - id: DescribeTopic
    intent: Describe an MSK topic
    question: What are the details of a topic in my MSK cluster?
  - id: UpdateTopic
    intent: Update an MSK topic's configuration
    question: Can I change the number of partitions on an existing topic?
  phrasing_ops: 5
  slug: amazon-msk-topics-api
- baseURL: https://kafka.{region}.amazonaws.com
  baseurl_source: declared
  description: The Msk Vpc Connection API from Amazon MSK — 2 operation(s) for msk vpc connection.
  name: Amazon MSK Msk Vpc Connection API
  phrasing_intents:
  - id: CreateVpcConnection
    intent: Create an MSK VPC connection
    question: How do I let an MSK cluster reach a VPC I control?
  - id: DeleteVpcConnection
    intent: Delete an MSK VPC connection
    question: How do I remove a VPC connection I no longer use?
  - id: DescribeVpcConnection
    intent: Describe an MSK VPC connection
    question: What subnets and security groups does a VPC connection use?
  - id: ListVpcConnections
    intent: List MSK VPC connections
    question: Which VPC connections exist in my Region?
  phrasing_ops: 4
  slug: amazon-msk-vpc-connection-api
- baseURL: https://kafkaconnect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Msk Connectors API from Amazon MSK — 2 operation(s) for msk connectors.
  name: Amazon MSK Msk Connectors API
  phrasing_intents:
  - id: CreateConnector
    intent: Create an MSK Connect connector
    question: How do I create a Kafka Connect connector that reads from an MSK cluster?
  - id: ListConnectors
    intent: List MSK Connect connectors
    question: Which Kafka Connect connectors exist in my account?
  - id: DeleteConnector
    intent: Delete an MSK Connect connector
    question: How do I remove a Kafka Connect connector I no longer use?
  - id: DescribeConnector
    intent: Describe an MSK Connect connector
    question: What are the current settings of a Kafka Connect connector?
  - id: UpdateConnector
    intent: Update an MSK Connect connector
    question: How do I change a connector's worker configuration without touching its settings?
  phrasing_ops: 5
  slug: amazon-msk-connectors-api
- baseURL: https://kafkaconnect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Msk Custom Plugins API from Amazon MSK — 2 operation(s) for msk custom plugins.
  name: Amazon MSK Msk Custom Plugins API
  phrasing_intents:
  - id: CreateCustomPlugin
    intent: Create a custom plugin
    question: How do I upload a custom plugin for my MSK cluster?
  - id: ListCustomPlugins
    intent: List custom plugins
    question: Which custom plugins have I uploaded to MSK?
  - id: DeleteCustomPlugin
    intent: Delete a custom plugin
    question: How do I remove a custom plugin I no longer use?
  - id: DescribeCustomPlugin
    intent: Describe a custom plugin
    question: What is the description and location of a custom plugin?
  phrasing_ops: 4
  slug: amazon-msk-custom-plugins-api
- baseURL: https://kafkaconnect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Msk Worker Configurations API from Amazon MSK — 2 operation(s) for msk worker configurations.
  name: Amazon MSK Msk Worker Configurations API
  phrasing_intents:
  - id: CreateWorkerConfiguration
    intent: Create a worker configuration
    question: How do I create a worker configuration for a Kafka cluster?
  - id: ListWorkerConfigurations
    intent: List worker configurations
    question: Which worker configurations exist in my account and Region?
  - id: DeleteWorkerConfiguration
    intent: Delete a worker configuration
    question: How do I delete a worker configuration I no longer need?
  - id: DescribeWorkerConfiguration
    intent: Get a worker configuration
    question: What properties does a worker configuration have?
  phrasing_ops: 4
  slug: amazon-msk-worker-configurations-api
artifact_total: 534
collections:
- collection_type: postman
  name: Managed Streaming for Kafka Clusters API
  slug: postman-amazon-msk-clusters-api
- collection_type: postman
  name: Managed Streaming for Kafka Clusters Compatible Kafka Versions API
  slug: postman-amazon-msk-compatible-kafka-versions-api
- collection_type: postman
  name: Managed Streaming for Kafka Clusters Configurations API
  slug: postman-amazon-msk-configurations-api
- collection_type: postman
  name: Managed Streaming for Kafka Clusters Kafka Versions API
  slug: postman-amazon-msk-kafka-versions-api
- collection_type: postman
  name: Managed Streaming for Kafka Clusters Operations API
  slug: postman-amazon-msk-operations-api
- collection_type: postman
  name: Managed Streaming for Kafka Clusters Tags API
  slug: postman-amazon-msk-tags-api
- collection_type: open
  name: Managed Streaming for Kafka Clusters API
  slug: open-amazon-msk-clusters-api
- collection_type: open
  name: Managed Streaming for Kafka Clusters Compatible Kafka Versions API
  slug: open-amazon-msk-compatible-kafka-versions-api
- collection_type: open
  name: Managed Streaming for Kafka Clusters Configurations API
  slug: open-amazon-msk-configurations-api
- collection_type: open
  name: Managed Streaming for Kafka Clusters Kafka Versions API
  slug: open-amazon-msk-kafka-versions-api
- collection_type: open
  name: Managed Streaming for Kafka Clusters Operations API
  slug: open-amazon-msk-operations-api
- collection_type: open
  name: Managed Streaming for Kafka Clusters Tags API
  slug: open-amazon-msk-tags-api
- collection_type: open
  name: Amazon MSK API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/amazon-msk/rules/amazon-msk-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-msk-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-msk/rules/amazon-msk-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-msk-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-msk/rules/amazon-msk-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-msk-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-msk/json-ld/amazon-msk-msk-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-msk-msk-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-msk/json-ld/amazon-msk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-msk-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-msk/vocabulary/amazon-msk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-msk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-msk/data-model/amazon-msk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-msk-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-msk/cli/amazon-msk-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-msk-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-msk/changelog/amazon-msk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-msk-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-msk/conventions/amazon-msk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-msk-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/msk/latest/developerguide/supported-kafka-versions.html
- group: design
  href: https://artifacts.apis.io/amazon-msk/lifecycle/amazon-msk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-msk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-msk/errors/amazon-msk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-msk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-msk/conformance/amazon-msk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-msk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-msk/llms/amazon-msk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-msk-llms.txt
- group: build
  href: https://artifacts.apis.io/amazon-msk/mcp/amazon-msk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-msk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-msk/mcp/amazon-msk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-msk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-msk/well-known/amazon-msk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-msk-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-msk/well-known/amazon-msk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-msk-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-msk/hosts/amazon-msk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-msk-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-msk/integrations/amazon-msk-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-msk-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-msk/vendors/amazon-msk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-msk-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-msk/packages/amazon-msk-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-msk-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-msk/packages/amazon-msk-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-msk-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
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
- group: other
  href: https://artifacts.apis.io/amazon-msk/capabilities/amazon-msk-capability-edges.yml
  title: Amazon MSK Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-msk-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-msk/plans/amazon-msk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-msk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-msk/rate-limits/amazon-msk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-msk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-msk/finops/amazon-msk-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-msk-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/msk/
- group: agent
  title: Agent Skills for Amazon MSK
  type: AgentSkills
  url: https://github.com/aws/agent-toolkit-for-aws/tree/main/skills/specialized-skills/analytics-skills
- group: docs
  title: AWS Agent Toolkit Documentation
  type: MCPDocumentation
  url: https://docs.aws.amazon.com/agent-toolkit/latest/userguide/getting-started-aws-mcp-server.html
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-msk/overview
- group: agent
  href: https://artifacts.apis.io/amazon-msk/agentic-access/amazon-msk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-msk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-msk/security/amazon-msk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-msk-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-msk/security/amazon-msk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-msk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-msk/security/amazon-msk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-msk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-msk/authentication/amazon-msk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-msk-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/msk/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/msk/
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
  url: https://aws.amazon.com/blogs/media/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/msk/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-msk/rules/amazon-msk-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-msk-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-msk/vocabulary/amazon-msk-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-msk-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-msk/terms/amazon-msk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-msk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-msk/compliance/amazon-msk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-msk-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-msk/eligibility/amazon-msk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-msk-eligibility.yml
created: '2026-03-16'
description: Amazon Managed Streaming for Apache Kafka (Amazon MSK) is a fully managed service that enables you to build and run applications that use Apache Kafka to process streaming data, with the infrastructure management handled by AWS.
examples:
- key_count: 1
  name: Msk Api Batch Associate Scram Secret Request Example
  slug: msk-api-batch-associate-scram-secret-request-example
- key_count: 2
  name: Msk Api Batch Associate Scram Secret Response Example
  slug: msk-api-batch-associate-scram-secret-response-example
- key_count: 1
  name: Msk Api Batch Disassociate Scram Secret Request Example
  slug: msk-api-batch-disassociate-scram-secret-request-example
- key_count: 2
  name: Msk Api Batch Disassociate Scram Secret Response Example
  slug: msk-api-batch-disassociate-scram-secret-response-example
- key_count: 0
  name: Msk Api Broker Az Distribution Example
  slug: msk-api-broker-az-distribution-example
- key_count: 3
  name: Msk Api Broker Ebs Volume Info Example
  slug: msk-api-broker-ebs-volume-info-example
- key_count: 3
  name: Msk Api Broker Logs Example
  slug: msk-api-broker-logs-example
- key_count: 6
  name: Msk Api Broker Node Group Info Example
  slug: msk-api-broker-node-group-info-example
- key_count: 6
  name: Msk Api Broker Node Info Example
  slug: msk-api-broker-node-info-example
- key_count: 3
  name: Msk Api Broker Software Info Example
  slug: msk-api-broker-software-info-example
- key_count: 3
  name: Msk Api Client Authentication Example
  slug: msk-api-client-authentication-example
- key_count: 0
  name: Msk Api Client Broker Example
  slug: msk-api-client-broker-example
- key_count: 2
  name: Msk Api Cloud Watch Logs Example
  slug: msk-api-cloud-watch-logs-example
- key_count: 11
  name: Msk Api Cluster Example
  slug: msk-api-cluster-example
- key_count: 19
  name: Msk Api Cluster Info Example
  slug: msk-api-cluster-info-example
- key_count: 11
  name: Msk Api Cluster Operation Info Example
  slug: msk-api-cluster-operation-info-example
- key_count: 2
  name: Msk Api Cluster Operation Step Example
  slug: msk-api-cluster-operation-step-example
- key_count: 1
  name: Msk Api Cluster Operation Step Info Example
  slug: msk-api-cluster-operation-step-info-example
- key_count: 0
  name: Msk Api Cluster State Example
  slug: msk-api-cluster-state-example
- key_count: 0
  name: Msk Api Cluster Type Example
  slug: msk-api-cluster-type-example
- key_count: 2
  name: Msk Api Compatible Kafka Version Example
  slug: msk-api-compatible-kafka-version-example
- key_count: 7
  name: Msk Api Configuration Example
  slug: msk-api-configuration-example
- key_count: 2
  name: Msk Api Configuration Info Example
  slug: msk-api-configuration-info-example
- key_count: 3
  name: Msk Api Configuration Revision Example
  slug: msk-api-configuration-revision-example
- key_count: 0
  name: Msk Api Configuration State Example
  slug: msk-api-configuration-state-example
- key_count: 1
  name: Msk Api Connectivity Info Example
  slug: msk-api-connectivity-info-example
- key_count: 12
  name: Msk Api Create Cluster Request Example
  slug: msk-api-create-cluster-request-example
- key_count: 3
  name: Msk Api Create Cluster Response Example
  slug: msk-api-create-cluster-response-example
- key_count: 4
  name: Msk Api Create Cluster V2 Request Example
  slug: msk-api-create-cluster-v2-request-example
- key_count: 4
  name: Msk Api Create Cluster V2 Response Example
  slug: msk-api-create-cluster-v2-response-example
- key_count: 4
  name: Msk Api Create Configuration Request Example
  slug: msk-api-create-configuration-request-example
- key_count: 5
  name: Msk Api Create Configuration Response Example
  slug: msk-api-create-configuration-response-example
- key_count: 0
  name: Msk Api Delete Cluster Request Example
  slug: msk-api-delete-cluster-request-example
- key_count: 2
  name: Msk Api Delete Cluster Response Example
  slug: msk-api-delete-cluster-response-example
- key_count: 0
  name: Msk Api Delete Configuration Request Example
  slug: msk-api-delete-configuration-request-example
- key_count: 2
  name: Msk Api Delete Configuration Response Example
  slug: msk-api-delete-configuration-response-example
- key_count: 0
  name: Msk Api Describe Cluster Operation Request Example
  slug: msk-api-describe-cluster-operation-request-example
- key_count: 1
  name: Msk Api Describe Cluster Operation Response Example
  slug: msk-api-describe-cluster-operation-response-example
- key_count: 0
  name: Msk Api Describe Cluster Request Example
  slug: msk-api-describe-cluster-request-example
- key_count: 1
  name: Msk Api Describe Cluster Response Example
  slug: msk-api-describe-cluster-response-example
- key_count: 0
  name: Msk Api Describe Cluster V2 Request Example
  slug: msk-api-describe-cluster-v2-request-example
- key_count: 1
  name: Msk Api Describe Cluster V2 Response Example
  slug: msk-api-describe-cluster-v2-response-example
- key_count: 0
  name: Msk Api Describe Configuration Request Example
  slug: msk-api-describe-configuration-request-example
- key_count: 7
  name: Msk Api Describe Configuration Response Example
  slug: msk-api-describe-configuration-response-example
- key_count: 0
  name: Msk Api Describe Configuration Revision Request Example
  slug: msk-api-describe-configuration-revision-request-example
- key_count: 5
  name: Msk Api Describe Configuration Revision Response Example
  slug: msk-api-describe-configuration-revision-response-example
- key_count: 2
  name: Msk Api Ebs Storage Info Example
  slug: msk-api-ebs-storage-info-example
- key_count: 1
  name: Msk Api Encryption At Rest Example
  slug: msk-api-encryption-at-rest-example
- key_count: 2
  name: Msk Api Encryption In Transit Example
  slug: msk-api-encryption-in-transit-example
- key_count: 2
  name: Msk Api Encryption Info Example
  slug: msk-api-encryption-info-example
- key_count: 0
  name: Msk Api Enhanced Monitoring Example
  slug: msk-api-enhanced-monitoring-example
- key_count: 2
  name: Msk Api Error Info Example
  slug: msk-api-error-info-example
- key_count: 2
  name: Msk Api Firehose Example
  slug: msk-api-firehose-example
- key_count: 0
  name: Msk Api Get Bootstrap Brokers Request Example
  slug: msk-api-get-bootstrap-brokers-request-example
- key_count: 7
  name: Msk Api Get Bootstrap Brokers Response Example
  slug: msk-api-get-bootstrap-brokers-response-example
- key_count: 0
  name: Msk Api Get Compatible Kafka Versions Request Example
  slug: msk-api-get-compatible-kafka-versions-request-example
- key_count: 1
  name: Msk Api Get Compatible Kafka Versions Response Example
  slug: msk-api-get-compatible-kafka-versions-response-example
- key_count: 1
  name: Msk Api Iam Example
  slug: msk-api-iam-example
- key_count: 1
  name: Msk Api Jmx Exporter Example
  slug: msk-api-jmx-exporter-example
- key_count: 1
  name: Msk Api Jmx Exporter Info Example
  slug: msk-api-jmx-exporter-info-example
- key_count: 2
  name: Msk Api Kafka Version Example
  slug: msk-api-kafka-version-example
- key_count: 0
  name: Msk Api Kafka Version Status Example
  slug: msk-api-kafka-version-status-example
- key_count: 0
  name: Msk Api List Cluster Operations Request Example
  slug: msk-api-list-cluster-operations-request-example
- key_count: 2
  name: Msk Api List Cluster Operations Response Example
  slug: msk-api-list-cluster-operations-response-example
- key_count: 0
  name: Msk Api List Clusters Request Example
  slug: msk-api-list-clusters-request-example
- key_count: 2
  name: Msk Api List Clusters Response Example
  slug: msk-api-list-clusters-response-example
- key_count: 0
  name: Msk Api List Clusters V2 Request Example
  slug: msk-api-list-clusters-v2-request-example
- key_count: 2
  name: Msk Api List Clusters V2 Response Example
  slug: msk-api-list-clusters-v2-response-example
- key_count: 0
  name: Msk Api List Configuration Revisions Request Example
  slug: msk-api-list-configuration-revisions-request-example
- key_count: 2
  name: Msk Api List Configuration Revisions Response Example
  slug: msk-api-list-configuration-revisions-response-example
- key_count: 0
  name: Msk Api List Configurations Request Example
  slug: msk-api-list-configurations-request-example
- key_count: 2
  name: Msk Api List Configurations Response Example
  slug: msk-api-list-configurations-response-example
- key_count: 0
  name: Msk Api List Kafka Versions Request Example
  slug: msk-api-list-kafka-versions-request-example
- key_count: 2
  name: Msk Api List Kafka Versions Response Example
  slug: msk-api-list-kafka-versions-response-example
- key_count: 0
  name: Msk Api List Nodes Request Example
  slug: msk-api-list-nodes-request-example
- key_count: 2
  name: Msk Api List Nodes Response Example
  slug: msk-api-list-nodes-response-example
- key_count: 0
  name: Msk Api List Scram Secrets Request Example
  slug: msk-api-list-scram-secrets-request-example
- key_count: 2
  name: Msk Api List Scram Secrets Response Example
  slug: msk-api-list-scram-secrets-response-example
- key_count: 0
  name: Msk Api List Tags For Resource Request Example
  slug: msk-api-list-tags-for-resource-request-example
- key_count: 1
  name: Msk Api List Tags For Resource Response Example
  slug: msk-api-list-tags-for-resource-response-example
- key_count: 1
  name: Msk Api Logging Info Example
  slug: msk-api-logging-info-example
- key_count: 0
  name: Msk Api Max Results Example
  slug: msk-api-max-results-example
- key_count: 12
  name: Msk Api Mutable Cluster Info Example
  slug: msk-api-mutable-cluster-info-example
- key_count: 1
  name: Msk Api Node Exporter Example
  slug: msk-api-node-exporter-example
- key_count: 1
  name: Msk Api Node Exporter Info Example
  slug: msk-api-node-exporter-info-example
- key_count: 6
  name: Msk Api Node Info Example
  slug: msk-api-node-info-example
- key_count: 0
  name: Msk Api Node Type Example
  slug: msk-api-node-type-example
- key_count: 1
  name: Msk Api Open Monitoring Example
  slug: msk-api-open-monitoring-example
- key_count: 1
  name: Msk Api Open Monitoring Info Example
  slug: msk-api-open-monitoring-info-example
- key_count: 2
  name: Msk Api Prometheus Example
  slug: msk-api-prometheus-example
- key_count: 2
  name: Msk Api Prometheus Info Example
  slug: msk-api-prometheus-info-example
- key_count: 11
  name: Msk Api Provisioned Example
  slug: msk-api-provisioned-example
- key_count: 10
  name: Msk Api Provisioned Request Example
  slug: msk-api-provisioned-request-example
- key_count: 2
  name: Msk Api Provisioned Throughput Example
  slug: msk-api-provisioned-throughput-example
- key_count: 1
  name: Msk Api Public Access Example
  slug: msk-api-public-access-example
- key_count: 1
  name: Msk Api Reboot Broker Request Example
  slug: msk-api-reboot-broker-request-example
- key_count: 2
  name: Msk Api Reboot Broker Response Example
  slug: msk-api-reboot-broker-response-example
- key_count: 3
  name: Msk Api S3 Example
  slug: msk-api-s3-example
- key_count: 2
  name: Msk Api Sasl Example
  slug: msk-api-sasl-example
- key_count: 1
  name: Msk Api Scram Example
  slug: msk-api-scram-example
- key_count: 1
  name: Msk Api Serverless Client Authentication Example
  slug: msk-api-serverless-client-authentication-example
- key_count: 2
  name: Msk Api Serverless Example
  slug: msk-api-serverless-example
- key_count: 2
  name: Msk Api Serverless Request Example
  slug: msk-api-serverless-request-example
- key_count: 1
  name: Msk Api Serverless Sasl Example
  slug: msk-api-serverless-sasl-example
- key_count: 2
  name: Msk Api State Info Example
  slug: msk-api-state-info-example
- key_count: 1
  name: Msk Api Storage Info Example
  slug: msk-api-storage-info-example
- key_count: 0
  name: Msk Api Storage Mode Example
  slug: msk-api-storage-mode-example
- key_count: 1
  name: Msk Api Tag Resource Request Example
  slug: msk-api-tag-resource-request-example
- key_count: 2
  name: Msk Api Tls Example
  slug: msk-api-tls-example
- key_count: 1
  name: Msk Api Unauthenticated Example
  slug: msk-api-unauthenticated-example
- key_count: 0
  name: Msk Api Unauthorized Exception Example
  slug: msk-api-unauthorized-exception-example
- key_count: 3
  name: Msk Api Unprocessed Scram Secret Example
  slug: msk-api-unprocessed-scram-secret-example
- key_count: 0
  name: Msk Api Untag Resource Request Example
  slug: msk-api-untag-resource-request-example
- key_count: 2
  name: Msk Api Update Broker Count Request Example
  slug: msk-api-update-broker-count-request-example
- key_count: 2
  name: Msk Api Update Broker Count Response Example
  slug: msk-api-update-broker-count-response-example
- key_count: 2
  name: Msk Api Update Broker Storage Request Example
  slug: msk-api-update-broker-storage-request-example
- key_count: 2
  name: Msk Api Update Broker Storage Response Example
  slug: msk-api-update-broker-storage-response-example
- key_count: 2
  name: Msk Api Update Broker Type Request Example
  slug: msk-api-update-broker-type-request-example
- key_count: 2
  name: Msk Api Update Broker Type Response Example
  slug: msk-api-update-broker-type-response-example
- key_count: 2
  name: Msk Api Update Cluster Configuration Request Example
  slug: msk-api-update-cluster-configuration-request-example
- key_count: 2
  name: Msk Api Update Cluster Configuration Response Example
  slug: msk-api-update-cluster-configuration-response-example
- key_count: 3
  name: Msk Api Update Cluster Kafka Version Request Example
  slug: msk-api-update-cluster-kafka-version-request-example
- key_count: 2
  name: Msk Api Update Cluster Kafka Version Response Example
  slug: msk-api-update-cluster-kafka-version-response-example
- key_count: 2
  name: Msk Api Update Configuration Request Example
  slug: msk-api-update-configuration-request-example
- key_count: 2
  name: Msk Api Update Configuration Response Example
  slug: msk-api-update-configuration-response-example
- key_count: 2
  name: Msk Api Update Connectivity Request Example
  slug: msk-api-update-connectivity-request-example
- key_count: 2
  name: Msk Api Update Connectivity Response Example
  slug: msk-api-update-connectivity-response-example
- key_count: 4
  name: Msk Api Update Monitoring Request Example
  slug: msk-api-update-monitoring-request-example
- key_count: 2
  name: Msk Api Update Monitoring Response Example
  slug: msk-api-update-monitoring-response-example
- key_count: 3
  name: Msk Api Update Security Request Example
  slug: msk-api-update-security-request-example
- key_count: 2
  name: Msk Api Update Security Response Example
  slug: msk-api-update-security-response-example
- key_count: 4
  name: Msk Api Update Storage Request Example
  slug: msk-api-update-storage-request-example
- key_count: 2
  name: Msk Api Update Storage Response Example
  slug: msk-api-update-storage-response-example
- key_count: 2
  name: Msk Api Vpc Config Example
  slug: msk-api-vpc-config-example
- key_count: 5
  name: Msk Api Zookeeper Node Info Example
  slug: msk-api-zookeeper-node-info-example
features:
- description: Automatically provisions, configures, and maintains Apache Kafka clusters without operational overhead.
  name: Fully Managed Kafka
- description: Multi-AZ deployments with automatic replication and failover for data durability.
  name: High Durability
- description: Serverless cluster mode that automatically scales capacity to match streaming demand.
  name: MSK Serverless
- description: Fully managed Kafka Connect to stream data to and from databases and other services.
  name: MSK Connect
- description: Offload older data to low-cost Amazon S3 storage while keeping recent data on brokers.
  name: Tiered Storage
- description: Manage and enforce schemas for Kafka topics with AWS Glue Schema Registry integration.
  name: Schema Registry
finops:
- has_sources: true
  method: derived
  name: Amazon MSK Finops
  primary_unit: gb
  service_category: ''
  slug: amazon-msk-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-msk.png
integrations:
- description: Process MSK streams with Kinesis Data Analytics for Apache Flink.
  name: Amazon Kinesis Data Analytics
- description: Trigger Lambda functions from MSK topics for serverless stream processing.
  name: AWS Lambda
- description: Use MSK Connect to sink data from Kafka topics to S3 buckets.
  name: Amazon S3
- description: Monitor cluster and broker metrics with CloudWatch dashboards and alarms.
  name: Amazon CloudWatch
- description: Authenticate Kafka clients using IAM roles for MSK cluster access control.
  name: AWS IAM
- description: Enforce data schemas for Kafka producers and consumers.
  name: AWS Glue Schema Registry
json_schemas:
- name: CreateChannelRequest
  property_count: 8
  slug: amazon-msk-create-channel-request
- name: CreateClusterRequest
  property_count: 13
  slug: amazon-msk-create-cluster-request
- name: CreateClusterV2Response
  property_count: 4
  slug: amazon-msk-create-cluster-v2-response
- name: CreateConfigurationRequest
  property_count: 4
  slug: amazon-msk-create-configuration-request
- name: CreateConfigurationResponse
  property_count: 5
  slug: amazon-msk-create-configuration-response
- name: CreateConnectorRequest
  property_count: 14
  slug: amazon-msk-create-connector-request
- name: CreateCustomPluginRequest
  property_count: 5
  slug: amazon-msk-create-custom-plugin-request
- name: CreateCustomPluginResponse
  property_count: 4
  slug: amazon-msk-create-custom-plugin-response
- name: CreateReplicatorRequest
  property_count: 7
  slug: amazon-msk-create-replicator-request
- name: CreateReplicatorResponse
  property_count: 3
  slug: amazon-msk-create-replicator-response
- name: CreateTopicRequest
  property_count: 5
  slug: amazon-msk-create-topic-request
- name: CreateVpcConnectionRequest
  property_count: 6
  slug: amazon-msk-create-vpc-connection-request
- name: CreateVpcConnectionResponse
  property_count: 8
  slug: amazon-msk-create-vpc-connection-response
- name: CreateWorkerConfigurationRequest
  property_count: 4
  slug: amazon-msk-create-worker-configuration-request
- name: CreateWorkerConfigurationResponse
  property_count: 5
  slug: amazon-msk-create-worker-configuration-response
- name: DeleteChannelRequest
  property_count: 2
  slug: amazon-msk-delete-channel-request
- name: DeleteClusterPolicyRequest
  property_count: 1
  slug: amazon-msk-delete-cluster-policy-request
- name: DeleteClusterPolicyResponse
  property_count: 0
  slug: amazon-msk-delete-cluster-policy-response
- name: DeleteCustomPluginResponse
  property_count: 2
  slug: amazon-msk-delete-custom-plugin-response
- name: DeleteReplicatorResponse
  property_count: 2
  slug: amazon-msk-delete-replicator-response
- name: DeleteVpcConnectionResponse
  property_count: 2
  slug: amazon-msk-delete-vpc-connection-response
- name: DeleteWorkerConfigurationResponse
  property_count: 2
  slug: amazon-msk-delete-worker-configuration-response
- name: DescribeChannelResponse
  property_count: 13
  slug: amazon-msk-describe-channel-response
- name: DescribeConfigurationResponse
  property_count: 7
  slug: amazon-msk-describe-configuration-response
- name: DescribeConfigurationRevisionResponse
  property_count: 5
  slug: amazon-msk-describe-configuration-revision-response
- name: DescribeConnectorOperationResponse
  property_count: 12
  slug: amazon-msk-describe-connector-operation-response
- name: DescribeCustomPluginResponse
  property_count: 7
  slug: amazon-msk-describe-custom-plugin-response
- name: DescribeReplicatorResponse
  property_count: 14
  slug: amazon-msk-describe-replicator-response
- name: DescribeTopicPartitionsRequest
  property_count: 4
  slug: amazon-msk-describe-topic-partitions-request
- name: DescribeTopicResponse
  property_count: 6
  slug: amazon-msk-describe-topic-response
- name: DescribeVpcConnectionResponse
  property_count: 9
  slug: amazon-msk-describe-vpc-connection-response
- name: DescribeWorkerConfigurationResponse
  property_count: 6
  slug: amazon-msk-describe-worker-configuration-response
- name: GetBootstrapBrokersResponse
  property_count: 14
  slug: amazon-msk-get-bootstrap-brokers-response
- name: GetClusterPolicyRequest
  property_count: 1
  slug: amazon-msk-get-cluster-policy-request
- name: GetClusterPolicyResponse
  property_count: 2
  slug: amazon-msk-get-cluster-policy-response
- name: GetCompatibleKafkaVersionsRequest
  property_count: 1
  slug: amazon-msk-get-compatible-kafka-versions-request
- name: GetCompatibleKafkaVersionsResponse
  property_count: 1
  slug: amazon-msk-get-compatible-kafka-versions-response
- name: KafkaconnectListTagsForResourceRequest
  property_count: 1
  slug: amazon-msk-kafkaconnect-list-tags-for-resource-request
- name: KafkaconnectTagResourceRequest
  property_count: 2
  slug: amazon-msk-kafkaconnect-tag-resource-request
- name: KafkaconnectUntagResourceRequest
  property_count: 2
  slug: amazon-msk-kafkaconnect-untag-resource-request
- name: ListChannelsRequest
  property_count: 4
  slug: amazon-msk-list-channels-request
- name: ListChannelsResponse
  property_count: 2
  slug: amazon-msk-list-channels-response
- name: ListClientVpcConnectionsRequest
  property_count: 3
  slug: amazon-msk-list-client-vpc-connections-request
- name: ListClusterOperationsRequest
  property_count: 3
  slug: amazon-msk-list-cluster-operations-request
- name: ListClustersRequest
  property_count: 3
  slug: amazon-msk-list-clusters-request
- name: ListClustersV2Request
  property_count: 4
  slug: amazon-msk-list-clusters-v2-request
- name: ListConfigurationRevisionsRequest
  property_count: 3
  slug: amazon-msk-list-configuration-revisions-request
- name: ListCustomPluginsRequest
  property_count: 3
  slug: amazon-msk-list-custom-plugins-request
- name: ListCustomPluginsResponse
  property_count: 2
  slug: amazon-msk-list-custom-plugins-response
- name: ListKafkaVersionsRequest
  property_count: 2
  slug: amazon-msk-list-kafka-versions-request
- name: ListKafkaVersionsResponse
  property_count: 2
  slug: amazon-msk-list-kafka-versions-response
- name: ListReplicatorsRequest
  property_count: 3
  slug: amazon-msk-list-replicators-request
- name: ListReplicatorsResponse
  property_count: 2
  slug: amazon-msk-list-replicators-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-msk-list-tags-for-resource-request
- name: ListTopicsRequest
  property_count: 4
  slug: amazon-msk-list-topics-request
- name: ListTopicsResponse
  property_count: 2
  slug: amazon-msk-list-topics-response
- name: ListVpcConnectionsRequest
  property_count: 2
  slug: amazon-msk-list-vpc-connections-request
- name: ListVpcConnectionsResponse
  property_count: 2
  slug: amazon-msk-list-vpc-connections-response
- name: ListWorkerConfigurationsRequest
  property_count: 3
  slug: amazon-msk-list-worker-configurations-request
- name: ListWorkerConfigurationsResponse
  property_count: 2
  slug: amazon-msk-list-worker-configurations-response
- name: PutClusterPolicyRequest
  property_count: 3
  slug: amazon-msk-put-cluster-policy-request
- name: PutClusterPolicyResponse
  property_count: 1
  slug: amazon-msk-put-cluster-policy-response
- name: RestartConnectorRequest
  property_count: 2
  slug: amazon-msk-restart-connector-request
- name: TagResourceRequest
  property_count: 2
  slug: amazon-msk-tag-resource-request
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-msk-untag-resource-request
- name: UpdateChannelRequest
  property_count: 4
  slug: amazon-msk-update-channel-request
- name: UpdateConfigurationRequest
  property_count: 3
  slug: amazon-msk-update-configuration-request
- name: UpdateConnectorRequest
  property_count: 8
  slug: amazon-msk-update-connector-request
- name: UpdateMonitoringRequest
  property_count: 5
  slug: amazon-msk-update-monitoring-request
- name: UpdateReplicationInfoRequest
  property_count: 9
  slug: amazon-msk-update-replication-info-request
- name: UpdateTopicRequest
  property_count: 4
  slug: amazon-msk-update-topic-request
- name: UpdateTopicResponse
  property_count: 3
  slug: amazon-msk-update-topic-response
- name: BatchAssociateScramSecretRequest
  property_count: 1
  slug: msk-api-batch-associate-scram-secret-request
- name: BatchAssociateScramSecretResponse
  property_count: 2
  slug: msk-api-batch-associate-scram-secret-response
- name: BatchDisassociateScramSecretRequest
  property_count: 1
  slug: msk-api-batch-disassociate-scram-secret-request
- name: BatchDisassociateScramSecretResponse
  property_count: 2
  slug: msk-api-batch-disassociate-scram-secret-response
- name: BrokerAZDistribution
  property_count: 0
  slug: msk-api-broker-az-distribution
- name: BrokerEBSVolumeInfo
  property_count: 3
  slug: msk-api-broker-ebs-volume-info
- name: BrokerLogs
  property_count: 3
  slug: msk-api-broker-logs
- name: BrokerNodeGroupInfo
  property_count: 6
  slug: msk-api-broker-node-group-info
- name: BrokerNodeInfo
  property_count: 6
  slug: msk-api-broker-node-info
- name: BrokerSoftwareInfo
  property_count: 3
  slug: msk-api-broker-software-info
- name: ClientAuthentication
  property_count: 3
  slug: msk-api-client-authentication
- name: ClientBroker
  property_count: 0
  slug: msk-api-client-broker
- name: CloudWatchLogs
  property_count: 2
  slug: msk-api-cloud-watch-logs
- name: ClusterInfo
  property_count: 19
  slug: msk-api-cluster-info
- name: ClusterOperationInfo
  property_count: 11
  slug: msk-api-cluster-operation-info
- name: ClusterOperationStepInfo
  property_count: 1
  slug: msk-api-cluster-operation-step-info
- name: ClusterOperationStep
  property_count: 2
  slug: msk-api-cluster-operation-step
- name: Cluster
  property_count: 11
  slug: msk-api-cluster
- name: ClusterState
  property_count: 0
  slug: msk-api-cluster-state
- name: ClusterType
  property_count: 0
  slug: msk-api-cluster-type
- name: CompatibleKafkaVersion
  property_count: 2
  slug: msk-api-compatible-kafka-version
- name: ConfigurationInfo
  property_count: 2
  slug: msk-api-configuration-info
- name: ConfigurationRevision
  property_count: 3
  slug: msk-api-configuration-revision
- name: Configuration
  property_count: 7
  slug: msk-api-configuration
- name: ConfigurationState
  property_count: 0
  slug: msk-api-configuration-state
- name: ConnectivityInfo
  property_count: 1
  slug: msk-api-connectivity-info
- name: CreateClusterRequest
  property_count: 12
  slug: msk-api-create-cluster-request
- name: CreateClusterResponse
  property_count: 3
  slug: msk-api-create-cluster-response
- name: CreateClusterV2Request
  property_count: 4
  slug: msk-api-create-cluster-v2-request
- name: CreateClusterV2Response
  property_count: 4
  slug: msk-api-create-cluster-v2-response
- name: CreateConfigurationRequest
  property_count: 4
  slug: msk-api-create-configuration-request
- name: CreateConfigurationResponse
  property_count: 5
  slug: msk-api-create-configuration-response
- name: DeleteClusterRequest
  property_count: 0
  slug: msk-api-delete-cluster-request
- name: DeleteClusterResponse
  property_count: 2
  slug: msk-api-delete-cluster-response
- name: DeleteConfigurationRequest
  property_count: 0
  slug: msk-api-delete-configuration-request
- name: DeleteConfigurationResponse
  property_count: 2
  slug: msk-api-delete-configuration-response
- name: DescribeClusterOperationRequest
  property_count: 0
  slug: msk-api-describe-cluster-operation-request
- name: DescribeClusterOperationResponse
  property_count: 1
  slug: msk-api-describe-cluster-operation-response
- name: DescribeClusterRequest
  property_count: 0
  slug: msk-api-describe-cluster-request
- name: DescribeClusterResponse
  property_count: 1
  slug: msk-api-describe-cluster-response
- name: DescribeClusterV2Request
  property_count: 0
  slug: msk-api-describe-cluster-v2-request
- name: DescribeClusterV2Response
  property_count: 1
  slug: msk-api-describe-cluster-v2-response
- name: DescribeConfigurationRequest
  property_count: 0
  slug: msk-api-describe-configuration-request
- name: DescribeConfigurationResponse
  property_count: 7
  slug: msk-api-describe-configuration-response
- name: DescribeConfigurationRevisionRequest
  property_count: 0
  slug: msk-api-describe-configuration-revision-request
- name: DescribeConfigurationRevisionResponse
  property_count: 5
  slug: msk-api-describe-configuration-revision-response
- name: EBSStorageInfo
  property_count: 2
  slug: msk-api-ebs-storage-info
- name: EncryptionAtRest
  property_count: 1
  slug: msk-api-encryption-at-rest
- name: EncryptionInTransit
  property_count: 2
  slug: msk-api-encryption-in-transit
- name: EncryptionInfo
  property_count: 2
  slug: msk-api-encryption-info
- name: EnhancedMonitoring
  property_count: 0
  slug: msk-api-enhanced-monitoring
- name: ErrorInfo
  property_count: 2
  slug: msk-api-error-info
- name: Firehose
  property_count: 2
  slug: msk-api-firehose
- name: GetBootstrapBrokersRequest
  property_count: 0
  slug: msk-api-get-bootstrap-brokers-request
- name: GetBootstrapBrokersResponse
  property_count: 7
  slug: msk-api-get-bootstrap-brokers-response
- name: GetCompatibleKafkaVersionsRequest
  property_count: 0
  slug: msk-api-get-compatible-kafka-versions-request
- name: GetCompatibleKafkaVersionsResponse
  property_count: 1
  slug: msk-api-get-compatible-kafka-versions-response
- name: Iam
  property_count: 1
  slug: msk-api-iam
- name: JmxExporterInfo
  property_count: 1
  slug: msk-api-jmx-exporter-info
- name: JmxExporter
  property_count: 1
  slug: msk-api-jmx-exporter
- name: KafkaVersion
  property_count: 2
  slug: msk-api-kafka-version
- name: KafkaVersionStatus
  property_count: 0
  slug: msk-api-kafka-version-status
- name: ListClusterOperationsRequest
  property_count: 0
  slug: msk-api-list-cluster-operations-request
- name: ListClusterOperationsResponse
  property_count: 2
  slug: msk-api-list-cluster-operations-response
- name: ListClustersRequest
  property_count: 0
  slug: msk-api-list-clusters-request
- name: ListClustersResponse
  property_count: 2
  slug: msk-api-list-clusters-response
- name: ListClustersV2Request
  property_count: 0
  slug: msk-api-list-clusters-v2-request
- name: ListClustersV2Response
  property_count: 2
  slug: msk-api-list-clusters-v2-response
- name: ListConfigurationRevisionsRequest
  property_count: 0
  slug: msk-api-list-configuration-revisions-request
- name: ListConfigurationRevisionsResponse
  property_count: 2
  slug: msk-api-list-configuration-revisions-response
- name: ListConfigurationsRequest
  property_count: 0
  slug: msk-api-list-configurations-request
- name: ListConfigurationsResponse
  property_count: 2
  slug: msk-api-list-configurations-response
- name: ListKafkaVersionsRequest
  property_count: 0
  slug: msk-api-list-kafka-versions-request
- name: ListKafkaVersionsResponse
  property_count: 2
  slug: msk-api-list-kafka-versions-response
- name: ListNodesRequest
  property_count: 0
  slug: msk-api-list-nodes-request
- name: ListNodesResponse
  property_count: 2
  slug: msk-api-list-nodes-response
- name: ListScramSecretsRequest
  property_count: 0
  slug: msk-api-list-scram-secrets-request
- name: ListScramSecretsResponse
  property_count: 2
  slug: msk-api-list-scram-secrets-response
- name: ListTagsForResourceRequest
  property_count: 0
  slug: msk-api-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: msk-api-list-tags-for-resource-response
- name: LoggingInfo
  property_count: 1
  slug: msk-api-logging-info
- name: MaxResults
  property_count: 0
  slug: msk-api-max-results
- name: MutableClusterInfo
  property_count: 12
  slug: msk-api-mutable-cluster-info
- name: NodeExporterInfo
  property_count: 1
  slug: msk-api-node-exporter-info
- name: NodeExporter
  property_count: 1
  slug: msk-api-node-exporter
- name: NodeInfo
  property_count: 6
  slug: msk-api-node-info
- name: NodeType
  property_count: 0
  slug: msk-api-node-type
- name: OpenMonitoringInfo
  property_count: 1
  slug: msk-api-open-monitoring-info
- name: OpenMonitoring
  property_count: 1
  slug: msk-api-open-monitoring
- name: PrometheusInfo
  property_count: 2
  slug: msk-api-prometheus-info
- name: Prometheus
  property_count: 2
  slug: msk-api-prometheus
- name: ProvisionedRequest
  property_count: 10
  slug: msk-api-provisioned-request
- name: Provisioned
  property_count: 11
  slug: msk-api-provisioned
- name: ProvisionedThroughput
  property_count: 2
  slug: msk-api-provisioned-throughput
- name: PublicAccess
  property_count: 1
  slug: msk-api-public-access
- name: RebootBrokerRequest
  property_count: 1
  slug: msk-api-reboot-broker-request
- name: RebootBrokerResponse
  property_count: 2
  slug: msk-api-reboot-broker-response
- name: S3
  property_count: 3
  slug: msk-api-s3
- name: Sasl
  property_count: 2
  slug: msk-api-sasl
- name: Scram
  property_count: 1
  slug: msk-api-scram
- name: ServerlessClientAuthentication
  property_count: 1
  slug: msk-api-serverless-client-authentication
- name: ServerlessRequest
  property_count: 2
  slug: msk-api-serverless-request
- name: ServerlessSasl
  property_count: 1
  slug: msk-api-serverless-sasl
- name: Serverless
  property_count: 2
  slug: msk-api-serverless
- name: StateInfo
  property_count: 2
  slug: msk-api-state-info
- name: StorageInfo
  property_count: 1
  slug: msk-api-storage-info
- name: StorageMode
  property_count: 0
  slug: msk-api-storage-mode
- name: TagResourceRequest
  property_count: 1
  slug: msk-api-tag-resource-request
- name: Tls
  property_count: 2
  slug: msk-api-tls
- name: Unauthenticated
  property_count: 1
  slug: msk-api-unauthenticated
- name: UnauthorizedException
  property_count: 0
  slug: msk-api-unauthorized-exception
- name: UnprocessedScramSecret
  property_count: 3
  slug: msk-api-unprocessed-scram-secret
- name: UntagResourceRequest
  property_count: 0
  slug: msk-api-untag-resource-request
- name: UpdateBrokerCountRequest
  property_count: 2
  slug: msk-api-update-broker-count-request
- name: UpdateBrokerCountResponse
  property_count: 2
  slug: msk-api-update-broker-count-response
- name: UpdateBrokerStorageRequest
  property_count: 2
  slug: msk-api-update-broker-storage-request
- name: UpdateBrokerStorageResponse
  property_count: 2
  slug: msk-api-update-broker-storage-response
- name: UpdateBrokerTypeRequest
  property_count: 2
  slug: msk-api-update-broker-type-request
- name: UpdateBrokerTypeResponse
  property_count: 2
  slug: msk-api-update-broker-type-response
- name: UpdateClusterConfigurationRequest
  property_count: 2
  slug: msk-api-update-cluster-configuration-request
- name: UpdateClusterConfigurationResponse
  property_count: 2
  slug: msk-api-update-cluster-configuration-response
- name: UpdateClusterKafkaVersionRequest
  property_count: 3
  slug: msk-api-update-cluster-kafka-version-request
- name: UpdateClusterKafkaVersionResponse
  property_count: 2
  slug: msk-api-update-cluster-kafka-version-response
- name: UpdateConfigurationRequest
  property_count: 2
  slug: msk-api-update-configuration-request
- name: UpdateConfigurationResponse
  property_count: 2
  slug: msk-api-update-configuration-response
- name: UpdateConnectivityRequest
  property_count: 2
  slug: msk-api-update-connectivity-request
- name: UpdateConnectivityResponse
  property_count: 2
  slug: msk-api-update-connectivity-response
- name: UpdateMonitoringRequest
  property_count: 4
  slug: msk-api-update-monitoring-request
- name: UpdateMonitoringResponse
  property_count: 2
  slug: msk-api-update-monitoring-response
- name: UpdateSecurityRequest
  property_count: 3
  slug: msk-api-update-security-request
- name: UpdateSecurityResponse
  property_count: 2
  slug: msk-api-update-security-response
- name: UpdateStorageRequest
  property_count: 4
  slug: msk-api-update-storage-request
- name: UpdateStorageResponse
  property_count: 2
  slug: msk-api-update-storage-response
- name: VpcConfig
  property_count: 2
  slug: msk-api-vpc-config
- name: ZookeeperNodeInfo
  property_count: 5
  slug: msk-api-zookeeper-node-info
json_structures:
- name: Msk Api Batch Associate Scram Secret Request Structure
  property_count: 1
  slug: msk-api-batch-associate-scram-secret-request-structure
- name: Msk Api Batch Associate Scram Secret Response Structure
  property_count: 2
  slug: msk-api-batch-associate-scram-secret-response-structure
- name: Msk Api Batch Disassociate Scram Secret Request Structure
  property_count: 1
  slug: msk-api-batch-disassociate-scram-secret-request-structure
- name: Msk Api Batch Disassociate Scram Secret Response Structure
  property_count: 2
  slug: msk-api-batch-disassociate-scram-secret-response-structure
- name: Msk Api Broker Az Distribution Structure
  property_count: 0
  slug: msk-api-broker-az-distribution-structure
- name: Msk Api Broker Ebs Volume Info Structure
  property_count: 3
  slug: msk-api-broker-ebs-volume-info-structure
- name: Msk Api Broker Logs Structure
  property_count: 3
  slug: msk-api-broker-logs-structure
- name: Msk Api Broker Node Group Info Structure
  property_count: 6
  slug: msk-api-broker-node-group-info-structure
- name: Msk Api Broker Node Info Structure
  property_count: 6
  slug: msk-api-broker-node-info-structure
- name: Msk Api Broker Software Info Structure
  property_count: 3
  slug: msk-api-broker-software-info-structure
- name: Msk Api Client Authentication Structure
  property_count: 3
  slug: msk-api-client-authentication-structure
- name: Msk Api Client Broker Structure
  property_count: 0
  slug: msk-api-client-broker-structure
- name: Msk Api Cloud Watch Logs Structure
  property_count: 2
  slug: msk-api-cloud-watch-logs-structure
- name: Msk Api Cluster Info Structure
  property_count: 19
  slug: msk-api-cluster-info-structure
- name: Msk Api Cluster Operation Info Structure
  property_count: 11
  slug: msk-api-cluster-operation-info-structure
- name: Msk Api Cluster Operation Step Info Structure
  property_count: 1
  slug: msk-api-cluster-operation-step-info-structure
- name: Msk Api Cluster Operation Step Structure
  property_count: 2
  slug: msk-api-cluster-operation-step-structure
- name: Msk Api Cluster State Structure
  property_count: 0
  slug: msk-api-cluster-state-structure
- name: Msk Api Cluster Structure
  property_count: 11
  slug: msk-api-cluster-structure
- name: Msk Api Cluster Type Structure
  property_count: 0
  slug: msk-api-cluster-type-structure
- name: Msk Api Compatible Kafka Version Structure
  property_count: 2
  slug: msk-api-compatible-kafka-version-structure
- name: Msk Api Configuration Info Structure
  property_count: 2
  slug: msk-api-configuration-info-structure
- name: Msk Api Configuration Revision Structure
  property_count: 3
  slug: msk-api-configuration-revision-structure
- name: Msk Api Configuration State Structure
  property_count: 0
  slug: msk-api-configuration-state-structure
- name: Msk Api Configuration Structure
  property_count: 7
  slug: msk-api-configuration-structure
- name: Msk Api Connectivity Info Structure
  property_count: 1
  slug: msk-api-connectivity-info-structure
- name: Msk Api Create Cluster Request Structure
  property_count: 12
  slug: msk-api-create-cluster-request-structure
- name: Msk Api Create Cluster Response Structure
  property_count: 3
  slug: msk-api-create-cluster-response-structure
- name: Msk Api Create Cluster V2 Request Structure
  property_count: 4
  slug: msk-api-create-cluster-v2-request-structure
- name: Msk Api Create Cluster V2 Response Structure
  property_count: 4
  slug: msk-api-create-cluster-v2-response-structure
- name: Msk Api Create Configuration Request Structure
  property_count: 4
  slug: msk-api-create-configuration-request-structure
- name: Msk Api Create Configuration Response Structure
  property_count: 5
  slug: msk-api-create-configuration-response-structure
- name: Msk Api Delete Cluster Request Structure
  property_count: 0
  slug: msk-api-delete-cluster-request-structure
- name: Msk Api Delete Cluster Response Structure
  property_count: 2
  slug: msk-api-delete-cluster-response-structure
- name: Msk Api Delete Configuration Request Structure
  property_count: 0
  slug: msk-api-delete-configuration-request-structure
- name: Msk Api Delete Configuration Response Structure
  property_count: 2
  slug: msk-api-delete-configuration-response-structure
- name: Msk Api Describe Cluster Operation Request Structure
  property_count: 0
  slug: msk-api-describe-cluster-operation-request-structure
- name: Msk Api Describe Cluster Operation Response Structure
  property_count: 1
  slug: msk-api-describe-cluster-operation-response-structure
- name: Msk Api Describe Cluster Request Structure
  property_count: 0
  slug: msk-api-describe-cluster-request-structure
- name: Msk Api Describe Cluster Response Structure
  property_count: 1
  slug: msk-api-describe-cluster-response-structure
- name: Msk Api Describe Cluster V2 Request Structure
  property_count: 0
  slug: msk-api-describe-cluster-v2-request-structure
- name: Msk Api Describe Cluster V2 Response Structure
  property_count: 1
  slug: msk-api-describe-cluster-v2-response-structure
- name: Msk Api Describe Configuration Request Structure
  property_count: 0
  slug: msk-api-describe-configuration-request-structure
- name: Msk Api Describe Configuration Response Structure
  property_count: 7
  slug: msk-api-describe-configuration-response-structure
- name: Msk Api Describe Configuration Revision Request Structure
  property_count: 0
  slug: msk-api-describe-configuration-revision-request-structure
- name: Msk Api Describe Configuration Revision Response Structure
  property_count: 5
  slug: msk-api-describe-configuration-revision-response-structure
- name: Msk Api Ebs Storage Info Structure
  property_count: 2
  slug: msk-api-ebs-storage-info-structure
- name: Msk Api Encryption At Rest Structure
  property_count: 1
  slug: msk-api-encryption-at-rest-structure
- name: Msk Api Encryption In Transit Structure
  property_count: 2
  slug: msk-api-encryption-in-transit-structure
- name: Msk Api Encryption Info Structure
  property_count: 2
  slug: msk-api-encryption-info-structure
- name: Msk Api Enhanced Monitoring Structure
  property_count: 0
  slug: msk-api-enhanced-monitoring-structure
- name: Msk Api Error Info Structure
  property_count: 2
  slug: msk-api-error-info-structure
- name: Msk Api Firehose Structure
  property_count: 2
  slug: msk-api-firehose-structure
- name: Msk Api Get Bootstrap Brokers Request Structure
  property_count: 0
  slug: msk-api-get-bootstrap-brokers-request-structure
- name: Msk Api Get Bootstrap Brokers Response Structure
  property_count: 7
  slug: msk-api-get-bootstrap-brokers-response-structure
- name: Msk Api Get Compatible Kafka Versions Request Structure
  property_count: 0
  slug: msk-api-get-compatible-kafka-versions-request-structure
- name: Msk Api Get Compatible Kafka Versions Response Structure
  property_count: 1
  slug: msk-api-get-compatible-kafka-versions-response-structure
- name: Msk Api Iam Structure
  property_count: 1
  slug: msk-api-iam-structure
- name: Msk Api Jmx Exporter Info Structure
  property_count: 1
  slug: msk-api-jmx-exporter-info-structure
- name: Msk Api Jmx Exporter Structure
  property_count: 1
  slug: msk-api-jmx-exporter-structure
- name: Msk Api Kafka Version Status Structure
  property_count: 0
  slug: msk-api-kafka-version-status-structure
- name: Msk Api Kafka Version Structure
  property_count: 2
  slug: msk-api-kafka-version-structure
- name: Msk Api List Cluster Operations Request Structure
  property_count: 0
  slug: msk-api-list-cluster-operations-request-structure
- name: Msk Api List Cluster Operations Response Structure
  property_count: 2
  slug: msk-api-list-cluster-operations-response-structure
- name: Msk Api List Clusters Request Structure
  property_count: 0
  slug: msk-api-list-clusters-request-structure
- name: Msk Api List Clusters Response Structure
  property_count: 2
  slug: msk-api-list-clusters-response-structure
- name: Msk Api List Clusters V2 Request Structure
  property_count: 0
  slug: msk-api-list-clusters-v2-request-structure
- name: Msk Api List Clusters V2 Response Structure
  property_count: 2
  slug: msk-api-list-clusters-v2-response-structure
- name: Msk Api List Configuration Revisions Request Structure
  property_count: 0
  slug: msk-api-list-configuration-revisions-request-structure
- name: Msk Api List Configuration Revisions Response Structure
  property_count: 2
  slug: msk-api-list-configuration-revisions-response-structure
- name: Msk Api List Configurations Request Structure
  property_count: 0
  slug: msk-api-list-configurations-request-structure
- name: Msk Api List Configurations Response Structure
  property_count: 2
  slug: msk-api-list-configurations-response-structure
- name: Msk Api List Kafka Versions Request Structure
  property_count: 0
  slug: msk-api-list-kafka-versions-request-structure
- name: Msk Api List Kafka Versions Response Structure
  property_count: 2
  slug: msk-api-list-kafka-versions-response-structure
- name: Msk Api List Nodes Request Structure
  property_count: 0
  slug: msk-api-list-nodes-request-structure
- name: Msk Api List Nodes Response Structure
  property_count: 2
  slug: msk-api-list-nodes-response-structure
- name: Msk Api List Scram Secrets Request Structure
  property_count: 0
  slug: msk-api-list-scram-secrets-request-structure
- name: Msk Api List Scram Secrets Response Structure
  property_count: 2
  slug: msk-api-list-scram-secrets-response-structure
- name: Msk Api List Tags For Resource Request Structure
  property_count: 0
  slug: msk-api-list-tags-for-resource-request-structure
- name: Msk Api List Tags For Resource Response Structure
  property_count: 1
  slug: msk-api-list-tags-for-resource-response-structure
- name: Msk Api Logging Info Structure
  property_count: 1
  slug: msk-api-logging-info-structure
- name: Msk Api Max Results Structure
  property_count: 0
  slug: msk-api-max-results-structure
- name: Msk Api Mutable Cluster Info Structure
  property_count: 12
  slug: msk-api-mutable-cluster-info-structure
- name: Msk Api Node Exporter Info Structure
  property_count: 1
  slug: msk-api-node-exporter-info-structure
- name: Msk Api Node Exporter Structure
  property_count: 1
  slug: msk-api-node-exporter-structure
- name: Msk Api Node Info Structure
  property_count: 6
  slug: msk-api-node-info-structure
- name: Msk Api Node Type Structure
  property_count: 0
  slug: msk-api-node-type-structure
- name: Msk Api Open Monitoring Info Structure
  property_count: 1
  slug: msk-api-open-monitoring-info-structure
- name: Msk Api Open Monitoring Structure
  property_count: 1
  slug: msk-api-open-monitoring-structure
- name: Msk Api Prometheus Info Structure
  property_count: 2
  slug: msk-api-prometheus-info-structure
- name: Msk Api Prometheus Structure
  property_count: 2
  slug: msk-api-prometheus-structure
- name: Msk Api Provisioned Request Structure
  property_count: 10
  slug: msk-api-provisioned-request-structure
- name: Msk Api Provisioned Structure
  property_count: 11
  slug: msk-api-provisioned-structure
- name: Msk Api Provisioned Throughput Structure
  property_count: 2
  slug: msk-api-provisioned-throughput-structure
- name: Msk Api Public Access Structure
  property_count: 1
  slug: msk-api-public-access-structure
- name: Msk Api Reboot Broker Request Structure
  property_count: 1
  slug: msk-api-reboot-broker-request-structure
- name: Msk Api Reboot Broker Response Structure
  property_count: 2
  slug: msk-api-reboot-broker-response-structure
- name: Msk Api S3 Structure
  property_count: 3
  slug: msk-api-s3-structure
- name: Msk Api Sasl Structure
  property_count: 2
  slug: msk-api-sasl-structure
- name: Msk Api Scram Structure
  property_count: 1
  slug: msk-api-scram-structure
- name: Msk Api Serverless Client Authentication Structure
  property_count: 1
  slug: msk-api-serverless-client-authentication-structure
- name: Msk Api Serverless Request Structure
  property_count: 2
  slug: msk-api-serverless-request-structure
- name: Msk Api Serverless Sasl Structure
  property_count: 1
  slug: msk-api-serverless-sasl-structure
- name: Msk Api Serverless Structure
  property_count: 2
  slug: msk-api-serverless-structure
- name: Msk Api State Info Structure
  property_count: 2
  slug: msk-api-state-info-structure
- name: Msk Api Storage Info Structure
  property_count: 1
  slug: msk-api-storage-info-structure
- name: Msk Api Storage Mode Structure
  property_count: 0
  slug: msk-api-storage-mode-structure
- name: Msk Api Tag Resource Request Structure
  property_count: 1
  slug: msk-api-tag-resource-request-structure
- name: Msk Api Tls Structure
  property_count: 2
  slug: msk-api-tls-structure
- name: Msk Api Unauthenticated Structure
  property_count: 1
  slug: msk-api-unauthenticated-structure
- name: Msk Api Unauthorized Exception Structure
  property_count: 0
  slug: msk-api-unauthorized-exception-structure
- name: Msk Api Unprocessed Scram Secret Structure
  property_count: 3
  slug: msk-api-unprocessed-scram-secret-structure
- name: Msk Api Untag Resource Request Structure
  property_count: 0
  slug: msk-api-untag-resource-request-structure
- name: Msk Api Update Broker Count Request Structure
  property_count: 2
  slug: msk-api-update-broker-count-request-structure
- name: Msk Api Update Broker Count Response Structure
  property_count: 2
  slug: msk-api-update-broker-count-response-structure
- name: Msk Api Update Broker Storage Request Structure
  property_count: 2
  slug: msk-api-update-broker-storage-request-structure
- name: Msk Api Update Broker Storage Response Structure
  property_count: 2
  slug: msk-api-update-broker-storage-response-structure
- name: Msk Api Update Broker Type Request Structure
  property_count: 2
  slug: msk-api-update-broker-type-request-structure
- name: Msk Api Update Broker Type Response Structure
  property_count: 2
  slug: msk-api-update-broker-type-response-structure
- name: Msk Api Update Cluster Configuration Request Structure
  property_count: 2
  slug: msk-api-update-cluster-configuration-request-structure
- name: Msk Api Update Cluster Configuration Response Structure
  property_count: 2
  slug: msk-api-update-cluster-configuration-response-structure
- name: Msk Api Update Cluster Kafka Version Request Structure
  property_count: 3
  slug: msk-api-update-cluster-kafka-version-request-structure
- name: Msk Api Update Cluster Kafka Version Response Structure
  property_count: 2
  slug: msk-api-update-cluster-kafka-version-response-structure
- name: Msk Api Update Configuration Request Structure
  property_count: 2
  slug: msk-api-update-configuration-request-structure
- name: Msk Api Update Configuration Response Structure
  property_count: 2
  slug: msk-api-update-configuration-response-structure
- name: Msk Api Update Connectivity Request Structure
  property_count: 2
  slug: msk-api-update-connectivity-request-structure
- name: Msk Api Update Connectivity Response Structure
  property_count: 2
  slug: msk-api-update-connectivity-response-structure
- name: Msk Api Update Monitoring Request Structure
  property_count: 4
  slug: msk-api-update-monitoring-request-structure
- name: Msk Api Update Monitoring Response Structure
  property_count: 2
  slug: msk-api-update-monitoring-response-structure
- name: Msk Api Update Security Request Structure
  property_count: 3
  slug: msk-api-update-security-request-structure
- name: Msk Api Update Security Response Structure
  property_count: 2
  slug: msk-api-update-security-response-structure
- name: Msk Api Update Storage Request Structure
  property_count: 4
  slug: msk-api-update-storage-request-structure
- name: Msk Api Update Storage Response Structure
  property_count: 2
  slug: msk-api-update-storage-response-structure
- name: Msk Api Vpc Config Structure
  property_count: 2
  slug: msk-api-vpc-config-structure
- name: Msk Api Zookeeper Node Info Structure
  property_count: 5
  slug: msk-api-zookeeper-node-info-structure
jsonld:
- class_count: 120
  name: Amazon Msk Context
  property_count: 145
  slug: amazon-msk-context
- class_count: 139
  name: Amazon Msk Msk Api Context
  property_count: 129
  slug: amazon-msk-msk-api-context
layout: provider
mcp_servers:
- description: MCP server; 27 tools listed.
  name: AWS Labs aws-msk MCP Server
  slug: aws-labs-aws-msk-mcp-server
modified: '2026-09-16'
name: Amazon MSK
nav: Providers
network: true
overview: 'Amazon MSK is listed with 14 APIs on the [APIs.io](https://apis.io/) network, including Clusters API, Compatible Kafka Versions API, Configurations API, and 11 more. Tagged areas include Amazon Web Services, Streaming, Kafka, Apache Kafka, and Event Streaming.


  The Amazon MSK catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon MSK''s developer surface includes CLI, changelog, signup flow, getting-started guide, authentication, developer portal, documentation, and 52 more developer resources.'
plans:
- name: Amazon MSK Plans Pricing
  plan_count: 20
  slug: amazon-msk-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 6
  name: Amazon MSK Rate Limits
  slug: amazon-msk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon MSK — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-msk-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Amazon MSK API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 3
  slug: amazon-msk-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Amazon MSK API Rules
  rule_count: 26
  severity_counts:
    error: 9
    hint: 0
    info: 5
    warn: 12
  slug: amazon-msk-spectral-rules
score:
  band: exemplar
  composite: 80.6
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
    base: 78.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 80.62
  coverage:
    artifact_dirs: 46
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 84.1
    developer_ergonomics: 79.5
    discoverability: 88.3
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 80.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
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
screenshot: https://apis.io/screenshots/amazon-msk/amazon-msk-2026-06-20T171749.png
security:
- kind: authentication
  name: Amazon MSK Authentication
  slug: amazon-msk-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon MSK Domain Security
  slug: amazon-msk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon MSK Vulnerability Disclosure
  slug: amazon-msk-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon MSK Trust Center
  slug: amazon-msk-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-msk
tags:
- Amazon Web Services
- Streaming
- Kafka
- Apache Kafka
- Event Streaming
- Data Pipeline
use_cases:
- description: Build real-time data pipelines for clickstream analytics, log aggregation, and metrics.
  name: Real-Time Data Streaming
- description: Implement event sourcing patterns with durable, ordered Kafka topics.
  name: Event Sourcing
- description: Process streaming data with Apache Flink, Spark Streaming, or custom consumers.
  name: Stream Processing
- description: Stream database changes to downstream systems using Debezium and MSK Connect.
  name: Database Change Data Capture
website: https://aws.amazon.com/msk/
---
