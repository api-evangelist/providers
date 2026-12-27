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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 255
  human_in_the_loop: 15
  name: H2O.ai Agentic Access
  operation_count: 429
  slug: h2o-ai-agentic-access
  summary_line: 429 operations · 255 acting · 15 human-in-the-loop
api_count: 2
apis:
- description: H2OGPTe MCP Server is H2O.ai's first-party Model Context Protocol server for Enterprise h2oGPTe. It runs locally over stdio and proxies traffic to the h2oGPTe REST API, generating one MCP tool per RES
  name: h2oGPTe MCP Server
  slug: h2o-ai-h2ogpte-mcp
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Admin Sessions API from H2O.ai — 3 operation(s) for admin sessions.
  name: H2O.ai Admin Sessions API
  phrasing_intents:
  - id: list_admin_sessions
    intent: List live admin sessions
    question: Which admin sessions are currently live?
  - id: get_admin_sessions_stats
    intent: Get live admin session counts
    question: How many admin sessions are live right now?
  - id: revoke_admin_session
    intent: Revoke an admin session
    question: How do I force a specific admin session to end?
  phrasing_ops: 3
  slug: h2o-ai-admin-sessions-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Agents API from H2O.ai — 30 operation(s) for agents.
  name: H2O.ai Agents API
  phrasing_intents:
  - id: get_all_agents
    intent: List built-in and custom agents
    question: Which built-in and custom agents are available to me?
  - id: list_agent_directory_stats
    intent: Get agent directory stats
    question: How many agent chat sessions have happened across the directory?
  - id: list_agent_tools
    intent: List agent tools on the system
    question: What tools are installed on the agent system?
  - id: list_agent_tool_preference
    intent: Get my agent tool preference
    question: Which tools does my agent prefer?
  - id: update_agent_tool_preference
    intent: Set my agent tool preference
    question: How do I change which tools my agent prefers?
  - id: delete_agent_tool_preference
    intent: Clear my agent tool preference
    question: Can I reset my agent's tool preference?
  - id: list_agent_keys
    intent: List my agent keys
    question: What agent keys have I created?
  - id: create_agent_key
    intent: Create an agent key
    question: How do I create a new agent key?
  phrasing_ops: 42
  slug: h2o-ai-agents-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The AI Assistants API from H2O.ai — 30 operation(s) for ai assistants.
  name: H2O.ai AI Assistants API
  phrasing_intents:
  - id: create_ai_assistant
    intent: Create an AI assistant
    question: How do I create a new AI assistant that wakes up on its own?
  - id: list_ai_assistants
    intent: List my AI assistants
    question: Which AI assistants have I created?
  - id: generate_assistant_spec
    intent: Generate assistant specs from a prompt
    question: Can I turn a natural language description into several AI assistant configurations?
  - id: get_ai_assistant
    intent: Get an AI assistant
    question: What LLM and system prompt does a specific assistant use?
  - id: update_ai_assistant
    intent: Update an AI assistant
    question: How do I change the system prompt of an existing assistant?
  - id: delete_ai_assistant
    intent: Delete an AI assistant
    question: How do I permanently remove an AI assistant?
  - id: pause_ai_assistant
    intent: Pause an AI assistant
    question: How do I stop an assistant from processing events without deleting it?
  - id: unpause_ai_assistant
    intent: Unpause an AI assistant
    question: How do I resume a paused assistant?
  phrasing_ops: 42
  slug: h2o-ai-ai-assistants-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The API Keys API from H2O.ai — 5 operation(s) for api keys.
  name: H2O.ai API Keys API
  phrasing_intents:
  - id: create_api_key_for_user
    intent: Create an API key for a user
    question: How do I give a specific user their own API key?
  - id: list_all_api_keys
    intent: List all API keys
    question: Which API keys exist across the whole h2oGPTe instance?
  - id: deactivate_api_key
    intent: Deactivate an API key
    question: How do I disable an API key without deleting it?
  - id: update_api_key_expiry
    intent: Set or remove an API key's expiry
    question: Can I extend the lifetime of an API key?
  - id: update_api_key_inactivity_interval
    intent: Set or remove an API key's inactivity limit
    question: Can I make an API key stop working if it's not used for a while?
  - id: delete_api_key
    intent: Delete an API key
    question: How do I permanently delete an API key?
  phrasing_ops: 6
  slug: h2o-ai-api-keys-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Chat API from H2O.ai — 29 operation(s) for chat.
  name: H2O.ai Chat API
  phrasing_intents:
  - id: create_chat_session
    intent: Start a chat session
    question: How do I start a new chat session?
  - id: list_chat_sessions
    intent: List my chat sessions
    question: Which chat sessions have I had?
  - id: get_chat_session_count
    intent: Count my chat sessions
    question: How many chat sessions have I created?
  - id: create_delete_chat_session_job
    intent: Delete several chat sessions
    question: Can I delete multiple chat sessions at once?
  - id: get_chat_session
    intent: Get a chat session
    question: Can I fetch one chat session by its ID?
  - id: delete_chat_session
    intent: Delete a chat session
    question: How do I delete a single chat session?
  - id: update_chat_session
    intent: Rename a chat session
    question: Can I rename an existing chat session?
  - id: insert_command_synth_pair
    intent: Add a slash-command response to chat history
    question: How do I add a slash-command's AI reply to chat history?
  phrasing_ops: 35
  slug: h2o-ai-chat-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Collections API from H2O.ai — 40 operation(s) for collections.
  name: H2O.ai Collections API
  phrasing_intents:
  - id: create_collection
    intent: Create a document collection
    question: How do I group related documents into one collection?
  - id: list_collections
    intent: List my personal document collections
    question: Which document collections have I created?
  - id: list_all_collections
    intent: List all collections across the workspace
    question: What collections exist across the whole workspace, including shared ones?
  - id: get_collection_count
    intent: Count my document collections
    question: How many collections do I have?
  - id: get_collection
    intent: Get a document collection
    question: What are the details of one collection?
  - id: delete_collection
    intent: Delete a document collection
    question: How do I permanently delete a collection?
  - id: update_collection
    intent: Rename or redescribe a collection
    question: Can I change the name or description of an existing collection?
  - id: get_collection_chunks
    intent: Get specific chunks from a collection
    question: How do I fetch particular chunks by their IDs?
  phrasing_ops: 56
  slug: h2o-ai-collections-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Configurations API from H2O.ai — 12 operation(s) for configurations.
  name: H2O.ai Configurations API
  phrasing_intents:
  - id: list_role_configurations
    intent: Get a role's configuration settings
    question: What configuration items are set for a given role?
  - id: set_role_configuration
    intent: Set a configuration item for a role
    question: How do I change a configuration value for a role?
  - id: delete_role_configurations
    intent: Delete configuration items for a role
    question: Can I remove several configuration items from a role at once?
  - id: list_global_configurations
    intent: Get the global configuration settings
    question: What global configuration values are set across the instance?
  - id: fetch_configuration_url
    intent: Fetch HTML from a URL for templates
    question: Can I pull HTML content from a remote URL to use as an email template?
  - id: set_global_configuration
    intent: Set a global configuration item
    question: How do I set a global configuration item that admins can change?
  - id: delete_global_configurations
    intent: Delete global configuration items
    question: Can I remove several global configuration items in one request?
  - id: list_current_user_configurations
    intent: Get my own configuration settings
    question: What configuration values are set for the user I am signed in as?
  phrasing_ops: 12
  slug: h2o-ai-configurations-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Document Ingestion API from H2O.ai — 21 operation(s) for document ingestion.
  name: H2O.ai Document Ingestion API
  phrasing_intents:
  - id: upload_file
    intent: Upload a file for ingestion
    question: How do I upload a file so it can be ingested later?
  - id: ingest_upload
    intent: Ingest an uploaded file into a collection
    question: How do I add an uploaded file to a collection?
  - id: create_ingest_upload_job
    intent: Queue an ingest job for an uploaded file
    question: Can I queue an ingest job for a file I already uploaded?
  - id: ingest_from_file_system
    intent: Ingest files from the local file system
    question: How do I add files from my local disk into a collection?
  - id: create_ingest_from_file_system_job
    intent: Queue a job to ingest files from the local file system
    question: Can I queue a background job to add local files to a collection?
  - id: ingest_from_plain_text
    intent: Ingest plain text into a collection
    question: How do I add plain text to a collection?
  - id: create_ingest_from_plain_text_job
    intent: Queue a job to ingest plain text
    question: Can I queue a background job to add plain text to a collection?
  - id: ingest_from_website
    intent: Crawl and ingest a website into a collection
    question: How do I crawl a website and add its pages to a collection?
  phrasing_ops: 21
  slug: h2o-ai-document-ingestion-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Documents API from H2O.ai — 20 operation(s) for documents.
  name: H2O.ai Documents API
  phrasing_intents:
  - id: list_documents
    intent: List documents in my account
    question: Which documents have I uploaded to h2oGPTe?
  - id: get_document_count
    intent: Count documents
    question: How many documents do I have access to?
  - id: get_document
    intent: Get a document by id
    question: How do I fetch one document by its id?
  - id: delete_document
    intent: Delete a document
    question: How do I delete one document?
  - id: update_document
    intent: Rename or re-URL a document
    question: Can I change the name or URI of an existing document?
  - id: list_document_chunks
    intent: List chunks of a document
    question: How do I get the chunks of a specific document?
  - id: create_process_document_job
    intent: Summarize a document
    question: How do I create a global or piecewise summary of a document?
  - id: create_delete_document_job
    intent: Delete several documents at once
    question: Can I delete multiple documents in one job?
  phrasing_ops: 23
  slug: h2o-ai-documents-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Extractors API from H2O.ai — 10 operation(s) for extractors.
  name: H2O.ai Extractors API
  phrasing_intents:
  - id: get_extractor_permissions
    intent: List users with access to an extractor
    question: Who currently has access to my extractor?
  - id: reset_and_share_extractor
    intent: Share an extractor with a new list of users
    question: How do I share an extractor with a fresh list of specific users?
  - id: unshare_extractor_for_all
    intent: Remove an extractor's sharing to everyone except the owner
    question: How do I stop sharing an extractor with every other user?
  - id: get_extractor_group_permissions
    intent: List groups with access to an extractor
    question: Which groups have access to my extractor?
  - id: reset_and_share_extractor_with_groups
    intent: Share an extractor with groups
    question: How do I share an AI extractor with a list of groups?
  - id: update_extractor_privacy
    intent: Make an extractor public or private
    question: How do I make an extractor public so anyone can use it?
  - id: share_extractor
    intent: Share an extractor with one user
    question: How do I share an extractor with a single user?
  - id: unshare_extractor
    intent: Remove an extractor from one user
    question: How do I stop sharing an extractor with one specific user?
  phrasing_ops: 17
  slug: h2o-ai-extractors-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Forums API from H2O.ai — 9 operation(s) for forums.
  name: H2O.ai Forums API
  phrasing_intents:
  - id: list_forum_permissions
    intent: List who has access to a forum
    question: Who has been given access to a particular forum?
  - id: create_forum
    intent: Create a forum
    question: How do I create a new forum for my team?
  - id: list_forums
    intent: List forums
    question: What forums exist on the platform?
  - id: get_forum
    intent: Get a forum
    question: What are the details of one forum?
  - id: update_forum
    intent: Update a forum
    question: Can I rename an existing forum?
  - id: delete_forum
    intent: Delete a forum
    question: How do I delete a forum?
  - id: share_forum
    intent: Share a forum with a user
    question: How do I give someone access to a forum?
  - id: unshare_forum
    intent: Remove a user's access to a forum
    question: How do I revoke someone's access to a forum?
  phrasing_ops: 16
  slug: h2o-ai-forums-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The GraphRAG API from H2O.ai — 4 operation(s) for graphrag.
  name: H2O.ai Graph RAG API
  phrasing_intents:
  - id: get_graph_config
    intent: Get the GraphRAG configuration
    question: Which LLM models can I use to build a knowledge graph?
  - id: build_collection_graph
    intent: Build a knowledge graph for a collection
    question: How do I extract entities and relationships from my documents into a knowledge graph?
  - id: get_collection_graph_status
    intent: Check a collection's graph build status
    question: Has the knowledge graph for my collection finished building?
  - id: delete_collection_graph
    intent: Delete a collection's knowledge graph
    question: How do I tear down the knowledge graph for a collection?
  phrasing_ops: 4
  slug: h2o-ai-graphrag-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Guardrails API from H2O.ai — 4 operation(s) for guardrails.
  name: H2O.ai Guardrails API
  phrasing_intents:
  - id: get_guardrail_violations_summary
    intent: Summarize guardrail violations
    question: How many guardrail violations have happened in the last 30 days?
  - id: get_guardrail_violations_dashboard
    intent: Get the guardrail violations dashboard
    question: Which violation types are trending up most over time?
  - id: list_guardrail_violations
    intent: List guardrail violations
    question: Which users have triggered guardrail violations on my collections?
  - id: get_effective_guardrails
    intent: Get effective guardrails settings
    question: Which guardrails are actually in effect for a chat session?
  phrasing_ops: 4
  slug: h2o-ai-guardrails-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Jobs API from H2O.ai — 6 operation(s) for jobs.
  name: H2O.ai Jobs API
  phrasing_intents:
  - id: list_jobs
    intent: List my jobs
    question: Which jobs have I submitted?
  - id: count_pending_jobs
    intent: Count pending jobs on the server
    question: How many jobs are waiting on the server right now?
  - id: get_job
    intent: Get one of my jobs
    question: What is the status of a job I submitted?
  - id: delete_job
    intent: Delete one of my jobs
    question: How do I delete a job I no longer need?
  - id: cancel_job
    intent: Cancel one of my running jobs
    question: How do I stop a job that is still running?
  - id: list_user_jobs
    intent: List all jobs on the server (admin)
    question: As an admin, how do I see every job running on the server?
  - id: cancel_user_job
    intent: Cancel a user job as admin
    question: As an admin, how do I stop a specific user's job?
  phrasing_ops: 7
  slug: h2o-ai-jobs-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Memory Blocks API from H2O.ai — 9 operation(s) for memory blocks.
  name: H2O.ai Memory Blocks API
  phrasing_intents:
  - id: get_default_memory_blocks
    intent: Get my default memory blocks
    question: Which memory block is my default for LLM and agent scopes?
  - id: set_default_memory_block
    intent: Set my default memory block
    question: How do I make one memory block my default for agent mode?
  - id: create_memory_block
    intent: Create a memory block
    question: How do I create a memory block for persistent agent memory?
  - id: list_memory_blocks
    intent: List my memory blocks
    question: What memory blocks do I own, share or can see?
  - id: get_memory_block
    intent: Get a memory block
    question: What content and settings does a specific memory block hold?
  - id: update_memory_block
    intent: Update a memory block
    question: How do I change the content of an existing memory block?
  - id: delete_memory_block
    intent: Delete a memory block
    question: How do I delete a memory block I no longer need?
  - id: list_memory_block_permissions
    intent: List users who have direct access to a memory block
    question: Which individual users have been given direct access to a memory block?
  phrasing_ops: 15
  slug: h2o-ai-memory-blocks-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Model API from H2O.ai — 7 operation(s) for model.
  name: H2O.ai Model API
  phrasing_intents:
  - id: model_id_model_id_get
    intent: Get the loaded model's ID
    question: Which model is currently loaded on the server for scoring?
  - id: model_schema_model_schema_get
    intent: Get the scoring model's input schema
    question: What input fields does the scoring model expect?
  - id: sample_request_model_sample_request_get
    intent: Get a sample scoring request
    question: Can you give me a sample scoring request that would pass validation?
  - id: capabilities_model_capabilities_get
    intent: Get the scorer's capabilities
    question: What scoring capabilities does the loaded model support?
  - id: score_rows_model_score_post
    intent: Score rows of data
    question: How do I score a batch of rows against the loaded model?
  - id: score_media_model_media_score_post
    intent: Score media files
    question: Can I score images or audio files with the model?
  - id: score_contributions_model_contribution_post
    intent: Compute Shapley contributions
    question: How do I compute Shapley contributions for a row?
  phrasing_ops: 7
  slug: h2o-ai-model-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Models API from H2O.ai — 19 operation(s) for models.
  name: H2O.ai Models API
  phrasing_intents:
  - id: create_topic_model
    intent: Create a topic model on a collection
    question: How do I build a topic model over a collection of documents?
  - id: delete_topic_model
    intent: Delete a collection's topic model
    question: How do I remove the topic model from a collection?
  - id: list_models
    intent: List available large language models
    question: Which large language models can I use for chat?
  - id: list_embedding_models
    intent: List available embedding models
    question: Which embedding models can I encode text with?
  - id: get_default_embedding_model
    intent: Get the default embedding model
    question: What embedding model is used by default for my collection?
  - id: encode_chunks_for_retrieval
    intent: Encode text chunks for semantic search
    question: How do I turn text chunks into vectors for semantic retrieval?
  - id: run_model_self_test
    intent: Run a self-test on an LLM
    question: How do I check that a large language model is working?
  - id: answer_question
    intent: Ask an LLM a question with context
    question: How do I get an LLM to answer a question using a context?
  phrasing_ops: 20
  slug: h2o-ai-models-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Permissions API from H2O.ai — 24 operation(s) for permissions.
  name: H2O.ai Permissions API
  phrasing_intents:
  - id: is_collection_permission_granted
    intent: Check if a user has permission on a collection
    question: Does a given user have permission on a specific collection?
  - id: add_user_document_permission
    intent: Grant a user access to a document
    question: How do I give a colleague access to a document they don't have?
  - id: list_users
    intent: List all registered users
    question: Who are all the users registered in h2oGPTe?
  - id: get_user
    intent: Look up a registered user
    question: What details are stored for a particular user?
  - id: get_user_permissions
    intent: List a user's permissions
    question: What permissions does a specific user hold?
  - id: request_current_user_deletion
    intent: Request deletion of the current user
    question: How do I delete my own account?
  - id: confirm_current_user_deletion
    intent: Confirm deletion of the current user
    question: How do I actually delete my account once I've requested it?
  - id: get_current_user_permissions
    intent: List my own permissions
    question: What permissions do I hold as the user calling the endpoint?
  phrasing_ops: 34
  slug: h2o-ai-permissions-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Prompt Templates API from H2O.ai — 11 operation(s) for prompt templates.
  name: H2O.ai Prompt Templates API
  phrasing_intents:
  - id: create_prompt_template
    intent: Create a prompt template
    question: How do I create a reusable prompt template for my RAG app?
  - id: list_prompt_templates
    intent: List prompt templates
    question: What prompt templates are available for my AI agents?
  - id: list_all_prompt_templates
    intent: List prompt templates including hidden defaults
    question: Which default prompt templates are hidden but still in use?
  - id: get_prompt_template_count
    intent: Count prompt templates
    question: How many prompt templates exist in my h2oGPTe instance?
  - id: get_default_prompt_template
    intent: Get the default prompt template
    question: What system prompt does the default prompt template use?
  - id: get_prompt_template
    intent: Get a prompt template by id
    question: How do I view the system prompt of a specific prompt template?
  - id: update_prompt_template
    intent: Update a prompt template
    question: Can I change the system prompt of an existing prompt template?
  - id: delete_prompt_template
    intent: Delete a prompt template
    question: How do I remove a prompt template I no longer use?
  phrasing_ops: 19
  slug: h2o-ai-prompt-templates-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Scheduled Tasks API from H2O.ai — 13 operation(s) for scheduled tasks.
  name: H2O.ai Scheduled Tasks API
  phrasing_intents:
  - id: create_scheduled_task
    intent: Schedule a recurring task
    question: How do I schedule a task to run every day at a set time?
  - id: list_scheduled_tasks
    intent: List my scheduled tasks
    question: Which scheduled tasks have I set up?
  - id: get_scheduled_task_summary
    intent: Get my scheduled task stats
    question: How many of my scheduled tasks have run, and how many failed?
  - id: list_all_user_scheduled_task_executions
    intent: List all task executions across my tasks
    question: What has every scheduled task of mine executed so far?
  - id: delete_scheduled_tasks
    intent: Delete several of my scheduled tasks
    question: How do I delete multiple scheduled tasks at once?
  - id: get_scheduled_task
    intent: Get a scheduled task
    question: What schedule and prompt does a particular scheduled task have?
  - id: update_scheduled_task
    intent: Update a scheduled task
    question: Can I change the schedule of a scheduled task I already made?
  - id: delete_scheduled_task
    intent: Delete a scheduled task
    question: How do I delete one scheduled task?
  phrasing_ops: 16
  slug: h2o-ai-scheduled-tasks-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Secrets API from H2O.ai — 4 operation(s) for secrets.
  name: H2O.ai Secrets API
  phrasing_intents:
  - id: list_secret_ids
    intent: List secret IDs for a connector type
    question: Which secret IDs are available for my S3 connector?
  - id: get_secret
    intent: Get a secret by ID
    question: How do I fetch a secret from SecureStore using its ID?
  - id: update_secret
    intent: Update an existing secret
    question: How do I rotate the credentials stored in an existing secret?
  - id: delete_secret
    intent: Delete a secret
    question: How do I remove a secret from SecureStore?
  - id: get_secret_value
    intent: Get the actual credentials of a secret
    question: How do I read the real credentials stored in a secret?
  - id: create_secret
    intent: Create a new secret
    question: How do I store new credentials in SecureStore?
  phrasing_ops: 6
  slug: h2o-ai-secrets-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Shared Chats API from H2O.ai — 3 operation(s) for shared chats.
  name: H2O.ai Shared Chats API
  phrasing_intents:
  - id: share_chat_session
    intent: Share a chat session
    question: Can I generate a shareable link to a chat session?
  - id: list_shared_chats
    intent: List my shared chats
    question: Which shared chats have I created?
  - id: get_shared_chat
    intent: Open a shared chat
    question: How do I open a shared chat link?
  - id: update_shared_chat
    intent: Change a shared chat's settings
    question: How do I make a shared chat private?
  - id: delete_shared_chat
    intent: Delete a shared chat
    question: How do I delete a shared chat I no longer need?
  - id: delete_shared_chats
    intent: Delete several shared chats at once
    question: How do I delete multiple shared chats in one request?
  phrasing_ops: 6
  slug: h2o-ai-shared-chats-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Showcase API from H2O.ai — 5 operation(s) for showcase.
  name: H2O.ai Showcase API
  phrasing_intents:
  - id: list_showcase_chats
    intent: List curated shared chats
    question: Which shared chats has the admin curated for everyone to see?
  - id: add_showcase_chat
    intent: Add a shared chat to the showcase
    question: How do I add one of my shared chats to the showcase?
  - id: list_showcase_categories
    intent: List showcase categories
    question: What categories are currently used on showcase tiles?
  - id: reorder_showcase_chats
    intent: Reorder showcase chats
    question: How do I change the sort order of showcase tiles?
  - id: update_showcase_chat
    intent: Update a showcase tile
    question: Can I change the title or category of a showcase tile?
  - id: remove_showcase_chat
    intent: Remove a chat from the showcase
    question: How do I take a shared chat off the showcase without deleting it?
  - id: upload_showcase_thumbnail
    intent: Upload a thumbnail for a showcase tile
    question: How do I upload an image as the thumbnail for a showcase tile?
  - id: get_showcase_thumbnail
    intent: Serve a showcase thumbnail
    question: Can I download the thumbnail image for a showcase tile?
  phrasing_ops: 9
  slug: h2o-ai-showcase-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The System API from H2O.ai — 3 operation(s) for system.
  name: H2O.ai System API
  phrasing_intents:
  - id: download_user_limits_export
    intent: Export user limits as CSV
    question: Can an admin download a CSV of user limits for all users?
  - id: get_h2ogpt_system_info
    intent: Get h2oGPT system information
    question: What system information does h2oGPT expose about itself?
  - id: generate_scheduled_task_spec
    intent: Generate a scheduled task spec from a prompt
    question: Can I turn a natural language description into a scheduled task configuration?
  phrasing_ops: 3
  slug: h2o-ai-system-api
