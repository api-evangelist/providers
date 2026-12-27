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
  band: agent-ready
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 3
  name: Amazon EMR Agentic Access
  operation_count: 65
  slug: amazon-emr-agentic-access
  summary_line: 65 operations · 49 acting · 3 human-in-the-loop
api_count: 18
apis:
- baseURL: https://elasticmapreduce.amazonaws.com
  baseurl_source: declared
  description: Operations for creating, managing, and terminating EMR clusters
  name: Amazon EMR Clusters API
  phrasing_intents:
  - id: DescribeCluster
    intent: Get details of an EMR cluster
    question: What is the status, hardware and software configuration of an EMR cluster?
  - id: ListClusters
    intent: List EMR clusters
    question: Which EMR clusters do I have running?
  - id: ModifyCluster
    intent: Change a cluster's step concurrency
    question: Can I run more steps at once on a cluster?
  - id: RunJobFlow
    intent: Start a new EMR cluster
    question: How do I launch a new EMR cluster with a set of steps?
  phrasing_ops: 4
  slug: amazon-emr-clusters-api
- baseURL: https://elasticmapreduce.amazonaws.com
  baseurl_source: declared
  description: The Emr Auto Termination Policy API from Amazon EMR — 3 operation(s) for emr auto termination policy.
  name: Amazon EMR Emr Auto Termination Policy API
  phrasing_intents:
  - id: GetAutoTerminationPolicy
    intent: Get a cluster's auto-termination policy
    question: How long will my EMR cluster stay up before it auto-terminates?
  - id: PutAutoTerminationPolicy
    intent: Set or update a cluster's auto-termination policy
    question: How do I make my cluster shut itself down after a period of inactivity?
  - id: RemoveAutoTerminationPolicy
    intent: Remove a cluster's auto-termination policy
    question: How do I stop a cluster from auto-terminating?
  phrasing_ops: 3
  slug: amazon-emr-auto-termination-policy-api
- baseURL: https://elasticmapreduce.amazonaws.com
  baseurl_source: declared
  description: The Emr Instance Fleet API from Amazon EMR — 3 operation(s) for emr instance fleet.
  name: Amazon EMR Emr Instance Fleet API
  phrasing_intents:
  - id: AddInstanceFleet
    intent: Add an instance fleet to a cluster
    question: How do I add a new fleet of on-demand and spot instances to an EMR cluster?
  - id: ListInstanceFleets
    intent: List instance fleets in a cluster
    question: What instance fleets exist in my EMR cluster?
  - id: ModifyInstanceFleet
    intent: Change a cluster's instance fleet capacity
    question: How do I change the on-demand and spot target capacity of an existing instance fleet?
  phrasing_ops: 3
  slug: amazon-emr-instance-fleet-api
- baseURL: https://elasticmapreduce.amazonaws.com
  baseurl_source: declared
  description: The Emr Instance Group API from Amazon EMR — 3 operation(s) for emr instance group.
  name: Amazon EMR Emr Instance Group API
  phrasing_intents:
  - id: AddInstanceGroups
    intent: Add instance groups to a cluster
    question: How do I add more core or task nodes to an existing EMR cluster?
  - id: ListInstanceGroups
    intent: List a cluster's instance groups
    question: What instance groups exist in my EMR cluster and what are their sizes?
  - id: ModifyInstanceGroups
    intent: Resize or reconfigure instance groups
    question: How do I scale up or down an existing instance group?
  phrasing_ops: 3
  slug: amazon-emr-instance-group-api
- baseURL: https://elasticmapreduce.amazonaws.com
  baseurl_source: declared
  description: The Emr Managed Scaling Policy API from Amazon EMR — 3 operation(s) for emr managed scaling policy.
  name: Amazon EMR Emr Managed Scaling Policy API
  phrasing_intents:
  - id: GetManagedScalingPolicy
    intent: Get a cluster's managed scaling policy
    question: What managed scaling policy is attached to my EMR cluster?
  - id: PutManagedScalingPolicy
    intent: Create or update a cluster's managed scaling policy
    question: How do I attach a managed scaling policy to an EMR cluster?
  - id: RemoveManagedScalingPolicy
    intent: Remove a cluster's managed scaling policy
    question: How do I detach the managed scaling policy from a cluster?
  phrasing_ops: 3
  slug: amazon-emr-managed-scaling-policy-api
