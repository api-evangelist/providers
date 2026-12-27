---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 121
  human_in_the_loop: 7
  name: Cockroach Labs Agentic Access
  operation_count: 212
  slug: cockroach-labs-agentic-access
  summary_line: 212 operations · 121 acting · 7 human-in-the-loop
api_count: 3
apis:
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Authenticate to the Cluster API by creating and terminating API sessions. Session tokens are passed via the X-Cockroach-API-Session header on subsequent requests.
  name: Cockroach Labs Auth API
  phrasing_intents:
  - id: Login
    intent: Log in to the cluster API
    question: How do I get a session token for the cluster API?
  - id: Logout
    intent: Log out of the cluster API
    question: How do I invalidate my API session token?
  phrasing_ops: 2
  slug: cockroach-labs-auth-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Retrieve invoices and billing information for the CockroachDB Cloud organization.
  name: Cockroach Labs Billing API
  phrasing_intents:
  - id: ListInvoices
    intent: List invoices
    question: What invoices has my organization been billed for?
  - id: GetInvoice
    intent: Get an invoice
    question: How do I see the line items and totals on one invoice?
  phrasing_ops: 2
  slug: cockroach-labs-billing-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Create, list, retrieve, update, and delete CockroachDB Serverless and Dedicated clusters within an organization.
  name: Cockroach Labs Clusters API
  phrasing_intents:
  - id: ListClusters
    intent: List clusters in the organization
    question: Which CockroachDB clusters exist in my organization?
  - id: CreateCluster
    intent: Create a Serverless or Dedicated cluster
    question: How do I spin up a new CockroachDB cluster in the cloud?
  - id: GetCluster
    intent: Get a cluster's configuration and status
    question: What is the current state and configuration of a cluster?
  - id: UpdateCluster
    intent: Scale or upgrade a cluster
    question: How do I scale compute or storage on an existing cluster?
  - id: DeleteCluster
    intent: Permanently delete a cluster and its data
    question: How do I delete a cluster and all its data?
  - id: GetConnectionString
    intent: Get a connection string for a cluster
    question: What connection string do I need to connect to a cluster?
  - id: ListClusterNodes
    intent: List the nodes of a cluster
    question: Which nodes make up a cluster?
  - id: ListAvailableRegions
    intent: List regions where clusters can be created
    question: Which cloud regions support cluster creation?
  phrasing_ops: 9
  slug: cockroach-labs-clusters-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Manage customer-managed encryption keys (CMEK) for encrypting cluster data at rest using customer-controlled keys.
  name: Cockroach Labs CMEK API
  phrasing_intents:
  - id: GetCMEKClusterInfo
    intent: Get a cluster's CMEK configuration
    question: Which customer-managed encryption key regions are configured on my cluster?
  - id: EnableCMEKSpec
    intent: Enable CMEK on a cluster
    question: How do I turn on customer-managed encryption keys for a cluster?
  - id: UpdateCMEKSpec
    intent: Replace a cluster's CMEK key specs
    question: How do I change the customer-managed encryption key specification for a cluster?
  - id: UpdateCMEKStatus
    intent: Rotate or revoke a cluster's CMEK
    question: How do I rotate the customer-managed encryption key on a cluster?
  phrasing_ops: 4
  slug: cockroach-labs-cmek-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Manage databases within a CockroachDB cluster, including creation, listing, updating, and deletion.
  name: Cockroach Labs Databases API
  phrasing_intents:
  - id: ListDatabases
    intent: List databases in a cluster
    question: Which databases exist in my CockroachDB Cloud cluster?
  - id: CreateDatabase
    intent: Create a database in a cluster
    question: How do I create a new database inside a cluster?
  - id: CockroachCloud_EditDatabase2
    intent: Rename a database in a cluster
    question: Can I rename a database by patching its name in a cluster?
  - id: EditDatabase
    intent: Update an existing database's configuration
    question: Can I change the configuration of a database that already exists?
  - id: DeleteDatabase
    intent: Delete a database from a cluster
    question: How do I delete a database from a cluster?
  phrasing_ops: 5
  slug: cockroach-labs-databases-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Configure egress traffic rules and egress private endpoints for outbound cluster network traffic.
  name: Cockroach Labs EgressRules API
  phrasing_intents:
  - id: ListEgressRules
    intent: List a cluster's egress rules
    question: Which outbound traffic rules are configured on my cluster?
  - id: AddEgressRule
    intent: Add an egress rule to a cluster
    question: How do I allow my cluster to reach an external service?
  - id: GetEgressRule
    intent: Get one egress rule
    question: What destination and ports does a specific egress rule allow?
  - id: EditEgressRule
    intent: Update an egress rule
    question: Can I change the destination of an existing egress rule?
  - id: DeleteEgressRule
    intent: Delete an egress rule
    question: How do I stop my cluster from reaching an external service?
  phrasing_ops: 5
  slug: cockroach-labs-egressrules-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Organize clusters and other resources into hierarchical folder structures within the organization.
  name: Cockroach Labs Folders API
  phrasing_intents:
  - id: ListFolders
    intent: List folders in the organization
    question: Which folders exist in my organization?
  - id: CreateFolder
    intent: Create a folder
    question: How do I create a folder to organize clusters?
  - id: GetFolder
    intent: Get a folder
    question: What are the details of a specific folder?
  - id: UpdateFolder
    intent: Rename or move a folder
    question: Can I rename an existing folder?
  - id: DeleteFolder
    intent: Delete a folder
    question: How do I permanently delete a folder?
  - id: ListFolderContents
    intent: List the clusters and sub-folders in a folder
    question: What clusters and sub-folders are inside a given folder?
  phrasing_ops: 6
  slug: cockroach-labs-folders-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Check the health and readiness of individual CockroachDB nodes. The health endpoint can report whether the node is live and fully operational for accepting SQL connections.
  name: Cockroach Labs Health API
  phrasing_intents:
  - id: Health
    intent: Check node health
    question: Is my CockroachDB node up and responding?
  phrasing_ops: 1
  slug: cockroach-labs-health-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Configure IP allowlist entries to control network access to a cluster.
  name: Cockroach Labs IPAllowlists API
  phrasing_intents:
  - id: ListAllowlistEntries
    intent: List a cluster's IP allowlist entries
    question: Which IP ranges are allowed to connect to my cluster?
  - id: AddAllowlistEntry
    intent: Add an IP range to a cluster's allowlist
    question: How do I allow traffic from a new IP range into my cluster?
  - id: UpdateAllowlistEntry
    intent: Update an existing IP allowlist entry
    question: Can I change the name or SQL access of an existing allowlist entry?
  - id: DeleteAllowlistEntry
    intent: Remove an IP range from a cluster's allowlist
    question: How do I revoke access for an IP range on my cluster?
  phrasing_ops: 4
  slug: cockroach-labs-ipallowlists-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Manage JWT issuer configurations for external identity provider integrations.
  name: Cockroach Labs JWTIssuers API
  phrasing_intents:
  - id: ListJWTIssuers
    intent: List JWT issuers
    question: Which external identity providers are configured as JWT issuers?
  - id: AddJWTIssuer
    intent: Add a JWT issuer
    question: How do I register an external identity provider as a JWT issuer?
  - id: GetJWTIssuer
    intent: Get a JWT issuer
    question: What JWKS ID is a given JWT issuer configured with?
  - id: UpdateJWTIssuer
    intent: Update a JWT issuer
    question: Can I change the JWKS ID of an existing JWT issuer?
  - id: DeleteJWTIssuer
    intent: Delete a JWT issuer
    question: How do I remove a JWT issuer from my organization?
  phrasing_ops: 5
  slug: cockroach-labs-jwtissuers-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Configure log export to external destinations such as AWS CloudWatch or GCP Cloud Logging.
  name: Cockroach Labs LogExport API
  phrasing_intents:
  - id: GetLogExportInfo
    intent: Get a cluster's log export settings
    question: Which log export destination is my cluster currently sending logs to?
  - id: EnableLogExport
    intent: Enable log export to CloudWatch or Cloud Logging
    question: How do I send my cluster's logs to AWS CloudWatch?
  - id: DeleteLogExport
    intent: Disable log export
    question: How do I stop sending my cluster's logs to an external destination?
  phrasing_ops: 3
  slug: cockroach-labs-logexport-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Configure metric export integrations including AWS CloudWatch, Datadog, and Prometheus.
  name: Cockroach Labs MetricExport API
  phrasing_intents:
  - id: GetCloudWatchMetricExportInfo
    intent: Get CloudWatch metric export settings
    question: Is CloudWatch metric export enabled for my cluster?
  - id: EnableCloudWatchMetricExport
    intent: Export cluster metrics to CloudWatch
    question: How do I send my cluster's metrics to AWS CloudWatch?
  - id: DeleteCloudWatchMetricExport
    intent: Stop exporting cluster metrics to CloudWatch
    question: How do I stop CloudWatch from receiving my cluster's metrics?
  - id: GetDatadogMetricExportInfo
    intent: Get Datadog metric export settings
    question: Is my cluster exporting metrics to Datadog?
  - id: EnableDatadogMetricExport
    intent: Export cluster metrics to Datadog
    question: How do I send my cluster's metrics to Datadog?
  - id: DeleteDatadogMetricExport
    intent: Stop exporting cluster metrics to Datadog
    question: How do I stop Datadog from receiving my cluster's metrics?
  - id: GetPrometheusMetricExportInfo
    intent: Get Prometheus metric export settings
    question: Is my cluster exposing metrics for Prometheus scraping?
  - id: EnablePrometheusMetricExport
    intent: Expose cluster metrics to Prometheus
    question: How do I make my cluster's metrics available to Prometheus?
  phrasing_ops: 9
  slug: cockroach-labs-metricexport-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Retrieve information about all nodes in the cluster, including their status, address, locality, and operational metrics.
  name: Cockroach Labs Nodes API
  phrasing_intents:
  - id: ListNodes
    intent: List nodes in the cluster
    question: Which nodes are in my CockroachDB cluster and what are their statuses?
  phrasing_ops: 1
  slug: cockroach-labs-nodes-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Retrieve information about the caller's CockroachDB Cloud organization.
  name: Cockroach Labs Organizations API
  phrasing_intents:
  - id: GetOrganizationInfo
    intent: Get my organization's details
    question: Which CockroachDB Cloud organization am I signed in to?
  phrasing_ops: 1
  slug: cockroach-labs-organizations-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: List and inspect range information for the cluster, including hot ranges by node and detailed information for specific range IDs.
  name: Cockroach Labs Ranges API
  phrasing_intents:
  - id: ListNodeRanges
    intent: List ranges on a node
    question: Which ranges are stored on a particular node?
  - id: ListHotRanges
    intent: List hot ranges across the cluster
    question: Which ranges in my cluster get the most query activity?
  - id: GetRange
    intent: Get a range's replica and lease details
    question: Who holds the lease on a given range?
  phrasing_ops: 3
  slug: cockroach-labs-ranges-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Retrieve alerting rules templates for use with Prometheus-compatible alerting systems.
  name: Cockroach Labs Rules API
  phrasing_intents:
  - id: GetAlertingRules
    intent: Get the cluster's alerting rules template
    question: Where can I get the Prometheus alerting rules template for CockroachDB?
  phrasing_ops: 1
  slug: cockroach-labs-rules-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: List active SQL sessions across all nodes of the cluster, with optional filtering by username.
  name: Cockroach Labs Sessions API
  phrasing_intents:
  - id: ListSessions
    intent: List active SQL sessions across the cluster
    question: Which SQL sessions are currently running across all nodes?
  phrasing_ops: 1
  slug: cockroach-labs-sessions-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Manage SQL users for a cluster, including creating users, listing users, and updating SQL user passwords.
  name: Cockroach Labs SQLUsers API
  phrasing_intents:
  - id: ListSQLUsers
    intent: List SQL users on a cluster
    question: Which SQL users exist on my CockroachDB cluster?
  - id: CreateSQLUser
    intent: Create a SQL user on a cluster
    question: How do I add a new SQL user to a cluster?
  - id: DeleteSQLUser
    intent: Delete a SQL user from a cluster
    question: How do I remove a SQL user from a cluster?
  - id: UpdateSQLUserPassword
    intent: Change a SQL user's password
    question: How do I reset a cluster SQL user's password?
  phrasing_ops: 4
  slug: cockroach-labs-sqlusers-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Manage cluster version deferral policies to delay automatic CockroachDB version upgrades.
  name: Cockroach Labs VersionDeferral API
  phrasing_intents:
  - id: GetClusterVersionDeferral
    intent: Get a cluster's version deferral
    question: Is automatic version upgrading deferred on my cluster?
  - id: SetClusterVersionDeferral
    intent: Deferral automatic version upgrades
    question: How do I stop automatic version upgrades on a cluster?
  phrasing_ops: 2
  slug: cockroach-labs-versiondeferral-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Manage API keys for programmatic access, including creation, retrieval, listing, updating, and deletion.
  name: Cockroach Labs API Keys API
  phrasing_intents:
  - id: CockroachCloud_ListApiKeys
    intent: List API keys
    question: Which API keys exist in my CockroachDB Cloud organization?
  - id: CockroachCloud_CreateApiKey
    intent: Create an API key
    question: How do I generate a new API key for a service account?
  - id: CockroachCloud_DeleteApiKey
    intent: Delete an API key
    question: How do I revoke an API key?
  - id: CockroachCloud_GetApiKey
    intent: Get an API key
    question: What are the details of a specific API key?
  - id: CockroachCloud_UpdateApiKey
    intent: Rename an API key
    question: Can I rename an existing API key?
  phrasing_ops: 5
  slug: cockroach-labs-api-keys-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Retrieve audit log events for the organization to support compliance and security investigations.
  name: Cockroach Labs Audit Logs API
  phrasing_intents:
  - id: CockroachCloud_ListAuditLogs
    intent: List audit log events
    question: Who changed what in our CockroachDB Cloud organization?
  phrasing_ops: 1
  slug: cockroach-labs-audit-logs-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Manage cluster backups, backup configurations, and restore operations for CockroachDB clusters.
  name: Cockroach Labs Backup Restore API
  phrasing_intents:
  - id: CockroachCloud_ListBackups
    intent: List a cluster's backups
    question: Which backups exist for my cluster?
  - id: CockroachCloud_GetBackupConfiguration
    intent: Get a cluster's backup configuration
    question: Is backup retention enabled on my cluster?
  - id: CockroachCloud_UpdateBackupConfiguration
    intent: Change a cluster's backup settings
    question: Can I change how often my cluster backs up?
  - id: CockroachCloud_ListRestores
    intent: List a cluster's restore jobs
    question: Which restore jobs have run on my cluster?
  - id: CreateRestore
    intent: Restore a cluster from a backup
    question: How do I restore a cluster from a backup?
  - id: CockroachCloud_GetRestore
    intent: View a restore job
    question: Did my restore job succeed?
  - id: CockroachCloud_CreateRestore
    intent: Restore a backup into a target cluster
    question: Can I restore a backup into a different cluster?
  phrasing_ops: 7
  slug: cockroach-labs-backup-restore-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Configure maintenance windows and blackout periods for cluster upgrade scheduling.
  name: Cockroach Labs Maintenance Windows API
  phrasing_intents:
  - id: CockroachCloud_DeleteMaintenanceWindow
    intent: Remove a cluster's maintenance window
    question: How do I remove the maintenance window from a cluster?
  - id: CockroachCloud_GetMaintenanceWindow
    intent: Get a cluster's maintenance window
    question: When is the maintenance window scheduled for my cluster?
  - id: CockroachCloud_SetMaintenanceWindow
    intent: Set a cluster's maintenance window
    question: How do I schedule maintenance for my cluster?
  phrasing_ops: 3
  slug: cockroach-labs-maintenance-windows-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Manage role-based access control, including assigning and removing roles for users across organization, folder, and cluster scopes.
  name: Cockroach Labs Role Management API
  phrasing_intents:
  - id: CockroachCloud_ListRoleGrants
    intent: List role grants across the organization
    question: Which users have which roles across my organization?
  - id: CockroachCloud_GetAllRolesForUser
    intent: List the roles of a user, service account or group
    question: What roles does a particular user or service account hold?
  - id: CockroachCloud_SetRolesForUser
    intent: Replace a user's roles
    question: How do I overwrite a user's roles with a new set?
  - id: CockroachCloud_RemoveUserFromRole
    intent: Revoke a role from a user, service account or group
    question: How do I take a role away from a user?
  - id: CockroachCloud_AddUserToRole
    intent: Grant a role to a user, service account or group
    question: How do I give a user a role on a specific cluster?
  - id: CockroachCloud_GetPersonUsersByEmail
    intent: Find person users by email
    question: Which person users have a given email address?
  phrasing_ops: 6
  slug: cockroach-labs-role-management-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Manage service accounts used for machine-to-machine authentication within the organization.
  name: Cockroach Labs Service Accounts API
  phrasing_intents:
  - id: CockroachCloud_ListServiceAccounts
    intent: List service accounts in an organization
    question: Which service accounts exist in my CockroachDB Cloud organization?
  - id: CockroachCloud_CreateServiceAccount
    intent: Create a service account
    question: How do I create a service account for an automation script?
  - id: CockroachCloud_DeleteServiceAccount
    intent: Delete a service account
    question: How do I remove a service account I no longer use?
  - id: CockroachCloud_GetServiceAccount
    intent: Get a service account
    question: What roles does a particular service account hold?
  - id: CockroachCloud_UpdateServiceAccount
    intent: Rename or redescribe a service account
    question: Can I rename a service account?
  - id: CockroachCloud_ListServiceAccountCredentials
    intent: List OAuth credentials for a service account
    question: Which OAuth credentials exist for a service account?
  - id: CockroachCloud_CreateServiceAccountCredential
    intent: Create an OAuth credential for a service account
    question: How do I issue an OAuth credential for a service account?
  - id: CockroachCloud_DeleteServiceAccountCredential
    intent: Delete a service account's OAuth credential
    question: How do I revoke an OAuth credential from a service account?
  phrasing_ops: 8
  slug: cockroach-labs-service-accounts-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: The Blackout Windows API from Cockroach Labs — 2 operation(s) for blackout windows.
  name: Cockroach Labs Blackout Windows API
  phrasing_intents:
  - id: CockroachCloud_ListBlackoutWindows
    intent: List blackout windows for a cluster
    question: Which blackout windows are scheduled on my cluster?
  - id: CockroachCloud_CreateBlackoutWindow
    intent: Schedule a blackout window
    question: How do I schedule a blackout window on an ADVANCED cluster?
  - id: CockroachCloud_DeleteBlackoutWindow
    intent: Delete a blackout window
    question: How do I remove a blackout window from a cluster?
  - id: CockroachCloud_GetBlackoutWindow
    intent: Get a blackout window
    question: What start and end times does a specific blackout window have?
  - id: CockroachCloud_UpdateBlackoutWindow
    intent: Change a blackout window's schedule
    question: Can I move the start time of an existing blackout window?
  phrasing_ops: 5
  slug: cockroach-labs-blackout-windows-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: The Client CA Certificates API from Cockroach Labs — 1 operation(s) for client ca certificates.
  name: Cockroach Labs Client CA Certificates API
  phrasing_intents:
  - id: CockroachCloud_DeleteClientCACert
    intent: Remove a cluster's client CA certificate
    question: Can I remove the client CA certificate from a cluster?
  - id: CockroachCloud_GetClientCACert
    intent: Get a cluster's client CA certificate
    question: What client CA certificate does my cluster use for TLS?
  - id: CockroachCloud_UpdateClientCACert
    intent: Update a cluster's client CA certificate
    question: Can I replace a cluster's client CA cert without a full set?
  - id: CockroachCloud_SetClientCACert
    intent: Set a cluster's client CA certificate
    question: How do I install a client CA certificate on a cluster?
  phrasing_ops: 4
  slug: cockroach-labs-client-ca-certificates-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: The Cluster Disruption API from Cockroach Labs — 1 operation(s) for cluster disruption.
  name: Cockroach Labs Cluster Disruption API
  phrasing_intents:
  - id: CockroachCloud_GetClusterDisruptionInfo
    intent: Get a cluster's disruption specifications
    question: Which regions are set to be disrupted on my cluster?
  - id: CockroachCloud_UpdateClusterDisruption
    intent: Update a cluster's disruption specifications
    question: How do I change which regions a cluster disrupts?
  phrasing_ops: 2
  slug: cockroach-labs-cluster-disruption-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: The Customer-managed Encryption Keys API from Cockroach Labs — 1 operation(s) for customer-managed encryption keys.
  name: Cockroach Labs Customer-managed Encryption Keys API
  phrasing_intents:
  - id: CockroachCloud_GetCMEKClusterInfo
    intent: Get CMEK info for a cluster
    question: Which Cloud KMS regions are set up for CMEK on my cluster?
  - id: CockroachCloud_UpdateCMEKStatus
    intent: Update a cluster's CMEK status
    question: How do I acknowledge a CMEK key rotation on a cluster?
  - id: CockroachCloud_EnableCMEKSpec
    intent: Enable CMEK on a cluster
    question: How do I turn on customer-managed encryption keys for a cluster?
  - id: CockroachCloud_UpdateCMEKSpec
    intent: Update a cluster's CMEK region specs
    question: How do I change the Cloud KMS regions a cluster uses for CMEK?
  phrasing_ops: 4
  slug: cockroach-labs-customer-managed-encryption-keys-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: The Egress Private Endpoints API from Cockroach Labs — 3 operation(s) for egress private endpoints.
  name: Cockroach Labs Egress Private Endpoints API
  phrasing_intents:
  - id: CockroachCloud_ListEgressPrivateEndpoints
    intent: List egress private endpoints
    question: Which egress private endpoints are configured on my cluster?
  - id: CockroachCloud_CreateEgressPrivateEndpoint
    intent: Create an egress private endpoint
    question: How do I route my cluster's outbound traffic through a private endpoint?
  - id: CockroachCloud_DeleteEgressPrivateEndpoint
    intent: Delete an egress private endpoint
    question: How do I remove an egress private endpoint I no longer need?
  - id: CockroachCloud_GetEgressPrivateEndpoint
    intent: Get an egress private endpoint
    question: What domains and region does a specific egress private endpoint cover?
  - id: CockroachCloud_UpdateEgressPrivateEndpoint
    intent: Update an egress private endpoint
    question: Can I change the domain names on an existing egress private endpoint?
  - id: CockroachCloud_UpdateEgressPrivateEndpointDomainNames
    intent: Update an endpoint's domain names
    question: Can I change just the domain names on a private endpoint without touching the rest?
  phrasing_ops: 6
  slug: cockroach-labs-egress-private-endpoints-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: The Egress Rules API from Cockroach Labs — 3 operation(s) for egress rules.
  name: Cockroach Labs Egress Rules API
  phrasing_intents:
  - id: CockroachCloud_ListEgressRules
    intent: List a cluster's egress rules
    question: Which IP ranges or domains can my cluster egress to?
  - id: CockroachCloud_AddEgressRule
    intent: Add an egress rule
    question: How do I allow my cluster to reach a specific IP range or domain?
  - id: CockroachCloud_SetEgressTrafficPolicy
    intent: Allow or deny all egress traffic
    question: Can I open all outbound traffic for a cluster?
  - id: CockroachCloud_DeleteEgressRule
    intent: Delete an egress rule
    question: How do I remove an egress rule from a cluster?
  - id: CockroachCloud_GetEgressRule
    intent: Get an egress rule
    question: What destination and ports does one egress rule allow?
  - id: CockroachCloud_EditEgressRule
    intent: Edit an egress rule
    question: Can I change the destination of an existing egress rule?
  phrasing_ops: 6
  slug: cockroach-labs-egress-rules-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: The IP Allowlists API from Cockroach Labs — 2 operation(s) for ip allowlists.
  name: Cockroach Labs IP Allowlists API
  phrasing_intents:
  - id: CockroachCloud_ListAllowlistEntries
    intent: List a cluster's IP allowlist
    question: Which IP addresses are allowed to reach my cluster?
  - id: CockroachCloud_AddAllowlistEntry
    intent: Add an IP range to a cluster's allowlist
    question: How do I allow a new office IP range to connect to my cluster?
  - id: CockroachCloud_DeleteAllowlistEntry
    intent: Remove an IP allowlist entry
    question: How do I revoke access for an IP range that left the company?
  - id: CockroachCloud_UpdateAllowlistEntry
    intent: Rename or rename an IP allowlist entry
    question: Can I rename an existing IP allowlist entry?
  - id: CockroachCloud_AddAllowlistEntry2
    intent: Add an IP range to a cluster's allowlist (path version)
    question: Is there a path-based way to add an IP range to the allowlist?
  phrasing_ops: 5
  slug: cockroach-labs-ip-allowlists-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: The JWT Issuers API from Cockroach Labs — 2 operation(s) for jwt issuers.
  name: Cockroach Labs JWT Issuers API
  phrasing_intents:
  - id: CockroachCloud_ListJWTIssuers
    intent: List JWT issuers
    question: Which JWT issuers are registered for my organization?
  - id: CockroachCloud_AddJWTIssuer
    intent: Register a JWT issuer
    question: How do I register my own JWT issuer for API authentication?
  - id: CockroachCloud_DeleteJWTIssuer
    intent: Delete a JWT issuer
    question: How do I remove a JWT issuer I no longer use?
  - id: CockroachCloud_GetJWTIssuer
    intent: Get a JWT issuer
    question: What audience and issuer URL does a JWT issuer use?
  - id: CockroachCloud_UpdateJWTIssuer
    intent: Update a JWT issuer
    question: Can I change the JWKS of an existing JWT issuer?
  phrasing_ops: 5
  slug: cockroach-labs-jwt-issuers-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: The Log Export API from Cockroach Labs — 1 operation(s) for log export.
  name: Cockroach Labs Log Export API
  phrasing_intents:
  - id: CockroachCloud_DeleteLogExport
    intent: Stop exporting a cluster's logs
    question: How do I stop sending my cluster's logs to a destination?
  - id: CockroachCloud_GetLogExportInfo
    intent: Get a cluster's log export settings
    question: Which log groups and channels are currently being exported from my cluster?
  - id: CockroachCloud_EnableLogExport
    intent: Configure log export for a cluster
    question: How do I send my cluster's logs to CloudWatch?
  phrasing_ops: 3
  slug: cockroach-labs-log-export-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: The Metric Export API from Cockroach Labs — 3 operation(s) for metric export.
  name: Cockroach Labs Metric Export API
  phrasing_intents:
  - id: CockroachCloud_DeleteCloudWatchMetricExport
    intent: Disable CloudWatch metric export for a cluster
    question: How do I stop exporting a cluster's metrics to CloudWatch?
  - id: CockroachCloud_GetCloudWatchMetricExportInfo
    intent: Get a cluster's CloudWatch metric export config
    question: Is CloudWatch metric export enabled for my cluster?
  - id: CockroachCloud_EnableCloudWatchMetricExport
    intent: Enable CloudWatch metric export for a cluster
    question: How do I export CockroachDB metrics to CloudWatch?
  - id: CockroachCloud_DeleteDatadogMetricExport
    intent: Disable Datadog metric export for a cluster
    question: How do I stop exporting a cluster's metrics to Datadog?
  - id: CockroachCloud_GetDatadogMetricExportInfo
    intent: Get a cluster's Datadog metric export config
    question: Is Datadog metric export turned on for my cluster?
  - id: CockroachCloud_EnableDatadogMetricExport
    intent: Enable Datadog metric export for a cluster
    question: How do I send CockroachDB metrics to Datadog?
  - id: CockroachCloud_DeletePrometheusMetricExport
    intent: Disable Prometheus metric export for a cluster
    question: How do I stop exporting a cluster's metrics to Prometheus?
  - id: CockroachCloud_GetPrometheusMetricExportInfo
    intent: Get a cluster's Prometheus metric export config
    question: Is Prometheus metric export enabled for my cluster?
  phrasing_ops: 9
  slug: cockroach-labs-metric-export-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: The Migration Assistant API from Cockroach Labs — 2 operation(s) for migration assistant.
  name: Cockroach Labs Migration Assistant API
  phrasing_intents:
  - id: CockroachCloud_DeleteMigrationAssistant
    intent: Delete a cluster's migration assistant
    question: How do I tear down the per-cluster migration assistant?
  - id: CockroachCloud_GetMigrationAssistant
    intent: Get a cluster's migration assistant
    question: Where do I sign in to the per-cluster migration assistant?
  - id: CockroachCloud_CreateMigrationAssistant
    intent: Provision a cluster's migration assistant
    question: How do I spin up a dedicated migration assistant for a cluster?
  - id: CockroachCloud_DeleteMigrationAssistantSourceCACert
    intent: Revert a cluster's migration assistant to system roots
    question: How do I make the migration assistant trust the system root certificates again?
  - id: CockroachCloud_GetMigrationAssistantSourceCACert
    intent: Get a cluster's migration assistant CA cert
    question: What CA certificate does the migration assistant trust for the source database?
  - id: CockroachCloud_UpdateMigrationAssistantSourceCACert
    intent: Replace a cluster's migration assistant CA cert
    question: How do I add a custom CA certificate the migration assistant trusts?
  phrasing_ops: 6
  slug: cockroach-labs-migration-assistant-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: The Physical Cluster Replication API from Cockroach Labs — 2 operation(s) for physical cluster replication.
  name: Cockroach Labs Physical Cluster Replication API
  phrasing_intents:
  - id: CockroachCloud_ListPhysicalReplicationStreams
    intent: List physical replication streams
    question: Which physical replication streams are set up in my organization?
  - id: CockroachCloud_CreatePhysicalReplicationStream
    intent: Create a physical replication stream
    question: How do I set up physical replication from one cluster to another?
  - id: CockroachCloud_GetPhysicalReplicationStream
    intent: Get a physical replication stream
    question: What is the status of one replication stream?
  - id: CockroachCloud_UpdatePhysicalReplicationStream
    intent: Update a physical replication stream
    question: How do I fail over a replication stream to the standby cluster?
  phrasing_ops: 4
  slug: cockroach-labs-physical-cluster-replication-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: The Private Endpoint Services API from Cockroach Labs — 7 operation(s) for private endpoint services.
  name: Cockroach Labs Private Endpoint Services API
  phrasing_intents:
  - id: CockroachCloud_ListAwsEndpointConnections
    intent: List AWS VPC endpoint connections
    question: Which AWS VPC endpoint connections are attached to my cluster?
  - id: CockroachCloud_SetAwsEndpointConnectionState
    intent: Accept or reject an AWS endpoint connection
    question: How do I accept an AWS VPC endpoint connection request?
  - id: CockroachCloud_ListPrivateEndpointConnections
    intent: List private endpoint connections to a cluster
    question: Which private endpoint connections are attached to my cluster?
  - id: CockroachCloud_AddPrivateEndpointConnection
    intent: Add a private endpoint connection to a cluster
    question: How do I connect a private endpoint to my cluster?
  - id: CockroachCloud_DeletePrivateEndpointConnection
    intent: Remove a private endpoint connection
    question: How do I disconnect a private endpoint from my cluster?
  - id: CockroachCloud_ListPrivateEndpointServices
    intent: List private endpoint services for a cluster
    question: What private endpoint services exist for my cluster?
  - id: CockroachCloud_CreatePrivateEndpointServices
    intent: Create private endpoint services for a cluster
    question: How do I create private endpoint services for a cluster?
  - id: CockroachCloud_ListPrivateEndpointTrustedOwners
    intent: List trusted owners of a cluster's private endpoints
    question: Which AWS accounts are trusted owners of my cluster's private endpoints?
  phrasing_ops: 11
  slug: cockroach-labs-private-endpoint-services-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: The Runtime Scanning API from Cockroach Labs — 1 operation(s) for runtime scanning.
  name: Cockroach Labs Runtime Scanning API
  phrasing_intents:
  - id: CockroachCloud_DisableClusterRuntimeScanning
    intent: Disable runtime scanning on a cluster
    question: How do I turn off runtime scanning for a cluster?
  - id: CockroachCloud_GetClusterRuntimeScanning
    intent: Get a cluster's runtime scanning status
    question: Is runtime scanning turned on for my cluster?
  - id: CockroachCloud_EnableClusterRuntimeScanning
    intent: Enable runtime scanning on a cluster
    question: How do I turn on runtime scanning for a cluster?
  phrasing_ops: 3
  slug: cockroach-labs-runtime-scanning-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: The SCIM API from Cockroach Labs — 13 operation(s) for scim.
  name: Cockroach Labs SCIM API
  phrasing_intents:
  - id: CockroachCloud_GetGroups
    intent: List SCIM groups
    question: Which groups exist in my CockroachDB Cloud organization?
  - id: CockroachCloud_CreateGroup
    intent: Create a SCIM group
    question: How do I create a new group for my organization's users?
  - id: CockroachCloud_SearchGroups
    intent: Search SCIM groups
    question: How do I find a SCIM group by a filter in the request body?
  - id: CockroachCloud_GetGroups2
    intent: Search groups (deprecated)
    question: Is there a deprecated way to search SCIM groups by POSTing a filter?
  - id: CockroachCloud_DeleteGroup
    intent: Delete a SCIM group
    question: How do I delete a SCIM group?
  - id: CockroachCloud_GetGroup
    intent: Get a SCIM group by ID
    question: What are the details of one SCIM group?
  - id: CockroachCloud_PatchGroup
    intent: Patch a SCIM group
    question: How do I add or remove members from a SCIM group without resending it?
  - id: CockroachCloud_UpdateGroup
    intent: Replace a SCIM group
    question: How do I overwrite a SCIM group's display name and members?
  phrasing_ops: 25
  slug: cockroach-labs-scim-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: The SQL Users API from Cockroach Labs — 3 operation(s) for sql users.
  name: Cockroach Labs SQL Users API
  phrasing_intents:
  - id: CockroachCloud_ListSQLUsers
    intent: List SQL users on a cluster
    question: Which SQL users exist on my CockroachDB cluster?
  - id: CockroachCloud_CreateSQLUser
    intent: Create a SQL user on a cluster
    question: How do I add a new SQL user to a cluster?
  - id: CockroachCloud_DeleteSQLUser
    intent: Delete a SQL user from a cluster
    question: Can I remove a SQL user from a cluster?
  - id: CockroachCloud_UpdateSQLUserPassword
    intent: Change a SQL user's password
    question: How do I reset a SQL user's password?
  phrasing_ops: 4
  slug: cockroach-labs-sql-users-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: The Version Deferral API from Cockroach Labs — 1 operation(s) for version deferral.
  name: Cockroach Labs Version Deferral API
  phrasing_intents:
  - id: CockroachCloud_GetClusterVersionDeferral
    intent: Get a cluster's version deferral policy
    question: Is my cluster's version deferral policy set to defer upgrades?
  - id: CockroachCloud_SetClusterVersionDeferral
    intent: Set a cluster's version deferral policy
    question: How do I defer version upgrades on a cluster for a set period?
  phrasing_ops: 2
  slug: cockroach-labs-version-deferral-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: The Virtual Cluster Workspaces API from Cockroach Labs — 4 operation(s) for virtual cluster workspaces.
  name: Cockroach Labs Virtual Cluster Workspaces API
  phrasing_intents:
  - id: CockroachCloud_ListVirtualClusterWorkspaces
    intent: List virtual cluster workspaces
    question: Which virtual cluster workspaces exist in my organization?
  - id: CockroachCloud_GetVirtualClusterWorkspace
    intent: Show a virtual cluster workspace
    question: What are the details of one virtual cluster workspace?
  - id: CockroachCloud_UpdateVirtualClusterWorkspace
    intent: Update a virtual cluster workspace's defaults
    question: Can I change the default vCPU burst limit for new virtual clusters?
  - id: CockroachCloud_CreateVirtualCluster
    intent: Create a virtual cluster in a workspace
    question: How do I create a new virtual cluster in a workspace?
  - id: CockroachCloud_UpdateVirtualCluster
    intent: Update a virtual cluster
    question: Can I change the primary region of an existing virtual cluster?
  phrasing_ops: 5
  slug: cockroach-labs-virtual-cluster-workspaces-api
