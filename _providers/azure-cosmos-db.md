---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 131
  human_in_the_loop: 0
  name: Azure Cosmos DB Agentic Access
  operation_count: 267
  slug: azure-cosmos-db-agentic-access
  summary_line: 267 operations · 131 acting
api_count: 2
apis:
- description: REST API for creating, querying, and managing databases, containers, items, stored procedures, triggers, user-defined functions, users, and permissions. Authentication uses master keys, resource token
  name: Azure Cosmos DB Data Plane REST API
  slug: data-plane-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DataTransfer API from Azure Cosmos DB — 1 operation(s) for datatransfer.
  name: Azure Cosmos DB Data Transfer API
  phrasing_intents:
  - id: Service_Get
    intent: Get a Cosmos DB service
    question: Is a particular Cosmos DB service up and running?
  - id: Service_Create
    intent: Create a Cosmos DB service
    question: How do I add a new service to my Cosmos DB account?
  - id: Service_Delete
    intent: Delete a Cosmos DB service
    question: How do I remove a service from my Cosmos DB account?
  phrasing_ops: 3
  slug: azure-cosmos-db-datatransfer-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Fleets API from Azure Cosmos DB — 1 operation(s) for fleets.
  name: Azure Cosmos DB Fleets API
  phrasing_intents:
  - id: Fleet_ListByResourceGroup
    intent: List throughput fleets in a resource group
    question: Which throughput fleets exist in my resource group?
  phrasing_ops: 1
  slug: azure-cosmos-db-fleets-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The GraphAPICompute API from Azure Cosmos DB — 1 operation(s) for graphapicompute.
  name: Azure Cosmos DB Graph API Compute API
  phrasing_intents:
  - id: Service_Get
    intent: Get a Cosmos DB service
    question: Is a particular Cosmos DB service up?
  - id: Service_Create
    intent: Create a Cosmos DB service
    question: How do I create a new service in my Cosmos DB account?
  - id: Service_Delete
    intent: Delete a Cosmos DB service
    question: How do I delete a service from my Cosmos DB account?
  phrasing_ops: 3
  slug: azure-cosmos-db-graphapicompute-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MaterializedViewsBuilder API from Azure Cosmos DB — 1 operation(s) for materializedviewsbuilder.
  name: Azure Cosmos DB Materialized Views Builder API
  phrasing_intents:
  - id: Service_Get
    intent: Get a Cosmos DB service
    question: Is a particular Cosmos DB service running?
  - id: Service_Create
    intent: Create a Cosmos DB service
    question: How do I create a new service in my Cosmos DB account?
  - id: Service_Delete
    intent: Delete a Cosmos DB service
    question: How do I delete a service from my Cosmos DB account?
  phrasing_ops: 3
  slug: azure-cosmos-db-materializedviewsbuilder-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NotebookWorkspacesResource API from Azure Cosmos DB — 5 operation(s) for notebookworkspacesresource.
  name: Azure Cosmos DB Notebook Workspaces Resource API
  phrasing_intents:
  - id: NotebookWorkspaces_ListByDatabaseAccount
    intent: List notebook workspaces in a Cosmos DB account
    question: Which Jupyter notebook workspaces exist in my Cosmos DB account?
  - id: NotebookWorkspaces_Get
    intent: Get a notebook workspace
    question: What are the details of one notebook workspace in my Cosmos DB account?
  - id: NotebookWorkspaces_CreateOrUpdate
    intent: Create or update a notebook workspace
    question: How do I create a notebook workspace for a Cosmos DB account?
  - id: NotebookWorkspaces_Delete
    intent: Delete a notebook workspace
    question: How do I delete a notebook workspace from a Cosmos DB account?
  - id: NotebookWorkspaces_ListConnectionInfo
    intent: Get connection info for a notebook workspace
    question: What connection details do I need to connect to a notebook workspace?
  - id: NotebookWorkspaces_RegenerateAuthToken
    intent: Regenerate a notebook workspace auth token
    question: How do I rotate the authentication token for a notebook workspace?
  - id: NotebookWorkspaces_Start
    intent: Start a notebook workspace
    question: How do I start a stopped notebook workspace?
  phrasing_ops: 7
  slug: azure-cosmos-db-notebookworkspacesresource-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Cosmos DB — 1 operation(s) for operations.
  name: Azure Cosmos DB Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List Cosmos DB Resource Provider operations
    question: Which operations does the Cosmos DB Resource Provider support?
  phrasing_ops: 1
  slug: azure-cosmos-db-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResources API from Azure Cosmos DB — 2 operation(s) for privatelinkresources.
  name: Azure Cosmos DB Private Link Resources API
  phrasing_intents:
  - id: PrivateLinkResources_ListByDatabaseAccount
    intent: List private link resources for a Cosmos DB account
    question: Which private link resources must I create for a Cosmos DB account?
  - id: PrivateLinkResources_Get
    intent: Get a private link resource for a Cosmos DB account
    question: How do I read one private link resource group for a Cosmos DB account?
  phrasing_ops: 2
  slug: azure-cosmos-db-privatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Providers API from Azure Cosmos DB — 1 operation(s) for providers.
  name: Azure Cosmos DB Providers API
  phrasing_intents:
  - id: DatabaseAccounts_CheckNameExists
    intent: Check if a Cosmos DB account name is taken
    question: Is a Cosmos DB account name already in use?
  phrasing_ops: 1
  slug: azure-cosmos-db-providers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlDedicatedGateway API from Azure Cosmos DB — 1 operation(s) for sqldedicatedgateway.
  name: Azure Cosmos DB Sql Dedicated Gateway API
  phrasing_intents:
  - id: Service_Get
    intent: Get a Cosmos DB dedicated gateway service
    question: Is my dedicated gateway service running?
  - id: Service_Create
    intent: Create a Cosmos DB dedicated gateway service
    question: How do I create a dedicated gateway service for my Cosmos DB account?
  - id: Service_Delete
    intent: Delete a Cosmos DB dedicated gateway service
    question: How do I delete a dedicated gateway service?
  phrasing_ops: 3
  slug: azure-cosmos-db-sqldedicatedgateway-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Cosmos DB — 142 operation(s) for subscriptions.
  name: Azure Cosmos DB Subscriptions API
  slug: azure-cosmos-db-subscriptions-api
