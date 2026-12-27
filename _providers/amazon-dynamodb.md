---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 1
  name: Amazon DynamoDB Agentic Access
  operation_count: 58
  slug: amazon-dynamodb-agentic-access
  summary_line: 58 operations · 47 acting · 1 human-in-the-loop
api_count: 19
apis:
- baseURL: https://dynamodb.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for batch reading and writing multiple items
  name: Amazon DynamoDB Batch API
  phrasing_intents:
  - id: BatchGetItem
    intent: Fetch many items by key across tables
    question: How do I read up to 100 items by primary key in a single request?
  - id: BatchWriteItem
    intent: Put or delete many items in one batch
    question: How do I load a bunch of items into a table in one call?
  phrasing_ops: 2
  slug: amazon-dynamodb-batch-api
- baseURL: https://dynamodb.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for putting, getting, updating, and deleting individual items
  name: Amazon DynamoDB Items API
  phrasing_intents:
  - id: DeleteItem
    intent: Delete one item by its primary key
    question: How do I remove a single record from a DynamoDB table?
  - id: GetItem
    intent: Fetch one item by its primary key
    question: How do I look up a single record in a table by its primary key?
  - id: PutItem
    intent: Write or replace an item in a table
    question: How do I insert a new record into a DynamoDB table?
  - id: UpdateItem
    intent: Edit attributes on an existing item
    question: How do I change just a few attributes on an existing item without rewriting the whole thing?
  phrasing_ops: 4
  slug: amazon-dynamodb-items-api
- baseURL: https://dynamodb.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for querying and scanning table data
  name: Amazon DynamoDB Queries API
  phrasing_intents:
  - id: Query
    intent: Find items by partition key value
    question: How do I get all items that share one partition key value?
  - id: Scan
    intent: Read every item in a table or index
    question: How do I read through every item in a table without knowing the keys?
  phrasing_ops: 2
  slug: amazon-dynamodb-queries-api
- baseURL: https://dynamodb.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for creating, describing, updating, listing, and deleting DynamoDB tables
  name: Amazon DynamoDB Tables API
  phrasing_intents:
  - id: DeleteTable
    intent: Delete a table and all its items
    question: How do I permanently drop a DynamoDB table along with its data?
  - id: DescribeTable
    intent: Get a table's status, key schema and indexes
    question: Is my DynamoDB table still being created, or is it active yet?
  - id: ListTables
    intent: List the tables in my account
    question: What tables do I have in this account and Region?
  - id: UpdateTable
    intent: Change a table's throughput, billing or indexes
    question: How do I raise the provisioned read and write capacity on an existing table?
  phrasing_ops: 4
  slug: amazon-dynamodb-tables-api
- baseURL: https://dynamodb.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for transactional reads and writes across multiple items
  name: Amazon DynamoDB Transactions API
  phrasing_intents:
  - id: TransactGetItems
    intent: Read several items atomically
    question: How do I read several items as one consistent, all-or-nothing snapshot?
  - id: TransactWriteItems
    intent: Write several items atomically
    question: How do I make several writes succeed or fail together across tables?
  phrasing_ops: 2
  slug: amazon-dynamodb-transactions-api
- description: API for capturing and processing change data from DynamoDB tables in near real-time, providing time-ordered sequences of item-level modifications.
  name: Amazon DynamoDB Streams API
  slug: amazon-dynamodb-streams-api
- baseURL: https://dynamodb.{region}.amazonaws.com
  baseurl_source: declared
  description: The Dynamodb Backups API from Amazon DynamoDB — 8 operation(s) for dynamodb backups.
  name: Amazon DynamoDB Dynamodb Backups API
  phrasing_intents:
  - id: CreateBackup
    intent: Create an on-demand backup of a table
    question: How do I back up a DynamoDB table on demand?
  - id: DeleteBackup
    intent: Delete a backup
    question: How do I delete an old backup I no longer need?
  - id: DescribeBackup
    intent: Describe a backup
    question: What are the details of a specific backup?
  - id: ListBackups
    intent: List backups
    question: Which backups exist for my account?
  - id: RestoreTableFromBackup
    intent: Restore a table from a backup
    question: How do I restore a table from an on-demand backup?
  - id: RestoreTableToPointInTime
    intent: Restore a table to a point in time
    question: How do I restore a table to its state at a specific moment in the past?
  - id: DescribeContinuousBackups
    intent: Check continuous backups and PITR status
    question: Is point in time recovery enabled on my table?
  - id: UpdateContinuousBackups
    intent: Enable or disable point in time recovery
    question: How do I turn point in time recovery on or off for a table?
  phrasing_ops: 8
  slug: amazon-dynamodb-backups-api
- baseURL: https://dynamodb.{region}.amazonaws.com
  baseurl_source: declared
  description: The Dynamodb Contributor Insights API from Amazon DynamoDB — 3 operation(s) for dynamodb contributor insights.
  name: Amazon DynamoDB Dynamodb Contributor Insights API
  phrasing_intents:
  - id: DescribeContributorInsights
    intent: Describe contributor insights for a table
    question: Is contributor insights enabled for my DynamoDB table?
  - id: ListContributorInsights
    intent: List contributor insights summaries for a table
    question: Which tables have contributor insights summaries?
  - id: UpdateContributorInsights
    intent: Turn contributor insights on or off
    question: How do I turn on contributor insights for a table?
  phrasing_ops: 3
  slug: amazon-dynamodb-contributor-insights-api
- baseURL: https://dynamodb.{region}.amazonaws.com
  baseurl_source: declared
  description: The Dynamodb Exports Imports API from Amazon DynamoDB — 6 operation(s) for dynamodb exports imports.
  name: Amazon DynamoDB Dynamodb Exports Imports API
  phrasing_intents:
  - id: ExportTableToPointInTime
    intent: Export a table to S3
    question: How do I export a DynamoDB table to an S3 bucket?
  - id: ImportTable
    intent: Import a table from an S3 bucket
    question: How do I import data from an S3 bucket into a DynamoDB table?
  - id: DescribeExport
    intent: Describe a table export
    question: Has my table export finished?
  - id: ListExports
    intent: List completed table exports
    question: Which table exports have completed in the last 90 days?
  - id: DescribeImport
    intent: Describe an import
    question: Has my table import finished?
  - id: ListImports
    intent: List completed table imports
    question: Which table imports have completed in the last 90 days?
  phrasing_ops: 6
  slug: amazon-dynamodb-exports-imports-api
