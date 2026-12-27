---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 3
  name: Amazon DocumentDB Agentic Access
  operation_count: 55
  slug: amazon-documentdb-agentic-access
  summary_line: 55 operations · 54 acting · 3 human-in-the-loop
api_count: 11
apis:
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Amazon DocumentDB API API from Amazon DocumentDB — 1 operation(s) for amazon documentdb api.
  name: Amazon DocumentDB Amazon DocumentDB API
  phrasing_intents:
  - id: CreateDBCluster
    intent: Create a DocumentDB cluster
    question: How do I provision a new DocumentDB cluster with a master user?
  - id: DeleteDBCluster
    intent: Delete a DocumentDB cluster
    question: What happens to automated backups when I delete a DocumentDB cluster?
  - id: DescribeDBClusters
    intent: List DocumentDB clusters
    question: Which DocumentDB clusters exist in my account?
  - id: CreateDBInstance
    intent: Add an instance to a DocumentDB cluster
    question: How do I add a new instance to an existing DocumentDB cluster?
  - id: DescribeDBInstances
    intent: List DocumentDB instances
    question: Which instances are in my DocumentDB clusters?
  phrasing_ops: 5
  slug: amazon-documentdb-amazon-documentdb-api-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Documentdb Db Cluster API from Amazon DocumentDB — 5 operation(s) for documentdb db cluster.
  name: Amazon DocumentDB Documentdb Db Cluster API
  phrasing_intents:
  - id: CreateDBCluster
    intent: Create a DocumentDB cluster
    question: How do I provision a new Amazon DocumentDB cluster?
  - id: DeleteDBCluster
    intent: Delete a DocumentDB cluster
    question: How do I delete a DocumentDB cluster I no longer need?
  - id: DescribeDBClusters
    intent: Describe DocumentDB clusters
    question: What clusters do I have provisioned in DocumentDB?
  - id: ModifyDBCluster
    intent: Modify a DocumentDB cluster
    question: How do I change the backup retention period of an existing cluster?
  - id: RestoreDBClusterFromSnapshot
    intent: Restore a DocumentDB cluster from a snapshot
    question: How do I restore a DocumentDB cluster from a snapshot?
  - id: RestoreDBClusterToPointInTime
    intent: Restore a DocumentDB cluster to a point in time
    question: How do I restore a DocumentDB cluster to a point in time before a failure?
  - id: StartDBCluster
    intent: Start a stopped DocumentDB cluster
    question: How do I restart a stopped DocumentDB cluster?
  - id: StopDBCluster
    intent: Stop a running DocumentDB cluster
    question: How do I stop a running DocumentDB cluster to save costs?
  phrasing_ops: 8
  slug: amazon-documentdb-db-cluster-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Documentdb Db Cluster Parameter Group API from Amazon DocumentDB — 5 operation(s) for documentdb db cluster parameter group.
  name: Amazon DocumentDB Documentdb Db Cluster Parameter Group API
  phrasing_intents:
  - id: CreateDBClusterParameterGroup
    intent: Create a cluster parameter group
    question: How do I create a new cluster parameter group for my DocumentDB cluster?
  - id: DeleteDBClusterParameterGroup
    intent: Delete a cluster parameter group
    question: How do I delete a cluster parameter group that is no longer used?
  - id: DescribeDBClusterParameterGroups
    intent: List cluster parameter groups
    question: Which cluster parameter groups exist in my account?
  - id: ModifyDBClusterParameterGroup
    intent: Change parameters in a cluster parameter group
    question: How do I change a parameter value in a cluster parameter group?
  - id: ResetDBClusterParameterGroup
    intent: Reset a cluster parameter group to defaults
    question: How do I reset all parameters in a cluster parameter group back to default?
  phrasing_ops: 5
  slug: amazon-documentdb-db-cluster-parameter-group-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Documentdb Db Cluster Snapshot API from Amazon DocumentDB — 3 operation(s) for documentdb db cluster snapshot.
  name: Amazon DocumentDB Documentdb Db Cluster Snapshot API
  phrasing_intents:
  - id: CreateDBClusterSnapshot
    intent: Create a cluster snapshot
    question: How do I back up a DocumentDB cluster?
  - id: DeleteDBClusterSnapshot
    intent: Delete a cluster snapshot
    question: Can I delete a DocumentDB cluster snapshot that is still being copied?
  - id: DescribeDBClusterSnapshots
    intent: List or describe cluster snapshots
    question: Which DocumentDB cluster snapshots does my account have?
  phrasing_ops: 3
  slug: amazon-documentdb-db-cluster-snapshot-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Documentdb Db Subnet Group API from Amazon DocumentDB — 4 operation(s) for documentdb db subnet group.
  name: Amazon DocumentDB Documentdb Db Subnet Group API
  phrasing_intents:
  - id: CreateDBSubnetGroup
    intent: Create a DocumentDB subnet group
    question: How do I create a subnet group for DocumentDB instances?
  - id: DeleteDBSubnetGroup
    intent: Delete a DocumentDB subnet group
    question: How do I remove a subnet group I no longer use?
  - id: DescribeDBSubnetGroups
    intent: List DocumentDB subnet groups
    question: Which subnet groups exist for my DocumentDB instances?
  - id: ModifyDBSubnetGroup
    intent: Change a DocumentDB subnet group
    question: How do I add or remove subnets from an existing subnet group?
  phrasing_ops: 4
  slug: amazon-documentdb-db-subnet-group-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Documentdb Event Subscription API from Amazon DocumentDB — 4 operation(s) for documentdb event subscription.
  name: Amazon DocumentDB Documentdb Event Subscription API
  phrasing_intents:
  - id: CreateEventSubscription
    intent: Subscribe to DocumentDB events
    question: How do I get SNS notifications when my DocumentDB cluster or instance has an event?
  - id: DeleteEventSubscription
    intent: Delete an event subscription
    question: How do I stop receiving SNS notifications for a DocumentDB event subscription?
  - id: DescribeEventSubscriptions
    intent: List event subscriptions
    question: Which event subscriptions exist for my account?
  - id: ModifyEventSubscription
    intent: Change an event subscription
    question: How do I change the SNS topic an event subscription sends to?
  phrasing_ops: 4
  slug: amazon-documentdb-event-subscription-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Documentdb Global Cluster API from Amazon DocumentDB — 4 operation(s) for documentdb global cluster.
  name: Amazon DocumentDB Documentdb Global Cluster API
  phrasing_intents:
  - id: CreateGlobalCluster
    intent: Create a global cluster
    question: How do I create a DocumentDB global cluster that spans multiple regions?
  - id: DeleteGlobalCluster
    intent: Delete a global cluster
    question: How do I delete a global cluster?
  - id: DescribeGlobalClusters
    intent: Describe global clusters
    question: Which DocumentDB global clusters exist?
  - id: ModifyGlobalCluster
    intent: Modify a global cluster
    question: How do I rename a global cluster?
  phrasing_ops: 4
  slug: amazon-documentdb-global-cluster-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Documentdb Operations API from Amazon DocumentDB — 22 operation(s) for documentdb operations.
  name: Amazon DocumentDB Documentdb Operations API
  phrasing_intents:
  - id: CopyDBClusterParameterGroup
    intent: Copy a cluster parameter group
    question: How do I duplicate a cluster parameter group?
  - id: CopyDBClusterSnapshot
    intent: Copy a cluster snapshot
    question: How do I copy a cluster snapshot to another region?
  - id: FailoverDBCluster
    intent: Force a failover to a cluster replica
    question: How do I promote a replica to primary in a cluster?
  - id: FailoverGlobalCluster
    intent: Fail over a global cluster
    question: How do I promote a secondary cluster to primary in a global cluster?
  - id: RebootDBInstance
    intent: Reboot a cluster instance
    question: How do I reboot a cluster instance for maintenance?
  - id: RemoveFromGlobalCluster
    intent: Detach a secondary cluster from a global cluster
    question: How do I detach a secondary cluster from a global cluster?
  - id: SwitchoverGlobalCluster
    intent: Promote a secondary cluster to primary
    question: Can I switch the primary of a global DocumentDB cluster?
  - id: AddSourceIdentifierToSubscription
    intent: Add an event source to a subscription
    question: How do I get event notifications for a new instance?
  phrasing_ops: 32
  slug: amazon-documentdb-operations-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Documentdb Tag API from Amazon DocumentDB — 3 operation(s) for documentdb tag.
  name: Amazon DocumentDB Documentdb Tag API
  phrasing_intents:
  - id: AddTagsToResource
    intent: Add tags to a DocumentDB resource
    question: How do I tag a DocumentDB cluster or instance for cost allocation?
  - id: ListTagsForResource
    intent: List tags on a DocumentDB resource (POST)
    question: What tags are attached to my DocumentDB cluster?
  - id: RemoveTagsFromResource
    intent: Remove tags from a DocumentDB resource
    question: How do I remove a tag from a DocumentDB cluster?
  - id: ListTagsForResource
    intent: List tags on an elastic cluster (path)
    question: Which tags are on my DocumentDB elastic cluster?
  - id: TagResource
    intent: Tag an elastic cluster resource
    question: How do I tag an elastic cluster with metadata?
  - id: UntagResource
    intent: Remove tags from an elastic cluster
    question: How do I remove tags from an elastic cluster?
  phrasing_ops: 6
  slug: amazon-documentdb-tag-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Documentdb Cluster API from Amazon DocumentDB — 2 operation(s) for documentdb cluster.
  name: Amazon DocumentDB Documentdb Cluster API
  phrasing_intents:
  - id: CreateCluster
    intent: Create an elastic DocumentDB cluster
    question: How do I create a new elastic DocumentDB cluster with a given number of shards and vCPUs?
  - id: DeleteCluster
    intent: Delete an elastic DocumentDB cluster
    question: How do I delete an elastic DocumentDB cluster?
  - id: GetCluster
    intent: Get an elastic DocumentDB cluster
    question: What is the status and endpoint of a specific elastic DocumentDB cluster?
  - id: UpdateCluster
    intent: Update an elastic DocumentDB cluster
    question: How do I change the admin password of an existing elastic DocumentDB cluster?
  - id: ListClusters
    intent: List elastic DocumentDB clusters
    question: Which elastic DocumentDB clusters do I have provisioned?
  phrasing_ops: 5
  slug: amazon-documentdb-cluster-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Documentdb Cluster Snapshot API from Amazon DocumentDB — 2 operation(s) for documentdb cluster snapshot.
  name: Amazon DocumentDB Documentdb Cluster Snapshot API
  phrasing_intents:
  - id: CreateClusterSnapshot
    intent: Take a snapshot of an elastic cluster
    question: How do I back up an elastic cluster by taking a snapshot?
  - id: DeleteClusterSnapshot
    intent: Delete a cluster snapshot
    question: How do I remove an old elastic cluster snapshot?
  - id: GetClusterSnapshot
    intent: Get details of one cluster snapshot
    question: What state is a particular elastic cluster snapshot in?
  - id: ListClusterSnapshots
    intent: List snapshots of an elastic cluster
    question: Which snapshots exist for one elastic cluster?
  phrasing_ops: 4
  slug: amazon-documentdb-cluster-snapshot-api
