---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 69.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 182
  human_in_the_loop: 3
  name: Orq.ai Agentic Access
  operation_count: 330
  slug: orq-agentic-access
  summary_line: 330 operations · 182 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Agent Feedback API from Orq.ai — 1 operation(s) for agent feedback.
  name: Orq.ai Agent Feedback API
  phrasing_intents:
  - id: SubmitFeedback
    intent: Report a problem or request a feature
    question: How do I report a bug or missing feature in the Orq.ai SDK?
  phrasing_ops: 1
  slug: orq-agent-feedback-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Run agents on a cron cadence. Minimum firing interval is 1 hour.
  name: Orq.ai Agent Schedules API
  phrasing_intents:
  - id: list-agent-schedules
    intent: List an agent's schedules
    question: Which schedules are attached to my agent?
  - id: create-agent-schedule
    intent: Schedule an agent to run on a cron cadence
    question: How do I make an agent run on a cron schedule?
  - id: delete-agent-schedule
    intent: Delete an agent schedule
    question: How do I stop an agent schedule permanently?
  - id: retrieve-agent-schedule
    intent: Get one agent schedule
    question: What cron expression and payload does a specific schedule use?
  - id: update-agent-schedule
    intent: Change an agent schedule
    question: Can I change the cron expression of an existing schedule?
  - id: trigger-agent-schedule
    intent: Run an agent schedule now
    question: Can I trigger an agent schedule immediately instead of waiting for its next run?
  phrasing_ops: 6
  slug: orq-agent-schedules-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Agents API from Orq.ai — 12 operation(s) for agents.
  name: Orq.ai Agents API
  phrasing_intents:
  - id: CreateAgentRequest
    intent: Create an agent
    question: How do I create an agent with its own model and instructions?
  - id: ListAgents
    intent: List agents in the workspace
    question: Which agents exist in my workspace?
  - id: CreateAgentResponseRequest
    intent: Send a message to an agent
    question: How do I ask an agent a question and get its full response?
  - id: GetAgentResponse
    intent: Get an agent's response
    question: What did an agent say in a completed task?
  - id: DeleteAgent
    intent: Delete an agent
    question: How do I permanently remove an agent?
  - id: RetrieveAgentRequest
    intent: Get an agent's configuration
    question: What model, tools and knowledge bases does an agent have?
  - id: UpdateAgent
    intent: Update an agent's configuration
    question: Can I change an agent's model or instructions after it's created?
  - id: InvokeAgent
    intent: Invoke an agent task
    question: How do I ask an agent to perform a task with a message?
  phrasing_ops: 18
  slug: orq-agents-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: 'Alerts evaluate a Reporting API metric on a fixed interval and fire notifications through notifiers when the value breaches a threshold. Each breach opens a trigger that tracks the incident until the '
  name: Orq.ai Alerts API
  phrasing_intents:
  - id: AlertList
    intent: List project alerts
    question: Which alerts have been raised in my project?
  - id: AlertCreate
    intent: Create a threshold alert
    question: How do I get notified when a metric crosses a threshold?
  - id: AlertGet
    intent: Retrieve an alert
    question: What query and condition does a particular alert use?
  - id: AlertDelete
    intent: Delete an alert
    question: How do I permanently remove an alert?
  - id: AlertUpdate
    intent: Update an alert's query, condition or notifiers
    question: Can I change the query or condition of an existing alert?
  - id: AlertListTriggers
    intent: List an alert's trigger history
    question: When did an alert last breach its threshold?
  - id: AlertListTriggerEvents
    intent: List events recorded while a trigger was open
    question: What values were seen while a trigger was open?
  phrasing_ops: 7
  slug: orq-alerts-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Annotation queues collect spans for human review.
  name: Orq.ai Annotation Queues API
  phrasing_intents:
  - id: ListAnnotationQueues
    intent: List annotation queues
    question: Which annotation queues exist in my workspace?
  - id: CreateAnnotationQueue
    intent: Create an annotation queue
    question: How do I create a new annotation queue for a project?
  - id: RetrieveAnnotationQueue
    intent: Get an annotation queue
    question: What are the details of one annotation queue?
  - id: DeleteAnnotationQueue
    intent: Delete an annotation queue
    question: How do I delete an annotation queue and everything in it?
  - id: UpdateAnnotationQueue
    intent: Update an annotation queue
    question: Can I rename an existing annotation queue?
  - id: ClearAnnotationQueue
    intent: Clear all items from an annotation queue
    question: How do I empty an annotation queue without deleting it?
  - id: ListAnnotationQueueItems
    intent: List items in an annotation queue
    question: What spans are waiting in a particular annotation queue?
  - id: AddAnnotationQueueItems
    intent: Add spans to an annotation queue
    question: How do I add spans to an annotation queue?
  phrasing_ops: 10
  slug: orq-annotation-queues-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Annotations API from Orq.ai — 1 operation(s) for annotations.
  name: Orq.ai Annotations API
  phrasing_intents:
  - id: CreateAnnotation
    intent: Annotate a span with a review
    question: How do I attach a human review annotation to a span?
  - id: DeleteAnnotation
    intent: Remove annotations from a span
    question: How do I remove a review annotation from a span?
  phrasing_ops: 2
  slug: orq-annotations-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  conformant_ops: 1
  description: API keys authenticate programmatic access to the workspace. They expose opaque tokens, per-domain access grants, and budget and rate-limit constraints.
  name: Orq.ai API keys API
  phrasing_intents:
  - id: ApiKeyList
    intent: List API keys
    question: Which API keys exist in my workspace?
  - id: ApiKeyCreate
    intent: Create an API key
    question: How do I mint a new API key for my AI agents?
  - id: ApiKeyListCapabilities
    intent: List the permission domains
    question: What permission domains can I grant to an API key?
  - id: ApiKeyDelete
    intent: Delete an API key
    question: How do I revoke an API key permanently?
  - id: ApiKeyGet
    intent: Retrieve an API key
    question: What are the details of a specific API key?
  - id: ApiKeyUpdate
    intent: Update an API key
    question: Can I rename an existing API key?
  phrasing_ops: 6
  slug: orq-api-keys-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Audio API from Orq.ai — 3 operation(s) for audio.
  name: Orq.ai Audio API
  phrasing_intents:
  - id: createSpeech
    intent: Generate audio from text
    question: How do I turn a script into spoken audio?
  - id: createTranscription
    intent: Transcribe audio into text
    question: How do I turn a recording into written text?
  - id: createTranslation
    intent: Translate foreign audio into English text
    question: How do I translate a non-English recording into English?
  phrasing_ops: 3
  slug: orq-audio-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Audit logs record workspace entity changes and access-relevant events.
  name: Orq.ai Audit Logs API
  phrasing_intents:
  - id: AuditLogQuery
    intent: Query audit logs
    question: Who changed what in my workspace and when?
  phrasing_ops: 1
  slug: orq-audit-logs-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: 'Budgets govern spend, token usage, and request rate across six scopes: workspace, project, identity, API key, provider, and model. Every applicable budget is enforced, and the most restrictive limit a'
  name: Orq.ai Budgets API
  phrasing_intents:
  - id: BudgetList
    intent: List budgets
    question: Which budgets exist in my workspace?
  - id: BudgetCreate
    intent: Create a budget
    question: How do I cap how much my team spends on AI tokens?
  - id: BudgetGet
    intent: Retrieve a budget
    question: What limits and expiration does a given budget have?
  - id: BudgetDelete
    intent: Delete a budget
    question: How do I permanently remove a budget?
  - id: BudgetUpdate
    intent: Update a budget's limits or expiration
    question: How do I raise the token limit on an existing budget?
  - id: BudgetResetConsumption
    intent: Reset a budget's current-period counters
    question: How do I clear a budget's cost and token counters for the current period?
  phrasing_ops: 6
  slug: orq-budgets-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Split text into smaller chunks for retrieval and generation workflows.
  name: Orq.ai Chunking API
  phrasing_intents:
  - id: parse
    intent: Split text into RAG chunks
    question: How do I split a long document into chunks for retrieval-augmented generation?
  phrasing_ops: 1
  slug: orq-chunking-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Beta. Run typed classification questions against a classify model.
  name: Orq.ai Classify API
  phrasing_intents:
  - id: CreateClassify
    intent: Classify text or images against questions (deprecated)
    question: How do I get structured answers to questions about my content with the deprecated classify endpoint?
  phrasing_ops: 1
  slug: orq-classify-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Completions API from Orq.ai — 1 operation(s) for completions.
  name: Orq.ai Completions API
  phrasing_intents:
  - id: createCompletion
    intent: Generate a text completion with a legacy model
    question: How do I get a legacy model to finish a prompt I give it?
  phrasing_ops: 1
  slug: orq-completions-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Datasets API from Orq.ai — 5 operation(s) for datasets.
  name: Orq.ai Datasets API
  phrasing_intents:
  - id: ListDatasets
    intent: List datasets in the workspace
    question: Which datasets exist in my workspace?
  - id: CreateDataset
    intent: Create a dataset
    question: How do I create a new dataset for training?
  - id: RetrieveDataset
    intent: Get a dataset
    question: What are the details of one dataset?
  - id: UpdateDataset
    intent: Rename or move a dataset
    question: Can I rename a dataset?
  - id: DeleteDataset
    intent: Delete a dataset and its datapoints
    question: Can I permanently delete a whole dataset with all its datapoints?
  - id: ListDatasetDatapoints
    intent: List datapoints in a dataset
    question: What datapoints are in a dataset?
  - id: CreateDatasetItem
    intent: Add a datapoint to a dataset
    question: How do I add a new example datapoint to a dataset?
  - id: RetrieveDatapoint
    intent: Get a datapoint from a dataset
    question: What inputs and output does one datapoint have?
  phrasing_ops: 11
  slug: orq-datasets-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Beta. Run classification decisions with the classify contract.
  name: Orq.ai Decisions API
  phrasing_intents:
  - id: CreateDecisions
    intent: Evaluate content against named questions
    question: How do I get structured answers and probabilities for a batch of questions?
  phrasing_ops: 1
  slug: orq-decisions-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Deployments API from Orq.ai — 5 operation(s) for deployments.
  name: Orq.ai Deployments API
  phrasing_intents:
  - id: DeploymentInvoke
    intent: Invoke a deployment with a payload
    question: How do I send a prompt to an agent deployment and get its response back?
  - id: Deployments
    intent: List agent deployments
    question: Which agent deployments do I have set up?
  - id: DeploymentGetConfig
    intent: Get a deployment's configuration
    question: What system prompt and routing does a deployment use?
  - id: DeploymentStream
    intent: Stream a deployment's generation
    question: Can I stream the model's output token by token as it generates?
  - id: ListDeploymentVersions
    intent: List versions of a deployment
    question: What saved versions exist for a deployment?
  phrasing_ops: 5
  slug: orq-deployments-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Embeddings API from Orq.ai — 1 operation(s) for embeddings.
  name: Orq.ai Embeddings API
  phrasing_intents:
  - id: createEmbedding
    intent: Create vector embeddings for text
    question: How do I turn a piece of text into vector embeddings for ML?
  phrasing_ops: 1
  slug: orq-embeddings-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Run an evaluator against a conversation and its result
  name: Orq.ai Evals API
  phrasing_intents:
  - id: GetEvals
    intent: List evaluators in the workspace
    question: Which evaluators exist in my workspace?
  - id: CreateEval
    intent: Create an evaluator
    question: How do I set up a new evaluator?
  - id: GetEval
    intent: Get an evaluator's full config
    question: What type, owner and metadata does a specific evaluator have?
  - id: DeleteEval
    intent: Delete an evaluator
    question: How do I delete an evaluator?
  - id: UpdateEval
    intent: Update an evaluator
    question: Can I change an existing evaluator's prompt or model?
  - id: DuplicateEval
    intent: Copy an evaluator under a new key
    question: How do I make a copy of an existing evaluator?
  - id: ListEvalVersions
    intent: List an evaluator's version history
    question: What versions has an evaluator had?
  - id: GetEvalVersion
    intent: Get one version of an evaluator
    question: Can I fetch a specific version of an evaluator?
  phrasing_ops: 9
  slug: orq-evals-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Feedback API from Orq.ai — 2 operation(s) for feedback.
  name: Orq.ai Feedback API
  phrasing_intents:
  - id: postV2FeedbackRemove
    intent: Remove a feedback item
    question: How do I remove a feedback item from a trace?
  - id: postV2Feedback
    intent: Submit feedback on a property
    question: How do I rate a specific property of a trace's output?
  phrasing_ops: 2
  slug: orq-feedback-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: File upload and retrieval operations.
  name: Orq.ai Files API
  phrasing_intents:
  - id: FileList
    intent: List files in my account
    question: Which files have I uploaded to orq.ai?
  - id: FileUpload
    intent: Upload a file
    question: How do I upload a document so I can use it with Deployments?
  - id: FileContent
    intent: Download a file's content
    question: How do I download the actual content of a file?
  - id: FileGet
    intent: Get a file's details
    question: What purpose and size does a particular file have?
  - id: FileDelete
    intent: Delete a file
    question: How do I permanently delete a file and its content?
  - id: FileUpdate
    intent: Rename a file
    question: How do I change the display name of an existing file?
  phrasing_ops: 6
  slug: orq-files-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Guardrail Rules conditionally enforce evaluators and plugins for AI Gateway traffic. Rules may be scoped to a project or the whole workspace.
  name: Orq.ai Guardrail Rules API
  phrasing_intents:
  - id: GuardrailRuleList
    intent: List guardrail rules
    question: Which guardrail rules are configured in my project?
  - id: GuardrailRuleCreate
    intent: Create a guardrail rule
    question: How do I create a guardrail rule that blocks certain prompt patterns?
  - id: GuardrailRuleListUsedGuardrails
    intent: List guardrails referenced by rules
    question: Which guardrail types are my guardrail rules using?
  - id: GuardrailRuleGet
    intent: Retrieve a guardrail rule
    question: How do I read one guardrail rule by its ID?
  - id: GuardrailRuleDelete
    intent: Delete a guardrail rule
    question: How do I permanently delete a guardrail rule?
  - id: GuardrailRuleUpdate
    intent: Update a guardrail rule
    question: Can I disable a guardrail rule without deleting it?
  phrasing_ops: 6
  slug: orq-guardrail-rules-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Hub items are reusable templates available to a workspace.
  name: Orq.ai Hub API
  phrasing_intents:
  - id: HubSearch
    intent: Search hub items
    question: How do I find a prompt or model in the hub?
  - id: HubGet
    intent: Get a hub item
    question: How do I look up one hub item?
  phrasing_ops: 2
  slug: orq-hub-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Human Review Sets API from Orq.ai — 2 operation(s) for human review sets.
  name: Orq.ai Human Review Sets API
  phrasing_intents:
  - id: getV2HumanEvalSets
    intent: List human review sets (deprecated)
    question: Are human review sets still supported?
  - id: postV2HumanEvalSets
    intent: Create a human review set (deprecated)
    question: Can I still create human review sets?
  - id: getV2HumanEvalSetsById
    intent: Get a human review set (deprecated)
    question: Can I fetch one human review set by ID?
  - id: patchV2HumanEvalSetsById
    intent: Update a human review set (deprecated)
    question: Can I edit a human review set?
  - id: deleteV2HumanEvalSetsById
    intent: Delete a human review set (deprecated)
    question: Can I delete a human review set?
  phrasing_ops: 5
  slug: orq-human-review-sets-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Identities represent end users from your system for usage and engagement tracking.
  name: Orq.ai Identities API
  phrasing_intents:
  - id: ListIdentities
    intent: List identities in the workspace
    question: Which identities exist in my workspace?
  - id: CreateIdentity
    intent: Create an identity
    question: How do I add a new identity to my workspace?
  - id: RetrieveIdentity
    intent: Get an identity's details
    question: What are the details of a specific identity?
  - id: DeleteIdentity
    intent: Delete an identity
    question: How do I permanently remove an identity?
  - id: UpdateIdentity
    intent: Update an identity
    question: Can I change an identity's email or avatar?
  phrasing_ops: 5
  slug: orq-identities-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Images API from Orq.ai — 3 operation(s) for images.
  name: Orq.ai Images API
  phrasing_intents:
  - id: createImage
    intent: Generate an image from a text prompt
    question: How do I generate a picture from a text description?
  - id: createImageEdit
    intent: Edit an existing image with a prompt
    question: How do I change part of an existing image using text?
  - id: createImageVariation
    intent: Create variations of an existing image
    question: How do I get different versions of an image I already have?
  phrasing_ops: 3
  slug: orq-images-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Create and manage knowledge bases used by agents and retrieval workflows.
  name: Orq.ai Knowledge Bases API
  phrasing_intents:
  - id: ListKnowledgeBases
    intent: List knowledge bases
    question: Which knowledge bases do I have?
  - id: CreateKnowledge
    intent: Create a knowledge base
    question: How do I create an internal knowledge base?
  - id: GetOneKnowledge
    intent: Retrieve a knowledge base
    question: What settings does a particular knowledge base have?
  - id: DeleteKnowledge
    intent: Delete a knowledge base
    question: What happens to datasources and chunks when I delete a knowledge base?
  - id: UpdateKnowledge
    intent: Update a knowledge base
    question: Can I rename a knowledge base?
  - id: ListDatasources
    intent: List datasources in a knowledge base
    question: Which datasources are in a knowledge base?
  - id: CreateDatasource
    intent: Create a datasource in a knowledge base
    question: How do I add a file to a knowledge base?
  - id: PreviewDatasourceChunks
    intent: Preview chunks a file would produce
    question: How would a file be split into chunks before I create a datasource?
  phrasing_ops: 23
  slug: orq-knowledge-bases-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: OpenTelemetry log query API. Search, filter, aggregate, and facet log records ingested via OTLP.
  name: Orq.ai Logs API
  phrasing_intents:
  - id: AggregateLogs
    intent: Count logs by severity over time
    question: How many error logs did my service emit each hour?
  - id: ListLogFacets
    intent: List the log facet hierarchy
    question: Which attribute families and keys are most common in my logs?
  - id: ListLogFacetValues
    intent: List distinct values of a facet field
    question: What unique values appear in a particular log field?
  - id: ListLogFields
    intent: List all queryable log fields
    question: Which fields can I filter or sort logs by?
  - id: FindLogPatterns
    intent: Find stable log patterns
    question: Can I find recurring error templates in my logs?
  - id: QueryLogs
    intent: Run an OQL log query
    question: Can I run an OQL pipeline to filter logs by severity and body?
  - id: SearchLogs
    intent: Search log records with filters
    question: How do I find log records that contain a free-text phrase?
  - id: GetLog
    intent: Get a single log record
    question: How do I fetch one log record by its ULID?
  phrasing_ops: 10
  slug: orq-logs-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Management keys are workspace-scoped credentials that authenticate programmatic access to workspace administration surfaces (API keys, budgets). Unlike project-scoped API keys, a management key always
  name: Orq.ai Management keys API
  phrasing_intents:
  - id: ManagementKeyList
    intent: List management keys
    question: Which management keys exist in my workspace?
  - id: ManagementKeyCreate
    intent: Create a management key
    question: How do I mint a new management key for my workspace?
  - id: ManagementKeyListCapabilities
    intent: List the management capability catalog
    question: What permission domains can a management key be granted?
  - id: ManagementKeyGet
    intent: Retrieve a management key
    question: What status and permission mode does a given management key have?
  - id: ManagementKeyDelete
    intent: Delete a management key
    question: How do I permanently delete a management key?
  - id: ManagementKeyUpdate
    intent: Update a management key
    question: Can I rename a management key or change its permission mode?
  phrasing_ops: 6
  slug: orq-management-keys-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Register upstream MCP servers, discover and sync their tools, and assemble gateways that expose a curated tool surface to MCP clients.
  name: Orq.ai MCP Gateway API
  phrasing_intents:
  - id: McpGatewayList
    intent: List MCP gateways in the workspace
    question: Which MCP gateways expose my upstream servers?
  - id: McpGatewayCreate
    intent: Create an MCP gateway
    question: How do I create a gateway that exposes my synced servers?
  - id: McpGatewayListTools
    intent: List tools exposed by a gateway
    question: What tools does a particular gateway expose?
  - id: McpGatewayGet
    intent: Get an MCP gateway
    question: What are the details of one MCP gateway?
  - id: McpGatewayDelete
    intent: Delete an MCP gateway
    question: How do I remove a gateway from my workspace?
  - id: McpGatewayUpdate
    intent: Update an MCP gateway
    question: Can I rename an existing gateway or change its description?
  - id: McpServerList
    intent: List MCP servers in the workspace
    question: Which upstream MCP servers are configured?
  - id: McpServerCreate
    intent: Create an MCP server
    question: How do I connect an upstream MCP server to my workspace?
  phrasing_ops: 13
  slug: orq-mcp-gateway-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Create and manage memory stores, memories, and memory documents.
  name: Orq.ai Memory Stores API
  phrasing_intents:
  - id: GetAllMemoryStores
    intent: List memory stores in a workspace
    question: Which memory stores exist in my workspace?
  - id: CreateMemoryStore
    intent: Create a memory store
    question: How do I create a new memory store to hold memories?
  - id: RetrieveMemoryStore
    intent: Get a memory store's configuration
    question: What embedding config and path does a memory store use?
  - id: DeleteMemoryStore
    intent: Delete a memory store and its memories
    question: How do I permanently delete a memory store?
  - id: UpdateMemoryStore
    intent: Update a memory store's configuration
    question: Can I move a memory store to another project?
  - id: GetAllMemories
    intent: List memories in a memory store
    question: What memories are stored in a memory store?
  - id: CreateMemory
    intent: Add a memory to a memory store
    question: How do I store a memory about an entity in a memory store?
  - id: RetrieveMemory
    intent: Get one memory from a memory store
    question: What are the details of a specific memory in a memory store?
  phrasing_ops: 15
  slug: orq-memory-stores-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  conformant_ops: 0
  description: 'Browse the orq.ai model catalog: every model orq offers, across every provider, with pricing, capabilities and benchmark data. List endpoints only return models that are not deprecated. This API is pu'
  name: Orq.ai Model Catalog API
  phrasing_intents:
  - id: ModelCatalogList
    intent: List every model in the catalog
    question: Which models does orq offer?
  - id: ModelCatalogListOfferings
    intent: List offerings of one base model
    question: What provider offerings exist for a base model like claude-opus-4-7?
  - id: ModelCatalogGet
    intent: Retrieve a model catalog entry
    question: What details are stored for one model catalog entry?
  phrasing_ops: 3
  slug: orq-model-catalog-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: List models available through the AI Router.
  name: Orq.ai Models API
  phrasing_intents:
  - id: ModelList
    intent: List all models in the workspace
    question: Which models are available to my workspace, including custom ones?
  - id: ModelCreate
    intent: Create a custom model from a provider configuration
    question: How do I register a custom model backed by my own provider credentials?
  - id: ModelCreateAwsBedrock
    intent: Register an AWS Bedrock inference profile as a custom model
    question: Can I register an AWS Bedrock model without storing credentials?
  - id: ModelValidateAwsBedrock
    intent: Validate an AWS Bedrock inference profile
    question: Can I check that my Bedrock inference profile ARN and credentials work before registering it?
  - id: ModelUpdateAwsBedrock
    intent: Update an AWS Bedrock custom model
    question: Can I change the region or max tokens on a Bedrock model?
  - id: ModelAzureFoundryDeployments
    intent: List Azure Foundry deployments under a resource
    question: Which Azure Foundry deployments are available under my resource?
  - id: ModelLiteLLMImport
    intent: Bulk-import LiteLLM model definitions
    question: Can I bulk-import LiteLLM model definitions into the workspace garden?
  - id: ModelListLitellm
    intent: List models from the configured LiteLLM instance
    question: What models does my configured LiteLLM instance expose?
  phrasing_ops: 17
  slug: orq-models-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Moderations API from Orq.ai — 1 operation(s) for moderations.
  name: Orq.ai Moderations API
  phrasing_intents:
  - id: createModeration
    intent: Moderate text for policy violations
    question: How do I check a piece of text for content policy violations?
  phrasing_ops: 1
  slug: orq-moderations-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Monitors are custom observability dashboards for traces, runtime metrics, and logs. Each monitor holds widgets that chart one telemetry query. List the metrics, operations, and dimensions available to
  name: Orq.ai Monitors API
  phrasing_intents:
  - id: MonitorList
    intent: List custom observability monitors
    question: Which custom dashboards have I created in orq?
  - id: MonitorCreate
    intent: Create a custom observability dashboard
    question: How do I build a custom dashboard for a project?
  - id: MonitorListPresets
    intent: List built-in monitor templates
    question: What built-in dashboard templates are available?
  - id: MonitorGet
    intent: Retrieve a monitor
    question: How do I view the widgets on one monitor?
  - id: MonitorDelete
    intent: Delete a monitor
    question: How do I permanently delete a custom dashboard?
  - id: MonitorUpdate
    intent: Update a monitor's widgets or metadata
    question: Can I change the default time range on an existing monitor?
  phrasing_ops: 6
  slug: orq-monitors-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Notifier destinations used to send delivery and workflow notifications.
  name: Orq.ai Notifiers API
  phrasing_intents:
  - id: NotifierList
    intent: List notification destinations
    question: Which email and webhook notifiers are set up for alerts?
  - id: NotifierCreate
    intent: Create a notification destination
    question: How do I get alerts sent to an email address?
  - id: NotifierGet
    intent: Retrieve a notification destination
    question: What type and recipients does a specific notifier have?
  - id: NotifierDelete
    intent: Delete a notification destination
    question: How do I stop notifications going to a notifier?
  - id: NotifierUpdate
    intent: Change a notification destination
    question: How do I change the email recipients on an existing notifier?
  phrasing_ops: 5
  slug: orq-notifiers-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Pii API from Orq.ai — 4 operation(s) for pii.
  name: Orq.ai Pii API
  phrasing_intents:
  - id: PIICapabilities
    intent: List PII detection capabilities
    question: Which PII entity types and regions does the PII detection service support?
  - id: PIIDetect
    intent: Detect personally identifiable information
    question: Does this text contain any personally identifiable information?
  - id: PIIRedact
    intent: Redact personally identifiable information
    question: How do I mask all personally identifiable information in a text?
  - id: PIIRestore
    intent: Restore redacted text
    question: How do I turn placeholders back into the original PII values?
  phrasing_ops: 4
  slug: orq-pii-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Policies API from Orq.ai — 2 operation(s) for policies.
  name: Orq.ai Policies API
  phrasing_intents:
  - id: PolicyList
    intent: List router policies
    question: Which router policies are configured in my project?
  - id: PolicyCreate
    intent: Create a router policy
    question: How do I set up a new router policy with model config and retry settings?
  - id: PolicyDelete
    intent: Delete a router policy
    question: How do I remove a router policy I no longer use?
  - id: PolicyGet
    intent: Get a router policy
    question: What models and limits does a particular policy use?
  - id: PolicyUpdate
    intent: Update a router policy
    question: Can I change just the timeout on an existing policy?
  phrasing_ops: 5
  slug: orq-policies-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Projects organize resources within a workspace
  name: Orq.ai Projects API
  phrasing_intents:
  - id: ProjectList
    intent: List projects in my workspace
    question: Which projects exist in my workspace?
  - id: ProjectCreate
    intent: Create a project
    question: How do I create a new project to organize skills and datasets?
  - id: ProjectGet
    intent: Get a project
    question: What are the details of a specific project?
  - id: ProjectDelete
    intent: Delete a project
    question: How do I delete a project from my workspace?
  - id: ProjectUpdate
    intent: Update a project
    question: Can I rename a project or change its teams?
  phrasing_ops: 5
  slug: orq-projects-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Prompts API from Orq.ai — 4 operation(s) for prompts.
  name: Orq.ai Prompts API
  phrasing_intents:
  - id: GetAllPrompts
    intent: List prompts in the workspace
    question: Which prompts have I saved in orq?
  - id: CreatePrompt
    intent: Create a prompt
    question: How do I save a new prompt with a model and messages?
  - id: GetOnePrompt
    intent: Retrieve a prompt
    question: What model and messages does a saved prompt use?
  - id: UpdatePrompt
    intent: Update a prompt
    question: Can I change the model or messages in an existing prompt?
  - id: DeletePrompt
    intent: Delete a prompt and all its versions
    question: How do I delete a prompt I no longer need?
  - id: ListPromptVersions
    intent: List a prompt's versions
    question: What versions exist for a prompt?
  - id: GetPromptVersion
    intent: Retrieve one prompt version
    question: Can I fetch a specific version of a prompt?
  phrasing_ops: 7
  slug: orq-prompts-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: GenAI reporting API over canonical analytics rollups. Accepts a metric name, time range, grain, group-by, and filters; returns a typed time series and optional totals.
  name: Orq.ai Reporting API
  phrasing_intents:
  - id: ReportingQuery
    intent: Query AI usage and cost metrics
    question: How much did my AI usage cost last month?
  phrasing_ops: 1
  slug: orq-reporting-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Rerank API from Orq.ai — 1 operation(s) for rerank.
  name: Orq.ai Rerank API
  phrasing_intents:
  - id: createRerank
    intent: Rerank documents by relevance to a query
    question: How do I rank a batch of documents against a search query?
  phrasing_ops: 1
  slug: orq-rerank-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Responses API from Orq.ai — 2 operation(s) for responses.
  name: Orq.ai Responses API
  phrasing_intents:
  - id: create-router-response
    intent: Send a prompt and get a model response
    question: How do I send a prompt to an agent and get its answer back?
  - id: retrieve-response
    intent: Get a stored model response
    question: How do I fetch a model response I already created?
  phrasing_ops: 2
  slug: orq-responses-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Router API from Orq.ai — 1 operation(s) for router.
  name: Orq.ai Router API
  phrasing_intents:
  - id: postV2RouterOcr
    intent: Extract text from a document with OCR
    question: How do I extract text from a scanned document while keeping its structure?
  phrasing_ops: 1
  slug: orq-router-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Routing Rules conditionally select models and enforce request plugins for AI Gateway traffic. Rules are evaluated by ascending priority and may be scoped to a project or the whole workspace.
  name: Orq.ai Routing Rules API
  phrasing_intents:
  - id: RoutingRuleList
    intent: List routing rules
    question: Which routing rules are configured for my project?
  - id: RoutingRuleCreate
    intent: Create a routing rule
    question: How do I route requests to a specific model based on an expression?
  - id: RoutingRuleListUsedModels
    intent: List models used by routing rules
    question: Which models are referenced by my routing rules?
  - id: RoutingRuleGet
    intent: Retrieve a routing rule
    question: What does a particular routing rule contain?
  - id: RoutingRuleDelete
    intent: Delete a routing rule
    question: How do I permanently remove a routing rule?
  - id: RoutingRuleUpdate
    intent: Update a routing rule
    question: Can I change the priority of an existing routing rule?
  phrasing_ops: 6
  slug: orq-routing-rules-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Skills are modular instructions you can use to codify processes and conventions
  name: Orq.ai Skills API
  phrasing_intents:
  - id: SkillList
    intent: List reusable skills
    question: Which reusable skills are available in my workspace?
  - id: SkillCreate
    intent: Create a reusable skill
    question: How do I create a reusable skill for my team?
  - id: SkillGet
    intent: Retrieve a skill
    question: How do I read the instructions of a skill?
  - id: SkillDelete
    intent: Delete a skill
    question: How do I delete a skill from my workspace?
  - id: SkillUpdate
    intent: Update a skill
    question: Can I change the instructions of an existing skill?
  phrasing_ops: 5
  slug: orq-skills-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Create and manage workspace Smart Routers. A Smart Router selects a model from an eligible pool for each request according to a quality, balanced, or cost profile.
  name: Orq.ai Smart Routers API
  phrasing_intents:
  - id: SmartRouterList
    intent: List smart routers
    question: Which smart routers are set up in my workspace?
  - id: SmartRouterCreate
    intent: Create a smart router
    question: How do I route requests across several models with a smart router?
  - id: SmartRouterGet
    intent: Get a smart router
    question: What models and routing profile does a smart router use?
  - id: SmartRouterDelete
    intent: Delete a smart router
    question: How do I remove a smart router I no longer use?
  - id: SmartRouterUpdate
    intent: Update a smart router
    question: Can I change the models a smart router pools?
  phrasing_ops: 5
  slug: orq-smart-routers-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Unified query envelope for traces, metrics, and logs. One request shape, one filter dialect, and one response shape per source, validated by a per-source registry.
  name: Orq.ai Telemetry API
  phrasing_intents:
  - id: TelemetryListCapabilities
    intent: List telemetry capabilities
    question: Which metrics, operations and units does the telemetry service support?
  - id: TelemetryListFacetValues
    intent: List facet values for a telemetry field
    question: How do I get the distinct values a telemetry field can take?
  - id: TelemetryQuery
    intent: Query traces, metrics and logs
    question: Can I query traces, metrics and logs in one neutral envelope?
  phrasing_ops: 3
  slug: orq-telemetry-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Threads group related trace invocations and their aggregate usage
  name: Orq.ai Threads API
  phrasing_intents:
  - id: CreateSession
    intent: Create a trace thread
    question: How do I create a trace thread for a billing session?
  - id: GetSessionCount
    intent: Count trace threads
    question: How many trace threads exist in my workspace?
  - id: ListSessions
    intent: List trace threads
    question: Which trace threads exist in my workspace?
  - id: ListSessionTags
    intent: List trace thread tags
    question: What tags are used on trace threads?
  - id: GetSession
    intent: Get a trace thread
    question: How do I look up one trace thread by ID?
  - id: DeleteSession
    intent: Delete a trace thread
    question: How do I delete a trace thread?
  - id: UpdateSession
    intent: Update a trace thread
    question: How do I change the duration of a trace thread?
  phrasing_ops: 7
  slug: orq-threads-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Tools API from Orq.ai — 4 operation(s) for tools.
  name: Orq.ai Tools API
  phrasing_intents:
  - id: GetAllTools
    intent: List all tools in the workspace
    question: What tools are available in my workspace?
  - id: CreateTool
    intent: Create a new tool
    question: How do I add a new tool to the workspace?
  - id: UpdateTool
    intent: Update a tool by id
    question: How do I edit an existing tool?
  - id: DeleteTool
    intent: Delete a tool by id
    question: How do I remove a tool from the workspace?
  - id: RetrieveTool
    intent: Get a tool by id
    question: How do I look up one tool by its id?
  - id: getV2ToolsByToolIdVersions
    intent: List a tool's version history
    question: What versions has a tool had?
  - id: getV2ToolsByToolIdVersionsByVersionId
    intent: Get one version of a tool
    question: How do I fetch a specific version of a tool?
  phrasing_ops: 7
  slug: orq-tools-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: 'Query and inspect ingested trace data: search trace summaries, aggregate metrics, and read individual traces and their spans.'
  name: Orq.ai Traces API
  phrasing_intents:
  - id: TracesAggregate
    intent: Aggregate trace metrics over a time range
    question: How do I compute trace metrics like count and duration over a time window?
  - id: TracesListFacets
    intent: List trace fields that support faceting
    question: Which trace fields can I facet on to explore values?
  - id: TracesListFacetValues
    intent: List facet values for a trace field
    question: What values exist for a trace field within a time range?
  - id: TracesListFields
    intent: List supported trace fields
    question: Which static fields are supported on traces?
  - id: TracesQueryOql
    intent: Run an OQL query over traces
    question: How do I run an OQL query over traces between two timestamps?
  - id: TracesSearch
    intent: Search trace summaries
    question: How do I search trace summaries with a free-text query?
  - id: TracesGet
    intent: Get one trace summary
    question: How do I fetch a single trace summary by its ID?
  - id: TracesListSpans
    intent: List spans in a trace
    question: What spans make up a given trace?
  phrasing_ops: 10
  slug: orq-traces-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Workspace user administration. Requires a Management Key with user permissions or an authenticated workspace admin session. Standard API keys are not supported.
  name: Orq.ai Users API
  phrasing_intents:
  - id: UserList
    intent: List users in the workspace
    question: Who are the users in my workspace?
  - id: UserGet
    intent: Get one workspace user
    question: How do I look up a single user by ID?
  - id: UserDelete
    intent: Remove a user from the workspace
    question: How do I remove someone from my workspace?
  - id: UserUpdate
    intent: Update a user's role or last activity
    question: Can I change a user's workspace role?
  - id: UserCreate
    intent: Add users to the workspace
    question: How do I add new users to my workspace?
  phrasing_ops: 5
  slug: orq-users-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Views API from Orq.ai — 2 operation(s) for views.
  name: Orq.ai Views API
  phrasing_intents:
  - id: ViewList
    intent: List saved views
    question: Which saved views do I have?
  - id: ViewCreate
    intent: Create a saved view
    question: How do I save a filtered list of records as a view?
  - id: ViewGet
    intent: Retrieve a saved view
    question: What filter and columns does a saved view use?
  - id: ViewDelete
    intent: Delete a saved view
    question: How do I delete a saved view?
  - id: ViewUpdate
    intent: Update a saved view
    question: Can I change the filter on an existing saved view?
  phrasing_ops: 5
  slug: orq-views-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Search Gateway with managed credits or BYOK.
  name: Orq.ai Web Search API
  phrasing_intents:
  - id: search-web
    intent: Search the web with a provider
    question: How do I search the web through Exa, Ceramic, Linkup, Tavily or Serper?
  phrasing_ops: 1
  slug: orq-web-search-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Create and manage webhooks that deliver workspace events to external HTTPS endpoints.
  name: Orq.ai Webhooks API
  phrasing_intents:
  - id: WebhookList
    intent: List webhooks
    question: Which webhooks are set up in my workspace?
  - id: WebhookCreate
    intent: Create a webhook
    question: How do I get workspace events delivered to my HTTPS endpoint?
  - id: WebhookCount
    intent: Count webhooks
    question: How many webhooks are in my workspace?
  - id: WebhookQuery
    intent: Query webhooks with legacy filters (deprecated)
    question: Can I still use the deprecated webhook query endpoint with filters?
  - id: WebhookGenerateSecret
    intent: Generate a webhook signing secret
    question: How do I get a signing secret to verify webhook deliveries?
  - id: WebhookGet
    intent: Retrieve a webhook
    question: Can I look up one webhook by ID?
  - id: WebhookDelete
    intent: Delete a webhook
    question: How do I stop a webhook from receiving deliveries?
  - id: WebhookUpdate
    intent: Update a webhook's fields
    question: Can I change the URL or filters on a webhook?
  phrasing_ops: 8
  slug: orq-webhooks-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Workspace-level domain verification and IP allowlist controls. These operations are restricted to workspace administrators.
  name: Orq.ai Workspace Security API
  phrasing_intents:
  - id: WorkspaceSecurityListDomains
    intent: List verified domains
    question: Which domains are verified for my workspace?
  - id: WorkspaceSecurityCreateDomain
    intent: Add a domain to the allowlist
    question: How do I add a new domain to my workspace's allowlist?
  - id: WorkspaceSecurityDeleteDomain
    intent: Remove a domain from the allowlist
    question: How do I remove a domain from my workspace's allowlist?
  - id: WorkspaceSecurityVerifyDomain
    intent: Verify a domain's DNS record
    question: How do I confirm my DNS TXT record matches the verification challenge?
  - id: WorkspaceSecurityGetIPAllowlist
    intent: Get the workspace IP allowlist
    question: What IP ranges are on my workspace's allowlist?
  - id: WorkspaceSecurityUpdateIPAllowlist
    intent: Enable or disable the IP allowlist
    question: How do I turn the workspace IP allowlist on or off?
  - id: WorkspaceSecurityAddIPRange
    intent: Add an IP range to the allowlist
    question: How do I add an IPv4 or IPv6 CIDR range to the workspace allowlist?
  - id: WorkspaceSecurityDeleteIPRange
    intent: Remove an IP range from the allowlist
    question: How do I remove a CIDR range from my workspace's allowlist?
  phrasing_ops: 8
  slug: orq-workspace-security-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Workspace-level settings managed with a workspace credential. A workspace is the tenant, so these settings are a singleton — there is nothing to create or delete, only read and update.
  name: Orq.ai Workspace Settings API
  phrasing_intents:
  - id: WorkspaceSettingsGet
    intent: Get the workspace's settings
    question: What is my workspace's read-only key and slug?
  - id: WorkspaceSettingsUpdate
    intent: Update the workspace's settings
    question: How do I rename my workspace?
  phrasing_ops: 2
  slug: orq-workspace-settings-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: A workspace is the tenant. Create is called from a user session during onboarding; Get, List, and Update are the public management surface.
  name: Orq.ai Workspaces API
  phrasing_intents:
  - id: WorkspaceList
    intent: List workspaces I can access
    question: Which workspaces can I see?
  - id: WorkspaceGet
    intent: Retrieve a workspace by key
    question: How do I look up a workspace by its key?
  - id: WorkspaceUpdate
    intent: Update a workspace's settings
    question: How do I rename a workspace or change its logo?
  phrasing_ops: 3
  slug: orq-workspaces-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: The Chat Completions API from Orq.ai — 1 operation(s) for chat completions.
  name: Orq.ai Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Send a chat message and get a model reply
    question: How do I send a chat conversation to a model and get a reply?
  phrasing_ops: 1
  slug: orq-chat-completions-api
