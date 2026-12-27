---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 2
  name: Azure Backup Agentic Access
  operation_count: 166
  slug: microsoft-azure-backup-agentic-access
  summary_line: 166 operations · 71 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AzureBackupJobResources API from Azure Backup — 2 operation(s) for azurebackupjobresources.
  name: Azure Backup Azure Backup Job Resources API
  slug: microsoft-azure-backup-azurebackupjobresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AzureBackupRecoveryPointResources API from Azure Backup — 2 operation(s) for azurebackuprecoverypointresources.
  name: Azure Backup Azure Backup Recovery Point Resources API
  slug: microsoft-azure-backup-azurebackuprecoverypointresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupEngines API from Azure Backup — 2 operation(s) for backupengines.
  name: Azure Backup Backup Engines API
  slug: microsoft-azure-backup-backupengines-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupInstanceResources API from Azure Backup — 12 operation(s) for backupinstanceresources.
  name: Azure Backup Backup Instance Resources API
  slug: microsoft-azure-backup-backupinstanceresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupInstances API from Azure Backup — 2 operation(s) for backupinstances.
  name: Azure Backup Backup Instances API
  slug: microsoft-azure-backup-backupinstances-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupOperationResults API from Azure Backup — 1 operation(s) for backupoperationresults.
  name: Azure Backup Backup Operation Results API
  slug: microsoft-azure-backup-backupoperationresults-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupOperationStatuses API from Azure Backup — 1 operation(s) for backupoperationstatuses.
  name: Azure Backup Backup Operation Statuses API
  slug: microsoft-azure-backup-backupoperationstatuses-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupProtectableItems API from Azure Backup — 1 operation(s) for backupprotectableitems.
  name: Azure Backup Backup Protectable Items API
  slug: microsoft-azure-backup-backupprotectableitems-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupProtectedItems API from Azure Backup — 1 operation(s) for backupprotecteditems.
  name: Azure Backup Backup Protected Items API
  slug: microsoft-azure-backup-backupprotecteditems-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupProtectionContainers API from Azure Backup — 1 operation(s) for backupprotectioncontainers.
  name: Azure Backup Backup Protection Containers API
  slug: microsoft-azure-backup-backupprotectioncontainers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupProtectionIntent API from Azure Backup — 1 operation(s) for backupprotectionintent.
  name: Azure Backup Backup Protection Intent API
  slug: microsoft-azure-backup-backupprotectionintent-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupResourceConfigOperationStatuses API from Azure Backup — 1 operation(s) for backupresourceconfigoperationstatuses.
  name: Azure Backup Backup Resource Config Operation Statuses API
  slug: microsoft-azure-backup-backupresourceconfigoperationstatuses-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupResourceEncryptionConfigs API from Azure Backup — 1 operation(s) for backupresourceencryptionconfigs.
  name: Azure Backup Backup Resource Encryption Configs API
  slug: microsoft-azure-backup-backupresourceencryptionconfigs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupResourceStorageConfigsNonCRR API from Azure Backup — 3 operation(s) for backupresourcestorageconfigsnoncrr.
  name: Azure Backup Backup Resource Storage Configs Non CRR API
  slug: microsoft-azure-backup-backupresourcestorageconfigsnoncrr-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupResourceVaultConfigs API from Azure Backup — 1 operation(s) for backupresourcevaultconfigs.
  name: Azure Backup Backup Resource Vault Configs API
  slug: microsoft-azure-backup-backupresourcevaultconfigs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Backups API from Azure Backup — 1 operation(s) for backups.
  name: Azure Backup Backups API
  slug: microsoft-azure-backup-backups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupStatus API from Azure Backup — 1 operation(s) for backupstatus.
  name: Azure Backup Backup Status API
  slug: microsoft-azure-backup-backupstatus-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupUsageSummaries API from Azure Backup — 1 operation(s) for backupusagesummaries.
  name: Azure Backup Backup Usage Summaries API
  slug: microsoft-azure-backup-backupusagesummaries-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupVaultOperationResults API from Azure Backup — 2 operation(s) for backupvaultoperationresults.
  name: Azure Backup Backup Vault Operation Results API
  slug: microsoft-azure-backup-backupvaultoperationresults-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupVaultResources API from Azure Backup — 6 operation(s) for backupvaultresources.
  name: Azure Backup Backup Vault Resources API
  slug: microsoft-azure-backup-backupvaultresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupWorkloadItems API from Azure Backup — 1 operation(s) for backupworkloaditems.
  name: Azure Backup Backup Workload Items API
  slug: microsoft-azure-backup-backupworkloaditems-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BaseBackupPolicyResources API from Azure Backup — 2 operation(s) for basebackuppolicyresources.
  name: Azure Backup Base Backup Policy Resources API
  slug: microsoft-azure-backup-basebackuppolicyresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BMSPrepareDataMoveOperationResult API from Azure Backup — 1 operation(s) for bmspreparedatamoveoperationresult.
  name: Azure Backup BMS Prepare Data Move Operation Result API
  slug: microsoft-azure-backup-bmspreparedatamoveoperationresult-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ConfigureSourceScan API from Azure Backup — 1 operation(s) for configuresourcescan.
  name: Azure Backup Configure Source Scan API
  slug: microsoft-azure-backup-configuresourcescan-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DeletedBackupInstanceResources API from Azure Backup — 3 operation(s) for deletedbackupinstanceresources.
  name: Azure Backup Deleted Backup Instance Resources API
  slug: microsoft-azure-backup-deletedbackupinstanceresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DeletedBackupVaults API from Azure Backup — 2 operation(s) for deletedbackupvaults.
  name: Azure Backup Deleted Backup Vaults API
  slug: microsoft-azure-backup-deletedbackupvaults-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DppBaseResourceOperationGroup API from Azure Backup — 10 operation(s) for dppbaseresourceoperationgroup.
  name: Azure Backup Dpp Base Resource Operation Group API
  slug: microsoft-azure-backup-dppbaseresourceoperationgroup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExportJobsOperationResults API from Azure Backup — 1 operation(s) for exportjobsoperationresults.
  name: Azure Backup Export Jobs Operation Results API
  slug: microsoft-azure-backup-exportjobsoperationresults-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FeatureSupport API from Azure Backup — 1 operation(s) for featuresupport.
  name: Azure Backup Feature Support API
  slug: microsoft-azure-backup-featuresupport-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FetchTieringCost API from Azure Backup — 1 operation(s) for fetchtieringcost.
  name: Azure Backup Fetch Tiering Cost API
  slug: microsoft-azure-backup-fetchtieringcost-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The GetTieringCostOperationResult API from Azure Backup — 1 operation(s) for gettieringcostoperationresult.
  name: Azure Backup Get Tiering Cost Operation Result API
  slug: microsoft-azure-backup-gettieringcostoperationresult-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ItemLevelRecoveryConnections API from Azure Backup — 3 operation(s) for itemlevelrecoveryconnections.
  name: Azure Backup Item Level Recovery Connections API
  slug: microsoft-azure-backup-itemlevelrecoveryconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The JobCancellations API from Azure Backup — 1 operation(s) for jobcancellations.
  name: Azure Backup Job Cancellations API
  slug: microsoft-azure-backup-jobcancellations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The JobOperationResults API from Azure Backup — 1 operation(s) for joboperationresults.
  name: Azure Backup Job Operation Results API
  slug: microsoft-azure-backup-joboperationresults-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Jobs API from Azure Backup — 1 operation(s) for jobs.
  name: Azure Backup Jobs API
  slug: microsoft-azure-backup-jobs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operation API from Azure Backup — 1 operation(s) for operation.
  name: Azure Backup Operation API
  slug: microsoft-azure-backup-operation-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateEndpointConnectionResources API from Azure Backup — 1 operation(s) for privateendpointconnectionresources.
  name: Azure Backup Private Endpoint Connection Resources API
  slug: microsoft-azure-backup-privateendpointconnectionresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateEndpointOperationStatuses API from Azure Backup — 1 operation(s) for privateendpointoperationstatuses.
  name: Azure Backup Private Endpoint Operation Statuses API
  slug: microsoft-azure-backup-privateendpointoperationstatuses-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ProtectableContainers API from Azure Backup — 1 operation(s) for protectablecontainers.
  name: Azure Backup Protectable Containers API
  slug: microsoft-azure-backup-protectablecontainers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ProtectedItemOperationResults API from Azure Backup — 1 operation(s) for protecteditemoperationresults.
  name: Azure Backup Protected Item Operation Results API
  slug: microsoft-azure-backup-protecteditemoperationresults-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ProtectedItemOperationStatuses API from Azure Backup — 1 operation(s) for protecteditemoperationstatuses.
  name: Azure Backup Protected Item Operation Statuses API
  slug: microsoft-azure-backup-protecteditemoperationstatuses-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ProtectedItems API from Azure Backup — 1 operation(s) for protecteditems.
  name: Azure Backup Protected Items API
  slug: microsoft-azure-backup-protecteditems-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ProtectionContainerOperationResults API from Azure Backup — 1 operation(s) for protectioncontaineroperationresults.
  name: Azure Backup Protection Container Operation Results API
  slug: microsoft-azure-backup-protectioncontaineroperationresults-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ProtectionContainerRefreshOperationResults API from Azure Backup — 1 operation(s) for protectioncontainerrefreshoperationresults.
  name: Azure Backup Protection Container Refresh Operation Results API
  slug: microsoft-azure-backup-protectioncontainerrefreshoperationresults-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ProtectionContainerRefreshOperationStatuses API from Azure Backup — 1 operation(s) for protectioncontainerrefreshoperationstatuses.
  name: Azure Backup Protection Container Refresh Operation Statuses API
  slug: microsoft-azure-backup-protectioncontainerrefreshoperationstatuses-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ProtectionContainers API from Azure Backup — 3 operation(s) for protectioncontainers.
  name: Azure Backup Protection Containers API
  slug: microsoft-azure-backup-protectioncontainers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ProtectionIntent API from Azure Backup — 1 operation(s) for protectionintent.
  name: Azure Backup Protection Intent API
  slug: microsoft-azure-backup-protectionintent-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ProtectionIntentResources API from Azure Backup — 1 operation(s) for protectionintentresources.
  name: Azure Backup Protection Intent Resources API
  slug: microsoft-azure-backup-protectionintentresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ProtectionPolicyOperationResults API from Azure Backup — 1 operation(s) for protectionpolicyoperationresults.
  name: Azure Backup Protection Policy Operation Results API
  slug: microsoft-azure-backup-protectionpolicyoperationresults-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ProtectionPolicyOperationStatuses API from Azure Backup — 1 operation(s) for protectionpolicyoperationstatuses.
  name: Azure Backup Protection Policy Operation Statuses API
  slug: microsoft-azure-backup-protectionpolicyoperationstatuses-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Providers API from Azure Backup — 1 operation(s) for providers.
  name: Azure Backup Providers API
  slug: microsoft-azure-backup-providers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RecoveryPointsRecommendedForMove API from Azure Backup — 1 operation(s) for recoverypointsrecommendedformove.
  name: Azure Backup Recovery Points Recommended For Move API
  slug: microsoft-azure-backup-recoverypointsrecommendedformove-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ResourceGuardProxies API from Azure Backup — 1 operation(s) for resourceguardproxies.
  name: Azure Backup Resource Guard Proxies API
  slug: microsoft-azure-backup-resourceguardproxies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ResourceGuardProxy API from Azure Backup — 2 operation(s) for resourceguardproxy.
  name: Azure Backup Resource Guard Proxy API
  slug: microsoft-azure-backup-resourceguardproxy-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ResourceGuardProxyBaseResources API from Azure Backup — 3 operation(s) for resourceguardproxybaseresources.
  name: Azure Backup Resource Guard Proxy Base Resources API
  slug: microsoft-azure-backup-resourceguardproxybaseresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ResourceGuardResources API from Azure Backup — 3 operation(s) for resourceguardresources.
  name: Azure Backup Resource Guard Resources API
  slug: microsoft-azure-backup-resourceguardresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ResourceGuards API from Azure Backup — 2 operation(s) for resourceguards.
  name: Azure Backup Resource Guards API
  slug: microsoft-azure-backup-resourceguards-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Restores API from Azure Backup — 1 operation(s) for restores.
  name: Azure Backup Restores API
  slug: microsoft-azure-backup-restores-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SecurityPINs API from Azure Backup — 1 operation(s) for securitypins.
  name: Azure Backup Security PINs API
  slug: microsoft-azure-backup-securitypins-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SoftDeletedContainers API from Azure Backup — 1 operation(s) for softdeletedcontainers.
  name: Azure Backup Soft Deleted Containers API
  slug: microsoft-azure-backup-softdeletedcontainers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Backup — 10 operation(s) for subscriptions.
  name: Azure Backup Subscriptions API
  slug: microsoft-azure-backup-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TieringCostOperationStatus API from Azure Backup — 1 operation(s) for tieringcostoperationstatus.
  name: Azure Backup Tiering Cost Operation Status API
  slug: microsoft-azure-backup-tieringcostoperationstatus-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ValidateOperation API from Azure Backup — 1 operation(s) for validateoperation.
  name: Azure Backup Validate Operation API
  slug: microsoft-azure-backup-validateoperation-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ValidateOperationResults API from Azure Backup — 1 operation(s) for validateoperationresults.
  name: Azure Backup Validate Operation Results API
  slug: microsoft-azure-backup-validateoperationresults-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ValidateOperationStatuses API from Azure Backup — 1 operation(s) for validateoperationstatuses.
  name: Azure Backup Validate Operation Statuses API
  slug: microsoft-azure-backup-validateoperationstatuses-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Backup Jobs API from Azure Backup — 1 operation(s) for backup jobs.
  name: Azure Backup Backup Jobs API
  slug: microsoft-azure-backup-backup-jobs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Backup Policies API from Azure Backup — 1 operation(s) for backup policies.
  name: Azure Backup Backup Policies API
  slug: microsoft-azure-backup-backup-policies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Job Details API from Azure Backup — 1 operation(s) for job details.
  name: Azure Backup Job Details API
  slug: microsoft-azure-backup-job-details-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Backup — 2 operation(s) for operations.
  name: Azure Backup Operations API
  slug: microsoft-azure-backup-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Protection Policies API from Azure Backup — 1 operation(s) for protection policies.
  name: Azure Backup Protection Policies API
  slug: microsoft-azure-backup-protection-policies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Recovery Points API from Azure Backup — 5 operation(s) for recovery points.
  name: Azure Backup Recovery Points API
  slug: microsoft-azure-backup-recovery-points-api