- baseURL: https://cockroachlabs.cloud
  baseurl_source: declared
  description: Manage private endpoint services and connections for secure VPC-level access to clusters.
  name: Cockroach Labs Private Endpoints API
  phrasing_intents:
  - id: ListPrivateEndpointServices
    intent: List private endpoint services on a cluster
    question: Which private endpoint services are configured for my cluster?
  - id: CreatePrivateEndpointServices
    intent: Create private endpoint services for a cluster
    question: How do I enable VPC private connectivity for a cluster?
  - id: ListPrivateEndpointConnections
    intent: List private endpoint connections on a cluster
    question: What private endpoint connections exist for my cluster?
  - id: AddPrivateEndpointConnection
    intent: Connect an endpoint to a cluster
    question: How do I connect a VPC endpoint to my cluster?
  - id: DeletePrivateEndpointConnection
    intent: Remove a private endpoint connection
    question: How do I disconnect an endpoint from my cluster?
  phrasing_ops: 5
  slug: cockroach-labs-private-endpoints-api
- description: Event-driven description of CockroachDB Enterprise CHANGEFEED INTO sinks (Kafka, Google Cloud Pub/Sub, webhook) streaming row-level change data, modeled from the documented envelope shapes and webhook
  name: Cockroach Labs CockroachDB CHANGEFEED Sinks
  slug: cockroach-labs-changefeed-sinks
