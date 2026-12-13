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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: derived
    markdown_negotiation: na
    mcp_server: templated
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 50
  human_in_the_loop: 1
  name: Azure AI Search Agentic Access
  operation_count: 91
  slug: azure-ai-search-agentic-access
  summary_line: 91 operations · 50 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Indexes API from Azure AI Search — 2 operation(s) for indexes.
  name: Azure AI Search Indexes API
  phrasing_intents:
  - id: Indexes_List
    intent: List search indexes
    question: Which search indexes exist on my Azure AI Search service?
  - id: Indexes_Create
    intent: Create a search index
    question: How do I create a new search index with fields and scoring profiles?
  phrasing_ops: 2
  slug: azure-ai-search-indexes-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Aliases('{aliasName}') API from Azure AI Search — 1 operation(s) for aliases('{aliasname}').
  name: Azure AI Search Aliases('{alias Name}') API
  phrasing_intents:
  - id: Aliases_Get
    intent: Get a search alias definition
    question: What indexes does a given search alias point to?
  - id: Aliases_CreateOrUpdate
    intent: Create or update a search alias
    question: How do I point an alias at a new index?
  - id: Aliases_Delete
    intent: Delete a search alias
    question: Can I delete a search alias without losing the index it points to?
  phrasing_ops: 3
  slug: azure-ai-search-aliases-aliasname-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Aliases API from Azure AI Search — 1 operation(s) for aliases.
  name: Azure AI Search Aliases API
  phrasing_intents:
  - id: Aliases_List
    intent: List search aliases
    question: Which aliases point to my indexes?
  - id: Aliases_Create
    intent: Create a search alias
    question: How do I point an alias at an index?
  phrasing_ops: 2
  slug: azure-ai-search-aliases-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Datasources('{dataSourceName}') API from Azure AI Search — 1 operation(s) for datasources('{datasourcename}').
  name: Azure AI Search Datasources('{data Source Name}') API
  phrasing_intents:
  - id: DataSources_Get
    intent: Get a data source definition
    question: How do I see the definition of a data source in Azure AI Search?
  - id: DataSources_CreateOrUpdate
    intent: Create or update a data source
    question: How do I connect a database to my search index as a data source?
  - id: DataSources_Delete
    intent: Delete a data source
    question: How do I remove a data source from my search service?
  phrasing_ops: 3
  slug: azure-ai-search-datasources-datasourcename-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Indexers API from Azure AI Search — 1 operation(s) for indexers.
  name: Azure AI Search Indexers API
  phrasing_intents:
  - id: Indexers_List
    intent: List indexers
    question: Which indexers exist on my search service?
  - id: Indexers_Create
    intent: Create an indexer
    question: How do I create an indexer that pulls data from a data source into an index?
  phrasing_ops: 2
  slug: azure-ai-search-indexers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Indexers('{indexerName}') API from Azure AI Search — 5 operation(s) for indexers('{indexername}').
  name: Azure AI Search Indexers('{indexer Name}') API
  phrasing_intents:
  - id: Indexers_Get
    intent: Get an indexer definition
    question: How do I see the configuration of an indexer?
  - id: Indexers_CreateOrUpdate
    intent: Create or update an indexer
    question: How do I create an indexer that pulls from a data source and pushes to an index?
  - id: Indexers_Delete
    intent: Delete an indexer
    question: How do I remove an indexer I no longer need?
  - id: Indexers_Reset
    intent: Reset an indexer's change tracking
    question: How do I make an indexer re-index everything from the start?
  - id: Indexers_Resync
    intent: Resync an indexer from its data source
    question: How do I re-run an indexer on only some changed data?
  - id: Indexers_Run
    intent: Run an indexer on demand
    question: How do I trigger an indexer to run immediately instead of waiting for its schedule?
  - id: Indexers_GetStatus
    intent: Get an indexer's status and history
    question: What is the current status of an indexer and when did it last run?
  phrasing_ops: 7
  slug: azure-ai-search-indexers-indexername-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Indexes('{indexName}') API from Azure AI Search — 12 operation(s) for indexes('{indexname}').
  name: Azure AI Search Indexes('{index Name}') API
  phrasing_intents:
  - id: Indexes_Get
    intent: Get a search index definition
    question: What fields and scoring profiles does a search index have?
  - id: Indexes_CreateOrUpdate
    intent: Create or update a search index
    question: How do I create an index for full-text and semantic search?
  - id: Indexes_Delete
    intent: Delete a search index
    question: How do I delete a search index and its documents?
  - id: Documents_SearchGet
    intent: Search documents in an index
    question: How do I search an index for documents matching a query?
  - id: Documents_Count
    intent: Count documents in an index
    question: How many documents are in a search index?
  - id: Documents_AutocompleteGet
    intent: Autocomplete a search term
    question: How do I autocomplete a partial search term?
  - id: Documents_Index
    intent: Index documents in a batch
    question: How do I add or update many documents in an index at once?
  - id: Documents_AutocompletePost
    intent: Autocomplete a search term with a POST body
    question: Can I POST an autocomplete request with a suggester name in the body?
  phrasing_ops: 14
  slug: azure-ai-search-indexes-indexname-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Indexstats API from Azure AI Search — 1 operation(s) for indexstats.
  name: Azure AI Search Indexstats API
  phrasing_intents:
  - id: GetIndexStatsSummary
    intent: Get a summary of index statistics
    question: What are the total document counts across all indexes in my search service?
  phrasing_ops: 1
  slug: azure-ai-search-indexstats-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Knowledgebases('{knowledgeBaseName}') API from Azure AI Search — 2 operation(s) for knowledgebases('{knowledgebasename}').
  name: Azure AI Search Knowledgebases('{knowledge Base Name}') API
  phrasing_intents:
  - id: KnowledgeBases_Get
    intent: Get a knowledge base definition
    question: What sources and models does a knowledge base use?
  - id: KnowledgeBases_CreateOrUpdate
    intent: Create or update a knowledge base
    question: How do I create a knowledge base from my data sources?
  - id: KnowledgeBases_Delete
    intent: Delete a knowledge base
    question: How do I delete a knowledge base?
  - id: KnowledgeRetrieval_Retrieve
    intent: Retrieve data from a knowledge base
    question: How do I retrieve relevant data from a knowledge base?
  phrasing_ops: 4
  slug: azure-ai-search-knowledgebases-knowledgebasename-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Knowledgesources API from Azure AI Search — 1 operation(s) for knowledgesources.
  name: Azure AI Search Knowledgesources API
  phrasing_intents:
  - id: KnowledgeSources_List
    intent: List knowledge sources
    question: Which knowledge sources are available in my search service?
  - id: KnowledgeSources_Create
    intent: Create a knowledge source
    question: How do I add a new knowledge source to my search service?
  phrasing_ops: 2
  slug: azure-ai-search-knowledgesources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Knowledgesources('{sourceName}') API from Azure AI Search — 4 operation(s) for knowledgesources('{sourcename}').
  name: Azure AI Search Knowledgesources('{source Name}') API
  phrasing_intents:
  - id: KnowledgeSources_Get
    intent: Get a knowledge source
    question: What kind of knowledge source is defined for a given source name?
  - id: KnowledgeSources_CreateOrUpdate
    intent: Create or update a knowledge source
    question: How do I create a new knowledge source in Azure AI Search?
  - id: KnowledgeSources_Delete
    intent: Delete a knowledge source
    question: How do I remove a knowledge source from my search service?
  - id: KnowledgeSources_ListFiles
    intent: List files in a File knowledge source
    question: Which files are in a File knowledge source?
  - id: KnowledgeSources_UploadFileMultipart
    intent: Upload a file to a File knowledge source
    question: How do I upload a document so it gets indexed in a File knowledge source?
  - id: KnowledgeSources_UpdateFile
    intent: Replace the content of a file in a File knowledge source
    question: How do I re-index an existing file by replacing its content?
  - id: KnowledgeSources_DeleteFile
    intent: Delete a file from a File knowledge source
    question: How do I remove a file from a File knowledge source and its index?
  - id: KnowledgeSources_GetStatus
    intent: Get the status of a knowledge source
    question: Is my knowledge source ready to use?
  phrasing_ops: 8
  slug: azure-ai-search-knowledgesources-sourcename-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterConfigurations API from Azure AI Search — 3 operation(s) for networksecurityperimeterconfigurations.
  name: Azure AI Search Network Security Perimeter Configurations API
  phrasing_intents:
  - id: NetworkSecurityPerimeterConfigurations_ListByService
    intent: List network security perimeter configs
    question: Which network security perimeter configurations are set on my Azure AI Search service?
  - id: NetworkSecurityPerimeterConfigurations_Get
    intent: Get a network security perimeter config
    question: What are the settings of one network security perimeter configuration?
  - id: NetworkSecurityPerimeterConfigurations_Reconcile
    intent: Reconcile a network security perimeter config
    question: How do I force Azure AI Search to resync its network security perimeter config?
  phrasing_ops: 3
  slug: azure-ai-search-networksecurityperimeterconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure AI Search — 1 operation(s) for operations.
  name: Azure AI Search Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List Azure AI Search provider operations
    question: Which REST API operations does the Microsoft.Search resource provider support?
  phrasing_ops: 1
  slug: azure-ai-search-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResources API from Azure AI Search — 1 operation(s) for privatelinkresources.
  name: Azure AI Search Private Link Resources API
  phrasing_intents:
  - id: PrivateLinkResources_ListSupported
    intent: List private link resource types for a search service
    question: Which private link resource types does my Azure AI Search service support?
  phrasing_ops: 1
  slug: azure-ai-search-privatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The QueryKeys API from Azure AI Search — 3 operation(s) for querykeys.
  name: Azure AI Search Query Keys API
  phrasing_intents:
  - id: QueryKeys_Create
    intent: Create a query key for a search service
    question: How do I generate a new query key for my Azure AI Search service?
  - id: QueryKeys_Delete
    intent: Delete a query key
    question: How do I revoke a leaked query key?
  - id: QueryKeys_ListBySearchService
    intent: List query keys for a search service
    question: Which query keys exist on my search service?
  phrasing_ops: 3
  slug: azure-ai-search-querykeys-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Services API from Azure AI Search — 5 operation(s) for services.
  name: Azure AI Search Services API
  phrasing_intents:
  - id: Services_CheckNameAvailability
    intent: Check if a search service name is available
    question: Is the search service name I want already taken?
  - id: Services_ListBySubscription
    intent: List all search services in a subscription
    question: Which Azure AI Search services exist across my whole subscription?
  - id: Services_ListByResourceGroup
    intent: List search services in a resource group
    question: What search services are in one resource group?
  - id: Services_Get
    intent: Get a search service
    question: How do I look up one search service by name?
  - id: Services_CreateOrUpdate
    intent: Create or replace a search service
    question: How do I create a new Azure AI Search service?
  - id: Services_Update
    intent: Patch an existing search service
    question: Can I change just the SKU of a search service I already have?
  - id: Services_Delete
    intent: Delete a search service
    question: How do I delete an Azure AI Search service?
  - id: Services_Upgrade
    intent: Upgrade a search service to the latest version
    question: How do I upgrade my search service to the latest version?
  phrasing_ops: 8
  slug: azure-ai-search-services-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Servicestats API from Azure AI Search — 1 operation(s) for servicestats.
  name: Azure AI Search Servicestats API
  phrasing_intents:
  - id: GetServiceStatistics
    intent: Get service-level statistics
    question: What are the service-level statistics for my search service?
  phrasing_ops: 1
  slug: azure-ai-search-servicestats-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SharedPrivateLinkResources API from Azure AI Search — 2 operation(s) for sharedprivatelinkresources.
  name: Azure AI Search Shared Private Link Resources API
  phrasing_intents:
  - id: SharedPrivateLinkResources_ListByService
    intent: List shared private link resources on a search service
    question: Which shared private link resources does my Azure AI Search service manage?
  - id: SharedPrivateLinkResources_Get
    intent: Get a shared private link resource
    question: What are the details of one shared private link resource on my search service?
  - id: SharedPrivateLinkResources_CreateOrUpdate
    intent: Create or update a shared private link resource
    question: How do I create a shared private link resource for my search service?
  - id: SharedPrivateLinkResources_Delete
    intent: Delete a shared private link resource
    question: How do I remove a shared private link resource from my search service?
  phrasing_ops: 4
  slug: azure-ai-search-sharedprivatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Skillsets API from Azure AI Search — 1 operation(s) for skillsets.
  name: Azure AI Search Skillsets API
  phrasing_intents:
  - id: Skillsets_List
    intent: List skillsets in a search service
    question: Which cognitive skillsets are defined in my search service?
  - id: Skillsets_Create
    intent: Create a skillset
    question: How do I define a skillset that extracts key phrases and detects language?
  phrasing_ops: 2
  slug: azure-ai-search-skillsets-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Skillsets('{skillsetName}') API from Azure AI Search — 1 operation(s) for skillsets('{skillsetname}').
  name: Azure AI Search Skillsets('{skillset Name}') API
  phrasing_intents:
  - id: Skillsets_Get
    intent: Get a cognitive skillset
    question: How do I see the skills and settings of one skillset?
  - id: Skillsets_CreateOrUpdate
    intent: Create or update a skillset
    question: How do I create a skillset that extracts key phrases and detects language?
  - id: Skillsets_Delete
    intent: Delete a skillset
    question: How do I remove a skillset I no longer use?
  phrasing_ops: 3
  slug: azure-ai-search-skillsets-skillsetname-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Synonymmaps API from Azure AI Search — 1 operation(s) for synonymmaps.
  name: Azure AI Search Synonymmaps API
  phrasing_intents:
  - id: SynonymMaps_List
    intent: List synonym maps
    question: Which synonym maps exist in my search service?
  - id: SynonymMaps_Create
    intent: Create a synonym map
    question: How do I define synonyms for a search index?
  phrasing_ops: 2
  slug: azure-ai-search-synonymmaps-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Synonymmaps('{synonymMapName}') API from Azure AI Search — 1 operation(s) for synonymmaps('{synonymmapname}').
  name: Azure AI Search Synonymmaps('{synonym Map Name}') API
  phrasing_intents:
  - id: SynonymMaps_Get
    intent: Get a synonym map definition
    question: How do I see the synonym rules defined in a synonym map?
  - id: SynonymMaps_CreateOrUpdate
    intent: Create or update a synonym map
    question: How do I define a new synonym map with synonym rules?
  - id: SynonymMaps_Delete
    intent: Delete a synonym map
    question: How do I remove a synonym map from my search service?
  phrasing_ops: 3
  slug: azure-ai-search-synonymmaps-synonymmapname-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Usages API from Azure AI Search — 2 operation(s) for usages.
  name: Azure AI Search Usages API
  phrasing_intents:
  - id: Usages_ListBySubscription
    intent: List AI Search quota usage across a subscription
    question: How much of my Azure AI Search quota have I used across the whole subscription?
  - id: UsageBySubscriptionSku
    intent: Get quota usage for one AI Search SKU
    question: How much of a specific search tier's quota have I used?
  phrasing_ops: 2
  slug: azure-ai-search-usages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Admin Keys API from Azure AI Search — 2 operation(s) for admin keys.
  name: Azure AI Search Admin Keys API
  phrasing_intents:
  - id: AdminKeys_Get
    intent: Get admin keys for a search service
    question: What are the primary and secondary admin keys for my Azure AI Search service?
  - id: AdminKeys_Regenerate
    intent: Regenerate an admin key
    question: How do I rotate the primary admin key of a search service?
  phrasing_ops: 2
  slug: azure-ai-search-admin-keys-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Data Sources API from Azure AI Search — 1 operation(s) for data sources.
  name: Azure AI Search Data Sources API
  phrasing_intents:
  - id: DataSources_List
    intent: List data sources
    question: Which data sources are available to my search service?
  - id: DataSources_Create
    intent: Create a data source
    question: How do I connect my Azure SQL database to a search index?
  phrasing_ops: 2
  slug: azure-ai-search-data-sources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Knowledge Bases API from Azure AI Search — 1 operation(s) for knowledge bases.
  name: Azure AI Search Knowledge Bases API
  phrasing_intents:
  - id: KnowledgeBases_List
    intent: List knowledge bases
    question: Which knowledge bases exist on my search service?
  - id: KnowledgeBases_Create
    intent: Create a knowledge base
    question: How do I create a knowledge base from my data sources?
  phrasing_ops: 2
  slug: azure-ai-search-knowledge-bases-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Azure AI Search — 2 operation(s) for private endpoint connections.
  name: Azure AI Search Private Endpoint Connections API
  phrasing_intents:
  - id: PrivateEndpointConnections_ListByService
    intent: List private endpoint connections on a search service
    question: Which private endpoint connections are attached to my Azure AI Search service?
  - id: PrivateEndpointConnections_Get
    intent: Get a private endpoint connection on a search service
    question: What is the current state of one private endpoint connection on my search service?
  - id: PrivateEndpointConnections_Update
    intent: Update a search service private endpoint connection
    question: How do I approve a private link connection to my Azure AI Search service?
  - id: PrivateEndpointConnections_Delete
    intent: Disconnect and delete a private endpoint connection
    question: How do I disconnect a private endpoint connection from my search service?
  phrasing_ops: 4
  slug: azure-ai-search-private-endpoint-connections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Azure AI Search API API from Azure AI Search, for azure ai search api.
  name: Azure AI Search Azure AI Search API
  slug: azure-ai-search-azure-ai-search-api-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure AI Search, for subscriptions.
  name: Azure AI Search Subscriptions API
  slug: azure-ai-search-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Swagger API from Azure AI Search, for swagger.
  name: Azure AI Search Swagger API
  slug: azure-ai-search-swagger-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Todoitems API from Azure AI Search, for todoitems.
  name: Azure AI Search Todoitems API
  slug: azure-ai-search-todoitems-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Weatherforecast API from Azure AI Search, for weatherforecast.
  name: Azure AI Search Weatherforecast API
  slug: azure-ai-search-weatherforecast-api
