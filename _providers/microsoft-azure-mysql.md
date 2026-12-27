---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 2
  name: Azure Database for MySQL Agentic Access
  operation_count: 64
  slug: microsoft-azure-mysql-agentic-access
  summary_line: 64 operations · 33 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Create, list, retrieve, and delete databases hosted on a MySQL Flexible Server. Manage character sets and collations for each database within a server.
  name: Azure Database for MySQL Databases API
  slug: azure-database-for-mysql-databases-api
- description: Create and manage server-level firewall rules to grant access to a MySQL Flexible Server from specified client IP address ranges. Required for clients connecting from outside the Azure network.
  name: Azure Database for MySQL Firewall Rules API
  slug: azure-database-for-mysql-firewall-rules-api
- description: Manage server parameters (configurations) for a MySQL Flexible Server. Adjust MySQL engine variables such as character_set_server, time_zone, and innodb_buffer_pool_size to tune performance and behavi
  name: Azure Database for MySQL Configurations API
  slug: azure-database-for-mysql-configurations-api
- description: Manage read replicas for MySQL Flexible Server to scale out read-heavy workloads. Create replicas in the same or different region for performance and read distribution.
  name: Azure Database for MySQL Replicas API
  slug: azure-database-for-mysql-replicas-api
- description: List and manage automated backups for MySQL Flexible Servers, including on-demand backup creation, retention configuration, and point-in-time restore operations.
  name: Azure Database for MySQL Backups API
  slug: azure-database-for-mysql-backups-api
- description: Configure Azure Active Directory administrators for MySQL Flexible Server. Allows tenant users, groups, or service principals to be designated as MySQL administrators for AAD-based authentication.
  name: Azure Database for MySQL Administrators API
  slug: azure-database-for-mysql-administrators-api
- description: Check whether a proposed MySQL Flexible Server name is available within the Azure global namespace before creating a new server.
  name: Azure Database for MySQL Check Name Availability API
  slug: azure-database-for-mysql-check-name-availability-api
