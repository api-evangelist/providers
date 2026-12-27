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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 243
  human_in_the_loop: 5
  name: Antfly Agentic Access
  operation_count: 366
  slug: antfly-agentic-access
  summary_line: 366 operations · 243 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Ai API from Antfly — 24 operation(s) for ai.
  name: Antfly AI API
  phrasing_intents:
  - id: executeReadDocumentRemote
    intent: Read a document with a durable read task
    question: How do I read a document through a durable read task?
  - id: executeExtractDocumentRemote
    intent: Extract data from a document with a durable task
    question: How do I extract data from a document through a durable extract task?
  - id: prepareNativeKvCheckpoint
    intent: Prepare a native KV checkpoint for a model
    question: How do I prepare a native KV checkpoint for a model?
  - id: resumeNativeKvCheckpoint
    intent: Generate from a native KV checkpoint
    question: How do I resume generation from a native KV checkpoint?
  - id: generateEmbeddings
    intent: Create embeddings for text
    question: How do I create embeddings for a piece of text?
  - id: chunkText
    intent: Chunk text or media into segments
    question: How do I split a long document into chunks?
  - id: rerankDocuments
    intent: Rerank documents by relevance to a query
    question: How do I rerank a list of documents by relevance to a query?
  - id: generateContent
    intent: Generate text with a local LLM
    question: How do I generate text with a local Gemma 3 model?
  phrasing_ops: 25
  slug: antfly-ai-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: 'Monitor and manage your Antfly cluster''s health and status. ## Cluster Health The cluster health endpoint provides real-time status of all stores and shards: - **healthy**: All nodes and shards operat'
  name: Antfly Cluster Management API
  phrasing_intents:
  - id: getStatus
    intent: Check cluster health and runtime status
    question: Is my Antfly cluster up and running?
  - id: getCluster
    intent: Get the cluster's topology
    question: What is the cluster's data-node, range, replica and group topology?
  - id: listConnections
    intent: List configured external connections
    question: Which inference, web search and CDC connections are configured on this node?
  - id: invokeInferenceConnection
    intent: Invoke an inference operation through a connection
    question: How do I call an inference operation over a configured connection?
  - id: listSecrets
    intent: List secret names and their status
    question: Which secrets are configured and where are they stored?
  - id: putSecret
    intent: Store a secret in the writable secret store
    question: How do I store an API key as a secret?
  - id: deleteSecret
    intent: Delete a secret
    question: How do I remove a secret from the store?
  - id: backup
    intent: Backup tables to a storage location
    question: How do I back up all tables to a filesystem or S3 location?
  phrasing_ops: 16
  slug: antfly-cluster-management-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: 'Perform data operations including batch inserts/deletes, linear merge sync, backup/restore, and individual key lookups. ## Batch Operations Efficiently insert or delete multiple documents in a single '
  name: Antfly Data Operations API
  phrasing_intents:
  - id: multiBatchWrite
    intent: Run atomic multi-table inserts, deletes and transforms
    question: Can I insert records into several tables in one atomic transaction?
  - id: commitTransaction
    intent: Commit an OCC transaction in one request
    question: How do I commit a stateless OCC transaction using only read and write sets?
  - id: listTransactionSessions
    intent: List open transaction sessions
    question: Which transaction sessions are still open?
  - id: cleanupTransactionSessions
    intent: Clean up expired transaction sessions
    question: How do I clean up transaction sessions that expired long ago?
  - id: beginTransaction
    intent: Begin a transaction session
    question: How do I start a new transaction session?
  - id: getTransactionSession
    intent: Get a transaction session
    question: What is the status of a particular transaction session?
  - id: stageTransactionSession
    intent: Stage a transaction commit
    question: How do I stage the commit of a transaction session?
  - id: stageTransactionRead
    intent: Stage a read version for a transaction
    question: How do I record a document's version so a transaction can later validate it?
  phrasing_ops: 60
  slug: antfly-data-operations-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Documents API from Antfly — 12 operation(s) for documents.
  name: Antfly Documents API
  phrasing_intents:
  - id: createReadDocumentJob
    intent: Submit a durable read job
    question: How do I submit a document read job that survives my client disconnecting?
  - id: getReadDocumentJob
    intent: Check a document read job's status
    question: Has my submitted read job finished yet?
  - id: resultReadDocumentJob
    intent: Get a document read job's final result
    question: Where do I get the final output of a read job?
  - id: eventsReadDocumentJob
    intent: Stream committed events of a read job
    question: Can I stream the committed events of a read job?
  - id: resumeReadDocumentJob
    intent: Requeue an interrupted read job
    question: How do I requeue a read job that was interrupted?
  - id: cancelReadDocumentJob
    intent: Cancel a document read job
    question: How do I cancel a read job that is still running?
  - id: createExtractDocumentJob
    intent: Submit a durable extract job
    question: How do I submit a durable document extract job?
  - id: getExtractDocumentJob
    intent: Check a document extract job's status
    question: Has my submitted extract job finished?
  phrasing_ops: 12
  slug: antfly-documents-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: 'Create and manage indexes for full-text search, vector similarity search, and multimodal content. ## Index Types Antfly supports two primary index types: ### `full_text` - Full-Text Search Index BM25-'
  name: Antfly Index Management API
  phrasing_intents:
  - id: executeGraphMetricAction
    intent: Refresh, rebuild or pause a graph index metric
    question: How do I rebuild the materialized state of a graph index metric?
  - id: executeNamespaceTableGraphMetricAction
    intent: Refresh, rebuild or delete a graph index's metric
    question: Can I refresh a graph index metric without waiting for it to finish?
  - id: listArtifactEnrichments
    intent: List generated artifact enrichments on a table
    question: Which generated text enrichments are configured on my table?
  - id: putArtifactEnrichment
    intent: Register a generated artifact enrichment
    question: How do I generate a summary of every document in a table?
  - id: deleteArtifactEnrichment
    intent: Delete a generated artifact enrichment
    question: How do I remove a generated enrichment from a table?
  - id: listIndexes
    intent: List indexes on a table
    question: What indexes exist on my table?
  - id: retryIndex
    intent: Retry a failed index build
    question: How do I retry a failed relational index build?
  - id: repairIndex
    intent: Repair an index generation
    question: How do I repair an index that is ready but needs its derived records rebuilt?
  phrasing_ops: 17
  slug: antfly-index-management-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Inference API from Antfly — 1 operation(s) for inference.
  name: Antfly Inference API
  phrasing_intents:
  - id: decide
    intent: Answer named decision questions over text and images
    question: How do I get trained decisions on a batch of text and images?
  phrasing_ops: 1
  slug: antfly-inference-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: PostgreSQL-style installed extension lifecycle.
  name: Antfly Installed API
  phrasing_intents:
  - id: listInstalledExtensions
    intent: List installed extensions
    question: Which extensions are installed on my server?
  - id: installExtension
    intent: Install an extension package
    question: How do I install a new extension package?
  - id: getInstalledExtension
    intent: Get an installed extension
    question: What version and scope does one installed extension have?
  - id: updateInstalledExtension
    intent: Update an installed extension
    question: How do I upgrade an installed extension to a newer version?
  - id: dropInstalledExtension
    intent: Drop an installed extension
    question: How do I uninstall an extension and remove its state?
  - id: listInstalledExtensionObjects
    intent: List objects owned by an extension
    question: What objects does a given installed extension own?
  - id: enableInstalledExtension
    intent: Enable a disabled extension
    question: How do I turn a disabled extension back on?
  - id: disableInstalledExtension
    intent: Disable an extension without dropping state
    question: How do I pause an extension but keep its data?
  phrasing_ops: 9
  slug: antfly-installed-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: Evidence-backed temporal agent memory
  name: Antfly Memory API
  phrasing_intents:
  - id: createMemorySpace
    intent: Create a memory space
    question: How do I create a new memory space for my agents?
  - id: getMemorySpace
    intent: Get a memory space
    question: What are the details of a memory space?
  - id: configureMemorySpace
    intent: Configure a memory space
    question: How do I change the settings of a memory space?
  - id: stageMemoryEmbeddings
    intent: Stage embeddings for a memory space
    question: How do I load new embeddings into a memory space?
  - id: observeMemory
    intent: Record an observation in a memory space
    question: How do I log a new observation into a memory space?
  - id: storeMemoryAssertions
    intent: Store assertions in a memory space
    question: How do I save a batch of assertions into a memory space?
  - id: correctMemory
    intent: Correct a memory entity by revision
    question: How do I fix a memory entity that is outdated or wrong?
  - id: forgetMemory
    intent: Forget memories in a memory space
    question: How do I forget specific memories from a memory space?
  phrasing_ops: 53
  slug: antfly-memory-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Ml API from Antfly — 3 operation(s) for ml.
  name: Antfly Ml API
  phrasing_intents:
  - id: listPredictors
    intent: List traditional ML predictors
    question: Which traditional ML models are available for tabular prediction?
  - id: predict
    intent: Run a traditional ML predictor
    question: How do I run a tree ensemble or linear model on a batch of feature vectors?
  - id: listGatewayPredictors
    intent: List predictor feature schemas
    question: What feature schema does each predictor expect?
  phrasing_ops: 3
  slug: antfly-ml-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Models API from Antfly — 2 operation(s) for models.
  name: Antfly Models API
  phrasing_intents:
  - id: listModelInstances
    intent: List loaded model instances
    question: Which model instances are loaded on the inference server?
  - id: loadModelInstance
    intent: Load a model instance for a task
    question: How do I load a model instance for a specific task?
  - id: unloadModelInstance
    intent: Unload a model instance
    question: How do I evict a model instance from the shared cache?
  phrasing_ops: 3
  slug: antfly-models-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: Signed installable artifacts known to Antfly.
  name: Antfly Packages API
  phrasing_intents:
  - id: listExtensionPackages
    intent: List available extension packages
    question: Which extension packages are available to install?
  - id: getExtensionPackage
    intent: Get an extension package's metadata
    question: What metadata is available for an extension package?
  - id: getExtensionPackageVersion
    intent: Get an immutable extension package version
    question: Can I read a specific version of an extension package?
  phrasing_ops: 3
  slug: antfly-packages-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: Operations related to permissions
  name: Antfly Permission API
  phrasing_intents:
  - id: getUserPermissions
    intent: List a user's permissions
    question: What permissions does a particular user have?
  - id: addPermissionToUser
    intent: Grant a permission to a user
    question: How do I give a user access to a table or inference route?
  - id: removePermissionFromUser
    intent: Revoke a permission from a user
    question: How do I take away a user's permission to a table?
  phrasing_ops: 3
  slug: antfly-permission-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The personal_connections API from Antfly — 5 operation(s) for personal_connections.
  name: Antfly Personal Connections API
  phrasing_intents:
  - id: authorizeChatGPT
    intent: Authorize a ChatGPT connection
    question: How do I connect my account to ChatGPT?
  - id: getChatGPTAttempt
    intent: Check a ChatGPT authorization attempt
    question: Did my ChatGPT authorization attempt succeed?
  - id: listChatGPTAccounts
    intent: List my ChatGPT accounts
    question: Which ChatGPT accounts are connected?
  - id: listChatGPTModels
    intent: List models available to a ChatGPT connection
    question: What models can I use through a connected ChatGPT account?
  - id: disconnectChatGPT
    intent: Disconnect a ChatGPT connection
    question: How do I unlink my account from ChatGPT?
  phrasing_ops: 5
  slug: antfly-personal-connections-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: 'Execute queries across tables using full-text search, vector similarity search, or hybrid approaches combining both with Reciprocal Rank Fusion (RRF). ## Query Types ### Full-Text Search Uses Antfly q'
  name: Antfly Query Operations API
  phrasing_intents:
  - id: globalQuery
    intent: Run a full-text or semantic query across tables
    question: How do I search across every Antfly table at once?
  - id: evaluate
    intent: Score generated answers against ground truth
    question: How do I measure how well an LLM answer matches the ground truth?
  - id: queryBuilderAgent
    intent: Turn a question into a structured query
    question: How do I turn a search question into a full-text query?
  - id: retrievalAgent
    intent: Retrieve documents with a reasoning agent
    question: How do I get an agent to clarify my ambiguous search before retrieving?
  - id: researchAgent
    intent: Run a bounded research run with a cited report
    question: How do I get a research agent to plan sub-questions and write a report?
  - id: startResearchJob
    intent: Start a durable research job
    question: How do I kick off a research run that survives server restarts?
  - id: getResearchJob
    intent: Get a durable research job
    question: What is the current state of a research job I started?
  - id: advanceResearchJob
    intent: Advance a durable research job
    question: How do I make a research job run more phases?
  phrasing_ops: 11
  slug: antfly-query-operations-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: Durable resolver identity correction, suppression, review and replay.
  name: Antfly Resolver Curation API
  slug: antfly-resolver-curation-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: Operations related to Casbin role and group membership
  name: Antfly Role API
  phrasing_intents:
  - id: listUserRoles
    intent: List a user's roles and groups
    question: Which roles and group memberships does a user have?
  - id: addRoleToUser
    intent: Add a role or group to a user
    question: How do I give a user a new role?
  - id: removeRoleFromUser
    intent: Remove a role or group from a user
    question: How do I take a role away from a user?
  - id: listAuthSubjects
    intent: List all auth subjects
    question: What unique subjects exist across users and policies?
  phrasing_ops: 4
  slug: antfly-role-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: Operations related to row-level security filters
  name: Antfly Row Filter API
  slug: antfly-rowfilter-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: 'Manage tables in your Antfly cluster. Tables store your documents and support multiple indexes. ## Schema Schemas define the structure and types of data in your tables using **JSON Schema** with custo'
  name: Antfly Table Management API
  slug: antfly-table-management-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: Operations related to users
  name: Antfly User API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the signed-in user
    question: Who am I logged in as?
  - id: listUsers
    intent: List all users
    question: Which users exist in the system?
  - id: createUser
    intent: Create a user
    question: How do I add a new user with a password?
  - id: getUserByName
    intent: Get a user by username
    question: How do I look up one user's details by username?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from the system?
  - id: updateUserPassword
    intent: Change a user's password
    question: How do I reset a user's password?
  phrasing_ops: 6
  slug: antfly-user-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: Operations related to API key management
  name: Antfly API Key API
  phrasing_intents:
  - id: listApiKeys
    intent: List a user's API keys
    question: Which API keys does a user own?
  - id: createApiKey
    intent: Create an API key for a user
    question: How do I generate a new API key for a user?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I revoke an API key?
  phrasing_ops: 3
  slug: antfly-api-key-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Chat Completions API from Antfly, for chat completions.
  name: Antfly Chat Completions API
  phrasing_intents:
  - id: post_chat_completions
    intent: Send a chat message to a model
    question: How do I send a chat message to a model and get a reply?
  phrasing_ops: 1
  slug: antfly-chat-completions-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Chunk API from Antfly, for chunk.
  name: Antfly Chunk API
  phrasing_intents:
  - id: post_chunk
    intent: Chunk text into digestible pieces
    question: How do I split long text into smaller chunks for processing?
  phrasing_ops: 1
  slug: antfly-chunk-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Db API from Antfly, for db.
  name: Antfly Db API
  phrasing_intents:
  - id: post_db_v1_query
    intent: Query the knowledge database
    question: How do I search the knowledge database for a term?
  - id: post_db_v1_tables_knowledge
    intent: Get knowledge table schema
    question: What columns does the knowledge table have?
  - id: post_db_v1_tables_knowledge_batch
    intent: Insert knowledge records in bulk
    question: How do I load many knowledge records into the database at once?
  phrasing_ops: 3
  slug: antfly-db-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Decisions API from Antfly, for decisions.
  name: Antfly Decisions API
  phrasing_intents:
  - id: post_decisions
    intent: Answer named decision questions
    question: How do I get answers to my named decision questions?
  phrasing_ops: 1
  slug: antfly-decisions-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Dictate API from Antfly, for dictate.
  name: Antfly Dictate API
  phrasing_intents:
  - id: post_dictate
    intent: Transcribe speech to clean text
    question: How do I turn a voice recording into clean written text?
  phrasing_ops: 1
  slug: antfly-dictate-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Embed API from Antfly, for embed.
  name: Antfly Embed API
  phrasing_intents:
  - id: post_embed
    intent: Generate an embedding for text
    question: How do I turn a search phrase into a vector embedding?
  phrasing_ops: 1
  slug: antfly-embed-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Extract API from Antfly, for extract.
  name: Antfly Extract API
  phrasing_intents:
  - id: post_extract
    intent: Extract entities and relations from text
    question: How do I pull out people, places and relations from a block of text?
  - id: post_extract_execute
    intent: Execute a durable document extraction task
    question: How do I run a long-lived document task over a duplex channel?
  phrasing_ops: 2
  slug: antfly-extract-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Generate API from Antfly, for generate.
  name: Antfly Generate API
  phrasing_intents:
  - id: post_generate
    intent: Generate text synchronously
    question: How do I get a model to write text right away from a prompt?
  - id: post_generate_batch
    intent: Generate text for a batch of requests
    question: Can I send several text generation requests in one batch?
  - id: post_generate_context_checkpoint
    intent: Save a portable native KV checkpoint
    question: How do I create a portable native KV checkpoint of a chat context?
  - id: post_generate_context_prepare
    intent: Inspect or prepare bounded chat context
    question: How do I check how many tokens a chat context will use before generating?
  - id: post_generate_context_resume
    intent: Generate from a portable native KV checkpoint
    question: Can I resume a generation from a portable native KV checkpoint?
  phrasing_ops: 5
  slug: antfly-generate-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Predict API from Antfly, for predict.
  name: Antfly Predict API
  phrasing_intents:
  - id: post_predict
    intent: Run a traditional ML predictor
    question: How do I score a batch of feature vectors with a traditional ML model?
  phrasing_ops: 1
  slug: antfly-predict-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Predictors API from Antfly, for predictors.
  name: Antfly Predictors API
  phrasing_intents:
  - id: get_predictors
    intent: List traditional ML predictors
    question: Which traditional machine learning predictors are available?
  phrasing_ops: 1
  slug: antfly-predictors-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Read API from Antfly, for read.
  name: Antfly Read API
  phrasing_intents:
  - id: post_read
    intent: Read a document over a duplex channel
    question: How do I read a document over the duplex persistence channel?
  - id: post_read_execute
    intent: Execute a durable document task over a duplex channel
    question: Can I run a durable document task over the duplex persistence channel?
  phrasing_ops: 2
  slug: antfly-read-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Rerank API from Antfly, for rerank.
  name: Antfly Rerank API
  phrasing_intents:
  - id: post_rerank
    intent: Rerank documents by relevance
    question: How do I rank a batch of documents by relevance to a query?
  phrasing_ops: 1
  slug: antfly-rerank-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Rewrite API from Antfly, for rewrite.
  name: Antfly Rewrite API
  phrasing_intents:
  - id: post_rewrite
    intent: Rewrite text with a Seq2Seq model
    question: Can I rephrase a paragraph with a Seq2Seq model?
  phrasing_ops: 1
  slug: antfly-rewrite-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Transcribe API from Antfly, for transcribe.
  name: Antfly Transcribe API
  phrasing_intents:
  - id: post_transcribe
    intent: Transcribe speech to text
    question: How do I turn an audio recording into text?
  phrasing_ops: 1
  slug: antfly-transcribe-api
