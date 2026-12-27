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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bound
    cli: half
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 33.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Kubernetes Agentic Access
  operation_count: 34
  slug: kubernetes-agentic-access
  summary_line: 34 operations · 17 acting
api_count: 1
apis:
- baseURL: https://kubernetes.default.svc
  baseurl_source: declared
  description: Autoscaling resources including HorizontalPodAutoscalers for automatically scaling workloads based on observed metrics.
  name: Kubernetes Autoscaling API
  phrasing_intents:
  - id: listNamespacedHorizontalPodAutoscalers
    intent: List HorizontalPodAutoscalers in a namespace
    question: Which HorizontalPodAutoscalers exist in my namespace?
  - id: createNamespacedHorizontalPodAutoscaler
    intent: Create a HorizontalPodAutoscaler
    question: How do I autoscale my deployment's replicas based on CPU?
  phrasing_ops: 2
  slug: kubernetes-autoscaling-api
- baseURL: https://kubernetes.default.svc
  baseurl_source: declared
  description: Cluster-level resources including Namespaces, Nodes, ServiceAccounts, and RBAC resources for cluster administration.
  name: Kubernetes Cluster API
  phrasing_intents:
  - id: listNamespaces
    intent: List namespaces in the cluster
    question: Which namespaces exist in my Kubernetes cluster?
  - id: createNamespace
    intent: Create a namespace
    question: How do I create a new namespace for my teams?
  - id: getNamespace
    intent: Get a namespace
    question: What is the status and resource quota of a namespace?
  - id: replaceNamespace
    intent: Replace a namespace
    question: How do I fully replace a namespace's spec and status?
  - id: deleteNamespace
    intent: Delete a namespace
    question: How do I delete a namespace and everything in it?
  - id: listNodes
    intent: List nodes in the cluster
    question: Which worker nodes are in my cluster?
  - id: getNode
    intent: Get a node
    question: What is the capacity and allocatable resources of a node?
  phrasing_ops: 7
  slug: kubernetes-cluster-api
- baseURL: https://kubernetes.default.svc
  baseurl_source: declared
  description: Configuration and storage resources including ConfigMaps, Secrets, PersistentVolumes, and PersistentVolumeClaims.
  name: Kubernetes Config API
  phrasing_intents:
  - id: listNamespacedConfigMaps
    intent: List ConfigMaps in a namespace
    question: Which configuration maps are stored in a given namespace?
  - id: createNamespacedConfigMap
    intent: Create a ConfigMap in a namespace
    question: How do I create a ConfigMap to hold configuration data for my pods?
  - id: listNamespacedSecrets
    intent: List Secrets in a namespace
    question: What secrets are stored in a namespace?
  - id: createNamespacedSecret
    intent: Create a Secret
    question: How do I store a password or token as a Secret?
  phrasing_ops: 4
  slug: kubernetes-config-api
- baseURL: https://kubernetes.default.svc
  baseurl_source: declared
  description: Event resources capturing occurrences within the cluster such as pod scheduling, container restarts, and resource state changes.
  name: Kubernetes Events API
  phrasing_intents:
  - id: listNamespacedEvents
    intent: List events in a namespace
    question: What events happened in my namespace recently?
  phrasing_ops: 1
  slug: kubernetes-events-api
- baseURL: https://kubernetes.default.svc
  baseurl_source: declared
  description: The Namespaces API from Kubernetes — 2 operation(s) for namespaces.
  name: Kubernetes Namespaces API
  phrasing_intents:
  - id: listNamespacedServices
    intent: List services in a namespace
    question: Which services exist in a given namespace?
  - id: createNamespacedService
    intent: Create a service in a namespace
    question: How do I expose a deployment's pods as a service in a namespace?
  - id: getNamespacedService
    intent: Get a service in a namespace
    question: What cluster IP and ports does a service have?
  - id: replaceNamespacedService
    intent: Replace a service in a namespace
    question: How do I change which pods a service routes to?
  - id: deleteNamespacedService
    intent: Delete a service in a namespace
    question: How do I remove a service from a namespace?
  phrasing_ops: 5
  slug: kubernetes-namespaces-api
- baseURL: https://kubernetes.default.svc
  baseurl_source: declared
  description: Role-based access control resources including Roles, RoleBindings, ClusterRoles, and ClusterRoleBindings for managing authorization.
  name: Kubernetes RBAC API
  phrasing_intents:
  - id: listClusterRoles
    intent: List cluster-wide roles
    question: Which ClusterRoles exist across my whole cluster?
  - id: createClusterRole
    intent: Create a cluster role
    question: How do I define a new role that applies across the whole cluster?
  phrasing_ops: 2
  slug: kubernetes-rbac-api
