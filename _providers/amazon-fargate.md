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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: templated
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: Amazon Fargate Agentic Access
  operation_count: 21
  slug: amazon-fargate-agentic-access
  summary_line: 21 operations · 15 acting · 1 human-in-the-loop
api_count: 6
apis:
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: Operations for managing account-level settings
  name: Amazon Fargate Account Settings API
  phrasing_intents:
  - id: putAccountSetting
    intent: Change an account setting
    question: How do I change an account setting for Fargate?
  - id: listAccountSettings
    intent: List account settings
    question: What account settings are configured for my Fargate account?
  phrasing_ops: 2
  slug: amazon-fargate-account-settings-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing ECS clusters
  name: Amazon Fargate Clusters API
  phrasing_intents:
  - id: createCluster
    intent: Create an Fargate cluster
    question: How do I create a new Fargate cluster for my containerized apps?
  - id: describeClusters
    intent: Describe Fargate clusters
    question: How do I look up the settings of one or more Fargate clusters?
  - id: listClusters
    intent: List Fargate clusters
    question: Which Fargate clusters exist in my account?
  - id: deleteCluster
    intent: Delete a Fargate cluster
    question: How do I delete a Fargate cluster I no longer use?
  phrasing_ops: 4
  slug: amazon-fargate-clusters-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: Operations for deploying and managing long-running services
  name: Amazon Fargate Services API
  phrasing_intents:
  - id: createService
    intent: Run a Fargate service
    question: How do I run a task definition on Fargate without managing servers?
  - id: describeServices
    intent: Describe Fargate services
    question: What is the status of my Fargate services?
  - id: listServices
    intent: List Fargate services in a cluster
    question: Which Fargate services are running in my cluster?
  - id: updateService
    intent: Update a Fargate service
    question: How do I scale a Fargate service up or down?
  - id: deleteService
    intent: Delete a Fargate service
    question: How do I delete a Fargate service that still has tasks running?
  phrasing_ops: 5
  slug: amazon-fargate-services-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: Operations for tagging ECS resources
  name: Amazon Fargate Tagging API
  phrasing_intents:
  - id: tagResource
    intent: Tag an Fargate resource
    question: How do I tag an ECS task or service with custom metadata?
  - id: listTagsForResource
    intent: List tags on an Fargate resource
    question: What tags are attached to an ECS task or service?
  phrasing_ops: 2
  slug: amazon-fargate-tagging-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: Operations for registering and managing task definitions
  name: Amazon Fargate Task Definitions API
  phrasing_intents:
  - id: registerTaskDefinition
    intent: Register a Fargate task definition
    question: How do I register a new Fargate task definition with container definitions?
  - id: describeTaskDefinition
    intent: Describe a Fargate task definition
    question: What container definitions and CPU/memory does a Fargate task definition have?
  - id: listTaskDefinitions
    intent: List Fargate task definitions
    question: Which Fargate task definitions have I registered?
  - id: deregisterTaskDefinition
    intent: Deregister a Fargate task definition
    question: How do I deregister a Fargate task definition revision?
  phrasing_ops: 4
  slug: amazon-fargate-task-definitions-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: Operations for running and managing Fargate tasks
  name: Amazon Fargate Tasks API
  phrasing_intents:
  - id: runTask
    intent: Run a Fargate task
    question: How do I start a container task on Fargate without managing servers?
  - id: stopTask
    intent: Stop a Fargate task
    question: How do I stop a running Fargate task?
  - id: describeTasks
    intent: Describe Fargate tasks
    question: What is the status and network config of my Fargate tasks?
  - id: listTasks
    intent: List Fargate tasks
    question: Which Fargate tasks are running in my cluster?
  phrasing_ops: 4
  slug: amazon-fargate-tasks-api
arazzos:
- description: Enumerate clusters, describe one, then list its services and running tasks.
  name: Amazon Fargate Cluster Inventory Audit
  slug: amazon-fargate-cluster-inventory-audit-workflow
- description: Scale a service to zero and delete it, then delete the cluster once it has no active services.
  name: Amazon Fargate Decommission a Cluster
  slug: amazon-fargate-decommission-cluster-workflow
- description: Register a task definition, create a Fargate service, and poll until the running count meets the desired count.
  name: Amazon Fargate Deploy a Service
  slug: amazon-fargate-deploy-service-workflow
