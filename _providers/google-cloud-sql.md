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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 59
  human_in_the_loop: 5
  name: Google Cloud SQL Agentic Access
  operation_count: 85
  slug: google-cloud-sql-agentic-access
  summary_line: 85 operations · 59 acting · 5 human-in-the-loop
api_count: 4
apis:
- baseURL: https://sqladmin.googleapis.com/v1
  baseurl_source: declared
  description: Operations on databases within instances
  name: Google Cloud SQL Databases API
  phrasing_intents:
  - id: sql.databases.insert
    intent: Create a database in a Cloud SQL instance
    question: How do I create a new database in a Cloud SQL instance?
  - id: sql.databases.list
    intent: List databases in a Cloud SQL instance
    question: Which databases exist in my Cloud SQL instance?
  - id: sql.databases.get
    intent: Get a Cloud SQL database
    question: What character set and collation does a specific database have?
  - id: sql.databases.delete
    intent: Delete a Cloud SQL database
    question: How do I drop a database from a Cloud SQL instance?
  - id: sql.databases.update
    intent: Replace a Cloud SQL database
    question: How do I overwrite a database's character set and collation?
  - id: sql.databases.patch
    intent: Change a Cloud SQL database's collation
    question: Can I change just the collation of a database without replacing it?
  phrasing_ops: 6
  slug: google-cloud-sql-databases-api
- baseURL: https://sqladmin.googleapis.com/v1
  baseurl_source: declared
  description: Operations on Cloud SQL instances
  name: Google Cloud SQL Instances API
  phrasing_intents:
  - id: sql.instances.ListEntraIdCertificates
    intent: List Entra ID certificates for an instance
    question: Which Entra ID certificates are issued for my Cloud SQL instance?
  - id: sql.instances.promoteReplica
    intent: Promote a read replica to a primary
    question: How do I promote a read replica to a primary instance?
  - id: sql.instances.reencrypt
    intent: Reencrypt a CMEK instance with the latest key version
    question: How do I reencrypt a CMEK-protected instance with the newest key version?
  - id: sql.instances.ListServerCertificates
    intent: List a Cloud SQL instance's server certificates
    question: Which server certificates and certificate authorities are configured on my Cloud SQL instance?
  - id: sql.instances.pointInTimeRestore
    intent: Point-in-time restore for a DR-managed instance
    question: How do I restore a Cloud SQL instance to a point in time using Backup and Disaster Recovery?
  - id: sql.instances.rotateServerCa
    intent: Rotate the server certificate signed by the CA
    question: How do I rotate the server certificate to one signed by the Certificate Authority?
  - id: sql.instances.executeSql
    intent: Run SQL statements on a Cloud SQL instance
    question: How do I run SQL statements on a Cloud SQL instance?
  - id: sql.instances.list
    intent: List Cloud SQL instances in a project
    question: Which Cloud SQL instances exist in my project?
  phrasing_ops: 35
  slug: google-cloud-sql-instances-api
- baseURL: https://sqladmin.googleapis.com/v1
  baseurl_source: declared
  description: Operations on database users
  name: Google Cloud SQL Users API
  phrasing_intents:
  - id: sql.users.update
    intent: Update a Cloud SQL user
    question: How do I change a user's password on a Cloud SQL instance?
  - id: sql.users.insert
    intent: Create a user in a Cloud SQL instance
    question: How do I add a new database user to a Cloud SQL instance?
  - id: sql.users.delete
    intent: Delete a user from a Cloud SQL instance
    question: How do I remove a user from a Cloud SQL instance?
  - id: sql.users.list
    intent: List users in a Cloud SQL instance
    question: Which database users exist on my Cloud SQL instance?
  - id: sql.users.get
    intent: Get a Cloud SQL user
    question: What host and roles does a specific user have on my instance?
  phrasing_ops: 5
  slug: google-cloud-sql-users-api
- baseURL: https://sqladmin.googleapis.com
  baseurl_source: declared
  description: The Cloud Sql Backups API from Google Cloud SQL — 2 operation(s) for cloud sql backups.
  name: Google Cloud SQL Cloud Sql Backups API
  phrasing_intents:
  - id: sql.Backups.UpdateBackup
    intent: Update a backup's retention
    question: Can I change how long a backup is kept?
  - id: sql.Backups.DeleteBackup
    intent: Delete a backup
    question: How do I delete an old backup?
  - id: sql.Backups.GetBackup
    intent: Get a backup
    question: What details are stored about a Cloud SQL backup?
  - id: sql.Backups.CreateBackup
    intent: Create an on-demand backup
    question: How do I take a one-off backup of an instance?
  - id: sql.Backups.ListBackups
    intent: List backups
    question: Which backups exist in my project?
  phrasing_ops: 5
  slug: google-cloud-sql-backups-api
