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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 419
  human_in_the_loop: 16
  name: Elastic Agentic Access
  operation_count: 834
  slug: elastic-agentic-access
  summary_line: 834 operations · 419 acting · 16 human-in-the-loop
api_count: 4
apis:
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Account-level information.
  name: Elastic Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my Elastic Cloud account details
    question: What account information does Elastic Cloud have on file for me?
  phrasing_ops: 1
  slug: elastic-account-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Cluster health, state, and statistics.
  name: Elastic Cluster API
  phrasing_intents:
  - id: getClusterHealth
    intent: Check overall cluster health
    question: Is my Elasticsearch cluster green, yellow or red right now?
  - id: cluster-allocation-explain
    intent: Explain why a shard is unassigned
    question: Why is one of my shards unassigned?
  - id: cluster-allocation-explain-1
    intent: Explain a shard allocation via request body
    question: Can I send the shard I want explained in a POST body instead of query params?
  - id: cluster-post-voting-config-exclusions
    intent: Exclude master nodes from voting
    question: How do I safely remove master-eligible nodes from the voting configuration?
  - id: cluster-delete-voting-config-exclusions
    intent: Clear voting config exclusions
    question: How do I clear the voting exclusion list after a node removal?
  - id: cluster-get-settings
    intent: Get cluster-wide settings
    question: What persistent and transient settings are set on my cluster?
  - id: cluster-put-settings
    intent: Update cluster settings
    question: How do I change a dynamic cluster setting without a restart?
  - id: cluster-health-1
    intent: Check health of specific indices
    question: What is the health status of one particular index or data stream?
  phrasing_ops: 38
  slug: elastic-cluster-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Manage Elasticsearch and Kibana deployments.
  name: Elastic Deployments API
  phrasing_intents:
  - id: listDeployments
    intent: List my Elastic Cloud deployments
    question: Which Elastic Cloud deployments do I have in my account?
  - id: createDeployment
    intent: Create an Elastic Cloud deployment
    question: How do I spin up a new Elastic Cloud deployment through the API?
  - id: getDeployment
    intent: Get details of one deployment
    question: How do I look up the details of a single Elastic Cloud deployment by ID?
  - id: deleteDeployment
    intent: Delete an Elastic Cloud deployment
    question: How do I permanently delete an Elastic Cloud deployment?
  phrasing_ops: 4
  slug: elastic-deployments-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Index, update, retrieve, and delete documents.
  name: Elastic Documents API
  phrasing_intents:
  - id: getDocument
    intent: Get a document by ID
    question: How do I fetch a single document from an index by its ID?
  - id: indexDocument
    intent: Index a document under a chosen ID
    question: How do I store a document with an ID I pick myself?
  - id: deleteDocument
    intent: Delete a document by ID
    question: How do I remove a single document from an index?
  phrasing_ops: 3
  slug: elastic-documents-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Manage indices, mappings, and settings.
  name: Elastic Indices API
  phrasing_intents:
  - id: createIndex
    intent: Create an index
    question: How do I create a new Elasticsearch index with custom mappings?
  - id: deleteIndex
    intent: Delete an index
    question: How do I permanently delete an index and all its documents?
  - id: indices-get
    intent: Get information about an index
    question: How do I see the settings, mappings and aliases of an index?
  - id: indices-exists
    intent: Check whether an index exists
    question: How can I quickly check if an index, alias or data stream exists?
  - id: cluster-get-component-template-1
    intent: Get a named component template
    question: How do I view a specific component template's definition?
  - id: cluster-put-component-template
    intent: Create or update a component template (PUT)
    question: How do I define a reusable component template with PUT?
  - id: cluster-put-component-template-1
    intent: Create or update a component template (POST)
    question: Can I create a component template via POST instead of PUT?
  - id: cluster-delete-component-template
    intent: Delete a component template
    question: How do I delete component templates I no longer use?
  phrasing_ops: 104
  slug: elastic-indices-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Search and query operations across indices.
  name: Elastic Search API
  phrasing_intents:
  - id: searchAllIndices
    intent: Search every index with a quick text query
    question: Can I run a quick keyword lookup across every index in my cluster from the URL?
  - id: search-1
    intent: Run a full query DSL search across the cluster
    question: How do I send a query DSL body with aggregations to search the whole cluster in Elasticsearch?
  - id: searchIndex
    intent: Search one index with a quick text query
    question: What's the fastest way to look up a keyword in just one index?
  - id: search-3
    intent: Run a full query DSL search on an index
    question: How do I POST a query DSL body against one specific index?
  - id: async-search-get
    intent: Fetch results of an async search
    question: How do I retrieve the hits from an async search I submitted earlier?
  - id: async-search-delete
    intent: Delete an async search and its results
    question: How do I cancel a running async search and throw away its stored results?
  - id: async-search-status
    intent: Check whether an async search is finished
    question: Is my async search still running, without downloading its hits?
  - id: async-search-submit
    intent: Start an async search across the cluster
    question: How do I kick off a long-running search across all indices without waiting for it?
  phrasing_ops: 55
  slug: elastic-search-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Roles, users, API keys, and access control.
  name: Elastic Security API
  phrasing_intents:
  - id: getRole
    intent: Look up one security role
    question: What privileges does a specific Elasticsearch role grant?
  - id: security-put-role
    intent: Create or replace a role (PUT)
    question: How can I define a new native-realm role with index privileges using PUT?
  - id: security-put-role-1
    intent: Create or update a role (POST)
    question: Is there a POST form of the create-or-update role endpoint?
  - id: security-delete-role
    intent: Delete a single role
    question: What happens when I delete a role from the native realm?
  - id: security-activate-user-profile
    intent: Activate a user profile for a user
    question: How do I create a user profile on behalf of someone who logged in through Kibana?
  - id: security-authenticate
    intent: Check who the current caller is
    question: Which user and roles am I authenticated as right now?
  - id: security-get-role-1
    intent: List all native-realm roles
    question: What roles exist in my cluster's native realm?
  - id: security-bulk-put-role
    intent: Create or update many roles at once
    question: Can I create several roles in a single request?
  phrasing_ops: 96
  slug: elastic-security-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Manage Kibana Spaces.
  name: Elastic Spaces API
  phrasing_intents:
  - id: listSpaces
    intent: List Kibana Spaces
    question: What Kibana Spaces exist in my deployment?
  phrasing_ops: 1
  slug: elastic-spaces-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Kibana server status.
  name: Elastic Status API
  phrasing_intents:
  - id: getStatus
    intent: Check Kibana server status
    question: Is my Kibana server up and healthy?
  phrasing_ops: 1
  slug: elastic-status-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: IP and VPC traffic filter rulesets for deployments.
  name: Elastic TrafficFilters API
  phrasing_intents:
  - id: listTrafficFilterRulesets
    intent: List traffic filter rulesets
    question: Which IP or private link traffic filters protect my Elastic Cloud deployments?
  phrasing_ops: 1
  slug: elastic-trafficfilters-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: 'The behavioral analytics APIs let you create and manage analytics collections and view their data. Use them to analyze users'' search and click behavior, improve result relevance, and identify content '
  name: Elastic Analytics API
  phrasing_intents:
  - id: search-application-get-behavioral-analytics-1
    intent: Get one analytics collection
    question: Does a particular behavioral analytics collection exist?
  - id: search-application-put-behavioral-analytics
    intent: Create an analytics collection
    question: How do I start collecting search behavior analytics?
  - id: search-application-delete-behavioral-analytics
    intent: Delete an analytics collection
    question: Does deleting an analytics collection remove its data stream too?
  - id: search-application-get-behavioral-analytics
    intent: List analytics collections
    question: Which behavioral analytics collections do I have?
  - id: search-application-post-behavioral-analytics-event
    intent: Record an analytics event
    question: How do I log a search click or page view into a collection?
  phrasing_ops: 5
  slug: elastic-analytics-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The compact and aligned text (CAT) APIs aim are intended only for human consumption using the Kibana console or command line. They are not intended for use by applications. For application consumption
  name: Elastic Cat API
  phrasing_intents:
  - id: cat-aliases
    intent: List all index aliases in the cluster
    question: Which aliases exist across my whole Elasticsearch cluster?
  - id: cat-aliases-1
    intent: Show the aliases matching a name
    question: What does the alias named logs-current point to?
  - id: cat-allocation
    intent: Show disk and shard allocation per node
    question: How many shards and how much disk space does each data node use?
  - id: cat-allocation-1
    intent: Show shard allocation for specific nodes
    question: How much disk is a particular node using for its shards?
  - id: cat-circuit-breaker
    intent: Show circuit breaker statistics
    question: Are any memory circuit breakers tripping on my nodes?
  - id: cat-circuit-breaker-1
    intent: Show stats for named circuit breakers
    question: How close is the request circuit breaker to its limit?
  - id: cat-component-templates
    intent: List component templates
    question: Which component templates are defined in my cluster?
  - id: cat-component-templates-1
    intent: Show component templates matching a name
    question: Does a component template with this name exist?
  phrasing_ops: 47
  slug: elastic-cat-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The cross-cluster replication (CCR) APIs let you run replication operations, such as creating and managing follower indices or auto-follow patterns. Use CCR to replicate indices across clusters to mai
  name: Elastic Ccr API
  phrasing_intents:
  - id: ccr-get-auto-follow-pattern-1
    intent: Get an auto-follow pattern
    question: What leader index patterns does a specific auto-follow pattern match?
  - id: ccr-put-auto-follow-pattern
    intent: Create or update an auto-follow pattern
    question: How do I automatically replicate new indices from a remote cluster?
  - id: ccr-delete-auto-follow-pattern
    intent: Delete an auto-follow pattern
    question: How do I stop new remote indices from being auto-followed?
  - id: ccr-follow
    intent: Create a follower index
    question: How do I replicate a single leader index from a remote cluster?
  - id: ccr-follow-info
    intent: Get follower index info
    question: Is a follower index active or paused, and what are its parameters?
  - id: ccr-follow-stats
    intent: Get follower shard stats
    question: How far behind the leader is my follower index?
  - id: ccr-forget-follower
    intent: Remove follower retention leases
    question: How do I clean up retention leases left by a deleted follower?
  - id: ccr-get-auto-follow-pattern
    intent: List all auto-follow patterns
    question: Which auto-follow patterns are configured on my cluster?
  phrasing_ops: 14
  slug: elastic-ccr-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The connector and sync jobs APIs provide a convenient way to create and manage Elastic connectors and sync jobs in an internal index. Connectors are Elasticsearch integrations for syncing content from
  name: Elastic Connector API
  phrasing_intents:
  - id: connector-check-in
    intent: Record a connector check-in
    question: How does a self-managed connector tell Elasticsearch it is still alive?
  - id: connector-get
    intent: Get a connector's details
    question: What is the current configuration and status of one connector?
  - id: connector-put
    intent: Create or update a connector with a chosen ID
    question: How do I create a connector under an ID I pick myself?
  - id: connector-delete
    intent: Delete a connector
    question: How do I remove a connector I no longer use?
  - id: connector-list
    intent: List connectors
    question: Which connectors are configured in my deployment?
  - id: connector-put-1
    intent: Create a connector via PUT without an ID
    question: Can I PUT a new connector and let Elasticsearch assign its ID?
  - id: connector-post
    intent: Create a connector with a generated ID
    question: How do I add a new Elastic connector and get its ID back?
  - id: connector-sync-job-cancel
    intent: Cancel a connector sync job
    question: How do I stop a sync job that is running too long?
  phrasing_ops: 30
  slug: elastic-connector-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The data stream APIs enable you to create and manage data streams and data stream lifecycles. A data stream lets you store append-only time series data across multiple indices while giving you a singl
  name: Elastic data stream API
  phrasing_intents:
  - id: indices-get-data-stream-1
    intent: Get a named data stream
    question: What backing indices and template does a particular data stream use?
  - id: indices-create-data-stream
    intent: Create a data stream
    question: How do I create a data stream in Elasticsearch?
  - id: indices-delete-data-stream
    intent: Delete a data stream
    question: Does deleting a data stream also remove its backing indices?
  - id: indices-data-streams-stats
    intent: Get stats for all data streams
    question: How much storage are all my data streams using?
  - id: indices-data-streams-stats-1
    intent: Get stats for a data stream
    question: How large is one particular data stream on disk?
  - id: indices-get-data-lifecycle
    intent: Get a data stream's lifecycle
    question: What retention is configured on a data stream's lifecycle?
  - id: indices-put-data-lifecycle
    intent: Set a data stream's retention lifecycle
    question: How do I set how long data in a data stream is kept?
  - id: indices-get-data-stream-options
    intent: Get data stream options
    question: Is the failure store enabled on a data stream?
  phrasing_ops: 21
  slug: elastic-data-stream-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The document APIs enable you to create and manage documents in an Elasticsearch index.
  name: Elastic Document API
  phrasing_intents:
  - id: bulk-1
    intent: Bulk index or delete documents with PUT
    question: Can I send a bulk batch of index and delete actions with a PUT request?
  - id: bulk
    intent: Bulk index, update or delete many documents
    question: How do I load thousands of documents into Elasticsearch in one request?
  - id: bulk-3
    intent: Bulk write to one index using PUT
    question: Can I PUT a bulk batch that defaults every action to one index?
  - id: bulk-2
    intent: Bulk index or delete documents in one index
    question: How can I bulk load documents into a single index without naming it on every line?
  - id: create
    intent: Create a document only if its ID is new
    question: How do I add a document that must fail if the ID already exists?
  - id: create-1
    intent: Create a new document with a given ID via POST
    question: Is there a POST form of the create-only document endpoint?
  - id: get
    intent: Retrieve a document by its ID
    question: How do I fetch a single document from an index by its ID?
  - id: index
    intent: Create or replace a document at a given ID
    question: How do I store a document under a specific ID, replacing any existing one?
  phrasing_ops: 33
  slug: elastic-document-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The enrich APIs enable you to manage enrich policies. An enrich policy is a set of configuration options used to add the right enrich data to the right incoming documents.
  name: Elastic Enrich API
  phrasing_intents:
  - id: enrich-get-policy
    intent: Get an enrich policy by name
    question: What source indices and match field does my enrich policy use?
  - id: enrich-put-policy
    intent: Create an enrich policy
    question: How do I set up an enrich policy to add customer data to incoming documents?
  - id: enrich-delete-policy
    intent: Delete an enrich policy
    question: How do I delete an enrich policy and its enrich index?
  - id: enrich-execute-policy
    intent: Build the enrich index for a policy
    question: How do I refresh an enrich index after the source data changes?
  - id: enrich-get-policy-1
    intent: List all enrich policies
    question: Which enrich policies are defined in my cluster?
  - id: enrich-stats
    intent: Show enrich coordinator and execution stats
    question: Are any enrich policies currently executing?
  phrasing_ops: 6
  slug: elastic-enrich-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Event Query Language (EQL) is a query language for event-based time series data, such as logs, metrics, and traces.
  name: Elastic Eql API
  phrasing_intents:
  - id: eql-get
    intent: Get results of an async EQL search
    question: How do I fetch results of an EQL search that ran in the background?
  - id: eql-delete
    intent: Delete an async EQL search
    question: How do I cancel an EQL search and drop its stored results?
  - id: eql-get-status
    intent: Check an async EQL search's status
    question: Is my EQL search done yet?
  - id: eql-search
    intent: Run an EQL query via GET
    question: Can I send an EQL query to an index with a GET request?
  - id: eql-search-1
    intent: Search event data with an EQL query
    question: How do I find event sequences like a process start followed by a network connection?
  phrasing_ops: 5
  slug: elastic-eql-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The Elasticsearch Query Language (ES|QL) provides a powerful way to filter, transform, and analyze data stored in Elasticsearch, and in the future in other runtimes.
  name: Elastic Esql API
  phrasing_intents:
  - id: esql-async-query
    intent: Run an async ES|QL query
    question: How do I run a long ES|QL query without waiting for it?
  - id: esql-async-query-get
    intent: Get async ES|QL query results
    question: Has my async ES|QL query finished?
  - id: esql-async-query-delete
    intent: Delete an async ES|QL query
    question: How do I cancel and discard an async ES|QL query?
  - id: esql-async-query-stop
    intent: Stop an async ES|QL query
    question: Can I stop an async query and keep partial results?
  - id: esql-get-query
    intent: Get a running ES|QL query
    question: What is a specific running ES|QL query doing?
  - id: esql-list-queries
    intent: List running ES|QL queries
    question: Which ES|QL queries are running right now?
  - id: esql-query
    intent: Run an ES|QL query
    question: How do I query my data with ES|QL and get results right away?
  phrasing_ops: 7
  slug: elastic-esql-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The features APIs retrieve information about the features that are currently enabled and available on the node.
  name: Elastic Features API
  phrasing_intents:
  - id: features-get-features
    intent: List features that store system state
    question: Which features can be included in a snapshot's feature states?
  - id: features-reset-features
    intent: Reset system features' state
    question: How do I wipe the system indices of all features in a test cluster?
  phrasing_ops: 2
  slug: elastic-features-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The Fleet APIs support Fleet's use of Elasticsearch as a data store for internal agent and action data.
  name: Elastic Fleet API
  phrasing_intents:
  - id: fleet-global-checkpoints
    intent: Get an index's global checkpoints
    question: What is the current global checkpoint for an index?
  - id: fleet-msearch
    intent: Run several Fleet searches (GET)
    question: Can I batch multiple Fleet searches into one GET request?
  - id: fleet-msearch-1
    intent: Run several Fleet searches (POST)
    question: Is there a POST version of Fleet multi-search with no default index?
  - id: fleet-msearch-2
    intent: Fleet multi-search on an index (GET)
    question: How do I run several Fleet searches against one default index?
  - id: fleet-msearch-3
    intent: Fleet multi-search on an index (POST)
    question: Is there a POST endpoint for Fleet multi-search on a named index?
  - id: fleet-search
    intent: Run a Fleet search on an index (GET)
    question: How do I search an index only after a checkpoint is refreshed?
  - id: fleet-search-1
    intent: Run a Fleet search on an index (POST)
    question: Is there a POST form of Fleet search with a full query body?
  phrasing_ops: 7
  slug: elastic-fleet-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The graph explore API enables you to extract and summarize information about the documents and terms in an Elasticsearch index.
  name: Elastic Graph API
  phrasing_intents:
  - id: graph-explore
    intent: Explore related terms as a graph
    question: How do I find which terms are strongly connected in my data?
  - id: graph-explore-1
    intent: Explore related terms as a graph via POST
    question: Is there a POST form of the graph explore endpoint?
  phrasing_ops: 2
  slug: elastic-graph-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The cluster - health API provides you a report with the health status of an Elasticsearch cluster.
  name: Elastic Health Report API
  phrasing_intents:
  - id: health-report
    intent: Get the cluster health report
    question: What health indicators are failing in my cluster and why?
  - id: health-report-1
    intent: Get a health report for one indicator
    question: What's the health of just the shards_availability or disk indicator?
  phrasing_ops: 2
  slug: elastic-health-report-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: You can use the index lifecycle management (ILM) APIs to create and manage policies to automatically manage the lifecycle of your Elasticsearch indices.
  name: Elastic Ilm API
  phrasing_intents:
  - id: ilm-get-lifecycle
    intent: Get a lifecycle policy
    question: What phases and actions does a given ILM policy define?
  - id: ilm-put-lifecycle
    intent: Create or update a lifecycle policy
    question: How do I make an index roll over and then delete after 30 days?
  - id: ilm-delete-lifecycle
    intent: Delete a lifecycle policy
    question: How do I delete an ILM policy I don't use anymore?
  - id: ilm-explain-lifecycle
    intent: Explain an index's lifecycle state
    question: What ILM phase and step is my index in right now?
  - id: ilm-get-lifecycle-1
    intent: List all lifecycle policies
    question: Which ILM policies exist in my cluster?
  - id: ilm-get-status
    intent: Check whether ILM is running
    question: Is index lifecycle management currently running or stopped?
  - id: ilm-migrate-to-data-tiers
    intent: Migrate indices to data tier routing
    question: How do I switch from custom node attributes to hot/warm/cold data tiers?
  - id: ilm-move-to-step
    intent: Manually move an index to a lifecycle step
    question: How do I force an index to skip ahead to a different ILM step?
  phrasing_ops: 12
  slug: elastic-ilm-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Inference APIs enable you to use certain services, such as built-in machine learning models (ELSER, E5), models uploaded through Eland, Cohere, OpenAI, Azure, Google AI Studio or Hugging Face. For bui
  name: Elastic Inference API
  phrasing_intents:
  - id: inference-chat-completion-unified
    intent: Stream a chat completion from an endpoint
    question: How do I get streamed chat responses from an Elasticsearch chat_completion endpoint?
  - id: inference-completion
    intent: Get a text completion from an endpoint
    question: How do I get a non-streamed text completion from an inference endpoint?
  - id: inference-get-1
    intent: Get an inference endpoint by ID
    question: What configuration does a specific inference endpoint have?
  - id: inference-put
    intent: Create an inference endpoint
    question: How do I create an inference endpoint in Elasticsearch without naming the task type in the URL?
  - id: inference-inference
    intent: Run inference on an endpoint
    question: Can I run any inference task against an endpoint by its ID alone?
  - id: inference-delete
    intent: Delete an inference endpoint
    question: How do I remove an inference endpoint I no longer use?
  - id: inference-get-2
    intent: Get an inference endpoint by task type
    question: How do I fetch an inference endpoint scoped to a specific task type?
  - id: inference-put-1
    intent: Create an inference endpoint for a task type
    question: How do I create an inference endpoint for a specific task type like text_embedding?
  phrasing_ops: 43
  slug: elastic-inference-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Get basic information about the cluster.
  name: Elastic Info API
  phrasing_intents:
  - id: info
    intent: Get cluster version and build info
    question: Which Elasticsearch version is my cluster running?
  phrasing_ops: 1
  slug: elastic-info-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Ingest APIs enable you to manage tasks and resources related to ingest pipelines and processors.
  name: Elastic Ingest API
  phrasing_intents:
  - id: ingest-get-geoip-database-1
    intent: Get a GeoIP database configuration
    question: What MaxMind settings does a specific GeoIP database config use?
  - id: ingest-put-geoip-database
    intent: Create or update a GeoIP database configuration
    question: How do I register a MaxMind GeoIP database for my ingest pipelines?
  - id: ingest-delete-geoip-database
    intent: Delete a GeoIP database configuration
    question: How do I remove a MaxMind GeoIP database configuration I no longer need?
  - id: ingest-get-ip-location-database-1
    intent: Get an IP location database configuration
    question: Which provider settings does one IP geolocation database config use?
  - id: ingest-put-ip-location-database
    intent: Create or update an IP location database configuration
    question: How do I add an IPinfo database for IP geolocation in ingest?
  - id: ingest-delete-ip-location-database
    intent: Delete an IP location database configuration
    question: How do I delete an IP geolocation database config?
  - id: ingest-get-pipeline-1
    intent: Get an ingest pipeline by ID
    question: What processors are in my logs ingest pipeline?
  - id: ingest-put-pipeline
    intent: Create or update an ingest pipeline
    question: How do I build an ingest pipeline that parses and enriches documents before indexing?
  phrasing_ops: 22
  slug: elastic-ingest-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Licensing APIs enable you to manage your licenses.
  name: Elastic License API
  phrasing_intents:
  - id: license-get
    intent: Get the cluster license
    question: What license type and expiry does my cluster have?
  - id: license-post
    intent: Install a license via PUT
    question: Can I PUT a new license file onto the cluster?
  - id: license-post-1
    intent: Update the cluster license
    question: How do I upload a new Elastic license?
  - id: license-delete
    intent: Delete the cluster license
    question: What happens to paid features if I delete the license?
  - id: license-get-basic-status
    intent: Check basic license eligibility
    question: Can my cluster start a basic license?
  - id: license-get-trial-status
    intent: Check trial license eligibility
    question: Is a trial license still available for this cluster?
  - id: license-post-start-basic
    intent: Switch to a basic license
    question: How do I move my cluster to the free basic license?
  - id: license-post-start-trial
    intent: Start a trial license
    question: How do I try the paid features for free?
  phrasing_ops: 8
  slug: elastic-license-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Logstash APIs enable you to manage pipelines that are used by Logstash Central Management.
  name: Elastic Logstash API
  phrasing_intents:
  - id: logstash-get-pipeline-1
    intent: Get a centrally managed Logstash pipeline
    question: What config does my centrally managed Logstash pipeline contain?
  - id: logstash-put-pipeline
    intent: Create or update a Logstash pipeline
    question: How do I centrally manage a Logstash pipeline from Elasticsearch?
  - id: logstash-delete-pipeline
    intent: Delete a Logstash pipeline
    question: How do I remove a centrally managed Logstash pipeline?
  - id: logstash-get-pipeline
    intent: List centrally managed Logstash pipelines
    question: Which Logstash pipelines are stored centrally in Elasticsearch?
  phrasing_ops: 4
  slug: elastic-logstash-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The migration APIs power Kibana's Upgrade Assistant feature.
  name: Elastic Migration API
  phrasing_intents:
  - id: indices-cancel-migrate-reindex
    intent: Cancel a migration reindex
    question: How do I cancel a data stream migration reindex that's in progress?
  - id: indices-create-from
    intent: Create an index from a source index (PUT)
    question: How do I create a new index copying settings and mappings from an existing one using PUT?
  - id: indices-create-from-1
    intent: Create an index from a source index (POST)
    question: Can I copy an existing index's settings into a new index via POST?
  - id: indices-get-migrate-reindex-status
    intent: Check migration reindex status
    question: How far along is the migration reindex of my data stream?
  - id: indices-migrate-reindex
    intent: Reindex legacy data stream backing indices
    question: How do I upgrade old backing indices of a data stream to the current version?
  - id: migration-deprecations
    intent: List cluster deprecation warnings
    question: What deprecated settings or features is my cluster using before an upgrade?
  - id: migration-deprecations-1
    intent: List deprecation warnings for an index
    question: Does a specific index use deprecated settings that block an upgrade?
  - id: migration-get-feature-upgrade-status
    intent: Check system feature migration status
    question: Do any system features need migrating before I upgrade the cluster?
  phrasing_ops: 9
  slug: elastic-migration-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The machine learning anomaly detection APIs enable you to perform anomaly detection activities.
  name: Elastic ml anomaly API
  phrasing_intents:
  - id: ml-close-job
    intent: Close an anomaly detection job
    question: What happens to an anomaly detection job's model state when I close it?
  - id: ml-get-calendars-2
    intent: Get one ML calendar's configuration
    question: What jobs and settings does a specific ML calendar have?
  - id: ml-put-calendar
    intent: Create an ML calendar
    question: Can I make a calendar of planned outages so anomaly jobs ignore them?
  - id: ml-get-calendars-3
    intent: Get one ML calendar using a request body
    question: Can I page through a specific calendar's info with a POST body instead of query params?
  - id: ml-delete-calendar
    intent: Delete an ML calendar
    question: Does deleting an ML calendar remove its scheduled events too?
  - id: ml-delete-calendar-event
    intent: Delete a scheduled event from a calendar
    question: How do I remove one scheduled event from an ML calendar?
  - id: ml-put-calendar-job
    intent: Add an anomaly job to a calendar
    question: Can I assign an existing anomaly detection job to a calendar?
  - id: ml-delete-calendar-job
    intent: Remove an anomaly job from a calendar
    question: Can I detach a job from a calendar without deleting the calendar?
  phrasing_ops: 70
  slug: elastic-ml-anomaly-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Perform machine learning activities, such as anomaly detection, data frame analytics, and natural language processing tasks.
  name: Elastic Ml API
  phrasing_intents:
  - id: ml-get-memory-stats
    intent: Get ML memory usage on all nodes
    question: How much memory are machine learning jobs and models using across the cluster?
  - id: ml-get-memory-stats-1
    intent: Get ML memory usage on a node
    question: How much memory do trained models use on one specific node?
  - id: ml-info
    intent: Get ML defaults and limits
    question: What are the default settings and limits for machine learning jobs?
  - id: ml-set-upgrade-mode
    intent: Toggle ML upgrade mode
    question: How do I prepare machine learning indices for a cluster upgrade?
  phrasing_ops: 4
  slug: elastic-ml-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The machine learning data frame analytics APIs enable you to perform data frame analytics activities.
  name: Elastic ml data frame API
  phrasing_intents:
  - id: ml-get-data-frame-analytics
    intent: Get one data frame analytics job's config
    question: How is a specific data frame analytics job configured?
  - id: ml-put-data-frame-analytics
    intent: Create a data frame analytics job
    question: How do I set up outlier detection, regression or classification on an index?
  - id: ml-delete-data-frame-analytics
    intent: Delete a data frame analytics job
    question: How do I remove an analytics job I no longer need?
  - id: ml-evaluate-data-frame
    intent: Evaluate analytics results against ground truth
    question: How accurate are my classification or regression results?
  - id: ml-explain-data-frame-analytics
    intent: Explain a draft analytics config via GET
    question: Can I GET a memory estimate and field selection for an unsaved analytics config?
  - id: ml-explain-data-frame-analytics-1
    intent: Estimate memory for a new analytics config
    question: How much memory will a new data frame analytics job need?
  - id: ml-explain-data-frame-analytics-2
    intent: Explain an existing job's config via GET
    question: Can I GET memory estimation for an analytics job that already exists?
  - id: ml-explain-data-frame-analytics-3
    intent: Explain an existing analytics job
    question: Why were certain fields excluded from my existing analytics job?
  phrasing_ops: 18
  slug: elastic-ml-data-frame-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The machine learning trained models APIs enable you to perform model management operations.
  name: Elastic ml trained model API
  phrasing_intents:
  - id: ml-clear-trained-model-deployment-cache
    intent: Clear a trained model deployment's inference cache
    question: How do I clear the inference cache on a deployed model?
  - id: ml-get-trained-models
    intent: Get configuration for a trained model
    question: What inference config does a specific trained model have?
  - id: ml-put-trained-model
    intent: Create a trained model
    question: How do I upload a new trained model to Elasticsearch?
  - id: ml-delete-trained-model
    intent: Delete an unused trained model
    question: How do I delete a trained model that no pipeline references?
  - id: ml-put-trained-model-alias
    intent: Point a model alias at a trained model
    question: How do I swap a new model in behind an alias without changing pipelines?
  - id: ml-delete-trained-model-alias
    intent: Remove an alias from a trained model
    question: How do I remove a model alias?
  - id: ml-get-trained-models-1
    intent: List all trained model configurations
    question: Which trained models are available in my cluster?
  - id: ml-get-trained-models-stats
    intent: Get usage stats for a trained model
    question: How many inferences has a specific model served?
  phrasing_ops: 15
  slug: elastic-ml-trained-model-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Query rules enable you to configure per-query rules that are applied at query time to queries that match the specific rule. Query rules are organized into rulesets, collections of query rules that are
  name: Elastic Query Rules API
  phrasing_intents:
  - id: query-rules-get-rule
    intent: Get a query rule
    question: What criteria and actions does one rule in my ruleset have?
  - id: query-rules-put-rule
    intent: Create or update a query rule
    question: How do I pin specific documents to the top for certain searches?
  - id: query-rules-delete-rule
    intent: Delete a query rule
    question: How do I remove one rule without deleting the whole ruleset?
  - id: query-rules-get-ruleset
    intent: Get a query ruleset
    question: Which rules does a particular query ruleset contain?
  - id: query-rules-put-ruleset
    intent: Create or replace a query ruleset
    question: How many rules can one query ruleset hold?
  - id: query-rules-delete-ruleset
    intent: Delete a query ruleset
    question: How do I remove a query ruleset and all its rules?
  - id: query-rules-list-rulesets
    intent: List query rulesets
    question: Which query rulesets have I defined?
  - id: query-rules-test
    intent: Test which rules match criteria
    question: Which rules in a ruleset would fire for a given user query?
  phrasing_ops: 8
  slug: elastic-query-rules-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The rollup APIs enable you to create, manage, and retrieve information about rollup jobs.
  name: Elastic Rollup API
  phrasing_intents:
  - id: rollup-get-jobs
    intent: Get a rollup job's configuration
    question: How do I see the config and stats of one rollup job?
  - id: rollup-put-job
    intent: Create a rollup job
    question: How do I create a job that rolls up historical data into a summary index?
  - id: rollup-delete-job
    intent: Delete a rollup job
    question: How do I remove a rollup job that's no longer needed?
  - id: rollup-get-jobs-1
    intent: List all rollup jobs
    question: Which rollup jobs exist on my cluster?
  - id: rollup-get-rollup-caps
    intent: Get rollup capabilities for an index pattern
    question: What fields and aggregations are rolled up for a given index pattern?
  - id: rollup-get-rollup-caps-1
    intent: Get rollup capabilities for all jobs
    question: What rollup capabilities are configured across all indices?
  - id: rollup-get-rollup-index-caps
    intent: Get capabilities of a rollup index
    question: What rollup jobs are stored in a particular rollup index?
  - id: rollup-rollup-search
    intent: Search rolled-up data (GET)
    question: How do I run an aggregation against rolled-up data with a GET request?
  phrasing_ops: 11
  slug: elastic-rollup-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Use the script support APIs to get a list of supported script contexts and languages. Use the stored script APIs to manage stored scripts and search templates.
  name: Elastic Script API
  phrasing_intents:
  - id: get-script
    intent: Get a stored script or search template
    question: What's the source of a stored script?
  - id: put-script
    intent: Store a script or search template
    question: How do I save a Painless script for reuse?
  - id: put-script-1
    intent: Store a script via POST
    question: Is there a POST form for saving a stored script?
  - id: delete-script
    intent: Delete a stored script or search template
    question: How do I remove a stored script?
  - id: get-script-context
    intent: List script contexts
    question: Which contexts can scripts run in?
  - id: get-script-languages
    intent: List script languages
    question: Which scripting languages are available?
  - id: put-script-2
    intent: Store a script compiled for a context
    question: Can I compile a stored script against a specific context when saving it?
  - id: put-script-3
    intent: Store a context script via POST
    question: Is there a POST form for saving a script in a specific context?
  phrasing_ops: 10
  slug: elastic-script-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The search application APIs provide a convenient way to leverage the power of Elasticsearch for your search applications.
  name: Elastic Search Application API
  phrasing_intents:
  - id: search-application-get
    intent: Get a search application
    question: What indices and template does a search application use?
  - id: search-application-put
    intent: Create or update a search application
    question: How do I set up a search application over several indices?
  - id: search-application-delete
    intent: Delete a search application
    question: How do I remove a search application?
  - id: search-application-list
    intent: List search applications
    question: Which search applications exist?
  - id: search-application-render-query
    intent: Render a search application's query
    question: What Elasticsearch query does my search application generate for given params?
  - id: search-application-search
    intent: Search a search application via GET
    question: Can I GET results from a search application using its default params?
  - id: search-application-search-1
    intent: Run a search through a search application
    question: How do I query my search application with template parameters?
  phrasing_ops: 7
  slug: elastic-search-application-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The searchable snapshots APIs are used to mount snapshots as searchable indices.
  name: Elastic Searchable Snapshots API
  phrasing_intents:
  - id: searchable-snapshots-cache-stats
    intent: Get searchable snapshot cache stats for all nodes
    question: How much of the shared searchable snapshot cache is in use across my nodes?
  - id: searchable-snapshots-cache-stats-1
    intent: Get searchable snapshot cache stats for a node
    question: Can I check the shared snapshot cache statistics of one specific node?
  - id: searchable-snapshots-clear-cache
    intent: Clear the searchable snapshot cache everywhere
    question: How do I clear the cache of all searchable snapshot indices?
  - id: searchable-snapshots-clear-cache-1
    intent: Clear searchable snapshot cache for an index
    question: Can I clear the snapshot cache for just one mounted index?
  - id: searchable-snapshots-mount
    intent: Mount a snapshot as a searchable index
    question: How do I make an index in a snapshot searchable without restoring it fully?
  - id: searchable-snapshots-stats
    intent: Get searchable snapshot stats for all indices
    question: What statistics are available for all my searchable snapshot indices?
  - id: searchable-snapshots-stats-1
    intent: Get searchable snapshot stats for an index
    question: Can I get searchable snapshot statistics for one mounted index?
  phrasing_ops: 7
  slug: elastic-searchable-snapshots-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Snapshot lifecycle management (SLM) enables you to automatically take snapshots and control how long they are kept.
  name: Elastic Slm API
  phrasing_intents:
  - id: slm-get-lifecycle
    intent: Get a snapshot policy
    question: When did a given snapshot policy last succeed?
  - id: slm-put-lifecycle
    intent: Create or update a snapshot policy
    question: How do I schedule nightly snapshots to a repository?
  - id: slm-delete-lifecycle
    intent: Delete a snapshot policy
    question: How do I stop a snapshot policy from taking future snapshots?
  - id: slm-execute-lifecycle
    intent: Take a snapshot now from a policy
    question: Can I trigger a policy's snapshot immediately instead of waiting?
  - id: slm-execute-retention
    intent: Apply snapshot retention now
    question: How do I force removal of expired snapshots right away?
  - id: slm-get-lifecycle-1
    intent: List all snapshot policies
    question: What snapshot lifecycle policies are defined?
  - id: slm-get-stats
    intent: Get snapshot lifecycle statistics
    question: How many snapshots has SLM taken or failed?
  - id: slm-get-status
    intent: Check whether SLM is running
    question: Is snapshot lifecycle management currently running or stopped?
  phrasing_ops: 10
  slug: elastic-slm-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The snapshot and restore APIs are used to take snapshots of running clusters. Snapshots are backups of individual indices or entire clusters.
  name: Elastic Snapshot API
  phrasing_intents:
  - id: snapshot-cleanup-repository
    intent: Clean up a snapshot repository
    question: How do I remove stale unreferenced data from a snapshot repository?
  - id: snapshot-clone
    intent: Clone a snapshot
    question: Can I copy part of a snapshot into a new snapshot in the same repo?
  - id: snapshot-get
    intent: Get snapshot information
    question: What indices and state does a given snapshot have?
  - id: snapshot-create
    intent: Create a snapshot
    question: How do I back up my cluster indices to a repository?
  - id: snapshot-create-1
    intent: Create a snapshot via POST
    question: Is there a POST form for taking a snapshot?
  - id: snapshot-delete
    intent: Delete a snapshot
    question: How do I delete old snapshots from a repository?
  - id: snapshot-get-repository-1
    intent: Get a snapshot repository
    question: What type and settings does a specific snapshot repository have?
  - id: snapshot-create-repository
    intent: Register a snapshot repository
    question: How do I register a place to store snapshots?
  phrasing_ops: 18
  slug: elastic-snapshot-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Elasticsearch's SQL APIs enable you to run SQL queries on Elasticsearch indices and data streams.
  name: Elastic Sql API
  phrasing_intents:
  - id: sql-clear-cursor
    intent: Close an open SQL pagination cursor
    question: How do I release a SQL cursor I'm done paging through?
  - id: sql-delete-async
    intent: Delete an async SQL search
    question: How do I cancel and remove an async SQL search and its results?
  - id: sql-get-async
    intent: Get results of an async SQL search
    question: How do I fetch the results of an async SQL query once it's done?
  - id: sql-get-async-status
    intent: Check status of an async SQL search
    question: Is my async SQL query still running?
  - id: sql-query-1
    intent: Run a SQL query using GET
    question: Can I send a SQL query to Elasticsearch with a GET request?
  - id: sql-query
    intent: Run a SQL query against Elasticsearch
    question: How do I query my indices with SQL?
  - id: sql-translate-1
    intent: Translate SQL into Query DSL using GET
    question: Is there a GET version of the SQL translate endpoint?
  - id: sql-translate
    intent: Translate SQL into Query DSL
    question: What Elasticsearch query DSL does my SQL statement turn into?
  phrasing_ops: 8
  slug: elastic-sql-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The synonyms management API provides a convenient way to define and manage synonyms in an internal system index. Related synonyms can be grouped in a "synonyms set". Create as many synonym sets as you
  name: Elastic Synonyms API
  phrasing_intents:
  - id: synonyms-get-synonym
    intent: Get a synonym set
    question: What synonym rules are in a particular synonym set?
  - id: synonyms-put-synonym
    intent: Create or replace a synonym set
    question: How many synonym rules can one set hold?
  - id: synonyms-delete-synonym
    intent: Delete a synonym set
    question: Can I delete a synonym set that an index analyzer still uses?
  - id: synonyms-get-synonym-rule
    intent: Get a synonym rule
    question: What does a single synonym rule in a set say?
  - id: synonyms-put-synonym-rule
    intent: Create or update a synonym rule
    question: How do I add one synonym rule without rewriting the whole set?
  - id: synonyms-delete-synonym-rule
    intent: Delete a synonym rule
    question: How do I remove one rule from a synonym set?
  - id: synonyms-get-synonyms-sets
    intent: List all synonym sets
    question: Which synonym sets exist and how many rules does each have?
  phrasing_ops: 7
  slug: elastic-synonyms-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The task management APIs enable you to get information about the tasks currently running on one or more nodes in the cluster.
  name: Elastic Tasks API
  phrasing_intents:
  - id: tasks-cancel
    intent: Cancel running tasks across the cluster
    question: Can I cancel every running task that matches an action pattern in Elasticsearch?
  - id: tasks-cancel-1
    intent: Cancel one specific task
    question: How do I cancel a single long-running task by its task ID?
  - id: tasks-get
    intent: Check the status of a task
    question: How can I see the progress of a task like a reindex by its ID?
  - id: tasks-list
    intent: List tasks running in the cluster
    question: What tasks are currently executing on my cluster's nodes?
  phrasing_ops: 4
  slug: elastic-tasks-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The text structure APIs enable you to find the structure of a text field in an Elasticsearch index.
  name: Elastic Text Structure API
  phrasing_intents:
  - id: text-structure-find-field-structure
    intent: Detect the structure of an index field
    question: What format are the values in a text field of my index?
  - id: text-structure-find-message-structure
    intent: Detect the structure of log messages
    question: Can I find a Grok pattern for a list of log messages?
  - id: text-structure-find-message-structure-1
    intent: Detect log message structure via POST
    question: Is there a POST form for analyzing message structure?
  - id: text-structure-find-structure
    intent: Detect the structure of a text file
    question: Can Elastic suggest ingest settings for a CSV or log file?
  - id: text-structure-test-grok-pattern
    intent: Test a Grok pattern
    question: Does my Grok pattern match these lines?
  - id: text-structure-test-grok-pattern-1
    intent: Test a Grok pattern via POST
    question: Is there a POST form for testing Grok patterns?
  phrasing_ops: 6
  slug: elastic-text-structure-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The transform APIs enable you to create and manage transforms.
  name: Elastic Transform API
  phrasing_intents:
  - id: transform-get-transform
    intent: Get a transform's configuration
    question: What is the configuration of a specific transform?
  - id: transform-put-transform
    intent: Create a transform
    question: How do I pivot data from source indices into a summary index?
  - id: transform-delete-transform
    intent: Delete a transform
    question: How do I remove a transform I no longer need?
  - id: transform-get-node-stats
    intent: Get per-node transform usage
    question: How busy is each node with transform work?
  - id: transform-get-transform-1
    intent: List all transforms
    question: What transforms are configured in my cluster?
  - id: transform-get-transform-stats
    intent: Get a transform's runtime stats
    question: Is my transform healthy and how many documents has it processed?
  - id: transform-preview-transform
    intent: Preview an existing transform (GET)
    question: What output would an already-created transform produce?
  - id: transform-preview-transform-1
    intent: Preview an existing transform (POST)
    question: Is there a POST form for previewing a saved transform?
  phrasing_ops: 17
  slug: elastic-transform-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: You can use Watcher to watch for changes or anomalies in your data and perform the necessary actions in response.
  name: Elastic Watcher API
  phrasing_intents:
  - id: watcher-ack-watch
    intent: Acknowledge all actions of a watch
    question: How do I stop a watch from re-sending alerts until its condition resets?
  - id: watcher-ack-watch-1
    intent: Acknowledge a watch via POST
    question: Is there a POST form for acknowledging all of a watch's actions?
  - id: watcher-ack-watch-2
    intent: Acknowledge one action of a watch
    question: Can I silence only one action of a watch and keep the others firing?
  - id: watcher-ack-watch-3
    intent: Acknowledge one watch action via POST
    question: Is there a POST variant to acknowledge a single action?
  - id: watcher-activate-watch
    intent: Activate a watch
    question: How do I turn a deactivated watch back on?
  - id: watcher-activate-watch-1
    intent: Activate a watch via POST
    question: Is there a POST form to activate a watch?
  - id: watcher-deactivate-watch
    intent: Deactivate a watch
    question: How do I pause a watch without deleting it?
  - id: watcher-deactivate-watch-1
    intent: Deactivate a watch via POST
    question: Is there a POST form to deactivate a watch?
  phrasing_ops: 24
  slug: elastic-watcher-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: The usage API provides usage information about the installed X-Pack features.
  name: Elastic Xpack API
  phrasing_intents:
  - id: xpack-info
    intent: Get build, license and feature info
    question: Which X-Pack features are available and enabled on my cluster?
  - id: xpack-usage
    intent: Get feature usage statistics
    question: How much are features like ML and security actually used?
  phrasing_ops: 2
  slug: elastic-xpack-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Manage data views (formerly index patterns).
  name: Elastic data views API
  phrasing_intents:
  - id: listDataViews
    intent: List Kibana data views
    question: Which data views are defined in my Kibana space?
  phrasing_ops: 1
  slug: elastic-data-views-api
