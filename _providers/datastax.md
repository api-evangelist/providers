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
  - '{''url'': ''https://www.datastax.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.ibm.com/products/datastax — a different registrable domain (datastax.com -> ibm.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 80
  human_in_the_loop: 5
  name: DataStax Agentic Access
  operation_count: 129
  slug: datastax-agentic-access
  summary_line: 129 operations · 80 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.astra.datastax.com
  baseurl_source: declared
  description: View, create, modify, or delete the IP access list for an Astra database.
  name: DataStax Access List API
  phrasing_intents:
  - id: GetAllAccessListsForOrganization
    intent: List all access lists in an organization
    question: Which databases in my organization have an access list configured?
  - id: GetAccessListForDatabase
    intent: Get a database's access list
    question: What IP addresses are allowed to connect to my database?
  - id: UpsertAccessListForDatabase
    intent: Set a database's access list
    question: How do I replace the access list of a database with a new set of allowed addresses?
  - id: AddAddressesToAccessListForDatabase
    intent: Add addresses to a database's access list
    question: How do I allow additional IP addresses to a database without replacing the existing list?
  - id: UpdateAccessListForDatabase
    intent: Update a database's access list
    question: Can I change the allowed addresses on a database's access list?
  - id: DeleteAddressesOrAccessListForDatabase
    intent: Remove addresses or the whole access list from a database
    question: How do I block specific IP addresses from a database?
  - id: ValidateAccessList
    intent: Validate an access list structure
    question: Is this access list JSON valid before I apply it to a database?
  - id: GetAccessListTemplate
    intent: Get a database access list template
    question: What does a blank database access list look like?
  phrasing_ops: 8
  slug: datastax-access-list-api
- baseURL: https://api.astra.datastax.com
  baseurl_source: declared
  description: Generate and revoke tokens that are used to authenticate DevOps API operations.
  name: DataStax Authentication API
  phrasing_intents:
  - id: createToken
    intent: Create a scoped API token
    question: How do I generate a new API token with specific roles?
  - id: getTokensForOrg
    intent: List API tokens for an org
    question: Which API tokens exist for my organization?
  - id: deleteToken
    intent: Revoke an API token
    question: How do I revoke an API token I no longer need?
  - id: getClientsForOrg
    intent: List client credentials for an org
    question: What client credentials have been issued for my organization?
  - id: generateTokenForClient
    intent: Generate a short-lived token for a client
    question: Can I generate a one-time token for an application client?
  - id: deleteTokenForClient
    intent: Revoke a token by client credential
    question: How do I revoke the token tied to a client credential?
  phrasing_ops: 6
  slug: datastax-authentication-api
- baseURL: https://api.astra.datastax.com
  baseurl_source: declared
  description: Use the DevOps API to clone databases.
  name: DataStax Clone API
  phrasing_intents:
  - id: listSnapshots
    intent: List a database's snapshots
    question: What snapshots exist for my Astra database?
  - id: cloneFromDB
    intent: Clone a database from a snapshot
    question: How do I copy a database from a snapshot?
  - id: cloneStatus
    intent: Check a database clone operation
    question: Has my database clone finished?
  phrasing_ops: 3
  slug: datastax-clone-api
- baseURL: https://api.astra.datastax.com
  baseurl_source: declared
  description: Manage customer keys for your Astra organization.
  name: DataStax Customer Keys API
  phrasing_intents:
  - id: CreateServerlessKey
    intent: Register a serverless customer key
    question: How do I register a customer key for serverless database encryption?
  - id: ListServerlessKeys
    intent: List serverless customer keys
    question: Which customer keys are registered for serverless databases in my organization?
  - id: CreateClassicKey
    intent: Register a classic customer key
    question: How do I register a customer key for managed cluster classic databases?
  - id: ListClassicKeys
    intent: List classic customer keys
    question: Which customer keys are registered for managed cluster databases?
  - id: GetServerlessKey
    intent: Get a serverless customer key
    question: What is the customer key for serverless databases in a given region?
  - id: GetClassicKey
    intent: Get a classic customer key
    question: What is the customer key for classic databases in a given region?
  - id: GetServerlessCloudAccounts
    intent: List cloud accounts for serverless keys
    question: Which cloud accounts need access to my serverless customer keys?
  - id: AssignCloudAccount
    intent: Assign a cloud account for classic keys
    question: How do I assign a cloud account for classic database encryption?
  phrasing_ops: 9
  slug: datastax-customer-keys-api
