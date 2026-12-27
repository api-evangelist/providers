---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 67
  human_in_the_loop: 4
  name: dbmigratepro-com Agentic Access
  operation_count: 109
  slug: dbmigratepro-com-agentic-access
  summary_line: 109 operations · 67 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The Activity API from dbmigratepro-com — 1 operation(s) for activity.
  name: dbmigratepro-com Activity API
  phrasing_intents:
  - id: getActivity
    intent: Read the acting team's audit log
    question: Who changed what on my team recently?
  phrasing_ops: 1
  slug: dbmigratepro-com-activity-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The AI API from dbmigratepro-com — 3 operation(s) for ai.
  name: dbmigratepro-com AI API
  phrasing_intents:
  - id: postAiBackupAgent
    intent: Control backups and restores with natural language
    question: Can I ask the AI to back up my database and restore it later?
  - id: postAiMigrationAgent
    intent: Control migrations with natural language
    question: Can I tell the AI to migrate my database to a new provider?
  - id: postAiReplicaAgent
    intent: Control replica creation with natural language
    question: Can I ask the AI to create a replica of my database?
  phrasing_ops: 3
  slug: dbmigratepro-com-ai-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The Backup Runs API from dbmigratepro-com — 2 operation(s) for backup runs.
  name: dbmigratepro-com Backup Runs API
  phrasing_intents:
  - id: getBackupRuns
    intent: List recent backup runs
    question: What backup runs has my team done recently?
  - id: getBackupRunsBackupRun
    intent: Get one backup run
    question: How do I check the status and size of a single backup run?
  phrasing_ops: 2
  slug: dbmigratepro-com-backup-runs-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The Backups API from dbmigratepro-com — 5 operation(s) for backups.
  name: dbmigratepro-com Backups API
  phrasing_intents:
  - id: postBackups
    intent: Create a backup schedule
    question: How do I back up a database on a schedule?
  - id: getBackups
    intent: List backup schedules
    question: Which backup schedules are set up for my team?
  - id: getBackupsBackup
    intent: Get one backup schedule
    question: What frequency and retention does a specific backup schedule use?
  - id: putBackupsBackup
    intent: Replace a backup schedule
    question: How do I overwrite a backup schedule's settings?
  - id: patchBackupsBackup
    intent: Patch a backup schedule
    question: Can I turn off a backup schedule without deleting it?
  - id: deleteBackupsBackup
    intent: Delete a backup schedule and its stored objects
    question: What happens to the stored backups when I delete a schedule?
  - id: postBackupsBackupRun
    intent: Run a backup now
    question: Can I trigger a backup immediately instead of waiting for the schedule?
  - id: getBackupsBackupRuns
    intent: List a backup schedule's run history
    question: Did my scheduled backups run successfully?
  phrasing_ops: 11
  slug: dbmigratepro-com-backups-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The Connections API from dbmigratepro-com — 1 operation(s) for connections.
  name: dbmigratepro-com Connections API
  phrasing_intents:
  - id: postConnectionsTest
    intent: Test a database connection URL
    question: Can I check that a database connection string actually works before saving it?
  phrasing_ops: 1
  slug: dbmigratepro-com-connections-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Egress Ips API from dbmigratepro-com — 1 operation(s) for egress ips.
  name: dbmigratepro-com Egress Ips API
  phrasing_intents:
  - id: getEgressIps
    intent: List egress IPs
    question: Which IP addresses does my data leave from?
  phrasing_ops: 1
  slug: dbmigratepro-com-egress-ips-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The Estimates API from dbmigratepro-com — 1 operation(s) for estimates.
  name: dbmigratepro-com Estimates API
  phrasing_intents:
  - id: postEstimates
    intent: Measure a source database and quote a migration price
    question: How much would it cost to migrate my source database to a target platform?
  phrasing_ops: 1
  slug: dbmigratepro-com-estimates-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The Migrations API from dbmigratepro-com — 11 operation(s) for migrations.
  name: dbmigratepro-com Migrations API
  phrasing_intents:
  - id: getMigrations
    intent: List migrations
    question: Which database migrations are running on my team?
  - id: postMigrations
    intent: Create a migration
    question: How do I start a migration from a source database to a target?
  - id: postMigrationsD1ImportPresign
    intent: Get a presigned URL for a D1 import
    question: How do I upload a D1 backup to DBMigratePro?
  - id: postMigrationsPreflight
    intent: Pre-flight a source-to-target migration
    question: Can I check reachability and engines before starting a migration?
  - id: postMigrationsSelfHosted
    intent: Post a self-hosted migration
    question: How do I post a migration I'm running on my own servers?
  - id: getMigrationsMigration
    intent: Get one migration's status and logs
    question: What is the status of a specific migration?
  - id: putMigrationsMigration
    intent: Update a migration
    question: Can I change the source or target URL of an existing migration?
  - id: deleteMigrationsMigration
    intent: Delete a migration
    question: Can I delete a migration I no longer need?
  phrasing_ops: 17
  slug: dbmigratepro-com-migrations-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The Payments API from dbmigratepro-com — 1 operation(s) for payments.
  name: dbmigratepro-com Payments API
  phrasing_intents:
  - id: postPaymentsVerifySession
    intent: Verify a payment session
    question: How do I confirm a payment session is valid before charging?
  phrasing_ops: 1
  slug: dbmigratepro-com-payments-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The Provider Connections API from dbmigratepro-com — 3 operation(s) for provider connections.
  name: dbmigratepro-com Provider Connections API
  phrasing_intents:
  - id: getProviderConnections
    intent: List connected cloud provider accounts
    question: Which cloud provider accounts are connected to my DBMigratePro account?
  - id: postProviderConnections
    intent: Connect a cloud provider account
    question: How do I connect my AWS or GCP account so I can provision databases?
  - id: deleteProviderConnectionsProviderConnection
    intent: Disconnect a cloud provider account
    question: How do I disconnect a cloud provider account I no longer use?
  - id: postProviderConnectionsProviderConnectionProvision
    intent: Provision a target database
    question: How do I provision a target database in my own provider account?
  phrasing_ops: 4
  slug: dbmigratepro-com-provider-connections-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The Providers API from dbmigratepro-com — 1 operation(s) for providers.
  name: dbmigratepro-com Providers API
  phrasing_intents:
  - id: getProviders
    intent: List cloud providers for databases
    question: Which cloud providers can I provision databases from?
  phrasing_ops: 1
  slug: dbmigratepro-com-providers-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Public API from dbmigratepro-com — 5 operation(s) for public.
  name: dbmigratepro-com Public API
  phrasing_intents:
  - id: getDocs
    intent: Browse the public documentation
    question: Where is the product documentation hosted?
  - id: getDocsSlug
    intent: Read one documentation page
    question: How do I read a single docs page as rendered HTML?
  - id: getFeatures
    intent: Check which product features are enabled
    question: Which product features are turned on for my account?
  - id: getPricing
    intent: See current published rates
    question: What are the current published rates?
  - id: getPricingAccount
    intent: See my team's plan and usage
    question: Which plan is my acting team on?
  phrasing_ops: 5
  slug: dbmigratepro-com-public-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The Replica Runs API from dbmigratepro-com — 2 operation(s) for replica runs.
  name: dbmigratepro-com Replica Runs API
  phrasing_intents:
  - id: getReplicaRuns
    intent: List replica runs
    question: What replica runs have been run on my acting team?
  - id: getReplicaRunsReplicaRun
    intent: Get a replica run
    question: How do I see one replica run's details?
  phrasing_ops: 2
  slug: dbmigratepro-com-replica-runs-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The Replicas API from dbmigratepro-com — 10 operation(s) for replicas.
  name: dbmigratepro-com Replicas API
  phrasing_intents:
  - id: postReplicas
    intent: Create a data replication job
    question: How do I set up a continuous replication from my source database to a target?
  - id: getReplicas
    intent: List data replication jobs
    question: Which data replication jobs have I set up?
  - id: postReplicasPreflight
    intent: Check replication setup before creating
    question: Can I test a replication setup without creating a job?
  - id: postReplicasProbe
    intent: Probe a replication source and target
    question: Can I check that my source and target databases are reachable before replication?
  - id: getReplicasReplica
    intent: Get a replication job
    question: What source, target and frequency does one replication job use?
  - id: putReplicasReplica
    intent: Set up or change a replica
    question: How do I create a new replica to sync between databases?
  - id: patchReplicasReplica
    intent: Update a replication job
    question: Can I pause or resume a replication job without recreating it?
  - id: deleteReplicasReplica
    intent: Delete a replication job
    question: How do I delete a replication job I no longer need?
  phrasing_ops: 14
  slug: dbmigratepro-com-replicas-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The Restore Runs API from dbmigratepro-com — 3 operation(s) for restore runs.
  name: dbmigratepro-com Restore Runs API
  phrasing_intents:
  - id: getRestoreRuns
    intent: List restore runs
    question: Which restore runs have I run?
  - id: postRestoreRuns
    intent: Restore a backup into a database
    question: How do I restore a completed backup into a target database URL?
  - id: postRestoreRunsPreflight
    intent: Check a restore target before writing
    question: Is my target database reachable before I start a restore?
  - id: getRestoreRunsRestoreRun
    intent: Get one restore run
    question: How far along is a specific restore run?
  phrasing_ops: 4
  slug: dbmigratepro-com-restore-runs-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The Settings API from dbmigratepro-com — 3 operation(s) for settings.
  name: dbmigratepro-com Settings API
  phrasing_intents:
  - id: getSettings
    intent: Get all settings
    question: What settings are configured for my team?
  - id: postSettings
    intent: Set a single setting
    question: How do I set one configuration value?
  - id: postSettingsBulkUpdate
    intent: Set many settings at once
    question: Can I update several settings in one request?
  - id: getSettingsSetting
    intent: Get one setting
    question: What is the value of a single setting?
  - id: putSettingsSetting
    intent: Update a setting
    question: How do I change an existing setting's value?
  - id: deleteSettingsSetting
    intent: Delete a setting
    question: How do I remove a setting?
  phrasing_ops: 6
  slug: dbmigratepro-com-settings-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The Shout Out API from dbmigratepro-com — 1 operation(s) for shout out.
  name: dbmigratepro-com Shout Out API
  phrasing_intents:
  - id: getShoutOut
    intent: Get the latest shout out
    question: What did the team shout out most recently?
  - id: postShoutOut
    intent: Shout out a teammate
    question: How do I give a teammate a shout out?
  phrasing_ops: 2
  slug: dbmigratepro-com-shout-out-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The Storage Buckets API from dbmigratepro-com — 3 operation(s) for storage buckets.
  name: dbmigratepro-com Storage Buckets API
  phrasing_intents:
  - id: getStorageBuckets
    intent: List storage destinations
    question: Which S3-compatible buckets have I registered for storage?
  - id: postStorageBuckets
    intent: Register a bring-your-own bucket
    question: How do I connect my own S3-compatible bucket to DBMigratePro?
  - id: putStorageBucketsStorageBucket
    intent: Update a storage destination
    question: Can I change the settings of an existing storage destination?
  - id: deleteStorageBucketsStorageBucket
    intent: Remove a storage destination
    question: How do I disconnect a bucket I no longer use?
  - id: postStorageBucketsStorageBucketTest
    intent: Test credentials against a bucket
    question: How do I verify my credentials against a bucket before using it?
  phrasing_ops: 5
  slug: dbmigratepro-com-storage-buckets-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The Teams API from dbmigratepro-com — 7 operation(s) for teams.
  name: dbmigratepro-com Teams API
  phrasing_intents:
  - id: getTeams
    intent: List the teams I belong to
    question: Which teams does my API token belong to?
  - id: postTeams
    intent: Create a team
    question: How do I create a new team?
  - id: putTeamsTeam
    intent: Rename or update a team
    question: Can I rename an existing team?
  - id: deleteTeamsTeam
    intent: Delete a team
    question: How do I delete a team?
  - id: deleteTeamsTeamInvitationsInvitation
    intent: Revoke a team invitation
    question: How do I withdraw an invitation sent to someone?
  - id: postTeamsTeamInvitationsInvitationResend
    intent: Resend a team invitation
    question: How do I send a team invitation again?
  - id: getTeamsTeamMembers
    intent: List a team's members and pending invites
    question: Who are the members of a team and who is still waiting to join?
  - id: postTeamsTeamMembers
    intent: Invite someone to a team
    question: How do I invite a teammate to a team?
  phrasing_ops: 11
  slug: dbmigratepro-com-teams-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The Transactions API from dbmigratepro-com — 3 operation(s) for transactions.
  name: dbmigratepro-com Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: List billing transactions
    question: What billing transactions have been recorded for my team?
  - id: postTransactions
    intent: Record a billing transaction
    question: How do I record a charge or refund in DBMigratePro?
  - id: getTransactionsStats
    intent: Get billing transaction stats
    question: What are the totals and counts of my billing transactions?
  - id: getTransactionsTransaction
    intent: Get a billing transaction
    question: What are the details of one transaction?
  - id: putTransactionsTransaction
    intent: Update a billing transaction
    question: Can I change the status or charge ID of an existing transaction?
  - id: deleteTransactionsTransaction
    intent: Delete a billing transaction
    question: Can I remove a transaction I recorded by mistake?
  phrasing_ops: 6
  slug: dbmigratepro-com-transactions-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The User API from dbmigratepro-com — 3 operation(s) for user.
  name: dbmigratepro-com User API
  phrasing_intents:
  - id: getUser
    intent: Get the authenticated user
    question: Who is the user behind my API token?
  - id: getUserStats
    intent: Get aggregate counts for the user
    question: How many databases and migrations does my user have?
  - id: postUserTokens
    intent: Mint a new personal API token
    question: How do I generate a new personal API token?
  - id: getUserTokens
    intent: List my personal API tokens
    question: Which personal API tokens have I minted?
  - id: deleteUserTokens
    intent: Revoke an API token
    question: How do I revoke an old personal API token?
  phrasing_ops: 5
  slug: dbmigratepro-com-user-api
