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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    idempotency: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Amazon Timestream Agentic Access
  operation_count: 30
  slug: amazon-timestream-agentic-access
  summary_line: 30 operations · 24 acting
api_count: 11
apis:
- baseURL: https://ingest.timestream.amazonaws.com
  baseurl_source: declared
  description: Operations for managing Timestream databases.
  name: Amazon Timestream Databases API
  phrasing_intents:
  - id: CreateDatabase
    intent: Create a Timestream database
    question: How do I create a new database for time-series data?
  - id: DeleteDatabase
    intent: Delete a Timestream database
    question: Is deleting a Timestream database permanent?
  - id: DescribeDatabase
    intent: Describe a Timestream database
    question: When was a database created and how many tables does it have?
  - id: ListDatabases
    intent: List my Timestream databases
    question: Which Timestream databases do I have?
  - id: UpdateDatabase
    intent: Change a database's KMS key
    question: Can I rotate the encryption key on an existing database?
  phrasing_ops: 5
  slug: amazon-timestream-databases-api
- baseURL: https://ingest.timestream.amazonaws.com
  baseurl_source: declared
  description: Operations for querying time series data.
  name: Amazon Timestream Query API
  phrasing_intents:
  - id: CancelQuery
    intent: Cancel a running Timestream query
    question: How do I stop a Timestream query that is still running?
  - id: Query
    intent: Run a query against Timestream data
    question: How do I run a SQL query against my Timestream tables?
  phrasing_ops: 2
  slug: amazon-timestream-query-api
- baseURL: https://ingest.timestream.amazonaws.com
  baseurl_source: declared
  description: Operations for managing Timestream tables.
  name: Amazon Timestream Tables API
  phrasing_intents:
  - id: CreateTable
    intent: Create a Timestream table
    question: How do I create a new table in a Timestream database?
  - id: DeleteTable
    intent: Delete a Timestream table
    question: How do I delete a Timestream table?
  - id: DescribeTable
    intent: Describe a Timestream table
    question: What retention properties does a Timestream table have?
  - id: ListTables
    intent: List tables in a Timestream database
    question: Which tables exist in my Timestream database?
  - id: UpdateTable
    intent: Change a Timestream table's retention
    question: How do I change how long data stays in the memory store of a table?
  phrasing_ops: 5
  slug: amazon-timestream-tables-api
- baseURL: https://ingest.timestream.amazonaws.com
  baseurl_source: declared
  description: Operations for writing time series data.
  name: Amazon Timestream Write API
  phrasing_intents:
  - id: WriteRecords
    intent: Write time-series records into Timestream
    question: How do I write a batch of time-series data into a Timestream table?
  phrasing_ops: 1
  slug: amazon-timestream-write-api
- baseURL: https://ingest.timestream.amazonaws.com
  baseurl_source: declared
  description: The Timestream Batch Load Task API from Amazon Timestream — 3 operation(s) for timestream batch load task.
  name: Amazon Timestream Timestream Batch Load Task API
  phrasing_intents:
  - id: CreateBatchLoadTask
    intent: Load CSV data into a Timestream table
    question: How do I import a CSV file from S3 into a Timestream table?
  - id: DescribeBatchLoadTask
    intent: Get a batch load task's status and progress
    question: Has my CSV batch load finished, and what progress has it made?
  - id: ListBatchLoadTasks
    intent: List batch load tasks
    question: Which batch load tasks have I created?
  phrasing_ops: 3
  slug: amazon-timestream-batch-load-task-api
