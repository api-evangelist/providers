---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: verified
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
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 84
  human_in_the_loop: 0
  name: Azure Key Vault Agentic Access
  operation_count: 155
  slug: microsoft-azure-key-vault-agentic-access
  summary_line: 155 operations · 84 acting
api_count: 9
apis:
- description: 'REST API for creating, importing, updating, and performing cryptographic operations with keys in Azure Key Vault. Supports RSA, EC, and symmetric key types with operations including encrypt, decrypt, '
  name: Azure Key Vault Keys API
  slug: azure-key-vault-keys-api
- description: REST API for securely storing and managing secrets such as passwords, connection strings, and API keys in Azure Key Vault.
  name: Azure Key Vault Secrets API
  slug: azure-key-vault-secrets-api
- description: REST API for creating, importing, managing, and renewing certificates in Azure Key Vault.
  name: Azure Key Vault Certificates API
  slug: azure-key-vault-certificates-api
- baseURL: https://{vault-name}.vault.azure.net
  baseurl_source: declared
  description: Operations for creating, importing, managing, and renewing certificates including lifecycle management and certificate authority integration.
  name: Azure Key Vault Certificates API
  phrasing_intents:
  - id: GetCertificates
    intent: List certificates in a key vault
    question: Which certificates are stored in my key vault?
  - id: DeleteCertificate
    intent: Delete a certificate and its policy
    question: How do I remove a certificate from my key vault?
  - id: GetCertificate
    intent: Get a certificate version
    question: What are the details of a specific certificate version?
  - id: UpdateCertificate
    intent: Update a certificate's attributes
    question: Can I change the attributes of an existing certificate?
  - id: BackupCertificate
    intent: Back up a certificate
    question: How do I back up a certificate so I can restore it later?
  - id: CreateCertificate
    intent: Create a new certificate
    question: How do I create a new certificate in a key vault?
  - id: ImportCertificate
    intent: Import an existing certificate
    question: How do I import a certificate with its private key into a key vault?
  - id: GetCertificateOperation
    intent: Get a certificate creation operation
    question: What is the status of a certificate I am creating?
  phrasing_ops: 23
  slug: microsoft-azure-key-vault-certificates-api
- baseURL: https://{vault-name}.vault.azure.net
  baseurl_source: declared
  description: The Deletedcertificates API from Azure Key Vault — 3 operation(s) for deletedcertificates.
  name: Azure Key Vault Deletedcertificates API
  phrasing_intents:
  - id: GetDeletedCertificates
    intent: List deleted certificates
    question: Which certificates in my vault are deleted and can still be recovered?
  - id: GetDeletedCertificate
    intent: Get a deleted certificate
    question: What are the attributes of a deleted certificate, like its retention interval?
  - id: PurgeDeletedCertificate
    intent: Permanently delete a deleted certificate
    question: How do I permanently remove a deleted certificate so it can't be recovered?
  - id: RecoverDeletedCertificate
    intent: Recover a deleted certificate
    question: Can I bring back a certificate I deleted by mistake?
  phrasing_ops: 4
  slug: microsoft-azure-key-vault-deletedcertificates-api
- baseURL: https://{vault-name}.vault.azure.net
  baseurl_source: declared
  description: The Deletedkeys API from Azure Key Vault — 3 operation(s) for deletedkeys.
  name: Azure Key Vault Deletedkeys API
  phrasing_intents:
  - id: GetDeletedKeys
    intent: List deleted keys in a vault
    question: Which keys were deleted from my Key Vault?
  - id: GetDeletedKey
    intent: Get a deleted key's public part
    question: Can I read the public part of a key that was deleted?
  - id: PurgeDeletedKey
    intent: Permanently delete a deleted key
    question: How do I permanently remove a deleted key from the vault?
  - id: RecoverDeletedKey
    intent: Restore a deleted key
    question: Can I bring back a key I deleted by mistake?
  phrasing_ops: 4
  slug: microsoft-azure-key-vault-deletedkeys-api
- baseURL: https://{vault-name}.vault.azure.net
  baseurl_source: declared
  description: The Deletedsecrets API from Azure Key Vault — 3 operation(s) for deletedsecrets.
  name: Azure Key Vault Deletedsecrets API
  phrasing_intents:
  - id: GetDeletedSecrets
    intent: List soft-deleted secrets
    question: Which secrets have been deleted from my vault but not yet purged?
  - id: GetDeletedSecret
    intent: Get a deleted secret
    question: Can I read the attributes of a secret I deleted?
  - id: PurgeDeletedSecret
    intent: Permanently delete a deleted secret
    question: How do I permanently remove a deleted secret so it can't be recovered?
  - id: RecoverDeletedSecret
    intent: Recover a deleted secret
    question: Can I bring back a secret I deleted by mistake?
  phrasing_ops: 4
  slug: microsoft-azure-key-vault-deletedsecrets-api
- baseURL: https://{vault-name}.vault.azure.net
  baseurl_source: declared
  description: The Rng API from Azure Key Vault — 1 operation(s) for rng.
  name: Azure Key Vault Rng API
  phrasing_intents:
  - id: GetRandomBytes
    intent: Get random bytes from a managed HSM
    question: Can I pull random bytes from a managed HSM-backed key vault?
  phrasing_ops: 1
  slug: microsoft-azure-key-vault-rng-api
- baseURL: https://{vault-name}.vault.azure.net
  baseurl_source: declared
  description: The Backup API from Azure Key Vault — 2 operation(s) for backup.
  name: Azure Key Vault Backup API
  phrasing_intents:
  - id: FullBackup
    intent: Start a full backup of the key vault
    question: How do I back up my entire key vault to blob storage?
  - id: FullBackupStatus
    intent: Check the status of a full backup
    question: Has my full key vault backup finished?
  phrasing_ops: 2
  slug: microsoft-azure-key-vault-backup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DeletedManagedHsms API from Azure Key Vault — 2 operation(s) for deletedmanagedhsms.
  name: Azure Key Vault Deleted Managed Hsms API
  phrasing_intents:
  - id: ManagedHsms_GetDeleted
    intent: Get a deleted managed HSM
    question: Can I read the details of a managed HSM I deleted?
  - id: ManagedHsms_PurgeDeleted
    intent: Permanently purge a deleted managed HSM
    question: How do I permanently delete a managed HSM I deleted by mistake?
  phrasing_ops: 2
  slug: microsoft-azure-key-vault-deletedmanagedhsms-api
