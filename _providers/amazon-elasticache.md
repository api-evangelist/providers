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
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 75
  human_in_the_loop: 5
  name: Amazon ElastiCache Agentic Access
  operation_count: 77
  slug: amazon-elasticache-agentic-access
  summary_line: 77 operations · 75 acting · 5 human-in-the-loop
api_count: 14
apis:
- baseURL: https://elasticache.amazonaws.com
  baseurl_source: declared
  description: The Amazon ElastiCache API API from Amazon ElastiCache — 1 operation(s) for amazon elasticache api.
  name: Amazon ElastiCache Amazon ElastiCache API
  phrasing_intents:
  - id: CreateCacheCluster
    intent: Create a Memcached or Redis cluster
    question: How do I spin up a new Memcached or Redis cluster?
  - id: DeleteCacheCluster
    intent: Delete a cache cluster
    question: How do I tear down a Memcached cluster?
  - id: DescribeCacheClusters
    intent: Describe cache clusters
    question: What is the status of my Memcached clusters?
  - id: CreateReplicationGroup
    intent: Create a replication group
    question: How do I create a Redis replication group with automatic failover?
  - id: DescribeReplicationGroups
    intent: Describe replication groups
    question: What is the status of my replication groups?
  phrasing_ops: 5
  slug: amazon-elasticache-amazon-elasticache-api-api
- baseURL: https://elasticache.amazonaws.com
  baseurl_source: declared
  description: The Elasticache Cache Parameter Group API from Amazon ElastiCache — 5 operation(s) for elasticache cache parameter group.
  name: Amazon ElastiCache Elasticache Cache Parameter Group API
  phrasing_intents:
  - id: CreateCacheParameterGroup
    intent: Create a cache parameter group
    question: How do I create a new parameter group for my Redis or Memcached clusters?
  - id: DeleteCacheParameterGroup
    intent: Delete a cache parameter group
    question: Can I delete a parameter group that is still attached to a cluster?
  - id: DescribeCacheParameterGroups
    intent: List cache parameter groups
    question: What parameter groups exist in my account?
  - id: ModifyCacheParameterGroup
    intent: Change parameters in a cache parameter group
    question: How do I change the maxmemory policy in a parameter group?
  - id: ResetCacheParameterGroup
    intent: Reset a cache parameter group to defaults
    question: How do I reset a parameter group back to the engine defaults?
  phrasing_ops: 5
  slug: amazon-elasticache-cache-parameter-group-api
- baseURL: https://elasticache.amazonaws.com
  baseurl_source: declared
  description: The Elasticache Cache Security Group API from Amazon ElastiCache — 3 operation(s) for elasticache cache security group.
  name: Amazon ElastiCache Elasticache Cache Security Group API
  phrasing_intents:
  - id: CreateCacheSecurityGroup
    intent: Create a cache security group
    question: How do I allow access to my Redis or Memcached clusters from outside a VPC?
  - id: DeleteCacheSecurityGroup
    intent: Delete a cache security group
    question: How do I remove a cache security group I no longer use?
  - id: DescribeCacheSecurityGroups
    intent: Describe cache security groups
    question: Which cache security groups exist in my account?
  phrasing_ops: 3
  slug: amazon-elasticache-cache-security-group-api
- baseURL: https://elasticache.amazonaws.com
  baseurl_source: declared
  description: The Elasticache Cache Subnet Group API from Amazon ElastiCache — 4 operation(s) for elasticache cache subnet group.
  name: Amazon ElastiCache Elasticache Cache Subnet Group API
  phrasing_intents:
  - id: CreateCacheSubnetGroup
    intent: Create a cache subnet group
    question: How do I create a subnet group for my ElastiCache clusters in a VPC?
  - id: DeleteCacheSubnetGroup
    intent: Delete a cache subnet group
    question: Can I delete a cache subnet group that is still in use by clusters?
  - id: DescribeCacheSubnetGroups
    intent: List cache subnet groups
    question: Which subnet groups exist for my ElastiCache clusters?
  - id: ModifyCacheSubnetGroup
    intent: Change a cache subnet group
    question: Can I change the subnets in an existing cache subnet group?
  phrasing_ops: 4
  slug: amazon-elasticache-cache-subnet-group-api