- baseURL: https://my.orq.ai
  baseurl_source: declared
  description: Create and manage persistent file systems that agents and MCP clients read from and write to.
  name: Orq.ai Filesystems API
  phrasing_intents:
  - id: ListFileSystems
    intent: List file systems in the workspace
    question: Which file systems exist in my workspace?
  - id: CreateFileSystem
    intent: Create a file system
    question: How do I create a file system for an agent to store data?
  - id: RetrieveFileSystem
    intent: Get a file system's details
    question: What is the quota and external access setting of a file system?
  - id: DeleteFileSystem
    intent: Permanently delete a file system
    question: Can I permanently delete a file system and all its files?
  - id: UpdateFileSystem
    intent: Update a file system's settings
    question: How do I rename a file system or change its sharing?
  - id: ListFiles
    intent: List files and folders in a file system
    question: What files and folders are stored in a file system?
  - id: DeleteFile
    intent: Delete a file or folder
    question: How do I delete a file from a file system?
  - id: MoveFile
    intent: Move or rename a file or folder
    question: How do I move a file within a file system?
  phrasing_ops: 10
  slug: orq-filesystems-api
artifact_total: 136
asyncapis:
- description: ''
  name: Orq Webhooks
  slug: orq-webhooks
common:
- group: other
  href: https://artifacts.apis.io/orq/capabilities/orq-capability-edges.yml
  title: Orq.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/orq-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/orq/mcp/orq-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/orq-hosted-mcp.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orq.ai/legal/terms-of-service
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orq-ai
- group: agent
  href: https://artifacts.apis.io/orq/agentic-access/orq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orq-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/orq/plans/orq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orq-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/orq/rules/orq-rules.yml
  title: ''
  type: Spectral
  url: rules/orq-rules.yml