- baseURL: https://{vault-name}.vault.azure.net
  baseurl_source: declared
  description: The DeletedStorage API from Azure Key Vault — 6 operation(s) for deletedstorage.
  name: Azure Key Vault Deleted Storage API
  phrasing_intents:
  - id: GetDeletedStorageAccounts
    intent: List soft-deleted storage accounts
    question: Which storage accounts were deleted from my Key Vault vault?
  - id: GetDeletedStorageAccount
    intent: Get a deleted storage account
    question: What attributes does a deleted storage account have?
  - id: PurgeDeletedStorageAccount
    intent: Permanently purge a deleted storage account
    question: How do I permanently remove a deleted storage account from the vault?
  - id: RecoverDeletedStorageAccount
    intent: Recover a deleted storage account
    question: Can I restore a storage account I deleted from the vault?
  - id: GetDeletedSasDefinitions
    intent: List soft-deleted SAS definitions for a storage account
    question: Which SAS definitions were deleted from a storage account?
  - id: GetDeletedSasDefinition
    intent: Get a deleted SAS definition
    question: What attributes does a deleted SAS definition have?
  - id: RecoverDeletedSasDefinition
    intent: Recover a deleted SAS definition
    question: Can I restore a SAS definition I deleted from a storage account?
  phrasing_ops: 7
  slug: microsoft-azure-key-vault-deletedstorage-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DeletedVaults API from Azure Key Vault — 2 operation(s) for deletedvaults.
  name: Azure Key Vault Deleted Vaults API
  phrasing_intents:
  - id: Vaults_GetDeleted
    intent: Get a deleted key vault
    question: Can I read the details of a key vault that was soft-deleted?
  - id: Vaults_PurgeDeleted
    intent: Permanently purge a deleted key vault
    question: How do I permanently delete a soft-deleted key vault?
  phrasing_ops: 2
  slug: microsoft-azure-key-vault-deletedvaults-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The KeyOperationGroup API from Azure Key Vault — 2 operation(s) for keyoperationgroup.
  name: Azure Key Vault Key Operation Group API
  phrasing_intents:
  - id: Keys_ListVersions
    intent: List versions of a key in a key vault
    question: Which versions of a key exist in my key vault?
  - id: Keys_GetVersion
    intent: Get one version of a key
    question: How do I fetch a specific version of a key?
  phrasing_ops: 2
  slug: microsoft-azure-key-vault-keyoperationgroup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedHsmKeyOperationGroup API from Azure Key Vault — 2 operation(s) for managedhsmkeyoperationgroup.
  name: Azure Key Vault Managed Hsm Key Operation Group API
  phrasing_intents:
  - id: ManagedHsmKeys_ListVersions
    intent: List versions of a key in a managed HSM
    question: Which versions of a key exist in my Azure Managed HSM?
  - id: ManagedHsmKeys_GetVersion
    intent: Get a key version in a managed HSM
    question: How do I read one specific version of a key in a managed HSM?
  phrasing_ops: 2
  slug: microsoft-azure-key-vault-managedhsmkeyoperationgroup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedHsmKeys API from Azure Key Vault — 2 operation(s) for managedhsmkeys.
  name: Azure Key Vault Managed Hsm Keys API
  phrasing_intents:
  - id: ManagedHsmKeys_List
    intent: List keys in a managed HSM
    question: Which keys are stored in my Azure Managed HSM?
  - id: ManagedHsmKeys_Get
    intent: Get a key from a managed HSM
    question: What are the current version and attributes of a key in my managed HSM?
  - id: ManagedHsmKeys_CreateIfNotExist
    intent: Create a key in a managed HSM if it does not exist
    question: How do I create a key in a managed HSM only if it doesn't already exist?
  phrasing_ops: 3
  slug: microsoft-azure-key-vault-managedhsmkeys-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedHsms API from Azure Key Vault — 5 operation(s) for managedhsms.
  name: Azure Key Vault Managed Hsms API
  phrasing_intents:
  - id: ManagedHsms_ListBySubscription
    intent: List managed HSM pools in a subscription
    question: Which Azure Managed HSM pools exist across my subscription?
  - id: ManagedHsms_ListByResourceGroup
    intent: List managed HSM pools in a resource group
    question: What managed HSM pools live in one resource group?
  - id: ManagedHsms_Get
    intent: Get a managed HSM pool
    question: How do I look up one managed HSM pool by name?
  - id: ManagedHsms_CreateOrUpdate
    intent: Create or replace a managed HSM pool
    question: How do I create a new managed HSM pool?
  - id: ManagedHsms_Update
    intent: Update a managed HSM pool
    question: Can I change the tags on an existing managed HSM pool?
  - id: ManagedHsms_Delete
    intent: Delete a managed HSM pool
    question: How do I delete a managed HSM pool?
  - id: MHSMPrivateLinkResources_ListByMHSMResource
    intent: List private link resources for a managed HSM pool
    question: Which private link resources does my managed HSM pool support?
  - id: MHSMRegions_ListByResource
    intent: List regions for a managed HSM pool
    question: In which regions is my managed HSM pool available?
  phrasing_ops: 8
  slug: microsoft-azure-key-vault-managedhsms-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MhsmPrivateEndpointConnections API from Azure Key Vault — 2 operation(s) for mhsmprivateendpointconnections.
  name: Azure Key Vault Mhsm Private Endpoint Connections API
  phrasing_intents:
  - id: MHSMPrivateEndpointConnections_ListByResource
    intent: List private endpoint connections on a managed HSM
    question: Which private endpoint connections are attached to my managed HSM?
  - id: MHSMPrivateEndpointConnections_Get
    intent: Get a private endpoint connection on a managed HSM
    question: What is the approval state of one private endpoint connection on my managed HSM?
  - id: MHSMPrivateEndpointConnections_Put
    intent: Approve or update a managed HSM private endpoint connection
    question: How do I approve a private endpoint connection on my managed HSM?
  - id: MHSMPrivateEndpointConnections_Delete
    intent: Remove a private endpoint connection from a managed HSM
    question: How do I disconnect a private endpoint connection from my managed HSM?
  phrasing_ops: 4
  slug: microsoft-azure-key-vault-mhsmprivateendpointconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Key Vault — 1 operation(s) for operations.
  name: Azure Key Vault Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List Key Vault provider operations
    question: What operations does the Microsoft.KeyVault resource provider support?
  phrasing_ops: 1
  slug: microsoft-azure-key-vault-operations-api
- baseURL: https://{vault-name}.vault.azure.net
  baseurl_source: declared
  description: The Prebackup API from Azure Key Vault — 1 operation(s) for prebackup.
  name: Azure Key Vault Prebackup API
  phrasing_intents:
  - id: PreFullBackup
    intent: Check whether a full backup can be taken
    question: Can I run a full backup on my managed HSM?
  phrasing_ops: 1
  slug: microsoft-azure-key-vault-prebackup-api
- baseURL: https://{vault-name}.vault.azure.net
  baseurl_source: declared
  description: The Prerestore API from Azure Key Vault — 1 operation(s) for prerestore.
  name: Azure Key Vault Prerestore API
  phrasing_intents:
  - id: PreFullRestoreOperation
    intent: Check a full restore is possible
    question: Can I check whether a full restore of my key vault is possible before doing it?
  phrasing_ops: 1
  slug: microsoft-azure-key-vault-prerestore-api
- baseURL: https://{vault-name}.vault.azure.net
  baseurl_source: declared
  description: The Providers API from Azure Key Vault — 4 operation(s) for providers.
  name: Azure Key Vault Providers API
  phrasing_intents:
  - id: RoleAssignments_ListForScope
    intent: List role assignments at a scope
    question: Which users have been assigned roles at a given scope?
  - id: RoleAssignments_Get
    intent: Get a role assignment
    question: What principal and role does a specific role assignment give?
  - id: RoleAssignments_Create
    intent: Assign a role to a principal
    question: How do I give a user a role at a scope?
  - id: RoleAssignments_Delete
    intent: Remove a role assignment
    question: How do I revoke a user's role at a scope?
  - id: RoleDefinitions_List
    intent: List role definitions at a scope
    question: What custom roles are defined at a scope?
  - id: RoleDefinitions_Get
    intent: Get a role definition
    question: What permissions does a specific role definition grant?
  - id: RoleDefinitions_CreateOrUpdate
    intent: Create or update a custom role definition
    question: How do I define a custom role for a scope?
  - id: RoleDefinitions_Delete
    intent: Delete a custom role definition
    question: How do I remove a custom role definition?
  phrasing_ops: 8
  slug: microsoft-azure-key-vault-providers-api
- baseURL: https://{vault-name}.vault.azure.net
  baseurl_source: declared
  description: The Restore API from Azure Key Vault — 2 operation(s) for restore.
  name: Azure Key Vault Restore API
  phrasing_intents:
  - id: FullRestoreOperation
    intent: Restore a backed-up key vault
    question: How do I restore a key vault from a backup stored in Blob Storage?
  - id: RestoreStatus
    intent: Check a key vault restore job
    question: Has my key vault restore job finished?
  phrasing_ops: 2
  slug: microsoft-azure-key-vault-restore-api