artifact_total: 177
collections:
- collection_type: open
  name: Azure Backup REST Operations API
  slug: open-microsoft-azure-backup-operations-api
- collection_type: open
  name: Azure Backup REST Operations Vaults API
  slug: open-microsoft-azure-backup-vaults-api
- collection_type: open
  name: Azure Backup REST API
  slug: open-microsoft-azure-backup
common:
- group: other
  href: https://artifacts.apis.io/microsoft-azure-backup/capabilities/microsoft-azure-backup-capability-edges.yml
  title: Azure Backup Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-backup-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-backup/rules/microsoft-azure-backup-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-backup-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-backup/json-ld/microsoft-azure-backup-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-backup-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-backup/vocabulary/microsoft-azure-backup-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-backup-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-backup/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-backup/data-model/microsoft-azure-backup-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-backup-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-backup/cli/microsoft-azure-backup-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-backup-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-backup/conventions/microsoft-azure-backup-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-backup-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
- group: design
  href: https://artifacts.apis.io/microsoft-azure-backup/lifecycle/microsoft-azure-backup-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-backup-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-backup/errors/microsoft-azure-backup-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-backup-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-backup/conformance/microsoft-azure-backup-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-backup-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-backup/llms/microsoft-azure-backup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-backup-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-backup/well-known/microsoft-azure-backup-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-backup-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-backup/well-known/microsoft-azure-backup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-backup-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-backup/hosts/microsoft-azure-backup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-backup-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-backup/vendors/microsoft-azure-backup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-backup-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-backup/packages/microsoft-azure-backup-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-azure-backup-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-backup/packages/microsoft-azure-backup-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-backup-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.azure.com/
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-backup/security/microsoft-azure-backup-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-azure-backup-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-backup/security/microsoft-azure-backup-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-backup-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-backup/plans/microsoft-azure-backup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-backup-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-backup/rate-limits/microsoft-azure-backup-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-backup-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-backup/finops/microsoft-azure-backup-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-backup-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-backup/agentic-access/microsoft-azure-backup-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-backup-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-backup/security/microsoft-azure-backup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-backup-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-backup/authentication/microsoft-azure-backup-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-backup-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-backup/scopes/microsoft-azure-backup-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-backup-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/feed/
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-backup/terms/microsoft-azure-backup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-azure-backup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-backup/compliance/microsoft-azure-backup-compliance.yml
  title: ''
  type: Attestations
  url: compliance/microsoft-azure-backup-compliance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-backup/eligibility/microsoft-azure-backup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-azure-backup-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-backup/ai-preferences/microsoft-azure-backup-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-azure-backup-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-backup/data-license/microsoft-azure-backup-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-azure-backup-data-license.yml
