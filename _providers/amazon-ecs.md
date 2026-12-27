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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 2
  name: Amazon ECS Agentic Access
  operation_count: 88
  slug: amazon-ecs-agentic-access
  summary_line: 88 operations · 70 acting · 2 human-in-the-loop
api_count: 18
apis:
- description: Amazon ECS Service Connect provides management of service-to-service communication as Amazon ECS configuration, building both service discovery and a service mesh for connecting services within and ac
  name: Amazon ECS Service Connect API
  slug: amazon-ecs-service-connect-api
- description: Amazon ECS Anywhere extends Amazon ECS to support registering external instances such as on-premises servers or virtual machines to your Amazon ECS cluster, allowing you to run and manage containerize
  name: Amazon ECS Anywhere API
  slug: amazon-ecs-anywhere-api
- description: AWS Copilot is an open source command line interface that simplifies building, releasing, and operating production-ready containerized applications on Amazon ECS and AWS Fargate, providing common clou
  name: AWS Copilot CLI
  slug: aws-copilot-cli
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: Operations for managing capacity providers
  name: Amazon ECS Capacity Providers API
  phrasing_intents:
  - id: DescribeCapacityProviders
    intent: Describe capacity providers
    question: What capacity providers are set up in my cluster?
  - id: CreateCapacityProvider
    intent: Create a capacity provider
    question: How do I add a capacity provider to a cluster?
  - id: UpdateCapacityProvider
    intent: Update a capacity provider
    question: How do I change the settings of an existing capacity provider?
  - id: DeleteCapacityProvider
    intent: Delete a capacity provider
    question: How do I remove a capacity provider from a cluster?
  phrasing_ops: 4
  slug: amazon-ecs-capacity-providers-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: Operations for managing ECS clusters
  name: Amazon ECS Clusters API
  phrasing_intents:
  - id: CreateCluster
    intent: Create an ECS cluster
    question: How do I create a new ECS cluster with a custom name?
  - id: DescribeClusters
    intent: Describe one or more ECS clusters
    question: What are the settings of my ECS clusters?
  - id: ListClusters
    intent: List my ECS clusters
    question: Which ECS clusters exist in my account?
  - id: UpdateCluster
    intent: Update an ECS cluster's settings
    question: How do I change the settings of an existing cluster?
  - id: DeleteCluster
    intent: Delete an ECS cluster
    question: How do I delete an ECS cluster?
  - id: ListTagsForResource
    intent: List tags on an ECS resource
    question: What tags are attached to my ECS cluster?
  - id: TagResource
    intent: Tag an ECS resource
    question: How do I tag an ECS cluster or service?
  - id: UntagResource
    intent: Remove tags from an ECS resource
    question: How do I remove a tag from an ECS cluster?
  phrasing_ops: 8
  slug: amazon-ecs-clusters-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: Operations for managing container instances
  name: Amazon ECS Container Instances API
  phrasing_intents:
  - id: DeregisterContainerInstance
    intent: Deregister a container instance from a cluster
    question: How do I remove a container instance from an ECS cluster so it can no longer run tasks?
  - id: ListContainerInstances
    intent: List container instances in a cluster
    question: Which container instances are registered in my ECS cluster?
  - id: DescribeContainerInstances
    intent: Describe container instances
    question: What metadata is available for specific container instances?
  - id: RegisterContainerInstance
    intent: Register an EC2 instance as a container instance
    question: How does an EC2 instance register itself as an ECS container instance?
  phrasing_ops: 4
  slug: amazon-ecs-container-instances-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: Operations for managing ECS task definitions
  name: Amazon ECS Task Definitions API
  phrasing_intents:
  - id: DeregisterTaskDefinition
    intent: Deregister a task definition revision
    question: How do I retire an old task definition revision so it can no longer be used?
  - id: DescribeTaskDefinition
    intent: Describe a task definition
    question: What container definitions and CPU and memory does a given task definition use?
  - id: DeleteTaskDefinitions
    intent: Delete several task definition revisions
    question: Can I delete multiple task definition revisions in one call?
  - id: ListTaskDefinitions
    intent: List task definitions
    question: Which task definition families exist in my account?
  - id: RegisterTaskDefinition
    intent: Register a new task definition
    question: How do I register a new task definition with container definitions?
  - id: ListTagsForResource
    intent: List tags on an ECS resource
    question: What tags are attached to a task definition?
  - id: ListTaskDefinitionFamilies
    intent: List task definition families
    question: Which task definition families have I registered?
  - id: TagResource
    intent: Tag an ECS resource
    question: How do I tag a task definition with a key and value?
  phrasing_ops: 9
  slug: amazon-ecs-task-definitions-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: Operations for running and managing ECS tasks
  name: Amazon ECS Tasks API
  phrasing_intents:
  - id: ListTasks
    intent: List tasks in a cluster
    question: Which tasks are running in my ECS cluster?
  - id: DescribeTasks
    intent: Describe tasks
    question: What state are my tasks in?
  - id: RunTask
    intent: Run a task on a cluster
    question: How do I start a new task on my cluster?
  - id: StartTask
    intent: Start a task on container instances
    question: Can I start a task on specific container instances?
  - id: StopTask
    intent: Stop a running task
    question: How do I stop a task that is running?
  - id: ListTagsForResource
    intent: List tags on an ECS resource
    question: What tags are attached to an ECS task or service?
  - id: TagResource
    intent: Tag an ECS resource
    question: How do I tag a task or service?
  - id: UntagResource
    intent: Remove tags from an ECS resource
    question: How do I remove tags from a task?
  phrasing_ops: 9
  slug: amazon-ecs-tasks-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: The Amazon ECS Amazon Elastic Container Service (ECS) API API from Amazon ECS — 5 operation(s) for amazon ecs amazon elastic container service (ecs) api.
  name: Amazon ECS Amazon ECS Amazon Elastic Container Service (ECS) API
  phrasing_intents:
  - id: CreateService
    intent: Run and maintain a replicated service
    question: How do I run a set number of tasks from a task definition in a cluster?
  - id: DeleteService
    intent: Delete a service
    question: How do I delete a service that still has tasks running?
  - id: DescribeServices
    intent: Describe one or more services
    question: What is the desired count and status of my ECS services?
  - id: ListServices
    intent: List services in a cluster
    question: Which services are running on a particular launch type?
  - id: UpdateService
    intent: Update a service's configuration
    question: How do I scale a service up or down without redeploying?
  phrasing_ops: 5
  slug: amazon-ecs-amazon-ecs-amazon-elastic-container-service-ecs-api-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: The Ecs Account Setting API from Amazon ECS — 3 operation(s) for ecs account setting.
  name: Amazon ECS Ecs Account Setting API
  phrasing_intents:
  - id: DeleteAccountSetting
    intent: Disable an account setting for a user or role
    question: How do I turn off a long-ARN account setting for a specific role?
  - id: ListAccountSettings
    intent: List account settings for a principal
    question: Which account settings are enabled for a given user or role?
  - id: PutAccountSetting
    intent: Set an account setting for a user or role
    question: How do I enable long ARN formatting for my ECS services?
  phrasing_ops: 3
  slug: amazon-ecs-account-setting-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: The Ecs Attribute API from Amazon ECS — 3 operation(s) for ecs attribute.
  name: Amazon ECS Ecs Attribute API
  phrasing_intents:
  - id: ListAttributes
    intent: List custom attributes on ECS resources
    question: Which custom attributes are set on my container instances?
  - id: DeleteAttributes
    intent: Delete custom attributes from an ECS resource
    question: How do I remove custom attributes from a task or container?
  - id: PutAttributes
    intent: Create or update custom attributes on an ECS resource
    question: How do I tag a container with a custom attribute?
  phrasing_ops: 3
  slug: amazon-ecs-attribute-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: The Ecs Daemon API from Amazon ECS — 5 operation(s) for ecs daemon.
  name: Amazon ECS Ecs Daemon API
  phrasing_intents:
  - id: CreateDaemon
    intent: Create a daemon task on capacity providers
    question: How do I deploy a security monitoring agent across all my container instances?
  - id: DeleteDaemon
    intent: Delete a daemon
    question: How do I remove a daemon from my cluster?
  - id: DescribeDaemon
    intent: Describe a daemon
    question: What task definition and status does a daemon use?
  - id: ListDaemons
    intent: List daemons
    question: Which daemons are deployed in my cluster?
  - id: UpdateDaemon
    intent: Update a daemon's task definition
    question: How do I roll out a new version of a daemon?
  phrasing_ops: 5
  slug: amazon-ecs-daemon-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: The Ecs Daemon Task Definition API from Amazon ECS — 4 operation(s) for ecs daemon task definition.
  name: Amazon ECS Ecs Daemon Task Definition API
  phrasing_intents:
  - id: DeleteDaemonTaskDefinition
    intent: Delete a daemon task definition
    question: How do I delete a daemon task definition so no new daemons can use it?
  - id: DescribeDaemonTaskDefinition
    intent: Describe a daemon task definition
    question: What containers and settings does a daemon task definition use?
  - id: ListDaemonTaskDefinitions
    intent: List daemon task definitions
    question: Which daemon task definitions are registered to my account?
  - id: RegisterDaemonTaskDefinition
    intent: Register a daemon task definition
    question: How do I register a daemon task definition for cross-cutting agents like telemetry?
  phrasing_ops: 4
  slug: amazon-ecs-daemon-task-definition-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: The Ecs Express Gateway Service API from Amazon ECS — 4 operation(s) for ecs express gateway service.
  name: Amazon ECS Ecs Express Gateway Service API
  phrasing_intents:
  - id: CreateExpressGatewayService
    intent: Create an Express Gateway service
    question: How do I deploy a containerized web app on ECS with an Express Gateway service?
  - id: DeleteExpressGatewayService
    intent: Delete an Express Gateway service
    question: How do I tear down an Express Gateway service and its load balancer?
  - id: DescribeExpressGatewayService
    intent: Describe an Express Gateway service
    question: What is the current status and configuration of my Express Gateway service?
  - id: UpdateExpressGatewayService
    intent: Update an Express Gateway service
    question: Can I change the CPU and memory of an Express Gateway service without recreating it?
  phrasing_ops: 4
  slug: amazon-ecs-express-gateway-service-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: The Ecs Gateway API from Amazon ECS — 7 operation(s) for ecs gateway.
  name: Amazon ECS Ecs Gateway API
  phrasing_intents:
  - id: AssociateGatewayWithCluster
    intent: Associate a gateway with an ECS cluster
    question: How do I let my ECS services route traffic through a gateway?
  - id: CreateGateway
    intent: Create an ingress gateway
    question: How do I create a gateway that routes traffic to my ECS services?
  - id: DeleteGateway
    intent: Delete a gateway
    question: How do I remove a gateway I no longer use?
  - id: DescribeGateway
    intent: Describe a gateway
    question: What configuration and status does a gateway have?
  - id: DisassociateGatewayFromCluster
    intent: Remove a gateway from a cluster
    question: How do I stop a gateway from serving a cluster?
  - id: ListGateways
    intent: List gateways
    question: Which gateways exist in my account?
  - id: UpdateGateway
    intent: Update a gateway's configuration
    question: How do I change a gateway's configuration without interrupting traffic?
  phrasing_ops: 7
  slug: amazon-ecs-gateway-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: The Ecs Operations API from Amazon ECS — 27 operation(s) for ecs operations.
  name: Amazon ECS Ecs Operations API
  phrasing_intents:
  - id: ContinueServiceDeployment
    intent: Continue or roll back a paused service deployment
    question: How do I resume a paused Amazon ECS service deployment?
  - id: DiscoverPollEndpoint
    intent: Find the agent poll endpoint for a container instance
    question: What endpoint does the ECS agent poll for updates on a container instance?
  - id: SubmitAttachmentStateChanges
    intent: Acknowledge an attachment state change
    question: How does the ECS agent report that an attachment changed state?
  - id: SubmitContainerStateChange
    intent: Report a container state change
    question: How does the ECS agent report that a container's status changed?
  - id: SubmitTaskStateChange
    intent: Report a task state change
    question: How does the ECS agent report that a task's status changed?
  - id: ListTagsForResource
    intent: List tags on an ECS resource
    question: What tags are attached to an ECS task or service?
  - id: ListTaskDefinitionFamilies
    intent: List task definition families
    question: Which task definition families exist in my account?
  - id: TagResource
    intent: Tag an ECS resource
    question: How do I tag an ECS task or service?
  phrasing_ops: 27
  slug: amazon-ecs-operations-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: The Ecs Service Deployment API from Amazon ECS — 3 operation(s) for ecs service deployment.
  name: Amazon ECS Ecs Service Deployment API
  phrasing_intents:
  - id: DescribeServiceDeployments
    intent: Get details of service deployments
    question: What happened in a specific service deployment?
  - id: ListServiceDeployments
    intent: List deployments for an ECS service
    question: How do I see the deployment history of an ECS service?
  - id: StopServiceDeployment
    intent: Stop a service deployment
    question: How do I roll back a service deployment that's in progress?
  phrasing_ops: 3
  slug: amazon-ecs-service-deployment-api