- baseURL: https://api.elastic-cloud.com
  baseurl_source: declared
  description: Manage Kibana saved objects (dashboards, visualizations, searches).
  name: Elastic saved objects API
  phrasing_intents:
  - id: findSavedObjects
    intent: Search Kibana saved objects
    question: Which Kibana dashboards or visualizations match a name?
  - id: getSavedObject
    intent: Get a Kibana saved object
    question: What's stored in a specific dashboard saved object?
  - id: deleteSavedObject
    intent: Delete a Kibana saved object
    question: How do I delete a dashboard or visualization from Kibana?
  phrasing_ops: 3
  slug: elastic-saved-objects-api
artifact_total: 168
asyncapis:
- description: ''
  name: Elastic Webhooks
  slug: elastic-webhooks
collections:
- collection_type: open
  name: Elastic Cloud Account API
  slug: open-elastic-account-api
- collection_type: open
  name: Elastic Cloud API
  slug: open-elastic-cloud
- collection_type: open
  name: Elastic Cloud Account Cluster API
  slug: open-elastic-cluster-api
- collection_type: open
  name: Elastic Cloud Account DataViews API
  slug: open-elastic-dataviews-api
- collection_type: open
  name: Elastic Cloud Account Deployments API
  slug: open-elastic-deployments-api