- baseURL: https://elasticmapreduce.amazonaws.com
  baseurl_source: declared
  description: The Emr Notebook Execution API from Amazon EMR — 4 operation(s) for emr notebook execution.
  name: Amazon EMR Emr Notebook Execution API
  phrasing_intents:
  - id: DescribeNotebookExecution
    intent: Get a notebook execution
    question: How do I see the details of a notebook execution?
  - id: ListNotebookExecutions
    intent: List notebook executions
    question: Which notebook executions ran in a time range?
  - id: StartNotebookExecution
    intent: Start a notebook execution
    question: How do I run an EMR notebook on a cluster?
  - id: StopNotebookExecution
    intent: Stop a notebook execution
    question: How do I stop a notebook execution that is still running?
  phrasing_ops: 4
  slug: amazon-emr-notebook-execution-api
- baseURL: https://elasticmapreduce.amazonaws.com
  baseurl_source: declared
  description: The Emr Operations API from Amazon EMR — 26 operation(s) for emr operations.
  name: Amazon EMR Emr Operations API
  phrasing_intents:
  - id: GetOnClusterAppUIPresignedURL
    intent: Get a presigned URL for a cluster app UI
    question: How do I get a presigned URL to the Spark UI of a running cluster?
  - id: TerminateJobFlows
    intent: Terminate a list of job flows
    question: How do I shut down several long-running EMR clusters at once?
  - id: TerminateSession
    intent: Terminate an active Spark Connect session
    question: How do I end a Spark Connect session on an EMR cluster?
  - id: AddJobFlowSteps
    intent: Add steps to a running cluster
    question: How do I add new steps to a cluster that is already running?
  - id: AddTags
    intent: Tag an EMR resource
    question: How do I tag a cluster so I can track its cost?
  - id: RemoveTags
    intent: Remove tags from an EMR resource
    question: How do I remove a tag from a cluster?
  - id: CreatePersistentAppUI
    intent: Create a persistent application UI
    question: How do I create a persistent application user interface for a cluster?
  - id: DescribePersistentAppUI
    intent: Describe a persistent application UI
    question: How do I look up the details of a persistent application user interface?
  phrasing_ops: 33
  slug: amazon-emr-operations-api
- baseURL: https://elasticmapreduce.amazonaws.com
  baseurl_source: declared
  description: The Emr Security Configuration API from Amazon EMR — 4 operation(s) for emr security configuration.
  name: Amazon EMR Emr Security Configuration API
  phrasing_intents:
  - id: CreateSecurityConfiguration
    intent: Create a cluster security configuration
    question: How do I create a security configuration for my EMR clusters?
  - id: DeleteSecurityConfiguration
    intent: Delete a security configuration (EMR on EKS)
    question: How do I delete a security configuration in EMR on EKS?
  - id: DescribeSecurityConfiguration
    intent: Describe a security configuration (EMR on EKS)
    question: What does a given security configuration contain?
  - id: ListSecurityConfigurations
    intent: List all cluster security configurations
    question: Which security configurations have been saved for my account?
  - id: CreateSecurityConfiguration
    intent: Create an EMR on EKS security configuration
    question: How do I create a security configuration for Amazon EMR on EKS?
  - id: ListSecurityConfigurations
    intent: List security configurations (EMR on EKS)
    question: Which security configurations exist in my EMR on EKS account?
  - id: DeleteSecurityConfiguration
    intent: Delete an EMR on EKS security configuration
    question: Can I delete a security configuration I created?
  - id: DescribeSecurityConfiguration
    intent: Describe an EMR on EKS security configuration
    question: What does an EMR on EKS security configuration contain?
  phrasing_ops: 8
  slug: amazon-emr-security-configuration-api
- baseURL: https://elasticmapreduce.amazonaws.com
  baseurl_source: declared
  description: The Emr Session API from Amazon EMR — 3 operation(s) for emr session.
  name: Amazon EMR Emr Session API
  phrasing_intents:
  - id: GetSession
    intent: Get a Spark Connect session
    question: How do I see the details of a Spark Connect session on a cluster?
  - id: ListSessions
    intent: List Spark Connect sessions on a cluster
    question: Which Spark Connect sessions are running on my EMR cluster?
  - id: StartSession
    intent: Start a Spark Connect session on a cluster
    question: How do I start a Spark Connect session on an EMR cluster?
  - id: StartSession
    intent: Start a session on an EMR Serverless application
    question: How do I start a session on an EMR Serverless application?
  - id: ListSessions
    intent: List sessions for an EMR Serverless application
    question: Which interactive sessions exist for my EMR Serverless application?
  - id: GetSession
    intent: Get an EMR Serverless session
    question: How do I see the details of a session on an EMR Serverless application?
  - id: TerminateSession
    intent: Terminate an EMR Serverless session
    question: How do I stop and terminate a session on an EMR Serverless application?
  phrasing_ops: 7
  slug: amazon-emr-session-api
