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
    openapi_examples: partial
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
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 310
  human_in_the_loop: 22
  name: Amazon SageMaker Agentic Access
  operation_count: 409
  slug: amazon-sagemaker-agentic-access
  summary_line: 409 operations · 310 acting · 22 human-in-the-loop
api_count: 82
apis:
- description: The Amazon SageMaker AI runtime API for invoking deployed model endpoints to get real-time inference predictions.
  name: Amazon SageMaker Runtime API
  slug: amazon-sagemaker-runtime-api
- description: Data plane API operations for the Amazon SageMaker Feature Store supporting put, delete, and retrieve operations for ML features.
  name: Amazon SageMaker Feature Store Runtime API
  slug: amazon-sagemaker-feature-store-runtime-api
- description: Data plane API operations for Amazon SageMaker Metrics for putting and retrieving metrics related to training runs.
  name: Amazon SageMaker Metrics Service API
  slug: amazon-sagemaker-metrics-service-api
- description: APIs for creating and managing Amazon SageMaker geospatial capabilities including earth observation jobs and vector enrichment jobs.
  name: Amazon SageMaker Geospatial API
  slug: amazon-sagemaker-geospatial-api
- description: SageMaker Edge Manager dataplane service for communicating with active edge agents running ML models on edge devices.
  name: Amazon SageMaker Edge Manager API
  slug: amazon-sagemaker-edge-manager-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing SageMaker endpoints.
  name: Amazon SageMaker Endpoints API
  phrasing_intents:
  - id: CreateEndpoint
    intent: Deploy a model to a live hosting endpoint
    question: How do I put a trained model behind a live SageMaker endpoint for real-time predictions?
  - id: DescribeEndpoint
    intent: Check the details and status of one endpoint
    question: Is my inference endpoint finished provisioning and ready to take traffic?
  - id: ListEndpoints
    intent: List hosting endpoints in the account
    question: Which inference endpoints do I have running in my account right now?
  - id: CreateEndpointConfig
    intent: Define instances and model variants for hosting
    question: How do I choose the instance types and model variants an endpoint will deploy?
  phrasing_ops: 4
  slug: amazon-sagemaker-endpoints-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing SageMaker models.
  name: Amazon SageMaker Models API
  phrasing_intents:
  - id: CreateModel
    intent: Register a model with its inference container
    question: How do I register my model artifacts and inference code so SageMaker can host them?
  - id: DescribeModel
    intent: Look up one registered model
    question: What container image and execution role is a given model set up with?
  - id: ListModels
    intent: List registered models
    question: Which models have I registered in SageMaker so far?
  phrasing_ops: 3
  slug: amazon-sagemaker-models-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing SageMaker notebook instances.
  name: Amazon SageMaker Notebook Instances API
  phrasing_intents:
  - id: CreateNotebookInstance
    intent: Launch a Jupyter notebook instance
    question: How do I spin up a hosted Jupyter notebook in SageMaker for exploring data?
  - id: DescribeNotebookInstance
    intent: Get the status and settings of one notebook
    question: Is my Jupyter notebook instance running or stopped right now?
  - id: ListNotebookInstances
    intent: List notebook instances in the account
    question: Which Jupyter notebook instances exist in my account?
  phrasing_ops: 3
  slug: amazon-sagemaker-notebook-instances-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing SageMaker training jobs.
  name: Amazon SageMaker Training Jobs API
  phrasing_intents:
  - id: CreateTrainingJob
    intent: Start a model training job
    question: How do I kick off training a model on my own data in SageMaker?
  - id: DescribeTrainingJob
    intent: Check the progress of one training job
    question: Has my training job finished, and did it succeed or fail?
  - id: ListTrainingJobs
    intent: List training jobs
    question: Which training jobs have I run recently?
  phrasing_ops: 3
  slug: amazon-sagemaker-training-jobs-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Action API from Amazon SageMaker — 5 operation(s) for sagemaker action.
  name: Amazon SageMaker Sagemaker Action API
  phrasing_intents:
  - id: CreateAction
    intent: Create a lineage tracking action
    question: How do I record a model deployment as an action in SageMaker lineage tracking?
  - id: DeleteAction
    intent: Delete a lineage tracking action
    question: How do I remove an action from SageMaker lineage tracking?
  - id: DescribeAction
    intent: Describe a lineage tracking action
    question: What type and status is a given action?
  - id: ListActions
    intent: List lineage tracking actions
    question: Which actions have I recorded in SageMaker lineage tracking?
  - id: UpdateAction
    intent: Update a lineage tracking action
    question: How do I change the status of an action?
  phrasing_ops: 5
  slug: amazon-sagemaker-action-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Ai Benchmark Job API from Amazon SageMaker — 5 operation(s) for sagemaker ai benchmark job.
  name: Amazon SageMaker Sagemaker Ai Benchmark Job API
  phrasing_intents:
  - id: CreateAIBenchmarkJob
    intent: Run a performance benchmark on an inference endpoint
    question: How do I measure latency and throughput of my generative AI endpoint?
  - id: DeleteAIBenchmarkJob
    intent: Delete an AI benchmark job
    question: How do I remove an AI benchmark job I no longer need?
  - id: DescribeAIBenchmarkJob
    intent: Get the status and timing of an AI benchmark job
    question: Has my AI benchmark finished, and what were its latency and throughput numbers?
  - id: ListAIBenchmarkJobs
    intent: List AI benchmark jobs
    question: Which AI benchmark jobs have I run?
  - id: StopAIBenchmarkJob
    intent: Stop a running AI benchmark job
    question: How do I stop a benchmark job that is still running?
  phrasing_ops: 5
  slug: amazon-sagemaker-ai-benchmark-job-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Ai Recommendation Job API from Amazon SageMaker — 5 operation(s) for sagemaker ai recommendation job.
  name: Amazon SageMaker Sagemaker Ai Recommendation Job API
  phrasing_intents:
  - id: CreateAIRecommendationJob
    intent: Generate inference optimization recommendations
    question: How do I get SageMaker to recommend instance types and model optimizations for my GenAI model?
  - id: DeleteAIRecommendationJob
    intent: Delete an AI recommendation job
    question: How do I delete an AI recommendation job I no longer need?
  - id: DescribeAIRecommendationJob
    intent: Get details of an AI recommendation job
    question: What instance types and model optimizations did a recommendation job suggest?
  - id: ListAIRecommendationJobs
    intent: List AI recommendation jobs
    question: Which AI recommendation jobs have I run?
  - id: StopAIRecommendationJob
    intent: Stop a running AI recommendation job
    question: How do I stop a recommendation job that is still running?
  phrasing_ops: 5
  slug: amazon-sagemaker-ai-recommendation-job-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Ai Workload Config API from Amazon SageMaker — 4 operation(s) for sagemaker ai workload config.
  name: Amazon SageMaker Sagemaker Ai Workload Config API
  phrasing_intents:
  - id: CreateAIWorkloadConfig
    intent: Create an AI workload configuration
    question: How do I define a reusable benchmark config for generative AI inference testing?
  - id: DeleteAIWorkloadConfig
    intent: Delete an AI workload configuration
    question: How do I delete an AI workload config I no longer use?
  - id: DescribeAIWorkloadConfig
    intent: Describe an AI workload configuration
    question: What dataset and benchmark tool settings does a benchmark config use?
  - id: ListAIWorkloadConfigs
    intent: List AI workload configurations
    question: Which AI workload configs exist in my account?
  phrasing_ops: 4
  slug: amazon-sagemaker-ai-workload-config-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Algorithm API from Amazon SageMaker — 4 operation(s) for sagemaker algorithm.
  name: Amazon SageMaker Sagemaker Algorithm API
  phrasing_intents:
  - id: CreateAlgorithm
    intent: Create a machine learning algorithm
    question: How do I register a custom machine learning algorithm for SageMaker?
  - id: DeleteAlgorithm
    intent: Delete a machine learning algorithm
    question: How do I remove an algorithm I no longer use?
  - id: DescribeAlgorithm
    intent: Describe a machine learning algorithm
    question: What training and inference settings does a registered algorithm have?
  - id: ListAlgorithms
    intent: List machine learning algorithms
    question: Which machine learning algorithms have I created?
  phrasing_ops: 4
  slug: amazon-sagemaker-algorithm-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker App API from Amazon SageMaker — 4 operation(s) for sagemaker app.
  name: Amazon SageMaker Sagemaker App API
  phrasing_intents:
  - id: CreateApp
    intent: Create a SageMaker app
    question: How do I launch a Jupyter notebook app for a user profile?
  - id: DeleteApp
    intent: Stop and delete a SageMaker app
    question: How do I stop and delete a Jupyter notebook app?
  - id: DescribeApp
    intent: Describe a SageMaker app
    question: What type and status is a particular app?
  - id: ListApps
    intent: List SageMaker Apps in a domain
    question: Which JupyterLab and kernel gateway apps exist in my SageMaker domain?
  phrasing_ops: 4
  slug: amazon-sagemaker-app-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker App Image Config API from Amazon SageMaker — 5 operation(s) for sagemaker app image config.
  name: Amazon SageMaker Sagemaker App Image Config API
  phrasing_intents:
  - id: CreateAppImageConfig
    intent: Create an app image config
    question: How do I configure a SageMaker image for JupyterLab or Code Editor apps?
  - id: DeleteAppImageConfig
    intent: Delete an app image config
    question: How do I remove an app image config I no longer use?
  - id: DescribeAppImageConfig
    intent: Describe an app image config
    question: What storage and kernels does a given app image config use?
  - id: ListAppImageConfigs
    intent: List app image configs
    question: Which app image configs exist in my account?
  - id: UpdateAppImageConfig
    intent: Update an app image config
    question: How do I change the kernels in an existing app image config?
  phrasing_ops: 5
  slug: amazon-sagemaker-app-image-config-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Artifact API from Amazon SageMaker — 5 operation(s) for sagemaker artifact.
  name: Amazon SageMaker Sagemaker Artifact API
  phrasing_intents:
  - id: CreateArtifact
    intent: Create an artifact
    question: How do I register a dataset or image as an artifact?
  - id: DeleteArtifact
    intent: Delete an artifact
    question: How do I delete an artifact?
  - id: DescribeArtifact
    intent: Describe an artifact
    question: What type and properties does an artifact have?
  - id: ListArtifacts
    intent: List artifacts
    question: Which artifacts exist in my account?
  - id: UpdateArtifact
    intent: Update an artifact
    question: How do I rename an artifact?
  phrasing_ops: 5
  slug: amazon-sagemaker-artifact-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Association API from Amazon SageMaker — 3 operation(s) for sagemaker association.
  name: Amazon SageMaker Sagemaker Association API
  phrasing_intents:
  - id: AddAssociation
    intent: Create a lineage association between resources
    question: How do I track which model trained on a dataset by creating an association?
  - id: DeleteAssociation
    intent: Remove a lineage association
    question: How do I unlink a source from a destination I associated by mistake?
  - id: ListAssociations
    intent: List lineage associations
    question: Which resources are associated with a given model or dataset?
  phrasing_ops: 3
  slug: amazon-sagemaker-association-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Auto Ml Job API from Amazon SageMaker — 4 operation(s) for sagemaker auto ml job.
  name: Amazon SageMaker Sagemaker Auto Ml Job API
  phrasing_intents:
  - id: CreateAutoMLJob
    intent: Start an AutoML job
    question: How do I kick off an automated machine learning job to find the best model for my data?
  - id: DescribeAutoMLJob
    intent: Get an AutoML job's status
    question: Has my AutoML job finished, and what was its best model?
  - id: ListAutoMLJobs
    intent: List AutoML jobs
    question: Which AutoML jobs have I created?
  - id: StopAutoMLJob
    intent: Stop an AutoML job
    question: How do I stop an AutoML job that's running too long?
  phrasing_ops: 4
  slug: amazon-sagemaker-auto-ml-job-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Cluster API from Amazon SageMaker — 5 operation(s) for sagemaker cluster.
  name: Amazon SageMaker Sagemaker Cluster API
  phrasing_intents:
  - id: CreateCluster
    intent: Create a SageMaker HyperPod cluster
    question: How do I create a persistent cluster for training large language models?
  - id: DeleteCluster
    intent: Delete a SageMaker HyperPod cluster
    question: How do I tear down a SageMaker HyperPod cluster?
  - id: DescribeCluster
    intent: Describe a SageMaker HyperPod cluster
    question: What instance groups and status does my cluster have?
  - id: ListClusters
    intent: List SageMaker HyperPod clusters
    question: Which SageMaker HyperPod clusters exist?
  - id: UpdateCluster
    intent: Update a SageMaker HyperPod cluster
    question: How do I add instance groups to an existing cluster?
  phrasing_ops: 5
  slug: amazon-sagemaker-cluster-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Cluster Node API from Amazon SageMaker — 4 operation(s) for sagemaker cluster node.
  name: Amazon SageMaker Sagemaker Cluster Node API
  phrasing_intents:
  - id: BatchAddClusterNodes
    intent: Add nodes to a HyperPod cluster
    question: How do I scale up a SageMaker HyperPod cluster by adding nodes to instance groups?
  - id: BatchDeleteClusterNodes
    intent: Delete specific nodes from a HyperPod cluster
    question: How do I remove specific nodes from a SageMaker HyperPod cluster?
  - id: DescribeClusterNode
    intent: Describe a node in a HyperPod cluster
    question: What is the status of a specific node in my SageMaker HyperPod cluster?
  - id: ListClusterNodes
    intent: List nodes in a HyperPod cluster
    question: Which nodes are in my SageMaker HyperPod cluster?
  phrasing_ops: 4
  slug: amazon-sagemaker-cluster-node-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Cluster Scheduler Config API from Amazon SageMaker — 5 operation(s) for sagemaker cluster scheduler config.
  name: Amazon SageMaker Sagemaker Cluster Scheduler Config API
  phrasing_intents:
  - id: CreateClusterSchedulerConfig
    intent: Create a cluster scheduler policy
    question: How do I set up fair-share compute allocation for my SageMaker HyperPod cluster?
  - id: DeleteClusterSchedulerConfig
    intent: Delete a cluster scheduler policy
    question: How do I remove a cluster scheduler policy?
  - id: DescribeClusterSchedulerConfig
    intent: Describe a cluster scheduler policy
    question: What scheduler config does a cluster policy use?
  - id: ListClusterSchedulerConfigs
    intent: List cluster scheduler policies
    question: Which cluster scheduler policies exist on my cluster?
  - id: UpdateClusterSchedulerConfig
    intent: Update a cluster scheduler policy
    question: How do I change the scheduler config of an existing cluster policy?
  phrasing_ops: 5
  slug: amazon-sagemaker-cluster-scheduler-config-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Code Repository API from Amazon SageMaker — 5 operation(s) for sagemaker code repository.
  name: Amazon SageMaker Sagemaker Code Repository API
  phrasing_intents:
  - id: CreateCodeRepository
    intent: Create a Git code repository
    question: How do I create a Git repository for my SageMaker notebook instances?
  - id: DeleteCodeRepository
    intent: Delete a Git code repository
    question: How do I delete a Git repository I no longer use?
  - id: DescribeCodeRepository
    intent: Describe a Git code repository
    question: What Git config does a code repository use?
  - id: ListCodeRepositories
    intent: List Git code repositories
    question: Which Git repositories exist in my SageMaker account?
  - id: UpdateCodeRepository
    intent: Update a Git code repository
    question: How do I change the Git config of an existing repository?
  phrasing_ops: 5
  slug: amazon-sagemaker-code-repository-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Compilation Job API from Amazon SageMaker — 5 operation(s) for sagemaker compilation job.
  name: Amazon SageMaker Sagemaker Compilation Job API
  phrasing_intents:
  - id: CreateCompilationJob
    intent: Compile a model for deployment
    question: How do I compile a model so it can run on edge devices?
  - id: DeleteCompilationJob
    intent: Delete a model compilation job
    question: Can I delete a compilation job that is still in progress?
  - id: DescribeCompilationJob
    intent: Get a model compilation job
    question: Did my model compilation job succeed or fail?
  - id: ListCompilationJobs
    intent: List model compilation jobs
    question: Which model compilation jobs have failed recently?
  - id: StopCompilationJob
    intent: Stop a model compilation job
    question: How do I stop a model compilation job that is taking too long?
  phrasing_ops: 5
  slug: amazon-sagemaker-compilation-job-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Compute Quota API from Amazon SageMaker — 5 operation(s) for sagemaker compute quota.
  name: Amazon SageMaker Sagemaker Compute Quota API
  phrasing_intents:
  - id: CreateComputeQuota
    intent: Create a compute allocation definition
    question: How do I define how compute is shared and borrowed for a cluster?
  - id: DeleteComputeQuota
    intent: Delete a compute allocation definition
    question: How do I remove a compute allocation from a cluster?
  - id: DescribeComputeQuota
    intent: Describe a compute allocation definition
    question: What config and target does a compute allocation have?
  - id: ListComputeQuotas
    intent: List compute allocation definitions
    question: Which compute allocations exist on my cluster?
  - id: UpdateComputeQuota
    intent: Update a compute allocation definition
    question: How do I change the config of an existing compute allocation?
  phrasing_ops: 5
  slug: amazon-sagemaker-compute-quota-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Context API from Amazon SageMaker — 5 operation(s) for sagemaker context.
  name: Amazon SageMaker Sagemaker Context API
  phrasing_intents:
  - id: CreateContext
    intent: Create a lineage context
    question: How do I group related tracking entities into a context?
  - id: DeleteContext
    intent: Delete a SageMaker context
    question: Can I delete a context I no longer use?
  - id: DescribeContext
    intent: Describe a lineage context
    question: What type and source does a context have?
  - id: ListContexts
    intent: List lineage contexts
    question: Which contexts do I have in SageMaker?
  - id: UpdateContext
    intent: Update a lineage context
    question: How do I change the description of an existing context?
  phrasing_ops: 5
  slug: amazon-sagemaker-context-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Data Quality Job Definition API from Amazon SageMaker — 4 operation(s) for sagemaker data quality job definition.
  name: Amazon SageMaker Sagemaker Data Quality Job Definition API
  phrasing_intents:
  - id: CreateDataQualityJobDefinition
    intent: Create a data quality monitoring job definition
    question: How do I set up a job that monitors data quality drift?
  - id: DeleteDataQualityJobDefinition
    intent: Delete a data quality job definition
    question: How do I remove a data quality monitoring job definition?
  - id: DescribeDataQualityJobDefinition
    intent: Describe a data quality job definition
    question: What inputs, outputs and role does a data quality job definition use?
  - id: ListDataQualityJobDefinitions
    intent: List data quality job definitions
    question: Which data quality monitoring job definitions exist in my account?
  phrasing_ops: 4
  slug: amazon-sagemaker-data-quality-job-definition-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Device API from Amazon SageMaker — 5 operation(s) for sagemaker device.
  name: Amazon SageMaker Sagemaker Device API
  phrasing_intents:
  - id: DeregisterDevices
    intent: Deregister SageMaker Edge devices
    question: How do I de-register devices from a SageMaker Edge Manager fleet?
  - id: DescribeDevice
    intent: Describe a SageMaker Edge device
    question: What is the status of a specific SageMaker Edge device?
  - id: ListDevices
    intent: List devices in a SageMaker Edge fleet
    question: Which SageMaker Edge devices are in a fleet?
  - id: RegisterDevices
    intent: Register devices with SageMaker Edge Manager
    question: How do I register new devices to a SageMaker Edge Manager fleet?
  - id: UpdateDevices
    intent: Update devices in a SageMaker Edge fleet
    question: How do I update the configuration of devices already in a fleet?
  phrasing_ops: 5
  slug: amazon-sagemaker-device-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Device Fleet API from Amazon SageMaker — 5 operation(s) for sagemaker device fleet.
  name: Amazon SageMaker Sagemaker Device Fleet API
  phrasing_intents:
  - id: CreateDeviceFleet
    intent: Create a fleet of edge devices
    question: How do I create a fleet of edge devices for SageMaker Edge Manager?
  - id: DeleteDeviceFleet
    intent: Delete a device fleet
    question: How do I delete a fleet of edge devices?
  - id: DescribeDeviceFleet
    intent: Describe a device fleet
    question: What is the role and output configuration of a device fleet?
  - id: ListDeviceFleets
    intent: List device fleets
    question: Which fleets of edge devices exist in my account?
  - id: UpdateDeviceFleet
    intent: Update a device fleet
    question: How do I change the role or output config of an existing fleet?
  phrasing_ops: 5
  slug: amazon-sagemaker-device-fleet-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Domain API from Amazon SageMaker — 5 operation(s) for sagemaker domain.
  name: Amazon SageMaker Sagemaker Domain API
  phrasing_intents:
  - id: CreateDomain
    intent: Create a SageMaker Domain
    question: How do I create a SageMaker Domain with a home EFS volume for my team?
  - id: DeleteDomain
    intent: Delete a SageMaker Domain
    question: How do I delete a SageMaker Domain so users lose access to their EFS data?
  - id: DescribeDomain
    intent: Describe a SageMaker Domain
    question: What are the settings of a SageMaker Domain?
  - id: ListDomains
    intent: List SageMaker Domains
    question: Which SageMaker Domains exist in my account?
  - id: UpdateDomain
    intent: Update a SageMaker Domain's default settings
    question: How do I change the default user settings for new profiles in a domain?
  phrasing_ops: 5
  slug: amazon-sagemaker-domain-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Edge Deployment Plan API from Amazon SageMaker — 4 operation(s) for sagemaker edge deployment plan.
  name: Amazon SageMaker Sagemaker Edge Deployment Plan API
  phrasing_intents:
  - id: CreateEdgeDeploymentPlan
    intent: Create an edge deployment plan
    question: How do I deploy a model to a fleet of edge devices in stages?
  - id: DeleteEdgeDeploymentPlan
    intent: Delete an edge deployment plan
    question: Can I delete an edge deployment plan that still has active stages?
  - id: DescribeEdgeDeploymentPlan
    intent: Describe an edge deployment plan
    question: What is the deployment status of each stage in my edge plan?
  - id: ListEdgeDeploymentPlans
    intent: List edge deployment plans
    question: Which edge deployment plans exist for my device fleets?
  phrasing_ops: 4
  slug: amazon-sagemaker-edge-deployment-plan-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Edge Deployment Stage API from Amazon SageMaker — 4 operation(s) for sagemaker edge deployment stage.
  name: Amazon SageMaker Sagemaker Edge Deployment Stage API
  phrasing_intents:
  - id: CreateEdgeDeploymentStage
    intent: Add a stage to an edge deployment plan
    question: How do I add a new stage to an existing SageMaker Edge deployment plan?
  - id: DeleteEdgeDeploymentStage
    intent: Delete an inactive stage from an edge plan
    question: Can I delete a stage from an edge deployment plan?
  - id: StartEdgeDeploymentStage
    intent: Start a stage in an edge deployment plan
    question: How do I start a stage in an edge deployment plan?
  - id: StopEdgeDeploymentStage
    intent: Stop a stage in an edge deployment plan
    question: How do I stop a stage in an edge deployment plan?
  phrasing_ops: 4
  slug: amazon-sagemaker-edge-deployment-stage-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Edge Packaging Job API from Amazon SageMaker — 4 operation(s) for sagemaker edge packaging job.
  name: Amazon SageMaker Sagemaker Edge Packaging Job API
  phrasing_intents:
  - id: CreateEdgePackagingJob
    intent: Package a model for edge devices
    question: How do I package a SageMaker model for deployment on edge devices?
  - id: DescribeEdgePackagingJob
    intent: Describe an edge packaging job
    question: What is the status of my edge packaging job?
  - id: ListEdgePackagingJobs
    intent: List edge packaging jobs
    question: Which models have I packaged for edge devices?
  - id: StopEdgePackagingJob
    intent: Stop an edge packaging job
    question: How do I cancel a model packaging job that is still running?
  phrasing_ops: 4
  slug: amazon-sagemaker-edge-packaging-job-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Endpoint Config API from Amazon SageMaker — 4 operation(s) for sagemaker endpoint config.
  name: Amazon SageMaker Sagemaker Endpoint Config API
  phrasing_intents:
  - id: CreateEndpointConfig
    intent: Create an endpoint configuration
    question: How do I configure an endpoint for hosting my trained model?
  - id: DeleteEndpointConfig
    intent: Delete an endpoint configuration
    question: How do I delete an endpoint config I no longer use?
  - id: DescribeEndpointConfig
    intent: Describe an endpoint configuration
    question: What variants and resources does a given endpoint config define?
  - id: ListEndpointConfigs
    intent: List endpoint configurations
    question: Which endpoint configurations have I created?
  phrasing_ops: 4
  slug: amazon-sagemaker-endpoint-config-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Experiment API from Amazon SageMaker — 5 operation(s) for sagemaker experiment.
  name: Amazon SageMaker Sagemaker Experiment API
  phrasing_intents:
  - id: CreateExperiment
    intent: Create a SageMaker experiment
    question: How do I group several trials together to compare models?
  - id: DeleteExperiment
    intent: Delete a SageMaker experiment
    question: How do I delete an experiment?
  - id: DescribeExperiment
    intent: Describe a SageMaker experiment
    question: What are the properties of an experiment?
  - id: ListExperiments
    intent: List SageMaker experiments
    question: Which experiments exist in my account?
  - id: UpdateExperiment
    intent: Update an experiment's description or display name
    question: How do I change an experiment's description?
  phrasing_ops: 5
  slug: amazon-sagemaker-experiment-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Feature Group API from Amazon SageMaker — 5 operation(s) for sagemaker feature group.
  name: Amazon SageMaker Sagemaker Feature Group API
  phrasing_intents:
  - id: CreateFeatureGroup
    intent: Create a feature group
    question: How do I define a group of features for a record in SageMaker Feature Store?
  - id: DeleteFeatureGroup
    intent: Delete a feature group
    question: How do I delete a feature group and its online store data?
  - id: DescribeFeatureGroup
    intent: Describe a feature group
    question: What features and store configs does a feature group have?
  - id: ListFeatureGroups
    intent: List feature groups
    question: Which feature groups exist in my SageMaker account?
  - id: UpdateFeatureGroup
    intent: Add features or update online store config
    question: How do I add new features to an existing feature group?
  - id: DeleteRecord
    intent: Delete a record from the online store
    question: How do I delete a record from the online store?
  - id: GetRecord
    intent: Get a record from the online store
    question: How do I serve the latest feature values for a record from the online store?
  - id: PutRecord
    intent: Ingest a record into a feature group
    question: How do I write a new record into a feature group's online and offline stores?
  phrasing_ops: 8
  slug: amazon-sagemaker-feature-group-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Flow Definition API from Amazon SageMaker — 4 operation(s) for sagemaker flow definition.
  name: Amazon SageMaker Sagemaker Flow Definition API
  phrasing_intents:
  - id: CreateFlowDefinition
    intent: Create a human loop flow definition
    question: How do I define a human loop that sends work to a workforce?
  - id: DeleteFlowDefinition
    intent: Delete a human loop flow definition
    question: How do I delete a flow definition I no longer use?
  - id: DescribeFlowDefinition
    intent: Describe a human loop flow definition
    question: What role and output config does a flow definition use?
  - id: ListFlowDefinitions
    intent: List human loop flow definitions
    question: Which human loop flow definitions exist in my account?
  phrasing_ops: 4
  slug: amazon-sagemaker-flow-definition-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Hub API from Amazon SageMaker — 5 operation(s) for sagemaker hub.
  name: Amazon SageMaker Sagemaker Hub API
  phrasing_intents:
  - id: CreateHub
    intent: Create a hub
    question: How do I create a new hub in SageMaker Service Hub?
  - id: DeleteHub
    intent: Delete a hub
    question: How do I delete a hub I no longer need?
  - id: DescribeHub
    intent: Describe a hub
    question: What are the details of a particular hub?
  - id: ListHubs
    intent: List hubs
    question: Which hubs exist in my SageMaker Service Hub?
  - id: UpdateHub
    intent: Update a hub
    question: How do I change the description of an existing hub?
  phrasing_ops: 5
  slug: amazon-sagemaker-hub-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Hub Content API from Amazon SageMaker — 5 operation(s) for sagemaker hub content.
  name: Amazon SageMaker Sagemaker Hub Content API
  phrasing_intents:
  - id: DeleteHubContent
    intent: Delete content from a SageMaker Hub
    question: How do I remove a model or notebook from a SageMaker Hub?
  - id: DescribeHubContent
    intent: Describe content in a SageMaker Hub
    question: What is the description and schema of a model in my SageMaker Hub?
  - id: ImportHubContent
    intent: Import content into a SageMaker Hub
    question: How do I add a model or notebook to a SageMaker Hub?
  - id: ListHubContents
    intent: List content in a SageMaker Hub
    question: Which models and notebooks are in my SageMaker Hub?
  - id: UpdateHubContent
    intent: Update hub content metadata
    question: How do I change the description or keywords of a model in my hub?
  phrasing_ops: 5
  slug: amazon-sagemaker-hub-content-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Hub Content Reference API from Amazon SageMaker — 3 operation(s) for sagemaker hub content reference.
  name: Amazon SageMaker Sagemaker Hub Content Reference API
  phrasing_intents:
  - id: CreateHubContentReference
    intent: Add a public model to a private hub
    question: How do I add a public JumpStart model to my private hub?
  - id: DeleteHubContentReference
    intent: Remove a model from a private hub
    question: How do I remove a model from my private hub?
  - id: UpdateHubContentReference
    intent: Change the minimum version of a hub model
    question: Can I raise the minimum version a private hub model must be?
  phrasing_ops: 3
  slug: amazon-sagemaker-hub-content-reference-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Human Task Ui API from Amazon SageMaker — 4 operation(s) for sagemaker human task ui.
  name: Amazon SageMaker Sagemaker Human Task Ui API
  phrasing_intents:
  - id: CreateHumanTaskUi
    intent: Create a human task UI template
    question: How do I define the interface reviewers see in a human review workflow?
  - id: DeleteHumanTaskUi
    intent: Delete a human task UI template
    question: How do I remove a human task UI template I no longer use?
  - id: DescribeHumanTaskUi
    intent: Describe a human task UI template
    question: What template and settings does a human task UI use?
  - id: ListHumanTaskUis
    intent: List human task UI templates
    question: Which human task UI templates exist in my account?
  phrasing_ops: 4
  slug: amazon-sagemaker-human-task-ui-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Hyper Parameter Tuning Job API from Amazon SageMaker — 5 operation(s) for sagemaker hyper parameter tuning job.
  name: Amazon SageMaker Sagemaker Hyper Parameter Tuning Job API
  phrasing_intents:
  - id: CreateHyperParameterTuningJob
    intent: Start a hyperparameter tuning job
    question: How do I find the best model hyperparameters by running many training jobs?
  - id: DeleteHyperParameterTuningJob
    intent: Delete a hyperparameter tuning job
    question: How do I delete a hyperparameter tuning job?
  - id: DescribeHyperParameterTuningJob
    intent: Describe a hyperparameter tuning job
    question: What is the status of a hyperparameter tuning job?
  - id: ListHyperParameterTuningJobs
    intent: List hyperparameter tuning jobs
    question: Which hyperparameter tuning jobs have I run?
  - id: StopHyperParameterTuningJob
    intent: Stop a running hyperparameter tuning job
    question: How do I stop a hyperparameter tuning job that is still running?
  phrasing_ops: 5
  slug: amazon-sagemaker-hyper-parameter-tuning-job-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Image API from Amazon SageMaker — 5 operation(s) for sagemaker image.
  name: Amazon SageMaker Sagemaker Image API
  phrasing_intents:
  - id: CreateImage
    intent: Create a SageMaker AI image
    question: How do I create a custom SageMaker AI image from my own container?
  - id: DeleteImage
    intent: Delete a SageMaker AI image
    question: How do I delete a SageMaker image and all its versions?
  - id: DescribeImage
    intent: Describe a SageMaker AI image
    question: What role and tags does a SageMaker image have?
  - id: ListImages
    intent: List SageMaker AI images
    question: Which SageMaker images exist in my account?
  - id: UpdateImage
    intent: Update a SageMaker AI image
    question: Can I change the display name or description of an existing SageMaker image?
  phrasing_ops: 5
  slug: amazon-sagemaker-image-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Image Version API from Amazon SageMaker — 5 operation(s) for sagemaker image version.
  name: Amazon SageMaker Sagemaker Image Version API
  phrasing_intents:
  - id: CreateImageVersion
    intent: Create a version of a SageMaker AI image
    question: How do I publish a new version of a SageMaker AI image from my ECR container?
  - id: DeleteImageVersion
    intent: Delete a version of a SageMaker AI image
    question: How do I remove an old version of a SageMaker AI image?
  - id: DescribeImageVersion
    intent: Describe a version of a SageMaker AI image
    question: What framework, language and processor does a particular image version support?
  - id: ListImageVersions
    intent: List versions of a SageMaker AI image
    question: Which versions of my SageMaker AI image were created recently?
  - id: UpdateImageVersion
    intent: Update properties of an image version
    question: How do I add or remove aliases on an existing image version?
  phrasing_ops: 5
  slug: amazon-sagemaker-image-version-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Inference Component API from Amazon SageMaker — 5 operation(s) for sagemaker inference component.
  name: Amazon SageMaker Sagemaker Inference Component API
  phrasing_intents:
  - id: CreateInferenceComponent
    intent: Deploy a model to an endpoint as an inference component
    question: How do I deploy a model to an endpoint so it can serve inference requests?
  - id: DeleteInferenceComponent
    intent: Delete an inference component
    question: How do I remove an inference component from an endpoint?
  - id: DescribeInferenceComponent
    intent: Get details of an inference component
    question: What model and resources does a given inference component use?
  - id: ListInferenceComponents
    intent: List inference components on an endpoint
    question: Which inference components are deployed on a particular endpoint?
  - id: UpdateInferenceComponent
    intent: Update an inference component's model or resources
    question: How do I swap the model behind an existing inference component?
  phrasing_ops: 5
  slug: amazon-sagemaker-inference-component-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Inference Experiment API from Amazon SageMaker — 7 operation(s) for sagemaker inference experiment.
  name: Amazon SageMaker Sagemaker Inference Experiment API
  phrasing_intents:
  - id: CreateInferenceExperiment
    intent: Run a shadow test on an endpoint
    question: How do I shadow test a new model variant on my endpoint?
  - id: DeleteInferenceExperiment
    intent: Delete an inference experiment
    question: Can I delete an inference experiment without touching my endpoint?
  - id: DescribeInferenceExperiment
    intent: Get an inference experiment's details
    question: What variants and schedule does a running inference experiment have?
  - id: ListInferenceExperiments
    intent: List inference experiments
    question: Which inference experiments are running on my endpoints?
  - id: StartInferenceExperiment
    intent: Start an inference experiment
    question: How do I start a shadow test on my endpoint?
  - id: StopInferenceExperiment
    intent: Stop an inference experiment
    question: How do I stop a running shadow test and promote the shadow variant?
  - id: UpdateInferenceExperiment
    intent: Update an inference experiment
    question: Can I change the schedule of an experiment that's already created?
  phrasing_ops: 7
  slug: amazon-sagemaker-inference-experiment-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Inference Recommendations Job API from Amazon SageMaker — 4 operation(s) for sagemaker inference recommendations job.
  name: Amazon SageMaker Sagemaker Inference Recommendations Job API
  phrasing_intents:
  - id: CreateInferenceRecommendationsJob
    intent: Start an instance or load test recommendation job
    question: How do I get SageMaker to recommend the right instance type for my model?
  - id: DescribeInferenceRecommendationsJob
    intent: Get the results of a recommendation job
    question: What instance types did the inference recommender suggest for my model?
  - id: ListInferenceRecommendationsJobs
    intent: List inference recommendation jobs
    question: Which inference recommendation jobs have I run?
  - id: StopInferenceRecommendationsJob
    intent: Stop an inference recommendation job
    question: How do I stop a recommendation job that's taking too long?
  phrasing_ops: 4
  slug: amazon-sagemaker-inference-recommendations-job-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Job API from Amazon SageMaker — 5 operation(s) for sagemaker job.
  name: Amazon SageMaker Sagemaker Job API
  phrasing_intents:
  - id: CreateJob
    intent: Create a model customization job
    question: How do I fine-tune a model with multi-turn reinforcement learning?
  - id: DeleteJob
    intent: Delete a model customization job
    question: How do I delete a model customization job?
  - id: DescribeJob
    intent: Describe a model customization job
    question: What is the status and configuration of a model customization job?
  - id: ListJobs
    intent: List model customization jobs
    question: Which model customization jobs exist in my account?
  - id: StopJob
    intent: Stop a running model customization job
    question: How do I stop a model customization job that is still running?
  phrasing_ops: 5
  slug: amazon-sagemaker-job-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Labeling Job API from Amazon SageMaker — 5 operation(s) for sagemaker labeling job.
  name: Amazon SageMaker Sagemaker Labeling Job API
  phrasing_intents:
  - id: CreateLabelingJob
    intent: Start a data labeling job
    question: How do I start a labeling job to get my training data labeled?
  - id: DescribeLabelingJob
    intent: Get a labeling job's status
    question: Has my labeling job finished yet?
  - id: ListLabelingJobs
    intent: List labeling jobs
    question: Which labeling jobs have I created?
  - id: ListLabelingJobsForWorkteam
    intent: List labeling jobs assigned to a work team
    question: Which labeling jobs has a particular work team been assigned?
  - id: StopLabelingJob
    intent: Stop a running labeling job
    question: How do I stop a labeling job that's taking too long?
  phrasing_ops: 5
  slug: amazon-sagemaker-labeling-job-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Mlflow App API from Amazon SageMaker — 5 operation(s) for sagemaker mlflow app.
  name: Amazon SageMaker Sagemaker Mlflow App API
  phrasing_intents:
  - id: CreateMlflowApp
    intent: Create an MLflow App with an S3 artifact store
    question: How do I spin up an MLflow tracking server backed by my own S3 bucket?
  - id: DeleteMlflowApp
    intent: Delete an MLflow App
    question: How do I tear down an MLflow App I no longer use?
  - id: DescribeMlflowApp
    intent: Describe an MLflow App
    question: What artifact store and role does a given MLflow App use?
  - id: ListMlflowApps
    intent: List MLflow Apps
    question: Which MLflow Apps exist in my account?
  - id: UpdateMlflowApp
    intent: Update an MLflow App
    question: How do I change the artifact store of an existing MLflow App?
  phrasing_ops: 5
  slug: amazon-sagemaker-mlflow-app-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Mlflow Tracking Server API from Amazon SageMaker — 7 operation(s) for sagemaker mlflow tracking server.
  name: Amazon SageMaker Sagemaker Mlflow Tracking Server API
  phrasing_intents:
  - id: CreateMlflowTrackingServer
    intent: Create an MLflow tracking server
    question: How do I set up an MLflow tracking server backed by an S3 bucket?
  - id: DeleteMlflowTrackingServer
    intent: Delete an MLflow tracking server
    question: How do I delete an MLflow tracking server I no longer use?
  - id: DescribeMlflowTrackingServer
    intent: Describe an MLflow tracking server
    question: What is the status and size of my MLflow tracking server?
  - id: ListMlflowTrackingServers
    intent: List MLflow tracking servers
    question: Which MLflow tracking servers exist in my account?
  - id: StartMlflowTrackingServer
    intent: Start an MLflow tracking server
    question: How do I start a stopped MLflow tracking server?
  - id: StopMlflowTrackingServer
    intent: Stop an MLflow tracking server
    question: How do I stop an MLflow tracking server to save costs?
  - id: UpdateMlflowTrackingServer
    intent: Update an MLflow tracking server
    question: How do I change the size of an existing MLflow tracking server?
  phrasing_ops: 7
  slug: amazon-sagemaker-mlflow-tracking-server-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Model Bias Job Definition API from Amazon SageMaker — 4 operation(s) for sagemaker model bias job definition.
  name: Amazon SageMaker Sagemaker Model Bias Job Definition API
  phrasing_intents:
  - id: CreateModelBiasJobDefinition
    intent: Create a model bias monitoring job definition
    question: How do I set up a job that monitors bias in a deployed model?
  - id: DeleteModelBiasJobDefinition
    intent: Delete a model bias job definition
    question: How do I remove a model bias job definition I no longer need?
  - id: DescribeModelBiasJobDefinition
    intent: Describe a model bias job definition
    question: What input, output and resources does a model bias job definition use?
  - id: ListModelBiasJobDefinitions
    intent: List model bias job definitions
    question: Which model bias job definitions exist in my account?
  phrasing_ops: 4
  slug: amazon-sagemaker-model-bias-job-definition-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Model Card API from Amazon SageMaker — 5 operation(s) for sagemaker model card.
  name: Amazon SageMaker Sagemaker Model Card API
  phrasing_intents:
  - id: CreateModelCard
    intent: Create a model card
    question: How do I create a model card to document a model's data and performance?
  - id: DeleteModelCard
    intent: Delete a model card
    question: How do I delete a model card I no longer need?
  - id: DescribeModelCard
    intent: Describe a model card
    question: What content and creation time does a model card have?
  - id: ListModelCards
    intent: List model cards
    question: Which model cards have I created?
  - id: UpdateModelCard
    intent: Update a model card
    question: Can I change a model card's content or status separately?
  phrasing_ops: 5
  slug: amazon-sagemaker-model-card-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Model Card Export Job API from Amazon SageMaker — 3 operation(s) for sagemaker model card export job.
  name: Amazon SageMaker Sagemaker Model Card Export Job API
  phrasing_intents:
  - id: CreateModelCardExportJob
    intent: Export a model card to S3
    question: How do I export a model card to S3 for sharing?
  - id: DescribeModelCardExportJob
    intent: Describe a model card export job
    question: Has my model card export job finished?
  - id: ListModelCardExportJobs
    intent: List model card export jobs
    question: Which model card export jobs have I run?
  phrasing_ops: 3
  slug: amazon-sagemaker-model-card-export-job-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Model Explainability Job Definition API from Amazon SageMaker — 4 operation(s) for sagemaker model explainability job definition.
  name: Amazon SageMaker Sagemaker Model Explainability Job Definition API
  phrasing_intents:
  - id: CreateModelExplainabilityJobDefinition
    intent: Create a model explainability job definition
    question: How do I define a job that explains why a model made a prediction?
  - id: DeleteModelExplainabilityJobDefinition
    intent: Delete a model explainability job definition
    question: How do I delete a model explainability job definition?
  - id: DescribeModelExplainabilityJobDefinition
    intent: Describe a model explainability job definition
    question: What app spec and output config does an explainability job definition use?
  - id: ListModelExplainabilityJobDefinitions
    intent: List model explainability job definitions
    question: Which model explainability job definitions exist in my account?
  phrasing_ops: 4
  slug: amazon-sagemaker-model-explainability-job-definition-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Model Package API from Amazon SageMaker — 6 operation(s) for sagemaker model package.
  name: Amazon SageMaker Sagemaker Model Package API
  phrasing_intents:
  - id: BatchDescribeModelPackage
    intent: Describe several model packages at once
    question: Can I look up the details of a batch of model packages in one call?
  - id: CreateModelPackage
    intent: Create a model package
    question: How do I register a model package so buyers can subscribe to it on Marketplace?
  - id: DeleteModelPackage
    intent: Delete a model package
    question: How do I delete a model package I no longer need?
  - id: DescribeModelPackage
    intent: Describe a model package
    question: What are the details of a specific model package?
  - id: ListModelPackages
    intent: List model packages
    question: Which model packages have I created?
  - id: UpdateModelPackage
    intent: Update a versioned model package
    question: How do I update the approval status of a model package?
  phrasing_ops: 6
  slug: amazon-sagemaker-model-package-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Model Package Group API from Amazon SageMaker — 4 operation(s) for sagemaker model package group.
  name: Amazon SageMaker Sagemaker Model Package Group API
  phrasing_intents:
  - id: CreateModelPackageGroup
    intent: Create a model package group
    question: How do I group several model versions into one model package group?
  - id: DeleteModelPackageGroup
    intent: Delete a model package group
    question: How do I delete a model package group I no longer use?
  - id: DescribeModelPackageGroup
    intent: Describe a model package group
    question: What is the description and status of a model package group?
  - id: ListModelPackageGroups
    intent: List model package groups
    question: Which model package groups exist in my account?
  phrasing_ops: 4
  slug: amazon-sagemaker-model-package-group-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Model Package Group Policy API from Amazon SageMaker — 3 operation(s) for sagemaker model package group policy.
  name: Amazon SageMaker Sagemaker Model Package Group Policy API
  phrasing_intents:
  - id: DeleteModelPackageGroupPolicy
    intent: Delete a model package group's resource policy
    question: How do I remove the resource policy from a model package group?
  - id: GetModelPackageGroupPolicy
    intent: Get a model package group's resource policy
    question: What resource policy controls access to a model package group?
  - id: PutModelPackageGroupPolicy
    intent: Set a resource policy on a model package group
    question: How do I grant access to a model package group with a resource policy?
  phrasing_ops: 3
  slug: amazon-sagemaker-model-package-group-policy-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Model Quality Job Definition API from Amazon SageMaker — 4 operation(s) for sagemaker model quality job definition.
  name: Amazon SageMaker Sagemaker Model Quality Job Definition API
  phrasing_intents:
  - id: CreateModelQualityJobDefinition
    intent: Create a model quality monitoring job definition
    question: How do I set up a job that monitors model quality drift?
  - id: DeleteModelQualityJobDefinition
    intent: Delete a model quality monitoring job definition
    question: How do I delete a model quality monitoring job definition?
  - id: DescribeModelQualityJobDefinition
    intent: Describe a model quality monitoring job definition
    question: What inputs, outputs and role does a model quality job definition use?
  - id: ListModelQualityJobDefinitions
    intent: List model quality monitoring job definitions
    question: Which model quality monitoring job definitions exist in my account?
  phrasing_ops: 4
  slug: amazon-sagemaker-model-quality-job-definition-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Monitoring Schedule API from Amazon SageMaker — 7 operation(s) for sagemaker monitoring schedule.
  name: Amazon SageMaker Sagemaker Monitoring Schedule API
  phrasing_intents:
  - id: CreateMonitoringSchedule
    intent: Create a monitoring schedule
    question: How do I set up a recurring schedule that runs SageMaker processing jobs on captured endpoint data?
  - id: DeleteMonitoringSchedule
    intent: Delete a monitoring schedule
    question: How do I remove a monitoring schedule I no longer need?
  - id: DescribeMonitoringSchedule
    intent: Describe a monitoring schedule
    question: What is the current configuration of a monitoring schedule?
  - id: ListMonitoringSchedules
    intent: List monitoring schedules
    question: Which monitoring schedules exist in my account?
  - id: StartMonitoringSchedule
    intent: Start a stopped monitoring schedule
    question: How do I kick off a monitoring schedule that was stopped?
  - id: StopMonitoringSchedule
    intent: Stop a running monitoring schedule
    question: How do I pause a monitoring schedule that is running?
  - id: UpdateMonitoringSchedule
    intent: Update a monitoring schedule
    question: How do I change the schedule config of an existing schedule?
  phrasing_ops: 7
  slug: amazon-sagemaker-monitoring-schedule-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Notebook Instance Lifecycle Config API from Amazon SageMaker — 5 operation(s) for sagemaker notebook instance lifecycle config.
  name: Amazon SageMaker Sagemaker Notebook Instance Lifecycle Config API
  phrasing_intents:
  - id: CreateNotebookInstanceLifecycleConfig
    intent: Create a notebook instance lifecycle config
    question: How do I run a script when a notebook instance starts or is created?
  - id: DeleteNotebookInstanceLifecycleConfig
    intent: Delete a notebook instance lifecycle config
    question: How do I remove a lifecycle configuration from my notebook instances?
  - id: DescribeNotebookInstanceLifecycleConfig
    intent: Describe a notebook instance lifecycle config
    question: What startup and creation scripts does a lifecycle config contain?
  - id: ListNotebookInstanceLifecycleConfigs
    intent: List notebook instance lifecycle configs
    question: Which lifecycle configurations exist for my notebook instances?
  - id: UpdateNotebookInstanceLifecycleConfig
    intent: Update a notebook instance lifecycle config
    question: How do I change the startup script on a lifecycle config that all my notebook instances use?
  phrasing_ops: 5
  slug: amazon-sagemaker-notebook-instance-lifecycle-config-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Operations API from Amazon SageMaker — 63 operation(s) for sagemaker operations.
  name: Amazon SageMaker Sagemaker Operations API
  phrasing_intents:
  - id: ExtendTrainingPlan
    intent: Extend a training plan with extra compute time
    question: Can I buy more compute time for a training plan without creating a new one?
  - id: QueryLineage
    intent: Query lineage relationships between SageMaker entities
    question: Can I see how my training data, model and endpoints are related?
  - id: RenderUiTemplate
    intent: Render a human task UI template for preview
    question: Can I preview the worker's experience before launching a labeling job?
  - id: RetryPipelineExecution
    intent: Retry a failed pipeline execution
    question: Can I rerun a pipeline execution that failed?
  - id: Search
    intent: Search SageMaker resources across the account
    question: Can I find all my training jobs that failed?
  - id: AttachClusterNodeNetworkInterface
    intent: Attach an ENI to a HyperPod cluster node
    question: Can I attach an elastic network interface to a HyperPod node?
  - id: AttachClusterNodeVolume
    intent: Attach an EBS volume to a HyperPod cluster node
    question: Can I attach an EBS volume to a node in my EKS HyperPod cluster?
  - id: DetachClusterNodeVolume
    intent: Detach an EBS volume from a HyperPod cluster node
    question: Can I detach an EBS volume from a HyperPod node?
  phrasing_ops: 84
  slug: amazon-sagemaker-operations-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Optimization Job API from Amazon SageMaker — 5 operation(s) for sagemaker optimization job.
  name: Amazon SageMaker Sagemaker Optimization Job API
  phrasing_intents:
  - id: CreateOptimizationJob
    intent: Optimize a model for faster inference
    question: How do I make a model run faster on inference by quantizing or compiling it?
  - id: DeleteOptimizationJob
    intent: Delete an optimization job
    question: How do I delete an optimization job I no longer need?
  - id: DescribeOptimizationJob
    intent: Get the status of an optimization job
    question: Has my optimization job finished, and did it succeed?
  - id: ListOptimizationJobs
    intent: List optimization jobs
    question: Which optimization jobs have I run, and which ones are still running?
  - id: StopOptimizationJob
    intent: Stop a running optimization job
    question: How do I end an optimization job that is taking too long?
  phrasing_ops: 5
  slug: amazon-sagemaker-optimization-job-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Partner App API from Amazon SageMaker — 5 operation(s) for sagemaker partner app.
  name: Amazon SageMaker Sagemaker Partner App API
  phrasing_intents:
  - id: CreatePartnerApp
    intent: Create a SageMaker Partner AI App
    question: How do I launch a partner AI app in SageMaker?
  - id: DeletePartnerApp
    intent: Delete a SageMaker Partner AI App
    question: How do I remove a partner AI app from SageMaker?
  - id: DescribePartnerApp
    intent: Describe a SageMaker Partner AI App
    question: What are the settings of a partner AI app?
  - id: ListPartnerApps
    intent: List SageMaker Partner AI Apps
    question: Which partner AI apps exist in my account?
  - id: UpdatePartnerApp
    intent: Update a SageMaker Partner AI App
    question: How do I change the tier of an existing partner app?
  phrasing_ops: 5
  slug: amazon-sagemaker-partner-app-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Pipeline API from Amazon SageMaker — 5 operation(s) for sagemaker pipeline.
  name: Amazon SageMaker Sagemaker Pipeline API
  phrasing_intents:
  - id: CreatePipeline
    intent: Create a SageMaker pipeline
    question: How do I create a pipeline from a JSON definition?
  - id: DeletePipeline
    intent: Delete a SageMaker pipeline
    question: How do I delete a pipeline that is no longer running?
  - id: DescribePipeline
    intent: Describe a SageMaker pipeline
    question: What is the definition and role of a pipeline?
  - id: ListPipelines
    intent: List SageMaker pipelines
    question: Which pipelines have I created?
  - id: UpdatePipeline
    intent: Update a SageMaker pipeline
    question: How do I change the definition of an existing pipeline?
  phrasing_ops: 5
  slug: amazon-sagemaker-pipeline-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Pipeline Execution API from Amazon SageMaker — 5 operation(s) for sagemaker pipeline execution.
  name: Amazon SageMaker Sagemaker Pipeline Execution API
  phrasing_intents:
  - id: DescribePipelineExecution
    intent: Describe a SageMaker pipeline execution
    question: What are the details of a specific SageMaker pipeline execution?
  - id: ListPipelineExecutions
    intent: List pipeline executions
    question: Which pipeline executions have run on my SageMaker pipeline?
  - id: StartPipelineExecution
    intent: Start a SageMaker pipeline execution
    question: How do I kick off a new pipeline run?
  - id: StopPipelineExecution
    intent: Stop a running pipeline execution
    question: How do I stop a pipeline execution that is still running?
  - id: UpdatePipelineExecution
    intent: Update a pipeline execution
    question: Can I change the description of a pipeline execution?
  phrasing_ops: 5
  slug: amazon-sagemaker-pipeline-execution-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Processing Job API from Amazon SageMaker — 5 operation(s) for sagemaker processing job.
  name: Amazon SageMaker Sagemaker Processing Job API
  phrasing_intents:
  - id: CreateProcessingJob
    intent: Create a processing job
    question: How do I run a data processing job on SageMaker?
  - id: DeleteProcessingJob
    intent: Delete a processing job
    question: Can I delete a processing job that is still in progress?
  - id: DescribeProcessingJob
    intent: Describe a processing job
    question: What state is my processing job in, and what resources did it use?
  - id: ListProcessingJobs
    intent: List processing jobs
    question: Which processing jobs have failed recently?
  - id: StopProcessingJob
    intent: Stop a processing job
    question: How do I stop a processing job that is still running?
  phrasing_ops: 5
  slug: amazon-sagemaker-processing-job-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Project API from Amazon SageMaker — 5 operation(s) for sagemaker project.
  name: Amazon SageMaker Sagemaker Project API
  phrasing_intents:
  - id: CreateProject
    intent: Create a machine learning project
    question: How do I create a new machine learning project from a template?
  - id: DeleteProject
    intent: Delete a machine learning project
    question: How do I delete a machine learning project?
  - id: DescribeProject
    intent: Describe a machine learning project
    question: What are the details of a machine learning project?
  - id: ListProjects
    intent: List machine learning projects
    question: Which machine learning projects exist in my account?
  - id: UpdateProject
    intent: Update a machine learning project
    question: How do I change the description of an existing machine learning project?
  phrasing_ops: 5
  slug: amazon-sagemaker-project-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Space API from Amazon SageMaker — 5 operation(s) for sagemaker space.
  name: Amazon SageMaker Sagemaker Space API
  phrasing_intents:
  - id: CreateSpace
    intent: Create a SageMaker Studio space
    question: How do I create a private SageMaker Studio space for a domain?
  - id: DeleteSpace
    intent: Delete a SageMaker Studio space
    question: How do I delete a SageMaker Studio space?
  - id: DescribeSpace
    intent: Describe a SageMaker Studio space
    question: What are the settings of a SageMaker Studio space?
  - id: ListSpaces
    intent: List SageMaker Spaces
    question: Which SageMaker Spaces exist?
  - id: UpdateSpace
    intent: Update a SageMaker Studio space
    question: How do I change the settings of an existing SageMaker Studio space?
  phrasing_ops: 5
  slug: amazon-sagemaker-space-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Studio Lifecycle Config API from Amazon SageMaker — 4 operation(s) for sagemaker studio lifecycle config.
  name: Amazon SageMaker Sagemaker Studio Lifecycle Config API
  phrasing_intents:
  - id: CreateStudioLifecycleConfig
    intent: Create an AI Studio lifecycle configuration
    question: How do I run a script every time an AI Studio app starts?
  - id: DeleteStudioLifecycleConfig
    intent: Delete an AI Studio lifecycle configuration
    question: How do I remove a lifecycle configuration from AI Studio?
  - id: DescribeStudioLifecycleConfig
    intent: Describe an AI Studio lifecycle configuration
    question: What script does a lifecycle configuration contain?
  - id: ListStudioLifecycleConfigs
    intent: List AI Studio lifecycle configurations
    question: Which lifecycle configurations exist in my account?
  phrasing_ops: 4
  slug: amazon-sagemaker-studio-lifecycle-config-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Tag API from Amazon SageMaker — 3 operation(s) for sagemaker tag.
  name: Amazon SageMaker Sagemaker Tag API
  phrasing_intents:
  - id: AddTags
    intent: Add tags to a SageMaker resource
    question: How do I tag a SageMaker training job or endpoint with a key-value pair?
  - id: DeleteTags
    intent: Delete tags from a SageMaker resource
    question: How do I remove a tag from a SageMaker training job?
  - id: ListTags
    intent: List tags on a SageMaker resource
    question: What tags are attached to a SageMaker training job?
  - id: ListTagsForResource
    intent: List tags on a SageMaker resource (GET)
    question: Can I list tags on a SageMaker resource using a GET request?
  - id: TagResource
    intent: Tag a SageMaker resource (PUT)
    question: How do I tag a SageMaker resource with a PUT request?
  - id: UntagResource
    intent: Untag a SageMaker resource (DELETE)
    question: How do I remove tags from a SageMaker resource with a DELETE request?
  phrasing_ops: 6
  slug: amazon-sagemaker-tag-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Training Plan API from Amazon SageMaker — 3 operation(s) for sagemaker training plan.
  name: Amazon SageMaker Sagemaker Training Plan API
  phrasing_intents:
  - id: CreateTrainingPlan
    intent: Reserve GPU capacity for large-scale training
    question: How do I reserve GPU capacity for a large-scale AI training job?
  - id: DescribeTrainingPlan
    intent: Get details of a training plan
    question: What resources and status does a training plan have?
  - id: ListTrainingPlans
    intent: List training plans
    question: Which training plans exist in my account?
  phrasing_ops: 3
  slug: amazon-sagemaker-training-plan-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Training Session API from Amazon SageMaker — 5 operation(s) for sagemaker training session.
  name: Amazon SageMaker Sagemaker Training Session API
  phrasing_intents:
  - id: CreateTrainingSession
    intent: Create a LoRA fine-tuning training session
    question: How do I start fine-tuning a foundation model with LoRA on SageMaker?
  - id: DeleteTrainingSession
    intent: Delete a training session
    question: How do I clean up a training session I no longer need?
  - id: DescribeTrainingSession
    intent: Describe a training session
    question: What is the current status of my training session?
  - id: ListTrainingSessions
    intent: List training sessions
    question: Which training sessions have I created?
  - id: StopTrainingSession
    intent: Stop a running training session
    question: How do I stop a training session that is still running?
  phrasing_ops: 5
  slug: amazon-sagemaker-training-session-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Transform Job API from Amazon SageMaker — 4 operation(s) for sagemaker transform job.
  name: Amazon SageMaker Sagemaker Transform Job API
  phrasing_intents:
  - id: CreateTransformJob
    intent: Start a batch transform job
    question: How do I run a trained model against a dataset in SageMaker?
  - id: DescribeTransformJob
    intent: Get a transform job's status
    question: Has my batch transform job finished?
  - id: ListTransformJobs
    intent: List transform jobs
    question: Which batch transform jobs have I run?
  - id: StopTransformJob
    intent: Stop a transform job
    question: Can I stop a batch transform job before it finishes?
  phrasing_ops: 4
  slug: amazon-sagemaker-transform-job-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Trial API from Amazon SageMaker — 5 operation(s) for sagemaker trial.
  name: Amazon SageMaker Sagemaker Trial API
  phrasing_intents:
  - id: CreateTrial
    intent: Create a trial in an experiment
    question: How do I create a trial to group trial components in an experiment?
  - id: DeleteTrial
    intent: Delete a trial
    question: How do I delete a trial I no longer need?
  - id: DescribeTrial
    intent: Get a trial's properties
    question: What are the properties of a particular trial?
  - id: ListTrials
    intent: List trials in an experiment
    question: Which trials belong to an experiment?
  - id: UpdateTrial
    intent: Rename a trial's display name
    question: Can I change how a trial appears in the console?
  phrasing_ops: 5
  slug: amazon-sagemaker-trial-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Trial Component API from Amazon SageMaker — 7 operation(s) for sagemaker trial component.
  name: Amazon SageMaker Sagemaker Trial Component API
  phrasing_intents:
  - id: AssociateTrialComponent
    intent: Associate a trial component with a trial
    question: How do I attach a training job to an existing trial?
  - id: CreateTrialComponent
    intent: Create a trial component
    question: How do I record a preprocessing job as a trial component?
  - id: DeleteTrialComponent
    intent: Delete a trial component
    question: How do I remove a trial component I no longer need?
  - id: DescribeTrialComponent
    intent: Describe a trial component
    question: What hyperparameters and artifacts were recorded on a trial component?
  - id: DisassociateTrialComponent
    intent: Remove a trial component from a trial
    question: How do I detach a trial component from a trial without deleting it?
  - id: ListTrialComponents
    intent: List trial components
    question: Which trial components were created in a given time range?
  - id: UpdateTrialComponent
    intent: Update a trial component's properties
    question: How do I record the end time of a trial component that finished?
  phrasing_ops: 7
  slug: amazon-sagemaker-trial-component-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker User Profile API from Amazon SageMaker — 5 operation(s) for sagemaker user profile.
  name: Amazon SageMaker Sagemaker User Profile API
  phrasing_intents:
  - id: CreateUserProfile
    intent: Create a SageMaker user profile
    question: How do I create a user profile for a new SageMaker user?
  - id: DeleteUserProfile
    intent: Delete a SageMaker user profile
    question: What happens to a user's EFS volume when I delete their profile?
  - id: DescribeUserProfile
    intent: Describe a SageMaker user profile
    question: What settings are stored on a SageMaker user profile?
  - id: ListUserProfiles
    intent: List SageMaker user profiles across domains
    question: Which SageMaker user profiles exist across all domains?
  - id: UpdateUserProfile
    intent: Update a SageMaker user profile
    question: How do I change the settings on an existing user profile?
  phrasing_ops: 5
  slug: amazon-sagemaker-user-profile-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Workforce API from Amazon SageMaker — 5 operation(s) for sagemaker workforce.
  name: Amazon SageMaker Sagemaker Workforce API
  phrasing_intents:
  - id: CreateWorkforce
    intent: Create a private workforce
    question: How do I create a private workforce for my SageMaker labeling jobs?
  - id: DeleteWorkforce
    intent: Delete a private workforce
    question: How do I delete a private workforce I no longer need?
  - id: DescribeWorkforce
    intent: Describe a private workforce
    question: What are the details of my private workforce?
  - id: ListWorkforces
    intent: List private and vendor workforces
    question: Which private and vendor workforces exist in my region?
  - id: UpdateWorkforce
    intent: Update a private workforce
    question: How do I restrict my private workforce to certain IP addresses?
  phrasing_ops: 5
  slug: amazon-sagemaker-workforce-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Workteam API from Amazon SageMaker — 5 operation(s) for sagemaker workteam.
  name: Amazon SageMaker Sagemaker Workteam API
  phrasing_intents:
  - id: CreateWorkteam
    intent: Create a private labeling work team
    question: How do I create a private work team for labeling data?
  - id: DeleteWorkteam
    intent: Delete a private labeling work team
    question: Can I delete a labeling work team I no longer use?
  - id: DescribeWorkteam
    intent: Describe a private labeling work team
    question: What are the details of a labeling work team?
  - id: ListWorkteams
    intent: List private labeling work teams
    question: Which private work teams exist in my region?
  - id: UpdateWorkteam
    intent: Update a private labeling work team
    question: How do I add members to an existing labeling work team?
  phrasing_ops: 5
  slug: amazon-sagemaker-workteam-api