- baseURL: https://h2ogpte.genai.h2o.ai/api/v1
  baseurl_source: declared
  description: The Tags API from H2O.ai — 3 operation(s) for tags.
  name: H2O.ai Tags API
  phrasing_intents:
  - id: create_tag
    intent: Create a tag
    question: How do I create a tag to attach to documents?
  - id: list_tags
    intent: List all tags
    question: What tags exist in h2oGPTe?
  - id: get_tag
    intent: Get a tag by name
    question: How do I look up a tag by its name?
  - id: delete_tag
    intent: Delete a tag
    question: Can I delete a tag I no longer use?
  - id: update_tag
    intent: Update a tag's description or format
    question: How do I change a tag's description?
  - id: list_documents_for_tags
    intent: List documents tagged with a tag
    question: Which documents are tagged with a given tag?
  phrasing_ops: 6
  slug: h2o-ai-tags-api
artifact_total: 165
collections:
- collection_type: open
  name: h2oGPTe REST Admin Sessions API
  slug: open-h2o-ai-admin-sessions-api
- collection_type: open
  name: h2oGPTe REST Agents API
  slug: open-h2o-ai-agents-api
- collection_type: open
  name: h2oGPTe REST AI Assistants API
  slug: open-h2o-ai-ai-assistants-api
