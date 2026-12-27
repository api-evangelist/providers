---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 89
  human_in_the_loop: 10
  name: GoHarbor Agentic Access
  operation_count: 206
  slug: goharbor-agentic-access
  summary_line: 206 operations · 89 acting · 10 human-in-the-loop
api_count: 2
apis:
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The health API from GoHarbor — 2 operation(s) for health.
  name: GoHarbor Health API
  phrasing_intents:
  - id: getHealth
    intent: Check Harbor component health
    question: Are Harbor's core components up and responding?
  phrasing_ops: 1
  slug: goharbor-health-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The replication API from GoHarbor — 2 operation(s) for replication.
  name: GoHarbor Replication API
  phrasing_intents:
  - id: listReplicationPolicies
    intent: List replication policies
    question: Which replication policies are configured in Harbor?
  - id: createReplicationPolicy
    intent: Create a replication policy
    question: How do I replicate images from a source registry to a destination?
  - id: getReplicationPolicy
    intent: Get a replication policy
    question: What source, destination and filters does a given replication policy use?
  - id: deleteReplicationPolicy
    intent: Delete a replication policy
    question: How do I remove a replication policy?
  - id: updateReplicationPolicy
    intent: Update a replication policy
    question: How do I change the filters on an existing replication policy?
  - id: listReplicationExecutions
    intent: List replication executions
    question: Which replication executions have run so far?
  - id: startReplication
    intent: Start a replication execution
    question: How do I kick off a replication run manually?
  - id: getReplicationExecution
    intent: Get a replication execution
    question: What is the status of a specific replication execution?
  phrasing_ops: 11
  slug: goharbor-replication-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The scan API from GoHarbor — 1 operation(s) for scan.
  name: GoHarbor Scan API
  phrasing_intents:
  - id: scanArtifact
    intent: Scan an image for vulnerabilities
    question: How do I start a vulnerability scan of a Harbor image?
  - id: stopScanArtifact
    intent: Cancel a scan job for an image
    question: How do I cancel a vulnerability scan that is still running?
  - id: getReportLog
    intent: Get the log of a scan report
    question: Where can I read the log output of a completed scan?
  phrasing_ops: 3
  slug: goharbor-scan-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The search API from GoHarbor — 1 operation(s) for search.
  name: GoHarbor Search API
  phrasing_intents:
  - id: search
    intent: Search Harbor projects and repositories
    question: How do I find Harbor projects and repositories matching a name?
  phrasing_ops: 1
  slug: goharbor-search-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The artifact API from GoHarbor — 9 operation(s) for artifact.
  name: GoHarbor Artifact API
  phrasing_intents:
  - id: listArtifacts
    intent: List artifacts in a repository
    question: Which images are tagged in my Harbor repository?
  - id: CopyArtifact
    intent: Copy an artifact to a repository
    question: How do I copy an image from one Harbor project to another?
  - id: getArtifact
    intent: Get an artifact by digest or tag
    question: What are the details of an image at a specific digest?
  - id: deleteArtifact
    intent: Delete an artifact by digest or tag
    question: How do I delete an image from a Harbor repository?
  - id: createTag
    intent: Tag an artifact
    question: How do I tag an image with a new version label?
  - id: listTags
    intent: List tags of an artifact
    question: Which tags exist on a particular image digest?
  - id: deleteTag
    intent: Untag an artifact
    question: How do I remove a tag from an image?
  - id: listAccessories
    intent: List an artifact's accessories
    question: What accessories are attached to an image?
  phrasing_ops: 12
  slug: goharbor-artifact-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The configure API from GoHarbor — 2 operation(s) for configure.
  name: GoHarbor Configure API
  phrasing_intents:
  - id: getInternalconfig
    intent: Get internal system configurations
    question: Which internal Harbor configurations are set for the registry?
  - id: getConfigurations
    intent: Get Harbor system configurations
    question: What system configurations does Harbor use for its operations?
  - id: updateConfigurations
    intent: Modify Harbor system configurations
    question: How do I change Harbor's authentication mode?
  phrasing_ops: 3
  slug: goharbor-configure-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The gc API from GoHarbor — 4 operation(s) for gc.
  name: GoHarbor Gc API
  phrasing_intents:
  - id: getGCHistory
    intent: List garbage collection history
    question: What garbage collection runs have been run on my Harbor registry?
  - id: getGC
    intent: Get a garbage collection run
    question: What is the status of a specific GC run?
  - id: stopGC
    intent: Stop a garbage collection run
    question: Can I stop a garbage collection job that is still running?
  - id: getGCLog
    intent: Get the log of a GC run
    question: Where can I see the log output of a GC run?
  - id: getGCSchedule
    intent: Get the garbage collection schedule
    question: When is garbage collection scheduled to run?
  - id: createGCSchedule
    intent: Create a garbage collection schedule
    question: How do I schedule regular garbage collection?
  - id: updateGCSchedule
    intent: Update the garbage collection schedule
    question: How do I change when garbage collection runs?
  phrasing_ops: 7
  slug: goharbor-gc-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The icon API from GoHarbor — 1 operation(s) for icon.
  name: GoHarbor Icon API
  phrasing_intents:
  - id: getIcon
    intent: Get an artifact icon by digest
    question: How do I fetch the icon image for an artifact by its digest?
  phrasing_ops: 1
  slug: goharbor-icon-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The immutable API from GoHarbor — 2 operation(s) for immutable.
  name: GoHarbor Immutable API
  phrasing_intents:
  - id: ListImmuRules
    intent: List immutable tag rules of a project
    question: Which tags in my Harbor project are immutable?
  - id: CreateImmuRule
    intent: Add an immutable tag rule to a project
    question: How do I make certain tags in a project immutable?
  - id: UpdateImmuRule
    intent: Update or disable an immutable tag rule
    question: Can I disable an existing immutable tag rule?
  - id: DeleteImmuRule
    intent: Delete an immutable tag rule
    question: How do I remove an immutable tag rule from a project?
  phrasing_ops: 4
  slug: goharbor-immutable-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The label API from GoHarbor — 2 operation(s) for label.
  name: GoHarbor Label API
  phrasing_intents:
  - id: ListLabels
    intent: List labels
    question: How do I list all labels in Harbor?
  - id: CreateLabel
    intent: Create a label
    question: How do I create a new label for tagging artifacts?
  - id: GetLabelByID
    intent: Get a label
    question: How do I look up one label by its ID?
  - id: UpdateLabel
    intent: Update a label
    question: How do I change a label's color or description?
  - id: DeleteLabel
    intent: Delete a label
    question: How do I remove a label I no longer use?
  phrasing_ops: 5
  slug: goharbor-label-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The Ldap API from GoHarbor — 4 operation(s) for ldap.
  name: GoHarbor Ldap API
  phrasing_intents:
  - id: pingLdap
    intent: Test LDAP configuration parameters
    question: Can I test my LDAP server's connection and settings before saving them?
  - id: searchLdapUser
    intent: Search LDAP users
    question: How do I find a user in my LDAP directory?
  - id: importLdapUser
    intent: Import LDAP users into Harbor
    question: How do I bring LDAP users into Harbor?
  - id: searchLdapGroup
    intent: Search LDAP groups
    question: How do I find a group in my LDAP directory?
  phrasing_ops: 4
  slug: goharbor-ldap-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The member API from GoHarbor — 2 operation(s) for member.
  name: GoHarbor Member API
  phrasing_intents:
  - id: listProjectMembers
    intent: List members of a project
    question: Who are the members of a Harbor project?
  - id: createProjectMember
    intent: Add a user or group to a project
    question: How do I give a user or group access to a Harbor project?
  - id: getProjectMember
    intent: Get a project member
    question: What role does a specific member have in a project?
  - id: updateProjectMember
    intent: Change a project member's role
    question: How do I change a user's role in a Harbor project?
  - id: deleteProjectMember
    intent: Remove a member from a project
    question: How do I remove someone from a Harbor project?
  phrasing_ops: 5
  slug: goharbor-member-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The oidc API from GoHarbor — 1 operation(s) for oidc.
  name: GoHarbor Oidc API
  phrasing_intents:
  - id: pingOIDC
    intent: Test an OIDC endpoint
    question: Can I check that an OIDC endpoint is reachable before saving it?
  phrasing_ops: 1
  slug: goharbor-oidc-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The permissions API from GoHarbor — 1 operation(s) for permissions.
  name: GoHarbor Permissions API
  phrasing_intents:
  - id: getPermissions
    intent: Get system and project permissions
    question: Which resources and actions can a project admin access?
  phrasing_ops: 1
  slug: goharbor-permissions-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The ping API from GoHarbor — 1 operation(s) for ping.
  name: GoHarbor Ping API
  phrasing_intents:
  - id: getPing
    intent: Ping the Harbor API server
    question: Is the Harbor API server up?
  phrasing_ops: 1
  slug: goharbor-ping-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The preheat API from GoHarbor — 11 operation(s) for preheat.
  name: GoHarbor Preheat API
  phrasing_intents:
  - id: ListProviders
    intent: List P2P preheat providers
    question: Which P2P providers are available for preheat?
  - id: PingInstances
    intent: Ping a P2P preheat instance
    question: Is a given P2P preheat instance up?
  - id: ListInstances
    intent: List P2P preheat provider instances
    question: What P2P preheat provider instances are configured?
  - id: CreateInstance
    intent: Create a P2P preheat provider instance
    question: How do I add a new preheat provider instance?
  - id: GetInstance
    intent: Get a P2P preheat provider instance
    question: What endpoint and status does a preheat instance have?
  - id: DeleteInstance
    intent: Delete a P2P preheat provider instance
    question: How do I remove a preheat provider instance?
  - id: UpdateInstance
    intent: Update a P2P preheat provider instance
    question: How do I change the endpoint of an existing preheat instance?
  - id: CreatePolicy
    intent: Create a preheat policy in a project
    question: How do I create a preheat policy that pulls images from a provider?
  phrasing_ops: 19
  slug: goharbor-preheat-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The project API from GoHarbor — 9 operation(s) for project.
  name: GoHarbor Project API
  phrasing_intents:
  - id: listProjects
    intent: List Harbor projects
    question: Which Harbor projects have I created?
  - id: headProject
    intent: Check if a project name exists
    question: Is a Harbor project name already taken?
  - id: createProject
    intent: Create a Harbor project
    question: How do I create a new Harbor project?
  - id: getProject
    intent: Get a Harbor project's details
    question: What are the details of a Harbor project?
  - id: updateProject
    intent: Update a Harbor project
    question: How do I change a Harbor project's storage limit?
  - id: deleteProject
    intent: Delete a Harbor project
    question: How do I delete a Harbor project?
  - id: getProjectDeletable
    intent: Check if a Harbor project can be deleted
    question: Is a Harbor project currently deletable?
  - id: getProjectSummary
    intent: Get a Harbor project's summary
    question: What does a Harbor project summary include?
  phrasing_ops: 14
  slug: goharbor-project-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The projectMetadata API from GoHarbor — 2 operation(s) for projectmetadata.
  name: GoHarbor Project Metadata API
  phrasing_intents:
  - id: listProjectMetadatas
    intent: List a project's metadata
    question: What metadata is attached to a Harbor project?
  - id: addProjectMetadatas
    intent: Add metadata to a project
    question: How do I attach custom metadata to a Harbor project?
  - id: getProjectMetadata
    intent: Get one metadata entry of a project
    question: What value does a specific metadata key hold on a project?
  - id: updateProjectMetadata
    intent: Update a project's metadata
    question: How do I change an existing metadata value on a project?
  - id: deleteProjectMetadata
    intent: Delete a metadata entry from a project
    question: How do I remove a metadata key from a project?
  phrasing_ops: 5
  slug: goharbor-projectmetadata-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The purge API from GoHarbor — 4 operation(s) for purge.
  name: GoHarbor Purge API
  phrasing_intents:
  - id: getPurgeHistory
    intent: List image purge job results
    question: Which image purge jobs have run on my Harbor registry?
  - id: getPurgeJob
    intent: Get one image purge job's status
    question: Has a specific image purge job finished?
  - id: stopPurge
    intent: Stop an image purge job
    question: How do I stop a running image purge job?
  - id: getPurgeJobLog
    intent: Get the log of an image purge job
    question: What did a specific image purge job log?
  - id: getPurgeSchedule
    intent: Get the image purge job schedule
    question: When is the image purge job scheduled to run?
  - id: createPurgeSchedule
    intent: Schedule an image purge job
    question: How do I schedule a registry-wide image purge?
  - id: updatePurgeSchedule
    intent: Update the image purge job schedule
    question: How do I change the schedule of the image purge job?
  phrasing_ops: 7
  slug: goharbor-purge-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The quota API from GoHarbor — 2 operation(s) for quota.
  name: GoHarbor Quota API
  phrasing_intents:
  - id: listQuotas
    intent: List project quotas
    question: Which Harbor projects have resource quotas set?
  - id: getQuota
    intent: Get a project quota
    question: What hard limits does a specific project quota have?
  - id: updateQuota
    intent: Change a project quota's hard limits
    question: How do I raise the storage limit on a project?
  phrasing_ops: 3
  slug: goharbor-quota-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The registry API from GoHarbor — 6 operation(s) for registry.
  name: GoHarbor Registry API
  phrasing_intents:
  - id: listRegistryProviderTypes
    intent: List registry replication adapters
    question: Which replication adapters does Harbor support for mirroring?
  - id: listRegistryProviderInfos
    intent: List registered registry provider info
    question: What registry provider information is registered in Harbor?
  - id: createRegistry
    intent: Create a registry
    question: How do I add a new registry to Harbor?
  - id: listRegistries
    intent: List registries
    question: Which registries are configured in Harbor?
  - id: pingRegistry
    intent: Check a registry's status
    question: Is a registry reachable and healthy?
  - id: getRegistry
    intent: Get a registry
    question: What details are stored for one registry?
  - id: deleteRegistry
    intent: Delete a registry
    question: How do I remove a registry?
  - id: updateRegistry
    intent: Update a registry
    question: How do I change a registry's URL or credentials?
  phrasing_ops: 9
  slug: goharbor-registry-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The repository API from GoHarbor — 3 operation(s) for repository.
  name: GoHarbor Repository API
  phrasing_intents:
  - id: listAllRepositories
    intent: List all repositories across projects
    question: Which repositories exist across all Harbor projects?
  - id: listRepositories
    intent: List repositories in a project
    question: What repositories are in one Harbor project?
  - id: getRepository
    intent: Get a repository in a project
    question: How do I view one repository's details in a project?
  - id: updateRepository
    intent: Update a repository's description
    question: Can I change the description of a repository?
  - id: deleteRepository
    intent: Delete a repository
    question: How do I delete a repository from a project?
  phrasing_ops: 5
  slug: goharbor-repository-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The Retention API from GoHarbor — 7 operation(s) for retention.
  name: GoHarbor Retention API
  phrasing_intents:
  - id: getRentenitionMetadata
    intent: List retention policy metadata
    question: What retention policy metadata is available for my Harbor project?
  - id: createRetention
    intent: Create a retention policy
    question: How do I create a retention policy that deletes tags older than a date?
  - id: getRetention
    intent: Get a retention policy
    question: What rules and trigger does a specific retention policy use?
  - id: updateRetention
    intent: Update a retention policy
    question: How do I change the rules of an existing retention policy?
  - id: deleteRetention
    intent: Delete a retention policy
    question: How do I remove a retention policy from a project?
  - id: triggerRetentionExecution
    intent: Run a retention policy now
    question: How do I run a retention policy immediately instead of waiting for its trigger?
  - id: listRetentionExecutions
    intent: List a retention policy's executions
    question: When did my retention policy last run, and what was its status?
  - id: operateRetentionExecution
    intent: Stop a retention execution
    question: How do I stop a retention execution that is in progress?
  phrasing_ops: 10
  slug: goharbor-retention-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The robot API from GoHarbor — 2 operation(s) for robot.
  name: GoHarbor Robot API
  phrasing_intents:
  - id: ListRobot
    intent: List robot accounts
    question: Which robot accounts exist in my Harbor project?
  - id: CreateRobot
    intent: Create a robot account
    question: How do I create a robot account for my project?
  - id: GetRobotByID
    intent: Get a robot account
    question: What are the details of a specific robot account?
  - id: UpdateRobot
    intent: Update a robot account
    question: How do I change a robot's permissions or duration?
  - id: RefreshSec
    intent: Rotate a robot's secret
    question: How do I rotate a robot's secret without recreating it?
  - id: DeleteRobot
    intent: Delete a robot account
    question: How do I delete a robot account I no longer need?
  phrasing_ops: 6
  slug: goharbor-robot-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The scan data export API from GoHarbor — 4 operation(s) for scan data export.
  name: GoHarbor scan data export API
  phrasing_intents:
  - id: exportScanData
    intent: Export CVE scan data for projects
    question: How do I export the CVE scan data for a Harbor project?
  - id: getScanDataExportExecution
    intent: Get a scan data export job
    question: What is the status of a CVE scan data export job?
  - id: getScanDataExportExecutionList
    intent: List scan data export jobs
    question: Which CVE scan data export jobs have I run?
  - id: downloadScanData
    intent: Download a scan data export file
    question: How do I download the CSV report from a scan data export?
  phrasing_ops: 4
  slug: goharbor-scan-data-export-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The scanAll API from GoHarbor — 4 operation(s) for scanall.
  name: GoHarbor Scan All API
  phrasing_intents:
  - id: getLatestScanAllMetrics
    intent: Get metrics of the latest full image scan
    question: How complete was the most recent full scan of all images?
  - id: getLatestScheduledScanAllMetrics
    intent: Get metrics of the latest scheduled scan all
    question: When did the most recent scheduled scan all run, and how long did it take?
  - id: getScanAllSchedule
    intent: Get the schedule of the full image scan job
    question: When does the full image scan job run?
  - id: updateScanAllSchedule
    intent: Update the full image scan job schedule
    question: How do I change when the full image scan runs?
  - id: createScanAllSchedule
    intent: Schedule or trigger a full image scan
    question: How do I schedule a full scan of all images?
  - id: stopScanAll
    intent: Stop the full image scan job
    question: How do I stop a full image scan that is in progress?
  phrasing_ops: 6
  slug: goharbor-scanall-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The scanner API from GoHarbor — 7 operation(s) for scanner.
  name: GoHarbor Scanner API
  phrasing_intents:
  - id: listScanners
    intent: List configured vulnerability scanners
    question: Which vulnerability scanners are configured in Harbor?
  - id: createScanner
    intent: Register a vulnerability scanner
    question: How do I register a new vulnerability scanner adapter?
  - id: pingScanner
    intent: Test a scanner registration's endpoint and auth
    question: Can I test that a scanner adapter's URL and credentials work before registering it?
  - id: getScanner
    intent: Get a scanner registration
    question: What URL and auth settings does a specific scanner registration use?
  - id: updateScanner
    intent: Update a scanner registration
    question: How do I change the URL of an existing scanner registration?
  - id: deleteScanner
    intent: Delete a scanner registration
    question: How do I remove a scanner registration?
  - id: setScannerAsDefault
    intent: Set a scanner as the default
    question: How do I make one scanner the default for all new scans?
  - id: getScannerMetadata
    intent: Get a scanner's capabilities and properties
    question: What capabilities does a given scanner registration support?
  phrasing_ops: 11
  slug: goharbor-scanner-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The schedule API from GoHarbor — 2 operation(s) for schedule.
  name: GoHarbor Schedule API
  phrasing_intents:
  - id: listSchedules
    intent: List scheduled jobs
    question: Which scheduled jobs are configured in Harbor?
  - id: getSchedulePaused
    intent: Check whether a job type is paused
    question: Is the replication job currently paused?
  phrasing_ops: 2
  slug: goharbor-schedule-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The securityhub API from GoHarbor — 2 operation(s) for securityhub.
  name: GoHarbor Securityhub API
  phrasing_intents:
  - id: getSecuritySummary
    intent: Get the system vulnerability summary
    question: What is the overall vulnerability status of my Harbor system?
  - id: ListVulnerabilities
    intent: List vulnerabilities across the system
    question: Which vulnerabilities exist across all my Harbor projects?
  phrasing_ops: 2
  slug: goharbor-securityhub-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The statistic API from GoHarbor — 1 operation(s) for statistic.
  name: GoHarbor Statistic API
  phrasing_intents:
  - id: getStatistic
    intent: Get Harbor project and repository statistics
    question: How many projects and repositories does Harbor have?
  phrasing_ops: 1
  slug: goharbor-statistic-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The SystemCVEAllowlist API from GoHarbor — 1 operation(s) for systemcveallowlist.
  name: GoHarbor System CVE Allowlist API
  phrasing_intents:
  - id: getSystemCVEAllowlist
    intent: Get the system CVE allowlist
    question: Which CVEs are on the system-wide allowlist?
  - id: putSystemCVEAllowlist
    intent: Replace the system CVE allowlist
    question: How do I overwrite the system-wide CVE allowlist?
  phrasing_ops: 2
  slug: goharbor-systemcveallowlist-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The user API from GoHarbor — 8 operation(s) for user.
  name: GoHarbor User API
  phrasing_intents:
  - id: listUsers
    intent: List Harbor users
    question: How do I list all users registered in Harbor?
  - id: createUser
    intent: Create a local Harbor user
    question: How do I add a new local user to Harbor?
  - id: getCurrentUserInfo
    intent: Get my Harbor user profile
    question: What is my own Harbor user profile?
  - id: searchUsers
    intent: Search Harbor users by username
    question: Can I find a user by their username in Harbor?
  - id: getUser
    intent: Get a Harbor user's profile
    question: How do I view another Harbor user's profile?
  - id: updateUserProfile
    intent: Update a Harbor user's profile
    question: How do I change a Harbor user's email or real name?
  - id: deleteUser
    intent: Mark a Harbor user for removal
    question: How do I remove a Harbor user without deleting them from the database?
  - id: setUserSysAdmin
    intent: Promote or demote a Harbor user to admin
    question: How do I make a Harbor user a system administrator?
  phrasing_ops: 11
  slug: goharbor-user-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The webhook API from GoHarbor — 7 operation(s) for webhook.
  name: GoHarbor Webhook API
  phrasing_intents:
  - id: ListWebhookPoliciesOfProject
    intent: List a project's webhook policies
    question: Which webhook policies are configured on my Harbor project?
  - id: CreateWebhookPolicyOfProject
    intent: Create a webhook policy on a project
    question: How do I set up a webhook that fires when a project's images are pushed?
  - id: GetWebhookPolicyOfProject
    intent: Get a project webhook policy
    question: What targets and events does a specific webhook policy use?
  - id: UpdateWebhookPolicyOfProject
    intent: Update a project webhook policy
    question: How do I change the targets of an existing webhook policy?
  - id: DeleteWebhookPolicyOfProject
    intent: Delete a project webhook policy
    question: How do I remove a webhook policy from a project?
  - id: ListExecutionsOfWebhookPolicy
    intent: List executions of a webhook policy
    question: When did my webhook policy last fire?
  - id: ListTasksOfWebhookExecution
    intent: List tasks of a webhook execution
    question: What did each step of a webhook execution do?
  - id: GetLogsOfWebhookTask
    intent: Get logs of a webhook task
    question: Why did a particular webhook task fail?
  phrasing_ops: 10
  slug: goharbor-webhook-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The webhookjob API from GoHarbor — 1 operation(s) for webhookjob.
  name: GoHarbor Webhookjob API
  phrasing_intents:
  - id: ListWebhookJobs
    intent: List a project's webhook jobs
    question: Which webhook jobs have run for a Harbor policy on a project?
  phrasing_ops: 1
  slug: goharbor-webhookjob-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The Audit Log API from GoHarbor — 3 operation(s) for audit log.
  name: GoHarbor Audit Log API
  phrasing_intents:
  - id: listAuditLogs
    intent: List recent audit logs for my projects
    question: What has been happening in the projects I admin?
  - id: listAuditLogExts
    intent: List extended audit logs for my projects
    question: Can I see extended audit log entries for projects I admin?
  - id: listAuditLogEventTypes
    intent: List audit log event types
    question: What event types can I filter audit logs by?
  phrasing_ops: 3
  slug: goharbor-audit-log-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The Job Service API from GoHarbor — 6 operation(s) for job service.
  name: GoHarbor Job Service API
  phrasing_intents:
  - id: getWorkerPools
    intent: List worker pools
    question: Which worker pools are available for scheduling jobs?
  - id: getWorkers
    intent: List workers in a pool
    question: Which workers are running in a given pool?
  - id: stopRunningJob
    intent: Stop a running job
    question: How do I cancel a job that is still running?
  - id: actionGetJobLog
    intent: Get a job's log
    question: Can an administrator read the log of a finished job?
  - id: listJobQueues
    intent: List job queues
    question: What job queues are configured in Harbor?
  - id: actionPendingJobs
    intent: Pause, resume or stop pending jobs
    question: Can I pause or resume all pending jobs of a given type?
  phrasing_ops: 6
  slug: goharbor-job-service-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The System Info API from GoHarbor — 3 operation(s) for system info.
  name: GoHarbor System Info API
  phrasing_intents:
  - id: getSystemInfo
    intent: Get Harbor system information
    question: What version and build is my Harbor instance running?
  - id: getVolumes
    intent: Get system disk volume info
    question: How much total and free disk space does Harbor have?
  - id: getCert
    intent: Download the default root certificate
    question: Where can I download Harbor's default root certificate?
  phrasing_ops: 3
  slug: goharbor-system-info-api
