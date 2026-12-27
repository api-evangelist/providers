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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 122
  human_in_the_loop: 1
  name: Portkey Agentic Access
  operation_count: 231
  slug: portkey-agentic-access
  summary_line: 231 operations · 122 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Get data points for graphical representation.
  name: Portkey Analytics > Graphs API
  phrasing_intents:
  - id: getAnalyticsGraphsRequests
    intent: Get a requests graph
    question: How many requests went through my workspace in a time range?
  - id: getAnalyticsGraphsCost
    intent: Get a cost graph
    question: What is the total cost of requests in my workspace over a period?
  - id: getAnalyticsGraphsLatency
    intent: Get a latency graph
    question: How responsive are my requests over time?
  - id: getAnalyticsGraphsTokens
    intent: Get a tokens graph
    question: How many tokens are my requests using over time?
  - id: getAnalyticsGraphsUsers
    intent: Get unique user count over time
    question: How many unique users have I had in my workspace over a period?
  - id: getAnalyticsGraphsUsersRequests
    intent: Chart per-user token, cost and error trends
    question: How many tokens and what cost did each user send over time?
  - id: getAnalyticsGraphsErrors
    intent: Get an errors graph
    question: How many errors have my requests returned over time?
  - id: getAnalyticsGraphsErrorsRate
    intent: Get the percentage error rate graph
    question: What percentage of my requests are failing over time?
  phrasing_ops: 17
  slug: portkey-analytics-graphs-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Get grouped metrics for the selected time bucket.
  name: Portkey Analytics > Groups API
  phrasing_intents:
  - id: getAnalyticsGroupsUsers
    intent: Group usage by user
    question: How much did each user cost me in a time window?
  - id: getAnalyticsGroupsAiModels
    intent: Group usage by AI model
    question: Which AI model was most expensive in my workspace?
  - id: getAnalyticsGroupsMetadataByMetadataKey
    intent: Group usage by metadata key
    question: How do I group usage by a custom metadata key?
  phrasing_ops: 3
  slug: portkey-analytics-groups-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Get overall summary for the selected time bucket.
  name: Portkey Analytics > Summary API
  phrasing_intents:
  - id: getAnalyticsSummaryCache
    intent: Get cached analytics summary for a time period
    question: How much did my AI calls cost and how many tokens did they use over a time range?
  phrasing_ops: 1
  slug: portkey-analytics-summary-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Create, List, Retrieve, Update, and Delete your Portkey API keys.
  name: Portkey Api-Keys API
  phrasing_intents:
  - id: postApiKeysByTypeBySubType
    intent: Create an API key
    question: How do I generate a new API key for my organisation?
  - id: getApiKeys
    intent: List API keys
    question: Which API keys exist in my workspace?
  - id: putApiKeysById
    intent: Update an API key
    question: Can I change the scopes or rate limits on an existing API key?
  - id: getApiKeysById
    intent: Get an API key
    question: What scopes and limits does a particular API key have?
  - id: deleteApiKeysById
    intent: Delete an API key
    question: How do I permanently remove an API key?
  - id: postApiKeysByIdRotate
    intent: Rotate an API key
    question: How do I rotate an API key and get a new value?
  phrasing_ops: 6
  slug: portkey-api-keys-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Build Assistants that can call models and use tools.
  name: Portkey Assistants API
  phrasing_intents:
  - id: listAssistants
    intent: List my assistants
    question: Which assistants have I created?
  - id: createAssistant
    intent: Create an assistant
    question: How do I create an assistant that uses a specific model and instructions?
  - id: getAssistant
    intent: Get an assistant
    question: What model and instructions does a particular assistant use?
  - id: modifyAssistant
    intent: Update an assistant
    question: How do I change the instructions of an existing assistant?
  - id: deleteAssistant
    intent: Delete an assistant
    question: Can I delete an assistant I no longer use?
  - id: createThread
    intent: Create a thread
    question: How do I start a new conversation thread?
  - id: getThread
    intent: Get a thread
    question: What messages are in a particular thread?
  - id: modifyThread
    intent: Update a thread
    question: Can I change the metadata on a thread?
  phrasing_ops: 23
  slug: portkey-assistants-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Turn audio into text or text into audio.
  name: Portkey Audio API
  phrasing_intents:
  - id: createSpeech
    intent: Generate speech from text
    question: How do I turn a text prompt into spoken audio?
  - id: createTranscription
    intent: Transcribe an audio file to text
    question: How do I turn a recording into text?
  - id: createTranslation
    intent: Translate a non-English audio file to English text
    question: How do I translate a foreign-language recording into English?
  phrasing_ops: 3
  slug: portkey-audio-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Get audit logs for your Portkey account.
  name: Portkey Audit Logs API
  phrasing_intents:
  - id: getAuditLogs
    intent: List API audit log entries
    question: Who made API calls to my organisation and when?
  phrasing_ops: 1
  slug: portkey-audit-logs-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Create large batches of API requests to run asynchronously.
  name: Portkey Batch API
  phrasing_intents:
  - id: createBatch
    intent: Run a batch of requests from a file
    question: How do I run a batch of requests from an uploaded file?
  - id: listBatches
    intent: List my organization's batches
    question: What batch jobs have I run on my organization?
  - id: getBatchOutput
    intent: Stream the output of a batch
    question: How do I download the results of a batch job as it runs?
  - id: retrieveBatch
    intent: Get a batch job's status
    question: Has my batch job finished, and what status is it in?
  - id: cancelBatch
    intent: Cancel an in-progress batch
    question: Can I stop a batch job that is still running?
  phrasing_ops: 5
  slug: portkey-batch-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Create, List, Retrieve, Update, and Delete collections of prompts.
  name: Portkey Collections API
  phrasing_intents:
  - id: postCollections
    intent: Create a collection
    question: How do I create a new collection?
  - id: getCollections
    intent: List collections in a workspace
    question: Which collections exist in my workspace?
  - id: getCollectionsByCollectionId
    intent: Get a collection's details
    question: What are the details of one collection?
  - id: putCollectionsByCollectionId
    intent: Rename a collection
    question: How do I rename an existing collection?
  - id: deleteCollectionsByCollectionId
    intent: Delete a collection
    question: How do I delete a collection?
  phrasing_ops: 5
  slug: portkey-collections-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Given a prompt, the model will return one or more predicted completions, and can also return the probabilities of alternative tokens at each position.
  name: Portkey Completions API
  phrasing_intents:
  - id: createCompletion
    intent: Generate a text completion
    question: How do I get a model to finish a prompt I give it?
  phrasing_ops: 1
  slug: portkey-completions-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Create, List, Retrieve, and Update your Portkey Configs.
  name: Portkey Configs API
  phrasing_intents:
  - id: listConfigs
    intent: List all configs
    question: Which configs are available in my workspace?
  - id: createConfig
    intent: Create a config
    question: How do I create a new config?
  - id: deleteConfig
    intent: Delete a config
    question: How do I delete a config?
  - id: getConfig
    intent: Get a config
    question: What does a particular config contain?
  - id: updateConfig
    intent: Update a config
    question: How do I change a config's settings?
  - id: listConfigVersions
    intent: List a config's versions
    question: What versions exist for a config?
  phrasing_ops: 6
  slug: portkey-configs-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Get a vector representation of a given input that can be easily consumed by machine learning models and algorithms.
  name: Portkey Embeddings API
  phrasing_intents:
  - id: createEmbedding
    intent: Get vector embeddings for text
    question: How do I turn a piece of text into vector embeddings?
  phrasing_ops: 1
  slug: portkey-embeddings-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Send and Update any feedback.
  name: Portkey Feedback API
  phrasing_intents:
  - id: createFeedback
    intent: Submit feedback on a trace
    question: How do I rate a model's response on a specific trace?
  - id: updateFeedback
    intent: Update existing feedback
    question: Can I change the rating on feedback I already submitted?
  phrasing_ops: 2
  slug: portkey-feedback-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Files are used to upload documents that can be used with features like Assistants and Fine-tuning.
  name: Portkey Files API
  phrasing_intents:
  - id: listFiles
    intent: List uploaded files
    question: Which files have I uploaded to Portkey?
  - id: createFile
    intent: Upload a file for assistants
    question: How do I upload a file so my assistants can use it?
  - id: deleteFile
    intent: Delete an uploaded file
    question: How do I remove a file I uploaded?
  - id: retrieveFile
    intent: Get an uploaded file
    question: What is the status of one of my uploaded files?
  - id: downloadFile
    intent: Download an uploaded file
    question: How do I download the content of an uploaded file?
  phrasing_ops: 5
  slug: portkey-files-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Manage fine-tuning jobs to tailor a model to your specific training data.
  name: Portkey Fine-tuning API
  phrasing_intents:
  - id: listPaginatedFineTuningJobs
    intent: List fine-tuning jobs
    question: Which fine-tuning jobs has my organization run?
  - id: retrieveFineTuningJob
    intent: Get a fine-tuning job
    question: What is the status of a fine-tuning job?
  - id: listFineTuningEvents
    intent: List status updates for a fine-tuning job
    question: How do I see the training progress of a fine-tuning job?
  - id: cancelFineTuningJob
    intent: Cancel a fine-tuning job
    question: Can I stop a fine-tuning job that is still running?
  - id: listFineTuningJobCheckpoints
    intent: List checkpoints of a fine-tuning job
    question: Which checkpoints did a fine-tuning job save?
  phrasing_ops: 5
  slug: portkey-fine-tuning-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: The Finetune API from Portkey — 1 operation(s) for finetune.
  name: Portkey Finetune API
  phrasing_intents:
  - id: createFineTuningJob
    intent: Fine-tune a model
    question: How do I fine-tune a model on my training data?
  phrasing_ops: 1
  slug: portkey-finetune-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Create, List, Retrieve, Update, and Delete prompt Guardrails.
  name: Portkey Guardrails API
  phrasing_intents:
  - id: createGuardrail
    intent: Create a guardrail
    question: How do I block harmful outputs by adding checks and actions?
  - id: listGuardrails
    intent: List guardrails
    question: Which guardrails are set up in my workspace?
  - id: getGuardrail
    intent: Get a guardrail
    question: What checks and actions does a particular guardrail have?
  - id: updateGuardrail
    intent: Update a guardrail
    question: Can I change the checks on an existing guardrail?
  - id: deleteGuardrail
    intent: Delete a guardrail
    question: How do I remove a guardrail I no longer use?
  phrasing_ops: 5
  slug: portkey-guardrails-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Given a prompt and/or an input image, the model will generate a new image.
  name: Portkey Images API
  phrasing_intents:
  - id: createImage
    intent: Generate an image from a text prompt
    question: How do I generate a picture from a text description?
  - id: createImageEdit
    intent: Edit an existing image with a prompt
    question: How do I change part of an existing image with a text prompt?
  - id: createImageVariation
    intent: Create variations of an existing image
    question: How do I get different versions of an existing image?
  phrasing_ops: 3
  slug: portkey-images-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Create, List, Retrieve, Update, and Delete your Portkey Integrations.
  name: Portkey Integrations API
  phrasing_intents:
  - id: getIntegrations
    intent: List AI provider integrations
    question: Which AI provider integrations are set up in my workspace?
  - id: postIntegrations
    intent: Create an AI integration
    question: How do I connect an AI provider to my workspace?
  - id: getIntegrationsBySlug
    intent: Get an AI provider integration
    question: What provider and configurations does a given integration use?
  - id: putIntegrationsBySlug
    intent: Update an AI provider integration
    question: How do I rotate the API key on an existing integration?
  - id: deleteIntegrationsBySlug
    intent: Delete an integration
    question: How do I remove an AI integration I no longer use?
  phrasing_ops: 5
  slug: portkey-integrations-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Manage model access for your Portkey Integrations.
  name: Portkey Integrations > Models API
  phrasing_intents:
  - id: getIntegrationsBySlugModels
    intent: List models available for an integration
    question: Which models can I use with a particular integration?
  - id: putIntegrationsBySlugModels
    intent: Bulk update models for an integration
    question: Can I enable or disable several models in an integration at once?
  - id: deleteIntegrationsBySlugModels
    intent: Remove custom models from an integration
    question: How do I delete custom models I added to an integration?
  phrasing_ops: 3
  slug: portkey-integrations-models-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Manage workspace access for your Portkey Integrations.
  name: Portkey Integrations > Workspaces API
  phrasing_intents:
  - id: getIntegrationsBySlugWorkspaces
    intent: List workspace access for an integration
    question: Which workspaces have access to my integration?
  - id: putIntegrationsBySlugWorkspaces
    intent: Update workspace access for an integration
    question: How do I grant or revoke workspace access for an integration?
  phrasing_ops: 2
  slug: portkey-integrations-workspaces-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Create, List, Retrieve, Update, and Delete labels.
  name: Portkey Labels API
  phrasing_intents:
  - id: createLabel
    intent: Create a label
    question: How do I create a new label for my workspace?
  - id: listLabels
    intent: List labels in a workspace
    question: Which labels exist in my workspace?
  - id: getLabel
    intent: Get a label
    question: How do I look up one label by ID?
  - id: updateLabel
    intent: Update a label
    question: How do I change a label's name or color?
  - id: deleteLabel
    intent: Delete a label
    question: Can I delete a label I no longer use?
  phrasing_ops: 5
  slug: portkey-labels-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Custom Logger to add external logs to Portkey.
  name: Portkey Logs API
  phrasing_intents:
  - id: postLogs
    intent: Submit log entries
    question: How do I send log entries to Portkey for analysis?
  - id: getLogsByLogId
    intent: Get a log entry
    question: How do I fetch one log entry by its ID?
  phrasing_ops: 2
  slug: portkey-logs-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Exports logs service.
  name: Portkey Logs Export API
  phrasing_intents:
  - id: getLogsExportsByExportId
    intent: Get a log export
    question: Has my log export finished yet?
  - id: putLogsExportsByExportId
    intent: Update a log export
    question: Can I change the filters on a log export I already created?
  - id: getLogsExports
    intent: List log exports
    question: Which log exports have I created?
  - id: postLogsExports
    intent: Create a log export
    question: How do I export my logs for a specific time range?
  - id: postLogsExportsByExportIdStart
    intent: Start a log export
    question: How do I kick off a log export that's already set up?
  - id: postLogsExportsByExportIdCancel
    intent: Cancel a log export
    question: Can I stop a log export that's still running?
  - id: getLogsExportsByExportIdDownload
    intent: Download a log export
    question: Where do I download the finished log export?
  phrasing_ops: 7
  slug: portkey-logs-export-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Create, List, Retrieve, Update, and Delete MCP Integrations.
  name: Portkey MCP Integrations API
  phrasing_intents:
  - id: McpIntegrations_create
    intent: Create an MCP integration
    question: How do I connect my MCP server to Portkey?
  - id: McpIntegrations_list
    intent: List MCP integrations
    question: Which MCP integrations are configured for my workspace?
  - id: McpIntegrations_retrieve
    intent: Get an MCP integration
    question: What URL and auth type does a given MCP integration use?
  - id: McpIntegrations_update
    intent: Update an MCP integration
    question: How do I change the URL of an existing MCP integration?
  - id: McpIntegrations_delete
    intent: Delete an MCP integration
    question: How do I remove an MCP integration I no longer use?
  phrasing_ops: 5
  slug: portkey-mcp-integrations-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: List and manage capabilities for MCP Integrations.
  name: Portkey MCP Integrations > Capabilities API
  phrasing_intents:
  - id: McpIntegrationCapabilities_list
    intent: List capabilities of an MCP integration
    question: Which capabilities are enabled on my MCP integration?
  - id: McpIntegrationCapabilities_bulkUpdate
    intent: Update capabilities of an MCP integration
    question: How do I turn on several capabilities on an MCP integration at once?
  phrasing_ops: 2
  slug: portkey-mcp-integrations-capabilities-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Get MCP Integration metadata and sync info.
  name: Portkey MCP Integrations > Metadata API
  phrasing_intents:
  - id: McpIntegrationMetadata_retrieve
    intent: Get an MCP integration's metadata
    question: What metadata is stored for an MCP integration?
  phrasing_ops: 1
  slug: portkey-mcp-integrations-metadata-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Manage workspace access for MCP Integrations.
  name: Portkey MCP Integrations > Workspaces API
  phrasing_intents:
  - id: McpIntegrationWorkspaces_list
    intent: List MCP integration workspaces
    question: Which workspaces are connected to an MCP integration?
  - id: McpIntegrationWorkspaces_bulkUpdate
    intent: Update MCP integration workspaces
    question: How do I update several workspaces of an MCP integration at once?
  phrasing_ops: 2
  slug: portkey-mcp-integrations-workspaces-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Create, List, Retrieve, Update, and Delete MCP Servers (workspace instances of MCP Integrations).
  name: Portkey MCP Servers API
  phrasing_intents:
  - id: McpServers_create
    intent: Create an MCP server
    question: How do I set up a new MCP server for an MCP integration?
  - id: McpServers_list
    intent: List MCP servers in a workspace
    question: Which MCP servers are set up in my workspace?
  - id: McpServers_retrieve
    intent: Get an MCP server
    question: What integration and settings does a given MCP server use?
  - id: McpServers_update
    intent: Update an MCP server
    question: Can I rename an existing MCP server?
  - id: McpServers_delete
    intent: Delete an MCP server
    question: How do I remove an MCP server I no longer use?
  - id: McpServers_test
    intent: Test an MCP server connection
    question: How do I check that my MCP server can reach its integration URL?
  phrasing_ops: 6
  slug: portkey-mcp-servers-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: List and manage capabilities for MCP Servers.
  name: Portkey MCP Servers > Capabilities API
  phrasing_intents:
  - id: McpServerCapabilities_list
    intent: List an MCP server's capabilities
    question: Which MCP capabilities are enabled on my MCP server?
  - id: McpServerCapabilities_bulkUpdate
    intent: Update an MCP server's capabilities
    question: How do I change several MCP capabilities on a server at once?
  phrasing_ops: 2
  slug: portkey-mcp-servers-capabilities-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: List and manage user connections for MCP Servers.
  name: Portkey MCP Servers > Connections API
  phrasing_intents:
  - id: McpServerConnections_list
    intent: List connections on an MCP server
    question: Which MCP server connections exist for my user?
  - id: McpServerConnections_delete
    intent: Delete an MCP server connection
    question: How do I disconnect a user from an MCP server?
  phrasing_ops: 2
  slug: portkey-mcp-servers-connections-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: List and manage user access for MCP Servers.
  name: Portkey MCP Servers > User Access API
  phrasing_intents:
  - id: McpServerUserAccess_list
    intent: List user access to an MCP server
    question: Which users have access to my MCP server?
  - id: McpServerUserAccess_bulkUpdate
    intent: Set user access on an MCP server
    question: How do I grant users access on an MCP server?
  phrasing_ops: 2
  slug: portkey-mcp-servers-user-access-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Model pricing configurations for 2300+ LLMs across 40+ providers
  name: Portkey Model Pricing API
  phrasing_intents:
  - id: getModelPricing
    intent: Get token pricing for a model
    question: How much does one input token cost for a model on a given provider?
  phrasing_ops: 1
  slug: portkey-model-pricing-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: List and describe the various models available in the API.
  name: Portkey Models API
  phrasing_intents:
  - id: listModels
    intent: List models available through Portkey
    question: Which models can I use through Portkey?
  - id: retrieveModel
    intent: Get details of one model
    question: What are the details of a specific model?
  - id: deleteModel
    intent: Delete a fine-tuned model
    question: How do I delete a fine-tuned model?
  phrasing_ops: 3
  slug: portkey-models-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Given a input text, outputs if the model classifies it as potentially harmful.
  name: Portkey Moderations API
  phrasing_intents:
  - id: createModeration
    intent: Moderate text for harmful content
    question: Can I check a piece of text for hate, violence or self-harm?
  phrasing_ops: 1
  slug: portkey-moderations-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Create, List, Retrieve, Update, and Delete prompt partials.
  name: Portkey PromptPartials API
  phrasing_intents:
  - id: createPromptPartial
    intent: Create a prompt partial
    question: How do I save a reusable prompt template?
  - id: listPromptPartials
    intent: List prompt partials
    question: Which reusable prompt partials have I saved?
  - id: getPromptPartial
    intent: Get a prompt partial
    question: What template does a prompt partial contain?
  - id: updatePromptPartial
    intent: Update a prompt partial
    question: How do I change the template of a prompt partial?
  - id: deletePromptPartial
    intent: Delete a prompt partial
    question: How do I delete a prompt partial?
  - id: getPromptPartialVersions
    intent: List versions of a prompt partial
    question: What versions exist for a prompt partial?
  - id: updatePromptPartialDefault
    intent: Set a default version of a prompt partial
    question: How do I make a specific version the default for a prompt partial?
  phrasing_ops: 7
  slug: portkey-promptpartials-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Given a prompt template ID and variables, will run the saved prompt template and return a response.
  name: Portkey Prompts API
  phrasing_intents:
  - id: createPrompt
    intent: Create a saved prompt template
    question: How do I save a reusable prompt template?
  - id: listPrompts
    intent: List saved prompt templates
    question: Which prompt templates have I saved?
  - id: getPrompt
    intent: Get a prompt template
    question: What does a saved prompt template contain?
  - id: updatePrompt
    intent: Update a prompt template or create a new version
    question: How do I change the template of a saved prompt?
  - id: deletePrompt
    intent: Delete a prompt template
    question: How do I remove a saved prompt?
  - id: getPromptVersions
    intent: List all versions of a prompt
    question: What versions exist for a saved prompt?
  - id: getPromptByVersion
    intent: Get one version of a prompt
    question: What does a specific prompt version contain?
  - id: updatePromptVersion
    intent: Label a prompt version
    question: Can I label a version of a saved prompt?
  phrasing_ops: 11
  slug: portkey-prompts-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Create, List, Retrieve, Update, and Delete your Portkey Providers.
  name: Portkey Providers API
  phrasing_intents:
  - id: getProviders
    intent: List AI providers in a workspace
    question: Which AI providers are set up in my Portkey workspace?
  - id: postProviders
    intent: Create an AI provider
    question: How do I add a new AI provider to my workspace?
  - id: getProvidersBySlug
    intent: Get an AI provider
    question: What are the settings of one AI provider?
  - id: putProvidersBySlug
    intent: Update an AI provider
    question: How do I change the rate limits on an existing provider?
  - id: deleteProvidersBySlug
    intent: Delete an AI provider
    question: How do I remove an AI provider from my workspace?
  phrasing_ops: 5
  slug: portkey-providers-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Manage rate limits policies to control request or token rates
  name: Portkey Rate Limits Policies API
  phrasing_intents:
  - id: createRateLimitsPolicy
    intent: Create a rate limiting policy
    question: How do I cap requests per minute for a group of users?
  - id: listRateLimitsPolicies
    intent: List rate limiting policies
    question: Which rate limiting policies are defined in my workspace?
  - id: getRateLimitsPolicy
    intent: Get a rate limits policy
    question: How do I look up a rate limits policy by ID?
  - id: updateRateLimitsPolicy
    intent: Update a rate limiting policy
    question: Can I raise the request limit on an existing rate limits policy?
  - id: deleteRateLimitsPolicy
    intent: Delete a rate limits policy
    question: How do I delete a rate limits policy?
  phrasing_ops: 5
  slug: portkey-rate-limits-policies-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: WebSocket proxy for provider Realtime APIs
  name: Portkey Realtime API
  phrasing_intents:
  - id: connectRealtime
    intent: Connect to the Realtime API
    question: How do I connect to the Realtime API over WebSocket?
  phrasing_ops: 1
  slug: portkey-realtime-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Rerank a list of documents based on their relevance to a query. Supported providers include Cohere, Voyage, Jina, Pinecone, Bedrock, and Azure AI.
  name: Portkey Rerank API
  phrasing_intents:
  - id: createRerank
    intent: Rerank documents by relevance to a query
    question: How do I get the most relevant documents back for a search query?
  phrasing_ops: 1
  slug: portkey-rerank-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: The Responses API from Portkey — 3 operation(s) for responses.
  name: Portkey Responses API
  phrasing_intents:
  - id: createResponse
    intent: Generate a model response to input
    question: How do I get a model to answer a question I send it?
  - id: getResponse
    intent: Get a generated model response
    question: How do I fetch a model response I generated earlier?
  - id: deleteResponse
    intent: Delete a generated model response
    question: How do I delete a model response I no longer need?
  - id: listInputItems
    intent: List the inputs a model response was generated from
    question: Which inputs did the model use to generate a particular response?
  phrasing_ops: 4
  slug: portkey-responses-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Create, List, Retrieve, Update, and Delete secret references to external secret managers.
  name: Portkey Secret-References API
  phrasing_intents:
  - id: listSecretReferences
    intent: List secret references
    question: Which secret references are configured for my organisation?
  - id: createSecretReference
    intent: Create a secret reference
    question: How do I reference a secret stored in a manager like AWS Secrets Manager?
  - id: getSecretReference
    intent: Get a secret reference
    question: What manager type and path does a given secret reference use?
  - id: updateSecretReference
    intent: Update a secret reference
    question: How do I rotate the auth config on an existing secret reference?
  - id: deleteSecretReference
    intent: Delete a secret reference
    question: How do I remove a secret reference I no longer use?
  phrasing_ops: 5
  slug: portkey-secret-references-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Manage usage limits policies to control total usage over time
  name: Portkey Usage Limits Policies API
  phrasing_intents:
  - id: createUsageLimitsPolicy
    intent: Create a usage limits policy
    question: How do I cap total usage cost or token count over a period?
  - id: listUsageLimitsPolicies
    intent: List usage limits policies
    question: Which usage limits policies are set up in my workspace?
  - id: getUsageLimitsPolicy
    intent: Get a usage limits policy
    question: What conditions and limits does a specific usage limits policy have?
  - id: updateUsageLimitsPolicy
    intent: Update a usage limits policy
    question: How do I raise the credit limit on an existing usage limits policy?
  - id: deleteUsageLimitsPolicy
    intent: Archive a usage limits policy
    question: How do I archive a usage limits policy without deleting it?
  - id: listUsageLimitsPolicyEntities
    intent: List entities tracked by a usage limits policy
    question: Which value keys are tracked by a usage limits policy and what are their current usage levels?
  - id: resetUsageLimitsPolicyEntity
    intent: Reset usage for one entity in a usage limits policy
    question: How do I reset the usage counter for a single API key under a usage limits policy?
  phrasing_ops: 7
  slug: portkey-usage-limits-policies-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Create and manage user invites.
  name: Portkey User-invites API
  phrasing_intents:
  - id: Invites_create
    intent: Invite a user to workspaces
    question: How do I invite a new teammate to my organization?
  - id: getAdminUsersInvites
    intent: List user invites
    question: Who has been invited to my organization and what is their status?
  - id: getAdminUsersInvitesByInviteId
    intent: Get a user invite
    question: Has a particular invite been accepted yet?
  - id: deleteAdminUsersInvitesByInviteId
    intent: Revoke a user invite
    question: Can I cancel an invitation before the user accepts it?
  - id: postAdminUsersInvitesByInviteIdResend
    intent: Resend a user invite
    question: Can I send an invitation again after the user lost the link?
  phrasing_ops: 5
  slug: portkey-user-invites-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Create and manage users.
  name: Portkey Users API
  phrasing_intents:
  - id: getAdminUsers
    intent: List admin users
    question: Which users have admin access in my account?
  - id: getAdminUsersByUserId
    intent: Get an admin user
    question: How do I look up one admin user by ID?
  - id: deleteAdminUsersByUserId
    intent: Remove an admin user
    question: How do I remove an admin user?
  - id: putAdminUsersByUserId
    intent: Change an admin user's role
    question: Can I promote or demote an admin user?
  phrasing_ops: 4
  slug: portkey-users-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: The Vector Stores API from Portkey — 8 operation(s) for vector stores.
  name: Portkey Vector Stores API
  phrasing_intents:
  - id: listVectorStores
    intent: List vector stores
    question: Which vector stores have I created?
  - id: createVectorStore
    intent: Create a vector store
    question: How do I create a vector store from my files?
  - id: getVectorStore
    intent: Get a vector store
    question: What files are in a particular vector store?
  - id: modifyVectorStore
    intent: Rename or expire a vector store
    question: How do I rename an existing vector store?
  - id: deleteVectorStore
    intent: Delete a vector store
    question: How do I delete a vector store I no longer use?
  - id: listVectorStoreFiles
    intent: List files in a vector store
    question: Which files are attached to a vector store?
  - id: createVectorStoreFile
    intent: Attach a file to a vector store
    question: How do I add a single file to a vector store?
  - id: getVectorStoreFile
    intent: Get a file in a vector store
    question: What is the status of one file in a vector store?
  phrasing_ops: 13
  slug: portkey-vector-stores-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Create, List, Retrieve, Update, and Delete your Portkey Virtual keys.
  name: Portkey Virtual-keys API
  phrasing_intents:
  - id: getVirtualKeys
    intent: List virtual keys
    question: Which virtual keys have I created?
  - id: postVirtualKeys
    intent: Create a virtual key
    question: How do I create a virtual key for a model deployment?
  - id: getVirtualKeysBySlug
    intent: Get a virtual key
    question: What are the settings of one virtual key?
  - id: putVirtualKeysBySlug
    intent: Update a virtual key
    question: How do I change the usage limits on an existing virtual key?
  - id: deleteVirtualKeysBySlug
    intent: Delete a virtual key
    question: How do I delete a virtual key I no longer need?
  phrasing_ops: 5
  slug: portkey-virtual-keys-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Create and manage workspaces.
  name: Portkey Workspaces API
  phrasing_intents:
  - id: postAdminWorkspaces
    intent: Create a workspace
    question: How do I create a new workspace for my team?
  - id: getAdminWorkspaces
    intent: List admin workspaces
    question: Which workspaces exist in my organisation?
  - id: putAdminWorkspacesByWorkspaceId
    intent: Update a workspace
    question: How do I rename an existing workspace?
  - id: getAdminWorkspacesByWorkspaceId
    intent: Get a workspace
    question: What are the details of one workspace?
  - id: deleteAdminWorkspacesByWorkspaceId
    intent: Delete a workspace
    question: How do I delete a workspace?
  - id: getScimWorkspaces
    intent: List SCIM group to workspace mappings
    question: Which SCIM groups are mapped to which workspaces?
  - id: postScimWorkspaces
    intent: Map a SCIM group to a workspace
    question: How do I sync a SCIM group with a workspace?
  - id: deleteScimWorkspacesByScimWorkspaceGroupId
    intent: Unmap a SCIM group from a workspace
    question: How do I stop a SCIM group from syncing with a workspace?
  phrasing_ops: 8
  slug: portkey-workspaces-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Create and manage workspace members.
  name: Portkey Workspaces > Members API
  phrasing_intents:
  - id: postAdminWorkspacesByWorkspaceIdUsers
    intent: Add members to a workspace
    question: How do I invite new users to a workspace?
  - id: getAdminWorkspacesByWorkspaceIdUsers
    intent: List members of a workspace
    question: Who are the members of a workspace?
  - id: putAdminWorkspacesByWorkspaceIdUsersByUserId
    intent: Change a workspace member's role
    question: How do I promote a member to admin in a workspace?
  - id: deleteAdminWorkspacesByWorkspaceIdUsersByUserId
    intent: Remove a workspace member
    question: How do I remove someone from a workspace?
  - id: getAdminWorkspacesByWorkspaceIdUsersByUserId
    intent: Get a workspace member
    question: What role does a specific user have in a workspace?
  phrasing_ops: 5
  slug: portkey-workspaces-members-api
