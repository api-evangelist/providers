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
  band: agent-aware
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 77
  human_in_the_loop: 1
  name: Aptible Agentic Access
  operation_count: 225
  slug: aptible-agentic-access
  summary_line: 225 operations · 77 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: The Aptible authentication and identity service at auth.aptible.com. A HAL+JSON API exposing organizations, sessions, tokens, OAuth clients, users, U2F trusted facets and SSH key pre-authorizations, p
  name: Aptible Auth API
  slug: auth
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Accounts API from Aptible — 4 operation(s) for accounts.
  name: Aptible Accounts API
  phrasing_intents:
  - id: ListAccountsForStack
    intent: List accounts in a stack
    question: Which accounts belong to a particular stack?
  - id: ListAccounts
    intent: List all accounts in the organization
    question: What accounts exist across the whole organization?
  - id: CreateAccount
    intent: Create an account
    question: How do I create a new account for a user?
  - id: DeleteAccount
    intent: Delete an account
    question: How do I delete an account?
  - id: GetAccount
    intent: Show an account by ID
    question: What are the details of a specific account?
  - id: PatchAccount
    intent: Partially update an account
    question: Can I change just an account's handle without replacing it?
  - id: UpdateAccount
    intent: Replace an account's attributes
    question: How do I overwrite an account's name or handle?
  - id: GetAccountByHandle
    intent: Find an account by handle
    question: How do I find an account from its handle?
  phrasing_ops: 8
  slug: aptible-accounts-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The actions API from Aptible — 2 operation(s) for actions.
  name: Aptible Actions API
  phrasing_intents:
  - id: action_create
    intent: Run an action on an asset
    question: How do I run a named action on an asset in an environment?
  - id: action_get
    intent: Get an action's status
    question: Has the action I triggered on an asset finished?
  phrasing_ops: 2
  slug: aptible-actions-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Apps API from Aptible — 5 operation(s) for apps.
  name: Aptible Apps API
  phrasing_intents:
  - id: ListAppsForAccount
    intent: List apps in an account
    question: Which apps belong to a particular account?
  - id: CreateApp
    intent: Create an app in an account
    question: How do I create a new app under an account?
  - id: ListApps
    intent: List all apps across the account
    question: Can I see every app across all accounts?
  - id: DeleteApp
    intent: Delete an app
    question: How do I delete an app I no longer need?
  - id: GetApp
    intent: Show an app by ID
    question: How do I see the details of one app?
  - id: PatchApp
    intent: Partially update an app
    question: Can I change just an app's handle without replacing everything?
  - id: UpdateApp
    intent: Replace an app's configuration
    question: How do I overwrite an app's whole configuration?
  - id: ListAppsForCertificate
    intent: List apps using a certificate
    question: Which apps are using a given certificate?
  phrasing_ops: 9
  slug: aptible-apps-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The assets API from Aptible — 2 operation(s) for assets.
  name: Aptible Assets API
  phrasing_intents:
  - id: asset_delete
    intent: Delete an asset
    question: How do I remove an asset from an environment?
  - id: asset_get
    intent: Get an asset in an environment
    question: What is the current state of an asset in my environment?
  - id: asset_update
    intent: Update an asset's configuration
    question: How do I change the parameters of an existing asset?
  - id: asset_create
    intent: Create an asset in an environment
    question: How do I add a new asset to an environment?
  phrasing_ops: 4
  slug: aptible-assets-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The BackupRetentionPolicies API from Aptible — 2 operation(s) for backupretentionpolicies.
  name: Aptible Backup Retention Policies API
  phrasing_intents:
  - id: ListBackupRetentionPoliciesForAccount
    intent: List backup retention policies
    question: Which backup retention policies are set on my account?
  - id: CreateBackupRetentionPolicy
    intent: Create a backup retention policy
    question: How do I keep daily backups for a set number of days?
  - id: GetBackupRetentionPolicy
    intent: Get a backup retention policy
    question: What does a specific backup retention policy keep?
  phrasing_ops: 3
  slug: aptible-backupretentionpolicies-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Backups API from Aptible — 5 operation(s) for backups.
  name: Aptible Backups API
  phrasing_intents:
  - id: ListBackups
    intent: List all backups
    question: Which backups exist across my whole account?
  - id: ListBackupsForAccount
    intent: List an account's backups
    question: What backups exist for one of my accounts?
  - id: ListBackupsForDatabase
    intent: List a database's backups
    question: What backups were taken of a particular database?
  - id: ListCopiesForBackup
    intent: List copies of a backup
    question: Where are the copies of a given backup stored?
  - id: GetBackup
    intent: Show a backup's details
    question: What are the details of one specific backup?
  phrasing_ops: 5
  slug: aptible-backups-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Certificates API from Aptible — 2 operation(s) for certificates.
  name: Aptible Certificates API
  phrasing_intents:
  - id: ListCertificatesForAccount
    intent: List certificates on an account
    question: Which SSL certificates are attached to my Aptible account?
  - id: CreateCertificate
    intent: Add a certificate to an account
    question: How do I upload a new SSL certificate to an account?
  - id: DeleteCertificate
    intent: Delete a certificate
    question: How do I remove a certificate from an account?
  - id: GetCertificate
    intent: Show a certificate
    question: What are the details of one certificate?
  - id: PatchCertificate
    intent: Partially update a certificate
    question: Can I change just the ARN of a certificate?
  - id: UpdateCertificate
    intent: Replace a certificate's attributes
    question: How do I overwrite a certificate's attributes in full?
  phrasing_ops: 6
  slug: aptible-certificates-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Claims API from Aptible — 3 operation(s) for claims.
  name: Aptible Claims API
  phrasing_intents:
  - id: CreateClaimForAccount
    intent: Reserve a claim handle for an account
    question: How do I reserve a handle for a claim on one of my accounts?
  - id: CreateClaim
    intent: Reserve a claim handle
    question: How do I reserve a claim handle without an account?
  - id: CreateClaimForType
    intent: Reserve a claim handle for a claim type
    question: What does the create-claim endpoint do for a given claim type?
  phrasing_ops: 3
  slug: aptible-claims-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The CodeScanResults API from Aptible — 2 operation(s) for codescanresults.
  name: Aptible Code Scan Results API
  phrasing_intents:
  - id: ListCodeScanResultsForApp
    intent: List an app's code scan results
    question: What code scan results have been found for my app?
  - id: CreateCodeScanResult
    intent: Record a code scan result for an app
    question: How do I report a code scan result for an app?
  - id: DeleteCodeScanResult
    intent: Delete a code scan result
    question: How do I remove a code scan result?
  - id: GetCodeScanResult
    intent: Get one code scan result
    question: What did a specific code scan result find?
  phrasing_ops: 4
  slug: aptible-codescanresults-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Configurations API from Aptible — 3 operation(s) for configurations.
  name: Aptible Configurations API
  phrasing_intents:
  - id: ListConfigurationsForApp
    intent: List an app's configurations
    question: What environment variables are set on my app's configurations?
  - id: CreateConfigurationForApp
    intent: Set an app's environment variables
    question: How do I set environment variables on an app?
  - id: ListConfigurationsForDatabase
    intent: List a database's configurations
    question: What configurations does my database have?
  - id: CreateConfigurationForDatabase
    intent: Set a database's environment variables
    question: How do I set environment variables on a database?
  - id: DeleteConfiguration
    intent: Delete a configuration
    question: How do I delete a configuration?
  - id: GetConfiguration
    intent: Show a configuration
    question: What environment variables does a specific configuration contain?
  phrasing_ops: 6
  slug: aptible-configurations-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The connections API from Aptible — 2 operation(s) for connections.
  name: Aptible Connections API
  phrasing_intents:
  - id: connection_create
    intent: Connect an outgoing asset to an asset
    question: How do I connect a database to an app in Aptible?
  - id: connection_delete
    intent: Delete an asset connection
    question: How do I disconnect an outgoing asset from an app?
  - id: connection_get
    intent: Get a connection between assets
    question: What is the status of a connection between two assets?
  phrasing_ops: 3
  slug: aptible-connections-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Containers API from Aptible — 4 operation(s) for containers.
  name: Aptible Containers API
  phrasing_intents:
  - id: ListContainersForRelease
    intent: List containers on a release
    question: Which containers are deployed on a particular release?
  - id: GetContainer
    intent: Get a container
    question: What are the details of one container?
  - id: ListContainersForLogDrain
    intent: List containers using a log drain
    question: Which containers send logs to a given log drain?
  - id: ListContainersForMetricDrain
    intent: List containers using a metric drain
    question: Which containers send metrics to a given metric drain?
  phrasing_ops: 4
  slug: aptible-containers-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Databases API from Aptible — 5 operation(s) for databases.
  name: Aptible Databases API
  phrasing_intents:
  - id: ListDatabasesForAccount
    intent: List databases in an account
    question: Which databases belong to my account?
  - id: CreateDatabase
    intent: Create a database in an account
    question: How do I spin up a new database for my account?
  - id: ListReplicasForDatabase
    intent: List replica databases of a database
    question: What replica databases exist for my database?
  - id: ListDatabases
    intent: List all databases
    question: Which databases exist across my whole account?
  - id: DeleteDatabase
    intent: Delete a database
    question: How do I delete a database I no longer need?
  - id: GetDatabase
    intent: Get a database by ID
    question: How do I look up a database by its ID?
  - id: PatchDatabase
    intent: Partially update a database
    question: Can I change just the backup setting of a database?
  - id: UpdateDatabase
    intent: Replace a database's attributes
    question: How do I fully replace a database's configuration?
  phrasing_ops: 9
  slug: aptible-databases-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Deployments API from Aptible — 3 operation(s) for deployments.
  name: Aptible Deployments API
  phrasing_intents:
  - id: ListDeployments
    intent: List all deployments
    question: Which deployments exist across my whole account?
  - id: ListDeploymentsForApp
    intent: List an app's deployments
    question: What deployments has a particular app had?
  - id: GetDeployment
    intent: Show a deployment
    question: What are the details of one deployment?
  phrasing_ops: 3
  slug: aptible-deployments-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DiskAttachments API from Aptible — 5 operation(s) for diskattachments.
  name: Aptible Disk Attachments API
  phrasing_intents:
  - id: ListDiskAttachmentsForAccount
    intent: List disk attachments on an account
    question: Which persistent disks are attached to my account?
  - id: ListDiskAttachmentsForService
    intent: List disk attachments on a service
    question: What disks are attached to a particular service?
  - id: ListDiskAttachmentsForPersistentDisk
    intent: List disk attachments on a disk
    question: Which services is a given persistent disk attached to?
  - id: ListDiskAttachments
    intent: List all disk attachments
    question: Can I see every disk attachment across the whole platform?
  - id: GetDiskAttachment
    intent: Get a disk attachment
    question: How do I look up one disk attachment by ID?
  phrasing_ops: 5
  slug: aptible-diskattachments-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Disks API from Aptible — 2 operation(s) for disks.
  name: Aptible Disks API
  phrasing_intents:
  - id: ListDisksForAccount
    intent: List an account's disks
    question: Which disks are attached to my account?
  - id: GetDisk
    intent: Show a disk
    question: What are the details of one disk?
  phrasing_ops: 2
  slug: aptible-disks-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The environments API from Aptible — 5 operation(s) for environments.
  name: Aptible Environments API
  phrasing_intents:
  - id: environment_get_assets
    intent: List an environment's assets
    question: What assets are deployed in my environment?
  - id: environment_get_allowed_asset_bundles
    intent: List an environment's allowed asset bundles
    question: Which asset bundles can I deploy to an environment?
  - id: environment_get_connections
    intent: List an environment's connections
    question: Which connections does an environment have?
  - id: environment_delete
    intent: Delete an environment
    question: How do I delete an environment?
  - id: environment_get
    intent: Get an environment
    question: What are the details of an environment?
  - id: environment_update
    intent: Rename or update an environment
    question: How do I rename an environment?
  - id: environment_create
    intent: Create an environment
    question: How do I create a new environment?
  phrasing_ops: 7
  slug: aptible-environments-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The EphemeralContainers API from Aptible — 3 operation(s) for ephemeralcontainers.
  name: Aptible Ephemeral Containers API
  phrasing_intents:
  - id: ListEphemeralContainersForEphemeralSession
    intent: List ephemeral containers in a session
    question: Which ephemeral containers ran in a given ephemeral session?
  - id: GetEphemeralContainer
    intent: Get an ephemeral container
    question: What are the details of one ephemeral container?
  - id: ListEphemeralContainersForLogDrain
    intent: List ephemeral containers for a log drain
    question: Which ephemeral containers feed a particular log drain?
  phrasing_ops: 3
  slug: aptible-ephemeralcontainers-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The EphemeralSessions API from Aptible — 3 operation(s) for ephemeralsessions.
  name: Aptible Ephemeral Sessions API
  phrasing_intents:
  - id: ListEphemeralSessionsForApp
    intent: List ephemeral sessions for an app
    question: Which ephemeral sessions have been created on my app?
  - id: GetEphemeralSession
    intent: Get an ephemeral session
    question: What are the details of one ephemeral session?
  - id: ListEphemeralSessionsForOperation
    intent: List ephemeral sessions for an operation
    question: Which ephemeral sessions belong to a given operation?
  phrasing_ops: 3
  slug: aptible-ephemeralsessions-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Images API from Aptible — 4 operation(s) for images.
  name: Aptible Images API
  phrasing_intents:
  - id: ListDatabaseImages
    intent: List database images
    question: Which database images can I use for new apps?
  - id: GetDatabaseImage
    intent: Get a database image
    question: What version and size does a specific database image have?
  - id: ListImagesForApp
    intent: List an app's images
    question: Which images are deployed to a particular app?
  - id: GetImage
    intent: Get an image
    question: What are the details of a specific image?
  phrasing_ops: 4
  slug: aptible-images-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The IntrusionDetectionReports API from Aptible — 4 operation(s) for intrusiondetectionreports.
  name: Aptible Intrusion Detection Reports API
  phrasing_intents:
  - id: ListIntrustionDetectionReportsForStack
    intent: List intrusion detection reports for a stack
    question: What intrusion detection reports have been generated for my stack?
  - id: GetIntrustionDetectionReportCsvDownload
    intent: Get a CSV download link for an intrusion report
    question: How do I download an intrusion detection report as CSV?
  - id: GetIntrustionDetectionReportPdfDownload
    intent: Get a PDF download link for an intrusion report
    question: Can I download an intrusion detection report as a PDF?
  - id: GetIntrustionDetectionReport
    intent: Get an intrusion detection report
    question: What does a specific intrusion detection report contain?
  phrasing_ops: 4
  slug: aptible-intrusiondetectionreports-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The LlmGatewayConfigurations API from Aptible — 2 operation(s) for llmgatewayconfigurations.
  name: Aptible Llm Gateway Configurations API
  phrasing_intents:
  - id: ListLlmGatewayConfigurations
    intent: List LLM Gateway configurations
    question: Which organizations have an AI Gateway configuration?
  - id: CreateLlmGatewayConfiguration
    intent: Enroll an organization in the AI Gateway
    question: How do I enroll my organization in the AI Gateway?
  - id: UpdateLlmGatewayConfiguration
    intent: Change an LLM Gateway spend limit
    question: Can I raise the monthly spend limit on an AI Gateway configuration?
  phrasing_ops: 3
  slug: aptible-llmgatewayconfigurations-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The LlmKeys API from Aptible — 5 operation(s) for llmkeys.
  name: Aptible Llm Keys API
  phrasing_intents:
  - id: ListLlmKeysForAccount
    intent: List LLM keys for an account
    question: Which LLM keys does a particular account have?
  - id: RevokeLlmKey
    intent: Revoke an LLM key
    question: How do I revoke an LLM key so it can't be used anymore?
  - id: GetLlmKey
    intent: Get an LLM key
    question: What are the details of one LLM key?
  - id: ListLlmKeys
    intent: List all LLM keys across the account
    question: Which LLM keys exist across every account?
  - id: GetLlmKeyUsage
    intent: Get LLM key usage over a date range
    question: How many tokens has a given LLM key used over a period?
  - id: GetLlmKeyRequests
    intent: List requests made with an LLM key
    question: What API requests has a particular LLM key made?
  phrasing_ops: 6
  slug: aptible-llmkeys-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The LlmPolicies API from Aptible — 5 operation(s) for llmpolicies.
  name: Aptible Llm Policies API
  phrasing_intents:
  - id: ListLlmPoliciesForAccount
    intent: List an account's LLM policies
    question: Which large language model policies apply to a given account?
  - id: CreateOrUpdateLlmPolicy
    intent: Set an account's LLM policy
    question: How do I restrict which large language models an account can use?
  - id: ListLlmPolicies
    intent: List all LLM policies
    question: What LLM policies exist across all accounts?
  - id: GetLlmPolicy
    intent: Get an LLM policy
    question: What models does a specific LLM policy allow?
  - id: GetLlmPolicyUsage
    intent: Get LLM policy usage
    question: How much has a language model policy been used over a date range?
  phrasing_ops: 5
  slug: aptible-llmpolicies-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The LogDrains API from Aptible — 2 operation(s) for logdrains.
  name: Aptible Log Drains API
  phrasing_intents:
  - id: ListLogDrainsForAccount
    intent: List log drains for an account
    question: Which log drains are configured for my account?
  - id: CreateLogDrain
    intent: Create a log drain for an account
    question: How do I send my app logs to a syslog host?
  - id: DeleteLogDrain
    intent: Delete a log drain
    question: How do I stop sending logs to a drain?
  - id: GetLogDrain
    intent: Get a log drain
    question: What host and port is a particular log drain configured to?
  - id: PatchLogDrain
    intent: Partially update a log drain
    question: Can I change just the apps a log drain sends to?
  - id: UpdateLogDrain
    intent: Replace a log drain's attributes
    question: How do I overwrite all attributes of a log drain?
  phrasing_ops: 6
  slug: aptible-logdrains-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Maintenances API from Aptible — 2 operation(s) for maintenances.
  name: Aptible Maintenances API
  phrasing_intents:
  - id: GetMaintenanceApps
    intent: List apps with maintenance deadlines
    question: Which apps are scheduled for maintenance?
  - id: GetMaintenanceDatabases
    intent: List databases with maintenance deadlines
    question: Which databases are scheduled for maintenance?
  phrasing_ops: 2
  slug: aptible-maintenances-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The MetricDrains API from Aptible — 2 operation(s) for metricdrains.
  name: Aptible Metric Drains API
  phrasing_intents:
  - id: ListMetricDrainsForAccount
    intent: List an account's metric drains
    question: Which metric drains are configured for my account?
  - id: CreateMetricDrain
    intent: Create a metric drain
    question: How do I send my account's metrics to a new destination?
  - id: GetMetricDrain
    intent: Get a metric drain
    question: What type and configuration does a specific metric drain have?
  phrasing_ops: 3
  slug: aptible-metricdrains-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The operations API from Aptible — 18 operation(s) for operations.
  name: Aptible Operations API
  phrasing_intents:
  - id: operation_get
    intent: Get an operation in an organization
    question: How do I check the status of an operation inside my organization?
  - id: operation_update
    intent: Update an operation's status
    question: Can I change the status of an operation I already created?
  - id: ListOperationsForPersistentDisk
    intent: List operations on a persistent disk
    question: Which operations have run on a particular persistent disk?
  - id: CreateOperationForPersistentDisk
    intent: Create an operation on a persistent disk
    question: How do I create a new operation on a persistent disk?
  - id: GetOperation
    intent: Get an operation by ID
    question: How do I look up a single operation by its ID?
  - id: PatchOperation
    intent: Partially update an operation
    question: Can I partially update an operation's attributes?
  - id: UpdateOperation
    intent: Cancel an operation
    question: Can I cancel an operation that is still running?
  - id: GetOperationLogs
    intent: Get a log download URL for an operation
    question: Where do I download the logs of a completed operation?
  phrasing_ops: 32
  slug: aptible-operations-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The organizations API from Aptible — 4 operation(s) for organizations.
  name: Aptible Organizations API
  phrasing_intents:
  - id: organization_get_environments
    intent: List an organization's environments
    question: Which environments belong to an organization?
  - id: organization_delete
    intent: Delete an organization
    question: How do I delete an organization?
  - id: organization_get
    intent: Get an organization
    question: What are the details of an organization?
  - id: organization_update
    intent: Update an organization
    question: How do I rename an organization?
  - id: organization_list
    intent: List organizations
    question: Which organizations exist in my account?
  - id: organization_get_operations
    intent: List an organization's operations
    question: What operations have run on an organization?
  phrasing_ops: 6
  slug: aptible-organizations-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Permissions API from Aptible — 3 operation(s) for permissions.
  name: Aptible Permissions API
  phrasing_intents:
  - id: ListPermissionsForAccount
    intent: List permissions on an account
    question: What permissions are granted to users on my account?
  - id: CreatePermission
    intent: Grant a role a permission on an account
    question: How do I give a role a new permission on an account?
  - id: ListPermissions
    intent: List all permissions in the platform
    question: What permissions exist across the whole platform?
  - id: DeletePermission
    intent: Revoke a permission
    question: How do I revoke a permission from a role?
  - id: GetPermission
    intent: Get a permission by ID
    question: What scope does a specific permission have?
  phrasing_ops: 5
  slug: aptible-permissions-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The PersistentDisks API from Aptible — 2 operation(s) for persistentdisks.
  name: Aptible Persistent Disks API
  phrasing_intents:
  - id: ListPersistentDisksForAccount
    intent: List persistent disks for an account
    question: Which persistent disks does my Aptible account have?
  - id: GetPersistentDisk
    intent: Get a persistent disk
    question: What are the details of one persistent disk?
  phrasing_ops: 2
  slug: aptible-persistentdisks-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Plans API from Aptible — 2 operation(s) for plans.
  name: Aptible Plans API
  phrasing_intents:
  - id: ListPlans
    intent: List available plans
    question: Which plans are available to buy?
  - id: GetPlan
    intent: Get a plan's details
    question: What does a particular plan include?
  phrasing_ops: 2
  slug: aptible-plans-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Releases API from Aptible — 2 operation(s) for releases.
  name: Aptible Releases API
  phrasing_intents:
  - id: ListReleasesForService
    intent: List a service's releases
    question: What releases have been deployed to my service?
  - id: GetRelease
    intent: Get a release
    question: What is the status of a specific release?
  phrasing_ops: 2
  slug: aptible-releases-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Root API from Aptible — 1 operation(s) for root.
  name: Aptible Root API
  phrasing_intents:
  - id: GetRoot
    intent: Get the Aptible API root
    question: What top-level collections does the Aptible API offer?
  phrasing_ops: 1
  slug: aptible-root-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Services API from Aptible — 3 operation(s) for services.
  name: Aptible Services API
  phrasing_intents:
  - id: ListServicesForAccount
    intent: List services in an account
    question: Which services are running in my account?
  - id: ListServicesForApp
    intent: List services in an app
    question: What services does an app have?
  - id: GetServiceWithOperationStatus
    intent: Get a service with its operation status
    question: Is a service's current release still in progress?
  - id: PatchService
    intent: Change a service's attributes
    question: Can I turn on zero-downtime for one service without touching its other settings?
  - id: UpdateService
    intent: Replace a service's attributes
    question: Can I override a service's restart-free scaling and zero-downtime settings in a single request?
  phrasing_ops: 5
  slug: aptible-services-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The ServiceSizingPolicies API from Aptible — 4 operation(s) for servicesizingpolicies.
  name: Aptible Service Sizing Policies API
  phrasing_intents:
  - id: ListServiceSizingPoliciesForAccount
    intent: List sizing policies for an account
    question: What service sizing policies are configured across my account?
  - id: ListServiceSizingPoliciesForService
    intent: List sizing policies for a service
    question: Which sizing policies apply to one service?
  - id: CreateServiceSizingPolicy
    intent: Create a sizing policy for a service
    question: How do I set up autoscaling for a service with a sizing policy?
  - id: UpdateServiceSizingPolicy
    intent: Update a service's sizing policy
    question: How do I change the scaling thresholds on a service?
  - id: DeleteServiceSizingPolicy
    intent: Delete a service's sizing policy
    question: How do I remove the sizing policy from a service?
  - id: GetServiceSizingPolicy
    intent: Get a sizing policy by ID
    question: What thresholds does a specific sizing policy use?
  phrasing_ops: 6
  slug: aptible-servicesizingpolicies-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Settings API from Aptible — 5 operation(s) for settings.
  name: Aptible Settings API
  phrasing_intents:
  - id: ListSettingsForApp
    intent: List an app's settings
    question: What settings are configured for my app?
  - id: CreateSettingForApp
    intent: Set a setting on an app
    question: How do I add a new setting to an app?
  - id: ListSettingsForDatabase
    intent: List a database's settings
    question: What settings does my database have?
  - id: CreateSettingForDatabase
    intent: Set a setting on a database
    question: How do I add a new setting to a database?
  - id: ListSettingsForService
    intent: List a service's settings
    question: What settings are configured for my service?
  - id: CreateSettingForService
    intent: Set a setting on a service
    question: How do I add a new setting to a service?
  - id: ListSettingsForVhost
    intent: List a vhost's settings
    question: What settings does my vhost have?
  - id: CreateSettingForVhost
    intent: Set a setting on a vhost
    question: How do I add a new setting to a vhost?
  phrasing_ops: 9
  slug: aptible-settings-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Sources API from Aptible — 4 operation(s) for sources.
  name: Aptible Sources API
  phrasing_intents:
  - id: ListSources
    intent: List sources
    question: Which sources are available to me?
  - id: GetSource
    intent: Show a source
    question: What are the details of one source?
  - id: ListAppsForSource
    intent: List apps on a source
    question: Which apps belong to a source?
  - id: ListDeploymentsForSource
    intent: List deployments on a source
    question: Which deployments belong to a source?
  phrasing_ops: 4
  slug: aptible-sources-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The SshPortalConnections API from Aptible — 2 operation(s) for sshportalconnections.
  name: Aptible Ssh Portal Connections API
  phrasing_intents:
  - id: ListSshPortalConnectionsForOperation
    intent: List SSH portal connections for an operation
    question: Which SSH portal connections are open for my operation?
  - id: CreateSshPortalConnection
    intent: Create an SSH portal connection for an operation
    question: How do I give a user SSH access to my operation through the portal?
  - id: GetSshPortalConnection
    intent: Get an SSH portal connection
    question: What public key and command does a specific SSH portal connection use?
  phrasing_ops: 3
  slug: aptible-sshportalconnections-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Stacks API from Aptible — 2 operation(s) for stacks.
  name: Aptible Stacks API
  phrasing_intents:
  - id: ListStacks
    intent: List stacks
    question: Which stacks do I have access to?
  - id: GetStack
    intent: Show a stack
    question: What are the details of one stack?
  phrasing_ops: 2
  slug: aptible-stacks-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The System API from Aptible — 1 operation(s) for system.
  name: Aptible System API
  phrasing_intents:
  - id: get_healthcheck
    intent: Check the system health
    question: Is the Aptible system up and responding?
  phrasing_ops: 1
  slug: aptible-system-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Tool API from Aptible — 1 operation(s) for tool.
  name: Aptible Tool API
  phrasing_intents:
  - id: callTool
    intent: Query a tool server
    question: How do I send a command to a tool server?
  phrasing_ops: 1
  slug: aptible-tool-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Tools API from Aptible — 1 operation(s) for tools.
  name: Aptible Tools API
  phrasing_intents:
  - id: getTools
    intent: List incident response tools
    question: Which tools are available for incident response?
  phrasing_ops: 1
  slug: aptible-tools-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The utilities API from Aptible — 2 operation(s) for utilities.
  name: Aptible Utilities API
  phrasing_intents:
  - id: get_user
    intent: Get the current user
    question: Who am I logged in as?
  - id: get_user_role
    intent: Check my role in an organization
    question: What role do I have in a given organization?
  phrasing_ops: 2
  slug: aptible-utilities-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Vhosts API from Aptible — 5 operation(s) for vhosts.
  name: Aptible Vhosts API
  phrasing_intents:
  - id: ListVhostsForAccount
    intent: List a service account's vhosts
    question: Which vhosts belong to a given service account?
  - id: ListVhostsForApp
    intent: List an app's vhosts
    question: What vhosts are attached to a particular app?
  - id: ListVhostsForCertificate
    intent: List vhosts using a certificate
    question: Which vhosts are associated with a given certificate?
  - id: ListVhostsForService
    intent: List a service's vhosts
    question: Which vhosts are attached to a particular service?
  - id: CreateVhost
    intent: Create a vhost on a service
    question: How do I add a new vhost to a service?
  - id: DeleteVhost
    intent: Delete a vhost
    question: How do I remove a vhost from a service?
  - id: GetVhost
    intent: Show a vhost
    question: What certificate and container port does a specific vhost use?
  - id: PatchVhost
    intent: Partially update a vhost
    question: Can I change just a vhost's user domain without resending everything?
  phrasing_ops: 9
  slug: aptible-vhosts-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The VpcPeers API from Aptible — 2 operation(s) for vpcpeers.
  name: Aptible Vpc Peers API
  phrasing_intents:
  - id: ListVpcPeersForStack
    intent: List VPC peers on a stack
    question: Which VPC peers are connected to my stack?
  - id: GetVpcPeer
    intent: Get a VPC peer
    question: What are the details of one VPC peer?
  phrasing_ops: 2
  slug: aptible-vpcpeers-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The worker API from Aptible — 1 operation(s) for worker.
  name: Aptible Worker API
  phrasing_intents:
  - id: worker_health_check
    intent: Report a worker's health status
    question: How does a worker report that it is still running?
  phrasing_ops: 1
  slug: aptible-worker-api