- baseURL: https://dynamodb.{region}.amazonaws.com
  baseurl_source: declared
  description: The Dynamodb Global Tables API from Amazon DynamoDB — 6 operation(s) for dynamodb global tables.
  name: Amazon DynamoDB Dynamodb Global Tables API
  phrasing_intents:
  - id: CreateGlobalTable
    intent: Create a global table from an existing table
    question: How do I make an existing table a global table replicated across Regions?
  - id: DescribeGlobalTable
    intent: Describe a global table
    question: What Regions is a global table replicated in?
  - id: ListGlobalTables
    intent: List global tables in a Region
    question: Which global tables have a replica in a given Region?
  - id: UpdateGlobalTable
    intent: Add or remove replicas in a global table
    question: How do I add a Region to an existing global table?
  - id: DescribeGlobalTableSettings
    intent: Describe Region settings for a global table
    question: What settings does a global table have in each Region?
  - id: UpdateGlobalTableSettings
    intent: Update a global table's settings
    question: How do I change the write capacity of a global table?
  phrasing_ops: 6
  slug: amazon-dynamodb-global-tables-api
- baseURL: https://dynamodb.{region}.amazonaws.com
  baseurl_source: declared
  description: The Dynamodb Operations API from Amazon DynamoDB — 2 operation(s) for dynamodb operations.
  name: Amazon DynamoDB Dynamodb Operations API
  phrasing_intents:
  - id: DecreaseReplicationFactor
    intent: Remove nodes from a DAX cluster
    question: Can I shrink a DAX cluster by removing nodes?
  - id: IncreaseReplicationFactor
    intent: Add nodes to a DAX cluster
    question: How do I scale out a DAX cluster by adding nodes?
  - id: RebootNode
    intent: Reboot a DAX cluster node
    question: How do I restart a single node in a DAX cluster?
  - id: SearchVectors
    intent: Search a table's vector index
    question: How do I find items in a DynamoDB table most similar to a vector?
  - id: StartBulkPutItems
    intent: Load S3 data into a DynamoDB table
    question: How do I load a large dataset from S3 into a DynamoDB table?
  - id: UntagResource
    intent: Remove tags from a DynamoDB resource
    question: How do I remove tags from a DynamoDB table or cluster?
  - id: DescribeStream
    intent: Describe a DynamoDB stream
    question: What is the status of a DynamoDB stream and which table does it belong to?
  - id: ListStreams
    intent: List DynamoDB streams
    question: Which DynamoDB streams exist for my account?
  phrasing_ops: 13
  slug: amazon-dynamodb-operations-api
- baseURL: https://dynamodb.{region}.amazonaws.com
  baseurl_source: declared
  description: The Dynamodb Resource Policies API from Amazon DynamoDB — 3 operation(s) for dynamodb resource policies.
  name: Amazon DynamoDB Dynamodb Resource Policies API
  phrasing_intents:
  - id: DeleteResourcePolicy
    intent: Remove a table or stream's resource policy
    question: How do I detach the resource-based policy from a DynamoDB table?
  - id: GetResourcePolicy
    intent: Get a table or stream's resource policy
    question: What resource-based policy is attached to my DynamoDB table?
  - id: PutResourcePolicy
    intent: Attach a resource policy to a table or stream
    question: How do I attach a resource-based policy to a DynamoDB table?
  phrasing_ops: 3
  slug: amazon-dynamodb-resource-policies-api
- baseURL: https://dynamodb.{region}.amazonaws.com
  baseurl_source: declared
  description: The Dynamodb Streams Kinesis API from Amazon DynamoDB — 2 operation(s) for dynamodb streams kinesis.
  name: Amazon DynamoDB Dynamodb Streams Kinesis API
  phrasing_intents:
  - id: DescribeKinesisStreamingDestination
    intent: Describe Kinesis streaming destinations for a table
    question: Is Kinesis streaming enabled for my DynamoDB table?
  - id: DisableKinesisStreamingDestination
    intent: Stop Kinesis streaming for a table
    question: How do I stop a DynamoDB table from replicating to a Kinesis stream?
  - id: EnableKinesisStreamingDestination
    intent: Start Kinesis streaming for a table
    question: How do I start a DynamoDB table streaming to a Kinesis stream?
  - id: UpdateKinesisStreamingDestination
    intent: Update a Kinesis streaming destination
    question: Can I change the Kinesis stream a table streams to?
  phrasing_ops: 4
  slug: amazon-dynamodb-streams-kinesis-api
- baseURL: https://dynamodb.{region}.amazonaws.com
  baseurl_source: declared
  description: The Dynamodb Tags API from Amazon DynamoDB — 2 operation(s) for dynamodb tags.
  name: Amazon DynamoDB Dynamodb Tags API
  phrasing_intents:
  - id: ListTags
    intent: List tags on a DAX cluster
    question: What tags are attached to my DAX cluster?
  - id: ListTagsOfResource
    intent: List tags on a DynamoDB resource
    question: Which tags are on my DynamoDB table or index?
  - id: TagResource
    intent: Tag a DynamoDB resource
    question: How do I tag a DynamoDB table so it shows up in cost allocation?
  phrasing_ops: 3
  slug: amazon-dynamodb-tags-api
- baseURL: https://dynamodb.{region}.amazonaws.com
  baseurl_source: declared
  description: The Dynamodb Ttl API from Amazon DynamoDB — 2 operation(s) for dynamodb ttl.
  name: Amazon DynamoDB Dynamodb Ttl API
  phrasing_intents:
  - id: DescribeTimeToLive
    intent: Describe a table's TTL setting
    question: Is Time to Live enabled on my DynamoDB table?
  - id: UpdateTimeToLive
    intent: Enable or disable Time to Live on a table
    question: How do I turn on Time to Live for a table?
  phrasing_ops: 2
  slug: amazon-dynamodb-ttl-api
- baseURL: https://dynamodb.{region}.amazonaws.com
  baseurl_source: declared
  description: The Dynamodb Bulk Operation API from Amazon DynamoDB — 3 operation(s) for dynamodb bulk operation.
  name: Amazon DynamoDB Dynamodb Bulk Operation API
  phrasing_intents:
  - id: CancelBulkOperation
    intent: Cancel an in-progress bulk operation
    question: How do I stop a bulk operation that is still running?
  - id: DescribeBulkOperation
    intent: Describe a bulk operation
    question: What is the status of a bulk operation I started?
  - id: ListBulkOperations
    intent: List bulk operations
    question: Which bulk operations started in my account in the last 90 days?
  - id: Query
    intent: Query a table by partition key
    question: How do I read all items with one partition key value?
  - id: Scan
    intent: Scan a table or index
    question: How do I read every item in a table?
  - id: TransactGetItems
    intent: Atomically get items from several tables
    question: How do I read items from multiple tables in one atomic request?
  - id: TransactWriteItems
    intent: Atomically write items to several tables
    question: How do I put, update or delete items across several tables in one atomic request?
  - id: DecreaseReplicationFactor
    intent: Remove nodes from a DAX cluster
    question: How do I shrink a DAX cluster by removing nodes?
  phrasing_ops: 10
  slug: amazon-dynamodb-bulk-operation-api