- baseURL: https://api.portkey.ai/v1
  baseurl_source: declared
  description: Given a list of messages comprising a conversation, the model will return a response.
  name: Portkey Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Chat with a model
    question: How do I send a chat message to a model and get a reply?
  phrasing_ops: 1
  slug: portkey-chat-completions-api
artifact_total: 270
collections:
- collection_type: open
  name: Portkey Analytics > Graphs API
  slug: open-portkey-analytics-graphs-api
- collection_type: open
  name: Portkey Analytics > Graphs Analytics > Groups API
  slug: open-portkey-analytics-groups-api
- collection_type: open
  name: Portkey Analytics > Graphs Analytics > Summary API
  slug: open-portkey-analytics-summary-api
- collection_type: open
  name: Portkey Analytics > Graphs Api-Keys API
  slug: open-portkey-api-keys-api
- collection_type: open
  name: Portkey Analytics > Graphs Assistants API
  slug: open-portkey-assistants-api
- collection_type: open
  name: Portkey Analytics > Graphs Audio API
  slug: open-portkey-audio-api
- collection_type: open
  name: Portkey Analytics > Graphs Audit Logs API
  slug: open-portkey-audit-logs-api
- collection_type: open
  name: Portkey Analytics > Graphs Batch API
  slug: open-portkey-batch-api