- baseURL: https://ecs.amazonaws.com
  baseurl_source: declared
  description: The Ecs Task Set API from Amazon ECS — 4 operation(s) for ecs task set.
  name: Amazon ECS Ecs Task Set API
  phrasing_intents:
  - id: CreateTaskSet
    intent: Create a task set for a service
    question: How do I create a task set for a service that uses the external deployment controller?
  - id: DescribeTaskSets
    intent: Describe a service's task sets
    question: What task sets exist for my service?
  - id: UpdateTaskSet
    intent: Scale a task set
    question: How do I scale up a task set I created for an external deployment?
  - id: DeleteTaskSet
    intent: Delete a task set
    question: How do I delete a task set from a service?
  phrasing_ops: 4
  slug: amazon-ecs-task-set-api
artifact_total: 291
collections:
- collection_type: postman
  name: Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers API
  slug: postman-amazon-ecs-capacity-providers-api
- collection_type: postman
  name: Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers Clusters API
  slug: postman-amazon-ecs-clusters-api
- collection_type: postman
  name: Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers Container Instances API
  slug: postman-amazon-ecs-container-instances-api
- collection_type: postman
  name: Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers Task Definitions API
  slug: postman-amazon-ecs-task-definitions-api
- collection_type: postman
  name: Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers Tasks API
  slug: postman-amazon-ecs-tasks-api