- baseURL: https://{databaseaccount}.documents.azure.com
  baseurl_source: declared
  description: The Azure Tables API from Azure Cosmos DB, for azure tables.
  name: Azure Cosmos DB Azure Tables API
  slug: azure-cosmos-db-azure-tables-api
- baseURL: https://{databaseaccount}.documents.azure.com
  baseurl_source: declared
  description: Document collections (containers)
  name: Azure Cosmos DB Collections API
  slug: azure-cosmos-db-collections-api
- baseURL: https://{databaseaccount}.documents.azure.com
  baseurl_source: declared
  description: Database resources
  name: Azure Cosmos DB Databases API
  slug: azure-cosmos-db-databases-api
- baseURL: https://{databaseaccount}.documents.azure.com
  baseurl_source: declared
  description: Document items
  name: Azure Cosmos DB Documents API
  slug: azure-cosmos-db-documents-api
- baseURL: https://{databaseaccount}.documents.azure.com
  baseurl_source: declared
  description: Throughput offers
  name: Azure Cosmos DB Offers API
  slug: azure-cosmos-db-offers-api
- baseURL: https://{databaseaccount}.documents.azure.com
  baseurl_source: declared
  description: Permissions
  name: Azure Cosmos DB Permissions API
  slug: azure-cosmos-db-permissions-api
- baseURL: https://{databaseaccount}.documents.azure.com
  baseurl_source: declared
  description: Stored procedures
  name: Azure Cosmos DB Stored Procedures API
  slug: azure-cosmos-db-stored-procedures-api