- collection_type: open
  name: Portkey Analytics > Graphs Chat API
  slug: open-portkey-chat-api
- collection_type: open
  name: Portkey Analytics > Graphs Collections API
  slug: open-portkey-collections-api
- collection_type: open
  name: Portkey Analytics > Graphs Completions API
  slug: open-portkey-completions-api
- collection_type: open
  name: Portkey Analytics > Graphs Configs API
  slug: open-portkey-configs-api
- collection_type: open
  name: Portkey Analytics > Graphs Embeddings API
  slug: open-portkey-embeddings-api
- collection_type: open
  name: Portkey Analytics > Graphs Feedback API
  slug: open-portkey-feedback-api
- collection_type: open
  name: Portkey Analytics > Graphs Files API
  slug: open-portkey-files-api
- collection_type: open
  name: Portkey Analytics > Graphs Fine-tuning API
  slug: open-portkey-fine-tuning-api
- collection_type: open
  name: Portkey Analytics > Graphs Finetune API
  slug: open-portkey-finetune-api
- collection_type: open
  name: Portkey Analytics > Graphs Guardrails API
  slug: open-portkey-guardrails-api
- collection_type: open
  name: Portkey Analytics > Graphs Images API
  slug: open-portkey-images-api
- collection_type: open
  name: Portkey Analytics > Graphs Integrations API
  slug: open-portkey-integrations-api
