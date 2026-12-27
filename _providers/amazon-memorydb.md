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
    cli: na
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
    openapi_examples: false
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
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 1
  name: Amazon MemoryDB Agentic Access
  operation_count: 46
  slug: amazon-memorydb-agentic-access
  summary_line: 46 operations · 45 acting · 1 human-in-the-loop
api_count: 14
apis:
- baseURL: https://memory-db.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Clusters API from Amazon MemoryDB — 1 operation(s) for clusters.
  name: Amazon MemoryDB Clusters API
  phrasing_intents:
  - id: BatchUpdateCluster
    intent: Apply a service update to several clusters
    question: How do I roll a new MemoryDB service update out to a list of clusters at once?
  - id: CreateCluster
    intent: Create a MemoryDB cluster
    question: How do I create a new MemoryDB cluster with a given node type and ACL?
  - id: DeleteCluster
    intent: Delete a MemoryDB cluster
    question: How do I delete a MemoryDB cluster and its nodes?
  - id: DescribeClusters
    intent: Describe MemoryDB clusters
    question: What are the details of my MemoryDB clusters?
  - id: UpdateCluster
    intent: Update a MemoryDB cluster's settings
    question: How do I change the maintenance window or security groups on a cluster?
  phrasing_ops: 5
  slug: amazon-memorydb-clusters-api
- baseURL: https://memory-db.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Events API from Amazon MemoryDB — 1 operation(s) for events.
  name: Amazon MemoryDB Events API
  phrasing_intents:
  - id: DescribeEvents
    intent: List events for MemoryDB resources
    question: What happened to my MemoryDB cluster, security group or parameter group recently?
  phrasing_ops: 1
  slug: amazon-memorydb-events-api
- baseURL: https://memory-db.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The NodeTypes API from Amazon MemoryDB — 1 operation(s) for nodetypes.
  name: Amazon MemoryDB NodeTypes API
  phrasing_intents:
  - id: ListAllowedNodeTypeUpdates
    intent: List node types a cluster can scale to
    question: Which node types can I scale my MemoryDB cluster to?
  phrasing_ops: 1
  slug: amazon-memorydb-nodetypes-api
- baseURL: https://memory-db.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The ReservedNodes API from Amazon MemoryDB — 2 operation(s) for reservednodes.
  name: Amazon MemoryDB ReservedNodes API
  phrasing_intents:
  - id: DescribeReservedNodes
    intent: List my MemoryDB reserved nodes
    question: Which MemoryDB reserved nodes have I purchased?
  - id: PurchaseReservedNodesOffering
    intent: Buy a MemoryDB reserved node offering
    question: How do I reserve MemoryDB nodes for a fixed price?
  - id: DescribeReservedNodesOfferings
    intent: List MemoryDB reserved node offerings
    question: What MemoryDB reserved node offerings are available to buy?
  phrasing_ops: 3
  slug: amazon-memorydb-reservednodes-api
- baseURL: https://memory-db.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Shards API from Amazon MemoryDB — 1 operation(s) for shards.
  name: Amazon MemoryDB Shards API
  phrasing_intents:
  - id: FailoverShard
    intent: Fail over a shard
    question: Can I force a shard to fail over for testing?
  phrasing_ops: 1
  slug: amazon-memorydb-shards-api
- baseURL: https://memory-db.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Snapshots API from Amazon MemoryDB — 2 operation(s) for snapshots.
  name: Amazon MemoryDB Snapshots API
  phrasing_intents:
  - id: CreateSnapshot
    intent: Create a cluster snapshot
    question: How do I take a backup of a MemoryDB cluster at a point in time?
  - id: DeleteSnapshot
    intent: Delete a cluster snapshot
    question: Can I delete a cluster snapshot I no longer need?
  - id: DescribeSnapshots
    intent: List or describe cluster snapshots
    question: Which snapshots exist for my MemoryDB clusters?
  - id: CopySnapshot
    intent: Copy an existing snapshot
    question: How do I make a copy of an existing snapshot?
  phrasing_ops: 4
  slug: amazon-memorydb-snapshots-api
- baseURL: https://memory-db.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon MemoryDB — 1 operation(s) for tags.
  name: Amazon MemoryDB Tags API
  phrasing_intents:
  - id: ListTags
    intent: List tags on a MemoryDB resource
    question: Which tags are attached to my MemoryDB cluster?
  - id: TagResource
    intent: Add tags to a MemoryDB resource
    question: How do I tag a MemoryDB cluster for cost allocation?
  - id: UntagResource
    intent: Remove tags from a MemoryDB resource
    question: How do I remove a tag from a MemoryDB cluster?
  phrasing_ops: 3
  slug: amazon-memorydb-tags-api
