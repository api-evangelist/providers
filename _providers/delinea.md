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
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 510
  human_in_the_loop: 28
  name: Delinea Agentic Access
  operation_count: 1037
  slug: delinea-agentic-access
  summary_line: 1037 operations · 510 acting · 28 human-in-the-loop
api_count: 1
apis:
- description: REST API for Delinea Secret Server enabling programmatic management of privileged credentials, secrets, folders, permissions, and session recording. Supports Bearer token, OAuth 2.0, and Windows Integ
  name: Secret Server REST API
  slug: secret-server-api
- description: REST API for Delinea DevOps Secrets Vault (DSV), a cloud-native secrets management service for DevOps pipelines. Provides endpoints for secrets CRUD, token management, role-based access control, encry
  name: DevOps Secrets Vault API
  slug: devops-secrets-vault-api
- description: Platform-level REST API for Delinea's unified cloud platform enabling OAuth 2.0 authentication, role and group management, service account operations, and integration with Secret Server through the pl
  name: Delinea Platform API
  slug: platform-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Activate Licenses
  name: Delinea Activations API
  phrasing_intents:
  - id: ActivationsService_Activate
    intent: Activate Secret Server online
    question: How do I activate Secret Server online with my details?
  phrasing_ops: 1
  slug: delinea-activations-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: AdvancedConfigSettingsController
  name: Delinea AdvancedConfigSettings API
  phrasing_intents:
  - id: AdvancedConfigSettingsService_Delete
    intent: Delete an advanced configuration setting
    question: How do I remove an advanced config setting I no longer need?
  - id: AdvancedConfigSettingsService_Get
    intent: List advanced configuration settings
    question: What advanced configuration settings are currently stored?
  - id: AdvancedConfigSettingsService_Put
    intent: Update an advanced configuration setting
    question: How do I change the value of an existing advanced config setting?
  - id: AdvancedConfigSettingsService_Post
    intent: Create an advanced configuration setting
    question: How do I add a new advanced configuration setting?
  phrasing_ops: 4
  slug: delinea-advancedconfigsettings-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain app clients
  name: Delinea AppClients API
  phrasing_intents:
  - id: AppClientsService_GetClient
    intent: Get an app client
    question: How do I look up an app client by ID?
  - id: AppClientsService_UpdateClient
    intent: Update an app client's redirect URI
    question: How do I change the redirect URI of an existing app client?
  - id: AppClientsService_DeleteClient
    intent: Delete an app client
    question: How do I remove an app client I no longer use?
  - id: AppClientsService_Stub
    intent: Get default values for a new app client
    question: What default values does a new app client start with?
  - id: AppClientsService_CreateClient
    intent: Create an app client
    question: How do I register a new app client with a redirect URI?
  phrasing_ops: 5
  slug: delinea-appclients-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain users
  name: Delinea ApplicationAccounts API
  phrasing_intents:
  - id: ApplicationAccountsService_LookupAccount
    intent: Search application accounts
    question: Which application accounts are set up in Secret Server?
  phrasing_ops: 1
  slug: delinea-applicationaccounts-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: ApplicationRequestController
  name: Delinea ApplicationRequest API
  phrasing_intents:
  - id: ApplicationRequestService_SearchRequestsByStatus
    intent: List application access requests by status
    question: Which application access requests have I made?
  - id: ApplicationRequestService_GetRequestByDeviceId
    intent: Get an application access request
    question: What are the details of one application access request?
  - id: ApplicationRequestService_UpdateRequest
    intent: Update an application access request
    question: Can I change an application access request after it's submitted?
  - id: ApplicationRequestService_GetAudits
    intent: List audits of application access requests
    question: What has been logged about my application access requests?
  phrasing_ops: 4
  slug: delinea-applicationrequest-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: AppStateController
  name: Delinea AppState API
  phrasing_intents:
  - id: AppStateService_GetAppState
    intent: Get application setup state
    question: What setup state does the application need before I can use it?
  phrasing_ops: 1
  slug: delinea-appstate-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Create Bulk Secret Operations
  name: Delinea BulkSecretOperations API
  phrasing_intents:
  - id: BulkSecretOperationsService_AddSharePermissionsToSecrets
    intent: Add share permissions to many secrets
    question: How do I grant the same share permissions to a batch of secrets at once?
  - id: BulkSecretOperationsService_AssignSecretsToSite
    intent: Assign secrets to a site
    question: How do I move a batch of secrets to a different site?
  - id: BulkSecretOperationsService_AssignSecretsToJumpboxRoute
    intent: Assign secrets to a jumpbox route
    question: How do I route many secrets through a specific jumpbox route?
  - id: BulkSecretOperationsService_AssignSecretsToSecretPolicy
    intent: Assign secrets to a secret policy
    question: How do I apply a secret policy to a group of secrets?
  - id: BulkSecretOperationsService_ChangeSecretsPasswordsRemotely
    intent: Change passwords on many secrets remotely
    question: How do I rotate the passwords of several secrets at once?
  - id: BulkSecretOperationsService_ConvertSecretsToSecretType
    intent: Convert many secrets to a different type
    question: How do I convert a batch of secrets to a different type?
  - id: BulkSecretOperationsService_DeactivateSecrets
    intent: Deactivate multiple secrets
    question: How do I deactivate several secrets at once?
  - id: BulkSecretOperationsService_DisableAutoChangeSecrets
    intent: Disable auto-change on secrets
    question: How do I stop secrets from auto-changing?
  phrasing_ops: 31
  slug: delinea-bulksecretoperations-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Export and Import Bundles
  name: Delinea Bundle API
  phrasing_intents:
  - id: BundleService_GetExport
    intent: Export a bundle for discovery
    question: How do I export a bundle for use in discovery sources?
  phrasing_ops: 1
  slug: delinea-bundle-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain lists of options
  name: Delinea CategorizedLists API
  phrasing_intents:
  - id: CategorizedListsService_GetList
    intent: Get a categorized list
    question: How do I look up one categorized list by ID?
  - id: CategorizedListsService_UpdateList
    intent: Update a categorized list
    question: Can I rename a categorized list or change its settings?
  - id: CategorizedListsService_DeleteList
    intent: Delete a categorized list
    question: How do I delete a categorized list?
  - id: CategorizedListsService_GetListItems
    intent: List a categorized list's options
    question: What options are in a categorized list?
  - id: CategorizedListsService_UpdateItemsInList
    intent: Update several options in a list
    question: How do I edit multiple options in a categorized list at once?
  - id: CategorizedListsService_AddItemsToList
    intent: Add options to a list
    question: How do I add several new options to a categorized list?
  - id: CategorizedListsService_RemoveItemsFromList
    intent: Clear all options from a list
    question: How do I wipe every option out of a categorized list?
  - id: CategorizedListsService_RemoveItemFromList
    intent: Remove one option from a list
    question: How do I delete a single option from a categorized list?
  phrasing_ops: 18
  slug: delinea-categorizedlists-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Character Sets used in password requirements
  name: Delinea CharacterSets API
  phrasing_intents:
  - id: CharacterSetsService_SearchCharacterSets
    intent: Search character sets
    question: Which character sets are available for password generation?
  - id: CharacterSetsService_Create
    intent: Create a character set
    question: How do I define a custom character set for passwords?
  - id: CharacterSetsService_Get
    intent: Get a character set
    question: What characters are in a specific character set?
  - id: CharacterSetsService_Patch
    intent: Update a character set
    question: Can I change the characters in an existing character set?
  - id: CharacterSetsService_GetSiteAudits
    intent: Audit character sets
    question: Who changed a character set and when?
  phrasing_ops: 5
  slug: delinea-charactersets-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View cloud diagnostics information
  name: Delinea CloudDiagnostics API
  phrasing_intents:
  - id: CloudDiagnosticsService_GetBackgroundProcesses
    intent: Get background process information
    question: What background processes are running on the server?
  - id: CloudDiagnosticsService_GetLongRunningTasks
    intent: List long running tasks
    question: Which long running tasks are still running?
  - id: CloudDiagnosticsService_RecycleBackgroundProcesses
    intent: Recycle background processes
    question: How do I restart the background processes?
  - id: CloudDiagnosticsService_ClearLongRunningTask
    intent: Clear a long running task
    question: How do I clear a stuck long running task?
  phrasing_ops: 4
  slug: delinea-clouddiagnostics-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Secret Server Configuration
  name: Delinea Configuration API
  phrasing_intents:
  - id: ConfigurationService_GetSamlIdentityProviderConfiguration
    intent: Get a SAML identity provider configuration
    question: What are the settings of a SAML identity provider?
  - id: ConfigurationService_DeleteSamlConfigurationIdentityProvider
    intent: Delete a SAML identity provider
    question: How do I remove a SAML identity provider?
  - id: ConfigurationService_GetConfigurationState
    intent: Check my configuration permissions
    question: Which configuration permissions do I have?
  - id: ConfigurationService_GetConfigurationAudit
    intent: Audit system configuration changes
    question: Who changed the system configuration and when?
  - id: ConfigurationService_GetGeneralConfigurationV3
    intent: Get general configuration
    question: What are the general settings of the system?
  - id: ConfigurationService_GetSettingsMenu
    intent: Get the admin settings menu
    question: What settings menu does the admin see?
  - id: ConfigurationService_GetLocalPasswordConfiguration
    intent: Get local password policy settings
    question: What are the local user password requirements?
  - id: ConfigurationService_PatchLocalPasswordConfiguration
    intent: Update local password policy settings
    question: How do I change the local password policy?
  phrasing_ops: 84
  slug: delinea-configuration-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: ConnectionManagerSettingsController
  name: Delinea ConnectionManagerSettings API
  phrasing_intents:
  - id: ConnectionManagerSettingsService_Get
    intent: Get Connection Manager settings
    question: What settings does the connection manager use for secret connections?
  phrasing_ops: 1
  slug: delinea-connectionmanagersettings-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: DependencyChangerController
  name: Delinea DependencyChanger API
  phrasing_intents:
  - id: DependencyChangerService_GetDependencyChangers
    intent: List dependency changers
    question: Which dependency changers are set up in Secret Server?
  - id: DependencyChangerService_GetDependencyChanger
    intent: Get a dependency changer
    question: What settings does one dependency changer have?
  - id: DependencyChangerService_PatchDependencyChanger
    intent: Update a dependency changer
    question: How do I change the settings of an existing dependency changer?
  - id: DependencyChangerService_GetDependencyChangerSettings
    intent: Get dependency changer settings
    question: What are the global settings for dependency changers?
  - id: DependencyChangerService_GetDependencyChangerScripts
    intent: List dependency changer scripts
    question: Which scripts are used by dependency changers?
  - id: DependencyChangerService_GetDependencyChangerScanFields
    intent: Get fields a dependency changer scans
    question: What fields does a dependency changer scan for?
  - id: DependencyChangerService_CreateDependencyChanger
    intent: Create a dependency changer
    question: How do I create a new dependency changer?
  phrasing_ops: 7
  slug: delinea-dependencychanger-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Manage secrets that are synced to DSV Tenants.
  name: Delinea DevOpsSecretsVaultSync API
  phrasing_intents:
  - id: DevOpsSecretsVaultSyncService_GetSyncStatuses
    intent: List DevOps secrets sync statuses
    question: Which tenants are my secrets syncing to, and when did they last sync?
  - id: DevOpsSecretsVaultSyncService_GetSyncStatus
    intent: Get one DevOps sync status
    question: What is the current status of a specific DevOps sync map?
  - id: DevOpsSecretsVaultSyncService_CreateSync
    intent: Create a DevOps secrets sync
    question: How do I sync a Secret Server secret to a DevOps Secrets Vault tenant?
  - id: DevOpsSecretsVaultSyncService_SyncSecret
    intent: Sync a secret to DevOps Secrets Vault
    question: How do I push a Secret Server secret to a DevOps Secrets Vault tenant right now?
  - id: DevOpsSecretsVaultSyncService_UpdateSync
    intent: Update a DevOps secrets sync
    question: How do I change the settings of an existing DevOps sync?
  phrasing_ops: 5
  slug: delinea-devopssecretsvaultsync-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Manage the tenants SS can communicate with in DevOps Secrets Vault.
  name: Delinea DevOpsSecretsVaultTenant API
  phrasing_intents:
  - id: DevOpsSecretsVaultTenantService_GetList
    intent: List DevOps Secrets Vault tenants
    question: Which DevOps Secrets Vault tenants exist in my account?
  - id: DevOpsSecretsVaultTenantService_Create
    intent: Create a DevOps Secrets Vault tenant
    question: How do I add a new DevOps Secrets Vault tenant?
  - id: DevOpsSecretsVaultTenantService_GetTenant
    intent: Get a DevOps Secrets Vault tenant
    question: What are the details of one DevOps Secrets Vault tenant?
  - id: DevOpsSecretsVaultTenantService_Update
    intent: Update a DevOps Secrets Vault tenant
    question: How do I change an existing DevOps Secrets Vault tenant?
  - id: DevOpsSecretsVaultTenantService_GetTenantStub
    intent: Get a blank DevOps Secrets Vault tenant model
    question: What fields does a new DevOps Secrets Vault tenant need?
  - id: DevOpsSecretsVaultTenantService_GetTenantAudits
    intent: List DevOps Secrets Vault tenant audit logs
    question: Who changed DevOps Secrets Vault tenants and when?
  phrasing_ops: 6
  slug: delinea-devopssecretsvaulttenant-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View diagnostics information
  name: Delinea Diagnostics API
  phrasing_intents:
  - id: DiagnosticsService_GetDiagnosticInformation
    intent: Get diagnostic information
    question: What diagnostic information does Secret Server report about itself?
  - id: DiagnosticsService_GetConnectivityReport
    intent: Get the connectivity report
    question: How do I check whether the server can reach its endpoints?
  - id: DiagnosticsService_GetAppSettingsV2
    intent: Get the application settings
    question: What application settings are configured on the server?
  - id: DiagnosticsService_GetLogCollections
    intent: List log collections
    question: Which log collections are available on-prem?
  - id: DiagnosticsService_GetQuartzJobs
    intent: List Quartz jobs
    question: What scheduled Quartz jobs are running on the server?
  - id: DiagnosticsService_GetGeneralLogs
    intent: Get general logs
    question: Where do I find the general server logs?
  - id: DiagnosticsService_GetSystemLogs
    intent: Get system logs
    question: What system-level logs does the server produce?
  - id: DiagnosticsService_GetDiscoveryLogs
    intent: Get discovery logs
    question: Where are the discovery logs for the server?
  phrasing_ops: 18
  slug: delinea-diagnostics-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View diagnostics information
  name: Delinea DiagnosticsV2 API
  phrasing_intents:
  - id: DiagnosticsV2Service_SearchSystemLog
    intent: Search the system log
    question: How do I find system log entries for troubleshooting?
  phrasing_ops: 1
  slug: delinea-diagnosticsv2-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: DiscoveryController
  name: Delinea Discovery API
  phrasing_intents:
  - id: DiscoveryService_GetDiscoverySourceScanner
    intent: Get a scanner on a discovery source
    question: Which scanner is attached to a discovery source?
  - id: DiscoveryService_RemoveDiscoverySourceScanner
    intent: Remove a scanner from a discovery source
    question: How do I detach a scanner from a discovery source?
  - id: DiscoveryService_GetAccountRule
    intent: Get a discovery account rule
    question: What does a discovery account rule look like?
  - id: DiscoveryService_DeleteAccountRule
    intent: Delete a discovery account rule
    question: How do I delete an account rule from discovery?
  - id: DiscoveryService_UpdateAccountRule
    intent: Update a discovery account rule
    question: Can I change an existing discovery account rule?
  - id: DiscoveryService_GetDependencyRule
    intent: Get a discovery dependency rule
    question: What does a discovery dependency rule contain?
  - id: DiscoveryService_DeleteDependencyRule
    intent: Delete a discovery dependency rule
    question: How do I delete a dependency rule from discovery?
  - id: DiscoveryService_UpdateDependencyRule
    intent: Update a discovery dependency rule
    question: Can I change an existing discovery dependency rule?
  phrasing_ops: 80
  slug: delinea-discovery-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain Distributed Engine integrations
  name: Delinea DistributedEngine API
  phrasing_intents:
  - id: DistributedEngineService_GetDistributedEngineConfiguration
    intent: Get the distributed engine configuration
    question: What distributed engine settings are currently configured?
  - id: DistributedEngineService_PatchDistributedEngineConfiguration
    intent: Update the distributed engine configuration
    question: How do I change the distributed engine settings?
  - id: DistributedEngineService_SearchSiteConnectors
    intent: List site connectors
    question: Which site connectors can the distributed engine use to reach sites?
  - id: DistributedEngineService_GetSiteConnector
    intent: Get a site connector
    question: How do I look up one site connector by id?
  - id: DistributedEngineService_UpdateSiteConnector
    intent: Update a site connector
    question: How do I change a site connector's settings?
  - id: DistributedEngineService_GetSiteConnectorStub
    intent: Get a site connector stub
    question: Can I get a placeholder site connector for a queue type?
  - id: DistributedEngineService_GetSiteConnectorCredentials
    intent: Get a site connector's credentials
    question: Where do I find the credentials used by a site connector?
  - id: DistributedEngineService_SearchEngines
    intent: List distributed engines
    question: Which distributed engines are registered and what are their statuses?
  phrasing_ops: 29
  slug: delinea-distributedengine-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: DomainNameIndexController
  name: Delinea DomainNameIndex API
  phrasing_intents:
  - id: DomainNameIndexService_TruncateDomainNameIndex
    intent: Clear the domain name index
    question: How do I wipe every domain name index record out of Secret Server?
  - id: DomainNameIndexService_GetDomainNameIndex
    intent: Search the domain name index
    question: Which domains were discovered by a particular discovery source?
  - id: DomainNameIndexService_UpdateDomainNameIndex
    intent: Update a domain name index record
    question: How do I change the settings of an existing domain name index?
  - id: DomainNameIndexService_CreateDomainNameIndex
    intent: Create a domain name index
    question: How do I add a new domain name index to the index?
  - id: DomainNameIndexService_ExpireSingleDomainNameIndex
    intent: Expire one domain name index
    question: How do I expire a single domain name index record?
  - id: DomainNameIndexService_ExpireAllDomainNameIndex
    intent: Expire all domain name index records
    question: How do I expire every domain name index record at once?
  - id: DomainNameIndexService_DeleteSingleDomainNameIndex
    intent: Delete one domain name index
    question: How do I delete a single domain name index record?
  phrasing_ops: 7
  slug: delinea-domainnameindex-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain dual controls
  name: Delinea DualControls API
  phrasing_intents:
  - id: DualControlsService_Get
    intent: Get a dual control
    question: What approval groups and type does a given dual control have?
  - id: DualControlsService_Update
    intent: Update a dual control
    question: How do I change the approval groups on a dual control?
  - id: DualControlsService_Delete
    intent: Delete a dual control
    question: Can I remove a dual control by ID?
  - id: DualControlsService_GetAllReports
    intent: Get a dual control's state
    question: What is the current state of a dual control on an item?
  - id: DualControlsService_SearchDualControls
    intent: Search dual controls
    question: Which dual controls exist for a given item?
  - id: DualControlsService_Create
    intent: Create a dual control
    question: How do I create a dual control that requires approval groups?
  - id: DualControlsService_GetTypes
    intent: List dual control types
    question: What dual control types are available?
  - id: DualControlsService_Stub
    intent: Get default values for a dual control
    question: What default values does a new dual control start with?
  phrasing_ops: 9
  slug: delinea-dualcontrols-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View enterprise related data
  name: Delinea Enterprise API
  phrasing_intents:
  - id: EnterpriseService_GetRequestData
    intent: Get an enterprise search request
    question: How do I look up one enterprise search request by ID?
  - id: EnterpriseService_SearchRequestData
    intent: Search for enterprise data
    question: How do I search enterprise data with a filter?
  phrasing_ops: 2
  slug: delinea-enterprise-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: EventPipelineController
  name: Delinea EventPipeline API
  phrasing_intents:
  - id: EventPipelineService_GetEventPipeline
    intent: Get one event pipeline
    question: How do I see the steps of a single event pipeline?
  - id: EventPipelineService_UpdateEventPipelines
    intent: Update an event pipeline
    question: How do I change the steps of an existing event pipeline?
  - id: EventPipelineService_GetEventPipelines
    intent: List event pipelines
    question: Which event pipelines exist in my policy?
  - id: EventPipelineService_GetEventPipelineSummaries
    intent: Summarize event pipelines
    question: Can I get a quick summary of each event pipeline?
  - id: EventPipelineService_GetEventPipelineStub
    intent: Get a blank event pipeline template
    question: Can I get a blank event pipeline to fill in?
  - id: EventPipelineService_GetEventPipelineRuns
    intent: List runs of an event pipeline
    question: How do I see the history of a pipeline's runs?
  - id: EventPipelineService_CreateEventPipelines
    intent: Create an event pipeline
    question: How do I create a new event pipeline?
  - id: EventPipelineService_ReorderPipeline
    intent: Reorder steps in an event pipeline
    question: How do I change the order of steps in an event pipeline?
  phrasing_ops: 9
  slug: delinea-eventpipeline-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: EventPipelineAuditController
  name: Delinea EventPipelineAudit API
  phrasing_intents:
  - id: EventPipelineAuditService_GetAllPipelineAndPolicyAudits
    intent: List pipeline and policy audit entries
    question: Which event pipelines and policies have been audited?
  phrasing_ops: 1
  slug: delinea-eventpipelineaudit-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: EventPipelinePolicyController
  name: Delinea EventPipelinePolicy API
  phrasing_intents:
  - id: EventPipelinePolicyService_RemoveEventPipelineFromPolicy
    intent: Remove a pipeline from an event pipeline policy
    question: How do I stop a folder pipeline from running on a policy?
  - id: EventPipelinePolicyService_GetEventPipelinePolicy
    intent: Get an event pipeline policy
    question: What pipelines are assigned to a specific event pipeline policy?
  - id: EventPipelinePolicyService_UpdateEventPipelinePolicy
    intent: Update an event pipeline policy
    question: How do I change the pipelines assigned to an event pipeline policy?
  - id: EventPipelinePolicyService_AddPipelineToEventPipelinePolicy
    intent: Add a pipeline to an event pipeline policy
    question: How do I assign a new pipeline to an event pipeline policy?
  - id: EventPipelinePolicyService_GetEventPipelinePolicies
    intent: List event pipeline policies
    question: Which event pipeline policies are assigned to folders?
  - id: EventPipelinePolicyService_GetEventPipelinePolicyRuns
    intent: List runs of an event pipeline policy
    question: What runs have been executed for an event pipeline policy?
  - id: EventPipelinePolicyService_GetEventPipelinePolicyRunActivity
    intent: Get activity for an event pipeline policy run
    question: What happened during a specific run of an event pipeline policy?
  - id: EventPipelinePolicyService_GetSecretPoliciesForPipelinePolicies
    intent: List secret policies for a pipeline policy
    question: Which secret policies apply to a folder pipeline policy?
  phrasing_ops: 20
  slug: delinea-eventpipelinepolicy-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: EventPipelineSettingsController
  name: Delinea EventPipelineSettings API
  phrasing_intents:
  - id: EventPipelineSettingsService_GetEventPipelineTasks
    intent: List event pipeline tasks
    question: Which tasks run in an event pipeline?
  - id: EventPipelineSettingsService_GetEventPipelineTaskSettings
    intent: Get settings for an event pipeline task
    question: What settings does a particular event pipeline task use?
  - id: EventPipelineSettingsService_GetEventPipelineFilterSettings
    intent: Get settings for an event pipeline filter
    question: What filter settings apply to a specific event pipeline?
  - id: EventPipelineSettingsService_GetPipelineTaskOptions
    intent: List options for event pipeline tasks
    question: What task types can I use in an event pipeline?
  - id: EventPipelineSettingsService_GetPipelineFilterOptions
    intent: List options for event pipeline filters
    question: What filter types can I use in an event pipeline?
  phrasing_ops: 5
  slug: delinea-eventpipelinesettings-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: EventPipelineTriggerController
  name: Delinea EventPipelineTrigger API
  phrasing_intents:
  - id: EventPipelineTriggerService_GetEventPipelineTriggers
    intent: Get an event pipeline's triggers
    question: Which triggers are configured on an event pipeline?
  - id: EventPipelineTriggerService_GetEventPipelineStub
    intent: Create an empty event pipeline trigger stub
    question: How do I start building a new event pipeline trigger?
  - id: EventPipelineTriggerService_GetEventPipelineTriggerOptions
    intent: List event pipeline trigger options for an entity type
    question: Which trigger options are available for a given entity type?
  phrasing_ops: 3
  slug: delinea-eventpipelinetrigger-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Extended Fields provider
  name: Delinea ExtendedFields API
  phrasing_intents:
  - id: ExtendedFieldsService_GetRegexBySecret
    intent: Get extended field regex values for a secret
    question: How do I read the extended field regex values stored on a secret?
  phrasing_ops: 1
  slug: delinea-extendedfields-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain secret folders
  name: Delinea Folders API
  phrasing_intents:
  - id: FoldersService_Get
    intent: Get a secret folder
    question: How do I look up one secret folder by ID?
  - id: FoldersService_Update
    intent: Rename or move a secret folder
    question: How do I rename a folder or move it under a different parent?
  - id: FoldersService_Delete
    intent: Delete a secret folder
    question: How do I delete a folder and everything in it?
  - id: FoldersService_DissassociateTemplateToFolder
    intent: Remove a template from a folder
    question: How do I stop a folder from using a particular template?
  - id: FoldersService_UnpinFolder
    intent: Unpin a folder for the current user
    question: How do I unpin a folder from my favorites?
  - id: FoldersService_PinFolder
    intent: Pin a folder for the current user
    question: How do I pin a folder to my favorites?
  - id: FoldersService_Search
    intent: Search secret folders
    question: How do I find folders that contain a word in their name?
  - id: FoldersService_Create
    intent: Create a secret folder
    question: How do I create a new folder to organize secrets?
  phrasing_ops: 16
  slug: delinea-folders-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain user security groups
  name: Delinea Groups API
  phrasing_intents:
  - id: GroupsService_Get
    intent: Get a group by ID
    question: How do I look up a group's details by its ID?
  - id: GroupsService_Update
    intent: Update a group's name or owner
    question: How do I rename a group?
  - id: GroupsService_Delete
    intent: Delete a group
    question: How do I delete a group?
  - id: GroupsService_GetGroupUser
    intent: Check whether a user is in a group
    question: Is a particular user a member of a group?
  - id: GroupsService_RemoveUserFromGroup
    intent: Remove a user from a group
    question: How do I take a user out of a group?
  - id: GroupsService_GetRoles
    intent: List a group's roles
    question: What roles are assigned to a group?
  - id: GroupsService_CreateUserRoles
    intent: Add roles to a group
    question: How do I assign roles to a group?
  - id: GroupsService_DeleteUserRoles
    intent: Remove roles from a group
    question: How do I take roles off a group?
  phrasing_ops: 22
  slug: delinea-groups-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Secret Server HSM Configuration
  name: Delinea HsmConfiguration API
  phrasing_intents:
  - id: HsmConfigurationService_GetHsmConfigurationAudit
    intent: Audit HSM configuration changes
    question: Who changed the HSM configuration and when?
  phrasing_ops: 1
  slug: delinea-hsmconfiguration-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: InboxController
  name: Delinea Inbox API
  phrasing_intents:
  - id: InboxService_GetResource
    intent: Get an inbox template resource
    question: How do I fetch one resource used in an inbox template?
  - id: InboxService_DeleteResource
    intent: Delete an inbox template resource
    question: How do I remove an embedded resource from an inbox template?
  - id: InboxService_SearchInboxMessages
    intent: Search and filter inbox messages
    question: Can I narrow my inbox messages by read status and date range?
  - id: InboxService_GetInboxMessage
    intent: Get an inbox message
    question: How do I read the details of one inbox message?
  - id: InboxService_GetInboxMessageDataNames
    intent: List data names for inbox message types
    question: Which fields can I search on when filtering inbox messages?
  - id: InboxService_GetInboxTemplates
    intent: List inbox templates
    question: What inbox templates are available for creating inbox messages?
  - id: InboxService_CreateInboxTemplate
    intent: Create an inbox template
    question: How do I create a new inbox template for my team?
  - id: InboxService_GetInboxTemplate
    intent: Get an inbox template
    question: How do I view the fields and settings of one inbox template?
  phrasing_ops: 23
  slug: delinea-inbox-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: InboxRulesController
  name: Delinea InboxRules API
  phrasing_intents:
  - id: InboxRulesService_SubscribeCurrentUserToRule
    intent: Subscribe the current user to an inbox rule
    question: How do I subscribe myself to an inbox rule so I get its notifications?
  - id: InboxRulesService_UnsubscribeCurrentUserFromRule
    intent: Unsubscribe the current user from an inbox rule
    question: How do I stop receiving notifications from an inbox rule?
  - id: InboxRulesService_SearchInboxRules
    intent: Search inbox rules
    question: Which inbox rules apply to a given message type?
  - id: InboxRulesService_CreateInboxRule
    intent: Create an inbox rule
    question: How do I create a new inbox rule to filter incoming messages?
  - id: InboxRulesService_GetInboxRule
    intent: Get an inbox rule
    question: What conditions and actions does a specific inbox rule have?
  - id: InboxRulesService_PatchInboxRule
    intent: Update an inbox rule
    question: How do I change the conditions of an existing inbox rule?
  - id: InboxRulesService_GetInboxRuleStub
    intent: Get a blank inbox rule template
    question: Can I get an empty inbox rule template to start building a new rule?
  - id: InboxRulesService_GetInboxRuleCondition
    intent: Get an inbox rule condition
    question: What does a single condition inside an inbox rule look like?
  phrasing_ops: 16
  slug: delinea-inboxrules-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: InstallController
  name: Delinea Install API
  phrasing_intents:
  - id: InstallService_GetInitialUserSettings
    intent: Get password requirements for the initial user
    question: What password rules apply when creating the first admin user?
  - id: InstallService_CreateInitialUser
    intent: Create the initial admin user
    question: How do I create the first admin user in Secret Server?
  phrasing_ops: 2
  slug: delinea-install-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain IP Address restrictions
  name: Delinea IpAddressRestrictions API
  phrasing_intents:
  - id: IpAddressRestrictionsService_Get
    intent: Get an IP address restriction
    question: How do I look up one IP address restriction by ID?
  - id: IpAddressRestrictionsService_Update
    intent: Update an IP address restriction
    question: Can I change the range of an existing IP address restriction?
  - id: IpAddressRestrictionsService_Delete
    intent: Delete an IP address restriction
    question: How do I remove an IP address restriction?
  - id: IpAddressRestrictionsService_GetGroup
    intent: Get a group's IP restriction
    question: Which IP address restriction applies to a specific group?
  - id: IpAddressRestrictionsService_DeleteGroupIpRestriction
    intent: Remove a group's IP restriction
    question: How do I stop a group from being restricted by an IP range?
  - id: IpAddressRestrictionsService_GetUserIpRestriction
    intent: Get a user's IP restriction
    question: Which IP address restriction applies to a specific user?
  - id: IpAddressRestrictionsService_DeleteUserIpRestriction
    intent: Remove a user from an IP restriction
    question: How do I stop a user from being restricted by an IP address rule?
  - id: IpAddressRestrictionsService_Search
    intent: Search IP address restrictions
    question: Which IP address restrictions are configured in Secret Server?
  phrasing_ops: 15
  slug: delinea-ipaddressrestrictions-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: JumpboxRouteController
  name: Delinea JumpboxRoute API
  phrasing_intents:
  - id: JumpboxRouteService_DeleteJumpboxRouteLevel
    intent: Delete a jumpbox route level
    question: How do I remove a jumpbox route level at a given order?
  - id: JumpboxRouteService_PatchJumpboxRouteLevel
    intent: Edit a jumpbox route level
    question: Can I change the settings of one jumpbox route level?
  - id: JumpboxRouteService_Search
    intent: Search jumpbox routes
    question: Which jumpbox routes exist in Secret Server?
  - id: JumpboxRouteService_GetAllRoutesForUser
    intent: List jumpbox routes a user can see
    question: Which jumpbox routes are visible to the current user?
  - id: JumpboxRouteService_Get
    intent: Get a jumpbox route
    question: What are the details of one jumpbox route?
  - id: JumpboxRouteService_UpdateJumpboxRoute
    intent: Update a jumpbox route
    question: Can I change an existing jumpbox route's settings?
  - id: JumpboxRouteService_GetJumpboxAudits
    intent: Get jumpbox route audit trail
    question: Where can I see the audit trail for a jumpbox route?
  - id: JumpboxRouteService_GetAllLevels
    intent: List levels of a jumpbox route
    question: What jumpbox route levels make up a jumpbox route?
  phrasing_ops: 10
  slug: delinea-jumpboxroute-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Manage Launcher Agents and Launcher Agent Collections for Advanced Session Recording
  name: Delinea LauncherAgents API
  phrasing_intents:
  - id: LauncherAgentsService_SearchCollections
    intent: Search launcher agent collections
    question: Which launcher agent collections are configured in Secret Server?
  - id: LauncherAgentsService_CreateCollection
    intent: Create a Launcher Agent Collection
    question: How do I create a new Launcher Agent Collection?
  - id: LauncherAgentsService_Stub
    intent: Get default values for a Launcher Agent Collection
    question: What default values does a new Launcher Agent Collection start with?
  - id: LauncherAgentsService_GetByCollectionId
    intent: Get a Launcher Agent Collection
    question: What keystroke and standalone session settings does a Launcher Agent Collection have?
  - id: LauncherAgentsService_UpdateCollection
    intent: Update a Launcher Agent Collection
    question: How do I change the keystroke recording settings of a Launcher Agent Collection?
  - id: LauncherAgentsService_GetCollectionsAudit
    intent: Get the audit trail for all Launcher Agent Collections
    question: Who changed Launcher Agent Collections and when?
  - id: LauncherAgentsService_GetCollectionAudit
    intent: Get the audit trail for one Launcher Agent Collection
    question: What changes were made to a single Launcher Agent Collection?
  - id: LauncherAgentsService_SearchAgentsWithIssues
    intent: Find Launcher Agents with issues
    question: Which Launcher Agents are reporting issues?
  phrasing_ops: 14
  slug: delinea-launcheragents-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View available application launchers
  name: Delinea Launchers API
  phrasing_intents:
  - id: LaunchersService_SearchLaunchers
    intent: Search launchers
    question: How do I find the launchers configured for a particular application?
  - id: LaunchersService_Lookup
    intent: Look up launcher IDs and names
    question: Can I get just the IDs and names of launchers for a dropdown?
  - id: LaunchersService_Get
    intent: Get a launcher
    question: How do I view the full details of one launcher?
  - id: LaunchersService_SearchLauncherDetailsV2
    intent: Get launcher details for a secret
    question: Which launchers can a secret be launched through?
  - id: LaunchersService_TriggerDownload
    intent: Download the protocol handler
    question: How do I download the Secret Server protocol handler for my browser?
  - id: LaunchersService_LauncherSucceeded
    intent: Get a prepare launcher session result
    question: Did the prepare launcher session succeed?
  - id: LaunchersService_GetLauncherType
    intent: Get a custom launcher type
    question: How do I view the details of a custom launcher type?
  - id: LaunchersService_PatchLauncherType
    intent: Update a custom launcher type
    question: How do I change the settings of a custom launcher type?
  phrasing_ops: 12
  slug: delinea-launchers-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: LicenseController
  name: Delinea License API
  phrasing_intents:
  - id: LicenseService_Get
    intent: Check the license for connection manager use
    question: Is my Secret Server license valid for the connection manager?
  phrasing_ops: 1
  slug: delinea-license-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: MetadataController
  name: Delinea Metadata API
  phrasing_intents:
  - id: MetadataService_DeleteMetadata
    intent: Delete a metadata field value
    question: How do I remove a metadata value and its history from an item?
  - id: MetadataService_SearchMetadata
    intent: Search metadata values
    question: What metadata values are stored on a given item?
  - id: MetadataService_SearchMetadataHistory
    intent: Search metadata history
    question: Where can I see the history of metadata changes on an item?
  - id: MetadataService_GetFieldSections
    intent: List metadata sections on an item
    question: Which metadata sections contain values for a particular item?
  - id: MetadataService_GetFields
    intent: List metadata sections and fields
    question: What metadata sections and fields exist in Secret Server?
  - id: MetadataService_CreateMetadata
    intent: Set or update a metadata value
    question: How do I store metadata on an item?
  - id: MetadataService_UpdateMetadata
    intent: Update or create a metadata value
    question: Can I update an existing metadata value or create it if missing?
  - id: MetadataService_UpdateMetadataFieldSection
    intent: Update a metadata field section
    question: How do I rename or reconfigure a metadata section?
  phrasing_ops: 8
  slug: delinea-metadata-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: MobileController
  name: Delinea Mobile API
  phrasing_intents:
  - id: MobileService_GetMobileConfiguration
    intent: Get the mobile configuration
    question: What mobile configuration does the mobile app need to connect?
  phrasing_ops: 1
  slug: delinea-mobile-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Expire the current user session
  name: Delinea OAuthExpiration API
  phrasing_intents:
  - id: OAuthExpirationService_ExpireSession
    intent: End the current user session
    question: How do I log myself out of Secret Server?
  phrasing_ops: 1
  slug: delinea-oauthexpiration-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain one time passwords
  name: Delinea OneTimePasswordCode API
  phrasing_intents:
  - id: OneTimePasswordCodeService_Get
    intent: Get one-time password codes for a secret
    question: How do I get the one-time password codes for a secret?
  phrasing_ops: 1
  slug: delinea-onetimepasswordcode-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Password Requirements
  name: Delinea PasswordRequirements API
  phrasing_intents:
  - id: PasswordRequirementsService_SearchPasswordRequirements
    intent: Search password requirements
    question: How do I find the password requirements configured in Secret Server?
  - id: PasswordRequirementsService_Create
    intent: Create a password requirement
    question: How do I add a new password requirement?
  - id: PasswordRequirementsService_Get
    intent: Get a password requirement
    question: What rules does one password requirement contain?
  - id: PasswordRequirementsService_Patch
    intent: Update a password requirement
    question: How do I change the name of an existing password requirement?
  - id: PasswordRequirementsService_GetAuditsAsync
    intent: Get the audit trail of a password requirement
    question: Who changed a password requirement and when?
  - id: PasswordRequirementsService_UpdateRules
    intent: Replace the rules of a password requirement
    question: How do I overwrite all the rules on a password requirement?
  phrasing_ops: 6
  slug: delinea-passwordrequirements-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and configure Privilege Behavior Analytics
  name: Delinea PbaConfiguration API
  phrasing_intents:
  - id: PbaConfigurationService_GetPbaConfiguration
    intent: Get the PBAs configuration
    question: What PBA configuration is currently set up?
  - id: PbaConfigurationService_UpdatePbaConfiguration
    intent: Update the PBAs configuration
    question: How do I change the PBA configuration?
  - id: PbaConfigurationService_GetHistoricalImportStatus
    intent: Check the status of a PBA historical import
    question: Has the PBA historical import finished?
  - id: PbaConfigurationService_ProcessPbaHistoryImport
    intent: Import PBA historical data
    question: How do I import historical PBA data?
  - id: PbaConfigurationService_TestPbaConnection
    intent: Test the connection to the PBA
    question: Is the connection to the PBA working?
  - id: PbaConfigurationService_ConfirmPbaPair
    intent: Confirm the PBA key pair
    question: How do I confirm the PBA key pair?
  - id: PbaConfigurationService_SyncPbaMetadata
    intent: Sync PBA metadata
    question: How do I sync PBA metadata?
  phrasing_ops: 7
  slug: delinea-pbaconfiguration-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain Platform integration
  name: Delinea Platform API
  phrasing_intents:
  - id: PlatformService_UnlinkDomainGroup
    intent: Disable a linked domain group
    question: How do I unlink a domain group from Platform so it stops syncing?
  - id: PlatformService_SearchPlatformForGroups
    intent: Search external groups in Platform
    question: Which external groups can I link to Platform?
  - id: PlatformService_GetPlatformDirectories
    intent: List Platform directories
    question: What directories are connected to Platform?
  - id: PlatformService_GetDirectoryGroupMembers
    intent: List members of a linked group
    question: Who are the members of a group linked to Platform?
  - id: PlatformService_QueryPlatformUsersGroups
    intent: Search Platform users and groups
    question: Which external users and groups exist in Platform?
  - id: PlatformService_GetSynchronizationStatus
    intent: Check Platform sync status
    question: Is Platform synchronization currently running?
  - id: PlatformService_GetProvisionStatus
    intent: Check Platform provisioning status
    question: Has Platform been provisioned yet?
  - id: PlatformService_GetProvisionRequestedDate
    intent: Get the Platform provisioning request date
    question: When was Platform provisioning requested?
  phrasing_ops: 15
  slug: delinea-platform-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Retrieve and update SSH and RDP proxy configurations
  name: Delinea Proxy API
  phrasing_intents:
  - id: ProxyService_DeleteTerminalClientOverrides
    intent: Delete an SSH Terminal client override
    question: How do I remove an SSH Terminal client override by its ID?
  - id: ProxyService_UpdateTerminalClientOverrides
    intent: Update an SSH Terminal client override
    question: Can I change the IP range of an existing SSH Terminal client override?
  - id: ProxyService_GetSshProxyConfiguration
    intent: Get the SSH proxy configuration
    question: What ports and settings does the SSH proxy use?
  - id: ProxyService_PatchSshProxyConfiguration
    intent: Update the SSH proxy configuration
    question: Can I turn off password hiding on the SSH proxy?
  - id: ProxyService_GetRdpProxyConfiguration
    intent: Get the RDP proxy configuration
    question: What port is the RDP proxy running on?
  - id: ProxyService_PatchRdpProxyConfiguration
    intent: Update the RDP proxy configuration
    question: Can I enable remote host certificate validation for the RDP proxy?
  - id: ProxyService_GetExplanations
    intent: Explain SSH and RDP proxy features
    question: What does the SSH proxy do, and how does it differ from the SSH terminal?
  - id: ProxyService_GetAudits
    intent: List proxy audit events
    question: Who changed the SSH proxy settings and when?
  phrasing_ops: 23
  slug: delinea-proxy-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View Password Changing Settings
  name: Delinea RemotePasswordChanging API
  phrasing_intents:
  - id: RemotePasswordChangingService_GetPasswordType
    intent: Get a remote password changing password type
    question: How do I look up the settings of one remote password changing password type?
  - id: RemotePasswordChangingService_UpdatePasswordType
    intent: Update a remote password changing password type
    question: How do I change the exit command of an existing remote password changing password type?
  - id: RemotePasswordChangingService_DeletePasswordType
    intent: Delete a remote password changing password type
    question: How do I remove a remote password changing password type?
  - id: RemotePasswordChangingService_GetCustomCommands
    intent: List password change custom commands
    question: What custom commands, like pre- and post-change scripts, are defined for a password type?
  - id: RemotePasswordChangingService_UpdateCustomCommand
    intent: Update a password change custom command
    question: Can I change the script a password type runs before changing its password?
  - id: RemotePasswordChangingService_DeleteCustomCommand
    intent: Delete a password change custom command
    question: Can I remove a custom command from a password type?
  - id: RemotePasswordChangingService_GetPasswordTypeList
    intent: List remote password changing password types
    question: Which password types are available for remote password changing?
  - id: RemotePasswordChangingService_CreatePasswordType
    intent: Create a remote password changing password type
    question: How do I create a new password type for remote password changing?
  phrasing_ops: 13
  slug: delinea-remotepasswordchanging-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain Reports
  name: Delinea Reports API
  phrasing_intents:
  - id: ReportsService_GetReportDetail
    intent: Get a report's definition
    question: What SQL does a specific report run?
  - id: ReportsService_UpdateReport
    intent: Update a report's definition
    question: How do I change the SQL behind an existing report?
  - id: ReportsService_Delete
    intent: Delete a report (v1)
    question: How do I delete a report using the v1 API?
  - id: ReportsService_DeleteV2
    intent: Delete a report (v2)
    question: Can I delete a report with the v2 endpoint?
  - id: ReportsService_GetReportCategory
    intent: Get a report category
    question: What reports belong to a given category?
  - id: ReportsService_DeleteReportCategory
    intent: Delete a report category
    question: How can I get rid of a report category I no longer use?
  - id: ReportsService_UpdateReportCategory
    intent: Update a report category (v1)
    question: Can I rename a report category with the v1 API?
  - id: ReportsService_DeleteReportCategoryV2
    intent: Delete a report category (v2)
    question: How do I delete a report category using the v2 API?
  phrasing_ops: 39
  slug: delinea-reports-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: REST API Doc Services
  name: Delinea RestApiDocs API
  phrasing_intents:
  - id: RestApiDocsService_GetRestApiServices
    intent: List REST API service names
    question: Which REST API services does Secret Server expose?
  phrasing_ops: 1
  slug: delinea-restapidocs-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View User Role Audits
  name: Delinea RoleAudit API
  phrasing_intents:
  - id: RoleAuditService_GetRoleAudits
    intent: Search role audits
    question: Who changed roles in Secret Server recently?
  phrasing_ops: 1
  slug: delinea-roleaudit-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain User Roles
  name: Delinea Roles API
  phrasing_intents:
  - id: RolesService_Get
    intent: Get a role
    question: How do I look up a role's details by its ID?
  - id: RolesService_Update
    intent: Update a role
    question: How do I rename an existing role?
  - id: RolesService_GetAll
    intent: Search roles
    question: Which roles are assigned to a particular user?
  - id: RolesService_Create
    intent: Create a role
    question: How do I create a new role with a name?
  - id: RolesService_GetRoleGroups
    intent: List a role's assigned groups
    question: Which groups is a given role assigned to?
  - id: RolesService_GetRolePermissions
    intent: List a role's assigned permissions
    question: What permissions does a role currently have assigned?
  - id: RolesService_UpdatePermissions
    intent: Replace a role's permissions
    question: How do I replace all the permissions on a role?
  - id: RolesService_GetAllRolePermissionsByType
    intent: List unassigned permissions for a role
    question: Which permissions are still unassigned to a role of a given type?
  phrasing_ops: 10
  slug: delinea-roles-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: ScheduleController
  name: Delinea Schedule API
  phrasing_intents:
  - id: ScheduleService_GetSchedule
    intent: Get a recurring schedule
    question: What are the details of a recurring schedule?
  - id: ScheduleService_UpdateSchedule
    intent: Update a recurring schedule
    question: Can I change the constraints on a recurring schedule?
  - id: ScheduleService_CreateSchedule
    intent: Create a recurring schedule
    question: How do I create a recurring schedule with its constraints?
  phrasing_ops: 3
  slug: delinea-schedule-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View Scripts
  name: Delinea Script API
  phrasing_intents:
  - id: ScriptService_SearchScriptsV2
    intent: Search user scripts
    question: Which PowerShell, SQL or SSH scripts are stored in Secret Server?
  - id: ScriptService_CreateScript
    intent: Create a user script
    question: How do I add a new PowerShell script to Secret Server?
  - id: ScriptService_SearchScriptCategory
    intent: Search script categories
    question: What script categories exist in Secret Server?
  - id: ScriptService_GetScript
    intent: Get a user script
    question: How do I read the full definition of one script?
  - id: ScriptService_GetScriptHistoryItem
    intent: Get an older version of a script
    question: Can I retrieve a previous version of a script from history?
  - id: ScriptService_SearchScriptAudit
    intent: Search script audit
    question: Who changed a script and when?
  - id: ScriptService_SearchScriptUsage
    intent: Search where a script is used
    question: Where is a particular script being used?
  - id: ScriptService_UpdateScript
    intent: Update a user script
    question: How do I change the definition of an existing script?
  phrasing_ops: 12
  slug: delinea-script-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain SDK Client Accounts
  name: Delinea SdkClientAccounts API
  phrasing_intents:
  - id: SdkClientAccountsService_SearchClientAccounts
    intent: Search SDK client accounts
    question: Which SDK client accounts are set up for my applications?
  - id: SdkClientAccountsService_CreateClientAccount
    intent: Create an SDK client account
    question: How do I create an SDK client account for my app?
  - id: SdkClientAccountsService_Get
    intent: Get an SDK client account
    question: What rule and description does a given SDK client account have?
  - id: SdkClientAccountsService_UpdateClientAccount
    intent: Update an SDK client account
    question: Can I change the name of an existing SDK client account?
  - id: SdkClientAccountsService_GetEnabled
    intent: Check the SDK client account state
    question: Is the SDK client account currently enabled?
  - id: SdkClientAccountsService_ToggleEnabled
    intent: Toggle the SDK client account state
    question: Can I disable the SDK client account temporarily?
  - id: SdkClientAccountsService_Revoke
    intent: Revoke an SDK client account
    question: How do I revoke an SDK client account?
  phrasing_ops: 7
  slug: delinea-sdkclientaccounts-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View SDK Client Audits
  name: Delinea SdkClientAudits API
  phrasing_intents:
  - id: SdkClientAuditsService_SearchClientAudit
    intent: Search SDK client audits
    question: Which SDK clients accessed secrets in Secret Server?
  phrasing_ops: 1
  slug: delinea-sdkclientaudits-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain SDK Client Rules
  name: Delinea SdkClientRules API
  phrasing_intents:
  - id: SdkClientRulesService_Get
    intent: Get an SDK client rule
    question: How do I read one SDK client rule by ID?
  - id: SdkClientRulesService_UpdateClientRule
    intent: Update an SDK client rule
    question: How do I change the name or onboarding key requirement of an SDK client rule?
  - id: SdkClientRulesService_Delete
    intent: Delete an SDK client rule
    question: How do I delete an SDK client rule?
  - id: SdkClientRulesService_SearchClientRules
    intent: Search SDK client rules
    question: Which SDK client rules apply to a given user?
  - id: SdkClientRulesService_CreateClientRule
    intent: Create an SDK client rule
    question: How do I create a new SDK client rule?
  - id: SdkClientRulesService_GetOnboardingKey
    intent: Get an SDK client rule's onboarding key
    question: How do I get the onboarding key for an SDK client rule?
  - id: SdkClientRulesService_Stub
    intent: Get default values for a new SDK client rule
    question: What default values does a new SDK client rule start with?
  phrasing_ops: 7
  slug: delinea-sdkclientrules-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: SecretAccessRequestsController
  name: Delinea SecretAccessRequests API
  phrasing_intents:
  - id: SecretAccessRequestsService_SearchRequests
    intent: Search my secret access requests
    question: Which secret access requests have I made?
  - id: SecretAccessRequestsService_UpdateRequest
    intent: Update a secret access request
    question: Can I change the start and end dates on an access request?
  - id: SecretAccessRequestsService_CreateRequest
    intent: Request access to a secret
    question: How do I request temporary access to a secret?
  - id: SecretAccessRequestsService_GetHistory
    intent: Get the history of my access request
    question: What has happened to an access request I made?
  - id: SecretAccessRequestsService_GetRequestsForSecret
    intent: List access requests for a secret
    question: Who has requested access to a particular secret?
  - id: SecretAccessRequestsService_GetRequest
    intent: Get a secret access request
    question: What are the details of a specific access request?
  - id: SecretAccessRequestsService_GetPendingRequest
    intent: View pending reviewers of an access request
    question: Who is currently reviewing my access request?
  - id: SecretAccessRequestsService_GetOptionsBySecret
    intent: Get access options for a secret
    question: What access options are available for a secret?
  phrasing_ops: 9
  slug: delinea-secretaccessrequests-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain Secret Dependencies
  name: Delinea SecretDependencies API
  phrasing_intents:
  - id: SecretDependenciesService_UpdateDependency
    intent: Update a secret dependency
    question: Can I change the script or machine a secret dependency runs on?
  - id: SecretDependenciesService_Delete
    intent: Delete a secret dependency
    question: How do I remove a secret dependency from a secret?
  - id: SecretDependenciesService_GetGroups
    intent: List dependency groups on a secret
    question: Which dependency groups exist for a secret?
  - id: SecretDependenciesService_UpdateSecretDependencyGroup
    intent: Update a secret dependency group
    question: Can I change the name of an existing dependency group?
  - id: SecretDependenciesService_CreateDependencyGroup
    intent: Create a dependency group on a secret
    question: How do I create a new group to organize a secret's dependencies?
  - id: SecretDependenciesService_GetScripts
    intent: List scripts usable in dependencies
    question: Which scripts can I use in a dependency?
  - id: SecretDependenciesService_GetTemplates
    intent: List dependency templates
    question: What dependency templates are available?
  - id: SecretDependenciesService_GetDependency
    intent: Get a secret dependency
    question: What settings does a specific secret dependency have?
  phrasing_ops: 13
  slug: delinea-secretdependencies-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: SecretEraseRequestsController
  name: Delinea SecretEraseRequests API
  phrasing_intents:
  - id: SecretEraseRequestsService_GetHistory
    intent: Get the history of a secret erase request
    question: What has happened to a secret erase request over time?
  - id: SecretEraseRequestsService_GetRequest
    intent: Get a secret erase request
    question: What is the status of a secret erase request?
  - id: SecretEraseRequestsService_GetRequestSecrets
    intent: List secrets on a secret erase request
    question: Which secrets are included in a secret erase request?
  - id: SecretEraseRequestsService_InboxSearch
    intent: List secret erase requests in my inbox
    question: What secret erase requests are waiting for me to act on?
  - id: SecretEraseRequestsService_Search
    intent: Search secret erase requests
    question: Can I search secret erase requests by secret?
  - id: SecretEraseRequestsService_ProcessNow
    intent: Run pending secret erase requests immediately
    question: Can I erase secrets whose erase-after time has passed right now?
  - id: SecretEraseRequestsService_UpdateRequest
    intent: Update a secret erase request
    question: Can I approve or deny a secret erase request?
  - id: SecretEraseRequestsService_CreateRequest
    intent: Request erasure of secrets
    question: How do I ask to erase a secret after a certain date?
  phrasing_ops: 8
  slug: delinea-secreteraserequests-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Specialized calls for Thycotic Secret Server Extensions. Thycotic may change the functionality or signatures under the secret-extensions route. Use at your own risk.
  name: Delinea SecretExtensions API
  phrasing_intents:
  - id: SecretExtensionsService_GetWebSecretTemplates
    intent: List web password templates
    question: Which templates can I use for web passwords in the browser extension?
  - id: SecretExtensionsService_Search
    intent: Search secrets by URL
    question: Which secrets are stored for a given website URL?
  - id: SecretExtensionsService_SearchActiveDirectorySecrets
    intent: Search AD secrets by domain
    question: Which secret credentials are stored for a domain controller?
  - id: SecretExtensionsService_SearchWindowsAccountSecrets
    intent: Search Windows account secrets
    question: Which Windows account passwords are stored for a computer?
  - id: SecretExtensionsService_GetAutoFillValues
    intent: Get autofill values for a URL
    question: How do I get the username and password a browser autofill would use for a URL?
  phrasing_ops: 5
  slug: delinea-secretextensions-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: SecretHealthController
  name: Delinea SecretHealth API
  phrasing_intents:
  - id: SecretHealthService_GetSecretExposure
    intent: Check how exposed a secret is
    question: How exposed is a secret since its last password change?
  phrasing_ops: 1
  slug: delinea-secrethealth-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain Secret hooks
  name: Delinea SecretHooks API
  phrasing_intents:
  - id: SecretHooksService_UpdateHook
    intent: Update a secret detail hook (v1)
    question: How do I change the settings of a hook on a secret detail in v1?
  - id: SecretHooksService_DeleteHook
    intent: Delete a secret detail hook (v1)
    question: How do I remove a hook from a secret detail in v1?
  - id: SecretHooksService_GetHooks
    intent: List a secret's detail hooks (v1)
    question: Which hooks are attached to a secret detail in v1?
  - id: SecretHooksService_StubHook
    intent: Get a blank detail hook template (v1)
    question: What fields does a new detail hook need in v1?
  - id: SecretHooksService_GetHook
    intent: Get a secret detail hook (v1)
    question: What are the settings of one detail hook on a secret in v1?
  - id: SecretHooksService_GetHooksV2
    intent: List a secret's detail hooks (v2)
    question: Which hooks are attached to a secret detail in v2?
  - id: SecretHooksService_StubHookV2
    intent: Get a blank detail hook template (v2)
    question: What fields does a new detail hook need in v2?
  - id: SecretHooksService_GetHookV2
    intent: Get a secret hook
    question: Can I read the details of a hook on a secret?
  phrasing_ops: 11
  slug: delinea-secrethooks-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain secret permissions
  name: Delinea SecretPermissions API
  phrasing_intents:
  - id: SecretPermissionsService_Get
    intent: Get a secret permission
    question: How do I look up one secret permission by its ID?
  - id: SecretPermissionsService_UpdateSecretPermission
    intent: Change a secret permission
    question: How do I change the role granted on a secret permission?
  - id: SecretPermissionsService_Delete
    intent: Delete a secret permission
    question: How do I remove a secret permission?
  - id: SecretPermissionsService_SearchSecretPermissions
    intent: Search secret permissions
    question: Which users or groups have access to a particular secret?
  - id: SecretPermissionsService_AddSecretPermission
    intent: Grant a user or group access to a secret
    question: How do I grant a user or group read access to a secret?
  - id: SecretPermissionsService_Stub
    intent: Get default values for a new secret permission
    question: What default values does a new secret permission start with?
  - id: SecretPermissionsService_SecretRoleOptions
    intent: List roles a secret can be shared with
    question: Which roles can a secret be shared with?
  - id: SecretPermissionsService_GetPlatformPermission
    intent: Check a platform service user's secret access
    question: Does a platform service user have access to a secret?
  phrasing_ops: 11
  slug: delinea-secretpermissions-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Retrieve and update Secret Policies
  name: Delinea SecretPolicy API
  phrasing_intents:
  - id: SecretPolicyService_SearchSecretPolicies
    intent: Search secret policies
    question: Which secret policies are defined in Secret Server?
  - id: SecretPolicyService_GetSecretPolicyStubV2
    intent: Get a secret policy stub
    question: What does a secret policy stub contain?
  - id: SecretPolicyService_GetSecretPolicyV2
    intent: Get a secret policy
    question: What does a specific secret policy contain?
  - id: SecretPolicyService_UpdateSecretPolicyV2
    intent: Update a secret policy
    question: How do I change a secret policy?
  - id: SecretPolicyService_GetSecretPolicyAudit
    intent: Get a secret policy's audit trail
    question: Who changed a secret policy and when?
  - id: SecretPolicyService_GetSecretPolicyStatus
    intent: Get a secret policy's status
    question: Which secrets and folders is a policy applied to?
  - id: SecretPolicyService_CreateSecretPolicyV2
    intent: Create a secret policy
    question: How do I create a new secret policy?
  phrasing_ops: 7
  slug: delinea-secretpolicy-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain Secrets
  name: Delinea Secrets API
  phrasing_intents:
  - id: SecretsService_UpdateSecret
    intent: Update a secret's fields
    question: How do I change the password stored in a secret?
  - id: SecretsService_Delete
    intent: Deactivate a secret
    question: How do I deactivate a secret so it's hidden from users?
  - id: SecretsService_GetListFieldListDefinitions
    intent: Get the list options for a secret list field
    question: What values are available in a secret's list field?
  - id: SecretsService_UpdateListFieldListDefinitions
    intent: Set the list options for a secret field
    question: How do I change which values a secret's list field can have?
  - id: SecretsService_DeleteListFieldListDefinitions
    intent: Remove list options from a secret field
    question: How do I clear the list options on a secret field?
  - id: SecretsService_SearchV2
    intent: Search secrets
    question: How do I find secrets by name or field value?
  - id: SecretsService_SearchTotalV2
    intent: Count secrets matching a filter
    question: How many secrets match a particular search?
  - id: SecretsService_SearchSecretLookup
    intent: Look up secrets by name
    question: How do I find a secret's ID from its name?
  phrasing_ops: 63
  slug: delinea-secrets-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Secret Server Settings
  name: Delinea SecretServerSettings API
  phrasing_intents:
  - id: SecretServerSettingsService_GetExportStub
    intent: Get a blank settings export stub
    question: Can I get an empty settings export template to fill in?
  - id: SecretServerSettingsService_GetExport
    intent: Export Secret Server settings
    question: How do I export all my Secret Server settings?
  - id: SecretServerSettingsService_GetExportImportCapabilities
    intent: Check what settings I can import or export
    question: Which settings can I import or export?
  - id: SecretServerSettingsService_ImportSetting
    intent: Import Secret Server settings
    question: How do I import settings from a JSON file?
  phrasing_ops: 4
  slug: delinea-secretserversettings-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View recorded sessions
  name: Delinea SecretSessions API
  phrasing_intents:
  - id: SecretSessionsService_GetSshProxyData
    intent: Get SSH proxy session data
    question: Can I get the raw SSH proxy session data for a session?
  - id: SecretSessionsService_GetSshProxyDataAsFile
    intent: Download SSH proxy session data as a file
    question: Can I download SSH proxy session data as an attached file?
  - id: SecretSessionsService_GetSecretSessionBySecretSessionId
    intent: Get a secret session summary
    question: What does a specific secret session summary contain?
  - id: SecretSessionsService_SearchSessions
    intent: Search recorded sessions
    question: Which recorded sessions did a user launch?
  - id: SecretSessionsService_Get
    intent: Get a recorded session
    question: Can I fetch the full details of one recorded session?
  - id: SecretSessionsService_GetSummary
    intent: Get a recorded session summary
    question: Can I get a summary of a recorded session?
  - id: SecretSessionsService_SearchPointsOfInterest
    intent: Search points of interest in a session
    question: What points of interest were flagged in a recorded session?
  - id: SecretSessionsService_SearchPointsOfInterestSummary
    intent: Get points of interest summary for a session
    question: Can I get a summary of the points of interest in a session?
  phrasing_ops: 15
  slug: delinea-secretsessions-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Secret Template Permissions
  name: Delinea SecretTemplatePermissions API
  phrasing_intents:
  - id: SecretTemplatePermissionsService_SearchTemplatePermissions
    intent: Get grouped secret template permissions
    question: Which groups have permissions on a particular secret template?
  - id: SecretTemplatePermissionsService_Search
    intent: Search secret template permissions
    question: Who has access to a given secret template?
  - id: SecretTemplatePermissionsService_Update
    intent: Update a group's template permissions
    question: How do I change the permissions a group has on secret templates?
  - id: SecretTemplatePermissionsService_GetTemplatePermissionRoles
    intent: List roles for template permissions
    question: What roles can be assigned to template permissions?
  - id: SecretTemplatePermissionsService_UpdateTemplatePermissions
    intent: Update all permissions for a template
    question: How do I set every permission on a secret template at once?
  phrasing_ops: 5
  slug: delinea-secrettemplatepermissions-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View secret templates
  name: Delinea SecretTemplates API
  phrasing_intents:
  - id: SecretTemplatesService_DisableField
    intent: Disable a field on a secret template
    question: How do I remove a field from a secret template?
  - id: SecretTemplatesService_GetPasswordDictionary
    intent: Download a custom password dictionary
    question: How do I download the words in a custom password dictionary?
  - id: SecretTemplatesService_DeletePasswordDictionary
    intent: Delete a custom password dictionary
    question: How do I delete a custom password dictionary?
  - id: SecretTemplatesService_GetSecretTemplateExtendedMapping
    intent: Get an extended mapping on a template
    question: What extended mapping is set up for a secret template?
  - id: SecretTemplatesService_CreateSecretTemplateExtendedMapping
    intent: Add an extended mapping to a template
    question: How do I add an extended mapping type to a secret template?
  - id: SecretTemplatesService_DeleteExtendedMapping
    intent: Remove an extended mapping from a template
    question: How do I remove an extended mapping from a secret template?
  - id: SecretTemplatesService_UpdateSecretTemplateExtendedMapping
    intent: Update an extended mapping on a template
    question: How do I change an existing extended mapping on a template?
  - id: SecretTemplatesService_GetSecretTemplateLauncher
    intent: Get a launcher on a template
    question: What launcher is configured for a secret template?
  phrasing_ops: 40
  slug: delinea-secrettemplates-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View Security Audit Logs
  name: Delinea SecurityAuditLogs API
  phrasing_intents:
  - id: SecurityAuditLogsService_SearchLogs
    intent: Search security audit logs
    question: Who changed a secret or logged in to Secret Server recently?
  phrasing_ops: 1
  slug: delinea-securityauditlogs-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View nodes and update roles or readonly mode
  name: Delinea ServerNodes API
  phrasing_intents:
  - id: ServerNodesService_GetList
    intent: List server nodes
    question: Which nodes are registered in my Secret Server cluster?
  - id: ServerNodesService_Get
    intent: Get a server node
    question: What roles and settings does one specific node have?
  - id: ServerNodesService_UpdateNodeConfiguration
    intent: Update a server node's configuration
    question: How do I enable background workers on a node?
  phrasing_ops: 3
  slug: delinea-servernodes-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: SitesController
  name: Delinea Sites API
  phrasing_intents:
  - id: SitesService_Get
    intent: List Secret Server sites
    question: Which sites are configured in Secret Server?
  phrasing_ops: 1
  slug: delinea-sites-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: SlackController
  name: Delinea Slack API
  phrasing_intents:
  - id: SlackService_GetConfigurationV3
    intent: Get the Slack integration configuration
    question: What Slack settings are configured for Secret Server?
  - id: SlackService_UpdateConfigurationV3
    intent: Update the Slack integration configuration
    question: How do I change the Slack integration settings?
  - id: SlackService_SendTestSlackMessage
    intent: Send a test Slack message
    question: Can I test that Slack notifications are working?
  - id: SlackService_HandleEvent
    intent: Handle a Slack event
    question: How does Secret Server receive events from Slack?
  - id: SlackService_HandleInteraction
    intent: Handle a Slack interaction
    question: How does Secret Server respond to Slack interactive messages?
  phrasing_ops: 5
  slug: delinea-slack-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: SshCipherSuiteController
  name: Delinea SshCipherSuite API
  phrasing_intents:
  - id: SshCipherSuiteService_SearchCipherSuite
    intent: Search SSH cipher suites
    question: Which SSH cipher suites are configured in Secret Server?
  - id: SshCipherSuiteService_Get
    intent: Get an SSH cipher suite
    question: How do I look up one SSH cipher suite by ID?
  - id: SshCipherSuiteService_UpdateSshCipherSuite
    intent: Update an SSH cipher suite
    question: Can I change the algorithms in an existing cipher suite?
  - id: SshCipherSuiteService_SearchCipher
    intent: Search SSH cipher algorithms
    question: Which cipher algorithms are available for SSH?
  - id: SshCipherSuiteService_GetSshCipherSuiteAudits
    intent: Get audit history for a cipher suite
    question: Who changed a cipher suite and when?
  - id: SshCipherSuiteService_CreateSshCipherSuite
    intent: Create an SSH cipher suite
    question: How do I create a new SSH cipher suite?
  phrasing_ops: 6
  slug: delinea-sshciphersuite-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain SSH Commands
  name: Delinea SshCommand API
  phrasing_intents:
  - id: SshCommandService_GetSshCommand
    intent: Get an SSH command
    question: What command and host does a given SSH command record hold?
  - id: SshCommandService_GetSshCommands
    intent: List SSH commands
    question: Which SSH commands are available to a given permission type?
  - id: SshCommandService_GetSshCommandStub
    intent: Get a blank SSH command template
    question: How do I get a blank SSH command record to fill in?
  - id: SshCommandService_UpdateSshCommand
    intent: Update an SSH command
    question: How do I change the command text of an existing SSH command?
  - id: SshCommandService_CreateSshCommand
    intent: Add an SSH command
    question: How do I add a new SSH command for a user or group?
  phrasing_ops: 5
  slug: delinea-sshcommand-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain SSH Command Blocklists
  name: Delinea SshCommandBlocklist API
  phrasing_intents:
  - id: SshCommandBlocklistService_GetSshCommandBlocklist
    intent: Get an SSH command blocklist
    question: What commands are blocked by a given SSH command blocklist?
  - id: SshCommandBlocklistService_GetSshCommandBlocklists
    intent: List SSH command blocklists
    question: Which SSH command blocklists exist in Secret Server?
  - id: SshCommandBlocklistService_GetSshCommandBlocklistStub
    intent: Create a blank SSH command blocklist
    question: How do I start a new SSH command blocklist with empty rules?
  - id: SshCommandBlocklistService_GetSshCommandBlocklistPolicies
    intent: Find policies using an SSH blocklist
    question: Which secret policies use a particular SSH command blocklist?
  - id: SshCommandBlocklistService_PatchSshCommandBlocklist
    intent: Update an SSH command blocklist
    question: Can I change the commands blocked in an existing SSH command blocklist?
  - id: SshCommandBlocklistService_CreateSshCommandBlocklist
    intent: Create an SSH command blocklist
    question: How do I block certain SSH commands for a group of users?
  phrasing_ops: 6
  slug: delinea-sshcommandblocklist-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain SSH Command Menus
  name: Delinea SshCommandMenu API
  phrasing_intents:
  - id: SshCommandMenuService_SearchSshCommandMenu
    intent: Search SSH command menus
    question: Where can I find the SSH command menu items defined for my users?
  - id: SshCommandMenuService_SearchAudits
    intent: Search SSH command menu audits
    question: Who changed an SSH command menu and when?
  - id: SshCommandMenuService_SearchItemAudits
    intent: Search audits of SSH command items
    question: What changes were made to an SSH command item?
  - id: SshCommandMenuService_GetSshCommandMenu
    intent: Get an SSH command menu
    question: What commands are in a specific SSH command menu?
  - id: SshCommandMenuService_PatchSshCommandMenu
    intent: Update an SSH command menu
    question: How do I rename or disable an SSH command menu?
  - id: SshCommandMenuService_GetSshCommandState
    intent: Get available SSH command actions
    question: What actions can I take on SSH commands right now?
  - id: SshCommandMenuService_AddSshCommandMenu
    intent: Create an SSH command menu
    question: How do I create a new SSH command menu?
  phrasing_ops: 7
  slug: delinea-sshcommandmenu-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: SubscriptionsController
  name: Delinea Subscriptions API
  phrasing_intents:
  - id: SubscriptionsService_GetSubscriptions
    intent: Get the cloud subscription
    question: Which cloud subscription is my account on?
  phrasing_ops: 1
  slug: delinea-subscriptions-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain user security teams
  name: Delinea Teams API
  phrasing_intents:
  - id: TeamsService_Search
    intent: Search teams
    question: How do I find the teams in Secret Server?
  - id: TeamsService_CreateTeam
    intent: Create a team
    question: How do I create a new team?
  - id: TeamsService_Stub
    intent: Get default team values
    question: What default values does a new team start with?
  - id: TeamsService_Get
    intent: Get a team
    question: How do I look up one team by ID?
  - id: TeamsService_UpdateTeam
    intent: Update a team
    question: How do I rename an existing team?
  - id: TeamsService_GetTeamAudits
    intent: List a team's audit trail
    question: How do I see who changed a team and when?
  - id: TeamsService_GetTeamMembers
    intent: List a team's members
    question: Who are the members of a team?
  - id: TeamsService_AddTeamMember
    intent: Add groups to a team
    question: How do I add a group to a team?
  phrasing_ops: 13
  slug: delinea-teams-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain users
  name: Delinea Users API
  phrasing_intents:
  - id: UsersService_Get
    intent: Get a user by ID
    question: How do I look up a single user in Secret Server by their ID?
  - id: UsersService_UpdateUser
    intent: Replace a user's details
    question: How do I change a user's email address or password?
  - id: UsersService_Delete
    intent: Delete a user
    question: How do I permanently remove a user account?
  - id: UsersService_PatchUser
    intent: Patch a user's properties
    question: Can I change just a user's display name or two-factor settings without resending everything?
  - id: UsersService_GetUserOwner
    intent: Get one owner of a user
    question: Who owns a specific user account?
  - id: UsersService_DeleteUserOwner
    intent: Remove an owner from a user
    question: How do I take an owner off a user account?
  - id: UsersService_GetRoles
    intent: List a user's roles
    question: What roles does a particular user have?
  - id: UsersService_UpdateUserRoles
    intent: Replace a user's roles
    question: How do I set the exact roles a user has?
  phrasing_ops: 45
  slug: delinea-users-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Secret Server Version
  name: Delinea Version API
  phrasing_intents:
  - id: VersionService_Get
    intent: Get the Secret Server version
    question: Which version of Secret Server is running?
  phrasing_ops: 1
  slug: delinea-version-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain Workflow Template Steps
  name: Delinea WorkflowStepTemplates API
  phrasing_intents:
  - id: WorkflowStepTemplatesService_GetTemplateSteps
    intent: List the steps of a workflow template
    question: What steps are in a particular workflow template?
  - id: WorkflowStepTemplatesService_UpdateStep
    intent: Replace all steps of a workflow template
    question: How do I overwrite every step of a workflow template at once?
  - id: WorkflowStepTemplatesService_CreateStep
    intent: Add a step to a workflow template
    question: How do I add a new step to a workflow template?
  - id: WorkflowStepTemplatesService_Stub
    intent: Get an empty workflow step template
    question: What does a blank workflow step template look like?
  - id: WorkflowStepTemplatesService_GetTemplateStep
    intent: Get one step of a workflow template
    question: What does a specific step in a workflow template contain?
  - id: WorkflowStepTemplatesService_UpdateStepModel
    intent: Update one step of a workflow template
    question: How do I change the name or expiration of one step in a template?
  phrasing_ops: 6
  slug: delinea-workflowsteptemplates-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain Active Directory
  name: Delinea Active Directory API
  phrasing_intents:
  - id: ActiveDirectoryService_Synchronize
    intent: Synchronize AD groups and users
    question: How do I sync members from Active Directory groups into Secret Server?
  phrasing_ops: 1
  slug: delinea-active-directory-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: API Token Generation
  name: Delinea API Token API
  phrasing_intents:
  - id: ApiTokenService_GetToken
    intent: Generate an API token
    question: How do I get a new API token for Secret Server?
  phrasing_ops: 1
  slug: delinea-api-token-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View Bulk Operations
  name: Delinea Bulk Operations API
  phrasing_intents:
  - id: BulkOperationsService_GetProgress
    intent: Check progress of a bulk operation
    question: Has my bulk operation finished?
  phrasing_ops: 1
  slug: delinea-bulk-operations-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Create Bulk User Operations
  name: Delinea Bulk User Operations API
  phrasing_intents:
  - id: BulkUserOperationsService_EnableUsers
    intent: Enable several users at once
    question: How do I activate a batch of disabled users in one call?
  - id: BulkUserOperationsService_DisableUsers
    intent: Disable several users at once
    question: Can I deactivate a whole group of users in one request?
  - id: BulkUserOperationsService_EnableEmailTwoFactorForUsers
    intent: Turn on email two-factor for users
    question: How do I require email-based two-factor for a batch of users?
  - id: BulkUserOperationsService_DisableEmailTwoFactorForUsers
    intent: Turn off email two-factor for users
    question: Can I stop requiring email two-factor for a group of users?
  - id: BulkUserOperationsService_EnableRadiusTwoFactorForUsers
    intent: Turn on Radius two-factor for users
    question: How do I require a RADIUS server for two-factor on several users?
  - id: BulkUserOperationsService_DisableRadiusTwoFactorForUsers
    intent: Turn off Radius two-factor for users
    question: Can I stop requiring RADIUS two-factor for a group of users?
  - id: BulkUserOperationsService_EnableTOTPAuthForUsers
    intent: Turn on TOTP for users
    question: How do I require a TOTP authenticator app for several users?
  - id: BulkUserOperationsService_DisableTOTPAuthForUsers
    intent: Turn off TOTP for users
    question: Can I stop requiring a TOTP authenticator for a group of users?
  phrasing_ops: 21
  slug: delinea-bulk-user-operations-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain Directory Services integrations
  name: Delinea Directory Services API
  phrasing_intents:
  - id: DirectoryServicesService_UnlinkDomainGroup
    intent: Unlink a directory group from a domain
    question: How do I stop a linked directory group from syncing with Secret Server?
  - id: DirectoryServicesService_GetSynchronizationLog
    intent: Get directory services sync history
    question: Where can I see the history of directory services synchronization?
  - id: DirectoryServicesService_GetSynchronizationStatus
    intent: Check directory services sync status
    question: Is directory services synchronization currently running?
  - id: DirectoryServicesService_SearchDomains
    intent: Search directory domains
    question: Which domains are configured for directory services?
  - id: DirectoryServicesService_CreateDomain
    intent: Create a directory domain
    question: How do I add a new domain for directory services synchronization?
  - id: DirectoryServicesService_GetDomain
    intent: Get a directory domain
    question: What settings does a specific directory domain have?
  - id: DirectoryServicesService_GetLdapSyncSettings
    intent: Get LDAP sync settings for a domain
    question: What LDAP synchronization settings are configured on a domain?
  - id: DirectoryServicesService_GetDomainStub
    intent: Get a blank directory domain template
    question: Can I get a blank domain template to fill in before creating a directory domain?
  phrasing_ops: 16
  slug: delinea-directory-services-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: Disaster Recovery
  name: Delinea Disaster Recovery API
  phrasing_intents:
  - id: DisasterRecoveryService_GetDisasterRecoveryDataReplica
    intent: Get a data replica's settings
    question: What settings does a specific data replica have?
  - id: DisasterRecoveryService_DeleteDisasterRecoveryDataReplica
    intent: Delete a data replica
    question: Can I remove a data replica I no longer use?
  - id: DisasterRecoveryService_PatchDisasterRecoveryDataReplica
    intent: Update a data replica's settings
    question: Can I change the settings of an existing data replica?
  - id: DisasterRecoveryService_GetDisasterRecoveryIncomingConfiguration
    intent: Get incoming replication settings
    question: What incoming replication settings are configured?
  - id: DisasterRecoveryService_PatchDisasterRecoveryIncomingConfiguration
    intent: Update incoming replication settings
    question: Can I change the incoming replication settings?
  - id: DisasterRecoveryService_GetDisasterRecoveryConfigurationAudits
    intent: List disaster recovery configuration audits
    question: What changes have been made to disaster recovery settings?
  - id: DisasterRecoveryService_GetDisasterRecoveryOutgoingConfiguration
    intent: Get outgoing replication settings
    question: What outgoing replication settings are configured?
  - id: DisasterRecoveryService_GetDisasterRecoveryDataReplicationLogs
    intent: List disaster recovery replication logs
    question: What happened in each run of disaster recovery replication?
  phrasing_ops: 14
  slug: delinea-disaster-recovery-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: EventSubscriptionsController
  name: Delinea Event Subscriptions API
  phrasing_intents:
  - id: EventSubscriptionsService_GetSubscriptionStub
    intent: Get a blank event subscription template
    question: What does an empty event subscription look like?
  - id: EventSubscriptionsService_GetSubscriptionEntityTypes
    intent: List event types and actions for subscriptions
    question: Which event types and actions can I subscribe to?
  - id: EventSubscriptionsService_SearchEventSubscriptions
    intent: Search and page through event subscriptions
    question: Which event subscriptions are set up in Secret Server?
  - id: EventSubscriptionsService_CreateEventSubscription
    intent: Create an event subscription
    question: How do I subscribe to events with a webhook?
  - id: EventSubscriptionsService_GetEventSubscription
    intent: Get an event subscription
    question: How do I view one event subscription's details?
  - id: EventSubscriptionsService_UpdateEventSubscription
    intent: Update an event subscription
    question: Can I change the URL of an existing event subscription?
  phrasing_ops: 6
  slug: delinea-event-subscriptions-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: FeatureFlagController
  name: Delinea Feature Flag API
  phrasing_intents:
  - id: FeatureFlagService_ClearFeatureFlagCache
    intent: Clear the feature flag cache
    question: How do I clear cached feature flag values?
  - id: FeatureFlagService_IsFeatureEnabled
    intent: Check whether a feature flag is enabled
    question: Is a particular feature flag turned on?
  phrasing_ops: 2
  slug: delinea-feature-flag-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain secret folder permissions
  name: Delinea Folder Permissions API
  phrasing_intents:
  - id: FolderPermissionsService_Get
    intent: Get a folder permission
    question: What does a particular folder permission grant?
  - id: FolderPermissionsService_Update
    intent: Change a folder permission's role
    question: How do I change a folder permission so a user inherits a different role?
  - id: FolderPermissionsService_Delete
    intent: Delete a folder permission
    question: How do I remove someone's access to a folder?
  - id: FolderPermissionsService_Search
    intent: Search folder permissions
    question: Who has access to a particular folder?
  - id: FolderPermissionsService_Create
    intent: Grant a folder permission
    question: How do I give a user or group access to a folder?
  - id: FolderPermissionsService_Stub
    intent: Get a blank folder permission template
    question: What default values does a new folder permission need?
  phrasing_ops: 6
  slug: delinea-folder-permissions-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: HealthCheckController
  name: Delinea Health Check API
  phrasing_intents:
  - id: HealthCheckService_Get
    intent: Check the system health
    question: Is Secret Server up and responding?
  phrasing_ops: 1
  slug: delinea-health-check-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and configure Key Management settings
  name: Delinea Key Management API
  phrasing_intents:
  - id: KeyManagementService_Get
    intent: Get the key management configuration
    question: What key management configuration is Secret Server currently using?
  - id: KeyManagementService_Update
    intent: Update the key management configuration
    question: How do I switch Secret Server to use an AWS KMS key for key management?
  - id: KeyManagementService_Stub
    intent: Get default values for a new key management config
    question: What default values does a new key management configuration start with?
  - id: KeyManagementService_GetMasterEncryptionKeyRotationInfo
    intent: Get master encryption key rotation status
    question: Is master encryption key rotation currently enabled?
  - id: KeyManagementService_SearchKeyRotationAudit
    intent: Search master encryption key rotation audit events
    question: Who rotated the master encryption key and when?
  - id: KeyManagementService_GetKeyRotationAuditUsers
    intent: List users in the master key rotation audit
    question: Which users have rotated the master encryption key?
  - id: KeyManagementService_StartMasterEncryptionKeyRotation
    intent: Rotate the master encryption key
    question: How do I rotate the master encryption key?
  - id: KeyManagementService_RetryMasterEncryptionKeyStatus
    intent: Retry the master key rotation status check
    question: Can I retry the master key rotation status check?
  phrasing_ops: 8
  slug: delinea-key-management-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: RolePermissionsController
  name: Delinea Role Permissions API
  phrasing_intents:
  - id: RolePermissionsService_GetUnassigned
    intent: List permissions not assigned to any role
    question: Which permissions are not assigned to any role?
  phrasing_ops: 1
  slug: delinea-role-permissions-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: TicketSystemsController
  name: Delinea Ticket Systems API
  phrasing_intents:
  - id: TicketSystemsService_GetTicketSystems
    intent: List ticket systems (v1)
    question: Which ticket systems are configured in Secret Server?
  - id: TicketSystemsService_CreateTicketSystem
    intent: Create a ticket system
    question: How do I connect a new ticketing system, like Jira, to Secret Server?
  - id: TicketSystemsService_GetTicketSystem
    intent: Get a ticket system (v1)
    question: What are the settings of one ticket system?
  - id: TicketSystemsService_UpdateTicketSystem
    intent: Update a ticket system (v1)
    question: How do I change the settings of an existing ticket system?
  - id: TicketSystemsService_GetTicketSystemsV2
    intent: List ticket systems (v2)
    question: Can I sort and page the ticket systems list?
  - id: TicketSystemsService_GetTicketSystemV2
    intent: Get a ticket system (v2)
    question: Can I fetch a ticket system by ID with the v2 endpoint?
  - id: TicketSystemsService_TestTicketSystem
    intent: Test a ticket system connection
    question: How do I test that a ticket system's connection works?
  phrasing_ops: 7
  slug: delinea-ticket-systems-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain Workflow Instances
  name: Delinea Workflow Instances API
  phrasing_intents:
  - id: WorkflowInstancesService_GetByTemplateId
    intent: List active workflow instances for a template
    question: Which active workflows are using a given workflow template?
  phrasing_ops: 1
  slug: delinea-workflow-instances-api