- baseURL: https://{host}/api/v2.0
  baseurl_source: declared
  description: The User Group API from GoHarbor — 3 operation(s) for user group.
  name: GoHarbor User Group API
  phrasing_intents:
  - id: listUserGroups
    intent: List user groups
    question: Which user groups exist in Harbor?
  - id: createUserGroup
    intent: Create a user group
    question: How do I create a group that syncs with an LDAP group?
  - id: searchUserGroups
    intent: Search user groups by name
    question: How do I find a user group by its name?
  - id: getUserGroup
    intent: Get a user group
    question: What type and DN does a given user group have?
  - id: updateUserGroup
    intent: Update a user group
    question: How do I rename an existing user group?
  - id: deleteUserGroup
    intent: Delete a user group
    question: How do I delete a user group?
  phrasing_ops: 6
  slug: goharbor-user-group-api
artifact_total: 65
asyncapis:
- description: ''
  name: Goharbor Webhooks
  slug: goharbor-webhooks
collections:
- collection_type: open
  name: Harbor artifacts API
  slug: open-goharbor-artifacts-api
- collection_type: open
  name: Harbor artifacts audit API
  slug: open-goharbor-audit-api
- collection_type: open
  name: Harbor artifacts health API
  slug: open-goharbor-health-api
- collection_type: open
  name: Harbor artifacts projects API
  slug: open-goharbor-projects-api
