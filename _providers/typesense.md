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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: full
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Typesense Agentic Access
  operation_count: 21
  slug: typesense-agentic-access
  summary_line: 21 operations · 12 acting · 1 human-in-the-loop
api_count: 2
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
artifact_total: 131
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
  title: ''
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
  type: TermsOfService
  url: https://typesense.org/terms/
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
- name: Typesense Analytics Event
  property_count: 3
  slug: typesense-analytics-event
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
- name: ApiKey
  property_count: 7
  slug: typesense-apikey
- name: ApiKeySchema
  property_count: 5
  slug: typesense-apikeyschema
- name: ApiKeysResponse
  property_count: 1
  slug: typesense-apikeysresponse
- name: Cluster
  property_count: 15
  slug: typesense-cluster
- name: ClusterApiKeys
  property_count: 2
  slug: typesense-clusterapikeys
- name: ClusterCreateSchema
  property_count: 11
  slug: typesense-clustercreateschema
- name: ClusterUpdateSchema
  property_count: 2
  slug: typesense-clusterupdateschema
- name: Typesense Collection
  property_count: 11
  slug: typesense-collection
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
- name: ConfigurationChange
  property_count: 8
  slug: typesense-configurationchange
- name: ConfigurationChangeCreateSchema
  property_count: 8
  slug: typesense-configurationchangecreateschema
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
  slug: typesense-healthstatus
- name: IndexAction
  property_count: 0
  slug: typesense-indexaction
- name: MultiSearchParameters
  property_count: 9
  slug: typesense-multisearchparameters
- name: MultiSearchResult
  property_count: 2
  slug: typesense-multisearchresult
- name: NLSearchModel
  property_count: 3
  slug: typesense-nlsearchmodel
- name: NLSearchModelCreateSchema
  property_count: 3
  slug: typesense-nlsearchmodelcreateschema
- name: NLSearchModelUpdateSchema
  property_count: 3
  slug: typesense-nlsearchmodelupdateschema
- name: Preset
  property_count: 2
  slug: typesense-preset
- name: PresetUpsertSchema
  property_count: 1
  slug: typesense-presetupsertschema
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
  slug: typesense-serverconfigurationparameters
- name: StemmingDictionary
  property_count: 2
  slug: typesense-stemmingdictionary
- name: StopwordsSet
  property_count: 3
  slug: typesense-stopwordsset
- name: StopwordsSetUpsertSchema
  property_count: 2
  slug: typesense-stopwordssetupsertschema
- name: SuccessStatus
  property_count: 1
  slug: typesense-successstatus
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
overview: 'Typesense publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics Events API, Analytics Operations API, Analytics Rules API, and 3 more. Tagged areas include Full-Text Search, Open Source, Search Engines, Typo Tolerance, and Vector Search.


  The Typesense catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Typesense''s developer surface includes authentication, documentation, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: Typesense Plans Pricing
  plan_count: 5
  slug: typesense-plans-pricing
random_paper: 12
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
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 38.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.31
  coverage:
    artifact_dirs: 28
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 27.7
    contract_governance: 29.5
    contract_quality: 67.6
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 11.9
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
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