arazzos:
- description: Add an instance to an existing cluster and poll until the instance is available.
  name: Amazon DocumentDB Add Instance and Await Available
  slug: amazon-documentdb-add-instance-await-available-workflow
- description: Create a cluster, wait until available, then add and await a primary instance.
  name: Amazon DocumentDB Bootstrap Cluster with Primary Instance
  slug: amazon-documentdb-bootstrap-cluster-with-instance-workflow
- description: Verify a cluster exists, delete it with a final snapshot, then poll until it is gone.
  name: Amazon DocumentDB Decommission Cluster with Final Snapshot
  slug: amazon-documentdb-decommission-cluster-with-final-snapshot-workflow
- description: Describe a cluster, then describe a member instance and the wider instance fleet.
  name: Amazon DocumentDB Inventory Cluster and Instances
  slug: amazon-documentdb-inventory-cluster-and-instances-workflow
- description: Create a DocumentDB cluster and poll until it reports the available status.
  name: Amazon DocumentDB Provision Cluster and Await Available
  slug: amazon-documentdb-provision-cluster-await-available-workflow
- description: Add a replica instance to a cluster, wait for it, then confirm cluster membership.
  name: Amazon DocumentDB Scale Out Read Replica
  slug: amazon-documentdb-scale-out-read-replica-workflow