- baseURL: https://elasticache.amazonaws.com
  baseurl_source: declared
  description: The Elasticache Global Replication Group API from Amazon ElastiCache — 5 operation(s) for elasticache global replication group.
  name: Amazon ElastiCache Elasticache Global Replication Group API
  phrasing_intents:
  - id: CreateGlobalReplicationGroup
    intent: Create a global replication group
    question: How do I set up cross-region replication with a global datastore?
  - id: DeleteGlobalReplicationGroup
    intent: Delete a global replication group
    question: How do I delete a global replication group without losing the primary cluster?
  - id: DescribeGlobalReplicationGroups
    intent: Describe a global replication group
    question: What is the status of my global replication group?
  - id: DisassociateGlobalReplicationGroup
    intent: Remove a secondary cluster from a global group
    question: How do I detach a secondary cluster from a global replication group?
  - id: ModifyGlobalReplicationGroup
    intent: Modify a global replication group
    question: Can I change the engine version of a global replication group?
  phrasing_ops: 5
  slug: amazon-elasticache-global-replication-group-api
- baseURL: https://elasticache.amazonaws.com
  baseurl_source: declared
  description: The Elasticache Migration API from Amazon ElastiCache — 3 operation(s) for elasticache migration.
  name: Amazon ElastiCache Elasticache Migration API
  phrasing_intents:
  - id: StartMigration
    intent: Start a data migration to a serverless cache
    question: How do I start migrating data from a replication group to a serverless cache?
  - id: StopMigration
    intent: Stop a running data sync
    question: How do I pause the data sync without closing the migration?
  - id: TestMigration
    intent: Test the connection between source and target
    question: Can I test the connection between my source and target replication group before migrating?
  phrasing_ops: 3
  slug: amazon-elasticache-migration-api
- baseURL: https://elasticache.amazonaws.com
  baseurl_source: declared
  description: The Elasticache Operations API from Amazon ElastiCache — 27 operation(s) for elasticache operations.
  name: Amazon ElastiCache Elasticache Operations API
  phrasing_intents:
  - id: AuthorizeCacheSecurityGroupIngress
    intent: Allow EC2 group ingress to a cache security group
    question: How do I let an EC2 security group connect to my ElastiCache cluster?
  - id: CompleteMigration
    intent: Complete a data migration to a serverless cache
    question: How do I finish a migration of data into a serverless cache?
  - id: CopyServerlessCacheSnapshot
    intent: Copy a snapshot of a serverless cache
    question: How do I make a copy of a snapshot from a serverless cache?
  - id: CopySnapshot
    intent: Copy a snapshot of a cluster
    question: How do I copy a snapshot of a Redis or Valkey cluster to another bucket?
  - id: DecreaseNodeGroupsInGlobalReplicationGroup
    intent: Reduce the node groups in a global replication group
    question: How do I shrink a Global datastore by reducing its node groups?
  - id: DecreaseReplicaCount
    intent: Reduce the number of replicas in a replication group
    question: How do I shrink a replication group by removing read replicas?
  - id: FailoverGlobalReplicationGroup
    intent: Fail over a global replication group to a secondary region
    question: How do I promote a secondary region to primary in a global replication group?
  - id: IncreaseNodeGroupsInGlobalReplicationGroup
    intent: Add node groups to a global replication group
    question: How do I expand a global replication group by adding node groups?
  phrasing_ops: 27
  slug: amazon-elasticache-operations-api
- baseURL: https://elasticache.amazonaws.com
  baseurl_source: declared
  description: The Elasticache Serverless Cache API from Amazon ElastiCache — 4 operation(s) for elasticache serverless cache.
  name: Amazon ElastiCache Elasticache Serverless Cache API
  phrasing_intents:
  - id: CreateServerlessCache
    intent: Create a serverless cache
    question: How do I spin up a serverless cache without managing servers?
  - id: DeleteServerlessCache
    intent: Delete a serverless cache
    question: How do I tear down a serverless cache?
  - id: DescribeServerlessCaches
    intent: Describe a serverless cache
    question: What is the status of my serverless cache?
  - id: ModifyServerlessCache
    intent: Modify a serverless cache
    question: How do I change the usage limits of an existing serverless cache?
  phrasing_ops: 4
  slug: amazon-elasticache-serverless-cache-api
