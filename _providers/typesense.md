---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Typesense Agentic Access
  operation_count: 21
  slug: typesense-agentic-access
  summary_line: 21 operations · 12 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: http://localhost:8108
  baseurl_source: declared
  description: Log and retrieve user interaction events such as clicks, conversions, and visits for tracking search behavior and personalization.
  name: Typesense Analytics Events API
  phrasing_intents:
  - id: createAnalyticsEvent
    intent: Log a search behavior event
    question: How do I record a user click on a search result?
  - id: listAnalyticsEvents
    intent: List search analytics events
    question: Which clicks, conversions or visits have been logged?
  phrasing_ops: 2
  slug: typesense-analytics-events-api
- baseURL: http://localhost:8108
  baseurl_source: declared
  description: Operational endpoints for managing the analytics subsystem.
  name: Typesense Analytics Operations API
  phrasing_intents:
  - id: flushAnalytics
    intent: Flush analytics data to disk
    question: How do I make sure search analytics data is saved before a restart?
  - id: getAnalyticsStatus
    intent: Check the analytics subsystem status
    question: Is the analytics subsystem operational right now?
  phrasing_ops: 2
  slug: typesense-analytics-operations-api
- baseURL: http://localhost:8108
  baseurl_source: declared
  description: Create and manage analytics rules that control how search queries and user events are aggregated for query suggestions and relevance tuning.
  name: Typesense Analytics Rules API
  phrasing_intents:
  - id: listAnalyticsRules
    intent: List analytics rules
    question: Which analytics rules are configured for aggregating queries or events?
  - id: createAnalyticsRule
    intent: Create an analytics rule
    question: How do I start tracking frequently searched queries as a popular_queries rule?
  - id: getAnalyticsRule
    intent: Get an analytics rule
    question: What type and parameters does a specific analytics rule have?
  - id: upsertAnalyticsRule
    intent: Create or update an analytics rule
    question: How do I create an analytics rule if it doesn't exist yet?
  - id: deleteAnalyticsRule
    intent: Delete an analytics rule
    question: How do I remove an analytics rule I no longer need?
  phrasing_ops: 5
  slug: typesense-analytics-rules-api
- baseURL: https://cloud.typesense.org/api/v1
  baseurl_source: declared
  description: Create, retrieve, update, and terminate Typesense Cloud clusters. Manage cluster lifecycle and generate Typesense Server API keys.
  name: Typesense Cluster Management API
  phrasing_intents:
  - id: createCluster
    intent: Provision a new Typesense Cloud cluster
    question: How do I provision a new Typesense Cloud cluster?
  - id: listClusters
    intent: List my Typesense Cloud clusters
    question: Which Typesense Cloud clusters do I have?
  - id: getCluster
    intent: Get a Typesense Cloud cluster
    question: What is the status and configuration of one cluster?
  - id: updateCluster
    intent: Rename or reconfigure a cluster
    question: Can I rename an existing cluster?
  - id: terminateCluster
    intent: Terminate a Typesense Cloud cluster
    question: How do I permanently destroy a cluster?
  - id: generateApiKey
    intent: Generate API keys for a cluster
    question: How do I get admin and search-only API keys for a cluster?
  phrasing_ops: 6
  slug: typesense-cluster-management-api
- baseURL: https://cloud.typesense.org/api/v1
  baseurl_source: declared
  description: Schedule, retrieve, list, and cancel configuration changes to running clusters such as memory upgrades, version changes, and HA toggles.
  name: Typesense Configuration Changes API
  phrasing_intents:
  - id: createConfigurationChange
    intent: Schedule a cluster configuration change
    question: How do I upgrade a cluster's memory or vCPU allocation?
  - id: listConfigurationChanges
    intent: List pending and applied configuration changes
    question: Which configuration changes are scheduled or applied to my cluster?
  - id: getConfigurationChange
    intent: Retrieve a scheduled configuration change
    question: What are the details of a specific configuration change?
  - id: updateConfigurationChange
    intent: Cancel a scheduled configuration change
    question: How do I cancel a pending cluster upgrade?
  phrasing_ops: 4
  slug: typesense-configuration-changes-api