- baseURL: https://{vault-name}.vault.azure.net
  baseurl_source: declared
  description: The Settings API from Azure Key Vault — 2 operation(s) for settings.
  name: Azure Key Vault Settings API
  phrasing_intents:
  - id: GetSettings
    intent: List Key Vault account settings
    question: Which account settings can I configure on my Key Vault?
  - id: GetSetting
    intent: Get one Key Vault account setting
    question: What is the current value of a specific Key Vault account setting?
  - id: UpdateSetting
    intent: Update a Key Vault account setting
    question: How do I change a Key Vault account setting?
  phrasing_ops: 3
  slug: microsoft-azure-key-vault-settings-api
- baseURL: https://{vault-name}.vault.azure.net
  baseurl_source: declared
  description: The Storage API from Azure Key Vault — 7 operation(s) for storage.
  name: Azure Key Vault Storage API
  phrasing_intents:
  - id: GetStorageAccounts
    intent: List storage accounts in a vault
    question: Which storage accounts does my key vault manage?
  - id: BackupStorageAccount
    intent: Back up a storage account
    question: How do I download a backup of a managed storage account?
  - id: RestoreStorageAccount
    intent: Restore a backed-up storage account
    question: How do I restore a backed-up storage account into a vault?
  - id: DeleteStorageAccount
    intent: Delete a storage account
    question: How do I remove a storage account from my vault?
  - id: GetStorageAccount
    intent: Get a storage account
    question: What is the resource ID of a managed storage account?
  - id: SetStorageAccount
    intent: Create or update a storage account
    question: How do I register a storage account with my key vault?
  - id: UpdateStorageAccount
    intent: Update a storage account's attributes
    question: How do I change the active key or regeneration period of a storage account?
  - id: RegenerateStorageAccountKey
    intent: Regenerate a storage account key
    question: How do I rotate the key on a managed storage account?
  phrasing_ops: 13
  slug: microsoft-azure-key-vault-storage-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Key Vault — 5 operation(s) for subscriptions.
  name: Azure Key Vault Subscriptions API
  phrasing_intents:
  - id: ManagedHsms_CheckMhsmNameAvailability
    intent: Check a managed HSM name for availability
    question: Is a managed HSM name already taken in my subscription?
  - id: Vaults_CheckNameAvailability
    intent: Check a vault name for availability
    question: Is a key vault name already in use?
  - id: ManagedHsms_ListDeleted
    intent: List deleted managed HSMs
    question: Which managed HSMs were deleted in my subscription?
  - id: Vaults_ListDeleted
    intent: List deleted key vaults
    question: Which key vaults were deleted in my subscription?
  - id: Vaults_List
    intent: List key vaults in a subscription
    question: What key vaults exist in my subscription?
  phrasing_ops: 5
  slug: microsoft-azure-key-vault-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Vaults API from Azure Key Vault — 5 operation(s) for vaults.
  name: Azure Key Vault Vaults API
  phrasing_intents:
  - id: Vaults_ListBySubscription
    intent: List key vaults in a subscription
    question: Which Azure Key Vault instances exist across my whole subscription?
  - id: Vaults_ListByResourceGroup
    intent: List key vaults in a resource group
    question: What key vaults are in one resource group?
  - id: Vaults_Get
    intent: Get a key vault
    question: How do I look up one key vault by name?
  - id: Vaults_CreateOrUpdate
    intent: Create or replace a key vault
    question: How do I create a new key vault in a resource group?
  - id: Vaults_Update
    intent: Update a key vault's tags or properties
    question: Can I change the tags on an existing key vault?
  - id: Vaults_Delete
    intent: Delete a key vault
    question: How do I delete a key vault?
  - id: Vaults_UpdateAccessPolicy
    intent: Update a vault's access policies
    question: How do I change who has access to a key vault?
  - id: PrivateLinkResources_ListByVault
    intent: List private link resources for a vault
    question: Which private link resources does my key vault support?
  phrasing_ops: 8
  slug: microsoft-azure-key-vault-vaults-api
- baseURL: https://{vault-name}.vault.azure.net
  baseurl_source: declared
  description: The Securitydomain API from Azure Key Vault — 4 operation(s) for securitydomain.
  name: Azure Key Vault Securitydomain API
  phrasing_intents:
  - id: HSMSecurityDomain_Download
    intent: Download the managed HSM security domain
    question: How do I retrieve the security domain from my managed HSM?
  - id: HSMSecurityDomain_DownloadPending
    intent: Check the security domain download status
    question: Is my managed HSM security domain download still pending?
  - id: HSMSecurityDomain_TransferKey
    intent: Get the security domain transfer key
    question: Where do I get the transfer key for my managed HSM security domain?
  - id: HSMSecurityDomain_Upload
    intent: Restore the security domain to the HSM
    question: How do I restore a security domain back into my managed HSM?
  - id: HSMSecurityDomain_UploadPending
    intent: Check the security domain upload status
    question: Is my managed HSM security domain upload still pending?
  phrasing_ops: 5
  slug: microsoft-azure-key-vault-securitydomain-api
- baseURL: https://{vault-name}.vault.azure.net
  baseurl_source: declared
  description: The Keys API from Azure Key Vault — 20 operation(s) for keys.
  name: Azure Key Vault Keys API
  phrasing_intents:
  - id: SelectiveKeyRestoreOperation
    intent: Restore a key from a blob backup
    question: How do I restore a deleted key from a blob storage backup?
  - id: GetKeys
    intent: List keys in the vault
    question: Which keys are stored in my Key Vault?
  - id: ImportKey
    intent: Import an externally created key
    question: How do I bring an existing key into Key Vault?
  - id: DeleteKey
    intent: Delete a key from the vault
    question: How do I permanently remove a key from Key Vault?
  - id: GetKey
    intent: Get a key's public part
    question: What public key material is stored for a key?
  - id: UpdateKey
    intent: Update a key's attributes
    question: How do I change the attributes of an existing key?
  - id: GetKeyAttestation
    intent: Get a key with its attestation blob
    question: Can I get a key along with its attestation evidence?
  - id: decrypt
    intent: Decrypt a block of ciphertext
    question: How do I decrypt data with a stored key?
  phrasing_ops: 24
  slug: microsoft-azure-key-vault-keys-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Azure Key Vault — 2 operation(s) for private endpoint connections.
  name: Azure Key Vault Private Endpoint Connections API
  phrasing_intents:
  - id: PrivateEndpointConnections_ListByResource
    intent: List private endpoint connections on a key vault
    question: Which private endpoint connections are attached to my key vault?
  - id: PrivateEndpointConnections_Get
    intent: Get a private endpoint connection on a key vault
    question: What is the state of one private endpoint connection on my key vault?
  - id: PrivateEndpointConnections_Put
    intent: Update a private endpoint connection on a key vault
    question: How do I approve or reject a private endpoint connection on a key vault?
  - id: PrivateEndpointConnections_Delete
    intent: Delete a private endpoint connection on a key vault
    question: How do I remove a private endpoint connection from my key vault?
  phrasing_ops: 4
  slug: microsoft-azure-key-vault-private-endpoint-connections-api
- baseURL: https://{vault-name}.vault.azure.net
  baseurl_source: declared
  description: The Secrets API from Azure Key Vault — 8 operation(s) for secrets.
  name: Azure Key Vault Secrets API
  phrasing_intents:
  - id: GetSecrets
    intent: List secrets in a key vault
    question: Which secrets are stored in my Azure Key Vault?
  - id: SetSecret
    intent: Set a secret in a key vault
    question: How do I store a password or API key in Key Vault?
  - id: DeleteSecret
    intent: Delete a secret from a key vault
    question: Can I permanently remove a secret from Key Vault?
  - id: GetSecret
    intent: Get a secret version
    question: What is the current value of a stored secret?
  - id: UpdateSecret
    intent: Update a secret's attributes
    question: Can I change the tags or content type of an existing secret?
  - id: BackupSecret
    intent: Back up a secret
    question: How do I back up a secret so I can restore it later?
  - id: GetSecretVersions
    intent: List all versions of a secret
    question: What versions exist for a given secret?
  - id: RestoreSecret
    intent: Restore a backed-up secret
    question: How do I restore a secret from a backup blob?
  phrasing_ops: 12
  slug: microsoft-azure-key-vault-secrets-api