- baseURL: https://elasticmapreduce.amazonaws.com
  baseurl_source: declared
  description: The Emr Step API from Amazon EMR — 3 operation(s) for emr step.
  name: Amazon EMR Emr Step API
  phrasing_intents:
  - id: CancelSteps
    intent: Cancel pending or running steps in a cluster
    question: How do I cancel a step that is still running in my EMR cluster?
  - id: DescribeStep
    intent: Get details about one step
    question: What state is a particular step in my cluster?
  - id: ListSteps
    intent: List a cluster's steps
    question: What steps have run on my EMR cluster?
  phrasing_ops: 3
  slug: amazon-emr-step-api
- baseURL: https://elasticmapreduce.amazonaws.com
  baseurl_source: declared
  description: The Emr Studio API from Amazon EMR — 5 operation(s) for emr studio.
  name: Amazon EMR Emr Studio API
  phrasing_intents:
  - id: CreateStudio
    intent: Create an EMR Studio
    question: How do I create a new EMR Studio with its own VPC and subnets?
  - id: DeleteStudio
    intent: Delete an EMR Studio
    question: How do I remove an EMR Studio from the metadata store?
  - id: DescribeStudio
    intent: Describe an EMR Studio
    question: What are the details of a specific EMR Studio, like its access URL?
  - id: ListStudios
    intent: List EMR Studios
    question: Which EMR Studios exist in my AWS account?
  - id: UpdateStudio
    intent: Update an EMR Studio
    question: How do I change the subnets or description of an existing EMR Studio?
  phrasing_ops: 5
  slug: amazon-emr-studio-api
- baseURL: https://elasticmapreduce.amazonaws.com
  baseurl_source: declared
  description: The Emr Studio Session Mapping API from Amazon EMR — 5 operation(s) for emr studio session mapping.
  name: Amazon EMR Emr Studio Session Mapping API
  phrasing_intents:
  - id: CreateStudioSessionMapping
    intent: Map a user or group to an EMR Studio
    question: How do I give a user or group access to an EMR Studio?
  - id: DeleteStudioSessionMapping
    intent: Remove a user or group from an EMR Studio
    question: How do I revoke a user's access to an EMR Studio?
  - id: GetStudioSessionMapping
    intent: Look up a user or group's Studio mapping
    question: What session policy is applied to a user in an EMR Studio?
  - id: ListStudioSessionMappings
    intent: List all user and group mappings for a Studio
    question: Who is mapped to an EMR Studio?
  - id: UpdateStudioSessionMapping
    intent: Change a user's session policy in a Studio
    question: How do I change the session policy on a Studio mapping?
  phrasing_ops: 5
  slug: amazon-emr-studio-session-mapping-api
- baseURL: https://elasticmapreduce.amazonaws.com
  baseurl_source: declared
  description: The Emr Applications API from Amazon EMR — 2 operation(s) for emr applications.
  name: Amazon EMR Emr Applications API
  phrasing_intents:
  - id: CreateApplication
    intent: Create an EMR Serverless application
    question: How do I start a Spark or Hive application on EMR Serverless?
  - id: ListApplications
    intent: List EMR Serverless applications
    question: Which EMR Serverless applications are running or stopped?
  - id: GetApplication
    intent: Get an EMR Serverless application
    question: What state is my EMR Serverless application in?
  - id: UpdateApplication
    intent: Update an EMR Serverless application
    question: Can I change the release label of an existing application?
  - id: DeleteApplication
    intent: Delete an EMR Serverless application
    question: Can I delete an application that is still running?
  phrasing_ops: 5
  slug: amazon-emr-applications-api
- baseURL: https://elasticmapreduce.amazonaws.com
  baseurl_source: declared
  description: The Emr Endpoints API from Amazon EMR — 2 operation(s) for emr endpoints.
  name: Amazon EMR Emr Endpoints API
  phrasing_intents:
  - id: CreateManagedEndpoint
    intent: Create a managed endpoint for EMR Studio
    question: How do I connect EMR Studio to an EMR on EKS virtual cluster?
  - id: ListManagedEndpoints
    intent: List managed endpoints for an EMR on EKS virtual cluster
    question: Which managed endpoints connect EMR Studio to my EMR on EKS virtual cluster?
  - id: DeleteManagedEndpoint
    intent: Delete a managed endpoint
    question: How do I disconnect EMR Studio from an EMR on EKS virtual cluster?
  - id: DescribeManagedEndpoint
    intent: Describe a managed endpoint
    question: What state and type is a particular managed endpoint in?
  - id: GetSessionEndpoint
    intent: Get the session endpoint URL and token
    question: How do I connect a notebook client to an EMR on EKS session?
  phrasing_ops: 5
  slug: amazon-emr-endpoints-api