- baseURL: https://auth.aptible.com
  baseurl_source: declared
  description: The Activity Reports API from Aptible — 3 operation(s) for activity reports.
  name: Aptible Activity Reports API
  phrasing_intents:
  - id: ListActivityReportsForAccount
    intent: List an account's activity reports
    question: What activity reports have been generated for my account?
  - id: GetActivityReportDownload
    intent: Get a download link for an activity report
    question: How do I download an activity report?
  - id: GetActivityReport
    intent: Show an activity report
    question: What details are in a specific activity report?
  phrasing_ops: 3
  slug: aptible-activity-reports-api
- baseURL: https://auth.aptible.com
  baseurl_source: declared
  description: The Database Credentials API from Aptible — 2 operation(s) for database credentials.
  name: Aptible Database Credentials API
  phrasing_intents:
  - id: ListDatabaseCredentialsForDatabase
    intent: List a database's credentials
    question: What credentials exist for a given database?
  - id: GetDatabaseCredential
    intent: Get a database credential
    question: How do I look up the details of one database credential?
  phrasing_ops: 2
  slug: aptible-database-credentials-api
- baseURL: https://auth.aptible.com
  baseurl_source: declared
  description: The Vpn Tunnels API from Aptible — 2 operation(s) for vpn tunnels.
  name: Aptible Vpn Tunnels API
  phrasing_intents:
  - id: ListVpnTunnelsForStack
    intent: List a stack's VPN tunnels
    question: Which VPN tunnels are attached to my stack?
  - id: GetVpnTunnel
    intent: Get a VPN tunnel
    question: What are the details of one VPN tunnel?
  phrasing_ops: 2
  slug: aptible-vpn-tunnels-api