- baseURL: https://memory-db.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Users API from Amazon MemoryDB — 1 operation(s) for users.
  name: Amazon MemoryDB Users API
  phrasing_intents:
  - id: CreateUser
    intent: Create a MemoryDB user
    question: How do I create a MemoryDB user with an access string?
  - id: DeleteUser
    intent: Delete a MemoryDB user
    question: How do I remove a MemoryDB user?
  - id: DescribeUsers
    intent: List MemoryDB users
    question: Which MemoryDB users exist?
  - id: UpdateUser
    intent: Change a MemoryDB user's password or access string
    question: How do I rotate a MemoryDB user's password?
  phrasing_ops: 4
  slug: amazon-memorydb-users-api
- baseURL: https://memory-db.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The ACLs API from Amazon MemoryDB — 1 operation(s) for acls.
  name: Amazon MemoryDB AC Ls API
  phrasing_intents:
  - id: CreateACL
    intent: Create an access control list
    question: How do I create a new ACL to group MemoryDB users?
  - id: DeleteACL
    intent: Delete an access control list
    question: How do I delete an ACL that is no longer used?
  - id: DescribeACLs
    intent: List access control lists
    question: Which ACLs exist in my MemoryDB cluster?
  - id: UpdateACL
    intent: Add or remove users from an ACL
    question: How do I add a user to an existing ACL?
  phrasing_ops: 4
  slug: amazon-memorydb-acls-api
- baseURL: https://memory-db.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Engine Versions API from Amazon MemoryDB — 1 operation(s) for engine versions.
  name: Amazon MemoryDB Engine Versions API
  phrasing_intents:
  - id: DescribeEngineVersions
    intent: List Redis OSS engine versions
    question: Which Redis OSS engine versions are available for MemoryDB?
  phrasing_ops: 1
  slug: amazon-memorydb-engine-versions-api
- baseURL: https://memory-db.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Parameter Groups API from Amazon MemoryDB — 1 operation(s) for parameter groups.
  name: Amazon MemoryDB Parameter Groups API
  phrasing_intents:
  - id: CreateParameterGroup
    intent: Create a MemoryDB parameter group
    question: How do I create a new parameter group for MemoryDB clusters?
  - id: DeleteParameterGroup
    intent: Delete a MemoryDB parameter group
    question: How do I delete a parameter group I no longer use?
  - id: DescribeParameterGroups
    intent: Describe MemoryDB parameter groups
    question: Which parameter groups exist in my MemoryDB account?
  - id: ResetParameterGroup
    intent: Reset a parameter group to defaults
    question: How do I reset a parameter group back to its default values?
  - id: UpdateParameterGroup
    intent: Update parameters in a parameter group
    question: How do I change the values of parameters in a parameter group?
  phrasing_ops: 5
  slug: amazon-memorydb-parameter-groups-api
- baseURL: https://memory-db.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Subnet Groups API from Amazon MemoryDB — 1 operation(s) for subnet groups.
  name: Amazon MemoryDB Subnet Groups API
  phrasing_intents:
  - id: CreateSubnetGroup
    intent: Create a subnet group for MemoryDB clusters
    question: How do I create a subnet group for MemoryDB clusters in my VPC?
  - id: DeleteSubnetGroup
    intent: Delete a subnet group
    question: Can I delete a subnet group that is still used by clusters?
  - id: DescribeSubnetGroups
    intent: Describe MemoryDB subnet groups
    question: Which subnet groups exist in my MemoryDB account?
  - id: UpdateSubnetGroup
    intent: Update a subnet group's subnets
    question: Can I change the subnets in an existing subnet group?
  phrasing_ops: 4
  slug: amazon-memorydb-subnet-groups-api