- description: Create a cluster, register a Fargate task definition, run a task, and poll until it reaches RUNNING.
  name: Amazon Fargate Provision and Run a Task
  slug: amazon-fargate-provision-and-run-task-workflow
- description: Register a new task definition revision, update a service to it, and poll until the deployment is steady.
  name: Amazon Fargate Roll Out a Service Update
  slug: amazon-fargate-rolling-update-service-workflow
- description: Run a one-off Fargate task and poll DescribeTasks until it reaches STOPPED.
  name: Amazon Fargate Run a Batch Task to Completion
  slug: amazon-fargate-run-batch-task-to-completion-workflow
- description: Find the latest active revision of a task definition family, describe it, and run a task from it.
  name: Amazon Fargate Run the Latest Task Definition
  slug: amazon-fargate-run-latest-task-definition-workflow
- description: Find a running task in a cluster, stop it, and poll DescribeTasks until it is STOPPED.
  name: Amazon Fargate Stop a Task and Confirm
  slug: amazon-fargate-stop-task-and-confirm-workflow
- description: Scale a service to zero, wait for it to drain, then delete it.
  name: Amazon Fargate Tear Down a Service
  slug: amazon-fargate-teardown-service-workflow
artifact_total: 115
collections:
- collection_type: postman
  name: Amazon Fargate API
  slug: postman-amazon-fargate
- collection_type: open
  name: Amazon Fargate Account Settings API
  slug: open-amazon-fargate-account-settings-api
- collection_type: open
  name: Amazon Fargate Account Settings Clusters API
  slug: open-amazon-fargate-clusters-api
- collection_type: open
  name: Amazon Fargate Account Settings Services API
  slug: open-amazon-fargate-services-api
- collection_type: open
  name: Amazon Fargate Account Settings Tagging API
  slug: open-amazon-fargate-tagging-api
- collection_type: open
  name: Amazon Fargate Account Settings Task Definitions API
  slug: open-amazon-fargate-task-definitions-api
- collection_type: open
  name: Amazon Fargate Account Settings Tasks API
  slug: open-amazon-fargate-tasks-api
- collection_type: open
  name: Amazon Fargate API
  slug: open-amazon-fargate
common:
- group: design
  href: https://artifacts.apis.io/amazon-fargate/rules/amazon-fargate-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-fargate-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-fargate/rules/amazon-fargate-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-fargate-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-fargate/rules/amazon-fargate-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-fargate-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-fargate/vocabulary/amazon-fargate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-fargate-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-fargate/data-model/amazon-fargate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-fargate-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-fargate/cli/amazon-fargate-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-fargate-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-fargate/errors/amazon-fargate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-fargate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-fargate/conformance/amazon-fargate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-fargate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-fargate/llms/amazon-fargate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-fargate-llms.txt
- group: build
  href: https://artifacts.apis.io/amazon-fargate/mcp/amazon-fargate-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-fargate-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-fargate/mcp/amazon-fargate-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-fargate-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-fargate/well-known/amazon-fargate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-fargate-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-fargate/well-known/amazon-fargate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-fargate-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-fargate/hosts/amazon-fargate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-fargate-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-fargate/vendors/amazon-fargate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-fargate-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-fargate/packages/amazon-fargate-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-fargate-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-fargate/packages/amazon-fargate-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-fargate-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://aws.amazon.com/trust-center/?nc2=h_dsc_aa_trc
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
- group: commercial
  href: https://artifacts.apis.io/amazon-fargate/plans/amazon-fargate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-fargate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-fargate/rate-limits/amazon-fargate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-fargate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-fargate/finops/amazon-fargate-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-fargate-finops.yml
- group: agent
  href: https://artifacts.apis.io/amazon-fargate/agentic-access/amazon-fargate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-fargate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-fargate/security/amazon-fargate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-fargate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-fargate/security/amazon-fargate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-fargate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-fargate/authentication/amazon-fargate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-fargate-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-fargate/overview