- collection_type: postman
  name: 'Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers #X Amz Target=AmazonEC2ContainerServiceV20141113.CreateService API'
  slug: postman-amazon-ecs-x-amz-target-amazonec2containerservicev20141113-createservice-api
- collection_type: postman
  name: 'Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers #X Amz Target=AmazonEC2ContainerServiceV20141113.DeleteService API'
  slug: postman-amazon-ecs-x-amz-target-amazonec2containerservicev20141113-deleteservice-api
- collection_type: postman
  name: 'Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers #X Amz Target=AmazonEC2ContainerServiceV20141113.DescribeServices API'
  slug: postman-amazon-ecs-x-amz-target-amazonec2containerservicev20141113-describeservices-api
- collection_type: postman
  name: 'Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers #X Amz Target=AmazonEC2ContainerServiceV20141113.ListServices API'
  slug: postman-amazon-ecs-x-amz-target-amazonec2containerservicev20141113-listservices-api
- collection_type: postman
  name: 'Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers #X Amz Target=AmazonEC2ContainerServiceV20141113.UpdateService API'
  slug: postman-amazon-ecs-x-amz-target-amazonec2containerservicev20141113-updateservice-api
- collection_type: open
  name: Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers API
  slug: open-amazon-ecs-capacity-providers-api
- collection_type: open
  name: Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers Clusters API
  slug: open-amazon-ecs-clusters-api
- collection_type: open
  name: Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers Container Instances API
  slug: open-amazon-ecs-container-instances-api
- collection_type: open
  name: Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers Task Definitions API
  slug: open-amazon-ecs-task-definitions-api
- collection_type: open
  name: Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers Tasks API
  slug: open-amazon-ecs-tasks-api
- collection_type: open
  name: 'Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers #X Amz Target=AmazonEC2ContainerServiceV20141113.CreateService API'
  slug: open-amazon-ecs-x-amz-target-amazonec2containerservicev20141113-createservice-api
- collection_type: open
  name: 'Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers #X Amz Target=AmazonEC2ContainerServiceV20141113.DeleteService API'
  slug: open-amazon-ecs-x-amz-target-amazonec2containerservicev20141113-deleteservice-api
- collection_type: open
  name: 'Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers #X Amz Target=AmazonEC2ContainerServiceV20141113.DescribeServices API'
  slug: open-amazon-ecs-x-amz-target-amazonec2containerservicev20141113-describeservices-api
- collection_type: open
  name: 'Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers #X Amz Target=AmazonEC2ContainerServiceV20141113.ListServices API'
  slug: open-amazon-ecs-x-amz-target-amazonec2containerservicev20141113-listservices-api
- collection_type: open
  name: 'Amazon ECS Amazon Elastic Container Service (ECS) Capacity Providers #X Amz Target=AmazonEC2ContainerServiceV20141113.UpdateService API'
  slug: open-amazon-ecs-x-amz-target-amazonec2containerservicev20141113-updateservice-api
- collection_type: open
  name: Amazon ECS Amazon Elastic Container Service (ECS) API
  slug: open-amazon-ecs
common:
- group: design
  href: https://artifacts.apis.io/amazon-ecs/rules/amazon-ecs-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ecs-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecs/rules/amazon-ecs-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ecs-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecs/rules/amazon-ecs-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ecs-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecs/vocabulary/amazon-ecs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-ecs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-ecs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecs/data-model/amazon-ecs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-ecs-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-ecs/cli/amazon-ecs-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-ecs-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecs/conventions/amazon-ecs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-ecs-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecs/conventions/amazon-ecs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-ecs-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecs/lifecycle/amazon-ecs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-ecs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecs/errors/amazon-ecs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-ecs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecs/conformance/amazon-ecs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-ecs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-ecs/llms/amazon-ecs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-ecs-llms.txt
- group: build
  href: https://artifacts.apis.io/amazon-ecs/mcp/amazon-ecs-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-ecs-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-ecs/mcp/amazon-ecs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-ecs-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ecs/well-known/amazon-ecs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-ecs-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-ecs/well-known/amazon-ecs-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-ecs-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-ecs/well-known/amazon-ecs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-ecs-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-ecs/hosts/amazon-ecs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-ecs-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-ecs/integrations/amazon-ecs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-ecs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-ecs/vendors/amazon-ecs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-ecs-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-ecs/packages/amazon-ecs-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-ecs-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.amazon.com/terms-and-agreements
- group: operate
  title: ''
  type: Support
  url: https://console.aws.amazon.com/support/home/?nc1=f_dr
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.amazon.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/cli/latest/reference/ecs/index.html
- group: operate
  href: https://artifacts.apis.io/amazon-ecs/rate-limits/amazon-ecs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-ecs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-ecs/finops/amazon-ecs-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-ecs-finops.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-ecs/plans/amazon-ecs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-ecs-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/ecs/