- collection_type: open
  name: Harbor artifacts quotas API
  slug: open-goharbor-quotas-api
- collection_type: open
  name: Harbor artifacts registries API
  slug: open-goharbor-registries-api
- collection_type: open
  name: Harbor artifacts replication API
  slug: open-goharbor-replication-api
- collection_type: open
  name: Harbor artifacts repositories API
  slug: open-goharbor-repositories-api
- collection_type: open
  name: Harbor artifacts robots API
  slug: open-goharbor-robots-api
- collection_type: open
  name: Harbor artifacts scan API
  slug: open-goharbor-scan-api
- collection_type: open
  name: Harbor artifacts search API
  slug: open-goharbor-search-api
- collection_type: open
  name: Harbor artifacts tags API
  slug: open-goharbor-tags-api
- collection_type: open
  name: Harbor artifacts usergroups API
  slug: open-goharbor-usergroups-api
- collection_type: open
  name: Harbor artifacts webhooks API
  slug: open-goharbor-webhooks-api
- collection_type: open
  name: Harbor API
  slug: open-goharbor
common:
- group: commercial
  href: https://artifacts.apis.io/goharbor/plans/goharbor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goharbor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/goharbor/rate-limits/goharbor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/goharbor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/goharbor/finops/goharbor-finops.yml
  title: ''
  type: FinOps
  url: finops/goharbor-finops.yml
