---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 129
  human_in_the_loop: 7
  name: Fastly Agentic Access
  operation_count: 256
  slug: fastly-agentic-access
  summary_line: 256 operations · 129 acting · 7 human-in-the-loop
api_count: 22
apis:
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing ACL containers within a service version.
  name: Fastly ACL API
  phrasing_intents:
  - id: listAcls
    intent: List ACLs on a service version
    question: Which access control lists are configured on a version of my service?
  - id: createAcl
    intent: Create an ACL on a service version
    question: How do I create a new access control list on a service version?
  - id: getAcl
    intent: Get an ACL on a service version
    question: What IP ranges does a specific ACL on a service version contain?
  - id: updateAcl
    intent: Rename or update an ACL on a service version
    question: Can I rename an ACL on a service version?
  - id: deleteAcl
    intent: Delete an ACL from a service version
    question: How do I remove an access control list from a service version?
  phrasing_ops: 5
  slug: fastly-acl-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing individual entries within an ACL, including IP addresses and CIDR ranges. Entries are versionless and take effect immediately.
  name: Fastly ACL Entry API
  phrasing_intents:
  - id: listAclEntries
    intent: List the entries in an ACL
    question: Which IP addresses are in my ACL?
  - id: createAclEntry
    intent: Add an IP or subnet to an ACL
    question: How do I allow a single IP address through my ACL?
  - id: bulkUpdateAclEntries
    intent: Create, update or delete many ACL entries at once
    question: Can I add or remove a large number of IPs in one ACL request?
  - id: getAclEntry
    intent: Get one ACL entry
    question: What IP and subnet does a specific ACL entry cover?
  - id: updateAclEntry
    intent: Change an ACL entry
    question: Can I change the subnet of an existing ACL entry?
  - id: deleteAclEntry
    intent: Remove an entry from an ACL
    question: How do I blocklist an IP address by removing it from my ACL?
  phrasing_ops: 6
  slug: fastly-acl-entry-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Alerts API from Fastly — 3 operation(s) for alerts.
  name: Fastly Alerts API
  phrasing_intents:
  - id: listAlertDefinitions
    intent: List alert definitions
    question: Which alert definitions are set up for my services?
  - id: createAlertDefinition
    intent: Create an alert definition
    question: How do I create a new alert that notifies me when a metric crosses a threshold?
  - id: getAlertDefinition
    intent: Get an alert definition
    question: What metric and thresholds does a particular alert definition use?
  - id: updateAlertDefinition
    intent: Update an alert definition
    question: Can I change the metric or thresholds on an existing alert definition?
  - id: deleteAlertDefinition
    intent: Delete an alert definition
    question: How do I remove an alert definition I no longer need?
  - id: listAlertHistory
    intent: List alert history
    question: What alert events have fired recently?
  phrasing_ops: 6
  slug: fastly-alerts-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for enabling and managing the API Discovery product that identifies API endpoints in service traffic.
  name: Fastly API Discovery API
  phrasing_intents:
  - id: getApiDiscoveryStatus
    intent: Check API Discovery enablement
    question: Is API Discovery turned on for my service?
  - id: enableApiDiscovery
    intent: Enable API Discovery
    question: How do I turn on API Discovery for a service?
  - id: disableApiDiscovery
    intent: Disable API Discovery
    question: How do I turn off API Discovery for a service?
  phrasing_ops: 3
  slug: fastly-api-discovery-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing automation tokens used by non-human clients such as CI/CD pipelines and build systems.
  name: Fastly Automation Tokens API
  phrasing_intents:
  - id: listAutomationTokens
    intent: List automation tokens
    question: Which automation tokens exist in my account?
  - id: createAutomationToken
    intent: Create an automation token
    question: How do I create a token for my CI/CD pipeline?
  - id: getAutomationToken
    intent: Get an automation token
    question: What scopes and role does a given automation token have?
  - id: revokeAutomationToken
    intent: Revoke an automation token
    question: How do I invalidate a leaked automation token?
  phrasing_ops: 4
  slug: fastly-automation-tokens-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing backends (origin servers) that a Fastly service routes requests to.
  name: Fastly Backend API
  phrasing_intents:
  - id: listBackends
    intent: List backends on a service version
    question: Which origin servers are configured for my service version?
  - id: createBackend
    intent: Add a backend to a service version
    question: How do I add an origin server to a Fastly service version?
  - id: getBackend
    intent: Get a backend on a service version
    question: What address and port does a particular backend use?
  - id: updateBackend
    intent: Update a backend on a service version
    question: How do I change the address or port of an existing backend?
  - id: deleteBackend
    intent: Delete a backend from a service version
    question: How do I remove an origin server from a service version?
  phrasing_ops: 5
  slug: fastly-backend-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for enabling and managing the Bot Management product on Fastly services.
  name: Fastly Bot Management API
  phrasing_intents:
  - id: getBotManagementStatus
    intent: Check Bot Management enablement
    question: Is Bot Management turned on for my service?
  - id: enableBotManagement
    intent: Enable Bot Management
    question: How do I turn Bot Management on for a service?
  - id: disableBotManagement
    intent: Disable Bot Management
    question: How do I turn Bot Management off for a service?
  phrasing_ops: 3
  slug: fastly-bot-management-api
- baseURL: https://storage.fastly.com
  baseurl_source: contract
  description: The Buckets API from Fastly — 2 operation(s) for buckets.
  name: Fastly Buckets API
  phrasing_intents:
  - id: listBuckets
    intent: List object storage buckets
    question: Which object storage buckets do I have in Fastly?
  - id: createBucket
    intent: Create an object storage bucket
    question: How do I create a new bucket for storing objects?
  - id: deleteBucket
    intent: Delete an object storage bucket
    question: How do I delete a bucket I no longer need?
  phrasing_ops: 3
  slug: fastly-buckets-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing cache settings that control cache lifetimes and behavior at the edge.
  name: Fastly Cache Settings API
  phrasing_intents:
  - id: listCacheSettings
    intent: List cache settings on a service version
    question: Which cache settings are configured on a specific version of my Fastly service?
  - id: createCacheSettings
    intent: Set cache lifetime for a service version
    question: How do I cache objects for a fixed number of seconds on my service?
  phrasing_ops: 2
  slug: fastly-cache-settings-api
- baseURL: https://api.fastly.ai
  baseurl_source: contract
  description: The Chat Completions API from Fastly — 2 operation(s) for chat completions.
  name: Fastly Chat Completions API
  phrasing_intents:
  - id: createOpenAiChatCompletion
    intent: Send a chat completion request to OpenAI
    question: How do I send a chat completion request to OpenAI through Fastly?
  - id: generateGeminiContent
    intent: Generate content with Google Gemini
    question: How do I generate content with Google Gemini through Fastly?
  phrasing_ops: 2
  slug: fastly-chat-completions-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing conditions that control when configuration objects are applied during request processing.
  name: Fastly Condition API
  phrasing_intents:
  - id: listConditions
    intent: List conditions on a service version
    question: Which conditions are configured on a version of my Fastly service?
  - id: createCondition
    intent: Create a condition on a service version
    question: How do I add a condition that runs only on requests from a certain IP?
  phrasing_ops: 2
  slug: fastly-condition-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing config stores that provide low-latency read access to configuration data from Compute services.
  name: Fastly Config Store API
  phrasing_intents:
  - id: listConfigStores
    intent: List config stores
    question: Which config stores exist in my account?
  - id: createConfigStore
    intent: Create a config store
    question: How do I create a config store for my Compute services?
  - id: getConfigStore
    intent: Get a config store
    question: What are the details of one config store?
  - id: updateConfigStore
    intent: Rename a config store
    question: Can I rename an existing config store?
  - id: deleteConfigStore
    intent: Delete a config store
    question: How do I delete a config store and its items?
  phrasing_ops: 5
  slug: fastly-config-store-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Content Status API from Fastly — 1 operation(s) for content status.
  name: Fastly Content Status API
  phrasing_intents:
  - id: checkContentCacheStatus
    intent: Check whether content is cached at the edge
    question: Is a given URL cached at the Fastly edge?
  phrasing_ops: 1
  slug: fastly-content-status-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Custom Dashboards API from Fastly — 2 operation(s) for custom dashboards.
  name: Fastly Custom Dashboards API
  phrasing_intents:
  - id: listCustomDashboards
    intent: List custom dashboards
    question: Which custom dashboards have I created for Observability?
  - id: createCustomDashboard
    intent: Create a custom dashboard
    question: How do I create a custom dashboard for my service?
  - id: getCustomDashboard
    intent: Get a custom dashboard
    question: How do I view the widgets and settings of one custom dashboard?
  - id: updateCustomDashboard
    intent: Update a custom dashboard
    question: How do I change the widgets on an existing custom dashboard?
  - id: deleteCustomDashboard
    intent: Delete a custom dashboard
    question: How do I delete a custom dashboard I no longer use?
  phrasing_ops: 5
  slug: fastly-custom-dashboards-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for uploading and managing full custom VCL files.
  name: Fastly Custom VCL API
  phrasing_intents:
  - id: listCustomVcl
    intent: List custom VCL files on a service version
    question: Which custom VCL files have I uploaded to a service version?
  - id: createCustomVcl
    intent: Upload a custom VCL file
    question: How do I upload my own VCL code to a service version?
  phrasing_ops: 2
  slug: fastly-custom-vcl-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for retrieving and updating customer account information.
  name: Fastly Customer API
  phrasing_intents:
  - id: getCurrentCustomer
    intent: Get my customer account
    question: Which customer account am I authenticated against?
  - id: getCustomer
    intent: Get a customer account
    question: How do I look up another customer's account by ID?
  - id: updateCustomer
    intent: Update a customer account
    question: Can I rename my customer account?
  phrasing_ops: 3
  slug: fastly-customer-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for enabling, configuring, and managing DDoS Protection on Fastly services.
  name: Fastly DDoS Protection API
  phrasing_intents:
  - id: getDdosProtectionStatus
    intent: Check DDoS Protection status
    question: Is DDoS Protection enabled on my service?
  - id: enableDdosProtection
    intent: Enable DDoS Protection
    question: How do I turn on DDoS Protection for a service?
  - id: disableDdosProtection
    intent: Disable DDoS Protection
    question: How do I turn off DDoS Protection on a service?
  - id: getDdosProtectionConfiguration
    intent: Get DDoS Protection configuration
    question: What are the current DDoS Protection settings for a service?
  phrasing_ops: 4
  slug: fastly-ddos-protection-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing dictionary containers within a service version.
  name: Fastly Dictionary API
  phrasing_intents:
  - id: listDictionaries
    intent: List dictionaries on a service version
    question: Which dictionaries are configured on a particular version of my Fastly service?
  - id: createDictionary
    intent: Create a dictionary on a service version
    question: How do I create a new dictionary for a service version?
  - id: getDictionary
    intent: Get a dictionary on a service version
    question: What are the details of one dictionary on a service version?
  - id: updateDictionary
    intent: Update a dictionary on a service version
    question: Can I rename an existing dictionary on a service version?
  - id: deleteDictionary
    intent: Delete a dictionary from a service version
    question: How do I remove a dictionary from a service version?
  phrasing_ops: 5
  slug: fastly-dictionary-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for retrieving metadata about a dictionary.
  name: Fastly Dictionary Info API
  phrasing_intents:
  - id: getDictionaryInfo
    intent: Get metadata about an edge dictionary
    question: How many items are in my Fastly edge dictionary?
  phrasing_ops: 1
  slug: fastly-dictionary-info-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing individual key-value pairs within a dictionary. Items are versionless and take effect within approximately 30 seconds.
  name: Fastly Dictionary Item API
  phrasing_intents:
  - id: listDictionaryItems
    intent: List a dictionary's key-value pairs
    question: What key-value pairs are stored in my edge dictionary?
  - id: bulkUpdateDictionaryItems
    intent: Bulk update dictionary items
    question: Can I create, update and delete several dictionary items in one request?
  - id: createDictionaryItem
    intent: Add one key-value pair to a dictionary
    question: How do I add a single key-value pair to an edge dictionary?
  - id: getDictionaryItem
    intent: Get one dictionary item
    question: What value is stored under a given key in my dictionary?
  - id: upsertDictionaryItem
    intent: Create or update a dictionary item
    question: How do I create a dictionary entry if it doesn't exist, or update it if it does?
  - id: updateDictionaryItem
    intent: Update a dictionary item's value
    question: How do I change the value of an existing dictionary entry?
  - id: deleteDictionaryItem
    intent: Delete a dictionary item
    question: How do I remove a key-value pair from a dictionary?
  phrasing_ops: 7
  slug: fastly-dictionary-item-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Diff API from Fastly — 1 operation(s) for diff.
  name: Fastly Diff API
  phrasing_intents:
  - id: diffServiceVersions
    intent: Compare two versions of a service
    question: How do I see what changed between two versions of a service?
  phrasing_ops: 1
  slug: fastly-diff-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Directors API from Fastly — 2 operation(s) for directors.
  name: Fastly Directors API
  phrasing_intents:
  - id: listDirectors
    intent: List directors in a service version
    question: Which directors are configured in my service version?
  - id: createDirector
    intent: Create a director in a service version
    question: How do I add a new director to a service version?
  - id: getDirector
    intent: Get a director in a service version
    question: What backends does a particular director use?
  - id: deleteDirector
    intent: Delete a director in a service version
    question: How do I remove a director from a service version?
  phrasing_ops: 4
  slug: fastly-directors-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Docs API from Fastly — 1 operation(s) for docs.
  name: Fastly Docs API
  phrasing_intents:
  - id: getApiDocs
    intent: Get the API reference documentation
    question: Where is the full API reference for Fastly's services?
  phrasing_ops: 1
  slug: fastly-docs-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing domain associations with Fastly service versions, including DNS validation and configuration checks.
  name: Fastly Domain API
  phrasing_intents:
  - id: listDomains
    intent: List domains on a service version
    question: Which hostnames are attached to my service's current version?
  - id: createDomain
    intent: Add a domain to a service version
    question: How do I point a new hostname at my service version?
  - id: getDomain
    intent: Get a domain on a service version
    question: What are the details of one domain on a service version?
  - id: updateDomain
    intent: Update a domain on a service version
    question: Can I change the comment on a domain attached to a service version?
  - id: deleteDomain
    intent: Remove a domain from a service version
    question: How do I stop routing traffic to a hostname on my service version?
  - id: checkDomain
    intent: Check a single domain's DNS configuration
    question: Is one specific domain correctly pointing at Fastly?
  - id: checkDomains
    intent: Check DNS configuration for all domains
    question: Are all hostnames on my service version pointing at Fastly?
  phrasing_ops: 7
  slug: fastly-domain-api