- baseURL: https://api.antfly.io
  baseurl_source: declared
  description: The Transcription API from Antfly, for transcription.
  name: Antfly Transcription API
  phrasing_intents:
  - id: post_transcription_sessions
    intent: Open a streaming transcription session
    question: How do I start a streaming transcription session?
  - id: delete_transcription_sessions_sessionId
    intent: Delete a streaming transcription session
    question: How do I close and delete a streaming transcription session?
  - id: get_transcription_sessions_sessionId
    intent: Get a streaming transcription session
    question: What model and language is a transcription session using?
  - id: post_transcription_sessions_sessionId_audio
    intent: Append audio to a streaming session
    question: How do I send audio chunks to an ongoing transcription session?
  - id: get_transcription_sessions_sessionId_events
    intent: Subscribe to a session's transcript events
    question: How do I get live transcript events from a streaming session?
  - id: post_transcription_sessions_sessionId_stream
    intent: Stream raw audio into a session
    question: How do I stream raw audio into a transcription session and get events live?
  phrasing_ops: 6
  slug: antfly-transcription-api
artifact_total: 115
asyncapis:
- description: ''
  name: Antfly Webhooks
  slug: antfly-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/antfly/agentic-access/antfly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/antfly-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/antfly/plans/antfly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/antfly-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/antfly/rules/antfly-rules.yml
  title: ''
  type: Spectral
  url: rules/antfly-rules.yml