- baseURL: https://api.astra.datastax.com
  baseurl_source: declared
  description: Use these DevOps APIs to manage Astra databases.
  name: DataStax Database Operations API
  phrasing_intents:
  - id: listDatabases
    intent: List databases in my Astra DB organization
    question: Which Astra databases do I have access to?
  - id: createDatabase
    intent: Create a new Astra database
    question: How do I spin up a new Astra database?
  - id: getDatabase
    intent: Get an Astra database
    question: What are the details of one of my databases?
  - id: addKeyspace
    intent: Add a keyspace to a database
    question: How do I add a new keyspace to an existing database?
  - id: removeKeyspace
    intent: Remove a keyspace from a database
    question: How do I drop a keyspace from a database?
  - id: alterKeyspaceWithGraphEngine
    intent: Enable graph engine on a keyspace
    question: How do I turn on graph engine capabilities for a keyspace?
  - id: generateSecureBundleURL
    intent: Get a secure connect bundle URL
    question: How do I get the secure connect bundle for a database?
  - id: configureTelemetry
    intent: Configure telemetry metrics exporting
    question: How do I export database metrics to an external system?
  phrasing_ops: 22
  slug: datastax-database-operations-api
- baseURL: https://api.astra.datastax.com
  baseurl_source: declared
  description: View, create, modify, or delete the access list that restricts access to the DevOps API for an Astra organization.
  name: DataStax DevOps Access List API
  phrasing_intents:
  - id: getV2OrganizationsByOrgIdDevopsAcl
    intent: Get an organization's DevOps access list
    question: Which IP addresses are allowed to use the DevOps API for my organization?
  - id: postV2OrganizationsByOrgIdDevopsAcl
    intent: Create an organization's DevOps access list
    question: How do I set up a DevOps API access list for a new organization?
  - id: putV2OrganizationsByOrgIdDevopsAcl
    intent: Replace an organization's DevOps access list
    question: How do I overwrite the DevOps API access list for an organization?
  - id: patchV2OrganizationsByOrgIdDevopsAcl
    intent: Update an organization's DevOps access list
    question: How do I add a CIDR range to an organization's DevOps access list?
  - id: deleteV2OrganizationsByOrgIdDevopsAcl
    intent: Remove an organization's DevOps access list
    question: How do I disable the DevOps API access list for an organization?
  phrasing_ops: 5
  slug: datastax-devops-access-list-api
- baseURL: https://api.astra.datastax.com
  baseurl_source: declared
  description: DevOps APIs for your Astra enterprise.
  name: DataStax Enterprise Operations API
  phrasing_intents:
  - id: createOrganizationInEnterprise
    intent: Create an organization under an enterprise
    question: How do I create a new organization under my enterprise?
  - id: GetEnterpriseConsumption
    intent: Get enterprise usage by region
    question: How much has my enterprise consumed across Astra clusters by region?
  - id: generateReport
    intent: Generate a billing report for an enterprise
    question: How do I generate a billing report for a given month and year?
  - id: getReportDetails
    intent: Get an enterprise billing report
    question: What are the details of a specific enterprise billing report?
  phrasing_ops: 4
  slug: datastax-enterprise-operations-api
- baseURL: https://api.astra.datastax.com
  baseurl_source: declared
  description: Use the DevOps API to manage SSTables-based migrations.
  name: DataStax Migrations API
  phrasing_intents:
  - id: initializeMigration
    intent: Initialize an SSTables-based migration
    question: How do I start a new SSTables import into my Astra DB database?
  - id: initializeMigrationDC
    intent: Initialize an SSTables migration in one datacenter
    question: Can I initialize an SSTables import for just one datacenter?
  - id: launchMigration
    intent: Launch an SSTables-based migration
    question: How do I kick off an SSTables import once it's initialized?
  - id: pauseMigration
    intent: Pause an SSTables-based migration
    question: Can I pause an SSTables import while it's running?
  - id: resumeMigration
    intent: Resume a paused SSTables-based migration
    question: Can I restart a paused SSTables import?
  - id: abortMigration
    intent: Abort an SSTables-based migration
    question: How do I stop an SSTables import that's still running?
  - id: cleanupMigration
    intent: Clean up artifacts after a concluded migration
    question: How do I remove the SSTables import artifacts after a migration completes?
  - id: getMigrationStatus
    intent: Get status of an SSTables-based migration
    question: Is my SSTables import still running or has it finished?
  phrasing_ops: 8
  slug: datastax-migrations-api
