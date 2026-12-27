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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: AWS App Runner Agentic Access
  operation_count: 39
  slug: aws-app-runner-agentic-access
  summary_line: 39 operations · 30 acting
api_count: 23
apis:
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: The AWS App Runner API API from AWS App Runner — 1 operation(s) for aws app runner api.
  name: AWS App Runner AWS App Runner API
  phrasing_intents:
  - id: CreateService
    intent: Create an App Runner service
    question: How do I create a new App Runner service from a source?
  - id: DeleteService
    intent: Delete an App Runner service
    question: How do I delete an App Runner service?
  - id: DescribeService
    intent: Describe an App Runner service
    question: What are the current settings of my App Runner service?
  - id: ListServices
    intent: List running App Runner services
    question: Which App Runner services are running in my account?
  - id: UpdateService
    intent: Update an App Runner service
    question: How do I change the source code or instance size of a running service?
  - id: PauseService
    intent: Pause an App Runner service
    question: How do I pause a running App Runner service?
  - id: ResumeService
    intent: Resume a paused App Runner service
    question: How do I restart a paused App Runner service?
  phrasing_ops: 7
  slug: aws-app-runner-aws-app-runner-api-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: Manage source code provider connections
  name: AWS App Runner Connections API
  phrasing_intents:
  - id: CreateConnection
    intent: Create an App Runner connection
    question: How do I connect App Runner to my GitHub or Bitbucket repository?
  - id: DeleteConnection
    intent: Delete an App Runner connection
    question: How do I remove a connection I no longer use?
  - id: ListConnections
    intent: List App Runner connections
    question: Which connections exist in my App Runner account?
  phrasing_ops: 3
  slug: aws-app-runner-connections-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: Manage custom domain associations
  name: AWS App Runner Custom Domains API
  phrasing_intents:
  - id: AssociateCustomDomain
    intent: Associate a custom domain with an App Runner service
    question: How do I point my own domain name at my App Runner service?
  - id: DescribeCustomDomains
    intent: Describe custom domains associated with a service
    question: Which custom domains are mapped to my App Runner service?
  - id: DisassociateCustomDomain
    intent: Remove a custom domain from an App Runner service
    question: How do I stop using a custom domain on my App Runner service?
  phrasing_ops: 3
  slug: aws-app-runner-custom-domains-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: Manage deployments and operations
  name: AWS App Runner Deployments API
  phrasing_intents:
  - id: StartDeployment
    intent: Deploy the latest source to a service
    question: How do I kick off a manual deployment of my App Runner service?
  - id: ListOperations
    intent: List operations on a service
    question: What deployments and operations have happened on my service?
  phrasing_ops: 2
  slug: aws-app-runner-deployments-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: Manage observability configurations
  name: AWS App Runner Observability API
  phrasing_intents:
  - id: CreateObservabilityConfiguration
    intent: Create an observability configuration
    question: How do I enable tracing for my App Runner services?
  phrasing_ops: 1
  slug: aws-app-runner-observability-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: Manage VPC connectors
  name: AWS App Runner VPC API
  phrasing_intents:
  - id: CreateVpcConnector
    intent: Create a VPC connector for App Runner
    question: How do I let App Runner connect to my own VPC with a VPC connector?
  - id: ListVpcConnectors
    intent: List App Runner VPC connectors
    question: Which VPC connectors exist in my App Runner account?
  phrasing_ops: 2
  slug: aws-app-runner-vpc-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS App Runner #X Amz Target=AppRunner.CreateVpcIngressConne… API from AWS App Runner — 1 operation(s) for aws app runner #x amz target=apprunner.createvpcingressconne….'
  name: 'AWS App Runner AWS App Runner #X Amz Target=AppRunner.CreateVpcIngressConne… API'
  phrasing_intents:
  - id: CreateVpcIngressConnection
    intent: Connect an App Runner service to a VPC endpoint
    question: How do I let my App Runner service reach a private VPC endpoint?
  phrasing_ops: 1
  slug: aws-app-runner-aws-app-runner-x-amz-target-apprunner-createvpcingressconne-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS App Runner #X Amz Target=AppRunner.DeleteAutoScalingConf… API from AWS App Runner — 1 operation(s) for aws app runner #x amz target=apprunner.deleteautoscalingconf….'
  name: 'AWS App Runner AWS App Runner #X Amz Target=AppRunner.DeleteAutoScalingConf… API'
  phrasing_intents:
  - id: DeleteAutoScalingConfiguration
    intent: Delete an auto scaling configuration
    question: How do I delete an App Runner auto scaling configuration?
  phrasing_ops: 1
  slug: aws-app-runner-aws-app-runner-x-amz-target-apprunner-deleteautoscalingconf-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS App Runner #X Amz Target=AppRunner.DeleteObservabilityCo… API from AWS App Runner — 1 operation(s) for aws app runner #x amz target=apprunner.deleteobservabilityco….'
  name: 'AWS App Runner AWS App Runner #X Amz Target=AppRunner.DeleteObservabilityCo… API'
  phrasing_intents:
  - id: DeleteObservabilityConfiguration
    intent: Delete an observability configuration
    question: Can I delete an App Runner observability configuration?
  phrasing_ops: 1
  slug: aws-app-runner-aws-app-runner-x-amz-target-apprunner-deleteobservabilityco-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS App Runner #X Amz Target=AppRunner.DeleteVpcConnector… API from AWS App Runner — 1 operation(s) for aws app runner #x amz target=apprunner.deletevpcconnector….'
  name: 'AWS App Runner AWS App Runner #X Amz Target=AppRunner.DeleteVpcConnector… API'
  phrasing_intents:
  - id: DeleteVpcConnector
    intent: Delete an App Runner VPC connector
    question: Can I delete a VPC connector that one of my services still uses?
  phrasing_ops: 1
  slug: aws-app-runner-aws-app-runner-x-amz-target-apprunner-deletevpcconnector-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS App Runner #X Amz Target=AppRunner.DeleteVpcIngressConne… API from AWS App Runner — 1 operation(s) for aws app runner #x amz target=apprunner.deletevpcingressconne….'
  name: 'AWS App Runner AWS App Runner #X Amz Target=AppRunner.DeleteVpcIngressConne… API'
  phrasing_intents:
  - id: DeleteVpcIngressConnection
    intent: Delete a VPC ingress connection
    question: How do I remove a VPC ingress connection from my App Runner service?
  phrasing_ops: 1
  slug: aws-app-runner-aws-app-runner-x-amz-target-apprunner-deletevpcingressconne-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS App Runner #X Amz Target=AppRunner.DescribeAutoScalingCo… API from AWS App Runner — 1 operation(s) for aws app runner #x amz target=apprunner.describeautoscalingco….'
  name: 'AWS App Runner AWS App Runner #X Amz Target=AppRunner.DescribeAutoScalingCo… API'
  phrasing_intents:
  - id: DescribeAutoScalingConfiguration
    intent: Describe an auto scaling configuration
    question: What is the current configuration of an App Runner auto scaling configuration?
  phrasing_ops: 1
  slug: aws-app-runner-aws-app-runner-x-amz-target-apprunner-describeautoscalingco-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS App Runner #X Amz Target=AppRunner.DescribeObservability… API from AWS App Runner — 1 operation(s) for aws app runner #x amz target=apprunner.describeobservability….'
  name: 'AWS App Runner AWS App Runner #X Amz Target=AppRunner.DescribeObservability… API'
  phrasing_intents:
  - id: DescribeObservabilityConfiguration
    intent: Describe an observability configuration
    question: What does a given App Runner observability configuration contain?
  phrasing_ops: 1
  slug: aws-app-runner-aws-app-runner-x-amz-target-apprunner-describeobservability-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS App Runner #X Amz Target=AppRunner.DescribeVpcConnector… API from AWS App Runner — 1 operation(s) for aws app runner #x amz target=apprunner.describevpcconnector….'
  name: 'AWS App Runner AWS App Runner #X Amz Target=AppRunner.DescribeVpcConnector… API'
  phrasing_intents:
  - id: DescribeVpcConnector
    intent: Describe an App Runner VPC connector
    question: What VPC connector is an App Runner service connected to?
  phrasing_ops: 1
  slug: aws-app-runner-aws-app-runner-x-amz-target-apprunner-describevpcconnector-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS App Runner #X Amz Target=AppRunner.DescribeVpcIngressCon… API from AWS App Runner — 1 operation(s) for aws app runner #x amz target=apprunner.describevpcingresscon….'
  name: 'AWS App Runner AWS App Runner #X Amz Target=AppRunner.DescribeVpcIngressCon… API'
  phrasing_intents:
  - id: DescribeVpcIngressConnection
    intent: Describe a VPC ingress connection
    question: How do I look up the settings of a VPC ingress connection?
  phrasing_ops: 1
  slug: aws-app-runner-aws-app-runner-x-amz-target-apprunner-describevpcingresscon-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS App Runner #X Amz Target=AppRunner.ListObservabilityConf… API from AWS App Runner — 1 operation(s) for aws app runner #x amz target=apprunner.listobservabilityconf….'
  name: 'AWS App Runner AWS App Runner #X Amz Target=AppRunner.ListObservabilityConf… API'
  phrasing_intents:
  - id: ListObservabilityConfigurations
    intent: List observability configurations
    question: Which observability configurations are active in my App Runner account?
  phrasing_ops: 1
  slug: aws-app-runner-aws-app-runner-x-amz-target-apprunner-listobservabilityconf-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS App Runner #X Amz Target=AppRunner.ListTagsForResource… API from AWS App Runner — 1 operation(s) for aws app runner #x amz target=apprunner.listtagsforresource….'
  name: 'AWS App Runner AWS App Runner #X Amz Target=AppRunner.ListTagsForResource… API'
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on an App Runner resource
    question: Which tags are attached to my App Runner service?
  phrasing_ops: 1
  slug: aws-app-runner-aws-app-runner-x-amz-target-apprunner-listtagsforresource-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS App Runner #X Amz Target=AppRunner.ListVpcIngressConnect… API from AWS App Runner — 1 operation(s) for aws app runner #x amz target=apprunner.listvpcingressconnect….'
  name: 'AWS App Runner AWS App Runner #X Amz Target=AppRunner.ListVpcIngressConnect… API'
  phrasing_intents:
  - id: ListVpcIngressConnections
    intent: List VPC ingress connections
    question: Which VPC ingress connections are set up in my App Runner account?
  phrasing_ops: 1
  slug: aws-app-runner-aws-app-runner-x-amz-target-apprunner-listvpcingressconnect-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS App Runner #X Amz Target=AppRunner.TagResource API API from AWS App Runner — 1 operation(s) for aws app runner #x amz target=apprunner.tagresource api.'
  name: 'AWS App Runner AWS App Runner #X Amz Target=AppRunner.TagResource API'
  phrasing_intents:
  - id: TagResource
    intent: Tag an App Runner resource
    question: How do I add tags to an App Runner service?
  phrasing_ops: 1
  slug: aws-app-runner-aws-app-runner-x-amz-target-apprunner-tagresource-api-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS App Runner #X Amz Target=AppRunner.UntagResource API API from AWS App Runner — 1 operation(s) for aws app runner #x amz target=apprunner.untagresource api.'
  name: 'AWS App Runner AWS App Runner #X Amz Target=AppRunner.UntagResource API'
  phrasing_intents:
  - id: UntagResource
    intent: Remove tags from an App Runner resource
    question: How do I remove tags from an App Runner service?
  phrasing_ops: 1
  slug: aws-app-runner-aws-app-runner-x-amz-target-apprunner-untagresource-api-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS App Runner #X Amz Target=AppRunner.UpdateVpcIngressConne… API from AWS App Runner — 1 operation(s) for aws app runner #x amz target=apprunner.updatevpcingressconne….'
  name: 'AWS App Runner AWS App Runner #X Amz Target=AppRunner.UpdateVpcIngressConne… API'
  phrasing_intents:
  - id: UpdateVpcIngressConnection
    intent: Update a VPC ingress connection
    question: How do I change the VPC settings of an ingress connection?
  phrasing_ops: 1
  slug: aws-app-runner-aws-app-runner-x-amz-target-apprunner-updatevpcingressconne-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: The App Runner Operations API from AWS App Runner — 3 operation(s) for app runner operations.
  name: AWS App Runner App Runner Operations API
  phrasing_intents:
  - id: ListOperations
    intent: List operations on an App Runner service
    question: What operations have been run on my App Runner service?
  - id: PauseService
    intent: Pause an App Runner service
    question: How do I pause an App Runner service to save cost?
  - id: ResumeService
    intent: Resume a paused App Runner service
    question: How do I bring a paused App Runner service back online?
  - id: ListServicesForAutoScalingConfiguration
    intent: List services using an auto scaling config
    question: Which App Runner services use a given auto scaling configuration?
  - id: UpdateDefaultAutoScalingConfiguration
    intent: Make an auto scaling config the default
    question: How do I set a default auto scaling configuration for App Runner?
  phrasing_ops: 5
  slug: aws-app-runner-operations-api