- group: design
  href: https://artifacts.apis.io/antfly/json-ld/antfly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/antfly-context.jsonld
- group: design
  href: https://artifacts.apis.io/antfly/vocabulary/antfly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/antfly-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/antfly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/antfly/asyncapi/antfly-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/antfly-webhooks.yml
- group: design
  href: https://artifacts.apis.io/antfly/data-model/antfly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/antfly-data-model.yml
- group: operate
  href: https://artifacts.apis.io/antfly/changelog/antfly-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/antfly-changelog.yml
- group: design
  href: https://artifacts.apis.io/antfly/conventions/antfly-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/antfly-conventions.yml
- group: design
  href: https://artifacts.apis.io/antfly/conventions/antfly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/antfly-conventions.yml
- group: design
  href: https://artifacts.apis.io/antfly/errors/antfly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/antfly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/antfly/conformance/antfly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/antfly-conformance.yml
- group: other
  href: https://artifacts.apis.io/antfly/hosts/antfly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/antfly-hosts.yml
- group: other
  href: https://artifacts.apis.io/antfly/vendors/antfly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/antfly-vendors.yml
- group: build
  href: https://artifacts.apis.io/antfly/packages/antfly-packages.yml
  title: ''
  type: SDKs
  url: packages/antfly-packages.yml
