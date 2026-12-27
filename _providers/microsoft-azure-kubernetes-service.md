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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 6
  name: Azure Kubernetes Service Agentic Access
  operation_count: 130
  slug: microsoft-azure-kubernetes-service-agentic-access
  summary_line: 130 operations · 73 acting · 6 human-in-the-loop
api_count: 4
apis:
- description: REST API for managing planned maintenance configurations, used to configure when updates can be deployed to an AKS managed cluster.
  name: Azure Kubernetes Service Maintenance Configurations API
  slug: azure-kubernetes-service-maintenance-configurations-api
- description: REST API for creating, updating, deleting, and managing node pool snapshots in AKS, including listing snapshots by resource group.
  name: Azure Kubernetes Service Snapshots API
  slug: azure-kubernetes-service-snapshots-api
- description: REST API for managing private endpoint connections for AKS clusters, enabling secure private network access to the cluster API server.
  name: Azure Kubernetes Service Private Endpoint Connections API
  slug: azure-kubernetes-service-private-endpoint-connections-api
- description: REST API for managing trusted access role bindings that give Azure services secure access to AKS API server using system-assigned managed identities.
  name: Azure Kubernetes Service Trusted Access Role Bindings API
  slug: azure-kubernetes-service-trusted-access-role-bindings-api
