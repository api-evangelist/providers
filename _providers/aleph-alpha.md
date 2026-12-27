---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    cli: three_quarters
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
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
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 96
  human_in_the_loop: 0
  name: Aleph Alpha Agentic Access
  operation_count: 194
  slug: aleph-alpha-agentic-access
  summary_line: 194 operations · 96 acting
api_count: 6
apis:
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: The API description API from Aleph Alpha — 2 operation(s) for api description.
  name: Aleph Alpha API description API
  phrasing_intents:
  - id: version
    intent: Get the deployed API version
    question: Which version of the Aleph Alpha API is deployed right now?
  - id: getOpenapiYaml
    intent: Get the OpenAPI specification
    question: Where can I download the OpenAPI spec for the Aleph Alpha API?
  phrasing_ops: 2
  slug: aleph-alpha-api-description-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: The Application Traces API from Aleph Alpha — 2 operation(s) for application traces.
  name: Aleph Alpha Application Traces API
  phrasing_intents:
  - id: get_traces_projects__project_id__traces_v2_get
    intent: List traces in a project
    question: Which traces ran in my project over a time window?
  - id: receive_otlp_traces_projects__project_id__traces_v2_post
    intent: Send OpenTelemetry traces to a project
    question: How do I send OpenTelemetry traces from my collector to a project?
  - id: get_trace_by_id_projects__project_id__traces_v2__trace_id__get
    intent: Get one trace by ID
    question: What happened in a specific trace?
  phrasing_ops: 3
  slug: aleph-alpha-application-traces-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Endpoints for handling execution instances of benchmarks. These provides an overview of all evaluation steps during execution (run, evaluation, aggregation).
  name: Aleph Alpha Benchmark Executions API
  phrasing_intents:
  - id: create_benchmark_execution_projects__project_id__evaluation_benchmarks__benchmark_id__executions_post
    intent: Record a benchmark evaluation run
    question: How do I log the start and end times of a benchmark evaluation?
  - id: get_many_benchmark_executions_projects__project_id__evaluation_benchmarks__benchmark_id__executions_get
    intent: List benchmark executions
    question: Which runs of a benchmark evaluation have been recorded?
  - id: get_benchmark_execution_projects__project_id__evaluation_benchmarks__benchmark_id__executions__execution_id__get
    intent: Get a benchmark execution
    question: What statistics were recorded for one benchmark run?
  - id: delete_benchmark_execution_projects__project_id__evaluation_benchmarks__benchmark_id__executions__execution_id__delete
    intent: Delete a benchmark execution
    question: How do I remove an old benchmark run?
  phrasing_ops: 4
  slug: aleph-alpha-benchmark-executions-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Endpoints for handling benchmarks. A Benchmark provides a way to compare and evaluate the quality of your task results for a specific dataset.
  name: Aleph Alpha Benchmarks API
  phrasing_intents:
  - id: create_benchmark_projects__project_id__evaluation_benchmarks_post
    intent: Create an evaluation benchmark
    question: How do I set up a benchmark to score my task results against a dataset?
  - id: get_many_benchmarks_projects__project_id__evaluation_benchmarks_get
    intent: List evaluation benchmarks in a project
    question: Which evaluation benchmarks exist in my project?
  - id: get_benchmark_projects__project_id__evaluation_benchmarks__benchmark_id__get
    intent: Get an evaluation benchmark
    question: What evaluation logic and aggregation does a specific benchmark use?
  - id: delete_benchmark_projects__project_id__evaluation_benchmarks__benchmark_id__delete
    intent: Delete an evaluation benchmark
    question: How do I remove a benchmark I no longer use?
  - id: patch_benchmark_projects__project_id__evaluation_benchmarks__benchmark_id__patch
    intent: Update an evaluation benchmark
    question: Can I rename an existing benchmark?
  phrasing_ops: 5
  slug: aleph-alpha-benchmarks-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: The cluster API from Aleph Alpha — 4 operation(s) for cluster.
  name: Aleph Alpha Cluster API
  phrasing_intents:
  - id: getClusterGpus
    intent: List available GPU resources
    question: Which GPU resources are available in the cluster?
  - id: getClusterNodes
    intent: List cluster nodes
    question: What nodes make up the cluster?
  - id: getClusterNodesTaints
    intent: List taints on cluster nodes
    question: Which taints are set on the cluster's nodes?
  - id: getClusterNodesByNodeName
    intent: Get a cluster node by name
    question: What is the status of a specific node in the cluster?
  phrasing_ops: 4
  slug: aleph-alpha-cluster-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Management of document collections
  name: Aleph Alpha Collection API
  phrasing_intents:
  - id: getCollectionsByNamespace
    intent: List document collections in a namespace
    question: Which document collections exist in my namespace?
  - id: putCollectionsByNamespaceByCollection
    intent: Create a document collection
    question: How do I create a new collection to store documents?
  - id: deleteCollectionsByNamespaceByCollection
    intent: Delete a document collection
    question: Can I delete a collection I no longer need?
  - id: getCollectionsByNamespaceByCollectionProgress
    intent: Count documents waiting to be embedded in a collection
    question: How many documents in my collection still need to be embedded?
  - id: getCollectionsByNamespaceByCollectionTransitioning
    intent: Count documents in a collection not in their target state
    question: How many documents in my collection are still transitioning to their target state?
  phrasing_ops: 5
  slug: aleph-alpha-collection-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Available connectors for the Data Platform to ingest data from external sources.
  name: Aleph Alpha Connectors API
  phrasing_intents:
  - id: getConnectors
    intent: List data connectors
    question: Which data connectors are set up in my Pharia Data Platform?
  - id: postConnectors
    intent: Create a data connector
    question: How do I set up a connector to pull data from a source into a stage?
  - id: getConnectorsByConnectorID
    intent: Get a data connector
    question: What source and destination does a specific connector use?
  - id: patchConnectorsByConnectorID
    intent: Update a data connector
    question: How do I turn a connector on or off for sync?
  - id: getConnectorsByConnectorIDFiles
    intent: List files a connector fetched
    question: Which files has a connector fetched so far?
  - id: getConnectorsByConnectorIDRuns
    intent: List runs of a connector
    question: Did my connector runs succeed or fail?
  phrasing_ops: 6
  slug: aleph-alpha-connectors-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Create, retrieve, update, delete, and list conversations.
  name: Aleph Alpha Conversations API
  phrasing_intents:
  - id: create_conversation_endpoint_v1_conversations_post
    intent: Start a new conversation
    question: How do I start a new conversation?
  - id: list_conversations_endpoint_v1_conversations_get
    intent: List my conversations
    question: How do I see all my conversations?
  - id: get_conversation_endpoint_v1_conversations__conversation_id__get
    intent: Get a conversation
    question: How do I read one conversation?
  - id: update_conversation_endpoint_v1_conversations__conversation_id__post
    intent: Update a conversation's metadata
    question: How do I rename a conversation?
  - id: delete_conversation_endpoint_v1_conversations__conversation_id__delete
    intent: Delete a conversation
    question: How do I delete a conversation?
  - id: recover_conversation_endpoint_v1_conversations__conversation_id__patch
    intent: Recover a deleted conversation
    question: How do I restore a conversation I deleted?
  - id: list_conversation_responses_endpoint_v1_conversations__conversation_id__responses_get
    intent: List a conversation's responses
    question: How do I see every response in a conversation?
  phrasing_ops: 7
  slug: aleph-alpha-conversations-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Represents the primary data abstraction within the data platform, serving as a structured collection of data points. Datasets can be either manually uploaded or generated through data transformations,
  name: Aleph Alpha Datasets API
  phrasing_intents:
  - id: getRepositoriesByRepositoryIDDatasets
    intent: List datasets in a repository
    question: Which datasets are stored in one of my repositories?
  - id: postRepositoriesByRepositoryIDDatasets
    intent: Create a dataset in a repository
    question: How do I upload a new dataset into a repository?
  - id: getRepositoriesByRepositoryIDDatasetsByDatasetID
    intent: Get a dataset by ID
    question: What metadata and labels does a specific dataset have?
  - id: deleteRepositoriesByRepositoryIDDatasetsByDatasetID
    intent: Delete a dataset from a repository
    question: How do I permanently remove a dataset from a repository?
  - id: patchRepositoriesByRepositoryIDDatasetsByDatasetID
    intent: Update a dataset's metadata
    question: Can I change the name or labels of an existing dataset?
  - id: getRepositoriesByRepositoryIDDatasetsByDatasetIDDatapoints
    intent: Stream a dataset's data points
    question: Can I stream the data points of a dataset in real time?
  - id: putRepositoriesByRepositoryIDDatasetsByDatasetIDDatapoints
    intent: Replace a dataset's data points
    question: How do I replace the data points of an existing dataset?
  phrasing_ops: 7
  slug: aleph-alpha-datasets-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: A Document represents an individual item stored within a Search Store. Documents can contain content from various modalities, such as text, images, or pre-chunked data.
  name: Aleph Alpha Document API
  phrasing_intents:
  - id: getSearchStoresBySearchStoreIDDocuments
    intent: List documents in a search store
    question: Which documents are stored in a Pharia search store?
  - id: putSearchStoresBySearchStoreIDDocumentsByDocumentName
    intent: Upload or update a document in a search store
    question: How do I upload a document into a Pharia search store?
  - id: getSearchStoresBySearchStoreIDDocumentsByDocumentName
    intent: Get a document in a search store
    question: How do I fetch one document by name from a search store?
  - id: deleteSearchStoresBySearchStoreIDDocumentsByDocumentName
    intent: Delete a document from a search store
    question: How do I remove a document from a Pharia search store?
  - id: getSearchStoresBySearchStoreIDDocumentsByDocumentNameContent
    intent: Get a document's content in a search store
    question: How do I read the raw content of a document in a search store?
  - id: putSearchStoresBySearchStoreIDDocumentsByDocumentNameMetadata
    intent: Replace a document's metadata
    question: How do I overwrite the metadata of a document in a search store?
  - id: getSearchStoresBySearchStoreIDDocumentsByDocumentNameChunks
    intent: Get the chunks of a document in a search store
    question: How do I see how a document was split into chunks in a search store?
  - id: getCollectionsByNamespaceByCollectionDocs
    intent: List documents in a collection
    question: Which documents are in a collection under a namespace?
  phrasing_ops: 14
  slug: aleph-alpha-document-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: 'Endpoints for managing and tracking dataset download requests within the data platform. These endpoints allow users to initiate new downloads, retrieve details of specific download requests, and list '
  name: Aleph Alpha Downloads API
  phrasing_intents:
  - id: getRepositoriesByRepositoryIDDatasetsByDatasetIDDownloads
    intent: List downloads for a dataset
    question: Which downloads have been made of a particular dataset?
  - id: postRepositoriesByRepositoryIDDatasetsByDatasetIDDownloads
    intent: Request a download of a dataset
    question: How do I download a dataset from a repository?
  - id: getRepositoriesByRepositoryIDDatasetsByDatasetIDDownloadsByDownloadID
    intent: Get a download request
    question: What version and file location does a download request have?
  phrasing_ops: 3
  slug: aleph-alpha-downloads-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Endpoints for handling evaluation datasets, which are specific datasets to be used for evaluation in the Pharia Studio SDK.
  name: Aleph Alpha Evaluation Datasets API
  phrasing_intents:
  - id: get_many_datasets_projects__project_id__evaluation_datasets_get
    intent: List evaluation datasets
    question: Which evaluation datasets exist for my project?
  - id: create_dataset_projects__project_id__evaluation_datasets_post
    intent: Create an evaluation dataset
    question: How do I upload a JSONL file as an evaluation dataset?
  - id: get_dataset_projects__project_id__evaluation_datasets__dataset_id__get
    intent: Get an evaluation dataset
    question: What labels and metadata does an evaluation dataset have?
  - id: delete_dataset_projects__project_id__evaluation_datasets__dataset_id__delete
    intent: Delete an evaluation dataset
    question: How do I delete an evaluation dataset?
  - id: update_dataset_projects__project_id__evaluation_datasets__dataset_id__patch
    intent: Update an evaluation dataset
    question: Can I change the labels on an existing evaluation dataset?
  - id: get_dataset_datapoints_projects__project_id__evaluation_datasets__dataset_id__datapoints_get
    intent: List an evaluation dataset's datapoints
    question: What datapoints make up an evaluation dataset?
  - id: create_dataset_download_link_projects__project_id__evaluation_datasets__dataset_id__downloads_post
    intent: Create a download link for an evaluation dataset
    question: How do I get a download link for an evaluation dataset?
  phrasing_ops: 7
  slug: aleph-alpha-evaluation-datasets-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Endpoints for handling Events. Events capture detailed information about specific occurrences within a Span. This includes logs, exceptions, and other relevant data points that provide a granular view
  name: Aleph Alpha Events API
  phrasing_intents:
  - id: create_span_event_projects__project_id__traces__trace_id__spans__span_id__events_post
    intent: Add an event to a span
    question: How do I record a log or exception inside a span?
  - id: get_many_events_projects__project_id__traces__trace_id__spans__span_id__events_get
    intent: List events in a span
    question: What log events happened inside a trace span?
  - id: get_event_projects__project_id__traces__trace_id__spans__span_id__events__event_id__get
    intent: Get one event in a span
    question: What exactly did a specific span event say?
  phrasing_ops: 3
  slug: aleph-alpha-events-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Management of search filter indexes
  name: Aleph Alpha Filter Index API
  phrasing_intents:
  - id: getFilterIndexesByNamespace
    intent: List filter index configurations in a namespace
    question: Which filter index configurations exist in my namespace?
  - id: getFilterIndexesByNamespaceByFilterIndex
    intent: Get a namespace-wide filter index configuration
    question: What field does a specific filter index in my namespace filter on?
  - id: putFilterIndexesByNamespaceByFilterIndex
    intent: Define a namespace-wide filter index
    question: How do I make a namespace-wide filter index filter on a metadata field?
  - id: deleteFilterIndexesByNamespaceByFilterIndex
    intent: Delete a namespace-wide filter index configuration
    question: Can I delete a filter index configuration from a namespace?
  - id: getCollectionsByNamespaceByCollectionIndexesByIndexFilterIndexes
    intent: List filter indexes assigned to an index
    question: Which filter indexes are assigned to a search index?
  - id: putCollectionsByNamespaceByCollectionIndexesByIndexFilterIndexesByFilterIndex
    intent: Assign a filter index to an index
    question: How do I let searches on an index filter on a metadata field?
  - id: deleteCollectionsByNamespaceByCollectionIndexesByIndexFilterIndexesByFilterIndex
    intent: Unassign a filter index from an index
    question: Can I stop searches on an index from filtering on a field?
  phrasing_ops: 7
  slug: aleph-alpha-filter-index-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Check content against guardrail policies.
  name: Aleph Alpha Guardrails API
  phrasing_intents:
  - id: post_check_endpoint_v1_check_post
    intent: Check generated content against guardrails
    question: How do I check a generated response against my guardrail policies?
  phrasing_ops: 1
  slug: aleph-alpha-guardrails-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Management of search indexes
  name: Aleph Alpha Index API
  phrasing_intents:
  - id: getIndexesByNamespace
    intent: List index configurations in a namespace
    question: Which semantic search indexes are defined in my namespace?
  - id: getIndexesByNamespaceByIndex
    intent: Get a namespace-wide index configuration
    question: What chunk size and embedding type does a namespace-wide index use?
  - id: putIndexesByNamespaceByIndex
    intent: Define a namespace-wide index configuration
    question: How do I define a semantic index for a whole namespace?
  - id: deleteIndexesByNamespaceByIndex
    intent: Delete a namespace-wide index configuration
    question: Can I delete an index configuration that is still assigned to a collection?
  - id: getCollectionsByNamespaceByCollectionIndexes
    intent: List indexes assigned to a collection
    question: Which indexes are assigned to a particular collection?
  - id: putCollectionsByNamespaceByCollectionIndexesByIndex
    intent: Assign an index to a collection
    question: How do I make a collection searchable with a specific index?
  - id: deleteCollectionsByNamespaceByCollectionIndexesByIndex
    intent: Remove an index from a collection
    question: How do I stop a collection from using a particular index?
  - id: postCollectionsByNamespaceByCollectionIndexesByIndexSearch
    intent: Search a collection's index
    question: How do I find documents in a collection by a short query?
  phrasing_ops: 9
  slug: aleph-alpha-index-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Lineages represent the results of a benchmark execution. A single lineage represents an evaluation of a single example with a task and evaluation logic. They contain all task and evaluation logic inpu
  name: Aleph Alpha Lineages API
  phrasing_intents:
  - id: create_benchmark_lineages_projects__project_id__evaluation_benchmarks__benchmark_id__executions__execution_id__lineages_post
    intent: Record benchmark lineages for an execution
    question: How do I save the evaluation results of a benchmark execution?
  - id: get_many_benchmark_lineages_projects__project_id__evaluation_benchmarks__benchmark_id__executions__execution_id__lineages_get
    intent: List benchmark lineages for an execution
    question: How do I see every evaluation result from one benchmark execution?
  - id: get_benchmark_lineage_projects__project_id__evaluation_benchmarks__benchmark_id__executions__execution_id__lineages__lineage_id__get
    intent: Get one benchmark lineage
    question: How do I read a single benchmark evaluation result?
  phrasing_ops: 3
  slug: aleph-alpha-lineages-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: The models API from Aleph Alpha — 6 operation(s) for models.
  name: Aleph Alpha Models API
  phrasing_intents:
  - id: getModelTokenizer
    intent: Get a model's tokenizer
    question: Which tokenizer was used to train a particular model?
  - id: availableModels
    intent: List models (deprecated)
    question: Which models are currently available?
  - id: modelSettings
    intent: List models available to me
    question: Which models can I use with my API key?
  - id: get_all_model_cards_models_get
    intent: List model cards
    question: What model cards are available?
  - id: complete_models_complete_post
    intent: Stream a completion
    question: How do I send a streamed completion request to a model?
  - id: chat_completion_models_chat_completions_post
    intent: Chat with a model
    question: Can I send a chat completion request to a model?
  phrasing_ops: 6
  slug: aleph-alpha-models-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Management of namespaces
  name: Aleph Alpha Namespace API
  phrasing_intents:
  - id: getNamespaces
    intent: List document namespaces
    question: Which namespaces contain my document collections?
  - id: putNamespacesByNamespace
    intent: Create a document namespace
    question: How do I create a new namespace for my document collections?
  - id: deleteNamespacesByNamespace
    intent: Delete a document namespace
    question: Can I delete a namespace that still has collections in it?
  phrasing_ops: 3
  slug: aleph-alpha-namespace-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Health checks and operational endpoints.
  name: Aleph Alpha Operations API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check service health
    question: Is the service up and responding?
  - id: root__get
    intent: Get the root document
    question: What does the root endpoint return?
  phrasing_ops: 2
  slug: aleph-alpha-operations-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: The permissions API from Aleph Alpha — 1 operation(s) for permissions.
  name: Aleph Alpha Permissions API
  phrasing_intents:
  - id: postCheckPrivileges
    intent: Check which permissions a user holds
    question: Which of the permissions I request has been granted to my user?
  phrasing_ops: 1
  slug: aleph-alpha-permissions-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: A Project is an abstraction representing a group of running operations associated with the same task in the Studio. Endpoints under this tag allow you to create, update, delete, and retrieve projects.
  name: Aleph Alpha Projects API
  phrasing_intents:
  - id: create_project_projects_post
    intent: Create a project
    question: How do I create a new project in PhariaStudio?
  - id: get_many_projects_projects_get
    intent: List my projects
    question: Which projects do I have in PhariaStudio?
  - id: get_project_projects__project_id__get
    intent: Get a project
    question: How do I look up one project by its ID?
  - id: delete_project_projects__project_id__delete
    intent: Delete a project
    question: How do I delete a project I no longer need?
  - id: update_project_projects__project_id__patch
    intent: Update a project's details
    question: Can I rename an existing project?
  - id: get_project_userlist_workspaces__workspace_id__projects__project_id__userlist_get
    intent: List a project's users
    question: Who are the non-service users on a project?
  - id: update_project_userlist_workspaces__workspace_id__projects__project_id__userlist_patch
    intent: Add and remove users on a project
    question: How do I add a user to a project?
  phrasing_ops: 7
  slug: aleph-alpha-projects-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: A collection of data organized by a common type, modality, and schema, stored within datasets (lists of data points) in the repositories. To share datasets externally, they must first be exported as f
  name: Aleph Alpha Repositories API
  phrasing_intents:
  - id: getRepositories
    intent: List data repositories
    question: Which repositories hold my datasets?
  - id: postRepositories
    intent: Create a data repository
    question: How do I create a repository to store datasets?
  - id: getRepositoriesByRepositoryID
    intent: Get a repository's details
    question: What media type and modality does a repository have?
  - id: deleteRepositoriesByRepositoryID
    intent: Delete a repository
    question: What happens to datasets when I delete a repository?
  phrasing_ops: 4
  slug: aleph-alpha-repositories-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Create, retrieve, and delete responses. Supports streaming and multi-turn conversations via response chaining.
  name: Aleph Alpha Responses API
  phrasing_intents:
  - id: post_responses_endpoint_v1_responses_post
    intent: Start a stateful conversation
    question: How do I start a multi-turn conversation that remembers earlier turns?
  - id: get_responses_endpoint_v1_responses__response_id__get
    intent: Retrieve a stored response
    question: How do I fetch a stored stateful response?
  - id: delete_response_endpoint_v1_responses__response_id__delete
    intent: Delete a stored response
    question: How do I delete a stored stateful response?
  - id: update_response_endpoint_v1_responses__response_id__patch
    intent: Recover a deleted response
    question: Can I undo a deleted stateful response?
  phrasing_ops: 4
  slug: aleph-alpha-responses-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: A Search Store is a structured data repository optimized for indexing and retrieving searchable entities. It supports full-text search, metadata-based filtering, and relevance ranking. Each Search Sto
  name: Aleph Alpha Search Store API
  phrasing_intents:
  - id: postSearchStores
    intent: Create a search store
    question: How do I create a search store for semantic retrieval?
  - id: getSearchStores
    intent: List search stores
    question: Which search stores exist for semantic indexing?
  - id: getSearchStoresBySearchStoreID
    intent: Get a search store
    question: What are the details of one search store?
  - id: patchSearchStoresBySearchStoreID
    intent: Update a search store's metadata
    question: Can I change the metadata on an existing search store?
  - id: deleteSearchStoresBySearchStoreID
    intent: Delete a search store
    question: How do I delete a search store and all its documents?
  - id: getSearchStoresBySearchStoreIDTransitioning
    intent: Count documents being embedded
    question: How many documents in a search store are still being embedded?
  - id: postSearchStoresBySearchStoreIDSearch
    intent: Search a search store
    question: How do I perform a semantic search in a search store?
  phrasing_ops: 7
  slug: aleph-alpha-search-store-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Service health and status
  name: Aleph Alpha Service API
  phrasing_intents:
  - id: getRoot
    intent: Ping the Document Index
    question: Is the Document Index service up and responding?
  - id: getHealthLiveness
    intent: Check Document Index liveness
    question: Is the Document Index process running?
  - id: getHealthReadiness
    intent: Check Document Index readiness
    question: Is the Document Index ready to serve requests?
  phrasing_ops: 3
  slug: aleph-alpha-service-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Endpoints for managing Spans. A Span is a single unit of work within a Trace and represents an individual operation in the execution sequence. Spans help in breaking down the Trace into more manageabl
  name: Aleph Alpha Spans API
  phrasing_intents:
  - id: create_span_projects__project_id__traces__trace_id__spans_post
    intent: Add a span to a trace
    question: How do I add a span to a trace?
  - id: get_many_spans_projects__project_id__traces__trace_id__spans_get
    intent: List spans in a trace
    question: What operations make up a trace?
  - id: get_span_projects__project_id__traces__trace_id__spans__span_id__get
    intent: Get a span
    question: How do I fetch one span by its ID?
  phrasing_ops: 3
  slug: aleph-alpha-spans-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: 'Stages serve as the data platform''s entry point for data collection, where source files are securely stored, enabling subsequent transformations and dataset generation. Files can be uploaded directly '
  name: Aleph Alpha Stages API
  phrasing_intents:
  - id: getStages
    intent: List data stages
    question: Which stages exist in my data platform?
  - id: postStages
    intent: Create a data stage
    question: How do I create a stage to store source files for processing?
  - id: getStagesByStageID
    intent: Get a stage's details
    question: What name and dates does a given stage have?
  - id: deleteStagesByStageID
    intent: Delete a stage
    question: How do I permanently delete a stage and its data?
  - id: patchStagesByStageID
    intent: Update a stage's configuration
    question: Can I change a stage's triggers or access policy?
  - id: getStagesByStageIDRuns
    intent: List runs for a stage
    question: What runs have been executed on a stage?
  - id: getStagesByStageIDRunsEvents
    intent: Stream live run updates for a stage
    question: Can I watch a stage's runs update in real time?
  - id: getStagesByStageIDFiles
    intent: List files in a stage
    question: Which files are stored in a stage?
  phrasing_ops: 13
  slug: aleph-alpha-stages-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: The steering API from Aleph Alpha — 1 operation(s) for steering.
  name: Aleph Alpha Steering API
  phrasing_intents:
  - id: create_steering_concept
    intent: Create a steering concept
    question: How do I steer a model's answers with positive and negative examples?
  phrasing_ops: 1
  slug: aleph-alpha-steering-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Requests for different types of tasks you can request with our models.
  name: Aleph Alpha Tasks API
  phrasing_intents:
  - id: complete
    intent: Complete a text prompt with a model
    question: How do I get a model to finish a sentence or write a story for me?
  - id: completeJson
    intent: Get a JSON completion from a model
    question: Can the model return a completion that is guaranteed to be valid JSON?
  - id: chatCompletions
    intent: Chat with a model
    question: How do I send a chat conversation to a model and get replies?
  - id: embeddings
    intent: Create vector embeddings for text
    question: How do I turn a piece of text into vector embeddings for semantic search?
  - id: semanticEmbed
    intent: Embed a prompt with a semantic method
    question: How do I embed a single prompt using a semantic embedding method?
  - id: batchSemanticEmbed
    intent: Embed many prompts with a semantic method
    question: Can I embed a whole list of prompts at once with a semantic method?
  - id: instructableEmbed
    intent: Embed text with an instruction
    question: Can I embed text while steering the embedding with an instruction?
  - id: embed
    intent: Embed text with the deprecated endpoint
    question: Is the older embed endpoint still available for getting token embeddings?
  phrasing_ops: 16
  slug: aleph-alpha-tasks-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Manage tokens associated with your user account for API access.
  name: Aleph Alpha Tokens API
  phrasing_intents:
  - id: tokens
    intent: List my API tokens
    question: Which API tokens have I issued?
  - id: newToken
    intent: Create a new API token
    question: How do I get a new API token to authenticate against the API?
  - id: deleteToken
    intent: Delete an API token
    question: How do I revoke an API token I no longer use?
  phrasing_ops: 3
  slug: aleph-alpha-tokens-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Trace management endpoints. A Trace provides a mechanism similar to OpenTelemetry for tracking the execution flow of a task. It allows you to monitor and analyze the sequence of operations, their timi
  name: Aleph Alpha Traces API
  phrasing_intents:
  - id: create_trace_projects__project_id__traces_post
    intent: Start a trace for a project
    question: How do I begin tracing the execution of a task in a project?
  - id: get_many_traces_projects__project_id__traces_get
    intent: List traces in a project
    question: How do I see all the traces recorded in a project?
  - id: get_trace_projects__project_id__traces__trace_id__get
    intent: Get a trace
    question: How do I fetch one trace by its id?
  phrasing_ops: 3
  slug: aleph-alpha-traces-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: Available transformations can be applied to an input data object of type A to produce an output data object of type B. The output data object will consist of a sequence of items, each of which will co
  name: Aleph Alpha Transformations API
  phrasing_intents:
  - id: getTransformations
    intent: List data transformations
    question: Which data transformations are available in the platform?
  - id: getTransformationsByTransformationID
    intent: Get a transformation's details
    question: What input type and output schema does a transformation expect?
  - id: postTransformationsByTransformationIDRuns
    intent: Run a transformation on input data
    question: How do I apply a transformation to a file?
  - id: getTransformationsByTransformationIDRuns
    intent: List runs of a transformation
    question: What runs have been created for a transformation?
  - id: getTransformationsByTransformationIDRunsEvents
    intent: Stream a transformation's run updates
    question: Can I watch a transformation's runs update in real time?
  - id: getTransformationsByTransformationIDRunsByRunID
    intent: Get a transformation run's details
    question: How do I check the status of one transformation run?
  - id: postTransformationsByTransformationIDRunsBatch
    intent: Run a transformation in batch
    question: Can I kick off many runs of the same transformation at once?
  phrasing_ops: 7
  slug: aleph-alpha-transformations-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: The users API from Aleph Alpha — 2 operation(s) for users.
  name: Aleph Alpha Users API
  phrasing_intents:
  - id: postUsersLogin
    intent: Generate an API token from email and password
    question: How do I get an API token for my account with email and password?
  - id: getUsersMe
    intent: Get my own user settings
    question: What are my own user settings?
  phrasing_ops: 2
  slug: aleph-alpha-users-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: The v1/models API from Aleph Alpha — 4 operation(s) for v1/models.
  name: Aleph Alpha V1/models API
  phrasing_intents:
  - id: getV1FoundationModels
    intent: List foundation models
    question: Which base foundation models are available for deployment?
  - id: getV1InferenceRuntimes
    intent: List inference runtimes
    question: Which inference runtimes support my model deployment?
  - id: getV1Models
    intent: List deployed models
    question: Which models have I deployed?
  - id: postV1Models
    intent: Deploy a new model
    question: How do I deploy a custom model to PhariaAI?
  - id: getV1ModelsByModelID
    intent: Get a deployed model
    question: What configuration does one of my deployed models have?
  - id: putV1ModelsByModelID
    intent: Update a deployed model
    question: Can I change the inference runtime of a model I already deployed?
  - id: deleteV1ModelsByModelID
    intent: Delete a deployed model
    question: How do I remove a model I no longer need?
  phrasing_ops: 7
  slug: aleph-alpha-v1-models-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: A Workspace is a shared environment where users can collaborate on projects. Workspaces help in organizing and managing projects in large organizations efficiently.
  name: Aleph Alpha Workspaces API
  phrasing_intents:
  - id: get_workspace_userlist_with_groups_workspaces__workspace_id__userlist_get
    intent: List users in a workspace
    question: Who are the members of a workspace?
  phrasing_ops: 1
  slug: aleph-alpha-workspaces-api
