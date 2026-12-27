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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 164
  human_in_the_loop: 3
  name: Letta Agentic Access
  operation_count: 305
  slug: letta-agentic-access
  summary_line: 305 operations · 164 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: Letta's memory-first coding agent — a CLI plus a desktop app (and an action for GitHub repos). "The memory-first coding agent that remembers and learns." Builds on the Letta Code SDK and the broader L
  name: Letta Code
  slug: letta-code
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Administrative operations (org / billing / policy).
  name: Letta Admin API
  phrasing_intents:
  - id: list_tags
    intent: List tags on agents and blocks
    question: Which tags have been created on my agents and memory blocks?
  phrasing_ops: 1
  slug: letta-admin-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Create, list, modify, export, and delete stateful agents with memory and tools.
  name: Letta Agents API
  phrasing_intents:
  - id: list_agents
    intent: List agents
    question: Which agents do I have set up?
  - id: create_agent
    intent: Create an agent
    question: How do I create a new agent with a system prompt?
  - id: count_agents
    intent: Count agents
    question: How many agents exist in my account?
  - id: export_agent
    intent: Export an agent as JSON
    question: How do I export an agent's full state as JSON?
  - id: export_agent_with_skills
    intent: Export an agent with skills
    question: How do I export an agent along with its skills?
  - id: import_agent
    intent: Import an agent from a file
    question: How do I import an agent from a serialized file?
  - id: retrieve_agent_context_window
    intent: Get an agent's context window
    question: What is in an agent's current context window?
  - id: modify_agent
    intent: Update an existing agent
    question: How do I rename an existing agent?
  phrasing_ops: 56
  slug: letta-agents-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Manage archival memory archives and passages (RAG-style long-term store).
  name: Letta Archives API
  phrasing_intents:
  - id: create_archive
    intent: Create an archive
    question: How do I create a new archive to store passages?
  - id: list_archives
    intent: List archives
    question: Which archives exist in my organization?
  - id: retrieve_archive
    intent: Get an archive
    question: What are the details of one archive?
  - id: modify_archive
    intent: Rename or redescribe an archive
    question: Can I rename an existing archive?
  - id: delete_archive
    intent: Delete an archive
    question: How do I delete an archive?
  - id: list_agents_for_archive
    intent: List agents with access to an archive
    question: Which agents have access to a given archive?
  - id: create_passage_in_archive
    intent: Add a passage to an archive
    question: How do I add a single passage to an archive?
  - id: create_passages_in_archive
    intent: Add many passages to an archive
    question: Can I bulk add passages to an archive?
  phrasing_ops: 9
  slug: letta-archives-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Manage in-context memory blocks (core memory) shared across agents.
  name: Letta Blocks API
  phrasing_intents:
  - id: list_blocks
    intent: List memory blocks
    question: Which memory blocks are attached to my agents?
  - id: create_block
    intent: Create a memory block
    question: How do I save a persona or human prompt as a reusable block?
  - id: count_blocks
    intent: Count memory blocks
    question: How many memory blocks exist in my project?
  - id: modify_block
    intent: Update a memory block
    question: Can I change the value of an existing block?
  - id: delete_block
    intent: Delete a memory block
    question: How do I remove a block I no longer need?
  - id: retrieve_block
    intent: Get a memory block
    question: What value is stored in a particular block?
  - id: list_agents_for_block
    intent: List agents using a block
    question: Which agents are using a particular block?
  - id: attach_identity_to_block
    intent: Attach an identity to a block
    question: How do I give an identity access to a block?
  phrasing_ops: 9
  slug: letta-blocks-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Mint short-lived client-side access tokens for browser/mobile use.
  name: Letta Client-Side Access Tokens API
  phrasing_intents:
  - id: clientSideAccessTokens.createClientSideAccessToken
    intent: Create a client-side access token
    question: How do I issue a short-lived token for a client app?
  - id: clientSideAccessTokens.listClientSideAccessTokens
    intent: List client-side access tokens
    question: Which client-side access tokens exist for my account?
  - id: clientSideAccessTokens.deleteClientSideAccessToken
    intent: Revoke a client-side access token
    question: How do I revoke a leaked client-side access token?
  phrasing_ops: 3
  slug: letta-client-side-access-tokens-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Conversational session threads anchored to an agent.
  name: Letta Conversations API
  phrasing_intents:
  - id: create_conversation
    intent: Start a new conversation for an agent
    question: How do I start a fresh conversation with an agent?
  - id: list_conversations
    intent: List an agent's conversations
    question: Which conversations does an agent have?
  - id: retrieve_conversation
    intent: Get a conversation's details
    question: What model and summary does a conversation use?
  - id: update_conversation
    intent: Update a conversation's summary or model
    question: Can I change the model used by one conversation?
  - id: delete_conversation
    intent: Delete a conversation
    question: Can I delete a conversation so it stops showing up in lists?
  - id: fork_conversation
    intent: Fork a conversation
    question: How do I copy an existing conversation into a new one?
  - id: list_conversation_messages
    intent: List the messages in a conversation
    question: What messages have been sent in a conversation?
  - id: send_conversation_message
    intent: Send a message to a conversation
    question: How do I ask an agent a question in a conversation?
  phrasing_ops: 13
  slug: letta-conversations-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Per-device storage for the Letta Code SDK and ADE.
  name: Letta Device Storage API
  phrasing_intents:
  - id: deviceStorage.getDeviceStorageKey
    intent: Get the device storage encryption key
    question: How do I get the AES-256-GCM key for my device's local IndexedDB cache?
  phrasing_ops: 1
  slug: letta-device-storage-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: List configured embedding models.
  name: Letta Embeddings API
  phrasing_intents:
  - id: get_total_storage_size
    intent: Get total embeddings storage size
    question: How much total storage are my embeddings using?
  phrasing_ops: 1
  slug: letta-embeddings-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Environment variables and configuration scoped to agents/tools.
  name: Letta Environments API
  phrasing_intents:
  - id: environments.register
    intent: Register a listener connection
    question: How do I connect a listener device to Letta?
  - id: environments.getConnection
    intent: Get a listener connection
    question: What are the details of one environment connection?
  - id: environments.listConnections
    intent: List listener connections
    question: Which listener connections are active?
  - id: environments.sendMessage
    intent: Send a message to a listener connection
    question: How do I send a message to a listener connection?
  - id: environments.deleteEnvironment
    intent: Delete a listener connection
    question: How do I remove a listener connection?
  phrasing_ops: 5
  slug: letta-environments-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Subscribed feeds that drive agents.
  name: Letta Feeds API
  phrasing_intents:
  - id: feeds.createFeed
    intent: Create a feed
    question: How do I create a new feed to collect data?
  - id: feeds.listFeeds
    intent: List feeds in a project
    question: Which feeds exist in my Letta project?
  - id: feeds.getFeed
    intent: Get a feed
    question: What are the details of a feed?
  - id: feeds.deleteFeed
    intent: Delete a feed
    question: How do I delete a feed and clean up its sequence?
  - id: feeds.publishMessages
    intent: Publish messages into a feed
    question: How do I batch insert messages into a feed?
  - id: feeds.listMessages
    intent: List messages in a feed
    question: What messages are in a feed?
  - id: feeds.getMessage
    intent: Get a message from a feed
    question: Can I read the full content of one message in a feed?
  - id: feeds.subscribeAgent
    intent: Subscribe an agent to a feed
    question: How do I have an agent poll a feed on a schedule?
  phrasing_ops: 16
  slug: letta-feeds-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Organize agents and resources into folders.
  name: Letta Folders API
  phrasing_intents:
  - id: count_folders
    intent: Count my data folders
    question: How many data folders have I created?
  - id: retrieve_folder
    intent: Get a data folder
    question: How do I look up one data folder by its ID?
  - id: modify_folder
    intent: Rename or update a data folder
    question: How do I rename a data folder?
  - id: delete_folder
    intent: Delete a data folder
    question: How do I delete a data folder?
  - id: get_folder_by_name
    intent: Get a folder by name (deprecated)
    question: Is there still a way to look up a folder by its name?
  - id: retrieve_metadata
    intent: Get aggregated folder metadata
    question: What is the total number of folders and files across my organization?
  - id: list_folders
    intent: List my data folders
    question: Which data folders have I created?
  - id: create_folder
    intent: Create a data folder
    question: How do I create a new data folder?
  phrasing_ops: 14
  slug: letta-folders-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Coordinate multi-agent groups (supervisor/worker, round-robin, sleep-time).
  name: Letta Groups API
  phrasing_intents:
  - id: list_groups
    intent: List multi-agent groups
    question: Which multi-agent groups exist in my project?
  - id: create_group
    intent: Create a multi-agent group
    question: How do I create a group of agents that share memory blocks?
  - id: count_groups
    intent: Count my agent groups
    question: How many agent groups do I have?
  - id: retrieve_group
    intent: Get a multi-agent group
    question: What agents and manager does a specific group have?
  - id: modify_group
    intent: Change a multi-agent group's configuration
    question: Can I change the agents in a group after creating it?
  - id: delete_group
    intent: Delete a multi-agent group
    question: How do I remove a multi-agent group?
  - id: modify_group_message
    intent: Edit a message in a group's history
    question: Can I correct a message sent by an agent in a group?
  - id: list_group_messages
    intent: List a group's message history
    question: What has been said in a multi-agent group?
  phrasing_ops: 11
  slug: letta-groups-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  conformant_ops: 0
  description: Service health/readiness endpoint.
  name: Letta Health API
  phrasing_intents:
  - id: check_health
    intent: Check that the server is responsive
    question: Is the Letta server up and responding?
  - id: check_readiness
    intent: Check that the server is ready to serve requests
    question: Is the server ready to accept requests, or is it still initializing?
  phrasing_ops: 2
  slug: letta-health-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Map external user identities to agents and memory contexts.
  name: Letta Identities API
  phrasing_intents:
  - id: list_identities
    intent: List identities
    question: Which identities are stored in my Letta database?
  - id: create_identity
    intent: Create an identity
    question: How do I create a new agent identity in Letta?
  - id: upsert_identity
    intent: Create or update an identity
    question: How do I create a new identity with an identifier key?
  - id: count_identities
    intent: Count identities
    question: How many identities do I have?
  - id: retrieve_identity
    intent: Get an identity
    question: How do I look up one identity by its ID?
  - id: update_identity
    intent: Update an identity
    question: How do I rename an existing identity?
  - id: delete_identity
    intent: Delete an identity
    question: How do I delete an identity?
  - id: upsert_properties_for_identity
    intent: Set properties on an identity
    question: How do I attach properties to an identity?
  phrasing_ops: 10
  slug: letta-identities-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Internal Agents operations.
  name: Letta Internal Agents API
  phrasing_intents:
  - id: count_internal_agents
    intent: Count my agents
    question: How many agents do I have?
  - id: modify_internal_core_memory_block
    intent: Edit a core memory block
    question: How do I change the value of a core memory block?
  phrasing_ops: 2
  slug: letta-internal-agents-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Internal Blocks operations.
  name: Letta Internal Blocks API
  phrasing_intents:
  - id: list_internal_blocks
    intent: List internal blocks
    question: Which internal blocks are stored in Letta?
  - id: create_internal_block
    intent: Create an internal block
    question: How do I create a new internal block for an agent?
  - id: delete_internal_block
    intent: Delete an internal block
    question: How do I delete an internal block?
  - id: list_agents_for_internal_block
    intent: List agents using a block
    question: Which agents are connected to a given internal block?
  phrasing_ops: 4
  slug: letta-internal-blocks-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Internal Runs operations.
  name: Letta Internal Runs API
  phrasing_intents:
  - id: list_internal_runs
    intent: List internal runs
    question: Which internal runs did my agents run?
  phrasing_ops: 1
  slug: letta-internal-runs-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Internal Templates operations.
  name: Letta Internal Templates API
  phrasing_intents:
  - id: create_internal_template_group
    intent: Create a multi-agent group template
    question: How do I group several agent templates under one manager template?
  - id: create_internal_template_agent
    intent: Create an agent from a template
    question: How do I create an agent from a base template?
  - id: create_internal_template_block
    intent: Create a block from a template
    question: How do I create a block from a base template?
  - id: create_internal_template_blocks_batch
    intent: Create blocks with template fields in bulk
    question: Can I create several blocks that each carry their own template-related fields in one call?
  - id: list_deployment_entities
    intent: List entities in a deployment
    question: What agents, blocks and groups exist in a deployment?
  - id: delete_deployment
    intent: Delete a deployment and its entities
    question: How do I delete a deployment and everything in it?
  phrasing_ops: 6
  slug: letta-internal-templates-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Manage long-running background jobs (e.g., file ingestion).
  name: Letta Jobs API
  phrasing_intents:
  - id: list_jobs
    intent: List all jobs
    question: Which jobs have been submitted to Letta?
  - id: list_active_jobs
    intent: List active jobs
    question: What jobs are currently running?
  - id: retrieve_job
    intent: Get a job's status
    question: Is my job still running?
  - id: delete_job
    intent: Delete a job
    question: Can I delete a finished job?
  - id: cancel_job
    intent: Cancel a running job
    question: How do I stop a job that is still running?
  phrasing_ops: 5
  slug: letta-jobs-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Register external Model Context Protocol servers and expose their tools to agents.
  name: Letta MCP Servers API
  phrasing_intents:
  - id: mcp_create_mcp_server
    intent: Add an MCP server
    question: How do I add a new MCP server to Letta?
  - id: mcp_list_mcp_servers
    intent: List MCP servers
    question: Which MCP servers are configured in my Letta instance?
  - id: mcp_retrieve_mcp_server
    intent: Get an MCP server
    question: How do I view the configuration of one MCP server?
  - id: mcp_delete_mcp_server
    intent: Delete an MCP server
    question: How do I remove an MCP server I no longer use?
  - id: mcp_update_mcp_server
    intent: Update an MCP server's config
    question: How do I change the configuration of an existing MCP server?
  - id: mcp_list_tools_for_mcp_server
    intent: List tools on an MCP server
    question: What tools are available on a given MCP server?
  - id: mcp_retrieve_mcp_tool
    intent: Get an MCP tool
    question: How do I view one tool's details on an MCP server?
  - id: mcp_run_tool
    intent: Run an MCP tool
    question: How do I execute a tool on an MCP server?
  phrasing_ops: 10
  slug: letta-mcp-servers-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Memory-mapped file resources attached to agents.
  name: Letta Memory Files API
  phrasing_intents:
  - id: memoryFiles.listDirectory
    intent: List files in an agent's memory directory
    question: What files are in a directory of my agent's memory?
  - id: memoryFiles.getFileHistory
    intent: Get commit history of a memory file
    question: Who changed a specific memory file and when?
  - id: memoryFiles.readFileContent
    intent: Read a memory file's content
    question: What does a particular memory file contain?
  phrasing_ops: 3
  slug: letta-memory-files-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Send messages, list message history, search, and batch operations.
  name: Letta Messages API
  phrasing_intents:
  - id: list_all_messages
    intent: List all messages across agents
    question: How do I see every message from every agent in my account?
  - id: search_all_messages
    intent: Search messages across the organization
    question: How do I search messages across all agents in my organization?
  - id: create_batch
    intent: Submit a batch of agent runs
    question: How do I fan out a batch of messages to many agents at once?
  - id: list_batches
    intent: List message batch jobs
    question: What message batch jobs have I submitted?
  - id: retrieve_batch
    intent: Check a message batch job's status
    question: Has my message batch job finished yet?
  - id: list_messages_for_batch
    intent: List responses from a message batch
    question: Which agents responded to my message batch?
  - id: cancel_batch
    intent: Cancel a message batch job
    question: How do I stop a message batch that's still running?
  - id: retrieve_message
    intent: Get a single message
    question: How do I fetch one message by its ID?
  phrasing_ops: 8
  slug: letta-messages-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Service/runtime metadata.
  name: Letta Metadata API
  phrasing_intents:
  - id: metadata.retrieveCurrentBalances
    intent: Check my organization's usage balance
    question: How many tokens and runs does my organization have left?
  - id: metadata.sendFeedback
    intent: Send feedback about a feature
    question: Can I send feedback about a feature I used?
  - id: metadata.sendTelemetry
    intent: Send telemetry events
    question: Can I send telemetry events for usage tracking?
  - id: metadata.getStatus
    intent: Check Letta Cloud status
    question: Is Letta Cloud up and running?
  - id: metadata.getUser
    intent: Get my user and organization info
    question: What email, name and organization does my account have?
  phrasing_ops: 5
  slug: letta-metadata-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: List available chat and embedding models exposed by configured providers.
  name: Letta Models API
  phrasing_intents:
  - id: list_models
    intent: List LLM models
    question: Which LLM models can I use for agents?
  - id: list_embedding_models
    intent: List embedding models
    question: Which embedding models are available to me?
  - id: models.listEmbeddingModels
    intent: List embedding models (legacy endpoint)
    question: Is there an older endpoint that returns embedding models?
  phrasing_ops: 3
  slug: letta-models-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Individual archival memory passages (chunked context).
  name: Letta Passages API
  phrasing_intents:
  - id: search_passages
    intent: Search archival passages
    question: How do I find archival passages that mention a given topic?
  phrasing_ops: 1
  slug: letta-passages-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Composable agent pipelines.
  name: Letta Pipelines API
  phrasing_intents:
  - id: pipelines.createPipeline
    intent: Create a pipeline
    question: How do I connect a Slack channel to an agent with a pipeline?
  - id: pipelines.listPipelines
    intent: List pipelines
    question: Which agents have a pipeline set up?
  - id: pipelines.countPipelines
    intent: Count pipelines
    question: How many pipelines does my organization have?
  - id: pipelines.getPipeline
    intent: Get a pipeline
    question: What producer and subscribers does a pipeline have?
  - id: pipelines.updatePipeline
    intent: Rename or disable a pipeline
    question: Can I temporarily disable a pipeline without deleting it?
  - id: pipelines.deletePipeline
    intent: Delete a pipeline
    question: How do I remove a pipeline and its feed?
  - id: pipelines.updatePipelineProducerConfig
    intent: Change a pipeline's producer config
    question: How do I point an existing pipeline at a different Slack channel?
  - id: pipelines.previewPipeline
    intent: Preview what a pipeline would see
    question: What would my agents see from a Slack channel before I create a pipeline?
  phrasing_ops: 10
  slug: letta-pipelines-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Project-level scoping for agents and resources.
  name: Letta Projects API
  phrasing_intents:
  - id: projects.listProjects
    intent: List projects
    question: Which projects do I have in Letta Cloud?
  - id: projects.createProject
    intent: Create a project
    question: How do I create a new project?
  - id: projects.deleteProject
    intent: Delete a project
    question: How do I delete a project?
  phrasing_ops: 3
  slug: letta-projects-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Configure LLM provider credentials (OpenAI, Anthropic, Azure, Ollama, etc.).
  name: Letta Providers API
  phrasing_intents:
  - id: list_providers
    intent: List custom providers
    question: Which custom providers are configured for my agents?
  - id: create_provider
    intent: Create a custom provider
    question: How do I add a new custom provider with an API key?
  - id: retrieve_provider
    intent: Get a custom provider
    question: What API key and region are stored on a custom provider?
  - id: modify_provider
    intent: Update a custom provider
    question: How do I rotate the API key on an existing provider?
  - id: delete_provider
    intent: Delete a custom provider
    question: How do I remove a custom provider I no longer use?
  - id: check_provider
    intent: Verify a new provider's credentials
    question: Can I test a new provider's API key before saving it?
  - id: check_existing_provider
    intent: Verify an existing provider's credentials
    question: How do I confirm the API key on a provider I already created still works?
  - id: refresh_provider_models
    intent: Refresh models on a BYOK provider
    question: How do I sync the models available on a BYOK provider with its API?
  phrasing_ops: 8
  slug: letta-providers-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Inspect and manage agent runs (executions of an agent in response to a message).
  name: Letta Runs API
  phrasing_intents:
  - id: list_runs
    intent: List all agent runs
    question: Which agent runs have I started?
  - id: list_active_runs
    intent: List currently active agent runs
    question: What agent runs are still in progress?
  - id: retrieve_run
    intent: Get the status of an agent run
    question: Has my agent run finished yet?
  - id: delete_run
    intent: Delete an agent run
    question: How do I delete an agent run I no longer need?
  - id: list_messages_for_run
    intent: List messages from an agent run
    question: What did my agent say in a particular run?
  - id: retrieve_usage_for_run
    intent: Get token usage for an agent run
    question: How many tokens did my agent run use?
  - id: retrieve_metrics_for_run
    intent: Get metrics for an agent run
    question: What metrics were recorded for my agent run?
  - id: list_steps_for_run
    intent: List reasoning steps of an agent run
    question: What reasoning steps did my agent take in a run?
  phrasing_ops: 10
  slug: letta-runs-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Manage code-execution sandboxes used by sandbox tools.
  name: Letta Sandboxes API
  slug: letta-sandboxes-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Schedule one-time or recurring messages to drive agents over time.
  name: Letta Scheduled Messages API
  phrasing_intents:
  - id: scheduledMessages.scheduleAgentMessage
    intent: Schedule a message for an agent
    question: How do I get my agent to send a message at a set time?
  - id: scheduledMessages.listScheduledMessages
    intent: List an agent's scheduled messages
    question: What messages has my agent scheduled to send?
  - id: scheduledMessages.deleteScheduledMessage
    intent: Delete a scheduled message
    question: How do I cancel a scheduled message?
  - id: scheduledMessages.retrieveScheduledMessage
    intent: Get a scheduled message
    question: What does a specific scheduled message say?
  phrasing_ops: 4
  slug: letta-scheduled-messages-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Manage data sources (files, URLs) used to populate agent archival memory.
  name: Letta Sources API
  phrasing_intents:
  - id: count_sources
    intent: Count my data sources
    question: How many data sources have I created?
  - id: retrieve_source
    intent: Get a data source
    question: What are the details of one data source?
  - id: modify_source
    intent: Rename or edit a data source
    question: Can I rename a data source or change its instructions?
  - id: delete_source
    intent: Delete a data source
    question: How do I remove a data source I no longer use?
  - id: get_source_id_by_name
    intent: Find a data source's ID by name
    question: How do I find the ID of a source when I only know its name?
  - id: get_sources_metadata
    intent: Get aggregated metadata for all sources
    question: What is the total number of files across all my sources?
  - id: list_sources
    intent: List all data sources
    question: Which data sources do I have?
  - id: create_source
    intent: Create a data source
    question: How do I create a new data source?
  phrasing_ops: 14
  slug: letta-sources-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Per-step traces of an agent run.
  name: Letta Steps API
  phrasing_intents:
  - id: list_steps
    intent: List steps in a trace
    question: Which steps did an agent take in a trace?
  - id: retrieve_step
    intent: Get one step
    question: What exactly happened in a single step?
  - id: retrieve_metrics_for_step
    intent: Get metrics for a step
    question: How long did a step take and how much memory did it use?
  - id: retrieve_trace_for_step
    intent: Get the trace of a step
    question: What trace did a step belong to?
  - id: modify_feedback_for_step
    intent: Add or change feedback on a step
    question: Can I mark a step as good or bad feedback?
  - id: list_messages_for_step
    intent: List messages in a step
    question: What messages were sent during a step?
  phrasing_ops: 6
  slug: letta-steps-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Tag-based filtering metadata.
  name: Letta Tag API
  phrasing_intents:
  - id: list_tags
    intent: List tags on agents and blocks
    question: Which tags have been created on my agents and memory blocks?
  phrasing_ops: 1
  slug: letta-tag-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Run-step traces and observability data.
  name: Letta Telemetry API
  phrasing_intents:
  - id: retrieve_provider_trace
    intent: Get the provider trace for a step
    question: How do I see the provider trace for a step in Letta?
  phrasing_ops: 1
  slug: letta-telemetry-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Reusable agent templates for instantiation.
  name: Letta Templates API
  phrasing_intents:
  - id: templates.createAgentsFromTemplate
    intent: Create agents from a template in a project
    question: How do I spin up several agents from a template in a project?
  - id: templates.createAgentsFromTemplateNoProject
    intent: Create agents from a template without a project
    question: Can I create agents from a template without naming a project?
  - id: templates.listTemplates
    intent: List templates in a project
    question: Which agent templates exist in my project?
  - id: templates.createTemplateNoProject
    intent: Create a template from an agent file without a project
    question: How do I create a template from an agent file without a project?
  - id: templates.saveTemplateVersionNoProject
    intent: Save a new version of a shared template
    question: How do I create a new version of a template without a project?
  - id: templates.saveTemplateVersion
    intent: Save a template version in a project
    question: How do I save a new version of a template in a project?
  - id: templates.deleteTemplate
    intent: Delete a template and all its versions
    question: How do I delete a template and every version of it?
  - id: templates.getTemplateSnapshot
    intent: Get a snapshot of a template version
    question: Can I see what a template version looked like at a past point?
  phrasing_ops: 21
  slug: letta-templates-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Register and execute custom tools (sandboxed Python, client-side, MCP).
  name: Letta Tools API
  phrasing_intents:
  - id: delete_tool
    intent: Delete a custom tool
    question: How do I remove a custom tool I no longer use?
  - id: retrieve_tool
    intent: Get a custom tool by ID
    question: How do I look up the source code of a custom tool?
  - id: modify_tool
    intent: Update a custom tool
    question: How do I change the source code of an existing custom tool?
  - id: count_tools
    intent: Count custom tools
    question: How many custom tools do I have?
  - id: list_tools
    intent: List custom tools
    question: What custom tools are available to my agents?
  - id: create_tool
    intent: Create a new custom tool
    question: How do I register a new custom tool from its source code?
  - id: upsert_tool
    intent: Create or update a custom tool
    question: How do I add a new Python function as a custom tool?
  - id: search_tools
    intent: Find tools by semantic search
    question: Which tools match a natural language query?
  phrasing_ops: 21
  slug: letta-tools-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Voice (low-latency) chat completions endpoint for agents.
  name: Letta Voice API
  phrasing_intents:
  - id: create_voice_chat_completions
    intent: 'DEPRECATED: Use the standard chat endpoint for voice'
    question: Is the voice-beta chat endpoint still supported?
  phrasing_ops: 1
  slug: letta-voice-api