- group: other
  href: https://artifacts.apis.io/amazon-ecs/capabilities/amazon-ecs-capability-edges.yml
  title: Amazon ECS Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-ecs-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/aws/amazon-ecs-service-connect-agent/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/aws/amazon-ecs-service-connect-agent/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/aws/amazon-ecs-service-connect-agent/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/aws/amazon-ecs-service-connect-agent/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/aws/amazon-ecs-service-connect-agent/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-ecs/overview
- group: agent
  href: https://artifacts.apis.io/amazon-ecs/agentic-access/amazon-ecs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-ecs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ecs/security/amazon-ecs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-ecs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ecs/security/amazon-ecs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-ecs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ecs/security/amazon-ecs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-ecs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ecs/authentication/amazon-ecs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-ecs-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/ecs/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/ecs/pricing/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/ecs/faqs/
- group: other
  title: ''
  type: Features
  url: https://aws.amazon.com/ecs/features/
- group: start
  title: ''
  type: GettingStarted
  url: https://aws.amazon.com/ecs/getting-started/
- group: other
  title: ''
  type: Resources
  url: https://aws.amazon.com/ecs/resources/
- group: company
  title: ''
  type: Partners
  url: https://aws.amazon.com/ecs/partners/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/aws/category/compute/amazon-elastic-container-service/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aws.amazon.com/
- group: build
  title: ''
  type: SDKs
  url: https://aws.amazon.com/tools/
- group: build
  title: ''
  type: CLI
  url: https://docs.aws.amazon.com/cli/latest/reference/ecs/
- group: auth
  title: ''
  type: Security
  url: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security.html
- group: auth
  title: ''
  type: Compliance
  url: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-compliance.html
- group: other
  title: ''
  type: BestPractices
  url: https://docs.aws.amazon.com/AmazonECS/latest/bestpracticesguide/intro.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-quotas.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-logging-monitoring.html
- group: other
  title: ''
  type: Troubleshooting
  url: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/troubleshooting.html
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/ecs/home
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/document_history.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS_Fargate.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/platform-versions-changelog.html
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/aws/amazon-ecs-agent/releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-ecs/terms/amazon-ecs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-ecs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-ecs/compliance/amazon-ecs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-ecs-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-ecs/data-license/amazon-ecs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-ecs-data-license.yml
created: '2024'
description: Amazon Elastic Container Service (ECS) is a fully managed container orchestration service that makes it easy to deploy, manage, and scale containerized applications.
examples:
- key_count: 4
  name: Amazon ECS Attachment Example
  slug: amazon-ecs-attachment-example
- key_count: 4
  name: Amazon ECS Auto Scaling Group Provider Example
  slug: amazon-ecs-auto-scaling-group-provider-example
- key_count: 6
  name: Amazon ECS Capacity Provider Example
  slug: amazon-ecs-capacity-provider-example
- key_count: 3
  name: Amazon ECS Capacity Provider Strategy Item Example
  slug: amazon-ecs-capacity-provider-strategy-item-example
- key_count: 2
  name: Amazon ECS Cluster Configuration Example
  slug: amazon-ecs-cluster-configuration-example
- key_count: 14
  name: Amazon ECS Cluster Example
  slug: amazon-ecs-cluster-example
- key_count: 1
  name: Amazon ECS Cluster Service Connect Defaults Example
  slug: amazon-ecs-cluster-service-connect-defaults-example
- key_count: 2
  name: Amazon ECS Cluster Setting Example
  slug: amazon-ecs-cluster-setting-example
- key_count: 38
  name: Amazon ECS Container Definition Example
  slug: amazon-ecs-container-definition-example
- key_count: 17
  name: Amazon ECS Container Example
  slug: amazon-ecs-container-example
- key_count: 18
  name: Amazon ECS Container Instance Example
  slug: amazon-ecs-container-instance-example
- key_count: 5
  name: Amazon ECS Create Cluster Request Example
  slug: amazon-ecs-create-cluster-request-example
- key_count: 0
  name: Amazon ECS Create Cluster Response Example
  slug: amazon-ecs-create-cluster-response-example
- key_count: 19
  name: Amazon ECS Create Service Request Example
  slug: amazon-ecs-create-service-request-example
- key_count: 4
  name: Amazon ECS Deployment Configuration Example
  slug: amazon-ecs-deployment-configuration-example
- key_count: 1
  name: Amazon ECS Deployment Controller Example
  slug: amazon-ecs-deployment-controller-example
- key_count: 15
  name: Amazon ECS Deployment Example
  slug: amazon-ecs-deployment-example
- key_count: 1
  name: Amazon ECS Ephemeral Storage Example
  slug: amazon-ecs-ephemeral-storage-example
- key_count: 2
  name: Amazon ECS Error Example
  slug: amazon-ecs-error-example
- key_count: 3
  name: Amazon ECS Failure Example
  slug: amazon-ecs-failure-example
- key_count: 5
  name: Amazon ECS Health Check Example
  slug: amazon-ecs-health-check-example
- key_count: 2
  name: Amazon ECS Inference Accelerator Example
  slug: amazon-ecs-inference-accelerator-example
- key_count: 2
  name: Amazon ECS Key Value Pair Example
  slug: amazon-ecs-key-value-pair-example
- key_count: 7
  name: Amazon ECS Linux Parameters Example
  slug: amazon-ecs-linux-parameters-example
- key_count: 4
  name: Amazon ECS Load Balancer Example
  slug: amazon-ecs-load-balancer-example
- key_count: 3
  name: Amazon ECS Log Configuration Example
  slug: amazon-ecs-log-configuration-example
- key_count: 3
  name: Amazon ECS Mount Point Example
  slug: amazon-ecs-mount-point-example
- key_count: 1
  name: Amazon ECS Network Configuration Example
  slug: amazon-ecs-network-configuration-example
- key_count: 2
  name: Amazon ECS Placement Constraint Example
  slug: amazon-ecs-placement-constraint-example
- key_count: 2
  name: Amazon ECS Placement Strategy Example
  slug: amazon-ecs-placement-strategy-example
- key_count: 6
  name: Amazon ECS Port Mapping Example
  slug: amazon-ecs-port-mapping-example
- key_count: 3
  name: Amazon ECS Proxy Configuration Example
  slug: amazon-ecs-proxy-configuration-example
- key_count: 15
  name: Amazon ECS Register Task Definition Request Example
  slug: amazon-ecs-register-task-definition-request-example