- baseURL: https://elasticache.amazonaws.com
  baseurl_source: declared
  description: The Elasticache Serverless Cache Snapshot API from Amazon ElastiCache — 4 operation(s) for elasticache serverless cache snapshot.
  name: Amazon ElastiCache Elasticache Serverless Cache Snapshot API
  phrasing_intents:
  - id: CreateServerlessCacheSnapshot
    intent: Create a snapshot of a serverless cache
    question: How do I take a point-in-time copy of my serverless cache?
  - id: DeleteServerlessCacheSnapshot
    intent: Delete a serverless cache snapshot
    question: How do I remove an old serverless cache snapshot?
  - id: DescribeServerlessCacheSnapshots
    intent: List or describe serverless cache snapshots
    question: What snapshots exist of my serverless cache?
  - id: ExportServerlessCacheSnapshot
    intent: Export a serverless cache snapshot to S3
    question: How do I export a serverless cache snapshot to Amazon S3?
  phrasing_ops: 4
  slug: amazon-elasticache-serverless-cache-snapshot-api
- baseURL: https://elasticache.amazonaws.com
  baseurl_source: declared
  description: The Elasticache Snapshot API from Amazon ElastiCache — 3 operation(s) for elasticache snapshot.
  name: Amazon ElastiCache Elasticache Snapshot API
  phrasing_intents:
  - id: CreateSnapshot
    intent: Create a snapshot of a cluster or replication group
    question: How do I back up my Redis or Valkey cluster at a point in time?
  - id: DeleteSnapshot
    intent: Delete a snapshot
    question: How do I remove a snapshot I no longer need?
  - id: DescribeSnapshots
    intent: List snapshots of clusters or replication groups
    question: Which snapshots exist of my Redis cluster?
  phrasing_ops: 3
  slug: amazon-elasticache-snapshot-api
- baseURL: https://elasticache.amazonaws.com
  baseurl_source: declared
  description: The Elasticache Tag API from Amazon ElastiCache — 3 operation(s) for elasticache tag.
  name: Amazon ElastiCache Elasticache Tag API
  phrasing_intents:
  - id: AddTagsToResource
    intent: Add tags to an ElastiCache resource
    question: How do I tag a Redis cluster for cost tracking?
  - id: ListTagsForResource
    intent: List tags on an ElastiCache resource
    question: What tags are currently on my ElastiCache cluster?
  - id: RemoveTagsFromResource
    intent: Remove tags from an ElastiCache resource
    question: How do I remove cost-tracking tags from a cluster?
  phrasing_ops: 3
  slug: amazon-elasticache-tag-api
- baseURL: https://elasticache.amazonaws.com
  baseurl_source: declared
  description: The Elasticache Update Action API from Amazon ElastiCache — 3 operation(s) for elasticache update action.
  name: Amazon ElastiCache Elasticache Update Action API
  phrasing_intents:
  - id: BatchApplyUpdateAction
    intent: Apply a service update to clusters
    question: How do I apply a service update to several replication groups at once?
  - id: BatchStopUpdateAction
    intent: Stop a service update on clusters
    question: How do I stop a service update that is in progress on my clusters?
  - id: DescribeUpdateActions
    intent: Describe service update actions
    question: Which service updates have been applied to my clusters?
  phrasing_ops: 3
  slug: amazon-elasticache-update-action-api
- baseURL: https://elasticache.amazonaws.com
  baseurl_source: declared
  description: The Elasticache User API from Amazon ElastiCache — 4 operation(s) for elasticache user.
  name: Amazon ElastiCache Elasticache User API
  phrasing_intents:
  - id: CreateUser
    intent: Create a user for a Redis or Valkey cluster
    question: How do I create a user with a password for a Redis cluster?
  - id: DeleteUser
    intent: Delete a user from a Redis or Valkey cluster
    question: How do I remove a user from a Redis cluster?
  - id: DescribeUsers
    intent: List users on a Redis or Valkey cluster
    question: Which users exist on my Redis cluster?
  - id: ModifyUser
    intent: Change a user's password or access string
    question: How do I rotate a user's password?
  phrasing_ops: 4
  slug: amazon-elasticache-user-api
- baseURL: https://elasticache.amazonaws.com
  baseurl_source: declared
  description: The Elasticache User Group API from Amazon ElastiCache — 4 operation(s) for elasticache user group.
  name: Amazon ElastiCache Elasticache User Group API
  phrasing_intents:
  - id: CreateUserGroup
    intent: Create a user group for RBAC
    question: How do I create a user group for role-based access control?
  - id: DeleteUserGroup
    intent: Delete a user group
    question: How do I delete a user group?
  - id: DescribeUserGroups
    intent: List user groups
    question: Which user groups exist in my replication groups?
  - id: ModifyUserGroup
    intent: Change the users in a user group
    question: How do I add users to an existing user group?
  phrasing_ops: 4
  slug: amazon-elasticache-user-group-api