- baseURL: https://sqladmin.googleapis.com
  baseurl_source: declared
  description: The Cloud Sql Connect API from Google Cloud SQL — 3 operation(s) for cloud sql connect.
  name: Google Cloud SQL Cloud Sql Connect API
  phrasing_intents:
  - id: sql.connect.get
    intent: Get connect settings for an instance
    question: How do I get the connect settings for a Cloud SQL instance?
  - id: sql.connect.resolve
    intent: Resolve connect settings from a DNS name
    question: Can I look up connect settings using an instance's DNS name?
  - id: sql.connect.generateEphemeral
    intent: Generate an ephemeral certificate for connect
    question: How do I generate a short-lived certificate to connect to a Cloud SQL instance?
  phrasing_ops: 3
  slug: google-cloud-sql-connect-api
- baseURL: https://sqladmin.googleapis.com
  baseurl_source: declared
  description: The Cloud Sql Flags API from Google Cloud SQL — 1 operation(s) for cloud sql flags.
  name: Google Cloud SQL Cloud Sql Flags API
  phrasing_intents:
  - id: sql.flags.list
    intent: List database flags for Cloud SQL
    question: Which database flags can I set on a Cloud SQL instance?
  phrasing_ops: 1
  slug: google-cloud-sql-flags-api
- baseURL: https://sqladmin.googleapis.com
  baseurl_source: declared
  description: The Cloud Sql Operations API from Google Cloud SQL — 3 operation(s) for cloud sql operations.
  name: Google Cloud SQL Cloud Sql Operations API
  phrasing_intents:
  - id: sql.operations.cancel
    intent: Cancel a Cloud SQL instance operation
    question: How do I cancel an operation that is still running on my Cloud SQL instance?
  - id: sql.operations.get
    intent: Get a Cloud SQL instance operation
    question: Has a particular Cloud SQL instance operation finished?
  - id: sql.operations.list
    intent: List operations on a Cloud SQL instance
    question: Which operations have been performed on my Cloud SQL instance?
  phrasing_ops: 3
  slug: google-cloud-sql-operations-api
- baseURL: https://sqladmin.googleapis.com
  baseurl_source: declared
  description: The Cloud Sql Projects API from Google Cloud SQL — 7 operation(s) for cloud sql projects.
  name: Google Cloud SQL Cloud Sql Projects API
  phrasing_intents:
  - id: sql.projects.instances.rescheduleMaintenance
    intent: Reschedule an instance's maintenance window
    question: Can I move my Cloud SQL instance's maintenance window to a different time?
  - id: sql.projects.instances.resetReplicaSize
    intent: Reset a replica's replica size
    question: How do I make a read replica's replica size match the primary's disk size?
  - id: sql.projects.instances.startExternalSync
    intent: Start an external sync to a Cloud SQL instance
    question: How do I start migrating a MySQL instance into Cloud SQL as an external sync?
  - id: sql.projects.instances.getLatestRecoveryTime
    intent: Get the latest recovery time for an instance
    question: When is the latest point I can recover my Cloud SQL instance to?
  - id: sql.projects.instances.getDiskShrinkConfig
    intent: Get a disk shrink configuration
    question: What disk shrink configuration does a Cloud SQL instance have?
  - id: sql.projects.instances.performDiskShrink
    intent: Perform a disk shrink on a primary instance
    question: How do I shrink the disk of a Cloud SQL primary instance?
  - id: sql.projects.instances.verifyExternalSyncSettings
    intent: Verify external sync settings
    question: How do I check that external sync settings are correct before starting the sync?
  phrasing_ops: 7
  slug: google-cloud-sql-projects-api
- baseURL: https://sqladmin.googleapis.com
  baseurl_source: declared
  description: The Cloud Sql Tiers API from Google Cloud SQL — 1 operation(s) for cloud sql tiers.
  name: Google Cloud SQL Cloud Sql Tiers API
  phrasing_intents:
  - id: sql.tiers.list
    intent: List Cloud SQL machine tiers
    question: Which machine types can I use for Cloud SQL instances?
  phrasing_ops: 1
  slug: google-cloud-sql-tiers-api
