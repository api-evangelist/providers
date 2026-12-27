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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 105
  human_in_the_loop: 0
  name: Crusoe Agentic Access
  operation_count: 245
  slug: crusoe-agentic-access
  summary_line: 245 operations · 105 acting
api_count: 2
apis:
- description: OpenAI-compatible inference API from the Crusoe Intelligence Foundry. Send chat/completions and embeddings requests to Crusoe-hosted open models (DeepSeek, Llama, Gemma, GLM, Kimi, Nemotron and others
  name: Crusoe Managed Inference API
  slug: crusoe-managed-inference-api
- description: First-party, read-only Model Context Protocol server published by Crusoe as the npm package @crusoeai/cloud-mcp and as a downloadable Claude Desktop extension bundle. Runs over stdio, inherits credent
  name: Crusoe Cloud MCP Server
  slug: crusoe-cloud-mcp-server
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Audit Logs API from Crusoe — 1 operation(s) for audit logs.
  name: Crusoe Audit Logs API
  phrasing_intents:
  - id: getAuditLogs
    intent: List audit log entries for an organization
    question: Who changed resources in my Crusoe organization recently?
  phrasing_ops: 1
  slug: crusoe-audit-logs-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The AutoCluster Operations API from Crusoe — 2 operation(s) for autocluster operations.
  name: Crusoe AutoCluster Operations API
  phrasing_intents:
  - id: listAutoClusterOperations
    intent: List AutoCluster operations
    question: What operations have been run on my Kubernetes AutoCluster?
  - id: getAutoClusterOperation
    intent: Get an AutoCluster operation
    question: What is the status of a specific AutoCluster operation?
  phrasing_ops: 2
  slug: crusoe-autocluster-operations-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The AutoClusters API from Crusoe — 2 operation(s) for autoclusters.
  name: Crusoe Auto Clusters API
  phrasing_intents:
  - id: getAutoClustersConfig
    intent: Get a cluster's AutoClusters config
    question: What alert handling defaults does my cluster use for AutoClusters?
  - id: updateAutoClustersConfig
    intent: Update a cluster's AutoClusters config
    question: How do I make AutoClusters fall back to project reservations?
  - id: remediateVM
    intent: Remediate a VM in a cluster
    question: How do I replace a failed VM in a cluster with AutoClusters?
  phrasing_ops: 3
  slug: crusoe-autoclusters-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Billing API from Crusoe — 3 operation(s) for billing.
  name: Crusoe Billing API
  phrasing_intents:
  - id: getBillingCosts
    intent: Get daily spend per project
    question: How much has each project in my organization spent today?
  - id: getBillingExportProductline
    intent: Export product-line costs as CSV
    question: Can I export product-line costs for a date range as a CSV?
  - id: getBillingOptions
    intent: Get recent non-reservation costs
    question: What have I spent on non-reserved resources recently?
  phrasing_ops: 3
  slug: crusoe-billing-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Capacities API from Crusoe — 1 operation(s) for capacities.
  name: Crusoe Capacities API
  phrasing_intents:
  - id: listSliceCapacities
    intent: List available Crusoe Cloud capacity
    question: Which Crusoe Cloud capacity slices are available in a location?
  phrasing_ops: 1
  slug: crusoe-capacities-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Ccr API from Crusoe — 8 operation(s) for ccr.
  name: Crusoe Ccr API
  phrasing_intents:
  - id: listSupportedLocations
    intent: List container registry locations
    question: Which locations can I host container registry repositories in?
  - id: listSupportedProviders
    intent: List upstream registry providers
    question: Which upstream registry providers can I pull images from?
  - id: createCcrToken
    intent: Create a limited-scope CCR token
    question: How do I get a short-lived token to authenticate to the container registry?
  - id: listCcrRepositories
    intent: List container registry repositories in a project
    question: Which container registry repositories exist in my project?
  - id: createCcrRepository
    intent: Create a container registry repository
    question: How do I create a container registry repository in a project?
  - id: deleteCcrRepository
    intent: Delete a container registry repository
    question: How do I delete a container registry repository?
  - id: getCcrRepository
    intent: Get a container registry repository
    question: What are the details of one CCR repository?
  - id: updateCcrRepositoryCredentials
    intent: Update upstream registry credentials
    question: How do I rotate the upstream registry credentials for a CCR repository?
  phrasing_ops: 13
  slug: crusoe-ccr-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Container Registry API from Crusoe — 8 operation(s) for container registry.
  name: Crusoe Container Registry API
  phrasing_intents:
  - id: listSupportedLocations
    intent: List container registry hosting locations
    question: In which locations can I host container registry repositories?
  - id: listSupportedProviders
    intent: List upstream registry providers for pull-through cache
    question: Which upstream registry providers can I use for a pull-through-cache repository?
  - id: createCcrToken
    intent: Create a limited-scope registry token
    question: How do I get a short-lived token to authenticate to the container registry?
  - id: listCcrRepositories
    intent: List container registry repositories in a project
    question: Which container registry repositories exist in my project?
  - id: createCcrRepository
    intent: Create a container registry repository
    question: How do I create a new container registry repository in a project?
  - id: deleteCcrRepository
    intent: Delete a container registry repository
    question: How do I delete a container registry repository from my project?
  - id: getCcrRepository
    intent: Get a container registry repository
    question: What are the details of one container registry repository in my project?
  - id: updateCcrRepositoryCredentials
    intent: Update upstream registry credentials for a repository
    question: How do I change the username and password a registry repository uses to pull from upstream?
  phrasing_ops: 13
  slug: crusoe-container-registry-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Custom Image Operations API from Crusoe — 2 operation(s) for custom image operations.
  name: Crusoe Custom Image Operations API
  phrasing_intents:
  - id: listCustomImagesOperations
    intent: List custom image operations
    question: Which custom image operations are in progress or completed in my project?
  - id: getCustomImagesOperation
    intent: Get a custom image operation
    question: What is the status of one custom image operation?
  phrasing_ops: 2
  slug: crusoe-custom-image-operations-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The CustomImages API from Crusoe — 3 operation(s) for customimages.
  name: Crusoe Custom Images API
  phrasing_intents:
  - id: listCustomImages
    intent: List custom machine images in a project
    question: Which custom images have I uploaded to a project?
  - id: customImagePost
    intent: Create a custom image from a disk
    question: How do I turn a disk into a reusable custom image?
  - id: customImageDelete
    intent: Delete a custom image
    question: How do I remove a custom image I no longer need?
  - id: getCustomImage
    intent: Get a custom image
    question: What are the details of one custom image in my project?
  - id: customImagePatch
    intent: Update a custom image's description
    question: Can I change the description of an existing custom image?
  - id: customImageEditTags
    intent: Replace a custom image's tags
    question: How do I replace all the tags on a custom image?
  phrasing_ops: 6
  slug: crusoe-customimages-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Disk Operations API from Crusoe — 2 operation(s) for disk operations.
  name: Crusoe Disk Operations API
  phrasing_intents:
  - id: listStorageDisksOperations
    intent: Check status of disk operations
    question: Which disk creation or deletion operations are in progress or completed?
  - id: getStorageDisksOperation
    intent: Check one disk operation
    question: Did a specific disk operation finish?
  phrasing_ops: 2
  slug: crusoe-disk-operations-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Disks API from Crusoe — 2 operation(s) for disks.
  name: Crusoe Disks API
  phrasing_intents:
  - id: listDisks
    intent: List disks in a project
    question: Which persistent disks exist in my Crusoe Cloud project?
  - id: createDisk
    intent: Create a persistent SSD disk
    question: How do I create a new persistent SSD disk in a project?
  - id: deleteDisk
    intent: Delete a disk
    question: How do I delete a disk from my project?
  - id: getDisk
    intent: Get a disk's details
    question: What size and status does one disk in my project have?
  - id: resizeDisk
    intent: Resize a disk
    question: Can I resize an existing disk to a larger size?
  phrasing_ops: 5
  slug: crusoe-disks-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Entities API from Crusoe — 1 operation(s) for entities.
  name: Crusoe Entities API
  phrasing_intents:
  - id: getOrganizations
    intent: List organizations I belong to
    question: Which Crusoe Cloud organizations does my user account belong to?
  - id: updateOrganization
    intent: Update an organization's details
    question: How do I change the billing address of an organization I own?
  phrasing_ops: 2
  slug: crusoe-entities-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Feature Flags API from Crusoe — 1 operation(s) for feature flags.
  name: Crusoe Feature Flags API
  phrasing_intents:
  - id: getFeatureFlags
    intent: Get feature flags for the logged-in user
    question: Which feature flags are enabled for me right now?
  phrasing_ops: 1
  slug: crusoe-feature-flags-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Foundry API from Crusoe — 16 operation(s) for foundry.
  name: Crusoe Foundry API
  phrasing_intents:
  - id: listFoundryCredentials
    intent: List Foundry credentials in a project
    question: Which Foundry credentials exist in my project?
  - id: createFoundryCredential
    intent: Create a Foundry credential
    question: How do I add a new API key to Foundry?
  - id: deleteFoundryCredential
    intent: Delete a Foundry credential
    question: How do I remove an old API key from Foundry?
  - id: getFoundryCredential
    intent: Get a Foundry credential
    question: What are the details of one Foundry credential?
  - id: updateFoundryCredential
    intent: Update a Foundry credential's description
    question: Can I rename the description of a Foundry credential?
  - id: listFoundryDeployedModels
    intent: List models deployed for Foundry inference
    question: Which models am I currently deploying for Foundry inference?
  - id: getFoundryDeployedModelsActivity
    intent: Get the Foundry deployed models activity feed
    question: What has happened to my deployed Foundry models recently?
  - id: getFoundryDeployedModelsProgress
    intent: Get Foundry deployed model deployment progress
    question: How far along are my Foundry model deployments?
  phrasing_ops: 24
  slug: crusoe-foundry-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The IB Networks API from Crusoe — 2 operation(s) for ib networks.
  name: Crusoe IB Networks API
  phrasing_intents:
  - id: listIBNetworks
    intent: List InfiniBand networks in a project
    question: Which InfiniBand networks exist in my Crusoe Cloud project?
  - id: getIBNetwork
    intent: Get one InfiniBand network
    question: What are the details of a specific InfiniBand network?
  phrasing_ops: 2
  slug: crusoe-ib-networks-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The IB Partitions API from Crusoe — 2 operation(s) for ib partitions.
  name: Crusoe IB Partitions API
  phrasing_intents:
  - id: listIBPartitions
    intent: List InfiniBand partitions in a project
    question: Which InfiniBand partitions exist in my Crusoe Cloud project?
  - id: createIBPartition
    intent: Create an InfiniBand partition
    question: How do I create a new InfiniBand partition in a project?
  - id: deleteIBPartition
    intent: Delete an InfiniBand partition
    question: How do I remove an InfiniBand partition from a project?
  - id: getIBPartition
    intent: Get an InfiniBand partition
    question: What are the details of one InfiniBand partition?
  phrasing_ops: 4
  slug: crusoe-ib-partitions-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Identities API from Crusoe — 1 operation(s) for identities.
  name: Crusoe Identities API
  phrasing_intents:
  - id: getUserIdentity
    intent: Get my user identity
    question: What name and role are stored for the user I'm logged in as?
  - id: updateUserIdentity
    intent: Update my user identity
    question: How do I change the name on my user identity?
  phrasing_ops: 2
  slug: crusoe-identities-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Images API from Crusoe — 2 operation(s) for images.
  name: Crusoe Images API
  phrasing_intents:
  - id: listImages
    intent: List available compute images
    question: Which operating system images are available for my compute instances?
  - id: getImage
    intent: Get details of one compute image
    question: What details are available for a specific image?
  phrasing_ops: 2
  slug: crusoe-images-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Instance Groups API from Crusoe — 2 operation(s) for instance groups.
  name: Crusoe Instance Groups API
  phrasing_intents:
  - id: listInstanceGroups
    intent: List instance groups in a project
    question: Which instance groups exist in my Crusoe Cloud project?
  - id: createInstanceGroup
    intent: Create an instance group
    question: How do I create a new instance group from an instance template?
  - id: deleteInstanceGroup
    intent: Delete an instance group
    question: How do I delete an instance group from a project?
  - id: getInstanceGroup
    intent: Get an instance group
    question: What are the details of one instance group in my project?
  - id: patchInstanceGroup
    intent: Update an instance group
    question: Can I change the instance template an existing instance group uses?
  phrasing_ops: 5
  slug: crusoe-instance-groups-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Instance Templates API from Crusoe — 2 operation(s) for instance templates.
  name: Crusoe Instance Templates API
  phrasing_intents:
  - id: listInstanceTemplates
    intent: List instance templates in a project
    question: Which VM instance templates exist in my project?
  - id: createInstanceTemplate
    intent: Create an instance template
    question: How do I save a reusable template for VMs with a startup script?
  - id: deleteInstanceTemplate
    intent: Delete an instance template
    question: How do I remove an instance template I no longer use?
  - id: getInstanceTemplate
    intent: Get an instance template
    question: What VM type and disks does a particular instance template use?
  phrasing_ops: 4
  slug: crusoe-instance-templates-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Internal Load Balancer Operations API from Crusoe — 2 operation(s) for internal load balancer operations.
  name: Crusoe Internal Load Balancer Operations API
  phrasing_intents:
  - id: listNetworkingLoadBalancersOperations
    intent: List internal load balancer operations
    question: Which internal load balancer operations are in progress or completed in my project?
  - id: getNetworkingLoadBalancersOperation
    intent: Get an internal load balancer operation
    question: What is the status of one internal load balancer operation?
  phrasing_ops: 2
  slug: crusoe-internal-load-balancer-operations-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Internal Load Balancers API from Crusoe — 2 operation(s) for internal load balancers.
  name: Crusoe Internal Load Balancers API
  phrasing_intents:
  - id: listLoadBalancers
    intent: List internal load balancers in a project
    question: Which internal load balancers exist in my project?
  - id: createLoadBalancer
    intent: Create an internal load balancer
    question: How do I create an internal load balancer for my backend targets?
  - id: deleteLoadBalancer
    intent: Delete an internal load balancer
    question: How do I remove an internal load balancer from my project?
  - id: getLoadBalancer
    intent: Get an internal load balancer
    question: What are the details of one internal load balancer in my project?
  - id: patchLoadBalancer
    intent: Update an internal load balancer
    question: How do I change the health check on an existing internal load balancer?
  phrasing_ops: 5
  slug: crusoe-internal-load-balancers-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Kubernetes Cluster Operations API from Crusoe — 2 operation(s) for kubernetes cluster operations.
  name: Crusoe Kubernetes Cluster Operations API
  phrasing_intents:
  - id: listKubernetesClustersOperations
    intent: Check status of Kubernetes cluster operations
    question: Has my Kubernetes cluster upgrade finished?
  - id: getKubernetesClustersOperation
    intent: Check one Kubernetes cluster operation
    question: What is the status of a single Kubernetes cluster operation?
  phrasing_ops: 2
  slug: crusoe-kubernetes-cluster-operations-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Kubernetes Clusters API from Crusoe — 3 operation(s) for kubernetes clusters.
  name: Crusoe Kubernetes Clusters API
  phrasing_intents:
  - id: listClusters
    intent: List Kubernetes clusters in a project
    question: Which Kubernetes clusters exist in my Crusoe Cloud project?
  - id: createCluster
    intent: Create a Kubernetes cluster
    question: How do I spin up a new Kubernetes cluster in a location?
  - id: deleteCluster
    intent: Delete a Kubernetes cluster
    question: How do I tear down a Kubernetes cluster?
  - id: getCluster
    intent: Get a Kubernetes cluster's details
    question: What are the details of one Kubernetes cluster?
  - id: updateCluster
    intent: Update a Kubernetes cluster's configuration
    question: How do I change the kube-apiserver extra arguments on a cluster?
  - id: getClusterCredentials
    intent: Get credentials to authenticate to a cluster
    question: How do I get credentials to access a Kubernetes cluster?
  phrasing_ops: 6
  slug: crusoe-kubernetes-clusters-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Kubernetes Node Pool Operations API from Crusoe — 2 operation(s) for kubernetes node pool operations.
  name: Crusoe Kubernetes Node Pool Operations API
  phrasing_intents:
  - id: listKubernetesNodePoolsOperations
    intent: List Kubernetes node pool operations
    question: Which asynchronous operations have been run on my Kubernetes node pools?
  - id: getKubernetesNodePoolsOperation
    intent: Get a Kubernetes node pool operation
    question: Has a specific Kubernetes node pool operation finished?
  phrasing_ops: 2
  slug: crusoe-kubernetes-node-pool-operations-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Kubernetes Node Pools API from Crusoe — 5 operation(s) for kubernetes node pools.
  name: Crusoe Kubernetes Node Pools API
  phrasing_intents:
  - id: listNodePools
    intent: List Kubernetes node pools in a project
    question: Which Kubernetes node pools exist in my project?
  - id: createNodePool
    intent: Create a Kubernetes node pool
    question: How do I add a new node pool to a Kubernetes cluster?
  - id: deleteNodePool
    intent: Delete a Kubernetes node pool
    question: How do I remove a node pool from a Kubernetes cluster?
  - id: getNodePool
    intent: Get a Kubernetes node pool
    question: What is the configuration of one Kubernetes node pool?
  - id: updateNodePool
    intent: Update a Kubernetes node pool
    question: How do I change the number of nodes in an existing node pool?
  - id: cancelNodePoolRotate
    intent: Cancel a node pool rotation
    question: How do I stop a node pool rotation that is in progress?
  - id: getNodePoolRotateStatus
    intent: Check a node pool's rotation status
    question: Is my node pool currently being rotated?
  - id: rotateNodePool
    intent: Rotate nodes in a node pool
    question: How do I replace nodes in a Kubernetes node pool gradually?
  phrasing_ops: 9
  slug: crusoe-kubernetes-node-pools-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Kubernetes Support Access API from Crusoe — 1 operation(s) for kubernetes support access.
  name: Crusoe Kubernetes Support Access API
  phrasing_intents:
  - id: getSupportSettings
    intent: Get a Kubernetes cluster's support access settings
    question: Is support access enabled for my Kubernetes cluster?
  - id: updateSupportSettings
    intent: Turn support access on or off for a cluster
    question: How do I give Crusoe support team access to my Kubernetes cluster?
  phrasing_ops: 2
  slug: crusoe-kubernetes-support-access-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Kubernetes Versions API from Crusoe — 1 operation(s) for kubernetes versions.
  name: Crusoe Kubernetes Versions API
  phrasing_intents:
  - id: listKubernetesVersions
    intent: List Kubernetes versions available in a project
    question: Which Kubernetes versions can I deploy in my project?
  phrasing_ops: 1
  slug: crusoe-kubernetes-versions-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The LimitedUsageAPIKey API from Crusoe — 1 operation(s) for limitedusageapikey.
  name: Crusoe Limited Usage API Key API
  phrasing_intents:
  - id: deleteLimitedUsageAPIKey
    intent: Delete a limited usage API key
    question: How do I revoke a limited usage API key?
  - id: getLimitedUsageAPIKeys
    intent: List my limited usage API keys
    question: Which limited usage API keys do I have?
  - id: createLimitedUsageAPIKey
    intent: Create a limited usage API key
    question: How do I create an API key limited to a certain usage?
  phrasing_ops: 3
  slug: crusoe-limitedusageapikey-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Load Balancer Operations API from Crusoe — 2 operation(s) for load balancer operations.
  name: Crusoe Load Balancer Operations API
  phrasing_intents:
  - id: listExternalLoadBalancerOperations
    intent: Check status of external load balancer operations
    question: Has the external load balancer change I requested finished?
  - id: getExternalLoadBalancerOperation
    intent: Get one external load balancer operation
    question: What is the status of a single external load balancer operation?
  phrasing_ops: 2
  slug: crusoe-load-balancer-operations-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Load Balancers API from Crusoe — 2 operation(s) for load balancers.
  name: Crusoe Load Balancers API
  phrasing_intents:
  - id: listExternalLoadBalancers
    intent: List external load balancers
    question: Which external load balancers exist in my project?
  - id: createExternalLoadBalancer
    intent: Create an external load balancer
    question: How do I create an external load balancer that listens on specific ports?
  - id: deleteExternalLoadBalancer
    intent: Delete an external load balancer
    question: How do I remove an external load balancer from my project?
  - id: getExternalLoadBalancer
    intent: Get an external load balancer
    question: What are the details of one external load balancer?
  - id: updateExternalLoadBalancer
    intent: Update an external load balancer
    question: Can I change the ports or backends of an existing external load balancer?
  phrasing_ops: 5
  slug: crusoe-load-balancers-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Locations API from Crusoe — 1 operation(s) for locations.
  name: Crusoe Locations API
  phrasing_intents:
  - id: listLocations
    intent: List Crusoe Cloud hosting locations
    question: Which Crusoe Cloud locations can I host resources in?
  phrasing_ops: 1
  slug: crusoe-locations-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The MFA API from Crusoe — 1 operation(s) for mfa.
  name: Crusoe MFA API
  phrasing_intents:
  - id: getMFA
    intent: List MFA methods enabled for an organization
    question: Which multi-factor authentication methods are enabled for my organization?
  - id: updateMFA
    intent: Set required MFA methods for an organization
    question: How do I require certain MFA methods for my organization?
  phrasing_ops: 2
  slug: crusoe-mfa-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The NVLink Domains API from Crusoe — 1 operation(s) for nvlink domains.
  name: Crusoe NVLink Domains API
  phrasing_intents:
  - id: listNvlinkDomains
    intent: List NVLink domains in a project
    question: Which NVLink domains are available for my project?
  phrasing_ops: 1
  slug: crusoe-nvlink-domains-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Observability API from Crusoe — 5 operation(s) for observability.
  name: Crusoe Observability API
  phrasing_intents:
  - id: scrapeMetrics
    intent: Scrape Prometheus metrics for a project
    question: How do I export Prometheus metrics from a Crusoe Cloud project for my monitoring system?
  - id: queryTimeseriesSimplified
    intent: Query a resource's metrics over time
    question: How do I get a time series for a specific resource like an API or database?
  - id: queryTimeseries
    intent: Evaluate a PromQL expression at an instant
    question: How do I evaluate a PromQL expression against my metrics right now?
  - id: queryTimeseriesRange
    intent: Query metrics over a time range with PromQL
    question: How do I get a PromQL time series for a metric over a range?
  - id: queryTimeseriesWithParameters
    intent: Query metrics with functions and ranges
    question: How do I get the rate of a metric over a time range?
  phrasing_ops: 5
  slug: crusoe-observability-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Projects API from Crusoe — 2 operation(s) for projects.
  name: Crusoe Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects in an organization
    question: Which projects do I belong to or own in Crusoe Cloud?
  - id: createProject
    intent: Create a project
    question: How do I create a new project in an organization?
  - id: updateProject
    intent: Rename a project
    question: How do I rename an existing project?
  - id: deleteProject
    intent: Delete a project and its VMs
    question: What happens to VMs when I delete a project?
  - id: getProject
    intent: Get a project's details
    question: What are the details of a specific project?
  phrasing_ops: 5
  slug: crusoe-projects-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Quotas API from Crusoe — 2 operation(s) for quotas.
  name: Crusoe Quotas API
  phrasing_intents:
  - id: listOrgQuotas
    intent: List an organization's quota limits and usage
    question: What is my organization's current quota usage and maximum allowed?
  - id: listProjectQuotas
    intent: List a project's quota limits and usage
    question: What is the current quota usage and maximum for a project?
  phrasing_ops: 2
  slug: crusoe-quotas-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Reservations API from Crusoe — 4 operation(s) for reservations.
  name: Crusoe Reservations API
  phrasing_intents:
  - id: getReservations
    intent: List an organization's reservations
    question: Which GPU reservations does my organization have?
  - id: getReservationsGPUTracking
    intent: Get GPU tracking data for an organization
    question: How much GPU time has my organization used?
  - id: getLatestGPUTracking
    intent: Get the latest GPU tracking data
    question: What is the latest utilization tracking for my organization's GPUs?
  - id: getReservation
    intent: Get one reservation
    question: What are the details of a specific reservation?
  phrasing_ops: 4
  slug: crusoe-reservations-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The RoleBindings API from Crusoe — 2 operation(s) for rolebindings.
  name: Crusoe Role Bindings API
  phrasing_intents:
  - id: listRoleBindings
    intent: List role bindings
    question: Which roles is a given user bound to?
  - id: applyRoleBindings
    intent: Set a user's role bindings atomically
    question: How do I give a user several roles and remove others in one step?
  phrasing_ops: 2
  slug: crusoe-rolebindings-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Roles API from Crusoe — 1 operation(s) for roles.
  name: Crusoe Roles API
  phrasing_intents:
  - id: listRoles
    intent: List roles in my organization
    question: Which IAM roles exist in my Crusoe Cloud organization?
  phrasing_ops: 1
  slug: crusoe-roles-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The SCIM API from Crusoe — 4 operation(s) for scim.
  name: Crusoe SCIM API
  phrasing_intents:
  - id: listSCIMIntegrations
    intent: List SCIM integrations for an org
    question: Which SCIM integrations are configured for my organization?
  - id: createSCIMIntegration
    intent: Create a SCIM integration
    question: How do I connect an identity provider to Crusoe Cloud with SCIM?
  - id: deleteSCIMIntegration
    intent: Delete a SCIM integration
    question: How do I remove a SCIM integration?
  - id: getSCIMIntegration
    intent: Get a SCIM integration
    question: What identity provider and status does a SCIM integration have?
  - id: updateSCIMIntegration
    intent: Update a SCIM integration's status
    question: Can I pause or resume a SCIM integration?
  - id: listSCIMIntegrationTokens
    intent: List tokens for a SCIM integration
    question: Which access keys exist for a SCIM integration?
  - id: createSCIMIntegrationToken
    intent: Create a token for a SCIM integration
    question: How do I generate a new access key for a SCIM integration?
  - id: deleteSCIMIntegrationToken
    intent: Delete a token from a SCIM integration
    question: How do I revoke an access key from a SCIM integration?
  phrasing_ops: 8
  slug: crusoe-scim-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Slurm Cluster Operations API from Crusoe — 2 operation(s) for slurm cluster operations.
  name: Crusoe Slurm Cluster Operations API
  phrasing_intents:
  - id: listSlurmClusterOperations
    intent: Check status of Slurm cluster operations
    question: Which asynchronous operations have been run on my Slurm clusters?
  - id: getSlurmClusterOperation
    intent: Get one Slurm cluster operation
    question: What is the status of a specific Slurm cluster operation?
  phrasing_ops: 2
  slug: crusoe-slurm-cluster-operations-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Slurm Clusters API from Crusoe — 2 operation(s) for slurm clusters.
  name: Crusoe Slurm Clusters API
  phrasing_intents:
  - id: listSlurmClusters
    intent: List Slurm clusters in a project
    question: Which Slurm clusters exist in my Crusoe Cloud project?
  - id: createSlurmCluster
    intent: Create a Slurm cluster
    question: How do I spin up a Slurm cluster for HPC in my project?
  - id: deleteSlurmCluster
    intent: Delete a Slurm cluster
    question: How do I tear down a Slurm cluster I no longer need?
  - id: getSlurmCluster
    intent: Get a Slurm cluster
    question: What is the state of one Slurm cluster in my project?
  phrasing_ops: 4
  slug: crusoe-slurm-clusters-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Slurm Nodeset Operations API from Crusoe — 2 operation(s) for slurm nodeset operations.
  name: Crusoe Slurm Nodeset Operations API
  phrasing_intents:
  - id: listSlurmNodesetsOperations
    intent: List Slurm nodeset operations
    question: Which Slurm nodeset operations are in progress or failed?
  - id: getSlurmNodesetOperation
    intent: Get a Slurm nodeset operation
    question: What is the status of one Slurm nodeset operation?
  phrasing_ops: 2
  slug: crusoe-slurm-nodeset-operations-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Slurm Nodesets API from Crusoe — 2 operation(s) for slurm nodesets.
  name: Crusoe Slurm Nodesets API
  phrasing_intents:
  - id: listSlurmNodesets
    intent: List Slurm nodesets in a cluster
    question: Which Slurm nodesets exist in my project's cluster?
  - id: createSlurmNodeset
    intent: Create a Slurm nodeset
    question: How do I spin up a new Slurm nodeset in my cluster?
  - id: deleteSlurmNodeset
    intent: Delete a Slurm nodeset
    question: How do I tear down a Slurm nodeset I no longer need?
  - id: getSlurmNodeset
    intent: Get a Slurm nodeset
    question: What VM type and node count does one nodeset have?
  - id: updateSlurmNodeset
    intent: Resize a Slurm nodeset
    question: Can I scale an existing Slurm nodeset up or down?
  phrasing_ops: 5
  slug: crusoe-slurm-nodesets-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Snapshot Operations API from Crusoe — 2 operation(s) for snapshot operations.
  name: Crusoe Snapshot Operations API
  phrasing_intents:
  - id: listStorageSnapshotsOperations
    intent: Check status of snapshot operations
    question: What snapshot operations are in progress or completed for a volume?
  - id: getStorageSnapshotsOperation
    intent: Get one snapshot operation's status
    question: Has a specific snapshot operation finished?
  phrasing_ops: 2
  slug: crusoe-snapshot-operations-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Snapshots API from Crusoe — 2 operation(s) for snapshots.
  name: Crusoe Snapshots API
  phrasing_intents:
  - id: listDiskSnapshots
    intent: List disk snapshots in a project
    question: Which disk snapshots exist in my Crusoe Cloud project?
  - id: createDiskSnapshot
    intent: Snapshot a disk
    question: How do I take a snapshot of a disk in a project?
  - id: deleteDiskSnapshot
    intent: Delete a disk snapshot
    question: How do I delete a disk snapshot I no longer need?
  - id: getDiskSnapshot
    intent: Get a disk snapshot
    question: What are the details of one disk snapshot?
  - id: renameDiskSnapshot
    intent: Rename a disk snapshot
    question: Can I rename an existing disk snapshot?
  phrasing_ops: 5
  slug: crusoe-snapshots-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The SSH Keys API from Crusoe — 1 operation(s) for ssh keys.
  name: Crusoe SSH Keys API
  phrasing_intents:
  - id: deleteSSHKey
    intent: Delete an SSH public key
    question: How do I remove an SSH public key I no longer use?
  - id: getSSHKeys
    intent: List my registered SSH public keys
    question: Which SSH public keys have I registered for my account?
  - id: createSSHKey
    intent: Register a new SSH public key
    question: How do I add a new SSH public key to my account?
  phrasing_ops: 3
  slug: crusoe-ssh-keys-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The SSO API from Crusoe — 3 operation(s) for sso.
  name: Crusoe SSO API
  phrasing_intents:
  - id: listSSOProviders
    intent: List SSO providers for an org
    question: Which SSO providers are configured for my organization?
  - id: createSSOProvider
    intent: Add an SSO provider to an org
    question: How do I add an identity provider to my organization?
  - id: deleteSSOProvider
    intent: Remove an SSO provider from an org
    question: How do I remove an identity provider from my organization?
  - id: updateUserSSOEnforcement
    intent: Enforce SSO for users
    question: How do I require SSO for specific users?
  phrasing_ops: 4
  slug: crusoe-sso-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Tokens API from Crusoe — 1 operation(s) for tokens.
  name: Crusoe Tokens API
  phrasing_intents:
  - id: deleteToken
    intent: Delete an API token
    question: How do I revoke an API token?
  - id: getTokens
    intent: List my API tokens
    question: Which API tokens have I created?
  - id: createToken
    intent: Create an API token
    question: How do I generate a new API token?
  phrasing_ops: 3
  slug: crusoe-tokens-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The Usage API from Crusoe — 3 operation(s) for usage.
  name: Crusoe Usage API
  phrasing_intents:
  - id: getUsage
    intent: Get project-level usage for Crusoe Cloud products
    question: How much has each project in my Crusoe Cloud organization used?
  - id: getUsageExport
    intent: Export resource-level usage for Crusoe Cloud products
    question: Can I export every resource's usage across projects and regions?
  - id: getUsageOptions
    intent: List filter options for usage reports
    question: Which projects, products and regions can I filter usage reports by?
  phrasing_ops: 3
  slug: crusoe-usage-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The VM Operations API from Crusoe — 2 operation(s) for vm operations.
  name: Crusoe VM Operations API
  phrasing_intents:
  - id: listComputeVMsInstancesOperations
    intent: List async operations on VM instances
    question: Which long-running operations have been started on my VM instances?
  - id: getComputeVMsInstancesOperation
    intent: Get a VM instance operation
    question: Has a specific VM instance operation finished?
  phrasing_ops: 2
  slug: crusoe-vm-operations-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The VPC Firewall Rule Operations API from Crusoe — 2 operation(s) for vpc firewall rule operations.
  name: Crusoe VPC Firewall Rule Operations API
  phrasing_intents:
  - id: listNetworkingVPCFirewallRulesOperations
    intent: Check status of VPC firewall rule operations
    question: Which VPC firewall rule operations are in progress or done in my project?
  - id: getNetworkingVPCFirewallRulesOperation
    intent: Get a VPC firewall rule operation
    question: What is the status of one VPC firewall rule operation?
  phrasing_ops: 2
  slug: crusoe-vpc-firewall-rule-operations-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The VPC Firewall Rules API from Crusoe — 2 operation(s) for vpc firewall rules.
  name: Crusoe VPC Firewall Rules API
  phrasing_intents:
  - id: listVPCFirewallRules
    intent: List VPC firewall rules
    question: What firewall rules are applied to my VPC?
  - id: createVPCFirewallRule
    intent: Create a VPC firewall rule
    question: How do I allow HTTP traffic into my VPC?
  - id: deleteVPCFirewallRule
    intent: Delete a VPC firewall rule
    question: How do I remove a firewall rule from my VPC?
  - id: getVPCFirewallRule
    intent: Get a VPC firewall rule
    question: What ports and protocols does a specific VPC firewall rule allow?
  - id: patchVPCFirewallRule
    intent: Update a VPC firewall rule
    question: Can I change the source ports on an existing VPC firewall rule?
  phrasing_ops: 5
  slug: crusoe-vpc-firewall-rules-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The VPC Network Operations API from Crusoe — 2 operation(s) for vpc network operations.
  name: Crusoe VPC Network Operations API
  phrasing_intents:
  - id: listNetworkingVPCNetworksOperations
    intent: Check status of VPC network operations
    question: Which VPC network operations are in progress or completed in my project?
  - id: getNetworkingVPCNetworksOperation
    intent: Get a VPC network operation
    question: What is the status of one VPC network operation?
  phrasing_ops: 2
  slug: crusoe-vpc-network-operations-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The VPC Networks API from Crusoe — 2 operation(s) for vpc networks.
  name: Crusoe VPC Networks API
  phrasing_intents:
  - id: listVPCNetworks
    intent: List VPC networks in a project
    question: Which VPC networks exist in my Crusoe Cloud project?
  - id: createVPCNetwork
    intent: Create a VPC network
    question: How do I create a new VPC network with a CIDR range?
  - id: deleteVPCNetwork
    intent: Delete a VPC network
    question: How do I delete a VPC network from my project?
  - id: getVPCNetwork
    intent: Get a VPC network
    question: What are the details of one VPC network?
  - id: patchVPCNetwork
    intent: Rename a VPC network
    question: Can I rename an existing VPC network?
  phrasing_ops: 5
  slug: crusoe-vpc-networks-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The VPC Subnet Operations API from Crusoe — 2 operation(s) for vpc subnet operations.
  name: Crusoe VPC Subnet Operations API
  phrasing_intents:
  - id: listNetworkingVPCSubnetsOperations
    intent: List VPC subnet operations
    question: Which VPC subnet operations are in progress or completed in my project?
  - id: getNetworkingVPCSubnetsOperation
    intent: Get a VPC subnet operation
    question: Has a specific VPC subnet operation finished?
  phrasing_ops: 2
  slug: crusoe-vpc-subnet-operations-api
- baseURL: https://api.cloud.crusoe.ai/v1
  baseurl_source: declared
  description: The VPC Subnets API from Crusoe — 2 operation(s) for vpc subnets.
  name: Crusoe VPC Subnets API
  phrasing_intents:
  - id: listVPCSubnets
    intent: List VPC subnets in a project
    question: Which subnets exist in my VPC networking project?
  - id: createVPCSubnet
    intent: Create a subnet in a VPC network
    question: How do I create a new subnet in a VPC network on Crusoe Cloud?
  - id: deleteVPCSubnet
    intent: Delete a VPC subnet
    question: How do I remove a subnet from my VPC project?
  - id: getVPCSubnet
    intent: Get a VPC subnet
    question: What are the details of one subnet in my VPC project?
  - id: patchVPCSubnet
    intent: Rename or change a subnet's NAT gateway
    question: Can I rename a subnet after it's created?
  phrasing_ops: 5
  slug: crusoe-vpc-subnets-api
- description: The Crusoe Cloud API is the primary control plane for provisioning and managing GPU compute, storage, networking, Kubernetes clusters, identity, and billing on Crusoe's vertically integrated AI cloud.
  name: Crusoe Cloud API
  slug: cloud-api
- baseURL: https://api.inference.crusoecloud.com/v1
  baseurl_source: declared
  description: The VMs API from Crusoe — 6 operation(s) for vms.
  name: Crusoe V Ms API
  phrasing_intents:
  - id: bulkCreateInstance
    intent: Create many VMs at once
    question: How do I spin up a whole batch of VMs in one request?
  - id: listInstances
    intent: List VMs in a project
    question: Which VMs exist in my project right now?
  - id: createInstance
    intent: Create a single VM
    question: How do I launch one VM with a custom image and SSH key?
  - id: deleteInstance
    intent: Delete a VM
    question: How do I delete a VM from my project?
  - id: getInstance
    intent: Get a VM's details
    question: What are the details of one VM in my project?
  - id: updateInstance
    intent: Start, stop or resize a VM
    question: How do I start or stop a VM?
  - id: updateInstanceAttachDisks
    intent: Attach disks to a VM
    question: How do I attach additional disks to a running VM?
  - id: updateInstanceDetachDisks
    intent: Detach disks from a VM
    question: How do I detach disks from a VM?
  phrasing_ops: 9
  slug: crusoe-vms-api
- baseURL: https://api.inference.crusoecloud.com/v1
  baseurl_source: declared
  description: The S3 Buckets API from Crusoe — 7 operation(s) for s3 buckets.
  name: Crusoe S3 Buckets API
  phrasing_intents:
  - id: listS3Buckets
    intent: List S3 buckets in a project
    question: Which S3 buckets exist in my Crusoe Cloud project?
  - id: createS3Bucket
    intent: Create an S3 bucket
    question: How do I create a new S3 bucket in a project?
  - id: getS3BucketsCount
    intent: Count S3 buckets in a project
    question: How many S3 buckets does my project have?
  - id: getS3BucketsQuotaRequest
    intent: Get S3 bucket quota for a project
    question: What is my S3 bucket quota in Crusoe Cloud?
  - id: deleteS3Bucket
    intent: Delete an S3 bucket
    question: How do I delete an S3 bucket from a project?
  - id: getS3Bucket
    intent: Get an S3 bucket
    question: What are the details of one S3 bucket in my project?
  - id: updateS3BucketTags
    intent: Replace the tags on an S3 bucket
    question: How do I retag an existing S3 bucket?
  - id: enableS3BucketObjectLock
    intent: Enable object lock on an S3 bucket
    question: How do I turn on object lock on an existing S3 bucket?
  phrasing_ops: 10
  slug: crusoe-s3-buckets-api
- baseURL: https://api.inference.crusoecloud.com/v1
  baseurl_source: declared
  description: The S3 Keys API from Crusoe — 2 operation(s) for s3 keys.
  name: Crusoe S3 Keys API
  phrasing_intents:
  - id: listS3Keys
    intent: List S3 access keys in an organization
    question: Which S3 access keys exist in my Crusoe organization?
  - id: createS3Key
    intent: Create an S3 access key
    question: How do I generate a new S3 access key for my organization?
  - id: deleteS3Key
    intent: Delete an S3 access key
    question: How do I revoke an S3 access key I no longer need?
  phrasing_ops: 3
  slug: crusoe-s3-keys-api
artifact_total: 140
asyncapis:
- description: ''
  name: Crusoe Webhooks
  slug: crusoe-webhooks
collections:
- collection_type: open
  name: Crusoe Audit Logs API
  slug: open-crusoe-audit-logs-api
- collection_type: open
  name: Crusoe AutoCluster Operations API
  slug: open-crusoe-autocluster-operations-api
- collection_type: open
  name: Crusoe Auto Clusters API
  slug: open-crusoe-autoclusters-api
- collection_type: open
  name: Crusoe Billing API
  slug: open-crusoe-billing-api
- collection_type: open
  name: Crusoe Capacities API
  slug: open-crusoe-capacities-api
- collection_type: open
  name: Crusoe Ccr API
  slug: open-crusoe-ccr-api
- collection_type: open
  name: Crusoe Container Registry API
  slug: open-crusoe-container-registry-api
- collection_type: open
  name: Crusoe Custom Image Operations API
  slug: open-crusoe-custom-image-operations-api
- collection_type: open
  name: Crusoe Custom Images API
  slug: open-crusoe-customimages-api
- collection_type: open
  name: Crusoe Disk Operations API
  slug: open-crusoe-disk-operations-api
- collection_type: open
  name: Crusoe Disks API
  slug: open-crusoe-disks-api
- collection_type: open
  name: Crusoe Entities API
  slug: open-crusoe-entities-api
- collection_type: open
  name: Crusoe Feature Flags API
  slug: open-crusoe-feature-flags-api
- collection_type: open
  name: Crusoe Foundry API
  slug: open-crusoe-foundry-api
- collection_type: open
  name: Crusoe IB Networks API
  slug: open-crusoe-ib-networks-api
- collection_type: open
  name: Crusoe IB Partitions API
  slug: open-crusoe-ib-partitions-api
- collection_type: open
  name: Crusoe Identities API
  slug: open-crusoe-identities-api
- collection_type: open
  name: Crusoe Images API
  slug: open-crusoe-images-api
- collection_type: open
  name: Crusoe Instance Groups API
  slug: open-crusoe-instance-groups-api
- collection_type: open
  name: Crusoe Instance Templates API
  slug: open-crusoe-instance-templates-api
- collection_type: open
  name: Crusoe Internal Load Balancer Operations API
  slug: open-crusoe-internal-load-balancer-operations-api
- collection_type: open
  name: Crusoe Internal Load Balancers API
  slug: open-crusoe-internal-load-balancers-api
- collection_type: open
  name: Crusoe Kubernetes Cluster Operations API
  slug: open-crusoe-kubernetes-cluster-operations-api
- collection_type: open
  name: Crusoe Kubernetes Clusters API
  slug: open-crusoe-kubernetes-clusters-api
- collection_type: open
  name: Crusoe Kubernetes Node Pool Operations API
  slug: open-crusoe-kubernetes-node-pool-operations-api
- collection_type: open
  name: Crusoe Kubernetes Node Pools API
  slug: open-crusoe-kubernetes-node-pools-api
- collection_type: open
  name: Crusoe Kubernetes Support Access API
  slug: open-crusoe-kubernetes-support-access-api
- collection_type: open
  name: Crusoe Kubernetes Versions API
  slug: open-crusoe-kubernetes-versions-api
- collection_type: open
  name: Crusoe Limited Usage API Key API
  slug: open-crusoe-limitedusageapikey-api
- collection_type: open
  name: Crusoe Load Balancer Operations API
  slug: open-crusoe-load-balancer-operations-api
- collection_type: open
  name: Crusoe Load Balancers API
  slug: open-crusoe-load-balancers-api
- collection_type: open
  name: Crusoe Locations API
  slug: open-crusoe-locations-api
- collection_type: open
  name: Crusoe MFA API
  slug: open-crusoe-mfa-api
- collection_type: open
  name: Crusoe NVLink Domains API
  slug: open-crusoe-nvlink-domains-api
- collection_type: open
  name: Crusoe Observability API
  slug: open-crusoe-observability-api
- collection_type: open
  name: Crusoe Projects API
  slug: open-crusoe-projects-api
- collection_type: open
  name: Crusoe Quotas API
  slug: open-crusoe-quotas-api
- collection_type: open
  name: Crusoe Reservations API
  slug: open-crusoe-reservations-api
- collection_type: open
  name: Crusoe Role Bindings API
  slug: open-crusoe-rolebindings-api
- collection_type: open
  name: Crusoe Roles API
  slug: open-crusoe-roles-api
- collection_type: open
  name: Crusoe S3 Buckets API
  slug: open-crusoe-s3buckets-api
- collection_type: open
  name: Crusoe S3 Keys API
  slug: open-crusoe-s3keys-api
- collection_type: open
  name: Crusoe SCIM API
  slug: open-crusoe-scim-api
- collection_type: open
  name: Crusoe Slurm Cluster Operations API
  slug: open-crusoe-slurm-cluster-operations-api
- collection_type: open
  name: Crusoe Slurm Clusters API
  slug: open-crusoe-slurm-clusters-api
- collection_type: open
  name: Crusoe Slurm Nodeset Operations API
  slug: open-crusoe-slurm-nodeset-operations-api
- collection_type: open
  name: Crusoe Slurm Nodesets API
  slug: open-crusoe-slurm-nodesets-api
- collection_type: open
  name: Crusoe Snapshot Operations API
  slug: open-crusoe-snapshot-operations-api
- collection_type: open
  name: Crusoe Snapshots API
  slug: open-crusoe-snapshots-api
- collection_type: open
  name: Crusoe SSH Keys API
  slug: open-crusoe-ssh-keys-api
- collection_type: open
  name: Crusoe SSO API
  slug: open-crusoe-sso-api
- collection_type: open
  name: Crusoe Tokens API
  slug: open-crusoe-tokens-api
- collection_type: open
  name: Crusoe Usage API
  slug: open-crusoe-usage-api
- collection_type: open
  name: Crusoe VM Operations API
  slug: open-crusoe-vm-operations-api
- collection_type: open
  name: Crusoe V Ms API
  slug: open-crusoe-vms-api
- collection_type: open
  name: Crusoe VPC Firewall Rule Operations API
  slug: open-crusoe-vpc-firewall-rule-operations-api
- collection_type: open
  name: Crusoe VPC Firewall Rules API
  slug: open-crusoe-vpc-firewall-rules-api
- collection_type: open
  name: Crusoe VPC Network Operations API
  slug: open-crusoe-vpc-network-operations-api
- collection_type: open
  name: Crusoe VPC Networks API
  slug: open-crusoe-vpc-networks-api
- collection_type: open
  name: Crusoe VPC Subnet Operations API
  slug: open-crusoe-vpc-subnet-operations-api
- collection_type: open
  name: Crusoe VPC Subnets API
  slug: open-crusoe-vpc-subnets-api
common:
- group: commercial
  href: https://artifacts.apis.io/crusoe/plans/crusoe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crusoe-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/crusoe/capabilities/crusoe-capability-edges.yml
  title: Crusoe Business Capability Map
  type: CapabilityMap
  url: capabilities/crusoe-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.crusoe.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.crusoe.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.crusoecloud.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.crusoecloud.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.crusoecloud.com/quickstart/overview
- group: operate
  title: ''
  type: Support
  url: https://docs.crusoecloud.com/resources/support
- group: company
  title: ''
  type: Blog
  url: https://www.crusoe.ai/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/crusoecloud
- group: commercial
  title: ''
  type: Pricing
  url: https://www.crusoe.ai/cloud/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.crusoecloud.com/signup
- group: start
  title: ''
  type: Login
  url: https://console.crusoecloud.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.crusoe.ai/#terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.crusoe.ai/#cloud-privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.crusoecloud.com
- group: operate
  href: https://artifacts.apis.io/crusoe/changelog/crusoe-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crusoe-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.crusoecloud.com/resources/deprecation_notices
- group: design
  href: https://artifacts.apis.io/crusoe/lifecycle/crusoe-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crusoe-lifecycle.yml
- group: auth
  title: ''
  type: Security
  url: https://www.crusoe.ai/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/crusoe/security/crusoe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crusoe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/crusoe/security/crusoe-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/crusoe-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.crusoe.ai/
- group: auth
  href: https://artifacts.apis.io/crusoe/security/crusoe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crusoe-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/crusoe/well-known/crusoe-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/crusoe-security.txt
- group: agent
  href: https://artifacts.apis.io/crusoe/well-known/crusoe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crusoe-well-known.yml
- group: auth
  href: https://artifacts.apis.io/crusoe/authentication/crusoe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crusoe-authentication.yml
- group: design
  href: https://artifacts.apis.io/crusoe/conventions/crusoe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crusoe-conventions.yml
- group: design
  href: https://artifacts.apis.io/crusoe/conformance/crusoe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crusoe-conformance.yml
- group: design
  href: https://artifacts.apis.io/crusoe/errors/crusoe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crusoe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crusoe/data-model/crusoe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crusoe-data-model.yml
- group: build
  href: https://artifacts.apis.io/crusoe/packages/crusoe-packages.yml
  title: ''
  type: Packages
  url: packages/crusoe-packages.yml
- group: build
  href: https://artifacts.apis.io/crusoe/packages/crusoe-packages.yml
  title: ''
  type: SDKs
  url: packages/crusoe-packages.yml
- group: build
  href: https://artifacts.apis.io/crusoe/cli/crusoe-cli.yml
  title: ''
  type: CLI
  url: cli/crusoe-cli.yml
- group: agent
  href: https://artifacts.apis.io/crusoe/mcp/crusoe-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crusoe-mcp.yml
- group: design
  href: https://artifacts.apis.io/crusoe/asyncapi/crusoe-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/crusoe-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/crusoe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/crusoe/agentic-access/crusoe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crusoe-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/crusoe/llms/crusoe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crusoe-llms.txt
- group: other
  href: https://artifacts.apis.io/crusoe/overlays/crusoe-cloud-api-gateway-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crusoe-cloud-api-gateway-v1-overlay.yaml
- group: operate
  title: ''
  type: SLA
  url: https://legal.crusoe.ai/#service-level-agreements
- group: company
  title: ''
  type: Website
  url: https://crusoe.ai/
- group: company
  title: ''
  type: Blog
  url: https://crusoe.ai/blog
- group: commercial
  href: https://artifacts.apis.io/crusoe/terms/crusoe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crusoe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crusoe/privacy/crusoe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crusoe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crusoe/compliance/crusoe-compliance.yml
  title: ''
  type: Attestations
  url: compliance/crusoe-compliance.yml
- group: other
  href: https://artifacts.apis.io/crusoe/eligibility/crusoe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crusoe-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/crusoe/data-license/crusoe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crusoe-data-license.yml
created: '2026-08-04'
description: Crusoe is a vertically integrated "AI factory" company that designs, builds, and operates energy-first AI infrastructure, and sells it as Crusoe Cloud — a GPU cloud for training, fine-tuning, and inference. The public developer surface is the Crusoe Cloud API Gateway, a REST API at api.cloud.crusoe.ai covering virtual machines, instance groups and templates, block storage disks and snapshots, S3-compatible object storage, custom images, a container registry, VPC networking and load balancers, InfiniBand partitions and NVLink domains, Crusoe Managed Kubernetes and Slurm clusters, capacity reservations, IAM role bindings, SCIM/SSO, quotas, audit logs, usage and billing. Alongside it, the Intelligence Foundry exposes an OpenAI-compatible Managed Inference API for serverless inference, serverless fine-tuning, and self-serve deployments of open models. Crusoe also ships a first-party CLI, a Terraform provider, a Go API client, and a read-only Crusoe Cloud MCP server for AI assistants.
  Founded 2018, headquartered in Denver, Colorado.
finops:
- has_sources: true
  method: derived
  name: Crusoe Finops
  primary_unit: gpu-hour
  service_category: ''
  slug: crusoe-finops
  template: false
image: https://www.crusoe.ai/favicon.ico
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 41 tools listed.
  name: Crusoe MCP Server
  slug: crusoe-cloud
modified: '2026-08-04'
name: Crusoe
nav: Providers
network: true
overview: 'Crusoe publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 64 APIs, including Audit Logs API, AutoCluster Operations API, Auto Clusters API, and 61 more. Tagged areas include AI Infrastructure, Cloud Computing, GPU Compute, Machine Learning, and Inference.


  The Crusoe catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Crusoe''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 41 more developer resources.'
plans:
- name: Crusoe Plans Pricing
  plan_count: 22
  slug: crusoe-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Crusoe API Rules
  rule_count: 46
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 11
  slug: crusoe-rules
score:
  band: strong
  composite: 63.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.51
      facet: regulatory
      mean: 13.2
      score: 29.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.56
  coverage:
    artifact_dirs: 43
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 56.6
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 63.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 61
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 29.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/crusoe/crusoe-2026-08-07T163934.png
security:
- kind: authentication
  name: Crusoe Authentication
  slug: crusoe-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: Crusoe Domain Security
  slug: crusoe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Crusoe Vulnerability Disclosure
  slug: crusoe-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Crusoe Trust Center
  slug: crusoe-trust-center
  summary_line: SOC 2 Type II, SOC 2 Type I, ISO 27001, ISO 42001, GDPR
skill_count: 5
skills:
- name: Audit Crusoe Cloud usage, quotas, spend and access
  slug: crusoe-audit-usage-and-quotas
  url: https://artifacts.apis.io/crusoe/skills/crusoe-audit-usage-and-quotas.md
- name: Deploy a model on the Crusoe Intelligence Foundry
  slug: crusoe-deploy-inference-model
  url: https://artifacts.apis.io/crusoe/skills/crusoe-deploy-inference-model.md
- name: Launch a GPU VM on Crusoe Cloud
  slug: crusoe-launch-gpu-vm
  url: https://artifacts.apis.io/crusoe/skills/crusoe-launch-gpu-vm.md
- name: Create, attach, resize and snapshot Crusoe Cloud block storage
  slug: crusoe-manage-block-storage
  url: https://artifacts.apis.io/crusoe/skills/crusoe-manage-block-storage.md
- name: Provision a Crusoe Managed Kubernetes cluster with a GPU node pool
  slug: crusoe-provision-kubernetes-cluster
  url: https://artifacts.apis.io/crusoe/skills/crusoe-provision-kubernetes-cluster.md
slug: crusoe
tags:
- AI Infrastructure
- Cloud Computing
- GPU Compute
- Machine Learning
- Inference
- Kubernetes
- Object Storage
- Infrastructure-as-a-Service
- Energy
- MCP
website: https://www.crusoe.ai/
---