- baseURL: https://chat.letta.com
  baseurl_source: declared
  description: List available LLM models and configurations.
  name: Letta LL Ms API
  phrasing_intents:
  - id: list_models
    intent: List LLM models
    question: Which large language models can I use with Letta?
  - id: list_embedding_models
    intent: List embedding models
    question: Which embedding models can I pass to a new agent?
  phrasing_ops: 2
  slug: letta-llms-api
- baseURL: https://api.letta.com
  baseurl_source: declared
  description: Chat operations.
  name: Letta Chat Completions API
  phrasing_intents:
  - id: create_chat_completion
    intent: Chat with a Letta agent
    question: How do I send a chat message to a Letta agent and get a streamed response?
  phrasing_ops: 1
  slug: letta-chat-completions-api
artifact_total: 507
asyncapis:
- description: AsyncAPI 2.6 description of Letta's **agent message streaming** surface. Letta does not publish a WebSocket API. The only asynchronous / event-style transport documented in Letta's OpenAPI spec (https
  name: Letta Agent Message Streaming (HTTP + SSE)
  slug: letta-asyncapi
collections:
- collection_type: open
  name: Letta Admin API
  slug: open-letta-admin-api
- collection_type: open
  name: Letta Agent Templates API
  slug: open-letta-agent-templates-api
- collection_type: open
  name: Letta Admin Agents API
  slug: open-letta-agents-api
- collection_type: open
  name: Letta API
  slug: open-letta-ai
- collection_type: open
  name: Letta Agent Templates Archival Memory API
  slug: open-letta-archival-memory-api
- collection_type: open
  name: Letta Admin Archives API
  slug: open-letta-archives-api
- collection_type: open
  name: Letta Admin Blocks API
  slug: open-letta-blocks-api
- collection_type: open
  name: Letta Admin Chat API
  slug: open-letta-chat-api
- collection_type: open
  name: Letta Agent Templates Chat Completions API
  slug: open-letta-chat-completions-api
- collection_type: open
  name: Letta Admin Client-Side Access Tokens API
  slug: open-letta-client-side-access-tokens-api
- collection_type: open
  name: Letta Admin Conversations API
  slug: open-letta-conversations-api
- collection_type: open
  name: Letta Admin Device Storage API
  slug: open-letta-device-storage-api
- collection_type: open
  name: Letta Admin Embeddings API
  slug: open-letta-embeddings-api
- collection_type: open
  name: Letta Admin Environments API
  slug: open-letta-environments-api
- collection_type: open
  name: Letta Admin Feeds API
  slug: open-letta-feeds-api
- collection_type: open
  name: Letta Admin Folders API
  slug: open-letta-folders-api
- collection_type: open
  name: Letta Admin Groups API
  slug: open-letta-groups-api
- collection_type: open
  name: Letta Admin Health API
  slug: open-letta-health-api
- collection_type: open
  name: Letta Admin Identities API
  slug: open-letta-identities-api
- collection_type: open
  name: Letta Admin Internal Agents API
  slug: open-letta-internal-agents-api
- collection_type: open
  name: Letta Admin Internal Blocks API
  slug: open-letta-internal-blocks-api
- collection_type: open
  name: Letta Admin Internal Runs API
  slug: open-letta-internal-runs-api
- collection_type: open
  name: Letta Admin Internal Templates API
  slug: open-letta-internal-templates-api
- collection_type: open
  name: Letta Admin Jobs API
  slug: open-letta-jobs-api
- collection_type: open
  name: Letta Admin LLMs API
  slug: open-letta-llms-api
- collection_type: open
  name: Letta Admin MCP Servers API
  slug: open-letta-mcp-servers-api
- collection_type: open
  name: Letta Agent Templates Memory Blocks API
  slug: open-letta-memory-blocks-api
- collection_type: open
  name: Letta Admin Memory Files API
  slug: open-letta-memory-files-api
- collection_type: open
  name: Letta Admin Messages API
  slug: open-letta-messages-api
- collection_type: open
  name: Letta Admin Metadata API
  slug: open-letta-metadata-api
- collection_type: open
  name: Letta Agent Templates Models and Providers API
  slug: open-letta-models-and-providers-api
- collection_type: open
  name: Letta Admin Models API
  slug: open-letta-models-api
- collection_type: open
  name: Letta Agent Templates Multi-Agent Groups API
  slug: open-letta-multi-agent-groups-api
- collection_type: open
  name: Letta Admin Passages API
  slug: open-letta-passages-api
- collection_type: open
  name: Letta Admin Pipelines API
  slug: open-letta-pipelines-api
- collection_type: open
  name: Letta Admin Projects API
  slug: open-letta-projects-api
- collection_type: open
  name: Letta Admin Providers API
  slug: open-letta-providers-api
- collection_type: open
  name: Letta Admin Runs API
  slug: open-letta-runs-api
- collection_type: open
  name: Letta Agent Templates Runs, Jobs and Steps API
  slug: open-letta-runs-jobs-and-steps-api
- collection_type: open
  name: Letta Admin Sandboxes API
  slug: open-letta-sandboxes-api
- collection_type: open
  name: Letta Admin Scheduled Messages API
  slug: open-letta-scheduled-messages-api
- collection_type: open
  name: Letta Agent Templates Sources and Files API
  slug: open-letta-sources-and-files-api
- collection_type: open
  name: Letta Admin Sources API
  slug: open-letta-sources-api
- collection_type: open
  name: Letta Admin Steps API
  slug: open-letta-steps-api
- collection_type: open
  name: Letta Admin Tag API
  slug: open-letta-tag-api
- collection_type: open
  name: Letta Admin Telemetry API
  slug: open-letta-telemetry-api
- collection_type: open
  name: Letta Admin Templates API
  slug: open-letta-templates-api
- collection_type: open
  name: Letta Admin Tools API
  slug: open-letta-tools-api
- collection_type: open
  name: Letta Admin Voice API
  slug: open-letta-voice-api
- collection_type: open
  name: Letta API
  slug: open-letta
common:
- group: design
  href: https://artifacts.apis.io/letta/rules/letta-rules.yml
  title: ''
  type: Spectral
  url: rules/letta-rules.yml
- group: design
  href: https://artifacts.apis.io/letta/rules/letta-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/letta-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/letta/rules/letta-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/letta-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/letta/json-ld/letta-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/letta-context.jsonld
- group: agent
  href: https://artifacts.apis.io/letta/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/letta/asyncapi/letta-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/letta-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/letta/data-model/letta-data-model.yml
  title: ''
  type: DataModel
  url: data-model/letta-data-model.yml
- group: build
  href: https://artifacts.apis.io/letta/cli/letta-cli.yml
  title: ''
  type: CLI
  url: cli/letta-cli.yml
- group: operate
  href: https://artifacts.apis.io/letta/changelog/letta-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/letta-changelog.yml
- group: design
  href: https://artifacts.apis.io/letta/errors/letta-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/letta-problem-types.yml
- group: design
  href: https://artifacts.apis.io/letta/conformance/letta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/letta-conformance.yml
- group: agent
  href: https://artifacts.apis.io/letta/llms/letta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/letta-llms.txt
- group: agent
  href: https://artifacts.apis.io/letta/well-known/letta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/letta-well-known.yml
- group: other
  href: https://artifacts.apis.io/letta/hosts/letta-hosts.yml
  title: ''
  type: Hosts
  url: hosts/letta-hosts.yml
- group: build
  href: https://artifacts.apis.io/letta/integrations/letta-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/letta-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/letta/vendors/letta-vendors.yml
  title: ''
  type: Vendors
  url: vendors/letta-vendors.yml
- group: build
  href: https://artifacts.apis.io/letta/packages/letta-packages.yml
  title: ''
  type: Packages
  url: packages/letta-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.letta.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.letta.com/privacy-policy/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.letta.com/reference/faq
- group: other
  href: https://artifacts.apis.io/letta/capabilities/letta-capability-edges.yml
  title: Letta Business Capability Map
  type: CapabilityMap
  url: capabilities/letta-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/letta/agentic-access/letta-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/letta-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/letta/security/letta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/letta-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/letta/authentication/letta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/letta-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/letta-ai
- group: company
  title: ''
  type: Website
  url: https://www.letta.com/
- group: company
  title: ''
  type: Blog
  url: https://www.letta.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.letta.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.letta.com/llms-full.txt
- group: build
  title: ''
  type: GitHub
  url: https://github.com/letta-ai
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/letta-ai
- group: build
  title: ''
  type: PythonSDK
  url: https://github.com/letta-ai/letta-python
- group: build
  title: ''
  type: TypeScriptSDK
  url: https://github.com/letta-ai/letta-node
- group: start
  title: ''
  type: Login
  url: https://app.letta.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.letta.com/guides/api/plans
- group: commercial
  href: https://artifacts.apis.io/letta/plans/letta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/letta-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/letta/rate-limits/letta-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/letta-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/letta/finops/letta-finops.yml
  title: ''
  type: FinOps
  url: finops/letta-finops.yml
- group: design
  href: https://artifacts.apis.io/letta/rules/letta-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/letta-rules.yml
- group: design
  href: https://artifacts.apis.io/letta/json-ld/letta-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/letta-context.jsonld
- group: design
  href: https://artifacts.apis.io/letta/vocabulary/letta-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/letta-vocabulary.yml
- group: other
  title: ''
  type: AgentFileFormat
  url: https://github.com/letta-ai/agent-file
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.letta.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/letta-ai
- group: commercial
  href: https://artifacts.apis.io/letta/terms/letta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/letta-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/letta/data-license/letta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/letta-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: All OpenAPI spec endpoints return 401 Unauthorized, indicating the API is behind authentication.
  evidence:
  - status: 401
    url: https://api.letta.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-05-08'
description: Letta (formerly MemGPT) is a stateful AI agents platform built around long-term memory, tool execution, and multi-agent coordination. The Letta REST API exposes 239 endpoints across 36 public resource categories — agents, memory blocks, archival memory, sources (RAG), custom tools (sandboxed/client-side/MCP), MCP servers, multi-agent groups, identities, runs, scheduled messages, and a streaming voice-mode endpoint. Open-source server (Apache-2.0, 22.9k+ stars) is available on GitHub; Letta Cloud is the managed offering; the Agent Development Environment (ADE) provides a web UI for inspecting context windows, memory blocks, and run history. Python and TypeScript SDKs ship alongside the REST API, and the open `.af` agent file format lets agents migrate between deployments.
examples:
- key_count: 14
  name: Letta Agent Payload Example
  slug: letta-agent-payload-example
- key_count: 10
  name: Letta Block Payload Example
  slug: letta-block-payload-example
- key_count: 6
  name: Letta Create Agent Example
  slug: letta-create-agent-example
- key_count: 6
  name: Letta Create Identity Example
  slug: letta-create-identity-example
- key_count: 6
  name: Letta Create Memory Block Example
  slug: letta-create-memory-block-example
- key_count: 6
  name: Letta Create Multi Agent Group Example
  slug: letta-create-multi-agent-group-example
- key_count: 6
  name: Letta Create Source Example
  slug: letta-create-source-example
- key_count: 6
  name: Letta Create Tool Example
  slug: letta-create-tool-example
- key_count: 6
  name: Letta Create Voice Chat Completions Example
  slug: letta-create-voice-chat-completions-example
- key_count: 7
  name: Letta Group Payload Example
  slug: letta-group-payload-example
- key_count: 6
  name: Letta List Agents Example
  slug: letta-list-agents-example
- key_count: 6
  name: Letta List Chat Models Example
  slug: letta-list-chat-models-example
- key_count: 6
  name: Letta List Embedding Models Example
  slug: letta-list-embedding-models-example
- key_count: 6
  name: Letta List Mcp Servers Example
  slug: letta-list-mcp-servers-example
- key_count: 6
  name: Letta List Memory Blocks Example
  slug: letta-list-memory-blocks-example
- key_count: 6
  name: Letta List Runs Example
  slug: letta-list-runs-example
- key_count: 6
  name: Letta List Tools Example
  slug: letta-list-tools-example
- key_count: 10
  name: Letta Mcp Server Payload Example
  slug: letta-mcp-server-payload-example
- key_count: 6
  name: Letta Register Mcp Server Example
  slug: letta-register-mcp-server-example
- key_count: 6
  name: Letta Retrieve Agent Example
  slug: letta-retrieve-agent-example
- key_count: 6
  name: Letta Retrieve Run Example
  slug: letta-retrieve-run-example
- key_count: 8
  name: Letta Run Payload Example
  slug: letta-run-payload-example
- key_count: 6
  name: Letta Run Tool From Source Example
  slug: letta-run-tool-from-source-example
- key_count: 6
  name: Letta Send Agent Message Example
  slug: letta-send-agent-message-example
- key_count: 6
  name: Letta Source Payload Example
  slug: letta-source-payload-example
- key_count: 6
  name: Letta Stream Agent Message Sse Example
  slug: letta-stream-agent-message-sse-example
- key_count: 9
  name: Letta Tool Payload Example
  slug: letta-tool-payload-example
- key_count: 6
  name: Letta Upload File To Source Example
  slug: letta-upload-file-to-source-example
- key_count: 6
  name: Letta Voice Chat Completion Beta Example
  slug: letta-voice-chat-completion-beta-example
finops:
- has_sources: true
  method: derived
  name: Letta Finops
  primary_unit: seat
  service_category: ''
  slug: letta-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/letta.png
json_schemas:
- name: AgentState
  property_count: 45
  slug: letta-agent
- name: AgentEnvironmentVariable
  property_count: 10
  slug: letta-agentenvironmentvariable
- name: AgentFileAttachment
  property_count: 10
  slug: letta-agentfileattachment
- name: AgentFileSchema
  property_count: 10
  slug: letta-agentfileschema
- name: AgentState
  property_count: 45
  slug: letta-agentstate
- name: AgentType
  property_count: 0
  slug: letta-agenttype
- name: Annotation
  property_count: 2
  slug: letta-annotation
- name: AnnotationURLCitation
  property_count: 4
  slug: letta-annotationurlcitation
- name: AnthropicModelSettings
  property_count: 9
  slug: letta-anthropicmodelsettings
- name: AnthropicThinking
  property_count: 2
  slug: letta-anthropicthinking
- name: ApprovalResponseMessage
  property_count: 14
  slug: letta-approval-response-message
- name: ApprovalCreate
  property_count: 7
  slug: letta-approvalcreate
- name: ApprovalRequestMessage
  property_count: 12
  slug: letta-approvalrequestmessage
- name: ApprovalResponseMessage
  property_count: 14
  slug: letta-approvalresponsemessage
- name: ApprovalReturn
  property_count: 4
  slug: letta-approvalreturn
- name: ArchivalMemorySearchResponse
  property_count: 2
  slug: letta-archivalmemorysearchresponse
- name: ArchivalMemorySearchResult
  property_count: 4
  slug: letta-archivalmemorysearchresult
- name: Archive
  property_count: 10
  slug: letta-archive
- name: ArchiveCreateRequest
  property_count: 4
  slug: letta-archivecreaterequest
- name: ArchiveUpdateRequest
  property_count: 2
  slug: letta-archiveupdaterequest
- name: AssistantMessage
  property_count: 11
  slug: letta-assistantmessage
- name: AssistantMessageListResult
  property_count: 6
  slug: letta-assistantmessagelistresult
- name: Audio
  property_count: 1
  slug: letta-audio
- name: AuthRequest
  property_count: 1
  slug: letta-authrequest
- name: AuthResponse
  property_count: 2
  slug: letta-authresponse
- name: AzureModelSettings
  property_count: 5
  slug: letta-azuremodelsettings
- name: Base64Image
  property_count: 4
  slug: letta-base64image
- name: BasetenModelSettings
  property_count: 4
  slug: letta-basetenmodelsettings
- name: BaseToolRuleSchema
  property_count: 2
  slug: letta-basetoolruleschema
- name: BatchJob
  property_count: 18
  slug: letta-batchjob
- name: BedrockModelSettings
  property_count: 5
  slug: letta-bedrockmodelsettings
- name: BillingContext
  property_count: 3
  slug: letta-billingcontext
- name: Block
  property_count: 19
  slug: letta-block
- name: BlockResponse
  property_count: 19
  slug: letta-blockresponse
- name: BlockSchema
  property_count: 17
  slug: letta-blockschema
- name: BlockUpdate
  property_count: 16
  slug: letta-blockupdate
- name: Body_export_agent
  property_count: 2
  slug: letta-body-export-agent
- name: Body_import_agent
  property_count: 13
  slug: letta-body-import-agent
- name: Body_upload_file_to_folder
  property_count: 1
  slug: letta-body-upload-file-to-folder
- name: Body_upload_file_to_source
  property_count: 1
  slug: letta-body-upload-file-to-source
- name: CancelAgentRunRequest
  property_count: 1
  slug: letta-cancelagentrunrequest
- name: ChatCompletionRequest
  property_count: 11
  slug: letta-chat-completion-request
- name: ChatCompletion
  property_count: 8
  slug: letta-chat-completion
- name: ChatCompletion
  property_count: 8
  slug: letta-chatcompletion
- name: ChatCompletionAssistantMessageParam
  property_count: 7
  slug: letta-chatcompletionassistantmessageparam
- name: ChatCompletionAudio
  property_count: 4
  slug: letta-chatcompletionaudio
- name: ChatCompletionContentPartImageParam
  property_count: 2
  slug: letta-chatcompletioncontentpartimageparam
- name: ChatCompletionContentPartInputAudioParam
  property_count: 2
  slug: letta-chatcompletioncontentpartinputaudioparam
- name: ChatCompletionContentPartRefusalParam
  property_count: 2
  slug: letta-chatcompletioncontentpartrefusalparam
- name: ChatCompletionContentPartTextParam
  property_count: 2
  slug: letta-chatcompletioncontentparttextparam
- name: ChatCompletionDeveloperMessageParam
  property_count: 3
  slug: letta-chatcompletiondevelopermessageparam
- name: ChatCompletionFunctionMessageParam
  property_count: 3
  slug: letta-chatcompletionfunctionmessageparam
- name: ChatCompletionMessage
  property_count: 7
  slug: letta-chatcompletionmessage
- name: ChatCompletionMessageCustomToolCall
  property_count: 3
  slug: letta-chatcompletionmessagecustomtoolcall
- name: ChatCompletionMessageCustomToolCallParam
  property_count: 3
  slug: letta-chatcompletionmessagecustomtoolcallparam
- name: ChatCompletionMessageFunctionToolCall
  property_count: 3
  slug: letta-chatcompletionmessagefunctiontoolcall-input
- name: ChatCompletionMessageFunctionToolCall
  property_count: 3
  slug: letta-chatcompletionmessagefunctiontoolcall-output
- name: ChatCompletionMessageFunctionToolCallParam
  property_count: 3
  slug: letta-chatcompletionmessagefunctiontoolcallparam
- name: ChatCompletionRequest
  property_count: 11
  slug: letta-chatcompletionrequest
- name: ChatCompletionSystemMessageParam
  property_count: 3
  slug: letta-chatcompletionsystemmessageparam
- name: ChatCompletionToolMessageParam
  property_count: 3
  slug: letta-chatcompletiontoolmessageparam
- name: ChatCompletionUserMessageParam
  property_count: 3
  slug: letta-chatcompletionusermessageparam
- name: ChatGPTOAuthModelSettings
  property_count: 5
  slug: letta-chatgptoauthmodelsettings
- name: ChatGPTOAuthReasoning
  property_count: 1
  slug: letta-chatgptoauthreasoning
- name: ChildToolRule
  property_count: 5
  slug: letta-childtoolrule
- name: ChildToolRuleSchema
  property_count: 3
  slug: letta-childtoolruleschema
- name: Choice
  property_count: 4
  slug: letta-choice
- name: ClientSkillSchema
  property_count: 3
  slug: letta-clientskillschema
- name: ClientToolSchema
  property_count: 3
  slug: letta-clienttoolschema
- name: CodeInput
  property_count: 2
  slug: letta-codeinput
- name: CompactionResponse
  property_count: 3
  slug: letta-compactionresponse
- name: CompactionSettings
  property_count: 7
  slug: letta-compactionsettings-input
- name: CompactionSettings
  property_count: 7
  slug: letta-compactionsettings-output
- name: CompactionStats
  property_count: 6
  slug: letta-compactionstats
- name: ComparisonOperator
  property_count: 0
  slug: letta-comparisonoperator
- name: CompletionTokensDetails
  property_count: 4
  slug: letta-completiontokensdetails
- name: CompletionUsage
  property_count: 5
  slug: letta-completionusage
- name: ConditionalToolRule
  property_count: 6
  slug: letta-conditionaltoolrule
- name: ConditionalToolRuleSchema
  property_count: 5
  slug: letta-conditionaltoolruleschema
- name: ContextWindowOverview
  property_count: 23
  slug: letta-contextwindowoverview
- name: ContinueToolRule
  property_count: 3
  slug: letta-continuetoolrule
- name: ConversationMessageRequest
  property_count: 21
  slug: letta-conversation-message-request
- name: Conversation
  property_count: 12
  slug: letta-conversation
- name: ConversationMessageRequest
  property_count: 21
  slug: letta-conversationmessagerequest
- name: CoreMemoryBlockSchema
  property_count: 9
  slug: letta-corememoryblockschema
- name: CreateConversation
  property_count: 4
  slug: letta-create-conversation
- name: CreateAgentRequest
  property_count: 48
  slug: letta-createagentrequest
- name: CreateArchivalMemory
  property_count: 3
  slug: letta-createarchivalmemory
- name: CreateBatch
  property_count: 2
  slug: letta-createbatch
- name: CreateBlock
  property_count: 16
  slug: letta-createblock
- name: CreateConversation
  property_count: 4
  slug: letta-createconversation
- name: CreateMCPServerRequest
  property_count: 2
  slug: letta-createmcpserverrequest
- name: CreateSSEMCPServer
  property_count: 5
  slug: letta-createssemcpserver
- name: CreateStdioMCPServer
  property_count: 4
  slug: letta-createstdiomcpserver
- name: CreateStreamableHTTPMCPServer
  property_count: 5
  slug: letta-createstreamablehttpmcpserver
- name: Custom
  property_count: 2
  slug: letta-custom-input
- name: Custom
  property_count: 2
  slug: letta-custom-output
- name: DeepseekModelSettings
  property_count: 5
  slug: letta-deepseekmodelsettings
- name: DeleteDeploymentResponse
  property_count: 4
  slug: letta-deletedeploymentresponse
- name: DeploymentEntity
  property_count: 6
  slug: letta-deploymententity
- name: DuplicateFileHandling
  property_count: 0
  slug: letta-duplicatefilehandling
- name: DynamicManager
  property_count: 4
  slug: letta-dynamicmanager
- name: DynamicManagerSchema
  property_count: 4
  slug: letta-dynamicmanagerschema
- name: DynamicManagerUpdate
  property_count: 4
  slug: letta-dynamicmanagerupdate
- name: E2BSandboxConfig
  property_count: 3
  slug: letta-e2bsandboxconfig
- name: EmbeddingConfig
  property_count: 10
  slug: letta-embedding-config
- name: EmbeddingModel
  property_count: 15
  slug: letta-embedding-model
- name: EmbeddingConfig
  property_count: 10
  slug: letta-embeddingconfig
- name: EmbeddingModel
  property_count: 15
  slug: letta-embeddingmodel
- name: EventMessage
  property_count: 12
  slug: letta-eventmessage
- name: ExportAgentRequest
  property_count: 3
  slug: letta-exportagentrequest
- name: FeedbackType
  property_count: 0
  slug: letta-feedbacktype
- name: File
  property_count: 2
  slug: letta-file
- name: FileAgentSchema
  property_count: 10
  slug: letta-fileagentschema
- name: FileBlock
  property_count: 23
  slug: letta-fileblock
- name: FileFile
  property_count: 3
  slug: letta-filefile
- name: FileMetadata
  property_count: 16
  slug: letta-filemetadata
- name: FileProcessingStatus
  property_count: 0
  slug: letta-fileprocessingstatus
- name: FileSchema
  property_count: 14
  slug: letta-fileschema
- name: FileStats
  property_count: 3
  slug: letta-filestats
- name: Folder
  property_count: 10
  slug: letta-folder
- name: Function
  property_count: 2
  slug: letta-function-output
- name: FunctionCall
  property_count: 2
  slug: letta-functioncall-input
- name: FunctionCall
  property_count: 2
  slug: letta-functioncall-output
- name: FunctionDefinition
  property_count: 4
  slug: letta-functiondefinition
- name: FunctionTool
  property_count: 2
  slug: letta-functiontool
- name: GeminiThinkingConfig
  property_count: 2
  slug: letta-geminithinkingconfig
- name: GenerateRequest
  property_count: 4
  slug: letta-generaterequest
- name: GenerateResponse
  property_count: 3
  slug: letta-generateresponse
- name: GenerateToolInput
  property_count: 5
  slug: letta-generatetoolinput
- name: GenerateToolOutput
  property_count: 3
  slug: letta-generatetooloutput
- name: GoogleAIModelSettings
  property_count: 6
  slug: letta-googleaimodelsettings
- name: GoogleVertexModelSettings
  property_count: 6
  slug: letta-googlevertexmodelsettings
- name: GroqModelSettings
  property_count: 5
  slug: letta-groqmodelsettings
- name: Group
  property_count: 18
  slug: letta-group
- name: GroupCreate
  property_count: 6
  slug: letta-groupcreate
- name: GroupSchema
  property_count: 7
  slug: letta-groupschema
- name: GroupUpdate
  property_count: 5
  slug: letta-groupupdate
- name: Health
  property_count: 2
  slug: letta-health
- name: HiddenReasoningMessage
  property_count: 12
  slug: letta-hiddenreasoningmessage
- name: HTTPValidationError
  property_count: 1
  slug: letta-httpvalidationerror
- name: Identity
  property_count: 8
  slug: letta-identity
- name: IdentityCreate
  property_count: 7
  slug: letta-identitycreate
- name: IdentityProperty
  property_count: 3
  slug: letta-identityproperty
- name: IdentityPropertyType
  property_count: 0
  slug: letta-identitypropertytype
- name: IdentityType
  property_count: 0
  slug: letta-identitytype
- name: IdentityUpdate
  property_count: 6
  slug: letta-identityupdate
- name: IdentityUpsert
  property_count: 7
  slug: letta-identityupsert
- name: ImageContent
  property_count: 2
  slug: letta-imagecontent
- name: ImageURL
  property_count: 2
  slug: letta-imageurl
- name: ImportedAgentsResponse
  property_count: 1
  slug: letta-importedagentsresponse
- name: InitToolRule
  property_count: 4
  slug: letta-inittoolrule
- name: InputAudio
  property_count: 2
  slug: letta-inputaudio
- name: InternalTemplateAgentCreate
  property_count: 50
  slug: letta-internaltemplateagentcreate
- name: InternalTemplateBlockCreate
  property_count: 16
  slug: letta-internaltemplateblockcreate
- name: InternalTemplateGroupCreate
  property_count: 9
  slug: letta-internaltemplategroupcreate
- name: Job
  property_count: 18
  slug: letta-job
- name: JobStatus
  property_count: 0
  slug: letta-jobstatus
- name: JobType
  property_count: 0
  slug: letta-jobtype
- name: JsonObjectResponseFormat
  property_count: 1
  slug: letta-jsonobjectresponseformat
- name: JsonSchemaResponseFormat
  property_count: 2
  slug: letta-jsonschemaresponseformat
- name: AgentSchema
  property_count: 53
  slug: letta-letta-schemas-agent-file-agentschema
- name: MessageSchema
  property_count: 19
  slug: letta-letta-schemas-agent-file-messageschema
- name: ToolSchema
  property_count: 18
  slug: letta-letta-schemas-agent-file-toolschema
- name: ToolReturn
  property_count: 6
  slug: letta-letta-schemas-letta-message-toolreturn
- name: ToolExecuteRequest
  property_count: 1
  slug: letta-letta-schemas-mcp-server-toolexecuterequest
- name: UpdateSSEMCPServer
  property_count: 5
  slug: letta-letta-schemas-mcp-server-updatessemcpserver
- name: UpdateStdioMCPServer
  property_count: 4
  slug: letta-letta-schemas-mcp-server-updatestdiomcpserver
- name: UpdateStreamableHTTPMCPServer
  property_count: 5
  slug: letta-letta-schemas-mcp-server-updatestreamablehttpmcpserver
- name: UpdateSSEMCPServer
  property_count: 4
  slug: letta-letta-schemas-mcp-updatessemcpserver
- name: UpdateStdioMCPServer
  property_count: 2
  slug: letta-letta-schemas-mcp-updatestdiomcpserver
- name: UpdateStreamableHTTPMCPServer
  property_count: 5
  slug: letta-letta-schemas-mcp-updatestreamablehttpmcpserver
- name: ToolReturn
  property_count: 5
  slug: letta-letta-schemas-message-toolreturn-input
- name: ToolReturn
  property_count: 5
  slug: letta-letta-schemas-message-toolreturn-output
- name: ChatCompletionTokenLogprob
  property_count: 4
  slug: letta-letta-schemas-openai-chat-completion-response-chatcompletion
- name: ChoiceLogprobs
  property_count: 2
  slug: letta-letta-schemas-openai-chat-completion-response-choicelogprobs
- name: TopLogprob
  property_count: 3
  slug: letta-letta-schemas-openai-chat-completion-response-toplogprob
- name: AgentSchema
  property_count: 19
  slug: letta-letta-serialize-schemas-pydantic-agent-schema-agentschema
- name: MessageSchema
  property_count: 10
  slug: letta-letta-serialize-schemas-pydantic-agent-schema-messageschema
- name: ToolSchema
  property_count: 12
  slug: letta-letta-serialize-schemas-pydantic-agent-schema-toolschema
- name: CompactionRequest
  property_count: 1
  slug: letta-letta-server-rest-api-routers-v1-agents-compactionrequest
- name: CompactionRequest
  property_count: 2
  slug: letta-letta-server-rest-api-routers-v1-conversations-compactionreq
- name: ToolExecuteRequest
  property_count: 1
  slug: letta-letta-server-rest-api-routers-v1-tools-toolexecuterequest
- name: LettaAssistantMessageContentUnion
  property_count: 0
  slug: letta-lettaassistantmessagecontentunion
- name: LettaAsyncRequest
  property_count: 17
  slug: letta-lettaasyncrequest
- name: LettaBatchMessages
  property_count: 1
  slug: letta-lettabatchmessages
- name: LettaBatchRequest
  property_count: 17
  slug: letta-lettabatchrequest
- name: LettaErrorMessage
  property_count: 6
  slug: letta-lettaerrormessage
- name: LettaImage
  property_count: 5
  slug: letta-lettaimage
- name: LettaMessageContentUnion
  property_count: 0
  slug: letta-lettamessagecontentunion
- name: LettaMessageUnion
  property_count: 0
  slug: letta-lettamessageunion
- name: LettaPing
  property_count: 10
  slug: letta-lettaping
- name: LettaRequest
  property_count: 16
  slug: letta-lettarequest
- name: LettaRequestConfig
  property_count: 4
  slug: letta-lettarequestconfig
- name: LettaResponse
  property_count: 5
  slug: letta-lettaresponse
- name: LettaStopReason
  property_count: 2
  slug: letta-lettastopreason
- name: LettaStreamingRequest
  property_count: 20
  slug: letta-lettastreamingrequest
- name: LettaStreamingResponse
  property_count: 0
  slug: letta-lettastreamingresponse
- name: LettaToolReturnContentUnion
  property_count: 0
  slug: letta-lettatoolreturncontentunion
- name: LettaUsageStatistics
  property_count: 10
  slug: letta-lettausagestatistics
- name: LettaUserMessageContentUnion
  property_count: 0
  slug: letta-lettausermessagecontentunion
- name: ListDeploymentEntitiesResponse
  property_count: 4
  slug: letta-listdeploymententitiesresponse
- name: LLMConfig
  property_count: 27
  slug: letta-llm-config
- name: LLMConfig
  property_count: 27
  slug: letta-llmconfig
- name: LocalSandboxConfig
  property_count: 4
  slug: letta-localsandboxconfig
- name: ManagerType
  property_count: 0
  slug: letta-managertype
- name: MaxCountPerStepToolRule
  property_count: 4
  slug: letta-maxcountpersteptoolrule
- name: MaxCountPerStepToolRuleSchema
  property_count: 3
  slug: letta-maxcountpersteptoolruleschema
- name: MCPServerSchema
  property_count: 6
  slug: letta-mcpserverschema
- name: MCPServerType
  property_count: 0
  slug: letta-mcpservertype
- name: MCPTool
  property_count: 8
  slug: letta-mcptool
- name: MCPToolHealth
  property_count: 2
  slug: letta-mcptoolhealth
- name: Memory
  property_count: 5
  slug: letta-memory
- name: Message
  property_count: 25
  slug: letta-message
- name: MessageCreate
  property_count: 8
  slug: letta-messagecreate
- name: MessageRole
  property_count: 0
  slug: letta-messagerole
- name: MessageSearchCacheWarmScope
  property_count: 0
  slug: letta-messagesearchcachewarmscope
- name: MessageSearchRequest
  property_count: 10
  slug: letta-messagesearchrequest
- name: MessageSearchResult
  property_count: 5
  slug: letta-messagesearchresult
- name: MessageType
  property_count: 0
  slug: letta-messagetype
- name: ModalSandboxConfig
  property_count: 4
  slug: letta-modalsandboxconfig
- name: Model
  property_count: 31
  slug: letta-model
- name: ModifyApprovalRequest
  property_count: 1
  slug: letta-modifyapprovalrequest
- name: ModifyFeedbackRequest
  property_count: 2
  slug: letta-modifyfeedbackrequest
- name: NpmRequirement
  property_count: 2
  slug: letta-npmrequirement
- name: OmittedReasoningContent
  property_count: 2
  slug: letta-omittedreasoningcontent
- name: ChoiceLogprobs
  property_count: 2
  slug: letta-openai-types-chat-chat-completion-choicelogprobs
- name: Function
  property_count: 2
  slug: letta-openai-types-chat-chat-completion-message-function-tool-call
- name: ChatCompletionTokenLogprob
  property_count: 4
  slug: letta-openai-types-chat-chat-completion-token-logprob-chatcompleti
- name: TopLogprob
  property_count: 3
  slug: letta-openai-types-chat-chat-completion-token-logprob-toplogprob
- name: OpenAIModelSettings
  property_count: 7
  slug: letta-openaimodelsettings
- name: OpenAIReasoning
  property_count: 1
  slug: letta-openaireasoning
- name: OpenRouterModelSettings
  property_count: 5
  slug: letta-openroutermodelsettings
- name: Organization
  property_count: 4
  slug: letta-organization
- name: OrganizationCreate
  property_count: 2
  slug: letta-organizationcreate
- name: OrganizationSourcesStats
  property_count: 4
  slug: letta-organizationsourcesstats
- name: OrganizationUpdate
  property_count: 2
  slug: letta-organizationupdate
- name: PaginatedAgentFiles
  property_count: 3
  slug: letta-paginatedagentfiles
- name: ParameterProperties
  property_count: 2
  slug: letta-parameterproperties
- name: ParametersSchema
  property_count: 3
  slug: letta-parametersschema
- name: ParentToolRule
  property_count: 4
  slug: letta-parenttoolrule
- name: Passage
  property_count: 15
  slug: letta-passage
- name: PassageBatchCreateRequest
  property_count: 1
  slug: letta-passagebatchcreaterequest
- name: PassageCreateRequest
  property_count: 4
  slug: letta-passagecreaterequest
- name: PassageSearchRequest
  property_count: 8
  slug: letta-passagesearchrequest
- name: PassageSearchResult
  property_count: 3
  slug: letta-passagesearchresult
- name: PipRequirement
  property_count: 2
  slug: letta-piprequirement
- name: PromptTokensDetails
  property_count: 2
  slug: letta-prompttokensdetails
- name: Provider
  property_count: 13
  slug: letta-provider
- name: ProviderTrace
  property_count: 17
  slug: letta-provider-trace
- name: ProviderCategory
  property_count: 0
  slug: letta-providercategory
- name: ProviderCheck
  property_count: 6
  slug: letta-providercheck
- name: ProviderCreate
  property_count: 7
  slug: letta-providercreate
- name: ProviderTrace
  property_count: 17
  slug: letta-providertrace
- name: ProviderType
  property_count: 0
  slug: letta-providertype
- name: ProviderUpdate
  property_count: 5
  slug: letta-providerupdate
- name: ReasoningContent
  property_count: 4
  slug: letta-reasoningcontent
- name: ReasoningMessage
  property_count: 13
  slug: letta-reasoningmessage
- name: ReasoningMessageListResult
  property_count: 6
  slug: letta-reasoningmessagelistresult
- name: RedactedReasoningContent
  property_count: 2
  slug: letta-redactedreasoningcontent
- name: RequiredBeforeExitToolRule
  property_count: 3
  slug: letta-requiredbeforeexittoolrule
- name: RequiresApprovalToolRule
  property_count: 3
  slug: letta-requiresapprovaltoolrule
- name: ResetMessagesRequest
  property_count: 1
  slug: letta-resetmessagesrequest
- name: RetrieveStreamRequest
  property_count: 7
  slug: letta-retrievestreamrequest
- name: RoundRobinManager
  property_count: 2
  slug: letta-roundrobinmanager
- name: RoundRobinManagerUpdate
  property_count: 2
  slug: letta-roundrobinmanagerupdate
- name: Run
  property_count: 17
  slug: letta-run
- name: RunMetrics
  property_count: 9
  slug: letta-runmetrics
- name: RunStatus
  property_count: 0
  slug: letta-runstatus
- name: SandboxConfig
  property_count: 7
  slug: letta-sandboxconfig
- name: SandboxConfigCreate
  property_count: 1
  slug: letta-sandboxconfigcreate
- name: SandboxConfigUpdate
  property_count: 1
  slug: letta-sandboxconfigupdate
- name: SandboxEnvironmentVariable
  property_count: 10
  slug: letta-sandboxenvironmentvariable
- name: SandboxEnvironmentVariableCreate
  property_count: 3
  slug: letta-sandboxenvironmentvariablecreate
- name: SandboxEnvironmentVariableUpdate
  property_count: 3
  slug: letta-sandboxenvironmentvariableupdate
- name: SandboxType
  property_count: 0
  slug: letta-sandboxtype
- name: SearchAllMessagesRequest
  property_count: 7
  slug: letta-searchallmessagesrequest
- name: SearchCacheWarmRequest
  property_count: 2
  slug: letta-searchcachewarmrequest
- name: SearchCacheWarmResponse
  property_count: 3
  slug: letta-searchcachewarmresponse
- name: SGLangModelSettings
  property_count: 8
  slug: letta-sglangmodelsettings
- name: SkillSchema
  property_count: 3
  slug: letta-skillschema
- name: SleeptimeManager
  property_count: 3
  slug: letta-sleeptimemanager
- name: SleeptimeManagerSchema
  property_count: 3
  slug: letta-sleeptimemanagerschema
- name: SleeptimeManagerUpdate
  property_count: 3
  slug: letta-sleeptimemanagerupdate
- name: Source
  property_count: 11
  slug: letta-source
- name: SourceCreate
  property_count: 7
  slug: letta-sourcecreate
- name: SourceSchema
  property_count: 8
  slug: letta-sourceschema
- name: SourceStats
  property_count: 5
  slug: letta-sourcestats
- name: SourceUpdate
  property_count: 5
  slug: letta-sourceupdate
- name: SSEMCPServer
  property_count: 7
  slug: letta-ssemcpserver
- name: SSEServerConfig
  property_count: 6
  slug: letta-sseserverconfig
- name: StdioMCPServer
  property_count: 6
  slug: letta-stdiomcpserver
- name: StdioServerConfig
  property_count: 5
  slug: letta-stdioserverconfig
- name: Step
  property_count: 30
  slug: letta-step
- name: StepMetrics
  property_count: 12
  slug: letta-stepmetrics
- name: StepStatus
  property_count: 0
  slug: letta-stepstatus
- name: StopReasonType
  property_count: 0
  slug: letta-stopreasontype
- name: StreamableHTTPMCPServer
  property_count: 7
  slug: letta-streamablehttpmcpserver
- name: StreamableHTTPServerConfig
  property_count: 6
  slug: letta-streamablehttpserverconfig
- name: SummarizedReasoningContent
  property_count: 4
  slug: letta-summarizedreasoningcontent
- name: SummarizedReasoningContentPart
  property_count: 2
  slug: letta-summarizedreasoningcontentpart
- name: SummaryMessage
  property_count: 12
  slug: letta-summarymessage
- name: SupervisorManager
  property_count: 2
  slug: letta-supervisormanager
- name: SupervisorManagerSchema
  property_count: 2
  slug: letta-supervisormanagerschema
- name: SupervisorManagerUpdate
  property_count: 2
  slug: letta-supervisormanagerupdate
- name: SystemMessage
  property_count: 11
  slug: letta-systemmessage
- name: SystemMessageListResult
  property_count: 6
  slug: letta-systemmessagelistresult
- name: TagSchema
  property_count: 1
  slug: letta-tagschema
- name: TerminalToolRule
  property_count: 3
  slug: letta-terminaltoolrule
- name: TextContent
  property_count: 3
  slug: letta-textcontent
- name: TextResponseFormat
  property_count: 1
  slug: letta-textresponseformat
- name: TogetherModelSettings
  property_count: 5
  slug: letta-togethermodelsettings
- name: ToolReturnMessage
  property_count: 16
  slug: letta-tool-return-message
- name: Tool
  property_count: 18
  slug: letta-tool
- name: ToolAnnotations
  property_count: 5
  slug: letta-toolannotations
- name: ToolCall
  property_count: 3
  slug: letta-toolcall
- name: ToolCallContent
  property_count: 5
  slug: letta-toolcallcontent
- name: ToolCallDelta
  property_count: 3
  slug: letta-toolcalldelta
- name: ToolCallMessage
  property_count: 12
  slug: letta-toolcallmessage
- name: ToolCallNode
  property_count: 2
  slug: letta-toolcallnode
- name: ToolCreate
  property_count: 11
  slug: letta-toolcreate
- name: ToolEnvVarSchema
  property_count: 5
  slug: letta-toolenvvarschema
- name: ToolExecutionResult
  property_count: 6
  slug: letta-toolexecutionresult
- name: ToolJSONSchema
  property_count: 5
  slug: letta-tooljsonschema
- name: ToolReturnContent
  property_count: 4
  slug: letta-toolreturncontent
- name: ToolReturnCreate
  property_count: 4
  slug: letta-toolreturncreate
- name: ToolReturnMessage
  property_count: 16
  slug: letta-toolreturnmessage
- name: ToolRunFromSource
  property_count: 9
  slug: letta-toolrunfromsource
- name: ToolSearchRequest
  property_count: 5
  slug: letta-toolsearchrequest
- name: ToolSearchResult
  property_count: 5
  slug: letta-toolsearchresult
- name: ToolType
  property_count: 0
  slug: letta-tooltype
- name: ToolUpdate
  property_count: 12
  slug: letta-toolupdate
- name: TurnTokenData
  property_count: 5
  slug: letta-turntokendata
- name: UpdateConversation
  property_count: 4
  slug: letta-update-conversation
- name: UpdateAgent
  property_count: 37
  slug: letta-updateagent
- name: UpdateAssistantMessage
  property_count: 2
  slug: letta-updateassistantmessage
- name: UpdateConversation
  property_count: 4
  slug: letta-updateconversation
- name: UpdateMCPServerRequest
  property_count: 2
  slug: letta-updatemcpserverrequest
- name: UpdateReasoningMessage
  property_count: 2
  slug: letta-updatereasoningmessage
- name: UpdateSystemMessage
  property_count: 2
  slug: letta-updatesystemmessage
- name: UpdateUserMessage
  property_count: 2
  slug: letta-updateusermessage
- name: UrlImage
  property_count: 2
  slug: letta-urlimage
- name: UsageStatistics
  property_count: 5
  slug: letta-usagestatistics
- name: UsageStatisticsCompletionTokenDetails
  property_count: 1
  slug: letta-usagestatisticscompletiontokendetails
- name: UsageStatisticsPromptTokenDetails
  property_count: 3
  slug: letta-usagestatisticsprompttokendetails
- name: User
  property_count: 5
  slug: letta-user
- name: UserCreate
  property_count: 1
  slug: letta-usercreate
- name: UserMessage
  property_count: 11
  slug: letta-usermessage
- name: UserMessageListResult
  property_count: 6
  slug: letta-usermessagelistresult
- name: UserUpdate
  property_count: 2
  slug: letta-userupdate
- name: ValidationError
  property_count: 3
  slug: letta-validationerror
- name: VectorDBProvider
  property_count: 0
  slug: letta-vectordbprovider
- name: VoiceSleeptimeManager
  property_count: 4
  slug: letta-voicesleeptimemanager
- name: VoiceSleeptimeManagerSchema
  property_count: 4
  slug: letta-voicesleeptimemanagerschema
- name: VoiceSleeptimeManagerUpdate
  property_count: 4
  slug: letta-voicesleeptimemanagerupdate
- name: XAIModelSettings
  property_count: 5
  slug: letta-xaimodelsettings
- name: ZAIModelSettings
  property_count: 6
  slug: letta-zaimodelsettings
- name: ZAIThinking
  property_count: 2
  slug: letta-zaithinking
json_structures:
- name: Letta Agent Structure
  property_count: 0
  slug: letta-agent-structure
- name: Letta Archive Structure
  property_count: 0
  slug: letta-archive-structure
- name: Letta Block Structure
  property_count: 0
  slug: letta-block-structure
- name: Letta Embedding Config Structure
  property_count: 0
  slug: letta-embedding-config-structure
- name: Letta Group Structure
  property_count: 0
  slug: letta-group-structure
- name: Letta Identity Structure
  property_count: 0
  slug: letta-identity-structure
- name: Letta Job Structure
  property_count: 0
  slug: letta-job-structure
- name: Letta Llm Config Structure
  property_count: 0
  slug: letta-llm-config-structure
- name: Letta Message Structure
  property_count: 0
  slug: letta-message-structure
- name: Letta Passage Structure
  property_count: 0
  slug: letta-passage-structure
- name: Letta Provider Structure
  property_count: 0
  slug: letta-provider-structure
- name: Letta Run Structure
  property_count: 0
  slug: letta-run-structure
- name: Letta Source Structure
  property_count: 0
  slug: letta-source-structure
- name: Letta Structure
  property_count: 0
  slug: letta-structure
- name: Letta Tool Structure
  property_count: 0
  slug: letta-tool-structure
jsonld:
- class_count: 35
  name: Letta Context
  property_count: 34
  slug: letta-context
layout: provider
modified: '2026-08-08'
name: Letta
nav: Providers
network: true
overview: 'Letta publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Admin API, Agents API, Archives API, and 38 more. Tagged areas include Artificial Intelligence, Agents, Stateful Agents, Memory, and MemGPT.


  The Letta catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Letta''s developer surface includes CLI, changelog, API reference, authentication, engineering blog, documentation, GitHub presence, and 39 more developer resources.'
plans:
- name: Letta Plans Pricing
  plan_count: 5
  slug: letta-plans-pricing
- name: Letta Price Estimates
  plan_count: 0
  slug: letta-price-estimates
random_paper: 18
rate_limits:
- limit_count: 0
  name: Letta Rate Limits
  slug: letta-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Letta — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: letta-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Letta — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: letta-jsonschema-spectral-rules
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 55.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.37
  coverage:
    artifact_dirs: 44
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 76.9
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 58.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 40
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/letta/letta-2026-07-25T224937.png
security:
- kind: authentication
  name: Letta Authentication
  slug: letta-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Letta Domain Security
  slug: letta-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: letta-create-agent-and-attach-tool
  slug: letta-create-agent-and-attach-tool
  url: https://artifacts.apis.io/letta/skills/letta-create-agent-and-attach-tool.md
- name: letta-create-and-monitor-batch
  slug: letta-create-and-monitor-batch
  url: https://artifacts.apis.io/letta/skills/letta-create-and-monitor-batch.md
- name: letta-create-and-retrieve-identity
  slug: letta-create-and-retrieve-identity
  url: https://artifacts.apis.io/letta/skills/letta-create-and-retrieve-identity.md
slug: letta
tags:
- Artificial Intelligence
- Agents
- Stateful Agents
- Memory
- MemGPT
- Continual Learning
- MCP
- Multi-Agent
- RAG
- Open Source
- Real-Time
website: https://www.letta.com/
---