- baseURL: https://your-secret-server-instance/api/v1
  baseurl_source: declared
  description: View and maintain Workflow Templates
  name: Delinea Workflow Templates API
  phrasing_intents:
  - id: WorkflowTemplatesService_SearchWorkflowTemplates
    intent: Search and page through workflow templates
    question: Which workflow templates exist in my Secret Server instance?
  - id: WorkflowTemplatesService_CreateWorkflowTemplate
    intent: Create a workflow template
    question: How do I create a new workflow template for a new approval process?
  - id: WorkflowTemplatesService_StubWorkflowTemplate
    intent: Get an empty workflow template
    question: What does a blank workflow template look like before I fill it in?
  - id: WorkflowTemplatesService_GetTemplate
    intent: Get a workflow template
    question: How do I view the configuration of one workflow template?
  - id: WorkflowTemplatesService_UpdateWorkflowTemplate
    intent: Update a workflow template
    question: How do I deactivate a workflow template?
  - id: WorkflowTemplatesService_SearchTemplateAudit
    intent: List a workflow template's audit trail
    question: Who changed a workflow template and when?
  - id: WorkflowTemplatesService_GetWorkflowEntities
    intent: Count entities using a workflow template
    question: How many passwords use a given workflow template?
  - id: WorkflowTemplatesService_CancelRequest
    intent: Cancel requests using a workflow template
    question: How do I stop all requests that use a workflow template?
  phrasing_ops: 8
  slug: delinea-workflow-templates-api