- group: design
  href: https://artifacts.apis.io/orq/json-ld/orq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orq-context.jsonld
- group: design
  href: https://artifacts.apis.io/orq/vocabulary/orq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orq-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/orq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/orq/asyncapi/orq-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/orq-webhooks.yml
- group: design
  href: https://artifacts.apis.io/orq/data-model/orq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orq-data-model.yml
- group: operate
  href: https://artifacts.apis.io/orq/changelog/orq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/orq-changelog.yml
- group: auth
  href: https://artifacts.apis.io/orq/security/orq-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/orq-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/orq/errors/orq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orq/conformance/orq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orq-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orq/llms/orq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orq-llms.txt
- group: other
  href: https://artifacts.apis.io/orq/a2a/orq-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/orq-a2a.yml
- group: auth
  href: https://artifacts.apis.io/orq/well-known/orq-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/orq-security.txt
- group: agent
  href: https://artifacts.apis.io/orq/well-known/orq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orq-well-known.yml
- group: other
  href: https://artifacts.apis.io/orq/hosts/orq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orq-hosts.yml
- group: other
  href: https://artifacts.apis.io/orq/vendors/orq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orq-vendors.yml
- group: auth
  href: https://artifacts.apis.io/orq/authentication/orq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orq-authentication.yml
- group: auth
  href: https://artifacts.apis.io/orq/security/orq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orq-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orq/security/orq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orq.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.orq.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.orq.ai/reference/client-libraries
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.orq.ai/ai-gateway/get-started/introduction
- group: operate
  title: ''
  type: Support
  url: https://orq.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://orq.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://orq.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://my.orq.ai/auth/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orq.ai/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/orq/workspace