- baseURL: https://ingest.timestream.amazonaws.com
  baseurl_source: declared
  description: The Timestream Operations API from Amazon Timestream — 8 operation(s) for timestream operations.
  name: Amazon Timestream Timestream Operations API
  phrasing_intents:
  - id: PrepareQuery
    intent: Validate a prepared query
    question: Can I validate a Timestream query string without storing it?
  - id: Query
    intent: Run a query against Timestream data
    question: How do I run a query against my Timestream data?
  - id: ResumeBatchLoadTask
    intent: Resume a batch load task
    question: How do I resume a batch load task I paused?
  - id: WriteRecords
    intent: Write time-series records to Timestream
    question: How do I write a batch of time-series data into Timestream?
  - id: RestoreFromDbBackup
    intent: Restore a Timestream for InfluxDB resource from a backup
    question: How do I restore a Timestream for InfluxDB resource from a backup?
  - id: RebootDbCluster
    intent: Reboot a Timestream for InfluxDB cluster
    question: How do I reboot a Timestream for InfluxDB cluster?
  - id: RebootDbInstance
    intent: Reboot a Timestream for InfluxDB instance
    question: How do I reboot a single Timestream for InfluxDB instance?
  - id: DescribeAccountSettings
    intent: Describe Timestream query account settings
    question: Which query pricing model is my Timestream account on?
  phrasing_ops: 13
  slug: amazon-timestream-operations-api
- baseURL: https://ingest.timestream.amazonaws.com
  baseurl_source: declared
  description: The Timestream Scheduled Query API from Amazon Timestream — 6 operation(s) for timestream scheduled query.
  name: Amazon Timestream Timestream Scheduled Query API
  phrasing_intents:
  - id: CreateScheduledQuery
    intent: Schedule a recurring query
    question: How do I run a Timestream query on a recurring schedule?
  - id: DeleteScheduledQuery
    intent: Delete a scheduled query
    question: Can I delete a scheduled query I no longer need?
  - id: DescribeScheduledQuery
    intent: Describe a scheduled query
    question: What schedule and target does a scheduled query use?
  - id: ExecuteScheduledQuery
    intent: Run a scheduled query now
    question: Can I run a scheduled query manually before its next scheduled run?
  - id: ListScheduledQueries
    intent: List scheduled queries
    question: Which scheduled queries exist in my account?
  - id: UpdateScheduledQuery
    intent: Pause or resume a scheduled query
    question: How do I pause a scheduled query without deleting it?
  phrasing_ops: 6
  slug: amazon-timestream-scheduled-query-api
- baseURL: https://ingest.timestream.amazonaws.com
  baseurl_source: declared
  description: The Timestream Db Backup API from Amazon Timestream — 4 operation(s) for timestream db backup.
  name: Amazon Timestream Timestream Db Backup API
  phrasing_intents:
  - id: CreateDbBackup
    intent: Create an on-demand InfluxDB backup
    question: Can I make a backup of my Timestream for InfluxDB cluster?
  - id: GetDbBackup
    intent: Get a Timestream for InfluxDB backup
    question: What is the status of a specific Timestream for InfluxDB backup?
  - id: DeleteDbBackup
    intent: Delete a Timestream for InfluxDB backup
    question: How do I delete a Timestream for InfluxDB backup?
  - id: ListDbBackups
    intent: List Timestream for InfluxDB backups
    question: Which Timestream for InfluxDB backups exist in my account?
  phrasing_ops: 4
  slug: amazon-timestream-db-backup-api
- baseURL: https://ingest.timestream.amazonaws.com
  baseurl_source: declared
  description: The Timestream Db Cluster API from Amazon Timestream — 5 operation(s) for timestream db cluster.
  name: Amazon Timestream Timestream Db Cluster API
  phrasing_intents:
  - id: CreateDbCluster
    intent: Create a Timestream for InfluxDB cluster
    question: How do I launch a new Timestream for InfluxDB cluster?
  - id: GetDbCluster
    intent: Get a Timestream for InfluxDB cluster
    question: What is the status of my Timestream for InfluxDB cluster?
  - id: UpdateDbCluster
    intent: Update a Timestream for InfluxDB cluster
    question: How do I change the maintenance schedule of an InfluxDB cluster?
  - id: DeleteDbCluster
    intent: Delete a Timestream for InfluxDB cluster
    question: How do I delete a Timestream for InfluxDB cluster?
  - id: ListDbClusters
    intent: List Timestream for InfluxDB clusters
    question: Which Timestream for InfluxDB clusters do I have?
  phrasing_ops: 5
  slug: amazon-timestream-db-cluster-api