artifact_total: 127
collections:
- collection_type: postman
  name: Amazon DocumentDB API
  slug: postman-amazon-documentdb
- collection_type: open
  name: Amazon DocumentDB Amazon DocumentDB API API
  slug: open-amazon-documentdb-amazon-documentdb-api-api
- collection_type: open
  name: 'Amazon DocumentDB Amazon DocumentDB API #CreateDBInstance API'
  slug: open-amazon-documentdb-createdbinstance-api
- collection_type: open
  name: 'Amazon DocumentDB Amazon DocumentDB API #DeleteDBCluster API'
  slug: open-amazon-documentdb-deletedbcluster-api
- collection_type: open
  name: 'Amazon DocumentDB Amazon DocumentDB API #DescribeDBInstances API'
  slug: open-amazon-documentdb-describedbinstances-api
- collection_type: open
  name: Amazon DocumentDB API
  slug: open-amazon-documentdb
common:
- group: design
  href: https://artifacts.apis.io/amazon-documentdb/rules/amazon-documentdb-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-documentdb-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-documentdb/rules/amazon-documentdb-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-documentdb-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-documentdb/rules/amazon-documentdb-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-documentdb-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-documentdb/vocabulary/amazon-documentdb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-documentdb-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-documentdb/data-model/amazon-documentdb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-documentdb-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-documentdb/conventions/amazon-documentdb-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-documentdb-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-documentdb/lifecycle/amazon-documentdb-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-documentdb-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-documentdb/errors/amazon-documentdb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-documentdb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-documentdb/conformance/amazon-documentdb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-documentdb-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-documentdb/llms/amazon-documentdb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-documentdb-llms.txt