- baseURL: https://api.aleph-alpha.com
  baseurl_source: declared
  description: '**Usecases (Applications)** Usecases are full-stack end to end AI applications.'
  name: Aleph Alpha Use Cases API
  phrasing_intents:
  - id: getUsecases
    intent: List use cases
    question: Which use cases have I created?
  - id: postUsecases
    intent: Create a use case
    question: How do I create a new use case?
  - id: getUsecasesByUsecaseID
    intent: Get a use case
    question: What are the details of one use case?
  - id: putUsecasesByUsecaseID
    intent: Replace a use case
    question: How do I overwrite a use case's name and description?
  - id: deleteUsecasesByUsecaseID
    intent: Delete a use case
    question: Can I delete a use case that is still active?
  - id: patchUsecasesByUsecaseID
    intent: Update a use case
    question: How do I change just the description of a use case?
  - id: getUsecasesByUsecaseIDDeployments
    intent: List a use case's deployments
    question: Which deployments exist for a use case?
  - id: postUsecasesByUsecaseIDDeployments
    intent: Deploy a use case
    question: How do I deploy a use case to PhariaOS?
  phrasing_ops: 10
  slug: aleph-alpha-use-cases-api
artifact_total: 84
collections:
- collection_type: open
  name: Aleph Alpha API description API
  slug: open-aleph-alpha-api-description-api