artifact_total: 96
common:
- group: other
  href: https://artifacts.apis.io/azure-ai-search/capabilities/azure-ai-search-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/azure-ai-search-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/azure-ai-search/agentic-access/azure-ai-search-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/azure-ai-search-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/azure-ai-search/rate-limits/azure-ai-search-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/azure-ai-search-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/azure-ai-search/plans/azure-ai-search-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azure-ai-search-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/azure-ai-search/cli/azure-ai-search-cli.yml
  title: ''
  type: CLI
  url: cli/azure-ai-search-cli.yml
- group: operate
  href: https://artifacts.apis.io/azure-ai-search/changelog/azure-ai-search-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/azure-ai-search-changelog.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-search/conventions/azure-ai-search-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/azure-ai-search-conventions.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-search/conventions/azure-ai-search-conventions.yml
  title: ''
  type: Conventions
  url: conventions/azure-ai-search-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/rest/api/searchservice/search-service-api-versions
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
- group: design
  href: https://artifacts.apis.io/azure-ai-search/lifecycle/azure-ai-search-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/azure-ai-search-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-search/errors/azure-ai-search-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/azure-ai-search-problem-types.yml
- group: build
  href: https://artifacts.apis.io/azure-ai-search/mcp/azure-ai-search-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/azure-ai-search-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/azure-ai-search/mcp/azure-ai-search-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/azure-ai-search-mcp.yml
