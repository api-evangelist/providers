---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 47.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Bifrost Agentic Access
  operation_count: 35
  slug: bifrost-agentic-access
  summary_line: 35 operations · 26 acting
api_count: 3
apis:
- description: The Bifrost Go SDK provides a native Go client for embedding the Bifrost AI gateway directly into Go applications using the github.com/maximhq/bifrost/core package.
  name: Bifrost Go SDK
  slug: bifrost-go-sdk
- description: The Bifrost Model Context Protocol (MCP) Gateway enables AI agents to discover and execute external tools through a standardized protocol, with OAuth 2.0 authentication and tool approval controls.
  name: Bifrost MCP Gateway
  slug: bifrost-mcp-gateway
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Gateway health and status endpoints
  name: Bifrost Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the Bifrost gateway health
    question: Is the Bifrost gateway up and responding?
  phrasing_ops: 1
  slug: bifrost-health-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Chat completions compatible with OpenAI chat API
  name: Bifrost Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Send a chat message to an AI provider
    question: How do I send a chat message to an AI model through Bifrost?
  - id: streamChatCompletion
    intent: Stream chat responses as they arrive
    question: Can I get an AI's answer token by token as it streams?
  phrasing_ops: 2
  slug: bifrost-chat-completions-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Speech synthesis and audio transcription
  name: Bifrost Audio API
  phrasing_intents:
  - id: createSpeech
    intent: Convert text to spoken audio
    question: How do I turn text into a spoken audio clip with Bifrost?
  - id: createTranscription
    intent: Transcribe audio to text
    question: How do I turn a spoken audio file into text with Bifrost?
  - id: createOpenAISpeech
    intent: OpenAI-compatible text-to-speech
    question: Is there an OpenAI-compatible endpoint for text-to-speech?
  - id: createOpenAISpeechAlt
    intent: OpenAI text-to-speech (alternative path)
    question: Is there an OpenAI text-to-speech endpoint without the version prefix?
  - id: createOpenAITranscription
    intent: Transcribe audio (OpenAI-compatible endpoint)
    question: Is there an OpenAI-compatible endpoint for audio transcription?
  - id: createOpenAITranscriptionAlt
    intent: Transcribe audio (OpenAI-compatible, no version)
    question: Is there an OpenAI-style transcription call without the /v1 version prefix?
  phrasing_ops: 6
  slug: bifrost-audio-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: System configuration management
  name: Bifrost Configuration API
  phrasing_intents:
  - id: getConfig
    intent: Get the runtime configuration
    question: What logging and pool settings does Bifrost currently use?
  - id: updateConfig
    intent: Update the runtime configuration
    question: How do I turn on logging for the Bifrost runtime?
  phrasing_ops: 2
  slug: bifrost-configuration-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Anthropic-compatible endpoints
  name: Bifrost Integration - Anthropic API
  phrasing_intents:
  - id: anthropicMessages
    intent: Send a chat message to an Anthropic model
    question: How do I send a chat request to Claude through Bifrost?
  phrasing_ops: 1
  slug: bifrost-integration-anthropic-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Google Gemini-compatible endpoints
  name: Bifrost Integration - Gemini API
  phrasing_intents:
  - id: geminiCompletions
    intent: Send chat requests to Google Gemini
    question: Can I send chat messages to Google Gemini through Bifrost?
  phrasing_ops: 1
  slug: bifrost-integration-gemini-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: LiteLLM-compatible endpoints
  name: Bifrost Integration - LiteLLM API
  phrasing_intents:
  - id: litellmChatCompletions
    intent: Send a chat completion request to LiteLLM
    question: How do I send a chat completion to LiteLLM and have it pick the right provider?
  phrasing_ops: 1
  slug: bifrost-integration-litellm-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: OpenAI-compatible endpoints
  name: Bifrost Integration - OpenAI API
  phrasing_intents:
  - id: openaiChatCompletions
    intent: Send chat messages to an AI model
    question: How do I send a chat message to an AI model through Bifrost?
  phrasing_ops: 1
  slug: bifrost-integration-openai-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Application logs and dropped requests
  name: Bifrost Logging API
  phrasing_intents:
  - id: getLogs
    intent: Search application logs
    question: Which requests to a provider were dropped because the queue overflowed?
  - id: getDroppedRequests
    intent: List requests dropped due to overflow
    question: Which requests were dropped because the request queue overflowed?
  phrasing_ops: 2
  slug: bifrost-logging-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Manage MCP client configurations and connections
  name: Bifrost MCP Management API
  phrasing_intents:
  - id: listMCPClients
    intent: List MCP clients
    question: Which MCP clients are connected and what tools do they expose?
  - id: addMCPClient
    intent: Add an MCP client
    question: How do I connect a new MCP client over HTTP or SSE?
  - id: editMCPClientTools
    intent: Filter tools on an MCP client
    question: Can I restrict which tools an MCP client exposes?
  - id: removeMCPClient
    intent: Remove an MCP client
    question: How do I disconnect and remove an MCP client?
  - id: reconnectMCPClient
    intent: Reconnect an MCP client
    question: How do I reconnect an MCP client that lost its connection?
  phrasing_ops: 5
  slug: bifrost-mcp-management-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Execute MCP tools
  name: Bifrost MCP Tools API
  phrasing_intents:
  - id: executeMCPTool
    intent: Execute a configured MCP tool call
    question: How do I run a tool call returned by an AI model?
  phrasing_ops: 1
  slug: bifrost-mcp-tools-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Monitoring and observability endpoint
  name: Bifrost Monitoring API
  phrasing_intents:
  - id: getMetrics
    intent: Get Prometheus metrics for Bifrost
    question: How many requests has Bifrost handled and how many failed?
  phrasing_ops: 1
  slug: bifrost-monitoring-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: The OpenAI Integration API from Bifrost — 4 operation(s) for openai integration.
  name: Bifrost OpenAI Integration API
  phrasing_intents:
  - id: createOpenAISpeech
    intent: Synthesize speech from text (v1)
    question: How do I turn text into spoken audio with the v1 speech endpoint?
  - id: createOpenAISpeechAlt
    intent: Synthesize speech from text (legacy)
    question: Is there an older, unversioned endpoint for text-to-speech?
  - id: createOpenAITranscription
    intent: Transcribe audio to text (v1)
    question: How do I transcribe an audio file with the v1 transcription endpoint?
  - id: createOpenAITranscriptionAlt
    intent: Transcribe audio to text (legacy)
    question: Is there an older, unversioned endpoint for audio transcription?
  phrasing_ops: 4
  slug: bifrost-openai-integration-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Manage AI provider configurations
  name: Bifrost Provider Management API
  phrasing_intents:
  - id: listProviders
    intent: List configured AI providers
    question: Which AI model providers are configured in Bifrost?
  - id: addProvider
    intent: Add an AI provider with API keys
    question: How do I add a new AI provider like Azure or Bedrock with its API keys?
  - id: getProvider
    intent: Get an AI provider's configuration
    question: What API keys and concurrency settings does a specific provider have?
  - id: updateProvider
    intent: Update an AI provider's configuration
    question: How do I rotate the API keys of an existing provider?
  - id: deleteProvider
    intent: Remove an AI provider configuration
    question: How do I remove a provider I no longer use?
  phrasing_ops: 5
  slug: bifrost-provider-management-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Create text completions from prompts
  name: Bifrost Text Completions API
  phrasing_intents:
  - id: createTextCompletion
    intent: Generate text from a prompt
    question: How do I get a long text response from a prompt?
  phrasing_ops: 1
  slug: bifrost-text-completions-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Real-time WebSocket connections
  name: Bifrost WebSocket API
  phrasing_intents:
  - id: logWebSocket
    intent: Stream real-time logs over a WebSocket
    question: Is there a WebSocket endpoint for streaming Bifrost logs in real time?
  phrasing_ops: 1
  slug: bifrost-websocket-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: The Access Profiles API from Bifrost, for access profiles.
  name: Bifrost Access Profiles API
  slug: bifrost-access-profiles-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: The Adaptive Routing API from Bifrost, for adaptive routing.
  name: Bifrost Adaptive Routing API
  slug: bifrost-adaptive-routing-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Agent registrations, A2A protocol calls, push callbacks, and operation history
  name: Bifrost Agent Gateway API
  slug: bifrost-agent-gateway-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Anthropic-compatible API endpoints (/anthropic/*)
  name: Bifrost Anthropic Integration API
  slug: bifrost-anthropic-integration-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: The API Keys API from Bifrost, for api keys.
  name: Bifrost API Keys API
  slug: bifrost-api-keys-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Asynchronous job submission and retrieval endpoints
  name: Bifrost Async Jobs API
  slug: bifrost-async-jobs-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: CADF-compliant audit log search, export, and signature verification endpoints
  name: Bifrost Audit Logs API
  slug: bifrost-audit-logs-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Azure OpenAI integration endpoints
  name: Bifrost Azure Integration API
  slug: bifrost-azure-integration-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Status, progress and cancellation of durable background jobs (cost recalculation, Warp log indexing, and others)
  name: Bifrost Background Jobs API
  slug: bifrost-background-jobs-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Batch processing operations
  name: Bifrost Batch API
  slug: bifrost-batch-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: AWS Bedrock compatible API endpoints (/bedrock/*)
  name: Bifrost Bedrock Integration API
  slug: bifrost-bedrock-integration-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: The Business Units API from Bifrost, for business units.
  name: Bifrost Business Units API
  slug: bifrost-business-units-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Cache management endpoints
  name: Bifrost Cache API
  slug: bifrost-cache-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: The Circuit Breaker API from Bifrost, for circuit breaker.
  name: Bifrost Circuit Breaker API
  slug: bifrost-circuit-breaker-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Cohere compatible API endpoints (/cohere/*)
  name: Bifrost Cohere Integration API
  slug: bifrost-cohere-integration-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: The Compaction API from Bifrost, for compaction.
  name: Bifrost Compaction API
  slug: bifrost-compaction-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Container management operations
  name: Bifrost Containers API
  slug: bifrost-containers-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Token counting utilities
  name: Bifrost Count Tokens API
  slug: bifrost-count-tokens-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: The Cursor Integration API from Bifrost, for cursor integration.
  name: Bifrost Cursor Integration API
  slug: bifrost-cursor-integration-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: The Customers API from Bifrost, for customers.
  name: Bifrost Customers API
  slug: bifrost-customers-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Structured decisions evaluated against annotated function-tool definitions
  name: Bifrost Decisions API
  slug: bifrost-decisions-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Text embedding generation
  name: Bifrost Embeddings API
  slug: bifrost-embeddings-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: File management operations
  name: Bifrost Files API
  slug: bifrost-files-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Google GenAI (Gemini) compatible API endpoints (/genai/*)
  name: Bifrost GenAI Integration API
  slug: bifrost-genai-integration-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Virtual keys, teams, and customers management
  name: Bifrost Governance API
  slug: bifrost-governance-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Image generations, editing, and variations
  name: Bifrost Images API
  slug: bifrost-images-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: The Infrastructure API from Bifrost, for infrastructure.
  name: Bifrost Infrastructure API
  slug: bifrost-infrastructure-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: LangChain compatible endpoints with multi-provider support (/langchain/*)
  name: Bifrost LangChain Integration API
  slug: bifrost-langchain-integration-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: LiteLLM proxy endpoints with multi-provider support (/litellm/*)
  name: Bifrost LiteLLM Integration API
  slug: bifrost-litellm-integration-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Model Context Protocol endpoints
  name: Bifrost MCP API
  slug: bifrost-mcp-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: The MCP Tool Groups API from Bifrost, for mcp tool groups.
  name: Bifrost MCP Tool Groups API
  slug: bifrost-mcp-tool-groups-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Model listing and information
  name: Bifrost Models API
  slug: bifrost-models-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: RSS and Atom news sources shown in the News tab of the dashboard notification tray
  name: Bifrost News Feeds API
  slug: bifrost-news-feeds-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Role-targeted dashboard notifications, delivered over the dashboard WebSocket
  name: Bifrost Notifications API
  slug: bifrost-notifications-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: The OAuth API from Bifrost, for oauth.
  name: Bifrost OAuth API
  slug: bifrost-oauth-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Optical character recognition for documents and images
  name: Bifrost OCR API
  slug: bifrost-ocr-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Plugin management endpoints
  name: Bifrost Plugins API
  slug: bifrost-plugins-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: The Projects API from Bifrost, for projects.
  name: Bifrost Projects API
  slug: bifrost-projects-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: The Prompt Repository API from Bifrost, for prompt repository.
  name: Bifrost Prompt Repository API
  slug: bifrost-prompt-repository-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Provider management endpoints
  name: Bifrost Providers API
  slug: bifrost-providers-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: PydanticAI compatible endpoints with multi-provider support (/pydanticai/*)
  name: Bifrost PydanticAI Integration API
  slug: bifrost-pydanticai-integration-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: The RBAC API from Bifrost, for rbac.
  name: Bifrost RBAC API
  slug: bifrost-rbac-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Realtime WebSocket and WebRTC endpoints
  name: Bifrost Realtime API
  slug: bifrost-realtime-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Relays to non-LLM HTTP APIs - endpoint management, usage preview, Relay Logs and the /relay data plane
  name: Bifrost Relays API
  slug: bifrost-relays-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Document reranking by relevance to a query
  name: Bifrost Rerank API
  slug: bifrost-rerank-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: OpenAI Responses API compatible endpoints
  name: Bifrost Responses API
  slug: bifrost-responses-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Routing rules and complexity analyzer configuration
  name: Bifrost Routing API
  slug: bifrost-routing-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Session and authentication endpoints
  name: Bifrost Session API
  slug: bifrost-session-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Skills Repository management, marketplace, and download endpoints
  name: Bifrost Skills API
  slug: bifrost-skills-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: The Teams API from Bifrost, for teams.
  name: Bifrost Teams API
  slug: bifrost-teams-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Typesafe compatible API endpoints (/typesafe/*)
  name: Bifrost Typesafe Integration API
  slug: bifrost-typesafe-integration-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: The Users API from Bifrost, for users.
  name: Bifrost Users API
  slug: bifrost-users-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Vault secret management endpoints
  name: Bifrost Vault API
  slug: bifrost-vault-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Video generation and management
  name: Bifrost Videos API
  slug: bifrost-videos-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: The Virtual Keys API from Bifrost, for virtual keys.
  name: Bifrost Virtual Keys API
  slug: bifrost-virtual-keys-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Configuration for Warp, the dashboard agent that answers questions about the deployment's own telemetry
  name: Bifrost Warp API
  slug: bifrost-warp-api
- baseURL: https://pkg.go.dev/github.com/maximhq/bifrost/core
  baseurl_source: declared
  description: Webhook endpoint management and signed async-job delivery history
  name: Bifrost Webhooks API
  slug: bifrost-webhooks-api
artifact_total: 151
collections:
- collection_type: open
  name: Bifrost HTTP Gateway Chat API
  slug: open-bifrost-chat-api
- collection_type: open
  name: Bifrost HTTP Gateway Chat Health API
  slug: open-bifrost-health-api
common:
- group: design
  href: https://artifacts.apis.io/bifrost/rules/bifrost-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bifrost-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bifrost/rules/bifrost-rules.yml
  title: ''
  type: Spectral
  url: rules/bifrost-rules.yml
- group: design
  href: https://artifacts.apis.io/bifrost/rules/bifrost-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bifrost-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bifrost/json-ld/bifrost-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bifrost-context.jsonld
- group: design
  href: https://artifacts.apis.io/bifrost/vocabulary/bifrost-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bifrost-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bifrost/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bifrost/data-model/bifrost-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bifrost-data-model.yml
- group: operate
  href: https://artifacts.apis.io/bifrost/changelog/bifrost-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bifrost-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.getmaxim.ai/
- group: design
  href: https://artifacts.apis.io/bifrost/errors/bifrost-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bifrost-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bifrost/conformance/bifrost-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bifrost-conformance.yml
- group: other
  href: https://artifacts.apis.io/bifrost/overlays/bifrost-audio-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bifrost-audio-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bifrost/a2a/bifrost-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bifrost-a2a.yml
- group: agent
  href: https://artifacts.apis.io/bifrost/mcp/bifrost-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bifrost-mcp.yml
- group: other
  href: https://artifacts.apis.io/bifrost/hosts/bifrost-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bifrost-hosts.yml
- group: build
  href: https://artifacts.apis.io/bifrost/integrations/bifrost-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bifrost-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bifrost/vendors/bifrost-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bifrost-vendors.yml
- group: operate
  href: https://artifacts.apis.io/bifrost/rate-limits/bifrost-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bifrost-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bifrost/finops/bifrost-finops.yml
  title: ''
  type: FinOps
  url: finops/bifrost-finops.yml
- group: commercial
  href: https://artifacts.apis.io/bifrost/plans/bifrost-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bifrost-plans-pricing.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/maximhq/bifrost/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/maximhq/bifrost/blob/dev/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/maximhq/bifrost/blob/dev/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/maximhq/bifrost/blob/dev/LICENSE
- group: company
  title: ''
  type: Blog
  url: https://www.getmaxim.ai/blog
- group: design
  title: ''
  type: Webhooks
  url: https://docs.getbifrost.ai/features/webhooks
- group: build
  title: ''
  type: CLI
  url: https://docs.getbifrost.ai/quickstart/cli/getting-started
- group: build
  title: ''
  type: SDKs
  url: https://www.getmaxim.ai/docs/sdk/overview
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getmaxim.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getmaxim.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getmaxim.ai/terms-of-service
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getmaxim.ai/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.getmaxim.ai/sign-up
- group: agent
  href: https://artifacts.apis.io/bifrost/agentic-access/bifrost-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bifrost-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bifrost/security/bifrost-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bifrost-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bifrost/security/bifrost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bifrost-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bifrost/authentication/bifrost-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bifrost-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.getmaxim.ai/bifrost/enterprise
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getbifrost.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getbifrost.ai/quickstart/gateway/setting-up
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/maximhq/bifrost
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maximhq
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/maximhq/bifrost/releases
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/exN5KAydbU
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.getbifrost.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/bifrost/terms/bifrost-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bifrost-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bifrost/privacy/bifrost-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bifrost-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bifrost/eligibility/bifrost-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bifrost-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bifrost/ai-preferences/bifrost-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bifrost-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bifrost/data-license/bifrost-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bifrost-data-license.yml
created: '2026-03-16'
description: Bifrost is a high-performance open-source AI gateway that unifies access to 20+ AI providers through a single OpenAI-compatible API. It supports 1,000+ models with adaptive load balancing, automatic failover, semantic caching, and enterprise observability features. Bifrost is open-source under Apache 2.0.
examples:
- key_count: 3
  name: Bifrost Chat Choice Example
  slug: bifrost-chat-choice-example
- key_count: 7
  name: Bifrost Chat Completion Request Example
  slug: bifrost-chat-completion-request-example
- key_count: 6
  name: Bifrost Chat Completion Response Example
  slug: bifrost-chat-completion-response-example
- key_count: 2
  name: Bifrost Chat Message Example
  slug: bifrost-chat-message-example
- key_count: 3
  name: Bifrost Health Response Example
  slug: bifrost-health-response-example
- key_count: 2
  name: Bifrost Provider Status Example
  slug: bifrost-provider-status-example
- key_count: 3
  name: Bifrost Usage Stats Example
  slug: bifrost-usage-stats-example
features:
- description: Single API interface compatible with OpenAI SDK for all 20+ providers.
  name: OpenAI-Compatible API
- description: Distribute requests across providers and models based on availability and performance.
  name: Adaptive Load Balancing
- description: Automatically retry failed requests on alternative providers without client changes.
  name: Automatic Failover
- description: Cache semantically similar prompts to reduce latency and API costs.
  name: Semantic Caching
- description: Model Context Protocol gateway for AI agent tool discovery and execution.
  name: MCP Gateway
- description: Native Go library for embedding Bifrost gateway directly into applications.
  name: Go SDK
- description: Built-in metrics, tracing, and logging for production AI gateway deployments.
  name: Enterprise Observability
- description: Centralized API key management for all connected AI providers.
  name: Provider Key Management
finops:
- has_sources: true
  method: derived
  name: Bifrost Finops
  primary_unit: ''
  service_category: ''
  slug: bifrost-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bifrost.png
integrations:
- description: Route to OpenAI GPT-4o, GPT-4, and other OpenAI models.
  name: OpenAI
- description: Route to Claude 3.5 Sonnet, Claude 3 Opus, and other Anthropic models.
  name: Anthropic
- description: Route to Cohere Command and other Cohere models.
  name: Cohere
- description: Route to models hosted on AWS Bedrock including Titan and Claude.
  name: AWS Bedrock
- description: Route to Azure-hosted OpenAI deployments.
  name: Azure OpenAI
- description: Route to Gemini and other models on Google Vertex AI.
  name: Google Vertex AI
json_schemas:
- name: AddProviderRequest
  property_count: 5
  slug: bifrost-add-provider-request
- name: BifrostMessage
  property_count: 7
  slug: bifrost-bifrost-message
- name: BifrostResponse
  property_count: 9
  slug: bifrost-bifrost-response
- name: ChatChoice
  property_count: 3
  slug: bifrost-chat-choice
- name: ChatCompletionRequest
  property_count: 7
  slug: bifrost-chat-completion-request
- name: ChatCompletionResponse
  property_count: 6
  slug: bifrost-chat-completion-response
- name: ChatMessage
  property_count: 2
  slug: bifrost-chat-message
- name: ClientConfig
  property_count: 4
  slug: bifrost-client-config
- name: DroppedRequestsResponse
  property_count: 2
  slug: bifrost-dropped-requests-response
- name: HealthResponse
  property_count: 3
  slug: bifrost-health-response
- name: ListProvidersResponse
  property_count: 2
  slug: bifrost-list-providers-response
- name: LogSearchResponse
  property_count: 4
  slug: bifrost-log-search-response
- name: MCPClientConfig
  property_count: 6
  slug: bifrost-mcpclient-config
- name: MCPClient
  property_count: 4
  slug: bifrost-mcpclient
- name: MCPClientToolsEdit
  property_count: 2
  slug: bifrost-mcpclient-tools-edit
- name: OpenAISpeechRequest
  property_count: 7
  slug: bifrost-open-aispeech-request
- name: OpenAITranscriptionRequest
  property_count: 9
  slug: bifrost-open-aitranscription-request
- name: OpenAITranscriptionResponse
  property_count: 6
  slug: bifrost-open-aitranscription-response
- name: ProviderResponse
  property_count: 5
  slug: bifrost-provider-response
- name: ProviderStatus
  property_count: 2
  slug: bifrost-provider-status
- name: SpeechRequest
  property_count: 6
  slug: bifrost-speech-request
- name: SuccessResponse
  property_count: 2
  slug: bifrost-success-response
- name: TextCompletionRequest
  property_count: 6
  slug: bifrost-text-completion-request
- name: ToolCall
  property_count: 3
  slug: bifrost-tool-call
- name: TranscriptionRequest
  property_count: 7
  slug: bifrost-transcription-request
- name: UpdateProviderRequest
  property_count: 4
  slug: bifrost-update-provider-request
- name: UsageStats
  property_count: 3
  slug: bifrost-usage-stats
json_structures:
- name: Bifrost Chat Choice Structure
  property_count: 3
  slug: bifrost-chat-choice-structure
- name: Bifrost Chat Completion Request Structure
  property_count: 7
  slug: bifrost-chat-completion-request-structure
- name: Bifrost Chat Completion Response Structure
  property_count: 6
  slug: bifrost-chat-completion-response-structure
- name: Bifrost Chat Message Structure
  property_count: 2
  slug: bifrost-chat-message-structure
- name: Bifrost Health Response Structure
  property_count: 3
  slug: bifrost-health-response-structure
- name: Bifrost Provider Status Structure
  property_count: 2
  slug: bifrost-provider-status-structure
- name: Bifrost Usage Stats Structure
  property_count: 3
  slug: bifrost-usage-stats-structure
jsonld:
- class_count: 8
  name: Bifrost Context
  property_count: 16
  slug: bifrost-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.getbifrost.ai over HTTP.
  name: Bifrost MCP Server
  slug: bifrost
modified: '2026-05-19'
name: Bifrost
nav: Providers
network: true
overview: 'Bifrost publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 75 APIs, including Health API, Chat Completions API, Audio API, and 72 more. Tagged areas include AI Gateway, LLM, Load Balancing, Open Source, and OpenAI-Compatible.


  The Bifrost catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Bifrost''s developer surface includes changelog, engineering blog, CLI, pricing, signup flow, authentication, developer portal, and 43 more developer resources.'
plans:
- name: Bifrost Plans Pricing
  plan_count: 2
  slug: bifrost-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Bifrost Rate Limits
  slug: bifrost-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Bifrost — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: bifrost-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Bifrost API Rules
  rule_count: 71
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 25
  slug: bifrost-rules
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Bifrost API Rules
  rule_count: 28
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 21
  slug: bifrost-spectral-rules
score:
  band: strong
  composite: 65.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: base
      contribution: 1.29
      facet: open_source
      score: 75.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 62.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.7
  coverage:
    artifact_dirs: 41
    catalog_earned: 70.5
    catalog_earned_first_party: 8.0
    catalog_gap: 44.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 66.7
    developer_ergonomics: 66.9
    discoverability: 71.7
    operational_transparency: 50.0
  open_source:
    applies: true
    score: 75.0
  previous_composite: 65.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 14.9
      total: 74
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/bifrost/bifrost-2026-06-20T173231.png
security:
- kind: authentication
  name: Bifrost Authentication
  slug: bifrost-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Bifrost Domain Security
  slug: bifrost-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Bifrost Trust Center
  slug: bifrost-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 2
skills:
- name: bifrost-add-mcp-client
  slug: bifrost-add-mcp-client
  url: https://artifacts.apis.io/bifrost/skills/bifrost-add-mcp-client.md
- name: bifrost-provider-management
  slug: bifrost-provider-management
  url: https://artifacts.apis.io/bifrost/skills/bifrost-provider-management.md
slug: bifrost
tags:
- AI Gateway
- LLM
- Load Balancing
- Open Source
- OpenAI-Compatible
- MCP
use_cases:
- description: Build applications that can seamlessly switch between OpenAI, Anthropic, and other providers.
  name: Multi-Provider AI Applications
- description: Route requests to cheaper providers during peak costs or use caching to reduce API spend.
  name: Cost Optimization
- description: Ensure AI features remain available by failing over across multiple provider accounts.
  name: High Availability AI
- description: Enable AI agents to discover and execute tools through the MCP gateway protocol.
  name: AI Agent Tooling
- description: A/B test different models and providers without changing application code.
  name: LLM Provider Evaluation
website: https://www.getmaxim.ai/bifrost/enterprise
---