- baseURL: https://elasticmapreduce.amazonaws.com
  baseurl_source: declared
  description: The Emr Jobruns API from Amazon EMR — 4 operation(s) for emr jobruns.
  name: Amazon EMR Emr Jobruns API
  phrasing_intents:
  - id: CancelJobRun
    intent: Cancel a job run on a virtual cluster
    question: How do I stop a job run that's running on a virtual cluster?
  - id: DescribeJobRun
    intent: Get a job run's details
    question: How do I see the status and logs of a job run on EMR on EKS?
  - id: ListJobRuns
    intent: List job runs on a virtual cluster
    question: Which job runs have run on my EMR on EKS virtual cluster?
  - id: StartJobRun
    intent: Start a job run on a virtual cluster
    question: How do I submit a Spark job to EMR on EKS on a virtual cluster?
  - id: StartJobRun
    intent: Start a job run on an application
    question: How do I start a job run on an EMR Serverless application?
  - id: ListJobRuns
    intent: List job runs on an application
    question: What job runs have run on my EMR Serverless application?
  - id: GetJobRun
    intent: Get a job run's details
    question: How do I see the status of a job run on an EMR Serverless application?
  - id: CancelJobRun
    intent: Cancel a job run on an application
    question: How do I cancel a job run on an EMR Serverless application?
  phrasing_ops: 8
  slug: amazon-emr-jobruns-api
- baseURL: https://elasticmapreduce.amazonaws.com
  baseurl_source: declared
  description: The Emr Tags API from Amazon EMR — 1 operation(s) for emr tags.
  name: Amazon EMR Emr Tags API
  phrasing_intents:
  - id: AddTags
    intent: Add tags to an EMR resource
    question: How do I tag a cluster so I can track its cost?
  - id: RemoveTags
    intent: Remove tags from an EMR resource
    question: How do I remove a tag key from a cluster?
  - id: ListTagsForResource
    intent: List tags on an EMR resource
    question: Which tags are on a given cluster?
  - id: TagResource
    intent: Tag a resource with key-value pairs
    question: How do I tag an EMR on EKS cluster with a stack and owner?
  - id: UntagResource
    intent: Remove tags from an EMR resource
    question: How do I remove a tag from an EMR cluster or job flow?
  phrasing_ops: 5
  slug: amazon-emr-tags-api
- baseURL: https://elasticmapreduce.amazonaws.com
  baseurl_source: declared
  description: The Job Templates API from Amazon EMR — 2 operation(s) for job templates.
  name: Amazon EMR Job Templates API
  phrasing_intents:
  - id: CreateJobTemplate
    intent: Create an EMR job template
    question: How do I save a recurring StartJobRun request as a template?
  - id: ListJobTemplates
    intent: List EMR job templates
    question: Which EMR job templates have I saved for recurring Spark jobs?
  - id: DeleteJobTemplate
    intent: Delete an EMR job template
    question: How do I remove a job template I no longer run?
  - id: DescribeJobTemplate
    intent: Get an EMR job template
    question: What values does a specific job template hold for my recurring job runs?
  phrasing_ops: 4
  slug: amazon-emr-job-templates-api
- baseURL: https://elasticmapreduce.amazonaws.com
  baseurl_source: declared
  description: The Virtual Clusters API from Amazon EMR — 2 operation(s) for virtual clusters.
  name: Amazon EMR Virtual Clusters API
  phrasing_intents:
  - id: CreateVirtualCluster
    intent: Create an EMR on EKS virtual cluster
    question: How do I create a virtual cluster on EMR on EKS?
  - id: ListVirtualClusters
    intent: List EMR on EKS virtual clusters
    question: Which EMR on EKS virtual clusters exist in my account?
  - id: DeleteVirtualCluster
    intent: Delete an EMR on EKS virtual cluster
    question: How do I delete an EMR on EKS virtual cluster?
  - id: DescribeVirtualCluster
    intent: Describe an EMR on EKS virtual cluster
    question: What are the details of one EMR on EKS virtual cluster?
  - id: UpdateVirtualCluster
    intent: Update an EMR on EKS virtual cluster
    question: Can I change the scheduler configuration of an existing virtual cluster?
  phrasing_ops: 5
  slug: amazon-emr-virtual-clusters-api
arazzos:
- description: Create a cluster and queue processing steps to run as soon as it starts.
  name: Amazon EMR Launch a Cluster With Processing Steps
  slug: amazon-emr-run-cluster-with-steps-workflow
- description: Create an EMR cluster with the Hadoop and Hive applications installed.
  name: Amazon EMR Launch a Hadoop and Hive Cluster
  slug: amazon-emr-run-hadoop-hive-cluster-workflow
- description: Create an EMR cluster with the Apache HBase application installed.
  name: Amazon EMR Launch an HBase Cluster
  slug: amazon-emr-run-hbase-cluster-workflow
- description: Create an EMR cluster with the Presto application for interactive SQL.
  name: Amazon EMR Launch a Presto Query Cluster
  slug: amazon-emr-run-presto-query-cluster-workflow