- collection_type: open
  name: h2oGPTe REST API Keys API
  slug: open-h2o-ai-api-keys-api
- collection_type: open
  name: h2oGPTe REST Chat API
  slug: open-h2o-ai-chat-api
- collection_type: open
  name: h2oGPTe REST Collections API
  slug: open-h2o-ai-collections-api
- collection_type: open
  name: h2oGPTe REST Configurations API
  slug: open-h2o-ai-configurations-api
- collection_type: open
  name: h2oGPTe REST Document Ingestion API
  slug: open-h2o-ai-document-ingestion-api
- collection_type: open
  name: h2oGPTe REST Documents API
  slug: open-h2o-ai-documents-api
- collection_type: open
  name: h2oGPTe REST Extractors API
  slug: open-h2o-ai-extractors-api
- collection_type: open
  name: h2oGPTe REST Forums API
  slug: open-h2o-ai-forums-api
- collection_type: open
  name: h2oGPTe REST Graph RAG API
  slug: open-h2o-ai-graphrag-api
- collection_type: open
  name: h2oGPTe REST Guardrails API
  slug: open-h2o-ai-guardrails-api
- collection_type: open
  name: h2oGPTe REST Jobs API
  slug: open-h2o-ai-jobs-api
- collection_type: open
  name: h2oGPTe REST Memory Blocks API
  slug: open-h2o-ai-memory-blocks-api
