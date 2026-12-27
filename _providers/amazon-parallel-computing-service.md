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
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 24.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Amazon Parallel Computing Service Agentic Access
  operation_count: 19
  slug: amazon-parallel-computing-service-agentic-access
  summary_line: 19 operations · 12 acting
api_count: 19
apis:
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The CreateCluster API from Amazon Parallel Computing Service — 1 operation(s) for createcluster.
  name: Amazon Parallel Computing Service CreateCluster API
  phrasing_intents:
  - id: CreateCluster
    intent: Create a Parallel Computing cluster
    question: How do I create a cluster controller for my parallel computing jobs?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-createcluster-api
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The CreateComputeNodeGroup API from Amazon Parallel Computing Service — 1 operation(s) for createcomputenodegroup.
  name: Amazon Parallel Computing Service CreateComputeNodeGroup API
  phrasing_intents:
  - id: CreateComputeNodeGroup
    intent: Create a managed compute node group
    question: How do I launch a managed set of compute nodes for a cluster?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-createcomputenodegroup-api
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The CreateQueue API from Amazon Parallel Computing Service — 1 operation(s) for createqueue.
  name: Amazon Parallel Computing Service CreateQueue API
  phrasing_intents:
  - id: CreateQueue
    intent: Create a job queue
    question: How do I create a job queue for my Slurm cluster?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-createqueue-api
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The DeleteCluster API from Amazon Parallel Computing Service — 1 operation(s) for deletecluster.
  name: Amazon Parallel Computing Service DeleteCluster API
  phrasing_intents:
  - id: DeleteCluster
    intent: Delete a cluster and its linked resources
    question: How do I delete a cluster and everything linked to it?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-deletecluster-api
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The DeleteComputeNodeGroup API from Amazon Parallel Computing Service — 1 operation(s) for deletecomputenodegroup.
  name: Amazon Parallel Computing Service DeleteComputeNodeGroup API
  phrasing_intents:
  - id: DeleteComputeNodeGroup
    intent: Delete a compute node group
    question: How do I remove a compute node group from a cluster?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-deletecomputenodegroup-api
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The DeleteQueue API from Amazon Parallel Computing Service — 1 operation(s) for deletequeue.
  name: Amazon Parallel Computing Service DeleteQueue API
  phrasing_intents:
  - id: DeleteQueue
    intent: Delete a job queue
    question: How do I delete a job queue from my Parallel Computing Service cluster?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-deletequeue-api
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The GetCluster API from Amazon Parallel Computing Service — 1 operation(s) for getcluster.
  name: Amazon Parallel Computing Service GetCluster API
  phrasing_intents:
  - id: GetCluster
    intent: Get a running cluster's details
    question: What is the provisioning status of a running cluster?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-getcluster-api
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The GetComputeNodeGroup API from Amazon Parallel Computing Service — 1 operation(s) for getcomputenodegroup.
  name: Amazon Parallel Computing Service GetComputeNodeGroup API
  phrasing_intents:
  - id: GetComputeNodeGroup
    intent: Get a compute node group
    question: What EC2 instance type and scheduler configuration does a compute node group use?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-getcomputenodegroup-api
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The GetQueue API from Amazon Parallel Computing Service — 1 operation(s) for getqueue.
  name: Amazon Parallel Computing Service GetQueue API
  phrasing_intents:
  - id: GetQueue
    intent: Get a ParallelCluster queue
    question: What compute node groups does a ParallelCluster queue use?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-getqueue-api
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The ListClusters API from Amazon Parallel Computing Service — 1 operation(s) for listclusters.
  name: Amazon Parallel Computing Service ListClusters API
  phrasing_intents:
  - id: ListClusters
    intent: List running clusters
    question: Which clusters are running in my account?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-listclusters-api
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The ListComputeNodeGroups API from Amazon Parallel Computing Service — 1 operation(s) for listcomputenodegroups.
  name: Amazon Parallel Computing Service ListComputeNodeGroups API
  phrasing_intents:
  - id: ListComputeNodeGroups
    intent: List a cluster's compute node groups
    question: Which compute node groups belong to my ParallelCluster?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-listcomputenodegroups-api
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The ListQueues API from Amazon Parallel Computing Service — 1 operation(s) for listqueues.
  name: Amazon Parallel Computing Service ListQueues API
  phrasing_intents:
  - id: ListQueues
    intent: List queues in a cluster
    question: Which compute queues exist in my ParallelCluster?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-listqueues-api
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The RegisterComputeNodeGroupInstance API from Amazon Parallel Computing Service — 1 operation(s) for registercomputenodegroupinstance.
  name: Amazon Parallel Computing Service RegisterComputeNodeGroupInstance API
  phrasing_intents:
  - id: RegisterComputeNodeGroupInstance
    intent: Register a compute node group instance
    question: How does Parallel Computing Service register a compute node group it launches?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-registercomputenodegroupinstance-api
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The UpdateCluster API from Amazon Parallel Computing Service — 1 operation(s) for updatecluster.
  name: Amazon Parallel Computing Service UpdateCluster API
  phrasing_intents:
  - id: UpdateCluster
    intent: Update a cluster's scheduler or settings
    question: How do I change the scheduler version on an existing cluster?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-updatecluster-api
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The UpdateComputeNodeGroup API from Amazon Parallel Computing Service — 1 operation(s) for updatecomputenodegroup.
  name: Amazon Parallel Computing Service UpdateComputeNodeGroup API
  phrasing_intents:
  - id: UpdateComputeNodeGroup
    intent: Update a compute node group
    question: How do I change the AMI or subnet of a compute node group?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-updatecomputenodegroup-api
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The UpdateQueue API from Amazon Parallel Computing Service — 1 operation(s) for updatequeue.
  name: Amazon Parallel Computing Service UpdateQueue API
  phrasing_intents:
  - id: UpdateQueue
    intent: Update a queue's compute node group configuration
    question: How do I change which compute node groups a queue sends jobs to?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-updatequeue-api
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The List Tags For Resource API from Amazon Parallel Computing Service — 1 operation(s) for list tags for resource.
  name: Amazon Parallel Computing Service List Tags For Resource API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Parallel Computing Service resource
    question: What tags are attached to my Parallel Computing Service resource?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-list-tags-for-resource-api
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The Tag Resource API from Amazon Parallel Computing Service — 1 operation(s) for tag resource.
  name: Amazon Parallel Computing Service Tag Resource API
  phrasing_intents:
  - id: TagResource
    intent: Tag a Parallel Computing Service resource
    question: How do I add tags to a Parallel Computing Service cluster or job?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-tag-resource-api