- group: other
  href: https://artifacts.apis.io/goharbor/capabilities/goharbor-capability-edges.yml
  title: GoHarbor Business Capability Map
  type: CapabilityMap
  url: capabilities/goharbor-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/goharbor/harbor/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/goharbor/harbor/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/goharbor/harbor/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/goharbor/harbor/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/goharbor/harbor/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/goharbor/agentic-access/goharbor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/goharbor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/goharbor/security/goharbor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goharbor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/goharbor/authentication/goharbor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goharbor-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://goharbor.io/
- group: docs
  title: ''
  type: Documentation
  url: https://goharbor.io/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goharbor
- group: company
  title: ''
  type: Blog
  url: https://goharbor.io/blog/index.xml
- group: docs
  title: ''
  type: APIReference
  url: https://goharbor.io/docs/2.15.0/working-with-projects/using-api-explorer/
- group: start
  title: ''
  type: GettingStarted
  url: https://goharbor.io/docs/2.15.0/install-config/
- group: operate
  title: ''
  type: Support
  url: https://goharbor.io/community/
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/goharbor/harbor/blob/main/ROADMAP.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lfprojects.org/policies/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lfprojects.org/policies/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.goharbor.io
- group: auth
  href: https://artifacts.apis.io/goharbor/security/goharbor-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/goharbor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/goharbor/security/goharbor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/goharbor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/goharbor/conformance/goharbor-conformance.yml
  title: ''
  type: Compliance
  url: conformance/goharbor-conformance.yml