- collection_type: open
  name: MLOps Scoring REST Model API
  slug: open-h2o-ai-model-api
- collection_type: open
  name: h2oGPTe REST Models API
  slug: open-h2o-ai-models-api
- collection_type: open
  name: h2oGPTe REST Permissions API
  slug: open-h2o-ai-permissions-api
- collection_type: open
  name: h2oGPTe REST Prompt Templates API
  slug: open-h2o-ai-prompt-templates-api
- collection_type: open
  name: h2oGPTe REST Scheduled Tasks API
  slug: open-h2o-ai-scheduled-tasks-api
- collection_type: open
  name: h2oGPTe REST Secrets API
  slug: open-h2o-ai-secrets-api
- collection_type: open
  name: h2oGPTe REST Shared Chats API
  slug: open-h2o-ai-shared-chats-api
- collection_type: open
  name: h2oGPTe REST Showcase API
  slug: open-h2o-ai-showcase-api
- collection_type: open
  name: h2oGPTe REST System API
  slug: open-h2o-ai-system-api
- collection_type: open
  name: h2oGPTe REST Tags API
  slug: open-h2o-ai-tags-api
common:
- group: other
  href: https://artifacts.apis.io/h2o-ai/capabilities/h2o-ai-capability-edges.yml
  title: H2O.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/h2o-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/h2o-ai/overlays/h2o-ai-h2ogpte-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/h2o-ai-h2ogpte-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/h2oai/h2ogpte-mcp-server/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/h2oai/h2ogpte-mcp-server/releases