- baseURL: https://ingest.timestream.amazonaws.com
  baseurl_source: declared
  description: The Timestream Db Instance API from Amazon Timestream — 6 operation(s) for timestream db instance.
  name: Amazon Timestream Timestream Db Instance API
  phrasing_intents:
  - id: ListDbInstancesForCluster
    intent: List InfluxDB clusters
    question: Which Timestream for InfluxDB clusters exist?
  - id: CreateDbInstance
    intent: Create an InfluxDB DB instance
    question: How do I create a Timestream for InfluxDB DB instance?
  - id: GetDbInstance
    intent: Get an InfluxDB DB instance
    question: What is the status of a Timestream for InfluxDB DB instance?
  - id: UpdateDbInstance
    intent: Update an InfluxDB DB instance
    question: How do I change the instance type or storage of an existing InfluxDB instance?
  - id: DeleteDbInstance
    intent: Delete an InfluxDB DB instance
    question: How do I delete a Timestream for InfluxDB DB instance?
  - id: ListDbInstances
    intent: List InfluxDB DB instances
    question: Which Timestream for InfluxDB DB instances do I have?
  phrasing_ops: 6
  slug: amazon-timestream-db-instance-api
- baseURL: https://ingest.timestream.amazonaws.com
  baseurl_source: declared
  description: The Timestream Db Parameter Group API from Amazon Timestream — 3 operation(s) for timestream db parameter group.
  name: Amazon Timestream Timestream Db Parameter Group API
  phrasing_intents:
  - id: CreateDbParameterGroup
    intent: Create a Timestream for InfluxDB DB parameter group
    question: How do I create a DB parameter group for my Timestream for InfluxDB instances?
  - id: GetDbParameterGroup
    intent: Get a Timestream for InfluxDB DB parameter group
    question: What parameters are set on a Timestream for InfluxDB DB parameter group?
  - id: ListDbParameterGroups
    intent: List Timestream for InfluxDB DB parameter groups
    question: Which DB parameter groups do I have in my region?
  phrasing_ops: 3
  slug: amazon-timestream-db-parameter-group-api
artifact_total: 98
collections:
- collection_type: postman
  name: Amazon Timestream Databases API
  slug: postman-amazon-timestream-databases-api
- collection_type: postman
  name: Amazon Timestream Databases Query API
  slug: postman-amazon-timestream-query-api
- collection_type: postman
  name: Amazon Timestream Databases Tables API
  slug: postman-amazon-timestream-tables-api
- collection_type: postman
  name: Amazon Timestream Databases Write API
  slug: postman-amazon-timestream-write-api
- collection_type: open
  name: Amazon Timestream Databases API
  slug: open-amazon-timestream-databases-api
- collection_type: open
  name: Amazon Timestream Databases Query API
  slug: open-amazon-timestream-query-api
- collection_type: open
  name: Amazon Timestream Databases Tables API
  slug: open-amazon-timestream-tables-api
- collection_type: open
  name: Amazon Timestream Databases Write API
  slug: open-amazon-timestream-write-api
- collection_type: open
  name: Amazon Timestream
  slug: open-amazon-timestream