- baseURL: https://rt.fastly.com
  baseurl_source: contract
  description: Domain-level analytics endpoints providing per-domain metrics for Fastly services.
  name: Fastly Domain Inspector API
  phrasing_intents:
  - id: getDomainInspectorRealtimeStats
    intent: Get real-time per-domain metrics
    question: How many requests and how much bandwidth is a domain getting right now?
  phrasing_ops: 1
  slug: fastly-domain-inspector-api
- baseURL: https://api.fastly.ai
  baseurl_source: contract
  description: The Embeddings API from Fastly — 1 operation(s) for embeddings.
  name: Fastly Embeddings API
  phrasing_intents:
  - id: createEmbeddings
    intent: Create vector embeddings for text
    question: How do I turn a prompt into vector embeddings for semantic caching?
  phrasing_ops: 1
  slug: fastly-embeddings-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Events API from Fastly — 2 operation(s) for events.
  name: Fastly Events API
  phrasing_intents:
  - id: listDdosEvents
    intent: List DDoS protection events
    question: What DDoS attacks has Fastly protected me from?
  - id: getDdosEvent
    intent: Get one DDoS protection event
    question: What happened in a specific DDoS event?
  phrasing_ops: 2
  slug: fastly-events-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing header manipulation rules that add, modify, or remove HTTP headers during request and response processing.
  name: Fastly Header API
  phrasing_intents:
  - id: listHeaders
    intent: List header manipulation rules
    question: Which headers are added, modified or removed in my service version?
  - id: createHeader
    intent: Add a request or response header rule
    question: How do I add a header to every request or response?
  phrasing_ops: 2
  slug: fastly-header-api
- baseURL: https://rt.fastly.com
  baseurl_source: contract
  description: Historical statistics endpoints providing aggregated analytics data for Fastly services over configurable time ranges.
  name: Fastly Historical Stats API
  phrasing_intents:
  - id: getHistoricalStats
    intent: Get historical stats for all services
    question: How much bandwidth and error rate did all my services use last month?
  - id: getHistoricalStatsByService
    intent: Get historical stats for one service
    question: How did a single service perform over a custom time range?
  - id: getHistoricalStatsByField
    intent: Pull a single historical stats field for all services
    question: Can I get the cache hit ratio across all my services for a time range?
  phrasing_ops: 3
  slug: fastly-historical-stats-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing identity and access management roles that define sets of permissions for users.
  name: Fastly IAM Roles API
  phrasing_intents:
  - id: listRoles
    intent: List identity and access management roles
    question: What IAM roles exist in my Fastly account?
  - id: getRole
    intent: Get an IAM role and its permissions
    question: What permissions does a given IAM role grant?
  phrasing_ops: 2
  slug: fastly-iam-roles-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing service groups that organize services for access control purposes.
  name: Fastly IAM Service Groups API
  phrasing_intents:
  - id: listServiceGroups
    intent: List service groups for access control
    question: Which service groups exist for organizing access to my services?
  - id: createServiceGroup
    intent: Create a service group
    question: How do I group several services together for access control?
  phrasing_ops: 2
  slug: fastly-iam-service-groups-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing user groups that organize users and assign them roles and service group access.
  name: Fastly IAM User Groups API
  phrasing_intents:
  - id: listUserGroups
    intent: List IAM user groups
    question: Which user groups exist in my account for organizing users?
  - id: createUserGroup
    intent: Create an IAM user group
    question: How do I create a new user group to organize users?
  phrasing_ops: 2
  slug: fastly-iam-user-groups-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for enabling and managing the Image Optimizer product on Fastly services.
  name: Fastly Image Optimizer API
  phrasing_intents:
  - id: getImageOptimizerStatus
    intent: Check Image Optimizer enablement
    question: Is Image Optimizer enabled on my service?
  - id: enableImageOptimizer
    intent: Enable Image Optimizer
    question: How do I turn on Image Optimizer for a service?
  - id: disableImageOptimizer
    intent: Disable Image Optimizer
    question: How do I turn off Image Optimizer for a service?
  phrasing_ops: 3
  slug: fastly-image-optimizer-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Insights API from Fastly — 1 operation(s) for insights.
  name: Fastly Insights API
  phrasing_intents:
  - id: listInsights
    intent: List Observability insights
    question: What insights are available for my services in Observability?
  phrasing_ops: 1
  slug: fastly-insights-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing KV stores that provide persistent key-value storage accessible from Compute services.
  name: Fastly KV Store API
  phrasing_intents:
  - id: listKvStores
    intent: List KV stores
    question: Which key-value stores exist in my account?
  - id: createKvStore
    intent: Create a KV store
    question: How do I create a key-value store for my Compute service?
  - id: getKvStore
    intent: Get a KV store
    question: What are the details of one KV store?
  - id: deleteKvStore
    intent: Delete a KV store
    question: How do I delete a KV store and everything in it?
  phrasing_ops: 4
  slug: fastly-kv-store-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing individual items within a KV store.
  name: Fastly KV Store Item API
  phrasing_intents:
  - id: listKvStoreKeys
    intent: List keys in a KV store
    question: Which keys are stored in my KV store?
  - id: getKvStoreItem
    intent: Get a KV store item
    question: What value is stored under a given key in my KV store?
  - id: upsertKvStoreItem
    intent: Insert or update a key-value item
    question: How do I save a value into a Compute KV store?
  - id: deleteKvStoreItem
    intent: Delete a KV store item
    question: How do I remove a key from a KV store?
  phrasing_ops: 4
  slug: fastly-kv-store-item-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Log Aggregations API from Fastly — 1 operation(s) for log aggregations.
  name: Fastly Log Aggregations API
  phrasing_intents:
  - id: aggregateLogData
    intent: Aggregate log data for observability
    question: How do I run a log aggregation query for my observability data?
  phrasing_ops: 1
  slug: fastly-log-aggregations-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Log Explorer API from Fastly — 1 operation(s) for log explorer.
  name: Fastly Log Explorer API
  phrasing_intents:
  - id: searchLogs
    intent: Search log entries
    question: How do I search log entries from my services?
  phrasing_ops: 1
  slug: fastly-log-explorer-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing Google BigQuery logging endpoints on Fastly services.
  name: Fastly Logging BigQuery API
  phrasing_intents:
  - id: listLogBigQuery
    intent: List BigQuery logging endpoints
    question: Which BigQuery destinations are logging my service's real-time data?
  - id: createLogBigQuery
    intent: Send real-time logs to BigQuery
    question: How do I stream my real-time logs into BigQuery?
  phrasing_ops: 2
  slug: fastly-logging-bigquery-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing Datadog logging endpoints on Fastly services.
  name: Fastly Logging Datadog API
  phrasing_intents:
  - id: listLogDatadog
    intent: List Datadog logging endpoints
    question: Which Datadog endpoints are configured on my service version?
  - id: createLogDatadog
    intent: Create a Datadog logging endpoint
    question: How do I send my Fastly logs to Datadog?
  phrasing_ops: 2
  slug: fastly-logging-datadog-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing HTTPS logging endpoints on Fastly services.
  name: Fastly Logging HTTPS API
  phrasing_intents:
  - id: listLogHttps
    intent: List HTTPS log endpoints
    question: Which HTTPS endpoints are configured to receive my service's logs?
  - id: createLogHttps
    intent: Send logs to an HTTPS endpoint
    question: How do I send my service's logs to an HTTPS endpoint?
  phrasing_ops: 2
  slug: fastly-logging-https-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing Amazon S3 logging endpoints on Fastly services.
  name: Fastly Logging S3 API
  phrasing_intents:
  - id: listLogS3
    intent: List S3 logging endpoints
    question: Which S3 buckets are my Fastly service's real-time logs being sent to?
  - id: createLogS3
    intent: Send real-time logs to an S3 bucket
    question: How do I stream my Fastly logs into an Amazon S3 bucket?
  phrasing_ops: 2
  slug: fastly-logging-s3-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing Splunk logging endpoints on Fastly services.
  name: Fastly Logging Splunk API
  phrasing_intents:
  - id: listLogSplunk
    intent: List Splunk logging endpoints
    question: Which Splunk endpoints are configured on my service version?
  - id: createLogSplunk
    intent: Create a Splunk logging endpoint
    question: How do I send my Fastly logs to Splunk?
  phrasing_ops: 2
  slug: fastly-logging-splunk-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing syslog logging endpoints on Fastly services.
  name: Fastly Logging Syslog API
  phrasing_intents:
  - id: listLogSyslog
    intent: List syslog logging endpoints
    question: Which syslog endpoints are configured for my service version?
  - id: createLogSyslog
    intent: Create a syslog logging endpoint
    question: How do I send my Fastly logs to a syslog server?
  - id: getLogSyslog
    intent: Get a syslog logging endpoint
    question: What address and port does one syslog endpoint use?
  - id: updateLogSyslog
    intent: Update a syslog logging endpoint
    question: How do I change the address of an existing syslog endpoint?
  - id: deleteLogSyslog
    intent: Delete a syslog logging endpoint
    question: How do I stop logging to a syslog endpoint?
  phrasing_ops: 5
  slug: fastly-logging-syslog-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Notification Service API from Fastly — 2 operation(s) for notification service.
  name: Fastly Notification Service API
  phrasing_intents:
  - id: listNotificationIntegrations
    intent: List notification integrations
    question: Which notification integrations are configured for my account?
  - id: createNotificationIntegration
    intent: Create a notification integration
    question: How do I send alert notifications to a service like Slack or PagerDuty?
  - id: getNotificationIntegration
    intent: Get a notification integration
    question: How do I view one notification integration by ID?
  - id: deleteNotificationIntegration
    intent: Delete a notification integration
    question: How do I stop sending alerts to a service by removing its integration?
  phrasing_ops: 4
  slug: fastly-notification-service-api
