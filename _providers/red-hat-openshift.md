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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 235
  human_in_the_loop: 8
  name: Red Hat OpenShift Agentic Access
  operation_count: 476
  slug: red-hat-openshift-agentic-access
  summary_line: 476 operations · 235 acting · 8 human-in-the-loop
api_count: 11
apis:
- description: OpenShift Pipelines is a cloud-native CI/CD solution based on Tekton that runs pipelines as Kubernetes-native CRDs. The API provides resources for defining Tasks (individual steps), Pipelines (task gr
  name: Red Hat OpenShift Pipelines (Tekton) API
  slug: openshift-pipelines-api
- description: OpenShift GitOps is built on Argo CD and provides a GitOps continuous delivery solution for OpenShift clusters. The API exposes Application, AppProject, ApplicationSet, and Repository CRD resources fo
  name: Red Hat OpenShift GitOps (ArgoCD) API
  slug: openshift-gitops-api
- description: Red Hat OpenShift Service Mesh, based on Istio, Kiali, Jaeger, and Prometheus, provides traffic management, security, and observability for microservices. The Service Mesh API exposes Istio CRDs inclu
  name: Red Hat OpenShift Service Mesh API
  slug: openshift-service-mesh-api
- description: OpenShift Serverless, based on Knative, enables deploying and managing event-driven serverless workloads on OpenShift. The Serverless API exposes Knative Serving resources (Service, Route, Configurati
  name: Red Hat OpenShift Serverless (Knative) API
  slug: openshift-serverless-api
- description: Red Hat OpenShift Service on AWS (ROSA) is a fully managed OpenShift service co-managed by Red Hat and AWS. The ROSA API, exposed through the OCM service, provides operations for creating and managing
  name: Red Hat OpenShift Service on AWS (ROSA) API
  slug: rosa-api
- baseURL: https://api.{cluster}:6443
  baseurl_source: declared
  description: Build and BuildConfig resources for source-to-image and Dockerfile builds
  name: Red Hat OpenShift Builds API
  phrasing_intents:
  - id: listBuildConfigs
    intent: List build configs in a namespace
    question: Which build configs exist in my OpenShift namespace?
  - id: createBuildConfig
    intent: Create a build config
    question: How do I define a source-to-image build process for my images?
  - id: listBuilds
    intent: List builds in a namespace
    question: What builds have run in my namespace?
  phrasing_ops: 3
  slug: red-hat-openshift-builds-api
- baseURL: https://api.{cluster}:6443
  baseurl_source: declared
  description: DeploymentConfig resources for OpenShift-native deployment management
  name: Red Hat OpenShift Deployment Configs API
  phrasing_intents:
  - id: listDeploymentConfigs
    intent: List deployment configs in a namespace
    question: Which deployment configs exist in my OpenShift namespace?
  - id: createDeploymentConfig
    intent: Create a deployment config
    question: How do I create a new deployment config in a namespace?
  phrasing_ops: 2
  slug: red-hat-openshift-deployment-configs-api
- baseURL: https://api.{cluster}:6443
  baseurl_source: declared
  description: ImageStream and ImageStreamTag resources for container image management
  name: Red Hat OpenShift Image Streams API
  phrasing_intents:
  - id: listImageStreams
    intent: List image streams in a namespace
    question: Which image streams exist in my OpenShift namespace?
  - id: createImageStream
    intent: Create an image stream
    question: How do I track container image versions with an image stream?
  phrasing_ops: 2
  slug: red-hat-openshift-image-streams-api
- baseURL: https://api.{cluster}:6443
  baseurl_source: declared
  description: OpenShift Project resources for multi-tenant workspace management
  name: Red Hat OpenShift Projects API
  phrasing_intents:
  - id: listProjects
    intent: List my OpenShift projects
    question: Which OpenShift projects do I have access to?
  - id: createProject
    intent: Create a new OpenShift project
    question: How do I create a new OpenShift project to organize my team's work?
  - id: getProject
    intent: Get an OpenShift project
    question: What are the details of one OpenShift project?
  - id: updateProject
    intent: Replace an OpenShift project
    question: How do I replace an existing project's spec?
  - id: deleteProject
    intent: Delete an OpenShift project
    question: How do I delete a project and everything in it?
  phrasing_ops: 5
  slug: red-hat-openshift-projects-api
- baseURL: https://api.{cluster}:6443
  baseurl_source: declared
  description: Route resources for exposing services via HTTP/HTTPS hostnames
  name: Red Hat OpenShift Routes API
  phrasing_intents:
  - id: listRoutes
    intent: List routes in a namespace
    question: Which routes expose my services to external traffic in a namespace?
  - id: createRoute
    intent: Create a route to expose a service
    question: How do I expose a service to the internet with a hostname?
  - id: getRoute
    intent: Get a route's details
    question: What hostname and TLS settings does a specific route have?
  - id: updateRoute
    intent: Replace a route's configuration
    question: How do I change the hostname or TLS settings of an existing route?
  - id: deleteRoute
    intent: Delete a route
    question: How do I stop external traffic reaching a route?
  phrasing_ops: 5
  slug: red-hat-openshift-routes-api
- baseURL: https://api.{cluster}:6443
  baseurl_source: declared
  description: SCC resources for controlling pod security permissions
  name: Red Hat OpenShift Security Context Constraints API
  phrasing_intents:
  - id: listSecurityContextConstraints
    intent: List security context constraints
    question: Which security context constraints control how pods run on my cluster?
  phrasing_ops: 1
  slug: red-hat-openshift-security-context-constraints-api
- description: OAuth authentication and authorization API for OpenShift.
  name: OpenShift OAuth API
  slug: openshift-oauth-api
- description: API for managing application builds and build configurations.
  name: OpenShift Build API
  slug: openshift-build-api
- description: API for managing container images and image streams.
  name: OpenShift Image API
  slug: openshift-image-api
- description: API for managing OpenShift projects (namespace extensions).
  name: OpenShift Project API
  slug: openshift-project-api
- description: API for managing workload resources including Pods, Deployments, DeploymentConfigs, StatefulSets, Jobs, CronJobs, ReplicaSets, and DaemonSets.
  name: OpenShift Workloads API
  slug: openshift-workloads-api
- description: API for managing network configuration including Services, Endpoints, Ingress, NetworkPolicy, and EgressFirewall resources.
  name: OpenShift Network API
  slug: openshift-network-api
- description: API for managing storage resources including PersistentVolumes, PersistentVolumeClaims, StorageClasses, CSI drivers, and VolumeSnapshots.
  name: OpenShift Storage API
  slug: openshift-storage-api
- description: API for managing authorization resources including SubjectAccessReview, SelfSubjectAccessReview, LocalSubjectAccessReview, and TokenReview.
  name: OpenShift Authorization API
  slug: openshift-authorization-api
- description: API for managing autoscaling resources including HorizontalPodAutoscaler, ClusterAutoscaler, and MachineAutoscaler.
  name: OpenShift Autoscale API
  slug: openshift-autoscale-api
- description: API for managing cluster configuration resources including APIServer, Authentication, Infrastructure, Ingress, Network, OAuth, and Scheduler configuration.
  name: OpenShift Config API
  slug: openshift-config-api
- description: API for managing OpenShift web console extensions including ConsoleCLIDownload, ConsoleExternalLogLink, ConsoleLink, ConsoleNotification, and ConsolePlugin.
  name: OpenShift Console API
  slug: openshift-console-api
- description: API for managing cluster-level resources including ClusterVersion, ClusterOperator, and infrastructure resources.
  name: OpenShift Cluster API
  slug: openshift-cluster-api
- description: API for managing machine resources including Machine, MachineSet, MachineHealthCheck, and MachineAutoscaler for cluster node lifecycle management.
  name: OpenShift Machine API
  slug: openshift-machine-api
- description: API for managing OpenShift operator lifecycle and configuration including Etcd, Console, Network, DNS, IngressController, and other operator resources.
  name: OpenShift Operator API
  slug: openshift-operator-api
- description: API for managing OperatorHub resources including CatalogSources, Subscriptions, InstallPlans, and ClusterServiceVersions for the Operator Lifecycle Manager.
  name: OpenShift OperatorHub API
  slug: openshift-operatorhub-api
- description: API for managing templates that provide parameterized sets of objects for creating applications and services.
  name: OpenShift Template API
  slug: openshift-template-api
- description: API for managing security resources including SecurityContextConstraints, RangeAllocation, and PodSecurityPolicyReview for controlling pod security.
  name: OpenShift Security API
  slug: openshift-security-api
- description: API for managing role-based access control resources including Roles, ClusterRoles, RoleBindings, and ClusterRoleBindings.
  name: OpenShift RBAC API
  slug: openshift-rbac-api
- description: API for managing node-level resources including Node, RuntimeClass, and node configuration.
  name: OpenShift Node API
  slug: openshift-node-api
- description: API for managing monitoring and observability resources including Prometheus, Alertmanager, ServiceMonitor, and PrometheusRule.
  name: OpenShift Monitoring API
  slug: openshift-monitoring-api
- description: API for managing bare metal and infrastructure provisioning resources including BareMetalHost, Provisioning, and hardware management.
  name: OpenShift Provisioning API
  slug: openshift-provisioning-api
- description: API for managing scheduling and quota resources including ResourceQuota, LimitRange, PriorityClass, and ClusterResourceQuota.
  name: OpenShift Schedule and Quota API
  slug: openshift-schedule-and-quota-api
- description: API for managing metadata resources including ConfigMaps, Secrets, Events, Namespaces, and ServiceAccounts.
  name: OpenShift Metadata API
  slug: openshift-metadata-api
- description: Managed service API for installing, modifying, operating, and upgrading Red Hat OpenShift clusters across cloud providers.
  name: OpenShift Cluster Manager API
  slug: openshift-cluster-manager-api
- baseURL: https://api.openshift.com
  baseurl_source: declared
  description: The Accounts Mgmt API from Red Hat OpenShift — 87 operation(s) for accounts mgmt.
  name: Red Hat OpenShift Accounts Mgmt API
  slug: red-hat-openshift-accounts-mgmt-api
- baseURL: https://api.openshift.com
  baseurl_source: declared
  description: The Addons Mgmt API from Red Hat OpenShift — 3 operation(s) for addons mgmt.
  name: Red Hat OpenShift Addons Mgmt API
  phrasing_intents:
  - id: getApiAddonsMgmtV1Addons
    intent: List add-ons available for clusters
    question: Which add-ons can I install on my OpenShift clusters?
  - id: postApiAddonsMgmtV1Addons
    intent: Create a new add-on
    question: How do I register a new add-on for my cluster catalog?
  - id: deleteApiAddonsMgmtV1AddonsById
    intent: Delete an add-on
    question: How do I remove an add-on from the catalog?
  - id: getApiAddonsMgmtV1AddonsById
    intent: Get an add-on
    question: What install mode and parameters does a specific add-on have?
  - id: patchApiAddonsMgmtV1AddonsById
    intent: Update an add-on
    question: How do I change the parameters of an existing add-on?
  - id: getApiAddonsMgmtV1AddonsByIdVersions
    intent: List versions of an add-on
    question: Which versions of an add-on are available?
  - id: postApiAddonsMgmtV1AddonsByIdVersions
    intent: Create a version of an add-on
    question: How do I add a new version to an existing add-on?
  phrasing_ops: 7
  slug: red-hat-openshift-addons-mgmt-api
- baseURL: https://api.openshift.com
  baseurl_source: declared
  description: The Authorizations API from Red Hat OpenShift — 10 operation(s) for authorizations.
  name: Red Hat OpenShift Authorizations API
  phrasing_intents:
  - id: postApiAuthorizationsV1AccessReview
    intent: Check an account's access to a resource
    question: Can I check whether a user has permission to perform an action on a cluster?
  - id: postApiAuthorizationsV1CapabilityReview
    intent: Check an account's capability
    question: Can I check what capabilities an account has for a given type?
  - id: postApiAuthorizationsV1ExportControlReview
    intent: Check export control restrictions
    question: Is a user restricted from downloading Red Hat software due to export controls?
  - id: postApiAuthorizationsV1FeatureReview
    intent: Check an account's ability to toggle a feature
    question: Can I check whether a user is allowed to toggle a feature on a cluster?
  - id: postApiAuthorizationsV1ResourceReview
    intent: List resources an account can act on
    question: Which clusters or subscriptions can an account perform an action on?
  - id: postApiAuthorizationsV1SelfAccessReview
    intent: Check my own access to a resource
    question: Can I check whether I have permission to perform an action on a cluster?
  - id: postApiAuthorizationsV1SelfFeatureReview
    intent: Check my own ability to toggle a feature
    question: Can I check whether I am allowed to toggle a feature on my own?
  - id: postApiAuthorizationsV1SelfResourceReview
    intent: List resources I could act on
    question: Which resources could I perform an action on across my clusters?
  phrasing_ops: 10
  slug: red-hat-openshift-authorizations-api
- baseURL: https://api.openshift.com
  baseurl_source: declared
  description: The Clusters Mgmt API from Red Hat OpenShift — 163 operation(s) for clusters mgmt.
  name: Red Hat OpenShift Clusters Mgmt API
  slug: red-hat-openshift-clusters-mgmt-api
- baseURL: https://api.openshift.com
  baseurl_source: declared
  description: The Service Logs API from Red Hat OpenShift — 6 operation(s) for service logs.
  name: Red Hat OpenShift Service Logs API
  phrasing_intents:
  - id: getApiServiceLogsV1ClusterLogs
    intent: List all service logs
    question: Can I pull every service log record from the warehouse?
  - id: postApiServiceLogsV1ClusterLogs
    intent: Create a service log record
    question: How do I add a new service log entry?
  - id: deleteApiServiceLogsV1ClusterLogsById
    intent: Delete a service log record
    question: How do I remove a service log record?
  - id: getApiServiceLogsV1ClusterLogsById
    intent: Get a service log record
    question: Can I fetch one service log by its id?
  - id: getApiServiceLogsV1ClustersClusterLogs
    intent: Search service logs across all clusters
    question: How do I search the service logs of every OpenShift cluster?
  - id: getApiServiceLogsV1ClustersClusterLogsNotifications
    intent: Check notification status for a cluster's logs
    question: Has a notification been sent for a cluster's service logs?
  - id: getApiServiceLogsV1ClustersByUuidClusterLogs
    intent: Get service logs for one cluster
    question: How do I read the service logs for a single cluster by UUID?
  - id: deleteApiServiceLogsV1Warehouse
    intent: Warehouse service logs for clusters
    question: How do I warehouse service logs for clusters?
  phrasing_ops: 9
  slug: red-hat-openshift-service-logs-api
- baseURL: https://api.openshift.com
  baseurl_source: declared
  description: Manage cluster add-on installations
  name: Red Hat OpenShift Add Ons API
  phrasing_intents:
  - id: listClusterAddons
    intent: List add-ons installed on a cluster
    question: Which add-ons are installed on my cluster?
  - id: installClusterAddon
    intent: Install an add-on on a cluster
    question: How do I install an add-on on an existing cluster?
  phrasing_ops: 2
  slug: red-hat-openshift-add-ons-api
- baseURL: https://api.openshift.com
  baseurl_source: declared
  description: Manage OpenShift clusters across cloud providers
  name: Red Hat OpenShift Clusters API
  phrasing_intents:
  - id: listClusters
    intent: List OpenShift clusters registered with the Cluster Manager
    question: Which OpenShift clusters am I managing through the Cluster Manager?
  - id: createCluster
    intent: Create an OpenShift cluster
    question: How do I provision a new ROSA cluster on AWS?
  - id: getCluster
    intent: Get an OpenShift cluster
    question: What are the details of one of my OpenShift clusters?
  - id: updateCluster
    intent: Update an OpenShift cluster
    question: Can I change the number of nodes on an existing cluster?
  - id: deleteCluster
    intent: Delete an OpenShift cluster
    question: How do I tear down an OpenShift cluster I no longer need?
  phrasing_ops: 5
  slug: red-hat-openshift-clusters-api
- baseURL: https://api.openshift.com
  baseurl_source: declared
  description: Configure authentication providers for clusters
  name: Red Hat OpenShift Identity Providers API
  phrasing_intents:
  - id: listIdentityProviders
    intent: List a cluster's identity providers
    question: Which identity providers are configured for user authentication on my cluster?
  - id: createIdentityProvider
    intent: Add an identity provider to a cluster
    question: How do I add an OAuth identity provider so users can log in to my cluster?
  phrasing_ops: 2
  slug: red-hat-openshift-identity-providers-api
- baseURL: https://api.openshift.com
  baseurl_source: declared
  description: Manage compute node pools for clusters
  name: Red Hat OpenShift Machine Pools API
  phrasing_intents:
  - id: listMachinePools
    intent: List a cluster's machine pools
    question: What node groups are configured on my OpenShift cluster?
  - id: createMachinePool
    intent: Add a machine pool to a cluster
    question: How do I add a new node group to an existing cluster?
  phrasing_ops: 2
  slug: red-hat-openshift-machine-pools-api
- baseURL: https://api.openshift.com
  baseurl_source: declared
  description: Query available OpenShift versions
  name: Red Hat OpenShift Versions API
  phrasing_intents:
  - id: listVersions
    intent: List OpenShift versions for clusters
    question: Which OpenShift Container Platform versions can I create clusters with?
  phrasing_ops: 1
  slug: red-hat-openshift-versions-api
artifact_total: 151
collections:
- collection_type: postman
  name: Red Hat OpenShift Container Platform Add-ons API
  slug: postman-red-hat-openshift-add-ons-api
- collection_type: postman
  name: Red Hat OpenShift Container Platform Add-ons Builds API
  slug: postman-red-hat-openshift-builds-api
- collection_type: postman
  name: Red Hat OpenShift Container Platform Add-ons Clusters API
  slug: postman-red-hat-openshift-clusters-api
- collection_type: postman
  name: Red Hat OpenShift Container Platform Add-ons Deployment Configs API
  slug: postman-red-hat-openshift-deployment-configs-api
- collection_type: postman
  name: Red Hat OpenShift Container Platform Add-ons Identity Providers API
  slug: postman-red-hat-openshift-identity-providers-api
- collection_type: postman
  name: Red Hat OpenShift Container Platform Add-ons Image Streams API
  slug: postman-red-hat-openshift-image-streams-api
- collection_type: postman
  name: Red Hat OpenShift Container Platform Add-ons Machine Pools API
  slug: postman-red-hat-openshift-machine-pools-api
- collection_type: postman
  name: Red Hat OpenShift Container Platform Add-ons Projects API
  slug: postman-red-hat-openshift-projects-api
- collection_type: postman
  name: Red Hat OpenShift Container Platform Add-ons Routes API
  slug: postman-red-hat-openshift-routes-api
- collection_type: postman
  name: Red Hat OpenShift Container Platform Add-ons Security Context Constraints API
  slug: postman-red-hat-openshift-security-context-constraints-api
- collection_type: postman
  name: Red Hat OpenShift Container Platform Add-ons Versions API
  slug: postman-red-hat-openshift-versions-api
- collection_type: open
  name: Red Hat OpenShift Container Platform Add-ons API
  slug: open-red-hat-openshift-add-ons-api
- collection_type: open
  name: Red Hat OpenShift Container Platform API
  slug: open-red-hat-openshift-api
- collection_type: open
  name: Red Hat OpenShift Container Platform Add-ons Builds API
  slug: open-red-hat-openshift-builds-api
- collection_type: open
  name: Red Hat OpenShift Cluster Manager API
  slug: open-red-hat-openshift-cluster-manager
- collection_type: open
  name: Red Hat OpenShift Container Platform Add-ons Clusters API
  slug: open-red-hat-openshift-clusters-api
- collection_type: open
  name: Red Hat OpenShift Container Platform Add-ons Deployment Configs API
  slug: open-red-hat-openshift-deployment-configs-api
- collection_type: open
  name: Red Hat OpenShift Container Platform Add-ons Identity Providers API
  slug: open-red-hat-openshift-identity-providers-api
- collection_type: open
  name: Red Hat OpenShift Container Platform Add-ons Image Streams API
  slug: open-red-hat-openshift-image-streams-api
- collection_type: open
  name: Red Hat OpenShift Container Platform Add-ons Machine Pools API
  slug: open-red-hat-openshift-machine-pools-api
- collection_type: open
  name: Red Hat OpenShift Container Platform Add-ons Projects API
  slug: open-red-hat-openshift-projects-api
- collection_type: open
  name: Red Hat OpenShift Container Platform Add-ons Routes API
  slug: open-red-hat-openshift-routes-api
- collection_type: open
  name: Red Hat OpenShift Container Platform Add-ons Security Context Constraints API
  slug: open-red-hat-openshift-security-context-constraints-api
- collection_type: open
  name: Red Hat OpenShift Container Platform Add-ons Versions API
  slug: open-red-hat-openshift-versions-api
common:
- group: design
  href: https://artifacts.apis.io/red-hat-openshift/rules/red-hat-openshift-rules.yml
  title: ''
  type: Spectral
  url: rules/red-hat-openshift-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat-openshift/rules/red-hat-openshift-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/red-hat-openshift-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat-openshift/json-ld/red-hat-openshift-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/red-hat-openshift-context.jsonld
- group: design
  href: https://artifacts.apis.io/red-hat-openshift/data-model/red-hat-openshift-data-model.yml
  title: ''
  type: DataModel
  url: data-model/red-hat-openshift-data-model.yml
- group: build
  href: https://artifacts.apis.io/red-hat-openshift/cli/red-hat-openshift-cli.yml
  title: ''
  type: CLI
  url: cli/red-hat-openshift-cli.yml
- group: design
  href: https://artifacts.apis.io/red-hat-openshift/errors/red-hat-openshift-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/red-hat-openshift-problem-types.yml
- group: design
  href: https://artifacts.apis.io/red-hat-openshift/conformance/red-hat-openshift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/red-hat-openshift-conformance.yml
- group: other
  href: https://artifacts.apis.io/red-hat-openshift/overlays/red-hat-openshift-add-ons-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/red-hat-openshift-add-ons-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/red-hat-openshift/llms/red-hat-openshift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/red-hat-openshift-llms.txt
- group: auth
  href: https://artifacts.apis.io/red-hat-openshift/well-known/red-hat-openshift-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/red-hat-openshift-security.txt
- group: agent
  href: https://artifacts.apis.io/red-hat-openshift/well-known/red-hat-openshift-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/red-hat-openshift-well-known.yml
- group: other
  href: https://artifacts.apis.io/red-hat-openshift/hosts/red-hat-openshift-hosts.yml
  title: ''
  type: Hosts
  url: hosts/red-hat-openshift-hosts.yml
- group: build
  href: https://artifacts.apis.io/red-hat-openshift/integrations/red-hat-openshift-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/red-hat-openshift-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/red-hat-openshift/vendors/red-hat-openshift-vendors.yml
  title: ''
  type: Vendors
  url: vendors/red-hat-openshift-vendors.yml
- group: build
  href: https://artifacts.apis.io/red-hat-openshift/packages/red-hat-openshift-packages.yml
  title: ''
  type: SDKs
  url: packages/red-hat-openshift-packages.yml
- group: build
  href: https://artifacts.apis.io/red-hat-openshift/packages/red-hat-openshift-packages.yml
  title: ''
  type: Packages
  url: packages/red-hat-openshift-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.redhat.com/en/trust
- group: auth
  title: ''
  type: Security
  url: https://access.redhat.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.redhat.com/en/about/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://access.redhat.com/management
- group: start
  title: ''
  type: GettingStarted
  url: https://www.redhat.com/zh-cn/technologies/cloud-computing/openshift/get-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.redhat.com/
- group: commercial
  href: https://artifacts.apis.io/red-hat-openshift/plans/red-hat-openshift-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/red-hat-openshift-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/red-hat-openshift/rate-limits/red-hat-openshift-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/red-hat-openshift-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/red-hat-openshift/finops/red-hat-openshift-finops.yml
  title: ''
  type: FinOps
  url: finops/red-hat-openshift-finops.yml
- group: other
  href: https://artifacts.apis.io/red-hat-openshift/capabilities/red-hat-openshift-capability-edges.yml
  title: Red Hat OpenShift Business Capability Map
  type: CapabilityMap
  url: capabilities/red-hat-openshift-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/red-hat-openshift/overview
- group: agent
  href: https://artifacts.apis.io/red-hat-openshift/agentic-access/red-hat-openshift-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/red-hat-openshift-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-openshift/security/red-hat-openshift-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/red-hat-openshift-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-openshift/security/red-hat-openshift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/red-hat-openshift-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-openshift/authentication/red-hat-openshift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/red-hat-openshift-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.redhat.com/en/technologies/cloud-computing/openshift
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openshift.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.redhat.com/en/technologies/cloud-computing/openshift/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.redhat.com/en/blog/channel/red-hat-openshift
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openshift
- group: start
  title: ''
  type: Signup
  url: https://www.redhat.com/en/technologies/cloud-computing/openshift/try-it
- group: operate
  title: ''
  type: StatusPage
  url: https://status.redhat.com/
- group: operate
  title: ''
  type: Support
  url: https://access.redhat.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redhat.com/en/about/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redhat.com/en/about/agreements
- group: learn
  title: ''
  type: Training
  url: https://www.redhat.com/en/services/training-and-certification
- group: docs
  href: https://artifacts.apis.io/red-hat-openshift/openapi/_original/red-hat-openshift-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/red-hat-openshift-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/red-hat-openshift/openapi/_original/red-hat-openshift-cluster-manager-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/red-hat-openshift-cluster-manager-openapi.yml
- group: design
  href: https://artifacts.apis.io/red-hat-openshift/json-ld/red-hat-openshift-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/red-hat-openshift-context.jsonld
- group: docs
  href: https://artifacts.apis.io/red-hat-openshift/json-schema/red-hat-openshift-project-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/red-hat-openshift-project-schema.json
- group: design
  href: https://artifacts.apis.io/red-hat-openshift/json-structure/red-hat-openshift-project-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/red-hat-openshift-project-structure.json
- group: design
  href: https://artifacts.apis.io/red-hat-openshift/rules/red-hat-openshift-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/red-hat-openshift-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat-openshift/vocabulary/red-hat-openshift-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/red-hat-openshift-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/red-hat-openshift/privacy/red-hat-openshift-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/red-hat-openshift-privacy-policy.yml
created: '2026-03-26'
description: Red Hat OpenShift is an enterprise Kubernetes platform that provides a consistent hybrid cloud foundation for building, deploying, and scaling containerized applications. OpenShift extends Kubernetes with developer productivity tools, built-in CI/CD pipelines, integrated monitoring and logging, automated cluster management, role-based access control, and security policies. It supports deployments on bare metal, virtual machines, public clouds, and managed OpenShift services (ROSA, ARO, RHOIC). The OpenShift REST API exposes hundreds of Kubernetes and OpenShift-specific resource types organized into API groups for workload management, networking, storage, security, builds, pipelines, and cluster configuration.
examples:
- key_count: 2
  name: Red Hat OpenShift Create Project Example
  slug: red-hat-openshift-create-project-example
- key_count: 2
  name: Red Hat OpenShift Create Route Example
  slug: red-hat-openshift-create-route-example
finops:
- has_sources: true
  method: derived
  name: Red Hat OpenShift Finops
  primary_unit: hour
  service_category: ''
  slug: red-hat-openshift-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/red-hat-openshift.png
json_schemas:
- name: AccessReviewResponse
  property_count: 10
  slug: red-hat-openshift-access-review-response
- name: AccessReview
  property_count: 7
  slug: red-hat-openshift-access-review
- name: AddOnInstallationList
  property_count: 1
  slug: red-hat-openshift-add-on-installation-list
- name: AddOnInstallation
  property_count: 4
  slug: red-hat-openshift-add-on-installation
- name: AddOnList
  property_count: 5
  slug: red-hat-openshift-add-on-list
- name: AddOn
  property_count: 26
  slug: red-hat-openshift-add-on
- name: AddOnVersionList
  property_count: 5
  slug: red-hat-openshift-add-on-version-list
- name: AddOnVersion
  property_count: 3
  slug: red-hat-openshift-add-on-version
- name: AddOnInstallation
  property_count: 4
  slug: red-hat-openshift-addoninstallation
- name: AddOnInstallationList
  property_count: 1
  slug: red-hat-openshift-addoninstallationlist
- name: AWS
  property_count: 24
  slug: red-hat-openshift-aws
- name: BuildConfigList
  property_count: 1
  slug: red-hat-openshift-build-config-list
- name: BuildConfig
  property_count: 4
  slug: red-hat-openshift-build-config
- name: BuildList
  property_count: 1
  slug: red-hat-openshift-build-list
- name: Build
  property_count: 4
  slug: red-hat-openshift-build
- name: BuildConfig
  property_count: 4
  slug: red-hat-openshift-buildconfig
- name: BuildConfigList
  property_count: 1
  slug: red-hat-openshift-buildconfiglist
- name: BuildList
  property_count: 1
  slug: red-hat-openshift-buildlist
- name: CapabilityReviewRequest
  property_count: 6
  slug: red-hat-openshift-capability-review-request
- name: ClusterAuthorizationRequest
  property_count: 17
  slug: red-hat-openshift-cluster-authorization-request
- name: ClusterAutoscaler
  property_count: 13
  slug: red-hat-openshift-cluster-autoscaler
- name: ClusterList
  property_count: 5
  slug: red-hat-openshift-cluster-list
- name: ClusterLogList
  property_count: 5
  slug: red-hat-openshift-cluster-log-list
- name: ClusterLogNotificationList
  property_count: 5
  slug: red-hat-openshift-cluster-log-notification-list
- name: ClusterLogRequest
  property_count: 21
  slug: red-hat-openshift-cluster-log-request
- name: ClusterLog
  property_count: 21
  slug: red-hat-openshift-cluster-log
- name: ClusterPatch
  property_count: 2
  slug: red-hat-openshift-cluster-patch
- name: Cluster
  property_count: 15
  slug: red-hat-openshift-cluster
- name: ClusterList
  property_count: 5
  slug: red-hat-openshift-clusterlist
- name: ClusterPatch
  property_count: 2
  slug: red-hat-openshift-clusterpatch
- name: DeploymentConfigList
  property_count: 1
  slug: red-hat-openshift-deployment-config-list
- name: DeploymentConfig
  property_count: 5
  slug: red-hat-openshift-deployment-config
- name: DeploymentConfig
  property_count: 5
  slug: red-hat-openshift-deploymentconfig
- name: DeploymentConfigList
  property_count: 1
  slug: red-hat-openshift-deploymentconfiglist
- name: Error
  property_count: 5
  slug: red-hat-openshift-error
- name: IdentityProviderList
  property_count: 1
  slug: red-hat-openshift-identity-provider-list
- name: IdentityProvider
  property_count: 4
  slug: red-hat-openshift-identity-provider
- name: IdentityProvider
  property_count: 4
  slug: red-hat-openshift-identityprovider
- name: IdentityProviderList
  property_count: 1
  slug: red-hat-openshift-identityproviderlist
- name: ImageStreamList
  property_count: 1
  slug: red-hat-openshift-image-stream-list
- name: ImageStream
  property_count: 5
  slug: red-hat-openshift-image-stream
- name: ImageStream
  property_count: 5
  slug: red-hat-openshift-imagestream
- name: ImageStreamList
  property_count: 1
  slug: red-hat-openshift-imagestreamlist
- name: MachinePoolList
  property_count: 1
  slug: red-hat-openshift-machine-pool-list
- name: MachinePool
  property_count: 7
  slug: red-hat-openshift-machine-pool
- name: MachinePool
  property_count: 7
  slug: red-hat-openshift-machinepool
- name: MachinePoolList
  property_count: 1
  slug: red-hat-openshift-machinepoollist
- name: NodePool
  property_count: 19
  slug: red-hat-openshift-node-pool
- name: NotifyDetailsRequest
  property_count: 9
  slug: red-hat-openshift-notify-details-request
- name: ObjectMeta
  property_count: 7
  slug: red-hat-openshift-objectmeta
- name: ProjectList
  property_count: 4
  slug: red-hat-openshift-project-list
- name: Red Hat OpenShift Project
  property_count: 5
  slug: red-hat-openshift-project
- name: ProjectList
  property_count: 4
  slug: red-hat-openshift-projectlist
- name: ResourceReview
  property_count: 7
  slug: red-hat-openshift-resource-review
- name: RouteList
  property_count: 1
  slug: red-hat-openshift-route-list
- name: Route
  property_count: 5
  slug: red-hat-openshift-route
- name: RouteList
  property_count: 1
  slug: red-hat-openshift-routelist
- name: SecurityContextConstraintsList
  property_count: 1
  slug: red-hat-openshift-security-context-constraints-list
- name: SecurityContextConstraints
  property_count: 7
  slug: red-hat-openshift-securitycontextconstraints
- name: SecurityContextConstraintsList
  property_count: 1
  slug: red-hat-openshift-securitycontextconstraintslist
- name: SelfAccessReview
  property_count: 6
  slug: red-hat-openshift-self-access-review
- name: SelfResourceReview
  property_count: 6
  slug: red-hat-openshift-self-resource-review
- name: Status
  property_count: 6
  slug: red-hat-openshift-status
- name: SubscriptionPatchRequest
  property_count: 25
  slug: red-hat-openshift-subscription-patch-request
- name: VersionList
  property_count: 1
  slug: red-hat-openshift-version-list
- name: Version
  property_count: 18
  slug: red-hat-openshift-version
- name: VersionList
  property_count: 1
  slug: red-hat-openshift-versionlist
- name: WarehouseCount
  property_count: 1
  slug: red-hat-openshift-warehouse-count
json_structures:
- name: Red Hat OpenShift Project Structure
  property_count: 0
  slug: red-hat-openshift-project-structure
- name: Red Hat OpenShift Structure
  property_count: 0
  slug: red-hat-openshift-structure
jsonld:
- class_count: 3
  name: Red Hat Openshift Context
  property_count: 20
  slug: red-hat-openshift-context
layout: provider
modified: '2026-09-16'
name: Red Hat OpenShift
nav: Providers
network: true
overview: 'Red Hat OpenShift publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Builds API, Deployment Configs API, Image Streams API, and 42 more. Tagged areas include Containers, Enterprise, Hybrid Cloud, Kubernetes, and Platform-as-a-Service.


  The Red Hat OpenShift catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Red Hat OpenShift''s developer surface includes CLI, getting-started guide, authentication, documentation, pricing, engineering blog, signup flow, and 43 more developer resources.'
plans:
- name: Red Hat OpenShift Plans Pricing
  plan_count: 5
  slug: red-hat-openshift-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Red Hat OpenShift Rate Limits
  slug: red-hat-openshift-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Red Hat OpenShift — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: red-hat-openshift-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Red Hat OpenShift API Rules
  rule_count: 13
  severity_counts:
    error: 6
    hint: 0
    info: 3
    warn: 4
  slug: red-hat-openshift-rules
score:
  band: strong
  composite: 65.5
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
    base: 62.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.52
  coverage:
    artifact_dirs: 39
    catalog_earned: 79.8
    catalog_earned_first_party: 12.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 70.9
    developer_ergonomics: 66.3
    discoverability: 92.9
    operational_transparency: 33.3
  previous_composite: 65.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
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
screenshot: https://apis.io/screenshots/red-hat-openshift/red-hat-openshift-2026-06-20T192719.png
security:
- kind: authentication
  name: Red Hat OpenShift Authentication
  slug: red-hat-openshift-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Red Hat OpenShift Domain Security
  slug: red-hat-openshift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Red Hat OpenShift Vulnerability Disclosure
  slug: red-hat-openshift-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: red-hat-openshift
tags:
- Containers
- Enterprise
- Hybrid Cloud
- Kubernetes
- Platform-as-a-Service
- Red Hat
website: https://www.redhat.com/en/technologies/cloud-computing/openshift
---