- description: REST API for the Centrify Identity Platform / Cloud Suite (PAS). Programmatic access to authentication profiles, users, directories, roles, sets, resources, secrets, privileged access requests, connec
  name: Centrify Identity Services API
  slug: centrify-identity-services-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The Apis API from Centrify — 5 operation(s) for apis.
  name: Centrify APIs API
  slug: centrify-apis-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Manage applications and SaaS
  name: Centrify Application Management API
  slug: centrify-application-management-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Authenticate to cloud service, MFA
  name: Centrify Authentication API
  slug: centrify-authentication-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Manage users for the Centrify Cloud Directory Service
  name: Centrify Cloud User Management API
  slug: centrify-cloud-user-management-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Utility functions and basic ops
  name: Centrify Core Services API
  slug: centrify-core-services-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The Dataset API from Centrify — 1 operation(s) for dataset.
  name: Centrify Dataset API
  slug: centrify-dataset-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Manage devices
  name: Centrify Device Management API
  slug: centrify-device-management-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Manage directory services
  name: Centrify Directory Services API
  slug: centrify-directory-services-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The File API from Centrify — 2 operation(s) for file.
  name: Centrify File API
  slug: centrify-file-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The GetDiscoveryProfiles API from Centrify — 1 operation(s) for getdiscoveryprofiles.
  name: Centrify Get Discovery Profiles API
  slug: centrify-getdiscoveryprofiles-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The GetDiscoveryStatus API from Centrify — 1 operation(s) for getdiscoverystatus.
  name: Centrify Get Discovery Status API
  slug: centrify-getdiscoverystatus-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The GetRoleApps API from Centrify — 1 operation(s) for getroleapps.
  name: Centrify Get Role Apps API
  slug: centrify-getroleapps-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The GetScript API from Centrify — 1 operation(s) for getscript.
  name: Centrify Get Script API
  slug: centrify-getscript-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The GetSSOToken API from Centrify — 1 operation(s) for getssotoken.
  name: Centrify Get SSO Token API
  slug: centrify-getssotoken-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The HandleAppClick API from Centrify — 1 operation(s) for handleappclick.
  name: Centrify Handle App Click API
  slug: centrify-handleappclick-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The Jumpterm API from Centrify — 1 operation(s) for jumpterm.
  name: Centrify Jumpterm API
  slug: centrify-jumpterm-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Access Cloud Service database
  name: Centrify Reports API
  slug: centrify-reports-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Manage resources and accounts for CPS
  name: Centrify Resource Management API
  slug: centrify-resource-management-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Manage roles and admin rights
  name: Centrify Role Management API
  slug: centrify-role-management-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The Rules API from Centrify — 5 operation(s) for rules.
  name: Centrify Rules API
  slug: centrify-rules-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The RunDiscovery API from Centrify — 1 operation(s) for rundiscovery.
  name: Centrify Run Discovery API
  slug: centrify-rundiscovery-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The ServerAgent API from Centrify — 1 operation(s) for serveragent.
  name: Centrify Server Agent API
  slug: centrify-serveragent-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The SetApplicationPermissions API from Centrify — 1 operation(s) for setapplicationpermissions.
  name: Centrify Set Application Permissions API
  slug: centrify-setapplicationpermissions-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Manage users for all Directory Services (AD, Cloud, LDAP, etc)
  name: Centrify User Management API
  slug: centrify-user-management-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Manage workflows
  name: Centrify Workflow Management API
  slug: centrify-workflow-management-api