artifact_total: 255
asyncapis:
- description: AsyncAPI description of CockroachDB CHANGEFEED INTO sinks. CockroachDB Enterprise CHANGEFEEDs stream row-level change data to external systems. This document models the publicly documented sink target
  name: CockroachDB CHANGEFEED Sinks
  slug: cockroach-labs-changefeed-asyncapi
collections:
- collection_type: postman
  name: CockroachDB Cloud APIKeys API
  slug: postman-cockroach-labs-apikeys-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys AuditLogs API
  slug: postman-cockroach-labs-auditlogs-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys Auth API
  slug: postman-cockroach-labs-auth-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys BackupRestore API
  slug: postman-cockroach-labs-backuprestore-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys Billing API
  slug: postman-cockroach-labs-billing-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys Clusters API
  slug: postman-cockroach-labs-clusters-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys CMEK API
  slug: postman-cockroach-labs-cmek-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys Databases API
  slug: postman-cockroach-labs-databases-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys EgressRules API
  slug: postman-cockroach-labs-egressrules-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys Folders API
  slug: postman-cockroach-labs-folders-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys Health API
  slug: postman-cockroach-labs-health-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys IPAllowlists API
  slug: postman-cockroach-labs-ipallowlists-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys JWTIssuers API
  slug: postman-cockroach-labs-jwtissuers-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys LogExport API
  slug: postman-cockroach-labs-logexport-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys MaintenanceWindows API
  slug: postman-cockroach-labs-maintenancewindows-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys MetricExport API
  slug: postman-cockroach-labs-metricexport-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys Nodes API
  slug: postman-cockroach-labs-nodes-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys Organizations API
  slug: postman-cockroach-labs-organizations-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys PrivateEndpoints API
  slug: postman-cockroach-labs-privateendpoints-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys Ranges API
  slug: postman-cockroach-labs-ranges-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys RoleManagement API
  slug: postman-cockroach-labs-rolemanagement-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys Rules API
  slug: postman-cockroach-labs-rules-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys ServiceAccounts API
  slug: postman-cockroach-labs-serviceaccounts-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys Sessions API
  slug: postman-cockroach-labs-sessions-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys SQLUsers API
  slug: postman-cockroach-labs-sqlusers-api