- group: build
  href: https://artifacts.apis.io/antfly/packages/antfly-packages.yml
  title: ''
  type: Packages
  url: packages/antfly-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://antfly.io/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://antfly.io/releases
- group: auth
  href: https://artifacts.apis.io/antfly/authentication/antfly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/antfly-authentication.yml
- group: auth
  href: https://artifacts.apis.io/antfly/security/antfly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/antfly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.antfly.io
- group: docs
  title: ''
  type: Documentation
  url: https://antfly.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://antfly.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://antfly.io/docs/guides/quickstart
- group: company
  title: ''
  type: Blog
  url: https://antfly.io/thoughts
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/antflydb/antfly
- group: commercial
  title: ''
  type: Pricing
  url: https://antfly.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://antfly.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://antfly.io/privacy
- group: commercial
  href: https://artifacts.apis.io/antfly/terms/antfly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/antfly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/antfly/privacy/antfly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/antfly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/antfly/eligibility/antfly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/antfly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/antfly/ai-preferences/antfly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/antfly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/antfly/data-license/antfly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/antfly-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/antflydb/antfly-skills
created: '2026-10-29'
description: Antfly provides a self‑learning retrieval engine for AI agents, enabling hybrid search over user‑owned data sources such as PostgreSQL, S3, and file systems. It offers built‑in vector embeddings, reranking, multimodal support (text, images, audio, video), and a knowledge graph, all running locally or in the Antfly Cloud. The platform is open‑source, free for self‑hosted use, and includes managed growth and enterprise plans with RBAC, SSO, autoscaling, and unlimited queries.
finops:
- has_sources: true
  method: derived
  name: Antfly Finops
  primary_unit: subscription
  service_category: ''
  slug: antfly-finops
  template: false