- baseURL: https://api.astra.datastax.com
  baseurl_source: declared
  description: DevOps APIs for your Astra organization.
  name: DataStax Organization Operations API
  phrasing_intents:
  - id: getCurrentOrganization
    intent: Get the organization tied to my token
    question: Which Astra organization does my current token belong to?
  - id: setAuditLogExporterConfig
    intent: Enable audit log exporting for an organization
    question: How do I send my organization's audit logs to an external system?
  - id: getAuditLogExporterConfig
    intent: Check an organization's audit log setup
    question: Is audit logging configured for my organization, and is it working?
  - id: deleteAuditLogExporterConfig
    intent: Remove audit log exporting for an organization
    question: How do I stop exporting audit logs from my organization?
  phrasing_ops: 4
  slug: datastax-organization-operations-api
- baseURL: https://api.astra.datastax.com
  baseurl_source: declared
  description: Use the DevOps API to manage provisioned capacity units for eligible organizations and databases.
  name: DataStax PCU API
  phrasing_intents:
  - id: pcuGet
    intent: List PCU groups
    question: Which PCU groups exist in my organization?
  - id: pcuGetTypes
    intent: List PCU group types
    question: What PCU group sizes are available in a region?
  - id: pcuGroupGetByDatacenterUUID
    intent: Find the PCU group a datacenter belongs to
    question: Which PCU group contains a given datacenter?
  - id: pcuDelete
    intent: Delete a PCU group
    question: How do I delete a flexible capacity PCU group?
  - id: pcuCreate
    intent: Create a PCU group
    question: How do I create a new flexible capacity PCU group?
  - id: pcuUpdate
    intent: Update PCU groups
    question: Can I change the settings of existing PCU groups?
  - id: pcuAssociationGet
    intent: List datacenters in a PCU group
    question: Which datacenters are associated with a PCU group?
  - id: pcuAssociationTransfer
    intent: Move a datacenter between PCU groups
    question: How do I move a database from one PCU group to another?
  phrasing_ops: 12
  slug: datastax-pcu-api
- baseURL: https://api.astra.datastax.com
  baseurl_source: declared
  description: Use the DevOps Private Link APIs to manage private link endpoints for your Astra databases.
  name: DataStax Private Link API
  phrasing_intents:
  - id: ListPrivateLinksForOrg
    intent: List private link connections for an organization
    question: Which private link connections exist across my whole organization?
  - id: ListPrivateLinksForCluster
    intent: List private link connections for a cluster
    question: What private link connections are set up on one of my clusters?
  - id: GetPrivateLinksForDatacenter
    intent: Get the private link connection for a datacenter
    question: What private link connection is configured in a specific datacenter?
  - id: AddAllowedPrincipalToService
    intent: Add allowed principals to a private link service
    question: How do I allow another AWS account to connect to my private link service?
  - id: AddAllowedPrincipal
    intent: Add an allowed principal to a private link service
    question: Can I add one allowed principal to a private link service by its principal ID?
  - id: RemoveAllowedPrincipalFromService
    intent: Remove an allowed principal from a private link service
    question: How do I revoke an allowed principal's access to my private link service?
  - id: AcceptEndpointToService
    intent: Accept a cloud provider endpoint into a private link service
    question: How do I complete a private link connection by adding my cloud provider endpoint?
  - id: GetPrivateLinkEndpoint
    intent: Get a private link endpoint
    question: What is the status of a specific private link endpoint?
  phrasing_ops: 12
  slug: datastax-private-link-api
- baseURL: https://api.astra.datastax.com
  baseurl_source: declared
  description: Get available regions by database type, user, or organization.
  name: DataStax Regions API
  phrasing_intents:
  - id: listAvailableRegions
    intent: List regions available to my org
    question: Which cloud regions and tiers can my organization use?
  - id: listServerlessRegions
    intent: List regions available for serverless databases
    question: Which regions support serverless databases?
  phrasing_ops: 2
  slug: datastax-regions-api