- collection_type: postman
  name: CockroachDB Cloud APIKeys VersionDeferral API
  slug: postman-cockroach-labs-versiondeferral-api
- collection_type: open
  name: CockroachDB Cloud APIKeys API
  slug: open-cockroach-labs-apikeys-api
- collection_type: open
  name: CockroachDB Cloud APIKeys AuditLogs API
  slug: open-cockroach-labs-auditlogs-api
- collection_type: open
  name: CockroachDB Cloud APIKeys Auth API
  slug: open-cockroach-labs-auth-api
- collection_type: open
  name: CockroachDB Cloud APIKeys BackupRestore API
  slug: open-cockroach-labs-backuprestore-api
- collection_type: open
  name: CockroachDB Cloud APIKeys Billing API
  slug: open-cockroach-labs-billing-api
- collection_type: open
  name: CockroachDB Cloud API
  slug: open-cockroach-labs-cloud-api
- collection_type: open
  name: CockroachDB Cluster API
  slug: open-cockroach-labs-cluster-api
- collection_type: open
  name: CockroachDB Cloud APIKeys Clusters API
  slug: open-cockroach-labs-clusters-api
- collection_type: open
  name: CockroachDB Cloud APIKeys CMEK API
  slug: open-cockroach-labs-cmek-api
- collection_type: open
  name: CockroachDB Cloud APIKeys Databases API
  slug: open-cockroach-labs-databases-api