- group: build
  href: https://artifacts.apis.io/amazon-documentdb/mcp/amazon-documentdb-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-documentdb-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-documentdb/mcp/amazon-documentdb-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-documentdb-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-documentdb/well-known/amazon-documentdb-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-documentdb-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-documentdb/well-known/amazon-documentdb-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-documentdb-repost-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-documentdb/well-known/amazon-documentdb-builder-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-documentdb-builder-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-documentdb/well-known/amazon-documentdb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-documentdb-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-documentdb/hosts/amazon-documentdb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-documentdb-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-documentdb/integrations/amazon-documentdb-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-documentdb-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-documentdb/vendors/amazon-documentdb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-documentdb-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-documentdb/packages/amazon-documentdb-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-documentdb-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-documentdb/packages/amazon-documentdb-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-documentdb-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/cli/latest/reference/docdb
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: commercial
  href: https://artifacts.apis.io/amazon-documentdb/plans/amazon-documentdb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-documentdb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-documentdb/rate-limits/amazon-documentdb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-documentdb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-documentdb/finops/amazon-documentdb-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-documentdb-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-documentdb/capabilities/amazon-documentdb-capability-edges.yml
  title: Amazon DocumentDB Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-documentdb-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/documentdb/
- group: agent
  href: https://artifacts.apis.io/amazon-documentdb/agentic-access/amazon-documentdb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-documentdb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-documentdb/security/amazon-documentdb-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-documentdb-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-documentdb/security/amazon-documentdb-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-documentdb-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-documentdb/security/amazon-documentdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-documentdb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-documentdb/authentication/amazon-documentdb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-documentdb-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-documentdb/overview