- group: commercial
  href: https://artifacts.apis.io/orq/terms/orq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/orq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/orq/privacy/orq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/orq/eligibility/orq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/orq-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/orq/ai-preferences/orq-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/orq-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.orq.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.orq.ai/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://orq.ai/.well-known/agent-skills/index.json
created: '2026-10-21'
description: Orq.ai provides a sovereign AI gateway and software factory enabling enterprises to build, govern, and deploy AI-driven applications with robust observability, risk management, and compliance features. The platform offers AI model management, policy enforcement, and a unified API to integrate large language models, tools, and custom agents, targeting use cases from coding assistants to enterprise AI governance.
finops:
- has_sources: true
  method: derived
  name: Orq.ai Finops
  primary_unit: ''
  service_category: ''
  slug: orq-finops
  template: true
image: https://framerusercontent.com/images/2WPqC5CejT04oQzpwkTC8lYFeL0.jpg
json_schemas:
- name: Agent Started Event
  property_count: 3
  slug: orq-agent-started-streaming-event
- name: Agent Thought Event
  property_count: 3
  slug: orq-agent-thought-streaming-event
- name: AnnotationQueueItem
  property_count: 8
  slug: orq-annotation-queue-item
- name: AnnotationQueue
  property_count: 11
  slug: orq-annotation-queue