- baseURL: https://kubernetes.default.svc
  baseurl_source: declared
  description: Workload resources including Pods, Deployments, StatefulSets, DaemonSets, ReplicaSets, Jobs, and CronJobs for managing containerized applications.
  name: Kubernetes Workloads API
  phrasing_intents:
  - id: listNamespacedPods
    intent: List pods in a namespace
    question: Which pods are running in my namespace?
  - id: createNamespacedPod
    intent: Create a pod
    question: How do I deploy a new pod into a namespace?
  - id: getNamespacedPod
    intent: Get a pod
    question: What phase is a particular pod in?
  - id: replaceNamespacedPod
    intent: Replace a pod
    question: Can I replace a pod's definition directly?
  - id: deleteNamespacedPod
    intent: Delete a pod
    question: How do I delete a pod so its controller restarts it?
  - id: readNamespacedPodLog
    intent: Read a pod's logs
    question: How do I stream the logs from a container in a pod?
  - id: listNamespacedDeployments
    intent: List deployments in a namespace
    question: Which deployments are in my namespace?
  - id: createNamespacedDeployment
    intent: Create a deployment
    question: How do I deploy a stateless application with rolling updates?
  phrasing_ops: 13
  slug: kubernetes-workloads-api
arazzos:
- description: Confirm a deployment exists, create an HPA targeting it, and list the namespace's autoscalers.
  name: Kubernetes Attach a HorizontalPodAutoscaler to a Deployment
  slug: kubernetes-autoscale-deployment-workflow
- description: List the cluster's nodes, read one node's capacity and conditions in full, and enumerate namespaces.
  name: Kubernetes Audit Cluster Node Capacity
  slug: kubernetes-cluster-capacity-audit-workflow
- description: Inventory existing ConfigMaps, publish the new configuration, then roll the deployment that reads it.
  name: Kubernetes Publish a ConfigMap and Roll Out Its Consumers
  slug: kubernetes-config-rollout-workflow
- description: Create a namespace, seed its config and secrets, deploy the workload, and expose it behind a service.
  name: Kubernetes Deploy an Application into a New Namespace
  slug: kubernetes-deploy-application-workflow
- description: Resolve a deployment, then create a fronting service or replace the existing one to match.
  name: Kubernetes Expose a Deployment Behind a Service
  slug: kubernetes-expose-deployment-workflow
- description: Read a namespace, replace it carrying governance labels, and confirm the labels stuck.
  name: Kubernetes Apply Governance Labels to a Namespace
  slug: kubernetes-namespace-labeling-workflow
- description: Check whether a ClusterRole already exists and create it only when it does not.
  name: Kubernetes Provision a ClusterRole If Missing
  slug: kubernetes-provision-cluster-role-workflow
- description: Relabel a misbehaving pod out of its service and ReplicaSet, then capture its logs while it stays alive.
  name: Kubernetes Quarantine a Failing Pod for Inspection
  slug: kubernetes-quarantine-pod-workflow
- description: Confirm a pod is controller-owned, delete it gracefully, and watch the replacement appear.
  name: Kubernetes Restart a Pod by Deleting It
  slug: kubernetes-restart-pod-workflow
- description: Find an application's deployment, remove its service and deployment, and confirm the pods are gone.
  name: Kubernetes Retire an Application from a Namespace
  slug: kubernetes-retire-application-workflow
- description: Read a deployment, replace it with an updated image, then watch the rollout and its events.
  name: Kubernetes Roll Out a New Container Image
  slug: kubernetes-rolling-update-workflow
- description: Inventory existing secrets, write the new credential, then roll the deployment that consumes it.
  name: Kubernetes Rotate a Secret and Restart Its Consumers
  slug: kubernetes-rotate-secret-workflow
- description: Create a run-to-completion pod, poll it until it finishes, read its log, then clean it up.
  name: Kubernetes Run a One-Off Task Pod and Collect Its Output
  slug: kubernetes-run-one-off-pod-workflow
- description: Read the current scale of a deployment, set a new replica count, and confirm the pods landed.
  name: Kubernetes Scale a Deployment and Verify Replicas
  slug: kubernetes-scale-deployment-workflow
- description: Record what a namespace contains, delete the namespace, and confirm it entered Terminating.
  name: Kubernetes Inventory and Tear Down a Namespace
  slug: kubernetes-teardown-namespace-workflow
- description: Find pods that are not Running, read the failing pod's detail, tail its logs, and pull namespace events.
  name: Kubernetes Troubleshoot a Failing Pod
  slug: kubernetes-troubleshoot-pod-workflow