- baseURL: https://dynamodb.{region}.amazonaws.com
  baseurl_source: declared
  description: The Dynamodb Cluster API from Amazon DynamoDB — 4 operation(s) for dynamodb cluster.
  name: Amazon DynamoDB Dynamodb Cluster API
  phrasing_intents:
  - id: CreateCluster
    intent: Create a DAX cluster
    question: How do I provision a DAX cluster for DynamoDB Accelerator?
  - id: DeleteCluster
    intent: Delete a DAX cluster
    question: How do I delete a DAX cluster I no longer need?
  - id: DescribeClusters
    intent: Describe DAX clusters
    question: What is the status of my DAX clusters?
  - id: UpdateCluster
    intent: Update a DAX cluster
    question: How do I change the maintenance window of an existing DAX cluster?
  phrasing_ops: 4
  slug: amazon-dynamodb-cluster-api
- baseURL: https://dynamodb.{region}.amazonaws.com
  baseurl_source: declared
  description: The Dynamodb Parameter Group API from Amazon DynamoDB — 4 operation(s) for dynamodb parameter group.
  name: Amazon DynamoDB Dynamodb Parameter Group API
  phrasing_intents:
  - id: CreateParameterGroup
    intent: Create a DAX parameter group
    question: How do I create a parameter group for my DAX clusters?
  - id: DeleteParameterGroup
    intent: Delete a DAX parameter group
    question: How do I delete a parameter group I no longer use?
  - id: DescribeParameterGroups
    intent: List DAX parameter groups
    question: Which parameter groups exist for my DAX clusters?
  - id: UpdateParameterGroup
    intent: Update parameters in a DAX parameter group
    question: How do I change the parameter values in a DAX parameter group?
  phrasing_ops: 4
  slug: amazon-dynamodb-parameter-group-api
- baseURL: https://dynamodb.{region}.amazonaws.com
  baseurl_source: declared
  description: The Dynamodb Subnet Group API from Amazon DynamoDB — 4 operation(s) for dynamodb subnet group.
  name: Amazon DynamoDB Dynamodb Subnet Group API
  phrasing_intents:
  - id: CreateSubnetGroup
    intent: Create a DAX subnet group
    question: How do I create a subnet group for my DAX cluster?
  - id: DeleteSubnetGroup
    intent: Delete a DAX subnet group
    question: Can I delete a subnet group that a DAX cluster still uses?
  - id: DescribeSubnetGroups
    intent: List DAX subnet groups
    question: Which subnet groups exist for my DAX clusters?
  - id: UpdateSubnetGroup
    intent: Update a DAX subnet group
    question: How do I change the subnets in a DAX subnet group?
  phrasing_ops: 4
  slug: amazon-dynamodb-subnet-group-api
arazzos:
- description: Bulk-write a set of items and read them back in a single batch.
  name: Amazon DynamoDB Batch Write Then Batch Get
  slug: amazon-dynamodb-batch-write-then-batch-get-workflow
- description: Read an item, then update it only when it already exists.
  name: Amazon DynamoDB Conditional Update of an Existing Item
  slug: amazon-dynamodb-conditional-update-item-workflow
- description: Add a global secondary index to a table and poll until ACTIVE.
  name: Amazon DynamoDB Add a Global Secondary Index and Wait
  slug: amazon-dynamodb-create-index-and-wait-workflow
- description: Scan a table, batch-delete its items, then drop the table.
  name: Amazon DynamoDB Drain and Delete a Table
  slug: amazon-dynamodb-drain-and-delete-table-workflow
- description: Create a table, wait until ACTIVE, write a seed item, then read it back.
  name: Amazon DynamoDB Provision Table and Seed First Item
  slug: amazon-dynamodb-provision-table-and-seed-workflow
- description: Create a DynamoDB table and poll until it becomes ACTIVE.
  name: Amazon DynamoDB Provision a Table
  slug: amazon-dynamodb-provision-table-workflow
- description: Write an item and immediately Query the partition it belongs to.
  name: Amazon DynamoDB Put Item Then Query
  slug: amazon-dynamodb-put-then-query-workflow
- description: Scan a table and page through results until the table is exhausted.
  name: Amazon DynamoDB Scan With Pagination
  slug: amazon-dynamodb-scan-paginate-workflow
- description: Atomically write a group of items, then atomically read them back.
  name: Amazon DynamoDB Transactional Write Then Transactional Read
  slug: amazon-dynamodb-transaction-write-then-read-workflow
artifact_total: 247
collections:
- collection_type: postman
  name: Amazon DynamoDB API
  slug: postman-amazon-dynamodb
- collection_type: open
  name: Amazon DynamoDB Batch API
  slug: open-amazon-dynamodb-batch-api
- collection_type: open
  name: Amazon DynamoDB Batch Items API
  slug: open-amazon-dynamodb-items-api
- collection_type: open
  name: Amazon DynamoDB Batch Queries API
  slug: open-amazon-dynamodb-queries-api
- collection_type: open
  name: Amazon DynamoDB Batch Tables API
  slug: open-amazon-dynamodb-tables-api
- collection_type: open
  name: Amazon DynamoDB Batch Transactions API
  slug: open-amazon-dynamodb-transactions-api
- collection_type: open
  name: Amazon DynamoDB API
  slug: open-amazon-dynamodb
common:
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: agent
  href: https://artifacts.apis.io/amazon-dynamodb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/rules/amazon-dynamodb-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-dynamodb-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/rules/amazon-dynamodb-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-dynamodb-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/rules/amazon-dynamodb-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-dynamodb-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/vocabulary/amazon-dynamodb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-dynamodb-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/amazon-dynamodb/hosts/amazon-dynamodb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-dynamodb-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-dynamodb/integrations/amazon-dynamodb-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-dynamodb-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-dynamodb/vendors/amazon-dynamodb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-dynamodb-vendors.yml