- description: Kubernetes API accessible via kubectl for cluster operations.
  name: Azure Kubernetes Service Kubectl API
  slug: azure-kubernetes-service-kubectl-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AutoUpgradeProfileOperations API from Azure Kubernetes Service — 1 operation(s) for autoupgradeprofileoperations.
  name: Azure Kubernetes Service Auto Upgrade Profile Operations API
  phrasing_intents:
  - id: AutoUpgradeProfileOperations_GenerateUpdateRun
    intent: Generate an update run for an auto upgrade profile
    question: How do I kick off an update run for an auto upgrade profile?
  phrasing_ops: 1
  slug: microsoft-azure-kubernetes-service-autoupgradeprofileoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AutoUpgradeProfiles API from Azure Kubernetes Service — 2 operation(s) for autoupgradeprofiles.
  name: Azure Kubernetes Service Auto Upgrade Profiles API
  phrasing_intents:
  - id: AutoUpgradeProfiles_ListByFleet
    intent: List auto upgrade profiles for a fleet
    question: Which auto upgrade profiles are configured for my Kubernetes fleet?
  - id: AutoUpgradeProfiles_Get
    intent: Get an auto upgrade profile
    question: What settings does one auto upgrade profile for my fleet have?
  - id: AutoUpgradeProfiles_CreateOrUpdate
    intent: Create or update an auto upgrade profile
    question: How do I set up automatic upgrades for my fleet?
  - id: AutoUpgradeProfiles_Delete
    intent: Delete an auto upgrade profile
    question: How do I remove an auto upgrade profile from my fleet?
  phrasing_ops: 4
  slug: microsoft-azure-kubernetes-service-autoupgradeprofiles-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ClusterMeshProfiles API from Azure Kubernetes Service — 3 operation(s) for clustermeshprofiles.
  name: Azure Kubernetes Service Cluster Mesh Profiles API
  phrasing_intents:
  - id: ClusterMeshProfiles_ListByFleet
    intent: List cluster mesh profiles in a fleet
    question: Which cluster mesh profiles are configured for my fleet?
  - id: ClusterMeshProfiles_Get
    intent: Get a cluster mesh profile
    question: What settings does a specific cluster mesh profile hold?
  - id: ClusterMeshProfiles_CreateOrUpdate
    intent: Create or update a cluster mesh profile
    question: How do I create a cluster mesh profile for my fleet?
  - id: ClusterMeshProfiles_Delete
    intent: Delete a cluster mesh profile
    question: Can I delete a cluster mesh profile from a fleet?
  - id: ClusterMeshProfiles_Apply
    intent: Apply a cluster mesh profile to fleet members
    question: How do I apply a cluster mesh profile to selected fleet members?
  phrasing_ops: 5
  slug: microsoft-azure-kubernetes-service-clustermeshprofiles-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DeploymentSafeguards API from Azure Kubernetes Service — 2 operation(s) for deploymentsafeguards.
  name: Azure Kubernetes Service Deployment Safeguards API
  phrasing_intents:
  - id: DeploymentSafeguards_List
    intent: List deployment safeguards on a resource
    question: Which deployment safeguards are configured on my AKS resource?
  - id: DeploymentSafeguards_Get
    intent: Get the default deployment safeguard
    question: What does the default deployment safeguard on my resource look like?
  - id: DeploymentSafeguards_Create
    intent: Create or update the default deployment safeguard
    question: How do I turn on deployment safeguards for a cluster?
  - id: DeploymentSafeguards_Delete
    intent: Delete the default deployment safeguard
    question: Can I remove deployment safeguards from a resource?
  phrasing_ops: 4
  slug: microsoft-azure-kubernetes-service-deploymentsafeguards-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FleetManagedNamespaces API from Azure Kubernetes Service — 2 operation(s) for fleetmanagednamespaces.
  name: Azure Kubernetes Service Fleet Managed Namespaces API
  phrasing_intents:
  - id: FleetManagedNamespaces_ListByFleet
    intent: List managed namespaces in a fleet
    question: Which managed namespaces are registered in my Kubernetes Fleet?
  - id: FleetManagedNamespaces_Get
    intent: Get a fleet-managed namespace
    question: What are the details of one managed namespace in my fleet?
  - id: FleetManagedNamespaces_CreateOrUpdate
    intent: Create or replace a fleet-managed namespace
    question: How do I register a new namespace with my Kubernetes Fleet?
  - id: FleetManagedNamespaces_Update
    intent: Update a fleet-managed namespace
    question: Can I change the tags on a managed namespace in my fleet?
  - id: FleetManagedNamespaces_Delete
    intent: Delete a fleet-managed namespace
    question: Can I remove a namespace from my Kubernetes Fleet?
  phrasing_ops: 5
  slug: microsoft-azure-kubernetes-service-fleetmanagednamespaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FleetMembers API from Azure Kubernetes Service — 2 operation(s) for fleetmembers.
  name: Azure Kubernetes Service Fleet Members API
  phrasing_intents:
  - id: FleetMembers_ListByFleet
    intent: List members of an AKS fleet
    question: Which Kubernetes clusters are members of my AKS fleet?
  - id: FleetMembers_Get
    intent: Get a member of an AKS fleet
    question: What is the status of one cluster member in my fleet?
  - id: FleetMembers_Create
    intent: Add a cluster to an AKS fleet
    question: How do I add an existing Kubernetes cluster to an AKS fleet?
  - id: FleetMembers_Update
    intent: Update a fleet member's properties
    question: Can I change the properties of a cluster already in an AKS fleet?
  - id: FleetMembers_Delete
    intent: Remove a cluster from an AKS fleet
    question: How do I detach a cluster from an AKS fleet?
  phrasing_ops: 5
  slug: microsoft-azure-kubernetes-service-fleetmembers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Fleets API from Azure Kubernetes Service — 4 operation(s) for fleets.
  name: Azure Kubernetes Service Fleets API
  phrasing_intents:
  - id: Fleets_ListBySubscription
    intent: List Kubernetes Fleets in a subscription
    question: Which Kubernetes Fleets exist across my whole subscription?
  - id: Fleets_ListByResourceGroup
    intent: List Kubernetes Fleets in a resource group
    question: What fleets live in one resource group?
  - id: Fleets_Get
    intent: Get a Kubernetes Fleet
    question: How do I look up one fleet's details?
  - id: Fleets_CreateOrUpdate
    intent: Create or update a Kubernetes Fleet
    question: How do I create a fleet to manage several clusters?
  - id: Fleets_Update
    intent: Update a Kubernetes Fleet
    question: Can I change the tags on an existing fleet?
  - id: Fleets_Delete
    intent: Delete a Kubernetes Fleet
    question: How do I delete a fleet I no longer manage?
  - id: Fleets_ListCredentials
    intent: List a fleet's user credentials
    question: How do I get the user credentials for a fleet?
  phrasing_ops: 7
  slug: microsoft-azure-kubernetes-service-fleets-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FleetUpdateStrategies API from Azure Kubernetes Service — 2 operation(s) for fleetupdatestrategies.
  name: Azure Kubernetes Service Fleet Update Strategies API
  phrasing_intents:
  - id: FleetUpdateStrategies_ListByFleet
    intent: List update strategies for a fleet
    question: Which update strategies are configured on my AKS fleet?
  - id: FleetUpdateStrategies_Get
    intent: Get a fleet update strategy
    question: What update strategy does my fleet use?
  - id: FleetUpdateStrategies_CreateOrUpdate
    intent: Create or update a fleet update strategy
    question: How do I set an update strategy for a fleet?
  - id: FleetUpdateStrategies_Delete
    intent: Delete a fleet update strategy
    question: Can I remove an update strategy from a fleet?
  phrasing_ops: 4
  slug: microsoft-azure-kubernetes-service-fleetupdatestrategies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Gates API from Azure Kubernetes Service — 2 operation(s) for gates.
  name: Azure Kubernetes Service Gates API
  phrasing_intents:
  - id: Gates_ListByFleet
    intent: List gates in a Kubernetes Fleet
    question: Which gates are configured in my Kubernetes Fleet?
  - id: Gates_Get
    intent: Get a gate in a Kubernetes Fleet
    question: How do I read one gate's settings in a fleet?
  - id: Gates_Update
    intent: Update a gate in a Kubernetes Fleet
    question: Can I change the settings of a gate in a fleet?
  phrasing_ops: 3
  slug: microsoft-azure-kubernetes-service-gates-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IdentityBindings API from Azure Kubernetes Service — 2 operation(s) for identitybindings.
  name: Azure Kubernetes Service Identity Bindings API
  phrasing_intents:
  - id: IdentityBindings_ListByManagedCluster
    intent: List identity bindings on a managed cluster
    question: Which identity bindings are configured on my AKS managed cluster?
  - id: IdentityBindings_Get
    intent: Get an identity binding on a managed cluster
    question: What does a specific identity binding on my AKS cluster look like?
  - id: IdentityBindings_CreateOrUpdate
    intent: Create or update an identity binding on a managed cluster
    question: How do I bind a user or service account to a managed cluster identity?
  - id: IdentityBindings_Delete
    intent: Delete an identity binding from a managed cluster
    question: Can I remove an identity binding from my AKS cluster?
  phrasing_ops: 4
  slug: microsoft-azure-kubernetes-service-identitybindings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Machines API from Azure Kubernetes Service — 2 operation(s) for machines.
  name: Azure Kubernetes Service Machines API
  phrasing_intents:
  - id: Machines_List
    intent: List machines in an AKS agent pool
    question: Which VMs are running in my AKS agent pool?
  - id: Machines_Get
    intent: Get one machine in an AKS agent pool
    question: How do I look up a single VM in an AKS agent pool by its host name?
  phrasing_ops: 2
  slug: microsoft-azure-kubernetes-service-machines-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MaintenanceConfigurations API from Azure Kubernetes Service — 2 operation(s) for maintenanceconfigurations.
  name: Azure Kubernetes Service Maintenance Configurations API
  phrasing_intents:
  - id: MaintenanceConfigurations_ListByManagedCluster
    intent: List maintenance configurations for a cluster
    question: Which maintenance windows are configured on my AKS cluster?
  - id: MaintenanceConfigurations_Get
    intent: Get a maintenance configuration
    question: What does a specific maintenance configuration on my cluster contain?
  - id: MaintenanceConfigurations_CreateOrUpdate
    intent: Create or update a maintenance configuration
    question: How do I schedule planned maintenance on my AKS cluster?
  - id: MaintenanceConfigurations_Delete
    intent: Delete a maintenance configuration
    question: Can I remove a maintenance window from my cluster?
  phrasing_ops: 4
  slug: microsoft-azure-kubernetes-service-maintenanceconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedClusters API from Azure Kubernetes Service — 24 operation(s) for managedclusters.
  name: Azure Kubernetes Service Managed Clusters API
  phrasing_intents:
  - id: Operations_List
    intent: List Container Service operations
    question: What operations does the Container Service client support?
  - id: ManagedClusters_ListKubernetesVersions
    intent: List supported Kubernetes versions
    question: Which Kubernetes versions can I deploy in a region?
  - id: ManagedClusters_ListMeshRevisionProfiles
    intent: List service mesh revision profiles
    question: Which service mesh revision profiles are available in a region?
  - id: ManagedClusters_GetMeshRevisionProfile
    intent: Get a mesh revision profile
    question: What revisions and upgrades does one mesh mode support?
  - id: ManagedClusters_List
    intent: List managed clusters in a subscription
    question: Which AKS clusters exist in my subscription?
  - id: ManagedClusters_ListByResourceGroup
    intent: List managed clusters in a resource group
    question: What AKS clusters are in one resource group?
  - id: ManagedClusters_Get
    intent: Get a managed cluster
    question: How do I view the details of one AKS cluster?
  - id: ManagedClusters_CreateOrUpdate
    intent: Create or update a managed cluster
    question: How do I create a new AKS cluster?
  phrasing_ops: 27
  slug: microsoft-azure-kubernetes-service-managedclusters-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedNamespaces API from Azure Kubernetes Service — 3 operation(s) for managednamespaces.
  name: Azure Kubernetes Service Managed Namespaces API
  phrasing_intents:
  - id: ManagedNamespaces_ListByManagedCluster
    intent: List managed namespaces in an AKS cluster
    question: Which managed namespaces exist in my AKS cluster?
  - id: ManagedNamespaces_Get
    intent: Get a managed namespace
    question: What are the details of one managed namespace?
  - id: ManagedNamespaces_CreateOrUpdate
    intent: Create or update a managed namespace
    question: How do I create a namespace managed by ARM for an AKS cluster?
  - id: ManagedNamespaces_Update
    intent: Update tags on a managed namespace
    question: Can I change the tags on a managed namespace?
  - id: ManagedNamespaces_Delete
    intent: Delete a managed namespace
    question: Can I delete a namespace managed by ARM from an AKS cluster?
  - id: ManagedNamespaces_ListCredential
    intent: List credentials for a managed namespace
    question: How do I get the credentials for a namespace managed by ARM?
  phrasing_ops: 6
  slug: microsoft-azure-kubernetes-service-managednamespaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The privateLinkResources API from Azure Kubernetes Service — 1 operation(s) for privatelinkresources.
  name: Azure Kubernetes Service Private Link Resources API
  phrasing_intents:
  - id: PrivateLinkResources_List
    intent: List private link resources of an AKS cluster
    question: Which private link resources are exposed by my AKS cluster?
  phrasing_ops: 1
  slug: microsoft-azure-kubernetes-service-privatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The resolvePrivateLinkServiceId API from Azure Kubernetes Service — 1 operation(s) for resolveprivatelinkserviceid.
  name: Azure Kubernetes Service Resolve Private Link Service ID API
  phrasing_intents:
  - id: ResolvePrivateLinkServiceId_POST
    intent: Get a private link service ID for a managed cluster
    question: How do I get the private link service ID for a managed cluster?
  phrasing_ops: 1
  slug: microsoft-azure-kubernetes-service-resolveprivatelinkserviceid-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Snapshots API from Azure Kubernetes Service — 3 operation(s) for snapshots.
  name: Azure Kubernetes Service Snapshots API
  phrasing_intents:
  - id: Snapshots_List
    intent: List AKS node pool snapshots in a subscription
    question: Which node pool snapshots exist across my whole subscription?
  - id: Snapshots_ListByResourceGroup
    intent: List AKS node pool snapshots in a resource group
    question: What node pool snapshots live in one resource group?
  - id: Snapshots_Get
    intent: Get an AKS node pool snapshot
    question: How do I look up one AKS node pool snapshot by name?
  - id: Snapshots_CreateOrUpdate
    intent: Create or update an AKS node pool snapshot
    question: How do I create a new snapshot of an AKS node pool?
  - id: Snapshots_UpdateTags
    intent: Update tags on an AKS node pool snapshot
    question: How do I retag an AKS node pool snapshot?
  - id: Snapshots_Delete
    intent: Delete an AKS node pool snapshot
    question: How do I delete an AKS node pool snapshot?
  phrasing_ops: 6
  slug: microsoft-azure-kubernetes-service-snapshots-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TrustedAccess API from Azure Kubernetes Service — 3 operation(s) for trustedaccess.
  name: Azure Kubernetes Service Trusted Access API
  phrasing_intents:
  - id: TrustedAccessRoles_List
    intent: List trusted access roles for a region
    question: Which trusted access roles can I bind to my AKS cluster in a region?
  - id: TrustedAccessRoleBindings_List
    intent: List trusted access role bindings on a cluster
    question: Which trusted access role bindings are set on my AKS cluster?
  - id: TrustedAccessRoleBindings_Get
    intent: Get a trusted access role binding
    question: What role and scope does a specific trusted access role binding have?
  - id: TrustedAccessRoleBindings_CreateOrUpdate
    intent: Create or update a trusted access role binding
    question: How do I bind a trusted access role to my AKS cluster?
  - id: TrustedAccessRoleBindings_Delete
    intent: Delete a trusted access role binding
    question: Can I remove a trusted access role binding from my AKS cluster?
  phrasing_ops: 5
  slug: microsoft-azure-kubernetes-service-trustedaccess-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The UpdateRuns API from Azure Kubernetes Service — 5 operation(s) for updateruns.
  name: Azure Kubernetes Service Update Runs API
  phrasing_intents:
  - id: UpdateRuns_ListByFleet
    intent: List update runs in a fleet
    question: Which update runs have been run in my fleet?
  - id: UpdateRuns_Get
    intent: Get an update run
    question: What state is a particular update run in?
  - id: UpdateRuns_CreateOrUpdate
    intent: Create or update an update run
    question: How do I create an update run for a fleet?
  - id: UpdateRuns_Delete
    intent: Delete an update run
    question: Can I delete an update run from a fleet?
  - id: UpdateRuns_Skip
    intent: Skip targets in an update run
    question: Can I skip a stage or group in an update run?
  - id: UpdateRuns_Start
    intent: Start an update run
    question: How do I kick off an update run?
  - id: UpdateRuns_Stop
    intent: Stop an update run
    question: Can I stop an update run that is in progress?
  phrasing_ops: 7
  slug: microsoft-azure-kubernetes-service-updateruns-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Agent Pools API from Azure Kubernetes Service — 7 operation(s) for agent pools.
  name: Azure Kubernetes Service Agent Pools API
  phrasing_intents:
  - id: AgentPools_List
    intent: List node pools in an AKS cluster
    question: What node pools does my AKS cluster have?
  - id: AgentPools_Get
    intent: Get details of one node pool
    question: How is a specific AKS node pool configured?
  - id: AgentPools_CreateOrUpdate
    intent: Add or reconfigure a node pool
    question: How do I add a new node pool to an existing AKS cluster?
  - id: AgentPools_Delete
    intent: Delete a node pool from an AKS cluster
    question: How do I remove an entire node pool from my cluster?
  - id: AgentPools_GetUpgradeProfile
    intent: Check available upgrades for a node pool
    question: Is there an upgrade available for one of my AKS node pools?
  - id: AgentPools_GetAvailableAgentPoolVersions
    intent: List supported Kubernetes versions for a node pool
    question: Which Kubernetes versions are supported for a given agent pool?
  - id: AgentPools_UpgradeNodeImageVersion
    intent: Upgrade a node pool to the latest node image
    question: How do I patch my AKS nodes to the newest OS node image?
  - id: AgentPools_AbortLatestOperation
    intent: Cancel the running operation on a node pool
    question: Can I stop a node pool upgrade or scale operation that is still running?
  phrasing_ops: 9
  slug: microsoft-azure-kubernetes-service-agent-pools-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations for managing AKS managed clusters
  name: Azure Kubernetes Service Managed Clusters API
  phrasing_intents:
  - id: ManagedClusters_List
    intent: List all AKS clusters in a subscription
    question: How do I see every AKS cluster across my whole Azure subscription?
  - id: ManagedClusters_ListByResourceGroup
    intent: List AKS clusters in a resource group
    question: What AKS clusters are in a specific resource group?
  - id: ManagedClusters_Get
    intent: Get details of one AKS cluster
    question: What is the current configuration of a single AKS cluster I name?
  - id: ManagedClusters_CreateOrUpdate
    intent: Create or reconfigure an AKS cluster
    question: How do I create a new managed Kubernetes cluster in Azure?
  - id: ManagedClusters_UpdateTags
    intent: Update tags on an AKS cluster
    question: Can I change just the tags on an AKS cluster without touching its configuration?
  - id: ManagedClusters_Delete
    intent: Delete an AKS cluster
    question: How do I tear down an AKS cluster I no longer need?
  - id: ManagedClusters_GetUpgradeProfile
    intent: Check available upgrades for an AKS cluster
    question: Which Kubernetes versions can my AKS cluster's control plane upgrade to?
  - id: ManagedClusters_ListClusterAdminCredentials
    intent: Get admin kubeconfig for an AKS cluster
    question: How do I get the cluster-admin kubeconfig for my AKS cluster?
  phrasing_ops: 15
  slug: microsoft-azure-kubernetes-service-managed-clusters-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Kubernetes Service, for operations.
  name: Azure Kubernetes Service Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List Container Service provider operations
    question: What operations does the Microsoft.ContainerService provider support?
  phrasing_ops: 1
  slug: microsoft-azure-kubernetes-service-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Azure Kubernetes Service, for private endpoint connections.
  name: Azure Kubernetes Service Private Endpoint Connections API
  phrasing_intents:
  - id: PrivateEndpointConnections_List
    intent: List private endpoint connections on an AKS cluster
    question: Which private endpoint connections are attached to my AKS cluster?
  - id: PrivateEndpointConnections_Get
    intent: Get a private endpoint connection on an AKS cluster
    question: What status is a private endpoint connection on my AKS managed cluster in?
  - id: PrivateEndpointConnections_Update
    intent: Approve or reject an AKS private endpoint connection
    question: How do I approve a private endpoint connection on my AKS cluster?
  - id: PrivateEndpointConnections_Delete
    intent: Delete a private endpoint connection from an AKS cluster
    question: Can I remove a private endpoint connection from my AKS cluster?
  phrasing_ops: 4
  slug: microsoft-azure-kubernetes-service-private-endpoint-connections-api