- baseURL: https://api.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Cluster Extension API from Amazon SageMaker — 5 operation(s) for sagemaker cluster extension.
  name: Amazon SageMaker Sagemaker Cluster Extension API
  phrasing_intents:
  - id: CreateClusterExtension
    intent: Install an extension on a HyperPod cluster
    question: How do I install the SageMaker Observability extension on a HyperPod cluster?
  - id: DeleteClusterExtension
    intent: Uninstall a HyperPod cluster extension
    question: How do I uninstall an extension from every node of a SageMaker HyperPod cluster?
  - id: DescribeClusterExtension
    intent: Describe a HyperPod cluster extension
    question: Which version and configuration is a cluster extension on my HyperPod cluster running?
  - id: ListClusterExtensions
    intent: List extensions on a HyperPod cluster
    question: Which extensions are installed on my HyperPod cluster?
  - id: UpdateClusterExtension
    intent: Update a HyperPod cluster extension
    question: How do I upgrade a cluster extension to a new version?
  phrasing_ops: 5
  slug: amazon-sagemaker-cluster-extension-api
- baseURL: https://runtime.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Earth Observation Jobs API from Amazon SageMaker — 3 operation(s) for sagemaker earth observation jobs.
  name: Amazon SageMaker Sagemaker Earth Observation Jobs API
  phrasing_intents:
  - id: StopEarthObservationJob
    intent: Stop an Earth Observation job
    question: How do I stop an Earth Observation job that's running?
  - id: StartEarthObservationJob
    intent: Start an Earth Observation job
    question: How do I kick off a new Earth Observation job?
  - id: GetEarthObservationJob
    intent: Get an Earth Observation job
    question: What is the status of my Earth Observation job?
  - id: DeleteEarthObservationJob
    intent: Delete an Earth Observation job
    question: How do I delete an Earth Observation job?
  phrasing_ops: 4
  slug: amazon-sagemaker-earth-observation-jobs-api