- group: company
  title: ''
  type: Website
  url: https://h2o.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.h2o.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://h2ogpte.genai.h2o.ai/swagger-ui/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.h2o.ai/enterprise-h2ogpte/get-started
- group: operate
  title: ''
  type: Support
  url: https://support.h2o.ai/
- group: company
  title: ''
  type: Blog
  url: https://h2o.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/h2oai
- group: start
  title: ''
  type: SignUp
  url: https://genai.h2o.ai/appstore
- group: commercial
  title: ''
  type: TermsOfService
  url: https://h2o.ai/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://h2o.ai/legal/privacy/
- group: auth
  title: ''
  type: Security
  url: https://h2o.ai/security/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.h2o.ai/
- group: auth
  href: https://artifacts.apis.io/h2o-ai/security/h2o-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/h2o-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/h2o-ai/security/h2o-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/h2o-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/h2o-ai/security/h2o-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/h2o-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/h2o-ai/authentication/h2o-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/h2o-ai-authentication.yml
- group: build
  href: https://artifacts.apis.io/h2o-ai/packages/h2o-ai-packages.yml
  title: ''
  type: Packages
  url: packages/h2o-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/h2o-ai/packages/h2o-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/h2o-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/h2o-ai/cli/h2o-ai-cli.yml
  title: ''
  type: CLI
  url: cli/h2o-ai-cli.yml