- collection_type: open
  name: PhariaStudio Application Traces API
  slug: open-aleph-alpha-application-traces-api
- collection_type: open
  name: PhariaStudio Benchmark Executions API
  slug: open-aleph-alpha-benchmark-executions-api
- collection_type: open
  name: PhariaStudio Benchmarks API
  slug: open-aleph-alpha-benchmarks-api
- collection_type: open
  name: PhariaOS Manager Cluster API
  slug: open-aleph-alpha-cluster-api
- collection_type: open
  name: Aleph Alpha Document Index Collection API
  slug: open-aleph-alpha-collection-api
- collection_type: open
  name: PhariaData Connectors API
  slug: open-aleph-alpha-connectors-api
- collection_type: open
  name: Stateful Responses Conversations API
  slug: open-aleph-alpha-conversations-api
- collection_type: open
  name: PhariaData Datasets API
  slug: open-aleph-alpha-datasets-api
- collection_type: open
  name: Aleph Alpha Document API
  slug: open-aleph-alpha-document-api
- collection_type: open
  name: PhariaData Downloads API
  slug: open-aleph-alpha-downloads-api
- collection_type: open
  name: PhariaStudio Evaluation Datasets API
  slug: open-aleph-alpha-evaluation-datasets-api
- collection_type: open
  name: PhariaStudio Events API
  slug: open-aleph-alpha-events-api