- collection_type: open
  name: Portkey Analytics > Graphs Integrations > Models API
  slug: open-portkey-integrations-models-api
- collection_type: open
  name: Portkey Analytics > Graphs Integrations > Workspaces API
  slug: open-portkey-integrations-workspaces-api
- collection_type: open
  name: Portkey Analytics > Graphs Labels API
  slug: open-portkey-labels-api
- collection_type: open
  name: Portkey Analytics > Graphs Logs API
  slug: open-portkey-logs-api
- collection_type: open
  name: Portkey Analytics > Graphs Logs Export API
  slug: open-portkey-logs-export-api
- collection_type: open
  name: Portkey Analytics > Graphs MCP Integrations API
  slug: open-portkey-mcp-integrations-api
- collection_type: open
  name: Portkey Analytics > Graphs MCP Integrations > Capabilities API
  slug: open-portkey-mcp-integrations-capabilities-api
- collection_type: open
  name: Portkey Analytics > Graphs MCP Integrations > Metadata API
  slug: open-portkey-mcp-integrations-metadata-api
- collection_type: open
  name: Portkey Analytics > Graphs MCP Integrations > Workspaces API
  slug: open-portkey-mcp-integrations-workspaces-api
- collection_type: open
  name: Portkey Analytics > Graphs MCP Servers API
  slug: open-portkey-mcp-servers-api