- baseURL: https://memory-db.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Memorydb Multi Region Cluster API from Amazon MemoryDB — 4 operation(s) for memorydb multi region cluster.
  name: Amazon MemoryDB Memorydb Multi Region Cluster API
  phrasing_intents:
  - id: CreateMultiRegionCluster
    intent: Create a multi-Region cluster
    question: How do I create a multi-Region cluster with MemoryDB?
  - id: DeleteMultiRegionCluster
    intent: Delete a multi-Region cluster
    question: How do I delete a multi-Region cluster?
  - id: DescribeMultiRegionClusters
    intent: Describe multi-Region clusters
    question: What is the status of my multi-Region clusters?
  - id: UpdateMultiRegionCluster
    intent: Update a multi-Region cluster
    question: How do I change the node type of an existing multi-Region cluster?
  phrasing_ops: 4
  slug: amazon-memorydb-multi-region-cluster-api
- baseURL: https://memory-db.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Memorydb Operations API from Amazon MemoryDB — 10 operation(s) for memorydb operations.
  name: Amazon MemoryDB Memorydb Operations API
  phrasing_intents:
  - id: CopySnapshot
    intent: Copy a MemoryDB snapshot
    question: How do I make a copy of an existing MemoryDB snapshot?
  - id: FailoverShard
    intent: Fail over a MemoryDB shard
    question: How do I force a failover on a MemoryDB shard?
  - id: PurchaseReservedNodesOffering
    intent: Buy a MemoryDB reserved node offering
    question: How do I reserve MemoryDB nodes for a fixed price?
  - id: DescribeMultiRegionParameterGroups
    intent: List multi-region parameter groups
    question: Which multi-region parameter groups exist?
  - id: DescribeMultiRegionParameters
    intent: List parameters of a multi-region parameter group
    question: What parameters are set in a multi-region parameter group?
  - id: DescribeParameters
    intent: List parameters of a parameter group
    question: What settings and values does a MemoryDB parameter group contain?
  - id: DescribeReservedNodesOfferings
    intent: List MemoryDB reserved node offerings
    question: Which reserved node offerings are available for MemoryDB?
  - id: DescribeServiceUpdates
    intent: Describe MemoryDB service updates
    question: What service updates are available for MemoryDB?
  phrasing_ops: 11
  slug: amazon-memorydb-operations-api
artifact_total: 156
collections:
- collection_type: postman
  name: Amazon MemoryDB ACLs API
  slug: postman-amazon-memorydb-acls-api
- collection_type: postman
  name: Amazon MemoryDB ACLs Clusters API
  slug: postman-amazon-memorydb-clusters-api
- collection_type: postman
  name: Amazon MemoryDB ACLs EngineVersions API
  slug: postman-amazon-memorydb-engineversions-api
- collection_type: postman
  name: Amazon MemoryDB ACLs Events API
  slug: postman-amazon-memorydb-events-api
- collection_type: postman
  name: Amazon MemoryDB ACLs NodeTypes API
  slug: postman-amazon-memorydb-nodetypes-api
- collection_type: postman
  name: Amazon MemoryDB ACLs ParameterGroups API
  slug: postman-amazon-memorydb-parametergroups-api
- collection_type: postman
  name: Amazon MemoryDB ACLs ReservedNodes API
  slug: postman-amazon-memorydb-reservednodes-api
- collection_type: postman
  name: Amazon MemoryDB ACLs Shards API
  slug: postman-amazon-memorydb-shards-api
- collection_type: postman
  name: Amazon MemoryDB ACLs Snapshots API
  slug: postman-amazon-memorydb-snapshots-api
- collection_type: postman
  name: Amazon MemoryDB ACLs SubnetGroups API
  slug: postman-amazon-memorydb-subnetgroups-api
- collection_type: postman
  name: Amazon MemoryDB ACLs Tags API
  slug: postman-amazon-memorydb-tags-api
- collection_type: postman
  name: Amazon MemoryDB ACLs Users API
  slug: postman-amazon-memorydb-users-api
- collection_type: open
  name: Amazon MemoryDB ACLs API
  slug: open-amazon-memorydb-acls-api
- collection_type: open
  name: Amazon MemoryDB ACLs Clusters API
  slug: open-amazon-memorydb-clusters-api
- collection_type: open
  name: Amazon MemoryDB ACLs EngineVersions API
  slug: open-amazon-memorydb-engineversions-api
- collection_type: open
  name: Amazon MemoryDB ACLs Events API
  slug: open-amazon-memorydb-events-api
- collection_type: open
  name: Amazon MemoryDB ACLs NodeTypes API
  slug: open-amazon-memorydb-nodetypes-api
- collection_type: open
  name: Amazon MemoryDB ACLs ParameterGroups API
  slug: open-amazon-memorydb-parametergroups-api