- baseURL: https://api.astra.datastax.com
  baseurl_source: declared
  description: Use the DevOps Roles APIs to manage roles in your Astra organization.
  name: DataStax Roles API
  phrasing_intents:
  - id: getOrganizationRoles
    intent: List roles in an organization
    question: What roles exist in my Astra organization?
  - id: addOrganizationRole
    intent: Create a role in an organization
    question: How do I create a new role for my organization?
  - id: getOrganizationRole
    intent: Get an organization role
    question: What policy does a particular organization role have?
  - id: updateRole
    intent: Update an organization role
    question: How do I change the policy of an existing organization role?
  - id: deleteOrganizationRole
    intent: Delete an organization role
    question: How do I delete a role from my organization?
  phrasing_ops: 5
  slug: datastax-roles-api
- baseURL: https://api.astra.datastax.com
  baseurl_source: declared
  description: SCIM 2.0 endpoints for user and group provisioning and management.
  name: DataStax SCIM API
  phrasing_intents:
  - id: getSCIMServiceProviderConfig
    intent: Get SCIM service provider config
    question: What SCIM features and authentication schemes does the service provider support?
  - id: getSCIMSchemas
    intent: List SCIM schemas
    question: Which SCIM schemas does the service provider support?
  - id: getSCIMResourceTypes
    intent: List SCIM resource types
    question: Which SCIM resource types, like user and group, does the service provider support?
  - id: listSCIMUsers
    intent: List SCIM users
    question: How do I list all users in my organization?
  - id: createSCIMUser
    intent: Create a SCIM user
    question: How do I provision a new user into my organization with SCIM?
  - id: getSCIMUser
    intent: Get a SCIM user
    question: How do I look up one user by ID?
  - id: updateSCIMUser
    intent: Replace a SCIM user
    question: How do I fully replace a user's profile with a PUT request?
  - id: patchSCIMUser
    intent: Patch a SCIM user
    question: How do I change just a user's email address with a SCIM PATCH?
  phrasing_ops: 15
  slug: datastax-scim-api
- baseURL: https://api.astra.datastax.com
  baseurl_source: declared
  description: Generate and revoke tokens that are used to authenticate DevOps API operations.
  name: DataStax Token API
  phrasing_intents:
  - id: createToken
    intent: Create an API token with roles
    question: How do I generate a new API token with specific roles?
  - id: getTokensForOrg
    intent: List API tokens in an org
    question: Which API tokens exist in my organization?
  - id: deleteToken
    intent: Revoke an API token
    question: How do I revoke an API token I no longer need?
  - id: getClientsForOrg
    intent: List client credentials for an org
    question: What client credentials have been issued in my organization?
  - id: generateTokenForClient
    intent: Generate a short-lived token for a client
    question: How do I generate a short-lived token for a client?
  - id: deleteTokenForClient
    intent: Revoke a token by its client ID
    question: How do I revoke a token when I only have its client ID?
  phrasing_ops: 6
  slug: datastax-token-api
- baseURL: https://api.astra.datastax.com
  baseurl_source: declared
  description: Use the DevOps Users APIs to manage users in your Astra organization.
  name: DataStax Users API
  phrasing_intents:
  - id: inviteUserToOrganization
    intent: Invite a user to an organization
    question: How do I add a new member to my Astra organization?
  - id: getOrganizationUsers
    intent: List users in an organization
    question: Who are the users in my Astra organization?
  - id: getOrganizationUser
    intent: Get one organization user
    question: What roles does a specific user have in my organization?
  - id: removeUserFromOrganization
    intent: Remove or uninvite a user
    question: How do I remove a user from my organization?
  - id: UpdateRolesForUserInOrganization
    intent: Change a user's roles
    question: Can I change a user's roles in my organization?
  phrasing_ops: 5
  slug: datastax-users-api