- group: build
  href: https://artifacts.apis.io/azure-ai-search/packages/azure-ai-search-packages.yml
  title: ''
  type: SDKs
  url: packages/azure-ai-search-packages.yml
- group: build
  href: https://artifacts.apis.io/azure-ai-search/packages/azure-ai-search-packages.yml
  title: ''
  type: Packages
  url: packages/azure-ai-search-packages.yml
- group: auth
  href: https://artifacts.apis.io/azure-ai-search/scopes/azure-ai-search-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/azure-ai-search-scopes.yml
- group: auth
  href: https://artifacts.apis.io/azure-ai-search/well-known/azure-ai-search-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/azure-ai-search-www-security.txt
- group: agent
  href: https://artifacts.apis.io/azure-ai-search/well-known/azure-ai-search-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/azure-ai-search-well-known.yml
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.microsoft.com/privacy?icid=DSM_Footer_Company_Privacy
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/
- group: design
  href: https://artifacts.apis.io/azure-ai-search/rules/azure-ai-search-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-ai-search-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-search/json-ld/azure-ai-search-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azure-ai-search-context.jsonld
- group: design
  href: https://artifacts.apis.io/azure-ai-search/vocabulary/azure-ai-search-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azure-ai-search-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-search/data-model/azure-ai-search-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azure-ai-search-data-model.yml