- baseURL: https://cloud.typesense.org/api/v1
  baseurl_source: declared
  description: Manage Typesense Server configuration parameters for cloud clusters.
  name: Typesense Server Configuration Parameters API
  phrasing_intents:
  - id: getServerConfigurationParameters
    intent: Get a cluster's Typesense server config
    question: What cache size and thread pool is my Typesense cluster currently using?
  - id: updateServerConfigurationParameters
    intent: Change a cluster's Typesense server config
    question: How do I raise the cache size on my Typesense cluster?
  phrasing_ops: 2
  slug: typesense-server-configuration-parameters-api
- baseURL: http://localhost:8108
  baseurl_source: declared
  description: A collection is defined by a schema
  name: Typesense Collections API
  slug: typesense-collections-api
- baseURL: http://localhost:8108
  baseurl_source: declared
  description: Conversational Search (RAG)
  name: Typesense Conversations API
  slug: typesense-conversations-api
- baseURL: http://localhost:8108
  baseurl_source: declared
  description: Manage curation sets
  name: Typesense Curation Sets API
  slug: typesense-curation-sets-api
- baseURL: http://localhost:8108
  baseurl_source: declared
  description: Debugging information
  name: Typesense Debug API
  slug: typesense-debug-api
- baseURL: http://localhost:8108
  baseurl_source: declared
  description: A document is an individual record to be indexed and belongs to a collection
  name: Typesense Documents API
  slug: typesense-documents-api
- baseURL: http://localhost:8108
  baseurl_source: declared
  description: The health API from Typesense, for health.
  name: Typesense Health API
  slug: typesense-health-api
- baseURL: http://localhost:8108
  baseurl_source: declared
  description: Manage API Keys with fine-grain access control
  name: Typesense Keys API
  slug: typesense-keys-api
- baseURL: http://localhost:8108
  baseurl_source: declared
  description: Manage NL search models
  name: Typesense Nl Search Models API
  slug: typesense-nl-search-models-api
- baseURL: http://localhost:8108
  baseurl_source: declared
  description: Manage Typesense cluster
  name: Typesense Operations API
  slug: typesense-operations-api
- baseURL: http://localhost:8108
  baseurl_source: declared
  description: Store and reference search parameters
  name: Typesense Presets API
  slug: typesense-presets-api
- baseURL: http://localhost:8108
  baseurl_source: declared
  description: Manage stemming dictionaries
  name: Typesense Stemming API
  slug: typesense-stemming-api
- baseURL: http://localhost:8108
  baseurl_source: declared
  description: Manage stopwords sets
  name: Typesense Stopwords API
  slug: typesense-stopwords-api
- baseURL: http://localhost:8108
  baseurl_source: declared
  description: Manage synonyms
  name: Typesense Synonyms API
  slug: typesense-synonyms-api
- baseURL: http://localhost:8108
  baseurl_source: declared
  description: Typesense can aggregate search queries for both analytics purposes and for query suggestions.
  name: Typesense Analytics API
  slug: typesense-analytics-api
artifact_total: 202
asyncapis:
- description: ''
  name: Typesense Webhooks
  slug: typesense-webhooks
collections:
- collection_type: open
  name: Typesense Analytics API
  slug: open-typesense-analytics-api
- collection_type: open
  name: Typesense Analytics Analytics Events API
  slug: open-typesense-analytics-events-api
- collection_type: open
  name: Typesense Analytics Analytics Events Analytics Operations API
  slug: open-typesense-analytics-operations-api
- collection_type: open
  name: Typesense Analytics Analytics Events Analytics Rules API
  slug: open-typesense-analytics-rules-api
- collection_type: open
  name: Typesense Analytics Analytics Events API Keys API
  slug: open-typesense-api-keys-api
- collection_type: open
  name: Typesense Cloud Management API
  slug: open-typesense-cloud-management-api
- collection_type: open
  name: Typesense Analytics Analytics Events Cluster Management API
  slug: open-typesense-cluster-management-api
- collection_type: open
  name: Typesense Analytics Analytics Events Collection Aliases API
  slug: open-typesense-collection-aliases-api
- collection_type: open
  name: Typesense Analytics Analytics Events Collections API
  slug: open-typesense-collections-api
- collection_type: open
  name: Typesense Analytics Analytics Events Configuration API
  slug: open-typesense-configuration-api
- collection_type: open
  name: Typesense Analytics Analytics Events Configuration Changes API
  slug: open-typesense-configuration-changes-api
- collection_type: open
  name: Typesense Analytics Analytics Events Conversation Models API
  slug: open-typesense-conversation-models-api