- group: agent
  href: https://artifacts.apis.io/h2o-ai/well-known/h2o-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/h2o-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/h2o-ai/llms/h2o-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/h2o-ai-llms.txt
- group: design
  href: https://artifacts.apis.io/h2o-ai/conformance/h2o-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/h2o-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/h2o-ai/errors/h2o-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/h2o-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/h2o-ai/lifecycle/h2o-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/h2o-ai-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://h2oai.statuspage.io/
- group: design
  href: https://artifacts.apis.io/h2o-ai/conventions/h2o-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/h2o-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/h2o-ai/changelog/h2o-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/h2o-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/h2o-ai/data-model/h2o-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/h2o-ai-data-model.yml
- group: start
  href: https://artifacts.apis.io/h2o-ai/sandbox/h2o-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/h2o-ai-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/h2o-ai/agentic-access/h2o-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/h2o-ai-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/h2o-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/h2o-ai/terms/h2o-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/h2o-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/h2o-ai/privacy/h2o-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/h2o-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/h2o-ai/eligibility/h2o-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/h2o-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/h2o-ai/ai-preferences/h2o-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/h2o-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/h2o-ai/data-license/h2o-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/h2o-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/h2oai/h2o-sonar
created: '2026-08-04'
description: H2O.ai is an open-source artificial-intelligence and machine-learning company whose platform spans H2O-3 (a distributed, in-memory ML engine), H2O Driverless AI (automatic machine learning), H2O MLOps (model deployment, scoring and monitoring), H2O Wave (a Python/R framework for realtime AI apps), H2O LLM Studio, and Enterprise h2oGPTe (a private generative-AI, RAG and agent platform). Enterprise h2oGPTe publishes a 422-operation OpenAPI 3.0.1 contract covering collections, document ingestion, chat, agents, extractors, GraphRAG, guardrails, models, permissions and scheduled tasks, and H2O MLOps publishes an OpenAPI contract for its model-scoring endpoints. H2O.ai also ships a first-party MCP server that proxies the h2oGPTe REST API to agent clients, together with official Python, R, Java and JavaScript client libraries distributed via PyPI, CRAN, Maven Central and npm.
image: https://avatars.githubusercontent.com/u/1402695?v=4
json_schemas:
- name: AddShowcaseChatRequest
  property_count: 4
  slug: h2o-ai-add-showcase-chat-request
- name: Agent
  property_count: 9
  slug: h2o-ai-agent
- name: AgentServerDirectoryStats
  property_count: 15
  slug: h2o-ai-agent-server-directory-stats
- name: AgentToolSpec
  property_count: 6
  slug: h2o-ai-agent-tool-spec
- name: AiAssistantCollectionLink
  property_count: 9
  slug: h2o-ai-ai-assistant-collection-link
- name: AiAssistantCreateRequest
  property_count: 17
  slug: h2o-ai-ai-assistant-create-request
- name: AiAssistantScheduleLink
  property_count: 12
  slug: h2o-ai-ai-assistant-schedule-link
- name: AiAssistant
  property_count: 30
  slug: h2o-ai-ai-assistant
- name: AiAssistantSpec
  property_count: 14
  slug: h2o-ai-ai-assistant-spec
- name: AiAssistantUpdateRequest
  property_count: 16
  slug: h2o-ai-ai-assistant-update-request
- name: APIKeyCreateRequest
  property_count: 5
  slug: h2o-ai-apikey-create-request
- name: APIKeyInfo
  property_count: 13
  slug: h2o-ai-apikey-info
- name: APIKeyResult
  property_count: 2
  slug: h2o-ai-apikey-result
- name: APIKeyUpdateExpiryRequest
  property_count: 1
  slug: h2o-ai-apikey-update-expiry-request
- name: APIKeyUpdateInactivityIntervalRequest
  property_count: 1
  slug: h2o-ai-apikey-update-inactivity-interval-request
- name: ChatCompletionRequest
  property_count: 13
  slug: h2o-ai-chat-completion-request
- name: ChatMessage
  property_count: 11
  slug: h2o-ai-chat-message