- group: design
  href: https://artifacts.apis.io/goharbor/conformance/goharbor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goharbor-conformance.yml
- group: design
  href: https://artifacts.apis.io/goharbor/lifecycle/goharbor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/goharbor-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/goharbor/changelog/goharbor-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/goharbor-changelog.yml
- group: design
  href: https://artifacts.apis.io/goharbor/conventions/goharbor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/goharbor-conventions.yml
- group: design
  href: https://artifacts.apis.io/goharbor/errors/goharbor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/goharbor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/goharbor/data-model/goharbor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/goharbor-data-model.yml
- group: auth
  href: https://artifacts.apis.io/goharbor/scopes/goharbor-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/goharbor-scopes.yml
- group: build
  href: https://artifacts.apis.io/goharbor/packages/goharbor-packages.yml
  title: ''
  type: Packages
  url: packages/goharbor-packages.yml
- group: build
  href: https://artifacts.apis.io/goharbor/packages/goharbor-packages.yml
  title: ''
  type: SDKs
  url: packages/goharbor-packages.yml
- group: build
  href: https://artifacts.apis.io/goharbor/cli/goharbor-cli.yml
  title: ''
  type: CLI
  url: cli/goharbor-cli.yml
- group: start
  href: https://artifacts.apis.io/goharbor/sandbox/goharbor-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/goharbor-sandbox.yml