- key_count: 6
  name: Amazon ECS Resource Example
  slug: amazon-ecs-resource-example
- key_count: 15
  name: Amazon ECS Run Task Request Example
  slug: amazon-ecs-run-task-request-example
- key_count: 2
  name: Amazon ECS Run Task Response Example
  slug: amazon-ecs-run-task-response-example
- key_count: 2
  name: Amazon ECS Runtime Platform Example
  slug: amazon-ecs-runtime-platform-example
- key_count: 4
  name: Amazon ECS Service Connect Configuration Example
  slug: amazon-ecs-service-connect-configuration-example
- key_count: 27
  name: Amazon ECS Service Example
  slug: amazon-ecs-service-example
- key_count: 4
  name: Amazon ECS Service Registry Example
  slug: amazon-ecs-service-registry-example
- key_count: 2
  name: Amazon ECS Tag Example
  slug: amazon-ecs-tag-example
- key_count: 23
  name: Amazon ECS Task Definition Example
  slug: amazon-ecs-task-definition-example
- key_count: 2
  name: Amazon ECS Task Definition Placement Constraint Example
  slug: amazon-ecs-task-definition-placement-constraint-example
- key_count: 34
  name: Amazon ECS Task Example
  slug: amazon-ecs-task-example
- key_count: 6
  name: Amazon ECS Task Override Example
  slug: amazon-ecs-task-override-example
- key_count: 5
  name: Amazon ECS Volume Example
  slug: amazon-ecs-volume-example
features:
- description: Run and manage Docker containers at scale without managing the underlying infrastructure or control plane.
  name: Fully Managed Container Orchestration
- description: Run containers serverlessly without provisioning or managing EC2 instances using AWS Fargate launch type.
  name: AWS Fargate Integration
- description: Automatically scale container workloads based on CloudWatch metrics, target tracking, or step scaling policies.
  name: Service Auto Scaling
- description: Built-in service discovery and service mesh for connecting containerized services within and across clusters.
  name: Service Connect
- description: Extend ECS to on-premises and edge infrastructure to run containers on your own servers and virtual machines.
  name: ECS Anywhere
- description: Manage compute capacity with capacity provider strategies for optimal resource allocation across EC2 and Fargate.
  name: Capacity Providers
- description: Define containerized applications as task definitions with CPU, memory, networking, and IAM role configurations.
  name: Task Definitions
- description: Monitor container performance metrics and logs with CloudWatch Container Insights for operational visibility.
  name: Container Insights
finops:
- has_sources: true
  method: derived
  name: Amazon ECS Finops
  primary_unit: registered on-premises instance/hour
  service_category: ''
  slug: amazon-ecs-finops
  template: false
image: /assets/icons/amazon-ecs.png
integrations:
- description: Serverless compute engine for running containers without managing underlying EC2 instances.
  name: AWS Fargate
- description: Private container registry for storing, managing, and deploying Docker container images.
  name: Amazon ECR
- description: Infrastructure as code for provisioning and managing ECS clusters, services, and task definitions.
  name: AWS CloudFormation
- description: Distribute traffic across containers with Application Load Balancer and Network Load Balancer integration.
  name: Elastic Load Balancing
- description: Monitor container metrics, logs, and alarms with CloudWatch and Container Insights.
  name: Amazon CloudWatch
- description: Fine-grained access control for ECS tasks and services using IAM roles and policies.
  name: AWS IAM
json_schemas:
- name: Attachment
  property_count: 4
  slug: amazon-ecs-attachment
- name: AutoScalingGroupProvider
  property_count: 4
  slug: amazon-ecs-auto-scaling-group-provider
- name: CapacityProvider
  property_count: 6
  slug: amazon-ecs-capacity-provider
- name: CapacityProviderStrategyItem
  property_count: 3
  slug: amazon-ecs-capacity-provider-strategy-item
- name: ClusterConfiguration
  property_count: 2
  slug: amazon-ecs-cluster-configuration
- name: Cluster
  property_count: 14
  slug: amazon-ecs-cluster
- name: ClusterServiceConnectDefaults
  property_count: 1
  slug: amazon-ecs-cluster-service-connect-defaults
- name: ClusterSetting
  property_count: 2
  slug: amazon-ecs-cluster-setting
- name: ContainerDefinition
  property_count: 38
  slug: amazon-ecs-container-definition
- name: ContainerInstance
  property_count: 18
  slug: amazon-ecs-container-instance
- name: Container
  property_count: 17
  slug: amazon-ecs-container
- name: CreateCapacityProviderRequest
  property_count: 5
  slug: amazon-ecs-create-capacity-provider-request
- name: CreateCapacityProviderResponse
  property_count: 1
  slug: amazon-ecs-create-capacity-provider-response
- name: CreateClusterRequest
  property_count: 5
  slug: amazon-ecs-create-cluster-request
- name: CreateClusterResponse
  property_count: 0
  slug: amazon-ecs-create-cluster-response
- name: CreateDaemonRequest
  property_count: 11
  slug: amazon-ecs-create-daemon-request
- name: CreateDaemonResponse
  property_count: 4
  slug: amazon-ecs-create-daemon-response
- name: CreateExpressGatewayServiceRequest
  property_count: 14
  slug: amazon-ecs-create-express-gateway-service-request
- name: CreateExpressGatewayServiceResponse
  property_count: 1
  slug: amazon-ecs-create-express-gateway-service-response
- name: CreateGatewayRequest
  property_count: 7
  slug: amazon-ecs-create-gateway-request
- name: CreateServiceRequest
  property_count: 19
  slug: amazon-ecs-create-service-request
- name: CreateTaskSetRequest
  property_count: 13
  slug: amazon-ecs-create-task-set-request
- name: CreateTaskSetResponse
  property_count: 1
  slug: amazon-ecs-create-task-set-response
- name: DeleteAccountSettingRequest
  property_count: 2
  slug: amazon-ecs-delete-account-setting-request
- name: DeleteAccountSettingResponse
  property_count: 1
  slug: amazon-ecs-delete-account-setting-response
- name: DeleteAttributesRequest
  property_count: 2
  slug: amazon-ecs-delete-attributes-request
- name: DeleteAttributesResponse
  property_count: 1
  slug: amazon-ecs-delete-attributes-response
- name: DeleteCapacityProviderRequest
  property_count: 2
  slug: amazon-ecs-delete-capacity-provider-request
- name: DeleteDaemonResponse
  property_count: 5
  slug: amazon-ecs-delete-daemon-response