- group: design
  href: https://artifacts.apis.io/amazon-fargate/arazzo/amazon-fargate-cluster-inventory-audit-workflow.yml
  title: Amazon Fargate Cluster Inventory Audit
  type: Arazzo
  url: arazzo/amazon-fargate-cluster-inventory-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fargate/arazzo/amazon-fargate-decommission-cluster-workflow.yml
  title: Amazon Fargate Decommission a Cluster
  type: Arazzo
  url: arazzo/amazon-fargate-decommission-cluster-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fargate/arazzo/amazon-fargate-deploy-service-workflow.yml
  title: Amazon Fargate Deploy a Service
  type: Arazzo
  url: arazzo/amazon-fargate-deploy-service-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fargate/arazzo/amazon-fargate-provision-and-run-task-workflow.yml
  title: Amazon Fargate Provision and Run a Task
  type: Arazzo
  url: arazzo/amazon-fargate-provision-and-run-task-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fargate/arazzo/amazon-fargate-rolling-update-service-workflow.yml
  title: Amazon Fargate Roll Out a Service Update
  type: Arazzo
  url: arazzo/amazon-fargate-rolling-update-service-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fargate/arazzo/amazon-fargate-run-batch-task-to-completion-workflow.yml
  title: Amazon Fargate Run a Batch Task to Completion
  type: Arazzo
  url: arazzo/amazon-fargate-run-batch-task-to-completion-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fargate/arazzo/amazon-fargate-run-latest-task-definition-workflow.yml
  title: Amazon Fargate Run the Latest Task Definition
  type: Arazzo
  url: arazzo/amazon-fargate-run-latest-task-definition-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fargate/arazzo/amazon-fargate-stop-task-and-confirm-workflow.yml
  title: Amazon Fargate Stop a Task and Confirm
  type: Arazzo
  url: arazzo/amazon-fargate-stop-task-and-confirm-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fargate/arazzo/amazon-fargate-teardown-service-workflow.yml
  title: Amazon Fargate Tear Down a Service
  type: Arazzo
  url: arazzo/amazon-fargate-teardown-service-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://console.aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/fargate/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/AmazonECS/latest/userguide/what-is-fargate.html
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
  url: https://aws.amazon.com/blogs/containers/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/ecs
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aws.amazon.com/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/aws-fargate
- group: design
  href: https://artifacts.apis.io/amazon-fargate/rules/amazon-fargate-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-fargate-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-fargate/vocabulary/amazon-fargate-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-fargate-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-fargate/json-ld/amazon-fargate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-fargate-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-fargate/terms/amazon-fargate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-fargate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-fargate/privacy/amazon-fargate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-fargate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-fargate/eligibility/amazon-fargate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-fargate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-fargate/ai-preferences/amazon-fargate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-fargate-ai-preferences.yml
created: '2024-01-15'
description: Amazon Fargate is a serverless compute engine for containers that works with both Amazon ECS and Amazon EKS. Fargate removes the need to provision and manage servers, letting you specify and pay for resources per application, and improves security through application isolation by design.
examples:
- key_count: 3
  name: Amazon Fargate Account Setting Example
  slug: amazon-fargate-account-setting-example
- key_count: 3
  name: Amazon Fargate Aws Vpc Configuration Example
  slug: amazon-fargate-aws-vpc-configuration-example
- key_count: 9
  name: Amazon Fargate Cluster Example
  slug: amazon-fargate-cluster-example
- key_count: 2
  name: Amazon Fargate Cluster Setting Example
  slug: amazon-fargate-cluster-setting-example
- key_count: 8
  name: Amazon Fargate Container Definition Example
  slug: amazon-fargate-container-definition-example
- key_count: 12
  name: Amazon Fargate Example
  slug: amazon-fargate-example
- key_count: 3
  name: Amazon Fargate Failure Example
  slug: amazon-fargate-failure-example
- key_count: 2
  name: Amazon Fargate Key Value Pair Example
  slug: amazon-fargate-key-value-pair-example
- key_count: 4
  name: Amazon Fargate Load Balancer Example
  slug: amazon-fargate-load-balancer-example
- key_count: 2
  name: Amazon Fargate Log Configuration Example
  slug: amazon-fargate-log-configuration-example
- key_count: 1
  name: Amazon Fargate Network Configuration Example
  slug: amazon-fargate-network-configuration-example
- key_count: 3
  name: Amazon Fargate Port Mapping Example
  slug: amazon-fargate-port-mapping-example
- key_count: 13
  name: Amazon Fargate Service Example
  slug: amazon-fargate-service-example
- key_count: 2
  name: Amazon Fargate Tag Example
  slug: amazon-fargate-tag-example
- key_count: 11
  name: Amazon Fargate Task Definition Example
  slug: amazon-fargate-task-definition-example
- key_count: 14
  name: Amazon Fargate Task Example
  slug: amazon-fargate-task-example