- baseURL: https://{databaseaccount}.documents.azure.com
  baseurl_source: declared
  description: The Tables API from Azure Cosmos DB, for tables.
  name: Azure Cosmos DB Tables API
  slug: azure-cosmos-db-tables-api
- baseURL: https://{databaseaccount}.documents.azure.com
  baseurl_source: declared
  description: The Tables('{table}') API from Azure Cosmos DB, for tables('{table}').
  name: Azure Cosmos DB Tables('{table}') API
  slug: azure-cosmos-db-tables-table-api
- baseURL: https://{databaseaccount}.documents.azure.com
  baseurl_source: declared
  description: Triggers
  name: Azure Cosmos DB Triggers API
  slug: azure-cosmos-db-triggers-api
- baseURL: https://{databaseaccount}.documents.azure.com
  baseurl_source: declared
  description: UDFs
  name: Azure Cosmos DB User Defined Functions API
  slug: azure-cosmos-db-user-defined-functions-api
- baseURL: https://{databaseaccount}.documents.azure.com
  baseurl_source: declared
  description: Users
  name: Azure Cosmos DB Users API
  slug: azure-cosmos-db-users-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Azure Cosmos DB, for private endpoint connections.
  name: Azure Cosmos DB Private Endpoint Connections API
  phrasing_intents:
  - id: PrivateEndpointConnections_ListByDatabaseAccount
    intent: List private endpoint connections on a Cosmos DB account
    question: Which private endpoints are connected to my Cosmos DB account?
  - id: PrivateEndpointConnections_Get
    intent: Get a private endpoint connection
    question: What is the approval state of one private endpoint connection?
  - id: PrivateEndpointConnections_CreateOrUpdate
    intent: Approve or reject a private endpoint connection
    question: How do I approve a pending private endpoint connection?
  - id: PrivateEndpointConnections_Delete
    intent: Delete a private endpoint connection
    question: Can I remove a private endpoint connection from my account?
  phrasing_ops: 4
  slug: azure-cosmos-db-private-endpoint-connections-api
artifact_total: 67
collections:
- collection_type: open
  name: Azure Cosmos DB Data Plane REST Collections API
  slug: open-azure-cosmos-db-collections-api
- collection_type: open
  name: Azure Cosmos DB Data Plane REST Collections Databases API
  slug: open-azure-cosmos-db-databases-api
- collection_type: open
  name: Azure Cosmos DB Data Plane REST Collections Documents API
  slug: open-azure-cosmos-db-documents-api
- collection_type: open
  name: Azure Cosmos DB Data Plane REST Collections Offers API
  slug: open-azure-cosmos-db-offers-api
- collection_type: open
  name: Azure Cosmos DB Data Plane REST Collections Permissions API
  slug: open-azure-cosmos-db-permissions-api
- collection_type: open
  name: Azure Cosmos DB Data Plane REST Collections Stored Procedures API
  slug: open-azure-cosmos-db-stored-procedures-api
- collection_type: open
  name: Azure Cosmos DB Data Plane REST Collections Triggers API
  slug: open-azure-cosmos-db-triggers-api
- collection_type: open
  name: Azure Cosmos DB Data Plane REST Collections User Defined Functions API
  slug: open-azure-cosmos-db-user-defined-functions-api
- collection_type: open
  name: Azure Cosmos DB Data Plane REST Collections Users API
  slug: open-azure-cosmos-db-users-api
- collection_type: open
  name: Azure Cosmos DB Data Plane REST API
  slug: open-azure-cosmos-db
common:
- group: commercial
  href: https://artifacts.apis.io/azure-cosmos-db/finops/azure-cosmos-db-finops.yml
  title: ''
  type: FinOps
  url: finops/azure-cosmos-db-finops.yml