artifact_total: 552
asyncapis:
- description: ''
  name: Delinea Webhooks
  slug: delinea-webhooks
collections:
- collection_type: open
  name: Secret Server Rest Activations API
  slug: open-delinea-activations-api
- collection_type: open
  name: Secret Server Rest Activations ActiveDirectory API
  slug: open-delinea-activedirectory-api
- collection_type: open
  name: Secret Server Rest Activations AdvancedConfigSettings API
  slug: open-delinea-advancedconfigsettings-api
- collection_type: open
  name: Secret Server Rest Activations ApiToken API
  slug: open-delinea-apitoken-api
- collection_type: open
  name: Secret Server Rest Activations AppClients API
  slug: open-delinea-appclients-api
- collection_type: open
  name: Secret Server Rest Activations ApplicationAccounts API
  slug: open-delinea-applicationaccounts-api
- collection_type: open
  name: Secret Server Rest Activations ApplicationRequest API
  slug: open-delinea-applicationrequest-api
- collection_type: open
  name: Secret Server Rest Activations AppState API
  slug: open-delinea-appstate-api
- collection_type: open
  name: Secret Server Rest Activations BulkOperations API
  slug: open-delinea-bulkoperations-api
- collection_type: open
  name: Secret Server Rest Activations BulkSecretOperations API
  slug: open-delinea-bulksecretoperations-api