arazzos:
- description: Describe a cluster, branch on its status, and confirm its replication group.
  name: Amazon ElastiCache Audit Cluster Readiness
  slug: amazon-elasticache-audit-cluster-readiness-workflow
- description: Create a cache cluster, confirm it, then delete it with a final snapshot.
  name: Amazon ElastiCache Cache Cluster Lifecycle
  slug: amazon-elasticache-cache-cluster-lifecycle-workflow
- description: Read a source cluster's config, create a matching cluster, and poll it.
  name: Amazon ElastiCache Clone Cluster Config
  slug: amazon-elasticache-clone-cluster-config-workflow
- description: Snapshot and delete a cache cluster, then poll until it is fully removed.
  name: Amazon ElastiCache Decommission Cache Cluster
  slug: amazon-elasticache-decommission-cache-cluster-workflow
- description: Create a cache cluster and poll until it reports an available status.
  name: Amazon ElastiCache Provision Cache Cluster
  slug: amazon-elasticache-provision-cache-cluster-workflow
- description: Create a Redis replication group and poll until it becomes available.
  name: Amazon ElastiCache Provision Replication Group
  slug: amazon-elasticache-provision-replication-group-workflow
- description: Verify an existing cluster, then build a replication group around it and poll.
  name: Amazon ElastiCache Replicate Existing Cluster
  slug: amazon-elasticache-replicate-existing-cluster-workflow
artifact_total: 138
collections:
- collection_type: postman
  name: Amazon ElastiCache API
  slug: postman-amazon-elasticache
- collection_type: open
  name: Amazon ElastiCache Amazon ElastiCache API API
  slug: open-amazon-elasticache-amazon-elasticache-api-api
- collection_type: open
  name: 'Amazon ElastiCache Amazon ElastiCache API #CreateReplicationGroup API'
  slug: open-amazon-elasticache-createreplicationgroup-api
- collection_type: open
  name: 'Amazon ElastiCache Amazon ElastiCache API #DeleteCacheCluster API'
  slug: open-amazon-elasticache-deletecachecluster-api
- collection_type: open
  name: 'Amazon ElastiCache Amazon ElastiCache API #DescribeReplicationGroups API'
  slug: open-amazon-elasticache-describereplicationgroups-api
- collection_type: open
  name: Amazon ElastiCache API
  slug: open-amazon-elasticache
common:
- group: design
  href: https://artifacts.apis.io/amazon-elasticache/rules/amazon-elasticache-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-elasticache-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-elasticache/rules/amazon-elasticache-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-elasticache-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-elasticache/rules/amazon-elasticache-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-elasticache-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-elasticache/vocabulary/amazon-elasticache-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-elasticache-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-elasticache/data-model/amazon-elasticache-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-elasticache-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-elasticache/cli/amazon-elasticache-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-elasticache-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-elasticache/errors/amazon-elasticache-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-elasticache-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-elasticache/conformance/amazon-elasticache-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-elasticache-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-elasticache/llms/amazon-elasticache-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-elasticache-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-elasticache/mcp/amazon-elasticache-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-elasticache-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-elasticache/well-known/amazon-elasticache-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-elasticache-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-elasticache/well-known/amazon-elasticache-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-elasticache-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-elasticache/well-known/amazon-elasticache-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-elasticache-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-elasticache/hosts/amazon-elasticache-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-elasticache-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-elasticache/vendors/amazon-elasticache-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-elasticache-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-elasticache/packages/amazon-elasticache-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-elasticache-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-elasticache/packages/amazon-elasticache-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-elasticache-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-elasticache/plans/amazon-elasticache-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-elasticache-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-elasticache/rate-limits/amazon-elasticache-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-elasticache-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-elasticache/finops/amazon-elasticache-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-elasticache-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-elasticache/capabilities/amazon-elasticache-capability-edges.yml
  title: Amazon ElastiCache Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-elasticache-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/elasticache/