- collection_type: open
  name: Typesense Analytics Analytics Events Conversational Search API
  slug: open-typesense-conversational-search-api
- collection_type: open
  name: Typesense Analytics Analytics Events Curation Sets API
  slug: open-typesense-curation-sets-api
- collection_type: open
  name: Typesense Analytics Analytics Events Documents API
  slug: open-typesense-documents-api
- collection_type: open
  name: Typesense Analytics Analytics Events Monitoring API
  slug: open-typesense-monitoring-api
- collection_type: open
  name: Typesense Analytics Analytics Events Multi-Search API
  slug: open-typesense-multi-search-api
- collection_type: open
  name: Typesense Analytics Analytics Events NL Search Models API
  slug: open-typesense-nl-search-models-api
- collection_type: open
  name: Typesense Analytics Analytics Events Operations API
  slug: open-typesense-operations-api
- collection_type: open
  name: Typesense Analytics Analytics Events Presets API
  slug: open-typesense-presets-api
- collection_type: open
  name: Typesense Analytics Analytics Events Search API
  slug: open-typesense-search-api
- collection_type: open
  name: Typesense Analytics Analytics Events Server Configuration Parameters API
  slug: open-typesense-server-configuration-parameters-api
- collection_type: open
  name: Typesense Analytics Analytics Events Stemming API
  slug: open-typesense-stemming-api
- collection_type: open
  name: Typesense Analytics Analytics Events Stopwords API
  slug: open-typesense-stopwords-api
- collection_type: open
  name: Typesense Analytics Analytics Events Synonym Sets API
  slug: open-typesense-synonym-sets-api
- collection_type: open
  name: Typesense Analytics Analytics Events Vector Collections API
  slug: open-typesense-vector-collections-api
- collection_type: open
  name: Typesense Analytics Analytics Events Vector Search API
  slug: open-typesense-vector-search-api
common:
- group: build
  href: https://artifacts.apis.io/typesense/mcp/typesense-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/typesense-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/typesense/rules/typesense-rules.yml
  title: ''
  type: Spectral
  url: rules/typesense-rules.yml
- group: design
  href: https://artifacts.apis.io/typesense/rules/typesense-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/typesense-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/typesense/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/typesense/asyncapi/typesense-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/typesense-webhooks.yml
- group: design
  href: https://artifacts.apis.io/typesense/data-model/typesense-data-model.yml
  title: ''
  type: DataModel
  url: data-model/typesense-data-model.yml
- group: design
  href: https://artifacts.apis.io/typesense/errors/typesense-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/typesense-problem-types.yml
- group: design
  href: https://artifacts.apis.io/typesense/conformance/typesense-conformance.yml
  title: ''
  type: Conformance
  url: conformance/typesense-conformance.yml
- group: other
  href: https://artifacts.apis.io/typesense/overlays/typesense-analytics-events-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/typesense-analytics-events-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/typesense/llms/typesense-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/typesense-llms.txt
- group: agent
  href: https://artifacts.apis.io/typesense/mcp/typesense-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/typesense-mcp.yml
- group: agent
  href: https://artifacts.apis.io/typesense/well-known/typesense-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/typesense-well-known.yml
- group: other
  href: https://artifacts.apis.io/typesense/hosts/typesense-hosts.yml
  title: ''
  type: Hosts
  url: hosts/typesense-hosts.yml
- group: build
  href: https://artifacts.apis.io/typesense/integrations/typesense-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/typesense-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/typesense/vendors/typesense-vendors.yml
  title: ''
  type: Vendors
  url: vendors/typesense-vendors.yml
- group: build
  href: https://artifacts.apis.io/typesense/packages/typesense-packages.yml
  title: ''
  type: SDKs
  url: packages/typesense-packages.yml
- group: build
  href: https://artifacts.apis.io/typesense/packages/typesense-packages.yml
  title: ''
  type: Packages
  url: packages/typesense-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://typesense.org/support
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.docker.com/accounts/organization/setup/orgs/
- group: commercial
  href: https://artifacts.apis.io/typesense/plans/typesense-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/typesense-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/typesense/rate-limits/typesense-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/typesense-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/typesense/finops/typesense-finops.yml
  title: ''
  type: FinOps
  url: finops/typesense-finops.yml