- collection_type: open
  name: Secret Server Rest Activations BulkUserOperations API
  slug: open-delinea-bulkuseroperations-api
- collection_type: open
  name: Secret Server Rest Activations Bundle API
  slug: open-delinea-bundle-api
- collection_type: open
  name: Secret Server Rest Activations CategorizedLists API
  slug: open-delinea-categorizedlists-api
- collection_type: open
  name: Secret Server Rest Activations CharacterSets API
  slug: open-delinea-charactersets-api
- collection_type: open
  name: Secret Server Rest Activations CloudDiagnostics API
  slug: open-delinea-clouddiagnostics-api
- collection_type: open
  name: Secret Server Rest Activations Configuration API
  slug: open-delinea-configuration-api
- collection_type: open
  name: Secret Server Rest Activations ConnectionManagerSettings API
  slug: open-delinea-connectionmanagersettings-api
- collection_type: open
  name: Secret Server Rest Activations DependencyChanger API
  slug: open-delinea-dependencychanger-api
- collection_type: open
  name: Secret Server Rest Activations DevOpsSecretsVaultSync API
  slug: open-delinea-devopssecretsvaultsync-api
- collection_type: open
  name: Secret Server Rest Activations DevOpsSecretsVaultTenant API
  slug: open-delinea-devopssecretsvaulttenant-api