image: https://antfly.io/af-logo.svg
json_schemas:
- name: AuthSubject
  property_count: 2
  slug: antfly-auth-subject
- name: BatchRequest
  property_count: 4
  slug: antfly-batch-request
- name: ChatGPTAccounts
  property_count: 1
  slug: antfly-chat-gptaccounts
- name: ChatGPTAuthorize
  property_count: 1
  slug: antfly-chat-gptauthorize
- name: ChatGPTBegin
  property_count: 3
  slug: antfly-chat-gptbegin
- name: ChatGPTDisconnect
  property_count: 1
  slug: antfly-chat-gptdisconnect
- name: ChatGPTOutcome
  property_count: 3
  slug: antfly-chat-gptoutcome
- name: ClusterBackupRequest
  property_count: 5
  slug: antfly-cluster-backup-request
- name: ClusterRestoreRequest
  property_count: 5
  slug: antfly-cluster-restore-request
- name: ClusterStatus
  property_count: 9
  slug: antfly-cluster-status
- name: ClusterTopology
  property_count: 10
  slug: antfly-cluster-topology
- name: CreateIndexRequest
  property_count: 0
  slug: antfly-create-index-request
- name: CreateTableRequest
  property_count: 7
  slug: antfly-create-table-request
- name: CreatedIndex
  property_count: 0
  slug: antfly-created-index