artifact_total: 288
asyncapis:
- description: ''
  name: Microsoft Azure Key Vault Event Grid Events
  slug: microsoft-azure-key-vault-event-grid-events
collections:
- collection_type: postman
  name: Azure Key Vault Data Plane Certificates API
  slug: postman-microsoft-azure-key-vault-certificates-api
- collection_type: postman
  name: Azure Key Vault Data Plane Certificates Keys API
  slug: postman-microsoft-azure-key-vault-keys-api
- collection_type: postman
  name: Azure Key Vault Data Plane Certificates Secrets API
  slug: postman-microsoft-azure-key-vault-secrets-api
- collection_type: open
  name: Azure Key Vault Data Plane API
  slug: open-azure-key-vault-data-plane
- collection_type: open
  name: Azure Key Vault Data Plane Certificates API
  slug: open-microsoft-azure-key-vault-certificates-api
- collection_type: open
  name: Azure Key Vault Data Plane Certificates Keys API
  slug: open-microsoft-azure-key-vault-keys-api
- collection_type: open
  name: Azure Key Vault Data Plane Certificates Secrets API
  slug: open-microsoft-azure-key-vault-secrets-api
common:
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-key-vault/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-key-vault/changelog/microsoft-azure-key-vault-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-azure-key-vault-changelog.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/key-vault/general/overview
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-key-vault/finops/microsoft-azure-key-vault-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-key-vault-finops.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-key-vault/rate-limits/microsoft-azure-key-vault-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-key-vault-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-key-vault/plans/microsoft-azure-key-vault-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-key-vault-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-key-vault/rules/microsoft-azure-key-vault-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-key-vault-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-key-vault/rules/microsoft-azure-key-vault-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-key-vault-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-key-vault/rules/microsoft-azure-key-vault-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-key-vault-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-key-vault/rules/azure-key-vault-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-key-vault-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-key-vault/json-ld/microsoft-azure-key-vault-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-key-vault-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-key-vault/vocabulary/microsoft-azure-key-vault-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-key-vault-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-key-vault/data-model/microsoft-azure-key-vault-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-key-vault-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-key-vault/cli/microsoft-azure-key-vault-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-key-vault-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-key-vault/conventions/microsoft-azure-key-vault-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-key-vault-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: design
  href: https://artifacts.apis.io/microsoft-azure-key-vault/lifecycle/microsoft-azure-key-vault-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-key-vault-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-key-vault/errors/microsoft-azure-key-vault-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-key-vault-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-key-vault/conformance/microsoft-azure-key-vault-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-key-vault-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-key-vault/llms/microsoft-azure-key-vault-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-key-vault-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-azure-key-vault/mcp/microsoft-azure-key-vault-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-azure-key-vault-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-key-vault/mcp/microsoft-azure-key-vault-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-azure-key-vault-mcp.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-key-vault/well-known/microsoft-azure-key-vault-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-key-vault-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-key-vault/well-known/microsoft-azure-key-vault-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-key-vault-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-key-vault/hosts/microsoft-azure-key-vault-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-key-vault-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-key-vault/vendors/microsoft-azure-key-vault-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-key-vault-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-key-vault/packages/microsoft-azure-key-vault-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-key-vault-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: docs
  title: ''
  type: Documentation
  url: https://docs.azure.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-key-vault/security/microsoft-azure-key-vault-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-azure-key-vault-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-key-vault/security/microsoft-azure-key-vault-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-key-vault-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-key-vault/plans/azure-key-vault-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azure-key-vault-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-key-vault/rate-limits/azure-key-vault-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/azure-key-vault-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-key-vault/finops/azure-key-vault-finops.yml
  title: ''
  type: FinOps
  url: finops/azure-key-vault-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-key-vault/capabilities/microsoft-azure-key-vault-capability-edges.yml
  title: Azure Key Vault Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-key-vault-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azure-key-vault/overview
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-key-vault/agentic-access/microsoft-azure-key-vault-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-key-vault-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-key-vault/security/microsoft-azure-key-vault-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-key-vault-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-key-vault/authentication/microsoft-azure-key-vault-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-key-vault-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-key-vault/scopes/microsoft-azure-key-vault-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-key-vault-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.microsoft.com/en-us/azure/key-vault/general/whats-new
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/key-vault/
- group: design
  href: https://artifacts.apis.io/microsoft-azure-key-vault/rules/azure-key-vault-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/azure-key-vault-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-key-vault/vocabulary/azure-key-vault-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/azure-key-vault-vocabulary.yaml
created: '2024'
description: Azure Key Vault is a cloud service for securely storing and accessing secrets, keys, and certificates. It helps safeguard cryptographic keys and secrets used by cloud applications and services.
examples:
- key_count: 1
  name: Azure Key Vault Data Plane Backup Secret Result Example
  slug: azure-key-vault-data-plane-backup-secret-result-example
- key_count: 6
  name: Azure Key Vault Data Plane Certificate Attributes Example
  slug: azure-key-vault-data-plane-certificate-attributes-example
- key_count: 7
  name: Azure Key Vault Data Plane Certificate Bundle Example
  slug: azure-key-vault-data-plane-certificate-bundle-example
- key_count: 1
  name: Azure Key Vault Data Plane Certificate Create Parameters Example
  slug: azure-key-vault-data-plane-certificate-create-parameters-example
- key_count: 3
  name: Azure Key Vault Data Plane Certificate Import Parameters Example
  slug: azure-key-vault-data-plane-certificate-import-parameters-example
- key_count: 4
  name: Azure Key Vault Data Plane Certificate Item Example
  slug: azure-key-vault-data-plane-certificate-item-example
- key_count: 2
  name: Azure Key Vault Data Plane Certificate List Result Example
  slug: azure-key-vault-data-plane-certificate-list-result-example
- key_count: 7
  name: Azure Key Vault Data Plane Certificate Operation Example
  slug: azure-key-vault-data-plane-certificate-operation-example
- key_count: 2
  name: Azure Key Vault Data Plane Certificate Policy Example
  slug: azure-key-vault-data-plane-certificate-policy-example
- key_count: 1
  name: Azure Key Vault Data Plane Certificate Update Parameters Example
  slug: azure-key-vault-data-plane-certificate-update-parameters-example
- key_count: 3
  name: Azure Key Vault Data Plane Deleted Certificate Bundle Example
  slug: azure-key-vault-data-plane-deleted-certificate-bundle-example
- key_count: 3
  name: Azure Key Vault Data Plane Deleted Key Bundle Example
  slug: azure-key-vault-data-plane-deleted-key-bundle-example
- key_count: 3
  name: Azure Key Vault Data Plane Deleted Secret Bundle Example
  slug: azure-key-vault-data-plane-deleted-secret-bundle-example
- key_count: 0
  name: Azure Key Vault Data Plane Deletion Recovery Level Example
  slug: azure-key-vault-data-plane-deletion-recovery-level-example
- key_count: 2
  name: Azure Key Vault Data Plane Error Example
  slug: azure-key-vault-data-plane-error-example
- key_count: 3
  name: Azure Key Vault Data Plane Issuer Parameters Example
  slug: azure-key-vault-data-plane-issuer-parameters-example
- key_count: 0
  name: Azure Key Vault Data Plane Json Web Key Curve Name Example
  slug: azure-key-vault-data-plane-json-web-key-curve-name-example