- baseURL: https://storage.fastly.com
  baseurl_source: contract
  description: The Objects API from Fastly — 2 operation(s) for objects.
  name: Fastly Objects API
  phrasing_intents:
  - id: listObjects
    intent: List objects in a bucket
    question: What files are stored in my object storage bucket?
  - id: putObject
    intent: Upload an object to a bucket
    question: How do I upload a file to object storage?
  - id: getObject
    intent: Get an object from a bucket
    question: How do I download a file stored in object storage?
  - id: headObject
    intent: Check an object's metadata without downloading it
    question: Can I check whether an object exists in a bucket without downloading it?
  - id: deleteObject
    intent: Delete an object from a bucket
    question: How do I delete a file from object storage?
  phrasing_ops: 5
  slug: fastly-objects-api
- baseURL: https://rt.fastly.com
  baseurl_source: contract
  description: Origin-level analytics endpoints providing metrics about requests to origin servers behind Fastly services.
  name: Fastly Origin Inspector API
  phrasing_intents:
  - id: getOriginInspectorRealtimeStats
    intent: Get real-time origin metrics
    question: How do I see real-time request and error metrics for one origin on my service?
  phrasing_ops: 1
  slug: fastly-origin-inspector-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing Compute service packages (WebAssembly binaries).
  name: Fastly Package API
  phrasing_intents:
  - id: getPackage
    intent: Get a Compute package
    question: How do I download the WebAssembly package for a Compute version?
  - id: uploadPackage
    intent: Upload a Compute package
    question: How do I deploy a WebAssembly package to a Compute version?
  phrasing_ops: 2
  slug: fastly-package-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Pages API from Fastly — 2 operation(s) for pages.
  name: Fastly Pages API
  phrasing_intents:
  - id: listCspPages
    intent: List client-side protection pages
    question: Which pages have client-side protection enabled?
  - id: createCspPage
    intent: Add a page to client-side protection
    question: How do I protect a new page with client-side protection?
  - id: getCspPage
    intent: Get a client-side protection page
    question: What is configured on one protected page?
  - id: updateCspPage
    intent: Update a client-side protection page
    question: Can I change the configuration of a protected page?
  - id: deleteCspPage
    intent: Remove a page from client-side protection
    question: How do I take a page off client-side protection?
  phrasing_ops: 5
  slug: fastly-pages-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing platform TLS bulk certificates where Fastly manages certificate deployment across the edge network.
  name: Fastly Platform TLS API
  phrasing_intents:
  - id: listBulkTlsCertificates
    intent: List platform TLS bulk certificates
    question: Which platform TLS bulk certificates have I uploaded for bulk deployment?
  - id: createBulkTlsCertificate
    intent: Upload a platform TLS bulk certificate
    question: How do I upload a bundle of certificates for bulk deployment?
  - id: getBulkTlsCertificate
    intent: Get a platform TLS bulk certificate
    question: What are the details of one bulk TLS certificate?
  - id: updateBulkTlsCertificate
    intent: Replace a platform TLS bulk certificate
    question: Can I replace a bulk TLS certificate with a new one?
  - id: deleteBulkTlsCertificate
    intent: Delete a platform TLS bulk certificate
    question: How do I remove a bulk TLS certificate I no longer need?
  phrasing_ops: 5
  slug: fastly-platform-tls-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Policies API from Fastly — 3 operation(s) for policies.
  name: Fastly Policies API
  phrasing_intents:
  - id: listCspPolicies
    intent: List client-side protection policies
    question: What client-side protection policies are configured for my website?
  - id: createCspPolicy
    intent: Create a client-side protection policy
    question: How do I add a new client-side protection policy to a website?
  - id: getCspPolicy
    intent: Get a client-side protection policy
    question: What are the settings of one client-side protection policy?
  - id: updateCspPolicy
    intent: Update a client-side protection policy
    question: How do I change the settings of an existing client-side protection policy?
  - id: listCspPolicyReports
    intent: List reports for a client-side protection policy
    question: What reports have been generated for a client-side protection policy?
  phrasing_ops: 5
  slug: fastly-policies-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The POPs API from Fastly — 1 operation(s) for pops.
  name: Fastly POPs API
  phrasing_intents:
  - id: listPops
    intent: List Fastly Points of Presence
    question: Which data centers and POPs does Fastly have?
  phrasing_ops: 1
  slug: fastly-pops-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Public IP List API from Fastly — 1 operation(s) for public ip list.
  name: Fastly Public IP List API
  phrasing_intents:
  - id: getPublicIpList
    intent: Get Fastly's public IP ranges
    question: Which public IP ranges does Fastly use for its POPs?
  phrasing_ops: 1
  slug: fastly-public-ip-list-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Publishing API from Fastly — 1 operation(s) for publishing.
  name: Fastly Publishing API
  phrasing_intents:
  - id: publishMessages
    intent: Publish messages to Fanout subscribers
    question: How do I push messages to subscribers over HTTP, HTTP stream or WebSocket?
  phrasing_ops: 1
  slug: fastly-publishing-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for purging cached content from Fastly's edge network, including single URL purges, surrogate key purges, bulk surrogate key purges, and purge-all operations.
  name: Fastly Purging API
  phrasing_intents:
  - id: purgeSingleUrl
    intent: Purge a single cached URL
    question: How do I clear one stale page from the CDN cache?
  - id: purgeBySurrogateKey
    intent: Purge all objects with a surrogate key
    question: How do I invalidate every cached page tagged with a surrogate key?
  - id: bulkPurgeBySurrogateKey
    intent: Purge many surrogate keys in one request
    question: Can I invalidate a whole batch of cached objects tagged with different surrogate keys at once?
  - id: purgeAll
    intent: Purge every cached object in a service
    question: How do I clear the entire cache of a service immediately?
  phrasing_ops: 4
  slug: fastly-purging-api