- collection_type: open
  name: Aleph Alpha Document Index Filter Index API
  slug: open-aleph-alpha-filter-index-api
- collection_type: open
  name: Stateful Responses Guardrails API
  slug: open-aleph-alpha-guardrails-api
- collection_type: open
  name: Aleph Alpha Document Index API
  slug: open-aleph-alpha-index-api
- collection_type: open
  name: PhariaStudio Lineages API
  slug: open-aleph-alpha-lineages-api
- collection_type: open
  name: Aleph Alpha Models API
  slug: open-aleph-alpha-models-api
- collection_type: open
  name: Aleph Alpha Document Index Namespace API
  slug: open-aleph-alpha-namespace-api
- collection_type: open
  name: Stateful Responses Operations API
  slug: open-aleph-alpha-operations-api
- collection_type: open
  name: Aleph Alpha Permissions API
  slug: open-aleph-alpha-permissions-api
- collection_type: open
  name: PhariaStudio Projects API
  slug: open-aleph-alpha-projects-api
- collection_type: open
  name: PhariaData Repositories API
  slug: open-aleph-alpha-repositories-api
- collection_type: open
  name: Stateful Responses API
  slug: open-aleph-alpha-responses-api
- collection_type: open
  name: PhariaData Search Store API
  slug: open-aleph-alpha-search-store-api