- baseURL: https://runtime.sagemaker.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sagemaker Vector Enrichment Jobs API from Amazon SageMaker — 3 operation(s) for sagemaker vector enrichment jobs.
  name: Amazon SageMaker Sagemaker Vector Enrichment Jobs API
  phrasing_intents:
  - id: StopVectorEnrichmentJob
    intent: Stop a vector enrichment job
    question: How do I stop a vector enrichment job that is running?
  - id: StartVectorEnrichmentJob
    intent: Start a vector enrichment job
    question: How do I geocode a set of coordinates with a vector enrichment job?
  - id: GetVectorEnrichmentJob
    intent: Get a vector enrichment job
    question: What is the status of a vector enrichment job?
  - id: DeleteVectorEnrichmentJob
    intent: Delete a vector enrichment job
    question: How do I delete a vector enrichment job I no longer need?
  phrasing_ops: 4
  slug: amazon-sagemaker-vector-enrichment-jobs-api
arazzos:
- description: List hosted endpoints and describe the most recently created one in detail.
  name: Amazon SageMaker Audit Endpoint Fleet
  slug: amazon-sagemaker-audit-endpoint-fleet-workflow
- description: Verify an existing model, build an endpoint configuration for it, create an endpoint, and poll it to service.
  name: Amazon SageMaker Deploy Existing Model
  slug: amazon-sagemaker-deploy-existing-model-workflow