- collection_type: open
  name: Portkey Analytics > Graphs MCP Servers > Capabilities API
  slug: open-portkey-mcp-servers-capabilities-api
- collection_type: open
  name: Portkey Analytics > Graphs MCP Servers > Connections API
  slug: open-portkey-mcp-servers-connections-api
- collection_type: open
  name: Portkey Analytics > Graphs MCP Servers > User Access API
  slug: open-portkey-mcp-servers-user-access-api
- collection_type: open
  name: Portkey Analytics > Graphs Model Pricing API
  slug: open-portkey-model-pricing-api
- collection_type: open
  name: Portkey Analytics > Graphs Models API
  slug: open-portkey-models-api
- collection_type: open
  name: Portkey Analytics > Graphs Moderations API
  slug: open-portkey-moderations-api
- collection_type: open
  name: Portkey Analytics > Graphs PromptPartials API
  slug: open-portkey-promptpartials-api
- collection_type: open
  name: Portkey Analytics > Graphs Prompts API
  slug: open-portkey-prompts-api
- collection_type: open
  name: Portkey Analytics > Graphs Providers API
  slug: open-portkey-providers-api
- collection_type: open
  name: Portkey Analytics > Graphs Rate Limits Policies API
  slug: open-portkey-rate-limits-policies-api
- collection_type: open
  name: Portkey Analytics > Graphs Realtime API
  slug: open-portkey-realtime-api
- collection_type: open
  name: Portkey Analytics > Graphs Rerank API
  slug: open-portkey-rerank-api
- collection_type: open
  name: Portkey Analytics > Graphs Responses API
  slug: open-portkey-responses-api
- collection_type: open
  name: Portkey Analytics > Graphs Secret-References API
  slug: open-portkey-secret-references-api
- collection_type: open
  name: Portkey Analytics > Graphs Usage Limits Policies API
  slug: open-portkey-usage-limits-policies-api
- collection_type: open
  name: Portkey Analytics > Graphs User-invites API
  slug: open-portkey-user-invites-api
- collection_type: open
  name: Portkey Analytics > Graphs Users API
  slug: open-portkey-users-api
- collection_type: open
  name: Portkey Analytics > Graphs Vector Stores API
  slug: open-portkey-vector-stores-api
- collection_type: open
  name: Portkey Analytics > Graphs Virtual-keys API
  slug: open-portkey-virtual-keys-api
- collection_type: open
  name: Portkey Analytics > Graphs Workspaces API
  slug: open-portkey-workspaces-api
- collection_type: open
  name: Portkey Analytics > Graphs Workspaces > Members API
  slug: open-portkey-workspaces-members-api
- collection_type: open
  name: Portkey API
  slug: open-portkey
common:
- group: design
  href: https://artifacts.apis.io/portkey/rules/portkey-rules.yml
  title: ''
  type: Spectral
  url: rules/portkey-rules.yml
- group: design
  href: https://artifacts.apis.io/portkey/json-ld/portkey-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/portkey-context.jsonld
- group: design
  href: https://artifacts.apis.io/portkey/vocabulary/portkey-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/portkey-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/portkey/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/portkey/data-model/portkey-data-model.yml
  title: ''
  type: DataModel
  url: data-model/portkey-data-model.yml
- group: operate
  href: https://artifacts.apis.io/portkey/changelog/portkey-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/portkey-changelog.yml