- baseURL: https://api.astra.datastax.com
  baseurl_source: declared
  description: Use the DevOps VPC Peering APIs to manage VPC peering for Managed Cluster (Classic) databases.
  name: DataStax VPC Peering API
  phrasing_intents:
  - id: GetVPCPeeringConnectionDetails
    intent: Get a database's VPC peering connection
    question: Is my Astra database peered with a VPC on AWS, Azure or GCP?
  - id: CreateVPCPeeringConnection
    intent: Create a VPC peering connection
    question: How do I peer an Astra database with my own VPC?
  - id: DeleteVPCPeeringConnection
    intent: Delete a VPC peering connection
    question: How do I remove the VPC peering connection from a database?
  phrasing_ops: 3
  slug: datastax-vpc-peering-api
arazzos:
- description: Creates a serverless Astra DB database, waits for it to become active, adds a keyspace, downloads the secure-connect bundle, and issues an application token scoped to the org roles — all against the A
  name: Provision an Astra database and issue a scoped token
  slug: datastax-provision-database
artifact_total: 46
collections:
- collection_type: open
  name: Astra DevOps Access List API
  slug: open-datastax-access-list-api
- collection_type: open
  name: Astra DevOps Access List Authentication API
  slug: open-datastax-authentication-api
- collection_type: open
  name: Astra DevOps Access List Clone API
  slug: open-datastax-clone-api
- collection_type: open
  name: Astra DevOps Access List Customer Keys API
  slug: open-datastax-customer-keys-api
- collection_type: open
  name: Astra DevOps Access List Database Operations API
  slug: open-datastax-database-operations-api
- collection_type: open
  name: Astra DevOps Access List API
  slug: open-datastax-devops-access-list-api
- collection_type: open
  name: Astra DevOps Access List Enterprise Operations API
  slug: open-datastax-enterprise-operations-api
- collection_type: open
  name: Astra DevOps Access List Migrations API
  slug: open-datastax-migrations-api
- collection_type: open
  name: Astra DevOps Access List Organization Operations API
  slug: open-datastax-organization-operations-api
- collection_type: open
  name: Astra DevOps Access List PCU API
  slug: open-datastax-pcu-api
- collection_type: open
  name: Astra DevOps Access List Private Link API
  slug: open-datastax-private-link-api
- collection_type: open
  name: Astra DevOps Access List Regions API
  slug: open-datastax-regions-api
- collection_type: open
  name: Astra DevOps Access List Roles API
  slug: open-datastax-roles-api
- collection_type: open
  name: Astra DevOps Access List SCIM API
  slug: open-datastax-scim-api
- collection_type: open
  name: Astra DevOps Access List Token API
  slug: open-datastax-token-api
- collection_type: open
  name: Astra DevOps Access List Users API
  slug: open-datastax-users-api
- collection_type: open
  name: Astra DevOps Access List VPC Peering API
  slug: open-datastax-vpc-peering-api
common:
- group: commercial
  href: https://artifacts.apis.io/datastax/plans/datastax-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datastax-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/datastax/capabilities/datastax-capability-edges.yml
  title: DataStax Business Capability Map
  type: CapabilityMap
  url: capabilities/datastax-capability-edges.yml
- group: other
  title: IBM
  type: ParentCompany
  url: https://apis.io/providers/ibm/
- group: company
  title: ''
  type: Website
  url: https://www.datastax.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.datastax.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datastax.com/en/astra-db-serverless/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.datastax.com/en/astra-db-serverless/api-reference/overview.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.datastax.com/en/astra-db-serverless/get-started/quickstart.html
- group: start
  title: ''
  type: SignUp
  url: https://astra.datastax.com/signup
- group: start
  title: ''
  type: Login
  url: https://astra.datastax.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datastax
- group: operate
  title: ''
  type: Support
  url: https://support.datastax.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datastax.com/pricing/astra-db
- group: company
  title: ''
  type: Blog
  url: https://www.datastax.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datastax.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datastax.com/legal/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/datastax
- group: build
  href: https://artifacts.apis.io/datastax/packages/datastax-packages.yml
  title: ''
  type: Packages
  url: packages/datastax-packages.yml
- group: build
  href: https://artifacts.apis.io/datastax/packages/datastax-packages.yml
  title: ''
  type: SDKs
  url: packages/datastax-packages.yml
- group: build
  href: https://artifacts.apis.io/datastax/cli/datastax-cli.yml
  title: ''
  type: CLI
  url: cli/datastax-cli.yml