- name: ApiKeyResponse
  property_count: 23
  slug: orq-api-key-response
- name: ClassifyAnswer
  property_count: 0
  slug: orq-classify-answer
- name: ClassifyAsset
  property_count: 3
  slug: orq-classify-asset
- name: ClassifyCacheConfig
  property_count: 2
  slug: orq-classify-cache-config
- name: ClassifyRetryConfig
  property_count: 2
  slug: orq-classify-retry-config
- name: ClassifyUsage
  property_count: 6
  slug: orq-classify-usage
- name: Constraints
  property_count: 1
  slug: orq-constraints
- name: CreateAlertRequest
  property_count: 9
  slug: orq-create-alert-request
- name: CreateAlertResponse
  property_count: 1
  slug: orq-create-alert-response
- name: CreateAnnotationQueueRequest
  property_count: 3
  slug: orq-create-annotation-queue-request
- name: CreateBudgetRequest
  property_count: 7
  slug: orq-create-budget-request
- name: CreateBudgetResponse
  property_count: 1
  slug: orq-create-budget-response
- name: CreateFileRequest
  property_count: 5
  slug: orq-create-file-request
- name: Domain
  property_count: 7
  slug: orq-domain
- name: EmbeddingCacheConfig
  property_count: 2
  slug: orq-embedding-cache-config