- baseURL: https://sqladmin.googleapis.com
  baseurl_source: declared
  description: The BackupRuns API from Google Cloud SQL — 2 operation(s) for backupruns.
  name: Google Cloud SQL Backup Runs API
  phrasing_intents:
  - id: sql.backupRuns.get
    intent: Get a backup run
    question: What state is a specific backup run in?
  - id: sql.backupRuns.delete
    intent: Delete a backup run
    question: How do I delete a backup run so it can't be restored?
  - id: sql.backupRuns.insert
    intent: Take an on-demand backup
    question: How do I force a backup of my instance right now?
  - id: sql.backupRuns.list
    intent: List backup runs
    question: What backups have been taken on my instance?
  phrasing_ops: 4
  slug: google-cloud-sql-backupruns-api
- baseURL: https://sqladmin.googleapis.com
  baseurl_source: declared
  description: The BlueGreenDeployments API from Google Cloud SQL — 3 operation(s) for bluegreendeployments.
  name: Google Cloud SQL Blue Green Deployments API
  phrasing_intents:
  - id: sql.blueGreenDeployments.create
    intent: Create a blue-green deployment
    question: How do I set up a blue-green deployment to promote a green instance?
  - id: sql.blueGreenDeployments.list
    intent: List blue-green deployments
    question: Which blue-green deployments exist in my Cloud SQL project?
  - id: sql.blueGreenDeployments.delete
    intent: Delete a blue-green deployment
    question: How do I remove a blue-green deployment?
  - id: sql.blueGreenDeployments.get
    intent: Get a blue-green deployment
    question: What state is a particular blue-green deployment in?
  - id: sql.blueGreenDeployments.switchover
    intent: Switch over to the green instance
    question: How do I promote the green instance in a blue-green deployment?
  phrasing_ops: 5
  slug: google-cloud-sql-bluegreendeployments-api
- baseURL: https://sqladmin.googleapis.com
  baseurl_source: declared
  description: The SslCerts API from Google Cloud SQL — 3 operation(s) for sslcerts.
  name: Google Cloud SQL Ssl Certs API
  phrasing_intents:
  - id: sql.sslCerts.createEphemeral
    intent: Generate an ephemeral SSL certificate
    question: How do I get a short-lived certificate to authenticate a client against Cloud SQL?
  - id: sql.sslCerts.get
    intent: Get an SSL certificate
    question: How do I fetch one SSL certificate for an instance?
  - id: sql.sslCerts.delete
    intent: Delete an SSL certificate
    question: How do I remove an SSL certificate from an instance?
  - id: sql.sslCerts.list
    intent: List SSL certificates for an instance
    question: Which SSL certificates are installed on my Cloud SQL instance?
  - id: sql.sslCerts.insert
    intent: Create an SSL certificate
    question: How do I create a new SSL certificate for client authentication?
  phrasing_ops: 5
  slug: google-cloud-sql-sslcerts-api
- baseURL: https://sqladmin.googleapis.com
  baseurl_source: declared
  description: The WorkloadCaptures API from Google Cloud SQL — 5 operation(s) for workloadcaptures.
  name: Google Cloud SQL Workload Captures API
  phrasing_intents:
  - id: sql.workloadCaptures.start
    intent: Start capturing SQL queries on an instance
    question: How do I capture the SQL queries and transactions running on my Cloud SQL instance?
  - id: sql.workloadCaptures.list
    intent: List captured workloads on an instance
    question: Which captured workloads exist for my Cloud SQL instance?
  - id: sql.workloadCaptures.stop
    intent: Stop capturing SQL queries on an instance
    question: How do I stop recording SQL queries on my Cloud SQL instance?
  - id: sql.workloadCaptures.startReplay
    intent: Start replaying a captured workload
    question: How do I replay a captured workload on a separate instance?
  - id: sql.workloadCaptures.stopReplay
    intent: Stop a running workload replay
    question: How do I stop a workload replay that is currently running?
  phrasing_ops: 5
  slug: google-cloud-sql-workloadcaptures-api
artifact_total: 65
collections:
- collection_type: postman
  name: Google Cloud SQL Admin BackupRuns API
  slug: postman-google-cloud-sql-backupruns-api
- collection_type: postman
  name: Google Cloud SQL Admin BackupRuns Databases API
  slug: postman-google-cloud-sql-databases-api
- collection_type: postman
  name: Google Cloud SQL Admin BackupRuns Instances API
  slug: postman-google-cloud-sql-instances-api