- description: Create a model, build an endpoint configuration, launch an endpoint, and poll it until it is in service.
  name: Amazon SageMaker Deploy Model to Endpoint
  slug: amazon-sagemaker-deploy-model-to-endpoint-workflow
- description: List registered models and describe the most recently created one in detail.
  name: Amazon SageMaker Inventory Models
  slug: amazon-sagemaker-inventory-models-workflow
- description: Create a SageMaker notebook instance and poll it until it is in service.
  name: Amazon SageMaker Provision Notebook Instance
  slug: amazon-sagemaker-provision-notebook-instance-workflow
- description: Find the most recent completed training job, read its artifacts, and register a model from them.
  name: Amazon SageMaker Register Latest Completed Training
  slug: amazon-sagemaker-register-latest-completed-training-workflow
- description: Start a SageMaker training job and poll its status until it reaches a terminal state.
  name: Amazon SageMaker Train Model and Poll Job
  slug: amazon-sagemaker-train-and-poll-job-workflow
- description: Train a model to completion, then register it from the produced artifacts and stand up a hosted endpoint.
  name: Amazon SageMaker Train Then Deploy
  slug: amazon-sagemaker-train-then-deploy-workflow
artifact_total: 532
collections:
- collection_type: postman
  name: Amazon SageMaker API
  slug: postman-amazon-sagemaker