arazzos:
- description: Add a new agent (node) pool to an AKS cluster and poll until it finishes provisioning.
  name: Azure Kubernetes Service Add Node Pool and Poll
  slug: azure-kubernetes-service-add-node-pool-workflow
- description: Delete specific machines from an agent pool and poll until the operation completes.
  name: Azure Kubernetes Service Delete Node Pool Machines
  slug: azure-kubernetes-service-delete-machines-workflow
- description: Create a managed AKS cluster, poll until it is provisioned, then retrieve admin kubeconfig.
  name: Azure Kubernetes Service Provision Cluster and Fetch Credentials
  slug: azure-kubernetes-service-provision-cluster-workflow
- description: Trigger certificate rotation on a cluster, poll until provisioned, and refresh user credentials.
  name: Azure Kubernetes Service Rotate Cluster Certificates
  slug: azure-kubernetes-service-rotate-certificates-workflow
- description: Confirm a cluster is provisioned, then run a kubectl command against it via the AKS command runner.
  name: Azure Kubernetes Service Run Command on Cluster
  slug: azure-kubernetes-service-run-command-workflow
- description: Read an agent pool, change its node count, and poll until the scale operation completes.
  name: Azure Kubernetes Service Scale Node Pool
  slug: azure-kubernetes-service-scale-node-pool-workflow
- description: Start a stopped AKS cluster, poll until provisioned, then fetch user credentials.
  name: Azure Kubernetes Service Start Cluster
  slug: azure-kubernetes-service-start-cluster-workflow
- description: Stop a running AKS cluster and poll until the stop operation finishes provisioning.
  name: Azure Kubernetes Service Stop Cluster
  slug: azure-kubernetes-service-stop-cluster-workflow
- description: Discover an available Kubernetes version, upgrade the cluster, and poll until provisioned.
  name: Azure Kubernetes Service Upgrade Cluster Control Plane
  slug: azure-kubernetes-service-upgrade-cluster-workflow
- description: Discover the latest node image, trigger the node image upgrade, and poll until complete.
  name: Azure Kubernetes Service Upgrade Node Pool Image
  slug: azure-kubernetes-service-upgrade-node-image-workflow
artifact_total: 348
collections:
- collection_type: postman
  name: Azure Kubernetes Service REST API
  slug: postman-azure-kubernetes-service
- collection_type: open
  name: Azure Kubernetes Service REST API
  slug: open-azure-kubernetes-service
- collection_type: open
  name: Azure Kubernetes Service REST Agent Pools API
  slug: open-microsoft-azure-kubernetes-service-agent-pools-api
- collection_type: open
  name: Azure Kubernetes Service REST Agent Pools Managed Clusters API
  slug: open-microsoft-azure-kubernetes-service-managed-clusters-api
common:
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/finops/microsoft-azure-kubernetes-service-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-kubernetes-service-finops.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/rate-limits/microsoft-azure-kubernetes-service-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-kubernetes-service-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/plans/microsoft-azure-kubernetes-service-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-kubernetes-service-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/rules/microsoft-azure-kubernetes-service-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-kubernetes-service-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/rules/microsoft-azure-kubernetes-service-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-kubernetes-service-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/rules/microsoft-azure-kubernetes-service-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-kubernetes-service-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/rules/azure-kubernetes-service-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-kubernetes-service-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/json-ld/microsoft-azure-kubernetes-service-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-kubernetes-service-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/vocabulary/microsoft-azure-kubernetes-service-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-kubernetes-service-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/data-model/microsoft-azure-kubernetes-service-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-kubernetes-service-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/cli/microsoft-azure-kubernetes-service-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-kubernetes-service-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/conventions/microsoft-azure-kubernetes-service-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-kubernetes-service-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/azure/aks/supported-kubernetes-versions
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/lifecycle/microsoft-azure-kubernetes-service-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-kubernetes-service-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/errors/microsoft-azure-kubernetes-service-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-kubernetes-service-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/conformance/microsoft-azure-kubernetes-service-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-kubernetes-service-conformance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/overlays/microsoft-azure-kubernetes-service-agent-pools-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-azure-kubernetes-service-agent-pools-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/llms/microsoft-azure-kubernetes-service-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-kubernetes-service-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/mcp/microsoft-azure-kubernetes-service-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-azure-kubernetes-service-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/mcp/microsoft-azure-kubernetes-service-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-azure-kubernetes-service-mcp.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/well-known/microsoft-azure-kubernetes-service-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-kubernetes-service-security.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/well-known/microsoft-azure-kubernetes-service-kubernetes-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-kubernetes-service-kubernetes-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/well-known/microsoft-azure-kubernetes-service-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-kubernetes-service-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/hosts/microsoft-azure-kubernetes-service-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-kubernetes-service-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/vendors/microsoft-azure-kubernetes-service-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-kubernetes-service-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/packages/microsoft-azure-kubernetes-service-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-kubernetes-service-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/security/microsoft-azure-kubernetes-service-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-azure-kubernetes-service-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/security/microsoft-azure-kubernetes-service-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-kubernetes-service-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/plans/azure-kubernetes-service-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azure-kubernetes-service-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/rate-limits/azure-kubernetes-service-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/azure-kubernetes-service-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/finops/azure-kubernetes-service-finops.yml
  title: ''
  type: FinOps
  url: finops/azure-kubernetes-service-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/capabilities/microsoft-azure-kubernetes-service-capability-edges.yml
  title: Azure Kubernetes Service Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-kubernetes-service-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Azure/AKS/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Azure/AKS/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/Azure/AKS/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Azure/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Azure/AKS/blob/master/.github/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Azure/AKS/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/agentic-access/microsoft-azure-kubernetes-service-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-kubernetes-service-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/security/microsoft-azure-kubernetes-service-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-kubernetes-service-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/authentication/microsoft-azure-kubernetes-service-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-kubernetes-service-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/scopes/microsoft-azure-kubernetes-service-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-kubernetes-service-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azure-kubernetes-service/overview
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/arazzo/azure-kubernetes-service-add-node-pool-workflow.yml
  title: Azure Kubernetes Service Add Node Pool and Poll
  type: Arazzo
  url: arazzo/azure-kubernetes-service-add-node-pool-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/arazzo/azure-kubernetes-service-delete-machines-workflow.yml
  title: Azure Kubernetes Service Delete Node Pool Machines
  type: Arazzo
  url: arazzo/azure-kubernetes-service-delete-machines-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/arazzo/azure-kubernetes-service-provision-cluster-workflow.yml
  title: Azure Kubernetes Service Provision Cluster and Fetch Credentials
  type: Arazzo
  url: arazzo/azure-kubernetes-service-provision-cluster-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/arazzo/azure-kubernetes-service-rotate-certificates-workflow.yml
  title: Azure Kubernetes Service Rotate Cluster Certificates
  type: Arazzo
  url: arazzo/azure-kubernetes-service-rotate-certificates-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/arazzo/azure-kubernetes-service-run-command-workflow.yml
  title: Azure Kubernetes Service Run Command on Cluster
  type: Arazzo
  url: arazzo/azure-kubernetes-service-run-command-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/arazzo/azure-kubernetes-service-scale-node-pool-workflow.yml
  title: Azure Kubernetes Service Scale Node Pool
  type: Arazzo
  url: arazzo/azure-kubernetes-service-scale-node-pool-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/arazzo/azure-kubernetes-service-start-cluster-workflow.yml
  title: Azure Kubernetes Service Start Cluster
  type: Arazzo
  url: arazzo/azure-kubernetes-service-start-cluster-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/arazzo/azure-kubernetes-service-stop-cluster-workflow.yml
  title: Azure Kubernetes Service Stop Cluster
  type: Arazzo
  url: arazzo/azure-kubernetes-service-stop-cluster-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/arazzo/azure-kubernetes-service-upgrade-cluster-workflow.yml
  title: Azure Kubernetes Service Upgrade Cluster Control Plane
  type: Arazzo
  url: arazzo/azure-kubernetes-service-upgrade-cluster-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/arazzo/azure-kubernetes-service-upgrade-node-image-workflow.yml
  title: Azure Kubernetes Service Upgrade Node Pool Image
  type: Arazzo
  url: arazzo/azure-kubernetes-service-upgrade-node-image-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/aks/learn/quick-kubernetes-deploy-portal