- collection_type: open
  name: Elastic Cloud Account Documents API
  slug: open-elastic-documents-api
- collection_type: open
  name: Elasticsearch REST API
  slug: open-elastic-elasticsearch
- collection_type: open
  name: Elastic Cloud Account Indices API
  slug: open-elastic-indices-api
- collection_type: open
  name: Kibana API
  slug: open-elastic-kibana
- collection_type: open
  name: Elastic Cloud Account SavedObjects API
  slug: open-elastic-savedobjects-api
- collection_type: open
  name: Elastic Cloud Account Search API
  slug: open-elastic-search-api
- collection_type: open
  name: Elastic Cloud Account Security API
  slug: open-elastic-security-api
- collection_type: open
  name: Elastic Cloud Account Spaces API
  slug: open-elastic-spaces-api
- collection_type: open
  name: Elastic Cloud Account Status API
  slug: open-elastic-status-api
- collection_type: open
  name: Elastic Cloud Account TrafficFilters API
  slug: open-elastic-trafficfilters-api
common:
- group: commercial
  href: https://artifacts.apis.io/elastic/finops/elastic-finops.yml
  title: ''
  type: FinOps
  url: finops/elastic-finops.yml
- group: operate
  href: https://artifacts.apis.io/elastic/rate-limits/elastic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/elastic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/elastic/plans/elastic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elastic-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/elastic/rules/elastic-rules.yml
  title: ''
  type: Spectral
  url: rules/elastic-rules.yml