- collection_type: open
  name: CockroachDB Cloud APIKeys EgressRules API
  slug: open-cockroach-labs-egressrules-api
- collection_type: open
  name: CockroachDB Cloud APIKeys Folders API
  slug: open-cockroach-labs-folders-api
- collection_type: open
  name: CockroachDB Cloud APIKeys Health API
  slug: open-cockroach-labs-health-api
- collection_type: open
  name: CockroachDB Cloud APIKeys IPAllowlists API
  slug: open-cockroach-labs-ipallowlists-api
- collection_type: open
  name: CockroachDB Cloud APIKeys JWTIssuers API
  slug: open-cockroach-labs-jwtissuers-api
- collection_type: open
  name: CockroachDB Cloud APIKeys LogExport API
  slug: open-cockroach-labs-logexport-api
- collection_type: open
  name: CockroachDB Cloud APIKeys MaintenanceWindows API
  slug: open-cockroach-labs-maintenancewindows-api
- collection_type: open
  name: CockroachDB Cloud APIKeys MetricExport API
  slug: open-cockroach-labs-metricexport-api
- collection_type: open
  name: CockroachDB Cloud APIKeys Nodes API
  slug: open-cockroach-labs-nodes-api
- collection_type: open
  name: CockroachDB Cloud APIKeys Organizations API
  slug: open-cockroach-labs-organizations-api