- group: build
  title: ''
  type: CLI
  url: https://learn.microsoft.com/en-us/cli/azure/aks
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/options/
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/topics/kubernetes/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Azure/AKS
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/azure-aks
- group: auth
  title: ''
  type: Security
  url: https://learn.microsoft.com/en-us/azure/aks/concepts-security
- group: auth
  title: ''
  type: Compliance
  url: https://learn.microsoft.com/en-us/azure/aks/concepts-security#azure-policy
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/aks/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/kubernetes-service/
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account
- group: start
  title: ''
  type: Login
  url: https://portal.azure.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Azure/AKS/blob/master/CHANGELOG.md
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://learn.microsoft.com/en-us/azure/aks/release-tracker
- group: operate
  title: ''
  type: FAQ
  url: https://learn.microsoft.com/en-us/azure/aks/faq
- group: learn
  title: ''
  type: Training
  url: https://learn.microsoft.com/en-us/training/modules/intro-to-azure-kubernetes-service/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/MicrosoftAzure
- group: design
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/rules/azure-kubernetes-service-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/azure-kubernetes-service-spectral-rules.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/deprecation/microsoft-azure-kubernetes-service-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-azure-kubernetes-service-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-kubernetes-service/compliance/microsoft-azure-kubernetes-service-compliance.yml
  title: ''
  type: Attestations
  url: compliance/microsoft-azure-kubernetes-service-compliance.yml
created: '2024-01-15'
description: Azure Kubernetes Service (AKS) simplifies deploying a managed Kubernetes cluster in Azure by offloading the operational overhead to Azure. As a hosted Kubernetes service, Azure handles critical tasks, like health monitoring and maintenance.
examples:
- key_count: 4
  name: Azure Kubernetes Service Agent Pool Available Versions Example
  slug: azure-kubernetes-service-agent-pool-available-versions-example
- key_count: 1
  name: Azure Kubernetes Service Agent Pool Delete Machines Parameter Example
  slug: azure-kubernetes-service-agent-pool-delete-machines-parameter-example
- key_count: 3
  name: Azure Kubernetes Service Agent Pool Example
  slug: azure-kubernetes-service-agent-pool-example
- key_count: 2
  name: Azure Kubernetes Service Agent Pool List Result Example
  slug: azure-kubernetes-service-agent-pool-list-result-example
- key_count: 35
  name: Azure Kubernetes Service Agent Pool Properties Example
  slug: azure-kubernetes-service-agent-pool-properties-example
- key_count: 4
  name: Azure Kubernetes Service Agent Pool Upgrade Profile Example
  slug: azure-kubernetes-service-agent-pool-upgrade-profile-example
- key_count: 3
  name: Azure Kubernetes Service Agent Pool Upgrade Settings Example
  slug: azure-kubernetes-service-agent-pool-upgrade-settings-example
- key_count: 1
  name: Azure Kubernetes Service Cloud Error Example
  slug: azure-kubernetes-service-cloud-error-example
- key_count: 1
  name: Azure Kubernetes Service Cluster Upgrade Settings Example
  slug: azure-kubernetes-service-cluster-upgrade-settings-example
- key_count: 2
  name: Azure Kubernetes Service Container Service Linux Profile Example
  slug: azure-kubernetes-service-container-service-linux-profile-example
- key_count: 10
  name: Azure Kubernetes Service Container Service Network Profile Example
  slug: azure-kubernetes-service-container-service-network-profile-example
- key_count: 1
  name: Azure Kubernetes Service Creation Data Example
  slug: azure-kubernetes-service-creation-data-example
- key_count: 1
  name: Azure Kubernetes Service Credential Results Example
  slug: azure-kubernetes-service-credential-results-example
- key_count: 2
  name: Azure Kubernetes Service Extended Location Example
  slug: azure-kubernetes-service-extended-location-example
- key_count: 7
  name: Azure Kubernetes Service Managed Cluster Aad Profile Example
  slug: azure-kubernetes-service-managed-cluster-aad-profile-example
- key_count: 2
  name: Azure Kubernetes Service Managed Cluster Addon Profile Example
  slug: azure-kubernetes-service-managed-cluster-addon-profile-example
- key_count: 35
  name: Azure Kubernetes Service Managed Cluster Agent Pool Profile Example
  slug: azure-kubernetes-service-managed-cluster-agent-pool-profile-example
- key_count: 7
  name: Azure Kubernetes Service Managed Cluster Api Server Access Profile Example
  slug: azure-kubernetes-service-managed-cluster-api-server-access-profile-example
- key_count: 19
  name: Azure Kubernetes Service Managed Cluster Auto Scaler Profile Example
  slug: azure-kubernetes-service-managed-cluster-auto-scaler-profile-example
- key_count: 2
  name: Azure Kubernetes Service Managed Cluster Auto Upgrade Profile Example
  slug: azure-kubernetes-service-managed-cluster-auto-upgrade-profile-example
- key_count: 1
  name: Azure Kubernetes Service Managed Cluster Azure Monitor Profile Example
  slug: azure-kubernetes-service-managed-cluster-azure-monitor-profile-example
- key_count: 6
  name: Azure Kubernetes Service Managed Cluster Example
  slug: azure-kubernetes-service-managed-cluster-example
- key_count: 4
  name: Azure Kubernetes Service Managed Cluster Identity Example
  slug: azure-kubernetes-service-managed-cluster-identity-example
- key_count: 1
  name: Azure Kubernetes Service Managed Cluster Ingress Profile Example
  slug: azure-kubernetes-service-managed-cluster-ingress-profile-example
- key_count: 2
  name: Azure Kubernetes Service Managed Cluster List Result Example
  slug: azure-kubernetes-service-managed-cluster-list-result-example
- key_count: 6
  name: Azure Kubernetes Service Managed Cluster Load Balancer Profile Example
  slug: azure-kubernetes-service-managed-cluster-load-balancer-profile-example
- key_count: 1
  name: Azure Kubernetes Service Managed Cluster Metrics Profile Example
  slug: azure-kubernetes-service-managed-cluster-metrics-profile-example
- key_count: 3
  name: Azure Kubernetes Service Managed Cluster Nat Gateway Profile Example
  slug: azure-kubernetes-service-managed-cluster-nat-gateway-profile-example
- key_count: 1
  name: Azure Kubernetes Service Managed Cluster Node Resource Group Profile Example
  slug: azure-kubernetes-service-managed-cluster-node-resource-group-profile-example
- key_count: 2
  name: Azure Kubernetes Service Managed Cluster Oidc Issuer Profile Example
  slug: azure-kubernetes-service-managed-cluster-oidc-issuer-profile-example
- key_count: 17
  name: Azure Kubernetes Service Managed Cluster Properties Example
  slug: azure-kubernetes-service-managed-cluster-properties-example
- key_count: 3
  name: Azure Kubernetes Service Managed Cluster Security Profile Example
  slug: azure-kubernetes-service-managed-cluster-security-profile-example
- key_count: 2
  name: Azure Kubernetes Service Managed Cluster Service Principal Profile Example
  slug: azure-kubernetes-service-managed-cluster-service-principal-profile-example
- key_count: 2
  name: Azure Kubernetes Service Managed Cluster Sku Example
  slug: azure-kubernetes-service-managed-cluster-sku-example
- key_count: 4
  name: Azure Kubernetes Service Managed Cluster Storage Profile Example
  slug: azure-kubernetes-service-managed-cluster-storage-profile-example