- name: EmbeddingLoadBalancerConfig
  property_count: 2
  slug: orq-embedding-load-balancer-config
- name: EmbeddingOrqParams
  property_count: 8
  slug: orq-embedding-orq-params
- name: EmbeddingRetryConfig
  property_count: 2
  slug: orq-embedding-retry-config
- name: Function
  property_count: 11
  slug: orq-evaluator-response-function
- name: HTTP
  property_count: 14
  slug: orq-evaluator-response-http
- name: JSON
  property_count: 11
  slug: orq-evaluator-response-json-schema
- name: LLM
  property_count: 18
  slug: orq-evaluator-response-llm
- name: Ragas
  property_count: 12
  slug: orq-evaluator-response-ragas
- name: Typescript
  property_count: 11
  slug: orq-evaluator-response-typescript
- name: GetBudgetResponse
  property_count: 1
  slug: orq-get-budget-response
- name: GetFileContentResponse
  property_count: 1
  slug: orq-get-file-content-response
- name: GetFileResponse
  property_count: 1
  slug: orq-get-file-response
- name: InvokeDeploymentRequest
  property_count: 14
  slug: orq-invoke-deployment-request
- name: ListAlertTriggerEventsResponse
  property_count: 3
  slug: orq-list-alert-trigger-events-response