- key_count: 14
  name: Azure Key Vault Data Plane Json Web Key Example
  slug: azure-key-vault-data-plane-json-web-key-example
- key_count: 0
  name: Azure Key Vault Data Plane Json Web Key Operation Example
  slug: azure-key-vault-data-plane-json-web-key-operation-example
- key_count: 0
  name: Azure Key Vault Data Plane Json Web Key Type Example
  slug: azure-key-vault-data-plane-json-web-key-type-example
- key_count: 8
  name: Azure Key Vault Data Plane Key Attributes Example
  slug: azure-key-vault-data-plane-key-attributes-example
- key_count: 2
  name: Azure Key Vault Data Plane Key Bundle Example
  slug: azure-key-vault-data-plane-key-bundle-example
- key_count: 4
  name: Azure Key Vault Data Plane Key Create Parameters Example
  slug: azure-key-vault-data-plane-key-create-parameters-example
- key_count: 3
  name: Azure Key Vault Data Plane Key Item Example
  slug: azure-key-vault-data-plane-key-item-example
- key_count: 2
  name: Azure Key Vault Data Plane Key List Result Example
  slug: azure-key-vault-data-plane-key-list-result-example
- key_count: 5
  name: Azure Key Vault Data Plane Key Operation Result Example
  slug: azure-key-vault-data-plane-key-operation-result-example
- key_count: 5
  name: Azure Key Vault Data Plane Key Operations Parameters Example
  slug: azure-key-vault-data-plane-key-operations-parameters-example
- key_count: 3
  name: Azure Key Vault Data Plane Key Properties Example
  slug: azure-key-vault-data-plane-key-properties-example
- key_count: 3
  name: Azure Key Vault Data Plane Key Release Policy Example
  slug: azure-key-vault-data-plane-key-release-policy-example
- key_count: 2
  name: Azure Key Vault Data Plane Key Sign Parameters Example
  slug: azure-key-vault-data-plane-key-sign-parameters-example
- key_count: 2
  name: Azure Key Vault Data Plane Key Update Parameters Example
  slug: azure-key-vault-data-plane-key-update-parameters-example
- key_count: 0
  name: Azure Key Vault Data Plane Key Vault Error Example
  slug: azure-key-vault-data-plane-key-vault-error-example
- key_count: 3
  name: Azure Key Vault Data Plane Key Verify Parameters Example
  slug: azure-key-vault-data-plane-key-verify-parameters-example
- key_count: 1
  name: Azure Key Vault Data Plane Key Verify Result Example
  slug: azure-key-vault-data-plane-key-verify-result-example
- key_count: 2
  name: Azure Key Vault Data Plane Lifetime Action Example
  slug: azure-key-vault-data-plane-lifetime-action-example
- key_count: 6
  name: Azure Key Vault Data Plane Secret Attributes Example
  slug: azure-key-vault-data-plane-secret-attributes-example
- key_count: 6
  name: Azure Key Vault Data Plane Secret Bundle Example
  slug: azure-key-vault-data-plane-secret-bundle-example
- key_count: 4
  name: Azure Key Vault Data Plane Secret Item Example
  slug: azure-key-vault-data-plane-secret-item-example
- key_count: 2
  name: Azure Key Vault Data Plane Secret List Result Example
  slug: azure-key-vault-data-plane-secret-list-result-example
- key_count: 1
  name: Azure Key Vault Data Plane Secret Properties Example
  slug: azure-key-vault-data-plane-secret-properties-example
- key_count: 1
  name: Azure Key Vault Data Plane Secret Restore Parameters Example
  slug: azure-key-vault-data-plane-secret-restore-parameters-example
- key_count: 3
  name: Azure Key Vault Data Plane Secret Set Parameters Example
  slug: azure-key-vault-data-plane-secret-set-parameters-example
- key_count: 2
  name: Azure Key Vault Data Plane Secret Update Parameters Example
  slug: azure-key-vault-data-plane-secret-update-parameters-example
- key_count: 5
  name: Azure Key Vault Data Plane Subject Alternative Names Example
  slug: azure-key-vault-data-plane-subject-alternative-names-example
- key_count: 4
  name: Azure Key Vault Data Plane X509 Certificate Properties Example
  slug: azure-key-vault-data-plane-x509-certificate-properties-example
features:
- description: Create, import, and manage cryptographic keys with support for RSA, EC, and symmetric key types.
  name: Key Management
- description: Securely store and control access to passwords, connection strings, API keys, and other secrets.
  name: Secrets Management
- description: Automate certificate creation, renewal, and management with certificate authority integration.
  name: Certificate Lifecycle
- description: Perform encrypt, decrypt, sign, verify, wrap, and unwrap operations using managed keys.
  name: Cryptographic Operations
- description: Use hardware security modules for FIPS 140-2 Level 2 validated key protection.
  name: HSM-Backed Keys
- description: Recover accidentally deleted vaults, keys, secrets, and certificates with configurable retention.
  name: Soft Delete and Purge Protection
finops:
- has_sources: true
  method: derived
  name: Azure Key Vault Finops
  primary_unit: ''
  service_category: ''
  slug: azure-key-vault-finops
  template: true
- has_sources: true
  method: generated
  name: Azure Key Vault Finops
  primary_unit: ''
  service_category: Security / Key Management
  slug: microsoft-azure-key-vault-finops
  template: false
image: https://azure.microsoft.com/svghandler/key-vault/
integrations:
- description: Reference Key Vault secrets and certificates directly from App Service configuration.
  name: Azure App Service
- description: Mount Key Vault secrets as volumes in AKS pods using the Secrets Store CSI Driver.
  name: Azure Kubernetes Service
- description: Use Key Vault secrets in CI/CD pipelines for secure deployment automation.
  name: Azure DevOps
- description: Encrypt Azure VM disks using customer-managed keys stored in Key Vault.
  name: Azure Disk Encryption
- description: Enable Transparent Data Encryption with customer-managed keys from Key Vault.
  name: Azure SQL Database
json_schemas:
- name: BackupSecretResult
  property_count: 1
  slug: azure-key-vault-data-plane-backup-secret-result
- name: CertificateAttributes
  property_count: 6
  slug: azure-key-vault-data-plane-certificate-attributes
- name: CertificateBundle
  property_count: 7
  slug: azure-key-vault-data-plane-certificate-bundle
- name: CertificateCreateParameters
  property_count: 1
  slug: azure-key-vault-data-plane-certificate-create-parameters
- name: CertificateImportParameters
  property_count: 3
  slug: azure-key-vault-data-plane-certificate-import-parameters
- name: CertificateItem
  property_count: 4
  slug: azure-key-vault-data-plane-certificate-item
- name: CertificateListResult
  property_count: 2
  slug: azure-key-vault-data-plane-certificate-list-result
- name: CertificateOperation
  property_count: 7
  slug: azure-key-vault-data-plane-certificate-operation
- name: CertificatePolicy
  property_count: 2
  slug: azure-key-vault-data-plane-certificate-policy
- name: CertificateUpdateParameters
  property_count: 1
  slug: azure-key-vault-data-plane-certificate-update-parameters
- name: DeletedCertificateBundle
  property_count: 3
  slug: azure-key-vault-data-plane-deleted-certificate-bundle
- name: DeletedKeyBundle
  property_count: 3
  slug: azure-key-vault-data-plane-deleted-key-bundle
- name: DeletedSecretBundle
  property_count: 3
  slug: azure-key-vault-data-plane-deleted-secret-bundle
- name: DeletionRecoveryLevel
  property_count: 0
  slug: azure-key-vault-data-plane-deletion-recovery-level
- name: Error
  property_count: 2
  slug: azure-key-vault-data-plane-error
- name: IssuerParameters
  property_count: 3
  slug: azure-key-vault-data-plane-issuer-parameters
- name: JsonWebKeyCurveName
  property_count: 0
  slug: azure-key-vault-data-plane-json-web-key-curve-name