artifact_total: 117
collections:
- collection_type: open
  name: Aptible API v1 Accounts API
  slug: open-aptible-accounts-api
- collection_type: open
  name: Cloud Actions API
  slug: open-aptible-actions-api
- collection_type: open
  name: Aptible API v1 Activity Reports API
  slug: open-aptible-activityreports-api
- collection_type: open
  name: Aptible API v1 Apps API
  slug: open-aptible-apps-api
- collection_type: open
  name: Cloud Assets API
  slug: open-aptible-assets-api
- collection_type: open
  name: Aptible API v1 Backup Retention Policies API
  slug: open-aptible-backupretentionpolicies-api
- collection_type: open
  name: Aptible API v1 Backups API
  slug: open-aptible-backups-api
- collection_type: open
  name: Aptible API v1 Certificates API
  slug: open-aptible-certificates-api
- collection_type: open
  name: Aptible API v1 Claims API
  slug: open-aptible-claims-api
- collection_type: open
  name: Aptible API v1 Code Scan Results API
  slug: open-aptible-codescanresults-api
- collection_type: open
  name: Aptible API v1 Configurations API
  slug: open-aptible-configurations-api
- collection_type: open
  name: Cloud Connections API
  slug: open-aptible-connections-api
- collection_type: open
  name: Aptible API v1 Containers API
  slug: open-aptible-containers-api
