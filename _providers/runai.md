---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Access Keys allow users to authenticate and interact programmatically with the NVIDIA Run:ai API. Each access key consists of a client ID and secret that can be used to obtain authentication tokens. A
  name: NVIDIA Run:ai Access Keys API
  slug: runai-access-keys-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Access rules provide user authorization to system resources and entities. It is managed using Role-based access control (RBAC) which is a policy-neutral access control mechanism defined around roles a
  name: NVIDIA Run:ai Access rules API
  slug: runai-access-rules-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Information specific to the Administrator Command Line Interface.
  name: NVIDIA Run:ai Administrator Command Line Interface API
  slug: runai-administrator-command-line-interface-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: AI Applications.
  name: NVIDIA Run:ai AI Applications API
  slug: runai-ai-applications-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: '**DEPRECATED:** Applications have been renamed to Service Accounts. Please use the [Service Accounts](/latest/#tag/Service-Accounts) endpoints instead. Create and manage applications in the tenant.'
  name: NVIDIA Run:ai Applications API
  slug: runai-applications-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Use these endpoints to create, manage and delete NVIDIA Run:ai Kubernetes clusters.
  name: NVIDIA Run:ai Clusters API
  slug: runai-clusters-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: A compute resource is a building block that represents compute resources such as GPUs, CPU cores, and CPU memory. The compute resources may consist of multiple physical resources, for example, 0.5 GPU
  name: NVIDIA Run:ai Compute API
  slug: runai-compute-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Use a ConfigMap as a data source location for data sets that are relevant to the workload being submitted.
  name: NVIDIA Run:ai ConfigMap API
  slug: runai-configmap-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Credentials are used to unlock protected resources such as applications, containers, and other assets. For more information, see [Credentials](https://run-ai-docs.nvidia.com/saas/workloads-in-nvidia-r
  name: NVIDIA Run:ai Credentials API
  slug: runai-credentials-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Departments, in the hierarchy of resource allocation, are above Projects. A Department can contain multiple Projects, and has its own quotas. A Department's quota supersedes the total of the Project q
  name: NVIDIA Run:ai Departments API
  slug: runai-departments-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Distributed Training, is the ability to split the training of a model among multiple processors. It is often a necessity when multi-GPU training no longer applies; typically when you require more GPUs
  name: NVIDIA Run:ai Distributed API
  slug: runai-distributed-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Distributed inference enables running inference workloads across multiple pods, typically to scale model serving beyond a single container or node. This approach is useful when a single instance canno
  name: NVIDIA Run:ai Distributed Inferences API
  slug: runai-distributed-inferences-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: An environment resource designates the container image, the image pull policy, working directory, security parameters, and others. It exposes all the necessary tools (open source, 3rd party, or custom
  name: NVIDIA Run:ai Environment API
  slug: runai-environment-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Workload events that occurred while the workload was running. Use to diagnose issue around workload scheduling.
  name: NVIDIA Run:ai Events API
  slug: runai-events-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Use Git as a data source location for data sets that are relevant to the workload being submitted.
  name: NVIDIA Run:ai Git API
  slug: runai-git-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Use a HostPath as a data source location for data sets that are relevant to the workload being submitted.
  name: NVIDIA Run:ai HostPath API
  slug: runai-hostpath-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: The Idps API from NVIDIA Run:ai — 3 operation(s) for idps.
  name: NVIDIA Run:ai Idps API
  slug: runai-idps-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: 'Inference workloads deploy trained models into a production environment to generate predictions from live data. These workloads are prioritized over Trainings and Workspaces during scheduling. NVIDIA '
  name: NVIDIA Run:ai Inferences API
  slug: runai-inferences-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Use to manage tenant logo files.
  name: NVIDIA Run:ai Logo API
  slug: runai-logo-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: '"Me" returns the authenticated user''s permissions within the system. It provides a comprehensive view of access rules (roles, subjects and scope) assigned to the current user. For more information see'
  name: NVIDIA Run:ai Me API
  slug: runai-me-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: The Network Topologies API enables administrators to reflect the hierarchical network topology connectivity of nodes in a data center, such as racks, blocks, and other organizational units, to improve
  name: NVIDIA Run:ai Network Topologies API
  slug: runai-network-topologies-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Use NFS as a data source location for data sets that are relevant to the workload being submitted.
  name: NVIDIA Run:ai NFS API
  slug: runai-nfs-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: 'Nodes are worker machines in Kubernetes and may be either a virtual or a physical machine, depending on the cluster. Each Node is managed by the NVIDIA Run:ai control plane. For more information, see '
  name: NVIDIA Run:ai Nodes API
  slug: runai-nodes-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Use to manage notification state.
  name: NVIDIA Run:ai Notification State API
  slug: runai-notification-state-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Use to get notification types.
  name: NVIDIA Run:ai Notification Types API
  slug: runai-notification-types-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: The NVIDIA NIM API provides endpoints to create and manage workloads that deploy NVIDIA Inference Microservices (NIM) through the NIM Operator. These workloads package optimized NVIDIA model servers a
  name: NVIDIA Run:ai NVIDIA NIM API
  slug: runai-nvidia-nim-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Org unit.
  name: NVIDIA Run:ai Org unit API
  slug: runai-org-unit-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: The Permissions API from NVIDIA Run:ai — 2 operation(s) for permissions.
  name: NVIDIA Run:ai Permissions API
  slug: runai-permissions-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Retrieve data about workload pods from your NVIDIA Run:ai platform.
  name: NVIDIA Run:ai Pods API
  slug: runai-pods-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: 'Policies allow administrators to impose restrictions and set default values for researcher workloads. Restrictions and default values can be placed on CPUs, GPUs, and other resources or entities. For '
  name: NVIDIA Run:ai Policy API
  slug: runai-policy-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Projects implement resource allocation policies and create segregation between different initiatives. It can represent a team, an individual, or an initiative that shares resources or has a specific r
  name: NVIDIA Run:ai Projects API
  slug: runai-projects-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Use a PVC as a data source location for data sets that are relevant to the workload being submitted.
  name: NVIDIA Run:ai PVC API
  slug: runai-pvc-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Use an images registry to enable the listting of repositories and tags that can be used as a data source location for data sets that are relevant to the workload being submitted.
  name: NVIDIA Run:ai Registry API
  slug: runai-registry-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: The Reports API from NVIDIA Run:ai — 5 operation(s) for reports.
  name: NVIDIA Run:ai Reports API
  slug: runai-reports-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: The Researcher Command Line Interface API from NVIDIA Run:ai — 9 operation(s) for researcher command line interface.
  name: NVIDIA Run:ai Researcher Command Line Interface API
  slug: runai-researcher-command-line-interface-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: The Researcher Command Line Interface Deprecated API from NVIDIA Run:ai — 9 operation(s) for researcher command line interface deprecated.
  name: NVIDIA Run:ai Researcher Command Line Interface Deprecated API
  slug: runai-researcher-command-line-interface-deprecated-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Revisions are associated with an inference workload and represent a snapshot of its configuration. A revision is created on each change to the inference workload.
  name: NVIDIA Run:ai Revisions API
  slug: runai-revisions-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: A role is a group of permissions that can be granted. Permissions are a set of actions that can be applied to entities. For more information, see [Roles](https://run-ai-docs.nvidia.com/saas/infrastruc
  name: NVIDIA Run:ai Roles API
  slug: runai-roles-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Use an S3 simple storage service as a data source location for data sets that are relevant to the workload being submitted.
  name: NVIDIA Run:ai S3 API
  slug: runai-s3-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Use a credentials as a data source location for data sets that are relevant to the workload being submitted.
  name: NVIDIA Run:ai Secret API
  slug: runai-secret-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Service accounts enable programmatic access to the NVIDIA Run:ai API, allowing applications or automated systems to authenticate and interact securely. Each service account is associated with an acces
  name: NVIDIA Run:ai Service Accounts API
  slug: runai-service-accounts-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: View and manage configuration settings for your organization.
  name: NVIDIA Run:ai Settings API
  slug: runai-settings-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: The storage class configuration API enables administrators to define, manage, and customize how storage classes are used across the NVIDIA Run:ai platform. Through this API, you can configure access m
  name: NVIDIA Run:ai Storage Class Configuration API
  slug: runai-storage-class-configuration-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: The Storage Classes API retrieves a list of available, pre-defined storage classes in the system.
  name: NVIDIA Run:ai Storage Classes API
  slug: runai-storage-classes-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Use to manage notifications subscriptions.
  name: NVIDIA Run:ai Subscriptions API
  slug: runai-subscriptions-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Templates are a pre-set configuration used to quickly configure and submit workloads using existing assets.
  name: NVIDIA Run:ai Template API
  slug: runai-template-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Manage tenant settings.
  name: NVIDIA Run:ai Tenant API
  slug: runai-tenant-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Use tokens to facilitate authentication to the NVIDIA Run:ai API. The API server must be configured to use the NVIDIA Run:ai identity service to validate authentication tokens.
  name: NVIDIA Run:ai Tokens API
  slug: runai-tokens-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Trainings are dedicated workloads that are specifically used for training models. They are by design preemptible workloads because they are used in unattended sessions where the scientists and researc
  name: NVIDIA Run:ai Trainings API
  slug: runai-trainings-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: '**DEPRECATED:** User Applications have been renamed to Access Keys. Please use the [Access Keys](/latest/#tag/Access-Keys) endpoints instead. User Applications allow users to authenticate and interact'
  name: NVIDIA Run:ai User Applications API
  slug: runai-user-applications-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: The Users API from NVIDIA Run:ai — 6 operation(s) for users.
  name: NVIDIA Run:ai Users API
  slug: runai-users-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Workload properties define the behavioral and scheduling characteristics of a workload submitted to the NVIDIA Run:ai platform. These properties such as type, category, and priority determine how work
  name: NVIDIA Run:ai Workload properties API
  slug: runai-workload-properties-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: This set of endpoints manages workload templates used to define reusable workload configurations across various workload types in the NVIDIA Run:ai platform. Templates help standardize workload defini
  name: NVIDIA Run:ai Workload templates API
  slug: runai-workload-templates-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Workloads are both native platform workloads, Workspaces, Training and Inference, as well as workloads that originate from third-party ML frameworks, tools, or the broader Kubernetes ecosystems. For m
  name: NVIDIA Run:ai Workloads API
  slug: runai-workloads-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: The Workloads batch API from NVIDIA Run:ai — 1 operation(s) for workloads batch.
  name: NVIDIA Run:ai Workloads batch API
  slug: runai-workloads-batch-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: The Workloads V2 API allows you to create, retrieve, and delete workloads that originate from third-party ML frameworks, tools, or the broader Kubernetes ecosystem. These workloads are registered in t
  name: NVIDIA Run:ai Workloads V2 API
  slug: runai-workloads-v2-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: A Workspace is a simplified tool for researchers to conduct experiments, build AI models, access standard MLOps tools, and collaborate with their peers. Workspaces abstract complex concepts related to
  name: NVIDIA Run:ai Workspaces API
  slug: runai-workspaces-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: The audit log provides audit trail information for user activity, changes to business objects and other important information. For more information, see Audit log.
  name: NVIDIA Run:ai Audit Logs API
  slug: runai-audit-logs-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Data source assets.
  name: NVIDIA Run:ai Data Sources API
  slug: runai-data-sources-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: The Data Volumes API from NVIDIA Run:ai — 5 operation(s) for data volumes.
  name: NVIDIA Run:ai Data Volumes API
  slug: runai-data-volumes-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: 'Node pools assist in managing heterogeneous resources effectively. A node pool is a set of nodes grouped into a bucket of resources using a predefined (for example, GPU-Type) or administrator-defined '
  name: NVIDIA Run:ai Node Pools API
  slug: runai-node-pools-api
- baseURL: https://app.run.ai
  baseurl_source: declared
  description: Notification Channels are the medium through which notifications are sent.
  name: NVIDIA Run:ai Notification Channels API
  slug: runai-notification-channels-api
artifact_total: 130
collections:
- collection_type: open
  name: NVIDIA Run:ai Access Keys API
  slug: open-runai-access-keys-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Access rules API
  slug: open-runai-access-rules-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Administrator Command Line Interface API
  slug: open-runai-administrator-command-line-interface-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys AI Applications API
  slug: open-runai-ai-applications-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Applications API
  slug: open-runai-applications-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Audit Logs API
  slug: open-runai-auditlogs-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Clusters API
  slug: open-runai-clusters-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Compute API
  slug: open-runai-compute-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Config Map API
  slug: open-runai-configmap-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Credentials API
  slug: open-runai-credentials-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Datasources API
  slug: open-runai-datasources-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Datavolumes API
  slug: open-runai-datavolumes-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Departments API
  slug: open-runai-departments-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Distributed API
  slug: open-runai-distributed-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Distributed Inferences API
  slug: open-runai-distributed-inferences-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Environment API
  slug: open-runai-environment-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Events API
  slug: open-runai-events-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Git API
  slug: open-runai-git-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Host Path API
  slug: open-runai-hostpath-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Idps API
  slug: open-runai-idps-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Inferences API
  slug: open-runai-inferences-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Logo API
  slug: open-runai-logo-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Me API
  slug: open-runai-me-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Network Topologies API
  slug: open-runai-network-topologies-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys NFS API
  slug: open-runai-nfs-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Node Pools API
  slug: open-runai-nodepools-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Nodes API
  slug: open-runai-nodes-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Notification State API
  slug: open-runai-notification-state-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Notification Types API
  slug: open-runai-notification-types-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Notification Channels API
  slug: open-runai-notificationchannels-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys NVIDIA NIM API
  slug: open-runai-nvidia-nim-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Org unit API
  slug: open-runai-org-unit-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Permissions API
  slug: open-runai-permissions-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Pods API
  slug: open-runai-pods-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Policy API
  slug: open-runai-policy-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Projects API
  slug: open-runai-projects-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys PVC API
  slug: open-runai-pvc-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Registry API
  slug: open-runai-registry-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Reports API
  slug: open-runai-reports-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Researcher Command Line Interface API
  slug: open-runai-researcher-command-line-interface-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Researcher Command Line Interface Deprecated API
  slug: open-runai-researcher-command-line-interface-deprecated-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Revisions API
  slug: open-runai-revisions-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Roles API
  slug: open-runai-roles-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys S3 API
  slug: open-runai-s3-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Secret API
  slug: open-runai-secret-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Service Accounts API
  slug: open-runai-service-accounts-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Settings API
  slug: open-runai-settings-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Storage Class Configuration API
  slug: open-runai-storage-class-configuration-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Storage Classes API
  slug: open-runai-storage-classes-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Subscriptions API
  slug: open-runai-subscriptions-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Template API
  slug: open-runai-template-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Tenant API
  slug: open-runai-tenant-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Tokens API
  slug: open-runai-tokens-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Trainings API
  slug: open-runai-trainings-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys User Applications API
  slug: open-runai-user-applications-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Users API
  slug: open-runai-users-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Workload properties API
  slug: open-runai-workload-properties-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Workload templates API
  slug: open-runai-workload-templates-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Workloads API
  slug: open-runai-workloads-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Workloads batch API
  slug: open-runai-workloads-batch-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Workloads V2 API
  slug: open-runai-workloads-v2-api
- collection_type: open
  name: NVIDIA Run:ai Access Keys Workspaces API
  slug: open-runai-workspaces-api
common:
- group: other
  href: https://artifacts.apis.io/runai/capabilities/runai-capability-edges.yml
  title: NVIDIA Run:ai Business Capability Map
  type: CapabilityMap
  url: capabilities/runai-capability-edges.yml
- group: other
  title: Nvidia
  type: ParentCompany
  url: https://apis.io/providers/nvidia/
- group: company
  title: ''
  type: Website
  url: https://www.nvidia.com/en-us/software/run-ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://run-ai-docs.nvidia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://run-ai-docs.nvidia.com/
- group: docs
  title: ''
  type: APIReference
  url: https://run-ai-docs.nvidia.com/api/readme.md
- group: start
  title: ''
  type: GettingStarted
  url: https://run-ai-docs.nvidia.com/saas/getting-started/quick-starts.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/run-ai
- group: start
  title: ''
  type: Login
  url: https://app.run.ai/
- group: docs
  href: https://artifacts.apis.io/runai/openapi/_original/runai-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/runai-openapi-original.json
- group: auth
  href: https://artifacts.apis.io/runai/authentication/runai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/runai/llms/runai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runai-llms.txt
- group: build
  href: https://artifacts.apis.io/runai/packages/runai-packages.yml
  title: ''
  type: Packages
  url: packages/runai-packages.yml
- group: build
  href: https://artifacts.apis.io/runai/packages/runai-packages.yml
  title: ''
  type: SDKs
  url: packages/runai-packages.yml
- group: build
  href: https://artifacts.apis.io/runai/cli/runai-cli.yml
  title: ''
  type: CLI
  url: cli/runai-cli.yml
- group: operate
  href: https://artifacts.apis.io/runai/changelog/runai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/runai-changelog.yml
- group: operate
  href: https://artifacts.apis.io/runai/lifecycle/runai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/runai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/runai/lifecycle/runai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/runai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/runai/conventions/runai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/runai-conventions.yml
- group: design
  href: https://artifacts.apis.io/runai/errors/runai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/runai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/runai/conformance/runai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runai-conformance.yml
- group: design
  href: https://artifacts.apis.io/runai/data-model/runai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/runai/mcp/runai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/runai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/runai/security/runai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/runai/overlays/runai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/runai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/runai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nvidia.com/en-us/about-nvidia/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nvidia.com/en-us/about-nvidia/privacy-policy/
created: '2026-07-17'
description: NVIDIA Run:ai (formerly run.ai) is an AI operations and GPU orchestration platform for Kubernetes that pools, schedules, and governs GPU compute across clusters for training, fine-tuning, and inference workloads. It provides fractional GPU sharing, dynamic scheduling, quota and policy management, multi-tenant projects and departments, and workload lifecycle control across SaaS, self-hosted, and multi-tenant deployments. run.ai was founded in Israel, backed by Insight Partners and other investors, and acquired by NVIDIA in 2024; the product is now delivered as NVIDIA Run:ai. Its control-plane REST API exposes programmatic management of clusters, node pools, projects, departments, workloads (workspaces, trainings, inferences, distributed), assets, policies, permissions, service accounts, and audit logs, authenticated with bearer JWT access tokens obtained from client-credentials access keys.
image: https://avatars.githubusercontent.com/u/37841801?v=4
layout: provider
modified: '2026-08-21'
name: NVIDIA Run:ai
nav: Providers
network: true
overview: 'NVIDIA Run:ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 62 APIs, including Access Keys API, Access rules API, Administrator Command Line Interface API, and 59 more. Tagged areas include Company, Artificial Intelligence, GPU, Machine Learning, and Kubernetes.


  The NVIDIA Run:ai catalog on APIs.io includes 1 Spectral governance ruleset.


  NVIDIA Run:ai''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, changelog, and 22 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: NVIDIA Run:ai API Rules
  rule_count: 63
  severity_counts:
    error: 39
    hint: 0
    info: 8
    warn: 16
  slug: runai-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.44
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 59.3
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 46.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 62
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/runai/runai-2026-08-17T081650.png
security:
- kind: authentication
  name: NVIDIA Run:ai Authentication
  slug: runai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: NVIDIA Run:ai Domain Security
  slug: runai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Launch an interactive workspace
  slug: runai-launch-workspace
  url: https://artifacts.apis.io/runai/skills/runai-launch-workspace.md
- name: Provision a department and project with GPU quota
  slug: runai-provision-project
  url: https://artifacts.apis.io/runai/skills/runai-provision-project.md
- name: Submit and manage a training workload
  slug: runai-submit-training-workload
  url: https://artifacts.apis.io/runai/skills/runai-submit-training-workload.md
slug: runai
tags:
- Company
- Artificial Intelligence
- GPU
- Machine Learning
- Kubernetes
- MLOps
- Compute
- Scheduling
- Infrastructure
- Container Orchestration
website: https://www.nvidia.com/en-us/software/run-ai/
---