common:
- group: other
  href: https://artifacts.apis.io/amazon-timestream/capabilities/amazon-timestream-capability-edges.yml
  title: Amazon Timestream Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-timestream-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: design
  href: https://artifacts.apis.io/amazon-timestream/rules/amazon-timestream-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-timestream-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-timestream/rules/amazon-timestream-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-timestream-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-timestream/rules/amazon-timestream-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-timestream-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-timestream/json-ld/amazon-timestream-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-timestream-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-timestream/vocabulary/amazon-timestream-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-timestream-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-timestream/data-model/amazon-timestream-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-timestream-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-timestream/cli/amazon-timestream-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-timestream-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-timestream/conventions/amazon-timestream-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-timestream-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-timestream/conventions/amazon-timestream-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-timestream-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-timestream/errors/amazon-timestream-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-timestream-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-timestream/conformance/amazon-timestream-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-timestream-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-timestream/llms/amazon-timestream-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-timestream-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-timestream/mcp/amazon-timestream-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-timestream-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-timestream/well-known/amazon-timestream-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-timestream-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-timestream/well-known/amazon-timestream-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-timestream-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-timestream/hosts/amazon-timestream-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-timestream-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-timestream/vendors/amazon-timestream-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-timestream-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-timestream/packages/amazon-timestream-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-timestream-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-timestream/packages/amazon-timestream-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-timestream-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: auth
  href: https://artifacts.apis.io/amazon-timestream/authentication/amazon-timestream-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-timestream-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-timestream/plans/amazon-timestream-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-timestream-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-timestream/rate-limits/amazon-timestream-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-timestream-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-timestream/finops/amazon-timestream-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-timestream-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-timestream/overview
- group: agent
  href: https://artifacts.apis.io/amazon-timestream/agentic-access/amazon-timestream-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-timestream-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-timestream/security/amazon-timestream-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-timestream-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-timestream/security/amazon-timestream-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-timestream-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-timestream/security/amazon-timestream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-timestream-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/timestream/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/timestream/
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
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/timestream/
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
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-timestream/terms/amazon-timestream-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-timestream-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-timestream/privacy/amazon-timestream-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-timestream-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-timestream/compliance/amazon-timestream-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-timestream-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-timestream/eligibility/amazon-timestream-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-timestream-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-timestream/ai-preferences/amazon-timestream-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-timestream-ai-preferences.yml
created: '2024-01-15'
description: Amazon Timestream is a fast, scalable, and serverless time series database service designed for IoT and operational applications. It makes it easy to store and analyze trillions of events per day at a fraction of the cost of relational databases, with built-in time series analytics functions and automatic data lifecycle management.
examples:
- key_count: 2
  name: Amazon Timestream Example
  slug: amazon-timestream-example
features:
- description: Automate operational tasks with Amazon Timestream.
  name: Automation
- description: Programmatic access to Amazon Timestream resources.
  name: API Access
finops:
- has_sources: true
  method: derived
  name: Amazon Timestream Finops
  primary_unit: gb-month
  service_category: ''
  slug: amazon-timestream-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
json_schemas:
- name: CancelQueryRequest
  property_count: 1
  slug: amazon-timestream-cancel-query-request
- name: CancelQueryResponse
  property_count: 1
  slug: amazon-timestream-cancel-query-response
- name: CreateBatchLoadTaskRequest
  property_count: 7
  slug: amazon-timestream-create-batch-load-task-request
- name: CreateBatchLoadTaskResponse
  property_count: 1
  slug: amazon-timestream-create-batch-load-task-response
- name: CreateDatabaseRequest
  property_count: 3
  slug: amazon-timestream-create-database-request
- name: CreateDbBackupInput
  property_count: 4
  slug: amazon-timestream-create-db-backup-input
- name: CreateDbBackupOutput
  property_count: 26
  slug: amazon-timestream-create-db-backup-output
- name: CreateDbClusterInput
  property_count: 22
  slug: amazon-timestream-create-db-cluster-input
- name: CreateDbClusterOutput
  property_count: 2
  slug: amazon-timestream-create-db-cluster-output
- name: CreateDbInstanceInput
  property_count: 20
  slug: amazon-timestream-create-db-instance-input
- name: CreateDbInstanceOutput
  property_count: 27
  slug: amazon-timestream-create-db-instance-output