- description: List Azure Database for MySQL provider operations available in the subscription, including supported operation types and metadata.
  name: Azure Database for MySQL Operations API
  slug: azure-database-for-mysql-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations operations
  name: Azure Database for MySQL Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List Azure Database for MySQL provider operations
    question: Which operations does the Azure Database for MySQL resource provider support?
  phrasing_ops: 1
  slug: microsoft-azure-mysql-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Servers operations
  name: Azure Database for MySQL Servers API
  phrasing_intents:
  - id: Servers_List
    intent: List all MySQL flexible servers in a subscription
    question: Which Azure Database for MySQL flexible servers exist across my whole subscription?
  - id: Servers_ListByResourceGroup
    intent: List MySQL flexible servers in a resource group
    question: What MySQL flexible servers are in one resource group?
  - id: Servers_Get
    intent: Get a MySQL flexible server
    question: How do I look up one MySQL flexible server by name?
  - id: Servers_Create
    intent: Create or replace a MySQL flexible server
    question: How do I create a new Azure Database for MySQL flexible server?
  - id: Servers_Update
    intent: Update a MySQL flexible server
    question: How do I change the SKU or tags on an existing MySQL flexible server?
  - id: Servers_Delete
    intent: Delete a MySQL flexible server
    question: How do I delete an Azure Database for MySQL flexible server?
  - id: Servers_DetachVNet
    intent: Detach a virtual network from a MySQL flexible server
    question: How do I detach a VNet from a flexible MySQL server?
  - id: Servers_Failover
    intent: Fail over a MySQL flexible server
    question: How do I manually fail over a flexible MySQL server to its replica?
  phrasing_ops: 13
  slug: microsoft-azure-mysql-servers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AdvancedThreatProtectionSettings API from Azure Database for MySQL — 2 operation(s) for advancedthreatprotectionsettings.
  name: Azure Database for MySQL Advanced Threat Protection Settings API
  phrasing_intents:
  - id: AdvancedThreatProtectionSettings_List
    intent: List MySQL flexible server threat protection settings
    question: Is threat detection enabled for my MySQL flexible server?
  - id: AdvancedThreatProtectionSettings_Get
    intent: Get a MySQL flexible server threat protection setting
    question: Is threat detection turned on for my MySQL flexible server?
  - id: AdvancedThreatProtectionSettings_UpdatePut
    intent: Replace a MySQL flexible server threat protection setting
    question: How do I fully replace a threat protection setting on a MySQL flexible server?
  - id: AdvancedThreatProtectionSettings_Update
    intent: Patch a MySQL flexible server threat protection setting
    question: Can I turn on threat detection on a MySQL flexible server without replacing the whole setting?
  phrasing_ops: 4
  slug: microsoft-azure-mysql-advancedthreatprotectionsettings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AzureADAdministrators API from Azure Database for MySQL — 2 operation(s) for azureadadministrators.
  name: Azure Database for MySQL Azure AD Administrators API
  phrasing_intents:
  - id: AzureADAdministrators_ListByServer
    intent: List Azure AD administrators on a MySQL flexible server
    question: Which Azure AD users are configured as administrators on my MySQL flexible server?
  - id: AzureADAdministrators_Get
    intent: Get an Azure AD administrator on a MySQL flexible server
    question: What role and object ID does a specific AAD administrator have on my MySQL flexible server?
  - id: AzureADAdministrators_CreateOrUpdate
    intent: Set an Azure AD administrator on a MySQL flexible server
    question: How do I make an Azure AD user the administrator of my MySQL flexible server?
  - id: AzureADAdministrators_Delete
    intent: Remove an Azure AD administrator from a MySQL server
    question: How do I remove a user who is set as an Azure AD administrator on my MySQL flexible server?
  phrasing_ops: 4
  slug: microsoft-azure-mysql-azureadadministrators-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupAndExport API from Azure Database for MySQL — 2 operation(s) for backupandexport.
  name: Azure Database for MySQL Backup And Export API
  phrasing_intents:
  - id: BackupAndExport_Create
    intent: Export a flexible MySQL server backup
    question: How do I export a backup of my flexible MySQL server to a storage account?
  - id: BackupAndExport_ValidateBackup
    intent: Validate a flexible MySQL backup
    question: Is a backup possible for my flexible MySQL server right now?
  phrasing_ops: 2
  slug: microsoft-azure-mysql-backupandexport-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Backups API from Azure Database for MySQL — 2 operation(s) for backups.
  name: Azure Database for MySQL Backups API
  phrasing_intents:
  - id: Backups_ListByServer
    intent: List backups of a flexible MySQL server
    question: What backups are available for my flexible MySQL server?
  - id: Backups_Get
    intent: Get a backup of a flexible MySQL server
    question: How do I fetch one backup file from a flexible MySQL server?
  - id: Backups_Put
    intent: Create a backup on a flexible MySQL server
    question: Can I create a new backup on a flexible MySQL server?
  phrasing_ops: 3
  slug: microsoft-azure-mysql-backups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Configurations API from Azure Database for MySQL — 3 operation(s) for configurations.
  name: Azure Database for MySQL Configurations API
  phrasing_intents:
  - id: Configurations_ListByServer
    intent: List MySQL flexible server configurations
    question: Which MySQL configuration settings are available on my flexible server?
  - id: Configurations_Get
    intent: Get a MySQL flexible server configuration
    question: What is the current value of a specific MySQL flexible server configuration?
  - id: Configurations_CreateOrUpdate
    intent: Set a MySQL flexible server configuration
    question: How do I change a MySQL flexible server configuration value?
  - id: Configurations_Update
    intent: Patch a MySQL flexible server configuration
    question: Can I partially update a MySQL flexible server configuration without replacing it?
  - id: Configurations_BatchUpdate
    intent: Update many MySQL flexible server configurations at once
    question: Can I change several MySQL flexible server configurations in one request?
  phrasing_ops: 5
  slug: microsoft-azure-mysql-configurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Databases API from Azure Database for MySQL — 2 operation(s) for databases.
  name: Azure Database for MySQL Databases API
  phrasing_intents:
  - id: Databases_ListByServer
    intent: List databases on a MySQL flexible server
    question: Which databases exist on my Azure Database for MySQL flexible server?
  - id: Databases_Get
    intent: Get a MySQL flexible database
    question: What are the details of one database on my MySQL flexible server?
  - id: Databases_CreateOrUpdate
    intent: Create or update a MySQL flexible database
    question: How do I create a new database on a MySQL flexible server?
  - id: Databases_Delete
    intent: Delete a MySQL flexible database
    question: How do I drop a database from a MySQL flexible server?
  phrasing_ops: 4
  slug: microsoft-azure-mysql-databases-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LocationBasedCapabilitySet API from Azure Database for MySQL — 2 operation(s) for locationbasedcapabilityset.
  name: Azure Database for MySQL Location Based Capability Set API
  phrasing_intents:
  - id: LocationBasedCapabilitySet_List
    intent: List MySQL capabilities for a region
    question: Which MySQL versions and SKUs are available in a given Azure region?
  - id: LocationBasedCapabilitySet_Get
    intent: Get a MySQL capability set for a region
    question: What does a specific MySQL capability set in a region contain?
  phrasing_ops: 2
  slug: microsoft-azure-mysql-locationbasedcapabilityset-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LogFiles API from Azure Database for MySQL — 1 operation(s) for logfiles.
  name: Azure Database for MySQL Log Files API
  phrasing_intents:
  - id: LogFiles_ListByServer
    intent: List MySQL server log files
    question: Which log files are available on my MySQL flexible server?
  phrasing_ops: 1
  slug: microsoft-azure-mysql-logfiles-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LongRunningBackup API from Azure Database for MySQL — 1 operation(s) for longrunningbackup.
  name: Azure Database for MySQL Long Running Backup API
  phrasing_intents:
  - id: LongRunningBackup_Create
    intent: Create a long-running backup of a MySQL flexible server
    question: How do I create a backup of a MySQL flexible server that runs for a long time?
  phrasing_ops: 1
  slug: microsoft-azure-mysql-longrunningbackup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LongRunningBackups API from Azure Database for MySQL — 2 operation(s) for longrunningbackups.
  name: Azure Database for MySQL Long Running Backups API
  phrasing_intents:
  - id: LongRunningBackups_List
    intent: List long-running backups of a MySQL flexible server
    question: Which long-running backups exist for my MySQL flexible server?
  - id: LongRunningBackups_Get
    intent: Get a long-running backup of a MySQL flexible server
    question: How do I fetch one long-running backup by name?
  phrasing_ops: 2
  slug: microsoft-azure-mysql-longrunningbackups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Maintenances API from Azure Database for MySQL — 2 operation(s) for maintenances.
  name: Azure Database for MySQL Maintenances API
  phrasing_intents:
  - id: Maintenances_List
    intent: List MySQL flexible server maintenance windows
    question: What maintenance windows are scheduled for my MySQL flexible server?
  - id: Maintenances_Read
    intent: Get one MySQL flexible server maintenance window
    question: When is a specific maintenance window on my MySQL flexible server?
  - id: Maintenances_Update
    intent: Update a MySQL flexible server maintenance window
    question: Can I change the schedule of a maintenance window on my MySQL flexible server?
  phrasing_ops: 3
  slug: microsoft-azure-mysql-maintenances-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResources API from Azure Database for MySQL — 2 operation(s) for privatelinkresources.
  name: Azure Database for MySQL Private Link Resources API
  phrasing_intents:
  - id: PrivateLinkResources_ListByServer
    intent: List private link resources for a MySQL flexible server
    question: Which private link groups are available for my MySQL flexible server?
  - id: PrivateLinkResources_Get
    intent: Get one private link resource for a MySQL flexible server
    question: How do I look up a single private link group on my MySQL flexible server?
  phrasing_ops: 2
  slug: microsoft-azure-mysql-privatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Providers API from Azure Database for MySQL — 1 operation(s) for providers.
  name: Azure Database for MySQL Providers API
  phrasing_intents:
  - id: GetPrivateDnsZoneSuffix_Execute
    intent: Get the private DNS zone suffix for MySQL
    question: What private DNS zone suffix should I use for private endpoints on MySQL?
  phrasing_ops: 1
  slug: microsoft-azure-mysql-providers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Replicas API from Azure Database for MySQL — 1 operation(s) for replicas.
  name: Azure Database for MySQL Replicas API
  phrasing_intents:
  - id: Replicas_ListByServer
    intent: List replicas of a flexible MySQL server
    question: Which replicas exist for my flexible MySQL server?
  phrasing_ops: 1
  slug: microsoft-azure-mysql-replicas-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServersMigration API from Azure Database for MySQL — 1 operation(s) for serversmigration.
  name: Azure Database for MySQL Servers Migration API
  phrasing_intents:
  - id: ServersMigration_CutoverMigration
    intent: Cutover a MySQL import migration
    question: How do I switch the source DNS over to the flexible server after a MySQL import?
  phrasing_ops: 1
  slug: microsoft-azure-mysql-serversmigration-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Database for MySQL — 6 operation(s) for subscriptions.
  name: Azure Database for MySQL Subscriptions API
  phrasing_intents:
  - id: CheckNameAvailabilityWithoutLocation_Execute
    intent: Check a MySQL server name for availability
    question: Is a MySQL server name already taken in my subscription?
  - id: LocationBasedCapabilities_List
    intent: List MySQL capabilities for a region
    question: What MySQL server versions and SKUs are offered in a given region?
  - id: CheckNameAvailability_Execute
    intent: Check if a MySQL server name is available
    question: Is the MySQL server name I want to pick already taken?
  - id: CheckVirtualNetworkSubnetUsage_Execute
    intent: Check subnet usage for a virtual network
    question: Is a subnet in my virtual network already used by another MySQL server?
  - id: OperationProgress_Get
    intent: Check progress of a long-running MySQL operation
    question: Has my long-running MySQL operation finished yet?
  - id: OperationResults_Get
    intent: Get the result of a long-running MySQL operation
    question: What was the outcome of a long-running MySQL operation?
  phrasing_ops: 6
  slug: microsoft-azure-mysql-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Firewall Rules API from Azure Database for MySQL — 2 operation(s) for firewall rules.
  name: Azure Database for MySQL Firewall Rules API
  phrasing_intents:
  - id: FirewallRules_ListByServer
    intent: List firewall rules on a MySQL flexible server
    question: Which firewall rules are configured on my MySQL flexible server?
  - id: FirewallRules_Get
    intent: Get a MySQL flexible server firewall rule
    question: What IP range does a specific firewall rule on my MySQL flexible server cover?
  - id: FirewallRules_CreateOrUpdate
    intent: Create or update a MySQL flexible server firewall rule
    question: How do I allow a new IP range to connect to my MySQL flexible server?
  - id: FirewallRules_Delete
    intent: Delete a MySQL flexible server firewall rule
    question: How do I block an IP range by removing its firewall rule?
  phrasing_ops: 4
  slug: microsoft-azure-mysql-firewall-rules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Azure Database for MySQL — 2 operation(s) for private endpoint connections.
  name: Azure Database for MySQL Private Endpoint Connections API
  phrasing_intents:
  - id: PrivateEndpointConnections_ListByServer
    intent: List private endpoint connections on a MySQL flexible server
    question: Which private endpoint connections are attached to my MySQL flexible server?
  - id: PrivateEndpointConnections_Get
    intent: Get a private endpoint connection on a MySQL flexible server
    question: What is the approval state of one private endpoint connection on my MySQL flexible server?
  - id: PrivateEndpointConnections_CreateOrUpdate
    intent: Approve or reject a MySQL private endpoint connection
    question: How do I approve a pending private endpoint connection on my MySQL Flexible Server?
  - id: PrivateEndpointConnections_Delete
    intent: Delete a private endpoint connection
    question: How do I remove a private endpoint connection?
  phrasing_ops: 4
  slug: microsoft-azure-mysql-private-endpoint-connections-api