artifact_total: 50
asyncapis:
- description: The Kubernetes Watch API provides a streaming event interface for receiving real-time notifications about changes to cluster resources. Clients subscribe to resource types and receive a stream of ADDE
  name: Kubernetes Watch Events
  slug: kubernetes-watch-asyncapi
collections:
- collection_type: postman
  name: Kubernetes Autoscaling API
  slug: postman-kubernetes-autoscaling-api
- collection_type: postman
  name: Kubernetes Autoscaling Cluster API
  slug: postman-kubernetes-cluster-api
- collection_type: postman
  name: Kubernetes Autoscaling Config API
  slug: postman-kubernetes-config-api
- collection_type: postman
  name: Kubernetes Autoscaling Events API
  slug: postman-kubernetes-events-api
- collection_type: postman
  name: Kubernetes Autoscaling Namespaces API
  slug: postman-kubernetes-namespaces-api
- collection_type: postman
  name: Kubernetes Autoscaling RBAC API
  slug: postman-kubernetes-rbac-api
- collection_type: postman
  name: Kubernetes Autoscaling Workloads API
  slug: postman-kubernetes-workloads-api
- collection_type: open
  name: Kubernetes API
  slug: open-kubernetes-api
- collection_type: open
  name: Kubernetes Autoscaling API
  slug: open-kubernetes-autoscaling-api
- collection_type: open
  name: Kubernetes Autoscaling Cluster API
  slug: open-kubernetes-cluster-api
- collection_type: open
  name: Kubernetes Autoscaling Config API
  slug: open-kubernetes-config-api
- collection_type: open
  name: Kubernetes Autoscaling Events API
  slug: open-kubernetes-events-api
- collection_type: open
  name: Kubernetes Autoscaling Namespaces API
  slug: open-kubernetes-namespaces-api
- collection_type: open
  name: Kubernetes Autoscaling RBAC API
  slug: open-kubernetes-rbac-api
- collection_type: open
  name: Kubernetes Autoscaling Workloads API
  slug: open-kubernetes-workloads-api
common:
- group: commercial
  href: https://artifacts.apis.io/kubernetes/plans/kubernetes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kubernetes-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kubernetes/rate-limits/kubernetes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kubernetes-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kubernetes/finops/kubernetes-finops.yml
  title: ''
  type: FinOps
  url: finops/kubernetes-finops.yml
- group: other
  href: https://artifacts.apis.io/kubernetes/capabilities/kubernetes-capability-edges.yml
  title: Kubernetes Business Capability Map
  type: CapabilityMap
  url: capabilities/kubernetes-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/kubernetes/overview
- group: build
  href: https://artifacts.apis.io/kubernetes/packages/kubernetes-packages.yml
  title: ''
  type: Packages
  url: packages/kubernetes-packages.yml
- group: agent
  href: https://artifacts.apis.io/kubernetes/well-known/kubernetes-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kubernetes-well-known.yml
- group: agent
  href: https://artifacts.apis.io/kubernetes/mcp/kubernetes-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kubernetes-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kubernetes/llms/kubernetes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kubernetes-llms.txt
- group: other
  href: https://artifacts.apis.io/kubernetes/overlays/kubernetes-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kubernetes-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/kubernetes/conformance/kubernetes-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kubernetes-conformance.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/errors/kubernetes-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kubernetes-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/lifecycle/kubernetes-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kubernetes-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/conventions/kubernetes-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kubernetes-conventions.yml
- group: operate
  href: https://artifacts.apis.io/kubernetes/changelog/kubernetes-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kubernetes-changelog.yml
- group: build
  href: https://artifacts.apis.io/kubernetes/cli/kubernetes-cli.yml
  title: ''
  type: CLI
  url: cli/kubernetes-cli.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/data-model/kubernetes-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kubernetes-data-model.yml
- group: agent
  href: https://artifacts.apis.io/kubernetes/agentic-access/kubernetes-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kubernetes-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kubernetes/security/kubernetes-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kubernetes-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kubernetes/security/kubernetes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kubernetes-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kubernetes/authentication/kubernetes-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kubernetes-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kubernetes
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/kubernetes
- group: build
  title: GitHub Repository
  type: GitHubRepository
  url: https://github.com/kubernetes/kubernetes
- group: build
  title: Community Repository
  type: GitHubRepository
  url: https://github.com/kubernetes/community
- group: build
  title: OpenAPI Generation Repository
  type: GitHubRepository
  url: https://github.com/kubernetes/kube-openapi