- group: other
  href: https://artifacts.apis.io/amazon-dynamodb/capabilities/amazon-dynamodb-capability-edges.yml
  title: Amazon DynamoDB Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-dynamodb-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-dynamodb/finops/amazon-dynamodb-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-dynamodb-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-dynamodb/smithy/dynamodb-2012-08-10.json
  title: Amazon DynamoDB Smithy 2.0 model (AWS first-party, 58 operations)
  type: Smithy
  url: smithy/dynamodb-2012-08-10.json
- group: build
  href: https://artifacts.apis.io/amazon-dynamodb/packages/amazon-dynamodb-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-dynamodb-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-dynamodb/packages/amazon-dynamodb-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-dynamodb-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-dynamodb/mcp/amazon-dynamodb-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-dynamodb-mcp.yml
- group: build
  href: https://artifacts.apis.io/amazon-dynamodb/mcp/amazon-dynamodb-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-dynamodb-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-dynamodb/llms/amazon-dynamodb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-dynamodb-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-dynamodb/well-known/amazon-dynamodb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-dynamodb-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-dynamodb/well-known/amazon-dynamodb-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-dynamodb-security.txt
- group: build
  href: https://artifacts.apis.io/amazon-dynamodb/cli/amazon-dynamodb-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-dynamodb-cli.yml
- group: start
  href: https://artifacts.apis.io/amazon-dynamodb/sandbox/amazon-dynamodb-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/amazon-dynamodb-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/amazon-dynamodb/changelog/amazon-dynamodb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-dynamodb-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/lifecycle/amazon-dynamodb-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-dynamodb-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/amazon-dynamodb/lifecycle/amazon-dynamodb-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/amazon-dynamodb-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/conventions/amazon-dynamodb-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-dynamodb-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/conventions/amazon-dynamodb-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-dynamodb-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/errors/amazon-dynamodb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-dynamodb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/data-model/amazon-dynamodb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-dynamodb-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/conformance/amazon-dynamodb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-dynamodb-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-dynamodb/plans/amazon-dynamodb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-dynamodb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-dynamodb/rate-limits/amazon-dynamodb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-dynamodb-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/dynamodb/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/dynamodb/pricing/
- group: agent
  href: https://artifacts.apis.io/amazon-dynamodb/agentic-access/amazon-dynamodb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-dynamodb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-dynamodb/security/amazon-dynamodb-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-dynamodb-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-dynamodb/security/amazon-dynamodb-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-dynamodb-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-dynamodb/security/amazon-dynamodb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-dynamodb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-dynamodb/authentication/amazon-dynamodb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-dynamodb-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-dynamodb/overview
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/arazzo/amazon-dynamodb-batch-write-then-batch-get-workflow.yml
  title: Amazon DynamoDB Batch Write Then Batch Get
  type: Arazzo
  url: arazzo/amazon-dynamodb-batch-write-then-batch-get-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/arazzo/amazon-dynamodb-conditional-update-item-workflow.yml
  title: Amazon DynamoDB Conditional Update of an Existing Item
  type: Arazzo
  url: arazzo/amazon-dynamodb-conditional-update-item-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/arazzo/amazon-dynamodb-create-index-and-wait-workflow.yml
  title: Amazon DynamoDB Add a Global Secondary Index and Wait
  type: Arazzo
  url: arazzo/amazon-dynamodb-create-index-and-wait-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/arazzo/amazon-dynamodb-drain-and-delete-table-workflow.yml
  title: Amazon DynamoDB Drain and Delete a Table
  type: Arazzo
  url: arazzo/amazon-dynamodb-drain-and-delete-table-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/arazzo/amazon-dynamodb-provision-table-and-seed-workflow.yml
  title: Amazon DynamoDB Provision Table and Seed First Item
  type: Arazzo
  url: arazzo/amazon-dynamodb-provision-table-and-seed-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/arazzo/amazon-dynamodb-provision-table-workflow.yml
  title: Amazon DynamoDB Provision a Table
  type: Arazzo
  url: arazzo/amazon-dynamodb-provision-table-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/arazzo/amazon-dynamodb-put-then-query-workflow.yml
  title: Amazon DynamoDB Put Item Then Query
  type: Arazzo
  url: arazzo/amazon-dynamodb-put-then-query-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/arazzo/amazon-dynamodb-scan-paginate-workflow.yml
  title: Amazon DynamoDB Scan With Pagination
  type: Arazzo
  url: arazzo/amazon-dynamodb-scan-paginate-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/arazzo/amazon-dynamodb-transaction-write-then-read-workflow.yml
  title: Amazon DynamoDB Transactional Write Then Transactional Read
  type: Arazzo
  url: arazzo/amazon-dynamodb-transaction-write-then-read-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/dynamodb/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/dynamodb/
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
  url: https://aws.amazon.com/blogs/database/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/dynamodbv2/
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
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
  url: https://stackoverflow.com/questions/tagged/amazon-dynamodb
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Security
  url: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/security.html
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/rules/amazon-dynamodb-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-dynamodb-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-dynamodb/vocabulary/amazon-dynamodb-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-dynamodb-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-dynamodb/terms/amazon-dynamodb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-dynamodb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-dynamodb/compliance/amazon-dynamodb-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-dynamodb-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-dynamodb/eligibility/amazon-dynamodb-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-dynamodb-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-dynamodb/ai-preferences/amazon-dynamodb-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-dynamodb-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-dynamodb/data-license/amazon-dynamodb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-dynamodb-data-license.yml
created: '2024-01-15'
description: Amazon DynamoDB is a fully managed NoSQL database service that provides fast and predictable performance with seamless scalability, allowing you to store and retrieve any amount of data and serve any level of request traffic using key-value and document data models.
examples:
- key_count: 3
  name: Amazon DynamoDB Table Example
  slug: amazon-dynamodb-table-example
- key_count: 2
  name: Dynamodb Openapi Attribute Definition Example
  slug: dynamodb-openapi-attribute-definition-example
- key_count: 3
  name: Dynamodb Openapi Attribute Value Example
  slug: dynamodb-openapi-attribute-value-example
- key_count: 1
  name: Dynamodb Openapi Batch Get Item Input Example
  slug: dynamodb-openapi-batch-get-item-input-example
- key_count: 2
  name: Dynamodb Openapi Batch Get Item Output Example
  slug: dynamodb-openapi-batch-get-item-output-example
- key_count: 1
  name: Dynamodb Openapi Batch Write Item Input Example
  slug: dynamodb-openapi-batch-write-item-input-example
- key_count: 1
  name: Dynamodb Openapi Batch Write Item Output Example
  slug: dynamodb-openapi-batch-write-item-output-example