- group: auth
  href: https://artifacts.apis.io/azure-ai-search/authentication/azure-ai-search-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azure-ai-search-authentication.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-search/conformance/azure-ai-search-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azure-ai-search-conformance.yml
- group: agent
  href: https://artifacts.apis.io/azure-ai-search/llms/azure-ai-search-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/azure-ai-search-llms.txt
- group: other
  href: https://artifacts.apis.io/azure-ai-search/hosts/azure-ai-search-hosts.yml
  title: ''
  type: Hosts
  url: hosts/azure-ai-search-hosts.yml
- group: other
  href: https://artifacts.apis.io/azure-ai-search/vendors/azure-ai-search-vendors.yml
  title: ''
  type: Vendors
  url: vendors/azure-ai-search-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/en-us
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: auth
  href: https://artifacts.apis.io/azure-ai-search/security/azure-ai-search-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/azure-ai-search-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/azure-ai-search/security/azure-ai-search-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azure-ai-search-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/products/ai-services/ai-search
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/search/
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/rest/api/searchservice/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/search/search-get-started-text
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/search/
coverage:
  checked: '2026-10-13'
  detail: Documentation pages exist but no machine‑readable OpenAPI or other contract was found.
  evidence:
  - status: 200
    url: https://learn.microsoft.com/en-us/rest/api/searchservice/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: Azure AI Search is a cloud-based search-as-a-service offering from Microsoft Azure, providing powerful AI-driven indexing, semantic search, and customizable relevance tuning for developers and enterprises. It enables integration of advanced search capabilities into applications, supporting full-text, vector, and hybrid search scenarios, with built-in security, scaling, and monitoring features. This service is part of Azure AI Services, delivering intelligent information retrieval across structured and unstructured data.