- group: design
  href: https://artifacts.apis.io/elastic/rules/elastic-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/elastic-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/elastic/json-ld/elastic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/elastic-context.jsonld
- group: design
  href: https://artifacts.apis.io/elastic/vocabulary/elastic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/elastic-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/elastic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/elastic/asyncapi/elastic-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/elastic-webhooks.yml
- group: design
  href: https://artifacts.apis.io/elastic/data-model/elastic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/elastic-data-model.yml
- group: operate
  href: https://artifacts.apis.io/elastic/changelog/elastic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/elastic-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.elastic.co/trust
- group: design
  href: https://artifacts.apis.io/elastic/errors/elastic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/elastic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/elastic/conformance/elastic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elastic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/elastic/llms/elastic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elastic-llms.txt
- group: auth
  href: https://artifacts.apis.io/elastic/well-known/elastic-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elastic-status-security.txt
- group: auth
  href: https://artifacts.apis.io/elastic/well-known/elastic-cloud-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elastic-cloud-security.txt
- group: auth
  href: https://artifacts.apis.io/elastic/well-known/elastic-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elastic-api-security.txt
- group: agent
  href: https://artifacts.apis.io/elastic/well-known/elastic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elastic-well-known.yml
- group: other
  href: https://artifacts.apis.io/elastic/hosts/elastic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elastic-hosts.yml