artifact_total: 89
collections:
- collection_type: open
  name: Azure Database for MySQL REST Operations API
  slug: open-microsoft-azure-mysql-operations-api
- collection_type: open
  name: Azure Database for MySQL REST Operations Servers API
  slug: open-microsoft-azure-mysql-servers-api
- collection_type: open
  name: Azure Database for MySQL REST API
  slug: open-microsoft-azure-mysql
common:
- group: design
  href: https://artifacts.apis.io/microsoft-azure-mysql/rules/microsoft-azure-mysql-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-mysql-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-mysql/json-ld/microsoft-azure-mysql-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-mysql-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-mysql/vocabulary/microsoft-azure-mysql-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-mysql-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-mysql/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-mysql/data-model/microsoft-azure-mysql-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-mysql-data-model.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-mysql/changelog/microsoft-azure-mysql-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-azure-mysql-changelog.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-mysql/conventions/microsoft-azure-mysql-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/microsoft-azure-mysql-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-mysql/conventions/microsoft-azure-mysql-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-mysql-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/azure/mysql/flexible-server/whats-new
- group: design
  href: https://artifacts.apis.io/microsoft-azure-mysql/lifecycle/microsoft-azure-mysql-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-mysql-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-mysql/errors/microsoft-azure-mysql-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-mysql-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-mysql/conformance/microsoft-azure-mysql-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-mysql-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-mysql/llms/microsoft-azure-mysql-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-mysql-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-azure-mysql/mcp/microsoft-azure-mysql-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-azure-mysql-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-mysql/mcp/microsoft-azure-mysql-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-azure-mysql-mcp.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-mysql/well-known/microsoft-azure-mysql-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-mysql-www-security.txt