- baseURL: https://dbmigratepro.com
  baseurl_source: declared
  description: The Users API from dbmigratepro-com — 3 operation(s) for users.
  name: dbmigratepro-com Users API
  phrasing_intents:
  - id: getUsers
    intent: List users in the acting team
    question: Who are the users on my team?
  - id: postUsers
    intent: Add a user to the acting team
    question: How do I add a new user to my team?
  - id: getUsersUser
    intent: Get a user
    question: What are the details of one user?
  - id: putUsersUser
    intent: Update a user
    question: How do I change a user's details?
  - id: deleteUsersUser
    intent: Delete a user
    question: How do I remove a user from my team?
  - id: getUsersUserStats
    intent: Get a user's stats
    question: What stats are available for a user?
  phrasing_ops: 6
  slug: dbmigratepro-com-users-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/dbmigratepro-com/capabilities/dbmigratepro-com-capability-edges.yml
  title: dbmigratepro-com Business Capability Map
  type: CapabilityMap
  url: capabilities/dbmigratepro-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dbmigratepro-com/agentic-access/dbmigratepro-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dbmigratepro-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dbmigratepro-com/rate-limits/dbmigratepro-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dbmigratepro-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/dbmigratepro-com/rules/dbmigratepro-com-rules.yml
  title: ''
  type: Spectral
  url: rules/dbmigratepro-com-rules.yml