- collection_type: open
  name: CockroachDB Cloud APIKeys PrivateEndpoints API
  slug: open-cockroach-labs-privateendpoints-api
- collection_type: open
  name: CockroachDB Cloud APIKeys Ranges API
  slug: open-cockroach-labs-ranges-api
- collection_type: open
  name: CockroachDB Cloud APIKeys RoleManagement API
  slug: open-cockroach-labs-rolemanagement-api
- collection_type: open
  name: CockroachDB Cloud APIKeys Rules API
  slug: open-cockroach-labs-rules-api
- collection_type: open
  name: CockroachDB Cloud APIKeys ServiceAccounts API
  slug: open-cockroach-labs-serviceaccounts-api
- collection_type: open
  name: CockroachDB Cloud APIKeys Sessions API
  slug: open-cockroach-labs-sessions-api
- collection_type: open
  name: CockroachDB Cloud APIKeys SQLUsers API
  slug: open-cockroach-labs-sqlusers-api
- collection_type: open
  name: CockroachDB Cloud APIKeys VersionDeferral API
  slug: open-cockroach-labs-versiondeferral-api
common:
- group: auth
  href: https://artifacts.apis.io/cockroach-labs/well-known/cockroach-labs-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cockroach-labs-status-security.txt
- group: other
  href: https://artifacts.apis.io/cockroach-labs/capabilities/cockroach-labs-capability-edges.yml
  title: Cockroach Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/cockroach-labs-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/cockroach-labs/integrations/cockroach-labs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cockroach-labs-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/cockroach-labs/finops/cockroach-labs-finops.yml
  title: ''
  type: FinOps
  url: finops/cockroach-labs-finops.yml
- group: operate
  href: https://artifacts.apis.io/cockroach-labs/rate-limits/cockroach-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cockroach-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cockroach-labs/plans/cockroach-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cockroach-labs-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cockroach-labs/rules/cockroach-labs-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cockroach-labs-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cockroach-labs/vocabulary/cockroach-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cockroach-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cockroach-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cockroach-labs/data-model/cockroach-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cockroach-labs-data-model.yml
- group: build
  href: https://artifacts.apis.io/cockroach-labs/cli/cockroach-labs-cli.yml
  title: ''
  type: CLI
  url: cli/cockroach-labs-cli.yml
- group: design
  href: https://artifacts.apis.io/cockroach-labs/conventions/cockroach-labs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cockroach-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/cockroach-labs/conventions/cockroach-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cockroach-labs-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.cockroachlabs.com/security/
- group: design
  href: https://artifacts.apis.io/cockroach-labs/errors/cockroach-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cockroach-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cockroach-labs/conformance/cockroach-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cockroach-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cockroach-labs/llms/cockroach-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cockroach-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/cockroach-labs/a2a/cockroach-labs-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cockroach-labs-a2a.yml
- group: build
  href: https://artifacts.apis.io/cockroach-labs/mcp/cockroach-labs-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cockroach-labs-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cockroach-labs/mcp/cockroach-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cockroach-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cockroach-labs/well-known/cockroach-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cockroach-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/cockroach-labs/hosts/cockroach-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cockroach-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/cockroach-labs/vendors/cockroach-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cockroach-labs-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.cockroachlabs.com/partners/signup/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cockroachlabs.com/press
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.cockroachlabs.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cockroachlabs.com/docs/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cockroachlabs.com/docs/continuum/tutorial-quickstart
- group: docs
  title: Cockroach Labs Business Capability Map
  type: APIReference
  url: https://docs.cockroachlabs.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cockroach-labs/overview
- group: agent
  href: https://artifacts.apis.io/cockroach-labs/agentic-access/cockroach-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cockroach-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cockroach-labs/security/cockroach-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cockroach-labs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cockroach-labs/security/cockroach-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cockroach-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cockroach-labs/security/cockroach-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cockroach-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cockroach-labs/authentication/cockroach-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cockroach-labs-authentication.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cockroachlabs/cockroachdb-skills
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cockroach-labs
- group: company
  title: ''
  type: Website
  url: https://www.cockroachlabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cockroachlabs.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cockroachlabs.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.cockroachlabs.com/blog/
- group: other
  title: ''
  type: Glossary
  url: https://www.cockroachlabs.com/docs/stable/architecture/glossary
- group: start
  title: ''
  type: Console
  url: https://cockroachlabs.cloud/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cockroachlabs.cloud/
- group: operate
  title: ''
  type: Support
  url: https://www.cockroachlabs.com/support/
- group: company
  title: ''
  type: Partners
  url: https://www.cockroachlabs.com/partners/
- group: auth
  title: ''
  type: Security
  url: https://www.cockroachlabs.com/security/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/cockroachdb
- group: other
  title: ''
  type: TerraformProvider
  url: https://registry.terraform.io/providers/cockroachdb/cockroach/latest
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cockroachlabs.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cockroachlabs.com/cloud-terms-and-conditions/
- group: design
  href: https://artifacts.apis.io/cockroach-labs/json-ld/cockroach-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cockroach-labs-context.jsonld
- group: docs
  href: https://artifacts.apis.io/cockroach-labs/json-schema/cockroach-labs-cluster-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cockroach-labs-cluster-schema.json
- group: design
  href: https://artifacts.apis.io/cockroach-labs/rules/cockroach-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/cockroach-labs-rules.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.cockroachlabs.com/partners/
- group: commercial
  href: https://artifacts.apis.io/cockroach-labs/terms/cockroach-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cockroach-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cockroach-labs/privacy/cockroach-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cockroach-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cockroach-labs/compliance/cockroach-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cockroach-labs-compliance.yml
- group: other
  href: https://artifacts.apis.io/cockroach-labs/eligibility/cockroach-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cockroach-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cockroach-labs/ai-preferences/cockroach-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cockroach-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cockroach-labs/data-license/cockroach-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cockroach-labs-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cockroachdb/claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cockroachdb/cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cockroachdb/codex-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cockroachdb/copilot-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cockroachlabs.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cockroachlabs.com/.well-known/skills/index.json
created: '2024-11-24'
description: 'Cockroach Labs is the New York-based software company that builds CockroachDB, a cloud-native, distributed, PostgreSQL-compatible SQL database. CockroachDB is offered as Cockroach Labs'' fully managed cloud service (Basic, Standard, and Advanced plans) and as self-hosted software. The company provides two primary developer APIs: the CockroachDB Cloud API for managing the lifecycle of cloud-hosted clusters, and the CockroachDB Cluster API exposed by every node for cluster health, monitoring, and operational status. CockroachDB is used in production by banking, retail, gaming, and media companies including Bose, Hard Rock Digital, DoorDash, and Netflix.'
finops:
- has_sources: true
  method: derived
  name: Cockroach Labs Finops
  primary_unit: vcpu-hour
  service_category: ''
  slug: cockroach-labs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cockroach-labs.png
json_schemas:
- name: AddEgressRuleRequest
  property_count: 7
  slug: cockroach-labs-add-egress-rule-body
- name: AddEgressRuleRequest
  property_count: 4
  slug: cockroach-labs-add-egress-rule-request