json_schemas:
- name: AdminKeyResult
  property_count: 2
  slug: azure-ai-search-admin-key-result
- name: AnalyzeRequest
  property_count: 6
  slug: azure-ai-search-analyze-request
- name: AutocompleteRequest
  property_count: 10
  slug: azure-ai-search-autocomplete-request
- name: CheckNameAvailabilityInput
  property_count: 2
  slug: azure-ai-search-check-name-availability-input
- name: CheckNameAvailabilityOutput
  property_count: 3
  slug: azure-ai-search-check-name-availability-output
- name: GetResponse
  property_count: 3
  slug: azure-ai-search-get-response
- name: GetSwaggerV1SwaggerJsonResponse
  property_count: 1
  slug: azure-ai-search-get-swagger-v1-swagger-json-response
- name: GetWeatherforecastResponse
  property_count: 1
  slug: azure-ai-search-get-weatherforecast-response
- name: IndexerResyncBody
  property_count: 1
  slug: azure-ai-search-indexer-resync-body
- name: KnowledgeBaseRetrievalRequest
  property_count: 9
  slug: azure-ai-search-knowledge-base-retrieval-request
- name: KnowledgeBaseRetrievalResponse
  property_count: 3
  slug: azure-ai-search-knowledge-base-retrieval-response