created: '2026-03-13'
description: Learn how Azure Backup contributes to your business continuity and disaster recovery (BCDR) strategy by backing up data to the Azure clouds.
finops:
- has_sources: false
  method: generated
  name: Azure Backup Finops
  primary_unit: request
  service_category: API
  slug: microsoft-azure-backup-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-azure-backup.png
json_schemas:
- name: AzureBackupFindRestorableTimeRangesRequest
  property_count: 3
  slug: microsoft-azure-backup-azure-backup-find-restorable-time-ranges-request
- name: AzureBackupFindRestorableTimeRangesResponseResource
  property_count: 5
  slug: microsoft-azure-backup-azure-backup-find-restorable-time-ranges-response-resource
- name: AzureBackupJobResourceList
  property_count: 2
  slug: microsoft-azure-backup-azure-backup-job-resource-list
- name: AzureBackupJobResource
  property_count: 1
  slug: microsoft-azure-backup-azure-backup-job-resource
- name: AzureBackupRecoveryPointResourceList
  property_count: 2
  slug: microsoft-azure-backup-azure-backup-recovery-point-resource-list
- name: AzureBackupRecoveryPointResource
  property_count: 1
  slug: microsoft-azure-backup-azure-backup-recovery-point-resource
- name: AzureBackupRehydrationRequest
  property_count: 3
  slug: microsoft-azure-backup-azure-backup-rehydration-request