- collection_type: open
  name: Secret Server Rest Activations Diagnostics API
  slug: open-delinea-diagnostics-api
- collection_type: open
  name: Secret Server Rest Activations DiagnosticsV2 API
  slug: open-delinea-diagnosticsv2-api
- collection_type: open
  name: Secret Server Rest Activations DirectoryServices API
  slug: open-delinea-directoryservices-api
- collection_type: open
  name: Secret Server Rest Activations DisasterRecovery API
  slug: open-delinea-disasterrecovery-api
- collection_type: open
  name: Secret Server Rest Activations Discovery API
  slug: open-delinea-discovery-api
- collection_type: open
  name: Secret Server Rest Activations DistributedEngine API
  slug: open-delinea-distributedengine-api
- collection_type: open
  name: Secret Server Rest Activations DomainNameIndex API
  slug: open-delinea-domainnameindex-api
- collection_type: open
  name: Secret Server Rest Activations DualControls API
  slug: open-delinea-dualcontrols-api
- collection_type: open
  name: Secret Server Rest Activations Enterprise API
  slug: open-delinea-enterprise-api
- collection_type: open
  name: Secret Server Rest Activations EventPipeline API
  slug: open-delinea-eventpipeline-api
- collection_type: open
  name: Secret Server Rest Activations EventPipelineAudit API
  slug: open-delinea-eventpipelineaudit-api
- collection_type: open
  name: Secret Server Rest Activations EventPipelinePolicy API
  slug: open-delinea-eventpipelinepolicy-api
- collection_type: open
  name: Secret Server Rest Activations EventPipelineSettings API
  slug: open-delinea-eventpipelinesettings-api
- collection_type: open
  name: Secret Server Rest Activations EventPipelineTrigger API
  slug: open-delinea-eventpipelinetrigger-api
- collection_type: open
  name: Secret Server Rest Activations EventSubscriptions API
  slug: open-delinea-eventsubscriptions-api
- collection_type: open
  name: Secret Server Rest Activations ExtendedFields API
  slug: open-delinea-extendedfields-api
- collection_type: open
  name: Secret Server Rest Activations FeatureFlag API
  slug: open-delinea-featureflag-api
- collection_type: open
  name: Secret Server Rest Activations FolderPermissions API
  slug: open-delinea-folderpermissions-api
- collection_type: open
  name: Secret Server Rest Activations Folders API
  slug: open-delinea-folders-api
- collection_type: open
  name: Secret Server Rest Activations Groups API
  slug: open-delinea-groups-api
- collection_type: open
  name: Secret Server Rest Activations HealthCheck API
  slug: open-delinea-healthcheck-api
- collection_type: open
  name: Secret Server Rest Activations HsmConfiguration API
  slug: open-delinea-hsmconfiguration-api
- collection_type: open
  name: Secret Server Rest Activations Inbox API
  slug: open-delinea-inbox-api
- collection_type: open
  name: Secret Server Rest Activations InboxRules API
  slug: open-delinea-inboxrules-api
- collection_type: open
  name: Secret Server Rest Activations Install API
  slug: open-delinea-install-api
- collection_type: open
  name: Secret Server Rest Activations IpAddressRestrictions API
  slug: open-delinea-ipaddressrestrictions-api
- collection_type: open
  name: Secret Server Rest Activations JumpboxRoute API
  slug: open-delinea-jumpboxroute-api
- collection_type: open
  name: Secret Server Rest Activations KeyManagement API
  slug: open-delinea-keymanagement-api
- collection_type: open
  name: Secret Server Rest Activations LauncherAgents API
  slug: open-delinea-launcheragents-api
- collection_type: open
  name: Secret Server Rest Activations Launchers API
  slug: open-delinea-launchers-api
- collection_type: open
  name: Secret Server Rest Activations License API
  slug: open-delinea-license-api
- collection_type: open
  name: Secret Server Rest Activations Metadata API
  slug: open-delinea-metadata-api
- collection_type: open
  name: Secret Server Rest Activations Mobile API
  slug: open-delinea-mobile-api
- collection_type: open
  name: Secret Server Rest Activations OAuthExpiration API
  slug: open-delinea-oauthexpiration-api
- collection_type: open
  name: Secret Server Rest Activations OneTimePasswordCode API
  slug: open-delinea-onetimepasswordcode-api
- collection_type: open
  name: Secret Server Rest Activations PasswordRequirements API
  slug: open-delinea-passwordrequirements-api
- collection_type: open
  name: Secret Server Rest Activations PbaConfiguration API
  slug: open-delinea-pbaconfiguration-api
- collection_type: open
  name: Secret Server Rest Activations Platform API
  slug: open-delinea-platform-api
- collection_type: open
  name: Secret Server Rest Activations Proxy API
  slug: open-delinea-proxy-api
- collection_type: open
  name: Secret Server Rest Activations RemotePasswordChanging API
  slug: open-delinea-remotepasswordchanging-api
- collection_type: open
  name: Secret Server Rest Activations Reports API
  slug: open-delinea-reports-api
- collection_type: open
  name: Secret Server Rest Activations RestApiDocs API
  slug: open-delinea-restapidocs-api
- collection_type: open
  name: Secret Server Rest Activations RoleAudit API
  slug: open-delinea-roleaudit-api
- collection_type: open
  name: Secret Server Rest Activations RolePermissions API
  slug: open-delinea-rolepermissions-api
- collection_type: open
  name: Secret Server Rest Activations Roles API
  slug: open-delinea-roles-api
- collection_type: open
  name: Secret Server Rest Activations Schedule API
  slug: open-delinea-schedule-api
- collection_type: open
  name: Secret Server Rest Activations Script API
  slug: open-delinea-script-api
- collection_type: open
  name: Secret Server Rest Activations SdkClientAccounts API
  slug: open-delinea-sdkclientaccounts-api
- collection_type: open
  name: Secret Server Rest Activations SdkClientAudits API
  slug: open-delinea-sdkclientaudits-api
- collection_type: open
  name: Secret Server Rest Activations SdkClientRules API
  slug: open-delinea-sdkclientrules-api
- collection_type: open
  name: Secret Server Rest Activations SecretAccessRequests API
  slug: open-delinea-secretaccessrequests-api
- collection_type: open
  name: Secret Server Rest Activations SecretDependencies API
  slug: open-delinea-secretdependencies-api
- collection_type: open
  name: Secret Server Rest Activations SecretEraseRequests API
  slug: open-delinea-secreteraserequests-api
- collection_type: open
  name: Secret Server Rest Activations SecretExtensions API
  slug: open-delinea-secretextensions-api
- collection_type: open
  name: Secret Server Rest Activations SecretHealth API
  slug: open-delinea-secrethealth-api
- collection_type: open
  name: Secret Server Rest Activations SecretHooks API
  slug: open-delinea-secrethooks-api
- collection_type: open
  name: Secret Server Rest Activations SecretPermissions API
  slug: open-delinea-secretpermissions-api
- collection_type: open
  name: Secret Server Rest Activations SecretPolicy API
  slug: open-delinea-secretpolicy-api
- collection_type: open
  name: Secret Server Rest Activations Secrets API
  slug: open-delinea-secrets-api
- collection_type: open
  name: Secret Server Rest Activations SecretServerSettings API
  slug: open-delinea-secretserversettings-api
- collection_type: open
  name: Secret Server Rest Activations SecretSessions API
  slug: open-delinea-secretsessions-api
- collection_type: open
  name: Secret Server Rest Activations SecretTemplatePermissions API
  slug: open-delinea-secrettemplatepermissions-api
- collection_type: open
  name: Secret Server Rest Activations SecretTemplates API
  slug: open-delinea-secrettemplates-api
- collection_type: open
  name: Secret Server Rest Activations SecurityAuditLogs API
  slug: open-delinea-securityauditlogs-api
- collection_type: open
  name: Secret Server Rest Activations ServerNodes API
  slug: open-delinea-servernodes-api
- collection_type: open
  name: Secret Server Rest Activations Sites API
  slug: open-delinea-sites-api
- collection_type: open
  name: Secret Server Rest Activations Slack API
  slug: open-delinea-slack-api
- collection_type: open
  name: Secret Server Rest Activations SshCipherSuite API
  slug: open-delinea-sshciphersuite-api
- collection_type: open
  name: Secret Server Rest Activations SshCommand API
  slug: open-delinea-sshcommand-api
- collection_type: open
  name: Secret Server Rest Activations SshCommandBlocklist API
  slug: open-delinea-sshcommandblocklist-api
- collection_type: open
  name: Secret Server Rest Activations SshCommandMenu API
  slug: open-delinea-sshcommandmenu-api
- collection_type: open
  name: Secret Server Rest Activations Subscriptions API
  slug: open-delinea-subscriptions-api
- collection_type: open
  name: Secret Server Rest Activations Teams API
  slug: open-delinea-teams-api
- collection_type: open
  name: Secret Server Rest Activations TicketSystems API
  slug: open-delinea-ticketsystems-api
- collection_type: open
  name: Secret Server Rest Activations Users API
  slug: open-delinea-users-api
- collection_type: open
  name: Secret Server Rest Activations Version API
  slug: open-delinea-version-api
- collection_type: open
  name: Secret Server Rest Activations WorkflowInstances API
  slug: open-delinea-workflowinstances-api
- collection_type: open
  name: Secret Server Rest Activations WorkflowStepTemplates API
  slug: open-delinea-workflowsteptemplates-api
- collection_type: open
  name: Secret Server Rest Activations WorkflowTemplates API
  slug: open-delinea-workflowtemplates-api
common:
- group: design
  href: https://artifacts.apis.io/delinea/rules/delinea-rules.yml
  title: ''
  type: Spectral
  url: rules/delinea-rules.yml
- group: design
  href: https://artifacts.apis.io/delinea/rules/delinea-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/delinea-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/delinea/json-ld/delinea-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/delinea-context.jsonld
- group: design
  href: https://artifacts.apis.io/delinea/vocabulary/delinea-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/delinea-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/delinea/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/delinea/asyncapi/delinea-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/delinea-webhooks.yml
- group: design
  href: https://artifacts.apis.io/delinea/data-model/delinea-data-model.yml
  title: ''
  type: DataModel
  url: data-model/delinea-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.delinea.com/
- group: auth
  title: ''
  type: Security
  url: https://trust.delinea.com/?itemUid=56583ca0-6561-4cf3-a150-8c0c45d214cf
- group: design
  href: https://artifacts.apis.io/delinea/errors/delinea-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/delinea-problem-types.yml
- group: design
  href: https://artifacts.apis.io/delinea/conformance/delinea-conformance.yml
  title: ''
  type: Conformance
  url: conformance/delinea-conformance.yml
- group: agent
  href: https://artifacts.apis.io/delinea/llms/delinea-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/delinea-llms.txt
- group: auth
  href: https://artifacts.apis.io/delinea/well-known/delinea-your-tenant-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/delinea-your-tenant-security.txt
- group: auth
  href: https://artifacts.apis.io/delinea/well-known/delinea-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/delinea-status-security.txt
- group: auth
  href: https://artifacts.apis.io/delinea/well-known/delinea-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/delinea-security.txt
- group: auth
  href: https://artifacts.apis.io/delinea/well-known/delinea-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/delinea-api-security.txt
- group: agent
  href: https://artifacts.apis.io/delinea/well-known/delinea-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/delinea-well-known.yml
- group: other
  href: https://artifacts.apis.io/delinea/hosts/delinea-hosts.yml
  title: ''
  type: Hosts
  url: hosts/delinea-hosts.yml
- group: other
  href: https://artifacts.apis.io/delinea/vendors/delinea-vendors.yml
  title: ''
  type: Vendors
  url: vendors/delinea-vendors.yml
- group: build
  href: https://artifacts.apis.io/delinea/packages/delinea-packages.yml
  title: ''
  type: Packages
  url: packages/delinea-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://community.delinea.com/site/terms
- group: operate
  title: ''
  type: Support
  url: https://support.delinea.com/s/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://delinea.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://delinea.com/news
- group: other
  title: ''
  type: Leadership
  url: https://delinea.com/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.delinea.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.delinea.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://developer.delinea.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.delinea.com/reference/post_quickstart-getstate
- group: other
  href: https://artifacts.apis.io/delinea/capabilities/delinea-capability-edges.yml
  title: Delinea Business Capability Map
  type: CapabilityMap
  url: capabilities/delinea-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/delinea/agentic-access/delinea-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/delinea-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/delinea/security/delinea-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/delinea-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/delinea/security/delinea-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/delinea-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/delinea/security/delinea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delinea-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/delinea/authentication/delinea-authentication.yml
  title: ''
  type: Authentication
  url: authentication/delinea-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://delinea.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.delinea.com/online-help/library/start.htm
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/DelineaXPM
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/delinea/
- group: company
  title: ''
  type: Blog
  url: https://delinea.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://delinea.com/products/delinea-platform-bundles
- group: operate
  title: ''
  type: StatusPage
  url: https://status.delinea.com/
- group: other
  title: ''
  type: X
  url: https://x.com/DelineaInc
- group: commercial
  href: https://artifacts.apis.io/delinea/plans/delinea-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/delinea-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/delinea/rate-limits/delinea-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/delinea-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/delinea/finops/delinea-finops.yml
  title: ''
  type: FinOps
  url: finops/delinea-finops.yml
- group: commercial
  href: https://artifacts.apis.io/delinea/terms/delinea-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/delinea-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/delinea/privacy/delinea-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/delinea-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/delinea/eligibility/delinea-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/delinea-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/delinea/ai-preferences/delinea-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/delinea-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/delineaxpm/delinea-mcp
- group: docs
  title: ''
  type: Documentation
  url: https://developer.delinea.com/docs
created: '2026-06-13'
description: Delinea is a privileged access management (PAM) platform providing REST APIs for Secret Server, DevOps Secrets Vault, Privilege Manager, and Cloud Suite. It enables organizations to manage, rotate, and audit privileged credentials, sessions, and access policies across on-premises and cloud infrastructure.
examples:
- key_count: 3
  name: Configuration
  slug: configuration
- key_count: 3
  name: Directoryservices
  slug: directoryservices
- key_count: 3
  name: Folders
  slug: folders
- key_count: 3
  name: Groups
  slug: groups
- key_count: 3
  name: Platform
  slug: platform
- key_count: 3
  name: Recorded Sessions
  slug: recorded-sessions
- key_count: 3
  name: Reports
  slug: reports
- key_count: 3
  name: Secret Templates
  slug: secret-templates
- key_count: 3
  name: Secrets
  slug: secrets
- key_count: 3
  name: Users
  slug: users
- key_count: 3
  name: Workflows
  slug: workflows
finops:
- has_sources: true
  method: derived
  name: Delinea Finops
  primary_unit: ''
  service_category: ''
  slug: delinea-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/delinea.png
json_schemas:
- name: AuthenticationFailedResponse
  property_count: 1
  slug: authenticationfailedresponse
- name: BadRequestResponse
  property_count: 4
  slug: badrequestresponse