- baseURL: https://apprunner.{region}.amazonaws.com
  baseurl_source: declared
  description: Manage auto scaling configurations
  name: AWS App Runner Autoscaling API
  phrasing_intents:
  - id: CreateAutoScalingConfiguration
    intent: Create an auto scaling configuration
    question: How do I define how many instances my App Runner service scales to?
  - id: ListAutoScalingConfigurations
    intent: List auto scaling configurations
    question: Which auto scaling configurations exist in my account?
  phrasing_ops: 2
  slug: aws-app-runner-autoscaling-api
artifact_total: 177
collections:
- collection_type: postman
  name: AWS App Runner Auto Scaling API
  slug: postman-aws-app-runner-auto-scaling-api
- collection_type: postman
  name: AWS App Runner Auto Scaling AWS App Runner API API
  slug: postman-aws-app-runner-aws-app-runner-api-api
- collection_type: postman
  name: AWS App Runner Auto Scaling Connections API
  slug: postman-aws-app-runner-connections-api
- collection_type: postman
  name: AWS App Runner Auto Scaling Custom Domains API
  slug: postman-aws-app-runner-custom-domains-api
- collection_type: postman
  name: 'AWS App Runner Auto Scaling #DeleteService API'
  slug: postman-aws-app-runner-deleteservice-api