- group: design
  href: https://artifacts.apis.io/portkey/errors/portkey-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/portkey-problem-types.yml
- group: design
  href: https://artifacts.apis.io/portkey/conformance/portkey-conformance.yml
  title: ''
  type: Conformance
  url: conformance/portkey-conformance.yml
- group: other
  href: https://artifacts.apis.io/portkey/overlays/portkey-analytics-graphs-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/portkey-analytics-graphs-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/portkey/llms/portkey-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/portkey-llms.txt
- group: agent
  href: https://artifacts.apis.io/portkey/well-known/portkey-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/portkey-well-known.yml
- group: other
  href: https://artifacts.apis.io/portkey/hosts/portkey-hosts.yml
  title: ''
  type: Hosts
  url: hosts/portkey-hosts.yml
- group: build
  href: https://artifacts.apis.io/portkey/integrations/portkey-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/portkey-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/portkey/vendors/portkey-vendors.yml
  title: ''
  type: Vendors
  url: vendors/portkey-vendors.yml
- group: build
  href: https://artifacts.apis.io/portkey/packages/portkey-packages.yml
  title: ''
  type: Packages
  url: packages/portkey-packages.yml
- group: commercial
  href: https://artifacts.apis.io/portkey/finops/portkey-finops.yml
  title: ''
  type: FinOps
  url: finops/portkey-finops.yml
- group: operate
  href: https://artifacts.apis.io/portkey/rate-limits/portkey-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/portkey-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://portkey.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/portkey/plans/portkey-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/portkey-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/portkey/capabilities/portkey-capability-edges.yml
  title: Portkey Business Capability Map
  type: CapabilityMap
  url: capabilities/portkey-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/portkey/agentic-access/portkey-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/portkey-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/portkey/security/portkey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portkey-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/portkey/authentication/portkey-authentication.yml
  title: ''
  type: Authentication
  url: authentication/portkey-authentication.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/Portkey-AI/cli
- group: company
  title: Production Stack for Gen AI Builders|Portkey
  type: Website
  url: https://portkey.ai/
- group: docs
  title: What is Portkey? - Portkey Docs
  type: Documentation
  url: https://portkey.ai/docs/introduction/what-is-portkey
- group: build
  title: Integrations - Portkey Docs
  type: Integrations
  url: https://portkey.ai/docs/integrations/ecosystem
- group: operate
  title: July - Portkey Docs
  type: ChangeLog
  url: https://portkey.ai/docs/changelog/2025/july
- group: company
  title: LLMs in Prod Blog ● Portkey
  type: Blog
  url: https://portkey.ai/blog
- group: operate
  title: Portkey AI status
  type: StatusPage
  url: https://status.portkey.ai/
- group: commercial
  title: Portkey | Control Panel for Production AI
  type: Pricing
  url: https://portkey.ai/pricing
- group: commercial
  title: Privacy Policy | Portkey
  type: PrivacyPolicy
  url: https://portkey.ai/privacy-policy
- group: commercial
  title: Portkey | Control Panel for Production AI
  type: TermsOfService
  url: https://portkey.ai/terms
- group: start
  title: Portkey Login
  type: Login
  url: https://new.portkey.ai/login
- group: start
  title: Getting Started with AI Gateway - Portkey Docs
  type: GettingStarted
  url: https://portkey.ai/docs/guides/getting-started/getting-started-with-ai-gateway
- group: docs
  title: Portkey API Reference - Chat
  type: APIReference
  url: https://portkey.ai/docs/api-reference/inference-api/chat
- group: docs
  title: Portkey Admin API Reference
  type: APIReference
  url: https://portkey.ai/docs/api-reference/admin-api/introduction
- group: docs
  title: Portkey OpenAPI Specification
  type: OpenAPI
  url: https://github.com/Portkey-AI/openapi
- group: build
  title: Portkey AI Gateway - Open Source
  type: GitHubOrg
  url: https://github.com/Portkey-AI/gateway
- group: build
  title: Portkey Python SDK - GitHub
  type: GitHubOrg
  url: https://github.com/Portkey-AI/portkey-python-sdk
- group: build
  title: Portkey Node.js SDK - GitHub
  type: GitHubOrg
  url: https://github.com/Portkey-AI/portkey-node-sdk
- group: build
  title: portkey-ai - PyPI
  type: PythonPackage
  url: https://pypi.org/project/portkey-ai/
- group: build
  title: portkey-ai - npm
  type: NodePackage
  url: https://www.npmjs.com/package/portkey-ai
- group: build
  title: Portkey SDK Client - Portkey Docs
  type: SDKs
  url: https://portkey.ai/docs/api-reference/portkey-sdk-client
- group: operate
  title: Developer Forum - Portkey Docs
  type: Forums
  url: https://portkey.ai/docs/support/developer-forum
- group: auth
  title: Enterprise-grade Security and Compliance - Portkey
  type: Security
  url: https://portkey.ai/features/security-compliance
- group: other
  title: Enterprise-grade AI Gateway - Portkey
  type: Features
  url: https://portkey.ai/features/ai-gateway
- group: other
  title: Full-stack Observability for AI Apps - Portkey
  type: Observability
  url: https://portkey.ai/features/observability
- group: other
  title: Safeguard Your AI Requests with Guardrails - Portkey
  type: Guardrails
  url: https://portkey.ai/features/guardrails
- group: docs
  title: Guardrails - Portkey Docs
  type: Documentation
  url: https://portkey.ai/docs/product/guardrails
- group: other
  title: Supported Providers - Portkey Docs
  type: Providers
  url: https://portkey.ai/docs/api-reference/inference-api/supported-providers
- group: company
  title: Portkey AI on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/portkey-ai
- group: other
  href: https://artifacts.apis.io/portkey/compliance/portkey-compliance.yml
  title: ''
  type: Attestations
  url: compliance/portkey-compliance.yml
created: '2025-08-19'
description: Portkey delivers a comprehensive production stack tailored for generative AI teams, combining an AI Gateway, full‑stack observability, robust guardrails, governance tools, and prompt management into a single, unified platform. Enterprises can securely access more than 1,600 large language models through a single API, simplifying integration and allowing developers to concentrate on building innovative applications rather than handling model logistics. The service emphasizes enterprise‑grade security, compliance, and scalability, making it suitable for production workloads across diverse industries.
finops:
- has_sources: true
  method: derived
  name: Portkey Finops
  primary_unit: subscription
  service_category: ''
  slug: portkey-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/portkey.png
json_schemas:
- name: ApiKeyObjectList
  property_count: 3
  slug: portkey-api-key-object-list
- name: ApiKeyObject
  property_count: 20
  slug: portkey-api-key-object
- name: Assistant
  property_count: 13
  slug: portkey-assistant-object
- name: AuditLogObjectList
  property_count: 3
  slug: portkey-audit-log-object-list
- name: Batch
  property_count: 20
  slug: portkey-batch
- name: Bedrock Params
  property_count: 8
  slug: portkey-bedrock-batch-job
- name: Bedrock Params
  property_count: 8
  slug: portkey-bedrock-finetune-job
- name: BulkUpdateMcpIntegrationCapabilities
  property_count: 1
  slug: portkey-bulk-update-mcp-integration-capabilities
- name: BulkUpdateMcpIntegrationWorkspaces
  property_count: 3
  slug: portkey-bulk-update-mcp-integration-workspaces
- name: BulkUpdateMcpServerCapabilities
  property_count: 1
  slug: portkey-bulk-update-mcp-server-capabilities
- name: BulkUpdateMcpServerUserAccess
  property_count: 2
  slug: portkey-bulk-update-mcp-server-user-access
- name: BulkUpdateModelsRequest
  property_count: 2
  slug: portkey-bulk-update-models-request
- name: BulkUpdateWorkspacesRequest
  property_count: 5
  slug: portkey-bulk-update-workspaces-request