- baseURL: https://rt.fastly.com
  baseurl_source: contract
  description: Real-time analytics endpoints providing second-by-second stats for Fastly services, served from rt.fastly.com.
  name: Fastly Real-Time Analytics API
  phrasing_intents:
  - id: getRealtimeStats
    intent: Get real-time analytics for a service
    question: How do I get second-by-second real-time analytics for my service starting at a timestamp?
  - id: getRealtimeStatsLast120Seconds
    intent: Get real-time analytics for the last 120 seconds
    question: What are the real-time stats for my service over the last two minutes?
  - id: getRealtimeStatsLastSecond
    intent: Get the most recent real-time entries
    question: How do I get the most recent real-time analytics entries for a service?
  phrasing_ops: 3
  slug: fastly-real-time-analytics-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing request settings that modify inbound requests at the edge.
  name: Fastly Request Settings API
  phrasing_intents:
  - id: listRequestSettings
    intent: List request settings for a service version
    question: What request settings are configured on my service version?
  - id: createRequestSettings
    intent: Create request settings for a service version
    question: How do I force SSL on requests to my service version?
  phrasing_ops: 2
  slug: fastly-request-settings-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing synthetic response objects that can be served directly from the edge without contacting an origin.
  name: Fastly Response Object API
  phrasing_intents:
  - id: listResponseObjects
    intent: List synthetic response objects
    question: Which synthetic responses are configured on my Fastly service version?
  - id: createResponseObject
    intent: Serve a synthetic response from the edge
    question: How do I return a custom error page from the edge without hitting my origin?
  phrasing_ops: 2
  slug: fastly-response-object-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Rules API from Fastly — 2 operation(s) for rules.
  name: Fastly Rules API
  phrasing_intents:
  - id: listRulesForEvent
    intent: List DDoS protection rules for an event
    question: Which DDoS protection rules are attached to an attack event?
  - id: getDdosRule
    intent: Get a DDoS protection rule
    question: How do I view one DDoS protection rule?
  - id: updateDdosRule
    intent: Enable or disable a DDoS protection rule
    question: Can I turn a DDoS protection rule on or off?
  phrasing_ops: 3
  slug: fastly-rules-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Scripts API from Fastly — 2 operation(s) for scripts.
  name: Fastly Scripts API
  phrasing_intents:
  - id: listCspScripts
    intent: List scripts on a website
    question: Which third-party scripts are running on my website?
  - id: getCspScript
    intent: Get one script on a website
    question: What is the current status of a specific script on my website?
  - id: updateCspScript
    intent: Update a script's status
    question: How do I change a script's authorization status on my website?
  phrasing_ops: 3
  slug: fastly-scripts-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing secret stores that provide encrypted storage for credentials and tokens accessible from Compute services.
  name: Fastly Secret Store API
  phrasing_intents:
  - id: listSecretStores
    intent: List secret stores
    question: Which secret stores hold my credentials?
  - id: createSecretStore
    intent: Create a secret store
    question: How do I create a secret store for my Compute app?
  - id: getSecretStore
    intent: Get a secret store
    question: What secrets are stored in a given secret store?
  - id: deleteSecretStore
    intent: Delete a secret store
    question: How do I delete a secret store and all its secrets?
  phrasing_ops: 4
  slug: fastly-secret-store-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Security Headers API from Fastly — 2 operation(s) for security headers.
  name: Fastly Security Headers API
  phrasing_intents:
  - id: listSecurityHeaders
    intent: List security headers for a website
    question: What security headers are configured for a website?
  - id: listHeaderEvents
    intent: List events for a website's security headers
    question: What security header events have happened on a website?
  phrasing_ops: 2
  slug: fastly-security-headers-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Server Pools API from Fastly — 2 operation(s) for server pools.
  name: Fastly Server Pools API
  phrasing_intents:
  - id: listServerPools
    intent: List server pools
    question: Which server pools are defined for my service?
  - id: createServerPool
    intent: Create a server pool
    question: How do I add a new pool of backend servers?
  - id: getServerPool
    intent: Get a server pool
    question: What backends are in a particular pool?
  - id: updateServerPool
    intent: Update a server pool
    question: Can I change the backends in an existing pool?
  - id: deleteServerPool
    intent: Delete a server pool
    question: How do I remove a pool of backend servers?
  phrasing_ops: 5
  slug: fastly-server-pools-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Servers API from Fastly — 2 operation(s) for servers.
  name: Fastly Servers API
  phrasing_intents:
  - id: listPoolServers
    intent: List servers in a load balancer pool
    question: Which backend servers are in a load balancer pool?
  - id: createPoolServer
    intent: Add a server to a load balancer pool
    question: How do I add a backend server to a pool?
  - id: getPoolServer
    intent: Get one server in a load balancer pool
    question: What are the settings of a specific server in a pool?
  - id: updatePoolServer
    intent: Update a server in a load balancer pool
    question: Can I change the weight or status of a server in a pool?
  - id: deletePoolServer
    intent: Remove a server from a load balancer pool
    question: How do I take a backend server out of a pool?
  phrasing_ops: 5
  slug: fastly-servers-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Service API from Fastly — 4 operation(s) for service.
  name: Fastly Service API
  phrasing_intents:
  - id: listServices
    intent: List my Fastly services
    question: Which Fastly services belong to my account?
  - id: createService
    intent: Create a service
    question: How do I set up a new service to proxy my website?
  - id: getService
    intent: Get a service
    question: What is the current active version of a service?
  - id: updateService
    intent: Update a service's details
    question: Can I rename an existing service?
  - id: deleteService
    intent: Delete a service
    question: How do I permanently delete a service?
  - id: getServiceDetails
    intent: Get a service's versions and settings
    question: Which versions does a service have, and what settings do they carry?
  - id: searchService
    intent: Find a service by name
    question: How do I find a service when I only know its name?
  phrasing_ops: 7
  slug: fastly-service-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing versions of a Fastly service. Each change to a service configuration creates a new version that can be activated or deactivated independently.
  name: Fastly Service Version API
  phrasing_intents:
  - id: listServiceVersions
    intent: List versions of a service
    question: Which versions exist for my Fastly service?
  - id: createServiceVersion
    intent: Create a new service version
    question: How do I create a new draft version of a service?
  - id: getServiceVersion
    intent: Get a service version
    question: What are the details of a specific service version?
  - id: updateServiceVersion
    intent: Update a service version
    question: Can I change the comment on a service version?
  - id: activateServiceVersion
    intent: Activate a service version
    question: How do I make a service version live?
  - id: deactivateServiceVersion
    intent: Deactivate a service version
    question: Can I take a service version off the live traffic?
  - id: cloneServiceVersion
    intent: Clone a service version
    question: Can I copy an existing service version to a new one?
  phrasing_ops: 7
  slug: fastly-service-version-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Sudo Mode API from Fastly — 1 operation(s) for sudo mode.
  name: Fastly Sudo Mode API
  phrasing_intents:
  - id: enableSudoMode
    intent: Enable Sudo Mode
    question: How do I turn on Sudo Mode for my account?
  phrasing_ops: 1
  slug: fastly-sudo-mode-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing TLS activations that enable TLS traffic termination for specific domains using custom certificates.
  name: Fastly TLS Activations API
  phrasing_intents:
  - id: listTlsActivations
    intent: List TLS activations
    question: Which domains have TLS traffic termination enabled?
  - id: createTlsActivation
    intent: Enable TLS for a domain
    question: How do I turn on TLS termination for a domain?
  - id: getTlsActivation
    intent: Get a TLS activation
    question: What certificate and configuration does a TLS activation use?
  - id: updateTlsActivation
    intent: Change a TLS activation
    question: Can I switch the certificate on an existing TLS activation?
  - id: deleteTlsActivation
    intent: Disable TLS for a domain
    question: How do I stop TLS termination for a domain?
  phrasing_ops: 5
  slug: fastly-tls-activations-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing custom TLS certificates that are used to terminate TLS traffic for one or more fully qualified domain names.
  name: Fastly TLS Certificates API
  phrasing_intents:
  - id: listTlsCertificates
    intent: List custom TLS certificates
    question: Which custom TLS certificates are uploaded to my account?
  - id: createTlsCertificate
    intent: Upload a custom TLS certificate
    question: How do I upload my own TLS certificate for a domain?
  - id: getTlsCertificate
    intent: Get a custom TLS certificate
    question: What are the details of one of my custom TLS certificates?
  - id: updateTlsCertificate
    intent: Replace a custom TLS certificate
    question: Can I replace an existing custom certificate with a new one?
  - id: deleteTlsCertificate
    intent: Delete a custom TLS certificate
    question: How do I remove a custom TLS certificate?
  phrasing_ops: 5
  slug: fastly-tls-certificates-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing private keys used to sign TLS certificates.
  name: Fastly TLS Private Keys API
  phrasing_intents:
  - id: listTlsPrivateKeys
    intent: List TLS private keys
    question: Which private keys does my account have?
  - id: createTlsPrivateKey
    intent: Upload a TLS private key
    question: How do I upload a private key so I can sign a certificate?
  - id: getTlsPrivateKey
    intent: Get a TLS private key
    question: What are the details of a specific private key?
  - id: deleteTlsPrivateKey
    intent: Delete a TLS private key
    question: How do I remove a private key I no longer use?
  phrasing_ops: 4
  slug: fastly-tls-private-keys-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Traffic Stats API from Fastly — 1 operation(s) for traffic stats.
  name: Fastly Traffic Stats API
  phrasing_intents:
  - id: getTrafficStatsForRule
    intent: Get traffic stats for a DDoS rule
    question: How much traffic did a specific DDoS protection rule handle during an attack?
  phrasing_ops: 1
  slug: fastly-traffic-stats-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing user accounts including invitations and profiles.
  name: Fastly User API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the profile of the signed-in user
    question: What role and permissions does the user I'm authenticated as have?
  - id: getUser
    intent: Get a user's profile
    question: How do I look up another user's profile by ID?
  - id: updateUser
    intent: Update a user's profile
    question: How do I change a user's name or role?
  - id: deleteUser
    intent: Remove a user from the account
    question: How do I remove a user from my customer account?
  - id: listCustomerUsers
    intent: List users on a customer account
    question: Who are all the users on my customer account?
  - id: createInvitation
    intent: Invite a user to the account
    question: How do I invite someone to join my customer account?
  phrasing_ops: 6
  slug: fastly-user-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing user API tokens that authenticate requests to the Fastly API on behalf of a specific user.
  name: Fastly User Tokens API
  phrasing_intents:
  - id: listTokens
    intent: List my API tokens
    question: Which API tokens have I created?
  - id: createToken
    intent: Create an API token
    question: How do I generate a new API token for my user?
  - id: getToken
    intent: Get an API token
    question: What are the scopes and expiry of a specific token?
  - id: revokeToken
    intent: Revoke an API token
    question: How do I invalidate a leaked API token?
  - id: getTokenCurrent
    intent: Get the token I'm using
    question: Which API token is my current request authenticated with?
  - id: revokeTokenCurrent
    intent: Revoke my current token
    question: How do I revoke the token my current request uses?
  - id: listCustomerTokens
    intent: List a customer's tokens
    question: Can a superuser list all tokens for a customer?
  phrasing_ops: 7
  slug: fastly-user-tokens-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing VCL snippets, which are small pieces of VCL code that can be inserted into specific subroutines.
  name: Fastly VCL Snippet API
  phrasing_intents:
  - id: listSnippets
    intent: List VCL snippets on a service version
    question: Which VCL snippets are configured on a Fastly service version?
  - id: createSnippet
    intent: Create a VCL snippet on a service version
    question: How do I add a new VCL snippet to a service version?
  phrasing_ops: 2
  slug: fastly-vcl-snippet-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing which WAF rules are actively enforced on a firewall.
  name: Fastly WAF Active Rules API
  phrasing_intents:
  - id: listWafActiveRules
    intent: List active rules in a WAF version
    question: Which rules are currently active in my WAF firewall version?
  - id: createWafActiveRule
    intent: Add a rule to a WAF version's active set
    question: How do I add a new rule to the active rule set of a firewall version?
  phrasing_ops: 2
  slug: fastly-waf-active-rules-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: Operations for managing WAF exclusions that prevent specific requests from being flagged by the firewall.
  name: Fastly WAF Exclusions API
  phrasing_intents:
  - id: listWafExclusions
    intent: List WAF exclusions for a firewall version
    question: Which requests are being excluded from my WAF firewall?
  - id: createWafExclusion
    intent: Exclude requests from a WAF firewall
    question: How do I stop the WAF from flagging requests that match a certain pattern?
  phrasing_ops: 2
  slug: fastly-waf-exclusions-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  conformant_ops: 0
  description: Operations for managing WAF firewall instances associated with Fastly services.
  name: Fastly WAF Firewalls API
  phrasing_intents:
  - id: listWafFirewalls
    intent: List WAF firewalls
    question: Which web application firewalls are configured on my account?
  - id: createWafFirewall
    intent: Create a WAF firewall
    question: How do I set up a new web application firewall for a service?
  - id: getWafFirewall
    intent: Get a WAF firewall
    question: What are the details of one WAF firewall?
  - id: updateWafFirewall
    intent: Update a WAF firewall
    question: Can I change the rules on an existing WAF firewall?
  - id: deleteWafFirewall
    intent: Delete a WAF firewall
    question: How do I remove a web application firewall I no longer need?
  phrasing_ops: 5
  slug: fastly-waf-firewalls-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  conformant_ops: 0
  description: Operations for managing WAF rules that define detection and response behaviors for web attacks.
  name: Fastly WAF Rules API
  phrasing_intents:
  - id: listWafRules
    intent: List WAF rules
    question: What WAF rules are available to protect my Fastly-managed sites?
  - id: getWafRule
    intent: Get a WAF rule
    question: What does a specific WAF rule do?
  phrasing_ops: 2
  slug: fastly-waf-rules-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Websites API from Fastly — 2 operation(s) for websites.
  name: Fastly Websites API
  phrasing_intents:
  - id: listCspWebsites
    intent: List websites protected by client-side protection
    question: Which websites have client-side protection enabled?
  - id: createCspWebsite
    intent: Add a website to client-side protection
    question: How do I start protecting a new website with client-side protection?
  - id: getCspWebsite
    intent: Get a client-side protection website
    question: What is the configuration of one protected website?
  - id: updateCspWebsite
    intent: Update a client-side protection website
    question: Can I change the settings of a website already protected by client-side protection?
  - id: deleteCspWebsite
    intent: Remove a website from client-side protection
    question: How do I stop protecting a website with client-side protection?
  phrasing_ops: 5
  slug: fastly-websites-api