- name: ChatSession
  property_count: 9
  slug: h2o-ai-chat-session
- name: CollectionCreateRequest
  property_count: 8
  slug: h2o-ai-collection-create-request
- name: Collection
  property_count: 23
  slug: h2o-ai-collection
- name: CollectionSettings
  property_count: 17
  slug: h2o-ai-collection-settings
- name: CollectionUpdateRequest
  property_count: 3
  slug: h2o-ai-collection-update-request
- name: ConfirmUserDeletionRequest
  property_count: 1
  slug: h2o-ai-confirm-user-deletion-request
- name: ContributionsRequest
  property_count: 3
  slug: h2o-ai-contributions-request
- name: ContributionsResponse
  property_count: 2
  slug: h2o-ai-contributions-response
- name: CountWithQueueDetails
  property_count: 2
  slug: h2o-ai-count-with-queue-details
- name: CreateCustomAgentKeyAssociationRequest
  property_count: 3
  slug: h2o-ai-create-custom-agent-key-association-request
- name: CustomAgentDetail
  property_count: 7
  slug: h2o-ai-custom-agent-detail
- name: CustomAgentKeyAssociation
  property_count: 8
  slug: h2o-ai-custom-agent-key-association
- name: CustomAgentToolAssociation
  property_count: 7
  slug: h2o-ai-custom-agent-tool-association
- name: DeleteSharedChatsRequest
  property_count: 1
  slug: h2o-ai-delete-shared-chats-request
- name: DocumentExtractionResult
  property_count: 5
  slug: h2o-ai-document-extraction-result
- name: Document
  property_count: 18
  slug: h2o-ai-document
- name: ExtractionRequest
  property_count: 7
  slug: h2o-ai-extraction-request
- name: ExtractorCreateRequest
  property_count: 14
  slug: h2o-ai-extractor-create-request
- name: Extractor
  property_count: 17
  slug: h2o-ai-extractor
- name: ForumPermission
  property_count: 3
  slug: h2o-ai-forum-permission
- name: ForumPostCreateRequest
  property_count: 5
  slug: h2o-ai-forum-post-create-request
- name: ForumPost
  property_count: 19
  slug: h2o-ai-forum-post
- name: ForumReplyCreateRequest
  property_count: 4
  slug: h2o-ai-forum-reply-create-request
- name: Forum
  property_count: 11
  slug: h2o-ai-forum
- name: ForumVoteRequest
  property_count: 2
  slug: h2o-ai-forum-vote-request
- name: GlobalConfigurationItem
  property_count: 11
  slug: h2o-ai-global-configuration-item
- name: GroupInfo
  property_count: 3
  slug: h2o-ai-group-info
- name: GroupSharePermission
  property_count: 2
  slug: h2o-ai-group-share-permission
- name: GuardrailViolationsDashboard
  property_count: 5
  slug: h2o-ai-guardrail-violations-dashboard
- name: GuardrailViolationsList
  property_count: 2
  slug: h2o-ai-guardrail-violations-list
- name: GuardrailViolationsSummary
  property_count: 6
  slug: h2o-ai-guardrail-violations-summary
- name: GuardrailsSettingsCreateRequest
  property_count: 5
  slug: h2o-ai-guardrails-settings-create-request
- name: GuardrailsSettings
  property_count: 21
  slug: h2o-ai-guardrails-settings
- name: H2OGPTSystemInfo
  property_count: 33
  slug: h2o-ai-h2-ogptsystem-info
- name: IngestFromAzureBlobStorageBody
  property_count: 5
  slug: h2o-ai-ingest-from-azure-blob-storage-body
- name: IngestFromConfluenceBody
  property_count: 5
  slug: h2o-ai-ingest-from-confluence-body
- name: IngestFromGcsBody
  property_count: 3
  slug: h2o-ai-ingest-from-gcs-body
- name: IngestFromS3Body
  property_count: 4
  slug: h2o-ai-ingest-from-s3-body
- name: IngestFromSharepointOnlineBody
  property_count: 3
  slug: h2o-ai-ingest-from-sharepoint-online-body
- name: JobDetails
  property_count: 18
  slug: h2o-ai-job-details
- name: ListShowcaseCategoriesResponse
  property_count: 1
  slug: h2o-ai-list-showcase-categories-response
- name: MemoryBlockCreateRequest
  property_count: 6
  slug: h2o-ai-memory-block-create-request
- name: MemoryBlockPrivacyRequest
  property_count: 2
  slug: h2o-ai-memory-block-privacy-request
- name: MemoryBlock
  property_count: 16
  slug: h2o-ai-memory-block
- name: MemoryBlockUpdateRequest
  property_count: 6
  slug: h2o-ai-memory-block-update-request
- name: Model
  property_count: 5
  slug: h2o-ai-model
- name: ProcessDocumentJobRequest
  property_count: 17
  slug: h2o-ai-process-document-job-request
- name: PromptTemplateCreateRequest
  property_count: 18
  slug: h2o-ai-prompt-template-create-request
- name: PromptTemplate
  property_count: 29
  slug: h2o-ai-prompt-template
- name: QAFeedback
  property_count: 23
  slug: h2o-ai-qafeedback
- name: QuestionRequest
  property_count: 9
  slug: h2o-ai-question-request
- name: ReorderShowcaseChatsRequest
  property_count: 1
  slug: h2o-ai-reorder-showcase-chats-request
- name: ResetAndShareRequest
  property_count: 1
  slug: h2o-ai-reset-and-share-request
- name: ResetAndShareWithGroupsRequest
  property_count: 1
  slug: h2o-ai-reset-and-share-with-groups-request
- name: RoleInfo
  property_count: 4
  slug: h2o-ai-role-info
- name: ScheduledConnectorDetails
  property_count: 14
  slug: h2o-ai-scheduled-connector-details