- group: other
  href: https://artifacts.apis.io/typesense/capabilities/typesense-capability-edges.yml
  title: Typesense Business Capability Map
  type: CapabilityMap
  url: capabilities/typesense-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/typesense/agentic-access/typesense-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/typesense-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/typesense/security/typesense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/typesense-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/typesense/authentication/typesense-authentication.yml
  title: ''
  type: Authentication
  url: authentication/typesense-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/typesense
- group: company
  title: ''
  type: Website
  url: https://typesense.org
- group: docs
  title: ''
  type: Documentation
  url: https://typesense.org/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/typesense
- group: company
  title: ''
  type: Blog
  url: https://typesense.org/blog/
- group: operate
  title: ''
  type: Slack Community
  url: https://join.slack.com/t/typesense-community/shared_invite/zt-2fetvh0pw-ft5y2YQlq4FS3fVDFTfWJA
- group: other
  title: ''
  type: Docker Hub
  url: https://hub.docker.com/r/typesense/typesense
- group: build
  title: ''
  type: npm
  url: https://www.npmjs.com/package/typesense
- group: commercial
  title: ''
  type: Pricing
  url: https://typesense.org/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://typesense.org/privacy/
- group: design
  href: https://artifacts.apis.io/typesense/json-ld/typesense-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/typesense-context.jsonld
- group: docs
  href: https://artifacts.apis.io/typesense/json-schema/typesense-collection-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/typesense-collection-schema.json
- group: docs
  href: https://artifacts.apis.io/typesense/json-schema/typesense-search-result-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/typesense-search-result-schema.json
- group: docs
  href: https://artifacts.apis.io/typesense/json-schema/typesense-analytics-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/typesense-analytics-event-schema.json
- group: design
  href: https://artifacts.apis.io/typesense/json-structure/typesense-collection-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/typesense-collection-structure.json
- group: design
  href: https://artifacts.apis.io/typesense/json-structure/typesense-search-result-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/typesense-search-result-structure.json
- group: design
  href: https://artifacts.apis.io/typesense/vocabulary/typesense-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/typesense-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/typesense/rules/typesense-rules.yml
  title: ''
  type: SpectralRules
  url: rules/typesense-rules.yml
- group: other
  href: https://artifacts.apis.io/typesense/privacy/typesense-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/typesense-privacy-policy.yml
created: '2026-05-03'
description: Typesense is a fast, typo-tolerant, open-source search engine designed for developer productivity. It provides instant search experiences with support for full-text search, faceting, filtering, sorting, geo-based search, vector search, and conversational AI search. Typesense is available as an open-source self-hosted solution or as a managed cloud service via Typesense Cloud.
examples:
- key_count: 2
  name: Typesense Create Collection Example
  slug: typesense-create-collection-example
- key_count: 2
  name: Typesense Index Document Example
  slug: typesense-index-document-example
- key_count: 2
  name: Typesense Multi Search Example
  slug: typesense-multi-search-example
- key_count: 2
  name: Typesense Search Example
  slug: typesense-search-example
features:
- 'Open Source: GPL v3 self-hosted, free at any scale'
- Cloud Small from ~$0.045/hr (0.5 GB RAM, single node)
- Cloud Medium from ~$0.18/hr (2 GB RAM, single node)
- 'Cloud HA Multi-node: ~3x base for 3-node cluster'
- 'Enterprise custom: dedicated support, self-hosted Enterprise license'
- Typo-tolerant full-text search
- Geosearch and faceted search
- Vector search and hybrid search
- Federated multi-collection search
- REST API with scoped API keys
- Configurable per-key rate limits
- InstantSearch.js compatibility
- Auto-suggestions and autocomplete
- Synonyms, stop words, stemming
- Curation rules for promoted results
- Open-source SDKs for many languages
finops:
- has_sources: true
  method: generated
  name: Typesense Finops
  primary_unit: ''
  service_category: Search
  slug: typesense-finops
  template: false
image: https://typesense.org/favicon-32x32.png
json_schemas:
- name: AnalyticsEventCreateResponse
  property_count: 1
  slug: typesense-analytics-event-create-response
- name: AnalyticsEventCreateSchema
  property_count: 3
  slug: typesense-analytics-event-create-schema
- name: Typesense Analytics Event
  property_count: 3
  slug: typesense-analytics-event
- name: AnalyticsRuleCreateSchema
  property_count: 3
  slug: typesense-analytics-rule-create-schema