- baseURL: https://api.fastly.com
  baseurl_source: declared
  description: The Time Series API from Fastly — 1 operation(s) for time series.
  name: Fastly Time Series API
  phrasing_intents:
  - id: queryTimeseries
    intent: Query observability time series data
    question: Can I pull time series metrics for my services from Observability?
  phrasing_ops: 1
  slug: fastly-time-series-api
arazzos:
- description: Clone the active version, create a cache settings rule, then activate the new version.
  name: Fastly Add Cache Settings
  slug: fastly-add-cache-settings-workflow
- description: Clone a version, create a condition, attach a cache settings rule to it, then activate.
  name: Fastly Add Condition and Cache Settings
  slug: fastly-add-condition-and-cache-settings-workflow
- description: Clone the active version, add a new domain to the clone, then activate it.
  name: Fastly Add a Domain to a Service
  slug: fastly-add-domain-to-service-workflow
- description: Clone the active version, add a header manipulation rule, then activate the new version.
  name: Fastly Add a Header Rule
  slug: fastly-add-header-rule-workflow
- description: Clone the active version, insert a VCL snippet, then activate the new version.
  name: Fastly Add a VCL Snippet
  slug: fastly-add-vcl-snippet-workflow
- description: Confirm a service exists, then purge up to 256 surrogate keys in one request.
  name: Fastly Bulk Purge Surrogate Keys
  slug: fastly-bulk-purge-surrogate-keys-workflow
- description: Resolve an ACL by name, then create, update, and delete its entries in one batch.
  name: Fastly Bulk Update ACL Entries
  slug: fastly-bulk-update-acl-entries-workflow
- description: Resolve a dictionary by name, then create, update, upsert, and delete items in one batch.
  name: Fastly Bulk Update Dictionary Items
  slug: fastly-bulk-update-dictionary-items-workflow
- description: Clone the current version, change a backend on the clone, then activate the new version.
  name: Fastly Clone, Update Backend, and Activate
  slug: fastly-clone-version-update-backend-activate-workflow
- description: Create an ACL on a version, activate the version, then add an IP entry to the ACL.
  name: Fastly Create ACL and Add Entry
  slug: fastly-create-acl-and-add-entry-workflow
- description: Create a dictionary on a version, activate it, then add a key-value item.
  name: Fastly Create Dictionary and Add Item
  slug: fastly-create-dictionary-and-add-item-workflow
- description: Search a service by name, read its versions, then clone the active one into a draft.
  name: Fastly Find Service and Clone Active Version
  slug: fastly-find-service-and-clone-active-version-workflow
- description: Create a service, add a draft version, attach a backend and a domain, then activate.
  name: Fastly Provision a Service
  slug: fastly-provision-service-workflow
- description: Upload a key, upload a certificate, then activate TLS for a domain with that certificate.
  name: Fastly Provision TLS Activation
  slug: fastly-provision-tls-activation-workflow
- description: Confirm a service exists, then instantly purge all objects tagged with a surrogate key.
  name: Fastly Purge by Surrogate Key
  slug: fastly-purge-by-surrogate-key-workflow
- description: Branch on the requested scope to either purge a single URL or purge all service content.
  name: Fastly Purge URL or Purge All
  slug: fastly-purge-url-or-all-workflow
- description: Clone the active version, upload a main custom VCL file, then activate the new version.
  name: Fastly Upload Custom VCL
  slug: fastly-upload-custom-vcl-workflow
- description: Upload a TLS private key, then upload the matching custom TLS certificate.
  name: Fastly Upload TLS Key and Certificate
  slug: fastly-upload-tls-key-and-certificate-workflow
- description: Read a domain, then check its DNS configuration and branch on the result.
  name: Fastly Verify Domain DNS
  slug: fastly-verify-domain-dns-workflow
artifact_total: 375
asyncapis:
- description: 'AsyncAPI 2.6 description of the asynchronous and streaming surfaces exposed by Fastly across three documented capabilities: 1. Real-Time Analytics (rt.fastly.com) - long-polling stream of one-second a'
  name: Fastly Streaming, Logging, and Event Surfaces
  slug: fastly-streaming-asyncapi
collections:
- collection_type: postman
  name: Fastly Account API
  slug: postman-fastly-account
- collection_type: postman
  name: Fastly Access Control Lists API
  slug: postman-fastly-acls
- collection_type: postman
  name: Fastly AI Accelerator
  slug: postman-fastly-ai-accelerator
- collection_type: postman
  name: Fastly Authentication Tokens API
  slug: postman-fastly-authentication-tokens
- collection_type: postman
  name: Fastly Client-Side Protection API
  slug: postman-fastly-client-side-protection
- collection_type: postman
  name: Fastly Compute API
  slug: postman-fastly-compute
- collection_type: postman
  name: Fastly DDoS Protection Events API
  slug: postman-fastly-ddos-protection
- collection_type: postman
  name: Fastly Edge Dictionaries API
  slug: postman-fastly-dictionaries
- collection_type: postman
  name: Fastly Domain Management API
  slug: postman-fastly-domain-management
- collection_type: postman
  name: Fastly Load Balancing API
  slug: postman-fastly-load-balancing
- collection_type: postman
  name: Fastly Real-Time Logging API
  slug: postman-fastly-logging
- collection_type: postman
  name: Fastly Metrics and Stats API
  slug: postman-fastly-metrics-and-stats
- collection_type: postman
  name: Fastly Object Storage
  slug: postman-fastly-object-storage
- collection_type: postman
  name: Fastly Observability API
  slug: postman-fastly-observability
- collection_type: postman
  name: Fastly Products API
  slug: postman-fastly-products
- collection_type: postman
  name: Fastly Publishing (Fanout) API
  slug: postman-fastly-publishing
- collection_type: postman
  name: Fastly Purging API
  slug: postman-fastly-purging
- collection_type: postman
  name: Fastly Services API
  slug: postman-fastly-services
- collection_type: postman
  name: Fastly TLS API
  slug: postman-fastly-tls
- collection_type: postman
  name: Fastly Utilities API
  slug: postman-fastly-utilities
- collection_type: postman
  name: Fastly VCL Services API
  slug: postman-fastly-vcl-services
- collection_type: postman
  name: Fastly Next-Gen WAF API
  slug: postman-fastly-waf
- collection_type: open
  name: Fastly Account API
  slug: open-fastly-account
- collection_type: open
  name: Fastly Account ACL API
  slug: open-fastly-acl-api
- collection_type: open
  name: Fastly Account ACL ACL Entry API
  slug: open-fastly-acl-entry-api
- collection_type: open
  name: Fastly Access Control Lists API
  slug: open-fastly-acls
- collection_type: open
  name: Fastly AI Accelerator
  slug: open-fastly-ai-accelerator
- collection_type: open
  name: Fastly Account ACL Alerts API
  slug: open-fastly-alerts-api
- collection_type: open
  name: Fastly Account ACL API Discovery API
  slug: open-fastly-api-discovery-api
- collection_type: open
  name: Fastly Authentication Tokens API
  slug: open-fastly-authentication-tokens
- collection_type: open
  name: Fastly Account ACL Automation Tokens API
  slug: open-fastly-automation-tokens-api
- collection_type: open
  name: Fastly Account ACL Backend API
  slug: open-fastly-backend-api
- collection_type: open
  name: Fastly Account ACL Bot Management API
  slug: open-fastly-bot-management-api
- collection_type: open
  name: Fastly Account ACL Buckets API
  slug: open-fastly-buckets-api
- collection_type: open
  name: Fastly Account ACL Cache Settings API
  slug: open-fastly-cache-settings-api
- collection_type: open
  name: Fastly Account ACL Chat Completions API
  slug: open-fastly-chat-completions-api
- collection_type: open
  name: Fastly Client-Side Protection API
  slug: open-fastly-client-side-protection
- collection_type: open
  name: Fastly Compute API
  slug: open-fastly-compute
- collection_type: open
  name: Fastly Account ACL Condition API
  slug: open-fastly-condition-api
- collection_type: open
  name: Fastly Account ACL Config Store API
  slug: open-fastly-config-store-api
- collection_type: open
  name: Fastly Account ACL Content Status API
  slug: open-fastly-content-status-api
- collection_type: open
  name: Fastly Account ACL Custom Dashboards API
  slug: open-fastly-custom-dashboards-api
- collection_type: open
  name: Fastly Account ACL Custom VCL API
  slug: open-fastly-custom-vcl-api
- collection_type: open
  name: Fastly Account ACL Customer API
  slug: open-fastly-customer-api
- collection_type: open
  name: Fastly Account ACL DDoS Protection API
  slug: open-fastly-ddos-protection-api