- collection_type: postman
  name: AWS App Runner Auto Scaling Deployments API
  slug: postman-aws-app-runner-deployments-api
- collection_type: postman
  name: 'AWS App Runner Auto Scaling #DescribeService API'
  slug: postman-aws-app-runner-describeservice-api
- collection_type: postman
  name: 'AWS App Runner Auto Scaling #ListServices API'
  slug: postman-aws-app-runner-listservices-api
- collection_type: postman
  name: AWS App Runner Auto Scaling Observability API
  slug: postman-aws-app-runner-observability-api
- collection_type: postman
  name: 'AWS App Runner Auto Scaling #PauseService API'
  slug: postman-aws-app-runner-pauseservice-api
- collection_type: postman
  name: 'AWS App Runner Auto Scaling #ResumeService API'
  slug: postman-aws-app-runner-resumeservice-api
- collection_type: postman
  name: 'AWS App Runner Auto Scaling #UpdateService API'
  slug: postman-aws-app-runner-updateservice-api
- collection_type: postman
  name: AWS App Runner Auto Scaling VPC API
  slug: postman-aws-app-runner-vpc-api
- collection_type: open
  name: AWS App Runner Auto Scaling API
  slug: open-aws-app-runner-auto-scaling-api
- collection_type: open
  name: AWS App Runner Auto Scaling AWS App Runner API API
  slug: open-aws-app-runner-aws-app-runner-api-api