- collection_type: open
  name: Aleph Alpha Document Index Service API
  slug: open-aleph-alpha-service-api
- collection_type: open
  name: PhariaStudio Spans API
  slug: open-aleph-alpha-spans-api
- collection_type: open
  name: PhariaData Stages API
  slug: open-aleph-alpha-stages-api
- collection_type: open
  name: Aleph Alpha Steering API
  slug: open-aleph-alpha-steering-api
- collection_type: open
  name: Aleph Alpha Tasks API
  slug: open-aleph-alpha-tasks-api
- collection_type: open
  name: Aleph Alpha Tokens API
  slug: open-aleph-alpha-tokens-api
- collection_type: open
  name: PhariaStudio Traces API
  slug: open-aleph-alpha-traces-api
- collection_type: open
  name: PhariaData Transformations API
  slug: open-aleph-alpha-transformations-api
- collection_type: open
  name: PhariaOS Manager Usecases API
  slug: open-aleph-alpha-usecases-api
- collection_type: open
  name: Aleph Alpha Users API
  slug: open-aleph-alpha-users-api
- collection_type: open
  name: PhariaOS Manager V1/models API
  slug: open-aleph-alpha-v1-models-api
- collection_type: open
  name: PhariaStudio Workspaces API
  slug: open-aleph-alpha-workspaces-api
