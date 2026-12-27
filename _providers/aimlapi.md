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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 1
  name: AIMLAPI Agentic Access
  operation_count: 40
  slug: aimlapi-agentic-access
  summary_line: 40 operations · 28 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  description: '## **Creating an API Key** To create a new API key Sign-ip to [app.aimlapi.com](https://app.aimlapi.com), navigate to Key Management page and create an API Key Note that your Keys only work with an Ac'
  name: AIMLAPI API Key Management API
  phrasing_intents:
  - id: putApiKeysByIdDisable
    intent: Disable an API key
    question: How do I revoke a leaked API key?
  - id: putApiKeysByIdEnable
    intent: Re-enable a disabled API key
    question: Can I turn a disabled API key back on?
  phrasing_ops: 2
  slug: aimlapi-api-key-management-api
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  description: The Assistants API from AIMLAPI — 2 operation(s) for assistants.
  name: AIMLAPI Assistants API
  phrasing_intents:
  - id: getAssistants
    intent: List my AI assistants
    question: Which AI assistants have I created?
  - id: postAssistants
    intent: Create an AI assistant
    question: How do I create a new AI assistant?
  - id: getAssistantsByAssistantId
    intent: Get one AI assistant
    question: What are the details of a specific assistant?
  - id: postAssistantsByAssistantId
    intent: Update an AI assistant
    question: How do I change an existing assistant's settings?
  phrasing_ops: 4
  slug: aimlapi-assistants-api
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  description: Given a prompt and/or an input image, the model will generate a new image.
  name: AIMLAPI Images API
  phrasing_intents:
  - id: _v1_images_generations
    intent: Generate an image from a prompt
    question: How do I generate an image with the older v1 images endpoint?
  - id: _v1_images_edits
    intent: Edit an image with the older v1 endpoint
    question: Can I edit an existing image with the older v1 images endpoint?
  - id: postImagesGenerations
    intent: Create an image from a prompt
    question: How do I create an image from a prompt with the AIMLAPI endpoint?
  phrasing_ops: 3
  slug: aimlapi-images-api
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  conformant_ops: 0
  description: List and describe the various models available in the API. You can refer to the [Models](https://aimlapi.com/models) documentation to understand what models are available and the differences between t
  name: AIMLAPI Models API
  phrasing_intents:
  - id: getModels
    intent: List available AI models
    question: Which AI models are available to me right now?
  phrasing_ops: 1
  slug: aimlapi-models-api
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  description: The Threads API from AIMLAPI — 1 operation(s) for threads.
  name: AIMLAPI Threads API
  phrasing_intents:
  - id: postThreads
    intent: Create a thread for chat
    question: How do I start a new chat thread?
  phrasing_ops: 1
  slug: aimlapi-threads-api
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  description: The Threads > Messages API from AIMLAPI — 2 operation(s) for threads > messages.
  name: AIMLAPI Threads > Messages API
  phrasing_intents:
  - id: getThreadsByThreadIdMessages
    intent: List messages in a thread
    question: What messages have been sent in a particular thread?
  - id: postThreadsByThreadIdMessages
    intent: Add a message to a thread
    question: How do I send a new message into an existing thread?
  - id: getThreadsByThreadIdMessagesByMessageId
    intent: Get a message in a thread
    question: What did a specific message in a thread say?
  - id: postThreadsByThreadIdMessagesByMessageId
    intent: Update a message in a thread
    question: How do I edit a message that was already sent in a thread?
  phrasing_ops: 4
  slug: aimlapi-threads-messages-api
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  description: The Threads > Runs API from AIMLAPI — 2 operation(s) for threads > runs.
  name: AIMLAPI Threads > Runs API
  phrasing_intents:
  - id: getThreadsByThreadIdRuns
    intent: List the runs in a thread
    question: What runs have been run on a thread so far?
  - id: postThreadsByThreadIdRuns
    intent: Start a new run on a thread
    question: How do I kick off a new run on an existing thread?
  - id: postThreadsByThreadIdRunsByRunId
    intent: Update a run on a thread
    question: Can I update a run that is already running on a thread?
  - id: getThreadsByThreadIdRunsByRunId
    intent: Get one run on a thread
    question: What is the status of a specific run on a thread?
  phrasing_ops: 4
  slug: aimlapi-threads-runs-api
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  description: The Voice API from AIMLAPI — 2 operation(s) for voice.
  name: AIMLAPI Voice API
  phrasing_intents:
  - id: postStt
    intent: Convert speech to text
    question: How do I transcribe an audio file into text?
  - id: postTts
    intent: Convert text to speech
    question: How do I turn text into a spoken audio file?
  phrasing_ops: 2
  slug: aimlapi-voice-api
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  description: The [WIP] Completions API from AIMLAPI — 1 operation(s) for [wip] completions.
  name: AIMLAPI [WIP] Completions API
  phrasing_intents:
  - id: postCompletions
    intent: Generate a text completion for a prompt
    question: How do I get a model to finish a piece of text I give it?
  phrasing_ops: 1
  slug: aimlapi-wip-completions-api
- description: AI/ML API's first-party remote Model Context Protocol server at https://mcp.aimlapi.com/mcp — Streamable HTTP with OAuth 2.1, PKCE and dynamic client registration, so no API key is pasted into the cli
  name: AIMLAPI MCP Server
  slug: aimlapi-mcp-server
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  description: The Batches API from AIMLAPI — 2 operation(s) for batches.
  name: AIMLAPI Batches API
  phrasing_intents:
  - id: _v1_batches
    intent: Create a batch of requests
    question: How do I send many requests in one call?
  - id: getV1Batches
    intent: List batch jobs
    question: Which batch jobs have I submitted?
  - id: _v1_batches_cancel_:batch_id
    intent: Cancel a batch job
    question: Can I cancel a batch job I submitted?
  phrasing_ops: 3
  slug: aimlapi-batches-api
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  description: The Embeddings API from AIMLAPI — 1 operation(s) for embeddings.
  name: AIMLAPI Embeddings API
  phrasing_intents:
  - id: _v1_embeddings
    intent: Create text embeddings
    question: How do I turn a prompt into vector embeddings?
  phrasing_ops: 1
  slug: aimlapi-embeddings-api
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  description: The Generate API from AIMLAPI — 2 operation(s) for generate.
  name: AIMLAPI Generate API
  phrasing_intents:
  - id: _v2_generate_audio
    intent: Generate speech from text with the v2 API
    question: Can I use the v2 endpoint to turn text into speech?
  - id: getV2GenerateAudio
    intent: Get a generated audio file
    question: How do I fetch an audio file generated by a model?
  - id: _v2_generate_audio_preprocess
    intent: Analyze reference audio before generation
    question: How do I analyze a reference audio clip before generating speech?
  phrasing_ops: 3
  slug: aimlapi-generate-api
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  description: The Messages API from AIMLAPI — 1 operation(s) for messages.
  name: AIMLAPI Messages API
  phrasing_intents:
  - id: _v1_messages
    intent: Send a chat message
    question: How do I send a chat message to an AIML agent?
  phrasing_ops: 1
  slug: aimlapi-messages-api
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  description: The Ocr API from AIMLAPI — 1 operation(s) for ocr.
  name: AIMLAPI Ocr API
  phrasing_intents:
  - id: _v1_ocr
    intent: Extract text from an image with OCR
    question: How do I turn a scanned document image into searchable text?
  phrasing_ops: 1
  slug: aimlapi-ocr-api
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  description: The Responses API from AIMLAPI — 2 operation(s) for responses.
  name: AIMLAPI Responses API
  phrasing_intents:
  - id: _v1_responses
    intent: Send a v1 API response
    question: How do I send a response back to an AIML API client using the v1 endpoint?
  - id: _v1_responses_:response_id
    intent: Get a model response
    question: How do I fetch a specific response I created?
  phrasing_ops: 2
  slug: aimlapi-responses-api
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  description: The Stt API from AIMLAPI — 2 operation(s) for stt.
  name: AIMLAPI Stt API
  phrasing_intents:
  - id: _v1_stt_create
    intent: Transcribe speech to text
    question: How do I transcribe an audio file into text?
  - id: _v1_stt_:generation_id
    intent: Get a speech-to-text generation
    question: What text did a speech-to-text generation produce?
  phrasing_ops: 2
  slug: aimlapi-stt-api
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  description: The Tts API from AIMLAPI — 1 operation(s) for tts.
  name: AIMLAPI Tts API
  phrasing_intents:
  - id: _v1_tts
    intent: Convert text to speech
    question: How do I turn a text prompt into spoken audio?
  phrasing_ops: 1
  slug: aimlapi-tts-api
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  description: The Video API from AIMLAPI — 1 operation(s) for video.
  name: AIMLAPI Video API
  phrasing_intents:
  - id: _v2_video_generations
    intent: Generate a video with the v2 API
    question: How do I generate a video using the newer v2 video generation endpoint?
  - id: getV2VideoGenerations
    intent: Get a video generation by ID
    question: How do I check the status of a video generation I started?
  phrasing_ops: 2
  slug: aimlapi-video-api
- baseURL: https://api.aimlapi.com
  baseurl_source: declared
  description: The Chat Completions API from AIMLAPI — 2 operation(s) for chat completions.
  name: AIMLAPI Chat Completions API
  phrasing_intents:
  - id: _v1_chat_completions
    intent: Get a chat completion over v1
    question: How do I send a chat message and get a completion back with the v1 endpoint?
  - id: postChatCompletions
    intent: Get a chat model's completion for a prompt
    question: How do I get a chat model to respond to a prompt?
  phrasing_ops: 2
  slug: aimlapi-chat-completions-api
artifact_total: 88
collections:
- collection_type: open
  name: AIMLAPI AI/ML API Documentation API Key Management API
  slug: open-aimlapi-api-key-management-api
- collection_type: open
  name: AIMLAPI AI/ML API Documentation API Key Management Assistants API
  slug: open-aimlapi-assistants-api
- collection_type: open
  name: AIMLAPI AI/ML API Documentation API Key Management Chat API
  slug: open-aimlapi-chat-api
- collection_type: open
  name: AIMLAPI AI/ML API Documentation API Key Management Images API
  slug: open-aimlapi-images-api
- collection_type: open
  name: AIMLAPI AI/ML API Documentation API Key Management Models API
  slug: open-aimlapi-models-api
- collection_type: open
  name: AIMLAPI AI/ML API Documentation API Key Management Threads API
  slug: open-aimlapi-threads-api
- collection_type: open
  name: AIMLAPI AI/ML API Documentation API Key Management Threads > Messages API
  slug: open-aimlapi-threads-messages-api
- collection_type: open
  name: AIMLAPI AI/ML API Documentation API Key Management Threads > Runs API
  slug: open-aimlapi-threads-runs-api
- collection_type: open
  name: AIMLAPI AI/ML API Documentation API Key Management Voice API
  slug: open-aimlapi-voice-api
- collection_type: open
  name: AIMLAPI AI/ML API Documentation API Key Management [WIP] Completions API
  slug: open-aimlapi-wip-completions-api
- collection_type: open
  name: AIMLAPI AI/ML API Documentation
  slug: open-aimlapi
common:
- group: commercial
  href: https://artifacts.apis.io/aimlapi/finops/aimlapi-finops.yml
  title: ''
  type: FinOps
  url: finops/aimlapi-finops.yml
- group: other
  href: https://artifacts.apis.io/aimlapi/capabilities/aimlapi-capability-edges.yml
  title: AIMLAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/aimlapi-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aimlapi.com/
- group: agent
  href: https://artifacts.apis.io/aimlapi/agentic-access/aimlapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aimlapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aimlapi/security/aimlapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aimlapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aimlapi/authentication/aimlapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aimlapi-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aimlapi
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/aimlapi
- group: company
  title: Explore AI with AIMLAPI Blog - Insights, Innovations, and Success Stories
  type: Blog
  url: https://aimlapi.com/blog
- group: commercial
  title: Pricing
  type: Pricing
  url: https://aimlapi.com/ai-ml-api-pricing
- group: docs
  title: Introduction | AI/ML API Documentation
  type: Documentation
  url: https://docs.aimlapi.com/
- group: operate
  title: Can I use API in Python? | AI/ML API Documentation
  type: FAQ
  url: https://docs.aimlapi.com/faq/can-i-use-api-in-python
- group: operate
  title: 'AI/ML API Changelog: Latest Features and Improvements'
  type: ChangeLog
  url: https://aimlapi.com/changelog
- group: start
  title: AI/ML API - Sign up
  type: Signup
  url: https://aimlapi.com/app/sign-up/
- group: other
  title: 'Join the AI/ML API Affiliate Program: Empower Innovation & Earn Rewards'
  type: Affiliate
  url: https://aimlapi.com/affiliate
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://aimlapi.com/privacy-policy
- group: commercial
  title: Terms and Conditions - aimlapi.com - 200+ AI Models via 1 API
  type: TermsOfService
  url: https://aimlapi.com/terms-and-conditions
- group: design
  href: https://artifacts.apis.io/aimlapi/rules/aimlapi-spectral-rules.yml
  title: AIMLAPI Spectral Rules
  type: SpectralRules
  url: rules/aimlapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/aimlapi/vocabulary/aimlapi-vocabulary.yaml
  title: AIMLAPI Vocabulary
  type: Vocabulary
  url: vocabulary/aimlapi-vocabulary.yaml
- group: agent
  title: ''
  type: LlmsText
  url: https://aimlapi.com/llms.txt
- group: docs
  href: https://artifacts.apis.io/aimlapi/openapi/_original/aimlapi-inference-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/aimlapi-inference-openapi.yml
- group: other
  href: https://artifacts.apis.io/aimlapi/overlays/aimlapi-inference-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aimlapi-inference-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/aimlapi/mcp/aimlapi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aimlapi-mcp.yml
- group: build
  href: https://artifacts.apis.io/aimlapi/mcp/aimlapi-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aimlapi-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/aimlapi/packages/aimlapi-packages.yml
  title: ''
  type: Packages
  url: packages/aimlapi-packages.yml
- group: build
  href: https://artifacts.apis.io/aimlapi/packages/aimlapi-packages.yml
  title: ''
  type: SDKs
  url: packages/aimlapi-packages.yml
- group: agent
  href: https://artifacts.apis.io/aimlapi/well-known/aimlapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aimlapi-well-known.yml
- group: design
  href: https://artifacts.apis.io/aimlapi/conformance/aimlapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aimlapi-conformance.yml
- group: design
  href: https://artifacts.apis.io/aimlapi/errors/aimlapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aimlapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aimlapi/lifecycle/aimlapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aimlapi-lifecycle.yml
- group: operate
  title: AI/ML API Status
  type: StatusPage
  url: https://status.aimlapi.com/
- group: operate
  href: https://artifacts.apis.io/aimlapi/lifecycle/aimlapi-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/aimlapi-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/aimlapi/scopes/aimlapi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aimlapi-scopes.yml
- group: design
  href: https://artifacts.apis.io/aimlapi/conventions/aimlapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aimlapi-conventions.yml
- group: design
  href: https://artifacts.apis.io/aimlapi/data-model/aimlapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aimlapi-data-model.yml
- group: operate
  href: https://artifacts.apis.io/aimlapi/changelog/aimlapi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aimlapi-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/aimlapi/plans/aimlapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aimlapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aimlapi/rate-limits/aimlapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aimlapi-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/aimlapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/aimlapi/llms/aimlapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aimlapi-llms.txt
- group: operate
  title: AI/ML API Help Center
  type: Support
  url: https://help.aimlapi.com/
- group: start
  title: AI/ML API Quickstart
  type: GettingStarted
  url: https://docs.aimlapi.com/quickstart/simple-model
- group: docs
  title: AI/ML API Reference
  type: APIReference
  url: https://api.aimlapi.com/docs
- group: other
  title: AI/ML API Playground
  type: Playground
  url: https://aimlapi.com/app
- group: operate
  title: AI/ML API Discord
  type: Discord
  url: https://discord.gg/vayNtU9ThM
- group: commercial
  href: https://artifacts.apis.io/aimlapi/terms/aimlapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aimlapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aimlapi/privacy/aimlapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aimlapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aimlapi/eligibility/aimlapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aimlapi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aimlapi/data-license/aimlapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aimlapi-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aimlapi/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aimlapi/openclaw-plugin
created: '2025-01-07'
description: AIMLAPI is a unified AI model API gateway providing access to 400+ state-of-the-art AI models from OpenAI, Anthropic, Google, Meta, DeepSeek, Mistral, Stability AI, and 40+ other providers through a single OpenAI-compatible API. Supported modalities include text/chat LLMs, image generation, video generation, music generation, speech-to-text, text-to-speech, vision/OCR, embeddings, and 3D generation.
examples:
- key_count: 5
  name: AIMLAPI Api Key Example
  slug: aimlapi-api-key-example
- key_count: 8
  name: AIMLAPI Chat Completion Request Example
  slug: aimlapi-chat-completion-request-example
- key_count: 6
  name: AIMLAPI Chat Completion Response Example
  slug: aimlapi-chat-completion-response-example
- key_count: 4
  name: AIMLAPI Embedding Request Example
  slug: aimlapi-embedding-request-example
- key_count: 6
  name: AIMLAPI Image Generation Request Example
  slug: aimlapi-image-generation-request-example
- key_count: 3
  name: AIMLAPI Message Example
  slug: aimlapi-message-example
- key_count: 4
  name: AIMLAPI Model Info Example
  slug: aimlapi-model-info-example
features:
- description: Access to 400+ models from OpenAI, Anthropic, Google, Meta, DeepSeek, Mistral, Stability AI, and 40+ providers.
  name: 400+ AI Models
- description: Drop-in replacement for OpenAI API — use existing OpenAI client libraries with AIMLAPI endpoint.
  name: OpenAI-Compatible API
- description: Chat completions, completion, function calling, streaming, reasoning, and code generation.
  name: Text and Chat Completions
- description: Generate images via DALL-E, Flux, Stable Diffusion, and other image generation models.
  name: Image Generation
- description: Generate video via Sora 2, Runway, and other video generation models.
  name: Video Generation
- description: Text-to-speech and speech-to-text transcription via Whisper and other speech models.
  name: Speech Models
- description: AI music generation via dedicated music models.
  name: Music Generation
- description: Image understanding, visual question answering, and OCR via vision-capable LLMs.
  name: Vision and OCR
- description: Generate vector embeddings for semantic search and RAG applications.
  name: Embeddings
- description: Online playground for experimenting with all available models without writing code.
  name: Playground
finops:
- has_sources: true
  method: derived
  name: AIMLAPI Finops
  primary_unit: 1m tokens input
  service_category: ''
  slug: aimlapi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aimlapi.png
integrations:
- description: Use the official OpenAI Python and Node.js SDKs with AIMLAPI base URL.
  name: OpenAI SDK
- description: Integrate AIMLAPI models with LangChain for agentic AI workflows.
  name: LangChain
- description: Use AIMLAPI with LlamaIndex for RAG and document intelligence pipelines.
  name: LlamaIndex
- description: Build AI-powered web apps using Vercel AI SDK with AIMLAPI as backend.
  name: Vercel AI SDK
- description: Native Python integration via requests library or OpenAI client.
  name: Python
- description: Node.js integration via OpenAI npm package pointed at AIMLAPI endpoint.
  name: Node.js
json_schemas:
- name: ApiKey
  property_count: 5
  slug: aimlapi-api-key
- name: ChatCompletionRequest
  property_count: 8
  slug: aimlapi-chat-completion-request
- name: ChatCompletionResponse
  property_count: 6
  slug: aimlapi-chat-completion-response
- name: EmbeddingRequest
  property_count: 4
  slug: aimlapi-embedding-request
- name: ImageGenerationRequest
  property_count: 6
  slug: aimlapi-image-generation-request
- name: Message
  property_count: 3
  slug: aimlapi-message
- name: ModelInfo
  property_count: 4
  slug: aimlapi-model-info
json_structures:
- name: AIMLAPI Api Key Structure
  property_count: 5
  slug: aimlapi-api-key-structure
- name: AIMLAPI Chat Completion Request Structure
  property_count: 8
  slug: aimlapi-chat-completion-request-structure
- name: AIMLAPI Chat Completion Response Structure
  property_count: 6
  slug: aimlapi-chat-completion-response-structure
- name: AIMLAPI Embedding Request Structure
  property_count: 4
  slug: aimlapi-embedding-request-structure
- name: AIMLAPI Image Generation Request Structure
  property_count: 6
  slug: aimlapi-image-generation-request-structure
- name: AIMLAPI Message Structure
  property_count: 3
  slug: aimlapi-message-structure
- name: AIMLAPI Model Info Structure
  property_count: 4
  slug: aimlapi-model-info-structure
jsonld:
- class_count: 5
  name: Aimlapi Context
  property_count: 10
  slug: aimlapi-context
layout: provider
mcp_servers:
- description: AI/ML API publishes a first-party REMOTE Model Context Protocol server at https://mcp.aimlapi.com/mcp, documented on its own quickstart page and advertised from the site llms.txt. It is Streamable HTT
  name: AIMLAPI MCP Server
  slug: aimlapi-mcp-yml
modified: '2026-09-16'
name: AIMLAPI
nav: Providers
network: true
overview: 'AIMLAPI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including API Key Management API, Assistants API, Images API, and 17 more. Tagged areas include Artificial Intelligence, Machine Learning, AI Models, LLM, and Image Generation.


  The AIMLAPI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  AIMLAPI''s developer surface includes authentication, engineering blog, pricing, documentation, FAQ, changelog, signup flow, and 44 more developer resources.'
plans:
- name: AIMLAPI Plans Pricing
  plan_count: 8
  slug: aimlapi-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: AIMLAPI Rate Limits
  slug: aimlapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: AIMLAPI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: aimlapi-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: AIMLAPI API Rules
  rule_count: 17
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 10
  slug: aimlapi-spectral-rules
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 17.9
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.49
  coverage:
    artifact_dirs: 43
    catalog_earned: 80.0
    catalog_earned_first_party: 20.0
    catalog_gap: 35.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 45.5
    contract_quality: 54.0
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 59.5
  previous_composite: 63.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aimlapi/aimlapi-2026-06-20T171417.png
security:
- kind: authentication
  name: AIMLAPI Authentication
  slug: aimlapi-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: AIMLAPI Domain Security
  slug: aimlapi-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 4
skills:
- name: aimlapi-choose-and-call-a-model
  slug: aimlapi-choose-and-call-a-model
  url: https://artifacts.apis.io/aimlapi/skills/aimlapi-choose-and-call-a-model.md
- name: aimlapi-run-a-long-generation
  slug: aimlapi-run-a-long-generation
  url: https://artifacts.apis.io/aimlapi/skills/aimlapi-run-a-long-generation.md
- name: aimlapi-run-an-agent-safely
  slug: aimlapi-run-an-agent-safely
  url: https://artifacts.apis.io/aimlapi/skills/aimlapi-run-an-agent-safely.md
- name: aimlapi-track-what-a-call-cost
  slug: aimlapi-track-what-a-call-cost
  url: https://artifacts.apis.io/aimlapi/skills/aimlapi-track-what-a-call-cost.md
slug: aimlapi
tags:
- Artificial Intelligence
- Machine Learning
- AI Models
- LLM
- Image Generation
- Video Generation
- Speech
- Embeddings
- API Gateway
- Developer Tools
use_cases:
- description: Build conversational AI chatbots and virtual assistants using leading LLMs.
  name: AI Chatbot Development
- description: Automate text, image, video, and music content generation for media and marketing.
  name: Content Generation
- description: Build retrieval-augmented generation applications using embeddings and LLMs.
  name: RAG Applications
- description: Integrate AI code generation and review capabilities into developer tools.
  name: Code Generation
- description: Extract information and summarize documents using vision and LLM models.
  name: Document Processing
- description: Add speech-to-text transcription and text-to-speech synthesis to applications.
  name: Voice Applications
website: https://aimlapi.com/
---