- collection_type: open
  name: AWS App Runner Auto Scaling Connections API
  slug: open-aws-app-runner-connections-api
- collection_type: open
  name: AWS App Runner Auto Scaling Custom Domains API
  slug: open-aws-app-runner-custom-domains-api
- collection_type: open
  name: 'AWS App Runner Auto Scaling #DeleteService API'
  slug: open-aws-app-runner-deleteservice-api
- collection_type: open
  name: AWS App Runner Auto Scaling Deployments API
  slug: open-aws-app-runner-deployments-api
- collection_type: open
  name: 'AWS App Runner Auto Scaling #DescribeService API'
  slug: open-aws-app-runner-describeservice-api
- collection_type: open
  name: 'AWS App Runner Auto Scaling #ListServices API'
  slug: open-aws-app-runner-listservices-api
- collection_type: open
  name: AWS App Runner Auto Scaling Observability API
  slug: open-aws-app-runner-observability-api
- collection_type: open
  name: 'AWS App Runner Auto Scaling #PauseService API'
  slug: open-aws-app-runner-pauseservice-api
- collection_type: open
  name: 'AWS App Runner Auto Scaling #ResumeService API'
  slug: open-aws-app-runner-resumeservice-api
- collection_type: open
  name: 'AWS App Runner Auto Scaling #UpdateService API'
  slug: open-aws-app-runner-updateservice-api
- collection_type: open
  name: AWS App Runner Auto Scaling VPC API
  slug: open-aws-app-runner-vpc-api
- collection_type: open
  name: AWS App Runner API
  slug: open-aws-app-runner
common:
- group: design
  href: https://artifacts.apis.io/aws-app-runner/rules/aws-app-runner-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/aws-app-runner-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-app-runner/rules/aws-app-runner-rules.yml
  title: ''
  type: Spectral
  url: rules/aws-app-runner-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-app-runner/rules/aws-app-runner-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/aws-app-runner-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-app-runner/json-ld/aws-app-runner-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-app-runner-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-app-runner/vocabulary/aws-app-runner-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aws-app-runner-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aws-app-runner/data-model/aws-app-runner-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aws-app-runner-data-model.yml
- group: build
  href: https://artifacts.apis.io/aws-app-runner/cli/aws-app-runner-cli.yml
  title: ''
  type: CLI
  url: cli/aws-app-runner-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.md