- collection_type: open
  name: Amazon SageMaker Endpoints API
  slug: open-amazon-sagemaker-endpoints-api
- collection_type: open
  name: Amazon SageMaker Endpoints Models API
  slug: open-amazon-sagemaker-models-api
- collection_type: open
  name: Amazon SageMaker Endpoints Notebook Instances API
  slug: open-amazon-sagemaker-notebook-instances-api
- collection_type: open
  name: Amazon SageMaker Endpoints Training Jobs API
  slug: open-amazon-sagemaker-training-jobs-api
- collection_type: open
  name: Amazon SageMaker API
  slug: open-amazon-sagemaker
common:
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/conventions/amazon-sagemaker-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-sagemaker-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/rules/amazon-sagemaker-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-sagemaker-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/rules/amazon-sagemaker-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-sagemaker-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/rules/amazon-sagemaker-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-sagemaker-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/vocabulary/amazon-sagemaker-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-sagemaker-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/data-model/amazon-sagemaker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-sagemaker-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-sagemaker/cli/amazon-sagemaker-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-sagemaker-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/conventions/amazon-sagemaker-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-sagemaker-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/sagemaker/latest/dg/doc-history.html
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/lifecycle/amazon-sagemaker-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-sagemaker-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/errors/amazon-sagemaker-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-sagemaker-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/conformance/amazon-sagemaker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-sagemaker-conformance.yml
- group: other
  href: https://artifacts.apis.io/amazon-sagemaker/overlays/amazon-sagemaker-endpoints-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-sagemaker-endpoints-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-sagemaker/llms/amazon-sagemaker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-sagemaker-llms.txt
- group: build
  href: https://artifacts.apis.io/amazon-sagemaker/mcp/amazon-sagemaker-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-sagemaker-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-sagemaker/mcp/amazon-sagemaker-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-sagemaker-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-sagemaker/well-known/amazon-sagemaker-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-sagemaker-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-sagemaker/well-known/amazon-sagemaker-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-sagemaker-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-sagemaker/well-known/amazon-sagemaker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-sagemaker-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-sagemaker/hosts/amazon-sagemaker-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-sagemaker-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-sagemaker/integrations/amazon-sagemaker-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-sagemaker-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-sagemaker/vendors/amazon-sagemaker-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-sagemaker-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-sagemaker/packages/amazon-sagemaker-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-sagemaker-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: auth
  href: https://artifacts.apis.io/amazon-sagemaker/authentication/amazon-sagemaker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-sagemaker-authentication.yml
- group: operate
  href: https://artifacts.apis.io/amazon-sagemaker/rate-limits/amazon-sagemaker-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-sagemaker-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-sagemaker/finops/amazon-sagemaker-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-sagemaker-finops.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-sagemaker/plans/amazon-sagemaker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-sagemaker-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/sagemaker/
- group: other
  href: https://artifacts.apis.io/amazon-sagemaker/capabilities/amazon-sagemaker-capability-edges.yml
  title: Amazon SageMaker Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-sagemaker-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/aws/sagemaker-core/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/aws/sagemaker-core/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/aws/.github/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/aws/sagemaker-core/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/aws/sagemaker-core/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/amazon-sagemaker/agentic-access/amazon-sagemaker-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-sagemaker-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-sagemaker/security/amazon-sagemaker-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-sagemaker-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-sagemaker/security/amazon-sagemaker-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-sagemaker-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-sagemaker/security/amazon-sagemaker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-sagemaker-domain-security.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-sagemaker/overview
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/arazzo/amazon-sagemaker-audit-endpoint-fleet-workflow.yml
  title: Amazon SageMaker Audit Endpoint Fleet
  type: Arazzo
  url: arazzo/amazon-sagemaker-audit-endpoint-fleet-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/arazzo/amazon-sagemaker-deploy-existing-model-workflow.yml
  title: Amazon SageMaker Deploy Existing Model
  type: Arazzo
  url: arazzo/amazon-sagemaker-deploy-existing-model-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/arazzo/amazon-sagemaker-deploy-model-to-endpoint-workflow.yml
  title: Amazon SageMaker Deploy Model to Endpoint
  type: Arazzo
  url: arazzo/amazon-sagemaker-deploy-model-to-endpoint-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/arazzo/amazon-sagemaker-inventory-models-workflow.yml
  title: Amazon SageMaker Inventory Models
  type: Arazzo
  url: arazzo/amazon-sagemaker-inventory-models-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/arazzo/amazon-sagemaker-provision-notebook-instance-workflow.yml
  title: Amazon SageMaker Provision Notebook Instance
  type: Arazzo
  url: arazzo/amazon-sagemaker-provision-notebook-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/arazzo/amazon-sagemaker-register-latest-completed-training-workflow.yml
  title: Amazon SageMaker Register Latest Completed Training
  type: Arazzo
  url: arazzo/amazon-sagemaker-register-latest-completed-training-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/arazzo/amazon-sagemaker-train-and-poll-job-workflow.yml
  title: Amazon SageMaker Train Model and Poll Job
  type: Arazzo
  url: arazzo/amazon-sagemaker-train-and-poll-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/arazzo/amazon-sagemaker-train-then-deploy-workflow.yml
  title: Amazon SageMaker Train Then Deploy
  type: Arazzo
  url: arazzo/amazon-sagemaker-train-then-deploy-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://aws.amazon.com/sagemaker/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/sagemaker/latest/dg/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/sagemaker/latest/APIReference/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/sagemaker/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/sagemaker/pricing/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/sagemaker/faqs/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/machine-learning/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aws.amazon.com/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/support/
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
  type: Security
  url: https://docs.aws.amazon.com/sagemaker/latest/dg/security.html
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-sagemaker
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://repost.aws/knowledge-center
- group: build
  title: ''
  type: CLI
  url: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/
- group: build
  title: SageMaker HyperPod CLI
  type: CLI
  url: https://github.com/aws/sagemaker-hyperpod-cli
- group: build
  title: Python SDK (GitHub)
  type: SDKs
  url: https://github.com/aws/sagemaker-python-sdk
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/aws/sagemaker-core
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/aws/sagemaker-distribution
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/rules/amazon-sagemaker-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-sagemaker-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/vocabulary/amazon-sagemaker-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-sagemaker-vocabulary.yaml
- group: learn
  title: ''
  type: Training
  url: https://aws.amazon.com/training/
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/json-ld/amazon-sagemaker-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-sagemaker-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-sagemaker/json-schema/amazon-sagemaker-tag-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-sagemaker-tag-schema.json
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/json-structure/amazon-sagemaker-endpoint-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-sagemaker-endpoint-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/json-structure/amazon-sagemaker-model-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-sagemaker-model-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/json-structure/amazon-sagemaker-notebook-instance-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-sagemaker-notebook-instance-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/json-structure/amazon-sagemaker-tag-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-sagemaker-tag-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-sagemaker/json-structure/amazon-sagemaker-training-job-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-sagemaker-training-job-structure.json
- group: build
  href: https://artifacts.apis.io/amazon-sagemaker/examples/amazon-sagemaker-endpoint-example.json
  title: ''
  type: Examples
  url: examples/amazon-sagemaker-endpoint-example.json
- group: build
  href: https://artifacts.apis.io/amazon-sagemaker/examples/amazon-sagemaker-model-example.json
  title: ''
  type: Examples
  url: examples/amazon-sagemaker-model-example.json
- group: build
  href: https://artifacts.apis.io/amazon-sagemaker/examples/amazon-sagemaker-notebook-instance-example.json
  title: ''
  type: Examples
  url: examples/amazon-sagemaker-notebook-instance-example.json
- group: build
  href: https://artifacts.apis.io/amazon-sagemaker/examples/amazon-sagemaker-tag-example.json
  title: ''
  type: Examples
  url: examples/amazon-sagemaker-tag-example.json
- group: build
  href: https://artifacts.apis.io/amazon-sagemaker/examples/amazon-sagemaker-training-job-example.json
  title: ''
  type: Examples
  url: examples/amazon-sagemaker-training-job-example.json
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-sagemaker/terms/amazon-sagemaker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-sagemaker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-sagemaker/privacy/amazon-sagemaker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-sagemaker-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-sagemaker/compliance/amazon-sagemaker-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-sagemaker-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-sagemaker/eligibility/amazon-sagemaker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-sagemaker-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-sagemaker/ai-preferences/amazon-sagemaker-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-sagemaker-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-sagemaker/data-license/amazon-sagemaker-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-sagemaker-data-license.yml
created: '2024-01-01'
description: Amazon SageMaker is a fully managed machine learning platform that enables developers and data scientists to build, train, and deploy machine learning models at scale. SageMaker removes the heavy lifting from each step of the machine learning process, providing built-in algorithms, managed Jupyter notebooks, distributed training, automatic model tuning, and one-click deployment to production endpoints with auto-scaling.
examples:
- key_count: 6
  name: Amazon SageMaker Createendpoint Example
  slug: amazon-sagemaker-createendpoint-example
- key_count: 6
  name: Amazon SageMaker Createendpointconfig Example
  slug: amazon-sagemaker-createendpointconfig-example
- key_count: 6
  name: Amazon SageMaker Createmodel Example
  slug: amazon-sagemaker-createmodel-example
- key_count: 6
  name: Amazon SageMaker Createnotebookinstance Example
  slug: amazon-sagemaker-createnotebookinstance-example
- key_count: 6
  name: Amazon SageMaker Createtrainingjob Example
  slug: amazon-sagemaker-createtrainingjob-example
- key_count: 6
  name: Amazon SageMaker Describeendpoint Example
  slug: amazon-sagemaker-describeendpoint-example
- key_count: 6
  name: Amazon SageMaker Describemodel Example
  slug: amazon-sagemaker-describemodel-example
- key_count: 6
  name: Amazon SageMaker Describenotebookinstance Example
  slug: amazon-sagemaker-describenotebookinstance-example
- key_count: 6
  name: Amazon SageMaker Describetrainingjob Example
  slug: amazon-sagemaker-describetrainingjob-example
- key_count: 8
  name: Amazon SageMaker Endpoint Example
  slug: amazon-sagemaker-endpoint-example
- key_count: 6
  name: Amazon SageMaker Listendpoints Example
  slug: amazon-sagemaker-listendpoints-example
- key_count: 6
  name: Amazon SageMaker Listmodels Example
  slug: amazon-sagemaker-listmodels-example
- key_count: 6
  name: Amazon SageMaker Listnotebookinstances Example
  slug: amazon-sagemaker-listnotebookinstances-example
- key_count: 6
  name: Amazon SageMaker Listtrainingjobs Example
  slug: amazon-sagemaker-listtrainingjobs-example
- key_count: 5
  name: Amazon SageMaker Model Example
  slug: amazon-sagemaker-model-example
- key_count: 11
  name: Amazon SageMaker Notebook Instance Example
  slug: amazon-sagemaker-notebook-instance-example
- key_count: 2
  name: Amazon SageMaker Tag Example
  slug: amazon-sagemaker-tag-example
- key_count: 18
  name: Amazon SageMaker Training Job Example
  slug: amazon-sagemaker-training-job-example
features:
- description: Fully integrated development environment for ML work with notebooks, debugging, and experiment tracking.
  name: SageMaker Studio
- description: Purpose-built infrastructure for distributed training that reduces foundation model training time by up to 40%.
  name: SageMaker HyperPod
- description: Hub providing access to foundation models, pre-built algorithms, and one-click deployment.
  name: SageMaker JumpStart
- description: Automated model creation with complete visibility and transparency.
  name: SageMaker Autopilot
- description: No-code visual interface for creating ML models without writing code.
  name: SageMaker Canvas
- description: Store, share, and manage features for machine learning models.
  name: SageMaker Feature Store
- description: Data preparation tool that reduces transformation workflow time significantly.
  name: SageMaker Data Wrangler
- description: Incorporates human feedback throughout the ML lifecycle for data labeling.
  name: SageMaker Ground Truth
- description: Purpose-built CI/CD service for machine learning workflows.
  name: SageMaker Pipelines
- description: Automatically detects concept drift and data quality issues in deployed models.
  name: SageMaker Model Monitor
- description: Provides machine learning explainability and bias detection.
  name: SageMaker Clarify
- description: Streamlines tracking and management of ML experiments.
  name: SageMaker Experiments
- description: Access controls and transparency across the full ML lifecycle with audit trails.
  name: ML Governance
finops:
- has_sources: true
  method: derived
  name: Amazon SageMaker Finops
  primary_unit: credit
  service_category: ''
  slug: amazon-sagemaker-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-sagemaker.png
integrations:
- description: Store training data, model artifacts, and inference outputs in Amazon S3 data lakes.
  name: Amazon S3
- description: Zero-ETL integration for near real-time data ingestion from Redshift warehouses.
  name: Amazon Redshift
- description: Store and manage Docker containers for custom training and inference environments.
  name: Amazon ECR
- description: Trigger ML inference pipelines and post-processing workflows with Lambda functions.
  name: AWS Lambda
- description: Trigger SageMaker pipelines and workflows based on events.
  name: Amazon EventBridge
- description: Orchestrate multi-step ML workflows using Step Functions state machines.
  name: AWS Step Functions