- collection_type: open
  name: Aptible API v1 Database Credentials API
  slug: open-aptible-databasecredentials-api
- collection_type: open
  name: Aptible API v1 Databases API
  slug: open-aptible-databases-api
- collection_type: open
  name: Aptible API v1 Deployments API
  slug: open-aptible-deployments-api
- collection_type: open
  name: Aptible API v1 Disk Attachments API
  slug: open-aptible-diskattachments-api
- collection_type: open
  name: Aptible API v1 Disks API
  slug: open-aptible-disks-api
- collection_type: open
  name: Cloud Environments API
  slug: open-aptible-environments-api
- collection_type: open
  name: Aptible API v1 Ephemeral Containers API
  slug: open-aptible-ephemeralcontainers-api
- collection_type: open
  name: Aptible API v1 Ephemeral Sessions API
  slug: open-aptible-ephemeralsessions-api
- collection_type: open
  name: Aptible API v1 Images API
  slug: open-aptible-images-api
- collection_type: open
  name: Aptible API v1 Intrusion Detection Reports API
  slug: open-aptible-intrusiondetectionreports-api
- collection_type: open
  name: Aptible API v1 Llm Gateway Configurations API
  slug: open-aptible-llmgatewayconfigurations-api
- collection_type: open
  name: Aptible API v1 Llm Keys API
  slug: open-aptible-llmkeys-api