- name: KnowledgeBase
  property_count: 11
  slug: azure-ai-search-knowledge-base
- name: KnowledgeSourceFile
  property_count: 10
  slug: azure-ai-search-knowledge-source-file
- name: KnowledgeSource
  property_count: 5
  slug: azure-ai-search-knowledge-source
- name: KnowledgeSourceStatus
  property_count: 7
  slug: azure-ai-search-knowledge-source-status
- name: ListAliasesResult
  property_count: 2
  slug: azure-ai-search-list-aliases-result
- name: ListDataSourcesResult
  property_count: 2
  slug: azure-ai-search-list-data-sources-result
- name: ListIndexStatsSummary
  property_count: 2
  slug: azure-ai-search-list-index-stats-summary
- name: ListIndexersResult
  property_count: 2
  slug: azure-ai-search-list-indexers-result
- name: ListIndexesResult
  property_count: 2
  slug: azure-ai-search-list-indexes-result
- name: ListKnowledgeBasesResult
  property_count: 2
  slug: azure-ai-search-list-knowledge-bases-result
- name: ListKnowledgeSourceFilesResult
  property_count: 2
  slug: azure-ai-search-list-knowledge-source-files-result
- name: ListKnowledgeSourcesResult
  property_count: 2
  slug: azure-ai-search-list-knowledge-sources-result