- description: Create and start a new EMR cluster pre-configured to run Apache Spark.
  name: Amazon EMR Launch a Spark Cluster
  slug: amazon-emr-run-spark-cluster-workflow
- description: Launch a Spark cluster and queue an ETL processing step in one call.
  name: Amazon EMR Run a Spark ETL Job
  slug: amazon-emr-run-spark-etl-job-workflow
artifact_total: 151
collections:
- collection_type: postman
  name: Amazon EMR API
  slug: postman-amazon-emr
- collection_type: open
  name: Amazon EMR Clusters API
  slug: open-amazon-emr-clusters-api
- collection_type: open
  name: Amazon EMR API
  slug: open-amazon-emr
common:
- group: design
  href: https://artifacts.apis.io/amazon-emr/rules/amazon-emr-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-emr-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-emr/rules/amazon-emr-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-emr-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-emr/rules/amazon-emr-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-emr-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-emr/vocabulary/amazon-emr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-emr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-emr/data-model/amazon-emr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-emr-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-emr/cli/amazon-emr-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-emr-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-emr/conventions/amazon-emr-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-emr-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-emr/conventions/amazon-emr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-emr-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/emr/latest/ReleaseGuide/emr-standard-support.html
- group: design
  href: https://artifacts.apis.io/amazon-emr/lifecycle/amazon-emr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-emr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-emr/errors/amazon-emr-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-emr-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-emr/errors/amazon-emr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-emr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-emr/conformance/amazon-emr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-emr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-emr/llms/amazon-emr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-emr-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-emr/well-known/amazon-emr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-emr-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-emr/well-known/amazon-emr-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-emr-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-emr/well-known/amazon-emr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-emr-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-emr/hosts/amazon-emr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-emr-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-emr/vendors/amazon-emr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-emr-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-emr/packages/amazon-emr-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-emr-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-emr/packages/amazon-emr-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-emr-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: auth
  href: https://artifacts.apis.io/amazon-emr/authentication/amazon-emr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-emr-authentication.yml
- group: other
  href: https://artifacts.apis.io/amazon-emr/capabilities/amazon-emr-capability-edges.yml
  title: Amazon EMR Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-emr-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-emr/plans/amazon-emr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-emr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-emr/rate-limits/amazon-emr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-emr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-emr/finops/amazon-emr-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-emr-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/emr/
- group: agent
  href: https://artifacts.apis.io/amazon-emr/agentic-access/amazon-emr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-emr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-emr/security/amazon-emr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-emr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-emr/security/amazon-emr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-emr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-emr/security/amazon-emr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-emr-domain-security.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-emr/overview
- group: design
  href: https://artifacts.apis.io/amazon-emr/arazzo/amazon-emr-run-cluster-with-steps-workflow.yml
  title: Amazon EMR Launch a Cluster With Processing Steps
  type: Arazzo
  url: arazzo/amazon-emr-run-cluster-with-steps-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-emr/arazzo/amazon-emr-run-hadoop-hive-cluster-workflow.yml
  title: Amazon EMR Launch a Hadoop and Hive Cluster
  type: Arazzo
  url: arazzo/amazon-emr-run-hadoop-hive-cluster-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-emr/arazzo/amazon-emr-run-hbase-cluster-workflow.yml
  title: Amazon EMR Launch an HBase Cluster
  type: Arazzo
  url: arazzo/amazon-emr-run-hbase-cluster-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-emr/arazzo/amazon-emr-run-presto-query-cluster-workflow.yml
  title: Amazon EMR Launch a Presto Query Cluster
  type: Arazzo
  url: arazzo/amazon-emr-run-presto-query-cluster-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-emr/arazzo/amazon-emr-run-spark-cluster-workflow.yml
  title: Amazon EMR Launch a Spark Cluster
  type: Arazzo
  url: arazzo/amazon-emr-run-spark-cluster-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-emr/arazzo/amazon-emr-run-spark-etl-job-workflow.yml
  title: Amazon EMR Run a Spark ETL Job
  type: Arazzo
  url: arazzo/amazon-emr-run-spark-etl-job-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/emr/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/emr/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/emr/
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
  type: Support
  url: https://aws.amazon.com/support/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/emr/faqs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/emr
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://repost.aws/knowledge-center
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-emr/rules/amazon-emr-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-emr-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-emr/vocabulary/amazon-emr-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-emr-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-emr/terms/amazon-emr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-emr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-emr/compliance/amazon-emr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-emr-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-emr/data-license/amazon-emr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-emr-data-license.yml
created: '2024-01-15'
description: Amazon EMR is a cloud big data platform for running large-scale distributed data processing jobs, interactive SQL queries, and machine learning applications using open-source analytics frameworks such as Apache Spark, Apache Hive, Apache HBase, Apache Flink, Apache Hudi, and Presto.
examples:
- key_count: 9
  name: Amazon EMR Example
  slug: amazon-emr-example