- name: CreateDbParameterGroupInput
  property_count: 4
  slug: amazon-timestream-create-db-parameter-group-input
- name: CreateDbParameterGroupOutput
  property_count: 5
  slug: amazon-timestream-create-db-parameter-group-output
- name: CreateScheduledQueryRequest
  property_count: 10
  slug: amazon-timestream-create-scheduled-query-request
- name: CreateTableRequest
  property_count: 6
  slug: amazon-timestream-create-table-request
- name: Database
  property_count: 6
  slug: amazon-timestream-database
- name: DeleteDatabaseRequest
  property_count: 1
  slug: amazon-timestream-delete-database-request
- name: DeleteDbBackupOutput
  property_count: 26
  slug: amazon-timestream-delete-db-backup-output
- name: DeleteDbInstanceOutput
  property_count: 27
  slug: amazon-timestream-delete-db-instance-output
- name: DeleteScheduledQueryRequest
  property_count: 1
  slug: amazon-timestream-delete-scheduled-query-request
- name: DeleteTableRequest
  property_count: 2
  slug: amazon-timestream-delete-table-request
- name: DescribeAccountSettingsResponse
  property_count: 3
  slug: amazon-timestream-describe-account-settings-response
- name: DescribeBatchLoadTaskRequest
  property_count: 1
  slug: amazon-timestream-describe-batch-load-task-request
- name: DescribeBatchLoadTaskResponse
  property_count: 1
  slug: amazon-timestream-describe-batch-load-task-response
- name: DescribeDatabaseRequest
  property_count: 1
  slug: amazon-timestream-describe-database-request
- name: DescribeTableRequest
  property_count: 2
  slug: amazon-timestream-describe-table-request
- name: ExecuteScheduledQueryRequest
  property_count: 4
  slug: amazon-timestream-execute-scheduled-query-request
- name: GetDbBackupOutput
  property_count: 26
  slug: amazon-timestream-get-db-backup-output
- name: GetDbClusterOutput
  property_count: 28
  slug: amazon-timestream-get-db-cluster-output
- name: GetDbInstanceOutput
  property_count: 27
  slug: amazon-timestream-get-db-instance-output
- name: GetDbParameterGroupInput
  property_count: 1
  slug: amazon-timestream-get-db-parameter-group-input
- name: GetDbParameterGroupOutput
  property_count: 5
  slug: amazon-timestream-get-db-parameter-group-output
- name: ListBatchLoadTasksRequest
  property_count: 3
  slug: amazon-timestream-list-batch-load-tasks-request
- name: ListBatchLoadTasksResponse
  property_count: 2
  slug: amazon-timestream-list-batch-load-tasks-response
- name: ListDatabasesRequest
  property_count: 2
  slug: amazon-timestream-list-databases-request
- name: ListDatabasesResponse
  property_count: 2
  slug: amazon-timestream-list-databases-response
- name: ListDbBackupsInput
  property_count: 3
  slug: amazon-timestream-list-db-backups-input
- name: ListDbBackupsOutput
  property_count: 2
  slug: amazon-timestream-list-db-backups-output
- name: ListDbClustersInput
  property_count: 2
  slug: amazon-timestream-list-db-clusters-input
- name: ListDbClustersOutput
  property_count: 2
  slug: amazon-timestream-list-db-clusters-output
- name: ListDbParameterGroupsInput
  property_count: 2
  slug: amazon-timestream-list-db-parameter-groups-input
- name: ListDbParameterGroupsOutput
  property_count: 2
  slug: amazon-timestream-list-db-parameter-groups-output
- name: ListScheduledQueriesRequest
  property_count: 2
  slug: amazon-timestream-list-scheduled-queries-request
- name: ListScheduledQueriesResponse
  property_count: 2
  slug: amazon-timestream-list-scheduled-queries-response
- name: ListTablesRequest
  property_count: 3
  slug: amazon-timestream-list-tables-request
- name: ListTablesResponse
  property_count: 2
  slug: amazon-timestream-list-tables-response