- collection_type: open
  name: Fastly DDoS Protection Events API
  slug: open-fastly-ddos-protection
- collection_type: open
  name: Fastly Edge Dictionaries API
  slug: open-fastly-dictionaries
- collection_type: open
  name: Fastly Account ACL Dictionary API
  slug: open-fastly-dictionary-api
- collection_type: open
  name: Fastly Account ACL Dictionary Info API
  slug: open-fastly-dictionary-info-api
- collection_type: open
  name: Fastly Account ACL Dictionary Item API
  slug: open-fastly-dictionary-item-api
- collection_type: open
  name: Fastly Account ACL Diff API
  slug: open-fastly-diff-api
- collection_type: open
  name: Fastly Account ACL Directors API
  slug: open-fastly-directors-api
- collection_type: open
  name: Fastly Account ACL Docs API
  slug: open-fastly-docs-api
- collection_type: open
  name: Fastly Account ACL Domain API
  slug: open-fastly-domain-api
- collection_type: open
  name: Fastly Account ACL Domain Inspector API
  slug: open-fastly-domain-inspector-api
- collection_type: open
  name: Fastly Domain Management API
  slug: open-fastly-domain-management
- collection_type: open
  name: Fastly Account ACL Embeddings API
  slug: open-fastly-embeddings-api
- collection_type: open
  name: Fastly Account ACL Events API
  slug: open-fastly-events-api
- collection_type: open
  name: Fastly Account ACL Header API
  slug: open-fastly-header-api
- collection_type: open
  name: Fastly Account ACL Historical Stats API
  slug: open-fastly-historical-stats-api
- collection_type: open
  name: Fastly Account ACL IAM Roles API
  slug: open-fastly-iam-roles-api
- collection_type: open
  name: Fastly Account ACL IAM Service Groups API
  slug: open-fastly-iam-service-groups-api
- collection_type: open
  name: Fastly Account ACL IAM User Groups API
  slug: open-fastly-iam-user-groups-api
- collection_type: open
  name: Fastly Account ACL Image Optimizer API
  slug: open-fastly-image-optimizer-api
- collection_type: open
  name: Fastly Account ACL Insights API
  slug: open-fastly-insights-api
- collection_type: open
  name: Fastly Account ACL KV Store API
  slug: open-fastly-kv-store-api
- collection_type: open
  name: Fastly Account ACL KV Store Item API
  slug: open-fastly-kv-store-item-api
- collection_type: open
  name: Fastly Load Balancing API
  slug: open-fastly-load-balancing
- collection_type: open
  name: Fastly Account ACL Log Aggregations API
  slug: open-fastly-log-aggregations-api
- collection_type: open
  name: Fastly Account ACL Log Explorer API
  slug: open-fastly-log-explorer-api
- collection_type: open
  name: Fastly Account ACL Logging BigQuery API
  slug: open-fastly-logging-bigquery-api
- collection_type: open
  name: Fastly Account ACL Logging Datadog API
  slug: open-fastly-logging-datadog-api
- collection_type: open
  name: Fastly Account ACL Logging HTTPS API
  slug: open-fastly-logging-https-api
- collection_type: open
  name: Fastly Account ACL Logging S3 API
  slug: open-fastly-logging-s3-api
- collection_type: open
  name: Fastly Account ACL Logging Splunk API
  slug: open-fastly-logging-splunk-api
- collection_type: open
  name: Fastly Account ACL Logging Syslog API
  slug: open-fastly-logging-syslog-api
- collection_type: open
  name: Fastly Real-Time Logging API
  slug: open-fastly-logging
- collection_type: open
  name: Fastly Metrics and Stats API
  slug: open-fastly-metrics-and-stats
- collection_type: open
  name: Fastly Account ACL Notification Service API
  slug: open-fastly-notification-service-api
- collection_type: open
  name: Fastly Object Storage
  slug: open-fastly-object-storage
- collection_type: open
  name: Fastly Account ACL Objects API
  slug: open-fastly-objects-api
- collection_type: open
  name: Fastly Observability API
  slug: open-fastly-observability
- collection_type: open
  name: Fastly Account ACL Origin Inspector API
  slug: open-fastly-origin-inspector-api
- collection_type: open
  name: Fastly Account ACL Package API
  slug: open-fastly-package-api
- collection_type: open
  name: Fastly Account ACL Pages API
  slug: open-fastly-pages-api
- collection_type: open
  name: Fastly Account ACL Platform TLS API
  slug: open-fastly-platform-tls-api
- collection_type: open
  name: Fastly Account ACL Policies API
  slug: open-fastly-policies-api
- collection_type: open
  name: Fastly Account ACL POPs API
  slug: open-fastly-pops-api
- collection_type: open
  name: Fastly Products API
  slug: open-fastly-products
- collection_type: open
  name: Fastly Account ACL Public IP List API
  slug: open-fastly-public-ip-list-api
- collection_type: open
  name: Fastly Account ACL Publishing API
  slug: open-fastly-publishing-api
- collection_type: open
  name: Fastly Publishing (Fanout) API
  slug: open-fastly-publishing
- collection_type: open
  name: Fastly Account ACL Purging API
  slug: open-fastly-purging-api
- collection_type: open
  name: Fastly Purging API
  slug: open-fastly-purging
- collection_type: open
  name: Fastly Account ACL Real-Time Analytics API
  slug: open-fastly-real-time-analytics-api
- collection_type: open
  name: Fastly Account ACL Request Settings API
  slug: open-fastly-request-settings-api
- collection_type: open
  name: Fastly Account ACL Response Object API
  slug: open-fastly-response-object-api
- collection_type: open
  name: Fastly Account ACL Rules API
  slug: open-fastly-rules-api
- collection_type: open
  name: Fastly Account ACL Scripts API
  slug: open-fastly-scripts-api
- collection_type: open
  name: Fastly Account ACL Secret Store API
  slug: open-fastly-secret-store-api
- collection_type: open
  name: Fastly Account ACL Security Headers API
  slug: open-fastly-security-headers-api
- collection_type: open
  name: Fastly Account ACL Server Pools API
  slug: open-fastly-server-pools-api
- collection_type: open
  name: Fastly Account ACL Servers API
  slug: open-fastly-servers-api
- collection_type: open
  name: Fastly Account ACL Service API
  slug: open-fastly-service-api
- collection_type: open
  name: Fastly Account ACL Service Version API
  slug: open-fastly-service-version-api
- collection_type: open
  name: Fastly Services API
  slug: open-fastly-services
- collection_type: open
  name: Fastly Account ACL Sudo Mode API
  slug: open-fastly-sudo-mode-api
- collection_type: open
  name: Fastly Account ACL Timeseries API
  slug: open-fastly-timeseries-api
- collection_type: open
  name: Fastly Account ACL TLS Activations API
  slug: open-fastly-tls-activations-api
- collection_type: open
  name: Fastly Account ACL TLS Certificates API
  slug: open-fastly-tls-certificates-api
- collection_type: open
  name: Fastly Account ACL TLS Private Keys API
  slug: open-fastly-tls-private-keys-api
- collection_type: open
  name: Fastly TLS API
  slug: open-fastly-tls
- collection_type: open
  name: Fastly Account ACL Traffic Stats API
  slug: open-fastly-traffic-stats-api
- collection_type: open
  name: Fastly Account ACL User API
  slug: open-fastly-user-api
- collection_type: open
  name: Fastly Account ACL User Tokens API
  slug: open-fastly-user-tokens-api
- collection_type: open
  name: Fastly Utilities API
  slug: open-fastly-utilities
- collection_type: open
  name: Fastly VCL Services API
  slug: open-fastly-vcl-services
- collection_type: open
  name: Fastly Account ACL VCL Snippet API
  slug: open-fastly-vcl-snippet-api
- collection_type: open
  name: Fastly Account ACL WAF Active Rules API
  slug: open-fastly-waf-active-rules-api
- collection_type: open
  name: Fastly Account ACL WAF Exclusions API
  slug: open-fastly-waf-exclusions-api
- collection_type: open
  name: Fastly Account ACL WAF Firewalls API
  slug: open-fastly-waf-firewalls-api
- collection_type: open
  name: Fastly Account ACL WAF Rules API
  slug: open-fastly-waf-rules-api
- collection_type: open
  name: Fastly Next-Gen WAF API
  slug: open-fastly-waf
- collection_type: open
  name: Fastly Account ACL Websites API
  slug: open-fastly-websites-api
common:
- group: design
  href: https://artifacts.apis.io/fastly/rules/fastly-rules.yml
  title: ''
  type: Spectral
  url: rules/fastly-rules.yml
- group: design
  href: https://artifacts.apis.io/fastly/rules/fastly-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fastly-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fastly/rules/fastly-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fastly-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/fastly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fastly/data-model/fastly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fastly-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fastly/changelog/fastly-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fastly-changelog.yml
- group: design
  href: https://artifacts.apis.io/fastly/errors/fastly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fastly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fastly/conformance/fastly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fastly-conformance.yml
- group: other
  href: https://artifacts.apis.io/fastly/overlays/fastly-acl-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fastly-acl-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fastly/llms/fastly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fastly-llms.txt
- group: other
  href: https://artifacts.apis.io/fastly/hosts/fastly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fastly-hosts.yml
- group: build
  href: https://artifacts.apis.io/fastly/integrations/fastly-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fastly-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fastly/vendors/fastly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fastly-vendors.yml
- group: build
  href: https://artifacts.apis.io/fastly/packages/fastly-packages.yml
  title: ''
  type: Packages
  url: packages/fastly-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.fastly.com/solutions/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.fastly.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://www.fastly.com/documentation/guides/getting-started/domains/securing-domains
- group: other
  href: https://artifacts.apis.io/fastly/vendor-facets/fastly-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/fastly-vendor-facets.yml