- collection_type: postman
  name: Google Cloud SQL Admin BackupRuns Users API
  slug: postman-google-cloud-sql-users-api
- collection_type: open
  name: Google Cloud SQL Admin API
  slug: open-cloud-sql
- collection_type: open
  name: Google Cloud SQL Admin BackupRuns API
  slug: open-google-cloud-sql-backupruns-api
- collection_type: open
  name: Google Cloud SQL Admin BackupRuns Databases API
  slug: open-google-cloud-sql-databases-api
- collection_type: open
  name: Google Cloud SQL Admin BackupRuns Instances API
  slug: open-google-cloud-sql-instances-api
- collection_type: open
  name: Google Cloud SQL Admin BackupRuns Users API
  slug: open-google-cloud-sql-users-api
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-sql/rules/google-cloud-sql-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-sql-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-sql/rules/google-cloud-sql-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-sql-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-sql/vocabulary/google-cloud-sql-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-sql-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-sql/data-model/google-cloud-sql-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-sql-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-sql/cli/google-cloud-sql-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-sql-cli.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-sql/errors/google-cloud-sql-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-sql-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-sql/conformance/google-cloud-sql-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-sql-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-sql/llms/google-cloud-sql-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-sql-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-sql/mcp/google-cloud-sql-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-cloud-sql-mcp.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-sql/well-known/google-cloud-sql-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-sql-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-sql/hosts/google-cloud-sql-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-sql-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-sql/packages/google-cloud-sql-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-sql-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-sql/packages/google-cloud-sql-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-sql-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S2117149062:1794451868887325
- group: commercial
  href: https://artifacts.apis.io/google-cloud-sql/plans/google-cloud-sql-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-sql-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-sql/rate-limits/google-cloud-sql-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-sql-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-sql/finops/google-cloud-sql-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-sql-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-sql/capabilities/google-cloud-sql-capability-edges.yml
  title: Google Cloud SQL Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-sql-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/sql
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-sql/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-sql/agentic-access/google-cloud-sql-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-sql-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-sql/security/google-cloud-sql-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-sql-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-sql/security/google-cloud-sql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-sql-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-sql/authentication/google-cloud-sql-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-sql-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-sql/scopes/google-cloud-sql-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-sql-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/sql
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/sql/docs/mysql/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/sql/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/sql/docs/mysql/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/sql/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/sql/docs/mysql/support
- group: design
  href: https://artifacts.apis.io/google-cloud-sql/json-ld/google-cloud-sql-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-sql-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://cloud.google.com/sql/docs/mysql/release-notes
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/feeds/cloud-sql-release-notes.xml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-sql/terms/google-cloud-sql-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-sql-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-sql/eligibility/google-cloud-sql-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-sql-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-sql/data-license/google-cloud-sql-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-sql-data-license.yml
created: '2026-03-13'
description: Google Cloud SQL is a fully managed relational database service that supports MySQL, PostgreSQL, and SQL Server. It handles routine database tasks such as provisioning, replication, backups, and failover, allowing developers to focus on application development. Cloud SQL provides high availability, automatic storage scaling, and integrated security features.
finops:
- has_sources: true
  method: derived
  name: Google Cloud SQL Finops
  primary_unit: vcpu hour
  service_category: ''
  slug: google-cloud-sql-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-sql.png
json_schemas:
- name: BackupRun
  property_count: 19
  slug: google-cloud-sql-backup-run
- name: BackupRunsListResponse
  property_count: 3
  slug: google-cloud-sql-backup-runs-list-response
- name: Backup
  property_count: 23
  slug: google-cloud-sql-backup
- name: BlueGreenDeployment
  property_count: 10
  slug: google-cloud-sql-blue-green-deployment
- name: ConnectSettings
  property_count: 15
  slug: google-cloud-sql-connect-settings
- name: Empty
  property_count: 0
  slug: google-cloud-sql-empty
- name: FlagsListResponse
  property_count: 2
  slug: google-cloud-sql-flags-list-response
- name: GenerateEphemeralCertRequest
  property_count: 4
  slug: google-cloud-sql-generate-ephemeral-cert-request
- name: GenerateEphemeralCertResponse
  property_count: 1
  slug: google-cloud-sql-generate-ephemeral-cert-response
- name: ListBackupsResponse
  property_count: 3
  slug: google-cloud-sql-list-backups-response
- name: ListBlueGreenDeploymentsResponse
  property_count: 2
  slug: google-cloud-sql-list-blue-green-deployments-response
- name: Operation
  property_count: 24
  slug: google-cloud-sql-operation