- group: other
  href: https://artifacts.apis.io/azure-cosmos-db/overlays/azure-cosmos-db-datatransfer-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/azure-cosmos-db-datatransfer-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/azure-cosmos-db/capabilities/azure-cosmos-db-capability-edges.yml
  title: Azure Cosmos DB Business Capability Map
  type: X-CapabilityMap
  url: capabilities/azure-cosmos-db-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/azure-cosmos-db/rate-limits/azure-cosmos-db-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/azure-cosmos-db-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/azure-cosmos-db/plans/azure-cosmos-db-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azure-cosmos-db-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/azure-cosmos-db/rules/azure-cosmos-db-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-cosmos-db-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-cosmos-db/json-ld/azure-cosmos-db-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azure-cosmos-db-context.jsonld
- group: design
  href: https://artifacts.apis.io/azure-cosmos-db/vocabulary/azure-cosmos-db-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azure-cosmos-db-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/azure-cosmos-db/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/azure-cosmos-db/data-model/azure-cosmos-db-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azure-cosmos-db-data-model.yml
- group: build
  href: https://artifacts.apis.io/azure-cosmos-db/cli/azure-cosmos-db-cli.yml
  title: ''
  type: CLI
  url: cli/azure-cosmos-db-cli.yml
- group: operate
  href: https://artifacts.apis.io/azure-cosmos-db/changelog/azure-cosmos-db-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/azure-cosmos-db-changelog.yml
- group: design
  href: https://artifacts.apis.io/azure-cosmos-db/conventions/azure-cosmos-db-conventions.yml
  title: ''
  type: Conventions
  url: conventions/azure-cosmos-db-conventions.yml
- group: start
  href: https://artifacts.apis.io/azure-cosmos-db/sandbox/azure-cosmos-db-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/azure-cosmos-db-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/azure-cosmos-db/lifecycle/azure-cosmos-db-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/azure-cosmos-db-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
- group: design
  href: https://artifacts.apis.io/azure-cosmos-db/lifecycle/azure-cosmos-db-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/azure-cosmos-db-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/azure-cosmos-db/errors/azure-cosmos-db-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/azure-cosmos-db-problem-types.yml
- group: design
  href: https://artifacts.apis.io/azure-cosmos-db/conformance/azure-cosmos-db-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azure-cosmos-db-conformance.yml
- group: agent
  href: https://artifacts.apis.io/azure-cosmos-db/llms/azure-cosmos-db-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/azure-cosmos-db-llms.txt
- group: build
  href: https://artifacts.apis.io/azure-cosmos-db/mcp/azure-cosmos-db-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/azure-cosmos-db-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/azure-cosmos-db/mcp/azure-cosmos-db-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/azure-cosmos-db-mcp.yml
- group: auth
  href: https://artifacts.apis.io/azure-cosmos-db/well-known/azure-cosmos-db-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/azure-cosmos-db-www-security.txt
- group: agent
  href: https://artifacts.apis.io/azure-cosmos-db/well-known/azure-cosmos-db-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/azure-cosmos-db-well-known.yml
- group: other
  href: https://artifacts.apis.io/azure-cosmos-db/hosts/azure-cosmos-db-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/azure-cosmos-db-hosts.yml
- group: build
  href: https://artifacts.apis.io/azure-cosmos-db/integrations/azure-cosmos-db-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/azure-cosmos-db-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/azure-cosmos-db/vendors/azure-cosmos-db-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/azure-cosmos-db-vendors.yml
- group: build
  href: https://artifacts.apis.io/azure-cosmos-db/packages/azure-cosmos-db-packages.yml
  title: ''
  type: SDKs
  url: packages/azure-cosmos-db-packages.yml
- group: build
  href: https://artifacts.apis.io/azure-cosmos-db/packages/azure-cosmos-db-packages.yml
  title: ''
  type: Packages
  url: packages/azure-cosmos-db-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/cosmos-db/nosql/quickstart-portal
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/rest/api/cosmos-db/
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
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
  url: https://azure.microsoft.com/en-us/support/