- name: DecisionRequest
  property_count: 0
  slug: antfly-decision-request
- name: DocumentArtifactManifest
  property_count: 29
  slug: antfly-document-artifact-manifest
- name: DocumentArtifactReprocessJob
  property_count: 22
  slug: antfly-document-artifact-reprocess-job
- name: DropExtensionRequest
  property_count: 2
  slug: antfly-drop-extension-request
- name: DropExtensionResponse
  property_count: 2
  slug: antfly-drop-extension-response
- name: EnrichmentConfig
  property_count: 20
  slug: antfly-enrichment-config
- name: EntityConsumerProgressPage
  property_count: 6
  slug: antfly-entity-consumer-progress-page
- name: EntityCurationResult
  property_count: 8
  slug: antfly-entity-curation-result
- name: ExtensionMember
  property_count: 9
  slug: antfly-extension-member
- name: IndexMaintenanceRequest
  property_count: 3
  slug: antfly-index-maintenance-request
- name: IndexStatus
  property_count: 3
  slug: antfly-index-status
- name: InferenceDecideResponse
  property_count: 6
  slug: antfly-inference-decide-response
- name: InferenceDocumentJobRequest
  property_count: 2
  slug: antfly-inference-document-job-request
- name: InferenceDocumentJob
  property_count: 8
  slug: antfly-inference-document-job