features:
- description: Run containers without provisioning or managing servers. Fargate handles capacity, OS updates, and scaling automatically.
  name: Serverless Compute
- description: Works seamlessly with both Amazon ECS task definitions and Amazon EKS pods.
  name: ECS and EKS Integration
- description: Each task runs in its own dedicated single-tenant compute environment for improved security.
  name: Workload Isolation
- description: Tasks receive ENIs with full VPC networking support including security groups and VPC Flow Logs.
  name: VPC Networking
- description: Supports Application Auto Scaling with target tracking, step scaling, and scheduled scaling.
  name: Auto Scaling
- description: Integration with Amazon EFS for stateful workloads requiring persistent storage.
  name: Persistent Storage
- description: HIPAA, PCI, FedRAMP, and GovCloud (US) region support for regulated workloads.
  name: Compliance Support
- description: Built-in Container Insights for metrics, logs, and observability.
  name: CloudWatch Integration
- description: Run workloads on AWS Graviton processors for improved price-performance.
  name: ARM64/Graviton Support
- description: Run fault-tolerant workloads on Fargate Spot for significant cost savings.
  name: Spot Instances
finops:
- has_sources: true
  method: derived
  name: Amazon Fargate Finops
  primary_unit: gb-second
  service_category: ''
  slug: amazon-fargate-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Primary orchestration engine for running Fargate tasks and services.
  name: Amazon ECS
- description: Run Kubernetes pods serverlessly using Fargate profiles.
  name: Amazon EKS
- description: Fine-grained task-level IAM roles for container security and least privilege.
  name: AWS IAM
- description: Container Insights, metrics, logs, and alarms for Fargate workloads.
  name: Amazon CloudWatch
- description: Automatically scale Fargate services based on CloudWatch metrics.
  name: AWS Application Auto Scaling
- description: Persistent shared file storage for stateful Fargate workloads.
  name: Amazon EFS
- description: Run high-scale batch workloads using Fargate compute environments.
  name: AWS Batch
- description: Route HTTP/HTTPS traffic to Fargate services using ALB target groups.
  name: Application Load Balancer
- description: Inject secrets and configuration into Fargate task containers securely.
  name: AWS Secrets Manager
- description: Store and deploy container images from Amazon Elastic Container Registry.
  name: Amazon ECR
json_schemas:
- name: AccountSetting
  property_count: 3
  slug: amazon-fargate-account-setting
- name: AwsVpcConfiguration
  property_count: 3
  slug: amazon-fargate-aws-vpc-configuration
- name: Cluster
  property_count: 9
  slug: amazon-fargate-cluster
- name: ClusterSetting
  property_count: 2
  slug: amazon-fargate-cluster-setting
- name: ContainerDefinition
  property_count: 8
  slug: amazon-fargate-container-definition
- name: Failure
  property_count: 3
  slug: amazon-fargate-failure
- name: KeyValuePair
  property_count: 2
  slug: amazon-fargate-key-value-pair
- name: ListAccountSettingsRequest
  property_count: 6
  slug: amazon-fargate-list-account-settings-request
- name: ListAccountSettingsResponse
  property_count: 2
  slug: amazon-fargate-list-account-settings-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-fargate-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-fargate-list-tags-for-resource-response
- name: LoadBalancer
  property_count: 4
  slug: amazon-fargate-load-balancer
- name: LogConfiguration
  property_count: 2
  slug: amazon-fargate-log-configuration
- name: NetworkConfiguration
  property_count: 1
  slug: amazon-fargate-network-configuration
- name: PortMapping
  property_count: 3
  slug: amazon-fargate-port-mapping
- name: PutAccountSettingRequest
  property_count: 3
  slug: amazon-fargate-put-account-setting-request
- name: PutAccountSettingResponse
  property_count: 1
  slug: amazon-fargate-put-account-setting-response
- name: Service
  property_count: 13
  slug: amazon-fargate-service
- name: TagResourceRequest
  property_count: 2
  slug: amazon-fargate-tag-resource-request
- name: Tag
  property_count: 2
  slug: amazon-fargate-tag
- name: TaskDefinition
  property_count: 11
  slug: amazon-fargate-task-definition
- name: Task
  property_count: 14
  slug: amazon-fargate-task
json_structures:
- name: Amazon Fargate Account Setting Structure
  property_count: 3
  slug: amazon-fargate-account-setting-structure