- group: design
  href: https://artifacts.apis.io/amazon-documentdb/arazzo/amazon-documentdb-add-instance-await-available-workflow.yml
  title: Amazon DocumentDB Add Instance and Await Available
  type: Arazzo
  url: arazzo/amazon-documentdb-add-instance-await-available-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-documentdb/arazzo/amazon-documentdb-bootstrap-cluster-with-instance-workflow.yml
  title: Amazon DocumentDB Bootstrap Cluster with Primary Instance
  type: Arazzo
  url: arazzo/amazon-documentdb-bootstrap-cluster-with-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-documentdb/arazzo/amazon-documentdb-decommission-cluster-with-final-snapshot-workflow.yml
  title: Amazon DocumentDB Decommission Cluster with Final Snapshot
  type: Arazzo
  url: arazzo/amazon-documentdb-decommission-cluster-with-final-snapshot-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-documentdb/arazzo/amazon-documentdb-inventory-cluster-and-instances-workflow.yml
  title: Amazon DocumentDB Inventory Cluster and Instances
  type: Arazzo
  url: arazzo/amazon-documentdb-inventory-cluster-and-instances-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-documentdb/arazzo/amazon-documentdb-provision-cluster-await-available-workflow.yml
  title: Amazon DocumentDB Provision Cluster and Await Available
  type: Arazzo
  url: arazzo/amazon-documentdb-provision-cluster-await-available-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-documentdb/arazzo/amazon-documentdb-scale-out-read-replica-workflow.yml
  title: Amazon DocumentDB Scale Out Read Replica
  type: Arazzo
  url: arazzo/amazon-documentdb-scale-out-read-replica-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/documentdb/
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
  url: https://aws.amazon.com/support/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/database/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/docdb/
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
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://repost.aws/knowledge-center
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-documentdb
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-documentdb/rules/amazon-documentdb-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-documentdb-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-documentdb/vocabulary/amazon-documentdb-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-documentdb-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-documentdb/terms/amazon-documentdb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-documentdb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-documentdb/compliance/amazon-documentdb-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-documentdb-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-documentdb/eligibility/amazon-documentdb-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-documentdb-eligibility.yml
created: '2024-01-15'
description: Amazon DocumentDB is a fully managed, MongoDB-compatible document database service that makes it easy to set up, operate, and scale MongoDB-compatible databases in the cloud. DocumentDB is designed from the ground up to give you the performance, scalability, and availability you need when operating mission-critical MongoDB workloads at scale.
examples:
- key_count: 3
  name: Amazon DocumentDB Dbcluster Example
  slug: amazon-documentdb-dbcluster-example
- key_count: 1
  name: Documentdb Openapi Create Db Cluster Result Example
  slug: documentdb-openapi-create-db-cluster-result-example
- key_count: 3
  name: Documentdb Openapi Db Cluster Example
  slug: documentdb-openapi-db-cluster-example
- key_count: 2
  name: Documentdb Openapi Describe Db Clusters Result Example
  slug: documentdb-openapi-describe-db-clusters-result-example
features:
- description: Automatically scales capacity up or down in fine-grained increments based on application demand, with up to 90% cost savings versus peak provisioning.
  name: Serverless Architecture
- description: Migrate applications typically without code changes or downtime using existing MongoDB drivers and tools.
  name: MongoDB Compatibility
- description: Automatically replicates data across up to 10 AWS Regions for low-latency reads and disaster recovery.
  name: Global Clusters
- description: Eliminates database patching, backups, and monitoring overhead so you can focus on application development.
  name: Fully Managed
- description: Provides up to 40% cost savings for I/O-intensive workloads with predictable pricing.
  name: I/O-Optimized Storage
- description: Offers memory-optimized instance types with up to 43% cost savings for large workloads.
  name: Memory-Optimized Instances
- description: Continuous backups to Amazon S3 and point-in-time recovery within the backup retention window.
  name: Automated Backups
- description: Data is encrypted using AES-256, with support for AWS KMS customer-managed keys.
  name: Encryption at Rest and in Transit
finops:
- has_sources: true
  method: derived
  name: Amazon DocumentDB Finops
  primary_unit: gb
  service_category: ''
  slug: amazon-documentdb-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Monitor DocumentDB cluster metrics, set alarms, and view performance data through CloudWatch dashboards.
  name: Amazon CloudWatch