- name: InferenceGenerateRequest
  property_count: 33
  slug: antfly-inference-generate-request
- name: InferenceModelInstanceList
  property_count: 2
  slug: antfly-inference-model-instance-list
- name: InferenceModelInstanceLoadRequest
  property_count: 2
  slug: antfly-inference-model-instance-load-request
- name: InferenceModelInstance
  property_count: 11
  slug: antfly-inference-model-instance
- name: InferenceModelInstanceUnloadResponse
  property_count: 1
  slug: antfly-inference-model-instance-unload-response
- name: InferencePredictRequest
  property_count: 2
  slug: antfly-inference-predict-request
- name: InferencePredictResponse
  property_count: 3
  slug: antfly-inference-predict-response
- name: InferencePredictorsResponse
  property_count: 3
  slug: antfly-inference-predictors-response
- name: InstallExtensionRequest
  property_count: 5
  slug: antfly-install-extension-request
- name: InstalledExtension
  property_count: 9
  slug: antfly-installed-extension
- name: MemoryInspection
  property_count: 2
  slug: antfly-memory-inspection
- name: MemoryRecallResult
  property_count: 13
  slug: antfly-memory-recall-result
- name: MemoryRecordPage
  property_count: 4
  slug: antfly-memory-record-page
- name: MemoryRecord
  property_count: 16
  slug: antfly-memory-record
- name: MemoryRelationshipProposal
  property_count: 15
  slug: antfly-memory-relationship-proposal