- collection_type: open
  name: Aptible API v1 Llm Policies API
  slug: open-aptible-llmpolicies-api
- collection_type: open
  name: Aptible API v1 Log Drains API
  slug: open-aptible-logdrains-api
- collection_type: open
  name: Aptible API v1 Maintenances API
  slug: open-aptible-maintenances-api
- collection_type: open
  name: Aptible API v1 Metric Drains API
  slug: open-aptible-metricdrains-api
- collection_type: open
  name: Aptible Operations API
  slug: open-aptible-operations-api
- collection_type: open
  name: Cloud Organizations API
  slug: open-aptible-organizations-api
- collection_type: open
  name: Aptible API v1 Permissions API
  slug: open-aptible-permissions-api
- collection_type: open
  name: Aptible API v1 Persistent Disks API
  slug: open-aptible-persistentdisks-api
- collection_type: open
  name: Aptible API v1 Plans API
  slug: open-aptible-plans-api
- collection_type: open
  name: Aptible API v1 Releases API
  slug: open-aptible-releases-api
- collection_type: open
  name: Aptible API v1 Root API
  slug: open-aptible-root-api
- collection_type: open
  name: Aptible API v1 Services API
  slug: open-aptible-services-api
- collection_type: open
  name: Aptible API v1 Service Sizing Policies API
  slug: open-aptible-servicesizingpolicies-api