- name: QueryRequest
  property_count: 5
  slug: amazon-timestream-query-request
- name: QueryResponse
  property_count: 6
  slug: amazon-timestream-query-response
- name: RebootDbInstanceOutput
  property_count: 27
  slug: amazon-timestream-reboot-db-instance-output
- name: RestoreFromDbBackupInput
  property_count: 15
  slug: amazon-timestream-restore-from-db-backup-input
- name: RestoreFromDbBackupOutput
  property_count: 5
  slug: amazon-timestream-restore-from-db-backup-output
- name: UpdateAccountSettingsRequest
  property_count: 3
  slug: amazon-timestream-update-account-settings-request
- name: UpdateDatabaseRequest
  property_count: 2
  slug: amazon-timestream-update-database-request
- name: UpdateDbClusterInput
  property_count: 9
  slug: amazon-timestream-update-db-cluster-input
- name: UpdateDbInstanceInput
  property_count: 10
  slug: amazon-timestream-update-db-instance-input
- name: UpdateDbInstanceOutput
  property_count: 27
  slug: amazon-timestream-update-db-instance-output
- name: UpdateScheduledQueryRequest
  property_count: 2
  slug: amazon-timestream-update-scheduled-query-request
- name: UpdateTableRequest
  property_count: 5
  slug: amazon-timestream-update-table-request
- name: WriteRecordsRequest
  property_count: 4
  slug: amazon-timestream-write-records-request
- name: WriteRecordsResponse
  property_count: 1
  slug: amazon-timestream-write-records-response
json_structures:
- name: Amazon Timestream Database Structure
  property_count: 0
  slug: amazon-timestream-database-structure
jsonld:
- class_count: 0
  name: Amazon Timestream Context
  property_count: 6
  slug: amazon-timestream-context
layout: provider
mcp_servers:
- description: ''
  name: Amazon Timestream for InfluxDB MCP Server
  slug: amazon-timestream-for-influxdb-mcp-server
modified: '2026-05-19'
name: Amazon Timestream
nav: Providers
network: true
overview: 'Amazon Timestream is listed with 11 APIs on the [APIs.io](https://apis.io/) network, including Databases API, Query API, Tables API, and 8 more. Tagged areas include Amazon Web Services, Database, IoT, and Time Series.


  The Amazon Timestream catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Timestream''s developer surface includes getting-started guide, CLI, authentication, developer portal, documentation, support, developer console, and 44 more developer resources.'
plans:
- name: Amazon Timestream Plans Pricing
  plan_count: 15
  slug: amazon-timestream-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 4
  name: Amazon Timestream Rate Limits
  slug: amazon-timestream-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Amazon Timestream — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: amazon-timestream-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Amazon Timestream API Rules
  rule_count: 66
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 4
  slug: amazon-timestream-rules
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Amazon Timestream API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 8
  slug: amazon-timestream-spectral-rules
score:
  band: exemplar
  composite: 75.9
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
    base: 72.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.89
  coverage:
    artifact_dirs: 45
    catalog_earned: 85.0
    catalog_earned_first_party: 24.0
    catalog_gap: 30.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 77.0
    developer_ergonomics: 70.9
    discoverability: 80.0
    operational_transparency: 57.1
  previous_composite: 75.9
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
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-timestream/amazon-timestream-2026-06-20T171834.png
security:
- kind: authentication
  name: Amazon Timestream Authentication
  slug: amazon-timestream-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Timestream Domain Security
  slug: amazon-timestream-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Timestream Vulnerability Disclosure
  slug: amazon-timestream-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Timestream Trust Center
  slug: amazon-timestream-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-timestream
tags:
- Amazon Web Services
- Database
- IoT
- Time Series
use_cases:
- description: Use Amazon Timestream to manage and automate cloud operations.
  name: Cloud Operations
website: https://aws.amazon.com/timestream/
---