- group: design
  href: https://artifacts.apis.io/dbmigratepro-com/vocabulary/dbmigratepro-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dbmigratepro-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dbmigratepro-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://dbmigratepro.com/security
- group: auth
  href: https://artifacts.apis.io/dbmigratepro-com/authentication/dbmigratepro-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dbmigratepro-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/dbmigratepro-com/errors/dbmigratepro-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dbmigratepro-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dbmigratepro-com/conformance/dbmigratepro-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dbmigratepro-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dbmigratepro-com/llms/dbmigratepro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dbmigratepro-com-llms.txt
- group: build
  href: https://artifacts.apis.io/dbmigratepro-com/mcp/dbmigratepro-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dbmigratepro-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dbmigratepro-com/mcp/dbmigratepro-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dbmigratepro-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/dbmigratepro-com/hosts/dbmigratepro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dbmigratepro-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dbmigratepro-com/vendors/dbmigratepro-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dbmigratepro-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dbmigratepro.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://dbmigratepro.com/status
- group: start
  title: ''
  type: SignUp
  url: https://dbmigratepro.com/register
- group: auth
  title: ''
  type: Security
  url: https://dbmigratepro.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dbmigratepro.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://dbmigratepro.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://dbmigratepro.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://dbmigratepro.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://dbmigratepro.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://dbmigratepro.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://dbmigratepro.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/dbmigratepro-com/security/dbmigratepro-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dbmigratepro-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dbmigratepro-com/security/dbmigratepro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dbmigratepro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dbmigratepro.com/