- name: AddJWTIssuerRequest
  property_count: 2
  slug: cockroach-labs-add-jwtissuer-request
- name: AddPrivateEndpointConnectionRequest
  property_count: 1
  slug: cockroach-labs-add-private-endpoint-connection-request
- name: AllowlistEntry
  property_count: 5
  slug: cockroach-labs-allowlist-entry
- name: ApiKey
  property_count: 4
  slug: cockroach-labs-api-key
- name: BackupConfiguration
  property_count: 3
  slug: cockroach-labs-backup-configuration
- name: BlackoutWindow
  property_count: 4
  slug: cockroach-labs-blackout-window
- name: ClientCACertInfo
  property_count: 2
  slug: cockroach-labs-client-cacert-info
- name: CloudWatchMetricExportInfo
  property_count: 3
  slug: cockroach-labs-cloud-watch-metric-export-info
- name: ClusterDisruptionInfo
  property_count: 1
  slug: cockroach-labs-cluster-disruption-info
- name: CockroachDB Cluster
  property_count: 24
  slug: cockroach-labs-cluster
- name: ClusterVersionDeferral
  property_count: 1
  slug: cockroach-labs-cluster-version-deferral
- name: ClusterVersionDeferralUpdate
  property_count: 2
  slug: cockroach-labs-cluster-version-deferral-update
- name: CMEKClusterInfo
  property_count: 3
  slug: cockroach-labs-cmekcluster-info
- name: CMEKClusterSpecification
  property_count: 1
  slug: cockroach-labs-cmekcluster-specification
- name: CreateApiKeyRequest
  property_count: 2
  slug: cockroach-labs-create-api-key-request
- name: CreateApiKeyResponse
  property_count: 2
  slug: cockroach-labs-create-api-key-response
- name: CreateBlackoutWindowRequest
  property_count: 2
  slug: cockroach-labs-create-blackout-window-body
- name: CreateClusterRequest
  property_count: 5
  slug: cockroach-labs-create-cluster-request
- name: CreateDatabaseRequest
  property_count: 1
  slug: cockroach-labs-create-database-request
- name: CreateEgressPrivateEndpointRequest
  property_count: 3
  slug: cockroach-labs-create-egress-private-endpoint-body
- name: CreateFolderRequest
  property_count: 2
  slug: cockroach-labs-create-folder-request
- name: CreateMigrationAssistantRequest
  property_count: 1
  slug: cockroach-labs-create-migration-assistant-body
- name: CreatePhysicalReplicationStreamRequest
  property_count: 2
  slug: cockroach-labs-create-physical-replication-stream-request
- name: CreateServiceAccountRequest
  property_count: 2
  slug: cockroach-labs-create-service-account-request
- name: CreateSQLUserRequest
  property_count: 2
  slug: cockroach-labs-create-sqluser-body
- name: CreateSQLUserRequest
  property_count: 2
  slug: cockroach-labs-create-sqluser-request
- name: CreateUserRequest
  property_count: 7
  slug: cockroach-labs-create-user-request
- name: Database
  property_count: 2
  slug: cockroach-labs-database
- name: DatadogMetricExportInfo
  property_count: 3
  slug: cockroach-labs-datadog-metric-export-info
- name: DeleteEgressRuleResponse
  property_count: 1
  slug: cockroach-labs-delete-egress-rule-response
- name: DeleteMetricExportResponse
  property_count: 2
  slug: cockroach-labs-delete-metric-export-response
- name: EditEgressRuleRequest
  property_count: 6
  slug: cockroach-labs-edit-egress-rule-body
- name: EditEgressRuleRequest
  property_count: 3
  slug: cockroach-labs-edit-egress-rule-request
- name: EditEgressRuleResponse
  property_count: 1
  slug: cockroach-labs-edit-egress-rule-response
- name: EgressPrivateEndpoint
  property_count: 9
  slug: cockroach-labs-egress-private-endpoint
- name: EgressRule
  property_count: 5
  slug: cockroach-labs-egress-rule
- name: EnableCloudWatchMetricExportRequest
  property_count: 4
  slug: cockroach-labs-enable-cloud-watch-metric-export-body
- name: EnableCloudWatchMetricExportRequest
  property_count: 2
  slug: cockroach-labs-enable-cloud-watch-metric-export-request
- name: EnableClusterRuntimeScanningRequest
  property_count: 1
  slug: cockroach-labs-enable-cluster-runtime-scanning-body
- name: CMEKClusterSpecification
  property_count: 1
  slug: cockroach-labs-enable-cmekspec-body
- name: EnableDatadogMetricExportRequest
  property_count: 2
  slug: cockroach-labs-enable-datadog-metric-export-body
- name: EnableDatadogMetricExportRequest
  property_count: 2
  slug: cockroach-labs-enable-datadog-metric-export-request
- name: EnableLogExportRequest
  property_count: 18
  slug: cockroach-labs-enable-log-export-body
- name: EnableLogExportRequest
  property_count: 3
  slug: cockroach-labs-enable-log-export-request
- name: Folder
  property_count: 4
  slug: cockroach-labs-folder
- name: GetAllRolesForUserResponse
  property_count: 1
  slug: cockroach-labs-get-all-roles-for-user-response
- name: GetGroupsRequest
  property_count: 5
  slug: cockroach-labs-get-groups-request
- name: GetPersonUsersByEmailResponse
  property_count: 1
  slug: cockroach-labs-get-person-users-by-email-response
- name: GetServiceProviderConfigResponse
  property_count: 8
  slug: cockroach-labs-get-service-provider-config-response
- name: GetUsersRequest
  property_count: 5
  slug: cockroach-labs-get-users-request
- name: HealthResponse
  property_count: 2
  slug: cockroach-labs-health-response
- name: Invoice
  property_count: 5
  slug: cockroach-labs-invoice
- name: JWTIssuer
  property_count: 3
  slug: cockroach-labs-jwtissuer
- name: ListAllowlistEntriesResponse
  property_count: 2
  slug: cockroach-labs-list-allowlist-entries-response
- name: ListApiKeysResponse
  property_count: 2
  slug: cockroach-labs-list-api-keys-response
- name: ListAuditLogsResponse
  property_count: 1
  slug: cockroach-labs-list-audit-logs-response
- name: ListAvailableRegionsResponse
  property_count: 2
  slug: cockroach-labs-list-available-regions-response
- name: ListBlackoutWindowsResponse
  property_count: 2
  slug: cockroach-labs-list-blackout-windows-response
- name: ListClustersResponse
  property_count: 2
  slug: cockroach-labs-list-clusters-response
- name: ListDatabasesResponse
  property_count: 2
  slug: cockroach-labs-list-databases-response
- name: ListEgressPrivateEndpointsResponse
  property_count: 2
  slug: cockroach-labs-list-egress-private-endpoints-response
- name: ListEgressRulesResponse
  property_count: 2
  slug: cockroach-labs-list-egress-rules-response
- name: ListFolderContentsResponse
  property_count: 1
  slug: cockroach-labs-list-folder-contents-response
- name: ListFoldersResponse
  property_count: 2
  slug: cockroach-labs-list-folders-response
- name: ListHotRangesResponse
  property_count: 2
  slug: cockroach-labs-list-hot-ranges-response
- name: ListInvoicesResponse
  property_count: 1
  slug: cockroach-labs-list-invoices-response
- name: ListJWTIssuersResponse
  property_count: 2
  slug: cockroach-labs-list-jwtissuers-response
- name: ListMajorClusterVersionsResponse
  property_count: 1
  slug: cockroach-labs-list-major-cluster-versions-response
- name: ListNodeRangesResponse
  property_count: 2
  slug: cockroach-labs-list-node-ranges-response
- name: ListNodesResponse
  property_count: 2
  slug: cockroach-labs-list-nodes-response
- name: ListPrivateEndpointConnectionsResponse
  property_count: 1
  slug: cockroach-labs-list-private-endpoint-connections-response
- name: ListPrivateEndpointServicesResponse
  property_count: 1
  slug: cockroach-labs-list-private-endpoint-services-response
- name: ListRoleGrantsResponse
  property_count: 2
  slug: cockroach-labs-list-role-grants-response
- name: ListServiceAccountsResponse
  property_count: 2
  slug: cockroach-labs-list-service-accounts-response
- name: ListSessionsResponse
  property_count: 3
  slug: cockroach-labs-list-sessions-response