- name: ScheduledTaskAdminSummary
  property_count: 15
  slug: h2o-ai-scheduled-task-admin-summary
- name: ScheduledTaskAdminUpdateRequest
  property_count: 8
  slug: h2o-ai-scheduled-task-admin-update-request
- name: ScheduledTaskCreateRequest
  property_count: 9
  slug: h2o-ai-scheduled-task-create-request
- name: ScheduledTaskExecutionStats
  property_count: 3
  slug: h2o-ai-scheduled-task-execution-stats
- name: ScheduledTask
  property_count: 20
  slug: h2o-ai-scheduled-task
- name: ScheduledTaskUpdateRequest
  property_count: 11
  slug: h2o-ai-scheduled-task-update-request
- name: ScoreRequest
  property_count: 7
  slug: h2o-ai-score-request
- name: ScoreResponse
  property_count: 5
  slug: h2o-ai-score-response
- name: SelfTestResult
  property_count: 8
  slug: h2o-ai-self-test-result
- name: SetDefaultMemoryBlockRequest
  property_count: 2
  slug: h2o-ai-set-default-memory-block-request
- name: ShareChatRequest
  property_count: 4
  slug: h2o-ai-share-chat-request
- name: ShareChatResponse
  property_count: 2
  slug: h2o-ai-share-chat-response
- name: ShareMemoryBlockRequest
  property_count: 1
  slug: h2o-ai-share-memory-block-request
- name: SharePermission
  property_count: 2
  slug: h2o-ai-share-permission
- name: SharedChatDetail
  property_count: 7
  slug: h2o-ai-shared-chat-detail
- name: SharedChatInfo
  property_count: 8
  slug: h2o-ai-shared-chat-info
- name: ShowcaseChat
  property_count: 16
  slug: h2o-ai-showcase-chat
- name: SummarizeRequest
  property_count: 7
  slug: h2o-ai-summarize-request
- name: TagCreateRequest
  property_count: 1
  slug: h2o-ai-tag-create-request
- name: Tag
  property_count: 4
  slug: h2o-ai-tag
- name: TagUpdateRequest
  property_count: 2
  slug: h2o-ai-tag-update-request
- name: UpdateSharedChatRequest
  property_count: 2
  slug: h2o-ai-update-shared-chat-request
- name: UpdateShowcaseChatRequest
  property_count: 3
  slug: h2o-ai-update-showcase-chat-request
- name: UploadShowcaseThumbnailResponse
  property_count: 1
  slug: h2o-ai-upload-showcase-thumbnail-response
- name: UserConfigurationItem
  property_count: 4
  slug: h2o-ai-user-configuration-item
- name: UserDeletionRequest
  property_count: 1
  slug: h2o-ai-user-deletion-request
- name: UserInfo
  property_count: 3
  slug: h2o-ai-user-info
- name: UserJobDetails
  property_count: 3
  slug: h2o-ai-user-job-details
- name: UserPermission
  property_count: 5
  slug: h2o-ai-user-permission
jsonld:
- class_count: 120
  name: H2O Ai Context
  property_count: 328
  slug: h2o-ai-context
layout: provider
mcp_servers:
- description: H2OGPTe MCP Server is H2O.ai's first-party Model Context Protocol server for Enterprise h2oGPTe. It is a LOCAL stdio proxy — there is no hosted/remote MCP endpoint — and it builds its tool surface dir
  name: H2O.ai MCP Server
  slug: h2ogpte-mcp-server
modified: '2026-08-04'
name: H2O.ai
nav: Providers
network: true
overview: 'H2O.ai publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Admin Sessions API, Agents API, AI Assistants API, and 23 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, MLOps, and Generative AI.


  The H2O.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  H2O.ai''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 34 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: H2O.ai API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 1
  slug: h2o-ai-rules
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.6
      facet: regulatory
      mean: 17.9
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.36
  coverage:
    artifact_dirs: 42
    catalog_earned: 61.5
    catalog_earned_first_party: 0.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 72.6
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 58.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 96.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hitech
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/h2o-ai/h2o-ai-2026-08-07T165917.png
security:
- kind: authentication
  name: H2O.ai Authentication
  slug: h2o-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: H2O.ai Domain Security
  slug: h2o-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: H2O.ai Vulnerability Disclosure
  slug: h2o-ai-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: H2O.ai Trust Center
  slug: h2o-ai-trust-center
  summary_line: SOC 2 Type 2, FedRAMP High, IRAP, HITECH
skill_count: 4
skills:
- name: Ingest documents into h2oGPTe asynchronously with jobs
  slug: h2o-ai-async-ingestion-jobs
  url: https://artifacts.apis.io/h2o-ai/skills/h2o-ai-async-ingestion-jobs.md
- name: Build an h2oGPTe Collection and chat over it
  slug: h2o-ai-build-collection-and-chat
  url: https://artifacts.apis.io/h2o-ai/skills/h2o-ai-build-collection-and-chat.md
- name: Retrieve h2oGPTe chunks directly for your own RAG loop
  slug: h2o-ai-retrieve-chunks-directly
  url: https://artifacts.apis.io/h2o-ai/skills/h2o-ai-retrieve-chunks-directly.md
- name: Score a model deployed through H2O MLOps
  slug: h2o-ai-score-a-deployed-mlops-model
  url: https://artifacts.apis.io/h2o-ai/skills/h2o-ai-score-a-deployed-mlops-model.md
slug: h2o-ai
tags:
- Company
- Artificial Intelligence
- Machine Learning
- MLOps
- Generative AI
- LLM
- RAG
- Data Science
- Model Deployment
- AI Agents
- Enterprise AI
website: https://h2o.ai/
---