- key_count: 3
  name: Dynamodb Openapi Create Table Input Example
  slug: dynamodb-openapi-create-table-input-example
- key_count: 1
  name: Dynamodb Openapi Create Table Output Example
  slug: dynamodb-openapi-create-table-output-example
- key_count: 3
  name: Dynamodb Openapi Delete Item Input Example
  slug: dynamodb-openapi-delete-item-input-example
- key_count: 1
  name: Dynamodb Openapi Delete Item Output Example
  slug: dynamodb-openapi-delete-item-output-example
- key_count: 1
  name: Dynamodb Openapi Describe Table Output Example
  slug: dynamodb-openapi-describe-table-output-example
- key_count: 3
  name: Dynamodb Openapi Get Item Input Example
  slug: dynamodb-openapi-get-item-input-example
- key_count: 1
  name: Dynamodb Openapi Get Item Output Example
  slug: dynamodb-openapi-get-item-output-example
- key_count: 3
  name: Dynamodb Openapi Global Secondary Index Example
  slug: dynamodb-openapi-global-secondary-index-example
- key_count: 2
  name: Dynamodb Openapi Key Schema Element Example
  slug: dynamodb-openapi-key-schema-element-example
- key_count: 3
  name: Dynamodb Openapi Local Secondary Index Example
  slug: dynamodb-openapi-local-secondary-index-example
- key_count: 2
  name: Dynamodb Openapi Projection Example
  slug: dynamodb-openapi-projection-example
- key_count: 3
  name: Dynamodb Openapi Provisioned Throughput Description Example
  slug: dynamodb-openapi-provisioned-throughput-description-example
- key_count: 2
  name: Dynamodb Openapi Provisioned Throughput Example
  slug: dynamodb-openapi-provisioned-throughput-example
- key_count: 3
  name: Dynamodb Openapi Put Item Input Example
  slug: dynamodb-openapi-put-item-input-example
- key_count: 1
  name: Dynamodb Openapi Put Item Output Example
  slug: dynamodb-openapi-put-item-output-example
- key_count: 3
  name: Dynamodb Openapi Query Input Example
  slug: dynamodb-openapi-query-input-example
- key_count: 3
  name: Dynamodb Openapi Query Output Example
  slug: dynamodb-openapi-query-output-example
- key_count: 3
  name: Dynamodb Openapi Scan Input Example
  slug: dynamodb-openapi-scan-input-example
- key_count: 3
  name: Dynamodb Openapi Scan Output Example
  slug: dynamodb-openapi-scan-output-example
- key_count: 3
  name: Dynamodb Openapi Table Description Example
  slug: dynamodb-openapi-table-description-example
- key_count: 2
  name: Dynamodb Openapi Tag Example
  slug: dynamodb-openapi-tag-example
- key_count: 1
  name: Dynamodb Openapi Transact Get Items Input Example
  slug: dynamodb-openapi-transact-get-items-input-example
- key_count: 1
  name: Dynamodb Openapi Transact Get Items Output Example
  slug: dynamodb-openapi-transact-get-items-output-example
- key_count: 2
  name: Dynamodb Openapi Transact Write Items Input Example
  slug: dynamodb-openapi-transact-write-items-input-example
- key_count: 1
  name: Dynamodb Openapi Transact Write Items Output Example
  slug: dynamodb-openapi-transact-write-items-output-example
- key_count: 3
  name: Dynamodb Openapi Update Item Input Example
  slug: dynamodb-openapi-update-item-input-example
- key_count: 1
  name: Dynamodb Openapi Update Item Output Example
  slug: dynamodb-openapi-update-item-output-example
- key_count: 3
  name: Dynamodb Openapi Update Table Input Example
  slug: dynamodb-openapi-update-table-input-example
features:
- description: Fully managed, no server provisioning, patching, or capacity management required.
  name: Serverless Architecture
- description: Consistent performance at any scale with single-digit millisecond response times.
  name: Single-Digit Millisecond Performance
- description: Multi-Region, active-active replication with up to 99.999% availability and zero RPO.
  name: Global Tables
- description: On-demand mode automatically adapts to application throughput without capacity planning.
  name: Automatic Scaling
- description: ACID transactions across multiple items and tables with conditional operations.
  name: Transactions
- description: DynamoDB Streams captures a time-ordered sequence of changes to items for event-driven architectures.
  name: Streams
- description: Enables continuous backups with point-in-time recovery to any second over the last 35 days.
  name: Point-in-Time Recovery
- description: Time to Live automatically deletes expired items to reduce storage costs.
  name: TTL
finops:
- has_sources: true
  method: derived
  name: Amazon DynamoDB Finops
  primary_unit: million write request units
  service_category: ''
  slug: amazon-dynamodb-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Event-driven processing of DynamoDB Streams with Lambda functions for real-time workflows.
  name: AWS Lambda
- description: Monitor DynamoDB table metrics, set alarms, and view consumption and performance data.
  name: Amazon CloudWatch
- description: Fine-grained access control for tables, items, and attributes using IAM policies.
  name: AWS IAM
- description: Export DynamoDB changes to Kinesis for real-time analytics and archiving.
  name: Amazon Kinesis Data Streams
- description: Export DynamoDB data to S3 for analysis with Athena, Redshift Spectrum, or SageMaker.
  name: AWS Glue
json_schemas:
- name: CancelBulkOperationInput
  property_count: 1
  slug: amazon-dynamodb-cancel-bulk-operation-input
- name: CancelBulkOperationOutput
  property_count: 2
  slug: amazon-dynamodb-cancel-bulk-operation-output
- name: CreateBackupInput
  property_count: 2
  slug: amazon-dynamodb-create-backup-input
- name: CreateClusterRequest
  property_count: 15
  slug: amazon-dynamodb-create-cluster-request
- name: CreateGlobalTableInput
  property_count: 2
  slug: amazon-dynamodb-create-global-table-input
- name: CreateParameterGroupRequest
  property_count: 2
  slug: amazon-dynamodb-create-parameter-group-request
- name: CreateSubnetGroupRequest
  property_count: 3
  slug: amazon-dynamodb-create-subnet-group-request
- name: DeleteParameterGroupRequest
  property_count: 1
  slug: amazon-dynamodb-delete-parameter-group-request
- name: DeleteParameterGroupResponse
  property_count: 1
  slug: amazon-dynamodb-delete-parameter-group-response
- name: DeleteResourcePolicyInput
  property_count: 2
  slug: amazon-dynamodb-delete-resource-policy-input
- name: DeleteResourcePolicyOutput
  property_count: 1
  slug: amazon-dynamodb-delete-resource-policy-output