- group: other
  href: https://artifacts.apis.io/elastic/vendors/elastic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elastic-vendors.yml
- group: build
  href: https://artifacts.apis.io/elastic/packages/elastic-packages.yml
  title: ''
  type: SDKs
  url: packages/elastic-packages.yml
- group: build
  href: https://artifacts.apis.io/elastic/packages/elastic-packages.yml
  title: ''
  type: Packages
  url: packages/elastic-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elastic.co/legal/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.elastic.co/
- group: start
  title: ''
  type: SignUp
  url: https://partners.elastic.co/English/register_email.aspx
- group: auth
  title: ''
  type: Security
  url: https://www.elastic.co/security
- group: operate
  title: ''
  type: Roadmap
  url: https://www.elastic.co/cloud/serverless/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elastic.co/legal/privacy-statement
- group: company
  title: ''
  type: Newsroom
  url: https://www.elastic.co/about/press
- group: other
  title: ''
  type: Leadership
  url: https://www.elastic.co/about/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.elastic.co/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://www.elastic.co/docs/troubleshoot/elasticsearch/security/trb-security-setup
- group: agent
  href: https://artifacts.apis.io/elastic/agentic-access/elastic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elastic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/elastic/security/elastic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/elastic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/elastic/security/elastic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elastic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/elastic/authentication/elastic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elastic-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/elastic-co