- collection_type: open
  name: Amazon MemoryDB ACLs ReservedNodes API
  slug: open-amazon-memorydb-reservednodes-api
- collection_type: open
  name: Amazon MemoryDB ACLs Shards API
  slug: open-amazon-memorydb-shards-api
- collection_type: open
  name: Amazon MemoryDB ACLs Snapshots API
  slug: open-amazon-memorydb-snapshots-api
- collection_type: open
  name: Amazon MemoryDB ACLs SubnetGroups API
  slug: open-amazon-memorydb-subnetgroups-api
- collection_type: open
  name: Amazon MemoryDB ACLs Tags API
  slug: open-amazon-memorydb-tags-api
- collection_type: open
  name: Amazon MemoryDB ACLs Users API
  slug: open-amazon-memorydb-users-api
- collection_type: open
  name: Amazon MemoryDB API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/amazon-memorydb/rules/amazon-memorydb-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-memorydb-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-memorydb/rules/amazon-memorydb-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-memorydb-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-memorydb/rules/amazon-memorydb-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-memorydb-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-memorydb/json-ld/amazon-memorydb-memorydb-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-memorydb-memorydb-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-memorydb/json-ld/amazon-memorydb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-memorydb-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-memorydb/vocabulary/amazon-memorydb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-memorydb-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-memorydb/data-model/amazon-memorydb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-memorydb-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-memorydb/conventions/amazon-memorydb-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-memorydb-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-memorydb/lifecycle/amazon-memorydb-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-memorydb-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-memorydb/errors/amazon-memorydb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-memorydb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-memorydb/conformance/amazon-memorydb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-memorydb-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-memorydb/llms/amazon-memorydb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-memorydb-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-memorydb/mcp/amazon-memorydb-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-memorydb-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-memorydb/well-known/amazon-memorydb-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-memorydb-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-memorydb/well-known/amazon-memorydb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-memorydb-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-memorydb/hosts/amazon-memorydb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-memorydb-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-memorydb/vendors/amazon-memorydb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-memorydb-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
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
- group: commercial
  href: https://artifacts.apis.io/amazon-memorydb/plans/amazon-memorydb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-memorydb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-memorydb/rate-limits/amazon-memorydb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-memorydb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-memorydb/finops/amazon-memorydb-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-memorydb-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/memorydb/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-memorydb/overview
- group: agent
  href: https://artifacts.apis.io/amazon-memorydb/agentic-access/amazon-memorydb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-memorydb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-memorydb/security/amazon-memorydb-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-memorydb-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-memorydb/security/amazon-memorydb-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-memorydb-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-memorydb/security/amazon-memorydb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-memorydb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-memorydb/authentication/amazon-memorydb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-memorydb-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/memorydb/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/memorydb/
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
  url: https://aws.amazon.com/blogs/media/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/memorydb/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-memorydb/rules/amazon-memorydb-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-memorydb-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-memorydb/vocabulary/amazon-memorydb-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-memorydb-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-memorydb/terms/amazon-memorydb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-memorydb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-memorydb/privacy/amazon-memorydb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-memorydb-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-memorydb/compliance/amazon-memorydb-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-memorydb-compliance.yml
created: '2026-03-16'
description: Amazon MemoryDB for Redis is a durable, in-memory database service that delivers ultra-fast performance. It is Redis-compatible and provides microsecond reads, low single-digit millisecond writes, and enterprise-grade security.
examples:
- key_count: 4
  name: Memorydb Api Acl Example
  slug: memorydb-api-acl-example
- key_count: 9
  name: Memorydb Api Cluster Example
  slug: memorydb-api-cluster-example
- key_count: 8
  name: Memorydb Api Create Cluster Request Example
  slug: memorydb-api-create-cluster-request-example
- key_count: 2
  name: Memorydb Api Describe Clusters Response Example
  slug: memorydb-api-describe-clusters-response-example
- key_count: 4
  name: Memorydb Api Parameter Group Example
  slug: memorydb-api-parameter-group-example
- key_count: 5
  name: Memorydb Api Snapshot Example
  slug: memorydb-api-snapshot-example
- key_count: 4
  name: Memorydb Api Subnet Group Example
  slug: memorydb-api-subnet-group-example
- key_count: 2
  name: Memorydb Api Tag Example
  slug: memorydb-api-tag-example
- key_count: 4
  name: Memorydb Api User Example
  slug: memorydb-api-user-example
features:
- description: Fully compatible with Redis and Memcached data structures, APIs, and commands.
  name: Redis Compatibility
