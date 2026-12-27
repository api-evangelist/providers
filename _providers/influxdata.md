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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 153
  human_in_the_loop: 0
  name: InfluxData Agentic Access
  operation_count: 285
  slug: influxdata-agentic-access
  summary_line: 285 operations · 153 acting
api_count: 2
apis:
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: Create and manage authorizations (API tokens). An _authorization_ contains a list of `read` and `write` permissions for organization resources and provides an API token for authentication. An authoriz
  name: InfluxData Authorizations (API tokens) API
  phrasing_intents:
  - id: GetAuthorizations
    intent: List API authorizations
    question: Which API tokens exist in my InfluxDB Cloud instance?
  - id: PostAuthorizations
    intent: Create an API authorization
    question: How do I create a new API token with read or write permissions?
  - id: GetAuthorizationsID
    intent: Get an API authorization
    question: What permissions does a specific API token have?
  - id: PatchAuthorizationsID
    intent: Activate or deactivate an API token
    question: How do I deactivate an API token without deleting it?
  - id: DeleteAuthorizationsID
    intent: Delete an API authorization
    question: How do I permanently remove an API token?
  phrasing_ops: 5
  slug: influxdata-authorizations-api-tokens-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Backup API from InfluxData — 3 operation(s) for backup.
  name: InfluxData Backup API
  phrasing_intents:
  - id: GetBackupKV
    intent: Download the embedded KV metadata snapshot
    question: How do I get a snapshot of the server's embedded key-value metadata?
  - id: GetBackupMetadata
    intent: Download all server metadata
    question: Can I download a full snapshot of every metadata object on the server?
  - id: GetBackupShardId
    intent: Download TSM data for a shard
    question: How do I back up the time series data stored in one shard?
  phrasing_ops: 3
  slug: influxdata-backup-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Bucket Schemas API from InfluxData — 2 operation(s) for bucket schemas.
  name: InfluxData Bucket Schemas API
  phrasing_intents:
  - id: getMeasurementSchemas
    intent: List a bucket's measurement schemas
    question: Which measurement schemas are defined in my bucket?
  - id: createMeasurementSchema
    intent: Create a measurement schema
    question: How do I enforce column names and types for a measurement?
  - id: getMeasurementSchema
    intent: Get a measurement schema
    question: What columns and types does a measurement schema define?
  - id: updateMeasurementSchema
    intent: Update a measurement schema
    question: Can I change the columns of an existing measurement schema?
  phrasing_ops: 4
  slug: influxdata-bucket-schemas-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: Store your data in InfluxDB [buckets](https://docs.influxdata.com/influxdb/cloud/reference/glossary/#bucket). A bucket is a named location where time series data is stored. All buckets have a [retenti
  name: InfluxData Buckets API
  phrasing_intents:
  - id: GetBuckets
    intent: List buckets in an organization
    question: Which buckets exist in my InfluxDB organization?
  - id: PostBuckets
    intent: Create a bucket
    question: How do I create a new bucket to store my time series data?
  - id: GetBucketsID
    intent: Retrieve a bucket
    question: What are the details of a specific bucket?
  - id: PatchBucketsID
    intent: Update a bucket's name or retention
    question: Can I rename an existing bucket?
  - id: DeleteBucketsID
    intent: Delete a bucket and its data
    question: How do I delete a bucket and all of its records?
  - id: GetBucketsIDLabels
    intent: List labels on a bucket
    question: Which labels are attached to a bucket?
  - id: PostBucketsIDLabels
    intent: Add a label to a bucket
    question: How do I tag a bucket with a label?
  - id: DeleteBucketsIDLabelsID
    intent: Remove a label from a bucket
    question: How do I untag a bucket by removing a label?
  phrasing_ops: 15
  slug: influxdata-buckets-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Cells API from InfluxData — 3 operation(s) for cells.
  name: InfluxData Cells API
  phrasing_intents:
  - id: PutDashboardsIDCells
    intent: Replace all cells in a dashboard
    question: How do I update the positions of every cell on an InfluxDB dashboard at once?
  - id: PostDashboardsIDCells
    intent: Create a cell on a dashboard
    question: How do I add a new cell to an existing dashboard?
  - id: PatchDashboardsIDCellsID
    intent: Update a single cell's size or position
    question: How do I move or resize one cell on a dashboard?
  - id: DeleteDashboardsIDCellsID
    intent: Delete a dashboard cell
    question: How do I remove a single cell from a dashboard?
  - id: GetDashboardsIDCellsIDView
    intent: Get the view for a dashboard cell
    question: How do I see the view configuration behind a dashboard cell?
  - id: PatchDashboardsIDCellsIDView
    intent: Update the view for a dashboard cell
    question: How do I change the view a dashboard cell displays?
  phrasing_ops: 6
  slug: influxdata-cells-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Checks API from InfluxData — 5 operation(s) for checks.
  name: InfluxData Checks API
  phrasing_intents:
  - id: GetChecks
    intent: List all checks
    question: Which checks are defined in my organization?
  - id: CreateCheck
    intent: Create a check
    question: How do I add a new check?
  - id: GetChecksID
    intent: Get a check
    question: What is the status of a specific check?
  - id: PutChecksID
    intent: Replace a check
    question: How do I overwrite a check definition entirely?
  - id: PatchChecksID
    intent: Update a check's name, description or status
    question: Can I rename a check or change its description?
  - id: DeleteChecksID
    intent: Delete a check
    question: How do I delete a check?
  - id: GetChecksIDLabels
    intent: List labels on a check
    question: Which labels are attached to a check?
  - id: PostChecksIDLabels
    intent: Add a label to a check
    question: How do I tag a check with a label?
  phrasing_ops: 10
  slug: influxdata-checks-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Config API from InfluxData — 2 operation(s) for config.
  name: InfluxData Config API
  phrasing_intents:
  - id: GetFlags
    intent: List feature flags
    question: Which experimental features are enabled on my InfluxDB instance?
  - id: GetConfig
    intent: Get the active runtime configuration
    question: What flags and environment variables are currently active on my InfluxDB server?
  phrasing_ops: 2
  slug: influxdata-config-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Dashboards API from InfluxData — 11 operation(s) for dashboards.
  name: InfluxData Dashboards API
  phrasing_intents:
  - id: GetDashboardsID
    intent: Get a dashboard
    question: How do I fetch one dashboard by its ID?
  - id: PatchDashboardsID
    intent: Rename or redescribe a dashboard
    question: How do I rename an existing dashboard?
  - id: DeleteDashboardsID
    intent: Delete a dashboard
    question: How do I delete a dashboard I no longer need?
  - id: PutDashboardsIDCells
    intent: Replace all cells in a dashboard
    question: How do I reset the positions of every cell in a dashboard at once?
  - id: PostDashboardsIDCells
    intent: Add a cell to a dashboard
    question: How do I add a new cell to a dashboard?
  - id: PatchDashboardsIDCellsID
    intent: Move or resize a dashboard cell
    question: How do I move a dashboard cell to a new position?
  - id: DeleteDashboardsIDCellsID
    intent: Delete a dashboard cell
    question: How do I remove a single cell from a dashboard?
  - id: GetDashboardsIDCellsIDView
    intent: Get a dashboard cell's view
    question: How do I see what a dashboard cell is displaying?
  phrasing_ops: 20
  slug: influxdata-dashboards-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Data I/O endpoints API from InfluxData — 6 operation(s) for data i/o endpoints.
  name: InfluxData Data I/O endpoints API
  phrasing_intents:
  - id: PostWrite
    intent: Write line protocol data to a bucket
    question: How do I send line protocol data to InfluxDB Cloud?
  - id: PostDelete
    intent: Delete data from a bucket
    question: How do I delete data from a bucket within a time range?
  - id: PostQuery
    intent: Run a Flux query against bucket data
    question: How do I run a Flux query and get back the data from a bucket?
  - id: PostTasksIDRuns
    intent: Manually run a scheduled task
    question: How do I trigger a scheduled task immediately instead of waiting for its schedule?
  - id: GetTasks
    intent: List scheduled tasks
    question: Which scheduled tasks exist in my organization?
  - id: PostTasks
    intent: Create a scheduled task
    question: How do I schedule a task that runs a Flux script?
  - id: GetTasksID
    intent: Retrieve a scheduled task
    question: What is the schedule and status of a specific task?
  phrasing_ops: 7
  slug: influxdata-data-i-o-endpoints-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The InfluxDB 1.x data model includes [databases](https://docs.influxdata.com/influxdb/v1.8/concepts/glossary/#database) and [retention policies](https://docs.influxdata.com/influxdb/v1.8/concepts/glos
  name: InfluxData DBRPs API
  phrasing_intents:
  - id: GetDBRPs
    intent: List database retention policy mappings
    question: Which InfluxDB 1.x database and retention policy mappings exist for my buckets?
  - id: PostDBRP
    intent: Add a database retention policy mapping
    question: How do I make my InfluxDB 2.x bucket queryable with the InfluxDB 1.x API?
  - id: GetDBRPsID
    intent: Get a database retention policy mapping
    question: What retention policy does a specific DBRP mapping point to?
  - id: PatchDBRPID
    intent: Update a database retention policy mapping
    question: Can I change which retention policy a DBRP mapping points to?
  - id: DeleteDBRPID
    intent: Delete a database retention policy mapping
    question: How do I remove a DBRP mapping so my bucket stops accepting InfluxDB 1.x writes?
  phrasing_ops: 5
  slug: influxdata-dbrps-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: Generate profiling and trace reports. Use routes under `/debug/pprof` to analyze the Go runtime of InfluxDB. These endpoints generate [Go runtime profiles](https://pkg.go.dev/runtime/pprof) and **trac
  name: InfluxData Debug API
  phrasing_intents:
  - id: GetDebugPprofAllProfiles
    intent: Collect all runtime profiles
    question: How do I collect every runtime profile of an InfluxDB instance?
  - id: GetDebugPprofAllocs
    intent: Get the memory allocations profile
    question: How do I see all past memory allocations in the server?
  - id: GetDebugPprofBlock
    intent: Get the goroutine blocking profile
    question: Which goroutines are blocked on synchronization primitives?
  - id: GetDebugPprofCmdline
    intent: Get the command line that started InfluxDB
    question: What command line invoked the InfluxDB process?
  - id: GetDebugPprofGoroutine
    intent: Get the goroutines profile
    question: How many goroutines are running right now?
  - id: GetDebugPprofHeap
    intent: Get the heap allocations profile
    question: How much memory is allocated to live objects?
  - id: GetDebugPprofMutex
    intent: Get the mutex contention profile
    question: Which mutexes are contended?
  - id: GetDebugPprofProfile
    intent: Get the CPU profile
    question: How do I profile CPU usage on the server?
  phrasing_ops: 10
  slug: influxdata-debug-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: Delete data from an InfluxDB bucket.
  name: InfluxData Delete API
  phrasing_intents:
  - id: PostDelete
    intent: Delete data from a bucket by time range
    question: How do I delete data from a bucket older than a certain time?
  phrasing_ops: 1
  slug: influxdata-delete-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Health API from InfluxData — 1 operation(s) for health.
  name: InfluxData Health API
  phrasing_intents:
  - id: GetHealth
    intent: Check the health of the InfluxDB instance
    question: Is my InfluxDB instance up and responding?
  phrasing_ops: 1
  slug: influxdata-health-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Labels API from InfluxData — 2 operation(s) for labels.
  name: InfluxData Labels API
  phrasing_intents:
  - id: PostLabels
    intent: Create a label
    question: How do I create a new label to tag buckets with?
  - id: GetLabels
    intent: List labels in an organization
    question: Which labels exist in my InfluxDB Cloud organization?
  - id: GetLabelsID
    intent: Retrieve a label
    question: What name and properties does a specific label have?
  - id: PatchLabelsID
    intent: Update a label's name or properties
    question: Can I rename an existing label?
  - id: DeleteLabelsID
    intent: Delete a label
    question: How do I remove a label I no longer use?
  phrasing_ops: 5
  slug: influxdata-labels-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Limits API from InfluxData — 1 operation(s) for limits.
  name: InfluxData Limits API
  phrasing_intents:
  - id: GetOrgLimitsID
    intent: Get an organization's limits
    question: What are the limits on my organization's InfluxDB usage?
  phrasing_ops: 1
  slug: influxdata-limits-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Metrics API from InfluxData — 1 operation(s) for metrics.
  name: InfluxData Metrics API
  phrasing_intents:
  - id: GetMetrics
    intent: Get workload performance metrics
    question: How is my InfluxDB instance performing under load?
  phrasing_ops: 1
  slug: influxdata-metrics-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The NotificationEndpoints API from InfluxData — 4 operation(s) for notificationendpoints.
  name: InfluxData NotificationEndpoints API
  phrasing_intents:
  - id: GetNotificationEndpoints
    intent: List notification endpoints
    question: Which notification endpoints exist in my organization?
  - id: CreateNotificationEndpoint
    intent: Add a notification endpoint
    question: How do I create a new notification endpoint?
  - id: GetNotificationEndpointsID
    intent: Retrieve a notification endpoint
    question: What type and status does a specific notification endpoint have?
  - id: PutNotificationEndpointsID
    intent: Replace a notification endpoint
    question: How do I overwrite a notification endpoint's full definition?
  - id: PatchNotificationEndpointsID
    intent: Rename or relabel a notification endpoint
    question: Can I rename a notification endpoint without replacing it?
  - id: DeleteNotificationEndpointsID
    intent: Delete a notification endpoint
    question: How do I remove a notification endpoint?
  - id: GetNotificationEndpointsIDLabels
    intent: List labels on a notification endpoint
    question: Which labels are attached to a notification endpoint?
  - id: PostNotificationEndpointIDLabels
    intent: Add a label to a notification endpoint
    question: How do I attach a label to a notification endpoint?
  phrasing_ops: 9
  slug: influxdata-notificationendpoints-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: Manage your [organization](https://docs.influxdata.com/influxdb/cloud/reference/glossary/#organization). An organization is a workspace for a group of users. Organizations can be used to separate diff
  name: InfluxData Organizations API
  phrasing_intents:
  - id: GetOrgs
    intent: List organizations
    question: Which organizations do I have access to?
  - id: PostOrgs
    intent: Create an organization
    question: How do I create a new organization?
  - id: GetOrgsID
    intent: Get an organization
    question: What are the details of a specific organization?
  - id: PatchOrgsID
    intent: Update an organization
    question: How do I rename an organization?
  - id: DeleteOrgsID
    intent: Delete an organization
    question: How do I delete an organization?
  - id: GetOrgsIDMembers
    intent: List members of an organization
    question: Who are the members of an organization?
  - id: PostOrgsIDMembers
    intent: Add a member to an organization
    question: How do I add a user to an organization?
  - id: DeleteOrgsIDMembersID
    intent: Remove a member from an organization
    question: How do I remove a user from an organization?
  phrasing_ops: 11
  slug: influxdata-organizations-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Ping API from InfluxData — 1 operation(s) for ping.
  name: InfluxData Ping API
  phrasing_intents:
  - id: GetPing
    intent: Check the instance is up and running
    question: Is my InfluxDB instance up and running?
  - id: HeadPing
    intent: Check the instance is up with a HEAD request
    question: Can I ping the instance with a HEAD request to check it's up?
  phrasing_ops: 2
  slug: influxdata-ping-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: Retrieve data, analyze queries, and get query suggestions.
  name: InfluxData Query API
  phrasing_intents:
  - id: PostQueryAst
    intent: Generate an abstract syntax tree for a Flux query
    question: How do I get the abstract syntax tree of a Flux query for debugging?
  - id: GetQuerySuggestions
    intent: List Flux query suggestions
    question: What functions are suggested when writing a Flux query in the builder?
  - id: GetQuerySuggestionsName
    intent: Get the parameters of a suggested Flux function
    question: What parameters does a specific Flux function suggestion expect?
  - id: PostQueryAnalyze
    intent: Analyze a Flux query for syntax errors
    question: Does my Flux query have any syntax errors?
  - id: PostQuery
    intent: Query data from buckets with a Flux script
    question: How do I run a Flux query and get the data back?
  phrasing_ops: 5
  slug: influxdata-query-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Ready API from InfluxData — 1 operation(s) for ready.
  name: InfluxData Ready API
  phrasing_intents:
  - id: GetReady
    intent: Check whether the InfluxDB instance is ready
    question: Is the InfluxDB instance up and ready to accept requests?
  phrasing_ops: 1
  slug: influxdata-ready-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Replications API from InfluxData — 3 operation(s) for replications.
  name: InfluxData Replications API
  phrasing_intents:
  - id: GetReplications
    intent: List data replications
    question: Which replications exist in my organization?
  - id: PostReplication
    intent: Register a data replication
    question: How do I replicate data from a remote bucket to a local bucket?
  - id: GetReplicationByID
    intent: Get a replication
    question: What are the settings of one replication?
  - id: PatchReplicationByID
    intent: Update a replication
    question: Can I change the remote bucket a replication sends to?
  - id: DeleteReplicationByID
    intent: Delete a replication
    question: How do I stop replicating data by removing a replication?
  - id: PostValidateReplicationByID
    intent: Validate a replication
    question: Can I check a replication's settings without saving them?
  phrasing_ops: 6
  slug: influxdata-replications-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Resources API from InfluxData — 1 operation(s) for resources.
  name: InfluxData Resources API
  phrasing_intents:
  - id: GetResources
    intent: List all known resources
    question: What resources does the InfluxData API know about?
  phrasing_ops: 1
  slug: influxdata-resources-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Restore API from InfluxData — 5 operation(s) for restore.
  name: InfluxData Restore API
  phrasing_intents:
  - id: PostRestoreKV
    intent: Overwrite the embedded key-value store
    question: How do I restore the embedded key-value store from a snapshot?
  - id: PostRestoreSQL
    intent: Overwrite the embedded SQL store
    question: How do I restore the embedded SQL store from a snapshot?
  - id: PostRestoreBucketID
    intent: Restore shard info into a bucket
    question: How do I restore shard info into an existing bucket?
  - id: PostRestoreBucketMetadata
    intent: Create a bucket from shard info in a backup
    question: How do I create a new bucket seeded with shard info from a backup?
  - id: PostRestoreShardId
    intent: Restore a TSM snapshot into a shard
    question: How do I restore a TSM snapshot into a shard?
  phrasing_ops: 5
  slug: influxdata-restore-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Routes API from InfluxData — 1 operation(s) for routes.
  name: InfluxData Routes API
  phrasing_intents:
  - id: GetRoutes
    intent: List top-level API routes
    question: What are the top-level routes of the InfluxDB API?
  phrasing_ops: 1
  slug: influxdata-routes-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Rules API from InfluxData — 1 operation(s) for rules.
  name: InfluxData Rules API
  phrasing_intents:
  - id: GetNotificationRulesIDQuery
    intent: Get a notification rule's query
    question: What query does a notification rule run?
  phrasing_ops: 1
  slug: influxdata-rules-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Scraper Targets API from InfluxData — 8 operation(s) for scraper targets.
  name: InfluxData Scraper Targets API
  phrasing_intents:
  - id: GetScrapers
    intent: List metric scrapers
    question: Which scrapers are pulling metrics into my InfluxDB organization?
  - id: PostScrapers
    intent: Create a metric scraper
    question: How do I add a new scraper to pull metrics from a URL?
  - id: GetScrapersID
    intent: Get a scraper
    question: What URL and type does a particular scraper use?
  - id: DeleteScrapersID
    intent: Delete a scraper
    question: How do I remove a scraper I no longer need?
  - id: PatchScrapersID
    intent: Update a scraper
    question: Can I change the URL a scraper pulls from?
  - id: GetScrapersIDLabels
    intent: List labels on a scraper
    question: Which labels are attached to a scraper?
  - id: PostScrapersIDLabels
    intent: Label a scraper
    question: How do I tag a scraper with a label?
  - id: DeleteScrapersIDLabelsID
    intent: Remove a label from a scraper
    question: Can I untag a label from a scraper?
  phrasing_ops: 14
  slug: influxdata-scraper-targets-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Secrets API from InfluxData — 3 operation(s) for secrets.
  name: InfluxData Secrets API
  phrasing_intents:
  - id: GetOrgsIDSecrets
    intent: List an organization's secret keys
    question: Which secret keys are stored in my organization?
  - id: PatchOrgsIDSecrets
    intent: Update secrets in an organization
    question: How do I rotate or change an organization's secret keys?
  - id: PostOrgsIDSecrets
    intent: Delete secrets from an organization
    question: Can I remove several secret keys from an organization at once?
  - id: DeleteOrgsIDSecretsID
    intent: Delete one secret from an organization
    question: How do I remove a single secret key from an organization?
  phrasing_ops: 4
  slug: influxdata-secrets-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Security and access endpoints API from InfluxData — 16 operation(s) for security and access endpoints.
  name: InfluxData Security and access endpoints API
  phrasing_intents:
  - id: PostSignin
    intent: Sign in with Basic auth and get a session
    question: How do I authenticate a user with a username and password and get a session cookie?
  - id: PostSignout
    intent: Expire a user session
    question: How do I log a user out by expiring their session cookie?
  - id: GetOrgs
    intent: List organizations
    question: Which organizations exist in my InfluxDB instance?
  - id: GetOrgsID
    intent: Get an organization
    question: What are the details of a specific organization?
  - id: GetOrgsIDSecrets
    intent: List an organization's secret keys
    question: What secret keys are stored for an organization?
  - id: GetOrgsIDMembers
    intent: List members of an organization
    question: Who are the members of a given organization?
  - id: DeleteOrgsIDMembersID
    intent: Remove a member from an organization
    question: How do I remove a user's member privileges from an organization?
  - id: GetOrgsIDOwners
    intent: List owners of an organization
    question: Who are the owners of a given organization?
  phrasing_ops: 20
  slug: influxdata-security-and-access-endpoints-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Setup API from InfluxData — 2 operation(s) for setup.
  name: InfluxData Setup API
  phrasing_intents:
  - id: GetSetup
    intent: Check whether InfluxDB setup is allowed
    question: Has a default user, organization or bucket already been created?
  - id: PostSetup
    intent: Create the first user, org and bucket
    question: How do I create the initial user, organization and bucket in one request?
  - id: PostSetupUser
    intent: Create a new user with org and bucket
    question: Can I onboard a new user with an organization and bucket in one call?
  phrasing_ops: 3
  slug: influxdata-setup-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Signout API from InfluxData — 1 operation(s) for signout.
  name: InfluxData Signout API
  phrasing_intents:
  - id: PostSignout
    intent: End a user session
    question: How do I log a user out of the InfluxDB Developer Console?
  phrasing_ops: 1
  slug: influxdata-signout-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Sources API from InfluxData — 4 operation(s) for sources.
  name: InfluxData Sources API
  phrasing_intents:
  - id: PostSources
    intent: Create a data source
    question: How do I add a new data source for my Telegraf or InfluxDB instance?
  - id: GetSources
    intent: List data sources
    question: Which data sources are configured in my organization?
  - id: DeleteSourcesID
    intent: Delete a data source
    question: How do I remove a data source I no longer use?
  - id: PatchSourcesID
    intent: Update a data source
    question: How do I change the URL or token of an existing source?
  - id: GetSourcesID
    intent: Get a data source
    question: What type and URL does a particular source have?
  - id: GetSourcesIDHealth
    intent: Check a data source's health
    question: Is a given data source reachable and healthy?
  - id: GetSourcesIDBuckets
    intent: List buckets in a data source
    question: Which buckets exist in a particular source?
  phrasing_ops: 7
  slug: influxdata-sources-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The System information endpoints API from InfluxData — 17 operation(s) for system information endpoints.
  name: InfluxData System information endpoints API
  phrasing_intents:
  - id: GetPing
    intent: Check whether the InfluxDB instance is up
    question: Is my InfluxDB instance up and responding?
  - id: GetRoutes
    intent: List the top-level API routes
    question: Which top-level API routes does the InfluxDB instance expose?
  - id: GetResources
    intent: List all known resources
    question: What resources does the InfluxDB instance know about?
  - id: GetDebugPprofAllProfiles
    intent: Collect all runtime profiles
    question: Can I collect every Go runtime profile at once?
  - id: GetDebugPprofAllocs
    intent: Get the memory allocations profile
    question: How much memory has been allocated since the program started?
  - id: GetDebugPprofBlock
    intent: Get the block profile
    question: Which goroutines are blocked on synchronization primitives?
  - id: GetDebugPprofCmdline
    intent: Get the command line that started InfluxDB
    question: What command line was used to start the InfluxDB process?
  - id: GetDebugPprofGoroutine
    intent: Get the goroutines profile
    question: How many goroutines are running on the InfluxDB instance?
  phrasing_ops: 17
  slug: influxdata-system-information-endpoints-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: Process and analyze your data with [tasks](https://docs.influxdata.com/influxdb/cloud/reference/glossary/#task) in the InfluxDB task engine. Use the `/api/v2/tasks` endpoints to schedule and manage ta
  name: InfluxData Tasks API
  phrasing_intents:
  - id: GetTasksIDRuns
    intent: List a task's runs
    question: What runs has a scheduled task completed?
  - id: PostTasksIDRuns
    intent: Manually start a task run
    question: How do I kick off a scheduled task right now instead of waiting for its schedule?
  - id: GetTasksIDRunsID
    intent: Get a task run
    question: How do I see the details and logs of one specific task run?
  - id: DeleteTasksIDRunsID
    intent: Cancel a running task
    question: How do I stop a task that is currently running?
  - id: PostTasksIDRunsIDRetry
    intent: Retry a failed task run
    question: How do I retry a task run that failed?
  - id: GetTasksIDLogs
    intent: Get all logs for a task
    question: Where can I see every log message for a scheduled task?
  - id: GetTasksIDRunsIDLogs
    intent: Get logs for one task run
    question: How do I see the log events for a single task run?
  - id: GetTasksIDLabels
    intent: List labels on a task
    question: Which labels are attached to a task?
  phrasing_ops: 21
  slug: influxdata-tasks-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Telegraf Plugins API from InfluxData — 1 operation(s) for telegraf plugins.
  name: InfluxData Telegraf Plugins API
  phrasing_intents:
  - id: GetTelegrafPlugins
    intent: List Telegraf plugins
    question: Which input and output plugins does Telegraf support?
  phrasing_ops: 1
  slug: influxdata-telegraf-plugins-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Telegrafs API from InfluxData — 8 operation(s) for telegrafs.
  name: InfluxData Telegrafs API
  phrasing_intents:
  - id: GetTelegrafs
    intent: List Telegraf configurations
    question: Which Telegraf configurations are set up in my organization?
  - id: PostTelegrafs
    intent: Create a Telegraf configuration
    question: How do I create a new Telegraf config with plugins?
  - id: GetTelegrafsID
    intent: Get a Telegraf configuration
    question: What plugins and config does one Telegraf config contain?
  - id: PutTelegrafsID
    intent: Update a Telegraf configuration
    question: How do I change the plugins in an existing Telegraf config?
  - id: DeleteTelegrafsID
    intent: Delete a Telegraf configuration
    question: How do I delete a Telegraf configuration?
  - id: GetTelegrafsIDLabels
    intent: List labels on a Telegraf config
    question: Which labels are attached to a Telegraf configuration?
  - id: PostTelegrafsIDLabels
    intent: Add a label to a Telegraf config
    question: How do I tag a Telegraf configuration with a label?
  - id: DeleteTelegrafsIDLabelsID
    intent: Remove a label from a Telegraf config
    question: How do I untag a Telegraf configuration?
  phrasing_ops: 14
  slug: influxdata-telegrafs-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: Export and apply InfluxDB **templates**. Manage **stacks** of templated InfluxDB resources. InfluxDB templates are prepackaged configurations for resources. Use InfluxDB templates to configure a fresh
  name: InfluxData Templates API
  phrasing_intents:
  - id: ListStacks
    intent: List installed stacks
    question: Which stacks are installed in my organization?
  - id: CreateStack
    intent: Initialize a new stack
    question: How do I create a stack from template URLs?
  - id: ReadStack
    intent: Get a stack's details
    question: What resources does a particular stack contain?
  - id: UpdateStack
    intent: Update a stack's template URLs
    question: Can I change the template URLs on an existing stack?
  - id: DeleteStack
    intent: Delete a stack and its resources
    question: How do I remove a stack and everything it created?
  - id: UninstallStack
    intent: Uninstall a stack
    question: How do I uninstall a stack I no longer use?
  - id: ApplyTemplate
    intent: Apply a template to create or update a stack
    question: How do I install a template into an organization?
  - id: ExportTemplate
    intent: Export a template
    question: Can I export the resources of a stack as a template?
  phrasing_ops: 8
  slug: influxdata-templates-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Usage API from InfluxData — 1 operation(s) for usage.
  name: InfluxData Usage API
  phrasing_intents:
  - id: GetOrgUsageID
    intent: Get an organization's usage
    question: How much data did my organization write last month?
  phrasing_ops: 1
  slug: influxdata-usage-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: Retrieve specific users. InfluxDB Cloud lets you invite and collaborate with multiple users in your organization. To invite and remove users from your organization, use the InfluxDB Cloud user interfa
  name: InfluxData Users API
  phrasing_intents:
  - id: GetMe
    intent: Get the signed-in user
    question: Which user is my current session signed in as?
  - id: PutMePassword
    intent: Change my own password
    question: How do I change the password for the user I'm signed in as?
  - id: PostUsersIDPassword
    intent: Change a user's password
    question: How do I reset a user's password through the API?
  - id: PutUsersIDPassword
    intent: Set a user's password (POST)
    question: Can I set a user's password with a POST request?
  - id: GetUsers
    intent: List users
    question: Who are the users in my organization?
  - id: PostUsers
    intent: Create a user
    question: How do I create a new user account?
  - id: GetUsersID
    intent: Get a user
    question: What role and status does a specific user have?
  - id: PatchUsersID
    intent: Update a user
    question: Can I deactivate a user or change their role?
  phrasing_ops: 9
  slug: influxdata-users-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Variables API from InfluxData — 4 operation(s) for variables.
  name: InfluxData Variables API
  phrasing_intents:
  - id: GetVariablesIDLabels
    intent: List the labels on a variable
    question: Which labels are attached to a particular variable?
  - id: PostVariablesIDLabels
    intent: Attach a label to a variable
    question: How do I tag a variable with a label?
  - id: DeleteVariablesIDLabelsID
    intent: Remove a label from a variable
    question: How do I untag a variable by removing one label?
  - id: GetVariables
    intent: List all variables
    question: What variables exist in my organization?
  - id: PostVariables
    intent: Create a variable
    question: How do I define a new variable with a calculation?
  - id: GetVariablesID
    intent: Retrieve a variable
    question: What are the details of one variable?
  - id: DeleteVariablesID
    intent: Delete a variable
    question: How do I delete a variable I no longer use?
  - id: PatchVariablesID
    intent: Update a variable's arguments
    question: Can I change just the calculation arguments of an existing variable?
  phrasing_ops: 9
  slug: influxdata-variables-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Views API from InfluxData — 1 operation(s) for views.
  name: InfluxData Views API
  phrasing_intents:
  - id: GetDashboardsIDCellsIDView
    intent: Get a cell's view
    question: What does a cell's view contain?
  - id: PatchDashboardsIDCellsIDView
    intent: Update a cell's view
    question: How do I change the view of a cell?
  phrasing_ops: 2
  slug: influxdata-views-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: Write time series data to [buckets](https://docs.influxdata.com/influxdb/cloud/reference/glossary/#bucket).
  name: InfluxData Write API
  phrasing_intents:
  - id: PostWrite
    intent: Write line protocol data to a bucket
    question: How do I send line protocol data to InfluxDB?
  phrasing_ops: 1
  slug: influxdata-write-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Notification Rules API from InfluxData — 4 operation(s) for notification rules.
  name: InfluxData Notification Rules API
  phrasing_intents:
  - id: GetNotificationRules
    intent: List notification rules
    question: Which notification rules exist for a check?
  - id: CreateNotificationRule
    intent: Create a notification rule
    question: How do I create a notification rule?
  - id: GetNotificationRulesID
    intent: Get a notification rule
    question: What does a specific notification rule contain?
  - id: PutNotificationRulesID
    intent: Replace a notification rule
    question: How do I overwrite a notification rule entirely?
  - id: PatchNotificationRulesID
    intent: Update a notification rule
    question: Can I rename a notification rule?
  - id: DeleteNotificationRulesID
    intent: Delete a notification rule
    question: How do I delete a notification rule?
  - id: GetNotificationRulesIDLabels
    intent: List labels on a notification rule
    question: What labels are attached to a notification rule?
  - id: PostNotificationRuleIDLabels
    intent: Add a label to a notification rule
    question: How do I tag a notification rule with a label?
  phrasing_ops: 9
  slug: influxdata-notification-rules-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Remote Connections API from InfluxData — 2 operation(s) for remote connections.
  name: InfluxData Remote Connections API
  phrasing_intents:
  - id: GetRemoteConnections
    intent: List remote connections
    question: Which remote connections are registered in my organization?
  - id: PostRemoteConnection
    intent: Register a remote connection
    question: How do I register a remote connection to another InfluxDB instance?
  - id: GetRemoteConnectionByID
    intent: Get a remote connection
    question: What URL and token does a registered remote connection use?
  - id: PatchRemoteConnectionByID
    intent: Update a remote connection
    question: Can I change the URL or token of an existing remote connection?
  - id: DeleteRemoteConnectionByID
    intent: Delete a remote connection
    question: How do I remove a remote connection I no longer use?
  phrasing_ops: 5
  slug: influxdata-remote-connections-api
- baseURL: https://us-east-1-1.aws.cloud2.influxdata.com/api/v2
  baseurl_source: declared
  description: The Sign In API from InfluxData — 1 operation(s) for sign in.
  name: InfluxData Sign In API
  phrasing_intents:
  - id: PostSignin
    intent: Sign in with Basic auth and get a session
    question: How do I log in to InfluxDB with a username and password and get a session cookie?
  phrasing_ops: 1
  slug: influxdata-sign-in-api
artifact_total: 102
collections:
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Authorizations (API tokens) API
  slug: open-influxdata-authorizations-api-tokens-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Backup API
  slug: open-influxdata-backup-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Bucket Schemas API
  slug: open-influxdata-bucket-schemas-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Buckets API
  slug: open-influxdata-buckets-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Cells API
  slug: open-influxdata-cells-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Checks API
  slug: open-influxdata-checks-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Config API
  slug: open-influxdata-config-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Dashboards API
  slug: open-influxdata-dashboards-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Data I/O endpoints API
  slug: open-influxdata-data-i-o-endpoints-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) DBRPs API
  slug: open-influxdata-dbrps-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Debug API
  slug: open-influxdata-debug-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Delete API
  slug: open-influxdata-delete-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Health API
  slug: open-influxdata-health-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Labels API
  slug: open-influxdata-labels-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Limits API
  slug: open-influxdata-limits-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Metrics API
  slug: open-influxdata-metrics-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) NotificationEndpoints API
  slug: open-influxdata-notificationendpoints-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) NotificationRules API
  slug: open-influxdata-notificationrules-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Organizations API
  slug: open-influxdata-organizations-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Ping API
  slug: open-influxdata-ping-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Query API
  slug: open-influxdata-query-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Ready API
  slug: open-influxdata-ready-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) RemoteConnections API
  slug: open-influxdata-remoteconnections-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Replications API
  slug: open-influxdata-replications-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Resources API
  slug: open-influxdata-resources-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Restore API
  slug: open-influxdata-restore-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Routes API
  slug: open-influxdata-routes-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Rules API
  slug: open-influxdata-rules-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Scraper Targets API
  slug: open-influxdata-scraper-targets-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Secrets API
  slug: open-influxdata-secrets-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Security and access endpoints API
  slug: open-influxdata-security-and-access-endpoints-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Setup API
  slug: open-influxdata-setup-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Signin API
  slug: open-influxdata-signin-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Signout API
  slug: open-influxdata-signout-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Sources API
  slug: open-influxdata-sources-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) System information endpoints API
  slug: open-influxdata-system-information-endpoints-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Tasks API
  slug: open-influxdata-tasks-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Telegraf Plugins API
  slug: open-influxdata-telegraf-plugins-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Telegrafs API
  slug: open-influxdata-telegrafs-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Templates API
  slug: open-influxdata-templates-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Usage API
  slug: open-influxdata-usage-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Users API
  slug: open-influxdata-users-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Variables API
  slug: open-influxdata-variables-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Views API
  slug: open-influxdata-views-api
- collection_type: open
  name: InfluxDB Cloud API Service Authorizations (API tokens) Authorizations (API tokens) Write API
  slug: open-influxdata-write-api
common:
- group: commercial
  href: https://artifacts.apis.io/influxdata/plans/influxdata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/influxdata-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/influxdata/capabilities/influxdata-capability-edges.yml
  title: InfluxData Business Capability Map
  type: CapabilityMap
  url: capabilities/influxdata-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/influxdata/overlays/influxdata-cloud-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/influxdata-cloud-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/influxdata/security/influxdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/influxdata-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/influxdata/agentic-access/influxdata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/influxdata-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/influxdata/authentication/influxdata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/influxdata-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.influxdata.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.influxdata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.influxdata.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.influxdata.com/influxdb/cloud/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.influxdata.com/influxdb/cloud/get-started/
- group: operate
  title: ''
  type: Support
  url: https://support.influxdata.com/s/
- group: operate
  title: ''
  type: HelpCenter
  url: https://community.influxdata.com/
- group: company
  title: ''
  type: Blog
  url: https://www.influxdata.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/influxdata
- group: commercial
  title: ''
  type: Pricing
  url: https://www.influxdata.com/influxdb-pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.influxdata.com/influxdb-signup/
- group: start
  title: ''
  type: Login
  url: https://cloud2.influxdata.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.influxdata.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.influxdata.com/legal/privacy-policy/
- group: build
  href: https://artifacts.apis.io/influxdata/packages/influxdata-packages.yml
  title: ''
  type: Packages
  url: packages/influxdata-packages.yml
- group: build
  href: https://artifacts.apis.io/influxdata/packages/influxdata-packages.yml
  title: ''
  type: SDKs
  url: packages/influxdata-packages.yml
- group: build
  href: https://artifacts.apis.io/influxdata/cli/influxdata-cli.yml
  title: ''
  type: CLI
  url: cli/influxdata-cli.yml
- group: agent
  href: https://artifacts.apis.io/influxdata/mcp/influxdata-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/influxdata-mcp.yml
- group: agent
  href: https://artifacts.apis.io/influxdata/llms/influxdata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/influxdata-llms.txt
- group: design
  href: https://artifacts.apis.io/influxdata/conformance/influxdata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/influxdata-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.influxdata.com/security/
- group: design
  href: https://artifacts.apis.io/influxdata/errors/influxdata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/influxdata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/influxdata/lifecycle/influxdata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/influxdata-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.influxdata.com/
- group: design
  href: https://artifacts.apis.io/influxdata/conventions/influxdata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/influxdata-conventions.yml
- group: operate
  href: https://artifacts.apis.io/influxdata/changelog/influxdata-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/influxdata-changelog.yml
- group: design
  href: https://artifacts.apis.io/influxdata/data-model/influxdata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/influxdata-data-model.yml
- group: design
  href: https://artifacts.apis.io/influxdata/components/influxdata-components.yml
  title: ''
  type: Components
  url: components/influxdata-components.yml
- group: agent
  href: https://artifacts.apis.io/influxdata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/influxdata/security/influxdata-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/influxdata-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.influxdata.com/how-to-report-security-vulnerabilities/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.influxdata.com/security/
- group: commercial
  href: https://artifacts.apis.io/influxdata/terms/influxdata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/influxdata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/influxdata/privacy/influxdata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/influxdata-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/influxdata/compliance/influxdata-compliance.yml
  title: ''
  type: Attestations
  url: compliance/influxdata-compliance.yml
- group: other
  href: https://artifacts.apis.io/influxdata/eligibility/influxdata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/influxdata-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/influxdata/data-license/influxdata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/influxdata-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/influxdata/influxdb3-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/influxdata/docs-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/influxdata/influxdb3_mcp_server
created: '2026-07-17'
description: InfluxData is the company behind InfluxDB, the leading open source time series database purpose-built for real-time analytics, monitoring, IoT and sensor data, application metrics, and observability workloads. InfluxDB ingests millions of data points per second and ships as open source (InfluxDB OSS), a fully managed multi-cloud service (InfluxDB Cloud), and dedicated/clustered offerings. The platform exposes a REST /api/v2 HTTP API for writing line-protocol data, querying with Flux and InfluxQL/SQL, and managing buckets, organizations, tasks, API tokens, and dashboards, alongside official client libraries, the influx CLI, and the Telegraf collection agent.
finops:
- has_sources: true
  method: derived
  name: InfluxData Finops
  primary_unit: mb written
  service_category: ''
  slug: influxdata-finops
  template: false
image: https://github.com/influxdata.png
layout: provider
modified: '2026-07-19'
name: InfluxData
nav: Providers
network: true
overview: 'InfluxData publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Authorizations (API tokens) API, Backup API, Bucket Schemas API, and 42 more. Tagged areas include Time Series Database, Database, Monitoring, Observability, and IoT.


  The InfluxData catalog on APIs.io includes 1 Spectral governance ruleset.


  InfluxData''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 39 more developer resources.'
plans:
- name: InfluxData Plans Pricing
  plan_count: 9
  slug: influxdata-plans-pricing
- name: InfluxData Price Estimates
  plan_count: 0
  slug: influxdata-price-estimates
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: InfluxData API Rules
  rule_count: 58
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 15
  slug: influxdata-rules
score:
  band: strong
  composite: 64.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.81
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 18.2
    contract_quality: 52.8
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 64.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 45
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/influxdata/influxdata-2026-07-25T222417.png
security:
- kind: authentication
  name: InfluxData Authentication
  slug: influxdata-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: InfluxData Domain Security
  slug: influxdata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: InfluxData Vulnerability Disclosure
  slug: influxdata-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: InfluxData Trust Center
  slug: influxdata-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001, ISO/IEC 27018
skill_count: 3
skills:
- name: Create and manage API tokens
  slug: influxdata-manage-tokens
  url: https://artifacts.apis.io/influxdata/skills/influxdata-manage-tokens.md
- name: Query InfluxDB with Flux
  slug: influxdata-query-flux
  url: https://artifacts.apis.io/influxdata/skills/influxdata-query-flux.md
- name: Write time series data to InfluxDB
  slug: influxdata-write-time-series
  url: https://artifacts.apis.io/influxdata/skills/influxdata-write-time-series.md
slug: influxdata
tags:
- Time Series Database
- Database
- Monitoring
- Observability
- IoT
- Metrics
- Analytics
- DevOps
- Real-Time Data
- InfluxDB
- Telegraf
- Company
website: https://www.influxdata.com/
---