features:
- description: Run Apache Spark jobs for large-scale data processing and machine learning
  name: Apache Spark Support
- description: Automatically adjust cluster size based on workload demand
  name: Auto Scaling
- description: Use EC2 Spot instances to reduce costs up to 90%
  name: Spot Instance Integration
- description: Run analytics without provisioning or managing clusters
  name: EMR Serverless
- description: Develop and debug jobs using EMR Studio Jupyter notebooks
  name: Studio Notebooks
finops:
- has_sources: true
  method: derived
  name: Amazon EMR Finops
  primary_unit: vcpu-hour
  service_category: ''
  slug: amazon-emr-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Use S3 as data lake storage for EMR clusters
  name: Amazon S3
- description: Integrate with Glue Data Catalog for metadata management
  name: AWS Glue
- description: Query data processed by EMR using Athena SQL
  name: Amazon Athena
- description: Hand off processed data to SageMaker for model training
  name: Amazon SageMaker
json_schemas:
- name: AddInstanceFleetInput
  property_count: 2
  slug: amazon-emr-add-instance-fleet-input
- name: AddInstanceFleetOutput
  property_count: 3
  slug: amazon-emr-add-instance-fleet-output
- name: AddInstanceGroupsInput
  property_count: 2
  slug: amazon-emr-add-instance-groups-input
- name: AddInstanceGroupsOutput
  property_count: 3
  slug: amazon-emr-add-instance-groups-output
- name: AddJobFlowStepsInput
  property_count: 3
  slug: amazon-emr-add-job-flow-steps-input
- name: CancelStepsInput
  property_count: 3
  slug: amazon-emr-cancel-steps-input
- name: CancelStepsOutput
  property_count: 1
  slug: amazon-emr-cancel-steps-output
- name: CreateApplicationRequest
  property_count: 20
  slug: amazon-emr-create-application-request
- name: CreateApplicationResponse
  property_count: 3
  slug: amazon-emr-create-application-response
- name: CreateJobTemplateRequest
  property_count: 5
  slug: amazon-emr-create-job-template-request
- name: CreateJobTemplateResponse
  property_count: 4
  slug: amazon-emr-create-job-template-response
- name: CreateManagedEndpointRequest
  property_count: 10
  slug: amazon-emr-create-managed-endpoint-request
- name: CreateManagedEndpointResponse
  property_count: 4
  slug: amazon-emr-create-managed-endpoint-response
- name: CreateSecurityConfigurationInput
  property_count: 2
  slug: amazon-emr-create-security-configuration-input
- name: CreateSecurityConfigurationRequest
  property_count: 5
  slug: amazon-emr-create-security-configuration-request
- name: CreateStudioInput
  property_count: 17
  slug: amazon-emr-create-studio-input
- name: CreateStudioOutput
  property_count: 2
  slug: amazon-emr-create-studio-output
- name: CreateStudioSessionMappingInput
  property_count: 5
  slug: amazon-emr-create-studio-session-mapping-input
- name: CreateVirtualClusterRequest
  property_count: 7
  slug: amazon-emr-create-virtual-cluster-request
- name: CreateVirtualClusterResponse
  property_count: 3
  slug: amazon-emr-create-virtual-cluster-response
- name: DeleteJobTemplateRequest
  property_count: 1
  slug: amazon-emr-delete-job-template-request
- name: DeleteManagedEndpointRequest
  property_count: 2
  slug: amazon-emr-delete-managed-endpoint-request
- name: DeleteStudioInput
  property_count: 1
  slug: amazon-emr-delete-studio-input
- name: DescribeJobTemplateRequest
  property_count: 1
  slug: amazon-emr-describe-job-template-request
- name: DescribeManagedEndpointRequest
  property_count: 2
  slug: amazon-emr-describe-managed-endpoint-request
- name: DescribeNotebookExecutionInput
  property_count: 1
  slug: amazon-emr-describe-notebook-execution-input
- name: DescribeReleaseLabelOutput
  property_count: 4
  slug: amazon-emr-describe-release-label-output
- name: DescribeSecurityConfigurationOutput
  property_count: 3
  slug: amazon-emr-describe-security-configuration-output
- name: DescribeStepInput
  property_count: 2
  slug: amazon-emr-describe-step-input
- name: DescribeStepOutput
  property_count: 1
  slug: amazon-emr-describe-step-output
- name: DescribeVirtualClusterRequest
  property_count: 1
  slug: amazon-emr-describe-virtual-cluster-request