- name: ListQueryKeysResult
  property_count: 2
  slug: azure-ai-search-list-query-keys-result
- name: ListSkillsetsResult
  property_count: 2
  slug: azure-ai-search-list-skillsets-result
- name: ListSynonymMapsResult
  property_count: 2
  slug: azure-ai-search-list-synonym-maps-result
- name: NetworkSecurityPerimeterConfigurationListResult
  property_count: 2
  slug: azure-ai-search-network-security-perimeter-configuration-list-result
- name: NetworkSecurityPerimeterConfiguration
  property_count: 5
  slug: azure-ai-search-network-security-perimeter-configuration
- name: OperationListResult
  property_count: 2
  slug: azure-ai-search-operation-list-result
- name: PatchTodoitemsIdRequest
  property_count: 1
  slug: azure-ai-search-patch-todoitems-id-request
- name: PostTodoitemsRequest
  property_count: 1
  slug: azure-ai-search-post-todoitems-request
- name: PrivateEndpointConnectionListResult
  property_count: 2
  slug: azure-ai-search-private-endpoint-connection-list-result
- name: PrivateEndpointConnection
  property_count: 5
  slug: azure-ai-search-private-endpoint-connection
- name: PrivateLinkResourcesResult
  property_count: 2
  slug: azure-ai-search-private-link-resources-result
- name: PutTodoitemsIdRequest
  property_count: 1
  slug: azure-ai-search-put-todoitems-id-request
- name: QueryKey
  property_count: 2
  slug: azure-ai-search-query-key
- name: QuotaUsageResult
  property_count: 5
  slug: azure-ai-search-quota-usage-result