common:
- group: other
  href: https://artifacts.apis.io/aleph-alpha/capabilities/aleph-alpha-capability-edges.yml
  title: Aleph Alpha Business Capability Map
  type: CapabilityMap
  url: capabilities/aleph-alpha-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aleph-alpha/agentic-access/aleph-alpha-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aleph-alpha-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aleph-alpha/security/aleph-alpha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aleph-alpha-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aleph-alpha/authentication/aleph-alpha-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aleph-alpha-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://aleph-alpha.com/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.aleph-alpha.com/phariaai-dev-guide/latest/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aleph-alpha.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aleph-alpha.com/phariaai-dev-guide/latest/pharia-openapi/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aleph-alpha.com/phariaai-dev-guide/latest/phariaai-applications/quick-start-custom-apps.html
- group: auth
  title: ''
  type: Authentication
  url: https://docs.aleph-alpha.com/phariaai-dev-guide/latest/get-token.html
- group: operate
  title: ''
  type: Support
  url: https://supportportal.aleph-alpha.com/
- group: company
  title: ''
  type: Blog
  url: https://aleph-alpha.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Aleph-Alpha
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.aleph-alpha.com/phariaai-home/latest/release-notes/index.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aleph-alpha.com/data-privacy/
- group: other
  title: ''
  type: Imprint
  url: https://aleph-alpha.com/imprint/