- group: design
  href: https://artifacts.apis.io/aws-app-runner/lifecycle/aws-app-runner-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aws-app-runner-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aws-app-runner/errors/aws-app-runner-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aws-app-runner-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aws-app-runner/conformance/aws-app-runner-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aws-app-runner-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aws-app-runner/llms/aws-app-runner-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aws-app-runner-llms.txt
- group: auth
  href: https://artifacts.apis.io/aws-app-runner/well-known/aws-app-runner-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aws-app-runner-security.txt
- group: agent
  href: https://artifacts.apis.io/aws-app-runner/well-known/aws-app-runner-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aws-app-runner-well-known.yml
- group: other
  href: https://artifacts.apis.io/aws-app-runner/hosts/aws-app-runner-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aws-app-runner-hosts.yml
- group: other
  href: https://artifacts.apis.io/aws-app-runner/vendors/aws-app-runner-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aws-app-runner-vendors.yml
- group: build
  href: https://artifacts.apis.io/aws-app-runner/packages/aws-app-runner-packages.yml
  title: ''
  type: SDKs
  url: packages/aws-app-runner-packages.yml
- group: build
  href: https://artifacts.apis.io/aws-app-runner/packages/aws-app-runner-packages.yml
  title: ''
  type: Packages
  url: packages/aws-app-runner-packages.yml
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
  type: DeveloperPortal
  url: https://developer.amazon.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/aws-app-runner/plans/aws-app-runner-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aws-app-runner-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aws-app-runner/rate-limits/aws-app-runner-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aws-app-runner-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aws-app-runner/finops/aws-app-runner-finops.yml
  title: ''
  type: FinOps
  url: finops/aws-app-runner-finops.yml
- group: other
  href: https://artifacts.apis.io/aws-app-runner/capabilities/aws-app-runner-capability-edges.yml
  title: AWS App Runner Business Capability Map
  type: CapabilityMap
  url: capabilities/aws-app-runner-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/aws-app-runner/overview
- group: agent
  href: https://artifacts.apis.io/aws-app-runner/agentic-access/aws-app-runner-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aws-app-runner-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aws-app-runner/security/aws-app-runner-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aws-app-runner-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aws-app-runner/security/aws-app-runner-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aws-app-runner-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aws-app-runner/security/aws-app-runner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aws-app-runner-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aws-app-runner/authentication/aws-app-runner-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aws-app-runner-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/apprunner/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/apprunner/latest/dg/what-is-apprunner.html
- group: other
  title: ''
  type: Features
  url: https://aws.amazon.com/apprunner/features/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/apprunner/pricing/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/apprunner/faqs/
- group: other
  title: ''
  type: Customers
  url: https://aws.amazon.com/apprunner/customers/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/apprunner/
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
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: design
  href: https://artifacts.apis.io/aws-app-runner/rules/aws-app-runner-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/aws-app-runner-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-app-runner/vocabulary/aws-app-runner-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/aws-app-runner-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/aws-app-runner/terms/aws-app-runner-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aws-app-runner-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aws-app-runner/compliance/aws-app-runner-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aws-app-runner-compliance.yml
- group: other
  href: https://artifacts.apis.io/aws-app-runner/eligibility/aws-app-runner-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aws-app-runner-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aws-app-runner/ai-preferences/aws-app-runner-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aws-app-runner-ai-preferences.yml
created: '2026-03-26'
description: AWS App Runner is a fully managed service that makes it easy to build, deploy, and run containerized web applications and APIs at scale. It automatically builds and deploys applications from container images or source code, load balances traffic with encryption, and scales to meet traffic needs without requiring infrastructure management. App Runner integrates with ECR, GitHub, Bitbucket, VPC, IAM, and CloudWatch for complete application delivery.
examples:
- key_count: 12
  name: App Runner Auto Scaling Configuration Example
  slug: app-runner-auto-scaling-configuration-example
- key_count: 7
  name: App Runner Auto Scaling Configuration Summary Example
  slug: app-runner-auto-scaling-configuration-summary-example
- key_count: 5
  name: App Runner Connection Example
  slug: app-runner-connection-example
- key_count: 5
  name: App Runner Connection Summary Example
  slug: app-runner-connection-summary-example
- key_count: 9
  name: App Runner Create Service Request Example
  slug: app-runner-create-service-request-example
- key_count: 4
  name: App Runner Custom Domain Example
  slug: app-runner-custom-domain-example
- key_count: 6
  name: App Runner Health Check Configuration Example
  slug: app-runner-health-check-configuration-example
- key_count: 3
  name: App Runner Instance Configuration Example
  slug: app-runner-instance-configuration-example
- key_count: 8
  name: App Runner Observability Configuration Example
  slug: app-runner-observability-configuration-example