- description: Control access to DocumentDB resources and operations using IAM policies and roles.
  name: AWS IAM
- description: Centrally manage and automate backups of DocumentDB clusters using AWS Backup policies.
  name: AWS Backup
- description: Zero-ETL integration to replicate DocumentDB data to OpenSearch for full-text search and analytics.
  name: Amazon OpenSearch Service
- description: Log all DocumentDB API calls for auditing, compliance, and security analysis.
  name: AWS CloudTrail
- description: Manage encryption keys for DocumentDB clusters using KMS customer-managed keys.
  name: AWS Key Management Service
json_schemas:
- name: AddTagsToResourceMessage
  property_count: 2
  slug: amazon-documentdb-add-tags-to-resource-message
- name: CopyDBClusterSnapshotMessage
  property_count: 6
  slug: amazon-documentdb-copy-dbcluster-snapshot-message
- name: CreateClusterInput
  property_count: 15
  slug: amazon-documentdb-create-cluster-input
- name: CreateClusterOutput
  property_count: 1
  slug: amazon-documentdb-create-cluster-output
- name: CreateClusterSnapshotInput
  property_count: 3
  slug: amazon-documentdb-create-cluster-snapshot-input
- name: CreateClusterSnapshotOutput
  property_count: 1
  slug: amazon-documentdb-create-cluster-snapshot-output
- name: CreateDBClusterMessage
  property_count: 26
  slug: amazon-documentdb-create-dbcluster-message
- name: CreateDBClusterParameterGroupMessage
  property_count: 4
  slug: amazon-documentdb-create-dbcluster-parameter-group-message
- name: CreateDBClusterSnapshotMessage
  property_count: 3
  slug: amazon-documentdb-create-dbcluster-snapshot-message
- name: CreateDBClusterSnapshotResult
  property_count: 1
  slug: amazon-documentdb-create-dbcluster-snapshot-result
- name: CreateDBSubnetGroupMessage
  property_count: 4
  slug: amazon-documentdb-create-dbsubnet-group-message
- name: CreateDBSubnetGroupResult
  property_count: 1
  slug: amazon-documentdb-create-dbsubnet-group-result
- name: CreateEventSubscriptionMessage
  property_count: 7
  slug: amazon-documentdb-create-event-subscription-message
- name: CreateEventSubscriptionResult
  property_count: 1
  slug: amazon-documentdb-create-event-subscription-result
- name: CreateGlobalClusterMessage
  property_count: 7
  slug: amazon-documentdb-create-global-cluster-message
- name: CreateGlobalClusterResult
  property_count: 1
  slug: amazon-documentdb-create-global-cluster-result
- name: DBClusterParameterGroupsMessage
  property_count: 2
  slug: amazon-documentdb-dbcluster-parameter-groups-message
- name: Amazon DocumentDB DBCluster
  property_count: 20
  slug: amazon-documentdb-dbcluster
- name: DBClusterSnapshotMessage
  property_count: 2
  slug: amazon-documentdb-dbcluster-snapshot-message
- name: DBSubnetGroupMessage
  property_count: 2
  slug: amazon-documentdb-dbsubnet-group-message
- name: DeleteClusterInput
  property_count: 1
  slug: amazon-documentdb-delete-cluster-input
- name: DeleteClusterOutput
  property_count: 1
  slug: amazon-documentdb-delete-cluster-output
- name: DeleteClusterSnapshotInput
  property_count: 1
  slug: amazon-documentdb-delete-cluster-snapshot-input
- name: DeleteClusterSnapshotOutput
  property_count: 1
  slug: amazon-documentdb-delete-cluster-snapshot-output
- name: DeleteDBClusterMessage
  property_count: 3
  slug: amazon-documentdb-delete-dbcluster-message
- name: DeleteDBClusterParameterGroupMessage
  property_count: 1
  slug: amazon-documentdb-delete-dbcluster-parameter-group-message
- name: DeleteDBClusterSnapshotMessage
  property_count: 1
  slug: amazon-documentdb-delete-dbcluster-snapshot-message