- baseURL: https://pcs.amazonaws.com
  baseurl_source: declared
  description: The Untag Resource API from Amazon Parallel Computing Service — 1 operation(s) for untag resource.
  name: Amazon Parallel Computing Service Untag Resource API
  phrasing_intents:
  - id: UntagResource
    intent: Remove tags from a Parallel Computing Service resource
    question: How do I remove a tag from a Parallel Computing Service cluster or job?
  phrasing_ops: 1
  slug: amazon-parallel-computing-service-untag-resource-api
artifact_total: 88
collections:
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster API
  slug: open-amazon-parallel-computing-service-createcluster-api
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster CreateComputeNodeGroup API
  slug: open-amazon-parallel-computing-service-createcomputenodegroup-api
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster CreateQueue API
  slug: open-amazon-parallel-computing-service-createqueue-api
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster DeleteCluster API
  slug: open-amazon-parallel-computing-service-deletecluster-api
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster DeleteComputeNodeGroup API
  slug: open-amazon-parallel-computing-service-deletecomputenodegroup-api
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster DeleteQueue API
  slug: open-amazon-parallel-computing-service-deletequeue-api
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster GetCluster API
  slug: open-amazon-parallel-computing-service-getcluster-api
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster GetComputeNodeGroup API
  slug: open-amazon-parallel-computing-service-getcomputenodegroup-api
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster GetQueue API
  slug: open-amazon-parallel-computing-service-getqueue-api
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster ListClusters API
  slug: open-amazon-parallel-computing-service-listclusters-api
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster ListComputeNodeGroups API
  slug: open-amazon-parallel-computing-service-listcomputenodegroups-api
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster ListQueues API
  slug: open-amazon-parallel-computing-service-listqueues-api
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster ListTagsForResource API
  slug: open-amazon-parallel-computing-service-listtagsforresource-api
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster RegisterComputeNodeGroupInstance API
  slug: open-amazon-parallel-computing-service-registercomputenodegroupinstance-api
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster TagResource API
  slug: open-amazon-parallel-computing-service-tagresource-api
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster UntagResource API
  slug: open-amazon-parallel-computing-service-untagresource-api
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster UpdateCluster API
  slug: open-amazon-parallel-computing-service-updatecluster-api
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster UpdateComputeNodeGroup API
  slug: open-amazon-parallel-computing-service-updatecomputenodegroup-api