- key_count: 7
  name: App Runner Operation Summary Example
  slug: app-runner-operation-summary-example
- key_count: 15
  name: App Runner Service Example
  slug: app-runner-service-example
- key_count: 7
  name: App Runner Service Summary Example
  slug: app-runner-service-summary-example
- key_count: 4
  name: App Runner Source Configuration Example
  slug: app-runner-source-configuration-example
- key_count: 2
  name: App Runner Tag Example
  slug: app-runner-tag-example
- key_count: 7
  name: App Runner Update Service Request Example
  slug: app-runner-update-service-request-example
- key_count: 8
  name: App Runner Vpc Connector Example
  slug: app-runner-vpc-connector-example
- key_count: 3
  name: App Runner Vpc Dns Target Example
  slug: app-runner-vpc-dns-target-example
features:
- description: Automatically builds container images from source code and deploys with zero configuration.
  name: Automatic Build and Deploy
- description: Scales automatically based on incoming request volume, with configurable min/max instances.
  name: Auto-Scaling
- description: Built-in load balancing with HTTPS encryption for all traffic to deployed services.
  name: Load Balancing
- description: Associate custom domain names with SSL/TLS certificates for branded endpoints.
  name: Custom Domains
- description: Connect to private VPC resources like RDS, ElastiCache, and internal services.
  name: VPC Integration
- description: Pause services to stop billing during idle periods and resume instantly when needed.
  name: Pause and Resume
- description: Integration with CloudWatch and X-Ray for metrics, logs, and distributed tracing.
  name: Observability
- description: Deploy directly from GitHub repositories or Amazon ECR container registries.
  name: GitHub and ECR Integration
finops:
- has_sources: true
  method: derived
  name: AWS App Runner Finops
  primary_unit: gb-hour
  service_category: ''
  slug: aws-app-runner-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aws-app-runner.png
integrations:
- description: Pull container images from Amazon Elastic Container Registry for deployment.
  name: Amazon ECR
- description: Connect GitHub repositories for automatic builds and continuous deployment.
  name: GitHub
- description: Control access to App Runner APIs and service resources using IAM policies.
  name: AWS IAM
- description: Monitor service metrics, CPU usage, request counts, and response latency.
  name: Amazon CloudWatch
- description: Enable distributed tracing for request flows through App Runner services.
  name: AWS X-Ray
- description: Access private VPC resources from App Runner services via VPC connectors.
  name: Amazon VPC
- description: Automatic SSL/TLS certificate provisioning for custom domain names.
  name: AWS Certificate Manager
json_schemas:
- name: AppRunnerResourceArn
  property_count: 0
  slug: amazon-app-runner-apprunnerresourcearn
- name: ASConfigMaxConcurrency
  property_count: 0
  slug: amazon-app-runner-asconfigmaxconcurrency
- name: ASConfigMaxSize
  property_count: 0
  slug: amazon-app-runner-asconfigmaxsize
- name: ASConfigMinSize
  property_count: 0
  slug: amazon-app-runner-asconfigminsize
- name: AssociateCustomDomainRequest
  property_count: 3
  slug: amazon-app-runner-associatecustomdomainrequest
- name: AutoScalingConfiguration
  property_count: 12
  slug: app-runner-auto-scaling-configuration
- name: AutoScalingConfigurationSummary
  property_count: 7
  slug: app-runner-auto-scaling-configuration-summary
- name: Connection
  property_count: 5
  slug: app-runner-connection
- name: ConnectionSummary
  property_count: 5
  slug: app-runner-connection-summary
- name: CreateServiceRequest
  property_count: 9
  slug: app-runner-create-service-request
- name: CustomDomain
  property_count: 4
  slug: app-runner-custom-domain
- name: HealthCheckConfiguration
  property_count: 6
  slug: app-runner-health-check-configuration
- name: InstanceConfiguration
  property_count: 3
  slug: app-runner-instance-configuration
- name: ObservabilityConfiguration
  property_count: 8
  slug: app-runner-observability-configuration
- name: OperationSummary
  property_count: 7
  slug: app-runner-operation-summary
- name: Service
  property_count: 15
  slug: app-runner-service
- name: ServiceSummary
  property_count: 7
  slug: app-runner-service-summary
- name: SourceConfiguration
  property_count: 4
  slug: app-runner-source-configuration
- name: Tag
  property_count: 2
  slug: app-runner-tag
- name: UpdateServiceRequest
  property_count: 7
  slug: app-runner-update-service-request
- name: VpcConnector
  property_count: 8
  slug: app-runner-vpc-connector
- name: VpcDNSTarget
  property_count: 3
  slug: app-runner-vpc-dns-target