- collection_type: open
  name: Aptible API v1 Settings API
  slug: open-aptible-settings-api
- collection_type: open
  name: Aptible API v1 Sources API
  slug: open-aptible-sources-api
- collection_type: open
  name: Aptible API v1 Ssh Portal Connections API
  slug: open-aptible-sshportalconnections-api
- collection_type: open
  name: Aptible API v1 Stacks API
  slug: open-aptible-stacks-api
- collection_type: open
  name: Cloud System API
  slug: open-aptible-system-api
- collection_type: open
  name: Tool API
  slug: open-aptible-tool-api
- collection_type: open
  name: Tool Tools API
  slug: open-aptible-tools-api
- collection_type: open
  name: Cloud Utilities API
  slug: open-aptible-utilities-api
- collection_type: open
  name: Aptible API v1 Vhosts API
  slug: open-aptible-vhosts-api
- collection_type: open
  name: Aptible API v1 Vpc Peers API
  slug: open-aptible-vpcpeers-api
- collection_type: open
  name: Aptible API v1 Vpn Tunnels API
  slug: open-aptible-vpntunnels-api
- collection_type: open
  name: Cloud Worker API
  slug: open-aptible-worker-api
common:
- group: operate
  href: https://artifacts.apis.io/aptible/rate-limits/aptible-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aptible-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aptible/plans/aptible-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aptible-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/aptible/capabilities/aptible-capability-edges.yml
  title: Aptible Business Capability Map
  type: CapabilityMap
  url: capabilities/aptible-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/aptible/overlays/aptible-cloud-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aptible-cloud-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/aptible/cloud-api-clients/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/aptible/cloud-api-clients/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/aptible/cloud-api-clients/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/aptible/agentic-access/aptible-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aptible-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aptible/security/aptible-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aptible-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aptible/security/aptible-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aptible-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aptible/authentication/aptible-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aptible-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.aptible.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.aptible.com/docs/getting-started/home