- name: DeleteSubnetGroupRequest
  property_count: 1
  slug: amazon-dynamodb-delete-subnet-group-request
- name: DeleteSubnetGroupResponse
  property_count: 1
  slug: amazon-dynamodb-delete-subnet-group-response
- name: DescribeBulkOperationInput
  property_count: 1
  slug: amazon-dynamodb-describe-bulk-operation-input
- name: DescribeBulkOperationOutput
  property_count: 1
  slug: amazon-dynamodb-describe-bulk-operation-output
- name: DescribeClustersRequest
  property_count: 3
  slug: amazon-dynamodb-describe-clusters-request
- name: DescribeContributorInsightsInput
  property_count: 2
  slug: amazon-dynamodb-describe-contributor-insights-input
- name: DescribeContributorInsightsOutput
  property_count: 7
  slug: amazon-dynamodb-describe-contributor-insights-output
- name: DescribeGlobalTableSettingsOutput
  property_count: 2
  slug: amazon-dynamodb-describe-global-table-settings-output
- name: DescribeKinesisStreamingDestinationInput
  property_count: 1
  slug: amazon-dynamodb-describe-kinesis-streaming-destination-input
- name: DescribeKinesisStreamingDestinationOutput
  property_count: 2
  slug: amazon-dynamodb-describe-kinesis-streaming-destination-output
- name: DescribeParameterGroupsRequest
  property_count: 3
  slug: amazon-dynamodb-describe-parameter-groups-request
- name: DescribeParameterGroupsResponse
  property_count: 2
  slug: amazon-dynamodb-describe-parameter-groups-response
- name: DescribeSubnetGroupsRequest
  property_count: 3
  slug: amazon-dynamodb-describe-subnet-groups-request
- name: DescribeSubnetGroupsResponse
  property_count: 2
  slug: amazon-dynamodb-describe-subnet-groups-response
- name: DescribeTimeToLiveInput
  property_count: 1
  slug: amazon-dynamodb-describe-time-to-live-input
- name: DescribeTimeToLiveOutput
  property_count: 1
  slug: amazon-dynamodb-describe-time-to-live-output
- name: ExportTableToPointInTimeInput
  property_count: 12
  slug: amazon-dynamodb-export-table-to-point-in-time-input
- name: GetResourcePolicyInput
  property_count: 1
  slug: amazon-dynamodb-get-resource-policy-input
- name: GetResourcePolicyOutput
  property_count: 2
  slug: amazon-dynamodb-get-resource-policy-output
- name: GetShardIteratorInput
  property_count: 5
  slug: amazon-dynamodb-get-shard-iterator-input
- name: ImportTableInput
  property_count: 6
  slug: amazon-dynamodb-import-table-input
- name: KinesisStreamingDestinationInput
  property_count: 3
  slug: amazon-dynamodb-kinesis-streaming-destination-input
- name: KinesisStreamingDestinationOutput
  property_count: 4
  slug: amazon-dynamodb-kinesis-streaming-destination-output
- name: ListBackupsInput
  property_count: 6
  slug: amazon-dynamodb-list-backups-input
- name: ListBackupsOutput
  property_count: 2
  slug: amazon-dynamodb-list-backups-output
- name: ListBulkOperationsInput
  property_count: 2
  slug: amazon-dynamodb-list-bulk-operations-input
- name: ListBulkOperationsOutput
  property_count: 2
  slug: amazon-dynamodb-list-bulk-operations-output
- name: ListContributorInsightsInput
  property_count: 3
  slug: amazon-dynamodb-list-contributor-insights-input
- name: ListContributorInsightsOutput
  property_count: 2
  slug: amazon-dynamodb-list-contributor-insights-output
- name: ListExportsInput
  property_count: 3
  slug: amazon-dynamodb-list-exports-input
- name: ListExportsOutput
  property_count: 2
  slug: amazon-dynamodb-list-exports-output
- name: ListGlobalTablesInput
  property_count: 3
  slug: amazon-dynamodb-list-global-tables-input
- name: ListImportsInput
  property_count: 3
  slug: amazon-dynamodb-list-imports-input
- name: ListImportsOutput
  property_count: 2
  slug: amazon-dynamodb-list-imports-output
- name: ListTagsOfResourceInput
  property_count: 2
  slug: amazon-dynamodb-list-tags-of-resource-input
- name: ListTagsOfResourceOutput
  property_count: 2
  slug: amazon-dynamodb-list-tags-of-resource-output
- name: ListTagsRequest
  property_count: 2
  slug: amazon-dynamodb-list-tags-request
- name: ListTagsResponse
  property_count: 2
  slug: amazon-dynamodb-list-tags-response
- name: PutResourcePolicyInput
  property_count: 4
  slug: amazon-dynamodb-put-resource-policy-input
- name: PutResourcePolicyOutput
  property_count: 1
  slug: amazon-dynamodb-put-resource-policy-output
- name: QueryInput
  property_count: 17
  slug: amazon-dynamodb-query-input
- name: QueryOutput
  property_count: 5
  slug: amazon-dynamodb-query-output
- name: RestoreTableFromBackupInput
  property_count: 9
  slug: amazon-dynamodb-restore-table-from-backup-input
- name: RestoreTableToPointInTimeInput
  property_count: 12
  slug: amazon-dynamodb-restore-table-to-point-in-time-input
- name: ScanInput
  property_count: 16
  slug: amazon-dynamodb-scan-input
- name: ScanOutput
  property_count: 5
  slug: amazon-dynamodb-scan-output
- name: SearchVectorsInput
  property_count: 9
  slug: amazon-dynamodb-search-vectors-input
- name: Amazon DynamoDB Table
  property_count: 16
  slug: amazon-dynamodb-table
- name: TagResourceInput
  property_count: 2
  slug: amazon-dynamodb-tag-resource-input
- name: UpdateClusterRequest
  property_count: 7
  slug: amazon-dynamodb-update-cluster-request
- name: UpdateContinuousBackupsInput
  property_count: 2
  slug: amazon-dynamodb-update-continuous-backups-input
- name: UpdateContributorInsightsInput
  property_count: 4
  slug: amazon-dynamodb-update-contributor-insights-input
- name: UpdateContributorInsightsOutput
  property_count: 4
  slug: amazon-dynamodb-update-contributor-insights-output
- name: UpdateGlobalTableInput
  property_count: 2
  slug: amazon-dynamodb-update-global-table-input
- name: UpdateGlobalTableSettingsInput
  property_count: 6
  slug: amazon-dynamodb-update-global-table-settings-input