- group: agent
  href: https://artifacts.apis.io/azure-cosmos-db/agentic-access/azure-cosmos-db-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/azure-cosmos-db-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/azure-cosmos-db/security/azure-cosmos-db-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/azure-cosmos-db-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/azure-cosmos-db/security/azure-cosmos-db-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azure-cosmos-db-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/azure-cosmos-db/authentication/azure-cosmos-db-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azure-cosmos-db-authentication.yml
- group: auth
  href: https://artifacts.apis.io/azure-cosmos-db/scopes/azure-cosmos-db-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/azure-cosmos-db-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AzureCosmosDB
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/azure-cosmos-db
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/cosmos-db/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/cosmos-db/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/cosmos-db/
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free/cosmos-db/
- group: company
  title: ''
  type: Blog
  url: https://devblogs.microsoft.com/cosmosdb/
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/feed/atom/
- group: commercial
  href: https://artifacts.apis.io/azure-cosmos-db/terms/azure-cosmos-db-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/azure-cosmos-db-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/azure-cosmos-db/privacy/azure-cosmos-db-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/azure-cosmos-db-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/azure-cosmos-db/eligibility/azure-cosmos-db-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/azure-cosmos-db-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/azure-cosmos-db/ai-preferences/azure-cosmos-db-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/azure-cosmos-db-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/azure-cosmos-db/data-license/azure-cosmos-db-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/azure-cosmos-db-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/azurecosmosdb/cosmosdb-agent-kit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/azurecosmosdb/cosmosdb-claude-code-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/azurecosmosdb/gallery
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/azurecosmosdb/spring-ai
created: '2026-05-11'
description: Azure Cosmos DB is a fully managed, globally distributed, multi-model NoSQL and relational database service from Microsoft Azure that supports document, key-value, graph, column-family, and vector data models with turnkey global distribution, elastic scale, and SLA-backed latency, throughput, consistency, and availability. The Cosmos DB REST API exposes CRUD and query operations on databases, containers, items, stored procedures, triggers, and user-defined functions using master-key or resource-token authentication, alongside the Cosmos DB Resource Provider (Azure Resource Manager) using Microsoft Entra ID OAuth 2.0.
finops:
- has_sources: true
  method: derived
  name: Azure Cosmos DB Finops
  primary_unit: ''
  service_category: ''
  slug: azure-cosmos-db-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/azure-cosmos-db.png
json_schemas:
- name: CassandraKeyspaceGetResults
  property_count: 4
  slug: azure-cosmos-db-cassandra-keyspace-get-results
- name: ClusterResource
  property_count: 4
  slug: azure-cosmos-db-cluster-resource
- name: DatabaseAccountGetResults
  property_count: 5
  slug: azure-cosmos-db-database-account-get-results
- name: FleetListResult
  property_count: 2
  slug: azure-cosmos-db-fleet-list-result
- name: MongoDBCollectionGetResults
  property_count: 4
  slug: azure-cosmos-db-mongo-dbcollection-get-results
- name: NotebookWorkspaceConnectionInfoResult
  property_count: 2
  slug: azure-cosmos-db-notebook-workspace-connection-info-result
- name: NotebookWorkspaceCreateUpdateParameters
  property_count: 3
  slug: azure-cosmos-db-notebook-workspace-create-update-parameters
- name: NotebookWorkspaceListResult
  property_count: 2
  slug: azure-cosmos-db-notebook-workspace-list-result
- name: NotebookWorkspace
  property_count: 1
  slug: azure-cosmos-db-notebook-workspace
- name: OperationListResult
  property_count: 2
  slug: azure-cosmos-db-operation-list-result
- name: PrivateEndpointConnectionListResult
  property_count: 2
  slug: azure-cosmos-db-private-endpoint-connection-list-result