- name: AzureBackupRestoreRequest
  property_count: 6
  slug: microsoft-azure-backup-azure-backup-restore-request
- name: AzureVMResourceFeatureSupportResponse
  property_count: 1
  slug: microsoft-azure-backup-azure-vmresource-feature-support-response
- name: BackupEngineBaseResourceList
  property_count: 2
  slug: microsoft-azure-backup-backup-engine-base-resource-list
- name: BackupEngineBaseResource
  property_count: 4
  slug: microsoft-azure-backup-backup-engine-base-resource
- name: BackupInstanceResourceList
  property_count: 2
  slug: microsoft-azure-backup-backup-instance-resource-list
- name: BackupInstanceResource
  property_count: 2
  slug: microsoft-azure-backup-backup-instance-resource
- name: BackupManagementUsageList
  property_count: 2
  slug: microsoft-azure-backup-backup-management-usage-list
- name: BackupRequestResource
  property_count: 4
  slug: microsoft-azure-backup-backup-request-resource
- name: BackupResourceConfigResource
  property_count: 4
  slug: microsoft-azure-backup-backup-resource-config-resource
- name: BackupResourceEncryptionConfigExtendedResource
  property_count: 4
  slug: microsoft-azure-backup-backup-resource-encryption-config-extended-resource
- name: BackupResourceEncryptionConfigResource
  property_count: 4
  slug: microsoft-azure-backup-backup-resource-encryption-config-resource