- group: other
  title: ''
  type: Research
  url: https://aleph-alpha.com/research/
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/Aleph-Alpha
- group: build
  href: https://artifacts.apis.io/aleph-alpha/packages/aleph-alpha-packages.yml
  title: ''
  type: Packages
  url: packages/aleph-alpha-packages.yml
- group: build
  href: https://artifacts.apis.io/aleph-alpha/packages/aleph-alpha-packages.yml
  title: ''
  type: SDKs
  url: packages/aleph-alpha-packages.yml
- group: build
  href: https://artifacts.apis.io/aleph-alpha/cli/aleph-alpha-cli.yml
  title: ''
  type: CLI
  url: cli/aleph-alpha-cli.yml
- group: design
  href: https://artifacts.apis.io/aleph-alpha/components/aleph-alpha-components.yml
  title: ''
  type: Components
  url: components/aleph-alpha-components.yml
- group: agent
  href: https://artifacts.apis.io/aleph-alpha/mcp/aleph-alpha-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aleph-alpha-mcp.yml
- group: build
  href: https://artifacts.apis.io/aleph-alpha/mcp/aleph-alpha-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aleph-alpha-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aleph-alpha/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/aleph-alpha/llms/aleph-alpha-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aleph-alpha-llms.txt
- group: design
  href: https://artifacts.apis.io/aleph-alpha/conventions/aleph-alpha-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aleph-alpha-conventions.yml
- group: design
  href: https://artifacts.apis.io/aleph-alpha/errors/aleph-alpha-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aleph-alpha-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aleph-alpha/lifecycle/aleph-alpha-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aleph-alpha-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aleph-alpha.com/phariaai-home/latest/release-notes/index.html
- group: operate
  href: https://artifacts.apis.io/aleph-alpha/changelog/aleph-alpha-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aleph-alpha-changelog.yml