- name: AclGetCollectionAces
  property_count: 4
  slug: centrify-acl-get-collection-aces
- name: AclGetDirAces
  property_count: 4
  slug: centrify-acl-get-dir-aces
- name: AclGetFileAces
  property_count: 4
  slug: centrify-acl-get-file-aces
- name: AclGetRowAces
  property_count: 4
  slug: centrify-acl-get-row-aces
- name: AuthProfileGetProfileList
  property_count: 4
  slug: centrify-auth-profile-get-profile-list
- name: CoreGetAdTopology
  property_count: 4
  slug: centrify-core-get-ad-topology
- name: CoreGetDirectoryFileRolesAndRights
  property_count: 4
  slug: centrify-core-get-directory-file-roles-and-rights
- name: CoreGetDirectoryRolesAndRights
  property_count: 4
  slug: centrify-core-get-directory-roles-and-rights
- name: JobFlowDeleteJob
  property_count: 4
  slug: centrify-job-flow-delete-job
- name: JobFlowEvent
  property_count: 4
  slug: centrify-job-flow-event
- name: JobFlowGetJob
  property_count: 4
  slug: centrify-job-flow-get-job
- name: JobFlowGetJobs
  property_count: 4
  slug: centrify-job-flow-get-jobs
- name: JobFlowGetMyJobs
  property_count: 4
  slug: centrify-job-flow-get-my-jobs
- name: JobFlowStartJob
  property_count: 4
  slug: centrify-job-flow-start-job
- name: JsManageGetDashboardRolesAndRights
  property_count: 4
  slug: centrify-js-manage-get-dashboard-roles-and-rights
- name: JsManageGetReportRolesAndRights
  property_count: 4
  slug: centrify-js-manage-get-report-roles-and-rights
- name: LDAPDirectoryServiceGetCloudConnectors
  property_count: 4
  slug: centrify-ldapdirectory-service-get-cloud-connectors
- name: LDAPDirectoryServiceGetLDAPDirectoryServiceUuidByName
  property_count: 4
  slug: centrify-ldapdirectory-service-get-ldapdirectory-service-uuid-by-name
- name: LDAPDirectoryServiceGetMappableAttributeList
  property_count: 4
  slug: centrify-ldapdirectory-service-get-mappable-attribute-list
- name: LDAPDirectoryServiceSetPropertyToAttributeMappings
  property_count: 4
  slug: centrify-ldapdirectory-service-set-property-to-attribute-mappings
- name: LDAPDirectoryServiceTestUserLookup
  property_count: 4
  slug: centrify-ldapdirectory-service-test-user-lookup
- name: MobilePasDeleteDevice
  property_count: 4
  slug: centrify-mobile-pas-delete-device
- name: MobilePasDisableSSO
  property_count: 4
  slug: centrify-mobile-pas-disable-sso
- name: MobilePasEnableSSO
  property_count: 4
  slug: centrify-mobile-pas-enable-sso
- name: MobilePasLockClientApp
  property_count: 4
  slug: centrify-mobile-pas-lock-client-app
- name: MobilePasPingDevice
  property_count: 4
  slug: centrify-mobile-pas-ping-device
- name: MobilePasReapplyDevicePolicy
  property_count: 4
  slug: centrify-mobile-pas-reapply-device-policy
- name: OAuth2Token
  property_count: 4
  slug: centrify-oauth2-token
- name: ReportAddReports
  property_count: 4
  slug: centrify-report-add-reports
- name: ReportCopyReport
  property_count: 4
  slug: centrify-report-copy-report
- name: ReportGetDefaultReportCategories
  property_count: 4
  slug: centrify-report-get-default-report-categories
- name: ReportGetReportCollectionPermissions
  property_count: 4
  slug: centrify-report-get-report-collection-permissions
- name: ReportGetReportPermissions
  property_count: 4
  slug: centrify-report-get-report-permissions
- name: ReportGetReports
  property_count: 4
  slug: centrify-report-get-reports
- name: SaasManageGetApplication
  property_count: 4
  slug: centrify-saas-manage-get-application
- name: SaasManageGetRoleMembers
  property_count: 4
  slug: centrify-saas-manage-get-role-members
- name: SaasManageGetRole
  property_count: 4
  slug: centrify-saas-manage-get-role
- name: ServerManageGetDiscoveryProfiles
  property_count: 4
  slug: centrify-server-manage-get-discovery-profiles
- name: ServerManageGetMyWorkspaceAccounts
  property_count: 4
  slug: centrify-server-manage-get-my-workspace-accounts
- name: UPRestGetResultantAppsForUser
  property_count: 4
  slug: centrify-uprest-get-resultant-apps-for-user
- name: UserMgmtDirectoryServiceQuery
  property_count: 4
  slug: centrify-user-mgmt-directory-service-query
- name: UserMgmtGetUserInfo
  property_count: 4
  slug: centrify-user-mgmt-get-user-info
- name: AppClientCreateArgs
  property_count: 1
  slug: delinea-app-client-create-args
- name: AppClientModel
  property_count: 3
  slug: delinea-app-client-model
- name: AppClientUpdateArgs
  property_count: 2
  slug: delinea-app-client-update-args
- name: AppSettingModel
  property_count: 2
  slug: delinea-app-setting-model
- name: AppStateModel
  property_count: 3
  slug: delinea-app-state-model
- name: ApplicationAccessRequestUpdateArgs
  property_count: 1
  slug: delinea-application-access-request-update-args
- name: ApplicationAccessRequestViewModel
  property_count: 4
  slug: delinea-application-access-request-view-model
- name: BundleSettingsModel
  property_count: 10
  slug: delinea-bundle-settings-model
- name: CharacterSetCreateArgs
  property_count: 1
  slug: delinea-character-set-create-args
- name: CharacterSetModel
  property_count: 7
  slug: delinea-character-set-model
- name: CharacterSetPatchArgs
  property_count: 1
  slug: delinea-character-set-patch-args
- name: ClearLogCollectionResultModel
  property_count: 1
  slug: delinea-clear-log-collection-result-model
- name: CollectLogCollectionResultModel
  property_count: 1
  slug: delinea-collect-log-collection-result-model
- name: ConfigurationAdvancedCreateArgs
  property_count: 2
  slug: delinea-configuration-advanced-create-args
- name: ConfigurationAdvancedModel
  property_count: 3
  slug: delinea-configuration-advanced-model
- name: ConfigurationAdvancedUpdateArgs
  property_count: 2
  slug: delinea-configuration-advanced-update-args
- name: ConfigurationApplicationSettingsModel
  property_count: 30
  slug: delinea-configuration-application-settings-model
- name: ConfigurationLocalUserPasswordsModel
  property_count: 17
  slug: delinea-configuration-local-user-passwords-model
- name: ConfigurationSamlIdentityProviderModel
  property_count: 38
  slug: delinea-configuration-saml-identity-provider-model
- name: ConfigurationSecurityModel
  property_count: 25
  slug: delinea-configuration-security-model
- name: ConfigurationSessionRecordingModel
  property_count: 22
  slug: delinea-configuration-session-recording-model
- name: ConfigurationUserExperienceModel
  property_count: 16
  slug: delinea-configuration-user-experience-model
- name: ConnectionManagerSettingsModel
  property_count: 5
  slug: delinea-connection-manager-settings-model
- name: CreateInitialUserArgs
  property_count: 1
  slug: delinea-create-initial-user-args
- name: CreateInitialUserResponseModel
  property_count: 1
  slug: delinea-create-initial-user-response-model
- name: CustomCommandModel
  property_count: 8
  slug: delinea-custom-command-model
- name: DeletedModel
  property_count: 3
  slug: delinea-deleted-model
- name: DependencyChangerCreateArgs
  property_count: 1
  slug: delinea-dependency-changer-create-args
- name: DependencyChangerModel
  property_count: 14
  slug: delinea-dependency-changer-model
- name: DependencyChangerScanTemplateFieldModel
  property_count: 10
  slug: delinea-dependency-changer-scan-template-field-model
- name: DependencyScriptModel
  property_count: 7
  slug: delinea-dependency-script-model
- name: DevOpsSecretsVaultCreateTenantArgs
  property_count: 1
  slug: delinea-dev-ops-secrets-vault-create-tenant-args
- name: DevOpsSecretsVaultSyncSecretsArgs
  property_count: 1
  slug: delinea-dev-ops-secrets-vault-sync-secrets-args
- name: DevOpsSecretsVaultSyncStatusModel
  property_count: 10
  slug: delinea-dev-ops-secrets-vault-sync-status-model
- name: DevOpsSecretsVaultSyncStatusViewModel
  property_count: 10
  slug: delinea-dev-ops-secrets-vault-sync-status-view-model
- name: DevOpsSecretsVaultTenantModel
  property_count: 8
  slug: delinea-dev-ops-secrets-vault-tenant-model
- name: DevOpsSecretsVaultUpdateTenantArgs
  property_count: 1
  slug: delinea-dev-ops-secrets-vault-update-tenant-args
- name: DiagnosticsSummary
  property_count: 37
  slug: delinea-diagnostics-summary
- name: DisableHideLauncherPasswordForSecretsArgs
  property_count: 1
  slug: delinea-disable-hide-launcher-password-for-secrets-args
- name: DisableRequireViewCommentSecretsArgs
  property_count: 1
  slug: delinea-disable-require-view-comment-secrets-args
- name: DiscoveryNetworkComputerItemDetail
  property_count: 22
  slug: delinea-discovery-network-computer-item-detail
- name: DiscoveryNetworkDirectoryAccountItemDetail
  property_count: 25
  slug: delinea-discovery-network-directory-account-item-detail
- name: DiscoveryNetworkPublicKeyItemDetail
  property_count: 24
  slug: delinea-discovery-network-public-key-item-detail
- name: DiscoveryRuleAccountDetail
  property_count: 39
  slug: delinea-discovery-rule-account-detail
- name: DiscoveryScannerModel
  property_count: 26
  slug: delinea-discovery-scanner-model
- name: DiscoveryStatusModel
  property_count: 14
  slug: delinea-discovery-status-model
- name: DistributedEngineConfigurationModel
  property_count: 16
  slug: delinea-distributed-engine-configuration-model
- name: DomainNameIndexCreateArgs
  property_count: 1
  slug: delinea-domain-name-index-create-args
- name: DomainNameIndexExpireUpdateArgs
  property_count: 1
  slug: delinea-domain-name-index-expire-update-args
- name: DomainNameIndexModel
  property_count: 9
  slug: delinea-domain-name-index-model
- name: DomainNameIndexUpdateArgs
  property_count: 1
  slug: delinea-domain-name-index-update-args
- name: DualControlCreateArgs
  property_count: 4
  slug: delinea-dual-control-create-args
- name: DualControlModel
  property_count: 7
  slug: delinea-dual-control-model
- name: DualControlTypeModel
  property_count: 2
  slug: delinea-dual-control-type-model
- name: DualControlUpdateArgs
  property_count: 5
  slug: delinea-dual-control-update-args
- name: EnableHideLauncherPasswordSecretsArgs
  property_count: 1
  slug: delinea-enable-hide-launcher-password-secrets-args
- name: EnableInheritPermissionsSecretsArgs
  property_count: 1
  slug: delinea-enable-inherit-permissions-secrets-args
- name: EnableRequireViewCommentSecretsArgs
  property_count: 1
  slug: delinea-enable-require-view-comment-secrets-args
- name: EnterpriseSearchRequestArgs
  property_count: 1
  slug: delinea-enterprise-search-request-args
- name: EnterpriseSearchRequestModel
  property_count: 1
  slug: delinea-enterprise-search-request-model
- name: EnterpriseSearchResultModel
  property_count: 3
  slug: delinea-enterprise-search-result-model
- name: EventPipelineFilterSettingMapSummary
  property_count: 8
  slug: delinea-event-pipeline-filter-setting-map-summary
- name: EventPipelineFilterSummary
  property_count: 7
  slug: delinea-event-pipeline-filter-summary
- name: EventPipelineModel
  property_count: 15
  slug: delinea-event-pipeline-model
- name: EventPipelinePolicyMapModel
  property_count: 4
  slug: delinea-event-pipeline-policy-map-model
- name: EventPipelinePolicyMap
  property_count: 4
  slug: delinea-event-pipeline-policy-map
- name: EventPipelinePolicyModel
  property_count: 10
  slug: delinea-event-pipeline-policy-model
- name: EventPipelinePolicyRunActivityViewModel
  property_count: 18
  slug: delinea-event-pipeline-policy-run-activity-view-model
- name: EventPipeline
  property_count: 12
  slug: delinea-event-pipeline
- name: EventPipelineTaskSettingMapSummary
  property_count: 8
  slug: delinea-event-pipeline-task-setting-map-summary
- name: EventPipelineTaskSummary
  property_count: 8
  slug: delinea-event-pipeline-task-summary
- name: EventPipelineTrigger
  property_count: 7
  slug: delinea-event-pipeline-trigger
- name: EventPipelineTriggerSummary
  property_count: 6
  slug: delinea-event-pipeline-trigger-summary
- name: ExportBundleArgs
  property_count: 1
  slug: delinea-export-bundle-args
- name: FolderBasicModel
  property_count: 12
  slug: delinea-folder-basic-model
- name: FolderModel
  property_count: 10
  slug: delinea-folder-model
- name: GroupIpAddressRestrictionModel
  property_count: 5
  slug: delinea-group-ip-address-restriction-model
- name: GroupModel
  property_count: 18
  slug: delinea-group-model
- name: InboxMessageSummary
  property_count: 9
  slug: delinea-inbox-message-summary
- name: InboxResourceUploadArgs
  property_count: 4
  slug: delinea-inbox-resource-upload-args
- name: InboxRuleConditionDetailModel
  property_count: 10
  slug: delinea-inbox-rule-condition-detail-model
- name: InboxRuleConditionSummary
  property_count: 10
  slug: delinea-inbox-rule-condition-summary
- name: InboxRuleDetailModel
  property_count: 15
  slug: delinea-inbox-rule-detail-model
- name: InitialUserSettingsModel
  property_count: 5
  slug: delinea-initial-user-settings-model
- name: JumpboxRouteLevelSummaryModel
  property_count: 4
  slug: delinea-jumpbox-route-level-summary-model
- name: JumpboxRouteModel
  property_count: 5
  slug: delinea-jumpbox-route-model
- name: JumpboxRouteSummaryModel
  property_count: 4
  slug: delinea-jumpbox-route-summary-model
- name: LaunchedSecretModel
  property_count: 8
  slug: delinea-launched-secret-model
- name: LauncherAgentAudit
  property_count: 12
  slug: delinea-launcher-agent-audit
- name: LauncherAgentCollectionAudit
  property_count: 11
  slug: delinea-launcher-agent-collection-audit
- name: LauncherAgentCollectionUpdateArgs
  property_count: 5
  slug: delinea-launcher-agent-collection-update-args
- name: LauncherAgentModel
  property_count: 10
  slug: delinea-launcher-agent-model
- name: LauncherModel
  property_count: 8
  slug: delinea-launcher-model
- name: LauncherTypeModelV2
  property_count: 18
  slug: delinea-launcher-type-model-v2
- name: LogCollectionSummaryModel
  property_count: 2
  slug: delinea-log-collection-summary-model
- name: LongRunningTaskClearResult
  property_count: 1
  slug: delinea-long-running-task-clear-result
- name: LongRunningTaskModel
  property_count: 4
  slug: delinea-long-running-task-model
- name: MetadataFieldSectionSummaryModel
  property_count: 6
  slug: delinea-metadata-field-section-summary-model
- name: MetadataModel
  property_count: 20
  slug: delinea-metadata-model
- name: MobileConfigurationModel
  property_count: 1
  slug: delinea-mobile-configuration-model
- name: NotificationStatusModel
  property_count: 7
  slug: delinea-notification-status-model
- name: OneTimePasswordCodeModel
  property_count: 3
  slug: delinea-one-time-password-code-model
- name: OnlineActivationArgs
  property_count: 3
  slug: delinea-online-activation-args
- name: PagingOfApplicationAccessRequestAuditViewModel
  property_count: 14
  slug: delinea-paging-of-application-access-request-audit-view-model
- name: PagingOfApplicationAccessRequestViewModel
  property_count: 14
  slug: delinea-paging-of-application-access-request-view-model
- name: PagingOfCategorizedListAuditModel
  property_count: 14
  slug: delinea-paging-of-categorized-list-audit-model
- name: PagingOfCategorizedListItemModel
  property_count: 14
  slug: delinea-paging-of-categorized-list-item-model
- name: PagingOfCategorizedListItemViewModel
  property_count: 14
  slug: delinea-paging-of-categorized-list-item-view-model
- name: PagingOfCategorizedListSummary
  property_count: 14
  slug: delinea-paging-of-categorized-list-summary
- name: PagingOfCharacterSetAuditSummary
  property_count: 14
  slug: delinea-paging-of-character-set-audit-summary
- name: PagingOfCharacterSetSummary
  property_count: 14
  slug: delinea-paging-of-character-set-summary
- name: PagingOfConfigurationAdvancedSummary
  property_count: 14
  slug: delinea-paging-of-configuration-advanced-summary
- name: PagingOfCustomCommandModel
  property_count: 14
  slug: delinea-paging-of-custom-command-model
- name: PagingOfDependencyChangerSettingSummaryModel
  property_count: 14
  slug: delinea-paging-of-dependency-changer-setting-summary-model
- name: PagingOfDependencyChangerSummaryModel
  property_count: 14
  slug: delinea-paging-of-dependency-changer-summary-model
- name: PagingOfDevOpsSecretsVaultSyncStatusSummary
  property_count: 14
  slug: delinea-paging-of-dev-ops-secrets-vault-sync-status-summary
- name: PagingOfDevOpsSecretsVaultTenantAuditSummary
  property_count: 14
  slug: delinea-paging-of-dev-ops-secrets-vault-tenant-audit-summary