- name: DeleteDBClusterSnapshotResult
  property_count: 1
  slug: amazon-documentdb-delete-dbcluster-snapshot-result
- name: DeleteDBSubnetGroupMessage
  property_count: 1
  slug: amazon-documentdb-delete-dbsubnet-group-message
- name: DeleteEventSubscriptionMessage
  property_count: 1
  slug: amazon-documentdb-delete-event-subscription-message
- name: DeleteGlobalClusterMessage
  property_count: 1
  slug: amazon-documentdb-delete-global-cluster-message
- name: DescribeDBClusterParameterGroupsMessage
  property_count: 4
  slug: amazon-documentdb-describe-dbcluster-parameter-groups-message
- name: DescribeDBClusterSnapshotsMessage
  property_count: 8
  slug: amazon-documentdb-describe-dbcluster-snapshots-message
- name: DescribeDBClustersMessage
  property_count: 4
  slug: amazon-documentdb-describe-dbclusters-message
- name: DescribeDBEngineVersionsMessage
  property_count: 9
  slug: amazon-documentdb-describe-dbengine-versions-message
- name: DescribeDBSubnetGroupsMessage
  property_count: 4
  slug: amazon-documentdb-describe-dbsubnet-groups-message
- name: DescribeEventSubscriptionsMessage
  property_count: 4
  slug: amazon-documentdb-describe-event-subscriptions-message
- name: DescribeEventsMessage
  property_count: 9
  slug: amazon-documentdb-describe-events-message
- name: DescribeGlobalClustersMessage
  property_count: 4
  slug: amazon-documentdb-describe-global-clusters-message
- name: EventSubscriptionsMessage
  property_count: 2
  slug: amazon-documentdb-event-subscriptions-message
- name: GetClusterInput
  property_count: 1
  slug: amazon-documentdb-get-cluster-input
- name: GetClusterSnapshotInput
  property_count: 1
  slug: amazon-documentdb-get-cluster-snapshot-input
- name: GetClusterSnapshotOutput
  property_count: 1
  slug: amazon-documentdb-get-cluster-snapshot-output
- name: GlobalClustersMessage
  property_count: 2
  slug: amazon-documentdb-global-clusters-message
- name: ListTagsForResourceMessage
  property_count: 2
  slug: amazon-documentdb-list-tags-for-resource-message
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-documentdb-list-tags-for-resource-response
- name: ModifyDBClusterMessage
  property_count: 21
  slug: amazon-documentdb-modify-dbcluster-message
- name: ModifyDBClusterParameterGroupMessage
  property_count: 2
  slug: amazon-documentdb-modify-dbcluster-parameter-group-message
- name: ModifyDBClusterSnapshotAttributeMessage
  property_count: 4
  slug: amazon-documentdb-modify-dbcluster-snapshot-attribute-message
- name: ModifyDBInstanceMessage
  property_count: 12
  slug: amazon-documentdb-modify-dbinstance-message
- name: ModifyDBSubnetGroupMessage
  property_count: 3
  slug: amazon-documentdb-modify-dbsubnet-group-message
- name: ModifyEventSubscriptionMessage
  property_count: 5
  slug: amazon-documentdb-modify-event-subscription-message
- name: ModifyGlobalClusterMessage
  property_count: 3
  slug: amazon-documentdb-modify-global-cluster-message
- name: RemoveTagsFromResourceMessage
  property_count: 2
  slug: amazon-documentdb-remove-tags-from-resource-message
- name: ResetDBClusterParameterGroupMessage
  property_count: 3
  slug: amazon-documentdb-reset-dbcluster-parameter-group-message
- name: RestoreClusterFromSnapshotInput
  property_count: 8
  slug: amazon-documentdb-restore-cluster-from-snapshot-input
- name: RestoreDBClusterFromSnapshotMessage
  property_count: 17
  slug: amazon-documentdb-restore-dbcluster-from-snapshot-message
- name: RestoreDBClusterToPointInTimeMessage
  property_count: 16
  slug: amazon-documentdb-restore-dbcluster-to-point-in-time-message