- name: UpdateGlobalTableSettingsOutput
  property_count: 2
  slug: amazon-dynamodb-update-global-table-settings-output
- name: UpdateKinesisStreamingDestinationInput
  property_count: 3
  slug: amazon-dynamodb-update-kinesis-streaming-destination-input
- name: UpdateKinesisStreamingDestinationOutput
  property_count: 4
  slug: amazon-dynamodb-update-kinesis-streaming-destination-output
- name: UpdateParameterGroupRequest
  property_count: 2
  slug: amazon-dynamodb-update-parameter-group-request
- name: UpdateSubnetGroupRequest
  property_count: 3
  slug: amazon-dynamodb-update-subnet-group-request
- name: UpdateTimeToLiveInput
  property_count: 2
  slug: amazon-dynamodb-update-time-to-live-input
- name: UpdateTimeToLiveOutput
  property_count: 1
  slug: amazon-dynamodb-update-time-to-live-output
- name: AttributeDefinition
  property_count: 2
  slug: dynamodb-openapi-attribute-definition
- name: AttributeValue
  property_count: 10
  slug: dynamodb-openapi-attribute-value
- name: BatchGetItemInput
  property_count: 1
  slug: dynamodb-openapi-batch-get-item-input
- name: BatchGetItemOutput
  property_count: 2
  slug: dynamodb-openapi-batch-get-item-output
- name: BatchWriteItemInput
  property_count: 1
  slug: dynamodb-openapi-batch-write-item-input
- name: BatchWriteItemOutput
  property_count: 1
  slug: dynamodb-openapi-batch-write-item-output
- name: CreateTableInput
  property_count: 8
  slug: dynamodb-openapi-create-table-input
- name: CreateTableOutput
  property_count: 1
  slug: dynamodb-openapi-create-table-output
- name: DeleteItemInput
  property_count: 6
  slug: dynamodb-openapi-delete-item-input
- name: DeleteItemOutput
  property_count: 1
  slug: dynamodb-openapi-delete-item-output
- name: DescribeTableOutput
  property_count: 1
  slug: dynamodb-openapi-describe-table-output
- name: GetItemInput
  property_count: 5
  slug: dynamodb-openapi-get-item-input
- name: GetItemOutput
  property_count: 1
  slug: dynamodb-openapi-get-item-output
- name: GlobalSecondaryIndex
  property_count: 4
  slug: dynamodb-openapi-global-secondary-index
- name: KeySchemaElement
  property_count: 2
  slug: dynamodb-openapi-key-schema-element
- name: LocalSecondaryIndex
  property_count: 3
  slug: dynamodb-openapi-local-secondary-index
- name: Projection
  property_count: 2
  slug: dynamodb-openapi-projection
- name: ProvisionedThroughputDescription
  property_count: 5
  slug: dynamodb-openapi-provisioned-throughput-description
- name: ProvisionedThroughput
  property_count: 2
  slug: dynamodb-openapi-provisioned-throughput
- name: PutItemInput
  property_count: 6
  slug: dynamodb-openapi-put-item-input
- name: PutItemOutput
  property_count: 1
  slug: dynamodb-openapi-put-item-output
- name: QueryInput
  property_count: 12
  slug: dynamodb-openapi-query-input
- name: QueryOutput
  property_count: 4
  slug: dynamodb-openapi-query-output
- name: ScanInput
  property_count: 12
  slug: dynamodb-openapi-scan-input
- name: ScanOutput
  property_count: 4
  slug: dynamodb-openapi-scan-output
- name: TableDescription
  property_count: 13
  slug: dynamodb-openapi-table-description
- name: Tag
  property_count: 2
  slug: dynamodb-openapi-tag
- name: TransactGetItemsInput
  property_count: 1
  slug: dynamodb-openapi-transact-get-items-input
- name: TransactGetItemsOutput
  property_count: 1
  slug: dynamodb-openapi-transact-get-items-output
- name: TransactWriteItemsInput
  property_count: 2
  slug: dynamodb-openapi-transact-write-items-input
- name: TransactWriteItemsOutput
  property_count: 1
  slug: dynamodb-openapi-transact-write-items-output
- name: UpdateItemInput
  property_count: 7
  slug: dynamodb-openapi-update-item-input
- name: UpdateItemOutput
  property_count: 1
  slug: dynamodb-openapi-update-item-output
- name: UpdateTableInput
  property_count: 4
  slug: dynamodb-openapi-update-table-input
json_structures:
- name: Amazon DynamoDB Table Structure
  property_count: 16
  slug: amazon-dynamodb-table-structure
- name: Dynamodb Openapi Attribute Definition Structure
  property_count: 2
  slug: dynamodb-openapi-attribute-definition-structure
- name: Dynamodb Openapi Attribute Value Structure
  property_count: 10
  slug: dynamodb-openapi-attribute-value-structure
- name: Dynamodb Openapi Batch Get Item Input Structure
  property_count: 1
  slug: dynamodb-openapi-batch-get-item-input-structure
- name: Dynamodb Openapi Batch Get Item Output Structure
  property_count: 2
  slug: dynamodb-openapi-batch-get-item-output-structure
- name: Dynamodb Openapi Batch Write Item Input Structure
  property_count: 1
  slug: dynamodb-openapi-batch-write-item-input-structure
- name: Dynamodb Openapi Batch Write Item Output Structure
  property_count: 1
  slug: dynamodb-openapi-batch-write-item-output-structure
- name: Dynamodb Openapi Create Table Input Structure
  property_count: 8
  slug: dynamodb-openapi-create-table-input-structure
- name: Dynamodb Openapi Create Table Output Structure
  property_count: 1
  slug: dynamodb-openapi-create-table-output-structure
- name: Dynamodb Openapi Delete Item Input Structure
  property_count: 6
  slug: dynamodb-openapi-delete-item-input-structure
- name: Dynamodb Openapi Delete Item Output Structure
  property_count: 1
  slug: dynamodb-openapi-delete-item-output-structure
- name: Dynamodb Openapi Describe Table Output Structure
  property_count: 1
  slug: dynamodb-openapi-describe-table-output-structure
- name: Dynamodb Openapi Get Item Input Structure
  property_count: 5
  slug: dynamodb-openapi-get-item-input-structure
- name: Dynamodb Openapi Get Item Output Structure
  property_count: 1
  slug: dynamodb-openapi-get-item-output-structure
- name: Dynamodb Openapi Global Secondary Index Structure
  property_count: 4
  slug: dynamodb-openapi-global-secondary-index-structure