- name: PagingOfDevOpsSecretsVaultTenantSummary
  property_count: 14
  slug: delinea-paging-of-dev-ops-secrets-vault-tenant-summary
- name: PagingOfDomainNameIndexSummary
  property_count: 14
  slug: delinea-paging-of-domain-name-index-summary
- name: PagingOfDualControlSummary
  property_count: 14
  slug: delinea-paging-of-dual-control-summary
- name: PagingOfEngineAuditSummary
  property_count: 14
  slug: delinea-paging-of-engine-audit-summary
- name: PagingOfEngineSummaryModel
  property_count: 14
  slug: delinea-paging-of-engine-summary-model
- name: PagingOfEventPipelinePolicyAuditSummary
  property_count: 14
  slug: delinea-paging-of-event-pipeline-policy-audit-summary
- name: PagingOfEventPipelinePolicySummary
  property_count: 14
  slug: delinea-paging-of-event-pipeline-policy-summary
- name: PagingOfEventPipelineRunViewModel
  property_count: 14
  slug: delinea-paging-of-event-pipeline-run-view-model
- name: PagingOfEventPipelineSummaryModel
  property_count: 14
  slug: delinea-paging-of-event-pipeline-summary-model
- name: PagingOfEventPipelineTask
  property_count: 14
  slug: delinea-paging-of-event-pipeline-task
- name: PagingOfEventPipelineViewModel
  property_count: 14
  slug: delinea-paging-of-event-pipeline-view-model
- name: PagingOfFolderAuditSummary
  property_count: 14
  slug: delinea-paging-of-folder-audit-summary
- name: PagingOfFolderLookup
  property_count: 14
  slug: delinea-paging-of-folder-lookup
- name: PagingOfFolderSummary
  property_count: 14
  slug: delinea-paging-of-folder-summary
- name: PagingOfGroupIpAddressRestrictionModel
  property_count: 14
  slug: delinea-paging-of-group-ip-address-restriction-model
- name: PagingOfHsmConfigurationAuditViewModel
  property_count: 14
  slug: delinea-paging-of-hsm-configuration-audit-view-model
- name: PagingOfInboxMessageSummary
  property_count: 14
  slug: delinea-paging-of-inbox-message-summary
- name: PagingOfInboxResourceSummary
  property_count: 14
  slug: delinea-paging-of-inbox-resource-summary
- name: PagingOfInboxRuleLogSummary
  property_count: 14
  slug: delinea-paging-of-inbox-rule-log-summary
- name: PagingOfInboxRuleSubscriberSummary
  property_count: 14
  slug: delinea-paging-of-inbox-rule-subscriber-summary
- name: PagingOfInboxRuleSummary
  property_count: 14
  slug: delinea-paging-of-inbox-rule-summary
- name: PagingOfInboxTemplateModel
  property_count: 14
  slug: delinea-paging-of-inbox-template-model
- name: PagingOfIpAddressRestrictionSummary
  property_count: 14
  slug: delinea-paging-of-ip-address-restriction-summary
- name: PagingOfJumpboxRouteAuditModel
  property_count: 14
  slug: delinea-paging-of-jumpbox-route-audit-model
- name: PagingOfJumpboxRouteLevelViewModel
  property_count: 14
  slug: delinea-paging-of-jumpbox-route-level-view-model
- name: PagingOfJumpboxRouteSummaryModel
  property_count: 14
  slug: delinea-paging-of-jumpbox-route-summary-model
- name: PagingOfLauncherAgentCollectionSummary
  property_count: 14
  slug: delinea-paging-of-launcher-agent-collection-summary
- name: PagingOfLauncherAgentSummary
  property_count: 14
  slug: delinea-paging-of-launcher-agent-summary
- name: PagingOfLauncherDetailsV2
  property_count: 14
  slug: delinea-paging-of-launcher-details-v2
- name: PagingOfLauncherLookup
  property_count: 14
  slug: delinea-paging-of-launcher-lookup
- name: PagingOfLauncherSummary
  property_count: 14
  slug: delinea-paging-of-launcher-summary
- name: PagingOfMetadataFieldSectionSummaryModel
  property_count: 14
  slug: delinea-paging-of-metadata-field-section-summary-model
- name: PagingOfMetadataFieldSummaryModel
  property_count: 14
  slug: delinea-paging-of-metadata-field-summary-model
- name: PagingOfMetadataHistorySummaryModel
  property_count: 14
  slug: delinea-paging-of-metadata-history-summary-model
- name: PagingOfMetadataSummaryModel
  property_count: 14
  slug: delinea-paging-of-metadata-summary-model
- name: PagingOfPasswordRequirementAuditModel
  property_count: 14
  slug: delinea-paging-of-password-requirement-audit-model
- name: PagingOfPasswordRequirementsSummary
  property_count: 14
  slug: delinea-paging-of-password-requirements-summary
- name: PagingOfPasswordTypeSummary
  property_count: 14
  slug: delinea-paging-of-password-type-summary
- name: PagingOfPinnedFolderModel
  property_count: 14
  slug: delinea-paging-of-pinned-folder-model
- name: PagingOfPlatformDirectorySummary
  property_count: 14
  slug: delinea-paging-of-platform-directory-summary
- name: PagingOfPlatformUserAndGroupSearchSummary
  property_count: 14
  slug: delinea-paging-of-platform-user-and-group-search-summary
- name: PagingOfProxyAuditModel
  property_count: 14
  slug: delinea-paging-of-proxy-audit-model
- name: PagingOfProxyClientHistorySummaryAndSshProxyClientHistoryFilterQuery
  property_count: 15
  slug: delinea-paging-of-proxy-client-history-summary-and-ssh-proxy-client-history-filter-query
- name: PagingOfProxyClientSummaryAndSshProxyClientsFilterQuery
  property_count: 15
  slug: delinea-paging-of-proxy-client-summary-and-ssh-proxy-clients-filter-query
- name: PagingOfReportAuditSummary
  property_count: 14
  slug: delinea-paging-of-report-audit-summary
- name: PagingOfReportLookup
  property_count: 14
  slug: delinea-paging-of-report-lookup
- name: PagingOfReportSummary
  property_count: 14
  slug: delinea-paging-of-report-summary
- name: PagingOfRoleAuditSummary
  property_count: 14
  slug: delinea-paging-of-role-audit-summary
- name: PagingOfRoleGroupSummaryAndGroupMembershipFilter
  property_count: 15
  slug: delinea-paging-of-role-group-summary-and-group-membership-filter
- name: PagingOfRoleModel
  property_count: 14
  slug: delinea-paging-of-role-model
- name: PagingOfRolePermissionModel
  property_count: 14
  slug: delinea-paging-of-role-permission-model
- name: PagingOfScriptAuditSummary
  property_count: 14
  slug: delinea-paging-of-script-audit-summary
- name: PagingOfScriptCategorySummary
  property_count: 14
  slug: delinea-paging-of-script-category-summary
- name: PagingOfScriptSummaryModel
  property_count: 14
  slug: delinea-paging-of-script-summary-model
- name: PagingOfScriptUsageSummary
  property_count: 14
  slug: delinea-paging-of-script-usage-summary
- name: PagingOfSdkClientAccountSummaryAndSdkClientAccountFilter
  property_count: 15
  slug: delinea-paging-of-sdk-client-account-summary-and-sdk-client-account-filter
- name: PagingOfSdkClientAuditSummaryAndSdkClientAuditFilter
  property_count: 15
  slug: delinea-paging-of-sdk-client-audit-summary-and-sdk-client-audit-filter
- name: PagingOfSdkClientRuleSummaryAndSdkClientRuleFilter
  property_count: 15
  slug: delinea-paging-of-sdk-client-rule-summary-and-sdk-client-rule-filter
- name: PagingOfSecretAccessModel
  property_count: 14
  slug: delinea-paging-of-secret-access-model
- name: PagingOfSecretAccessRequestHistoryModel
  property_count: 14
  slug: delinea-paging-of-secret-access-request-history-model
- name: PagingOfSecretPolicyViewModel
  property_count: 14
  slug: delinea-paging-of-secret-policy-view-model
- name: PagingOfSimpleCategorizedList
  property_count: 14
  slug: delinea-paging-of-simple-categorized-list
- name: PagingOfSiteConnectorSummaryModel
  property_count: 14
  slug: delinea-paging-of-site-connector-summary-model
- name: PagingOfSiteLogSummaryModel
  property_count: 14
  slug: delinea-paging-of-site-log-summary-model
- name: PagingOfString
  property_count: 14
  slug: delinea-paging-of-string
- name: PagingOfSystemLogSummaryModel
  property_count: 14
  slug: delinea-paging-of-system-log-summary-model
- name: PagingOfUserIpAddressRestrictionModel
  property_count: 14
  slug: delinea-paging-of-user-ip-address-restriction-model
- name: PagingOfUserLookup
  property_count: 14
  slug: delinea-paging-of-user-lookup
- name: PasswordRequirementCreateArgs
  property_count: 1
  slug: delinea-password-requirement-create-args
- name: PasswordRequirementModel
  property_count: 15
  slug: delinea-password-requirement-model
- name: PasswordRequirementPatchArgs
  property_count: 1
  slug: delinea-password-requirement-patch-args
- name: PasswordRequirementRuleUpdateArgs
  property_count: 1
  slug: delinea-password-requirement-rule-update-args
- name: PasswordTypeCreateArgs
  property_count: 5
  slug: delinea-password-type-create-args
- name: PasswordTypeModel
  property_count: 34
  slug: delinea-password-type-model
- name: PasswordTypeUpdateArgs
  property_count: 22
  slug: delinea-password-type-update-args
- name: PbaConfigurationModel
  property_count: 25
  slug: delinea-pba-configuration-model
- name: PbaConfirmPairModel
  property_count: 2
  slug: delinea-pba-confirm-pair-model
- name: PbaHistoricalImportArgs
  property_count: 3
  slug: delinea-pba-historical-import-args
- name: PbaHistoricalImportStatusResponseMessage
  property_count: 2
  slug: delinea-pba-historical-import-status-response-message
- name: PbaHistoricalImportViewModel
  property_count: 2
  slug: delinea-pba-historical-import-view-model
- name: PlatformProvisionStatus
  property_count: 3
  slug: delinea-platform-provision-status
- name: PlatformSynchronizationStatus
  property_count: 8
  slug: delinea-platform-synchronization-status
- name: ProvisionPlatformRequestArgs
  property_count: 5
  slug: delinea-provision-platform-request-args
- name: ProxySiteViewModel
  property_count: 9
  slug: delinea-proxy-site-view-model
- name: QuartzTrigger
  property_count: 6
  slug: delinea-quartz-trigger
- name: RdpProxyConfigurationViewModel
  property_count: 10
  slug: delinea-rdp-proxy-configuration-view-model
- name: RecurringScheduleCreateArgs
  property_count: 1
  slug: delinea-recurring-schedule-create-args
- name: RecurringScheduleModel
  property_count: 9
  slug: delinea-recurring-schedule-model
- name: RecurringScheduleUpdateArgs
  property_count: 1
  slug: delinea-recurring-schedule-update-args
- name: RecycleBackgroundProcessesResultModel
  property_count: 1
  slug: delinea-recycle-background-processes-result-model
- name: RegexValuesSummary
  property_count: 1
  slug: delinea-regex-values-summary
- name: ReportExecuteArgs
  property_count: 14
  slug: delinea-report-execute-args
- name: ReportExportArgs
  property_count: 17
  slug: delinea-report-export-args
- name: ReportScheduleModel
  property_count: 14
  slug: delinea-report-schedule-model
- name: RestApiDocSummary
  property_count: 3
  slug: delinea-rest-api-doc-summary
- name: RoleCreateArgs
  property_count: 2
  slug: delinea-role-create-args
- name: RoleModel
  property_count: 5
  slug: delinea-role-model
- name: RolePermissionsAssignmentRequest
  property_count: 1
  slug: delinea-role-permissions-assignment-request
- name: ScriptModelV2
  property_count: 11
  slug: delinea-script-model-v2
- name: SdkClientAccountCreateArgs
  property_count: 5
  slug: delinea-sdk-client-account-create-args
- name: SdkClientAccountModel
  property_count: 8
  slug: delinea-sdk-client-account-model
- name: SdkClientAccountUpdateArgs
  property_count: 2
  slug: delinea-sdk-client-account-update-args
- name: SdkClientRuleCreateArgs
  property_count: 4
  slug: delinea-sdk-client-rule-create-args
- name: SdkClientRuleModel
  property_count: 6
  slug: delinea-sdk-client-rule-model
- name: SdkClientRuleUpdateArgs
  property_count: 4
  slug: delinea-sdk-client-rule-update-args
- name: SecretAccessActionResultModel
  property_count: 23
  slug: delinea-secret-access-action-result-model
- name: SecretAccessModel
  property_count: 22
  slug: delinea-secret-access-model
- name: SecretAccessOptionsModel
  property_count: 10
  slug: delinea-secret-access-options-model
- name: SecretAccessPendingRequestModel
  property_count: 24
  slug: delinea-secret-access-pending-request-model
- name: SecretDependencyCreateArgs
  property_count: 17
  slug: delinea-secret-dependency-create-args
- name: SecretDependencyModel
  property_count: 20
  slug: delinea-secret-dependency-model
- name: SecretDependencyUpdateArgs
  property_count: 18
  slug: delinea-secret-dependency-update-args
- name: SiteBasicModel
  property_count: 18
  slug: delinea-site-basic-model
- name: SshProxyConfigurationViewModel
  property_count: 25
  slug: delinea-ssh-proxy-configuration-view-model
- name: TestIntegrationResponse
  property_count: 4
  slug: delinea-test-integration-response
- name: TestRemoteScriptPsResponseModel
  property_count: 5
  slug: delinea-test-remote-script-ps-response-model
- name: ThreadInformation
  property_count: 6
  slug: delinea-thread-information
- name: UpdatePasswordRequirementForSecretsArgs
  property_count: 1
  slug: delinea-update-password-requirement-for-secrets-args
- name: UserIpAddressRestrictionModel
  property_count: 6
  slug: delinea-user-ip-address-restriction-model
- name: ValidLicenseModel
  property_count: 3
  slug: delinea-valid-license-model
- name: FolderCreateArgs
  property_count: 6
  slug: foldercreateargs
- name: FolderModel
  property_count: 10
  slug: foldermodel
- name: FolderUpdateArgs
  property_count: 7
  slug: folderupdateargs
- name: GroupCreateArgs
  property_count: 12
  slug: groupcreateargs
- name: GroupModel
  property_count: 18
  slug: groupmodel
- name: RoleCreateArgs
  property_count: 2
  slug: rolecreateargs
- name: RoleModel
  property_count: 5
  slug: rolemodel
- name: SecretCreateArgs
  property_count: 21
  slug: secretcreateargs
- name: SecretModel
  property_count: 41
  slug: secretmodel
- name: SecretPolicyModel
  property_count: 4
  slug: secretpolicymodel
- name: SecretSummary
  property_count: 29
  slug: secretsummary
- name: SecretUpdateArgs
  property_count: 30
  slug: secretupdateargs
- name: UserCreateArgs
  property_count: 15
  slug: usercreateargs
- name: UserModel
  property_count: 39
  slug: usermodel
- name: UserUpdateArgs
  property_count: 19
  slug: userupdateargs
jsonld:
- class_count: 25
  name: Delinea Context
  property_count: 7
  slug: delinea-context
- class_count: 0
  name: Delinea Graph Context
  property_count: 0
  slug: delinea-graph
layout: provider
modified: '2026-06-13'
name: Delinea
nav: Providers
network: true
overview: 'Delinea publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 128 APIs, including Activations API, AdvancedConfigSettings API, AppClients API, and 125 more. Tagged areas include Privileged Access Management, Secrets Management, Identity Security, DevOps, and Cybersecurity.


  The Delinea catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 2 Spectral governance rulesets.


  Delinea''s developer surface includes support, changelog, API reference, getting-started guide, authentication, documentation, engineering blog, and 45 more developer resources.'
plans:
- name: Delinea Plans Pricing
  plan_count: 3
  slug: delinea-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: Delinea Rate Limits
  slug: delinea-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Delinea — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: delinea-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Delinea API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: delinea-rules
score:
  band: exemplar
  composite: 67.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 61.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.33
  coverage:
    artifact_dirs: 42
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 54.1
    discoverability: 87.5
    operational_transparency: 50.0
  previous_composite: 67.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 20.2
      total: 124
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/delinea/delinea-2026-06-20T175854.png
security:
- kind: authentication
  name: Centrify Authentication
  slug: centrify-authentication
  summary_line: oauth2/http/apiKey · 4 schemes
- kind: authentication
  name: Delinea Authentication
  slug: delinea-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Delinea Domain Security
  slug: delinea-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Delinea Vulnerability Disclosure
  slug: delinea-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Delinea Trust Center
  slug: delinea-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 4
skills:
- name: delinea-create-and-get-sdk-client-account
  slug: delinea-create-and-get-sdk-client-account
  url: https://artifacts.apis.io/delinea/skills/delinea-create-and-get-sdk-client-account.md
- name: delinea-create-and-retrieve-workflow-template
  slug: delinea-create-and-retrieve-workflow-template
  url: https://artifacts.apis.io/delinea/skills/delinea-create-and-retrieve-workflow-template.md
- name: delinea-event-subscriptions-create
  slug: delinea-event-subscriptions-create
  url: https://artifacts.apis.io/delinea/skills/delinea-event-subscriptions-create.md
- name: delinea-workflow-step-create-and-retrieve
  slug: delinea-workflow-step-create-and-retrieve
  url: https://artifacts.apis.io/delinea/skills/delinea-workflow-step-create-and-retrieve.md
slug: delinea
tags:
- Privileged Access Management
- Secrets Management
- Identity Security
- DevOps
- Cybersecurity
- Identity
- Identity and Access Management
- Authentication
- SSO
- Multi-Factor Authentication
- Security
- Zero Trust
website: https://delinea.com/
---