- group: other
  href: https://artifacts.apis.io/fastly/capabilities/fastly-capability-edges.yml
  title: Fastly Business Capability Map
  type: CapabilityMap
  url: capabilities/fastly-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fastly/agentic-access/fastly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fastly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fastly/security/fastly-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fastly-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fastly/security/fastly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fastly/authentication/fastly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fastly-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/fastly/overview
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-add-cache-settings-workflow.yml
  title: Fastly Add Cache Settings
  type: Arazzo
  url: arazzo/fastly-add-cache-settings-workflow.yml
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-add-condition-and-cache-settings-workflow.yml
  title: Fastly Add Condition and Cache Settings
  type: Arazzo
  url: arazzo/fastly-add-condition-and-cache-settings-workflow.yml
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-add-domain-to-service-workflow.yml
  title: Fastly Add a Domain to a Service
  type: Arazzo
  url: arazzo/fastly-add-domain-to-service-workflow.yml
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-add-header-rule-workflow.yml
  title: Fastly Add a Header Rule
  type: Arazzo
  url: arazzo/fastly-add-header-rule-workflow.yml
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-add-vcl-snippet-workflow.yml
  title: Fastly Add a VCL Snippet
  type: Arazzo
  url: arazzo/fastly-add-vcl-snippet-workflow.yml
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-bulk-purge-surrogate-keys-workflow.yml
  title: Fastly Bulk Purge Surrogate Keys
  type: Arazzo
  url: arazzo/fastly-bulk-purge-surrogate-keys-workflow.yml
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-bulk-update-acl-entries-workflow.yml
  title: Fastly Bulk Update ACL Entries
  type: Arazzo
  url: arazzo/fastly-bulk-update-acl-entries-workflow.yml
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-bulk-update-dictionary-items-workflow.yml
  title: Fastly Bulk Update Dictionary Items
  type: Arazzo
  url: arazzo/fastly-bulk-update-dictionary-items-workflow.yml
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-clone-version-update-backend-activate-workflow.yml
  title: Fastly Clone, Update Backend, and Activate
  type: Arazzo
  url: arazzo/fastly-clone-version-update-backend-activate-workflow.yml
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-create-acl-and-add-entry-workflow.yml
  title: Fastly Create ACL and Add Entry
  type: Arazzo
  url: arazzo/fastly-create-acl-and-add-entry-workflow.yml
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-create-dictionary-and-add-item-workflow.yml
  title: Fastly Create Dictionary and Add Item
  type: Arazzo
  url: arazzo/fastly-create-dictionary-and-add-item-workflow.yml
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-find-service-and-clone-active-version-workflow.yml
  title: Fastly Find Service and Clone Active Version
  type: Arazzo
  url: arazzo/fastly-find-service-and-clone-active-version-workflow.yml
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-provision-service-workflow.yml
  title: Fastly Provision a Service
  type: Arazzo
  url: arazzo/fastly-provision-service-workflow.yml
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-provision-tls-activation-workflow.yml
  title: Fastly Provision TLS Activation
  type: Arazzo
  url: arazzo/fastly-provision-tls-activation-workflow.yml
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-purge-by-surrogate-key-workflow.yml
  title: Fastly Purge by Surrogate Key
  type: Arazzo
  url: arazzo/fastly-purge-by-surrogate-key-workflow.yml
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-purge-url-or-all-workflow.yml
  title: Fastly Purge URL or Purge All
  type: Arazzo
  url: arazzo/fastly-purge-url-or-all-workflow.yml
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-upload-custom-vcl-workflow.yml
  title: Fastly Upload Custom VCL
  type: Arazzo
  url: arazzo/fastly-upload-custom-vcl-workflow.yml
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-upload-tls-key-and-certificate-workflow.yml
  title: Fastly Upload TLS Key and Certificate
  type: Arazzo
  url: arazzo/fastly-upload-tls-key-and-certificate-workflow.yml
- group: design
  href: https://artifacts.apis.io/fastly/arazzo/fastly-verify-domain-dns-workflow.yml
  title: Fastly Verify Domain DNS
  type: Arazzo
  url: arazzo/fastly-verify-domain-dns-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://www.fastly.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.fastly.com/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://www.fastly.com/documentation/reference/api/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fastly.com/documentation/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fastly.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.fastly.com/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.fastlystatus.com/
- group: operate
  title: ''
  type: Support
  url: https://support.fastly.com/
- group: start
  title: ''
  type: Login
  url: https://manage.fastly.com/account/company
- group: start
  title: ''
  type: Signup
  url: https://www.fastly.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fastly.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fastly.com/terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fastly
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fastly
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/fastly
- group: build
  title: ''
  type: CLI
  url: https://github.com/fastly/cli
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fastly/fastly-py
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fastly/fastly-go
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fastly/fastly-rust
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fastly/fastly-ruby
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fastly/fastly-js
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fastly/fastly-php
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fastly/fastly-perl
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fastly/go-fastly
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fastly/compute-sdk-go
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fastly/js-compute-runtime
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fastly/compute-sdk-python
- group: build
  title: ''
  type: Tools
  url: https://github.com/fastly/terraform-provider-fastly
- group: build
  title: ''
  type: Tools
  url: https://github.com/fastly/Viceroy
- group: build
  title: ''
  type: Tools
  url: https://github.com/fastly/mcp
- group: build
  title: ''
  type: Tools
  url: https://github.com/fastly/fastly-agent-toolkit
- group: build
  title: ''
  type: Tools
  url: https://github.com/fastly/fastly-exporter
- group: build
  title: ''
  type: Tools
  url: https://github.com/fastly/vscode-fastly-vcl
- group: build
  title: ''
  type: Integrations
  url: https://github.com/fastly/WordPress-Plugin
- group: build
  title: ''
  type: Integrations
  url: https://github.com/fastly/fastly-magento2
- group: design
  href: https://artifacts.apis.io/fastly/json-ld/fastly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fastly-context.jsonld
- group: design
  href: https://artifacts.apis.io/fastly/vocabulary/fastly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fastly-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/fastly/plans/fastly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fastly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fastly/rate-limits/fastly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fastly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fastly/finops/fastly-finops.yml
  title: ''
  type: FinOps
  url: finops/fastly-finops.yml
- group: docs
  href: https://artifacts.apis.io/fastly/json-schema/fastly-service-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fastly-service-schema.json
- group: docs
  href: https://artifacts.apis.io/fastly/json-schema/fastly-backend-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fastly-backend-schema.json
- group: docs
  href: https://artifacts.apis.io/fastly/json-schema/fastly-acl-entry-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fastly-acl-entry-schema.json
- group: docs
  href: https://artifacts.apis.io/fastly/json-schema/fastly-dictionary-item-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fastly-dictionary-item-schema.json
- group: docs
  href: https://artifacts.apis.io/fastly/json-schema/fastly-tls-certificate-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fastly-tls-certificate-schema.json
- group: docs
  href: https://artifacts.apis.io/fastly/json-schema/fastly-ai-accelerator-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fastly-ai-accelerator-request-schema.json
- group: docs
  href: https://artifacts.apis.io/fastly/json-schema/fastly-object-storage-object-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fastly-object-storage-object-schema.json
- group: docs
  href: https://artifacts.apis.io/fastly/json-schema/fastly-ddos-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fastly-ddos-event-schema.json
- group: design
  href: https://artifacts.apis.io/fastly/rules/fastly-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/fastly-rules.yml
- group: build
  href: https://artifacts.apis.io/fastly/examples/fastly-ai-accelerator-chat-completion-example.json
  title: ''
  type: Examples
  url: examples/fastly-ai-accelerator-chat-completion-example.json
- group: build
  href: https://artifacts.apis.io/fastly/examples/fastly-object-storage-put-object-example.json
  title: ''
  type: Examples
  url: examples/fastly-object-storage-put-object-example.json
- group: build
  href: https://artifacts.apis.io/fastly/examples/fastly-ddos-protection-list-events-example.json
  title: ''
  type: Examples
  url: examples/fastly-ddos-protection-list-events-example.json
- group: build
  href: https://artifacts.apis.io/fastly/examples/fastly-observability-alert-definition-example.json
  title: ''
  type: Examples
  url: examples/fastly-observability-alert-definition-example.json
- group: commercial
  href: https://artifacts.apis.io/fastly/terms/fastly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fastly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fastly/privacy/fastly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fastly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fastly/compliance/fastly-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fastly-compliance.yml
- group: other
  href: https://artifacts.apis.io/fastly/eligibility/fastly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fastly-eligibility.yml
created: '2025-03-01'
description: Fastly is an edge cloud platform that helps customers create great digital experiences quickly, securely, and reliably by processing, serving, and securing their applications closer to their users. The platform spans CDN, Edge Compute (WebAssembly), Object Storage, AI Accelerator (semantic caching for LLMs), AI Bot Management, Next-Gen WAF (Signal Sciences), DDoS Protection, Image Optimizer, Live & Video Streaming, Fanout real-time messaging, and an MCP Server for AI-driven control.
examples:
- key_count: 2
  name: Fastly Ai Accelerator Chat Completion Example
  slug: fastly-ai-accelerator-chat-completion-example
- key_count: 2
  name: Fastly Ddos Protection List Events Example
  slug: fastly-ddos-protection-list-events-example
- key_count: 2
  name: Fastly Object Storage Put Object Example
  slug: fastly-object-storage-put-object-example
- key_count: 2
  name: Fastly Observability Alert Definition Example
  slug: fastly-observability-alert-definition-example
features:
- CDN free tier: 100 GB bandwidth + 1M requests/month
- 'CDN PAYG: $0.08-$0.28/GB and $0.01 per 10K requests (region-tiered)'
- 'Compute free tier: 10M requests + 100M vCPU ms / month'
- 'Compute PAYG: $0.20-$0.50 per 1M requests, $0.02-$0.05 per 1M vCPU ms'
- 'Object Storage free tier: 5 GB / month, zero egress fees'
- 'Object Storage PAYG: $0.017-$0.02/GB, $0.0025 / 1K Class A ops, $0.0004 / 1K Class B ops'
- 'Image Optimizer free tier: 100,000 requests / month'
- 'Image Optimizer PAYG: $0.50-$0.01 per 10K requests'
- 'AI Accelerator free tier: 20,000 requests / month'
- 'AI Accelerator PAYG: $0.40-$0.28 per 1,000 requests'
- 'Domain Research API free tier: 10,000 requests / month'
- 'Basic Package: $1,500/month (100M requests, 20 TLS domains)'
- 'Starter Package: $6,000/month (500M requests, 40 TLS domains)'
- 'Advantage & Ultimate Packages: Contact sales'
- REST API rate limit 1,000 req/hr per token
- 'Purging rate limit: 100,000 / hour per customer (separate from main quota)'
- VCL (Varnish Configuration Language) for edge logic
- WebAssembly Compute platform (Rust, Go, JavaScript, TypeScript, Python)
- Real-time logging to syslog, S3, GCS, BigQuery, Datadog, Splunk, HTTPS
- Image Optimizer for on-the-fly transformations
- Next-Gen WAF (Signal Sciences) with workspaces, signals, virtual patches
- DDoS Protection with events and rules API
- API Security with auto-discovery catalog
- Client-Side Protection (CSP) against Magecart and formjacking
- AI Accelerator semantic caching for OpenAI and Google Gemini
- AI Bot Management to block AI scrapers
- MCP Server for AI-driven Fastly control
- Fanout real-time messaging (GRIP-compatible)
- Object Storage S3-compatible with 11 9s durability
- TLS 1.3 with custom and platform certificates
- 287 public repos in github.com/fastly
finops:
- has_sources: true
  method: derived
  name: Fastly Finops
  primary_unit: gb
  service_category: ''
  slug: fastly-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fastly.png