- group: agent
  href: https://artifacts.apis.io/amazon-elasticache/agentic-access/amazon-elasticache-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-elasticache-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-elasticache/security/amazon-elasticache-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-elasticache-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-elasticache/security/amazon-elasticache-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-elasticache-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-elasticache/security/amazon-elasticache-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-elasticache-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-elasticache/authentication/amazon-elasticache-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-elasticache-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-elasticache/overview
- group: design
  href: https://artifacts.apis.io/amazon-elasticache/arazzo/amazon-elasticache-audit-cluster-readiness-workflow.yml
  title: Amazon ElastiCache Audit Cluster Readiness
  type: Arazzo
  url: arazzo/amazon-elasticache-audit-cluster-readiness-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-elasticache/arazzo/amazon-elasticache-cache-cluster-lifecycle-workflow.yml
  title: Amazon ElastiCache Cache Cluster Lifecycle
  type: Arazzo
  url: arazzo/amazon-elasticache-cache-cluster-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-elasticache/arazzo/amazon-elasticache-clone-cluster-config-workflow.yml
  title: Amazon ElastiCache Clone Cluster Config
  type: Arazzo
  url: arazzo/amazon-elasticache-clone-cluster-config-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-elasticache/arazzo/amazon-elasticache-decommission-cache-cluster-workflow.yml
  title: Amazon ElastiCache Decommission Cache Cluster
  type: Arazzo
  url: arazzo/amazon-elasticache-decommission-cache-cluster-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-elasticache/arazzo/amazon-elasticache-provision-cache-cluster-workflow.yml
  title: Amazon ElastiCache Provision Cache Cluster
  type: Arazzo
  url: arazzo/amazon-elasticache-provision-cache-cluster-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-elasticache/arazzo/amazon-elasticache-provision-replication-group-workflow.yml
  title: Amazon ElastiCache Provision Replication Group
  type: Arazzo
  url: arazzo/amazon-elasticache-provision-replication-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-elasticache/arazzo/amazon-elasticache-replicate-existing-cluster-workflow.yml
  title: Amazon ElastiCache Replicate Existing Cluster
  type: Arazzo
  url: arazzo/amazon-elasticache-replicate-existing-cluster-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/elasticache/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/elasticache/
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
  url: https://console.aws.amazon.com/elasticache/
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
  url: https://aws.amazon.com/elasticache/faqs/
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
  url: https://stackoverflow.com/questions/tagged/elasticache
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://repost.aws/knowledge-center
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-elasticache/rules/amazon-elasticache-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-elasticache-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-elasticache/vocabulary/amazon-elasticache-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-elasticache-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-elasticache/terms/amazon-elasticache-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-elasticache-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-elasticache/privacy/amazon-elasticache-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-elasticache-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-elasticache/compliance/amazon-elasticache-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-elasticache-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-elasticache/eligibility/amazon-elasticache-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-elasticache-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-elasticache/ai-preferences/amazon-elasticache-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-elasticache-ai-preferences.yml
created: '2024-01-15'
description: Amazon ElastiCache is a fully managed in-memory caching service supporting Redis and Memcached. ElastiCache makes it easy to deploy, operate, and scale popular open-source compatible in-memory data stores, improving the performance of web applications.
examples:
- key_count: 10
  name: Amazon ElastiCache Cache Cluster Example
  slug: amazon-elasticache-cache-cluster-example
- key_count: 10
  name: Amazon ElastiCache Cachecluster Example
  slug: amazon-elasticache-cachecluster-example
- key_count: 1
  name: Amazon ElastiCache Create Cache Cluster Result Example
  slug: amazon-elasticache-create-cache-cluster-result-example
- key_count: 2
  name: Amazon ElastiCache Describe Cache Clusters Result Example
  slug: amazon-elasticache-describe-cache-clusters-result-example
features:
- description: Fully managed Redis with replication, clustering, and persistence
  name: Redis Support
- description: Fully managed Memcached for simple distributed caching
  name: Memcached Support
- description: Automatic failover with Multi-AZ replication groups
  name: Multi-AZ Replication
- description: Encryption at-rest and in-transit for compliance requirements
  name: Encryption
- description: Scheduled automatic backups with point-in-time recovery
  name: Automatic Backups
finops:
- has_sources: true
  method: derived
  name: Amazon ElastiCache Finops
  primary_unit: gb-hour
  service_category: ''
  slug: amazon-elasticache-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Connect ElastiCache clusters to EC2-hosted applications
  name: Amazon EC2