- name: Dynamodb Openapi Key Schema Element Structure
  property_count: 2
  slug: dynamodb-openapi-key-schema-element-structure
- name: Dynamodb Openapi Local Secondary Index Structure
  property_count: 3
  slug: dynamodb-openapi-local-secondary-index-structure
- name: Dynamodb Openapi Projection Structure
  property_count: 2
  slug: dynamodb-openapi-projection-structure
- name: Dynamodb Openapi Provisioned Throughput Description Structure
  property_count: 5
  slug: dynamodb-openapi-provisioned-throughput-description-structure
- name: Dynamodb Openapi Provisioned Throughput Structure
  property_count: 2
  slug: dynamodb-openapi-provisioned-throughput-structure
- name: Dynamodb Openapi Put Item Input Structure
  property_count: 6
  slug: dynamodb-openapi-put-item-input-structure
- name: Dynamodb Openapi Put Item Output Structure
  property_count: 1
  slug: dynamodb-openapi-put-item-output-structure
- name: Dynamodb Openapi Query Input Structure
  property_count: 12
  slug: dynamodb-openapi-query-input-structure
- name: Dynamodb Openapi Query Output Structure
  property_count: 4
  slug: dynamodb-openapi-query-output-structure
- name: Dynamodb Openapi Scan Input Structure
  property_count: 12
  slug: dynamodb-openapi-scan-input-structure
- name: Dynamodb Openapi Scan Output Structure
  property_count: 4
  slug: dynamodb-openapi-scan-output-structure
- name: Dynamodb Openapi Table Description Structure
  property_count: 13
  slug: dynamodb-openapi-table-description-structure
- name: Dynamodb Openapi Tag Structure
  property_count: 2
  slug: dynamodb-openapi-tag-structure
- name: Dynamodb Openapi Transact Get Items Input Structure
  property_count: 1
  slug: dynamodb-openapi-transact-get-items-input-structure
- name: Dynamodb Openapi Transact Get Items Output Structure
  property_count: 1
  slug: dynamodb-openapi-transact-get-items-output-structure
- name: Dynamodb Openapi Transact Write Items Input Structure
  property_count: 2
  slug: dynamodb-openapi-transact-write-items-input-structure
- name: Dynamodb Openapi Transact Write Items Output Structure
  property_count: 1
  slug: dynamodb-openapi-transact-write-items-output-structure
- name: Dynamodb Openapi Update Item Input Structure
  property_count: 7
  slug: dynamodb-openapi-update-item-input-structure
- name: Dynamodb Openapi Update Item Output Structure
  property_count: 1
  slug: dynamodb-openapi-update-item-output-structure
- name: Dynamodb Openapi Update Table Input Structure
  property_count: 4
  slug: dynamodb-openapi-update-table-input-structure
jsonld:
- class_count: 32
  name: Amazon Dynamodb Context
  property_count: 92
  slug: amazon-dynamodb-context
layout: provider
mcp_servers:
- description: Remote MCP server at aws-mcp.us-east-1.api.aws requiring an API key.
  name: Amazon DynamoDB MCP Server
  slug: amazon-dynamodb-mcp-yml
modified: '2026-09-18'
name: Amazon DynamoDB
nav: Providers
network: true
overview: 'Amazon DynamoDB is listed with 19 APIs on the [APIs.io](https://apis.io/) network, including Batch API, Items API, Queries API, and 16 more. Tagged areas include Amazon Web Services, Database, Document Store, Key-Value Store, and NoSQL.


  The Amazon DynamoDB catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon DynamoDB''s developer surface includes getting-started guide, CLI, sandbox, changelog, pricing, authentication, developer portal, and 68 more developer resources.'
plans:
- name: Amazon DynamoDB Plans Pricing
  plan_count: 12
  slug: amazon-dynamodb-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 8
  name: Amazon DynamoDB Rate Limits
  slug: amazon-dynamodb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Amazon DynamoDB — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: amazon-dynamodb-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Amazon DynamoDB API Rules
  rule_count: 65
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 3
  slug: amazon-dynamodb-rules
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Amazon DynamoDB API Rules
  rule_count: 34
  severity_counts:
    error: 11
    hint: 0
    info: 4
    warn: 19
  slug: amazon-dynamodb-spectral-rules
score:
  band: exemplar
  composite: 84.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 80.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 84.33
  coverage:
    artifact_dirs: 50
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 45.5
    contract_quality: 85.2
    developer_ergonomics: 82.0
    discoverability: 81.7
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 84.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: derived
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
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-dynamodb/amazon-dynamodb-2026-06-20T171630.png
security:
- kind: authentication
  name: Amazon DynamoDB Authentication
  slug: amazon-dynamodb-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Amazon DynamoDB Domain Security
  slug: amazon-dynamodb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon DynamoDB Vulnerability Disclosure
  slug: amazon-dynamodb-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon DynamoDB Trust Center
  slug: amazon-dynamodb-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 4
skills:
- name: provision-a-dynamodb-table-safely
  slug: amazon-dynamodb-provision-a-table-safely
  url: https://artifacts.apis.io/amazon-dynamodb/skills/amazon-dynamodb-provision-a-table-safely.md
- name: Query and paginate a DynamoDB table completely
  slug: amazon-dynamodb-query-and-paginate
  url: https://artifacts.apis.io/amazon-dynamodb/skills/amazon-dynamodb-query-and-paginate.md
- name: Write a DynamoDB transaction that can be safely retried
  slug: amazon-dynamodb-transactional-write
  url: https://artifacts.apis.io/amazon-dynamodb/skills/amazon-dynamodb-transactional-write.md
- name: Write and read a DynamoDB item without losing data
  slug: amazon-dynamodb-write-and-read-an-item
  url: https://artifacts.apis.io/amazon-dynamodb/skills/amazon-dynamodb-write-and-read-an-item.md
slug: amazon-dynamodb
tags:
- Amazon Web Services
- Database
- Document Store
- Key-Value Store
- NoSQL
- Serverless
use_cases:
- description: Fraud detection, digital onboarding, and regulatory compliance workloads requiring consistent low latency.
  name: Financial Services
- description: Player profiles, leaderboards, session state, and game data with high-throughput requirements.
  name: Gaming Applications
- description: Shopping carts, inventory tracking, order management, and customer data platforms.
  name: E-Commerce
- description: High-volume telemetry data ingestion and time-series storage from IoT devices.
  name: IoT Data Storage
- description: Metadata storage and content indexing for media streaming and publishing platforms.
  name: Content Management
website: https://aws.amazon.com/dynamodb/
---