- name: EmrServerlessCancelJobRunRequest
  property_count: 3
  slug: amazon-emr-emr-serverless-cancel-job-run-request
- name: EmrServerlessListJobRunsRequest
  property_count: 7
  slug: amazon-emr-emr-serverless-list-job-runs-request
- name: EmrServerlessStartJobRunRequest
  property_count: 11
  slug: amazon-emr-emr-serverless-start-job-run-request
- name: GetApplicationRequest
  property_count: 1
  slug: amazon-emr-get-application-request
- name: GetAutoTerminationPolicyInput
  property_count: 1
  slug: amazon-emr-get-auto-termination-policy-input
- name: GetAutoTerminationPolicyOutput
  property_count: 1
  slug: amazon-emr-get-auto-termination-policy-output
- name: GetJobRunRequest
  property_count: 3
  slug: amazon-emr-get-job-run-request
- name: GetManagedEndpointSessionCredentialsRequest
  property_count: 7
  slug: amazon-emr-get-managed-endpoint-session-credentials-request
- name: GetManagedScalingPolicyInput
  property_count: 1
  slug: amazon-emr-get-managed-scaling-policy-input
- name: GetManagedScalingPolicyOutput
  property_count: 1
  slug: amazon-emr-get-managed-scaling-policy-output
- name: GetOnClusterAppUIPresignedURLInput
  property_count: 5
  slug: amazon-emr-get-on-cluster-app-uipresigned-urlinput
- name: ListApplicationsRequest
  property_count: 3
  slug: amazon-emr-list-applications-request
- name: ListApplicationsResponse
  property_count: 2
  slug: amazon-emr-list-applications-response
- name: ListInstanceFleetsInput
  property_count: 2
  slug: amazon-emr-list-instance-fleets-input
- name: ListInstanceFleetsOutput
  property_count: 2
  slug: amazon-emr-list-instance-fleets-output
- name: ListInstanceGroupsInput
  property_count: 2
  slug: amazon-emr-list-instance-groups-input
- name: ListInstanceGroupsOutput
  property_count: 2
  slug: amazon-emr-list-instance-groups-output
- name: ListInstancesInput
  property_count: 7
  slug: amazon-emr-list-instances-input
- name: ListJobRunsRequest
  property_count: 7
  slug: amazon-emr-list-job-runs-request
- name: ListJobTemplatesRequest
  property_count: 4
  slug: amazon-emr-list-job-templates-request
- name: ListJobTemplatesResponse
  property_count: 2
  slug: amazon-emr-list-job-templates-response
- name: ListManagedEndpointsRequest
  property_count: 7
  slug: amazon-emr-list-managed-endpoints-request
- name: ListManagedEndpointsResponse
  property_count: 2
  slug: amazon-emr-list-managed-endpoints-response
- name: ListNotebookExecutionsInput
  property_count: 6
  slug: amazon-emr-list-notebook-executions-input
- name: ListNotebookExecutionsOutput
  property_count: 2
  slug: amazon-emr-list-notebook-executions-output
- name: ListSecurityConfigurationsOutput
  property_count: 2
  slug: amazon-emr-list-security-configurations-output
- name: ListSecurityConfigurationsRequest
  property_count: 4
  slug: amazon-emr-list-security-configurations-request
- name: ListSecurityConfigurationsResponse
  property_count: 2
  slug: amazon-emr-list-security-configurations-response
- name: ListSessionsInput
  property_count: 4
  slug: amazon-emr-list-sessions-input
- name: ListSessionsRequest
  property_count: 6
  slug: amazon-emr-list-sessions-request
- name: ListSessionsResponse
  property_count: 2
  slug: amazon-emr-list-sessions-response
- name: ListStepsInput
  property_count: 4
  slug: amazon-emr-list-steps-input
- name: ListStepsOutput
  property_count: 2
  slug: amazon-emr-list-steps-output
- name: ListStudiosInput
  property_count: 1
  slug: amazon-emr-list-studios-input
- name: ListStudiosOutput
  property_count: 2
  slug: amazon-emr-list-studios-output
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-emr-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-emr-list-tags-for-resource-response
- name: ListVirtualClustersRequest
  property_count: 8
  slug: amazon-emr-list-virtual-clusters-request
- name: ListVirtualClustersResponse
  property_count: 2
  slug: amazon-emr-list-virtual-clusters-response
- name: ModifyInstanceFleetInput
  property_count: 2
  slug: amazon-emr-modify-instance-fleet-input
- name: ModifyInstanceGroupsInput
  property_count: 2
  slug: amazon-emr-modify-instance-groups-input
- name: PutAutoTerminationPolicyInput
  property_count: 2
  slug: amazon-emr-put-auto-termination-policy-input
- name: PutAutoTerminationPolicyOutput
  property_count: 0
  slug: amazon-emr-put-auto-termination-policy-output