- name: AnalyticsRule
  property_count: 4
  slug: typesense-analytics-rule
- name: AnalyticsStatus
  property_count: 2
  slug: typesense-analytics-status
- name: AnalyticsEvent
  property_count: 4
  slug: typesense-analyticsevent
- name: AnalyticsEventCreateResponse
  property_count: 1
  slug: typesense-analyticseventcreateresponse
- name: AnalyticsEventCreateSchema
  property_count: 3
  slug: typesense-analyticseventcreateschema
- name: AnalyticsRule
  property_count: 4
  slug: typesense-analyticsrule
- name: AnalyticsRuleCreateSchema
  property_count: 3
  slug: typesense-analyticsrulecreateschema
- name: AnalyticsStatus
  property_count: 2
  slug: typesense-analyticsstatus
- name: ApiKeyDeleteResponse
  property_count: 1
  slug: typesense-api-key-delete-response
- name: ApiKeySchema
  property_count: 6
  slug: typesense-api-key-schema
- name: ApiKey
  property_count: 8
  slug: typesense-api-key
- name: ApiKeysResponse
  property_count: 1
  slug: typesense-api-keys-response
- name: ApiKey
  property_count: 7
  slug: typesense-apikey
- name: ApiKeySchema
  property_count: 5
  slug: typesense-apikeyschema
- name: ApiKeysResponse
  property_count: 1
  slug: typesense-apikeysresponse
- name: APIStatsResponse
  property_count: 13
  slug: typesense-apistats-response
- name: ClusterApiKeys
  property_count: 2
  slug: typesense-cluster-api-keys
- name: ClusterCreateSchema
  property_count: 11
  slug: typesense-cluster-create-schema
- name: Cluster
  property_count: 15
  slug: typesense-cluster
- name: ClusterUpdateSchema
  property_count: 2
  slug: typesense-cluster-update-schema
- name: ClusterApiKeys
  property_count: 2
  slug: typesense-clusterapikeys
- name: ClusterCreateSchema
  property_count: 11
  slug: typesense-clustercreateschema
- name: ClusterUpdateSchema
  property_count: 2
  slug: typesense-clusterupdateschema
- name: CollectionAliasSchema
  property_count: 1
  slug: typesense-collection-alias-schema
- name: CollectionAlias
  property_count: 2
  slug: typesense-collection-alias
- name: CollectionAliasesResponse
  property_count: 1
  slug: typesense-collection-aliases-response
- name: CollectionResponse
  property_count: 12
  slug: typesense-collection-response
- name: CollectionSchema
  property_count: 10
  slug: typesense-collection-schema
- name: Typesense Collection
  property_count: 11
  slug: typesense-collection
- name: CollectionUpdateSchema
  property_count: 4
  slug: typesense-collection-update-schema
- name: CollectionAlias
  property_count: 2
  slug: typesense-collectionalias
- name: CollectionAliasesResponse
  property_count: 1
  slug: typesense-collectionaliasesresponse
- name: CollectionAliasSchema
  property_count: 1
  slug: typesense-collectionaliasschema
- name: CollectionResponse
  property_count: 8
  slug: typesense-collectionresponse
- name: CollectionSchema
  property_count: 9
  slug: typesense-collectionschema
- name: CollectionUpdateSchema
  property_count: 3
  slug: typesense-collectionupdateschema
- name: ConfigurationChangeCreateSchema
  property_count: 8
  slug: typesense-configuration-change-create-schema
- name: ConfigurationChange
  property_count: 8
  slug: typesense-configuration-change
- name: ConfigurationChange
  property_count: 8
  slug: typesense-configurationchange
- name: ConfigurationChangeCreateSchema
  property_count: 8
  slug: typesense-configurationchangecreateschema
- name: ConversationModelCreateSchema
  property_count: 12
  slug: typesense-conversation-model-create-schema
- name: ConversationModelSchema
  property_count: 12
  slug: typesense-conversation-model-schema
- name: ConversationModelUpdateSchema
  property_count: 12
  slug: typesense-conversation-model-update-schema
- name: ConversationalSearchResult
  property_count: 5
  slug: typesense-conversationalsearchresult
- name: ConversationModel
  property_count: 6
  slug: typesense-conversationmodel
- name: ConversationModelCreateSchema
  property_count: 7
  slug: typesense-conversationmodelcreateschema