- group: other
  href: https://artifacts.apis.io/microsoft-azure-mysql/hosts/microsoft-azure-mysql-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-mysql-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-mysql/vendors/microsoft-azure-mysql-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-mysql-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-mysql/packages/microsoft-azure-mysql-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-mysql-packages.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azure-database-for-mysql/overview
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-mysql/plans/microsoft-azure-mysql-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-mysql-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-mysql/rate-limits/microsoft-azure-mysql-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-mysql-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-mysql/finops/microsoft-azure-mysql-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-mysql-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-mysql/capabilities/microsoft-azure-mysql-capability-edges.yml
  title: Azure Database for MySQL Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-mysql-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-mysql/agentic-access/microsoft-azure-mysql-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-mysql-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-mysql/security/microsoft-azure-mysql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-mysql-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-mysql/authentication/microsoft-azure-mysql-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-mysql-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-mysql/scopes/microsoft-azure-mysql-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-mysql-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/mysql/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/mysql/flexible-server/quickstart-create-server-portal
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/azure/active-directory/develop/v2-oauth2-auth-code-flow
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/azure/mysql/flexible-server/connect-csharp
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/mysql/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/options/
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/azure/mysql/flexible-server/whats-new
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/mysql
- group: start
  title: ''
  type: Login
  url: https://portal.azure.com
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-mysql/deprecation/microsoft-azure-mysql-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-azure-mysql-deprecation-policy.yml
created: '2026-03-13'
description: Azure Database for MySQL is a fully managed relational database service based on the open-source MySQL community edition. Its REST APIs enable management of flexible servers, single servers, databases, firewall and network rules, configurations, replicas, and backups with built-in high availability and automated backups.
finops:
- has_sources: true
  method: derived
  name: Azure Database for MySQL Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-azure-mysql-finops
  template: true
