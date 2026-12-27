---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 452
  human_in_the_loop: 13
  name: Coveo Agentic Access
  operation_count: 1009
  slug: coveo-agentic-access
  summary_line: 1009 operations · 452 acting · 13 human-in-the-loop
api_count: 31
apis:
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Activities API from Coveo — 7 operation(s) for activities.
  name: Coveo Activities API
  phrasing_intents:
  - id: getAllPublicActivitiesForOrganization
    intent: List public activities in an organization
    question: How do I see the public search and usage activities across my organization?
  - id: getLatestActivitiesForOrganization
    intent: Get the latest activities for a resource
    question: What were the most recent activities on a specific document or folder?
  - id: getPublicActivitiesFacetsForOrganization
    intent: List public activity facets
    question: Which activity facets are available for my organization?
  - id: getActivityById
    intent: Show one organization activity
    question: How do I look up a single activity by its ID?
  - id: getActivityResourceTypes
    intent: List resource types for activities
    question: What resource types can I filter activities by?
  - id: getResourceTypesAndCorrespondingOperations
    intent: List resource types and their operations
    question: Which operations can I filter activities by for each resource type?
  - id: getNonInternalActivityOperationTypes
    intent: List operation types for activities
    question: Which operation types can I filter activities by?
  phrasing_ops: 7
  slug: coveo-activities-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  description: The Administration API - Version 15 API from Coveo — 2 operation(s) for administration api - version 15.
  name: Coveo Administration API - Version 15 API
  phrasing_intents:
  - id: get__v15_admin_account
    intent: Get the account settings
    question: What are the current account settings for my organization?
  - id: put__v15_admin_account
    intent: Edit the account settings
    question: How do I change the internal event IPs on my account?
  - id: get__v15_admin_account_strictValidationTest
    intent: Test strict validation example values
    question: Which example values would be rejected by strict field validation?
  phrasing_ops: 3
  slug: coveo-administration-api-version-15-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Advanced Model Configurations API from Coveo — 2 operation(s) for advanced model configurations.
  name: Coveo Advanced Model Configurations API
  phrasing_intents:
  - id: download
    intent: Download a model configuration file
    question: How do I download the advanced configuration file for a machine learning model?
  - id: upload
    intent: Upload a model configuration file
    question: How do I upload an advanced configuration file to a machine learning model?
  - id: deleteFile
    intent: Delete a model configuration file
    question: How do I delete an advanced configuration file from a machine learning model?
  - id: getAllConfigFilesStatus
    intent: List a model's advanced config files
    question: Which advanced configuration files have been uploaded for a machine learning model?
  phrasing_ops: 4
  slug: coveo-advanced-model-configurations-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Agent Configuration API API from Coveo — 2 operation(s) for agent configuration api.
  name: Coveo Agent Configuration API
  phrasing_intents:
  - id: getByPage
    intent: List generative AI agents
    question: Which generative AI agents are configured in my organization?
  - id: create
    intent: Create a generative AI agent
    question: How do I create a generative AI agent that answers questions over my knowledge base?
  - id: get
    intent: Get a generative AI agent
    question: What retrieval model and answer model does a specific AI agent use?
  - id: delete
    intent: Delete a generative AI agent
    question: How do I delete a generative AI agent?
  - id: update
    intent: Update a generative AI agent
    question: Can I rename an existing generative AI agent?
  phrasing_ops: 5
  slug: coveo-agent-configuration-api-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Agent Orchestration API API from Coveo — 2 operation(s) for agent orchestration api.
  name: Coveo Agent Orchestration API
  phrasing_intents:
  - id: followUp
    intent: Answer a follow-up question in a conversation
    question: How does an agent answer a follow-up question in a conversation?
  - id: answer
    intent: Answer a user question with an agent
    question: How do I get an agent to answer a user's question?
  phrasing_ops: 2
  slug: coveo-agent-orchestration-api-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Analysis V3 API from Coveo — 2 operation(s) for analysis v3.
  name: Coveo Analysis V3 API
  phrasing_intents:
  - id: parseExpressionToStructured
    intent: Convert a query to a structured expression
    question: How do I turn a Coveo query into a structured expression?
  - id: replay
    intent: Replay a query with inspection details
    question: Can I replay a search request that was already run to see its inspection details?
  phrasing_ops: 2
  slug: coveo-analysis-v3-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  description: The Analytics API - Version 14 API from Coveo — 7 operation(s) for analytics api - version 14.
  name: Coveo Analytics API - Version 14 API
  phrasing_intents:
  - id: post__v14_analytics_click
    intent: Log a click on a search result
    question: How do I record that a user clicked a document in search results?
  - id: post__v14_analytics_custom
    intent: Log a custom analytics event
    question: How do I send a custom event with a value and type?
  - id: post__v14_analytics_search
    intent: Log a search event
    question: How do I record a user's search query and results?
  - id: post__v14_analytics_searches
    intent: Log several search events at once
    question: Can I send multiple search events in one request?
  - id: get__v14_analytics_monitoring_health
    intent: Check the analytics service health
    question: Is the analytics service up and running?
  - id: get__v14_analytics_status
    intent: Get the analytics service status
    question: What is the current status of the analytics service?
  - id: get__v14_analytics_visit
    intent: Get the current user visit
    question: What visit information does the analytics service have for this user?
  - id: delete__v14_analytics_visit
    intent: Clear analytics visit cookies
    question: How do I clear the analytics visit cookies?
  phrasing_ops: 8
  slug: coveo-analytics-api-version-14-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  conformant_ops: 0
  description: The Analytics API - Version 15 API from Coveo — 9 operation(s) for analytics api - version 15.
  name: Coveo Analytics API - Version 15 API
  phrasing_intents:
  - id: post__v15_analytics_click
    intent: Log a click on a search result
    question: How do I record that a user clicked a search result?
  - id: post__v15_analytics_custom
    intent: Log a custom interaction event
    question: How do I record a user toggling a layout or changing preferences?
  - id: post__v15_analytics_search
    intent: Log a search query event
    question: How do I record a user submitting a search query?
  - id: post__v15_analytics_searches
    intent: Log a batch of search events
    question: How do I log a batch of search events for a visitor?
  - id: post__v15_analytics_view
    intent: Log a view of a page or item
    question: How do I record that a user viewed a page for event recommendations?
  - id: post__v15_analytics_collect
    intent: Collect Google Analytics-style events
    question: Can I collect events in a Google Analytics style format?
  - id: get__v15_analytics_monitoring_health
    intent: Check the analytics write service status
    question: Is the Usage Analytics Write service up?
  - id: get__v15_analytics_status
    intent: Get the analytics service status (legacy)
    question: Is the analytics service online using the legacy status endpoint?
  phrasing_ops: 10
  slug: coveo-analytics-api-version-15-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Answer API from Coveo — 1 operation(s) for answer.
  name: Coveo Answer API
  phrasing_intents:
  - id: getAnswer
    intent: Generate an answer to a customer question
    question: How do I get an answer to a customer's question through Answer?
  phrasing_ops: 1
  slug: coveo-answer-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Api Keys API from Coveo — 10 operation(s) for api keys.
  name: Coveo Api Keys API
  phrasing_intents:
  - id: duplicateApiKey
    intent: Duplicate an API key
    question: How do I copy an existing API key to a new one?
  - id: getApiKey
    intent: Show an API key
    question: What privileges and IP restrictions does a given API key have?
  - id: updateApiKey
    intent: Update an API key's settings
    question: How do I restrict an API key to certain IP addresses?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I permanently remove an API key from an organization?
  - id: disableApiKey
    intent: Disable an API key
    question: How do I temporarily disable an API key without deleting it?
  - id: extendActivation
    intent: Extend an API key's activation
    question: How do I extend the activation period of an API key?
  - id: activateApiKey
    intent: Activate an API key
    question: How do I activate an API key that is currently disabled?
  - id: bulkDisableApiKey
    intent: Disable several API keys at once
    question: How do I disable many API keys in one request?
  phrasing_ops: 13
  slug: coveo-api-keys-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Atlassian Connect App API from Coveo — 3 operation(s) for atlassian connect app.
  name: Coveo Atlassian Connect App API
  phrasing_intents:
  - id: removeConnectApp
    intent: Uninstall the Atlassian Connect app
    question: How do I uninstall the Atlassian Connect app from my site?
  - id: addOrUpdateConnectApp
    intent: Install or update the Atlassian Connect app
    question: How do I install the Atlassian Connect app for my site?
  - id: atlassianConnectAppDescriptor
    intent: Get the Connect app descriptor
    question: Where is the Atlassian Connect app descriptor hosted?
  phrasing_ops: 3
  slug: coveo-atlassian-connect-app-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Badges API from Coveo — 1 operation(s) for badges.
  name: Coveo Badges API
  phrasing_intents:
  - id: badges
    intent: Get product badges for placements
    question: How do I show product badges for a set of placements?
  phrasing_ops: 1
  slug: coveo-badges-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Built-in Groups API from Coveo — 1 operation(s) for built-in groups.
  name: Coveo Built-in Groups API
  phrasing_intents:
  - id: getDefaultGroups
    intent: List built-in groups in an organization
    question: Which built-in groups exist in my organization?
  phrasing_ops: 1
  slug: coveo-built-in-groups-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Case Assist API from Coveo — 7 operation(s) for case assist.
  name: Coveo Case Assist API
  phrasing_intents:
  - id: getCaseAssistConfiguration
    intent: Get a case assist configuration
    question: What document suggestions and classification settings does a case assist configuration use?
  - id: updateCaseAssistConfiguration
    intent: Update a case assist configuration
    question: How do I rename a case assist configuration?
  - id: deleteCaseAssistConfiguration
    intent: Delete a case assist configuration
    question: How do I remove a case assist configuration I no longer use?
  - id: postClassify
    intent: Classify a case
    question: How do I get field value suggestions for a customer case?
  - id: postClassifyPreview
    intent: Preview field suggestions for a case assist configuration
    question: Can I test a case classification configuration without saving it?
  - id: getSuggestDocument
    intent: Suggest documents for a case
    question: How do I find documents to attach to a customer case?
  - id: getSuggestDocumentPreview
    intent: Preview document suggestions for a case assist configuration
    question: Can I test a document suggestions configuration before using it?
  - id: getAllCaseAssistConfigurations
    intent: List case assist configurations
    question: Which case assist configurations exist in my organization?
  phrasing_ops: 10
  slug: coveo-case-assist-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Case Classification Configuration API from Coveo — 4 operation(s) for case classification configuration.
  name: Coveo Case Classification Configuration API
  phrasing_intents:
  - id: getDocumentsCountPreview_1
    intent: Preview how many cases a CC model would use
    question: How many support cases would my case classification model train on?
  - id: getFields
    intent: List content fields a CC model can use
    question: Which fields can a case classification model use?
  - id: getValueCountForField
    intent: Count distinct values of a field for CC
    question: How many distinct values does a field have for case classification?
  - id: getDocumentCountForField
    intent: Count cases for a field
    question: How many cases contain values for a given field?
  phrasing_ops: 4
  slug: coveo-case-classification-configuration-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Catalog Configurations API from Coveo — 3 operation(s) for catalog configurations.
  name: Coveo Catalog Configurations API
  phrasing_intents:
  - id: getCatalogConfiguration
    intent: Get one catalog configuration
    question: How do I see the product and variant fields of one catalog configuration?
  - id: updateCatalogConfiguration
    intent: Update a catalog configuration
    question: How do I change the product and variant fields of a catalog configuration?
  - id: deleteCatalogConfiguration
    intent: Delete a catalog configuration
    question: How do I remove a catalog configuration I no longer use?
  - id: getCatalogConfigurations
    intent: List catalog configurations
    question: Which catalog configurations exist in my organization?
  - id: createCatalogConfiguration
    intent: Create a catalog configuration
    question: How do I create a new catalog configuration for products and variants?
  - id: getCatalogConfigurationFromSource
    intent: Get a catalog configuration by source
    question: How do I find the catalog configuration that a source feeds?
  phrasing_ops: 6
  slug: coveo-catalog-configurations-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Catalog Content API from Coveo — 3 operation(s) for catalog content.
  name: Coveo Catalog Content API
  phrasing_intents:
  - id: getObjectTypes_1
    intent: List object types and catalog status for a source
    question: Which object types exist on a commerce source and what is their catalog content status?
  - id: getMetadataValues_1
    intent: List metadata values for a source object type
    question: What values exist for a metadata field on a commerce source?
  - id: getMetadataNames_1
    intent: List metadata names for a source object type
    question: Which metadata fields are available on a commerce source for a given object type?
  phrasing_ops: 3
  slug: coveo-catalog-content-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Catalog Filter API from Coveo — 1 operation(s) for catalog filter.
  name: Coveo Catalog Filter API
  phrasing_intents:
  - id: getCatalogFilter
    intent: Get a catalog's filter
    question: What filter is currently applied to my commerce catalog?
  - id: putCatalogFilter
    intent: Set or update a catalog's filter
    question: How do I change which items a catalog includes?
  phrasing_ops: 2
  slug: coveo-catalog-filter-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Catalogs API from Coveo — 6 operation(s) for catalogs.
  name: Coveo Catalogs API
  phrasing_intents:
  - id: getCatalog
    intent: Get a catalog
    question: Can I look up one catalog by its ID?
  - id: updateCatalog
    intent: Update a catalog
    question: Can I rename a catalog or change its source?
  - id: deleteCatalog
    intent: Delete a catalog
    question: Can I delete a catalog I no longer use?
  - id: getCatalogs
    intent: List catalogs in an organization
    question: Which catalogs exist in my organization?
  - id: createCatalog
    intent: Create a catalog
    question: How do I create a new catalog for product content?
  - id: getCatalogsWithIdsBody
    intent: List catalogs by catalog IDs in a body
    question: Can I fetch several catalogs at once when their IDs are sent in the request body?
  - id: getFieldsSuggestions
    intent: Suggest fields for a catalog
    question: What fields should I map when setting up a catalog?
  - id: getFieldStats
    intent: Show field usage stats for a catalog
    question: How are fields used by objects in a catalog?
  phrasing_ops: 9
  slug: coveo-catalogs-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Conditions API from Coveo — 7 operation(s) for conditions.
  name: Coveo Conditions API
  phrasing_intents:
  - id: listConditions
    intent: List query pipeline condition statements
    question: Which condition statements are defined in my query pipelines?
  - id: createCondition
    intent: Create a query pipeline condition statement
    question: How do I add a new condition to a query pipeline?
  - id: getCondition
    intent: Get a query pipeline condition statement
    question: What does a particular condition statement define?
  - id: updateCondition
    intent: Update a query pipeline condition statement
    question: How do I change the definition of an existing condition?
  - id: deleteCondition
    intent: Delete a query pipeline condition statement
    question: How do I remove a condition from a query pipeline?
  - id: listConditionAssociations
    intent: List objects associated with a condition
    question: Which query pipelines and rules use a given condition?
  - id: bulkGetConditions
    intent: Get several condition statements by ID
    question: Can I fetch many condition statements in one call?
  - id: bulkDeleteConditions
    intent: Delete several condition statements at once
    question: How do I remove multiple conditions from a query pipeline?
  phrasing_ops: 10
  slug: coveo-conditions-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Configuration API from Coveo — 5 operation(s) for configuration.
  name: Coveo Configuration API
  phrasing_intents:
  - id: get-all-interface-config
    intent: List search interface configurations
    question: Which search interface configurations exist in my Coveo organization?
  - id: create-interface-config
    intent: Create a search interface configuration
    question: How do I create a new search interface configuration for my organization?
  - id: get-project-interface-config
    intent: List search interface configurations in a project
    question: What search interface configurations are available in one of my projects?
  - id: get-interface-config
    intent: Show a search interface configuration
    question: What facets and sort criteria does a particular search interface have?
  - id: update-interface-config
    intent: Update a search interface configuration
    question: How do I change the facets on an existing search interface?
  - id: delete-interface-config
    intent: Delete a search interface configuration
    question: How do I remove a search interface configuration I no longer use?
  - id: get-interface-access
    intent: List who has access to a search interface
    question: Who currently has access to a given search interface?
  - id: update-interface-access
    intent: Update who can access a search interface
    question: How do I restrict a search interface to certain users or domains?
  phrasing_ops: 11
  slug: coveo-configuration-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Context API from Coveo — 1 operation(s) for context.
  name: Coveo Context API
  phrasing_intents:
  - id: legacyActionHistory
    intent: Get a user's action history in legacy format
    question: How do I pull a user's action history from the legacy machine learning endpoint?
  phrasing_ops: 1
  slug: coveo-context-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Context Mapping Configurations API from Coveo — 2 operation(s) for context mapping configurations.
  name: Coveo Context Mapping Configurations API
  phrasing_intents:
  - id: get
    intent: Get a commerce context mapping
    question: How do I look up a context mapping for a tracking ID?
  - id: update
    intent: Update a commerce context mapping
    question: How do I change the destinations of an existing context mapping?
  - id: delete
    intent: Delete a commerce context mapping
    question: How do I remove a context mapping from a tracking ID?
  - id: list
    intent: List commerce context mappings
    question: Which context mappings are configured for a tracking ID?
  - id: create_2
    intent: Create a commerce context mapping
    question: How do I map a new context key to destinations on a tracking ID?
  phrasing_ops: 5
  slug: coveo-context-mapping-configurations-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Crawling Module API from Coveo — 13 operation(s) for crawling module.
  name: Coveo Crawling Module API
  phrasing_intents:
  - id: updateCrawlingModuleLogRequestState
    intent: Set a crawling module log request's state
    question: How do I mark a crawling module log request as completed?
  - id: createCrawlingModuleReport
    intent: Report a crawling module error
    question: How do I report a crawling module error to Coveo?
  - id: getCrawlingModuleLogRequests
    intent: List crawling module log requests
    question: What crawling module log requests have been submitted?
  - id: createCrawlingModuleLogRequest
    intent: Request logs from a crawling module
    question: How do I ask a crawling module to send its logs?
  - id: getCrawlingModuleLogRequestUploadUrl
    intent: Get a URL to upload crawling module logs
    question: Where do I upload logs for a crawling module?
  - id: getCrawlingModuleLogRequestDownload
    intent: Download a crawling module log request
    question: How do I download the logs a crawling module sent?
  - id: reportCrawlingModule
    intent: Report a crawling module deployment
    question: How do I tell Coveo about a crawling module I deployed?
  - id: removeCrawlingModule
    intent: Remove an inactive crawling module
    question: How do I remove a crawling module I no longer use?
  phrasing_ops: 16
  slug: coveo-crawling-module-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The CRGA For Cases API from Coveo — 1 operation(s) for crga for cases.
  name: Coveo CRGA For Cases API
  phrasing_intents:
  - id: createLfcaConfiguration
    intent: Create a case retrieval configuration
    question: How do I set up case answering and passage retrieval models for my cases?
  - id: getLfcaConfiguration
    intent: Get the case retrieval configuration
    question: Which case answering and passage retrieval models are configured for my cases?
  - id: patchLfcaConfiguration
    intent: Update the CRGA for cases configuration
    question: Can I swap the answer model used by the case answer configuration?
  - id: deleteLfcaConfiguration
    intent: Delete a case retrieval configuration
    question: Can I remove the case answering configuration?
  phrasing_ops: 4
  slug: coveo-crga-for-cases-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  conformant_ops: 0
  description: The Data Health API - Version 15 API from Coveo — 9 operation(s) for data health api - version 15.
  name: Coveo Data Health API - Version 15 API
  phrasing_intents:
  - id: get__v15_datahealth_events_payload
    intent: Get the payload of a data health event
    question: How do I see the payload of a specific data health event?
  - id: get__v15_datahealth_events_problems
    intent: List data health problems for events
    question: Which events had data health problems between two dates?
  - id: get__v15_datahealth_criteria_failedInstances
    intent: List failed instances of a data health criterion
    question: Which instances failed a given data health criterion?
  - id: get__v15_datahealth_groups_detail
    intent: Get detailed data health for a group
    question: What is the detailed data health breakdown for a group?
  - id: get__v15_datahealth_groups
    intent: List data health groups
    question: Which data health groups exist for a feature?
  - id: get__v15_datahealth_overview
    intent: Get data health overviews
    question: Did I have any matching records on a given day?
  - id: get__v15_datahealth_status
    intent: Check the data health service status
    question: Is the data health service up and running?
  - id: get__v15_datahealth_events
    intent: Get health information about events
    question: Which events had data health problems in a date range?
  phrasing_ops: 9
  slug: coveo-data-health-api-version-15-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Diagnostic Logs API from Coveo — 2 operation(s) for diagnostic logs.
  name: Coveo Diagnostic Logs API
  phrasing_intents:
  - id: createLogRequestForActivity
    intent: Request connectivity diagnostic logs for an activity
    question: How do I collect diagnostic logs for a failed activity in my organization?
  - id: getLogRequest
    intent: Get a connectivity diagnostic log request
    question: Has my diagnostic log request finished?
  phrasing_ops: 2
  slug: coveo-diagnostic-logs-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  description: The Dimensions API - Version 14 API from Coveo — 11 operation(s) for dimensions api - version 14.
  name: Coveo Dimensions API - Version 14 API
  phrasing_intents:
  - id: get__v14_dimensions_custom
    intent: List custom dimensions
    question: Which custom dimensions have I created for usage analytics?
  - id: post__v14_dimensions_custom
    intent: Create a custom dimension
    question: How do I create a custom dimension to track a new event property?
  - id: get__v14_dimensions_custom_{apiName}
    intent: Get a custom dimension
    question: What type and path does a specific custom dimension have?
  - id: put__v14_dimensions_custom_{apiName}
    intent: Create or edit a custom dimension (deprecated)
    question: How do I create a custom dimension for usage analytics events?
  - id: delete__v14_dimensions_custom_{apiName}
    intent: Delete a deprecated custom dimension
    question: How do I remove a custom dimension I no longer need using the deprecated endpoint?
  - id: get__v14_dimensions_custom_{event}_suggestions
    intent: Suggest custom dimensions from event data
    question: Which dimensions exist in my event data but aren't custom dimensions yet?
  - id: get__v14_dimensions_custom_monitoring_health
    intent: Check the custom dimensions service health
    question: Is the custom dimensions service up and responding?
  - id: get__v14_dimensions_custom_status
    intent: Get the custom dimensions service status
    question: What is the current status of the custom dimensions service?
  phrasing_ops: 14
  slug: coveo-dimensions-api-version-14-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  conformant_ops: 0
  description: The Dimensions API - Version 15 API from Coveo — 12 operation(s) for dimensions api - version 15.
  name: Coveo Dimensions API - Version 15 API
  phrasing_intents:
  - id: get__v15_dimensions_custom
    intent: List custom dimensions
    question: Which custom dimensions have I defined for usage analytics?
  - id: post__v15_dimensions_custom
    intent: Create a custom dimension
    question: How do I create a custom dimension to track a new event property?
  - id: get__v15_dimensions_custom_{apiName}
    intent: Get a custom dimension
    question: What type and path does a specific custom dimension have?
  - id: put__v15_dimensions_custom_{apiName}
    intent: Create or edit a custom dimension
    question: How do I edit an existing custom dimension?
  - id: delete__v15_dimensions_custom_{apiName}
    intent: Delete a custom usage dimension
    question: How do I delete a custom dimension I created for my usage analytics?
  - id: get__v15_dimensions_custom_{event}_suggestions
    intent: Suggest custom dimensions for an event
    question: Which custom dimensions exist for an event but aren't defined yet?
  - id: get__v15_dimensions_custom_monitoring_health
    intent: Check the custom dimensions service health
    question: Is the custom dimensions service up?
  - id: get__v15_dimensions_custom_status
    intent: Get the custom dimensions service status
    question: What is the current status of the custom dimensions service?
  phrasing_ops: 15
  slug: coveo-dimensions-api-version-15-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Dynamic Navigation Experience Configuration API from Coveo — 7 operation(s) for dynamic navigation experience configuration.
  name: Coveo Dynamic Navigation Experience Configuration API
  phrasing_intents:
  - id: getModel
    intent: Get a Dynamic Navigation Experience model
    question: What fields and settings does a Dynamic Navigation Experience model use?
  - id: updateModel
    intent: Update a Dynamic Navigation Experience model
    question: How do I change how often a Dynamic Navigation Experience model rebuilds?
  - id: deleteModel
    intent: Delete a Dynamic Navigation Experience model
    question: How do I delete a Dynamic Navigation Experience model?
  - id: parseDocumentExtractionQuery
    intent: Parse a document extraction query
    question: Can I check whether a document extraction query is valid before saving it?
  - id: createModel_1
    intent: Create a Dynamic Navigation Experience model
    question: How do I create a Dynamic Navigation Experience model?
  - id: getDocumentExtractionQuery
    intent: Show the document extraction query
    question: Which documents does the Dynamic Navigation Experience model extract?
  - id: getDocumentExtractionQueryModel
    intent: Parse a document extraction query
    question: How do I parse the query that picks documents for extraction?
  - id: getDocumentExtractionPreview
    intent: Preview documents a DNE model extracts
    question: Which documents would a Dynamic Navigation Experience model extract?
  phrasing_ops: 9
  slug: coveo-dynamic-navigation-experience-configuration-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The [Coveo Cloud Event API](https://docs.coveo.com/en/o3r90189/) allows you to log all events from end-user interactions. The event protocol reference can be found [here](https://docs.coveo.com/en/n9d
  name: Coveo Event API
  phrasing_intents:
  - id: sendEvents
    intent: Send usage events to analytics
    question: How do I send usage events to Coveo Analytics for tracking?
  - id: validateEvents
    intent: Validate events before sending to analytics
    question: Can I check events against analytics rules before sending them?
  - id: validateRequest
    intent: Validate a Coveo API request
    question: How do I validate a Coveo API request before sending it?
  phrasing_ops: 3
  slug: coveo-event-api-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  description: The Exports API - Version 14 API from Coveo — 7 operation(s) for exports api - version 14.
  name: Coveo Exports API - Version 14 API
  phrasing_intents:
  - id: get__v14_exports_{exportId}
    intent: Get a usage analytics export
    question: Has my usage analytics export finished?
  - id: delete__v14_exports_{exportId}
    intent: Delete a usage analytics export
    question: Can I delete an old usage analytics export?
  - id: get__v14_exports_estimate
    intent: Estimate rows in a usage analytics export
    question: How many rows would a usage analytics export contain?
  - id: get__v14_exports_visits_estimate
    intent: Estimate rows in a visit export
    question: How many visit rows will a visit export have?
  - id: get__v14_exports
    intent: List usage analytics exports
    question: Which usage analytics exports have I run?
  - id: post__v14_exports
    intent: Generate a usage analytics export
    question: How do I export usage analytics data for a date range?
  - id: post__v14_exports_visits
    intent: Generate a visit export
    question: How do I export visit data for a date range?
  - id: get__v14_exports_monitoring_health
    intent: Check the exports service health
    question: Is the usage analytics exports service up?
  phrasing_ops: 9
  slug: coveo-exports-api-version-14-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  conformant_ops: 0
  description: The Exports API - Version 15 API from Coveo — 14 operation(s) for exports api - version 15.
  name: Coveo Exports API - Version 15 API
  phrasing_intents:
  - id: get__v15_exports_schedules
    intent: List export schedules
    question: Which export schedules are set up to run automatically?
  - id: post__v15_exports_schedules
    intent: Create an export schedule
    question: How do I export usage analytics data automatically on a schedule?
  - id: get__v15_exports_{exportId}
    intent: Get an export
    question: Has my export finished and where is the file?
  - id: delete__v15_exports_{exportId}
    intent: Delete an export
    question: How do I delete an export I no longer need?
  - id: get__v15_exports_schedules_{exportScheduleId}
    intent: Get an export schedule
    question: What frequency and timezone does a specific export schedule use?
  - id: put__v15_exports_schedules_{exportScheduleId}
    intent: Update an export schedule
    question: Can I change the frequency of an existing export schedule?
  - id: delete__v15_exports_schedules_{exportScheduleId}
    intent: Delete an export schedule
    question: How do I stop an export schedule permanently?
  - id: get__v15_exports_estimate
    intent: Estimate rows in a usage analytics export
    question: How many rows would a usage analytics export contain?
  phrasing_ops: 19
  slug: coveo-exports-api-version-15-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Facet API from Coveo — 1 operation(s) for facet.
  name: Coveo Facet API
  phrasing_intents:
  - id: facet
    intent: Search facets for a commerce query
    question: How do I get facet values for a commerce search query?
  phrasing_ops: 1
  slug: coveo-facet-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Facet Field Configurations API from Coveo — 3 operation(s) for facet field configurations.
  name: Coveo Facet Field Configurations API
  phrasing_intents:
  - id: bulkUpdate
    intent: Update multiple facet fields
    question: How do I change several facet fields on a tracking target at once?
  - id: bulkCreate
    intent: Create multiple facet fields
    question: Can I create several facet fields in one request?
  - id: getAll_1
    intent: List facet fields on a tracking target
    question: Which facet fields are configured on a tracking target?
  phrasing_ops: 3
  slug: coveo-facet-field-configurations-api
- baseURL: https://api.cloud.coveo.com/push/v1
  baseurl_source: contract
  description: Retrieve indexing pipeline log filters
  name: Coveo Facets API
  phrasing_intents:
  - id: postOrganizationsByOrganizationIdFacets
    intent: Get facets for indexing log entries
    question: Can I get the facets for indexing pipeline log entries in a date range?
  - id: postOrganizationsByOrganizationIdFacetsStats
    intent: Get facets with counts for log entries
    question: Can I get facet counts for indexing pipeline log entries?
  phrasing_ops: 2
  slug: coveo-facets-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Fields API from Coveo — 9 operation(s) for fields.
  name: Coveo Fields API
  phrasing_intents:
  - id: getField
    intent: Get a field definition
    question: What type and facet settings does a specific field have in my index?
  - id: updateField
    intent: Update a field definition
    question: How do I change the type or facet settings of an existing field?
  - id: removeField
    intent: Delete a field
    question: How do I remove a field from my index?
  - id: updateFields
    intent: Update many fields in one request
    question: Can I change several field definitions in a single request?
  - id: updateFieldsBatch
    intent: Update fields with individual results
    question: Can I update fields and get individual results back for each?
  - id: createField
    intent: Create a field
    question: How do I add a new field to my index?
  - id: getFields
    intent: List fields in an index
    question: Which fields exist in my index?
  - id: createFields
    intent: Create many fields in one request
    question: Can I create several fields in a single request?
  phrasing_ops: 11
  slug: coveo-fields-api
- baseURL: https://api.cloud.coveo.com/push/v1
  baseurl_source: contract
  description: Create a file container
  name: Coveo File Container API
  phrasing_intents:
  - id: postOrganizationsByOrganizationIdFiles
    intent: Create a file container for push data
    question: How do I upload files to a Cloud V2 index without a crawler?
  phrasing_ops: 1
  slug: coveo-file-container-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  description: The Filters API - Version 14 API from Coveo — 7 operation(s) for filters api - version 14.
  name: Coveo Filters API - Version 14 API
  phrasing_intents:
  - id: get__v14_filters_permissions
    intent: List permission filters (deprecated)
    question: Which permission filters exist in my organization?
  - id: post__v14_filters_permissions
    intent: Create a permission filter (deprecated)
    question: How do I create a permission filter for a group of users?
  - id: get__v14_filters_reporting
    intent: List reporting filters (deprecated)
    question: What reporting filters are defined?
  - id: post__v14_filters_reporting
    intent: Create a reporting filter (deprecated)
    question: How do I create a reporting filter for a report?
  - id: get__v14_filters_permissions_{filterId}
    intent: Get a permission filter (deprecated)
    question: What value does a specific permission filter have?
  - id: put__v14_filters_permissions_{filterId}
    intent: Update a permission filter (deprecated)
    question: How do I change the value of an existing permission filter?
  - id: delete__v14_filters_permissions_{filterId}
    intent: Delete a permission filter (deprecated)
    question: How do I remove a permission filter?
  - id: get__v14_filters_reporting_{filterId}
    intent: Get a reporting filter (deprecated)
    question: What value does a specific reporting filter have?
  phrasing_ops: 14
  slug: coveo-filters-api-version-14-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  conformant_ops: 0
  description: The Filters API - Version 15 API from Coveo — 8 operation(s) for filters api - version 15.
  name: Coveo Filters API - Version 15 API
  phrasing_intents:
  - id: get__v15_filters_permissions
    intent: List permission filters
    question: Which permission filters are defined in my organization?
  - id: post__v15_filters_permissions
    intent: Create a permission filter
    question: How do I create a permission filter that restricts access to certain users?
  - id: get__v15_filters_reporting
    intent: List reporting filters
    question: What reporting filters exist for my reports?
  - id: post__v15_filters_reporting
    intent: Create a reporting filter
    question: How do I create a filter for my usage reports?
  - id: get__v15_filters_permissions_{filterId}
    intent: Get a permission filter
    question: How do I read one permission filter by its ID?
  - id: put__v15_filters_permissions_{filterId}
    intent: Update a permission filter
    question: How do I change the value of an existing permission filter?
  - id: delete__v15_filters_permissions_{filterId}
    intent: Delete a permission filter
    question: How do I delete a permission filter?
  - id: get__v15_filters_reporting_{filterId}
    intent: Get a reporting filter
    question: How do I read one reporting filter by its ID?
  phrasing_ops: 16
  slug: coveo-filters-api-version-15-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Group Invites API from Coveo — 4 operation(s) for group invites.
  name: Coveo Group Invites API
  phrasing_intents:
  - id: getInvites
    intent: List pending invites to a group
    question: Who has been invited to a group but hasn't joined yet?
  - id: inviteMember
    intent: Invite a user to a group
    question: How do I add someone to a group by email?
  - id: declineInvite
    intent: Decline an invite to a group
    question: Can I turn down a group invite without joining?
  - id: acceptInvite
    intent: Accept an invite to a group
    question: How do I join a group from an invitation?
  - id: deleteInvite
    intent: Revoke a group invite
    question: Can I withdraw an invitation to a group before it's accepted?
  phrasing_ops: 5
  slug: coveo-group-invites-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Group Members API from Coveo — 2 operation(s) for group members.
  name: Coveo Group Members API
  phrasing_intents:
  - id: getGroupMembers
    intent: List the members of a group
    question: Who are the members of a particular group in my organization?
  - id: addGroupMember
    intent: Add a user to a group
    question: How do I add a new user to a group?
  - id: getGroupMember
    intent: Show a group member
    question: What details are stored for one user in a group?
  - id: deleteGroupMember
    intent: Remove a user from a group
    question: How do I take a user out of a group?
  phrasing_ops: 4
  slug: coveo-group-members-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Group Realms API from Coveo — 2 operation(s) for group realms.
  name: Coveo Group Realms API
  phrasing_intents:
  - id: getGroupRealms
    intent: List the realms of a group
    question: Which identity realms are attached to a group?
  - id: addGroupRealm
    intent: Add a realm to a group
    question: How do I let a group authenticate against a SAML identity provider?
  - id: getGroupRealm
    intent: Get one realm of a group
    question: What identity provider does a specific realm of a group use?
  - id: deleteGroupRealm
    intent: Remove a realm from a group
    question: How do I stop a group from authenticating against an identity provider?
  phrasing_ops: 4
  slug: coveo-group-realms-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Groups API from Coveo — 3 operation(s) for groups.
  name: Coveo Groups API
  phrasing_intents:
  - id: getGroup
    intent: Get a group's details
    question: What privileges does a particular group grant to me?
  - id: updateGroup
    intent: Update a group's settings
    question: How do I change the members or privileges of an existing group?
  - id: deleteGroup
    intent: Delete a group
    question: How do I remove a group from my organization?
  - id: getGroups
    intent: List an organization's groups
    question: Which groups exist in my organization?
  - id: createGroup
    intent: Create a group
    question: How do I create a new group to organize users?
  - id: getGroupExclusivePrivileges
    intent: List privileges a group grants me
    question: Which privileges does a group grant me that no other group grants?
  phrasing_ops: 6
  slug: coveo-groups-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  conformant_ops: 0
  description: The Groups API - Version 15 API from Coveo — 6 operation(s) for groups api - version 15.
  name: Coveo Groups API - Version 15 API
  phrasing_intents:
  - id: get__v15_groups
    intent: List all groups in an organization
    question: Which groups exist in my organization?
  - id: get__v15_groups_{groupId}_filters
    intent: Get a group's data level filters
    question: What data level filters apply to a group?
  - id: put__v15_groups_{groupId}_filters
    intent: Set a group's query filters
    question: How do I restrict what a group sees in search results?
  - id: get__v15_groups_{groupId}
    intent: Get a group
    question: What are the details of one group?
  - id: get__v15_groups_{groupId}_reports
    intent: List reports a group can access
    question: Which reports can a group access?
  - id: put__v15_groups_{groupId}_reports
    intent: Set which reports a group can access
    question: Can I choose which usage analytics reports a group is allowed to open?
  - id: get__v15_groups_monitoring_health
    intent: Check the groups service health
    question: Is the groups service up?
  - id: get__v15_groups_status
    intent: Get the groups service status
    question: What is the current status of the groups service?
  phrasing_ops: 8
  slug: coveo-groups-api-version-15-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Hosted Page API from Coveo — 4 operation(s) for hosted page.
  name: Coveo Hosted Page API
  phrasing_intents:
  - id: get-all-hostedpages
    intent: List hosted pages in an organization
    question: Which hosted pages exist in my Coveo organization?
  - id: create-hostedpage
    intent: Create a hosted page
    question: How do I add a custom hosted page to my organization?
  - id: get-project-hostedpages
    intent: List hosted pages in a project
    question: What hosted pages belong to a specific project?
  - id: get-hostedpage
    intent: Get a hosted page's configuration
    question: How do I view the configuration of a hosted page?
  - id: update-hostedpage
    intent: Update a hosted page
    question: How do I change the HTML of an existing hosted page?
  - id: delete-hostedpage
    intent: Delete a hosted page
    question: How do I remove a hosted page from my organization?
  - id: get-hostedpage-html
    intent: Render a hosted page
    question: How do I preview what a hosted page will look like?
  phrasing_ops: 7
  slug: coveo-hosted-page-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The In-App API from Coveo — 6 operation(s) for in-app.
  name: Coveo In-App API
  phrasing_intents:
  - id: postRestOrganizationsByOrganizationIDPagesInappwidget
    intent: Create an in-app search button
    question: How do I add an in-app search button to my site?
  - id: putRestOrganizationsByOrganizationIDPagesInappwidgetByPageID
    intent: Update an in-app search button
    question: Can I change the search hub an existing in-app button points to?
  - id: getRestOrganizationsByOrganizationIDPagesInappwidgets
    intent: List in-app search buttons in an org
    question: Which in-app search buttons exist in my organization?
  - id: postRestOrganizationsByOrganizationIDPagesInappwidgetsIds
    intent: Look up in-app search buttons by ID
    question: Can I fetch several in-app search buttons at once by their IDs?
  - id: getRestOrganizationsByOrganizationIDPagesInappwidgetsProjectid
    intent: List in-app search buttons by project ID
    question: Which in-app search buttons belong to a given project?
  - id: getRestOrganizationsByOrganizationIDPagesByPageIDInappwidgetLoader
    intent: Get the script to load an in-app button
    question: How do I load an in-app search button on my page?
  phrasing_ops: 6
  slug: coveo-in-app-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Indexing Pipeline Extensions API from Coveo — 14 operation(s) for indexing pipeline extensions.
  name: Coveo Indexing Pipeline Extensions API
  phrasing_intents:
  - id: getExtension
    intent: Show an indexing pipeline extension
    question: What does a specific indexing pipeline extension in my organization contain?
  - id: updateExtension
    intent: Update an indexing pipeline extension
    question: How do I change the Python code of an indexing pipeline extension?
  - id: deleteExtension
    intent: Delete an indexing pipeline extension
    question: How do I remove an indexing pipeline extension from my organization?
  - id: updateExtensionTimeout
    intent: Set an execution timeout for an extension
    question: How long can an indexing pipeline extension run before it times out?
  - id: getExtensionCode
    intent: Show an indexing pipeline extension's code
    question: What Python code does an indexing pipeline extension run?
  - id: updateExtensionCode
    intent: Replace an indexing pipeline extension's code
    question: How do I replace the script of an indexing pipeline extension?
  - id: getExtensions
    intent: List indexing pipeline extensions
    question: Which indexing pipeline extensions exist in my organization?
  - id: createExtension
    intent: Create an indexing pipeline extension
    question: How do I add a new indexing pipeline extension to my organization?
  phrasing_ops: 18
  slug: coveo-indexing-pipeline-extensions-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Ingestion Content API from Coveo — 3 operation(s) for ingestion content.
  name: Coveo Ingestion Content API
  phrasing_intents:
  - id: getObjectTypes
    intent: List object types and ingestion status for a source
    question: Which object types are available for my commerce source and what is their ingestion status?
  - id: getMetadataValues
    intent: List metadata values for an object type
    question: What metadata values exist for a given object type in my source?
  - id: getMetadataNames
    intent: List metadata names for an object type
    question: Which metadata fields are defined for an object type in my source?
  phrasing_ops: 3
  slug: coveo-ingestion-content-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Insight Panel API from Coveo — 14 operation(s) for insight panel.
  name: Coveo Insight Panel API
  phrasing_intents:
  - id: insight-panel-configuration-list
    intent: List Insight Panel configurations
    question: Which Insight Panel configurations exist in my organization?
  - id: insight-panel-configuration-create
    intent: Create an Insight Panel configuration
    question: How do I create an Insight Panel configuration for a query pipeline?
  - id: insight-panel-configuration-list-ids
    intent: Look up Insight Panel configurations by id
    question: Can I fetch several Insight Panel configurations by their ids at once?
  - id: insight-panel-configuration-get
    intent: Get an Insight Panel configuration
    question: How do I view one Insight Panel configuration?
  - id: insight-panel-configuration-update
    intent: Update an Insight Panel configuration
    question: How do I change the pipeline behind an existing Insight Panel configuration?
  - id: insight-panel-configuration-delete
    intent: Delete an Insight Panel configuration
    question: How do I delete an Insight Panel configuration?
  - id: insight-panel-interface-get
    intent: Get an Insight Panel interface
    question: How do I view the interface settings of an Insight Panel configuration?
  - id: insight-panel-search
    intent: Search items through an Insight Panel config
    question: How do I search items using an Insight Panel configuration?
  phrasing_ops: 20
  slug: coveo-insight-panel-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Invites API from Coveo — 1 operation(s) for invites.
  name: Coveo Invites API
  phrasing_intents:
  - id: getInvites_1
    intent: List groups a user is invited to
    question: Which groups has the current user been invited to?
  phrasing_ops: 1
  slug: coveo-invites-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The IPX Configuration API from Coveo — 12 operation(s) for ipx configuration.
  name: Coveo IPX Configuration API
  phrasing_intents:
  - id: get-all-ipx-interface-configs
    intent: List IPX interface configurations
    question: Which IPX interface configurations exist in my Coveo organization?
  - id: create-ipx-interface-config
    intent: Create an IPX interface configuration
    question: How do I create a new IPX interface configuration in an organization?
  - id: get-project-ipx-interface-configs
    intent: List IPX configurations in a project
    question: What IPX interface configurations are defined in a particular project?
  - id: get-ipx-interface-config
    intent: Get an IPX interface configuration
    question: How do I view the settings of one IPX interface configuration?
  - id: update-ipx-interface-config
    intent: Update an IPX interface configuration
    question: How do I rename an existing IPX interface configuration?
  - id: delete-ipx-interface-config
    intent: Delete an IPX interface configuration
    question: How do I delete an IPX interface configuration?
  - id: get-ipx-interface-versions
    intent: List versions of an IPX interface
    question: Which versions of an IPX interface have been saved?
  - id: get-ipx-interface-version
    intent: Get one version of an IPX interface
    question: How do I inspect the settings of a single IPX interface version?
  phrasing_ops: 15
  slug: coveo-ipx-configuration-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The IPX loader API from Coveo — 1 operation(s) for ipx loader.
  name: Coveo IPX loader API
  phrasing_intents:
  - id: get-ipx-interface-loader
    intent: Get a search interface's IPX loader
    question: Where is the IPX loader configured for a search interface?
  phrasing_ops: 1
  slug: coveo-ipx-loader-api
- baseURL: https://api.cloud.coveo.com/push/v1
  baseurl_source: contract
  description: Manage items in a Push source
  name: Coveo Item API
  phrasing_intents:
  - id: deleteOrganizationsByOrganizationIdSourcesBySourceIdDocuments
    intent: Delete an item from a Push source
    question: How do I remove a document from a Push source?
  - id: putOrganizationsByOrganizationIdSourcesBySourceIdDocuments
    intent: Add or update an item in a Push source
    question: How do I push a single document into a Push source?
  - id: putOrganizationsByOrganizationIdSourcesBySourceIdDocumentsBatch
    intent: Push a batch of items to a Push source
    question: How do I push many documents to a Push source in one request?
  - id: deleteOrganizationsByOrganizationIdSourcesBySourceIdDocumentsOlderthan
    intent: Delete old items from a Push source
    question: How do I clean out old items from a Push source?
  phrasing_ops: 4
  slug: coveo-item-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The License API from Coveo — 3 operation(s) for license.
  name: Coveo License API
  phrasing_intents:
  - id: getLicense
    intent: Get an organization's license
    question: What license is my organization on?
  - id: getLicenseSection
    intent: Get one section of an organization's license
    question: How do I see just one section of an organization's license?
  - id: getEntitlements
    intent: Get an organization's entitlements
    question: What entitlements does my organization have?
  phrasing_ops: 3
  slug: coveo-license-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The License Metrics API from Coveo — 6 operation(s) for license metrics.
  name: Coveo License Metrics API
  phrasing_intents:
  - id: listLicenseMetrics
    intent: List license metrics available for reporting
    question: Which license metrics can I report on for my organization?
  - id: listAssignableLicenceMetrics
    intent: List license metrics available for assignment
    question: Which license metrics can I assign to users?
  - id: getDailyLicenseMetrics
    intent: Get daily values for a license metric
    question: How many times was a license metric used each day over a date range?
  - id: listInUseLicenceMetrics
    intent: List license metrics currently in use
    question: Which license metrics are currently in use in my organization?
  - id: getMonthlyLicenseMetrics
    intent: Get monthly values for a license metric
    question: What are the monthly values for a license metric over a date range?
  - id: getTotalLicenseMetrics
    intent: Get total values for a license metric over a month range
    question: What is the total usage of a license metric over a date range?
  phrasing_ops: 6
  slug: coveo-license-metrics-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Limits API from Coveo — 5 operation(s) for limits.
  name: Coveo Limits API
  phrasing_intents:
  - id: resetExpiredLimitStatuses
    intent: Manually reset an expired limit status
    question: How do I force a license limit to reset after its grace period?
  - id: getOrganizationLimits
    intent: List all limits and statuses for an organization
    question: What are all the limits and their statuses across every section of my organization?
  - id: getSectionLimits
    intent: List limits and statuses for one license section
    question: What limits and statuses does one license section of my organization have?
  - id: getLimit
    intent: Show one limit's status
    question: Is a specific license limit currently breached or approaching its limit?
  - id: getLimitHistory
    intent: Show a limit's history over a date range
    question: How has a specific limit trended over the last week?
  phrasing_ops: 5
  slug: coveo-limits-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Link API from Coveo — 3 operation(s) for link.
  name: Coveo Link API
  phrasing_intents:
  - id: getLink
    intent: Show a migration link
    question: How do I look up a single migration link in an organization?
  - id: updateLink
    intent: Edit a migration link
    question: How do I change the target of one migration link?
  - id: deleteLink
    intent: Delete a migration link
    question: How do I remove one migration link from an organization?
  - id: updateLinkBatch
    intent: Edit several migration links at once
    question: Can I update many migration links in one request?
  - id: createLinkBatch
    intent: Create several migration links at once
    question: Can I create many migration links in one request?
  - id: deleteLinkBatch
    intent: Delete several migration links at once
    question: Can I delete several migration links in one request?
  - id: getAllLinks
    intent: List migration links
    question: Which migration links exist in an organization?
  - id: createLink
    intent: Create a migration link
    question: How do I create a link that points to a resource in another organization?
  phrasing_ops: 9
  slug: coveo-link-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Listing Configurations API from Coveo — 6 operation(s) for listing configurations.
  name: Coveo Listing Configurations API
  phrasing_intents:
  - id: get_3
    intent: Get a deprecated listing configuration
    question: How do I read a listing configuration that is being deprecated?
  - id: update_3
    intent: Update a deprecated listing configuration
    question: Can I rename a listing configuration that is being deprecated?
  - id: delete_3
    intent: Delete a deprecated listing configuration
    question: How do I remove a listing configuration that is being deprecated?
  - id: getGlobal_1
    intent: Get the organization's global listing configuration
    question: What are the global listing rules for my organization?
  - id: updateGlobal_1
    intent: Update the organization's global listing config
    question: How do I update the global listing configuration for all merchants in my organization?
  - id: getAll
    intent: List all deprecated listing configurations
    question: Which listing configurations exist in my organization, including the deprecated ones?
  - id: create_3
    intent: Create a deprecated listing configuration
    question: How do I create a listing configuration that is being deprecated?
  - id: getByUrl
    intent: Get a deprecated listing configuration by URL
    question: How do I find a listing configuration from its URL?
  phrasing_ops: 10
  slug: coveo-listing-configurations-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Listing Rule Preview API from Coveo — 2 operation(s) for listing rule preview.
  name: Coveo Listing Rule Preview API
  phrasing_intents:
  - id: previewImpactOfRule
    intent: Preview an existing listing rule's impact
    question: What products would an existing listing rule affect on my commerce listing page?
  - id: previewImpactOfUpdatingRule
    intent: Preview an edited listing rule before saving
    question: How would an edited listing rule change product ranking compared with the rule as it is now?
  - id: previewImpactOfCreatingRule
    intent: Preview a new listing rule before creating it
    question: What would a brand-new listing rule do to my commerce listing before I create it?
  phrasing_ops: 3
  slug: coveo-listing-rule-preview-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Listings API from Coveo — 1 operation(s) for listings.
  name: Coveo Listings API
  phrasing_intents:
  - id: getListing
    intent: Get a product listing page
    question: How do I show the products behind a product listing URL?
  phrasing_ops: 1
  slug: coveo-listings-api
- baseURL: https://api.cloud.coveo.com/push/v1
  baseurl_source: contract
  description: Retrieve indexing pipeline logs
  name: Coveo Logs API
  phrasing_intents:
  - id: getOrganizationsByOrganizationId
    intent: Get a source's indexing logs
    question: How do I see indexing pipeline logs for one source in a time window?
  - id: postOrganizationsByOrganizationId
    intent: Query indexing pipeline logs
    question: How do I pull indexing pipeline logs for a time range?
  phrasing_ops: 2
  slug: coveo-logs-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Machine learning associations API from Coveo — 7 operation(s) for machine learning associations.
  name: Coveo Machine learning associations API
  phrasing_intents:
  - id: listAssociationsOfPipeline
    intent: List ML model associations on a pipeline
    question: Which machine learning models are associated with a query pipeline?
  - id: associateModel
    intent: Associate an ML model with a pipeline
    question: How do I attach an existing machine learning model to a query pipeline?
  - id: getAssociation
    intent: Get one ML model association
    question: What configuration does one ML association on a pipeline have?
  - id: updateAssociation
    intent: Update an ML model association
    question: How do I change the ranking modifier on an existing ML association?
  - id: disassociate
    intent: Remove an ML model association
    question: How do I detach a machine learning model from a query pipeline?
  - id: updateAssociationPosition
    intent: Move an ML model association in a pipeline
    question: Can I change the order in which an ML model runs in a query pipeline?
  - id: bulkGetAssociationsOfPipeline
    intent: Look up several ML associations by ID
    question: Can I fetch multiple ML model associations on a pipeline in one request?
  - id: validateMlAssociationOperation
    intent: Validate a machine learning association
    question: Is a single machine learning association operation accepted for a query pipeline?
  phrasing_ops: 10
  slug: coveo-machine-learning-associations-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Machine Learning Models API from Coveo — 6 operation(s) for machine learning models.
  name: Coveo Machine Learning Models API
  phrasing_intents:
  - id: getModel
    intent: View a machine learning model
    question: What are the configuration and status of a machine learning model?
  - id: updateModelInformationById
    intent: Update a machine learning model's configuration
    question: How do I change the filter or export period on an existing machine learning model?
  - id: unregisterById
    intent: Delete a machine learning model by ID
    question: How do I delete a machine learning model when I know its ID?
  - id: register
    intent: Create a machine learning model
    question: How do I create a new machine learning model for an engine?
  - id: listModels
    intent: List machine learning models
    question: Which machine learning models exist in my organization?
  - id: getModelDetailsById
    intent: Get detailed information about one model
    question: What are the full details of a single machine learning model?
  - id: listModelsWithDetails
    intent: List all models with details
    question: Can I get a complete list of every machine learning model with its details?
  - id: unregister
    intent: Delete a machine learning model by name
    question: How do I delete a machine learning model when I only know its name?
  phrasing_ops: 8
  slug: coveo-machine-learning-models-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Mappings API from Coveo — 11 operation(s) for mappings.
  name: Coveo Mappings API
  phrasing_intents:
  - id: getMappingsConfiguration
    intent: Show a source's mapping configuration
    question: What mappings are currently configured for my source?
  - id: updateMappingsConfiguration
    intent: Update a source's mapping configuration
    question: How do I change the common mappings of a source?
  - id: getMappingTypeSettings
    intent: List mappings for one item type
    question: Which fields are mapped for a particular item type like videos?
  - id: updateMappingTypeSettings
    intent: Update mappings for one item type
    question: How do I change the mappings for a single item type?
  - id: deleteMappingType
    intent: Delete mappings for one item type
    question: How do I remove mappings for a single item type?
  - id: getMappingTypeSettingsRule
    intent: Show one mapping rule for an item type
    question: What does a specific mapping rule for an item type say?
  - id: updateMappingTypeSettingsRule
    intent: Update one mapping rule for an item type
    question: How do I change a single rule in a type-specific mapping?
  - id: deleteMappingTypeSettingsRule
    intent: Delete one mapping rule for an item type
    question: How do I remove a single rule from a type-specific mapping?
  phrasing_ops: 22
  slug: coveo-mappings-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Metadata API from Coveo — 2 operation(s) for metadata.
  name: Coveo Metadata API
  phrasing_intents:
  - id: getSourceMetadataReport
    intent: Download a source's metadata report
    question: How do I download the metadata report for a source?
  - id: createMetadataReport
    intent: Request a new metadata report for a source
    question: How do I request a fresh metadata report for a source?
  - id: getSourceMetadataStatus
    intent: Check the status of a source's metadata reports
    question: Is the metadata report for a source finished?
  phrasing_ops: 3
  slug: coveo-metadata-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  description: The Metrics API - Version 14 API from Coveo — 4 operation(s) for metrics api - version 14.
  name: Coveo Metrics API - Version 14 API
  phrasing_intents:
  - id: get__v14_metrics_{metricName}
    intent: Get a deprecated usage metric
    question: Is the old v14 endpoint for a single usage metric still available?
  - id: get__v14_metrics
    intent: List all deprecated usage metrics
    question: Can I still list all usage metrics through the deprecated v14 endpoint?
  - id: get__v14_metrics_monitoring_health
    intent: Health check for the deprecated metrics service
    question: Is the deprecated v14 metrics service up?
  - id: get__v14_metrics_status
    intent: Get the deprecated metrics service status
    question: What is the status of the deprecated v14 metrics service?
  phrasing_ops: 4
  slug: coveo-metrics-api-version-14-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  description: The Metrics API - Version 15 API from Coveo — 4 operation(s) for metrics api - version 15.
  name: Coveo Metrics API - Version 15 API
  phrasing_intents:
  - id: get__v15_metrics_{metricName}
    intent: Get a usage analytics metric
    question: How do I read a specific usage metric by name?
  - id: get__v15_metrics
    intent: List all usage metrics
    question: Which usage metrics does the service expose?
  - id: get__v15_metrics_monitoring_health
    intent: Check the metrics service health
    question: Is the usage metrics service up?
  - id: get__v15_metrics_status
    intent: Get the metrics service status
    question: What is the current status of the usage metrics service?
  phrasing_ops: 4
  slug: coveo-metrics-api-version-15-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Model Associations API from Coveo — 1 operation(s) for model associations.
  name: Coveo Model Associations API
  phrasing_intents:
  - id: getAssociations
    intent: List machine learning associations for a pipeline
    question: Which machine learning associations are configured on a query pipeline?
  phrasing_ops: 1
  slug: coveo-model-associations-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Model Detailed Info API from Coveo — 1 operation(s) for model detailed info.
  name: Coveo Model Detailed Info API
  phrasing_intents:
  - id: getModelDetailedInfo
    intent: Get a machine learning model's detailed info
    question: What does a specific machine learning model configuration contain?
  phrasing_ops: 1
  slug: coveo-model-detailed-info-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Model Listing API from Coveo — 1 operation(s) for model listing.
  name: Coveo Model Listing API
  phrasing_intents:
  - id: getModels
    intent: List machine learning models by engine ID
    question: Which machine learning models exist in my organization?
  - id: getModels_1
    intent: List machine learning models by ID or name
    question: Can I look up machine learning models by their registration ID?
  phrasing_ops: 2
  slug: coveo-model-listing-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Organization Access API from Coveo — 2 operation(s) for organization access.
  name: Coveo Organization Access API
  phrasing_intents:
  - id: getGroupsWithSpecificPrivilegeAccessLevels
    intent: List groups with a privilege access level
    question: Which groups in my organization have a given privilege access level?
  - id: getApiKeysWithSpecificPrivilegeAccessLevels
    intent: List API keys with a privilege access level
    question: Which API keys in my organization have a given privilege access level?
  phrasing_ops: 2
  slug: coveo-organization-access-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Organization Api Keys Templates API from Coveo — 3 operation(s) for organization api keys templates.
  name: Coveo Organization Api Keys Templates API
  phrasing_intents:
  - id: getOrganizationApiKeyTemplates
    intent: List API key templates in an organization
    question: Which API key templates are available in my organization?
  - id: getOrganizationApiKeyTemplate
    intent: Show one API key template
    question: What does a specific API key template contain?
  - id: getApiKeyTemplatesEligibility
    intent: Check which API key templates I can create
    question: Which API key templates am I allowed to create?
  phrasing_ops: 3
  slug: coveo-organization-api-keys-templates-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Organization Endpoints Monitoring API from Coveo — 4 operation(s) for organization endpoints monitoring.
  name: Coveo Organization Endpoints Monitoring API
  phrasing_intents:
  - id: getRegionUsage
    intent: Get an organization's usage per region
    question: How much usage has my organization had in each region?
  - id: getSearchHubUsage
    intent: Get search hub usage for an organization
    question: How are my search hubs performing in terms of usage?
  - id: getEndpointUsage
    intent: Get endpoint usage for an organization
    question: How much usage have my endpoints had?
  - id: getCustomerEndpointUsageStatus
    intent: Get customer endpoint readiness status
    question: Are my customer endpoints ready to use?
  phrasing_ops: 4
  slug: coveo-organization-endpoints-monitoring-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Organization Global Configuration API from Coveo — 2 operation(s) for organization global configuration.
  name: Coveo Organization Global Configuration API
  phrasing_intents:
  - id: getOrganizationGlobalConfigurations
    intent: List global configurations for all organizations
    question: Which global configurations are set across all my organizations?
  - id: getOrganizationGlobalConfiguration
    intent: Get one organization's global configuration
    question: What global configuration does a specific organization have?
  phrasing_ops: 2
  slug: coveo-organization-global-configuration-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Organization Invites API from Coveo — 1 operation(s) for organization invites.
  name: Coveo Organization Invites API
  phrasing_intents:
  - id: getOrganizationInvites
    intent: List pending organization invites
    question: Who has been invited to my Coveo organization?
  phrasing_ops: 1
  slug: coveo-organization-invites-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Organization Members API from Coveo — 4 operation(s) for organization members.
  name: Coveo Organization Members API
  phrasing_intents:
  - id: getOrganizationMembers
    intent: List members of an organization
    question: Who are the members of my Coveo organization?
  - id: updateOrganizationMembers
    intent: Add or remove members from an organization
    question: How do I add a new user to my organization?
  - id: getOrganizationMember
    intent: Show one organization member
    question: What are the details of a specific user in my organization?
  - id: updateOrganizationMember
    intent: Update an organization member
    question: How do I change a user's email or groups in an organization?
  - id: deleteOrganizationMember
    intent: Remove a user from an organization
    question: How do I remove a user from my organization?
  - id: getMemberGroups
    intent: List the groups a member belongs to
    question: Which groups does a particular user belong to?
  - id: getOrganizationMemberPrivileges_2
    intent: List privileges of the current user
    question: What privileges does the signed-in user have on an organization?
  phrasing_ops: 7
  slug: coveo-organization-members-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Organization Privileges API from Coveo — 5 operation(s) for organization privileges.
  name: Coveo Organization Privileges API
  phrasing_intents:
  - id: getOrganizationMemberPrivileges
    intent: List the privileges of an access token
    question: What privileges does a given access token have in my organization?
  - id: getOrganizationMemberPrivilegesUsingPost
    intent: Check an access token's privileges via POST
    question: Is there a POST form of the access token privileges lookup?
  - id: getOrganizationPrivileges
    intent: List all possible privileges in an organization
    question: Which privileges can be granted to members in my organization?
  - id: getPlatformTokenPrivileges
    intent: List possible platform token privileges
    question: What privileges can a platform token have in my organization?
  - id: getOrganizationMemberPrivileges_1
    intent: List the privileges of the current member
    question: What privileges does the member I'm signed in as have?
  - id: getApiKeyPrivileges
    intent: List possible API key privileges
    question: Which privileges can an API key be granted in my organization?
  phrasing_ops: 6
  slug: coveo-organization-privileges-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Organization Realms API from Coveo — 2 operation(s) for organization realms.
  name: Coveo Organization Realms API
  phrasing_intents:
  - id: updateRealmsInGroups
    intent: Update a realm's groups and identity provider
    question: How do I change which groups a realm applies to?
  - id: getOrganizationRealms
    intent: List an organization's realms
    question: Which realms exist in my organization?
  - id: addRealmsToGroups
    intent: Add a realm for groups
    question: How do I add a new realm to a set of groups?
  phrasing_ops: 3
  slug: coveo-organization-realms-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Organizations API from Coveo — 14 operation(s) for organizations.
  name: Coveo Organizations API
  phrasing_intents:
  - id: getOrganization
    intent: Get an organization
    question: What are the details of a specific organization?
  - id: updateOrganization
    intent: Rename or reassign an organization
    question: How do I rename an organization?
  - id: deleteOrganization
    intent: Delete an organization
    question: How do I delete an organization?
  - id: setServingExperiment
    intent: Allow or disallow serving experiments
    question: Can I turn on serving experiments for an organization?
  - id: getOrganizations
    intent: List organizations
    question: Which organizations do I have access to?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization?
  - id: resumeOrganization
    intent: Resume a paused organization
    question: How do I resume an organization that was paused?
  - id: launchProvisioning
    intent: Provision an organization
    question: How do I launch provisioning for an organization?
  phrasing_ops: 24
  slug: coveo-organizations-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Passages Alpha API from Coveo — 1 operation(s) for passages alpha.
  name: Coveo Passages Alpha API
  phrasing_intents:
  - id: debugRetrievePassageAlpha
    intent: Debug how passages were retrieved for a query
    question: How do I see why a passage wasn't retrieved for my query?
  phrasing_ops: 1
  slug: coveo-passages-alpha-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Passages V3 API from Coveo — 1 operation(s) for passages v3.
  name: Coveo Passages V3 API
  phrasing_intents:
  - id: retrievePassageV3
    intent: Retrieve passages for a query
    question: How do I get the passages that answer a particular query?
  phrasing_ops: 1
  slug: coveo-passages-v3-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Pipelines API from Coveo — 8 operation(s) for pipelines.
  name: Coveo Pipelines API
  phrasing_intents:
  - id: listQueryPipelinesV1
    intent: List query pipelines
    question: Which query pipelines exist in my organization?
  - id: createQueryPipelineV1
    intent: Create a query pipeline
    question: How do I create a new query pipeline?
  - id: getQueryPipelineV1
    intent: Get a query pipeline
    question: What statements does a specific query pipeline contain?
  - id: updateQueryPipeline
    intent: Update a query pipeline
    question: How do I rename an existing query pipeline?
  - id: deleteQueryPipeline
    intent: Delete a query pipeline
    question: How do I delete a query pipeline?
  - id: v1CopyQueryPipeline
    intent: Copy a query pipeline
    question: How do I duplicate an existing query pipeline?
  - id: swapQueryPipelineNames
    intent: Swap two query pipeline names
    question: How do I swap the names of two query pipelines?
  - id: bulkGetPipelines
    intent: Get several query pipelines by ID
    question: Can I fetch multiple query pipelines in one request?
  phrasing_ops: 11
  slug: coveo-pipelines-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Platform Tokens API from Coveo — 1 operation(s) for platform tokens.
  name: Coveo Platform Tokens API
  phrasing_intents:
  - id: generatePlatformToken
    intent: Generate a platform token
    question: How do I get a platform token for my organization?
  phrasing_ops: 1
  slug: coveo-platform-tokens-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Predictive Query Suggest Configuration API from Coveo — 1 operation(s) for predictive query suggest configuration.
  name: Coveo Predictive Query Suggest Configuration API
  phrasing_intents:
  - id: createModel
    intent: Create a predictive query suggest model
    question: How do I create a predictive query suggest model that learns from usage analytics?
  phrasing_ops: 1
  slug: coveo-predictive-query-suggest-configuration-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Privilege Evaluator API from Coveo — 2 operation(s) for privilege evaluator.
  name: Coveo Privilege Evaluator API
  phrasing_intents:
  - id: evaluate
    intent: Evaluate a privilege request
    question: Can I check whether a user has a particular global privilege?
  - id: evaluateGeneralAccess
    intent: Evaluate general access to an organization
    question: Can I check a user's general access to an organization?
  phrasing_ops: 2
  slug: coveo-privilege-evaluator-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Product Suggest Configurations API from Coveo — 1 operation(s) for product suggest configurations.
  name: Coveo Product Suggest Configurations API
  phrasing_intents:
  - id: get_2
    intent: Get a product suggest configuration
    question: What does a product suggest configuration look like for a tracking ID?
  - id: update_2
    intent: Update a product suggest configuration
    question: How do I change the query settings of a product suggest configuration?
  - id: create_1
    intent: Create a product suggest configuration
    question: How do I create a product suggest configuration for search suggestions?
  - id: delete_2
    intent: Delete a product suggest configuration
    question: How do I delete a product suggest configuration?
  phrasing_ops: 4
  slug: coveo-product-suggest-configurations-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Projects API from Coveo — 9 operation(s) for projects.
  name: Coveo Projects API
  phrasing_intents:
  - id: getProject
    intent: Get a project
    question: How do I look up one project by its ID?
  - id: updateProject
    intent: Update a project
    question: Can I rename a project or change its description?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project?
  - id: addResourceToProject
    intent: Add a resource to a project
    question: How do I add a source or index to a project?
  - id: removeResourceFromProject
    intent: Remove a resource from a project
    question: How do I detach a source from a project?
  - id: getProjects
    intent: List projects in an organization
    question: Which projects exist in my organization?
  - id: createProject
    intent: Create a project
    question: How do I create a new project?
  - id: setResourceProjectIds
    intent: Set project IDs on a resource
    question: How do I attach a project ID to a page or folder?
  phrasing_ops: 14
  slug: coveo-projects-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Property API API from Coveo — 2 operation(s) for property api.
  name: Coveo Property API
  phrasing_intents:
  - id: getProperty
    intent: Get an analytics property
    question: What timezone and currency does a tracking property use?
  - id: updateProperty
    intent: Update an analytics property
    question: How do I change the default timezone of a tracking property?
  - id: createProperty
    intent: Create an analytics property
    question: How do I add a new tracking property to an organization?
  - id: deleteProperty
    intent: Delete an analytics property
    question: How do I remove a tracking property?
  - id: listProperties
    intent: List all analytics properties
    question: Which tracking properties exist in my organization?
  - id: queryProperties
    intent: Query analytics properties
    question: How do I find analytics properties by tracking ID?
  phrasing_ops: 6
  slug: coveo-property-api-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Public Listing Page API API from Coveo — 4 operation(s) for public listing page api.
  name: Coveo Public Listing Page API
  phrasing_intents:
  - id: bulkUpdate_1
    intent: Update several commerce listing pages at once
    question: How do I edit many listing pages in one request?
  - id: bulkDelete
    intent: Delete several commerce listing pages at once
    question: Can I remove multiple listing pages in a single call?
  - id: bulkCreate_1
    intent: Create several commerce listing pages at once
    question: Can I add many listing pages to a listing in one request?
  - id: getAll_2
    intent: List all listing pages for a tracking ID
    question: Which listing pages exist for a given tracking ID?
  phrasing_ops: 4
  slug: coveo-public-listing-page-api-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Query Configurations API from Coveo — 1 operation(s) for query configurations.
  name: Coveo Query Configurations API
  phrasing_intents:
  - id: get_1
    intent: Get a commerce query configuration
    question: What does the search or listing query configuration look like for a tracking target?
  - id: update_1
    intent: Update a commerce query configuration
    question: How do I change the search results per page for a listing?
  - id: create
    intent: Create a commerce query configuration
    question: How do I set up a new listing query configuration?
  - id: delete_1
    intent: Delete a commerce query configuration
    question: How do I remove a listing query configuration?
  phrasing_ops: 4
  slug: coveo-query-configurations-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Query Logs API from Coveo — 2 operation(s) for query logs.
  name: Coveo Query Logs API
  phrasing_intents:
  - id: getQueryLogs
    intent: Get query logs for a hub
    question: How do I pull the query logs for a search hub?
  - id: getQueryLogsWithPathParam
    intent: Get query logs for a hub via path
    question: Can I pass the hub name in the path instead of the query?
  phrasing_ops: 2
  slug: coveo-query-logs-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Raw Metrics API from Coveo — 4 operation(s) for raw metrics.
  name: Coveo Raw Metrics API
  phrasing_intents:
  - id: listRawMetrics
    intent: List raw usage metrics available for a hub
    question: Which raw usage metrics can I assign to a search hub?
  - id: getRawMetricsForMonth
    intent: Get raw usage metrics for a month
    question: How many queries did each search hub get last month?
  - id: getDailyRawMetrics
    intent: Get daily raw values for a hub and metric
    question: What were the daily values of a raw metric for one search hub?
  - id: getMonthlyRawMetrics
    intent: Get monthly raw values for a hub and metric
    question: What were the monthly totals of a raw metric for one search hub?
  phrasing_ops: 4
  slug: coveo-raw-metrics-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  description: The Reader Account API - Version 15 API from Coveo — 9 operation(s) for reader account api - version 15.
  name: Coveo Reader Account API - Version 15 API
  phrasing_intents:
  - id: post__v15_admin_snowflake_readeraccounts
    intent: Create a Snowflake reader account
    question: How do I set up a reader account for a Snowflake warehouse?
  - id: get__v15_admin_snowflake_users
    intent: List users in a Snowflake reader account
    question: Which users have been added to my Snowflake reader account?
  - id: post__v15_admin_snowflake_users
    intent: Add a user to a Snowflake reader account
    question: How do I add a new user to a Snowflake reader account?
  - id: get__v15_admin_snowflake_readeraccount
    intent: Get a Snowflake reader account's state
    question: Is my Snowflake reader account ready to use?
  - id: delete__v15_admin_snowflake_readeraccount
    intent: Delete a Snowflake reader account
    question: How do I tear down a Snowflake reader account?
  - id: get__v15_admin_snowflake_users_{snowflakeUser}
    intent: Get one user in a Snowflake reader account
    question: What are the details of a single user in my reader account?
  - id: delete__v15_admin_snowflake_users_{snowflakeUser}
    intent: Delete a user from a Snowflake reader account
    question: How do I remove a user from a Snowflake reader account?
  - id: get__v15_admin_snowflake_creditusage
    intent: Get Snowflake reader account credit usage
    question: How many compute credits has my reader account used?
  phrasing_ops: 13
  slug: coveo-reader-account-api-version-15-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Recommendations API from Coveo — 2 operation(s) for recommendations.
  name: Coveo Recommendations API
  phrasing_intents:
  - id: recommendations
    intent: Get product recommendations for a slot
    question: How do I show recommended products for a shopper on a storefront page?
  - id: recommendationsPreview
    intent: Preview a recommendations strategy
    question: Can I test a recommendations strategy on specific products before going live?
  phrasing_ops: 2
  slug: coveo-recommendations-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Recommendations Configuration API from Coveo — 7 operation(s) for recommendations configuration.
  name: Coveo Recommendations Configuration API
  phrasing_intents:
  - id: getSlotConfiguration
    intent: Get one product recommendation slot
    question: What strategy and headlines does a specific product recommendation slot use?
  - id: updateSlotConfiguration
    intent: Update a product recommendation slot
    question: How do I change the strategy or headlines of an existing product recommendation slot?
  - id: deleteSlotConfiguration
    intent: Delete a product recommendation slot
    question: How do I remove a product recommendation slot I no longer use?
  - id: getSlotSettings
    intent: Get a product recommendation slot's settings
    question: What settings does a product recommendation slot currently have?
  - id: updateSlotSettings
    intent: Update a product recommendation slot's settings
    question: How do I change the settings of an existing product recommendation slot?
  - id: getGlobalQueryConfiguration
    intent: Get the global query configuration
    question: What global query settings apply across all product recommendation slots?
  - id: updateGlobalQueryConfiguration
    intent: Update the global query configuration
    question: How do I change the global query settings that apply to all product recommendation slots?
  - id: getSlotConfigurations
    intent: List product recommendation slots
    question: Which product recommendation slots exist in my organization?
  phrasing_ops: 12
  slug: coveo-recommendations-configuration-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Region Configuration API from Coveo — 2 operation(s) for region configuration.
  name: Coveo Region Configuration API
  phrasing_intents:
  - id: getAllRegionConfigurations
    intent: List available region configurations
    question: Which regions can I access Coveo Cloud from?
  - id: getRegionConfiguration
    intent: Show one region's configuration
    question: What does a specific region configuration contain?
  phrasing_ops: 2
  slug: coveo-region-configuration-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Relevance Generative Answering Configuration API from Coveo — 1 operation(s) for relevance generative answering configuration.
  name: Coveo Relevance Generative Answering Configuration API
  phrasing_intents:
  - id: getRelevanceGenerativeAnsweringPreview
    intent: Preview documents for a generative answering model
    question: How many documents would a generative answering model get from my sources?
  phrasing_ops: 1
  slug: coveo-relevance-generative-answering-configuration-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  description: The Reports API - Version 14 API from Coveo — 5 operation(s) for reports api - version 14.
  name: Coveo Reports API - Version 14 API
  phrasing_intents:
  - id: get__v14_reports
    intent: List persisted reports
    question: Which saved reports exist in my organization?
  - id: post__v14_reports
    intent: Create a persisted report
    question: How do I save a new explorer report?
  - id: get__v14_reports_{reportId}
    intent: Get a persisted report
    question: What configuration does a saved report have?
  - id: put__v14_reports_{reportId}
    intent: Update a persisted report
    question: How do I rename an existing report?
  - id: delete__v14_reports_{reportId}
    intent: Delete a persisted report
    question: How do I delete a saved report?
  - id: get__v14_reports_monitoring_health
    intent: Check the reports service health
    question: Is the reports service up?
  - id: get__v14_reports_status
    intent: Get the reports service status
    question: What is the current status of the reports service?
  - id: get__v14_reports_{reportId}_users
    intent: List users allowed to view a report
    question: Who has access to a particular saved report?
  phrasing_ops: 9
  slug: coveo-reports-api-version-14-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  description: The Reports API - Version 15 API from Coveo — 8 operation(s) for reports api - version 15.
  name: Coveo Reports API - Version 15 API
  phrasing_intents:
  - id: get__v15_reports
    intent: List persisted analytics reports
    question: Which saved reports exist in my organization?
  - id: post__v15_reports
    intent: Create a saved report
    question: How do I save a new analytics explorer or dashboard?
  - id: get__v15_reports_{reportId}
    intent: Get a saved report
    question: What configuration does a saved report have?
  - id: put__v15_reports_{reportId}
    intent: Update a saved report
    question: How do I change the filters on a saved report?
  - id: delete__v15_reports_{reportId}
    intent: Delete a saved report
    question: How do I remove a saved report?
  - id: get__v15_reports_{reportId}_access
    intent: List who can view a saved report
    question: Who has access to a particular saved report?
  - id: put__v15_reports_{reportId}_access
    intent: Set who can view a saved report
    question: How do I make a saved report private?
  - id: get__v15_reports_monitoring_health
    intent: Check the reports service health
    question: Is the reports service up?
  phrasing_ops: 13
  slug: coveo-reports-api-version-15-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Resources API from Coveo — 1 operation(s) for resources.
  name: Coveo Resources API
  phrasing_intents:
  - id: getAllResourcesDetailsByResourceType
    intent: List resources of a given type
    question: Which sources and indexes exist in my organization?
  phrasing_ops: 1
  slug: coveo-resources-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Rest API from Coveo — 6 operation(s) for rest.
  name: Coveo Rest API
  phrasing_intents:
  - id: get-search-page-interface-html
    intent: Get a search page interface as HTML
    question: Can I fetch a search page interface as HTML for a custom embed?
  - id: get-search-page-manifest-v1
    intent: Get a search page manifest
    question: Can I get detailed manifest information for a search page?
  - id: get-search-page-interface-token
    intent: Get a search page search token
    question: Where do I get the search token for a search page interface?
  - id: get-search-page-interface-edit
    intent: Get the search page builder
    question: Can I open the interface builder for a search page?
  - id: get-search-page-interface-loader
    intent: Get the search page loader
    question: What loader script does a search page return?
  - id: get-search-page-interface-login
    intent: Get the search page login page
    question: Can I get the login page for a search page interface?
  phrasing_ops: 6
  slug: coveo-rest-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Result rankings API from Coveo — 8 operation(s) for result rankings.
  name: Coveo Result rankings API
  phrasing_intents:
  - id: listResultRankingRules
    intent: List a query pipeline's result ranking rules
    question: Which ranking rules are in my search pipeline?
  - id: createResultRankingRule
    intent: Create a result ranking rule
    question: How do I add a new ranking rule to a query pipeline?
  - id: getResultRankingRule
    intent: Get a result ranking rule
    question: What does one ranking rule in my pipeline contain?
  - id: updateResultRankingRule
    intent: Update a result ranking rule
    question: How do I change an existing ranking rule?
  - id: deleteResultRankingRule
    intent: Delete a result ranking rule
    question: How do I remove a ranking rule from a pipeline?
  - id: bulkGetResultRankingOperation
    intent: Bulk get result ranking rules
    question: Can I fetch several ranking rules in one call?
  - id: bulkDeleteRankingRules
    intent: Bulk delete result ranking rules
    question: How do I delete many ranking rules from a pipeline at once?
  - id: copyResultRankingRule
    intent: Copy ranking rules to another pipeline
    question: How do I copy ranking rules from one pipeline to another?
  phrasing_ops: 11
  slug: coveo-result-rankings-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Salesforce Organizations API from Coveo — 3 operation(s) for salesforce organizations.
  name: Coveo Salesforce Organizations API
  phrasing_intents:
  - id: flushCache
    intent: Clear the cached schema for a Salesforce org
    question: How do I clear the cached Salesforce schema for a Salesforce org?
  - id: loadObjects
    intent: Load Salesforce object data for a list of objects
    question: How do I load the object data for a list of Salesforce objects?
  - id: loadOrganization
    intent: Load the organization data for a Salesforce org
    question: How do I load the organization data for a Salesforce org?
  phrasing_ops: 3
  slug: coveo-salesforce-organizations-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Salesforce Source Configuration API from Coveo — 7 operation(s) for salesforce source configuration.
  name: Coveo Salesforce Source Configuration API
  phrasing_intents:
  - id: getSchema
    intent: Get the Salesforce object and field schema
    question: What objects and fields does the Salesforce source configuration expose?
  - id: refreshSchema
    intent: Refresh the Salesforce object and field schema
    question: How do I reload the Salesforce schema after changes?
  - id: parseOTG
    intent: Parse an ObjectsToGet list into a schema
    question: How do I turn an ObjectsToGet list into a schema?
  - id: getDefaultObjects
    intent: List the default Salesforce objects
    question: Which Salesforce objects are included by default?
  - id: refreshObjects
    intent: Refresh the Salesforce object list
    question: How do I refresh the list of Salesforce objects?
  - id: getFields
    intent: Get the fields of a Salesforce object
    question: What fields does a given Salesforce object have?
  - id: refreshFields
    intent: Refresh the fields of a Salesforce object
    question: How do I refresh the fields of one Salesforce object?
  - id: generateOTG
    intent: Generate an ObjectsToGet list from a schema
    question: How do I generate an ObjectsToGet list from the schema?
  phrasing_ops: 10
  slug: coveo-salesforce-source-configuration-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Salesforce Sources API from Coveo — 1 operation(s) for salesforce sources.
  name: Coveo Salesforce Sources API
  phrasing_intents:
  - id: getSalesforceDefaultObjectsToGet
    intent: List default Salesforce objects for a source
    question: Which Salesforce objects does a new source include by default?
  phrasing_ops: 1
  slug: coveo-salesforce-sources-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Salesforce Trial API from Coveo — 2 operation(s) for salesforce trial.
  name: Coveo Salesforce Trial API
  phrasing_intents:
  - id: getLicenseStatus
    intent: Check the Salesforce trial license status
    question: Is the Salesforce trial license for my organization still active?
  - id: getProvisioningStatus
    intent: Check Salesforce trial provisioning status
    question: Has the trial org been provisioned in Salesforce yet?
  phrasing_ops: 2
  slug: coveo-salesforce-trial-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Saml Identity Providers API from Coveo — 4 operation(s) for saml identity providers.
  name: Coveo Saml Identity Providers API
  phrasing_intents:
  - id: getIdentityProvider
    intent: Show the SAML identity provider
    question: Which SAML identity provider is configured for my organization?
  - id: updateIdentityProvider
    intent: Update a SAML identity provider
    question: How do I change the issuer URL of an existing SAML identity provider?
  - id: createIdentityProvider
    intent: Create a SAML identity provider
    question: How do I add a new SAML identity provider to an organization?
  - id: deleteIdentityProvider
    intent: Delete a SAML identity provider
    question: How do I remove a SAML identity provider from an organization?
  - id: getRealmsForSamlIdentityProvider
    intent: List realms of a SAML identity provider
    question: Which realms are tied to a SAML identity provider?
  - id: isSamlIdentityProviderEnabled
    intent: Check whether any SAML identity provider exists
    question: Does my organization have any SAML identity provider configured?
  - id: getAvailableSamlIdentityProviders
    intent: List SAML identity providers I can manage
    question: Which SAML identity providers can I manage in my organization?
  phrasing_ops: 7
  slug: coveo-saml-identity-providers-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Search API from Coveo — 4 operation(s) for search.
  name: Coveo Search API
  phrasing_intents:
  - id: search
    intent: Search products for a shopper
    question: How do I find products on my commerce site for a shopper's query?
  - id: redirect
    intent: Get a redirect for a shopper query
    question: Can I return a redirect instead of results when a shopper's query matches a redirect rule?
  - id: querySuggest
    intent: Suggest queries for search autocomplete
    question: What queries would shoppers likely type next when they start a search?
  - id: productSuggest
    intent: Suggest products as the shopper types
    question: How do I show product suggestions while a shopper is typing?
  phrasing_ops: 4
  slug: coveo-search-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Search Configurations API from Coveo — 1 operation(s) for search configurations.
  name: Coveo Search Configurations API
  phrasing_intents:
  - id: getGlobal
    intent: Get the organization's global search configuration
    question: What does the global search configuration look like for my organization?
  - id: updateGlobal
    intent: Update the organization's global search configuration
    question: How do I change the global search rules for my organization?
  phrasing_ops: 2
  slug: coveo-search-configurations-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Search Hub Entitlement Sync API from Coveo — 1 operation(s) for search hub entitlement sync.
  name: Coveo Search Hub Entitlement Sync API
  phrasing_intents:
  - id: triggerSearchHubEntitlementSyncJob
    intent: Sync search hub entitlements
    question: How do I trigger the search hub entitlement sync job?
  phrasing_ops: 1
  slug: coveo-search-hub-entitlement-sync-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Search Hubs API from Coveo — 3 operation(s) for search hubs.
  name: Coveo Search Hubs API
  phrasing_intents:
  - id: createSearchHub
    intent: Create a search hub for usage metrics
    question: How do I create a search hub to track usage metrics?
  - id: listSearchHubs
    intent: List search hubs for usage metrics
    question: Which search hubs exist in my organization for usage metrics?
  - id: deleteSearchHub
    intent: Delete a search hub
    question: How do I delete a search hub I no longer track?
  - id: getSearchHub
    intent: Get a search hub's usage metrics settings
    question: What bucket and description does a search hub use?
  - id: updateSearchHub
    intent: Update a search hub's usage metrics settings
    question: How do I rename a search hub or change its description?
  - id: updateSearchHubBucket
    intent: Set a search hub's usage bucket
    question: How do I put an existing search hub into a different usage bucket?
  phrasing_ops: 6
  slug: coveo-search-hubs-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Search Interface API from Coveo — 2 operation(s) for search interface.
  name: Coveo Search Interface API
  phrasing_intents:
  - id: get-interface-html
    intent: Get a search interface as HTML
    question: How do I get a search interface rendered as an HTML page?
  - id: post-manifest
    intent: Get a search interface manifest
    question: What does a search interface's manifest contain?
  phrasing_ops: 2
  slug: coveo-search-interface-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Search Page Configuration API from Coveo — 8 operation(s) for search page configuration.
  name: Coveo Search Page Configuration API
  phrasing_intents:
  - id: get-all-search-page-interfaces
    intent: List all search page interfaces
    question: Which search page interfaces exist in my Coveo organization?
  - id: create-search-page-interface
    intent: Create a search page interface
    question: How do I create a new search page interface with facets and sort criteria?
  - id: get-project-search-page-interfaces
    intent: List search page interfaces in a project
    question: What search page interfaces are available in a specific project?
  - id: get-search-page-interface
    intent: Get a search page interface
    question: How do I view the layout and settings of one search page interface?
  - id: update-search-page-interface
    intent: Update a search page interface
    question: How do I change the facets or sort criteria on an existing search page interface?
  - id: delete-search-page-interface
    intent: Delete a search page interface
    question: How do I delete a search page interface I no longer need?
  - id: get-search-page-interface-access
    intent: Get a search page interface's access configuration
    question: Who currently has access to a given search page interface?
  - id: update-search-page-interface-access
    intent: Update a search page interface's access configuration
    question: How do I change the access configuration of a search page interface?
  phrasing_ops: 14
  slug: coveo-search-page-configuration-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: Manage Classic hosted search pages
  name: Coveo Search Pages API
  phrasing_intents:
  - id: getRestOrganizationsByOrganizationIDPages
    intent: List search pages in an organization
    question: Which hosted search pages exist in my Coveo Cloud organization?
  - id: postRestOrganizationsByOrganizationIDPages
    intent: Create a hosted search page
    question: How do I create a new empty search page for my organization?
  - id: postRestOrganizationsByOrganizationIDPagesIds
    intent: Look up hosted search pages by id
    question: Can I fetch several hosted search pages in one request by their ids?
  - id: getRestOrganizationsByOrganizationIDPagesProjectId
    intent: List hosted search pages by project id
    question: Which hosted search pages belong to a given project?
  - id: getRestOrganizationsByOrganizationIDPagesByPageID
    intent: Get a hosted search page
    question: How do I read the JSON definition of one hosted search page?
  - id: putRestOrganizationsByOrganizationIDPagesByPageID
    intent: Update a hosted search page's metadata
    question: Can I rename or retitle an existing hosted search page?
  - id: deleteRestOrganizationsByOrganizationIDPagesByPageID
    intent: Delete a hosted search page
    question: How do I delete a hosted search page?
  - id: getRestOrganizationsByOrganizationIDPagesByPageIDHeader
    intent: Get a hosted search page's header
    question: How do I read the header resources of a hosted search page?
  phrasing_ops: 17
  slug: coveo-search-pages-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Search V2 API from Coveo — 16 operation(s) for search v2.
  name: Coveo Search V2 API
  phrasing_intents:
  - id: searchUsingGet
    intent: Search an index with a GET request
    question: How do I search an index using a GET request with a simple keyword query?
  - id: searchUsingPost
    intent: Search an index with a POST body
    question: Can I send a long query expression in a JSON body instead of URL parameters?
  - id: planSearchUsingGet
    intent: Plan a search query
    question: How do I plan a search query before sending it?
  - id: planSearchUsingPost
    intent: Plan a search execution
    question: How do I plan what a search query will return before running it?
  - id: querySuggestGet
    intent: Get query suggestions for a typed prefix
    question: What suggestions come up when a user types a few letters into the search box?
  - id: querySuggestPost
    intent: Submit a search prefix for query suggestions
    question: How do I send a typed search prefix to get autocomplete suggestions?
  - id: facetSearch
    intent: Search values for a facet field
    question: What values exist for a given facet field?
  - id: fields
    intent: List all fields in the organization
    question: Which fields are available in my Coveo Cloud organization?
  phrasing_ops: 23
  slug: coveo-search-v2-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Search V3 API from Coveo — 14 operation(s) for search v3.
  name: Coveo Search V3 API
  phrasing_intents:
  - id: searchUsingPostV3
    intent: Search content across indexes
    question: How do I search documents in Coveo Cloud with a keyword query?
  - id: facetSearchV3
    intent: Search facet values for a field
    question: How do I suggest values for a field as a user types in a facet filter?
  - id: planSearchUsingPostV3
    intent: Plan a search query
    question: How do I plan a search query to run later?
  - id: querySuggestPostV3
    intent: Get query suggestions
    question: What suggestions come up when a user starts typing a search?
  - id: valuesPostV3
    intent: List values of a field
    question: What values exist for a field in my index?
  - id: valuesBatchPostV3
    intent: Get field values for several documents
    question: How do I get the values of a field across many documents at once?
  - id: documentV3
    intent: Get a document as JSON
    question: How do I fetch a document's full JSON representation?
  - id: dataStreamV3
    intent: Download a document's data stream
    question: How do I download the raw file data of a document?
  phrasing_ops: 14
  slug: coveo-search-v3-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  description: The Secure Data Sharing API - Version 15 API from Coveo — 2 operation(s) for secure data sharing api - version 15.
  name: Coveo Secure Data Sharing API - Version 15 API
  phrasing_intents:
  - id: get__v15_admin_snowflake_securedatasharing_accounts
    intent: List Snowflake accounts in secure data sharing
    question: Which Snowflake accounts are currently sharing data with my Coveo organization?
  - id: post__v15_admin_snowflake_securedatasharing_accounts
    intent: Add a Snowflake account to secure data sharing
    question: How do I let a Snowflake account share data with my organization?
  - id: delete__v15_admin_snowflake_securedatasharing_accounts
    intent: Remove a Snowflake account from secure data sharing
    question: How do I stop a Snowflake account from sharing data with my organization?
  - id: get__v15_admin_snowflake_securedatasharing_regions
    intent: List allowed Snowflake regions for secure data sharing
    question: Which Snowflake regions can I use for secure data sharing?
  phrasing_ops: 4
  slug: coveo-secure-data-sharing-api-version-15-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Security Cache API from Coveo — 18 operation(s) for security cache.
  name: Coveo Security Cache API
  phrasing_intents:
  - id: getScheduleById
    intent: Get a security cache schedule
    question: What refresh schedule is set up for my security cache?
  - id: updateSchedule_1
    intent: Update a security cache schedule
    question: How do I change the frequency of a security cache schedule?
  - id: refreshProvider
    intent: Refresh a security provider
    question: How do I force a security provider to re-sync its identities?
  - id: cancelProviderRefresh
    intent: Cancel a security provider refresh
    question: Can I stop a security provider refresh that is still in progress?
  - id: enableProviderDisabledEntities
    intent: Enable disabled entities on a security provider
    question: How do I re-enable all disabled identities on a security provider?
  - id: refresh
    intent: Refresh the security cache
    question: How do I force a full refresh of the security cache?
  - id: refreshEntity
    intent: Refresh one entity in the security cache
    question: How do I refresh a single identity in the security cache?
  - id: getParentEntities
    intent: Get parent entities of a security provider member
    question: Which parent identities contain a given security provider member?
  phrasing_ops: 19
  slug: coveo-security-cache-api
- baseURL: https://api.cloud.coveo.com/push/v1
  baseurl_source: contract
  description: Manage security identities in a security identity provider
  name: Coveo Security Identity API
  phrasing_intents:
  - id: putOrganizationsByOrganizationIdProvidersByProviderIdMappings
    intent: Add or update a security identity alias
    question: How do I map a security identity from another provider to an alias in a Push source?
  - id: deleteOrganizationsByOrganizationIdProvidersByProviderIdPermissions
    intent: Disable a security identity
    question: How do I remove a user or group from a secured Push source?
  - id: putOrganizationsByOrganizationIdProvidersByProviderIdPermissions
    intent: Add or update a security identity
    question: How do I push a single user or group into a secured Push source?
  - id: putOrganizationsByOrganizationIdProvidersByProviderIdPermissionsBatch
    intent: Manage a batch of security identities
    question: How do I push a batch of security identities in one request?
  - id: deleteOrganizationsByOrganizationIdProvidersByProviderIdPermissionsOlderthan
    intent: Disable old security identities
    question: How do I clean up security identities that were pushed before a certain point?
  phrasing_ops: 5
  slug: coveo-security-identity-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Security Providers API from Coveo — 5 operation(s) for security providers.
  name: Coveo Security Providers API
  phrasing_intents:
  - id: getSecurityProvider
    intent: Get one security provider
    question: How do I look up a single security provider by ID?
  - id: createOrUpdateSecurityProvider
    intent: Update a security provider's settings
    question: How do I change the parameters of an existing security provider?
  - id: removeSecurityProvider
    intent: Remove a security provider
    question: How do I remove a security provider from an organization?
  - id: getSecurityProviderRaw
    intent: Get a security provider's raw configuration
    question: How do I see the raw configuration of a security provider?
  - id: createOrUpdateSecurityProviderRaw
    intent: Update a security provider's raw configuration
    question: How do I update the raw configuration of a security provider?
  - id: getSecurityProviders
    intent: List all security providers
    question: Which security providers exist in my organization?
  - id: createSecurityProvider
    intent: Create a security provider
    question: How do I add a new security provider to an organization?
  - id: getSecurityProvidersByIdsWithFilter
    intent: Look up security providers by a batch of ids
    question: How do I fetch a specific batch of security providers by their ids in my organization?
  phrasing_ops: 9
  slug: coveo-security-providers-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Security Providers Schedules API from Coveo — 2 operation(s) for security providers schedules.
  name: Coveo Security Providers Schedules API
  phrasing_intents:
  - id: updateSchedule
    intent: Update a security provider refresh schedule
    question: Can I change how often a security provider is refreshed?
  - id: getSchedules
    intent: List a security provider's schedules
    question: Which schedules are configured for a security provider?
  phrasing_ops: 2
  slug: coveo-security-providers-schedules-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Semantic Encoder Configuration API from Coveo — 1 operation(s) for semantic encoder configuration.
  name: Coveo Semantic Encoder Configuration API
  phrasing_intents:
  - id: getSemanticEncoderPreview
    intent: Preview documents for a semantic encoder model
    question: How many documents would a semantic encoder model get from my sources?
  phrasing_ops: 1
  slug: coveo-semantic-encoder-configuration-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Setup API from Coveo — 1 operation(s) for setup.
  name: Coveo Setup API
  phrasing_intents:
  - id: setup
    intent: Set up Coveo for Commerce
    question: How do I create the commerce scaffolding for a new organization?
  phrasing_ops: 1
  slug: coveo-setup-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Smart Snippets Configuration API from Coveo — 3 operation(s) for smart snippets configuration.
  name: Coveo Smart Snippets Configuration API
  phrasing_intents:
  - id: getDocumentsCountPreview
    intent: Count documents meeting Smart Snippets criteria
    question: Which sources contain enough documents to build a Smart Snippets model?
  - id: getDocumentTypes
    intent: List document types a snippets model can use
    question: What record types are available for Smart Snippets training?
  - id: getContentFields
    intent: List content fields for a snippets document type
    question: Which fields can a snippets model extract content from?
  phrasing_ops: 3
  slug: coveo-smart-snippets-configuration-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Snapshot Access API from Coveo — 3 operation(s) for snapshot access.
  name: Coveo Snapshot Access API
  phrasing_intents:
  - id: getHasResourcesAccess
    intent: Check my access to a snapshot
    question: Do I have read or write access to a snapshot?
  - id: getMissingPrivilegeAccess
    intent: List missing privileges for snapshot access
    question: Which privileges am I missing to access a snapshot?
  - id: getAccessibleResourceTypes
    intent: List resource types I can snapshot
    question: Which resource types can I snapshot in an organization?
  phrasing_ops: 3
  slug: coveo-snapshot-access-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Snapshot API from Coveo — 10 operation(s) for snapshot.
  name: Coveo Snapshot API
  phrasing_intents:
  - id: pushSnapshot
    intent: Push a snapshot to another organization
    question: How do I send a snapshot from one organization to another?
  - id: dryrun
    intent: Preview applying a snapshot
    question: What would happen if I applied a snapshot to an organization without actually applying it?
  - id: apply
    intent: Apply a snapshot to an organization
    question: How do I apply a snapshot to an organization?
  - id: getAllSnapshots
    intent: List snapshots in an organization
    question: Which snapshots exist in my organization?
  - id: createSnapshot
    intent: Create a snapshot from a configuration
    question: How do I create a snapshot from a configuration object?
  - id: createSnapshotFromSelf
    intent: Create a snapshot of the current organization
    question: How do I back up my current organization as a snapshot?
  - id: createSnapshotFromFile
    intent: Create a snapshot from a configuration file
    question: How do I import a snapshot from a JSON or ZIP file?
  - id: getSnapshot
    intent: Show a snapshot
    question: What resources does a particular snapshot contain?
  phrasing_ops: 12
  slug: coveo-snapshot-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Snapshot Synchronization API from Coveo — 4 operation(s) for snapshot synchronization.
  name: Coveo Snapshot Synchronization API
  phrasing_intents:
  - id: getSynchronizationPlan
    intent: View a snapshot synchronization plan
    question: What does a snapshot synchronization plan contain?
  - id: updateSynchronizationPlan
    intent: Edit a snapshot synchronization plan
    question: Can I change the status of a snapshot sync plan?
  - id: computeChildrenOperations
    intent: Recompute child associations in a sync plan
    question: How do I refresh the child associations in a snapshot sync plan?
  - id: applySynchronizationPlan
    intent: Apply a snapshot synchronization plan
    question: How do I apply a snapshot sync plan to the target org?
  - id: createSynchronizationPlan
    intent: Create a snapshot synchronization plan
    question: How do I create a sync plan for a snapshot?
  phrasing_ops: 5
  slug: coveo-snapshot-synchronization-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Source Extension Configurations API from Coveo — 1 operation(s) for source extension configurations.
  name: Coveo Source Extension Configurations API
  phrasing_intents:
  - id: getSourceExtensions
    intent: List a source's extension configurations
    question: Which extensions are configured on my search source?
  - id: setSourceExtensions
    intent: Update a source's extension configurations
    question: How do I change the extensions on a source?
  phrasing_ops: 2
  slug: coveo-source-extension-configurations-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Source Item Types API from Coveo — 1 operation(s) for source item types.
  name: Coveo Source Item Types API
  phrasing_intents:
  - id: getSourceItemTypes
    intent: List item types in a source
    question: What item types does my source index?
  phrasing_ops: 1
  slug: coveo-source-item-types-api
- baseURL: https://api.cloud.coveo.com/push/v1
  baseurl_source: contract
  description: Update the status of a Push source
  name: Coveo Source Status API
  phrasing_intents:
  - id: postOrganizationsByOrganizationIdSourcesBySourceIdStatus
    intent: Set a Push source's status
    question: How do I trigger a rebuild of a Push source?
  phrasing_ops: 1
  slug: coveo-source-status-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Sources API from Coveo — 45 operation(s) for sources.
  name: Coveo Sources API
  phrasing_intents:
  - id: validateSlackToken
    intent: Validate a Slack OAuth token
    question: How do I check that a Slack OAuth token is still valid?
  - id: getDefaultObjectsToGet
    intent: List default objects a source type fetches
    question: What default objects does a Slack source fetch by default?
  - id: getSchemaEntities
    intent: List entities a source type exposes
    question: Which entities does a Slack source expose for crawling?
  - id: getSchemaEntity
    intent: Get one entity a source type exposes
    question: How do I read a single entity exposed by a source type?
  - id: getSchemaEntityFields
    intent: Get the fields of one entity
    question: What fields does a single entity of a source type have?
  - id: translateToGeneric
    intent: Compute generic objects a source type fetches
    question: How do I compute the generic objects a source type fetches?
  - id: translateToSpecific
    intent: Compute specific objects from generic ones
    question: How do I turn a generic list of objects to get into the specific objects for a source type?
  - id: translateToSpecificWithMappings
    intent: Compute specific objects with a mapping
    question: How do I compute specific objects using a mapping?
  phrasing_ops: 55
  slug: coveo-sources-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Statement groups API from Coveo — 8 operation(s) for statement groups.
  name: Coveo Statement groups API
  phrasing_intents:
  - id: listStatementGroups
    intent: List statement groups in a query pipeline
    question: Which statement groups are defined in my query pipeline?
  - id: createStatementGroup
    intent: Create a statement group in a pipeline
    question: How do I create a new statement group to organize my query pipeline rules?
  - id: statementGroupsAssociationsDissociate
    intent: Dissociate rules from their statement groups
    question: Can I detach rules from their statement groups without deleting the groups?
  - id: bulkGetStatementGroupsOperation
    intent: Look up several statement groups by ID
    question: Can I fetch multiple statement groups by their IDs in one request?
  - id: validateStatementGroupOperation
    intent: Validate a single statement group operation
    question: Will a proposed change to one statement group be accepted by the API?
  - id: validateStatementGroupsOperations
    intent: Validate a batch of statement group operations
    question: Can I validate up to 15 statement group operations in one batch?
  - id: getFeatureActiveState
    intent: Check which pipeline features are active
    question: Which features are currently active on my query pipelines?
  - id: GetAStatementGroupOfAPipeline
    intent: Get one statement group
    question: What rules and settings does a specific statement group contain?
  phrasing_ops: 12
  slug: coveo-statement-groups-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Statements V1 API from Coveo — 8 operation(s) for statements v1.
  name: Coveo Statements V1 API
  phrasing_intents:
  - id: listQueryPipelineStatements
    intent: List statements in a query pipeline
    question: What statements are in a query pipeline, and in what order?
  - id: createQueryPipelineStatement
    intent: Add a statement to a query pipeline
    question: How do I add a when statement to a query pipeline?
  - id: getQueryPipelineStatement
    intent: Get one statement from a query pipeline
    question: What does a specific statement in a query pipeline contain?
  - id: updateQueryPipelineStatementV1
    intent: Update a statement in a query pipeline
    question: How do I change the definition of an existing statement?
  - id: deleteQueryPipelineStatement
    intent: Delete a statement from a query pipeline
    question: How do I remove a statement from a query pipeline?
  - id: moveQueryPipelineStatement
    intent: Reorder a statement in a query pipeline
    question: How do I move a statement to a new position in a query pipeline?
  - id: bulkGetStatementsOperationV1
    intent: Get several statements by ID
    question: Can I fetch multiple statements from a query pipeline by their IDs at once?
  - id: v1CopyQueryPipelineStatements
    intent: Copy statements to another query pipeline
    question: How do I duplicate statements from one query pipeline into another?
  phrasing_ops: 11
  slug: coveo-statements-v1-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Statements V2 API from Coveo — 10 operation(s) for statements v2.
  name: Coveo Statements V2 API
  phrasing_intents:
  - id: listQueryPipelineStatementsV2
    intent: List statements in a query pipeline
    question: What statements are in my query pipeline?
  - id: createQueryPipelineStatementV2
    intent: Add a statement to a query pipeline
    question: How do I add a when statement to a query pipeline?
  - id: getQueryPipelineStatementV2
    intent: Get a query pipeline statement
    question: What does a specific statement in my pipeline do?
  - id: updateQueryPipelineStatement
    intent: Update a query pipeline statement
    question: How do I change the definition of an existing pipeline statement?
  - id: deleteQueryPipelineStatementV2
    intent: Delete a query pipeline statement
    question: How do I remove a single statement from a query pipeline?
  - id: bulkGetStatementsOperationV2
    intent: Bulk get statements by ID
    question: Can I fetch several pipeline statements by their IDs at once?
  - id: bulkDeleteStatements
    intent: Delete several statements from a pipeline
    question: How do I remove many statements from a query pipeline at once?
  - id: copyQueryPipelineStatements
    intent: Copy statements to another pipeline
    question: How do I duplicate statements from one pipeline into another?
  phrasing_ops: 13
  slug: coveo-statements-v2-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  description: The Statistics API - Version 14 API from Coveo — 7 operation(s) for statistics api - version 14.
  name: Coveo Statistics API - Version 14 API
  phrasing_intents:
  - id: get__v14_stats_combinedData
    intent: Get combined metrics and dimensions for a date range
    question: How do I get one combined value per dimension for a date range?
  - id: get__v14_stats_trends
    intent: Get trends of metrics over a date range
    question: How do I compare a metric's values to the previous period?
  - id: get__v14_stats_globalData
    intent: Get totals, peaks and averages for metrics
    question: What is the total and daily peak for a metric over a date range?
  - id: get__v14_stats_graphDataPoints
    intent: Get metric data points for a date range
    question: How do I get one data point per interval for a metric?
  - id: get__v14_stats_monitoring_health
    intent: Check the statistics service health
    question: Is the statistics service up and responding?
  - id: get__v14_stats_status
    intent: Get the statistics service status
    question: What is the current status of the statistics service?
  - id: get__v14_stats_visits
    intent: Get visit details matching criteria
    question: How do I see the details of visits that match a filter?
  - id: post__v14_stats_visits
    intent: Force a visit view update
    question: How do I force a visit view to refresh?
  phrasing_ops: 8
  slug: coveo-statistics-api-version-14-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  description: The Statistics API - Version 15 API from Coveo — 10 operation(s) for statistics api - version 15.
  name: Coveo Statistics API - Version 15 API
  phrasing_intents:
  - id: delete__v15_stats_query_{queryId}
    intent: Cancel a running query
    question: How do I cancel a query that is still running?
  - id: get__v15_stats_combinedData
    intent: Get combined metric values for a date range
    question: How many times did each user perform a search last month?
  - id: get__v15_stats_trends
    intent: Get trends for metrics over a date range
    question: How has search volume changed compared with the previous period?
  - id: get__v15_stats_globalData
    intent: Get global metrics for a date range
    question: What is the total number of searches and the daily peak for a date range?
  - id: get__v15_stats_graphDataPoints
    intent: Get metric graph data points for a date range
    question: How do I get daily data points for a metric over a date range?
  - id: get__v15_stats_monitoring_health
    intent: Check the statistics service health
    question: Is the statistics service up and responding?
  - id: get__v15_stats_status
    intent: Get the statistics service status
    question: What is the current status of the statistics service?
  - id: get__v15_stats_visitsGraphDataPoints
    intent: Get visit-based metric graph data points
    question: How do I chart visit-based metrics over a date range?
  phrasing_ops: 11
  slug: coveo-statistics-api-version-15-api
- baseURL: https://api.cloud.coveo.com/push/v1
  baseurl_source: contract
  description: Manage streams
  name: Coveo Stream API
  phrasing_intents:
  - id: postOrganizationsByOrganizationIdDataCollectionsByDataCollectionIdStreamDeleteolderthanByEpochMilliseconds
    intent: Delete documents indexed before a timestamp
    question: How do I delete documents indexed before a specific time in a data collection?
  - id: putOrganizationsByOrganizationIdDataCollectionsByDataCollectionIdStreamMerge
    intent: Merge a batch into a data collection
    question: Can I merge a batch of updated documents into a data collection by S3 file?
  - id: postOrganizationsByOrganizationIdDataCollectionsByDataCollectionIdStreamOpen
    intent: Open a stream for a data collection
    question: How do I open a stream for bulk uploading to a data collection?
  - id: putOrganizationsByOrganizationIdDataCollectionsByDataCollectionIdStreamUpdate
    intent: Update documents in a data collection
    question: Can I push updates to a data collection in shards?
  - id: postOrganizationsByOrganizationIdDataCollectionsByDataCollectionIdStreamByStreamIdChunk
    intent: Get a chunk for an existing data collection stream
    question: How do I get another chunk for a stream I already opened on a data collection?
  - id: postOrganizationsByOrganizationIdDataCollectionsByDataCollectionIdStreamByStreamIdClose
    intent: Close a data collection stream
    question: How do I close a stream I opened on a data collection?
  - id: postOrganizationsByOrganizationIdSourcesBySourceIdStreamDeleteolderthanByEpochMilliseconds
    intent: Delete documents indexed before a timestamp in a source
    question: How do I delete documents older than a time in a Push source?
  - id: putOrganizationsByOrganizationIdSourcesBySourceIdStreamMerge
    intent: Merge a batch into a catalog Push source
    question: Can I merge a batch of updated documents into a catalog Push source by S3 file?
  phrasing_ops: 12
  slug: coveo-stream-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Streaming Model Response API from Coveo — 1 operation(s) for streaming model response.
  name: Coveo Streaming Model Response API
  phrasing_intents:
  - id: getQueryStreamEvents
    intent: Get model response events for a query stream
    question: How do I read the model response events a query stream sent?
  phrasing_ops: 1
  slug: coveo-streaming-model-response-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Subscription API from Coveo — 10 operation(s) for subscription.
  name: Coveo Subscription API
  phrasing_intents:
  - id: getSubscriptionById
    intent: Get a subscription in an organization
    question: How do I see the pattern and frequency of a subscription in my organization?
  - id: editSubscription
    intent: Update an organization subscription
    question: How do I change the pattern of an organization-wide subscription?
  - id: deleteSubscriptionById
    intent: Delete an organization subscription
    question: How do I delete an organization-wide subscription?
  - id: enableSubscriptionById
    intent: Enable an organization subscription
    question: How do I turn on notifications for an organization subscription?
  - id: disableSubscriptionById
    intent: Disable an organization subscription
    question: How do I stop notifications from an organization subscription?
  - id: getCurrentUserSubscriptionById
    intent: Get a subscription of the current user
    question: How do I see a subscription I created as a member of the organization?
  - id: editSubscriptionForCurrentUser
    intent: Update a notification subscription I created
    question: How do I change the email frequency of one of my own subscriptions?
  - id: deleteCurrentUserSubscriptionById
    intent: Delete a subscription of the current user
    question: How do I delete a subscription I created?
  phrasing_ops: 16
  slug: coveo-subscription-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Synonym API from Coveo — 2 operation(s) for synonym.
  name: Coveo Synonym API
  phrasing_intents:
  - id: getSynonym
    intent: Get a commerce synonym rule
    question: How do I look up a product synonym rule in Merchandising Hub?
  - id: editSynonym
    intent: Edit a commerce synonym rule
    question: Can I change the search terms a synonym rule maps?
  - id: deleteSynonym
    intent: Delete a commerce synonym rule
    question: Can I remove a product synonym from Merchandising Hub?
  - id: listSynonyms
    intent: List commerce synonym rules
    question: Which synonyms are defined for a given language?
  - id: createSynonym
    intent: Create a commerce synonym rule
    question: How do I make a synonym that maps one search term to another?
  phrasing_ops: 5
  slug: coveo-synonym-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Synonym Preview API from Coveo — 1 operation(s) for synonym preview.
  name: Coveo Synonym Preview API
  phrasing_intents:
  - id: previewSynonym
    intent: Preview the impact of a synonym rule
    question: What would my commerce search results look like if I added a new synonym rule?
  phrasing_ops: 1
  slug: coveo-synonym-preview-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Temporary Access API from Coveo — 10 operation(s) for temporary access.
  name: Coveo Temporary Access API
  phrasing_intents:
  - id: getUserTemporaryAccess
    intent: List a user's temporary accesses
    question: Has the current user been granted temporary access to any items?
  - id: getTemporaryAccess
    intent: Show one of my temporary accesses
    question: How do I look up a single temporary access I have?
  - id: revokeTemporaryAccess
    intent: Revoke a temporary access I granted
    question: How do I revoke a temporary access link I shared?
  - id: getUserExpiredOrRevokedTemporaryAccess
    intent: List my expired or revoked temporary accesses
    question: Which of my temporary accesses have already expired or been revoked?
  - id: getUserExpiredTemporaryAccess
    intent: List my expired temporary accesses
    question: Which temporary accesses I granted have expired?
  - id: getUserActiveTemporaryAccess
    intent: List my active temporary accesses
    question: Which temporary accesses I granted are still active?
  - id: getOrganizationTemporaryAccess
    intent: List temporary accesses in an organization
    question: Who has been given temporary access to my organization?
  - id: getOrganizationTemporaryAccess_1
    intent: Show one organization temporary access
    question: How do I look up a temporary access granted in my organization?
  phrasing_ops: 12
  slug: coveo-temporary-access-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Token Certificates API from Coveo — 1 operation(s) for token certificates.
  name: Coveo Token Certificates API
  phrasing_intents:
  - id: getPublicCertificates
    intent: Get the public certificates for token signing
    question: Where can I get the public certificates used to sign tokens?
  phrasing_ops: 1
  slug: coveo-token-certificates-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: Validate usage analytics events from the [Coveo Usage Analytics Write API](https://docs.coveo.com/en/1373)
  name: Coveo Usage Analytics Event Validation API
  phrasing_intents:
  - id: validateViewEvent
    intent: Validate a view event
    question: Can I check a page view event before sending it to usage analytics?
  - id: validateSearchesEvent
    intent: Validate a searches event
    question: Can I validate a searches event before it goes into analytics?
  - id: validateSearchEvent
    intent: Validate a search event
    question: Can I validate a single search event before analytics receives it?
  - id: validateCustomEvent
    intent: Validate a custom event
    question: Can I validate a custom event before it's processed?
  - id: validateCollectEvent
    intent: Validate a collect event
    question: Can I validate a collect event before it's sent to analytics?
  - id: validateClickEvent
    intent: Validate a click event
    question: Can I validate a click event before analytics processes it?
  phrasing_ops: 6
  slug: coveo-usage-analytics-event-validation-api-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  description: The User Statistics API - Version 15 API from Coveo — 2 operation(s) for user statistics api - version 15.
  name: Coveo User Statistics API - Version 15 API
  phrasing_intents:
  - id: delete__v15_users_{userId}_alldata
    intent: Delete a user's analytics data
    question: How do I clear all analytics data for a user?
  - id: get__v15_users_{userId}_overview
    intent: Get a user's analytics overview
    question: What are a user's search and usage statistics?
  phrasing_ops: 2
  slug: coveo-user-statistics-api-version-15-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Users API from Coveo — 2 operation(s) for users.
  name: Coveo Users API
  phrasing_intents:
  - id: getUser
    intent: Get a user's profile
    question: How do I look up a user's profile by username?
  - id: updateUserAdditionalInformation
    intent: Update a user's profile
    question: How do I change a user's display name or email?
  - id: getAllExistingRealmsForUser
    intent: List a user's realms
    question: Which realms does a user belong to?
  phrasing_ops: 3
  slug: coveo-users-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  description: The Users API - Version 14 API from Coveo — 5 operation(s) for users api - version 14.
  name: Coveo Users API - Version 14 API
  phrasing_intents:
  - id: get__v14_users_{userId}_filters
    intent: Get the filters applied to a user
    question: Which data level filters apply to a given user?
  - id: put__v14_users_{userId}_filters
    intent: Set the filters applied to a user
    question: How do I change the filters a user's queries are limited by?
  - id: get__v14_users_{userId}_reports
    intent: List reports a user can access
    question: Which reports can a specific user access?
  - id: put__v14_users_{userId}_reports
    intent: Set which reports a user can access
    question: How do I restrict which reports a user can see?
  - id: get__v14_users_monitoring_health
    intent: Check the users service health
    question: Is the users service up and responding?
  - id: get__v14_users_status
    intent: Get the users service status
    question: What is the current status of the users service?
  - id: get__v14_users_{userId}
    intent: Get a user
    question: How do I look up a user by ID?
  phrasing_ops: 7
  slug: coveo-users-api-version-14-api
- baseURL: https://analytics.cloud.coveo.com/rest/ua
  baseurl_source: contract
  description: The Users API - Version 15 API from Coveo — 5 operation(s) for users api - version 15.
  name: Coveo Users API - Version 15 API
  phrasing_intents:
  - id: get__v15_users_{userId}_filters
    intent: Get the filters applied to a user
    question: Which data level filters apply to a specific user?
  - id: put__v15_users_{userId}_filters
    intent: Set the filters a user sees
    question: How do I change the data level filters a user sees?
  - id: get__v15_users_{userId}_reports
    intent: List reports a user can access
    question: Which reports can a given user access?
  - id: put__v15_users_{userId}_reports
    intent: Set which reports a user can access
    question: How do I restrict which reports a user can see?
  - id: get__v15_users_monitoring_health
    intent: Check the users service health
    question: Is the users service up and responding?
  - id: get__v15_users_status
    intent: Get the users service status
    question: What is the current status of the users service?
  - id: get__v15_users_{userId}
    intent: Get a user's profile
    question: How do I look up a user's profile by ID?
  phrasing_ops: 7
  slug: coveo-users-api-version-15-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Vault API from Coveo — 4 operation(s) for vault.
  name: Coveo Vault API
  phrasing_intents:
  - id: getVaultEntry
    intent: Get a vault entry
    question: How do I read a single secret stored in the migration vault?
  - id: updateVaultEntry
    intent: Update a vault entry
    question: How do I change the value of a secret stored in the vault?
  - id: deleteVaultEntry
    intent: Delete a vault entry
    question: How do I remove a secret from the migration vault?
  - id: fetchVaultEntries
    intent: Fetch vault entries from a snapshot
    question: How do I pull the vault entries referenced in a snapshot from another org?
  - id: getAllVaultEntries
    intent: List all vault entries
    question: Which secrets are stored in my organization's vault?
  - id: createVaultEntry
    intent: Create a vault entry
    question: How do I store a new secret in the migration vault?
  - id: getSnapshotVaultEntryState
    intent: Check missing vault entries for a snapshot
    question: Which vault entries are missing when restoring a snapshot?
  phrasing_ops: 7
  slug: coveo-vault-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The View Definitions API from Coveo — 1 operation(s) for view definitions.
  name: Coveo View Definitions API
  phrasing_intents:
  - id: getViewDefinitions
    intent: Get a catalog's view definitions
    question: What views are defined for a commerce catalog?
  - id: putViewDefinitions
    intent: Replace a catalog's view definitions
    question: How do I replace all views on a catalog?
  phrasing_ops: 2
  slug: coveo-view-definitions-api
- baseURL: https://platform.cloud.coveo.com
  baseurl_source: declared
  description: The Zendesk API from Coveo — 1 operation(s) for zendesk.
  name: Coveo Zendesk API
  phrasing_intents:
  - id: deletePagesByOrganizationIDZendeskUnlink
    intent: Unlink a Zendesk installation from a search organization
    question: How do I disconnect a Zendesk installation from my Coveo organization?
  phrasing_ops: 1
  slug: coveo-zendesk-api
artifact_total: 507
collections:
- collection_type: postman
  name: Coveo Activity Activities API
  slug: postman-coveo-activities-api
- collection_type: postman
  name: Coveo Activity Activities Administration API - Version 15 API
  slug: postman-coveo-administration-api-version-15-api
- collection_type: postman
  name: Coveo Activity Activities Advanced Model Configurations API
  slug: postman-coveo-advanced-model-configurations-api
- collection_type: postman
  name: Coveo Activity Activities Agent Configuration API API
  slug: postman-coveo-agent-configuration-api-api
- collection_type: postman
  name: Coveo Activity Activities Agent Orchestration API API
  slug: postman-coveo-agent-orchestration-api-api
- collection_type: postman
  name: Coveo Activity Activities Analysis V3 API
  slug: postman-coveo-analysis-v3-api
- collection_type: postman
  name: Coveo Activity Activities Analytics API - Version 14 API
  slug: postman-coveo-analytics-api-version-14-api
- collection_type: postman
  name: Coveo Activity Activities Analytics API - Version 15 API
  slug: postman-coveo-analytics-api-version-15-api
- collection_type: postman
  name: Coveo Activity Activities Answer API
  slug: postman-coveo-answer-api
- collection_type: postman
  name: Coveo Activity Activities Api Keys API
  slug: postman-coveo-api-keys-api
- collection_type: postman
  name: Coveo Activity Activities Atlassian Connect App API
  slug: postman-coveo-atlassian-connect-app-api
- collection_type: postman
  name: Coveo Activity Activities Badges API
  slug: postman-coveo-badges-api
- collection_type: postman
  name: Coveo Activity Activities Built-in Groups API
  slug: postman-coveo-built-in-groups-api
- collection_type: postman
  name: Coveo Activity Activities Case Assist API
  slug: postman-coveo-case-assist-api
- collection_type: postman
  name: Coveo Activity Activities Case Classification Configuration API
  slug: postman-coveo-case-classification-configuration-api
- collection_type: postman
  name: Coveo Activity Activities Catalog Configurations API
  slug: postman-coveo-catalog-configurations-api
- collection_type: postman
  name: Coveo Activity Activities Catalog Content API
  slug: postman-coveo-catalog-content-api
- collection_type: postman
  name: Coveo Activity Activities Catalog Filter API
  slug: postman-coveo-catalog-filter-api
- collection_type: postman
  name: Coveo Activity Activities Catalogs API
  slug: postman-coveo-catalogs-api
- collection_type: postman
  name: Coveo Activity Activities Conditions API
  slug: postman-coveo-conditions-api
- collection_type: postman
  name: Coveo Activity Activities Configuration API
  slug: postman-coveo-configuration-api
- collection_type: postman
  name: Coveo Activity Activities Context API
  slug: postman-coveo-context-api
- collection_type: postman
  name: Coveo Activity Activities Context Mapping Configurations API
  slug: postman-coveo-context-mapping-configurations-api
- collection_type: postman
  name: Coveo Activity Activities Crawling Module API
  slug: postman-coveo-crawling-module-api
- collection_type: postman
  name: Coveo Activity Activities CRGA For Cases API
  slug: postman-coveo-crga-for-cases-api
- collection_type: postman
  name: Coveo Activity Activities Data Health API - Version 15 API
  slug: postman-coveo-data-health-api-version-15-api
- collection_type: postman
  name: Coveo Activity Activities Diagnostic Logs API
  slug: postman-coveo-diagnostic-logs-api
- collection_type: postman
  name: Coveo Activity Activities Dimensions API - Version 14 API
  slug: postman-coveo-dimensions-api-version-14-api
- collection_type: postman
  name: Coveo Activity Activities Dimensions API - Version 15 API
  slug: postman-coveo-dimensions-api-version-15-api
- collection_type: postman
  name: Coveo Activity Activities Dynamic Navigation Experience Configuration API
  slug: postman-coveo-dynamic-navigation-experience-configuration-api
- collection_type: postman
  name: Coveo Activity Activities Event API API
  slug: postman-coveo-event-api-api
- collection_type: postman
  name: Coveo Activity Activities Exports API - Version 14 API
  slug: postman-coveo-exports-api-version-14-api
- collection_type: postman
  name: Coveo Activity Activities Exports API - Version 15 API
  slug: postman-coveo-exports-api-version-15-api
- collection_type: postman
  name: Coveo Activity Activities Facet API
  slug: postman-coveo-facet-api
- collection_type: postman
  name: Coveo Activity Activities Facet Field Configurations API
  slug: postman-coveo-facet-field-configurations-api
- collection_type: postman
  name: Coveo Activity Activities Facets API
  slug: postman-coveo-facets-api
- collection_type: postman
  name: Coveo Activity Activities Fields API
  slug: postman-coveo-fields-api
- collection_type: postman
  name: Coveo Activity Activities File Container API
  slug: postman-coveo-file-container-api
- collection_type: postman
  name: Coveo Activity Activities Filters API - Version 14 API
  slug: postman-coveo-filters-api-version-14-api
- collection_type: postman
  name: Coveo Activity Activities Filters API - Version 15 API
  slug: postman-coveo-filters-api-version-15-api
- collection_type: postman
  name: Coveo Activity Activities Group Invites API
  slug: postman-coveo-group-invites-api
- collection_type: postman
  name: Coveo Activity Activities Group Members API
  slug: postman-coveo-group-members-api
- collection_type: postman
  name: Coveo Activity Activities Group Realms API
  slug: postman-coveo-group-realms-api
- collection_type: postman
  name: Coveo Activity Activities Groups API - Version 15 API
  slug: postman-coveo-groups-api-version-15-api
- collection_type: postman
  name: Coveo Activity Activities Groups API
  slug: postman-coveo-groups-api
- collection_type: postman
  name: Coveo Activity Activities Hosted Page API
  slug: postman-coveo-hosted-page-api
- collection_type: postman
  name: Coveo Activity Activities In-App API
  slug: postman-coveo-in-app-api
- collection_type: postman
  name: Coveo Activity Activities Indexing Pipeline Extensions API
  slug: postman-coveo-indexing-pipeline-extensions-api
- collection_type: postman
  name: Coveo Activity Activities Ingestion Content API
  slug: postman-coveo-ingestion-content-api
- collection_type: postman
  name: Coveo Activity Activities Insight Panel API
  slug: postman-coveo-insight-panel-api
- collection_type: postman
  name: Coveo Activity Activities Invites API
  slug: postman-coveo-invites-api
- collection_type: postman
  name: Coveo Activity Activities IPX Configuration API
  slug: postman-coveo-ipx-configuration-api
- collection_type: postman
  name: Coveo Activity Activities IPX loader API
  slug: postman-coveo-ipx-loader-api
- collection_type: postman
  name: Coveo Activity Activities Item API
  slug: postman-coveo-item-api
- collection_type: postman
  name: Coveo Activity Activities License API
  slug: postman-coveo-license-api
- collection_type: postman
  name: Coveo Activity Activities License Metrics API
  slug: postman-coveo-license-metrics-api
- collection_type: postman
  name: Coveo Activity Activities Limits API
  slug: postman-coveo-limits-api
- collection_type: postman
  name: Coveo Activity Activities Link API
  slug: postman-coveo-link-api
- collection_type: postman
  name: Coveo Activity Activities Listing Configurations API
  slug: postman-coveo-listing-configurations-api
- collection_type: postman
  name: Coveo Activity Activities Listing Rule Preview API
  slug: postman-coveo-listing-rule-preview-api
- collection_type: postman
  name: Coveo Activity Activities Listings API
  slug: postman-coveo-listings-api
- collection_type: postman
  name: Coveo Activity Activities Logs API
  slug: postman-coveo-logs-api
- collection_type: postman
  name: Coveo Activity Activities Machine learning associations API
  slug: postman-coveo-machine-learning-associations-api
- collection_type: postman
  name: Coveo Activity Activities Machine Learning Models API
  slug: postman-coveo-machine-learning-models-api
- collection_type: postman
  name: Coveo Activity Activities Mappings API
  slug: postman-coveo-mappings-api
- collection_type: postman
  name: Coveo Activity Activities Metadata API
  slug: postman-coveo-metadata-api
- collection_type: postman
  name: Coveo Activity Activities Metrics API - Version 14 API
  slug: postman-coveo-metrics-api-version-14-api
- collection_type: postman
  name: Coveo Activity Activities Metrics API - Version 15 API
  slug: postman-coveo-metrics-api-version-15-api
- collection_type: postman
  name: Coveo Activity Activities Model Associations API
  slug: postman-coveo-model-associations-api
- collection_type: postman
  name: Coveo Activity Activities Model Detailed Info API
  slug: postman-coveo-model-detailed-info-api
- collection_type: postman
  name: Coveo Activity Activities Model Listing API
  slug: postman-coveo-model-listing-api
- collection_type: postman
  name: Coveo Activity Activities Organization Access API
  slug: postman-coveo-organization-access-api
- collection_type: postman
  name: Coveo Activity Activities Organization Api Keys Templates API
  slug: postman-coveo-organization-api-keys-templates-api
- collection_type: postman
  name: Coveo Activity Activities Organization Endpoints Monitoring API
  slug: postman-coveo-organization-endpoints-monitoring-api
- collection_type: postman
  name: Coveo Activity Activities Organization Global Configuration API
  slug: postman-coveo-organization-global-configuration-api
- collection_type: postman
  name: Coveo Activity Activities Organization Invites API
  slug: postman-coveo-organization-invites-api
- collection_type: postman
  name: Coveo Activity Activities Organization Members API
  slug: postman-coveo-organization-members-api
- collection_type: postman
  name: Coveo Activity Activities Organization Privileges API
  slug: postman-coveo-organization-privileges-api
- collection_type: postman
  name: Coveo Activity Activities Organization Realms API
  slug: postman-coveo-organization-realms-api
- collection_type: postman
  name: Coveo Activity Activities Organizations API
  slug: postman-coveo-organizations-api
- collection_type: postman
  name: Coveo Activity Activities Passages Alpha API
  slug: postman-coveo-passages-alpha-api
- collection_type: postman
  name: Coveo Activity Activities Passages V3 API
  slug: postman-coveo-passages-v3-api
- collection_type: postman
  name: Coveo Activity Activities Pipelines API
  slug: postman-coveo-pipelines-api
- collection_type: postman
  name: Coveo Activity Activities Platform Tokens API
  slug: postman-coveo-platform-tokens-api
- collection_type: postman
  name: Coveo Activity Activities Predictive Query Suggest Configuration API
  slug: postman-coveo-predictive-query-suggest-configuration-api
- collection_type: postman
  name: Coveo Activity Activities Privilege Evaluator API
  slug: postman-coveo-privilege-evaluator-api
- collection_type: postman
  name: Coveo Activity Activities Product Suggest Configurations API
  slug: postman-coveo-product-suggest-configurations-api
- collection_type: postman
  name: Coveo Activity Activities Projects API
  slug: postman-coveo-projects-api
- collection_type: postman
  name: Coveo Activity Activities Property API API
  slug: postman-coveo-property-api-api
- collection_type: postman
  name: Coveo Activity Activities Public Listing Page API API
  slug: postman-coveo-public-listing-page-api-api
- collection_type: postman
  name: Coveo Activity Activities Query Configurations API
  slug: postman-coveo-query-configurations-api
- collection_type: postman
  name: Coveo Activity Activities Query Logs API
  slug: postman-coveo-query-logs-api
- collection_type: postman
  name: Coveo Activity Activities Raw Metrics API
  slug: postman-coveo-raw-metrics-api
- collection_type: postman
  name: Coveo Activity Activities Reader Account API - Version 15 API
  slug: postman-coveo-reader-account-api-version-15-api
- collection_type: postman
  name: Coveo Activity Activities Recommendations API
  slug: postman-coveo-recommendations-api
- collection_type: postman
  name: Coveo Activity Activities Recommendations Configuration API
  slug: postman-coveo-recommendations-configuration-api
- collection_type: postman
  name: Coveo Activity Activities Region Configuration API
  slug: postman-coveo-region-configuration-api
- collection_type: postman
  name: Coveo Activity Activities Relevance Generative Answering Configuration API
  slug: postman-coveo-relevance-generative-answering-configuration-api
- collection_type: postman
  name: Coveo Activity Activities Reports API - Version 14 API
  slug: postman-coveo-reports-api-version-14-api
- collection_type: postman
  name: Coveo Activity Activities Reports API - Version 15 API
  slug: postman-coveo-reports-api-version-15-api
- collection_type: postman
  name: Coveo Activity Activities Resources API
  slug: postman-coveo-resources-api
- collection_type: postman
  name: Coveo Activity Activities Rest API
  slug: postman-coveo-rest-api
- collection_type: postman
  name: Coveo Activity Activities Result rankings API
  slug: postman-coveo-result-rankings-api
- collection_type: postman
  name: Coveo Activity Activities Salesforce Organizations API
  slug: postman-coveo-salesforce-organizations-api
- collection_type: postman
  name: Coveo Activity Activities Salesforce Source Configuration API
  slug: postman-coveo-salesforce-source-configuration-api
- collection_type: postman
  name: Coveo Activity Activities Salesforce Sources API
  slug: postman-coveo-salesforce-sources-api
- collection_type: postman
  name: Coveo Activity Activities Salesforce Trial API
  slug: postman-coveo-salesforce-trial-api
- collection_type: postman
  name: Coveo Activity Activities Saml Identity Providers API
  slug: postman-coveo-saml-identity-providers-api
- collection_type: postman
  name: Coveo Activity Activities Search API
  slug: postman-coveo-search-api
- collection_type: postman
  name: Coveo Activity Activities Search Configurations API
  slug: postman-coveo-search-configurations-api
- collection_type: postman
  name: Coveo Activity Activities Search Hub Entitlement Sync API
  slug: postman-coveo-search-hub-entitlement-sync-api
- collection_type: postman
  name: Coveo Activity Activities Search Hubs API
  slug: postman-coveo-search-hubs-api
- collection_type: postman
  name: Coveo Activity Activities Search Interface API
  slug: postman-coveo-search-interface-api
- collection_type: postman
  name: Coveo Activity Activities Search Page Configuration API
  slug: postman-coveo-search-page-configuration-api
- collection_type: postman
  name: Coveo Activity Activities Search Pages API
  slug: postman-coveo-search-pages-api
- collection_type: postman
  name: Coveo Activity Activities Search V2 API
  slug: postman-coveo-search-v2-api
- collection_type: postman
  name: Coveo Activity Activities Search V3 API
  slug: postman-coveo-search-v3-api
- collection_type: postman
  name: Coveo Activity Activities Secure Data Sharing API - Version 15 API
  slug: postman-coveo-secure-data-sharing-api-version-15-api
- collection_type: postman
  name: Coveo Activity Activities Security Cache API
  slug: postman-coveo-security-cache-api
- collection_type: postman
  name: Coveo Activity Activities Security Identity API
  slug: postman-coveo-security-identity-api
- collection_type: postman
  name: Coveo Activity Activities Security Providers API
  slug: postman-coveo-security-providers-api
- collection_type: postman
  name: Coveo Activity Activities Security Providers Schedules API
  slug: postman-coveo-security-providers-schedules-api
- collection_type: postman
  name: Coveo Activity Activities Semantic Encoder Configuration API
  slug: postman-coveo-semantic-encoder-configuration-api
- collection_type: postman
  name: Coveo Activity Activities Setup API
  slug: postman-coveo-setup-api
- collection_type: postman
  name: Coveo Activity Activities Smart Snippets Configuration API
  slug: postman-coveo-smart-snippets-configuration-api
- collection_type: postman
  name: Coveo Activity Activities Snapshot Access API
  slug: postman-coveo-snapshot-access-api
- collection_type: postman
  name: Coveo Activity Activities Snapshot API
  slug: postman-coveo-snapshot-api
- collection_type: postman
  name: Coveo Activity Activities Snapshot Synchronization API
  slug: postman-coveo-snapshot-synchronization-api
- collection_type: postman
  name: Coveo Activity Activities Source Extension Configurations API
  slug: postman-coveo-source-extension-configurations-api
- collection_type: postman
  name: Coveo Activity Activities Source Item Types API
  slug: postman-coveo-source-item-types-api
- collection_type: postman
  name: Coveo Activity Activities Source Status API
  slug: postman-coveo-source-status-api
- collection_type: postman
  name: Coveo Activity Activities Sources API
  slug: postman-coveo-sources-api
- collection_type: postman
  name: Coveo Activity Activities Statement groups API
  slug: postman-coveo-statement-groups-api
- collection_type: postman
  name: Coveo Activity Activities Statements V1 API
  slug: postman-coveo-statements-v1-api
- collection_type: postman
  name: Coveo Activity Activities Statements V2 API
  slug: postman-coveo-statements-v2-api
- collection_type: postman
  name: Coveo Activity Activities Statistics API - Version 14 API
  slug: postman-coveo-statistics-api-version-14-api
- collection_type: postman
  name: Coveo Activity Activities Statistics API - Version 15 API
  slug: postman-coveo-statistics-api-version-15-api
- collection_type: postman
  name: Coveo Activity Activities Stream API
  slug: postman-coveo-stream-api
- collection_type: postman
  name: Coveo Activity Activities Streaming Model Response API
  slug: postman-coveo-streaming-model-response-api
- collection_type: postman
  name: Coveo Activity Activities Subscription API
  slug: postman-coveo-subscription-api
- collection_type: postman
  name: Coveo Activity Activities Synonym API
  slug: postman-coveo-synonym-api
- collection_type: postman
  name: Coveo Activity Activities Synonym Preview API
  slug: postman-coveo-synonym-preview-api
- collection_type: postman
  name: Coveo Activity Activities Temporary Access API
  slug: postman-coveo-temporary-access-api
- collection_type: postman
  name: Coveo Activity Activities Token Certificates API
  slug: postman-coveo-token-certificates-api
- collection_type: postman
  name: Coveo Activity Activities Usage Analytics Event Validation API API
  slug: postman-coveo-usage-analytics-event-validation-api-api
- collection_type: postman
  name: Coveo Activity Activities User Statistics API - Version 15 API
  slug: postman-coveo-user-statistics-api-version-15-api
- collection_type: postman
  name: Coveo Activity Activities Users API - Version 14 API
  slug: postman-coveo-users-api-version-14-api
- collection_type: postman
  name: Coveo Activity Activities Users API - Version 15 API
  slug: postman-coveo-users-api-version-15-api
- collection_type: postman
  name: Coveo Activity Activities Users API
  slug: postman-coveo-users-api
- collection_type: postman
  name: Coveo Activity Activities Vault API
  slug: postman-coveo-vault-api
- collection_type: postman
  name: Coveo Activity Activities View Definitions API
  slug: postman-coveo-view-definitions-api
- collection_type: postman
  name: Coveo Activity Activities Zendesk API
  slug: postman-coveo-zendesk-api
- collection_type: open
  name: Coveo Activity Activities API
  slug: open-coveo-activities-api
- collection_type: open
  name: Coveo Activity Activities Administration API - Version 15 API
  slug: open-coveo-administration-api-version-15-api
- collection_type: open
  name: Coveo Activity Activities Advanced Model Configurations API
  slug: open-coveo-advanced-model-configurations-api
- collection_type: open
  name: Coveo Activity Activities Agent Configuration API API
  slug: open-coveo-agent-configuration-api-api
- collection_type: open
  name: Coveo Activity Activities Agent Orchestration API API
  slug: open-coveo-agent-orchestration-api-api
- collection_type: open
  name: Coveo Activity Activities Analysis V3 API
  slug: open-coveo-analysis-v3-api
- collection_type: open
  name: Coveo Activity Activities Analytics API - Version 14 API
  slug: open-coveo-analytics-api-version-14-api
- collection_type: open
  name: Coveo Activity Activities Analytics API - Version 15 API
  slug: open-coveo-analytics-api-version-15-api
- collection_type: open
  name: Coveo Activity Activities Answer API
  slug: open-coveo-answer-api
- collection_type: open
  name: Coveo Activity Activities Api Keys API
  slug: open-coveo-api-keys-api
- collection_type: open
  name: Coveo Activity Activities Atlassian Connect App API
  slug: open-coveo-atlassian-connect-app-api
- collection_type: open
  name: Coveo Activity Activities Badges API
  slug: open-coveo-badges-api
- collection_type: open
  name: Coveo Activity Activities Built-in Groups API
  slug: open-coveo-built-in-groups-api
- collection_type: open
  name: Coveo Activity Activities Case Assist API
  slug: open-coveo-case-assist-api
- collection_type: open
  name: Coveo Activity Activities Case Classification Configuration API
  slug: open-coveo-case-classification-configuration-api
- collection_type: open
  name: Coveo Activity Activities Catalog Configurations API
  slug: open-coveo-catalog-configurations-api
- collection_type: open
  name: Coveo Activity Activities Catalog Content API
  slug: open-coveo-catalog-content-api
- collection_type: open
  name: Coveo Activity Activities Catalog Filter API
  slug: open-coveo-catalog-filter-api
- collection_type: open
  name: Coveo Activity Activities Catalogs API
  slug: open-coveo-catalogs-api
- collection_type: open
  name: Coveo Activity Activities Conditions API
  slug: open-coveo-conditions-api
- collection_type: open
  name: Coveo Activity Activities Configuration API
  slug: open-coveo-configuration-api
- collection_type: open
  name: Coveo Activity Activities Context API
  slug: open-coveo-context-api
- collection_type: open
  name: Coveo Activity Activities Context Mapping Configurations API
  slug: open-coveo-context-mapping-configurations-api
- collection_type: open
  name: Coveo Activity Activities Crawling Module API
  slug: open-coveo-crawling-module-api
- collection_type: open
  name: Coveo Activity Activities CRGA For Cases API
  slug: open-coveo-crga-for-cases-api
- collection_type: open
  name: Coveo Activity Activities Data Health API - Version 15 API
  slug: open-coveo-data-health-api-version-15-api
- collection_type: open
  name: Coveo Activity Activities Diagnostic Logs API
  slug: open-coveo-diagnostic-logs-api
- collection_type: open
  name: Coveo Activity Activities Dimensions API - Version 14 API
  slug: open-coveo-dimensions-api-version-14-api
- collection_type: open
  name: Coveo Activity Activities Dimensions API - Version 15 API
  slug: open-coveo-dimensions-api-version-15-api
- collection_type: open
  name: Coveo Activity Activities Dynamic Navigation Experience Configuration API
  slug: open-coveo-dynamic-navigation-experience-configuration-api
- collection_type: open
  name: Coveo Activity Activities Event API API
  slug: open-coveo-event-api-api
- collection_type: open
  name: Coveo Activity Activities Exports API - Version 14 API
  slug: open-coveo-exports-api-version-14-api
- collection_type: open
  name: Coveo Activity Activities Exports API - Version 15 API
  slug: open-coveo-exports-api-version-15-api
- collection_type: open
  name: Coveo Activity Activities Facet API
  slug: open-coveo-facet-api
- collection_type: open
  name: Coveo Activity Activities Facet Field Configurations API
  slug: open-coveo-facet-field-configurations-api
- collection_type: open
  name: Coveo Activity Activities Facets API
  slug: open-coveo-facets-api
- collection_type: open
  name: Coveo Activity Activities Fields API
  slug: open-coveo-fields-api
- collection_type: open
  name: Coveo Activity Activities File Container API
  slug: open-coveo-file-container-api
- collection_type: open
  name: Coveo Activity Activities Filters API - Version 14 API
  slug: open-coveo-filters-api-version-14-api
- collection_type: open
  name: Coveo Activity Activities Filters API - Version 15 API
  slug: open-coveo-filters-api-version-15-api
- collection_type: open
  name: Coveo Activity Activities Group Invites API
  slug: open-coveo-group-invites-api
- collection_type: open
  name: Coveo Activity Activities Group Members API
  slug: open-coveo-group-members-api
- collection_type: open
  name: Coveo Activity Activities Group Realms API
  slug: open-coveo-group-realms-api
- collection_type: open
  name: Coveo Activity Activities Groups API - Version 15 API
  slug: open-coveo-groups-api-version-15-api
- collection_type: open
  name: Coveo Activity Activities Groups API
  slug: open-coveo-groups-api
- collection_type: open
  name: Coveo Activity Activities Hosted Page API
  slug: open-coveo-hosted-page-api
- collection_type: open
  name: Coveo Activity Activities In-App API
  slug: open-coveo-in-app-api
- collection_type: open
  name: Coveo Activity Activities Indexing Pipeline Extensions API
  slug: open-coveo-indexing-pipeline-extensions-api
- collection_type: open
  name: Coveo Activity Activities Ingestion Content API
  slug: open-coveo-ingestion-content-api
- collection_type: open
  name: Coveo Activity Activities Insight Panel API
  slug: open-coveo-insight-panel-api
- collection_type: open
  name: Coveo Activity Activities Invites API
  slug: open-coveo-invites-api
- collection_type: open
  name: Coveo Activity Activities IPX Configuration API
  slug: open-coveo-ipx-configuration-api
- collection_type: open
  name: Coveo Activity Activities IPX loader API
  slug: open-coveo-ipx-loader-api
- collection_type: open
  name: Coveo Activity Activities Item API
  slug: open-coveo-item-api
- collection_type: open
  name: Coveo Activity Activities License API
  slug: open-coveo-license-api
- collection_type: open
  name: Coveo Activity Activities License Metrics API
  slug: open-coveo-license-metrics-api
- collection_type: open
  name: Coveo Activity Activities Limits API
  slug: open-coveo-limits-api
- collection_type: open
  name: Coveo Activity Activities Link API
  slug: open-coveo-link-api
- collection_type: open
  name: Coveo Activity Activities Listing Configurations API
  slug: open-coveo-listing-configurations-api
- collection_type: open
  name: Coveo Activity Activities Listings API
  slug: open-coveo-listings-api
- collection_type: open
  name: Coveo Activity Activities Logs API
  slug: open-coveo-logs-api
- collection_type: open
  name: Coveo Activity Activities Machine learning associations API
  slug: open-coveo-machine-learning-associations-api
- collection_type: open
  name: Coveo Activity Activities Machine Learning Models API
  slug: open-coveo-machine-learning-models-api
- collection_type: open
  name: Coveo Activity Activities Mappings API
  slug: open-coveo-mappings-api
- collection_type: open
  name: Coveo Activity Activities Metadata API
  slug: open-coveo-metadata-api
- collection_type: open
  name: Coveo Activity Activities Metrics API - Version 14 API
  slug: open-coveo-metrics-api-version-14-api
- collection_type: open
  name: Coveo Activity Activities Metrics API - Version 15 API
  slug: open-coveo-metrics-api-version-15-api
- collection_type: open
  name: Coveo Activity Activities Model Associations API
  slug: open-coveo-model-associations-api
- collection_type: open
  name: Coveo Activity Activities Model Detailed Info API
  slug: open-coveo-model-detailed-info-api
- collection_type: open
  name: Coveo Activity Activities Model Listing API
  slug: open-coveo-model-listing-api
- collection_type: open
  name: Coveo Activity Activities Organization Access API
  slug: open-coveo-organization-access-api
- collection_type: open
  name: Coveo Activity Activities Organization Api Keys Templates API
  slug: open-coveo-organization-api-keys-templates-api
- collection_type: open
  name: Coveo Activity Activities Organization Endpoints Monitoring API
  slug: open-coveo-organization-endpoints-monitoring-api
- collection_type: open
  name: Coveo Activity Activities Organization Global Configuration API
  slug: open-coveo-organization-global-configuration-api
- collection_type: open
  name: Coveo Activity Activities Organization Invites API
  slug: open-coveo-organization-invites-api
- collection_type: open
  name: Coveo Activity Activities Organization Members API
  slug: open-coveo-organization-members-api
- collection_type: open
  name: Coveo Activity Activities Organization Privileges API
  slug: open-coveo-organization-privileges-api
- collection_type: open
  name: Coveo Activity Activities Organization Realms API
  slug: open-coveo-organization-realms-api
- collection_type: open
  name: Coveo Activity Activities Organizations API
  slug: open-coveo-organizations-api
- collection_type: open
  name: Coveo Activity Activities Passages Alpha API
  slug: open-coveo-passages-alpha-api
- collection_type: open
  name: Coveo Activity Activities Passages V3 API
  slug: open-coveo-passages-v3-api
- collection_type: open
  name: Coveo Activity Activities Pipelines API
  slug: open-coveo-pipelines-api
- collection_type: open
  name: Coveo Activity Activities Platform Tokens API
  slug: open-coveo-platform-tokens-api
- collection_type: open
  name: Coveo Activity Activities Predictive Query Suggest Configuration API
  slug: open-coveo-predictive-query-suggest-configuration-api
- collection_type: open
  name: Coveo Activity Activities Privilege Evaluator API
  slug: open-coveo-privilege-evaluator-api
- collection_type: open
  name: Coveo Activity Activities Product Suggest Configurations API
  slug: open-coveo-product-suggest-configurations-api
- collection_type: open
  name: Coveo Activity Activities Projects API
  slug: open-coveo-projects-api
- collection_type: open
  name: Coveo Activity Activities Property API API
  slug: open-coveo-property-api-api
- collection_type: open
  name: Coveo Activity Activities Public Listing Page API API
  slug: open-coveo-public-listing-page-api-api
- collection_type: open
  name: Coveo Activity Activities Query Configurations API
  slug: open-coveo-query-configurations-api
- collection_type: open
  name: Coveo Activity Activities Query Logs API
  slug: open-coveo-query-logs-api
- collection_type: open
  name: Coveo Activity Activities Raw Metrics API
  slug: open-coveo-raw-metrics-api
- collection_type: open
  name: Coveo Activity Activities Reader Account API - Version 15 API
  slug: open-coveo-reader-account-api-version-15-api
- collection_type: open
  name: Coveo Activity Activities Recommendations API
  slug: open-coveo-recommendations-api
- collection_type: open
  name: Coveo Activity Activities Recommendations Configuration API
  slug: open-coveo-recommendations-configuration-api
- collection_type: open
  name: Coveo Activity Activities Region Configuration API
  slug: open-coveo-region-configuration-api
- collection_type: open
  name: Coveo Activity Activities Relevance Generative Answering Configuration API
  slug: open-coveo-relevance-generative-answering-configuration-api
- collection_type: open
  name: Coveo Activity Activities Reports API - Version 14 API
  slug: open-coveo-reports-api-version-14-api
- collection_type: open
  name: Coveo Activity Activities Reports API - Version 15 API
  slug: open-coveo-reports-api-version-15-api
- collection_type: open
  name: Coveo Activity Activities Resources API
  slug: open-coveo-resources-api
- collection_type: open
  name: Coveo Activity Activities Rest API
  slug: open-coveo-rest-api
- collection_type: open
  name: Coveo Activity Activities Result rankings API
  slug: open-coveo-result-rankings-api
- collection_type: open
  name: Coveo Activity Activities Salesforce Organizations API
  slug: open-coveo-salesforce-organizations-api
- collection_type: open
  name: Coveo Activity Activities Salesforce Source Configuration API
  slug: open-coveo-salesforce-source-configuration-api
- collection_type: open
  name: Coveo Activity Activities Salesforce Sources API
  slug: open-coveo-salesforce-sources-api
- collection_type: open
  name: Coveo Activity Activities Salesforce Trial API
  slug: open-coveo-salesforce-trial-api
- collection_type: open
  name: Coveo Activity Activities Saml Identity Providers API
  slug: open-coveo-saml-identity-providers-api
- collection_type: open
  name: Coveo Activity Activities Search API
  slug: open-coveo-search-api
- collection_type: open
  name: Coveo Activity Activities Search Configurations API
  slug: open-coveo-search-configurations-api
- collection_type: open
  name: Coveo Activity Activities Search Hub Entitlement Sync API
  slug: open-coveo-search-hub-entitlement-sync-api
- collection_type: open
  name: Coveo Activity Activities Search Hubs API
  slug: open-coveo-search-hubs-api
- collection_type: open
  name: Coveo Activity Activities Search Interface API
  slug: open-coveo-search-interface-api
- collection_type: open
  name: Coveo Activity Activities Search Page Configuration API
  slug: open-coveo-search-page-configuration-api
- collection_type: open
  name: Coveo Activity Activities Search Pages API
  slug: open-coveo-search-pages-api
- collection_type: open
  name: Coveo Activity Activities Search V2 API
  slug: open-coveo-search-v2-api
- collection_type: open
  name: Coveo Activity Activities Search V3 API
  slug: open-coveo-search-v3-api
- collection_type: open
  name: Coveo Activity Activities Secure Data Sharing API - Version 15 API
  slug: open-coveo-secure-data-sharing-api-version-15-api
- collection_type: open
  name: Coveo Activity Activities Security Cache API
  slug: open-coveo-security-cache-api
- collection_type: open
  name: Coveo Activity Activities Security Identity API
  slug: open-coveo-security-identity-api
- collection_type: open
  name: Coveo Activity Activities Security Providers API
  slug: open-coveo-security-providers-api
- collection_type: open
  name: Coveo Activity Activities Security Providers Schedules API
  slug: open-coveo-security-providers-schedules-api
- collection_type: open
  name: Coveo Activity Activities Semantic Encoder Configuration API
  slug: open-coveo-semantic-encoder-configuration-api
- collection_type: open
  name: Coveo Activity Activities Setup API
  slug: open-coveo-setup-api
- collection_type: open
  name: Coveo Activity Activities Smart Snippets Configuration API
  slug: open-coveo-smart-snippets-configuration-api
- collection_type: open
  name: Coveo Activity Activities Snapshot Access API
  slug: open-coveo-snapshot-access-api
- collection_type: open
  name: Coveo Activity Activities Snapshot API
  slug: open-coveo-snapshot-api
- collection_type: open
  name: Coveo Activity Activities Snapshot Synchronization API
  slug: open-coveo-snapshot-synchronization-api
- collection_type: open
  name: Coveo Activity Activities Source Extension Configurations API
  slug: open-coveo-source-extension-configurations-api
- collection_type: open
  name: Coveo Activity Activities Source Item Types API
  slug: open-coveo-source-item-types-api
- collection_type: open
  name: Coveo Activity Activities Source Status API
  slug: open-coveo-source-status-api
- collection_type: open
  name: Coveo Activity Activities Sources API
  slug: open-coveo-sources-api
- collection_type: open
  name: Coveo Activity Activities Statement groups API
  slug: open-coveo-statement-groups-api
- collection_type: open
  name: Coveo Activity Activities Statements V1 API
  slug: open-coveo-statements-v1-api
- collection_type: open
  name: Coveo Activity Activities Statements V2 API
  slug: open-coveo-statements-v2-api
- collection_type: open
  name: Coveo Activity Activities Statistics API - Version 14 API
  slug: open-coveo-statistics-api-version-14-api
- collection_type: open
  name: Coveo Activity Activities Statistics API - Version 15 API
  slug: open-coveo-statistics-api-version-15-api
- collection_type: open
  name: Coveo Activity Activities Stream API
  slug: open-coveo-stream-api
- collection_type: open
  name: Coveo Activity Activities Streaming Model Response API
  slug: open-coveo-streaming-model-response-api
- collection_type: open
  name: Coveo Activity Activities Subscription API
  slug: open-coveo-subscription-api
- collection_type: open
  name: Coveo Activity Activities Synonym API
  slug: open-coveo-synonym-api
- collection_type: open
  name: Coveo Activity Activities Temporary Access API
  slug: open-coveo-temporary-access-api
- collection_type: open
  name: Coveo Activity Activities Token Certificates API
  slug: open-coveo-token-certificates-api
- collection_type: open
  name: Coveo Activity Activities Usage Analytics Event Validation API API
  slug: open-coveo-usage-analytics-event-validation-api-api
- collection_type: open
  name: Coveo Activity Activities User Statistics API - Version 15 API
  slug: open-coveo-user-statistics-api-version-15-api
- collection_type: open
  name: Coveo Activity Activities Users API - Version 14 API
  slug: open-coveo-users-api-version-14-api
- collection_type: open
  name: Coveo Activity Activities Users API - Version 15 API
  slug: open-coveo-users-api-version-15-api
- collection_type: open
  name: Coveo Activity Activities Users API
  slug: open-coveo-users-api
- collection_type: open
  name: Coveo Activity Activities Vault API
  slug: open-coveo-vault-api
- collection_type: open
  name: Coveo Activity Activities View Definitions API
  slug: open-coveo-view-definitions-api
- collection_type: open
  name: Coveo Activity Activities Zendesk API
  slug: open-coveo-zendesk-api
common:
- group: company
  title: ''
  type: Blog
  url: https://ir.coveo.com/en/news-events/press-releases
- group: company
  title: ''
  type: BlogRSS
  url: https://ir.coveo.com/en/news-events/press-releases/rss
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coveo.com/en/pricing
- group: other
  href: https://artifacts.apis.io/coveo/capabilities/coveo-capability-edges.yml
  title: Coveo Business Capability Map
  type: CapabilityMap
  url: capabilities/coveo-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/coveo/overview
- group: agent
  href: https://artifacts.apis.io/coveo/agentic-access/coveo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coveo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coveo/security/coveo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coveo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coveo/security/coveo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coveo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/coveo/authentication/coveo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coveo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coveo/scopes/coveo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coveo-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.coveo.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coveo.com/
- group: other
  title: ''
  type: APIOverview
  url: https://docs.coveo.com/en/143/
- group: company
  title: ''
  type: DeveloperBlog
  url: https://blog.coveo.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/coveo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coveo.com/en/company/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coveo.com/en/company/legal/privacy-statement
- group: operate
  title: ''
  type: Support
  url: https://connect.coveo.com/s/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coveo
- group: build
  title: ''
  type: Integrations
  url: https://www.coveo.com/en/integrations
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://www.coveo.com/blog/conversational-analytics/
- group: build
  title: platform-client (JavaScript)
  type: SDKs
  url: https://github.com/coveo/platform-client
- group: build
  title: push-api-client (JavaScript)
  type: SDKs
  url: https://github.com/coveo/push-api-client.js
- group: build
  title: push-api-client (Java)
  type: SDKs
  url: https://github.com/coveo/push-api-client.java
- group: build
  title: push-api-client (Python)
  type: SDKs
  url: https://github.com/coveo/push-api-client.py
- group: build
  title: coveo.analytics.js
  type: SDKs
  url: https://github.com/coveo/coveo.analytics.js
- group: build
  title: Coveo CLI
  type: CLI
  url: https://github.com/coveo/cli
- group: build
  title: Coveo Atomic / Headless (ui-kit)
  type: Tools
  url: https://github.com/coveo/ui-kit
- group: build
  title: Coveo Search UI Framework
  type: Tools
  url: https://github.com/coveo/search-ui
- group: build
  title: Plasma (React components)
  type: Tools
  url: https://github.com/coveo/plasma
- group: build
  title: Coveo SAP Commerce Connector
  type: Tools
  url: https://github.com/coveo/coveo-sap-commerce-connector
- group: company
  title: source.coveo.com
  type: DeveloperBlog
  url: https://source.coveo.com/
- group: commercial
  href: https://artifacts.apis.io/coveo/plans/coveo-plans-pricing.yml
  title: Plans Pricing
  type: Plans
  url: plans/coveo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coveo/rate-limits/coveo-rate-limits.yml
  title: Rate Limits
  type: RateLimits
  url: rate-limits/coveo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coveo/finops/coveo-finops.yml
  title: FinOps
  type: FinOps
  url: finops/coveo-finops.yml
- group: design
  href: https://artifacts.apis.io/coveo/rules/coveo-spectral-rules.yml
  title: Spectral Rules
  type: SpectralRules
  url: rules/coveo-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/coveo/vocabulary/coveo-vocabulary.yaml
  title: Vocabulary
  type: Vocabulary
  url: vocabulary/coveo-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/coveo/json-ld/coveo-analytics-context.jsonld
  title: JSON-LD Context
  type: JSONLD
  url: json-ld/coveo-analytics-context.jsonld
- group: design
  href: https://artifacts.apis.io/coveo/json-ld/coveo-commerce-context.jsonld
  title: JSON-LD Context
  type: JSONLD
  url: json-ld/coveo-commerce-context.jsonld
- group: design
  href: https://artifacts.apis.io/coveo/json-ld/coveo-context.jsonld
  title: JSON-LD Context
  type: JSONLD
  url: json-ld/coveo-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.coveo.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/coveo/terms/coveo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coveo-terms-of-service.yml
created: '2025-02-08'
description: Coveo is a cloud-based AI-relevance platform that delivers personalized search, recommendations, and discovery experiences across digital workplaces, customer service portals, websites, and commerce storefronts. The Coveo platform exposes a family of REST APIs covering search, content indexing (Push and Stream), usage analytics, machine learning, commerce, and platform administration.
examples:
- key_count: 5
  name: Coveo Search Querysuggestpostv3 Example
  slug: coveo-search-querysuggestpostv3-example
- key_count: 5
  name: Coveo Search Retrievepassagev3 Example
  slug: coveo-search-retrievepassagev3-example
- key_count: 5
  name: Coveo Search Searchusingpost Example
  slug: coveo-search-searchusingpost-example
- key_count: 5
  name: Coveo Search Searchusingpostv3 Example
  slug: coveo-search-searchusingpostv3-example
- key_count: 5
  name: Coveo Search Valuespost Example
  slug: coveo-search-valuespost-example
finops:
- has_sources: true
  method: derived
  name: Coveo Finops
  primary_unit: ''
  service_category: ''
  slug: coveo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coveo.png
json_schemas:
- name: Coveo Search PassageV3
  property_count: 3
  slug: coveo-search-passagev3
- name: Coveo Search RestFacetRequest
  property_count: 0
  slug: coveo-search-restfacetrequest
- name: Coveo Search RestFacetResult
  property_count: 8
  slug: coveo-search-restfacetresult
- name: Coveo Search RestFacetResultValue
  property_count: 8
  slug: coveo-search-restfacetresultvalue
- name: Coveo Search RestGroupBy
  property_count: 17
  slug: coveo-search-restgroupby
- name: Coveo Search RestGroupByResult
  property_count: 5
  slug: coveo-search-restgroupbyresult
- name: Coveo Search RestGroupByValue
  property_count: 11
  slug: coveo-search-restgroupbyvalue
- name: Coveo Search RestHighlightResponse
  property_count: 2
  slug: coveo-search-resthighlightresponse
- name: Coveo Search RestQueryCorrection
  property_count: 2
  slug: coveo-search-restquerycorrection
- name: Coveo Search RestQueryFunction
  property_count: 4
  slug: coveo-search-restqueryfunction
- name: Coveo Search RestQueryParameters
  property_count: 71
  slug: coveo-search-restqueryparameters
- name: Coveo Search RestQueryParentResult
  property_count: 0
  slug: coveo-search-restqueryparentresult
- name: Coveo Search RestQueryResponse
  property_count: 29
  slug: coveo-search-restqueryresponse
- name: Coveo Search RestQueryResult
  property_count: 37
  slug: coveo-search-restqueryresult
- name: Coveo Search RestRankingFunction
  property_count: 3
  slug: coveo-search-restrankingfunction
- name: Coveo Search RetrievePassagesRequestV3
  property_count: 9
  slug: coveo-search-retrievepassagesrequestv3
- name: Coveo Search RetrievePassagesResponseV3
  property_count: 2
  slug: coveo-search-retrievepassagesresponsev3
json_structures:
- name: Coveo Search Passagev3 Structure
  property_count: 0
  slug: coveo-search-passagev3-structure
- name: Coveo Search Restfacetrequest Structure
  property_count: 0
  slug: coveo-search-restfacetrequest-structure
- name: Coveo Search Restfacetresult Structure
  property_count: 0
  slug: coveo-search-restfacetresult-structure
- name: Coveo Search Restfacetresultvalue Structure
  property_count: 0
  slug: coveo-search-restfacetresultvalue-structure
- name: Coveo Search Restgroupby Structure
  property_count: 0
  slug: coveo-search-restgroupby-structure
- name: Coveo Search Restgroupbyresult Structure
  property_count: 0
  slug: coveo-search-restgroupbyresult-structure
- name: Coveo Search Restgroupbyvalue Structure
  property_count: 0
  slug: coveo-search-restgroupbyvalue-structure
- name: Coveo Search Resthighlightresponse Structure
  property_count: 0
  slug: coveo-search-resthighlightresponse-structure
- name: Coveo Search Restquerycorrection Structure
  property_count: 0
  slug: coveo-search-restquerycorrection-structure
- name: Coveo Search Restqueryfunction Structure
  property_count: 0
  slug: coveo-search-restqueryfunction-structure
- name: Coveo Search Restqueryparameters Structure
  property_count: 0
  slug: coveo-search-restqueryparameters-structure
- name: Coveo Search Restqueryparentresult Structure
  property_count: 0
  slug: coveo-search-restqueryparentresult-structure
- name: Coveo Search Restqueryresponse Structure
  property_count: 0
  slug: coveo-search-restqueryresponse-structure
- name: Coveo Search Restqueryresult Structure
  property_count: 0
  slug: coveo-search-restqueryresult-structure
- name: Coveo Search Restrankingfunction Structure
  property_count: 0
  slug: coveo-search-restrankingfunction-structure
- name: Coveo Search Retrievepassagesrequestv3 Structure
  property_count: 0
  slug: coveo-search-retrievepassagesrequestv3-structure
- name: Coveo Search Retrievepassagesresponsev3 Structure
  property_count: 0
  slug: coveo-search-retrievepassagesresponsev3-structure
jsonld:
- class_count: 4
  name: Coveo Analytics Context
  property_count: 23
  slug: coveo-analytics-context
- class_count: 2
  name: Coveo Commerce Context
  property_count: 19
  slug: coveo-commerce-context
- class_count: 5
  name: Coveo Context
  property_count: 32
  slug: coveo-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-10-06'
name: Coveo
nav: Providers
network: true
overview: 'Coveo publishes 31 API contracts, indexed on the [APIs.io](https://apis.io/) network as 152 APIs, including Activities API, Administration API - Version 15 API, Advanced Model Configurations API, and 149 more. Tagged areas include Artificial Intelligence, Analytics, Catalog, Commerce, and Customers.


  The Coveo catalog on APIs.io includes 3 JSON-LD contexts and 2 Spectral governance rulesets.


  Coveo''s developer surface includes engineering blog, pricing, authentication, documentation, GitHub presence, support, CLI, and 35 more developer resources.'
plans:
- name: Coveo Plans Pricing
  plan_count: 0
  slug: coveo-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Coveo Rate Limits
  slug: coveo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Coveo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: coveo-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Coveo API Rules
  rule_count: 48
  severity_counts:
    error: 12
    hint: 0
    info: 18
    warn: 18
  slug: coveo-spectral-rules
scopes:
- name: Coveo Scopes
  scope_count: 1
  slug: coveo-scopes
  summary_line: 1 scope · authorizationCode/implicit
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.14
      facet: regulatory
      mean: 15.1
      score: 36.0
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 46.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.91
  coverage:
    artifact_dirs: 30
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 27.3
    contract_quality: 70.2
    developer_ergonomics: 54.7
    discoverability: 76.7
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 152
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/coveo/coveo-2026-06-20T175131.png
security:
- kind: authentication
  name: Coveo Authentication
  slug: coveo-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Coveo Domain Security
  slug: coveo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Coveo Vulnerability Disclosure
  slug: coveo-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
slug: coveo
tags:
- Artificial Intelligence
- Analytics
- Catalog
- Commerce
- Customers
- Experience
- Machine Learning
- Personalization
- Recommendations
- Search
- Canada
website: https://www.coveo.com
---