- group: company
  title: Elastic Website
  type: Website
  url: https://www.elastic.co
- group: docs
  title: Elastic Documentation
  type: Documentation
  url: https://www.elastic.co/guide/index.html
- group: build
  title: Elastic GitHub Organization
  type: GitHub
  url: https://github.com/elastic
- group: start
  title: Elastic Cloud Console
  type: Console
  url: https://cloud.elastic.co
- group: commercial
  title: Elastic Pricing
  type: Pricing
  url: https://www.elastic.co/pricing
- group: commercial
  title: Elastic License
  type: License
  url: https://www.elastic.co/licensing/elastic-license
- group: build
  title: ''
  type: Integrations
  url: https://www.elastic.co/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://api.elastic-cloud.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.elastic.co/blog/feed
- group: other
  href: https://artifacts.apis.io/elastic/capabilities/elastic-capability-edges.yml
  title: Elastic Business Capability Map
  type: CapabilityMap
  url: capabilities/elastic-capability-edges.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/elastic/apm-server/blob/c1dc5a1569eb2da398194bf64012c66387ddcae3/docs/spec/openapi/.spectral.yaml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/elastic/docs-actions/blob/6424787358d5b21453778294bfc93f97e3a0ae2f/openapi/lint/ruleset.yaml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/elastic/elasticsearch-specification/blob/108d535461e94dc3b74d8a246149359406fbb5b4/docs/linters/.spectral.yaml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/elastic/kibana/blob/f38242ac0f935f780b9c2a937d0a088aebd7c71b/oas_docs/linters/.spectral.yaml