image: https://azure.microsoft.com/svghandler/mysql/
json_schemas:
- name: AdministratorListResult
  property_count: 2
  slug: microsoft-azure-mysql-administrator-list-result
- name: AdvancedThreatProtectionForUpdate
  property_count: 1
  slug: microsoft-azure-mysql-advanced-threat-protection-for-update
- name: AdvancedThreatProtectionListResult
  property_count: 2
  slug: microsoft-azure-mysql-advanced-threat-protection-list-result
- name: AdvancedThreatProtection
  property_count: 5
  slug: microsoft-azure-mysql-advanced-threat-protection
- name: AzureADAdministrator
  property_count: 5
  slug: microsoft-azure-mysql-azure-adadministrator
- name: BackupAndExportRequest
  property_count: 2
  slug: microsoft-azure-mysql-backup-and-export-request
- name: BackupAndExportResponse
  property_count: 7
  slug: microsoft-azure-mysql-backup-and-export-response
- name: CapabilitiesListResult
  property_count: 2
  slug: microsoft-azure-mysql-capabilities-list-result
- name: Capability
  property_count: 5
  slug: microsoft-azure-mysql-capability
- name: CapabilitySetsList
  property_count: 2
  slug: microsoft-azure-mysql-capability-sets-list
- name: ConfigurationListForBatchUpdate
  property_count: 2
  slug: microsoft-azure-mysql-configuration-list-for-batch-update