- name: BackupResourceVaultConfigResource
  property_count: 4
  slug: microsoft-azure-backup-backup-resource-vault-config-resource
- name: BackupStatusRequest
  property_count: 3
  slug: microsoft-azure-backup-backup-status-request
- name: BackupStatusResponse
  property_count: 11
  slug: microsoft-azure-backup-backup-status-response
- name: BackupVaultResourceList
  property_count: 2
  slug: microsoft-azure-backup-backup-vault-resource-list
- name: BackupVaultResource
  property_count: 3
  slug: microsoft-azure-backup-backup-vault-resource
- name: BaseBackupPolicyResourceList
  property_count: 2
  slug: microsoft-azure-backup-base-backup-policy-resource-list
- name: BaseBackupPolicyResource
  property_count: 1
  slug: microsoft-azure-backup-base-backup-policy-resource
- name: CheckNameAvailabilityResult
  property_count: 3
  slug: microsoft-azure-backup-check-name-availability-result
- name: ClientDiscoveryResponse
  property_count: 2
  slug: microsoft-azure-backup-client-discovery-response
- name: CrossRegionRestoreRequestObject
  property_count: 2
  slug: microsoft-azure-backup-cross-region-restore-request-object
- name: DeletedBackupInstanceResourceList
  property_count: 2
  slug: microsoft-azure-backup-deleted-backup-instance-resource-list