- name: ConversationModelUpdateSchema
  property_count: 4
  slug: typesense-conversationmodelupdateschema
- name: CurationItemCreateSchema
  property_count: 14
  slug: typesense-curation-item-create-schema
- name: CurationItemDeleteSchema
  property_count: 1
  slug: typesense-curation-item-delete-schema
- name: CurationItemSchema
  property_count: 14
  slug: typesense-curation-item-schema
- name: CurationSetCreateSchema
  property_count: 2
  slug: typesense-curation-set-create-schema
- name: CurationSetDeleteSchema
  property_count: 1
  slug: typesense-curation-set-delete-schema
- name: CurationSetSchema
  property_count: 3
  slug: typesense-curation-set-schema
- name: CurationItem
  property_count: 4
  slug: typesense-curationitem
- name: CurationItemSchema
  property_count: 3
  slug: typesense-curationitemschema
- name: CurationSet
  property_count: 1
  slug: typesense-curationset
- name: CurationSetSchema
  property_count: 1
  slug: typesense-curationsetschema
- name: DirtyValues
  property_count: 0
  slug: typesense-dirtyvalues
- name: EmbedConfig
  property_count: 2
  slug: typesense-embedconfig
- name: FacetCounts
  property_count: 3
  slug: typesense-facetcounts
- name: Field
  property_count: 17
  slug: typesense-field
- name: HealthStatus
  property_count: 1
  slug: typesense-health-status
- name: HealthStatus
  property_count: 1
  slug: typesense-healthstatus
- name: IndexAction
  property_count: 0
  slug: typesense-indexaction
- name: MultiSearchResult
  property_count: 2
  slug: typesense-multi-search-result
- name: MultiSearchSearchesParameter
  property_count: 3
  slug: typesense-multi-search-searches-parameter
- name: MultiSearchParameters
  property_count: 9
  slug: typesense-multisearchparameters
- name: MultiSearchResult
  property_count: 2
  slug: typesense-multisearchresult
- name: NLSearchModelCreateSchema
  property_count: 21
  slug: typesense-nlsearch-model-create-schema
- name: NLSearchModelDeleteSchema
  property_count: 1
  slug: typesense-nlsearch-model-delete-schema
- name: NLSearchModelSchema
  property_count: 21
  slug: typesense-nlsearch-model-schema
- name: NLSearchModelUpdateSchema
  property_count: 21
  slug: typesense-nlsearch-model-update-schema
- name: NLSearchModel
  property_count: 3
  slug: typesense-nlsearchmodel
- name: NLSearchModelCreateSchema
  property_count: 3
  slug: typesense-nlsearchmodelcreateschema
- name: NLSearchModelUpdateSchema
  property_count: 3
  slug: typesense-nlsearchmodelupdateschema
- name: PresetDeleteSchema
  property_count: 1
  slug: typesense-preset-delete-schema
- name: PresetSchema
  property_count: 2
  slug: typesense-preset-schema
- name: Preset
  property_count: 2
  slug: typesense-preset
- name: PresetUpsertSchema
  property_count: 1
  slug: typesense-preset-upsert-schema
- name: PresetsRetrieveSchema
  property_count: 1
  slug: typesense-presets-retrieve-schema
- name: PresetUpsertSchema
  property_count: 1
  slug: typesense-presetupsertschema
- name: SchemaChangeStatus
  property_count: 3
  slug: typesense-schema-change-status
- name: SchemaChangeStatus
  property_count: 3
  slug: typesense-schemachangestatus
- name: Typesense Search Result
  property_count: 11
  slug: typesense-search-result
- name: SearchGroupedHit
  property_count: 3
  slug: typesense-searchgroupedhit
- name: SearchHighlight
  property_count: 7
  slug: typesense-searchhighlight
- name: SearchResult
  property_count: 11
  slug: typesense-searchresult
- name: SearchResultHit
  property_count: 8
  slug: typesense-searchresulthit
- name: ServerConfigurationParameters
  property_count: 3
  slug: typesense-server-configuration-parameters
- name: ServerConfigurationParameters
  property_count: 3
  slug: typesense-serverconfigurationparameters
- name: StemmingDictionary
  property_count: 2
  slug: typesense-stemming-dictionary
- name: StemmingDictionary
  property_count: 2
  slug: typesense-stemmingdictionary