- description: Cache RDS query results to reduce database load
  name: Amazon RDS
- description: Access ElastiCache from serverless Lambda functions
  name: Amazon Lambda
- description: Use ElastiCache as shared cache for Kubernetes workloads
  name: Amazon EKS
json_schemas:
- name: AddTagsToResourceMessage
  property_count: 2
  slug: amazon-elasticache-add-tags-to-resource-message
- name: CacheCluster
  property_count: 16
  slug: amazon-elasticache-cache-cluster
- name: CacheParameterGroupsMessage
  property_count: 2
  slug: amazon-elasticache-cache-parameter-groups-message
- name: CacheSecurityGroupMessage
  property_count: 2
  slug: amazon-elasticache-cache-security-group-message
- name: CacheSubnetGroupMessage
  property_count: 2
  slug: amazon-elasticache-cache-subnet-group-message
- name: Amazon ElastiCache CacheCluster
  property_count: 23
  slug: amazon-elasticache-cachecluster
- name: CreateCacheClusterResult
  property_count: 1
  slug: amazon-elasticache-create-cache-cluster-result
- name: CreateCacheParameterGroupMessage
  property_count: 4
  slug: amazon-elasticache-create-cache-parameter-group-message
- name: CreateCacheSecurityGroupMessage
  property_count: 3
  slug: amazon-elasticache-create-cache-security-group-message
- name: CreateCacheSecurityGroupResult
  property_count: 1
  slug: amazon-elasticache-create-cache-security-group-result
- name: CreateCacheSubnetGroupMessage
  property_count: 4
  slug: amazon-elasticache-create-cache-subnet-group-message
- name: CreateCacheSubnetGroupResult
  property_count: 1
  slug: amazon-elasticache-create-cache-subnet-group-result
- name: CreateGlobalReplicationGroupMessage
  property_count: 4
  slug: amazon-elasticache-create-global-replication-group-message
- name: CreateServerlessCacheRequest
  property_count: 15
  slug: amazon-elasticache-create-serverless-cache-request
- name: CreateServerlessCacheResponse
  property_count: 1
  slug: amazon-elasticache-create-serverless-cache-response
- name: CreateServerlessCacheSnapshotRequest
  property_count: 4
  slug: amazon-elasticache-create-serverless-cache-snapshot-request
- name: CreateServerlessCacheSnapshotResponse
  property_count: 1
  slug: amazon-elasticache-create-serverless-cache-snapshot-response
- name: CreateSnapshotMessage
  property_count: 5
  slug: amazon-elasticache-create-snapshot-message
- name: CreateSnapshotResult
  property_count: 1
  slug: amazon-elasticache-create-snapshot-result
- name: CreateUserGroupMessage
  property_count: 4
  slug: amazon-elasticache-create-user-group-message
- name: CreateUserMessage
  property_count: 8
  slug: amazon-elasticache-create-user-message
- name: DeleteCacheParameterGroupMessage
  property_count: 1
  slug: amazon-elasticache-delete-cache-parameter-group-message
- name: DeleteCacheSecurityGroupMessage
  property_count: 1
  slug: amazon-elasticache-delete-cache-security-group-message
- name: DeleteCacheSubnetGroupMessage
  property_count: 1
  slug: amazon-elasticache-delete-cache-subnet-group-message
- name: DeleteGlobalReplicationGroupMessage
  property_count: 2
  slug: amazon-elasticache-delete-global-replication-group-message
- name: DeleteServerlessCacheRequest
  property_count: 2
  slug: amazon-elasticache-delete-serverless-cache-request
- name: DeleteServerlessCacheSnapshotRequest
  property_count: 1
  slug: amazon-elasticache-delete-serverless-cache-snapshot-request
- name: DeleteSnapshotMessage
  property_count: 1
  slug: amazon-elasticache-delete-snapshot-message
- name: DeleteSnapshotResult
  property_count: 1
  slug: amazon-elasticache-delete-snapshot-result
- name: DeleteUserGroupMessage
  property_count: 1
  slug: amazon-elasticache-delete-user-group-message
- name: DeleteUserMessage
  property_count: 1
  slug: amazon-elasticache-delete-user-message
- name: DescribeCacheClustersResult
  property_count: 2
  slug: amazon-elasticache-describe-cache-clusters-result
- name: DescribeCacheParameterGroupsMessage
  property_count: 3
  slug: amazon-elasticache-describe-cache-parameter-groups-message