- description: Multi-AZ transactional log ensures data durability without sacrificing performance.
  name: Durable In-Memory Storage
- description: Microsecond read and low single-digit millisecond write latency at scale.
  name: Ultra-Fast Performance
- description: Create and manage MemoryDB clusters, shards, and replicas with ease.
  name: Cluster Management
- description: Create point-in-time snapshots for backup and restore operations.
  name: Snapshot and Restore
- description: Fine-grained access control with user-based ACLs for security.
  name: Access Control Lists
- description: Deploy clusters across multiple AWS regions for global low-latency access.
  name: Multi-Region Clusters
finops:
- has_sources: true
  method: derived
  name: Amazon MemoryDB Finops
  primary_unit: node-hour
  service_category: ''
  slug: amazon-memorydb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-memorydb.png
integrations:
- description: Deploy MemoryDB clusters within a VPC for network isolation.
  name: Amazon VPC
- description: Encrypt data at rest using AWS Key Management Service keys.
  name: AWS KMS
- description: Monitor cluster metrics including cache hits, memory usage, and connections.
  name: Amazon CloudWatch
- description: Control access using IAM policies and roles.
  name: AWS IAM
- description: Migrate from ElastiCache Redis to MemoryDB for durable storage.
  name: Amazon ElastiCache
json_schemas:
- name: BatchUpdateClusterResponse
  property_count: 2
  slug: amazon-memorydb-batch-update-cluster-response
- name: CopySnapshotRequest
  property_count: 5
  slug: amazon-memorydb-copy-snapshot-request
- name: CreateACLRequest
  property_count: 3
  slug: amazon-memorydb-create-aclrequest
- name: CreateACLResponse
  property_count: 1
  slug: amazon-memorydb-create-aclresponse
- name: CreateClusterRequest
  property_count: 26
  slug: amazon-memorydb-create-cluster-request
- name: CreateMultiRegionClusterRequest
  property_count: 9
  slug: amazon-memorydb-create-multi-region-cluster-request
- name: CreateMultiRegionClusterResponse
  property_count: 1
  slug: amazon-memorydb-create-multi-region-cluster-response
- name: CreateParameterGroupRequest
  property_count: 4
  slug: amazon-memorydb-create-parameter-group-request
- name: CreateSnapshotRequest
  property_count: 4
  slug: amazon-memorydb-create-snapshot-request
- name: CreateSnapshotResponse
  property_count: 1
  slug: amazon-memorydb-create-snapshot-response
- name: CreateSubnetGroupRequest
  property_count: 4
  slug: amazon-memorydb-create-subnet-group-request
- name: CreateSubnetGroupResponse
  property_count: 1
  slug: amazon-memorydb-create-subnet-group-response
- name: CreateUserRequest
  property_count: 4
  slug: amazon-memorydb-create-user-request
- name: CreateUserResponse
  property_count: 1
  slug: amazon-memorydb-create-user-response
- name: DeleteACLRequest
  property_count: 1
  slug: amazon-memorydb-delete-aclrequest
- name: DeleteClusterRequest
  property_count: 3
  slug: amazon-memorydb-delete-cluster-request
- name: DeleteMultiRegionClusterRequest
  property_count: 1
  slug: amazon-memorydb-delete-multi-region-cluster-request
- name: DeleteParameterGroupRequest
  property_count: 1
  slug: amazon-memorydb-delete-parameter-group-request
- name: DeleteSnapshotRequest
  property_count: 1
  slug: amazon-memorydb-delete-snapshot-request
- name: DeleteSnapshotResponse
  property_count: 1
  slug: amazon-memorydb-delete-snapshot-response
- name: DeleteSubnetGroupRequest
  property_count: 1
  slug: amazon-memorydb-delete-subnet-group-request
- name: DeleteUserRequest
  property_count: 1
  slug: amazon-memorydb-delete-user-request
- name: DescribeACLsRequest
  property_count: 3
  slug: amazon-memorydb-describe-acls-request
- name: DescribeACLsResponse
  property_count: 2
  slug: amazon-memorydb-describe-acls-response
- name: DescribeClustersRequest
  property_count: 4
  slug: amazon-memorydb-describe-clusters-request
- name: DescribeClustersResponse
  property_count: 2
  slug: amazon-memorydb-describe-clusters-response
- name: DescribeEngineVersionsRequest
  property_count: 6
  slug: amazon-memorydb-describe-engine-versions-request