- group: design
  href: https://artifacts.apis.io/goharbor/asyncapi/goharbor-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/goharbor-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/goharbor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/goharbor/llms/goharbor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goharbor-llms.txt
- group: other
  href: https://artifacts.apis.io/goharbor/overlays/goharbor-harbor-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/goharbor-harbor-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/goharbor/mcp/goharbor-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/goharbor-mcp.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/goharbor/harbor/blob/4d425b805f318eb8dfe621842c02bef8dc0c0959/.spectral.yaml
- group: commercial
  href: https://artifacts.apis.io/goharbor/terms/goharbor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goharbor-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/goharbor/data-license/goharbor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/goharbor-data-license.yml
created: '2025-02-17'
description: 'Harbor is an open source, CNCF-hosted registry that stores, signs and scans OCI artifacts, adding the policy and identity layer a plain container registry lacks: projects, RBAC and robot accounts, vulnerability scanning and SBOM generation, Cosign content trust, tag retention and immutability, quotas, replication between registries and P2P preheat. It is Apache-2.0 and self-hosted, so every API base URL is the operator''s own deployment rather than a vendor endpoint. Harbor publishes a 203-operation v2.0 REST API in its own repository, serves a live Swagger UI from every instance at /devcenter-api-2.0, speaks the OCI Distribution Specification on /v2/, emits ten project event types over webhooks in CloudEvents 1.0 format, and ships an official CLI, Go client, Helm chart and Terraform provider.'
finops:
- has_sources: true
  method: derived
  name: GoHarbor Finops
  primary_unit: ''
  service_category: ''
  slug: goharbor-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/goharbor.png