- key_count: 4
  name: Azure Kubernetes Service Managed Cluster Upgrade Profile Example
  slug: azure-kubernetes-service-managed-cluster-upgrade-profile-example
- key_count: 4
  name: Azure Kubernetes Service Managed Cluster Windows Profile Example
  slug: azure-kubernetes-service-managed-cluster-windows-profile-example
- key_count: 2
  name: Azure Kubernetes Service Managed Cluster Workload Auto Scaler Profile Example
  slug: azure-kubernetes-service-managed-cluster-workload-auto-scaler-profile-example
- key_count: 1
  name: Azure Kubernetes Service Power State Example
  slug: azure-kubernetes-service-power-state-example
- key_count: 3
  name: Azure Kubernetes Service Run Command Request Example
  slug: azure-kubernetes-service-run-command-request-example
- key_count: 2
  name: Azure Kubernetes Service Run Command Result Example
  slug: azure-kubernetes-service-run-command-result-example
- key_count: 2
  name: Azure Kubernetes Service Service Mesh Profile Example
  slug: azure-kubernetes-service-service-mesh-profile-example
- key_count: 6
  name: Azure Kubernetes Service System Data Example
  slug: azure-kubernetes-service-system-data-example
- key_count: 1
  name: Azure Kubernetes Service Tags Object Example
  slug: azure-kubernetes-service-tags-object-example
- key_count: 3
  name: Azure Kubernetes Service User Assigned Identity Example
  slug: azure-kubernetes-service-user-assigned-identity-example
- key_count: 6
  name: Azure Kubernetes Service Agentpools Abortlatestoperation Example
  slug: microsoft-azure-kubernetes-service-agentpools-abortlatestoperation-example
- key_count: 6
  name: Azure Kubernetes Service Agentpools Createorupdate Example
  slug: microsoft-azure-kubernetes-service-agentpools-createorupdate-example
- key_count: 6
  name: Azure Kubernetes Service Agentpools Delete Example
  slug: microsoft-azure-kubernetes-service-agentpools-delete-example
- key_count: 6
  name: Azure Kubernetes Service Agentpools Deletemachines Example
  slug: microsoft-azure-kubernetes-service-agentpools-deletemachines-example
- key_count: 6
  name: Azure Kubernetes Service Agentpools Get Example
  slug: microsoft-azure-kubernetes-service-agentpools-get-example
- key_count: 6
  name: Azure Kubernetes Service Agentpools Getavailableagentpoolversions Example
  slug: microsoft-azure-kubernetes-service-agentpools-getavailableagentpoolversions-example
- key_count: 6
  name: Azure Kubernetes Service Agentpools Getupgradeprofile Example
  slug: microsoft-azure-kubernetes-service-agentpools-getupgradeprofile-example
- key_count: 6
  name: Azure Kubernetes Service Agentpools List Example
  slug: microsoft-azure-kubernetes-service-agentpools-list-example
- key_count: 6
  name: Azure Kubernetes Service Agentpools Upgradenodeimageversion Example
  slug: microsoft-azure-kubernetes-service-agentpools-upgradenodeimageversion-example
- key_count: 6
  name: Azure Kubernetes Service Managedclusters Abortlatestoperation Example
  slug: microsoft-azure-kubernetes-service-managedclusters-abortlatestoperation-example
- key_count: 6
  name: Azure Kubernetes Service Managedclusters Createorupdate Example
  slug: microsoft-azure-kubernetes-service-managedclusters-createorupdate-example
- key_count: 6
  name: Azure Kubernetes Service Managedclusters Delete Example
  slug: microsoft-azure-kubernetes-service-managedclusters-delete-example
- key_count: 6
  name: Azure Kubernetes Service Managedclusters Get Example
  slug: microsoft-azure-kubernetes-service-managedclusters-get-example
- key_count: 6
  name: Azure Kubernetes Service Managedclusters Getupgradeprofile Example
  slug: microsoft-azure-kubernetes-service-managedclusters-getupgradeprofile-example
- key_count: 6
  name: Azure Kubernetes Service Managedclusters List Example
  slug: microsoft-azure-kubernetes-service-managedclusters-list-example
- key_count: 6
  name: Azure Kubernetes Service Managedclusters Listbyresourcegroup Example
  slug: microsoft-azure-kubernetes-service-managedclusters-listbyresourcegroup-example
- key_count: 6
  name: Azure Kubernetes Service Managedclusters Listclusteradmincredentials Example
  slug: microsoft-azure-kubernetes-service-managedclusters-listclusteradmincredentials-example
- key_count: 6
  name: Azure Kubernetes Service Managedclusters Listclustermonitoringusercredentials Example
  slug: microsoft-azure-kubernetes-service-managedclusters-listclustermonitoringusercredentials-example
- key_count: 6
  name: Azure Kubernetes Service Managedclusters Listclusterusercredentials Example
  slug: microsoft-azure-kubernetes-service-managedclusters-listclusterusercredentials-example
- key_count: 6
  name: Azure Kubernetes Service Managedclusters Rotateclustercertificates Example
  slug: microsoft-azure-kubernetes-service-managedclusters-rotateclustercertificates-example
- key_count: 6
  name: Azure Kubernetes Service Managedclusters Runcommand Example
  slug: microsoft-azure-kubernetes-service-managedclusters-runcommand-example
- key_count: 6
  name: Azure Kubernetes Service Managedclusters Start Example
  slug: microsoft-azure-kubernetes-service-managedclusters-start-example
- key_count: 6
  name: Azure Kubernetes Service Managedclusters Stop Example
  slug: microsoft-azure-kubernetes-service-managedclusters-stop-example
- key_count: 6
  name: Azure Kubernetes Service Managedclusters Updatetags Example
  slug: microsoft-azure-kubernetes-service-managedclusters-updatetags-example
features:
- description: Create, update, delete, start, and stop AKS managed clusters with full lifecycle management.
  name: Managed Cluster Lifecycle
- description: Create and manage node pools with configurable VM sizes, scaling, and upgrade policies.
  name: Agent Pool Management
- description: Upgrade Kubernetes versions and node images with controlled rollout and upgrade profiles.
  name: Cluster Upgrades
- description: Retrieve admin, user, and monitoring credentials for cluster access and authentication.
  name: Credential Management
- description: Deploy private AKS clusters with private endpoint connections for secure API server access.
  name: Private Clusters
- description: Configure planned maintenance windows to control when updates are applied to clusters.
  name: Maintenance Windows
- description: Create and manage snapshots of node pools for backup and recovery scenarios.
  name: Node Pool Snapshots
- description: Grant Azure services secure access to AKS API server using managed identities and role bindings.
  name: Trusted Access
- description: Execute commands on cluster nodes remotely through the AKS API without direct SSH access.
  name: Run Commands
- description: Automatically scale node pools based on workload demands with configurable auto-scaler profiles.
  name: Auto-Scaling
finops:
- has_sources: true
  method: generated
  name: Azure Kubernetes Service Finops
  primary_unit: ''
  service_category: Container Platform
  slug: azure-kubernetes-service-finops
  template: false
- has_sources: true
  method: generated
  name: Azure Kubernetes Service Finops
  primary_unit: ''
  service_category: Compute / Container Orchestration
  slug: microsoft-azure-kubernetes-service-finops
  template: false
image: https://azure.microsoft.com/images/aks-icon.png
integrations:
- description: Pull container images from Azure Container Registry with managed identity authentication.
  name: Azure Container Registry
- description: Monitor cluster health, performance, and logs with Azure Monitor and Container Insights.
  name: Azure Monitor
- description: Enforce organizational standards and compliance with Azure Policy for Kubernetes.
  name: Azure Policy
- description: Integrate with Azure AD for cluster authentication and role-based access control.
  name: Azure Active Directory
- description: Automate deployments to AKS using Azure Pipelines with native Kubernetes tasks.
  name: Azure DevOps
json_schemas:
- name: AgentPoolAvailableVersions
  property_count: 4
  slug: azure-kubernetes-service-agent-pool-available-versions
- name: AgentPoolDeleteMachinesParameter
  property_count: 1
  slug: azure-kubernetes-service-agent-pool-delete-machines-parameter
- name: AgentPoolListResult
  property_count: 2
  slug: azure-kubernetes-service-agent-pool-list-result
- name: AgentPoolProperties
  property_count: 35
  slug: azure-kubernetes-service-agent-pool-properties
- name: AgentPool
  property_count: 3
  slug: azure-kubernetes-service-agent-pool
- name: AgentPoolUpgradeProfile
  property_count: 4
  slug: azure-kubernetes-service-agent-pool-upgrade-profile
- name: AgentPoolUpgradeSettings
  property_count: 3
  slug: azure-kubernetes-service-agent-pool-upgrade-settings
- name: CloudError
  property_count: 1
  slug: azure-kubernetes-service-cloud-error
- name: Azure Kubernetes Service Managed Cluster
  property_count: 11
  slug: azure-kubernetes-service-cluster
- name: ClusterUpgradeSettings
  property_count: 1
  slug: azure-kubernetes-service-cluster-upgrade-settings
- name: ContainerServiceLinuxProfile
  property_count: 2
  slug: azure-kubernetes-service-container-service-linux-profile
- name: ContainerServiceNetworkProfile
  property_count: 10
  slug: azure-kubernetes-service-container-service-network-profile
- name: CreationData
  property_count: 1
  slug: azure-kubernetes-service-creation-data
- name: CredentialResults
  property_count: 1
  slug: azure-kubernetes-service-credential-results