- collection_type: open
  name: Amazon Parallel Computing Service CreateCluster UpdateQueue API
  slug: open-amazon-parallel-computing-service-updatequeue-api
- collection_type: open
  name: Amazon Parallel Computing Service
  slug: open-amazon-parallel-computing-service
common:
- group: design
  href: https://artifacts.apis.io/amazon-parallel-computing-service/rules/amazon-parallel-computing-service-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-parallel-computing-service-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-parallel-computing-service/rules/amazon-parallel-computing-service-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-parallel-computing-service-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-parallel-computing-service/json-ld/amazon-parallel-computing-service-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-parallel-computing-service-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-parallel-computing-service/vocabulary/amazon-parallel-computing-service-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-parallel-computing-service-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-parallel-computing-service/data-model/amazon-parallel-computing-service-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-parallel-computing-service-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-parallel-computing-service/cli/amazon-parallel-computing-service-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-parallel-computing-service-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-parallel-computing-service/changelog/amazon-parallel-computing-service-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-parallel-computing-service-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-parallel-computing-service/conventions/amazon-parallel-computing-service-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-parallel-computing-service-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-parallel-computing-service/conventions/amazon-parallel-computing-service-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-parallel-computing-service-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/pcs/latest/userguide/doc-history.html
- group: design
  href: https://artifacts.apis.io/amazon-parallel-computing-service/lifecycle/amazon-parallel-computing-service-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-parallel-computing-service-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-parallel-computing-service/errors/amazon-parallel-computing-service-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-parallel-computing-service-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-parallel-computing-service/conformance/amazon-parallel-computing-service-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-parallel-computing-service-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-parallel-computing-service/llms/amazon-parallel-computing-service-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-parallel-computing-service-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-parallel-computing-service/well-known/amazon-parallel-computing-service-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-parallel-computing-service-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-parallel-computing-service/well-known/amazon-parallel-computing-service-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-parallel-computing-service-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-parallel-computing-service/hosts/amazon-parallel-computing-service-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-parallel-computing-service-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-parallel-computing-service/vendors/amazon-parallel-computing-service-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-parallel-computing-service-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-parallel-computing-service/packages/amazon-parallel-computing-service-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-parallel-computing-service-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-parallel-computing-service/packages/amazon-parallel-computing-service-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-parallel-computing-service-packages.yml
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
- group: auth
  href: https://artifacts.apis.io/amazon-parallel-computing-service/authentication/amazon-parallel-computing-service-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-parallel-computing-service-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-parallel-computing-service/plans/amazon-parallel-computing-service-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-parallel-computing-service-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-parallel-computing-service/rate-limits/amazon-parallel-computing-service-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-parallel-computing-service-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-parallel-computing-service/finops/amazon-parallel-computing-service-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-parallel-computing-service-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-parallel-computing-service/capabilities/amazon-parallel-computing-service-capability-edges.yml
  title: Amazon Parallel Computing Service Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-parallel-computing-service-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-parallel-computing-service/agentic-access/amazon-parallel-computing-service-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-parallel-computing-service-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-parallel-computing-service/security/amazon-parallel-computing-service-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-parallel-computing-service-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-parallel-computing-service/security/amazon-parallel-computing-service-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-parallel-computing-service-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-parallel-computing-service/security/amazon-parallel-computing-service-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-parallel-computing-service-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/pcs/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/pcs/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/pcs/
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
  url: https://aws.amazon.com/blogs/hpc/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/pcs/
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
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-parallel-computing-service/rules/amazon-parallel-computing-service-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-parallel-computing-service-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-parallel-computing-service/vocabulary/amazon-parallel-computing-service-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-parallel-computing-service-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-parallel-computing-service/terms/amazon-parallel-computing-service-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-parallel-computing-service-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-parallel-computing-service/compliance/amazon-parallel-computing-service-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-parallel-computing-service-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-parallel-computing-service/eligibility/amazon-parallel-computing-service-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-parallel-computing-service-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-parallel-computing-service/ai-preferences/amazon-parallel-computing-service-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-parallel-computing-service-ai-preferences.yml
created: '2026-03-16'
description: AWS Parallel Computing Service (PCS) is a managed service that makes it easy to create and manage high performance computing (HPC) clusters on AWS. It provides familiar scheduler interfaces, integrates with existing HPC tools, and scales automatically to handle demanding workloads.
finops:
- has_sources: true
  method: derived
  name: Amazon Parallel Computing Service Finops
  primary_unit: hour
  service_category: ''
  slug: amazon-parallel-computing-service-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-parallel-computing-service.png