- name: CollectionWithChildCollections
  property_count: 10
  slug: portkey-collection-with-child-collections
- name: CollectionWithDetails
  property_count: 10
  slug: portkey-collection-with-details
- name: CreateApiKeyObject
  property_count: 12
  slug: portkey-create-api-key-object
- name: CreateAssistantRequest
  property_count: 10
  slug: portkey-create-assistant-request
- name: CreateChatCompletionRequest
  property_count: 24
  slug: portkey-create-chat-completion-request
- name: CreateChatCompletionResponse
  property_count: 7
  slug: portkey-create-chat-completion-response
- name: CreateCompletionRequest
  property_count: 18
  slug: portkey-create-completion-request
- name: CreateCompletionResponse
  property_count: 7
  slug: portkey-create-completion-response
- name: CreateEmbeddingRequest
  property_count: 5
  slug: portkey-create-embedding-request
- name: CreateEmbeddingResponse
  property_count: 4
  slug: portkey-create-embedding-response
- name: CreateFileRequest
  property_count: 2
  slug: portkey-create-file-request
- name: CreateGuardrailRequest
  property_count: 5
  slug: portkey-create-guardrail-request
- name: CreateGuardrailResponse
  property_count: 3
  slug: portkey-create-guardrail-response
- name: CreateImageEditRequest
  property_count: 8
  slug: portkey-create-image-edit-request
- name: CreateImageRequest
  property_count: 8
  slug: portkey-create-image-request
- name: CreateImageVariationRequest
  property_count: 6
  slug: portkey-create-image-variation-request
- name: CreateIntegrationRequest
  property_count: 10
  slug: portkey-create-integration-request
- name: CreateInvite
  property_count: 4
  slug: portkey-create-invite
- name: CreateLabelRequest
  property_count: 5
  slug: portkey-create-label-request
- name: CreateLabelResponse
  property_count: 1
  slug: portkey-create-label-response
- name: CreateMcpIntegration
  property_count: 9
  slug: portkey-create-mcp-integration
- name: CreateMcpServer
  property_count: 5
  slug: portkey-create-mcp-server
- name: CreateModerationRequest
  property_count: 2
  slug: portkey-create-moderation-request
- name: CreateModerationResponse
  property_count: 3
  slug: portkey-create-moderation-response
- name: CreatePolicyResponse
  property_count: 2
  slug: portkey-create-policy-response
- name: CreateRateLimitsPolicyRequest
  property_count: 8
  slug: portkey-create-rate-limits-policy-request
- name: CreateRerankRequest
  property_count: 10
  slug: portkey-create-rerank-request
- name: CreateRerankResponse
  property_count: 6
  slug: portkey-create-rerank-response
- name: CreateResponse
  property_count: 18
  slug: portkey-create-response
- name: CreateRunRequest
  property_count: 16
  slug: portkey-create-run-request
- name: CreateSecretReferenceRequest
  property_count: 11
  slug: portkey-create-secret-reference-request
- name: CreateSpeechRequest
  property_count: 5
  slug: portkey-create-speech-request
- name: CreateThreadAndRunRequest
  property_count: 16
  slug: portkey-create-thread-and-run-request
- name: CreateTranscriptionRequest
  property_count: 7
  slug: portkey-create-transcription-request
- name: CreateTranscriptionResponseJson
  property_count: 1
  slug: portkey-create-transcription-response-json
- name: CreateTranscriptionResponseVerboseJson
  property_count: 5
  slug: portkey-create-transcription-response-verbose-json
- name: CreateTranslationRequest
  property_count: 5
  slug: portkey-create-translation-request
- name: CreateTranslationResponseVerboseJson
  property_count: 4
  slug: portkey-create-translation-response-verbose-json
- name: CreateUsageLimitsPolicyRequest
  property_count: 9
  slug: portkey-create-usage-limits-policy-request
- name: CreateVectorStoreFileBatchRequest
  property_count: 2
  slug: portkey-create-vector-store-file-batch-request
- name: CreateVectorStoreRequest
  property_count: 5
  slug: portkey-create-vector-store-request
- name: CustomLog
  property_count: 3
  slug: portkey-custom-log
- name: DeleteFileResponse
  property_count: 3
  slug: portkey-delete-file-response
- name: DeleteModelResponse
  property_count: 3
  slug: portkey-delete-model-response
- name: ExportItem
  property_count: 11
  slug: portkey-export-item
- name: ExportListResponse
  property_count: 3
  slug: portkey-export-list-response
- name: ExportTaskResponse
  property_count: 2
  slug: portkey-export-task-response
- name: FeedbackRequest
  property_count: 4
  slug: portkey-feedback-request
- name: FeedbackResponse
  property_count: 3
  slug: portkey-feedback-response
- name: FeedbackUpdateRequest
  property_count: 3
  slug: portkey-feedback-update-request
- name: FineTuningJob
  property_count: 17
  slug: portkey-fine-tuning-job
- name: GenerationsFilterSchema
  property_count: 23
  slug: portkey-generations-filter-schema
- name: GuardrailDetails
  property_count: 12
  slug: portkey-guardrail-details
- name: ImagesResponse
  property_count: 2
  slug: portkey-images-response
- name: IntegrationDetailResponse
  property_count: 16
  slug: portkey-integration-detail-response
- name: IntegrationList
  property_count: 10
  slug: portkey-integration-list
- name: IntegrationWorkspacesResponse
  property_count: 2
  slug: portkey-integration-workspaces-response
- name: InviteList
  property_count: 3
  slug: portkey-invite-list
- name: Invite
  property_count: 9
  slug: portkey-invite
- name: Label
  property_count: 10
  slug: portkey-label
- name: ListBatchesResponse
  property_count: 5
  slug: portkey-list-batches-response
- name: ListFilesResponse
  property_count: 2
  slug: portkey-list-files-response
- name: ListFineTuningJobCheckpointsResponse
  property_count: 5
  slug: portkey-list-fine-tuning-job-checkpoints-response
- name: ListFineTuningJobEventsResponse
  property_count: 2
  slug: portkey-list-fine-tuning-job-events-response
- name: ListGuardrailsResponse
  property_count: 2
  slug: portkey-list-guardrails-response
- name: ListLabelsResponse
  property_count: 2
  slug: portkey-list-labels-response
- name: ListModelsResponse
  property_count: 2
  slug: portkey-list-models-response
- name: ListPaginatedFineTuningJobsResponse
  property_count: 3
  slug: portkey-list-paginated-fine-tuning-jobs-response
- name: LogExportsRequestedData
  property_count: 0
  slug: portkey-log-exports-requested-data
- name: LogObject
  property_count: 9
  slug: portkey-log-object
- name: McpIntegrationCapabilitiesBulkUpdateResponse
  property_count: 1
  slug: portkey-mcp-integration-capabilities-bulk-update-response
- name: McpIntegrationCapabilitiesListResponse
  property_count: 4
  slug: portkey-mcp-integration-capabilities-list-response
- name: McpIntegrationCreateResponse
  property_count: 2
  slug: portkey-mcp-integration-create-response
- name: McpIntegrationListResponse
  property_count: 3
  slug: portkey-mcp-integration-list-response
- name: McpIntegrationMetadata
  property_count: 7
  slug: portkey-mcp-integration-metadata
- name: McpIntegration
  property_count: 15
  slug: portkey-mcp-integration
- name: McpIntegrationWorkspacesLegacyResponse
  property_count: 2
  slug: portkey-mcp-integration-workspaces-legacy-response
- name: McpIntegrationWorkspacesListResponse
  property_count: 3
  slug: portkey-mcp-integration-workspaces-list-response
- name: McpServerCapabilitiesBulkUpdateResponse
  property_count: 1
  slug: portkey-mcp-server-capabilities-bulk-update-response
- name: McpServerCapabilitiesListResponse
  property_count: 4
  slug: portkey-mcp-server-capabilities-list-response