- group: design
  href: https://artifacts.apis.io/aleph-alpha/conformance/aleph-alpha-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aleph-alpha-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.dqsglobal.com/en/customer-database/aleph-alpha-gmbh
- group: auth
  href: https://artifacts.apis.io/aleph-alpha/security/aleph-alpha-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aleph-alpha-trust-center.yml
- group: design
  href: https://artifacts.apis.io/aleph-alpha/data-model/aleph-alpha-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aleph-alpha-data-model.yml
- group: agent
  href: https://artifacts.apis.io/aleph-alpha/well-known/aleph-alpha-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aleph-alpha-well-known.yml
- group: other
  href: https://artifacts.apis.io/aleph-alpha/overlays/aleph-alpha-pharia-inference-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aleph-alpha-pharia-inference-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aleph-alpha/overlays/aleph-alpha-responses-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aleph-alpha-responses-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aleph-alpha/overlays/aleph-alpha-pharia-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aleph-alpha-pharia-data-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aleph-alpha/overlays/aleph-alpha-pharia-search-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aleph-alpha-pharia-search-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aleph-alpha/overlays/aleph-alpha-pharia-studio-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aleph-alpha-pharia-studio-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aleph-alpha/overlays/aleph-alpha-pharia-os-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aleph-alpha-pharia-os-overlay.yaml
- group: start
  href: https://artifacts.apis.io/aleph-alpha/sandbox/aleph-alpha-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aleph-alpha-sandbox.yml
- group: other
  title: ''
  type: Playground
  url: https://docs.aleph-alpha.com/phariaai-dev-guide/latest/pharia-studio/playground.html
- group: operate
  title: ''
  type: Contact
  url: https://aleph-alpha.com/en/contact/
- group: other
  href: https://artifacts.apis.io/aleph-alpha/privacy/aleph-alpha-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aleph-alpha-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aleph-alpha/compliance/aleph-alpha-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aleph-alpha-compliance.yml
created: '2026-08-02'
description: Aleph Alpha is a Heidelberg, Germany based sovereign AI company building PhariaAI, an end-to-end, customizable AI suite for enterprises and governments that can be deployed on-premise or hosted. The stack combines leading open-source and proprietary large language models with Aleph Alpha's own Pharia-1-LLM model family and its research into transparency, explainability and domain-specific performance. PhariaAI is exposed through six documented HTTP APIs — PhariaInference (completion, chat, embeddings, tokenization), PhariaData (repositories, datasets, transformations), PhariaSearch / Document Index (semantic search over a knowledge base), PhariaStudio (projects, traces, evaluation, benchmarks), PhariaOS (cluster, use case and model lifecycle management) and a stateful, OpenAI-compatible Responses API with MCP tool calling — each published as an OpenAPI or Swagger definition on the Aleph Alpha documentation site. First-party SDKs ship for Python and Rust, alongside a CLI for
  publishing WebAssembly skills to the Pharia Kernel.
image: https://aleph-alpha.com/og-image.jpg
layout: provider
mcp_servers:
- description: Aleph Alpha ships Model Context Protocol support on both sides of the protocol. PhariaAssistant Chat has native MCP client support and BUNDLES several first-party MCP servers with the PhariaAI distrib
  name: Aleph Alpha MCP Server
  slug: aleph-alpha-mcp-yml
modified: '2026-08-02'
name: Aleph Alpha
nav: Providers
network: true
overview: 'Aleph Alpha publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including API description API, Application Traces API, Benchmark Executions API, and 34 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, LLM, and Generative AI.


  The Aleph Alpha catalog on APIs.io includes 1 Spectral governance ruleset.


  Aleph Alpha''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, changelog, and 40 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Aleph Alpha API Rules
  rule_count: 55
  severity_counts:
    error: 35
    hint: 0
    info: 5
    warn: 15
  slug: aleph-alpha-rules
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.75
      facet: regulatory
      mean: 13.3
      score: 18.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 48.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.42
  coverage:
    artifact_dirs: 34
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 57.9
    developer_ergonomics: 76.2
    discoverability: 70.0
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 49.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 16.2
      total: 37
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/aleph-alpha/aleph-alpha-2026-08-07T161154.png
security:
- kind: authentication
  name: Aleph Alpha Authentication
  slug: aleph-alpha-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Aleph Alpha Domain Security
  slug: aleph-alpha-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Aleph Alpha Trust Center
  slug: aleph-alpha-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: Generate text with the Aleph Alpha PhariaInference API
  slug: aleph-alpha-complete-and-chat
  url: https://artifacts.apis.io/aleph-alpha/skills/aleph-alpha-complete-and-chat.md
- name: Evaluate a PhariaAI application with PhariaStudio benchmarks and traces
  slug: aleph-alpha-evaluate-with-studio
  url: https://artifacts.apis.io/aleph-alpha/skills/aleph-alpha-evaluate-with-studio.md
- name: Build and query a semantic search index with the Aleph Alpha Document Index
  slug: aleph-alpha-semantic-search
  url: https://artifacts.apis.io/aleph-alpha/skills/aleph-alpha-semantic-search.md
- name: Run a multi-turn agent on the Aleph Alpha Responses API
  slug: aleph-alpha-stateful-responses-agent
  url: https://artifacts.apis.io/aleph-alpha/skills/aleph-alpha-stateful-responses-agent.md
slug: aleph-alpha
tags:
- Company
- Artificial Intelligence
- Machine Learning
- LLM
- Generative AI
- Sovereign AI
- Inference
- Embeddings
- Semantic Search
- Vector Search
- Agents
- MCP
- Germany
- Enterprise Software
- Government
website: https://aleph-alpha.com/en/
---