- name: DeleteDaemonTaskDefinitionRequest
  property_count: 1
  slug: amazon-ecs-delete-daemon-task-definition-request
- name: DeleteExpressGatewayServiceRequest
  property_count: 1
  slug: amazon-ecs-delete-express-gateway-service-request
- name: DeleteServiceRequest
  property_count: 3
  slug: amazon-ecs-delete-service-request
- name: DeleteTaskSetRequest
  property_count: 4
  slug: amazon-ecs-delete-task-set-request
- name: DeploymentConfiguration
  property_count: 4
  slug: amazon-ecs-deployment-configuration
- name: DeploymentController
  property_count: 1
  slug: amazon-ecs-deployment-controller
- name: Deployment
  property_count: 15
  slug: amazon-ecs-deployment
- name: DeregisterContainerInstanceRequest
  property_count: 3
  slug: amazon-ecs-deregister-container-instance-request
- name: DescribeCapacityProvidersRequest
  property_count: 5
  slug: amazon-ecs-describe-capacity-providers-request
- name: DescribeCapacityProvidersResponse
  property_count: 3
  slug: amazon-ecs-describe-capacity-providers-response
- name: DescribeClustersRequest
  property_count: 2
  slug: amazon-ecs-describe-clusters-request
- name: DescribeClustersResponse
  property_count: 2
  slug: amazon-ecs-describe-clusters-response
- name: DescribeContainerInstancesRequest
  property_count: 3
  slug: amazon-ecs-describe-container-instances-request
- name: DescribeContainerInstancesResponse
  property_count: 2
  slug: amazon-ecs-describe-container-instances-response
- name: DescribeDaemonTaskDefinitionRequest
  property_count: 1
  slug: amazon-ecs-describe-daemon-task-definition-request
- name: DescribeExpressGatewayServiceRequest
  property_count: 2
  slug: amazon-ecs-describe-express-gateway-service-request
- name: DescribeServiceDeploymentsRequest
  property_count: 1
  slug: amazon-ecs-describe-service-deployments-request
- name: DescribeServiceDeploymentsResponse
  property_count: 2
  slug: amazon-ecs-describe-service-deployments-response
- name: DescribeServicesRequest
  property_count: 3
  slug: amazon-ecs-describe-services-request
- name: DescribeTaskSetsRequest
  property_count: 4
  slug: amazon-ecs-describe-task-sets-request
- name: DescribeTaskSetsResponse
  property_count: 2
  slug: amazon-ecs-describe-task-sets-response
- name: DescribeTasksRequest
  property_count: 3
  slug: amazon-ecs-describe-tasks-request
- name: DisassociateGatewayFromClusterResponse
  property_count: 3
  slug: amazon-ecs-disassociate-gateway-from-cluster-response
- name: EphemeralStorage
  property_count: 1
  slug: amazon-ecs-ephemeral-storage
- name: Error
  property_count: 2
  slug: amazon-ecs-error
- name: Failure
  property_count: 3
  slug: amazon-ecs-failure
- name: HealthCheck
  property_count: 5
  slug: amazon-ecs-health-check
- name: InferenceAccelerator
  property_count: 2
  slug: amazon-ecs-inference-accelerator
- name: KeyValuePair
  property_count: 2
  slug: amazon-ecs-key-value-pair
- name: LinuxParameters
  property_count: 7
  slug: amazon-ecs-linux-parameters
- name: ListAccountSettingsRequest
  property_count: 6
  slug: amazon-ecs-list-account-settings-request
- name: ListAccountSettingsResponse
  property_count: 2
  slug: amazon-ecs-list-account-settings-response
- name: ListAttributesRequest
  property_count: 6
  slug: amazon-ecs-list-attributes-request
- name: ListAttributesResponse
  property_count: 2
  slug: amazon-ecs-list-attributes-response
- name: ListClustersRequest
  property_count: 2
  slug: amazon-ecs-list-clusters-request
- name: ListClustersResponse
  property_count: 2
  slug: amazon-ecs-list-clusters-response
- name: ListContainerInstancesRequest
  property_count: 5
  slug: amazon-ecs-list-container-instances-request
- name: ListContainerInstancesResponse
  property_count: 2
  slug: amazon-ecs-list-container-instances-response
- name: ListDaemonDeploymentsRequest
  property_count: 5
  slug: amazon-ecs-list-daemon-deployments-request
- name: ListDaemonTaskDefinitionsRequest
  property_count: 7
  slug: amazon-ecs-list-daemon-task-definitions-request
- name: ListDaemonTaskDefinitionsResponse
  property_count: 2
  slug: amazon-ecs-list-daemon-task-definitions-response
- name: ListDaemonsRequest
  property_count: 4
  slug: amazon-ecs-list-daemons-request
- name: ListGatewaysRequest
  property_count: 4
  slug: amazon-ecs-list-gateways-request
- name: ListGatewaysResponse
  property_count: 2
  slug: amazon-ecs-list-gateways-response
- name: ListServiceDeploymentsRequest
  property_count: 6
  slug: amazon-ecs-list-service-deployments-request
- name: ListServiceDeploymentsResponse
  property_count: 2
  slug: amazon-ecs-list-service-deployments-response
- name: ListServicesByNamespaceRequest
  property_count: 3
  slug: amazon-ecs-list-services-by-namespace-request
- name: ListServicesRequest
  property_count: 6
  slug: amazon-ecs-list-services-request
- name: ListServicesResponse
  property_count: 2
  slug: amazon-ecs-list-services-response
- name: ListTaskDefinitionFamiliesRequest
  property_count: 4
  slug: amazon-ecs-list-task-definition-families-request
- name: ListTasksRequest
  property_count: 10
  slug: amazon-ecs-list-tasks-request
- name: LoadBalancer
  property_count: 4
  slug: amazon-ecs-load-balancer
- name: LogConfiguration
  property_count: 3
  slug: amazon-ecs-log-configuration
- name: MountPoint
  property_count: 3
  slug: amazon-ecs-mount-point
- name: NetworkConfiguration
  property_count: 1
  slug: amazon-ecs-network-configuration
- name: PlacementConstraint
  property_count: 2
  slug: amazon-ecs-placement-constraint
- name: PlacementStrategy
  property_count: 2
  slug: amazon-ecs-placement-strategy
- name: PortMapping
  property_count: 6
  slug: amazon-ecs-port-mapping
- name: ProxyConfiguration
  property_count: 3
  slug: amazon-ecs-proxy-configuration