- name: PrivateEndpointConnection
  property_count: 1
  slug: azure-cosmos-db-private-endpoint-connection
- name: PrivateLinkResourceListResult
  property_count: 2
  slug: azure-cosmos-db-private-link-resource-list-result
- name: PrivateLinkResource
  property_count: 1
  slug: azure-cosmos-db-private-link-resource
- name: ServiceResourceCreateUpdateParameters
  property_count: 1
  slug: azure-cosmos-db-service-resource-create-update-parameters
- name: ServiceResource
  property_count: 1
  slug: azure-cosmos-db-service-resource
- name: SqlStoredProcedureGetResults
  property_count: 4
  slug: azure-cosmos-db-sql-stored-procedure-get-results
- name: SqlUserDefinedFunctionGetResults
  property_count: 4
  slug: azure-cosmos-db-sql-user-defined-function-get-results
- name: ThroughputSettingsGetResults
  property_count: 4
  slug: azure-cosmos-db-throughput-settings-get-results
jsonld:
- class_count: 120
  name: Azure Cosmos Db Context
  property_count: 224
  slug: azure-cosmos-db-context
layout: provider
mcp_servers:
- description: MCP server requiring OAuth; 7 tools listed.
  name: Azure MCP Server - Azure Cosmos DB tools
  slug: azure-mcp-server---azure-cosmos-db-tools
modified: '2026-12-24'
name: Azure Cosmos DB
nav: Providers
network: true
overview: 'Azure Cosmos DB publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Data Transfer API, Fleets API, Graph API Compute API, and 21 more. Tagged areas include Database, NoSQL, Document Database, Vector Search, and Globally Distributed.


  The Azure Cosmos DB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Cosmos DB''s developer surface includes CLI, changelog, sandbox, getting-started guide, API reference, developer portal, support, and 52 more developer resources.'
plans:
- name: Azure Cosmos DB Plans Pricing
  plan_count: 1
  slug: azure-cosmos-db-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: Azure Cosmos DB Rate Limits
  slug: azure-cosmos-db-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Azure Cosmos DB API Rules
  rule_count: 65
  severity_counts:
    error: 36
    hint: 0
    info: 7
    warn: 22
  slug: azure-cosmos-db-rules
scopes:
- name: Azure Cosmos DB Scopes
  scope_count: 2
  slug: azure-cosmos-db-scopes
  summary_line: 2 scopes · clientCredentials/implicit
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
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 65.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.63
  coverage:
    artifact_dirs: 49
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 60.2
    developer_ergonomics: 80.8
    discoverability: 75.0
    operational_transparency: 78.6
  previous_composite: 70.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 87.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: derived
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
    score: 22.2
screenshot: https://apis.io/screenshots/azure-cosmos-db/azure-cosmos-db-2026-06-20T172847.png
security:
- kind: authentication
  name: Azure Cosmos DB Authentication
  slug: azure-cosmos-db-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Azure Cosmos DB Domain Security
  slug: azure-cosmos-db-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Cosmos DB Vulnerability Disclosure
  slug: azure-cosmos-db-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: azure-cosmos-db-item-crud
  slug: azure-cosmos-db-item-crud
  url: https://artifacts.apis.io/azure-cosmos-db/skills/azure-cosmos-db-item-crud.md
- name: azure-cosmos-db-provision-account
  slug: azure-cosmos-db-provision-account
  url: https://artifacts.apis.io/azure-cosmos-db/skills/azure-cosmos-db-provision-account.md
- name: azure-cosmos-db-table-entities
  slug: azure-cosmos-db-table-entities
  url: https://artifacts.apis.io/azure-cosmos-db/skills/azure-cosmos-db-table-entities.md
slug: azure-cosmos-db
tags:
- Database
- NoSQL
- Document Database
- Vector Search
- Globally Distributed
- Cloud
- Microsoft Azure
website: https://azure.microsoft.com/en-us/products/cosmos-db/
---