- name: DescribeEngineVersionsResponse
  property_count: 2
  slug: amazon-memorydb-describe-engine-versions-response
- name: DescribeEventsRequest
  property_count: 7
  slug: amazon-memorydb-describe-events-request
- name: DescribeEventsResponse
  property_count: 2
  slug: amazon-memorydb-describe-events-response
- name: DescribeMultiRegionClustersRequest
  property_count: 4
  slug: amazon-memorydb-describe-multi-region-clusters-request
- name: DescribeMultiRegionClustersResponse
  property_count: 2
  slug: amazon-memorydb-describe-multi-region-clusters-response
- name: DescribeMultiRegionParameterGroupsRequest
  property_count: 3
  slug: amazon-memorydb-describe-multi-region-parameter-groups-request
- name: DescribeMultiRegionParametersRequest
  property_count: 4
  slug: amazon-memorydb-describe-multi-region-parameters-request
- name: DescribeParameterGroupsRequest
  property_count: 3
  slug: amazon-memorydb-describe-parameter-groups-request
- name: DescribeParameterGroupsResponse
  property_count: 2
  slug: amazon-memorydb-describe-parameter-groups-response
- name: DescribeParametersRequest
  property_count: 3
  slug: amazon-memorydb-describe-parameters-request
- name: DescribeReservedNodesOfferingsRequest
  property_count: 6
  slug: amazon-memorydb-describe-reserved-nodes-offerings-request
- name: DescribeReservedNodesRequest
  property_count: 7
  slug: amazon-memorydb-describe-reserved-nodes-request
- name: DescribeReservedNodesResponse
  property_count: 2
  slug: amazon-memorydb-describe-reserved-nodes-response
- name: DescribeServiceUpdatesRequest
  property_count: 5
  slug: amazon-memorydb-describe-service-updates-request
- name: DescribeSnapshotsRequest
  property_count: 6
  slug: amazon-memorydb-describe-snapshots-request
- name: DescribeSnapshotsResponse
  property_count: 2
  slug: amazon-memorydb-describe-snapshots-response
- name: DescribeSubnetGroupsRequest
  property_count: 3
  slug: amazon-memorydb-describe-subnet-groups-request
- name: DescribeSubnetGroupsResponse
  property_count: 2
  slug: amazon-memorydb-describe-subnet-groups-response
- name: DescribeUsersRequest
  property_count: 4
  slug: amazon-memorydb-describe-users-request
- name: DescribeUsersResponse
  property_count: 2
  slug: amazon-memorydb-describe-users-response
- name: FailoverShardRequest
  property_count: 2
  slug: amazon-memorydb-failover-shard-request
- name: FailoverShardResponse
  property_count: 1
  slug: amazon-memorydb-failover-shard-response
- name: ListAllowedNodeTypeUpdatesRequest
  property_count: 1
  slug: amazon-memorydb-list-allowed-node-type-updates-request
- name: ListAllowedNodeTypeUpdatesResponse
  property_count: 2
  slug: amazon-memorydb-list-allowed-node-type-updates-response
- name: ListTagsRequest
  property_count: 1
  slug: amazon-memorydb-list-tags-request
- name: ListTagsResponse
  property_count: 1
  slug: amazon-memorydb-list-tags-response
- name: ResetParameterGroupRequest
  property_count: 3
  slug: amazon-memorydb-reset-parameter-group-request
- name: UpdateACLRequest
  property_count: 3
  slug: amazon-memorydb-update-aclrequest
- name: UpdateClusterRequest
  property_count: 16
  slug: amazon-memorydb-update-cluster-request
- name: UpdateMultiRegionClusterRequest
  property_count: 7
  slug: amazon-memorydb-update-multi-region-cluster-request
- name: UpdateParameterGroupRequest
  property_count: 2
  slug: amazon-memorydb-update-parameter-group-request
- name: UpdateSubnetGroupRequest
  property_count: 3
  slug: amazon-memorydb-update-subnet-group-request
- name: UpdateUserRequest
  property_count: 3
  slug: amazon-memorydb-update-user-request
- name: ACL
  property_count: 4
  slug: memorydb-api-acl
- name: Cluster
  property_count: 9
  slug: memorydb-api-cluster
- name: CreateClusterRequest
  property_count: 8
  slug: memorydb-api-create-cluster-request
- name: DescribeClustersResponse
  property_count: 2
  slug: memorydb-api-describe-clusters-response