- name: AssociateCustomDomainRequest
  property_count: 3
  slug: aws-app-runner-associate-custom-domain-request
- name: AssociateCustomDomainResponse
  property_count: 4
  slug: aws-app-runner-associate-custom-domain-response
- name: CreateAutoScalingConfigurationRequest
  property_count: 5
  slug: aws-app-runner-create-auto-scaling-configuration-request
- name: CreateAutoScalingConfigurationResponse
  property_count: 1
  slug: aws-app-runner-create-auto-scaling-configuration-response
- name: CreateConnectionRequest
  property_count: 3
  slug: aws-app-runner-create-connection-request
- name: CreateConnectionResponse
  property_count: 1
  slug: aws-app-runner-create-connection-response
- name: CreateObservabilityConfigurationRequest
  property_count: 3
  slug: aws-app-runner-create-observability-configuration-request
- name: CreateObservabilityConfigurationResponse
  property_count: 1
  slug: aws-app-runner-create-observability-configuration-response
- name: CreateServiceRequest
  property_count: 9
  slug: aws-app-runner-create-service-request
- name: CreateServiceResponse
  property_count: 2
  slug: aws-app-runner-create-service-response
- name: CreateVpcConnectorRequest
  property_count: 4
  slug: aws-app-runner-create-vpc-connector-request
- name: CreateVpcConnectorResponse
  property_count: 1
  slug: aws-app-runner-create-vpc-connector-response
- name: DeleteConnectionRequest
  property_count: 1
  slug: aws-app-runner-delete-connection-request
- name: DeleteConnectionResponse
  property_count: 1
  slug: aws-app-runner-delete-connection-response
- name: DeleteServiceResponse
  property_count: 2
  slug: aws-app-runner-delete-service-response
- name: DescribeCustomDomainsRequest
  property_count: 3
  slug: aws-app-runner-describe-custom-domains-request
- name: DescribeCustomDomainsResponse
  property_count: 5
  slug: aws-app-runner-describe-custom-domains-response
- name: DisassociateCustomDomainRequest
  property_count: 2
  slug: aws-app-runner-disassociate-custom-domain-request
- name: DisassociateCustomDomainResponse
  property_count: 4
  slug: aws-app-runner-disassociate-custom-domain-response
- name: ListAutoScalingConfigurationsRequest
  property_count: 4
  slug: aws-app-runner-list-auto-scaling-configurations-request
- name: ListAutoScalingConfigurationsResponse
  property_count: 2
  slug: aws-app-runner-list-auto-scaling-configurations-response
- name: ListConnectionsRequest
  property_count: 3
  slug: aws-app-runner-list-connections-request
- name: ListConnectionsResponse
  property_count: 2
  slug: aws-app-runner-list-connections-response
- name: ListOperationsRequest
  property_count: 3
  slug: aws-app-runner-list-operations-request
- name: ListOperationsResponse
  property_count: 2
  slug: aws-app-runner-list-operations-response
- name: ListServicesForAutoScalingConfigurationRequest
  property_count: 3
  slug: aws-app-runner-list-services-for-auto-scaling-configuration-request
- name: ListServicesForAutoScalingConfigurationResponse
  property_count: 2
  slug: aws-app-runner-list-services-for-auto-scaling-configuration-response
- name: ListServicesRequest
  property_count: 2
  slug: aws-app-runner-list-services-request
- name: ListServicesResponse
  property_count: 2
  slug: aws-app-runner-list-services-response
- name: ListVpcConnectorsRequest
  property_count: 2
  slug: aws-app-runner-list-vpc-connectors-request
- name: ListVpcConnectorsResponse
  property_count: 2
  slug: aws-app-runner-list-vpc-connectors-response
- name: PauseServiceResponse
  property_count: 2
  slug: aws-app-runner-pause-service-response
- name: StartDeploymentRequest
  property_count: 1
  slug: aws-app-runner-start-deployment-request
- name: StartDeploymentResponse
  property_count: 1
  slug: aws-app-runner-start-deployment-response
- name: UpdateDefaultAutoScalingConfigurationRequest
  property_count: 1
  slug: aws-app-runner-update-default-auto-scaling-configuration-request
- name: UpdateServiceRequest
  property_count: 7
  slug: aws-app-runner-update-service-request
json_structures:
- name: Amazon App Runner Apprunnerresourcearn Structure
  property_count: 0
  slug: amazon-app-runner-apprunnerresourcearn-structure
- name: Amazon App Runner Asconfigmaxconcurrency Structure
  property_count: 0
  slug: amazon-app-runner-asconfigmaxconcurrency-structure