- name: ExtendedLocation
  property_count: 2
  slug: azure-kubernetes-service-extended-location
- name: ManagedClusterAADProfile
  property_count: 7
  slug: azure-kubernetes-service-managed-cluster-aad-profile
- name: ManagedClusterAddonProfile
  property_count: 2
  slug: azure-kubernetes-service-managed-cluster-addon-profile
- name: ManagedClusterAgentPoolProfile
  property_count: 35
  slug: azure-kubernetes-service-managed-cluster-agent-pool-profile
- name: ManagedClusterAPIServerAccessProfile
  property_count: 7
  slug: azure-kubernetes-service-managed-cluster-api-server-access-profile
- name: ManagedClusterAutoScalerProfile
  property_count: 19
  slug: azure-kubernetes-service-managed-cluster-auto-scaler-profile
- name: ManagedClusterAutoUpgradeProfile
  property_count: 2
  slug: azure-kubernetes-service-managed-cluster-auto-upgrade-profile
- name: ManagedClusterAzureMonitorProfile
  property_count: 1
  slug: azure-kubernetes-service-managed-cluster-azure-monitor-profile
- name: ManagedClusterIdentity
  property_count: 4
  slug: azure-kubernetes-service-managed-cluster-identity
- name: ManagedClusterIngressProfile
  property_count: 1
  slug: azure-kubernetes-service-managed-cluster-ingress-profile
- name: ManagedClusterListResult
  property_count: 2
  slug: azure-kubernetes-service-managed-cluster-list-result
- name: ManagedClusterLoadBalancerProfile
  property_count: 6
  slug: azure-kubernetes-service-managed-cluster-load-balancer-profile
- name: ManagedClusterMetricsProfile
  property_count: 1
  slug: azure-kubernetes-service-managed-cluster-metrics-profile
- name: ManagedClusterNATGatewayProfile
  property_count: 3
  slug: azure-kubernetes-service-managed-cluster-nat-gateway-profile
- name: ManagedClusterNodeResourceGroupProfile
  property_count: 1
  slug: azure-kubernetes-service-managed-cluster-node-resource-group-profile
- name: ManagedClusterOIDCIssuerProfile
  property_count: 2
  slug: azure-kubernetes-service-managed-cluster-oidc-issuer-profile
- name: ManagedClusterProperties
  property_count: 17
  slug: azure-kubernetes-service-managed-cluster-properties
- name: ManagedCluster
  property_count: 6
  slug: azure-kubernetes-service-managed-cluster
- name: ManagedClusterSecurityProfile
  property_count: 3
  slug: azure-kubernetes-service-managed-cluster-security-profile
- name: ManagedClusterServicePrincipalProfile
  property_count: 2
  slug: azure-kubernetes-service-managed-cluster-service-principal-profile
- name: ManagedClusterSKU
  property_count: 2
  slug: azure-kubernetes-service-managed-cluster-sku
- name: ManagedClusterStorageProfile
  property_count: 4
  slug: azure-kubernetes-service-managed-cluster-storage-profile
- name: ManagedClusterUpgradeProfile
  property_count: 4
  slug: azure-kubernetes-service-managed-cluster-upgrade-profile
- name: ManagedClusterWindowsProfile
  property_count: 4
  slug: azure-kubernetes-service-managed-cluster-windows-profile
- name: ManagedClusterWorkloadAutoScalerProfile
  property_count: 2
  slug: azure-kubernetes-service-managed-cluster-workload-auto-scaler-profile
- name: PowerState
  property_count: 1
  slug: azure-kubernetes-service-power-state
- name: RunCommandRequest
  property_count: 3
  slug: azure-kubernetes-service-run-command-request
- name: RunCommandResult
  property_count: 2
  slug: azure-kubernetes-service-run-command-result
- name: ServiceMeshProfile
  property_count: 2
  slug: azure-kubernetes-service-service-mesh-profile
- name: SystemData
  property_count: 6
  slug: azure-kubernetes-service-system-data
- name: TagsObject
  property_count: 1
  slug: azure-kubernetes-service-tags-object
- name: UserAssignedIdentity
  property_count: 3
  slug: azure-kubernetes-service-user-assigned-identity
- name: AgentPoolAvailableVersions
  property_count: 4
  slug: microsoft-azure-kubernetes-service-agent-pool-available-versions
- name: AgentPoolDeleteMachinesParameter
  property_count: 1
  slug: microsoft-azure-kubernetes-service-agent-pool-delete-machines-parameter
- name: AgentPoolListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-agent-pool-list-result
- name: AgentPool
  property_count: 1
  slug: microsoft-azure-kubernetes-service-agent-pool
- name: AgentPoolUpgradeProfile
  property_count: 1
  slug: microsoft-azure-kubernetes-service-agent-pool-upgrade-profile
- name: AgentPool
  property_count: 4
  slug: microsoft-azure-kubernetes-service-agentpool
- name: AgentPoolAvailableVersions
  property_count: 4
  slug: microsoft-azure-kubernetes-service-agentpoolavailableversions
- name: AgentPoolDeleteMachinesParameter
  property_count: 1
  slug: microsoft-azure-kubernetes-service-agentpooldeletemachinesparameter
- name: AgentPoolListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-agentpoollistresult
- name: AgentPoolProperties
  property_count: 38
  slug: microsoft-azure-kubernetes-service-agentpoolproperties
- name: AgentPoolUpgradeProfile
  property_count: 4
  slug: microsoft-azure-kubernetes-service-agentpoolupgradeprofile
- name: AgentPoolUpgradeSettings
  property_count: 3
  slug: microsoft-azure-kubernetes-service-agentpoolupgradesettings
- name: AutoUpgradeProfileListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-auto-upgrade-profile-list-result
- name: AutoUpgradeProfile
  property_count: 2
  slug: microsoft-azure-kubernetes-service-auto-upgrade-profile
- name: CloudError
  property_count: 1
  slug: microsoft-azure-kubernetes-service-clouderror
- name: ClusterMeshProfileListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-cluster-mesh-profile-list-result
- name: ClusterMeshProfile
  property_count: 2
  slug: microsoft-azure-kubernetes-service-cluster-mesh-profile
- name: ClusterUpgradeSettings
  property_count: 1
  slug: microsoft-azure-kubernetes-service-clusterupgradesettings
- name: ContainerServiceLinuxProfile
  property_count: 2
  slug: microsoft-azure-kubernetes-service-containerservicelinuxprofile
- name: ContainerServiceNetworkProfile
  property_count: 12
  slug: microsoft-azure-kubernetes-service-containerservicenetworkprofile
- name: CreationData
  property_count: 1
  slug: microsoft-azure-kubernetes-service-creationdata
- name: CredentialResults
  property_count: 1
  slug: microsoft-azure-kubernetes-service-credential-results
- name: CredentialResults
  property_count: 1
  slug: microsoft-azure-kubernetes-service-credentialresults
- name: DeploymentSafeguardListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-deployment-safeguard-list-result
- name: DeploymentSafeguard
  property_count: 2
  slug: microsoft-azure-kubernetes-service-deployment-safeguard
- name: ExtendedLocation
  property_count: 2
  slug: microsoft-azure-kubernetes-service-extendedlocation
- name: FleetCredentialResults
  property_count: 1
  slug: microsoft-azure-kubernetes-service-fleet-credential-results
- name: FleetListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-fleet-list-result
- name: FleetManagedNamespaceListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-fleet-managed-namespace-list-result
- name: FleetManagedNamespacePatch
  property_count: 2
  slug: microsoft-azure-kubernetes-service-fleet-managed-namespace-patch
- name: FleetManagedNamespace
  property_count: 2
  slug: microsoft-azure-kubernetes-service-fleet-managed-namespace
- name: FleetMemberListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-fleet-member-list-result
- name: FleetMember
  property_count: 2
  slug: microsoft-azure-kubernetes-service-fleet-member
- name: FleetMemberUpdate
  property_count: 1
  slug: microsoft-azure-kubernetes-service-fleet-member-update
- name: FleetPatch
  property_count: 2
  slug: microsoft-azure-kubernetes-service-fleet-patch
- name: Fleet
  property_count: 3
  slug: microsoft-azure-kubernetes-service-fleet
- name: FleetUpdateStrategyListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-fleet-update-strategy-list-result
- name: FleetUpdateStrategy
  property_count: 2
  slug: microsoft-azure-kubernetes-service-fleet-update-strategy
- name: GateListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-gate-list-result
- name: GatePatch
  property_count: 1
  slug: microsoft-azure-kubernetes-service-gate-patch
- name: Gate
  property_count: 2
  slug: microsoft-azure-kubernetes-service-gate
- name: GenerateResponse
  property_count: 1
  slug: microsoft-azure-kubernetes-service-generate-response
- name: IdentityBindingListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-identity-binding-list-result
- name: IdentityBinding
  property_count: 2
  slug: microsoft-azure-kubernetes-service-identity-binding
- name: MachineListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-machine-list-result
- name: Machine
  property_count: 2
  slug: microsoft-azure-kubernetes-service-machine
- name: MaintenanceConfigurationListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-maintenance-configuration-list-result
- name: MaintenanceConfiguration
  property_count: 1
  slug: microsoft-azure-kubernetes-service-maintenance-configuration
- name: ManagedClusterAADProfile
  property_count: 7
  slug: microsoft-azure-kubernetes-service-managed-cluster-aadprofile
- name: ManagedCluster
  property_count: 6
  slug: microsoft-azure-kubernetes-service-managed-cluster
- name: ManagedClusterServicePrincipalProfile
  property_count: 2
  slug: microsoft-azure-kubernetes-service-managed-cluster-service-principal-profile