- group: agent
  href: https://artifacts.apis.io/datastax/mcp/datastax-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/datastax-mcp.yml
- group: agent
  href: https://artifacts.apis.io/datastax/llms/datastax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datastax-llms.txt
- group: auth
  href: https://artifacts.apis.io/datastax/authentication/datastax-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datastax-authentication.yml
- group: auth
  href: https://artifacts.apis.io/datastax/scopes/datastax-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/datastax-scopes.yml
- group: auth
  href: https://artifacts.apis.io/datastax/security/datastax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datastax-domain-security.yml
- group: design
  href: https://artifacts.apis.io/datastax/conventions/datastax-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datastax-conventions.yml
- group: design
  href: https://artifacts.apis.io/datastax/errors/datastax-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datastax-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datastax/lifecycle/datastax-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/datastax-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/datastax/changelog/datastax-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/datastax-changelog.yml
- group: design
  href: https://artifacts.apis.io/datastax/conformance/datastax-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datastax-conformance.yml
- group: design
  href: https://artifacts.apis.io/datastax/data-model/datastax-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datastax-data-model.yml
- group: other
  href: https://artifacts.apis.io/datastax/overlays/datastax-devops-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/datastax-devops-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/datastax/agentic-access/datastax-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datastax-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/datastax/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/datastax/arazzo/datastax-provision-database.yml
  title: Provision an Astra database and issue a scoped token
  type: Arazzo
  url: arazzo/datastax-provision-database.yml
created: '2026-07-17'
description: DataStax is the company behind Astra DB, a serverless, multi-cloud database and vector-search platform built on Apache Cassandra, along with Langflow, RAGStack, and the Astra Streaming (Apache Pulsar) event platform for building generative-AI and real-time applications. Developers interact with Astra DB through the Data API (JSON document, table, and vector operations), the legacy REST, Document, and GraphQL APIs, and the Astra DevOps API for programmatic administration of databases, keyspaces, access lists, roles, users, tokens, private links, and CDC. DataStax publishes official client SDKs (Python astrapy, TypeScript astra-db-ts, Go astra-db-go), the Java-based Astra CLI, and an official Astra DB Model Context Protocol (MCP) server for agentic access. DataStax was acquired by IBM in 2025 and its Astra products are now part of the IBM watsonx data portfolio, while the developer surface remains hosted on datastax.com, docs.datastax.com, astra.datastax.com, and github.com/datastax.
finops:
- has_sources: true
  method: derived
  name: DataStax Finops
  primary_unit: resource unit
  service_category: ''
  slug: datastax-finops
  template: false
image: https://www.datastax.com/favicon.ico
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 19 tools listed.
  name: DataStax MCP Server
  slug: astra-db-mcp
modified: '2026-07-18'
name: DataStax
nav: Providers
network: true
overview: 'DataStax publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Access List API, Authentication API, Clone API, and 14 more. Tagged areas include Company, Enterprise, Database, Vector Search, and Cassandra.


  The DataStax catalog on APIs.io includes 1 Spectral governance ruleset.


  DataStax''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, pricing, engineering blog, and 28 more developer resources.'
plans:
- name: DataStax Plans Pricing
  plan_count: 4
  slug: datastax-plans-pricing
- name: DataStax Price Estimates
  plan_count: 0
  slug: datastax-price-estimates
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: DataStax API Rules
  rule_count: 57
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 14
  slug: datastax-rules
scopes:
- name: DataStax Scopes
  scope_count: 15
  slug: datastax-scopes
  summary_line: 15 scopes
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 50.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.65
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 62.3
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/datastax/datastax-2026-07-25T211402.png
security:
- kind: authentication
  name: DataStax Authentication
  slug: datastax-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DataStax Domain Security
  slug: datastax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Manage Astra organization access — tokens, roles, and users
  slug: datastax-manage-access
  url: https://artifacts.apis.io/datastax/skills/datastax-manage-access.md
- name: Provision an Astra database and download its secure bundle
  slug: datastax-provision-database
  url: https://artifacts.apis.io/datastax/skills/datastax-provision-database.md
slug: datastax
tags:
- Company
- Enterprise
- Database
- Vector Search
- Cassandra
- Artificial Intelligence
- RAG
- Serverless
- Streaming
- Developer Tools
website: https://www.datastax.com
---