- name: QuotaUsagesListResult
  property_count: 2
  slug: azure-ai-search-quota-usages-list-result
- name: SearchAlias
  property_count: 3
  slug: azure-ai-search-search-alias
- name: SearchDocumentsResult
  property_count: 9
  slug: azure-ai-search-search-documents-result
- name: SearchIndex
  property_count: 19
  slug: azure-ai-search-search-index
- name: SearchIndexerDataSource
  property_count: 11
  slug: azure-ai-search-search-indexer-data-source
- name: SearchIndexer
  property_count: 12
  slug: azure-ai-search-search-indexer
- name: SearchIndexerSkillset
  property_count: 8
  slug: azure-ai-search-search-indexer-skillset
- name: SearchIndexerStatus
  property_count: 6
  slug: azure-ai-search-search-indexer-status
- name: SearchRequest
  property_count: 29
  slug: azure-ai-search-search-request
- name: SearchServiceListResult
  property_count: 2
  slug: azure-ai-search-search-service-list-result
- name: SearchService
  property_count: 9
  slug: azure-ai-search-search-service
- name: SearchServiceStatistics
  property_count: 3
  slug: azure-ai-search-search-service-statistics
- name: SearchServiceUpdate
  property_count: 9
  slug: azure-ai-search-search-service-update
- name: SharedPrivateLinkResourceListResult
  property_count: 2
  slug: azure-ai-search-shared-private-link-resource-list-result
- name: SharedPrivateLinkResource
  property_count: 5
  slug: azure-ai-search-shared-private-link-resource
- name: SuggestRequest
  property_count: 11
  slug: azure-ai-search-suggest-request
- name: SynonymMap
  property_count: 5
  slug: azure-ai-search-synonym-map
jsonld:
- class_count: 9
  name: Azure Ai Search Context
  property_count: 3
  slug: azure-ai-search-context
layout: provider
mcp_servers:
- description: Remote MCP server at <search-service-name>.search.windows.net requiring an API key.
  name: Azure AI Search MCP
  slug: azure-ai-search-mcp
modified: '2026-11-12'
name: Azure AI Search
nav: Providers
network: true
overview: 'Azure AI Search publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Indexes API, Aliases(''{alias Name}'') API, Aliases API, and 29 more. Tagged areas include Artificial Intelligence, Search, Microsoft Azure, Cloud, and Services.


  The Azure AI Search catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure AI Search''s developer surface includes CLI, changelog, support, engineering blog, authentication, documentation, API reference, and 35 more developer resources.'
plans:
- name: Azure AI Search Plans Pricing
  plan_count: 7
  slug: azure-ai-search-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 15
  name: Azure AI Search Rate Limits
  slug: azure-ai-search-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Azure AI Search API Rules
  rule_count: 59
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 6
  slug: azure-ai-search-rules
scopes:
- name: Azure AI Search Scopes
  scope_count: 2
  slug: azure-ai-search-scopes
  summary_line: 2 scopes · implicit
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.78
      facet: regulatory
      mean: 15.1
      score: 33.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 56.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.55
  coverage:
    artifact_dirs: 31
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 51.4
    developer_ergonomics: 72.1
    discoverability: 75.0
    operational_transparency: 78.6
  previous_composite: 61.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 45.5
      derived: 6
      marker_coverage: 18.2
      total: 33
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/azure-ai-search/azure-ai-search-2026-11-03T121500.png
security:
- kind: authentication
  name: Azure AI Search Authentication
  slug: azure-ai-search-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Azure AI Search Domain Security
  slug: azure-ai-search-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure AI Search Vulnerability Disclosure
  slug: azure-ai-search-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: azure-ai-search
tags:
- Artificial Intelligence
- Search
- Microsoft Azure
- Cloud
- Services
website: https://azure.microsoft.com/products/ai-services/ai-search
---