- name: DeletedBackupInstanceResource
  property_count: 1
  slug: microsoft-azure-backup-deleted-backup-instance-resource
- name: DeletedBackupVaultResourceListResult
  property_count: 2
  slug: microsoft-azure-backup-deleted-backup-vault-resource-list-result
- name: DeletedBackupVaultResource
  property_count: 1
  slug: microsoft-azure-backup-deleted-backup-vault-resource
- name: DppBaseResourceList
  property_count: 2
  slug: microsoft-azure-backup-dpp-base-resource-list
- name: DppBaseResource
  property_count: 0
  slug: microsoft-azure-backup-dpp-base-resource
- name: ExportJobsResult
  property_count: 4
  slug: microsoft-azure-backup-export-jobs-result
- name: FeatureSupportRequest
  property_count: 1
  slug: microsoft-azure-backup-feature-support-request
- name: FetchSecondaryRPsRequestParameters
  property_count: 2
  slug: microsoft-azure-backup-fetch-secondary-rps-request-parameters
- name: FetchTieringCostInfoRequest
  property_count: 3
  slug: microsoft-azure-backup-fetch-tiering-cost-info-request
- name: GetRPExtendedInfoRequestResource
  property_count: 8
  slug: microsoft-azure-backup-get-rpextended-info-request-resource
- name: ILRRequestResource
  property_count: 4
  slug: microsoft-azure-backup-ilrrequest-resource
- name: InstantItemRecoveryOperationResultRequest
  property_count: 1
  slug: microsoft-azure-backup-instant-item-recovery-operation-result-request
- name: InstantItemRecoveryTarget
  property_count: 1
  slug: microsoft-azure-backup-instant-item-recovery-target
- name: JobResourceList
  property_count: 2
  slug: microsoft-azure-backup-job-resource-list
- name: JobResource
  property_count: 8
  slug: microsoft-azure-backup-job-resource
- name: ListRecoveryPointsRecommendedForMoveRequest
  property_count: 2
  slug: microsoft-azure-backup-list-recovery-points-recommended-for-move-request