- name: StopwordsSetRetrieveSchema
  property_count: 1
  slug: typesense-stopwords-set-retrieve-schema
- name: StopwordsSetSchema
  property_count: 3
  slug: typesense-stopwords-set-schema
- name: StopwordsSetUpsertSchema
  property_count: 2
  slug: typesense-stopwords-set-upsert-schema
- name: StopwordsSetsRetrieveAllSchema
  property_count: 1
  slug: typesense-stopwords-sets-retrieve-all-schema
- name: StopwordsSet
  property_count: 3
  slug: typesense-stopwordsset
- name: StopwordsSetUpsertSchema
  property_count: 2
  slug: typesense-stopwordssetupsertschema
- name: SuccessStatus
  property_count: 1
  slug: typesense-success-status
- name: SuccessStatus
  property_count: 1
  slug: typesense-successstatus
- name: SynonymItemDeleteSchema
  property_count: 1
  slug: typesense-synonym-item-delete-schema
- name: SynonymItemSchema
  property_count: 5
  slug: typesense-synonym-item-schema
- name: SynonymItemUpsertSchema
  property_count: 4
  slug: typesense-synonym-item-upsert-schema
- name: SynonymSetCreateSchema
  property_count: 1
  slug: typesense-synonym-set-create-schema
- name: SynonymSetDeleteSchema
  property_count: 1
  slug: typesense-synonym-set-delete-schema
- name: SynonymSetSchema
  property_count: 2
  slug: typesense-synonym-set-schema
- name: SynonymItem
  property_count: 3
  slug: typesense-synonymitem
- name: SynonymItemSchema
  property_count: 2
  slug: typesense-synonymitemschema
- name: SynonymSet
  property_count: 1
  slug: typesense-synonymset
- name: SynonymSetSchema
  property_count: 1
  slug: typesense-synonymsetschema
- name: VectorCollectionResponse
  property_count: 4
  slug: typesense-vectorcollectionresponse
- name: VectorCollectionSchema
  property_count: 4
  slug: typesense-vectorcollectionschema
- name: VectorField
  property_count: 8
  slug: typesense-vectorfield
- name: VectorMultiSearchParameters
  property_count: 8
  slug: typesense-vectormultisearchparameters
- name: VectorSearchHit
  property_count: 5
  slug: typesense-vectorsearchhit
- name: VectorSearchResult
  property_count: 6
  slug: typesense-vectorsearchresult
- name: VoiceQueryModelConfig
  property_count: 1
  slug: typesense-voicequerymodelconfig
json_structures:
- name: Typesense Collection Structure
  property_count: 7
  slug: typesense-collection-structure
- name: Typesense Search Result Structure
  property_count: 9
  slug: typesense-search-result-structure
- name: Typesense Structure
  property_count: 0
  slug: typesense-structure
jsonld:
- class_count: 0
  name: Typesense Context
  property_count: 12
  slug: typesense-context
layout: provider
mcp_servers:
- description: Remote MCP server at cloud.typesense.org over HTTP.
  name: Typesense MCP Server
  slug: typesense
modified: '2026-05-19'
name: Typesense
nav: Providers
network: true
overview: 'Typesense publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Analytics Events API, Analytics Operations API, Analytics Rules API, and 17 more. Tagged areas include Full-Text Search, Open Source, Search Engines, Typo Tolerance, and Vector Search.


  The Typesense catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Typesense''s developer surface includes support, getting-started guide, authentication, documentation, engineering blog, pricing, and 39 more developer resources.'
plans:
- name: Typesense Plans Pricing
  plan_count: 5
  slug: typesense-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: Typesense Rate Limits
  slug: typesense-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Typesense — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: typesense-jsonschema-spectral-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 48.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.0
  coverage:
    artifact_dirs: 39
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 34.1
    contract_quality: 74.0
    developer_ergonomics: 52.8
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/typesense/typesense-2026-06-20T195907.png
security:
- kind: authentication
  name: Typesense Authentication
  slug: typesense-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Typesense Domain Security
  slug: typesense-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: search-collection
  slug: typesense-search
  url: https://artifacts.apis.io/typesense/skills/typesense-search.md
slug: typesense
tags:
- Full-Text Search
- Open Source
- Search Engines
- Typo Tolerance
- Vector Search
- Search
website: https://typesense.org
---