- description: Lakehouse architecture supporting Apache Iceberg-compatible data tools.
  name: Apache Iceberg
- description: SageMaker Catalog built on Amazon DataZone for data discovery and governance.
  name: Amazon DataZone
- description: Natural language assistance integrated into SageMaker Unified Studio.
  name: Amazon Q Developer
- description: Deploy Hugging Face models directly via SageMaker JumpStart.
  name: Hugging Face
json_schemas:
- name: AddAssociationRequest
  property_count: 3
  slug: amazon-sagemaker-add-association-request
- name: AddAssociationResponse
  property_count: 2
  slug: amazon-sagemaker-add-association-response
- name: AddTagsInput
  property_count: 2
  slug: amazon-sagemaker-add-tags-input
- name: BatchAddClusterNodesRequest
  property_count: 3
  slug: amazon-sagemaker-batch-add-cluster-nodes-request
- name: BatchAddClusterNodesResponse
  property_count: 2
  slug: amazon-sagemaker-batch-add-cluster-nodes-response
- name: BatchDeleteClusterNodesRequest
  property_count: 3
  slug: amazon-sagemaker-batch-delete-cluster-nodes-request
- name: BatchDeleteClusterNodesResponse
  property_count: 4
  slug: amazon-sagemaker-batch-delete-cluster-nodes-response
- name: BatchDescribeModelPackageOutput
  property_count: 2
  slug: amazon-sagemaker-batch-describe-model-package-output
- name: CreateActionRequest
  property_count: 8
  slug: amazon-sagemaker-create-action-request
- name: CreateAIBenchmarkJobRequest
  property_count: 7
  slug: amazon-sagemaker-create-aibenchmark-job-request
- name: CreateAIBenchmarkJobResponse
  property_count: 1
  slug: amazon-sagemaker-create-aibenchmark-job-response
- name: CreateAIRecommendationJobRequest
  property_count: 11
  slug: amazon-sagemaker-create-airecommendation-job-request
- name: CreateAIRecommendationJobResponse
  property_count: 1
  slug: amazon-sagemaker-create-airecommendation-job-response
- name: CreateAIWorkloadConfigRequest
  property_count: 4
  slug: amazon-sagemaker-create-aiworkload-config-request
- name: CreateAIWorkloadConfigResponse
  property_count: 1
  slug: amazon-sagemaker-create-aiworkload-config-response
- name: CreateAlgorithmInput
  property_count: 7
  slug: amazon-sagemaker-create-algorithm-input
- name: CreateAlgorithmOutput
  property_count: 1
  slug: amazon-sagemaker-create-algorithm-output
- name: CreateAppImageConfigRequest
  property_count: 5
  slug: amazon-sagemaker-create-app-image-config-request
- name: CreateAppRequest
  property_count: 8
  slug: amazon-sagemaker-create-app-request
- name: CreateArtifactRequest
  property_count: 6
  slug: amazon-sagemaker-create-artifact-request
- name: CreateAutoMLJobRequest
  property_count: 10
  slug: amazon-sagemaker-create-auto-mljob-request
- name: CreateAutoMLJobResponse
  property_count: 1
  slug: amazon-sagemaker-create-auto-mljob-response
- name: CreateClusterRequest
  property_count: 12
  slug: amazon-sagemaker-create-cluster-request
- name: CreateClusterSchedulerConfigRequest
  property_count: 5
  slug: amazon-sagemaker-create-cluster-scheduler-config-request
- name: CreateCodeRepositoryInput
  property_count: 3
  slug: amazon-sagemaker-create-code-repository-input
- name: CreateCodeRepositoryOutput
  property_count: 1
  slug: amazon-sagemaker-create-code-repository-output
- name: CreateCompilationJobRequest
  property_count: 8
  slug: amazon-sagemaker-create-compilation-job-request
- name: CreateCompilationJobResponse
  property_count: 1
  slug: amazon-sagemaker-create-compilation-job-response
- name: CreateComputeQuotaRequest
  property_count: 7
  slug: amazon-sagemaker-create-compute-quota-request
- name: CreateContextRequest
  property_count: 6
  slug: amazon-sagemaker-create-context-request
- name: CreateDataQualityJobDefinitionRequest
  property_count: 10
  slug: amazon-sagemaker-create-data-quality-job-definition-request
- name: CreateDeviceFleetRequest
  property_count: 6
  slug: amazon-sagemaker-create-device-fleet-request
- name: CreateDomainRequest
  property_count: 14
  slug: amazon-sagemaker-create-domain-request
- name: CreateDomainResponse
  property_count: 3
  slug: amazon-sagemaker-create-domain-response
- name: CreateEdgeDeploymentPlanRequest
  property_count: 5
  slug: amazon-sagemaker-create-edge-deployment-plan-request
- name: CreateEdgeDeploymentStageRequest
  property_count: 2
  slug: amazon-sagemaker-create-edge-deployment-stage-request
- name: CreateEdgePackagingJobRequest
  property_count: 8
  slug: amazon-sagemaker-create-edge-packaging-job-request
- name: CreateEndpointConfigInput
  property_count: 12
  slug: amazon-sagemaker-create-endpoint-config-input
- name: CreateEndpointConfigOutput
  property_count: 1
  slug: amazon-sagemaker-create-endpoint-config-output
- name: CreateExperimentRequest
  property_count: 4
  slug: amazon-sagemaker-create-experiment-request
- name: CreateFeatureGroupRequest
  property_count: 10
  slug: amazon-sagemaker-create-feature-group-request
- name: CreateFlowDefinitionRequest
  property_count: 7
  slug: amazon-sagemaker-create-flow-definition-request
- name: CreateFlowDefinitionResponse
  property_count: 1
  slug: amazon-sagemaker-create-flow-definition-response
- name: CreateHubContentReferenceRequest
  property_count: 5
  slug: amazon-sagemaker-create-hub-content-reference-request
- name: CreateHubRequest
  property_count: 6
  slug: amazon-sagemaker-create-hub-request
- name: CreateHumanTaskUiRequest
  property_count: 3
  slug: amazon-sagemaker-create-human-task-ui-request
- name: CreateHumanTaskUiResponse
  property_count: 1
  slug: amazon-sagemaker-create-human-task-ui-response
- name: CreateHyperParameterTuningJobRequest
  property_count: 7
  slug: amazon-sagemaker-create-hyper-parameter-tuning-job-request
- name: CreateHyperParameterTuningJobResponse
  property_count: 1
  slug: amazon-sagemaker-create-hyper-parameter-tuning-job-response
- name: CreateImageRequest
  property_count: 5
  slug: amazon-sagemaker-create-image-request
- name: CreateImageVersionRequest
  property_count: 11
  slug: amazon-sagemaker-create-image-version-request
- name: CreateInferenceComponentInput
  property_count: 7
  slug: amazon-sagemaker-create-inference-component-input
- name: CreateInferenceComponentOutput
  property_count: 1
  slug: amazon-sagemaker-create-inference-component-output
- name: CreateInferenceExperimentRequest
  property_count: 11
  slug: amazon-sagemaker-create-inference-experiment-request
- name: CreateInferenceRecommendationsJobRequest
  property_count: 8
  slug: amazon-sagemaker-create-inference-recommendations-job-request
- name: CreateInferenceRecommendationsJobResponse
  property_count: 1
  slug: amazon-sagemaker-create-inference-recommendations-job-response
- name: CreateJobRequest
  property_count: 6
  slug: amazon-sagemaker-create-job-request
- name: CreateLabelingJobRequest
  property_count: 10
  slug: amazon-sagemaker-create-labeling-job-request
- name: CreateMlflowAppRequest
  property_count: 9
  slug: amazon-sagemaker-create-mlflow-app-request
- name: CreateMlflowTrackingServerRequest
  property_count: 10
  slug: amazon-sagemaker-create-mlflow-tracking-server-request
- name: CreateModelBiasJobDefinitionRequest
  property_count: 10
  slug: amazon-sagemaker-create-model-bias-job-definition-request
- name: CreateModelCardExportJobRequest
  property_count: 4
  slug: amazon-sagemaker-create-model-card-export-job-request
- name: CreateModelCardExportJobResponse
  property_count: 1
  slug: amazon-sagemaker-create-model-card-export-job-response
- name: CreateModelCardRequest
  property_count: 5
  slug: amazon-sagemaker-create-model-card-request
- name: CreateModelExplainabilityJobDefinitionRequest
  property_count: 10
  slug: amazon-sagemaker-create-model-explainability-job-definition-request
- name: CreateModelPackageGroupInput
  property_count: 4
  slug: amazon-sagemaker-create-model-package-group-input
- name: CreateModelPackageGroupOutput
  property_count: 1
  slug: amazon-sagemaker-create-model-package-group-output
- name: CreateModelPackageInput
  property_count: 25
  slug: amazon-sagemaker-create-model-package-input
- name: CreateModelQualityJobDefinitionRequest
  property_count: 10
  slug: amazon-sagemaker-create-model-quality-job-definition-request
- name: CreateMonitoringScheduleRequest
  property_count: 3
  slug: amazon-sagemaker-create-monitoring-schedule-request
- name: CreateMonitoringScheduleResponse
  property_count: 1
  slug: amazon-sagemaker-create-monitoring-schedule-response
- name: CreateOptimizationJobRequest
  property_count: 12
  slug: amazon-sagemaker-create-optimization-job-request
- name: CreateOptimizationJobResponse
  property_count: 1
  slug: amazon-sagemaker-create-optimization-job-response
- name: CreatePartnerAppRequest
  property_count: 13
  slug: amazon-sagemaker-create-partner-app-request
- name: CreatePipelineRequest
  property_count: 10
  slug: amazon-sagemaker-create-pipeline-request
- name: CreateProcessingJobRequest
  property_count: 11
  slug: amazon-sagemaker-create-processing-job-request
- name: CreateProcessingJobResponse
  property_count: 1
  slug: amazon-sagemaker-create-processing-job-response
- name: CreateProjectInput
  property_count: 5
  slug: amazon-sagemaker-create-project-input
- name: CreateProjectOutput
  property_count: 2
  slug: amazon-sagemaker-create-project-output
- name: CreateSpaceRequest
  property_count: 7
  slug: amazon-sagemaker-create-space-request
- name: CreateStudioLifecycleConfigRequest
  property_count: 4
  slug: amazon-sagemaker-create-studio-lifecycle-config-request
- name: DeleteAppRequest
  property_count: 5
  slug: amazon-sagemaker-delete-app-request
- name: DeleteArtifactRequest
  property_count: 2
  slug: amazon-sagemaker-delete-artifact-request
- name: DeleteAssociationRequest
  property_count: 2
  slug: amazon-sagemaker-delete-association-request
- name: DeleteAssociationResponse
  property_count: 2
  slug: amazon-sagemaker-delete-association-response
- name: DeleteClusterRequest
  property_count: 1
  slug: amazon-sagemaker-delete-cluster-request
- name: DeleteDataQualityJobDefinitionRequest
  property_count: 1
  slug: amazon-sagemaker-delete-data-quality-job-definition-request
- name: DeleteDeviceFleetRequest
  property_count: 1
  slug: amazon-sagemaker-delete-device-fleet-request
- name: DeleteEdgeDeploymentPlanRequest
  property_count: 1
  slug: amazon-sagemaker-delete-edge-deployment-plan-request
- name: DeleteEdgeDeploymentStageRequest
  property_count: 2
  slug: amazon-sagemaker-delete-edge-deployment-stage-request
- name: DeleteEndpointConfigInput
  property_count: 1
  slug: amazon-sagemaker-delete-endpoint-config-input
- name: DeleteFlowDefinitionRequest
  property_count: 1
  slug: amazon-sagemaker-delete-flow-definition-request
- name: DeleteHubContentRequest
  property_count: 4
  slug: amazon-sagemaker-delete-hub-content-request
- name: DeleteHyperParameterTuningJobRequest
  property_count: 1
  slug: amazon-sagemaker-delete-hyper-parameter-tuning-job-request
- name: DeleteJobRequest
  property_count: 2
  slug: amazon-sagemaker-delete-job-request
- name: DeleteMlflowTrackingServerResponse
  property_count: 1
  slug: amazon-sagemaker-delete-mlflow-tracking-server-response
- name: DeleteModelBiasJobDefinitionRequest
  property_count: 1
  slug: amazon-sagemaker-delete-model-bias-job-definition-request
- name: DeleteModelExplainabilityJobDefinitionRequest
  property_count: 1
  slug: amazon-sagemaker-delete-model-explainability-job-definition-request
- name: DeleteModelPackageGroupPolicyInput
  property_count: 1
  slug: amazon-sagemaker-delete-model-package-group-policy-input
- name: DeleteModelQualityJobDefinitionRequest
  property_count: 1
  slug: amazon-sagemaker-delete-model-quality-job-definition-request
- name: DeleteOptimizationJobRequest
  property_count: 1
  slug: amazon-sagemaker-delete-optimization-job-request
- name: DeleteRecordRequest
  property_count: 5
  slug: amazon-sagemaker-delete-record-request
- name: DeleteSpaceRequest
  property_count: 2
  slug: amazon-sagemaker-delete-space-request
- name: DeleteStudioLifecycleConfigRequest
  property_count: 1
  slug: amazon-sagemaker-delete-studio-lifecycle-config-request
- name: DeleteTagsInput
  property_count: 2
  slug: amazon-sagemaker-delete-tags-input
- name: DescribeActionRequest
  property_count: 1
  slug: amazon-sagemaker-describe-action-request
- name: DescribeActionResponse
  property_count: 13
  slug: amazon-sagemaker-describe-action-response
- name: DescribeAIBenchmarkJobResponse
  property_count: 13
  slug: amazon-sagemaker-describe-aibenchmark-job-response
- name: DescribeAIRecommendationJobResponse
  property_count: 18
  slug: amazon-sagemaker-describe-airecommendation-job-response
- name: DescribeAIWorkloadConfigRequest
  property_count: 1
  slug: amazon-sagemaker-describe-aiworkload-config-request
- name: DescribeAIWorkloadConfigResponse
  property_count: 6
  slug: amazon-sagemaker-describe-aiworkload-config-response
- name: DescribeAlgorithmInput
  property_count: 1
  slug: amazon-sagemaker-describe-algorithm-input
- name: DescribeAlgorithmOutput
  property_count: 11
  slug: amazon-sagemaker-describe-algorithm-output
- name: DescribeAppImageConfigRequest
  property_count: 1
  slug: amazon-sagemaker-describe-app-image-config-request
- name: DescribeAppImageConfigResponse
  property_count: 7
  slug: amazon-sagemaker-describe-app-image-config-response
- name: DescribeAppRequest
  property_count: 5
  slug: amazon-sagemaker-describe-app-request
- name: DescribeAppResponse
  property_count: 15
  slug: amazon-sagemaker-describe-app-response
- name: DescribeArtifactResponse
  property_count: 11
  slug: amazon-sagemaker-describe-artifact-response
- name: DescribeAutoMLJobRequest
  property_count: 1
  slug: amazon-sagemaker-describe-auto-mljob-request
- name: DescribeAutoMLJobResponse
  property_count: 21
  slug: amazon-sagemaker-describe-auto-mljob-response
- name: DescribeAutoMLJobV2Response
  property_count: 23
  slug: amazon-sagemaker-describe-auto-mljob-v2-response
- name: DescribeClusterNodeRequest
  property_count: 3
  slug: amazon-sagemaker-describe-cluster-node-request
- name: DescribeClusterResponse
  property_count: 15
  slug: amazon-sagemaker-describe-cluster-response
- name: DescribeClusterSchedulerConfigResponse
  property_count: 14
  slug: amazon-sagemaker-describe-cluster-scheduler-config-response
- name: DescribeCodeRepositoryOutput
  property_count: 5
  slug: amazon-sagemaker-describe-code-repository-output
- name: DescribeCompilationJobRequest
  property_count: 1
  slug: amazon-sagemaker-describe-compilation-job-request
- name: DescribeCompilationJobResponse
  property_count: 18
  slug: amazon-sagemaker-describe-compilation-job-response
- name: DescribeComputeQuotaResponse
  property_count: 15
  slug: amazon-sagemaker-describe-compute-quota-response
- name: DescribeContextRequest
  property_count: 1
  slug: amazon-sagemaker-describe-context-request
- name: DescribeContextResponse
  property_count: 11
  slug: amazon-sagemaker-describe-context-response