- name: JsonWebKeyOperation
  property_count: 0
  slug: azure-key-vault-data-plane-json-web-key-operation
- name: JsonWebKey
  property_count: 14
  slug: azure-key-vault-data-plane-json-web-key
- name: JsonWebKeyType
  property_count: 0
  slug: azure-key-vault-data-plane-json-web-key-type
- name: KeyAttributes
  property_count: 8
  slug: azure-key-vault-data-plane-key-attributes
- name: KeyBundle
  property_count: 2
  slug: azure-key-vault-data-plane-key-bundle
- name: KeyCreateParameters
  property_count: 4
  slug: azure-key-vault-data-plane-key-create-parameters
- name: KeyItem
  property_count: 3
  slug: azure-key-vault-data-plane-key-item
- name: KeyListResult
  property_count: 2
  slug: azure-key-vault-data-plane-key-list-result
- name: KeyOperationResult
  property_count: 5
  slug: azure-key-vault-data-plane-key-operation-result
- name: KeyOperationsParameters
  property_count: 5
  slug: azure-key-vault-data-plane-key-operations-parameters
- name: KeyProperties
  property_count: 3
  slug: azure-key-vault-data-plane-key-properties
- name: KeyReleasePolicy
  property_count: 3
  slug: azure-key-vault-data-plane-key-release-policy
- name: KeySignParameters
  property_count: 2
  slug: azure-key-vault-data-plane-key-sign-parameters
- name: KeyUpdateParameters
  property_count: 2
  slug: azure-key-vault-data-plane-key-update-parameters
- name: KeyVaultError
  property_count: 0
  slug: azure-key-vault-data-plane-key-vault-error
- name: KeyVerifyParameters
  property_count: 3
  slug: azure-key-vault-data-plane-key-verify-parameters
- name: KeyVerifyResult
  property_count: 1
  slug: azure-key-vault-data-plane-key-verify-result
- name: LifetimeAction
  property_count: 2
  slug: azure-key-vault-data-plane-lifetime-action
- name: SecretAttributes
  property_count: 6
  slug: azure-key-vault-data-plane-secret-attributes
- name: SecretBundle
  property_count: 6
  slug: azure-key-vault-data-plane-secret-bundle
- name: SecretItem
  property_count: 4
  slug: azure-key-vault-data-plane-secret-item
- name: SecretListResult
  property_count: 2
  slug: azure-key-vault-data-plane-secret-list-result
- name: SecretProperties
  property_count: 1
  slug: azure-key-vault-data-plane-secret-properties
- name: SecretRestoreParameters
  property_count: 1
  slug: azure-key-vault-data-plane-secret-restore-parameters
- name: SecretSetParameters
  property_count: 3
  slug: azure-key-vault-data-plane-secret-set-parameters
- name: SecretUpdateParameters
  property_count: 2
  slug: azure-key-vault-data-plane-secret-update-parameters
- name: SubjectAlternativeNames
  property_count: 5
  slug: azure-key-vault-data-plane-subject-alternative-names
- name: X509CertificateProperties
  property_count: 4
  slug: azure-key-vault-data-plane-x509-certificate-properties
- name: Azure Key Vault Secret Bundle
  property_count: 7
  slug: azure-key-vault-secret
- name: BackupSecretResult
  property_count: 1
  slug: microsoft-azure-key-vault-backupsecretresult
- name: CertificateBundle
  property_count: 10
  slug: microsoft-azure-key-vault-certificate-bundle
- name: CertificateAttributes
  property_count: 7
  slug: microsoft-azure-key-vault-certificateattributes
- name: CertificateBundle
  property_count: 9
  slug: microsoft-azure-key-vault-certificatebundle
- name: CertificateCreateParameters
  property_count: 3
  slug: microsoft-azure-key-vault-certificatecreateparameters
- name: CertificateImportParameters
  property_count: 5
  slug: microsoft-azure-key-vault-certificateimportparameters
- name: CertificateItem
  property_count: 5
  slug: microsoft-azure-key-vault-certificateitem
- name: CertificateListResult
  property_count: 2
  slug: microsoft-azure-key-vault-certificatelistresult
- name: CertificateOperation
  property_count: 9
  slug: microsoft-azure-key-vault-certificateoperation
- name: CertificatePolicy
  property_count: 7
  slug: microsoft-azure-key-vault-certificatepolicy
- name: CertificateUpdateParameters
  property_count: 3
  slug: microsoft-azure-key-vault-certificateupdateparameters
- name: DeletedCertificateBundle
  property_count: 13
  slug: microsoft-azure-key-vault-deleted-certificate-bundle
- name: DeletedCertificateListResult
  property_count: 2
  slug: microsoft-azure-key-vault-deleted-certificate-list-result
- name: DeletedKeyBundle
  property_count: 8
  slug: microsoft-azure-key-vault-deleted-key-bundle
- name: DeletedKeyListResult
  property_count: 2
  slug: microsoft-azure-key-vault-deleted-key-list-result
- name: DeletedSasDefinitionBundle
  property_count: 10
  slug: microsoft-azure-key-vault-deleted-sas-definition-bundle
- name: DeletedSasDefinitionListResult
  property_count: 2
  slug: microsoft-azure-key-vault-deleted-sas-definition-list-result
- name: DeletedSecretBundle
  property_count: 11
  slug: microsoft-azure-key-vault-deleted-secret-bundle
- name: DeletedSecretListResult
  property_count: 2
  slug: microsoft-azure-key-vault-deleted-secret-list-result
- name: DeletedStorageBundle
  property_count: 10
  slug: microsoft-azure-key-vault-deleted-storage-bundle
- name: DeletedStorageListResult
  property_count: 2
  slug: microsoft-azure-key-vault-deleted-storage-list-result
- name: DeletedVault
  property_count: 1
  slug: microsoft-azure-key-vault-deleted-vault
- name: DeletedCertificateBundle
  property_count: 3
  slug: microsoft-azure-key-vault-deletedcertificatebundle
- name: DeletedKeyBundle
  property_count: 3
  slug: microsoft-azure-key-vault-deletedkeybundle
- name: DeletedSecretBundle
  property_count: 3
  slug: microsoft-azure-key-vault-deletedsecretbundle
- name: DeletionRecoveryLevel
  property_count: 0
  slug: microsoft-azure-key-vault-deletionrecoverylevel
- name: Error
  property_count: 3
  slug: microsoft-azure-key-vault-error
- name: GetRandomBytesRequest
  property_count: 1
  slug: microsoft-azure-key-vault-get-random-bytes-request
- name: IssuerParameters
  property_count: 3
  slug: microsoft-azure-key-vault-issuerparameters
- name: JsonWebKey
  property_count: 16
  slug: microsoft-azure-key-vault-jsonwebkey
- name: JsonWebKeyCurveName
  property_count: 0
  slug: microsoft-azure-key-vault-jsonwebkeycurvename
- name: JsonWebKeyOperation
  property_count: 0
  slug: microsoft-azure-key-vault-jsonwebkeyoperation
- name: JsonWebKeyType
  property_count: 0
  slug: microsoft-azure-key-vault-jsonwebkeytype
- name: KeyBundle
  property_count: 5
  slug: microsoft-azure-key-vault-key-bundle
- name: KeyAttributes
  property_count: 9
  slug: microsoft-azure-key-vault-keyattributes
- name: KeyBundle
  property_count: 5
  slug: microsoft-azure-key-vault-keybundle
- name: KeyCreateParameters
  property_count: 8
  slug: microsoft-azure-key-vault-keycreateparameters
- name: KeyItem
  property_count: 4
  slug: microsoft-azure-key-vault-keyitem
- name: KeyListResult
  property_count: 2
  slug: microsoft-azure-key-vault-keylistresult
- name: KeyOperationResult
  property_count: 5
  slug: microsoft-azure-key-vault-keyoperationresult