- name: ConfigurationListResult
  property_count: 2
  slug: microsoft-azure-mysql-configuration-list-result
- name: Configuration
  property_count: 5
  slug: microsoft-azure-mysql-configuration
- name: DatabaseListResult
  property_count: 2
  slug: microsoft-azure-mysql-database-list-result
- name: Database
  property_count: 5
  slug: microsoft-azure-mysql-database
- name: FirewallRuleListResult
  property_count: 2
  slug: microsoft-azure-mysql-firewall-rule-list-result
- name: FirewallRule
  property_count: 5
  slug: microsoft-azure-mysql-firewall-rule
- name: GetPrivateDnsZoneSuffixResponse
  property_count: 1
  slug: microsoft-azure-mysql-get-private-dns-zone-suffix-response
- name: HighAvailabilityValidationEstimation
  property_count: 3
  slug: microsoft-azure-mysql-high-availability-validation-estimation
- name: LogFileListResult
  property_count: 2
  slug: microsoft-azure-mysql-log-file-list-result
- name: MaintenanceListResult
  property_count: 2
  slug: microsoft-azure-mysql-maintenance-list-result
- name: Maintenance
  property_count: 5
  slug: microsoft-azure-mysql-maintenance
- name: MaintenanceUpdate
  property_count: 1
  slug: microsoft-azure-mysql-maintenance-update
- name: NameAvailabilityRequest
  property_count: 2
  slug: microsoft-azure-mysql-name-availability-request
- name: NameAvailability
  property_count: 3
  slug: microsoft-azure-mysql-name-availability
- name: OperationListResult
  property_count: 2
  slug: microsoft-azure-mysql-operation-list-result
- name: OperationList
  property_count: 2
  slug: microsoft-azure-mysql-operation-list
- name: OperationProgressResult
  property_count: 10
  slug: microsoft-azure-mysql-operation-progress-result
- name: OperationStatusExtendedResult
  property_count: 10
  slug: microsoft-azure-mysql-operation-status-extended-result
- name: PrivateEndpointConnectionListResult
  property_count: 2
  slug: microsoft-azure-mysql-private-endpoint-connection-list-result
- name: PrivateEndpointConnection
  property_count: 5
  slug: microsoft-azure-mysql-private-endpoint-connection
- name: PrivateLinkResourceListResult
  property_count: 1
  slug: microsoft-azure-mysql-private-link-resource-list-result
- name: PrivateLinkResource
  property_count: 5
  slug: microsoft-azure-mysql-private-link-resource
- name: ResourceList
  property_count: 2
  slug: microsoft-azure-mysql-resource-list