- name: ListAlertTriggersResponse
  property_count: 3
  slug: orq-list-alert-triggers-response
- name: ListAlertsResponse
  property_count: 3
  slug: orq-list-alerts-response
- name: ListAnnotationQueueItemsResponse
  property_count: 3
  slug: orq-list-annotation-queue-items-response
- name: ListAnnotationQueuesResponse
  property_count: 3
  slug: orq-list-annotation-queues-response
- name: ListBudgetsResponse
  property_count: 3
  slug: orq-list-budgets-response
- name: ListFilesResponse
  property_count: 3
  slug: orq-list-files-response
- name: ModelMetadata
  property_count: 124
  slug: orq-model-metadata
- name: Owner
  property_count: 2
  slug: orq-owner
- name: ParseResponse
  property_count: 1
  slug: orq-parse-response
- name: PII redaction plugin
  property_count: 7
  slug: orq-piiredaction-plugin
- name: ProjectScope
  property_count: 2
  slug: orq-project-scope
- name: PublicContact
  property_count: 6
  slug: orq-public-contact
- name: PublicEmbeddingData
  property_count: 3
  slug: orq-public-embedding-data
- name: PublicEmbeddingUsage
  property_count: 2
  slug: orq-public-embedding-usage
- name: PublicIdentity
  property_count: 6
  slug: orq-public-identity