- group: commercial
  href: https://artifacts.apis.io/elastic/terms/elastic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/elastic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/elastic/privacy/elastic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elastic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/elastic/compliance/elastic-compliance.yml
  title: ''
  type: Attestations
  url: compliance/elastic-compliance.yml
- group: other
  href: https://artifacts.apis.io/elastic/eligibility/elastic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/elastic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/elastic/ai-preferences/elastic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/elastic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/elastic/data-license/elastic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/elastic-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elastic/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elastic/elastic-docs-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elastic/integration-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elastic/elastic-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elastic/apm-agent-android
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elastic/apm-agent-ios
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elastic/cursor-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elastic/example-mcp-app-security
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elastic/claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elastic/copilot-cowork-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elastic/ai-dotnet
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elastic/oblt-aw
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elastic/elastic-aws-kiro-powers
created: '2025-01-08'
description: Elastic is a software company that builds search-powered solutions for observability, security, and search use cases. The Elastic Stack (Elasticsearch, Kibana, and related tools) lets organizations ingest, search, analyze, and visualize structured and unstructured data in real time. Elastic Cloud delivers managed Elasticsearch and Kibana deployments with REST APIs for both data operations and deployment management.
features:
- 'Elastic Cloud Hosted: resource-based with Standard/Gold/Platinum/Enterprise tiers'
- 'Elastic Serverless: VCU + storage usage-based for Search/Observability/Security'
- 'Self-managed: license-based for on-prem deployment'
- 'Multi-cloud: AWS, GCP, Azure'
- REST API for Elasticsearch, Kibana, APM
- Bulk indexing API for high-throughput ingest
- Throughput scales with cluster hardware
- OAuth + API keys + JWT realm
- Watcher for alerting on rules
- ES|QL query language
- Vector search with kNN
- ELSER (Elastic Learned Sparse Encoder) for semantic search
- Cross-cluster search/replication
- Hot/Warm/Cold/Frozen data tiers
- Index Lifecycle Management (ILM)
- 'Compliance: SOC 2, HIPAA, FedRAMP (Enterprise)'
finops:
- has_sources: true
  method: derived
  name: Elastic Finops
  primary_unit: ''
  service_category: ''
  slug: elastic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/elastic.png
json_schemas:
- name: cat.allocation.AllocationRecord
  property_count: 13
  slug: elastic-cat-allocation-allocation-record
- name: cat.indices.IndicesRecord
  property_count: 142
  slug: elastic-cat-indices-indices-record
- name: cat.ml_jobs.JobsRecord
  property_count: 60
  slug: elastic-cat-ml-jobs-jobs-record
- name: cat.nodes.NodesRecord
  property_count: 97
  slug: elastic-cat-nodes-nodes-record
- name: cat.shards.ShardsRecord
  property_count: 77
  slug: elastic-cat-shards-shards-record
- name: cat.transforms.TransformsRecord
  property_count: 33
  slug: elastic-cat-transforms-transforms-record
- name: ccr.follow_info.FollowerIndex
  property_count: 5
  slug: elastic-ccr-follow-info-follower-index
- name: ccr.stats.AutoFollowStats
  property_count: 5
  slug: elastic-ccr-stats-auto-follow-stats
- name: ccr._types.FollowIndexStats
  property_count: 2
  slug: elastic-ccr-types-follow-index-stats
- name: cluster.allocation_explain.NodeAllocationExplanation
  property_count: 9
  slug: elastic-cluster-allocation-explain-node-allocation-explanation
- name: cluster.health.HealthResponseBody
  property_count: 19
  slug: elastic-cluster-health-health-response-body
- name: cluster.pending_tasks.PendingTask
  property_count: 6
  slug: elastic-cluster-pending-tasks-pending-task
- name: cluster.reroute.Command
  property_count: 5
  slug: elastic-cluster-reroute-command
- name: cluster.stats.StatsResponseBase
  property_count: 10
  slug: elastic-cluster-stats-stats-response-base
- name: connector._types.ConnectorFeatures
  property_count: 4
  slug: elastic-connector-types-connector-features
- name: connector._types.Connector
  property_count: 31
  slug: elastic-connector-types-connector
- name: connector._types.ConnectorSyncJob
  property_count: 18
  slug: elastic-connector-types-connector-sync-job
- name: connector._types.FilteringRule
  property_count: 8
  slug: elastic-connector-types-filtering-rule
- name: connector._types.SchedulingConfiguration
  property_count: 3
  slug: elastic-connector-types-scheduling-configuration
- name: Deployment
  property_count: 4
  slug: elastic-deployment