json_schemas:
- name: Fastly ACL Entry
  property_count: 9
  slug: fastly-acl-entry
- name: Acl
  property_count: 7
  slug: fastly-acl
- name: AclEntry
  property_count: 9
  slug: fastly-aclentry
- name: Fastly AI Accelerator Chat Completion Request
  property_count: 8
  slug: fastly-ai-accelerator-request
- name: AlertDefinition
  property_count: 9
  slug: fastly-alert-definition
- name: AlertDefinition
  property_count: 9
  slug: fastly-alertdefinition
- name: AutomationToken
  property_count: 11
  slug: fastly-automation-token
- name: AutomationToken
  property_count: 11
  slug: fastly-automationtoken
- name: Fastly Backend
  property_count: 17
  slug: fastly-backend
- name: BulkTlsCertificate
  property_count: 3
  slug: fastly-bulk-tls-certificate
- name: BulkTlsCertificate
  property_count: 3
  slug: fastly-bulktlscertificate
- name: CacheSettings
  property_count: 5
  slug: fastly-cache-settings
- name: CacheSettings
  property_count: 5
  slug: fastly-cachesettings
- name: ChatCompletionRequest
  property_count: 5
  slug: fastly-chat-completion-request
- name: ChatCompletionResponse
  property_count: 7
  slug: fastly-chat-completion-response
- name: ChatCompletionRequest
  property_count: 5
  slug: fastly-chatcompletionrequest
- name: ChatCompletionResponse
  property_count: 7
  slug: fastly-chatcompletionresponse
- name: Condition
  property_count: 5
  slug: fastly-condition
- name: ConfigStore
  property_count: 4
  slug: fastly-config-store
- name: ConfigStore
  property_count: 4
  slug: fastly-configstore
- name: CspPolicy
  property_count: 3
  slug: fastly-csppolicy
- name: CustomVcl
  property_count: 3
  slug: fastly-custom-vcl
- name: Customer
  property_count: 10
  slug: fastly-customer
- name: CustomVcl
  property_count: 3
  slug: fastly-customvcl
- name: Fastly DDoS Protection Event
  property_count: 7
  slug: fastly-ddos-event
- name: DdosProtectionConfiguration
  property_count: 2
  slug: fastly-ddos-protection-configuration
- name: DdosRuleUpdate
  property_count: 2
  slug: fastly-ddos-rule-update
- name: DdosEvent
  property_count: 6
  slug: fastly-ddosevent
- name: DdosProtectionConfiguration
  property_count: 2
  slug: fastly-ddosprotectionconfiguration
- name: DdosRule
  property_count: 5
  slug: fastly-ddosrule
- name: DdosRuleUpdate
  property_count: 2
  slug: fastly-ddosruleupdate
- name: Fastly Dictionary Item
  property_count: 7
  slug: fastly-dictionary-item
- name: Dictionary
  property_count: 8
  slug: fastly-dictionary
- name: DictionaryItem
  property_count: 7
  slug: fastly-dictionaryitem
- name: Domain
  property_count: 7
  slug: fastly-domain
- name: Header
  property_count: 12
  slug: fastly-header
- name: HistoricalStatsResponse
  property_count: 3
  slug: fastly-historical-stats-response
- name: HistoricalStatsResponse
  property_count: 3
  slug: fastly-historicalstatsresponse
- name: Invitation
  property_count: 3
  slug: fastly-invitation
- name: KvStore
  property_count: 4
  slug: fastly-kv-store
- name: KvStore
  property_count: 4
  slug: fastly-kvstore
- name: LoggingBigQuery
  property_count: 12
  slug: fastly-logging-big-query
- name: LoggingDatadog
  property_count: 7
  slug: fastly-logging-datadog
- name: LoggingHttps
  property_count: 15
  slug: fastly-logging-https
- name: LoggingS3
  property_count: 14
  slug: fastly-logging-s3
- name: LoggingSplunk
  property_count: 10
  slug: fastly-logging-splunk
- name: LoggingSyslog
  property_count: 14
  slug: fastly-logging-syslog
- name: LoggingBigQuery
  property_count: 7
  slug: fastly-loggingbigquery
- name: LoggingCommon
  property_count: 5
  slug: fastly-loggingcommon
- name: LoggingDatadog
  property_count: 2
  slug: fastly-loggingdatadog
- name: LoggingHttps
  property_count: 10
  slug: fastly-logginghttps
- name: LoggingS3
  property_count: 9
  slug: fastly-loggings3
- name: LoggingSplunk
  property_count: 5
  slug: fastly-loggingsplunk
- name: LoggingSyslog
  property_count: 9
  slug: fastly-loggingsyslog
- name: Fastly Object Storage Object
  property_count: 9
  slug: fastly-object-storage-object
- name: Package
  property_count: 4
  slug: fastly-package
- name: ProductStatus
  property_count: 3
  slug: fastly-product-status
- name: ProductStatus
  property_count: 3
  slug: fastly-productstatus
- name: PublishRequest
  property_count: 1
  slug: fastly-publish-request
- name: PublishItem
  property_count: 4
  slug: fastly-publishitem
- name: PublishRequest
  property_count: 1
  slug: fastly-publishrequest
- name: PurgeResponse
  property_count: 2
  slug: fastly-purge-response
- name: PurgeResponse
  property_count: 2
  slug: fastly-purgeresponse
- name: RealtimeResponse
  property_count: 3
  slug: fastly-realtime-response
- name: RealtimeMeasurements
  property_count: 14
  slug: fastly-realtimemeasurements
- name: RealtimeRecord
  property_count: 3
  slug: fastly-realtimerecord
- name: RealtimeResponse
  property_count: 3
  slug: fastly-realtimeresponse
- name: RequestSettings
  property_count: 12
  slug: fastly-request-settings
- name: RequestSettings
  property_count: 12
  slug: fastly-requestsettings
- name: ResponseObject
  property_count: 7
  slug: fastly-response-object
- name: ResponseObject
  property_count: 7
  slug: fastly-responseobject
- name: Role
  property_count: 7
  slug: fastly-role
- name: Script
  property_count: 5
  slug: fastly-script
- name: SecretStore
  property_count: 3
  slug: fastly-secret-store
- name: SecretStore
  property_count: 3
  slug: fastly-secretstore
- name: ServiceDetail
  property_count: 10
  slug: fastly-service-detail
- name: ServiceGroup
  property_count: 6
  slug: fastly-service-group
- name: Fastly Service
  property_count: 10
  slug: fastly-service
- name: ServiceVersion
  property_count: 11
  slug: fastly-service-version
- name: ServiceDetail
  property_count: 1
  slug: fastly-servicedetail
- name: ServiceGroup
  property_count: 6
  slug: fastly-servicegroup
- name: ServiceVersion
  property_count: 11
  slug: fastly-serviceversion
- name: Snippet
  property_count: 5
  slug: fastly-snippet
- name: TlsActivation
  property_count: 4
  slug: fastly-tls-activation
- name: Fastly TLS Certificate
  property_count: 4
  slug: fastly-tls-certificate
- name: TlsPrivateKey
  property_count: 3
  slug: fastly-tls-private-key
- name: TlsActivation
  property_count: 4
  slug: fastly-tlsactivation
- name: TlsCertificate
  property_count: 3
  slug: fastly-tlscertificate
- name: TlsPrivateKey
  property_count: 3
  slug: fastly-tlsprivatekey
- name: Token
  property_count: 11
  slug: fastly-token
- name: UserGroup
  property_count: 8
  slug: fastly-user-group
- name: User
  property_count: 13
  slug: fastly-user
- name: UserGroup
  property_count: 8
  slug: fastly-usergroup
- name: WafActiveRule
  property_count: 3
  slug: fastly-waf-active-rule
- name: WafExclusion
  property_count: 3
  slug: fastly-waf-exclusion
- name: WafFirewall
  property_count: 3
  slug: fastly-waf-firewall
- name: WafRule
  property_count: 3
  slug: fastly-waf-rule
- name: WafActiveRule
  property_count: 3
  slug: fastly-wafactiverule
- name: WafExclusion
  property_count: 3
  slug: fastly-wafexclusion
- name: WafFirewall
  property_count: 3
  slug: fastly-waffirewall
- name: WafRule
  property_count: 3
  slug: fastly-wafrule
json_structures:
- name: Fastly Structure
  property_count: 0
  slug: fastly-structure
jsonld:
- class_count: 0
  name: Fastly Context
  property_count: 23
  slug: fastly-context
layout: provider
modified: '2026-05-30'
name: Fastly
nav: Providers
network: true
overview: 'Fastly publishes 22 API contracts, indexed on the [APIs.io](https://apis.io/) network as 80 APIs, including ACL API, ACL Entry API, Alerts API, and 77 more. Tagged areas include CDN, Edge Cloud, Edge Compute, WebAssembly, and Security.


  The Fastly catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Fastly''s developer surface includes changelog, getting-started guide, authentication, API reference, documentation, pricing, engineering blog, and 93 more developer resources.'
plans:
- name: Fastly Plans Pricing
  plan_count: 20
  slug: fastly-plans-pricing
- name: Fastly Price Estimates
  plan_count: 0
  slug: fastly-price-estimates
random_paper: 19
rate_limits:
- limit_count: 0
  name: Fastly Rate Limits
  slug: fastly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Fastly — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 8
  slug: fastly-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Fastly — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: fastly-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Fastly API Rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 2
  slug: fastly-rules
score:
  band: exemplar
  composite: 75.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 70.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.39
  coverage:
    artifact_dirs: 50
    catalog_earned: 74.4
    catalog_earned_first_party: 12.0
    catalog_gap: 40.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 45.5
    contract_quality: 73.3
    developer_ergonomics: 79.7
    discoverability: 75.0
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 75.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 97.5
      derived: 0
      marker_coverage: 0.0
      total: 81
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/fastly/fastly-2026-06-20T181052.png
security:
- kind: authentication
  name: Fastly Authentication
  slug: fastly-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Fastly Domain Security
  slug: fastly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Fastly Trust Center
  slug: fastly-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: fastly-alerts-manage-definitions
  slug: fastly-alerts-manage-definitions
  url: https://artifacts.apis.io/fastly/skills/fastly-alerts-manage-definitions.md
- name: fastly-service-create-and-retrieve
  slug: fastly-service-create-and-retrieve
  url: https://artifacts.apis.io/fastly/skills/fastly-service-create-and-retrieve.md
slug: fastly
tags:
- CDN
- Edge Cloud
- Edge Compute
- WebAssembly
- Security
- Artificial Intelligence
- Observability
- AsyncAPI
- Streaming
- Webhook
- Logging
- Real-Time
website: https://www.fastly.com/
---