- name: DescribeCacheSecurityGroupsMessage
  property_count: 3
  slug: amazon-elasticache-describe-cache-security-groups-message
- name: DescribeCacheSubnetGroupsMessage
  property_count: 3
  slug: amazon-elasticache-describe-cache-subnet-groups-message
- name: DescribeEventsMessage
  property_count: 7
  slug: amazon-elasticache-describe-events-message
- name: DescribeGlobalReplicationGroupsMessage
  property_count: 4
  slug: amazon-elasticache-describe-global-replication-groups-message
- name: DescribeGlobalReplicationGroupsResult
  property_count: 2
  slug: amazon-elasticache-describe-global-replication-groups-result
- name: DescribeReservedCacheNodesMessage
  property_count: 8
  slug: amazon-elasticache-describe-reserved-cache-nodes-message
- name: DescribeReservedCacheNodesOfferingsMessage
  property_count: 7
  slug: amazon-elasticache-describe-reserved-cache-nodes-offerings-message
- name: DescribeServerlessCacheSnapshotsRequest
  property_count: 5
  slug: amazon-elasticache-describe-serverless-cache-snapshots-request
- name: DescribeServerlessCacheSnapshotsResponse
  property_count: 2
  slug: amazon-elasticache-describe-serverless-cache-snapshots-response
- name: DescribeServerlessCachesRequest
  property_count: 3
  slug: amazon-elasticache-describe-serverless-caches-request
- name: DescribeServerlessCachesResponse
  property_count: 2
  slug: amazon-elasticache-describe-serverless-caches-response
- name: DescribeSnapshotsListMessage
  property_count: 2
  slug: amazon-elasticache-describe-snapshots-list-message
- name: DescribeSnapshotsMessage
  property_count: 7
  slug: amazon-elasticache-describe-snapshots-message
- name: DescribeUpdateActionsMessage
  property_count: 10
  slug: amazon-elasticache-describe-update-actions-message
- name: DescribeUserGroupsMessage
  property_count: 3
  slug: amazon-elasticache-describe-user-groups-message
- name: DescribeUserGroupsResult
  property_count: 2
  slug: amazon-elasticache-describe-user-groups-result
- name: DescribeUsersMessage
  property_count: 5
  slug: amazon-elasticache-describe-users-message
- name: DescribeUsersResult
  property_count: 2
  slug: amazon-elasticache-describe-users-result
- name: DisassociateGlobalReplicationGroupMessage
  property_count: 3
  slug: amazon-elasticache-disassociate-global-replication-group-message
- name: ExportServerlessCacheSnapshotRequest
  property_count: 2
  slug: amazon-elasticache-export-serverless-cache-snapshot-request
- name: ListTagsForResourceMessage
  property_count: 1
  slug: amazon-elasticache-list-tags-for-resource-message
- name: ModifyCacheClusterMessage
  property_count: 23
  slug: amazon-elasticache-modify-cache-cluster-message
- name: ModifyCacheParameterGroupMessage
  property_count: 2
  slug: amazon-elasticache-modify-cache-parameter-group-message
- name: ModifyCacheSubnetGroupMessage
  property_count: 3
  slug: amazon-elasticache-modify-cache-subnet-group-message
- name: ModifyGlobalReplicationGroupMessage
  property_count: 8
  slug: amazon-elasticache-modify-global-replication-group-message
- name: ModifyReplicationGroupMessage
  property_count: 31
  slug: amazon-elasticache-modify-replication-group-message
- name: ModifyReplicationGroupShardConfigurationMessage
  property_count: 6
  slug: amazon-elasticache-modify-replication-group-shard-configuration-message
- name: ModifyServerlessCacheRequest
  property_count: 10
  slug: amazon-elasticache-modify-serverless-cache-request
- name: ModifyUserGroupMessage
  property_count: 4
  slug: amazon-elasticache-modify-user-group-message
- name: ModifyUserMessage
  property_count: 7
  slug: amazon-elasticache-modify-user-message
- name: RemoveTagsFromResourceMessage
  property_count: 2
  slug: amazon-elasticache-remove-tags-from-resource-message
- name: ResetCacheParameterGroupMessage
  property_count: 3
  slug: amazon-elasticache-reset-cache-parameter-group-message
- name: StartMigrationMessage
  property_count: 5
  slug: amazon-elasticache-start-migration-message