- name: Amazon Fargate Aws Vpc Configuration Structure
  property_count: 3
  slug: amazon-fargate-aws-vpc-configuration-structure
- name: Amazon Fargate Cluster Setting Structure
  property_count: 2
  slug: amazon-fargate-cluster-setting-structure
- name: Amazon Fargate Cluster Structure
  property_count: 9
  slug: amazon-fargate-cluster-structure
- name: Amazon Fargate Container Definition Structure
  property_count: 8
  slug: amazon-fargate-container-definition-structure
- name: Amazon Fargate Failure Structure
  property_count: 3
  slug: amazon-fargate-failure-structure
- name: Amazon Fargate Key Value Pair Structure
  property_count: 2
  slug: amazon-fargate-key-value-pair-structure
- name: Amazon Fargate Load Balancer Structure
  property_count: 4
  slug: amazon-fargate-load-balancer-structure
- name: Amazon Fargate Log Configuration Structure
  property_count: 2
  slug: amazon-fargate-log-configuration-structure
- name: Amazon Fargate Network Configuration Structure
  property_count: 1
  slug: amazon-fargate-network-configuration-structure
- name: Amazon Fargate Port Mapping Structure
  property_count: 3
  slug: amazon-fargate-port-mapping-structure
- name: Amazon Fargate Service Structure
  property_count: 13
  slug: amazon-fargate-service-structure
- name: Amazon Fargate Structure
  property_count: 12
  slug: amazon-fargate-structure
- name: Amazon Fargate Tag Structure
  property_count: 2
  slug: amazon-fargate-tag-structure
- name: Amazon Fargate Task Definition Structure
  property_count: 11
  slug: amazon-fargate-task-definition-structure
- name: Amazon Fargate Task Structure
  property_count: 14
  slug: amazon-fargate-task-structure
jsonld:
- class_count: 18
  name: Amazon Fargate Context
  property_count: 61
  slug: amazon-fargate-context
layout: provider
mcp_servers:
- description: Remote MCP server at ecs-mcp.{region}.api.aws; 7 tools listed.
  name: Amazon ECS MCP Server
  slug: amazon-ecs-mcp-server
modified: '2026-11-11'
name: Amazon Fargate
nav: Providers
network: true
overview: 'Amazon Fargate is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Account Settings API, Clusters API, Services API, and 3 more. Tagged areas include Amazon Web Services, Compute, Containers, ECS, and EKS.


  The Amazon Fargate catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Fargate''s developer surface includes CLI, signup flow, getting-started guide, authentication, developer portal, documentation, support, and 53 more developer resources.'
plans:
- name: Amazon Fargate Plans Pricing
  plan_count: 5
  slug: amazon-fargate-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 40
  name: Amazon Fargate Rate Limits
  slug: amazon-fargate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Fargate — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-fargate-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon Fargate API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: amazon-fargate-rules
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Amazon Fargate API Rules
  rule_count: 33
  severity_counts:
    error: 10
    hint: 0
    info: 5
    warn: 18
  slug: amazon-fargate-spectral-rules
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.61
  coverage:
    artifact_dirs: 41
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 36.1
    developer_ergonomics: 80.2
    discoverability: 85.0
    operational_transparency: 57.1
  previous_composite: 64.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: first-party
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
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-fargate/amazon-fargate-2026-06-20T171646.png
security:
- kind: authentication
  name: Amazon Fargate Authentication
  slug: amazon-fargate-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Fargate Domain Security
  slug: amazon-fargate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Fargate Vulnerability Disclosure
  slug: amazon-fargate-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: amazon-fargate
tags:
- Amazon Web Services
- Compute
- Containers
- ECS
- EKS
- Microservices
- Serverless
use_cases:
- description: Deploy microservices-based web applications and REST APIs without infrastructure management.
  name: Web Applications and APIs
- description: Run parallel data processing jobs and ETL workloads using AWS Batch with Fargate.
  name: Batch Data Processing
- description: Lift-and-shift containerized workloads to serverless infrastructure for reduced operational burden.
  name: Application Modernization
- description: Run training, inference, and data preparation containers in flexible serverless environments.
  name: AI/ML Workloads
- description: Execute build, test, and deployment pipelines as ephemeral Fargate tasks.
  name: CI/CD Pipelines
- description: Run time-based container workloads using Amazon EventBridge and Fargate tasks.
  name: Scheduled Jobs
website: https://aws.amazon.com/fargate/
---