- name: OperationsListResponse
  property_count: 3
  slug: google-cloud-sql-operations-list-response
- name: SqlInstancesGetDiskShrinkConfigResponse
  property_count: 3
  slug: google-cloud-sql-sql-instances-get-disk-shrink-config-response
- name: SqlInstancesGetLatestRecoveryTimeResponse
  property_count: 3
  slug: google-cloud-sql-sql-instances-get-latest-recovery-time-response
- name: SqlInstancesStartExternalSyncRequest
  property_count: 7
  slug: google-cloud-sql-sql-instances-start-external-sync-request
- name: SqlInstancesVerifyExternalSyncSettingsRequest
  property_count: 8
  slug: google-cloud-sql-sql-instances-verify-external-sync-settings-request
- name: SqlInstancesVerifyExternalSyncSettingsResponse
  property_count: 3
  slug: google-cloud-sql-sql-instances-verify-external-sync-settings-response
- name: SslCert
  property_count: 9
  slug: google-cloud-sql-ssl-cert
- name: SslCertsCreateEphemeralRequest
  property_count: 2
  slug: google-cloud-sql-ssl-certs-create-ephemeral-request
- name: SslCertsInsertRequest
  property_count: 1
  slug: google-cloud-sql-ssl-certs-insert-request
- name: SslCertsInsertResponse
  property_count: 4
  slug: google-cloud-sql-ssl-certs-insert-response
- name: SslCertsListResponse
  property_count: 2
  slug: google-cloud-sql-ssl-certs-list-response
- name: SwitchoverBlueGreenDeploymentRequest
  property_count: 0
  slug: google-cloud-sql-switchover-blue-green-deployment-request
- name: TiersListResponse
  property_count: 2
  slug: google-cloud-sql-tiers-list-response
- name: WorkloadCapturesListResponse
  property_count: 2
  slug: google-cloud-sql-workload-captures-list-response
- name: WorkloadCapturesStartReplayRequest
  property_count: 1
  slug: google-cloud-sql-workload-captures-start-replay-request
- name: WorkloadCapturesStartRequest
  property_count: 1
  slug: google-cloud-sql-workload-captures-start-request
- name: WorkloadCapturesStopReplayRequest
  property_count: 1
  slug: google-cloud-sql-workload-captures-stop-replay-request
- name: WorkloadCapturesStopRequest
  property_count: 1
  slug: google-cloud-sql-workload-captures-stop-request
- name: Google Cloud SQL Database Instance
  property_count: 13
  slug: instance
jsonld:
- class_count: 17
  name: Google Cloud Sql Context
  property_count: 0
  slug: google-cloud-sql-context
layout: provider
mcp_servers:
- description: Remote MCP server at sqladmin.googleapis.com requiring OAuth; 13 tools listed.
  name: Google Cloud SQL remote MCP server
  slug: google-cloud-sql-remote-mcp-server
modified: '2026-05-19'
name: Google Cloud SQL
nav: Providers
network: true
overview: 'Google Cloud SQL publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Databases API, Instances API, Users API, and 10 more. Tagged areas include Database, Google Cloud, MySQL, PostgreSQL, and Relational.


  The Google Cloud SQL catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud SQL''s developer surface includes CLI, sandbox, authentication, developer portal, getting-started guide, documentation, pricing, and 37 more developer resources.'
plans:
- name: Google Cloud SQL Plans Pricing
  plan_count: 18
  slug: google-cloud-sql-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Google Cloud SQL Rate Limits
  slug: google-cloud-sql-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud SQL — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-sql-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Google Cloud SQL API Rules
  rule_count: 66
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 8
  slug: google-cloud-sql-rules
scopes:
- name: Google Cloud SQL Scopes
  scope_count: 2
  slug: google-cloud-sql-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 66.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.63
  coverage:
    artifact_dirs: 43
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 76.7
    developer_ergonomics: 73.3
    discoverability: 80.0
    operational_transparency: 50.0
  previous_composite: 70.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/google-cloud-sql/google-cloud-sql-2026-06-20T182138.png
security:
- kind: authentication
  name: Google Cloud SQL Authentication
  slug: google-cloud-sql-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud SQL Domain Security
  slug: google-cloud-sql-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud SQL Vulnerability Disclosure
  slug: google-cloud-sql-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-sql
tags:
- Database
- Google Cloud
- MySQL
- PostgreSQL
- Relational
- SQL
website: https://cloud.google.com/sql
---