- group: company
  title: Bluesky
  type: Bluesky
  url: https://bsky.app/profile/kubernetes.io
- group: other
  title: X (Twitter)
  type: X
  url: https://x.com/kubernetesio
- group: company
  title: Website
  type: Website
  url: https://kubernetes.io/
- group: docs
  title: Documentation
  type: Documentation
  url: https://kubernetes.io/docs/home/
- group: docs
  title: API Reference
  type: APIReference
  url: https://kubernetes.io/docs/reference/kubernetes-api/
- group: company
  title: Blog
  type: Blog
  url: https://kubernetes.io/blog/
- group: learn
  title: Training
  type: Training
  url: https://kubernetes.io/training/
- group: company
  title: Partners
  type: Partners
  url: https://kubernetes.io/partners/
- group: operate
  title: Releases
  type: ChangeLog
  url: https://kubernetes.io/releases/
- group: operate
  title: Community
  type: Community
  url: https://kubernetes.io/community/
- group: operate
  title: Discussion Forum
  type: Forums
  url: https://discuss.kubernetes.io/
- group: operate
  title: Slack
  type: Slack
  url: https://kubernetes.slack.com
- group: start
  title: Slack Signup
  type: Signup
  url: https://slack.k8s.io
- group: learn
  title: YouTube
  type: YouTube
  url: https://www.youtube.com/@KubernetesCommunity
- group: operate
  title: Stack Overflow
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/kubernetes
- group: commercial
  title: License
  type: License
  url: https://github.com/kubernetes/kubernetes/blob/master/LICENSE
- group: auth
  title: Security
  type: Security
  url: https://kubernetes.io/docs/concepts/security/
- group: auth
  title: Security Policy
  type: SecurityPolicy
  url: https://github.com/kubernetes/kubernetes/security/policy
- group: other
  title: CNCF Project Page
  type: Foundation
  url: https://www.cncf.io/projects/kubernetes/
- group: company
  title: KubeWeekly Newsletter
  type: Newsletter
  url: https://www.cncf.io/kubeweekly/
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://kubernetes.io/docs/setup/
- group: learn
  title: Tutorials
  type: Tutorials
  url: https://kubernetes.io/docs/tutorials/
- group: other
  title: Case Studies
  type: CaseStudies
  url: https://kubernetes.io/case-studies/
- group: build
  title: Code of Conduct
  type: CodeOfConduct
  url: https://kubernetes.io/community/code-of-conduct/
- group: operate
  title: Deprecation Policy
  type: DeprecationPolicy
  url: https://kubernetes.io/docs/reference/using-api/deprecation-policy/
- group: docs
  href: https://artifacts.apis.io/kubernetes/json-schema/kubernetes-resource-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/kubernetes-resource-schema.json
- group: design
  href: https://artifacts.apis.io/kubernetes/json-ld/kubernetes-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kubernetes-context.jsonld
- group: design
  href: https://artifacts.apis.io/kubernetes/arazzo/kubernetes-deploy-application-workflow.yml
  title: Kubernetes Deploy an Application into a New Namespace
  type: Arazzo
  url: arazzo/kubernetes-deploy-application-workflow.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/arazzo/kubernetes-scale-deployment-workflow.yml
  title: Kubernetes Scale a Deployment and Verify Replicas
  type: Arazzo
  url: arazzo/kubernetes-scale-deployment-workflow.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/arazzo/kubernetes-rolling-update-workflow.yml
  title: Kubernetes Roll Out a New Container Image
  type: Arazzo
  url: arazzo/kubernetes-rolling-update-workflow.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/arazzo/kubernetes-troubleshoot-pod-workflow.yml
  title: Kubernetes Troubleshoot a Failing Pod
  type: Arazzo
  url: arazzo/kubernetes-troubleshoot-pod-workflow.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/arazzo/kubernetes-restart-pod-workflow.yml
  title: Kubernetes Restart a Pod by Deleting It
  type: Arazzo
  url: arazzo/kubernetes-restart-pod-workflow.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/arazzo/kubernetes-run-one-off-pod-workflow.yml
  title: Kubernetes Run a One-Off Task Pod and Collect Its Output
  type: Arazzo
  url: arazzo/kubernetes-run-one-off-pod-workflow.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/arazzo/kubernetes-teardown-namespace-workflow.yml
  title: Kubernetes Inventory and Tear Down a Namespace
  type: Arazzo
  url: arazzo/kubernetes-teardown-namespace-workflow.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/arazzo/kubernetes-autoscale-deployment-workflow.yml
  title: Kubernetes Attach a HorizontalPodAutoscaler to a Deployment
  type: Arazzo
  url: arazzo/kubernetes-autoscale-deployment-workflow.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/arazzo/kubernetes-cluster-capacity-audit-workflow.yml
  title: Kubernetes Audit Cluster Node Capacity
  type: Arazzo
  url: arazzo/kubernetes-cluster-capacity-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/arazzo/kubernetes-provision-cluster-role-workflow.yml
  title: Kubernetes Provision a ClusterRole If Missing
  type: Arazzo
  url: arazzo/kubernetes-provision-cluster-role-workflow.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/arazzo/kubernetes-expose-deployment-workflow.yml
  title: Kubernetes Expose a Deployment Behind a Service
  type: Arazzo
  url: arazzo/kubernetes-expose-deployment-workflow.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/arazzo/kubernetes-rotate-secret-workflow.yml
  title: Kubernetes Rotate a Secret and Restart Its Consumers
  type: Arazzo
  url: arazzo/kubernetes-rotate-secret-workflow.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/arazzo/kubernetes-config-rollout-workflow.yml
  title: Kubernetes Publish a ConfigMap and Roll Out Its Consumers
  type: Arazzo
  url: arazzo/kubernetes-config-rollout-workflow.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/arazzo/kubernetes-namespace-labeling-workflow.yml
  title: Kubernetes Apply Governance Labels to a Namespace
  type: Arazzo
  url: arazzo/kubernetes-namespace-labeling-workflow.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/arazzo/kubernetes-quarantine-pod-workflow.yml
  title: Kubernetes Quarantine a Failing Pod for Inspection
  type: Arazzo
  url: arazzo/kubernetes-quarantine-pod-workflow.yml