- name: PackageManifest
  property_count: 15
  slug: antfly-package-manifest
- name: Permission
  property_count: 4
  slug: antfly-permission
- name: PostAiV1ChatCompletionsRequest
  property_count: 33
  slug: antfly-post-ai-v1-chat-completions-request
- name: PostAiV1GenerateBatchRequest
  property_count: 2
  slug: antfly-post-ai-v1-generate-batch-request
- name: PostAiV1GenerateContextCheckpointRequest
  property_count: 33
  slug: antfly-post-ai-v1-generate-context-checkpoint-request
- name: PostAiV1GenerateContextPrepareRequest
  property_count: 10
  slug: antfly-post-ai-v1-generate-context-prepare-request
- name: PostAiV1GenerateRequest
  property_count: 33
  slug: antfly-post-ai-v1-generate-request
- name: PostGenerateContextCheckpointRequest
  property_count: 28
  slug: antfly-post-generate-context-checkpoint-request
- name: QueryBuilderRequest
  property_count: 14
  slug: antfly-query-builder-request
- name: QueryBuilderResult
  property_count: 17
  slug: antfly-query-builder-result
- name: RelationalRowQueryRequest
  property_count: 10
  slug: antfly-relational-row-query-request
- name: ResearchAgentRequest
  property_count: 17
  slug: antfly-research-agent-request
- name: ResolverMergeRequest
  property_count: 8
  slug: antfly-resolver-merge-request
- name: ResolverNamespaceRequest
  property_count: 8
  slug: antfly-resolver-namespace-request
- name: ResolverSummary
  property_count: 12
  slug: antfly-resolver-summary
- name: ResolverSuppressionRequest
  property_count: 8
  slug: antfly-resolver-suppression-request
- name: RestoreJob
  property_count: 17
  slug: antfly-restore-job
- name: RetrievalAgentRequest
  property_count: 19
  slug: antfly-retrieval-agent-request
- name: RetrievalAgentResult
  property_count: 24
  slug: antfly-retrieval-agent-result
- name: RoleAssignment
  property_count: 1
  slug: antfly-role-assignment
- name: RowFilterEntry
  property_count: 3
  slug: antfly-row-filter-entry
- name: SecretEntry
  property_count: 8
  slug: antfly-secret-entry
- name: StatefulQueryRequest
  property_count: 45
  slug: antfly-stateful-query-request
- name: SuccessMessage
  property_count: 1
  slug: antfly-success-message
- name: TableArtifactEnrichmentList
  property_count: 2
  slug: antfly-table-artifact-enrichment-list
- name: TableRepairJob
  property_count: 20
  slug: antfly-table-repair-job
- name: TableSchema
  property_count: 16
  slug: antfly-table-schema
- name: Table
  property_count: 9
  slug: antfly-table
- name: UpdateExtensionRequest
  property_count: 2
  slug: antfly-update-extension-request
jsonld:
- class_count: 120
  name: Antfly Context
  property_count: 325
  slug: antfly-context
layout: provider
modified: '2026-10-29'
name: Antfly
nav: Providers
network: true
overview: 'Antfly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including AI API, Cluster Management API, Data Operations API, and 32 more. Tagged areas include Artificial Intelligence, Search, Retrieval, Vectors, and Hybrid.


  The Antfly catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Antfly''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: Antfly Plans Pricing
  plan_count: 3
  slug: antfly-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Antfly API Rules
  rule_count: 13
  severity_counts:
    error: 6
    hint: 0
    info: 2
    warn: 5
  slug: antfly-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.56
  coverage:
    artifact_dirs: 38
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 48.7
    developer_ergonomics: 55.1
    discoverability: 67.9
    operational_transparency: 26.2
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 16
      marker_coverage: 43.2
      total: 37
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/antfly/antfly-2026-11-03T120854.png
security:
- kind: authentication
  name: Antfly Authentication
  slug: antfly-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Antfly Domain Security
  slug: antfly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: antfly
tags:
- Artificial Intelligence
- Search
- Retrieval
- Vectors
- Hybrid
website: https://www.antfly.io
---