- name: McpServerConnectionDeleteResponse
  property_count: 1
  slug: portkey-mcp-server-connection-delete-response
- name: McpServerConnectionsListResponse
  property_count: 3
  slug: portkey-mcp-server-connections-list-response
- name: McpServerCreateResponse
  property_count: 2
  slug: portkey-mcp-server-create-response
- name: McpServerListResponse
  property_count: 2
  slug: portkey-mcp-server-list-response
- name: McpServer
  property_count: 9
  slug: portkey-mcp-server
- name: McpServerTestResponse
  property_count: 6
  slug: portkey-mcp-server-test-response
- name: McpServerUserAccessBulkUpdateResponse
  property_count: 1
  slug: portkey-mcp-server-user-access-bulk-update-response
- name: McpServerUserAccessListResponse
  property_count: 4
  slug: portkey-mcp-server-user-access-list-response
- name: The message object
  property_count: 14
  slug: portkey-message-object
- name: ModelPricingConfig
  property_count: 4
  slug: portkey-model-pricing-config
- name: Model
  property_count: 4
  slug: portkey-model
- name: OpenAI Params
  property_count: 4
  slug: portkey-open-aibatch-job
- name: OpenAIFile
  property_count: 8
  slug: portkey-open-aifile
- name: OpenAI Params
  property_count: 5
  slug: portkey-open-aifinetune-job
- name: Portkey Params
  property_count: 10
  slug: portkey-portkey-batch-job
- name: Portkey Params
  property_count: 10
  slug: portkey-portkey-finetune-job
- name: PromptPartial
  property_count: 11
  slug: portkey-prompt-partial
- name: PromptPartialSummary
  property_count: 8
  slug: portkey-prompt-partial-summary
- name: PromptPartialVersion
  property_count: 9
  slug: portkey-prompt-partial-version
- name: Prompt
  property_count: 21
  slug: portkey-prompt
- name: PromptVersionSummary
  property_count: 9
  slug: portkey-prompt-version-summary
- name: Providers
  property_count: 11
  slug: portkey-providers
- name: RateLimits
  property_count: 3
  slug: portkey-rate-limits
- name: ResponseItemList
  property_count: 5
  slug: portkey-response-item-list
- name: Response
  property_count: 23
  slug: portkey-response
- name: ResponseStreamEvent
  property_count: 0
  slug: portkey-response-stream-event
- name: RotateApiKeyRequest
  property_count: 1
  slug: portkey-rotate-api-key-request
- name: RotateApiKeyResponse
  property_count: 3
  slug: portkey-rotate-api-key-response
- name: A run on a thread
  property_count: 27
  slug: portkey-run-object
- name: ScimWorkspaceMapping
  property_count: 5
  slug: portkey-scim-workspace-mapping
- name: SecretMapping
  property_count: 3
  slug: portkey-secret-mapping
- name: SecretReferenceDetailResponse
  property_count: 16
  slug: portkey-secret-reference-detail-response
- name: SecretReferenceListItem
  property_count: 8
  slug: portkey-secret-reference-list-item
- name: SuccessInvite
  property_count: 2
  slug: portkey-success-invite
- name: UpdateApiKeyObject
  property_count: 10
  slug: portkey-update-api-key-object
- name: UpdateExportResponse
  property_count: 3
  slug: portkey-update-export-response
- name: UpdateGuardrailRequest
  property_count: 3
  slug: portkey-update-guardrail-request
- name: UpdateGuardrailResponse
  property_count: 3
  slug: portkey-update-guardrail-response
- name: UpdateIntegrationRequest
  property_count: 5
  slug: portkey-update-integration-request
- name: UpdateLabelRequest
  property_count: 3
  slug: portkey-update-label-request
- name: UpdateMcpIntegration
  property_count: 6
  slug: portkey-update-mcp-integration
- name: UpdateMcpServer
  property_count: 2
  slug: portkey-update-mcp-server
- name: UpdateSecretReferenceRequest
  property_count: 8
  slug: portkey-update-secret-reference-request
- name: UpdateUsageLimitsPolicyRequest
  property_count: 5
  slug: portkey-update-usage-limits-policy-request
- name: UpdateVectorStoreRequest
  property_count: 3
  slug: portkey-update-vector-store-request
- name: UsageLimitsPolicyEntityListResponse
  property_count: 3
  slug: portkey-usage-limits-policy-entity-list-response
- name: UsageLimitsPolicyListResponse
  property_count: 3
  slug: portkey-usage-limits-policy-list-response
- name: UsageLimitsPolicyResponse
  property_count: 15
  slug: portkey-usage-limits-policy-response
- name: UsageLimits
  property_count: 6
  slug: portkey-usage-limits
- name: UserList
  property_count: 3
  slug: portkey-user-list
- name: User
  property_count: 9
  slug: portkey-user
- name: Vector store file batch
  property_count: 6
  slug: portkey-vector-store-file-batch-object
- name: Vector store files
  property_count: 8
  slug: portkey-vector-store-file-object
- name: Vector store
  property_count: 11
  slug: portkey-vector-store-object
- name: Vertex Params
  property_count: 7
  slug: portkey-vertex-batch-job
- name: VirtualKeys
  property_count: 12
  slug: portkey-virtual-keys
- name: WorkspaceList
  property_count: 3
  slug: portkey-workspace-list
- name: WorkspaceMemberList
  property_count: 3
  slug: portkey-workspace-member-list
- name: WorkspaceMember
  property_count: 13
  slug: portkey-workspace-member
- name: Workspace
  property_count: 9
  slug: portkey-workspace
- name: WorkspaceWithUsers
  property_count: 10
  slug: portkey-workspace-with-users
jsonld:
- class_count: 120
  name: Portkey Context
  property_count: 195
  slug: portkey-context
layout: provider
modified: '2026-05-19'
name: Portkey
nav: Providers
network: true
overview: 'Portkey publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including Analytics > Graphs API, Analytics > Groups API, Analytics > Summary API, and 48 more. Tagged areas include AI Gateway, Gateways, Governance, Guardrails, and Observability.


  The Portkey catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Portkey''s developer surface includes changelog, pricing, authentication, documentation, engineering blog, getting-started guide, API reference, and 46 more developer resources.'
plans:
- name: Portkey Plans Pricing
  plan_count: 4
  slug: portkey-plans-pricing
- name: Portkey Price Estimates
  plan_count: 0
  slug: portkey-price-estimates
random_paper: 22
rate_limits:
- limit_count: 11
  name: Portkey Rate Limits
  slug: portkey-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Portkey API Rules
  rule_count: 68
  severity_counts:
    error: 46
    hint: 0
    info: 5
    warn: 17
  slug: portkey-rules
score:
  band: strong
  composite: 65.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.61
  coverage:
    artifact_dirs: 42
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 70.8
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 76.2
  previous_composite: 65.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 51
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
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/portkey/portkey-2026-06-20T191938.png
security:
- kind: authentication
  name: Portkey Authentication
  slug: portkey-authentication
  summary_line: apiKey/http · 6 schemes
- kind: domain-security
  name: Portkey Domain Security
  slug: portkey-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: portkey-batch-execute-and-retrieve
  slug: portkey-batch-execute-and-retrieve
  url: https://artifacts.apis.io/portkey/skills/portkey-batch-execute-and-retrieve.md
- name: portkey-create-collection
  slug: portkey-create-collection
  url: https://artifacts.apis.io/portkey/skills/portkey-create-collection.md
- name: portkey-create-integration
  slug: portkey-create-integration
  url: https://artifacts.apis.io/portkey/skills/portkey-create-integration.md
- name: portkey-logs-create-and-fetch
  slug: portkey-logs-create-and-fetch
  url: https://artifacts.apis.io/portkey/skills/portkey-logs-create-and-fetch.md
slug: portkey
tags:
- AI Gateway
- Gateways
- Governance
- Guardrails
- Observability
- Prompt Management
website: https://portkey.ai/
---