- name: MoveRPAcrossTiersRequest
  property_count: 3
  slug: microsoft-azure-backup-move-rpacross-tiers-request
- name: OperationJobExtendedInfo
  property_count: 2
  slug: microsoft-azure-backup-operation-job-extended-info
- name: OperationListResult
  property_count: 2
  slug: microsoft-azure-backup-operation-list-result
- name: OperationList
  property_count: 2
  slug: microsoft-azure-backup-operation-list
- name: OperationResource
  property_count: 7
  slug: microsoft-azure-backup-operation-resource
- name: OperationResultInfoBaseResource
  property_count: 3
  slug: microsoft-azure-backup-operation-result-info-base-resource
- name: OperationStatus
  property_count: 7
  slug: microsoft-azure-backup-operation-status
- name: PatchResourceGuardInput
  property_count: 1
  slug: microsoft-azure-backup-patch-resource-guard-input
- name: PatchResourceRequestInput
  property_count: 3
  slug: microsoft-azure-backup-patch-resource-request-input
- name: PreValidateEnableBackupRequest
  property_count: 4
  slug: microsoft-azure-backup-pre-validate-enable-backup-request
- name: PreValidateEnableBackupResponse
  property_count: 6
  slug: microsoft-azure-backup-pre-validate-enable-backup-response
- name: PrepareDataMoveRequest
  property_count: 5
  slug: microsoft-azure-backup-prepare-data-move-request
- name: PrivateEndpointConnectionResource
  property_count: 4
  slug: microsoft-azure-backup-private-endpoint-connection-resource
- name: ProtectableContainerResourceList
  property_count: 2
  slug: microsoft-azure-backup-protectable-container-resource-list
- name: ProtectedItemConfigureSourceScanRequest
  property_count: 1
  slug: microsoft-azure-backup-protected-item-configure-source-scan-request
- name: ProtectedItemResourceList
  property_count: 2
  slug: microsoft-azure-backup-protected-item-resource-list
- name: ProtectedItemResource
  property_count: 4
  slug: microsoft-azure-backup-protected-item-resource
- name: ProtectionContainerResourceList
  property_count: 2
  slug: microsoft-azure-backup-protection-container-resource-list
- name: ProtectionContainerResource
  property_count: 4
  slug: microsoft-azure-backup-protection-container-resource
- name: ProtectionIntentResourceList
  property_count: 2
  slug: microsoft-azure-backup-protection-intent-resource-list
- name: ProtectionIntentResource
  property_count: 4
  slug: microsoft-azure-backup-protection-intent-resource
- name: ProtectionPolicyResourceList
  property_count: 2
  slug: microsoft-azure-backup-protection-policy-resource-list
- name: ProtectionPolicyResource
  property_count: 4
  slug: microsoft-azure-backup-protection-policy-resource
- name: RecoveryPointResourceList
  property_count: 2
  slug: microsoft-azure-backup-recovery-point-resource-list
- name: RecoveryPointResource
  property_count: 8
  slug: microsoft-azure-backup-recovery-point-resource
- name: ResourceGuardProxyBaseResourceList
  property_count: 2
  slug: microsoft-azure-backup-resource-guard-proxy-base-resource-list
- name: ResourceGuardProxyBaseResource
  property_count: 4
  slug: microsoft-azure-backup-resource-guard-proxy-base-resource
- name: ResourceGuardResourceList
  property_count: 2
  slug: microsoft-azure-backup-resource-guard-resource-list
- name: ResourceGuardResource
  property_count: 2
  slug: microsoft-azure-backup-resource-guard-resource
- name: ResourceList
  property_count: 2
  slug: microsoft-azure-backup-resource-list
- name: Resource
  property_count: 6
  slug: microsoft-azure-backup-resource
- name: RestoreRequestResource
  property_count: 4
  slug: microsoft-azure-backup-restore-request-resource
- name: RPExtendedInfoResourceList
  property_count: 2
  slug: microsoft-azure-backup-rpextended-info-resource-list