- name: PutAccountSettingDefaultRequest
  property_count: 2
  slug: amazon-ecs-put-account-setting-default-request
- name: PutAccountSettingRequest
  property_count: 3
  slug: amazon-ecs-put-account-setting-request
- name: PutAccountSettingResponse
  property_count: 1
  slug: amazon-ecs-put-account-setting-response
- name: PutAttributesRequest
  property_count: 2
  slug: amazon-ecs-put-attributes-request
- name: PutAttributesResponse
  property_count: 1
  slug: amazon-ecs-put-attributes-response
- name: PutClusterCapacityProvidersRequest
  property_count: 3
  slug: amazon-ecs-put-cluster-capacity-providers-request
- name: RegisterContainerInstanceRequest
  property_count: 9
  slug: amazon-ecs-register-container-instance-request
- name: RegisterDaemonTaskDefinitionRequest
  property_count: 10
  slug: amazon-ecs-register-daemon-task-definition-request
- name: RegisterDaemonTaskDefinitionResponse
  property_count: 1
  slug: amazon-ecs-register-daemon-task-definition-response
- name: RegisterTaskDefinitionRequest
  property_count: 15
  slug: amazon-ecs-register-task-definition-request
- name: Resource
  property_count: 6
  slug: amazon-ecs-resource
- name: RunTaskRequest
  property_count: 15
  slug: amazon-ecs-run-task-request
- name: RunTaskResponse
  property_count: 2
  slug: amazon-ecs-run-task-response
- name: RuntimePlatform
  property_count: 2
  slug: amazon-ecs-runtime-platform
- name: ServiceConnectConfiguration
  property_count: 4
  slug: amazon-ecs-service-connect-configuration
- name: ServiceRegistry
  property_count: 4
  slug: amazon-ecs-service-registry
- name: Service
  property_count: 27
  slug: amazon-ecs-service
- name: StartTaskRequest
  property_count: 13
  slug: amazon-ecs-start-task-request
- name: StopServiceDeploymentRequest
  property_count: 2
  slug: amazon-ecs-stop-service-deployment-request
- name: StopServiceDeploymentResponse
  property_count: 1
  slug: amazon-ecs-stop-service-deployment-response
- name: StopTaskRequest
  property_count: 3
  slug: amazon-ecs-stop-task-request
- name: SubmitTaskStateChangeRequest
  property_count: 10
  slug: amazon-ecs-submit-task-state-change-request
- name: Tag
  property_count: 2
  slug: amazon-ecs-tag
- name: TaskDefinitionPlacementConstraint
  property_count: 2
  slug: amazon-ecs-task-definition-placement-constraint
- name: TaskDefinition
  property_count: 23
  slug: amazon-ecs-task-definition
- name: TaskOverride
  property_count: 6
  slug: amazon-ecs-task-override
- name: Task
  property_count: 34
  slug: amazon-ecs-task
- name: UpdateCapacityProviderRequest
  property_count: 4
  slug: amazon-ecs-update-capacity-provider-request
- name: UpdateClusterRequest
  property_count: 4
  slug: amazon-ecs-update-cluster-request
- name: UpdateDaemonRequest
  property_count: 8
  slug: amazon-ecs-update-daemon-request
- name: UpdateDaemonResponse
  property_count: 5
  slug: amazon-ecs-update-daemon-response
- name: UpdateExpressGatewayServiceRequest
  property_count: 11
  slug: amazon-ecs-update-express-gateway-service-request
- name: UpdateExpressGatewayServiceResponse
  property_count: 1
  slug: amazon-ecs-update-express-gateway-service-response
- name: UpdateGatewayRequest
  property_count: 5
  slug: amazon-ecs-update-gateway-request
- name: UpdateGatewayResponse
  property_count: 3
  slug: amazon-ecs-update-gateway-response
- name: UpdateServiceRequest
  property_count: 24
  slug: amazon-ecs-update-service-request
- name: UpdateTaskSetRequest
  property_count: 4
  slug: amazon-ecs-update-task-set-request
- name: Volume
  property_count: 5
  slug: amazon-ecs-volume
json_structures:
- name: Amazon ECS Attachment Structure
  property_count: 4
  slug: amazon-ecs-attachment-structure
- name: Amazon ECS Auto Scaling Group Provider Structure
  property_count: 4
  slug: amazon-ecs-auto-scaling-group-provider-structure
- name: Amazon ECS Capacity Provider Strategy Item Structure
  property_count: 3
  slug: amazon-ecs-capacity-provider-strategy-item-structure
- name: Amazon ECS Capacity Provider Structure
  property_count: 6
  slug: amazon-ecs-capacity-provider-structure
- name: Amazon ECS Cluster Configuration Structure
  property_count: 2
  slug: amazon-ecs-cluster-configuration-structure
- name: Amazon ECS Cluster Service Connect Defaults Structure
  property_count: 1
  slug: amazon-ecs-cluster-service-connect-defaults-structure
- name: Amazon ECS Cluster Setting Structure
  property_count: 2
  slug: amazon-ecs-cluster-setting-structure
- name: Amazon ECS Cluster Structure
  property_count: 14
  slug: amazon-ecs-cluster-structure
- name: Amazon ECS Container Definition Structure
  property_count: 38
  slug: amazon-ecs-container-definition-structure
- name: Amazon ECS Container Instance Structure
  property_count: 18
  slug: amazon-ecs-container-instance-structure
- name: Amazon ECS Container Structure
  property_count: 17
  slug: amazon-ecs-container-structure
- name: Amazon ECS Create Cluster Request Structure
  property_count: 5
  slug: amazon-ecs-create-cluster-request-structure
- name: Amazon ECS Create Cluster Response Structure
  property_count: 0
  slug: amazon-ecs-create-cluster-response-structure
- name: Amazon ECS Create Service Request Structure
  property_count: 19
  slug: amazon-ecs-create-service-request-structure
- name: Amazon ECS Deployment Configuration Structure
  property_count: 4
  slug: amazon-ecs-deployment-configuration-structure
- name: Amazon ECS Deployment Controller Structure
  property_count: 1
  slug: amazon-ecs-deployment-controller-structure
- name: Amazon ECS Deployment Structure
  property_count: 15
  slug: amazon-ecs-deployment-structure
- name: Amazon ECS Ephemeral Storage Structure
  property_count: 1
  slug: amazon-ecs-ephemeral-storage-structure
- name: Amazon ECS Error Structure
  property_count: 2
  slug: amazon-ecs-error-structure