- name: TagResourceRequest
  property_count: 2
  slug: amazon-documentdb-tag-resource-request
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-documentdb-untag-resource-request
- name: UpdateClusterInput
  property_count: 12
  slug: amazon-documentdb-update-cluster-input
- name: CreateDBClusterResult
  property_count: 1
  slug: documentdb-openapi-create-db-cluster-result
- name: DBCluster
  property_count: 14
  slug: documentdb-openapi-db-cluster
- name: DescribeDBClustersResult
  property_count: 2
  slug: documentdb-openapi-describe-db-clusters-result
json_structures:
- name: Amazon DocumentDB Dbcluster Structure
  property_count: 20
  slug: amazon-documentdb-dbcluster-structure
- name: Documentdb Openapi Create Db Cluster Result Structure
  property_count: 1
  slug: documentdb-openapi-create-db-cluster-result-structure
- name: Documentdb Openapi Db Cluster Structure
  property_count: 14
  slug: documentdb-openapi-db-cluster-structure
- name: Documentdb Openapi Describe Db Clusters Result Structure
  property_count: 2
  slug: documentdb-openapi-describe-db-clusters-result-structure
jsonld:
- class_count: 3
  name: Amazon Documentdb Context
  property_count: 28
  slug: amazon-documentdb-context
layout: provider
mcp_servers:
- description: MCP server; 14 tools listed.
  name: Amazon DocumentDB MCP Server
  slug: amazon-documentdb-mcp-server
modified: '2026-09-16'
name: Amazon DocumentDB
nav: Providers
network: true
overview: 'Amazon DocumentDB is listed with 11 APIs on the [APIs.io](https://apis.io/) network, including Amazon DocumentDB API, Documentdb Db Cluster API, Documentdb Db Cluster Parameter Group API, and 8 more. Tagged areas include Amazon Web Services, Database, Document Database, DocumentDB, and Managed Database.


  The Amazon DocumentDB catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon DocumentDB''s developer surface includes API reference, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 58 more developer resources.'
plans:
- name: Amazon DocumentDB Plans Pricing
  plan_count: 14
  slug: amazon-documentdb-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 8
  name: Amazon DocumentDB Rate Limits
  slug: amazon-documentdb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon DocumentDB — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-documentdb-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Amazon DocumentDB API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 2
  slug: amazon-documentdb-rules
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Amazon DocumentDB API Rules
  rule_count: 33
  severity_counts:
    error: 11
    hint: 0
    info: 4
    warn: 18
  slug: amazon-documentdb-spectral-rules
score:
  band: exemplar
  composite: 75.2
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
    base: 72.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.23
  coverage:
    artifact_dirs: 44
    catalog_earned: 90.0
    catalog_earned_first_party: 24.0
    catalog_gap: 25.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 82.6
    developer_ergonomics: 70.9
    discoverability: 83.3
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 75.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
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
screenshot: https://apis.io/screenshots/amazon-documentdb/amazon-documentdb-2026-06-20T171627.png
security:
- kind: authentication
  name: Amazon DocumentDB Authentication
  slug: amazon-documentdb-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon DocumentDB Domain Security
  slug: amazon-documentdb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon DocumentDB Vulnerability Disclosure
  slug: amazon-documentdb-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon DocumentDB Trust Center
  slug: amazon-documentdb-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-documentdb
tags:
- Amazon Web Services
- Database
- Document Database
- DocumentDB
- Managed Database
- MongoDB
- NoSQL
use_cases:
- description: Store and retrieve flexible JSON-structured content with rich query capabilities for CMS platforms.
  name: Content Management Systems
- description: Manage product catalogs, user profiles, and order data with scalable document storage.
  name: E-Commerce Platforms
- description: Power real-time application backends with low-latency, scalable document storage.
  name: Mobile and Web Applications
- description: Store and retrieve context, embeddings, and conversational history for AI-powered agentic applications.
  name: Generative AI Applications
- description: Handle player profiles, leaderboards, and game state with flexible schema and high throughput.
  name: Gaming Applications
website: https://aws.amazon.com/documentdb/
---