layout: provider
modified: '2026-09-12'
name: GoHarbor
nav: Providers
network: true
overview: 'GoHarbor publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Health API, Replication API, Scan API, and 35 more. Tagged areas include Container Registry, Containers, Artifacts, Vulnerability Scanning, and Supply Chain Security.


  The GoHarbor catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  GoHarbor''s developer surface includes authentication, documentation, engineering blog, API reference, getting-started guide, support, changelog, and 38 more developer resources.'
plans:
- name: GoHarbor Plans Pricing
  plan_count: 0
  slug: goharbor-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: GoHarbor Rate Limits
  slug: goharbor-rate-limits
rules:
- authorship: provider
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: GoHarbor — harbor rules
  rule_count: 5
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 1
  slug: goharbor-harbor-spectral-rules
score:
  band: strong
  composite: 63.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.29
      facet: regulatory
      mean: 15.1
      score: 43.7
      weight: 0.15
    - against: base
      contribution: 2.81
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.34
  coverage:
    artifact_dirs: 39
    catalog_earned: 52.0
    catalog_earned_first_party: 15.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 63.6
    contract_quality: 59.7
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 52.4
  open_source:
    applies: true
    score: 85.0
  previous_composite: 63.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 38
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/goharbor/goharbor-2026-06-20T181946.png
security:
- kind: authentication
  name: GoHarbor Authentication
  slug: goharbor-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: GoHarbor Domain Security
  slug: goharbor-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: GoHarbor Vulnerability Disclosure
  slug: goharbor-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: goharbor-provision-project-and-robot
  slug: goharbor-provision-project-and-robot
  url: https://artifacts.apis.io/goharbor/skills/goharbor-provision-project-and-robot.md
- name: goharbor-scan-and-gate-artifact
  slug: goharbor-scan-and-gate-artifact
  url: https://artifacts.apis.io/goharbor/skills/goharbor-scan-and-gate-artifact.md
- name: goharbor-subscribe-to-events
  slug: goharbor-subscribe-to-events
  url: https://artifacts.apis.io/goharbor/skills/goharbor-subscribe-to-events.md
slug: goharbor
tags:
- Container Registry
- Containers
- Artifacts
- Vulnerability Scanning
- Supply Chain Security
- OCI
- Open Source
- Kubernetes
- DevOps
- Replication
website: https://goharbor.io/
---