- group: docs
  title: ''
  type: Documentation
  url: https://www.aptible.com/docs/getting-started/home
- group: docs
  title: ''
  type: APIReference
  url: https://www.aptible.com/docs/reference/aptible-cli/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://www.aptible.com/docs/getting-started/deploy-starter-template/overview
- group: operate
  title: ''
  type: Support
  url: https://app.aptible.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.aptible.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aptible
- group: operate
  title: ''
  type: Roadmap
  url: https://portal.productboard.com/aptible/2-aptible-roadmap-portal/tabs/10-in-progress
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aptible.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.aptible.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.aptible.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aptible.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aptible.com/legal/privacy-statement
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aptible.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.aptible.com/docs/core-concepts/security-compliance/overview
- group: auth
  title: ''
  type: Security
  url: https://www.aptible.com/legal/responsible-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/aptible/security/aptible-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aptible-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.aptible.com/changelog
- group: operate
  href: https://artifacts.apis.io/aptible/changelog/aptible-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aptible-changelog.yml
- group: operate
  title: ''
  type: SLA
  url: https://www.aptible.com/legal/service-level-agreement
- group: build
  href: https://artifacts.apis.io/aptible/packages/aptible-packages.yml
  title: ''
  type: Packages
  url: packages/aptible-packages.yml