- name: StartMigrationResponse
  property_count: 2
  slug: amazon-elasticache-start-migration-response
- name: StopMigrationRequest
  property_count: 1
  slug: amazon-elasticache-stop-migration-request
- name: StopMigrationResponse
  property_count: 1
  slug: amazon-elasticache-stop-migration-response
- name: TagListMessage
  property_count: 1
  slug: amazon-elasticache-tag-list-message
- name: TestMigrationMessage
  property_count: 2
  slug: amazon-elasticache-test-migration-message
- name: TestMigrationResponse
  property_count: 1
  slug: amazon-elasticache-test-migration-response
- name: UpdateActionResultsMessage
  property_count: 2
  slug: amazon-elasticache-update-action-results-message
- name: UpdateActionsMessage
  property_count: 2
  slug: amazon-elasticache-update-actions-message
- name: UserGroup
  property_count: 9
  slug: amazon-elasticache-user-group
- name: User
  property_count: 9
  slug: amazon-elasticache-user
json_structures:
- name: Amazon ElastiCache Cache Cluster Structure
  property_count: 16
  slug: amazon-elasticache-cache-cluster-structure
- name: Amazon ElastiCache Cachecluster Structure
  property_count: 23
  slug: amazon-elasticache-cachecluster-structure
- name: Amazon ElastiCache Create Cache Cluster Result Structure
  property_count: 1
  slug: amazon-elasticache-create-cache-cluster-result-structure
- name: Amazon ElastiCache Describe Cache Clusters Result Structure
  property_count: 2
  slug: amazon-elasticache-describe-cache-clusters-result-structure
jsonld:
- class_count: 0
  name: Amazon Elasticache Context
  property_count: 3
  slug: amazon-elasticache-context
layout: provider
mcp_servers:
- description: ''
  name: Amazon ElastiCache MCP Server
  slug: amazon-elasticache-mcp-server
modified: '2026-09-16'
name: Amazon ElastiCache
nav: Providers
network: true
overview: 'Amazon ElastiCache is listed with 14 APIs on the [APIs.io](https://apis.io/) network, including Amazon ElastiCache API, Elasticache Cache Parameter Group API, Elasticache Cache Security Group API, and 11 more. Tagged areas include Amazon Web Services, Caching, Database, Elasti Cache, and In-Memory.


  The Amazon ElastiCache catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon ElastiCache''s developer surface includes CLI, getting-started guide, authentication, developer portal, documentation, engineering blog, developer console, and 57 more developer resources.'
plans:
- name: Amazon ElastiCache Plans Pricing
  plan_count: 9
  slug: amazon-elasticache-plans-pricing
- name: Amazon ElastiCache Price Estimates
  plan_count: 0
  slug: amazon-elasticache-price-estimates
random_paper: 33
rate_limits:
- limit_count: 5
  name: Amazon ElastiCache Rate Limits
  slug: amazon-elasticache-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon ElastiCache — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-elasticache-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Amazon ElastiCache API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: amazon-elasticache-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Amazon ElastiCache API Rules
  rule_count: 24
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 13
  slug: amazon-elasticache-spectral-rules
score:
  band: exemplar
  composite: 75.0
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
    base: 72.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.04
  coverage:
    artifact_dirs: 45
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 78.4
    developer_ergonomics: 80.2
    discoverability: 88.3
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 75.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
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
screenshot: https://apis.io/screenshots/amazon-elasticache/amazon-elasticache-2026-06-20T171652.png
security:
- kind: authentication
  name: Amazon ElastiCache Authentication
  slug: amazon-elasticache-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon ElastiCache Domain Security
  slug: amazon-elasticache-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon ElastiCache Vulnerability Disclosure
  slug: amazon-elasticache-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon ElastiCache Trust Center
  slug: amazon-elasticache-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-elasticache
tags:
- Amazon Web Services
- Caching
- Database
- Elasti Cache
- In-Memory
- Memcached
- Redis
use_cases:
- description: Store and manage user session data for web applications
  name: Session Management
- description: Cache expensive database queries to reduce latency
  name: Database Query Caching
- description: Process and cache real-time data streams for analytics dashboards
  name: Real-Time Analytics
- description: Build real-time leaderboards and gaming backends with Redis sorted sets
  name: Leaderboards and Gaming
website: https://aws.amazon.com/elasticache/
---