- group: design
  href: https://artifacts.apis.io/kubernetes/arazzo/kubernetes-retire-application-workflow.yml
  title: Kubernetes Retire an Application from a Namespace
  type: Arazzo
  url: arazzo/kubernetes-retire-application-workflow.yml
- group: commercial
  href: https://artifacts.apis.io/kubernetes/terms/kubernetes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kubernetes-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/kubernetes/deprecation/kubernetes-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/kubernetes-deprecation-policy.yml
- group: commercial
  href: https://artifacts.apis.io/kubernetes/data-license/kubernetes-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kubernetes-data-license.yml
created: '2025-06-05'
description: Kubernetes, also known as K8s, is an open source system for automating deployment, scaling, and management of containerized applications. It groups containers that make up an application into logical units for easy management and discovery. Kubernetes builds upon 15 years of experience of running production workloads at Google, combined with best-of-breed ideas and practices from the community.
finops:
- has_sources: false
  method: generated
  name: Kubernetes Finops
  primary_unit: request
  service_category: API
  slug: kubernetes-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kubernetes.png
json_schemas:
- name: Kubernetes Resource
  property_count: 5
  slug: kubernetes-resource
jsonld:
- class_count: 0
  name: Kubernetes Context
  property_count: 36
  slug: kubernetes-context
layout: provider
modified: '2026-06-20'
name: Kubernetes
nav: Providers
network: true
overview: 'Kubernetes publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Autoscaling API, Cluster API, Config API, and 4 more. Tagged areas include Automation, Cloud-Native, CNCF, Containers, and Deployment.


  The Kubernetes catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Kubernetes'' developer surface includes changelog, CLI, authentication, documentation, API reference, engineering blog, training material, and 65 more developer resources.'
plans:
- name: Kubernetes Plans Pricing
  plan_count: 3
  slug: kubernetes-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Kubernetes Rate Limits
  slug: kubernetes-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Kubernetes — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: kubernetes-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Kubernetes — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: kubernetes-jsonschema-spectral-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.71
  coverage:
    artifact_dirs: 39
    catalog_earned: 60.9
    catalog_earned_first_party: 0.0
    catalog_gap: 54.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 71.7
    developer_ergonomics: 57.0
    discoverability: 66.1
    operational_transparency: 47.6
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kubernetes/kubernetes-2026-06-20T184206.png
security:
- kind: authentication
  name: Kubernetes Authentication
  slug: kubernetes-authentication
  summary_line: http/mutualTLS · 2 schemes
- kind: domain-security
  name: Kubernetes Domain Security
  slug: kubernetes-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Kubernetes Vulnerability Disclosure
  slug: kubernetes-vulnerability-disclosure
  summary_line: no policy recorded
slug: kubernetes
tags:
- Automation
- Cloud-Native
- CNCF
- Containers
- Deployment
- Open Source
- Scaling
- Container Orchestration
website: https://kubernetes.io/
---