- name: ParameterGroup
  property_count: 4
  slug: memorydb-api-parameter-group
- name: Snapshot
  property_count: 5
  slug: memorydb-api-snapshot
- name: SubnetGroup
  property_count: 4
  slug: memorydb-api-subnet-group
- name: Tag
  property_count: 2
  slug: memorydb-api-tag
- name: User
  property_count: 4
  slug: memorydb-api-user
json_structures:
- name: Memorydb Api Acl Structure
  property_count: 4
  slug: memorydb-api-acl-structure
- name: Memorydb Api Cluster Structure
  property_count: 9
  slug: memorydb-api-cluster-structure
- name: Memorydb Api Create Cluster Request Structure
  property_count: 8
  slug: memorydb-api-create-cluster-request-structure
- name: Memorydb Api Describe Clusters Response Structure
  property_count: 2
  slug: memorydb-api-describe-clusters-response-structure
- name: Memorydb Api Parameter Group Structure
  property_count: 4
  slug: memorydb-api-parameter-group-structure
- name: Memorydb Api Snapshot Structure
  property_count: 5
  slug: memorydb-api-snapshot-structure
- name: Memorydb Api Subnet Group Structure
  property_count: 4
  slug: memorydb-api-subnet-group-structure
- name: Memorydb Api Tag Structure
  property_count: 2
  slug: memorydb-api-tag-structure
- name: Memorydb Api User Structure
  property_count: 4
  slug: memorydb-api-user-structure
jsonld:
- class_count: 120
  name: Amazon Memorydb Context
  property_count: 133
  slug: amazon-memorydb-context
- class_count: 11
  name: Amazon Memorydb Memorydb Api Context
  property_count: 21
  slug: amazon-memorydb-memorydb-api-context
layout: provider
mcp_servers:
- description: AWS Labs publishes the Valkey MCP Server (awslabs.valkey-mcp-server), a local stdio server whose README documents connecting to Amazon MemoryDB / ElastiCache Valkey clusters. It operates on data insid
  name: Amazon MemoryDB MCP
  slug: amazon-memorydb-mcp
modified: '2026-09-16'
name: Amazon MemoryDB
nav: Providers
network: true
overview: 'Amazon MemoryDB is listed with 14 APIs on the [APIs.io](https://apis.io/) network, including Clusters API, Events API, NodeTypes API, and 11 more. Tagged areas include Amazon Web Services, Database, Redis, and In-Memory.


  The Amazon MemoryDB catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon MemoryDB''s developer surface includes signup flow, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 42 more developer resources.'
plans:
- name: Amazon MemoryDB Plans Pricing
  plan_count: 5
  slug: amazon-memorydb-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Amazon MemoryDB Rate Limits
  slug: amazon-memorydb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon MemoryDB — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-memorydb-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon MemoryDB API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: amazon-memorydb-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Amazon MemoryDB API Rules
  rule_count: 26
  severity_counts:
    error: 9
    hint: 0
    info: 5
    warn: 12
  slug: amazon-memorydb-spectral-rules
score:
  band: exemplar
  composite: 69.2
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
    base: 66.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.2
  coverage:
    artifact_dirs: 42
    catalog_earned: 82.0
    catalog_earned_first_party: 12.0
    catalog_gap: 33.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 81.0
    developer_ergonomics: 57.0
    discoverability: 80.0
    operational_transparency: 35.7
  previous_composite: 69.2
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
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-memorydb/amazon-memorydb-2026-06-20T171744.png
security:
- kind: authentication
  name: Amazon MemoryDB Authentication
  slug: amazon-memorydb-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon MemoryDB Domain Security
  slug: amazon-memorydb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon MemoryDB Vulnerability Disclosure
  slug: amazon-memorydb-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon MemoryDB Trust Center
  slug: amazon-memorydb-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-memorydb
tags:
- Amazon Web Services
- Database
- Redis
- In-Memory
use_cases:
- description: Store session data with ultra-low latency for modern microservices applications.
  name: Microservices Session Management
- description: Maintain sorted sets for gaming leaderboards and ranking systems.
  name: Real-Time Leaderboards
- description: Use as a durable caching layer to reduce database load and improve response times.
  name: Caching Layer
- description: Build real-time messaging and event streaming with Redis pub/sub patterns.
  name: Pub/Sub Messaging
website: https://aws.amazon.com/memorydb/
---