- name: ListSQLUsersResponse
  property_count: 2
  slug: cockroach-labs-list-sqlusers-response
- name: LogExportClusterInfo
  property_count: 3
  slug: cockroach-labs-log-export-cluster-info
- name: LoginRequest
  property_count: 2
  slug: cockroach-labs-login-request
- name: LoginResponse
  property_count: 1
  slug: cockroach-labs-login-response
- name: LogoutResponse
  property_count: 1
  slug: cockroach-labs-logout-response
- name: MaintenanceWindow
  property_count: 2
  slug: cockroach-labs-maintenance-window
- name: MigrationAssistant
  property_count: 12
  slug: cockroach-labs-migration-assistant
- name: MigrationAssistantSourceCACert
  property_count: 1
  slug: cockroach-labs-migration-assistant-source-cacert
- name: Organization
  property_count: 4
  slug: cockroach-labs-organization
- name: PatchGroupRequest
  property_count: 2
  slug: cockroach-labs-patch-group-body
- name: PatchUserRequest
  property_count: 2
  slug: cockroach-labs-patch-user-body
- name: PhysicalReplicationStreamList
  property_count: 2
  slug: cockroach-labs-physical-replication-stream-list
- name: PhysicalReplicationStream
  property_count: 11
  slug: cockroach-labs-physical-replication-stream
- name: PrivateEndpointConnection
  property_count: 5
  slug: cockroach-labs-private-endpoint-connection
- name: PrometheusMetricExportInfo
  property_count: 2
  slug: cockroach-labs-prometheus-metric-export-info
- name: RangeResponse
  property_count: 2
  slug: cockroach-labs-range-response
- name: Restore
  property_count: 4
  slug: cockroach-labs-restore
- name: RuntimeScanningInfo
  property_count: 1
  slug: cockroach-labs-runtime-scanning-info
- name: ServiceAccount
  property_count: 5
  slug: cockroach-labs-service-account
- name: SetClientCACertRequest
  property_count: 1
  slug: cockroach-labs-set-client-cacert-body
- name: SetEgressTrafficPolicyRequest
  property_count: 2
  slug: cockroach-labs-set-egress-traffic-policy-body
- name: SetRolesForUserRequest
  property_count: 1
  slug: cockroach-labs-set-roles-for-user-request
- name: SQLUser
  property_count: 1
  slug: cockroach-labs-sqluser
- name: UpdateApiKeySpecification
  property_count: 1
  slug: cockroach-labs-update-api-key-specification
- name: UpdateBlackoutWindowRequest
  property_count: 2
  slug: cockroach-labs-update-blackout-window-body
- name: UpdateClientCACertRequest
  property_count: 2
  slug: cockroach-labs-update-client-cacert-body
- name: UpdateClusterDisruptionBody
  property_count: 1
  slug: cockroach-labs-update-cluster-disruption-body
- name: UpdateClusterSpecification
  property_count: 3
  slug: cockroach-labs-update-cluster-specification
- name: CMEKClusterSpecification
  property_count: 1
  slug: cockroach-labs-update-cmekspec-body
- name: UpdateCMEKStatusRequest
  property_count: 1
  slug: cockroach-labs-update-cmekstatus-body
- name: UpdateCMEKStatusRequest
  property_count: 1
  slug: cockroach-labs-update-cmekstatus-request
- name: UpdateDatabaseRequest
  property_count: 1
  slug: cockroach-labs-update-database-request
- name: UpdateEgressPrivateEndpointRequest
  property_count: 1
  slug: cockroach-labs-update-egress-private-endpoint-body
- name: UpdateEgressPrivateEndpointRequest
  property_count: 1
  slug: cockroach-labs-update-egress-private-endpoint-domain-names-body
- name: UpdateFolderSpecification
  property_count: 2
  slug: cockroach-labs-update-folder-specification
- name: UpdateJWTIssuerRequest
  property_count: 5
  slug: cockroach-labs-update-jwtissuer-body
- name: UpdateJWTIssuerRequest
  property_count: 2
  slug: cockroach-labs-update-jwtissuer-request
- name: UpdateMigrationAssistantSourceCACertRequest
  property_count: 1
  slug: cockroach-labs-update-migration-assistant-source-cacert-body
- name: UpdatePhysicalReplicationStreamSpec
  property_count: 2
  slug: cockroach-labs-update-physical-replication-stream-spec
- name: UpdateServiceAccountSpecification
  property_count: 2
  slug: cockroach-labs-update-service-account-specification
- name: UpdateSQLUserPasswordRequest
  property_count: 1
  slug: cockroach-labs-update-sqluser-password-body
- name: UpdateSQLUserPasswordRequest
  property_count: 1
  slug: cockroach-labs-update-sqluser-password-request
jsonld:
- class_count: 0
  name: Cockroach Labs Context
  property_count: 14
  slug: cockroach-labs-context
layout: provider
mcp_servers:
- description: Remote MCP server at cockroachlabs.cloud requiring OAuth.
  name: Cockroach Labs MCP Server
  slug: cockroach-labs-mcp-yml
modified: '2026-05-19'
name: Cockroach Labs
nav: Providers
network: true
overview: 'Cockroach Labs publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Auth API, Billing API, Clusters API, and 42 more. Tagged areas include Cluster Management, Cloud, Database, Distributed SQL, and Infrastructure.


  The Cockroach Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Cockroach Labs'' developer surface includes CLI, signup flow, changelog, getting-started guide, API reference, authentication, documentation, and 60 more developer resources.'
plans:
- name: Cockroach Labs Plans Pricing
  plan_count: 5
  slug: cockroach-labs-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Cockroach Labs Rate Limits
  slug: cockroach-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Cockroach Labs — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: cockroach-labs-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Cockroach Labs API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 4
  slug: cockroach-labs-rules
score:
  band: exemplar
  composite: 79.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 71.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.94
  coverage:
    artifact_dirs: 46
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 22.0
    contract_quality: 76.9
    developer_ergonomics: 68.0
    discoverability: 91.7
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 79.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 84.1
      total: 44
    mcp: first-party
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
    score: 61.1
screenshot: https://apis.io/screenshots/cockroach-labs/cockroach-labs-2026-06-20T174648.png
security:
- kind: authentication
  name: Cockroach Labs Authentication
  slug: cockroach-labs-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Cockroach Labs Domain Security
  slug: cockroach-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cockroach Labs Vulnerability Disclosure
  slug: cockroach-labs-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Cockroach Labs Trust Center
  slug: cockroach-labs-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, FIPS 140
skill_count: 33
skills:
- name: analyzing-range-distribution
  slug: analyzing-range-distribution
- name: analyzing-schema-change-storage-risk
  slug: analyzing-schema-change-storage-risk
- name: auditing-cloud-cluster-security
  slug: auditing-cloud-cluster-security
- name: auditing-table-statistics
  slug: auditing-table-statistics
- name: benchmarking-transaction-patterns
  slug: benchmarking-transaction-patterns
- name: cockroachdb-sql
  slug: cockroachdb-sql
- name: configuring-audit-logging
  slug: configuring-audit-logging
- name: configuring-ip-allowlists
  slug: configuring-ip-allowlists
- name: configuring-log-export
  slug: configuring-log-export
- name: configuring-private-connectivity
  slug: configuring-private-connectivity
- name: configuring-sso-and-scim
  slug: configuring-sso-and-scim
- name: designing-application-transactions
  slug: designing-application-transactions
- name: designing-multi-region-applications
  slug: designing-multi-region-applications
- name: enabling-cmek-encryption
  slug: enabling-cmek-encryption
- name: enforcing-password-policies
  slug: enforcing-password-policies
- name: hardening-user-privileges
  slug: hardening-user-privileges
- name: managing-certificates-and-encryption
  slug: managing-certificates-and-encryption
- name: managing-cluster-capacity
  slug: managing-cluster-capacity
- name: managing-cluster-settings
  slug: managing-cluster-settings
- name: managing-tls-certificates
  slug: managing-tls-certificates
- name: molt-fetch
  slug: molt-fetch
- name: molt-replicator
  slug: molt-replicator
- name: molt-verify
  slug: molt-verify
- name: monitoring-background-jobs
  slug: monitoring-background-jobs
slug: cockroach-labs
tags:
- Cluster Management
- Cloud
- Database
- Distributed SQL
- Infrastructure
- PostgreSQL Compatible
- SQL
website: https://www.cockroachlabs.com/
---