json_schemas:
- name: CreateClusterRequest
  property_count: 7
  slug: amazon-parallel-computing-service-create-cluster-request
- name: CreateClusterResponse
  property_count: 1
  slug: amazon-parallel-computing-service-create-cluster-response
- name: CreateComputeNodeGroupRequest
  property_count: 17
  slug: amazon-parallel-computing-service-create-compute-node-group-request
- name: CreateComputeNodeGroupResponse
  property_count: 1
  slug: amazon-parallel-computing-service-create-compute-node-group-response
- name: CreateQueueRequest
  property_count: 6
  slug: amazon-parallel-computing-service-create-queue-request
- name: CreateQueueResponse
  property_count: 1
  slug: amazon-parallel-computing-service-create-queue-response
- name: DeleteClusterRequest
  property_count: 2
  slug: amazon-parallel-computing-service-delete-cluster-request
- name: DeleteClusterResponse
  property_count: 0
  slug: amazon-parallel-computing-service-delete-cluster-response
- name: DeleteComputeNodeGroupRequest
  property_count: 3
  slug: amazon-parallel-computing-service-delete-compute-node-group-request
- name: DeleteComputeNodeGroupResponse
  property_count: 0
  slug: amazon-parallel-computing-service-delete-compute-node-group-response
- name: DeleteQueueRequest
  property_count: 3
  slug: amazon-parallel-computing-service-delete-queue-request
- name: DeleteQueueResponse
  property_count: 0
  slug: amazon-parallel-computing-service-delete-queue-response
- name: GetClusterRequest
  property_count: 1
  slug: amazon-parallel-computing-service-get-cluster-request
- name: GetClusterResponse
  property_count: 1
  slug: amazon-parallel-computing-service-get-cluster-response
- name: GetComputeNodeGroupRequest
  property_count: 2
  slug: amazon-parallel-computing-service-get-compute-node-group-request
- name: GetComputeNodeGroupResponse
  property_count: 1
  slug: amazon-parallel-computing-service-get-compute-node-group-response
- name: GetQueueRequest
  property_count: 2
  slug: amazon-parallel-computing-service-get-queue-request
- name: GetQueueResponse
  property_count: 1
  slug: amazon-parallel-computing-service-get-queue-response
- name: ListClustersRequest
  property_count: 2
  slug: amazon-parallel-computing-service-list-clusters-request
- name: ListClustersResponse
  property_count: 2
  slug: amazon-parallel-computing-service-list-clusters-response