- name: Amazon ECS Failure Structure
  property_count: 3
  slug: amazon-ecs-failure-structure
- name: Amazon ECS Health Check Structure
  property_count: 5
  slug: amazon-ecs-health-check-structure
- name: Amazon ECS Inference Accelerator Structure
  property_count: 2
  slug: amazon-ecs-inference-accelerator-structure
- name: Amazon ECS Key Value Pair Structure
  property_count: 2
  slug: amazon-ecs-key-value-pair-structure
- name: Amazon ECS Linux Parameters Structure
  property_count: 7
  slug: amazon-ecs-linux-parameters-structure
- name: Amazon ECS Load Balancer Structure
  property_count: 4
  slug: amazon-ecs-load-balancer-structure
- name: Amazon ECS Log Configuration Structure
  property_count: 3
  slug: amazon-ecs-log-configuration-structure
- name: Amazon ECS Mount Point Structure
  property_count: 3
  slug: amazon-ecs-mount-point-structure
- name: Amazon ECS Network Configuration Structure
  property_count: 1
  slug: amazon-ecs-network-configuration-structure
- name: Amazon ECS Placement Constraint Structure
  property_count: 2
  slug: amazon-ecs-placement-constraint-structure
- name: Amazon ECS Placement Strategy Structure
  property_count: 2
  slug: amazon-ecs-placement-strategy-structure
- name: Amazon ECS Port Mapping Structure
  property_count: 6
  slug: amazon-ecs-port-mapping-structure
- name: Amazon ECS Proxy Configuration Structure
  property_count: 3
  slug: amazon-ecs-proxy-configuration-structure
- name: Amazon ECS Register Task Definition Request Structure
  property_count: 15
  slug: amazon-ecs-register-task-definition-request-structure
- name: Amazon ECS Resource Structure
  property_count: 6
  slug: amazon-ecs-resource-structure
- name: Amazon ECS Run Task Request Structure
  property_count: 15
  slug: amazon-ecs-run-task-request-structure
- name: Amazon ECS Run Task Response Structure
  property_count: 2
  slug: amazon-ecs-run-task-response-structure
- name: Amazon ECS Runtime Platform Structure
  property_count: 2
  slug: amazon-ecs-runtime-platform-structure
- name: Amazon ECS Service Connect Configuration Structure
  property_count: 4
  slug: amazon-ecs-service-connect-configuration-structure
- name: Amazon ECS Service Registry Structure
  property_count: 4
  slug: amazon-ecs-service-registry-structure
- name: Amazon ECS Service Structure
  property_count: 27
  slug: amazon-ecs-service-structure
- name: Amazon ECS Tag Structure
  property_count: 2
  slug: amazon-ecs-tag-structure
- name: Amazon ECS Task Definition Placement Constraint Structure
  property_count: 2
  slug: amazon-ecs-task-definition-placement-constraint-structure
- name: Amazon ECS Task Definition Structure
  property_count: 23
  slug: amazon-ecs-task-definition-structure
- name: Amazon ECS Task Override Structure
  property_count: 6
  slug: amazon-ecs-task-override-structure
- name: Amazon ECS Task Structure
  property_count: 34
  slug: amazon-ecs-task-structure
- name: Amazon ECS Volume Structure
  property_count: 5
  slug: amazon-ecs-volume-structure
jsonld:
- class_count: 0
  name: Amazon Ecs Context
  property_count: 0
  slug: amazon-ecs-context
layout: provider
mcp_servers:
- description: Remote MCP server at ecs-mcp.us-west-2.api.aws; 11 tools listed.
  name: Amazon ECS MCP server
  slug: amazon-ecs-mcp-server
modified: '2026-09-16'
name: Amazon ECS
nav: Providers
network: true
overview: 'Amazon ECS is listed with 18 APIs on the [APIs.io](https://apis.io/) network, including Capacity Providers API, Clusters API, Container Instances API, and 15 more. Tagged areas include Amazon, Amazon Web Services, Containers, Docker, and ECS.


  The Amazon ECS catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon ECS''s developer surface includes CLI, support, signup flow, API reference, authentication, documentation, pricing, and 65 more developer resources.'
plans:
- name: Amazon ECS Plans Pricing
  plan_count: 4
  slug: amazon-ecs-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Amazon ECS Rate Limits
  slug: amazon-ecs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon ECS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-ecs-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Amazon ECS API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: amazon-ecs-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Amazon ECS API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 7
  slug: amazon-ecs-spectral-rules
score:
  band: exemplar
  composite: 75.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: base
      contribution: -0.8
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 72.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.64
  coverage:
    artifact_dirs: 46
    catalog_earned: 75.0
    catalog_earned_first_party: 12.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 79.7
    developer_ergonomics: 82.0
    discoverability: 83.3
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  open_source:
    applies: true
    score: 65.0
  previous_composite: 75.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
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
screenshot: https://apis.io/screenshots/amazon-ecs/amazon-ecs-2026-06-20T171639.png
security:
- kind: authentication
  name: Amazon ECS Authentication
  slug: amazon-ecs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon ECS Domain Security
  slug: amazon-ecs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon ECS Vulnerability Disclosure
  slug: amazon-ecs-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon ECS Trust Center
  slug: amazon-ecs-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: amazon-ecs-deploy-service
  slug: amazon-ecs-deploy-service
  url: https://artifacts.apis.io/amazon-ecs/skills/amazon-ecs-deploy-service.md
- name: amazon-ecs-troubleshoot-tasks
  slug: amazon-ecs-troubleshoot-tasks
  url: https://artifacts.apis.io/amazon-ecs/skills/amazon-ecs-troubleshoot-tasks.md
slug: amazon-ecs
tags:
- Amazon
- Amazon Web Services
- Containers
- Docker
- ECS
- Container Orchestration
use_cases:
- description: Deploy and manage microservices with independent scaling, deployment, and lifecycle management per service.
  name: Microservices Architecture
- description: Run batch computing workloads using ECS tasks with automatic scaling and job scheduling.
  name: Batch Processing
- description: Integrate with AWS CodePipeline and CodeDeploy for automated blue/green and rolling deployments of containerized applications.
  name: CI/CD Pipeline Deployment
- description: Run containerized workloads across AWS cloud and on-premises environments using ECS Anywhere.
  name: Hybrid Cloud Workloads
- description: Deploy ML models as containerized inference endpoints with auto-scaling based on demand.
  name: Machine Learning Inference
website: https://aws.amazon.com/ecs/
---