- name: KeyOperationsParameters
  property_count: 5
  slug: microsoft-azure-key-vault-keyoperationsparameters
- name: KeyProperties
  property_count: 5
  slug: microsoft-azure-key-vault-keyproperties
- name: KeyReleasePolicy
  property_count: 3
  slug: microsoft-azure-key-vault-keyreleasepolicy
- name: KeySignParameters
  property_count: 2
  slug: microsoft-azure-key-vault-keysignparameters
- name: KeyUpdateParameters
  property_count: 4
  slug: microsoft-azure-key-vault-keyupdateparameters
- name: KeyVaultError
  property_count: 1
  slug: microsoft-azure-key-vault-keyvaulterror
- name: KeyVerifyParameters
  property_count: 3
  slug: microsoft-azure-key-vault-keyverifyparameters
- name: KeyVerifyResult
  property_count: 1
  slug: microsoft-azure-key-vault-keyverifyresult
- name: LifetimeAction
  property_count: 2
  slug: microsoft-azure-key-vault-lifetimeaction
- name: OperationListResult
  property_count: 2
  slug: microsoft-azure-key-vault-operation-list-result
- name: PrivateEndpointConnectionListResult
  property_count: 2
  slug: microsoft-azure-key-vault-private-endpoint-connection-list-result
- name: PrivateEndpointConnection
  property_count: 4
  slug: microsoft-azure-key-vault-private-endpoint-connection
- name: PrivateLinkResourceListResult
  property_count: 1
  slug: microsoft-azure-key-vault-private-link-resource-list-result
- name: RandomBytes
  property_count: 1
  slug: microsoft-azure-key-vault-random-bytes
- name: SasDefinitionBundle
  property_count: 7
  slug: microsoft-azure-key-vault-sas-definition-bundle
- name: SasDefinitionCreateParameters
  property_count: 5
  slug: microsoft-azure-key-vault-sas-definition-create-parameters
- name: SasDefinitionUpdateParameters
  property_count: 5
  slug: microsoft-azure-key-vault-sas-definition-update-parameters
- name: SecretBundle
  property_count: 8
  slug: microsoft-azure-key-vault-secret-bundle
- name: SecretAttributes
  property_count: 7
  slug: microsoft-azure-key-vault-secretattributes
- name: SecretBundle
  property_count: 7
  slug: microsoft-azure-key-vault-secretbundle
- name: SecretItem
  property_count: 5
  slug: microsoft-azure-key-vault-secretitem
- name: SecretListResult
  property_count: 2
  slug: microsoft-azure-key-vault-secretlistresult
- name: SecretProperties
  property_count: 1
  slug: microsoft-azure-key-vault-secretproperties
- name: SecretRestoreParameters
  property_count: 1
  slug: microsoft-azure-key-vault-secretrestoreparameters
- name: SecretSetParameters
  property_count: 4
  slug: microsoft-azure-key-vault-secretsetparameters
- name: SecretUpdateParameters
  property_count: 3
  slug: microsoft-azure-key-vault-secretupdateparameters
- name: StorageAccountCreateParameters
  property_count: 6
  slug: microsoft-azure-key-vault-storage-account-create-parameters
- name: StorageAccountUpdateParameters
  property_count: 5
  slug: microsoft-azure-key-vault-storage-account-update-parameters
- name: StorageBundle
  property_count: 7
  slug: microsoft-azure-key-vault-storage-bundle
- name: SubjectAlternativeNames
  property_count: 5
  slug: microsoft-azure-key-vault-subjectalternativenames
- name: VaultAccessPolicyParameters
  property_count: 5
  slug: microsoft-azure-key-vault-vault-access-policy-parameters
- name: VaultCreateOrUpdateParameters
  property_count: 3
  slug: microsoft-azure-key-vault-vault-create-or-update-parameters
- name: VaultListResult
  property_count: 2
  slug: microsoft-azure-key-vault-vault-list-result
- name: VaultPatchParameters
  property_count: 2
  slug: microsoft-azure-key-vault-vault-patch-parameters
- name: Vault
  property_count: 3
  slug: microsoft-azure-key-vault-vault
- name: X509CertificateProperties
  property_count: 5
  slug: microsoft-azure-key-vault-x509certificateproperties
json_structures:
- name: Azure Key Vault Data Plane Backup Secret Result Structure
  property_count: 1
  slug: azure-key-vault-data-plane-backup-secret-result-structure
- name: Azure Key Vault Data Plane Certificate Attributes Structure
  property_count: 6
  slug: azure-key-vault-data-plane-certificate-attributes-structure
- name: Azure Key Vault Data Plane Certificate Bundle Structure
  property_count: 7
  slug: azure-key-vault-data-plane-certificate-bundle-structure
- name: Azure Key Vault Data Plane Certificate Create Parameters Structure
  property_count: 1
  slug: azure-key-vault-data-plane-certificate-create-parameters-structure
- name: Azure Key Vault Data Plane Certificate Import Parameters Structure
  property_count: 3
  slug: azure-key-vault-data-plane-certificate-import-parameters-structure
- name: Azure Key Vault Data Plane Certificate Item Structure
  property_count: 4
  slug: azure-key-vault-data-plane-certificate-item-structure
- name: Azure Key Vault Data Plane Certificate List Result Structure
  property_count: 2
  slug: azure-key-vault-data-plane-certificate-list-result-structure
- name: Azure Key Vault Data Plane Certificate Operation Structure
  property_count: 7
  slug: azure-key-vault-data-plane-certificate-operation-structure
- name: Azure Key Vault Data Plane Certificate Policy Structure
  property_count: 2
  slug: azure-key-vault-data-plane-certificate-policy-structure
- name: Azure Key Vault Data Plane Certificate Update Parameters Structure
  property_count: 1
  slug: azure-key-vault-data-plane-certificate-update-parameters-structure
- name: Azure Key Vault Data Plane Deleted Certificate Bundle Structure
  property_count: 3
  slug: azure-key-vault-data-plane-deleted-certificate-bundle-structure
- name: Azure Key Vault Data Plane Deleted Key Bundle Structure
  property_count: 3
  slug: azure-key-vault-data-plane-deleted-key-bundle-structure
- name: Azure Key Vault Data Plane Deleted Secret Bundle Structure
  property_count: 3
  slug: azure-key-vault-data-plane-deleted-secret-bundle-structure
- name: Azure Key Vault Data Plane Deletion Recovery Level Structure
  property_count: 0
  slug: azure-key-vault-data-plane-deletion-recovery-level-structure
- name: Azure Key Vault Data Plane Error Structure
  property_count: 2
  slug: azure-key-vault-data-plane-error-structure
- name: Azure Key Vault Data Plane Issuer Parameters Structure
  property_count: 3
  slug: azure-key-vault-data-plane-issuer-parameters-structure
- name: Azure Key Vault Data Plane Json Web Key Curve Name Structure
  property_count: 0
  slug: azure-key-vault-data-plane-json-web-key-curve-name-structure
- name: Azure Key Vault Data Plane Json Web Key Operation Structure
  property_count: 0
  slug: azure-key-vault-data-plane-json-web-key-operation-structure
- name: Azure Key Vault Data Plane Json Web Key Structure
  property_count: 14
  slug: azure-key-vault-data-plane-json-web-key-structure
- name: Azure Key Vault Data Plane Json Web Key Type Structure
  property_count: 0
  slug: azure-key-vault-data-plane-json-web-key-type-structure
- name: Azure Key Vault Data Plane Key Attributes Structure
  property_count: 8
  slug: azure-key-vault-data-plane-key-attributes-structure
- name: Azure Key Vault Data Plane Key Bundle Structure
  property_count: 2
  slug: azure-key-vault-data-plane-key-bundle-structure