- name: ListComputeNodeGroupsRequest
  property_count: 3
  slug: amazon-parallel-computing-service-list-compute-node-groups-request
- name: ListComputeNodeGroupsResponse
  property_count: 2
  slug: amazon-parallel-computing-service-list-compute-node-groups-response
- name: ListQueuesRequest
  property_count: 3
  slug: amazon-parallel-computing-service-list-queues-request
- name: ListQueuesResponse
  property_count: 2
  slug: amazon-parallel-computing-service-list-queues-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-parallel-computing-service-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-parallel-computing-service-list-tags-for-resource-response
- name: RegisterComputeNodeGroupInstanceRequest
  property_count: 2
  slug: amazon-parallel-computing-service-register-compute-node-group-instance-request
- name: RegisterComputeNodeGroupInstanceResponse
  property_count: 8
  slug: amazon-parallel-computing-service-register-compute-node-group-instance-response
- name: TagResourceRequest
  property_count: 2
  slug: amazon-parallel-computing-service-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-parallel-computing-service-tag-resource-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-parallel-computing-service-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-parallel-computing-service-untag-resource-response
- name: UpdateClusterRequest
  property_count: 4
  slug: amazon-parallel-computing-service-update-cluster-request
- name: UpdateClusterResponse
  property_count: 1
  slug: amazon-parallel-computing-service-update-cluster-response
- name: UpdateComputeNodeGroupRequest
  property_count: 15
  slug: amazon-parallel-computing-service-update-compute-node-group-request
- name: UpdateComputeNodeGroupResponse
  property_count: 1
  slug: amazon-parallel-computing-service-update-compute-node-group-response
- name: UpdateQueueRequest
  property_count: 5
  slug: amazon-parallel-computing-service-update-queue-request
- name: UpdateQueueResponse
  property_count: 1
  slug: amazon-parallel-computing-service-update-queue-response
jsonld:
- class_count: 87
  name: Amazon Parallel Computing Service Context
  property_count: 96
  slug: amazon-parallel-computing-service-context
layout: provider
modified: '2026-11-11'
name: Amazon Parallel Computing Service
nav: Providers
network: true
overview: 'Amazon Parallel Computing Service is listed with 19 APIs on the [APIs.io](https://apis.io/) network, including CreateCluster API, CreateComputeNodeGroup API, CreateQueue API, and 16 more. Tagged areas include Amazon Web Services, High Performance Computing, HPC, Parallel Computing, and Scientific Computing.


  The Amazon Parallel Computing Service catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Amazon Parallel Computing Service''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, support, and 45 more developer resources.'
plans:
- name: Amazon Parallel Computing Service Plans Pricing
  plan_count: 5
  slug: amazon-parallel-computing-service-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Amazon Parallel Computing Service Rate Limits
  slug: amazon-parallel-computing-service-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Amazon Parallel Computing Service API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: amazon-parallel-computing-service-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Amazon Parallel Computing Service API Rules
  rule_count: 23
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 12
  slug: amazon-parallel-computing-service-spectral-rules
score:
  band: exemplar
  composite: 77.7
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
    base: 75.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.7
  coverage:
    artifact_dirs: 43
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 81.1
    developer_ergonomics: 79.1
    discoverability: 91.1
    operational_transparency: 57.1
  previous_composite: 77.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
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
screenshot: https://apis.io/screenshots/amazon-parallel-computing-service/amazon-parallel-computing-service-2026-06-20T171755.png
security:
- kind: authentication
  name: Amazon Parallel Computing Service Authentication
  slug: amazon-parallel-computing-service-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Parallel Computing Service Domain Security
  slug: amazon-parallel-computing-service-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Parallel Computing Service Vulnerability Disclosure
  slug: amazon-parallel-computing-service-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Parallel Computing Service Trust Center
  slug: amazon-parallel-computing-service-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-parallel-computing-service
tags:
- Amazon Web Services
- High Performance Computing
- HPC
- Parallel Computing
- Scientific Computing
website: https://aws.amazon.com/pcs/
---