- name: Amazon App Runner Asconfigmaxsize Structure
  property_count: 0
  slug: amazon-app-runner-asconfigmaxsize-structure
- name: App Runner Auto Scaling Configuration Structure
  property_count: 12
  slug: app-runner-auto-scaling-configuration-structure
- name: App Runner Auto Scaling Configuration Summary Structure
  property_count: 7
  slug: app-runner-auto-scaling-configuration-summary-structure
- name: App Runner Connection Structure
  property_count: 5
  slug: app-runner-connection-structure
- name: App Runner Connection Summary Structure
  property_count: 5
  slug: app-runner-connection-summary-structure
- name: App Runner Create Service Request Structure
  property_count: 9
  slug: app-runner-create-service-request-structure
- name: App Runner Custom Domain Structure
  property_count: 4
  slug: app-runner-custom-domain-structure
- name: App Runner Health Check Configuration Structure
  property_count: 6
  slug: app-runner-health-check-configuration-structure
- name: App Runner Instance Configuration Structure
  property_count: 3
  slug: app-runner-instance-configuration-structure
- name: App Runner Observability Configuration Structure
  property_count: 8
  slug: app-runner-observability-configuration-structure
- name: App Runner Operation Summary Structure
  property_count: 7
  slug: app-runner-operation-summary-structure
- name: App Runner Service Structure
  property_count: 15
  slug: app-runner-service-structure
- name: App Runner Service Summary Structure
  property_count: 7
  slug: app-runner-service-summary-structure
- name: App Runner Source Configuration Structure
  property_count: 4
  slug: app-runner-source-configuration-structure
- name: App Runner Tag Structure
  property_count: 2
  slug: app-runner-tag-structure
- name: App Runner Update Service Request Structure
  property_count: 7
  slug: app-runner-update-service-request-structure
- name: App Runner Vpc Connector Structure
  property_count: 8
  slug: app-runner-vpc-connector-structure
- name: App Runner Vpc Dns Target Structure
  property_count: 3
  slug: app-runner-vpc-dns-target-structure
jsonld:
- class_count: 0
  name: Amazon App Runner Context
  property_count: 4
  slug: amazon-app-runner-context
- class_count: 12
  name: Aws App Runner Context
  property_count: 62
  slug: aws-app-runner-context
layout: provider
modified: '2026-09-16'
name: AWS App Runner
nav: Providers
network: true
overview: 'AWS App Runner is listed with 23 APIs on the [APIs.io](https://apis.io/) network, including AWS App Runner API, Connections API, Custom Domains API, and 20 more. Tagged areas include Amazon Web Services, CI/CD, Containers, Deployment, and Developer Tools.


  The AWS App Runner catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  AWS App Runner''s developer surface includes CLI, signup flow, getting-started guide, authentication, documentation, pricing, FAQ, and 46 more developer resources.'
plans:
- name: AWS App Runner Plans Pricing
  plan_count: 4
  slug: aws-app-runner-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: AWS App Runner Rate Limits
  slug: aws-app-runner-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: AWS App Runner — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: aws-app-runner-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: AWS App Runner API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: aws-app-runner-rules
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: AWS App Runner API Rules
  rule_count: 20
  severity_counts:
    error: 12
    hint: 0
    info: 0
    warn: 8
  slug: aws-app-runner-spectral-rules
score:
  band: exemplar
  composite: 75.7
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
    base: 73.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.69
  coverage:
    artifact_dirs: 44
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 81.4
    developer_ergonomics: 77.9
    discoverability: 91.1
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 75.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 23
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
screenshot: https://apis.io/screenshots/aws-app-runner/aws-app-runner-2026-06-20T172739.png
security:
- kind: authentication
  name: AWS App Runner Authentication
  slug: aws-app-runner-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AWS App Runner Domain Security
  slug: aws-app-runner-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AWS App Runner Vulnerability Disclosure
  slug: aws-app-runner-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: AWS App Runner Trust Center
  slug: aws-app-runner-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: aws-app-runner
tags:
- Amazon Web Services
- CI/CD
- Containers
- Deployment
- Developer Tools
- Microservices
- Serverless
use_cases:
- description: Deploy containerized web applications without managing servers, load balancers, or scaling.
  name: Web Application Deployment
- description: Host REST or GraphQL API backends with automatic scaling and HTTPS termination.
  name: API Backend Deployment
- description: Deploy individual microservices with isolated scaling and custom domain routing.
  name: Microservices Hosting
- description: Quickly spin up and tear down environments using pause/resume to minimize costs.
  name: Development and Staging Environments
website: https://aws.amazon.com/apprunner/
---