- name: Resource
  property_count: 6
  slug: microsoft-azure-mysql-resource
- name: ServerBackupListResult
  property_count: 2
  slug: microsoft-azure-mysql-server-backup-list-result
- name: ServerBackup
  property_count: 5
  slug: microsoft-azure-mysql-server-backup
- name: ServerBackupV2ListResult
  property_count: 2
  slug: microsoft-azure-mysql-server-backup-v2-list-result
- name: ServerBackupV2
  property_count: 5
  slug: microsoft-azure-mysql-server-backup-v2
- name: ServerDetachVNetParameter
  property_count: 1
  slug: microsoft-azure-mysql-server-detach-vnet-parameter
- name: ServerForUpdate
  property_count: 4
  slug: microsoft-azure-mysql-server-for-update
- name: ServerListResult
  property_count: 2
  slug: microsoft-azure-mysql-server-list-result
- name: ServerRestartParameter
  property_count: 2
  slug: microsoft-azure-mysql-server-restart-parameter
- name: Server
  property_count: 9
  slug: microsoft-azure-mysql-server
- name: ValidateBackupResponse
  property_count: 1
  slug: microsoft-azure-mysql-validate-backup-response
- name: VirtualNetworkSubnetUsageResult
  property_count: 3
  slug: microsoft-azure-mysql-virtual-network-subnet-usage-result
jsonld:
- class_count: 120
  name: Microsoft Azure Mysql Context
  property_count: 159
  slug: microsoft-azure-mysql-context
layout: provider
mcp_servers:
- description: Microsoft's Azure MCP Server documents a set of Azure Database for MySQL tools. Tool names below are the section headings the provider publishes on its tools page; no live tools/list was called.
  name: Azure MCP Server - Azure Database for MySQL tools
  slug: azure-mcp-server---azure-database-for-mysql-tools
modified: '2026-05-19'
name: Azure Database for MySQL
nav: Providers
network: true
overview: 'Azure Database for MySQL publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Operations API, Servers API, Advanced Threat Protection Settings API, and 25 more. Tagged areas include Database, Flexible Server, Managed Database, MySQL, and Open Source.


  The Azure Database for MySQL catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Database for MySQL''s developer surface includes changelog, authentication, developer portal, documentation, getting-started guide, pricing, support, and 39 more developer resources.'
plans:
- name: Azure Database for MySQL Plans Pricing
  plan_count: 0
  slug: microsoft-azure-mysql-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 6
  name: Azure Database for MySQL Rate Limits
  slug: microsoft-azure-mysql-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Azure Database for MySQL API Rules
  rule_count: 58
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 9
  slug: microsoft-azure-mysql-rules
scopes:
- name: Azure Database for MySQL Scopes
  scope_count: 1
  slug: microsoft-azure-mysql-scopes
  summary_line: 1 scope · implicit
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 56.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.08
  coverage:
    artifact_dirs: 38
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 61.4
    developer_ergonomics: 65.7
    discoverability: 71.7
    operational_transparency: 83.3
  previous_composite: 62.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/microsoft-azure-mysql/microsoft-azure-mysql-2026-06-20T185425.png
security:
- kind: authentication
  name: Azure Database for MySQL Authentication
  slug: microsoft-azure-mysql-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Database for MySQL Domain Security
  slug: microsoft-azure-mysql-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: create-mysql-database
  slug: microsoft-azure-mysql-create-database
  url: https://artifacts.apis.io/microsoft-azure-mysql/skills/microsoft-azure-mysql-create-database.md
- name: tune-server-parameter
  slug: microsoft-azure-mysql-tune-server-parameter
  url: https://artifacts.apis.io/microsoft-azure-mysql/skills/microsoft-azure-mysql-tune-server-parameter.md
slug: microsoft-azure-mysql
tags:
- Database
- Flexible Server
- Managed Database
- MySQL
- Open Source
- Relational Database
website: https://azure.microsoft.com/en-us/products/mysql
---