- name: Azure Key Vault Data Plane Key Create Parameters Structure
  property_count: 4
  slug: azure-key-vault-data-plane-key-create-parameters-structure
- name: Azure Key Vault Data Plane Key Item Structure
  property_count: 3
  slug: azure-key-vault-data-plane-key-item-structure
- name: Azure Key Vault Data Plane Key List Result Structure
  property_count: 2
  slug: azure-key-vault-data-plane-key-list-result-structure
- name: Azure Key Vault Data Plane Key Operation Result Structure
  property_count: 5
  slug: azure-key-vault-data-plane-key-operation-result-structure
- name: Azure Key Vault Data Plane Key Operations Parameters Structure
  property_count: 5
  slug: azure-key-vault-data-plane-key-operations-parameters-structure
- name: Azure Key Vault Data Plane Key Properties Structure
  property_count: 3
  slug: azure-key-vault-data-plane-key-properties-structure
- name: Azure Key Vault Data Plane Key Release Policy Structure
  property_count: 3
  slug: azure-key-vault-data-plane-key-release-policy-structure
- name: Azure Key Vault Data Plane Key Sign Parameters Structure
  property_count: 2
  slug: azure-key-vault-data-plane-key-sign-parameters-structure
- name: Azure Key Vault Data Plane Key Update Parameters Structure
  property_count: 2
  slug: azure-key-vault-data-plane-key-update-parameters-structure
- name: Azure Key Vault Data Plane Key Vault Error Structure
  property_count: 0
  slug: azure-key-vault-data-plane-key-vault-error-structure
- name: Azure Key Vault Data Plane Key Verify Parameters Structure
  property_count: 3
  slug: azure-key-vault-data-plane-key-verify-parameters-structure
- name: Azure Key Vault Data Plane Key Verify Result Structure
  property_count: 1
  slug: azure-key-vault-data-plane-key-verify-result-structure
- name: Azure Key Vault Data Plane Lifetime Action Structure
  property_count: 2
  slug: azure-key-vault-data-plane-lifetime-action-structure
- name: Azure Key Vault Data Plane Secret Attributes Structure
  property_count: 6
  slug: azure-key-vault-data-plane-secret-attributes-structure
- name: Azure Key Vault Data Plane Secret Bundle Structure
  property_count: 6
  slug: azure-key-vault-data-plane-secret-bundle-structure
- name: Azure Key Vault Data Plane Secret Item Structure
  property_count: 4
  slug: azure-key-vault-data-plane-secret-item-structure
- name: Azure Key Vault Data Plane Secret List Result Structure
  property_count: 2
  slug: azure-key-vault-data-plane-secret-list-result-structure
- name: Azure Key Vault Data Plane Secret Properties Structure
  property_count: 1
  slug: azure-key-vault-data-plane-secret-properties-structure
- name: Azure Key Vault Data Plane Secret Restore Parameters Structure
  property_count: 1
  slug: azure-key-vault-data-plane-secret-restore-parameters-structure
- name: Azure Key Vault Data Plane Secret Set Parameters Structure
  property_count: 3
  slug: azure-key-vault-data-plane-secret-set-parameters-structure
- name: Azure Key Vault Data Plane Secret Update Parameters Structure
  property_count: 2
  slug: azure-key-vault-data-plane-secret-update-parameters-structure
- name: Azure Key Vault Data Plane Subject Alternative Names Structure
  property_count: 5
  slug: azure-key-vault-data-plane-subject-alternative-names-structure
- name: Azure Key Vault Data Plane X509 Certificate Properties Structure
  property_count: 4
  slug: azure-key-vault-data-plane-x509-certificate-properties-structure
- name: Azure Key Vault Structure
  property_count: 0
  slug: microsoft-azure-key-vault-structure
jsonld:
- class_count: 0
  name: Azure Key Vault Context
  property_count: 57
  slug: azure-key-vault-context
- class_count: 0
  name: Azure Key Vault Data Plane Context
  property_count: 0
  slug: azure-key-vault-data-plane-context
- class_count: 98
  name: Microsoft Azure Key Vault Context
  property_count: 118
  slug: microsoft-azure-key-vault-context
layout: provider
mcp_servers:
- description: MCP server requiring OAuth; 8 tools listed.
  name: Azure MCP Server - Key Vault tools
  slug: azure-mcp-server---key-vault-tools
modified: '2026-05-19'
name: Azure Key Vault
nav: Providers
network: true
overview: 'Azure Key Vault publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Certificates API, Deletedcertificates API, Deletedkeys API, and 27 more. Tagged areas include Certificates, Cloud Security, Cryptography, Key Management, and Secrets Management.


  The Azure Key Vault catalog on APIs.io includes 1 event-driven AsyncAPI specification, 3 JSON-LD contexts, and 4 Spectral governance rulesets.


  Azure Key Vault''s developer surface includes changelog, getting-started guide, CLI, documentation, authentication, engineering blog, developer portal, and 46 more developer resources.'
plans:
- name: Azure Key Vault Plans Pricing
  plan_count: 0
  slug: azure-key-vault-plans-pricing
- name: Azure Key Vault Plans Pricing
  plan_count: 3
  slug: microsoft-azure-key-vault-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 13
  name: Azure Key Vault Rate Limits
  slug: azure-key-vault-rate-limits
- limit_count: 8
  name: Azure Key Vault Rate Limits
  slug: microsoft-azure-key-vault-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: Azure Key Vault — azure key vault rules
  rule_count: 7
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 0
  slug: azure-key-vault-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Azure Key Vault — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: microsoft-azure-key-vault-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Azure Key Vault API Rules
  rule_count: 59
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 13
  slug: microsoft-azure-key-vault-rules
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Azure Key Vault API Rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 7
  slug: microsoft-azure-key-vault-spectral-rules
scopes:
- name: Azure Key Vault Scopes
  scope_count: 1
  slug: microsoft-azure-key-vault-scopes
  summary_line: 1 scope · implicit
score:
  band: exemplar
  composite: 71.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 64.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.56
  coverage:
    artifact_dirs: 42
    catalog_earned: 79.0
    catalog_earned_first_party: 12.0
    catalog_gap: 36.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 65.5
    developer_ergonomics: 84.3
    discoverability: 80.0
    operational_transparency: 50.0
  previous_composite: 71.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 40.7
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: first-party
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
    score: 33.3
screenshot: https://apis.io/screenshots/microsoft-azure-key-vault/microsoft-azure-key-vault-2026-06-20T185418.png
security:
- kind: authentication
  name: Azure Key Vault Authentication
  slug: microsoft-azure-key-vault-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Key Vault Domain Security
  slug: microsoft-azure-key-vault-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Key Vault Vulnerability Disclosure
  slug: microsoft-azure-key-vault-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Azure Key Vault Trust Center
  slug: microsoft-azure-key-vault-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: manage-secrets
  slug: microsoft-azure-key-vault-manage-secrets
  url: https://artifacts.apis.io/microsoft-azure-key-vault/skills/microsoft-azure-key-vault-manage-secrets.md
- name: recover-deleted-secret
  slug: microsoft-azure-key-vault-recover-deleted-secret
  url: https://artifacts.apis.io/microsoft-azure-key-vault/skills/microsoft-azure-key-vault-recover-deleted-secret.md
slug: microsoft-azure-key-vault
tags:
- Certificates
- Cloud Security
- Cryptography
- Key Management
- Secrets Management
- Security
use_cases:
- description: Centralize and secure application secrets with audited access and automatic rotation.
  name: Application Secret Management
- description: Encrypt data at rest and in transit using customer-managed keys stored in Key Vault.
  name: Data Encryption
- description: Automate TLS certificate provisioning and renewal for web applications and services.
  name: TLS Certificate Management
- description: Sign code, documents, and artifacts using keys stored securely in Key Vault.
  name: Code and Document Signing
website: https://www.microsoft.com/
---