- name: ManagedClusterUpgradeProfile
  property_count: 1
  slug: microsoft-azure-kubernetes-service-managed-cluster-upgrade-profile
- name: ManagedNamespaceListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-managed-namespace-list-result
- name: ManagedNamespace
  property_count: 2
  slug: microsoft-azure-kubernetes-service-managed-namespace
- name: ManagedCluster
  property_count: 11
  slug: microsoft-azure-kubernetes-service-managedcluster
- name: ManagedClusterAADProfile
  property_count: 7
  slug: microsoft-azure-kubernetes-service-managedclusteraadprofile
- name: ManagedClusterAddonProfile
  property_count: 3
  slug: microsoft-azure-kubernetes-service-managedclusteraddonprofile
- name: ManagedClusterAgentPoolProfile
  property_count: 38
  slug: microsoft-azure-kubernetes-service-managedclusteragentpoolprofile
- name: ManagedClusterAPIServerAccessProfile
  property_count: 7
  slug: microsoft-azure-kubernetes-service-managedclusterapiserveraccessprofile
- name: ManagedClusterAutoScalerProfile
  property_count: 19
  slug: microsoft-azure-kubernetes-service-managedclusterautoscalerprofile
- name: ManagedClusterAutoUpgradeProfile
  property_count: 2
  slug: microsoft-azure-kubernetes-service-managedclusterautoupgradeprofile
- name: ManagedClusterAzureMonitorProfile
  property_count: 1
  slug: microsoft-azure-kubernetes-service-managedclusterazuremonitorprofile
- name: ManagedClusterIdentity
  property_count: 4
  slug: microsoft-azure-kubernetes-service-managedclusteridentity
- name: ManagedClusterIngressProfile
  property_count: 1
  slug: microsoft-azure-kubernetes-service-managedclusteringressprofile
- name: ManagedClusterListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-managedclusterlistresult
- name: ManagedClusterLoadBalancerProfile
  property_count: 6
  slug: microsoft-azure-kubernetes-service-managedclusterloadbalancerprofile
- name: ManagedClusterMetricsProfile
  property_count: 1
  slug: microsoft-azure-kubernetes-service-managedclustermetricsprofile
- name: ManagedClusterNATGatewayProfile
  property_count: 3
  slug: microsoft-azure-kubernetes-service-managedclusternatgatewayprofile
- name: ManagedClusterNodeResourceGroupProfile
  property_count: 1
  slug: microsoft-azure-kubernetes-service-managedclusternoderesourcegroupprofile
- name: ManagedClusterOIDCIssuerProfile
  property_count: 2
  slug: microsoft-azure-kubernetes-service-managedclusteroidcissuerprofile
- name: ManagedClusterProperties
  property_count: 36
  slug: microsoft-azure-kubernetes-service-managedclusterproperties
- name: ManagedClusterSecurityProfile
  property_count: 3
  slug: microsoft-azure-kubernetes-service-managedclustersecurityprofile
- name: ManagedClusterServicePrincipalProfile
  property_count: 2
  slug: microsoft-azure-kubernetes-service-managedclusterserviceprincipalprofile
- name: ManagedClusterSKU
  property_count: 2
  slug: microsoft-azure-kubernetes-service-managedclustersku
- name: ManagedClusterStorageProfile
  property_count: 4
  slug: microsoft-azure-kubernetes-service-managedclusterstorageprofile
- name: ManagedClusterUpgradeProfile
  property_count: 4
  slug: microsoft-azure-kubernetes-service-managedclusterupgradeprofile
- name: ManagedClusterWindowsProfile
  property_count: 4
  slug: microsoft-azure-kubernetes-service-managedclusterwindowsprofile
- name: ManagedClusterWorkloadAutoScalerProfile
  property_count: 2
  slug: microsoft-azure-kubernetes-service-managedclusterworkloadautoscalerprofile
- name: OperationListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-operation-list-result
- name: OutboundEnvironmentEndpointCollection
  property_count: 2
  slug: microsoft-azure-kubernetes-service-outbound-environment-endpoint-collection
- name: PowerState
  property_count: 1
  slug: microsoft-azure-kubernetes-service-powerstate
- name: PrivateEndpointConnectionListResult
  property_count: 1
  slug: microsoft-azure-kubernetes-service-private-endpoint-connection-list-result
- name: PrivateEndpointConnection
  property_count: 1
  slug: microsoft-azure-kubernetes-service-private-endpoint-connection
- name: PrivateLinkResource
  property_count: 6
  slug: microsoft-azure-kubernetes-service-private-link-resource
- name: PrivateLinkResourcesListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-private-link-resources-list-result
- name: RunCommandRequest
  property_count: 3
  slug: microsoft-azure-kubernetes-service-run-command-request
- name: RunCommandRequest
  property_count: 3
  slug: microsoft-azure-kubernetes-service-runcommandrequest
- name: RunCommandResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-runcommandresult
- name: ServiceMeshProfile
  property_count: 2
  slug: microsoft-azure-kubernetes-service-servicemeshprofile
- name: SkipProperties
  property_count: 1
  slug: microsoft-azure-kubernetes-service-skip-properties
- name: SnapshotListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-snapshot-list-result
- name: Snapshot
  property_count: 1
  slug: microsoft-azure-kubernetes-service-snapshot
- name: SystemData
  property_count: 6
  slug: microsoft-azure-kubernetes-service-systemdata
- name: TagsObject
  property_count: 1
  slug: microsoft-azure-kubernetes-service-tags-object
- name: TagsObject
  property_count: 1
  slug: microsoft-azure-kubernetes-service-tagsobject
- name: TrustedAccessRoleBindingListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-trusted-access-role-binding-list-result
- name: TrustedAccessRoleBinding
  property_count: 1
  slug: microsoft-azure-kubernetes-service-trusted-access-role-binding
- name: TrustedAccessRoleListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-trusted-access-role-list-result
- name: UpdateRunListResult
  property_count: 2
  slug: microsoft-azure-kubernetes-service-update-run-list-result
- name: UpdateRun
  property_count: 2
  slug: microsoft-azure-kubernetes-service-update-run
- name: UserAssignedIdentity
  property_count: 3
  slug: microsoft-azure-kubernetes-service-userassignedidentity
json_structures:
- name: Azure Kubernetes Service Agent Pool Available Versions Structure
  property_count: 4
  slug: azure-kubernetes-service-agent-pool-available-versions-structure
- name: Azure Kubernetes Service Agent Pool Delete Machines Parameter Structure
  property_count: 1
  slug: azure-kubernetes-service-agent-pool-delete-machines-parameter-structure
- name: Azure Kubernetes Service Agent Pool List Result Structure
  property_count: 2
  slug: azure-kubernetes-service-agent-pool-list-result-structure
- name: Azure Kubernetes Service Agent Pool Properties Structure
  property_count: 35
  slug: azure-kubernetes-service-agent-pool-properties-structure
- name: Azure Kubernetes Service Agent Pool Structure
  property_count: 3
  slug: azure-kubernetes-service-agent-pool-structure
- name: Azure Kubernetes Service Agent Pool Upgrade Profile Structure
  property_count: 4
  slug: azure-kubernetes-service-agent-pool-upgrade-profile-structure
- name: Azure Kubernetes Service Agent Pool Upgrade Settings Structure
  property_count: 3
  slug: azure-kubernetes-service-agent-pool-upgrade-settings-structure
- name: Azure Kubernetes Service Cloud Error Structure
  property_count: 1
  slug: azure-kubernetes-service-cloud-error-structure
- name: Azure Kubernetes Service Cluster Upgrade Settings Structure
  property_count: 1
  slug: azure-kubernetes-service-cluster-upgrade-settings-structure
- name: Azure Kubernetes Service Container Service Linux Profile Structure
  property_count: 2
  slug: azure-kubernetes-service-container-service-linux-profile-structure
- name: Azure Kubernetes Service Container Service Network Profile Structure
  property_count: 10
  slug: azure-kubernetes-service-container-service-network-profile-structure
- name: Azure Kubernetes Service Creation Data Structure
  property_count: 1
  slug: azure-kubernetes-service-creation-data-structure
- name: Azure Kubernetes Service Credential Results Structure
  property_count: 1
  slug: azure-kubernetes-service-credential-results-structure
- name: Azure Kubernetes Service Extended Location Structure
  property_count: 2
  slug: azure-kubernetes-service-extended-location-structure
- name: Azure Kubernetes Service Managed Cluster Aad Profile Structure
  property_count: 7
  slug: azure-kubernetes-service-managed-cluster-aad-profile-structure
- name: Azure Kubernetes Service Managed Cluster Addon Profile Structure
  property_count: 2
  slug: azure-kubernetes-service-managed-cluster-addon-profile-structure
- name: Azure Kubernetes Service Managed Cluster Agent Pool Profile Structure
  property_count: 35
  slug: azure-kubernetes-service-managed-cluster-agent-pool-profile-structure
- name: Azure Kubernetes Service Managed Cluster Api Server Access Profile Structure
  property_count: 7
  slug: azure-kubernetes-service-managed-cluster-api-server-access-profile-structure
- name: Azure Kubernetes Service Managed Cluster Auto Scaler Profile Structure
  property_count: 19
  slug: azure-kubernetes-service-managed-cluster-auto-scaler-profile-structure
- name: Azure Kubernetes Service Managed Cluster Auto Upgrade Profile Structure
  property_count: 2
  slug: azure-kubernetes-service-managed-cluster-auto-upgrade-profile-structure