- group: build
  href: https://artifacts.apis.io/aptible/packages/aptible-packages.yml
  title: ''
  type: SDKs
  url: packages/aptible-packages.yml
- group: build
  href: https://artifacts.apis.io/aptible/cli/aptible-cli.yml
  title: ''
  type: CLI
  url: cli/aptible-cli.yml
- group: agent
  href: https://artifacts.apis.io/aptible/mcp/aptible-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aptible-mcp.yml
- group: build
  href: https://artifacts.apis.io/aptible/mcp/aptible-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aptible-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aptible/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/aptible/llms/aptible-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aptible-llms.txt
- group: design
  href: https://artifacts.apis.io/aptible/conventions/aptible-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aptible-conventions.yml
- group: design
  href: https://artifacts.apis.io/aptible/errors/aptible-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aptible-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aptible/lifecycle/aptible-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aptible-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aptible/conformance/aptible-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aptible-conformance.yml
- group: design
  href: https://artifacts.apis.io/aptible/data-model/aptible-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aptible-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/aptible/terms/aptible-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aptible-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aptible/privacy/aptible-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aptible-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aptible/compliance/aptible-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aptible-compliance.yml
- group: other
  href: https://artifacts.apis.io/aptible/eligibility/aptible-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aptible-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aptible/ai-preferences/aptible-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aptible-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aptible/data-license/aptible-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aptible-data-license.yml
created: '2026-08-06'
description: Aptible is a Platform as a Service (PaaS) built for teams that have to prove security and compliance, not just ship. It deploys web apps, managed databases (PostgreSQL, MySQL, Redis, Elasticsearch, InfluxDB, RabbitMQ, SFTP) and AI workloads onto isolated, dedicated AWS infrastructure with encryption, host hardening, DDoS protection, managed host intrusion detection and vulnerability scanning enforced by default. Aptible ships HIPAA Business Associate Agreements, HITRUST R2 inheritance, SOC 2, PCI DSS and PIPEDA support alongside a Security & Compliance Dashboard, and more recently an LLM Gateway (400+ models behind one compliant API, with audit logging, spend limits and model access policies) and an MCP Gateway that governs how teams and agents reach MCP servers. The platform is driven by a public HAL+JSON REST API at api.aptible.com, an auth service at auth.aptible.com, a Ruby CLI, a Terraform provider, and generated Go/Ruby/Python client libraries.
finops:
- has_sources: true
  method: derived
  name: Aptible Finops
  primary_unit: gb ram/hour
  service_category: ''
  slug: aptible-finops
  template: false
image: https://framerusercontent.com/assets/sM8ECTApfoCzQMGmPJrKL9qxMFo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp-gateway.aptible.com; 38 tools listed.
  name: Aptible MCP Server
  slug: aptible-mcp-yml
modified: '2026-08-06'
name: Aptible
nav: Providers
network: true
overview: 'Aptible publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including Accounts API, Actions API, Apps API, and 48 more. Tagged areas include Company, Platform-as-a-Service, Cloud Infrastructure, Deployment, and Managed Database.


  The Aptible catalog on APIs.io includes 1 Spectral governance ruleset.


  Aptible''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 43 more developer resources.'
plans:
- name: Aptible Plans Pricing
  plan_count: 10
  slug: aptible-plans-pricing
- name: Aptible Price Estimates
  plan_count: 0
  slug: aptible-price-estimates
random_paper: 17
rate_limits:
- limit_count: 0
  name: Aptible Rate Limits
  slug: aptible-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Aptible API Rules
  rule_count: 60
  severity_counts:
    error: 35
    hint: 0
    info: 12
    warn: 13
  slug: aptible-rules
score:
  band: strong
  composite: 64.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: base
      contribution: -1.95
      facet: open_source
      score: 42.4
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 61.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.68
  coverage:
    artifact_dirs: 42
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 53.2
    developer_ergonomics: 69.2
    discoverability: 78.6
    operational_transparency: 52.4
  open_source:
    applies: true
    score: 42.4
  previous_composite: 64.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 80.0
      derived: 0
      marker_coverage: 0.0
      total: 50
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
    score: 22.2
screenshot: https://apis.io/screenshots/aptible/aptible-2026-08-07T161518.png
security:
- kind: authentication
  name: Aptible Authentication
  slug: aptible-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Aptible Domain Security
  slug: aptible-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Aptible Vulnerability Disclosure
  slug: aptible-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Aptible Trust Center
  slug: aptible-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
skill_count: 5
skills:
- name: Deploy an app on Aptible
  slug: aptible-deploy-an-app
  url: https://artifacts.apis.io/aptible/skills/aptible-deploy-an-app.md
- name: Govern the Aptible LLM Gateway
  slug: aptible-govern-the-llm-gateway
  url: https://artifacts.apis.io/aptible/skills/aptible-govern-the-llm-gateway.md
- name: Provision and connect to an Aptible database
  slug: aptible-provision-a-database
  url: https://artifacts.apis.io/aptible/skills/aptible-provision-a-database.md
- name: Pull Aptible compliance evidence
  slug: aptible-pull-compliance-evidence
  url: https://artifacts.apis.io/aptible/skills/aptible-pull-compliance-evidence.md
- name: Scale an Aptible service and watch the operation
  slug: aptible-scale-and-observe-a-service
  url: https://artifacts.apis.io/aptible/skills/aptible-scale-and-observe-a-service.md
slug: aptible
tags:
- Company
- Platform-as-a-Service
- Cloud Infrastructure
- Deployment
- Managed Database
- Security
- Compliance
- HIPAA
- DevOps
- AI Gateway
- MCP
website: https://www.aptible.com/
---