- name: PublicSchedulePayload
  property_count: 4
  slug: orq-public-schedule-payload
- name: PublicSchedule
  property_count: 15
  slug: orq-public-schedule
- name: QueryAuditLogsRequest
  property_count: 3
  slug: orq-query-audit-logs-request
- name: QueryAuditLogsResponse
  property_count: 3
  slug: orq-query-audit-logs-response
- name: ResetBudgetConsumptionResponse
  property_count: 1
  slug: orq-reset-budget-consumption-response
- name: ResponseIdentity
  property_count: 5
  slug: orq-response-identity
- name: Response Stream Event
  property_count: 0
  slug: orq-response-stream-event
- name: SearchKnowledgeRequest
  property_count: 9
  slug: orq-search-knowledge-request
- name: SubmitFeedbackRequest
  property_count: 4
  slug: orq-submit-feedback-request
- name: SubmitFeedbackResponse
  property_count: 1
  slug: orq-submit-feedback-response
- name: Thinking config adaptive
  property_count: 1
  slug: orq-thinking-config-adaptive-schema
- name: Thinking config disabled
  property_count: 1
  slug: orq-thinking-config-disabled-schema
- name: Thinking config enabled
  property_count: 3
  slug: orq-thinking-config-enabled-schema
- name: UpdateAlertRequest
  property_count: 8
  slug: orq-update-alert-request
- name: UpdateAnnotationQueueRequest
  property_count: 4
  slug: orq-update-annotation-queue-request
- name: UpdateBudgetRequest
  property_count: 8
  slug: orq-update-budget-request
- name: UpdateFileRequest
  property_count: 1
  slug: orq-update-file-request
- name: UpdateFileResponse
  property_count: 1
  slug: orq-update-file-response
jsonld:
- class_count: 120
  name: Orq Context
  property_count: 153
  slug: orq-context
layout: provider
modified: '2026-10-21'
name: Orq.ai
nav: Providers
network: true
overview: 'Orq.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 59 APIs, including Agent Feedback API, Agent Schedules API, Agents API, and 56 more. Tagged areas include Artificial Intelligence, Platform, Enterprise, Governance, and Software Factory.


  The Orq.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Orq.ai''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 35 more developer resources.'
plans:
- name: Orq.ai Plans Pricing
  plan_count: 1
  slug: orq-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Orq.ai API Rules
  rule_count: 58
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 19
  slug: orq-rules
score:
  band: strong
  composite: 64.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 59.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.24
  coverage:
    artifact_dirs: 40
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 76.9
    developer_ergonomics: 50.6
    discoverability: 85.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 59
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/orq/orq-2026-11-03T140733.png
security:
- kind: authentication
  name: Orq.ai Authentication
  slug: orq-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Orq.ai Domain Security
  slug: orq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Orq.ai Vulnerability Disclosure
  slug: orq-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: orq-create-user
  slug: orq-create-user
  url: https://artifacts.apis.io/orq/skills/orq-create-user.md
- name: orq-manage-identities
  slug: orq-manage-identities
  url: https://artifacts.apis.io/orq/skills/orq-manage-identities.md
slug: orq
tags:
- Artificial Intelligence
- Platform
- Enterprise
- Governance
- Software Factory
website: https://orq.ai/
---