- name: Azure Kubernetes Service Managed Cluster Azure Monitor Profile Structure
  property_count: 1
  slug: azure-kubernetes-service-managed-cluster-azure-monitor-profile-structure
- name: Azure Kubernetes Service Managed Cluster Identity Structure
  property_count: 4
  slug: azure-kubernetes-service-managed-cluster-identity-structure
- name: Azure Kubernetes Service Managed Cluster Ingress Profile Structure
  property_count: 1
  slug: azure-kubernetes-service-managed-cluster-ingress-profile-structure
- name: Azure Kubernetes Service Managed Cluster List Result Structure
  property_count: 2
  slug: azure-kubernetes-service-managed-cluster-list-result-structure
- name: Azure Kubernetes Service Managed Cluster Load Balancer Profile Structure
  property_count: 6
  slug: azure-kubernetes-service-managed-cluster-load-balancer-profile-structure
- name: Azure Kubernetes Service Managed Cluster Metrics Profile Structure
  property_count: 1
  slug: azure-kubernetes-service-managed-cluster-metrics-profile-structure
- name: Azure Kubernetes Service Managed Cluster Nat Gateway Profile Structure
  property_count: 3
  slug: azure-kubernetes-service-managed-cluster-nat-gateway-profile-structure
- name: Azure Kubernetes Service Managed Cluster Node Resource Group Profile Structure
  property_count: 1
  slug: azure-kubernetes-service-managed-cluster-node-resource-group-profile-structure
- name: Azure Kubernetes Service Managed Cluster Oidc Issuer Profile Structure
  property_count: 2
  slug: azure-kubernetes-service-managed-cluster-oidc-issuer-profile-structure
- name: Azure Kubernetes Service Managed Cluster Properties Structure
  property_count: 17
  slug: azure-kubernetes-service-managed-cluster-properties-structure
- name: Azure Kubernetes Service Managed Cluster Security Profile Structure
  property_count: 3
  slug: azure-kubernetes-service-managed-cluster-security-profile-structure
- name: Azure Kubernetes Service Managed Cluster Service Principal Profile Structure
  property_count: 2
  slug: azure-kubernetes-service-managed-cluster-service-principal-profile-structure
- name: Azure Kubernetes Service Managed Cluster Sku Structure
  property_count: 2
  slug: azure-kubernetes-service-managed-cluster-sku-structure
- name: Azure Kubernetes Service Managed Cluster Storage Profile Structure
  property_count: 4
  slug: azure-kubernetes-service-managed-cluster-storage-profile-structure
- name: Azure Kubernetes Service Managed Cluster Structure
  property_count: 6
  slug: azure-kubernetes-service-managed-cluster-structure
- name: Azure Kubernetes Service Managed Cluster Upgrade Profile Structure
  property_count: 4
  slug: azure-kubernetes-service-managed-cluster-upgrade-profile-structure
- name: Azure Kubernetes Service Managed Cluster Windows Profile Structure
  property_count: 4
  slug: azure-kubernetes-service-managed-cluster-windows-profile-structure
- name: Azure Kubernetes Service Managed Cluster Workload Auto Scaler Profile Structure
  property_count: 2
  slug: azure-kubernetes-service-managed-cluster-workload-auto-scaler-profile-structure
- name: Azure Kubernetes Service Power State Structure
  property_count: 1
  slug: azure-kubernetes-service-power-state-structure
- name: Azure Kubernetes Service Run Command Request Structure
  property_count: 3
  slug: azure-kubernetes-service-run-command-request-structure
- name: Azure Kubernetes Service Run Command Result Structure
  property_count: 2
  slug: azure-kubernetes-service-run-command-result-structure
- name: Azure Kubernetes Service Service Mesh Profile Structure
  property_count: 2
  slug: azure-kubernetes-service-service-mesh-profile-structure
- name: Azure Kubernetes Service System Data Structure
  property_count: 6
  slug: azure-kubernetes-service-system-data-structure
- name: Azure Kubernetes Service Tags Object Structure
  property_count: 1
  slug: azure-kubernetes-service-tags-object-structure
- name: Azure Kubernetes Service User Assigned Identity Structure
  property_count: 3
  slug: azure-kubernetes-service-user-assigned-identity-structure
- name: Azure Kubernetes Service Structure
  property_count: 0
  slug: microsoft-azure-kubernetes-service-structure
jsonld:
- class_count: 0
  name: Azure Kubernetes Service Context
  property_count: 0
  slug: azure-kubernetes-service-context
- class_count: 120
  name: Microsoft Azure Kubernetes Service Context
  property_count: 282
  slug: microsoft-azure-kubernetes-service-context
layout: provider
mcp_servers:
- description: Official Microsoft MCP server for Azure Kubernetes Service; wraps the Azure CLI (az aks), kubectl, helm, cilium and hubble for an MCP client. Supports only stdio and must be launched as a local subpro
  name: AKS-MCP
  slug: aks-mcp
modified: '2026-05-19'
name: Azure Kubernetes Service
nav: Providers
network: true
overview: 'Azure Kubernetes Service publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Auto Upgrade Profile Operations API, Auto Upgrade Profiles API, Cluster Mesh Profiles API, and 25 more. Tagged areas include Microsoft Azure, Cloud, Containers, DevOps, and Kubernetes.


  The Azure Kubernetes Service catalog on APIs.io includes 2 JSON-LD contexts and 4 Spectral governance rulesets.


  Azure Kubernetes Service''s developer surface includes CLI, authentication, developer portal, getting-started guide, support, engineering blog, Stack Overflow tag, and 74 more developer resources.'
plans:
- name: Azure Kubernetes Service Plans Pricing
  plan_count: 5
  slug: azure-kubernetes-service-plans-pricing
- name: Azure Kubernetes Service Plans Pricing
  plan_count: 3
  slug: microsoft-azure-kubernetes-service-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 16
  name: Azure Kubernetes Service Rate Limits
  slug: azure-kubernetes-service-rate-limits
- limit_count: 8
  name: Azure Kubernetes Service Rate Limits
  slug: microsoft-azure-kubernetes-service-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: Azure Kubernetes Service — azure kubernetes service rules
  rule_count: 7
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 0
  slug: azure-kubernetes-service-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Azure Kubernetes Service — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: microsoft-azure-kubernetes-service-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Azure Kubernetes Service API Rules
  rule_count: 59
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 10
  slug: microsoft-azure-kubernetes-service-rules
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Azure Kubernetes Service API Rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 7
  slug: microsoft-azure-kubernetes-service-spectral-rules
scopes:
- name: Azure Kubernetes Service Scopes
  scope_count: 1
  slug: microsoft-azure-kubernetes-service-scopes
  summary_line: 1 scope · implicit
score:
  band: exemplar
  composite: 79.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: base
      contribution: 3.0
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 69.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.13
  coverage:
    artifact_dirs: 44
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 66.8
    developer_ergonomics: 84.3
    discoverability: 88.3
    operational_transparency: 61.9
  open_source:
    applies: true
    score: 100.0
  previous_composite: 79.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-azure-kubernetes-service/microsoft-azure-kubernetes-service-2026-06-20T185419.png
security:
- kind: authentication
  name: Azure Kubernetes Service Authentication
  slug: microsoft-azure-kubernetes-service-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Kubernetes Service Domain Security
  slug: microsoft-azure-kubernetes-service-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Kubernetes Service Vulnerability Disclosure
  slug: microsoft-azure-kubernetes-service-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Azure Kubernetes Service Trust Center
  slug: microsoft-azure-kubernetes-service-trust-center
  summary_line: GDPR
skill_count: 5
skills:
- name: aks-manage-node-pools
  slug: microsoft-azure-kubernetes-service-manage-node-pools
  url: https://artifacts.apis.io/microsoft-azure-kubernetes-service/skills/microsoft-azure-kubernetes-service-manage-node-pools.md
- name: aks-provision-cluster
  slug: microsoft-azure-kubernetes-service-provision-cluster
  url: https://artifacts.apis.io/microsoft-azure-kubernetes-service/skills/microsoft-azure-kubernetes-service-provision-cluster.md
- name: aks-run-command
  slug: microsoft-azure-kubernetes-service-run-command
  url: https://artifacts.apis.io/microsoft-azure-kubernetes-service/skills/microsoft-azure-kubernetes-service-run-command.md
- name: aks-stop-start-cluster
  slug: microsoft-azure-kubernetes-service-stop-start-cluster
  url: https://artifacts.apis.io/microsoft-azure-kubernetes-service/skills/microsoft-azure-kubernetes-service-stop-start-cluster.md
- name: aks-upgrade-cluster
  slug: microsoft-azure-kubernetes-service-upgrade-cluster
  url: https://artifacts.apis.io/microsoft-azure-kubernetes-service/skills/microsoft-azure-kubernetes-service-upgrade-cluster.md
slug: microsoft-azure-kubernetes-service
tags:
- Microsoft Azure
- Cloud
- Containers
- DevOps
- Kubernetes
- Container Orchestration
use_cases:
- description: Deploy and manage microservices architectures with container orchestration and service mesh capabilities.
  name: Microservices Deployment
- description: Integrate AKS with Azure DevOps and GitHub Actions for automated build, test, and deployment workflows.
  name: CI/CD Pipelines
- description: Run Kubernetes workloads across on-premises and Azure environments with Azure Arc integration.
  name: Hybrid Cloud
- description: Deploy and scale ML model serving infrastructure using AKS with GPU-enabled node pools.
  name: Machine Learning
- description: Deploy containerized workloads to edge locations using AKS Edge Essentials and Azure IoT.
  name: Edge Computing
website: https://www.microsoft.com/
---