- name: PutManagedScalingPolicyInput
  property_count: 2
  slug: amazon-emr-put-managed-scaling-policy-input
- name: PutManagedScalingPolicyOutput
  property_count: 0
  slug: amazon-emr-put-managed-scaling-policy-output
- name: RemoveAutoTerminationPolicyInput
  property_count: 1
  slug: amazon-emr-remove-auto-termination-policy-input
- name: RemoveAutoTerminationPolicyOutput
  property_count: 0
  slug: amazon-emr-remove-auto-termination-policy-output
- name: RemoveManagedScalingPolicyInput
  property_count: 1
  slug: amazon-emr-remove-managed-scaling-policy-input
- name: RemoveManagedScalingPolicyOutput
  property_count: 0
  slug: amazon-emr-remove-managed-scaling-policy-output
- name: RunJobFlowInput
  property_count: 35
  slug: amazon-emr-run-job-flow-input
- name: Amazon EMR Cluster
  property_count: 9
  slug: amazon-emr
- name: StartJobRunRequest
  property_count: 11
  slug: amazon-emr-start-job-run-request
- name: StartNotebookExecutionInput
  property_count: 12
  slug: amazon-emr-start-notebook-execution-input
- name: StartNotebookExecutionOutput
  property_count: 1
  slug: amazon-emr-start-notebook-execution-output
- name: StartSessionInput
  property_count: 8
  slug: amazon-emr-start-session-input
- name: StartSessionOutput
  property_count: 5
  slug: amazon-emr-start-session-output
- name: StartSessionRequest
  property_count: 7
  slug: amazon-emr-start-session-request
- name: StopNotebookExecutionInput
  property_count: 1
  slug: amazon-emr-stop-notebook-execution-input
- name: TagResourceRequest
  property_count: 2
  slug: amazon-emr-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-emr-tag-resource-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-emr-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-emr-untag-resource-response
- name: UpdateApplicationRequest
  property_count: 18
  slug: amazon-emr-update-application-request
- name: UpdateStudioInput
  property_count: 6
  slug: amazon-emr-update-studio-input
- name: UpdateStudioSessionMappingInput
  property_count: 5
  slug: amazon-emr-update-studio-session-mapping-input
- name: UpdateVirtualClusterRequest
  property_count: 3
  slug: amazon-emr-update-virtual-cluster-request
json_structures:
- name: Amazon EMR Structure
  property_count: 9
  slug: amazon-emr-structure
jsonld:
- class_count: 0
  name: Amazon Emr Context
  property_count: 2
  slug: amazon-emr-context
layout: provider
modified: '2026-09-16'
name: Amazon EMR
nav: Providers
network: true
overview: 'Amazon EMR is listed with 18 APIs on the [APIs.io](https://apis.io/) network, including Clusters API, Emr Auto Termination Policy API, Emr Instance Fleet API, and 15 more. Tagged areas include Amazon Web Services, Analytics, Apache Spark, Big Data, and Data Processing.


  The Amazon EMR catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon EMR''s developer surface includes CLI, getting-started guide, authentication, developer portal, documentation, engineering blog, developer console, and 57 more developer resources.'
plans:
- name: Amazon EMR Plans Pricing
  plan_count: 6
  slug: amazon-emr-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Amazon EMR Rate Limits
  slug: amazon-emr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon EMR — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-emr-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon EMR API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 2
  slug: amazon-emr-rules
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Amazon EMR API Rules
  rule_count: 21
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 10
  slug: amazon-emr-spectral-rules
score:
  band: exemplar
  composite: 74.3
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
    base: 71.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.26
  coverage:
    artifact_dirs: 45
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 76.2
    developer_ergonomics: 80.2
    discoverability: 91.1
    operational_transparency: 42.9
  previous_composite: 74.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: derived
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
screenshot: https://apis.io/screenshots/amazon-emr/amazon-emr-2026-06-20T171642.png
security:
- kind: authentication
  name: Amazon EMR Authentication
  slug: amazon-emr-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon EMR Domain Security
  slug: amazon-emr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon EMR Vulnerability Disclosure
  slug: amazon-emr-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon EMR Trust Center
  slug: amazon-emr-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-emr
tags:
- Amazon Web Services
- Analytics
- Apache Spark
- Big Data
- Data Processing
- Hadoop
use_cases:
- description: Extract, transform, and load large datasets across data lakes and warehouses
  name: ETL Data Processing
- description: Train machine learning models on large datasets using Spark MLlib
  name: Machine Learning
- description: Process and analyze application logs at petabyte scale
  name: Log Analytics
- description: Run Monte Carlo simulations and risk models on large datasets
  name: Financial Risk Analysis
website: https://aws.amazon.com/emr/
---