- name: Document
  property_count: 4
  slug: elastic-document
- name: enrich.stats.CacheStats
  property_count: 8
  slug: elastic-enrich-stats-cache-stats
- name: enrich.stats.CoordinatorStats
  property_count: 5
  slug: elastic-enrich-stats-coordinator-stats
- name: enrich.stats.ExecutingPolicy
  property_count: 2
  slug: elastic-enrich-stats-executing-policy
- name: enrich._types.Policy
  property_count: 6
  slug: elastic-enrich-types-policy
- name: enrich._types.Summary
  property_count: 1
  slug: elastic-enrich-types-summary
- name: eql._types.EqlSearchResponseBase
  property_count: 7
  slug: elastic-eql-types-eql-search-response-base
- name: esql._types.EsqlResult
  property_count: 7
  slug: elastic-esql-types-esql-result
- name: _global.bulk.ResponseItem
  property_count: 12
  slug: elastic-global-bulk-response-item
- name: _global.field_caps.FieldCapability
  property_count: 12
  slug: elastic-global-field-caps-field-capability
- name: _global.mtermvectors.Operation
  property_count: 13
  slug: elastic-global-mtermvectors-operation
- name: _global.reindex.Destination
  property_count: 5
  slug: elastic-global-reindex-destination
- name: _global.reindex.Source
  property_count: 8
  slug: elastic-global-reindex-source
- name: _global.search.ResponseBody
  property_count: 14
  slug: elastic-global-search-response-body
- name: indices.data_streams_stats.DataStreamsStatsItem
  property_count: 5
  slug: elastic-indices-data-streams-stats-data-streams-stats-item
- name: indices.put_data_stream_mappings.UpdatedDataStreamMappings
  property_count: 5
  slug: elastic-indices-put-data-stream-mappings-updated-data-stream-mappings
- name: indices.put_data_stream_settings.UpdatedDataStreamSettings
  property_count: 6
  slug: elastic-indices-put-data-stream-settings-updated-data-stream-settings
- name: indices.stats.IndicesStats
  property_count: 6
  slug: elastic-indices-stats-indices-stats
- name: indices._types.DataStream
  property_count: 20
  slug: elastic-indices-types-data-stream
- name: indices._types.IndexSettings
  property_count: 56
  slug: elastic-indices-types-index-settings
- name: indices._types.IndexTemplate
  property_count: 14
  slug: elastic-indices-types-index-template
- name: nodes._types.Http
  property_count: 4
  slug: elastic-nodes-types-http
- name: SavedObject
  property_count: 4
  slug: elastic-saved-object
- name: SavedObject
  property_count: 4
  slug: elastic-savedobject
- name: search_application.put_behavioral_analytics.AnalyticsAcknowledgeResponseBase
  property_count: 2
  slug: elastic-search-application-put-behavioral-analytics-analytics-acknowledge-response-base
- name: search_application._types.AnalyticsCollection
  property_count: 1
  slug: elastic-search-application-types-analytics-collection
- name: SearchResponse
  property_count: 3
  slug: elastic-searchresponse
- name: security.query_api_keys.ApiKeyAggregationContainer
  property_count: 11
  slug: elastic-security-query-api-keys-api-key-aggregation-container
- name: security.query_api_keys.ApiKeyQueryContainer
  property_count: 11
  slug: elastic-security-query-api-keys-api-key-query-container
- name: security.query_role.RoleQueryContainer
  property_count: 11
  slug: elastic-security-query-role-role-query-container
- name: security.query_user.UserQueryContainer
  property_count: 11
  slug: elastic-security-query-user-user-query-container
- name: security._types.ApiKey
  property_count: 17
  slug: elastic-security-types-api-key
- name: security._types.RoleDescriptor
  property_count: 11
  slug: elastic-security-types-role-descriptor
- name: Space
  property_count: 4
  slug: elastic-space
- name: _types.AcknowledgedResponseBase
  property_count: 1
  slug: elastic-types-acknowledged-response-base
- name: _types.aggregations.Aggregate
  property_count: 0
  slug: elastic-types-aggregations-aggregate
- name: _types.aggregations.AggregationContainer
  property_count: 83
  slug: elastic-types-aggregations-aggregation-container
- name: _types.Duration
  property_count: 0
  slug: elastic-types-duration
- name: _types.Field
  property_count: 0
  slug: elastic-types-field
- name: _types.KnnSearch
  property_count: 12
  slug: elastic-types-knn-search
- name: _types.mapping.Property
  property_count: 0
  slug: elastic-types-mapping-property
- name: _types.mapping.TypeMapping
  property_count: 17
  slug: elastic-types-mapping-type-mapping
- name: _types.query_dsl.FieldAndFormat
  property_count: 3
  slug: elastic-types-query-dsl-field-and-format
- name: _types.query_dsl.QueryContainer
  property_count: 61
  slug: elastic-types-query-dsl-query-container
- name: _types.ReindexStatus
  property_count: 15
  slug: elastic-types-reindex-status
- name: _types.ShardStatistics
  property_count: 5
  slug: elastic-types-shard-statistics
json_structures:
- name: Elastic Structure
  property_count: 0
  slug: elastic-structure
jsonld:
- class_count: 120
  name: Elastic Context
  property_count: 383
  slug: elastic-context
layout: provider
modified: '2026-05-19'
name: Elastic
nav: Providers
network: true
overview: 'Elastic publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Account API, Cluster API, Deployments API, and 47 more. Tagged areas include Search, Analytics, Observability, Security, and Visualization.


  The Elastic catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 6 Spectral governance rulesets.


  Elastic''s developer surface includes changelog, signup flow, getting-started guide, authentication, documentation, GitHub presence, developer console, and 64 more developer resources.'
plans:
- name: Elastic Plans Pricing
  plan_count: 0
  slug: elastic-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: Elastic Rate Limits
  slug: elastic-rate-limits
rules:
- authorship: provider
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Elastic — apm server rules
  rule_count: 6
  severity_counts:
    error: 4
    hint: 0
    info: 4
    warn: 11
  slug: elastic-apm-server-spectral-rules
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: Elastic — docs actions rules
  rule_count: 0
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 6
  slug: elastic-docs-actions-spectral-rules
- authorship: provider
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Elastic — elasticsearch specification rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 15
  slug: elastic-elasticsearch-specification-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Elastic — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: elastic-jsonschema-spectral-rules
- authorship: provider
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Elastic — kibana rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 4
    warn: 15
  slug: elastic-kibana-spectral-rules
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Elastic API Rules
  rule_count: 12
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 2
  slug: elastic-rules
score:
  band: exemplar
  composite: 76.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 64.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.24
  coverage:
    artifact_dirs: 44
    catalog_earned: 85.5
    catalog_earned_first_party: 18.0
    catalog_gap: 29.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 72.7
    contract_quality: 68.2
    developer_ergonomics: 50.6
    discoverability: 92.9
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 76.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 24.0
      derived: 0
      marker_coverage: 0.0
      total: 50
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/elastic/elastic-2026-06-20T180547.png
security:
- kind: authentication
  name: Elastic Authentication
  slug: elastic-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Elastic Domain Security
  slug: elastic-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Elastic Trust Center
  slug: elastic-trust-center
  summary_line: GDPR
skill_count: 5
skills:
- name: elastic-create-get-delete-data-stream
  slug: elastic-create-get-delete-data-stream
  url: https://artifacts.apis.io/elastic/skills/elastic-create-get-delete-data-stream.md
- name: elastic-index-document
  slug: elastic-index-document
  url: https://artifacts.apis.io/elastic/skills/elastic-index-document.md
- name: elastic-indices-create-and-alias
  slug: elastic-indices-create-and-alias
  url: https://artifacts.apis.io/elastic/skills/elastic-indices-create-and-alias.md
- name: elastic-ingest-create-and-simulate-pipeline
  slug: elastic-ingest-create-and-simulate-pipeline
  url: https://artifacts.apis.io/elastic/skills/elastic-ingest-create-and-simulate-pipeline.md
- name: elastic-search-async-flow
  slug: elastic-search-async-flow
  url: https://artifacts.apis.io/elastic/skills/elastic-search-async-flow.md
slug: elastic
tags:
- Search
- Analytics
- Observability
- Security
- Visualization
- Cloud
- Monitoring
website: https://www.elastic.co
---