- name: DescribeDataQualityJobDefinitionRequest
  property_count: 1
  slug: amazon-sagemaker-describe-data-quality-job-definition-request
- name: DescribeDataQualityJobDefinitionResponse
  property_count: 11
  slug: amazon-sagemaker-describe-data-quality-job-definition-response
- name: DescribeDeviceFleetResponse
  property_count: 8
  slug: amazon-sagemaker-describe-device-fleet-response
- name: DescribeDeviceRequest
  property_count: 3
  slug: amazon-sagemaker-describe-device-request
- name: DescribeDeviceResponse
  property_count: 11
  slug: amazon-sagemaker-describe-device-response
- name: DescribeDomainResponse
  property_count: 24
  slug: amazon-sagemaker-describe-domain-response
- name: DescribeEdgeDeploymentPlanRequest
  property_count: 3
  slug: amazon-sagemaker-describe-edge-deployment-plan-request
- name: DescribeEdgeDeploymentPlanResponse
  property_count: 11
  slug: amazon-sagemaker-describe-edge-deployment-plan-response
- name: DescribeEdgePackagingJobRequest
  property_count: 1
  slug: amazon-sagemaker-describe-edge-packaging-job-request
- name: DescribeEdgePackagingJobResponse
  property_count: 15
  slug: amazon-sagemaker-describe-edge-packaging-job-response
- name: DescribeEndpointConfigOutput
  property_count: 13
  slug: amazon-sagemaker-describe-endpoint-config-output
- name: DescribeExperimentRequest
  property_count: 1
  slug: amazon-sagemaker-describe-experiment-request
- name: DescribeExperimentResponse
  property_count: 9
  slug: amazon-sagemaker-describe-experiment-response
- name: DescribeFeatureGroupResponse
  property_count: 18
  slug: amazon-sagemaker-describe-feature-group-response
- name: DescribeFlowDefinitionResponse
  property_count: 10
  slug: amazon-sagemaker-describe-flow-definition-response
- name: DescribeHubContentRequest
  property_count: 4
  slug: amazon-sagemaker-describe-hub-content-request
- name: DescribeHubContentResponse
  property_count: 20
  slug: amazon-sagemaker-describe-hub-content-response
- name: DescribeHubResponse
  property_count: 10
  slug: amazon-sagemaker-describe-hub-response
- name: DescribeHumanTaskUiRequest
  property_count: 1
  slug: amazon-sagemaker-describe-human-task-ui-request
- name: DescribeHumanTaskUiResponse
  property_count: 5
  slug: amazon-sagemaker-describe-human-task-ui-response
- name: DescribeHyperParameterTuningJobResponse
  property_count: 18
  slug: amazon-sagemaker-describe-hyper-parameter-tuning-job-response
- name: DescribeImageRequest
  property_count: 1
  slug: amazon-sagemaker-describe-image-request
- name: DescribeImageResponse
  property_count: 9
  slug: amazon-sagemaker-describe-image-response
- name: DescribeImageVersionRequest
  property_count: 3
  slug: amazon-sagemaker-describe-image-version-request
- name: DescribeImageVersionResponse
  property_count: 16
  slug: amazon-sagemaker-describe-image-version-response
- name: DescribeInferenceComponentOutput
  property_count: 13
  slug: amazon-sagemaker-describe-inference-component-output
- name: DescribeInferenceExperimentResponse
  property_count: 16
  slug: amazon-sagemaker-describe-inference-experiment-response
- name: DescribeInferenceRecommendationsJobRequest
  property_count: 1
  slug: amazon-sagemaker-describe-inference-recommendations-job-request
- name: DescribeInferenceRecommendationsJobResponse
  property_count: 14
  slug: amazon-sagemaker-describe-inference-recommendations-job-response
- name: DescribeJobResponse
  property_count: 14
  slug: amazon-sagemaker-describe-job-response
- name: DescribeLabelingJobResponse
  property_count: 18
  slug: amazon-sagemaker-describe-labeling-job-response
- name: DescribeMlflowAppRequest
  property_count: 1
  slug: amazon-sagemaker-describe-mlflow-app-request
- name: DescribeMlflowAppResponse
  property_count: 16
  slug: amazon-sagemaker-describe-mlflow-app-response
- name: DescribeMlflowTrackingServerResponse
  property_count: 18
  slug: amazon-sagemaker-describe-mlflow-tracking-server-response
- name: DescribeModelBiasJobDefinitionRequest
  property_count: 1
  slug: amazon-sagemaker-describe-model-bias-job-definition-request
- name: DescribeModelBiasJobDefinitionResponse
  property_count: 11
  slug: amazon-sagemaker-describe-model-bias-job-definition-response
- name: DescribeModelCardExportJobRequest
  property_count: 1
  slug: amazon-sagemaker-describe-model-card-export-job-request
- name: DescribeModelCardExportJobResponse
  property_count: 10
  slug: amazon-sagemaker-describe-model-card-export-job-response
- name: DescribeModelCardRequest
  property_count: 3
  slug: amazon-sagemaker-describe-model-card-request
- name: DescribeModelCardResponse
  property_count: 11
  slug: amazon-sagemaker-describe-model-card-response
- name: DescribeModelExplainabilityJobDefinitionRequest
  property_count: 1
  slug: amazon-sagemaker-describe-model-explainability-job-definition-request
- name: DescribeModelExplainabilityJobDefinitionResponse
  property_count: 11
  slug: amazon-sagemaker-describe-model-explainability-job-definition-response
- name: DescribeModelPackageGroupInput
  property_count: 1
  slug: amazon-sagemaker-describe-model-package-group-input
- name: DescribeModelPackageGroupOutput
  property_count: 7
  slug: amazon-sagemaker-describe-model-package-group-output
- name: DescribeModelPackageInput
  property_count: 2
  slug: amazon-sagemaker-describe-model-package-input
- name: DescribeModelPackageOutput
  property_count: 32
  slug: amazon-sagemaker-describe-model-package-output
- name: DescribeModelQualityJobDefinitionRequest
  property_count: 1
  slug: amazon-sagemaker-describe-model-quality-job-definition-request
- name: DescribeModelQualityJobDefinitionResponse
  property_count: 11
  slug: amazon-sagemaker-describe-model-quality-job-definition-response
- name: DescribeMonitoringScheduleResponse
  property_count: 10
  slug: amazon-sagemaker-describe-monitoring-schedule-response
- name: DescribeOptimizationJobResponse
  property_count: 19
  slug: amazon-sagemaker-describe-optimization-job-response
- name: DescribePartnerAppRequest
  property_count: 2
  slug: amazon-sagemaker-describe-partner-app-request
- name: DescribePartnerAppResponse
  property_count: 20
  slug: amazon-sagemaker-describe-partner-app-response
- name: DescribePipelineExecutionResponse
  property_count: 17
  slug: amazon-sagemaker-describe-pipeline-execution-response
- name: DescribePipelineRequest
  property_count: 3
  slug: amazon-sagemaker-describe-pipeline-request
- name: DescribePipelineResponse
  property_count: 16
  slug: amazon-sagemaker-describe-pipeline-response
- name: DescribeProcessingJobRequest
  property_count: 1
  slug: amazon-sagemaker-describe-processing-job-request
- name: DescribeProcessingJobResponse
  property_count: 21
  slug: amazon-sagemaker-describe-processing-job-response
- name: DescribeProjectOutput
  property_count: 12
  slug: amazon-sagemaker-describe-project-output
- name: DescribeSpaceResponse
  property_count: 13
  slug: amazon-sagemaker-describe-space-response
- name: DescribeStudioLifecycleConfigRequest
  property_count: 1
  slug: amazon-sagemaker-describe-studio-lifecycle-config-request
- name: DescribeStudioLifecycleConfigResponse
  property_count: 6
  slug: amazon-sagemaker-describe-studio-lifecycle-config-response
- name: Endpoint
  property_count: 8
  slug: amazon-sagemaker-endpoint
- name: GetModelPackageGroupPolicyInput
  property_count: 1
  slug: amazon-sagemaker-get-model-package-group-policy-input
- name: GetModelPackageGroupPolicyOutput
  property_count: 1
  slug: amazon-sagemaker-get-model-package-group-policy-output
- name: GetRecordRequest
  property_count: 4
  slug: amazon-sagemaker-get-record-request
- name: ImportHubContentRequest
  property_count: 12
  slug: amazon-sagemaker-import-hub-content-request
- name: InvokeEndpointAsyncInput
  property_count: 11
  slug: amazon-sagemaker-invoke-endpoint-async-input
- name: InvokeEndpointInput
  property_count: 13
  slug: amazon-sagemaker-invoke-endpoint-input
- name: InvokeEndpointWithResponseStreamInput
  property_count: 11
  slug: amazon-sagemaker-invoke-endpoint-with-response-stream-input
- name: ListActionsRequest
  property_count: 8
  slug: amazon-sagemaker-list-actions-request
- name: ListActionsResponse
  property_count: 2
  slug: amazon-sagemaker-list-actions-response
- name: ListAIBenchmarkJobsRequest
  property_count: 8
  slug: amazon-sagemaker-list-aibenchmark-jobs-request
- name: ListAIBenchmarkJobsResponse
  property_count: 2
  slug: amazon-sagemaker-list-aibenchmark-jobs-response
- name: ListAIRecommendationJobsRequest
  property_count: 8
  slug: amazon-sagemaker-list-airecommendation-jobs-request
- name: ListAIRecommendationJobsResponse
  property_count: 2
  slug: amazon-sagemaker-list-airecommendation-jobs-response
- name: ListAIWorkloadConfigsRequest
  property_count: 7
  slug: amazon-sagemaker-list-aiworkload-configs-request
- name: ListAIWorkloadConfigsResponse
  property_count: 2
  slug: amazon-sagemaker-list-aiworkload-configs-response
- name: ListAlgorithmsInput
  property_count: 7
  slug: amazon-sagemaker-list-algorithms-input
- name: ListAlgorithmsOutput
  property_count: 2
  slug: amazon-sagemaker-list-algorithms-output
- name: ListAppImageConfigsRequest
  property_count: 9
  slug: amazon-sagemaker-list-app-image-configs-request
- name: ListAppImageConfigsResponse
  property_count: 2
  slug: amazon-sagemaker-list-app-image-configs-response
- name: ListAppsRequest
  property_count: 7
  slug: amazon-sagemaker-list-apps-request
- name: ListAppsResponse
  property_count: 2
  slug: amazon-sagemaker-list-apps-response
- name: ListArtifactsRequest
  property_count: 8
  slug: amazon-sagemaker-list-artifacts-request
- name: ListArtifactsResponse
  property_count: 2
  slug: amazon-sagemaker-list-artifacts-response
- name: ListAssociationsRequest
  property_count: 11
  slug: amazon-sagemaker-list-associations-request
- name: ListAssociationsResponse
  property_count: 2
  slug: amazon-sagemaker-list-associations-response
- name: ListAutoMLJobsRequest
  property_count: 10
  slug: amazon-sagemaker-list-auto-mljobs-request
- name: ListAutoMLJobsResponse
  property_count: 2
  slug: amazon-sagemaker-list-auto-mljobs-response
- name: ListClusterNodesRequest
  property_count: 9
  slug: amazon-sagemaker-list-cluster-nodes-request
- name: ListClusterSchedulerConfigsRequest
  property_count: 9
  slug: amazon-sagemaker-list-cluster-scheduler-configs-request
- name: ListClusterSchedulerConfigsResponse
  property_count: 2
  slug: amazon-sagemaker-list-cluster-scheduler-configs-response
- name: ListClustersRequest
  property_count: 8
  slug: amazon-sagemaker-list-clusters-request
- name: ListClustersResponse
  property_count: 2
  slug: amazon-sagemaker-list-clusters-response
- name: ListCodeRepositoriesInput
  property_count: 9
  slug: amazon-sagemaker-list-code-repositories-input
- name: ListCodeRepositoriesOutput
  property_count: 2
  slug: amazon-sagemaker-list-code-repositories-output
- name: ListCompilationJobsRequest
  property_count: 10
  slug: amazon-sagemaker-list-compilation-jobs-request
- name: ListCompilationJobsResponse
  property_count: 2
  slug: amazon-sagemaker-list-compilation-jobs-response
- name: ListComputeQuotasRequest
  property_count: 9
  slug: amazon-sagemaker-list-compute-quotas-request
- name: ListComputeQuotasResponse
  property_count: 2
  slug: amazon-sagemaker-list-compute-quotas-response
- name: ListContextsRequest
  property_count: 8
  slug: amazon-sagemaker-list-contexts-request
- name: ListContextsResponse
  property_count: 2
  slug: amazon-sagemaker-list-contexts-response
- name: ListDataQualityJobDefinitionsRequest
  property_count: 8
  slug: amazon-sagemaker-list-data-quality-job-definitions-request
- name: ListDataQualityJobDefinitionsResponse
  property_count: 2
  slug: amazon-sagemaker-list-data-quality-job-definitions-response
- name: ListDeviceFleetsRequest
  property_count: 9
  slug: amazon-sagemaker-list-device-fleets-request
- name: ListDeviceFleetsResponse
  property_count: 2
  slug: amazon-sagemaker-list-device-fleets-response
- name: ListDevicesRequest
  property_count: 5
  slug: amazon-sagemaker-list-devices-request
- name: ListDevicesResponse
  property_count: 2
  slug: amazon-sagemaker-list-devices-response
- name: ListDomainsRequest
  property_count: 2
  slug: amazon-sagemaker-list-domains-request
- name: ListDomainsResponse
  property_count: 2
  slug: amazon-sagemaker-list-domains-response
- name: ListEdgeDeploymentPlansRequest
  property_count: 10
  slug: amazon-sagemaker-list-edge-deployment-plans-request
- name: ListEdgeDeploymentPlansResponse
  property_count: 2
  slug: amazon-sagemaker-list-edge-deployment-plans-response
- name: ListEdgePackagingJobsRequest
  property_count: 11
  slug: amazon-sagemaker-list-edge-packaging-jobs-request
- name: ListEdgePackagingJobsResponse
  property_count: 2
  slug: amazon-sagemaker-list-edge-packaging-jobs-response
- name: ListEndpointConfigsInput
  property_count: 7
  slug: amazon-sagemaker-list-endpoint-configs-input
- name: ListEndpointConfigsOutput
  property_count: 2
  slug: amazon-sagemaker-list-endpoint-configs-output
- name: ListExperimentsRequest
  property_count: 6
  slug: amazon-sagemaker-list-experiments-request
- name: ListExperimentsResponse
  property_count: 2
  slug: amazon-sagemaker-list-experiments-response
- name: ListFeatureGroupsRequest
  property_count: 9
  slug: amazon-sagemaker-list-feature-groups-request
- name: ListFlowDefinitionsRequest
  property_count: 5
  slug: amazon-sagemaker-list-flow-definitions-request
- name: ListFlowDefinitionsResponse
  property_count: 2
  slug: amazon-sagemaker-list-flow-definitions-response
- name: ListHubContentsRequest
  property_count: 10
  slug: amazon-sagemaker-list-hub-contents-request
- name: ListHubsRequest
  property_count: 9
  slug: amazon-sagemaker-list-hubs-request
- name: ListHubsResponse
  property_count: 2
  slug: amazon-sagemaker-list-hubs-response
- name: ListHumanTaskUisRequest
  property_count: 5
  slug: amazon-sagemaker-list-human-task-uis-request
- name: ListHumanTaskUisResponse
  property_count: 2
  slug: amazon-sagemaker-list-human-task-uis-response
- name: ListHyperParameterTuningJobsRequest
  property_count: 10
  slug: amazon-sagemaker-list-hyper-parameter-tuning-jobs-request
- name: ListHyperParameterTuningJobsResponse
  property_count: 2
  slug: amazon-sagemaker-list-hyper-parameter-tuning-jobs-response
- name: ListImageVersionsRequest
  property_count: 9
  slug: amazon-sagemaker-list-image-versions-request
- name: ListImageVersionsResponse
  property_count: 2
  slug: amazon-sagemaker-list-image-versions-response
- name: ListImagesRequest
  property_count: 9
  slug: amazon-sagemaker-list-images-request
- name: ListImagesResponse
  property_count: 2
  slug: amazon-sagemaker-list-images-response
- name: ListInferenceComponentsInput
  property_count: 12
  slug: amazon-sagemaker-list-inference-components-input
- name: ListInferenceComponentsOutput
  property_count: 2
  slug: amazon-sagemaker-list-inference-components-output