- name: SecurityPinBase
  property_count: 1
  slug: microsoft-azure-backup-security-pin-base
- name: TieringCostInfo
  property_count: 1
  slug: microsoft-azure-backup-tiering-cost-info
- name: TokenInformation
  property_count: 3
  slug: microsoft-azure-backup-token-information
- name: TriggerDataMoveRequest
  property_count: 6
  slug: microsoft-azure-backup-trigger-data-move-request
- name: UnlockDeleteRequest
  property_count: 2
  slug: microsoft-azure-backup-unlock-delete-request
- name: UnlockDeleteResponse
  property_count: 1
  slug: microsoft-azure-backup-unlock-delete-response
- name: ValidateCrossRegionRestoreRequestObject
  property_count: 2
  slug: microsoft-azure-backup-validate-cross-region-restore-request-object
- name: ValidateOperationRequestResource
  property_count: 2
  slug: microsoft-azure-backup-validate-operation-request-resource
- name: ValidateOperationsResponse
  property_count: 1
  slug: microsoft-azure-backup-validate-operations-response
- name: VaultStorageConfigOperationResultResponse
  property_count: 1
  slug: microsoft-azure-backup-vault-storage-config-operation-result-response
- name: WorkloadItemResourceList
  property_count: 2
  slug: microsoft-azure-backup-workload-item-resource-list
- name: WorkloadProtectableItemResourceList
  property_count: 2
  slug: microsoft-azure-backup-workload-protectable-item-resource-list
jsonld:
- class_count: 5
  name: Microsoft Azure Backup Context
  property_count: 11
  slug: microsoft-azure-backup-context
layout: provider
modified: '2026-05-19'
name: Azure Backup
nav: Providers
network: true
overview: 'Azure Backup publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 71 APIs, including Azure Backup Job Resources API, Azure Backup Recovery Point Resources API, Backup Engines API, and 68 more. Tagged areas include Backup, Data Protection, Disaster Recovery, and Recovery Services.


  The Azure Backup catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Backup''s developer surface includes CLI, changelog, getting-started guide, documentation, authentication, developer portal, pricing, and 41 more developer resources.'
plans:
- name: Azure Backup Plans Pricing
  plan_count: 3
  slug: microsoft-azure-backup-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 4
  name: Azure Backup Rate Limits
  slug: microsoft-azure-backup-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Azure Backup API Rules
  rule_count: 60
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 15
  slug: microsoft-azure-backup-rules
scopes:
- name: Azure Backup Scopes
  scope_count: 1
  slug: microsoft-azure-backup-scopes
  summary_line: 1 scope · implicit
score:
  band: exemplar
  composite: 69.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.24
  coverage:
    artifact_dirs: 40
    catalog_earned: 76.8
    catalog_earned_first_party: 24.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 61.1
    developer_ergonomics: 66.9
    discoverability: 67.9
    operational_transparency: 71.4
  previous_composite: 69.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 71
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-azure-backup/microsoft-azure-backup-2026-06-20T185400.png
security:
- kind: authentication
  name: Azure Backup Authentication
  slug: microsoft-azure-backup-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Backup Domain Security
  slug: microsoft-azure-backup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Backup Vulnerability Disclosure
  slug: microsoft-azure-backup-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Azure Backup Trust Center
  slug: microsoft-azure-backup-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: azure-backup-restore-from-recovery-point
  slug: microsoft-azure-backup-restore
  url: https://artifacts.apis.io/microsoft-azure-backup/skills/microsoft-azure-backup-restore.md
- name: azure-backup-trigger-on-demand-backup
  slug: microsoft-azure-backup-trigger-backup
  url: https://artifacts.apis.io/microsoft-azure-backup/skills/microsoft-azure-backup-trigger-backup.md
slug: microsoft-azure-backup
tags:
- Backup
- Data Protection
- Disaster Recovery
- Recovery Services
website: https://www.microsoft.com/
---