- group: commercial
  href: https://artifacts.apis.io/dbmigratepro-com/terms/dbmigratepro-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dbmigratepro-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dbmigratepro-com/privacy/dbmigratepro-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dbmigratepro-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dbmigratepro-com/eligibility/dbmigratepro-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dbmigratepro-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dbmigratepro-com/ai-preferences/dbmigratepro-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dbmigratepro-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dbmigratepro-com/data-license/dbmigratepro-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dbmigratepro-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://dbmigratepro.com/openapi.json
  - status: 401
    url: https://dbmigratepro.com/mcp
  - status: 200
    url: https://dbmigratepro.com/
  reason: partner-login
  state: gated
created: '2026-10-29'
description: DBMigratePro provides a cloud‑agnostic database migration and backup service, allowing users to move PostgreSQL and MySQL databases between providers, convert between the two engines, and create encrypted backups stored in user‑owned buckets that can be restored to any host. The platform offers a REST API and MCP access, supports unlimited database sizes, and includes features such as continuous sync, row‑count verification, and foreign‑key integrity checks.
image: https://dbmigratepro.com/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at dbmigratepro.com.
  name: dbmigratepro-com MCP Server
  slug: dbmigratepro-com-mcp-yml
modified: '2026-10-29'
name: dbmigratepro-com
nav: Providers
network: true
overview: 'dbmigratepro-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Activity API, AI API, Backup Runs API, and 19 more. Tagged areas include Database, Migration, Cloud, Backup, and PostgreSQL.


  The dbmigratepro-com catalog on APIs.io includes 1 Spectral governance ruleset.


  dbmigratepro-com''s developer surface includes authentication, signup flow, pricing, documentation, changelog, engineering blog, getting-started guide, and 27 more developer resources.'
plans:
- name: dbmigratepro-com Plans Pricing
  plan_count: 0
  slug: dbmigratepro-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: dbmigratepro-com Rate Limits
  slug: dbmigratepro-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: dbmigratepro-com API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: dbmigratepro-com-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.71
  coverage:
    artifact_dirs: 41
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 57.5
    developer_ergonomics: 48.1
    discoverability: 66.7
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dbmigratepro-com/dbmigratepro-com-2026-11-03T130341.png
security:
- kind: authentication
  name: dbmigratepro-com Authentication
  slug: dbmigratepro-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: dbmigratepro-com Domain Security
  slug: dbmigratepro-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: dbmigratepro-com Trust Center
  slug: dbmigratepro-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA
skill_count: 2
skills:
- name: backups
  slug: dbmigratepro-com-backups
  url: https://artifacts.apis.io/dbmigratepro-com/skills/dbmigratepro-com-backups.md
- name: migrations
  slug: dbmigratepro-com-migrations
  url: https://artifacts.apis.io/dbmigratepro-com/skills/dbmigratepro-com-migrations.md
slug: dbmigratepro-com
tags:
- Database
- Migration
- Cloud
- Backup
- PostgreSQL
- MySQL
website: https://dbmigratepro.com/
---