- name: ListInferenceExperimentsRequest
  property_count: 11
  slug: amazon-sagemaker-list-inference-experiments-request
- name: ListInferenceExperimentsResponse
  property_count: 2
  slug: amazon-sagemaker-list-inference-experiments-response
- name: ListInferenceRecommendationsJobsRequest
  property_count: 12
  slug: amazon-sagemaker-list-inference-recommendations-jobs-request
- name: ListInferenceRecommendationsJobsResponse
  property_count: 2
  slug: amazon-sagemaker-list-inference-recommendations-jobs-response
- name: ListJobsRequest
  property_count: 11
  slug: amazon-sagemaker-list-jobs-request
- name: ListJobsResponse
  property_count: 2
  slug: amazon-sagemaker-list-jobs-response
- name: ListLabelingJobsForWorkteamRequest
  property_count: 8
  slug: amazon-sagemaker-list-labeling-jobs-for-workteam-request
- name: ListLabelingJobsForWorkteamResponse
  property_count: 2
  slug: amazon-sagemaker-list-labeling-jobs-for-workteam-response
- name: ListLabelingJobsRequest
  property_count: 10
  slug: amazon-sagemaker-list-labeling-jobs-request
- name: ListLabelingJobsResponse
  property_count: 2
  slug: amazon-sagemaker-list-labeling-jobs-response
- name: ListMlflowAppsRequest
  property_count: 10
  slug: amazon-sagemaker-list-mlflow-apps-request
- name: ListMlflowAppsResponse
  property_count: 2
  slug: amazon-sagemaker-list-mlflow-apps-response
- name: ListMlflowTrackingServersRequest
  property_count: 8
  slug: amazon-sagemaker-list-mlflow-tracking-servers-request
- name: ListMlflowTrackingServersResponse
  property_count: 2
  slug: amazon-sagemaker-list-mlflow-tracking-servers-response
- name: ListModelBiasJobDefinitionsRequest
  property_count: 8
  slug: amazon-sagemaker-list-model-bias-job-definitions-request
- name: ListModelBiasJobDefinitionsResponse
  property_count: 2
  slug: amazon-sagemaker-list-model-bias-job-definitions-response
- name: ListModelCardExportJobsRequest
  property_count: 10
  slug: amazon-sagemaker-list-model-card-export-jobs-request
- name: ListModelCardExportJobsResponse
  property_count: 2
  slug: amazon-sagemaker-list-model-card-export-jobs-response
- name: ListModelCardsRequest
  property_count: 8
  slug: amazon-sagemaker-list-model-cards-request
- name: ListModelCardsResponse
  property_count: 2
  slug: amazon-sagemaker-list-model-cards-response
- name: ListModelExplainabilityJobDefinitionsRequest
  property_count: 8
  slug: amazon-sagemaker-list-model-explainability-job-definitions-request
- name: ListModelExplainabilityJobDefinitionsResponse
  property_count: 2
  slug: amazon-sagemaker-list-model-explainability-job-definitions-response
- name: ListModelPackageGroupsInput
  property_count: 8
  slug: amazon-sagemaker-list-model-package-groups-input
- name: ListModelPackageGroupsOutput
  property_count: 2
  slug: amazon-sagemaker-list-model-package-groups-output
- name: ListModelPackagesInput
  property_count: 10
  slug: amazon-sagemaker-list-model-packages-input
- name: ListModelQualityJobDefinitionsRequest
  property_count: 8
  slug: amazon-sagemaker-list-model-quality-job-definitions-request
- name: ListModelQualityJobDefinitionsResponse
  property_count: 2
  slug: amazon-sagemaker-list-model-quality-job-definitions-response
- name: ListMonitoringExecutionsRequest
  property_count: 15
  slug: amazon-sagemaker-list-monitoring-executions-request
- name: ListMonitoringSchedulesRequest
  property_count: 13
  slug: amazon-sagemaker-list-monitoring-schedules-request
- name: ListMonitoringSchedulesResponse
  property_count: 2
  slug: amazon-sagemaker-list-monitoring-schedules-response
- name: ListNotebookInstanceLifecycleConfigsInput
  property_count: 9
  slug: amazon-sagemaker-list-notebook-instance-lifecycle-configs-input
- name: ListOptimizationJobsRequest
  property_count: 11
  slug: amazon-sagemaker-list-optimization-jobs-request
- name: ListOptimizationJobsResponse
  property_count: 2
  slug: amazon-sagemaker-list-optimization-jobs-response
- name: ListPartnerAppsRequest
  property_count: 2
  slug: amazon-sagemaker-list-partner-apps-request
- name: ListPartnerAppsResponse
  property_count: 2
  slug: amazon-sagemaker-list-partner-apps-response
- name: ListPipelineExecutionsRequest
  property_count: 8
  slug: amazon-sagemaker-list-pipeline-executions-request
- name: ListPipelineExecutionsResponse
  property_count: 2
  slug: amazon-sagemaker-list-pipeline-executions-response
- name: ListPipelinesRequest
  property_count: 8
  slug: amazon-sagemaker-list-pipelines-request
- name: ListPipelinesResponse
  property_count: 2
  slug: amazon-sagemaker-list-pipelines-response
- name: ListProcessingJobsRequest
  property_count: 10
  slug: amazon-sagemaker-list-processing-jobs-request
- name: ListProcessingJobsResponse
  property_count: 2
  slug: amazon-sagemaker-list-processing-jobs-response
- name: ListProjectsInput
  property_count: 7
  slug: amazon-sagemaker-list-projects-input
- name: ListProjectsOutput
  property_count: 2
  slug: amazon-sagemaker-list-projects-output
- name: ListSpacesRequest
  property_count: 6
  slug: amazon-sagemaker-list-spaces-request
- name: ListSpacesResponse
  property_count: 2
  slug: amazon-sagemaker-list-spaces-response
- name: ListStudioLifecycleConfigsRequest
  property_count: 10
  slug: amazon-sagemaker-list-studio-lifecycle-configs-request
- name: ListStudioLifecycleConfigsResponse
  property_count: 2
  slug: amazon-sagemaker-list-studio-lifecycle-configs-response
- name: ListTagsInput
  property_count: 3
  slug: amazon-sagemaker-list-tags-input
- name: ListTagsOutput
  property_count: 2
  slug: amazon-sagemaker-list-tags-output
- name: Model
  property_count: 5
  slug: amazon-sagemaker-model
- name: NotebookInstance
  property_count: 11
  slug: amazon-sagemaker-notebook-instance
- name: NotebookInstance
  property_count: 11
  slug: amazon-sagemaker-notebookinstance
- name: PutModelPackageGroupPolicyInput
  property_count: 2
  slug: amazon-sagemaker-put-model-package-group-policy-input
- name: PutModelPackageGroupPolicyOutput
  property_count: 1
  slug: amazon-sagemaker-put-model-package-group-policy-output
- name: PutRecordRequest
  property_count: 4
  slug: amazon-sagemaker-put-record-request
- name: RegisterDevicesRequest
  property_count: 3
  slug: amazon-sagemaker-register-devices-request
- name: SearchTrainingPlanOfferingsRequest
  property_count: 9
  slug: amazon-sagemaker-search-training-plan-offerings-request
- name: StartEdgeDeploymentStageRequest
  property_count: 2
  slug: amazon-sagemaker-start-edge-deployment-stage-request
- name: StartPipelineExecutionRequest
  property_count: 11
  slug: amazon-sagemaker-start-pipeline-execution-request
- name: StopAIBenchmarkJobResponse
  property_count: 1
  slug: amazon-sagemaker-stop-aibenchmark-job-response
- name: StopAIRecommendationJobResponse
  property_count: 1
  slug: amazon-sagemaker-stop-airecommendation-job-response
- name: StopEdgeDeploymentStageRequest
  property_count: 2
  slug: amazon-sagemaker-stop-edge-deployment-stage-request
- name: StopEdgePackagingJobRequest
  property_count: 1
  slug: amazon-sagemaker-stop-edge-packaging-job-request
- name: StopInferenceExperimentRequest
  property_count: 5
  slug: amazon-sagemaker-stop-inference-experiment-request
- name: StopJobRequest
  property_count: 2
  slug: amazon-sagemaker-stop-job-request
- name: StopPipelineExecutionRequest
  property_count: 2
  slug: amazon-sagemaker-stop-pipeline-execution-request
- name: TagResourceRequest
  property_count: 2
  slug: amazon-sagemaker-tag-resource-request
- name: Tag
  property_count: 2
  slug: amazon-sagemaker-tag
- name: TrainingJob
  property_count: 18
  slug: amazon-sagemaker-training-job
- name: TrainingJob
  property_count: 18
  slug: amazon-sagemaker-trainingjob
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-sagemaker-untag-resource-request
- name: UpdateActionRequest
  property_count: 5
  slug: amazon-sagemaker-update-action-request
- name: UpdateAppImageConfigRequest
  property_count: 4
  slug: amazon-sagemaker-update-app-image-config-request
- name: UpdateArtifactRequest
  property_count: 4
  slug: amazon-sagemaker-update-artifact-request
- name: UpdateClusterRequest
  property_count: 11
  slug: amazon-sagemaker-update-cluster-request
- name: UpdateClusterSchedulerConfigRequest
  property_count: 4
  slug: amazon-sagemaker-update-cluster-scheduler-config-request
- name: UpdateClusterSchedulerConfigResponse
  property_count: 2
  slug: amazon-sagemaker-update-cluster-scheduler-config-response
- name: UpdateCodeRepositoryInput
  property_count: 2
  slug: amazon-sagemaker-update-code-repository-input
- name: UpdateComputeQuotaRequest
  property_count: 6
  slug: amazon-sagemaker-update-compute-quota-request
- name: UpdateComputeQuotaResponse
  property_count: 2
  slug: amazon-sagemaker-update-compute-quota-response
- name: UpdateContextRequest
  property_count: 4
  slug: amazon-sagemaker-update-context-request
- name: UpdateDeviceFleetRequest
  property_count: 5
  slug: amazon-sagemaker-update-device-fleet-request
- name: UpdateDevicesRequest
  property_count: 2
  slug: amazon-sagemaker-update-devices-request
- name: UpdateDomainRequest
  property_count: 10
  slug: amazon-sagemaker-update-domain-request
- name: UpdateExperimentRequest
  property_count: 3
  slug: amazon-sagemaker-update-experiment-request
- name: UpdateHubContentReferenceRequest
  property_count: 4
  slug: amazon-sagemaker-update-hub-content-reference-request
- name: UpdateHubContentRequest
  property_count: 9
  slug: amazon-sagemaker-update-hub-content-request
- name: UpdateHubRequest
  property_count: 4
  slug: amazon-sagemaker-update-hub-request
- name: UpdateHubResponse
  property_count: 1
  slug: amazon-sagemaker-update-hub-response
- name: UpdateImageRequest
  property_count: 5
  slug: amazon-sagemaker-update-image-request
- name: UpdateImageVersionRequest
  property_count: 12
  slug: amazon-sagemaker-update-image-version-request
- name: UpdateInferenceComponentInput
  property_count: 5
  slug: amazon-sagemaker-update-inference-component-input
- name: UpdateInferenceExperimentRequest
  property_count: 6
  slug: amazon-sagemaker-update-inference-experiment-request
- name: UpdateMlflowAppRequest
  property_count: 7
  slug: amazon-sagemaker-update-mlflow-app-request
- name: UpdateMlflowTrackingServerRequest
  property_count: 7
  slug: amazon-sagemaker-update-mlflow-tracking-server-request
- name: UpdateModelCardRequest
  property_count: 3
  slug: amazon-sagemaker-update-model-card-request
- name: UpdateModelPackageInput
  property_count: 12
  slug: amazon-sagemaker-update-model-package-input
- name: UpdateMonitoringScheduleRequest
  property_count: 2
  slug: amazon-sagemaker-update-monitoring-schedule-request
- name: UpdatePartnerAppRequest
  property_count: 11
  slug: amazon-sagemaker-update-partner-app-request
- name: UpdatePipelineExecutionRequest
  property_count: 4
  slug: amazon-sagemaker-update-pipeline-execution-request
- name: UpdatePipelineRequest
  property_count: 8
  slug: amazon-sagemaker-update-pipeline-request
- name: UpdateProjectInput
  property_count: 5
  slug: amazon-sagemaker-update-project-input
- name: UpdateSpaceRequest
  property_count: 4
  slug: amazon-sagemaker-update-space-request
json_structures:
- name: Amazon SageMaker Endpoint Structure
  property_count: 8
  slug: amazon-sagemaker-endpoint-structure
- name: Amazon SageMaker Model Structure
  property_count: 5
  slug: amazon-sagemaker-model-structure
- name: Amazon SageMaker Notebook Instance Structure
  property_count: 11
  slug: amazon-sagemaker-notebook-instance-structure
- name: Amazon SageMaker Structure
  property_count: 0
  slug: amazon-sagemaker-structure
- name: Amazon SageMaker Tag Structure
  property_count: 2
  slug: amazon-sagemaker-tag-structure
- name: Amazon SageMaker Training Job Structure
  property_count: 18
  slug: amazon-sagemaker-training-job-structure
jsonld:
- class_count: 5
  name: Amazon Sagemaker Context
  property_count: 49
  slug: amazon-sagemaker-context
layout: provider
mcp_servers:
- description: AWS Labs MCP server for SageMaker AI; currently tools for managing SageMaker HyperPod clusters (EKS or Slurm). Read-only by default; --allow-write enables mutating operations.
  name: Amazon SageMaker AI MCP Server
  slug: amazon-sagemaker-ai-mcp-server
modified: '2026-09-16'
name: Amazon SageMaker
nav: Providers
network: true
overview: 'Amazon SageMaker is listed with 82 APIs on the [APIs.io](https://apis.io/) network, including Endpoints API, Models API, Notebook Instances API, and 79 more. Tagged areas include Artificial Intelligence, Amazon Web Services, Inference, Machine Learning, and MLOps.


  The Amazon SageMaker catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon SageMaker''s developer surface includes CLI, signup flow, authentication, developer portal, getting-started guide, documentation, API reference, and 88 more developer resources.'
plans:
- name: Amazon SageMaker Plans Pricing
  plan_count: 6
  slug: amazon-sagemaker-plans-pricing
- name: Amazon SageMaker Price Estimates
  plan_count: 0
  slug: amazon-sagemaker-price-estimates
random_paper: 35
rate_limits:
- limit_count: 5
  name: Amazon SageMaker Rate Limits
  slug: amazon-sagemaker-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon SageMaker — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-sagemaker-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Amazon SageMaker API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: amazon-sagemaker-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Amazon SageMaker API Rules
  rule_count: 26
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 14
  slug: amazon-sagemaker-spectral-rules
score:
  band: exemplar
  composite: 78.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: base
      contribution: -1.18
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 76.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.88
  coverage:
    artifact_dirs: 48
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 84.8
    developer_ergonomics: 80.2
    discoverability: 83.3
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  open_source:
    applies: true
    score: 65.0
  previous_composite: 78.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 77
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-sagemaker/amazon-sagemaker-2026-06-20T171815.png
security:
- kind: authentication
  name: Amazon SageMaker Authentication
  slug: amazon-sagemaker-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon SageMaker Domain Security
  slug: amazon-sagemaker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon SageMaker Vulnerability Disclosure
  slug: amazon-sagemaker-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon SageMaker Trust Center
  slug: amazon-sagemaker-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-sagemaker
tags:
- Artificial Intelligence
- Amazon Web Services
- Inference
- Machine Learning
- MLOps
- Training
- Model Training
use_cases:
- description: Build custom generative AI applications using proprietary data with foundation model fine-tuning.
  name: Generative AI Applications
- description: Train and deploy ML models across the entire machine learning lifecycle from exploration to production.
  name: ML Model Development
- description: Query and analyze data across unified sources with built-in SQL analytics and data processing.
  name: Data Analytics
- description: Manage data and AI artifacts with fine-grained security controls and compliance tooling.
  name: Enterprise AI Governance
- description: Build and deploy computer vision models for image classification, object detection, and segmentation.
  name: Computer Vision
- description: Train and deploy NLP models for text classification, entity recognition, and language generation.
  name: Natural Language Processing
- description: Build real-time fraud detection models with low-latency inference endpoints.
  name: Fraud Detection
- description: Deploy ML models on edge devices for predictive maintenance use cases.
  name: Predictive Maintenance
website: https://aws.amazon.com/sagemaker/
---
