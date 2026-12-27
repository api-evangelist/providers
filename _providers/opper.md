---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 80
  human_in_the_loop: 8
  name: Opper AI Agentic Access
  operation_count: 139
  slug: opper-agentic-access
  summary_line: 139 operations · 80 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  description: Caller identity, credits, and usage
  name: Opper AI Account API
  phrasing_intents:
  - id: getMe
    intent: Get my identity and credits
    question: Which organization and project am I calling as?
  phrasing_ops: 1
  slug: opper-account-api
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  description: Async generation status and downloads
  name: Opper AI Artifacts API
  phrasing_intents:
  - id: deleteArtifact
    intent: Delete an artifact generation result
    question: How do I clean up an artifact I already saved?
  - id: getArtifactStatus
    intent: Check an artifact generation's status
    question: Has my artifact generation finished?
  phrasing_ops: 2
  slug: opper-artifacts-api
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  description: Text-to-speech and speech-to-text
  name: Opper AI Audio API
  phrasing_intents:
  - id: createAudioGeneration
    intent: Generate music or sound effects from a prompt
    question: How do I generate a soundtrack or sound effect from a text prompt?
  - id: createMusic
    intent: Generate a song or instrumental from a prompt
    question: How do I generate a full song from a genre and mood description?
  - id: createSpeech
    intent: Convert text to spoken audio (TTS)
    question: How do I turn a script into spoken audio?
  - id: createTranscription
    intent: Transcribe speech to text
    question: How do I turn an audio recording into text?
  - id: listVoices
    intent: List available voices for speech generation
    question: Which voices can I use for text-to-speech?
  - id: createVoice
    intent: Clone a custom voice from a sample
    question: How do I clone my own voice or a speaker's voice from a short sample?
  - id: deleteVoice
    intent: Delete a custom voice
    question: How do I remove a custom voice I no longer need?
  - id: getVoice
    intent: Get a custom voice
    question: How do I look up one of my custom voices by its id?
  phrasing_ops: 8
  slug: opper-audio-api
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  description: The Compatibility API from Opper AI — 15 operation(s) for compatibility.
  name: Opper AI Compatibility API
  phrasing_intents:
  - id: createSpeechOpenAICompat
    intent: Generate speech from text (OpenAI-compatible)
    question: How do I turn a text prompt into spoken audio with the OpenAI speech endpoint?
  - id: chatCompletions
    intent: Chat completions (OpenAI-compatible)
    question: How do I send a chat message to a model through the OpenAI chat endpoint?
  - id: createDecision
    intent: Evaluate a decision (OpenAI Decisions-compatible)
    question: How do I get a model to answer yes/no questions over a piece of text?
  - id: createEmbeddings
    intent: Create embeddings (OpenAI-compatible)
    question: How do I turn text into vector embeddings with the OpenAI embeddings endpoint?
  - id: listOpenAICompatModels
    intent: List OpenAI-compatible models
    question: Which models can I call through the OpenAI-compatible base URL?
  - id: createOpenResponse
    intent: Generate an OpenResponses answer
    question: How do I get an OpenResponses-style answer from a model?
  - id: createResponse
    intent: Generate a chat-style response
    question: How do I get a chat-style answer from a model through the OpenAI Responses endpoint?
  - id: createMessage
    intent: Generate a chat message (Anthropic Messages-compatible)
    question: How do I send a chat message to a model through the Anthropic Messages endpoint?
  phrasing_ops: 15
  slug: opper-compatibility-api
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  description: Reusable file storage for media inputs and generated outputs
  name: Opper AI Files API
  phrasing_intents:
  - id: listFiles
    intent: List uploaded files
    question: Which images and videos have I uploaded to my project?
  - id: uploadFile
    intent: Upload an image or video
    question: How do I upload an image so it can be used as a reference in a video?
  - id: getFilesUsage
    intent: Check file storage usage
    question: How much of my file storage quota is used up?
  - id: deleteFile
    intent: Delete a file
    question: How do I remove an uploaded image or video?
  - id: getFile
    intent: Get a file's metadata
    question: What are the details of a file I uploaded?
  - id: updateFile
    intent: Set or clear a file's expiry
    question: Can I make an uploaded file expire automatically?
  - id: getFileContent
    intent: Get a download URL for a file
    question: How do I download an uploaded image or video?
  phrasing_ops: 7
  slug: opper-files-api
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  description: Schema-driven function management and execution
  name: Opper AI Functions API
  phrasing_intents:
  - id: realtimeAdhocWebSocket
    intent: Open a scriptless realtime WebSocket
    question: How do I connect to a model-driven realtime WebSocket without writing a script?
  - id: createRealtimeSession
    intent: Mint a realtime ticket for the browser
    question: How does the browser get a ticket to open a realtime WebSocket?
  - id: realtimeWebSocket
    intent: Connect to a realtime voice agent WebSocket
    question: How do I connect to a voice agent over WebSocket?
  phrasing_ops: 3
  slug: opper-functions-api
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  description: Recorded HTTP request/response generations
  name: Opper AI Generations API
  phrasing_intents:
  - id: listGenerations
    intent: List recorded generations
    question: Which recorded generations match my semantic search?
  - id: deleteGeneration
    intent: Delete a recorded generation
    question: Can I delete a generation I no longer need?
  - id: getGeneration
    intent: Get a recorded generation
    question: How do I see the request and response of one generation?
  phrasing_ops: 3
  slug: opper-generations-api
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  description: Synchronous image generation
  name: Opper AI Images API
  phrasing_intents:
  - id: createImage
    intent: Generate an image from a prompt
    question: How do I generate an image from a text prompt?
  phrasing_ops: 1
  slug: opper-images-api
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  description: Programmatic project and API-key management. Authenticates with an `op-mak-…` management token; available on the control_plane and enterprise plans.
  name: Opper AI Management API
  phrasing_intents:
  - id: callManagementMCP
    intent: Call the management API over MCP
    question: How do I call the management API from an AI agent over Model Context Protocol?
  - id: listManagementControlRules
    intent: List control rules
    question: Which control rules apply to my project?
  - id: createManagementControlRule
    intent: Create a control rule
    question: How do I create a new control rule for a function?
  - id: deleteManagementControlRule
    intent: Delete a control rule
    question: How do I stop enforcing a control rule without deleting it?
  - id: updateManagementControlRule
    intent: Update a control rule
    question: Can I change the config of an existing control rule?
  - id: listManagementDynamicRoutes
    intent: List dynamic routing routes
    question: Which dynamic routes exist in my organization?
  - id: createManagementDynamicRoute
    intent: Create a dynamic route draft
    question: How do I create a new dynamic route for routing model calls?
  - id: deleteManagementDynamicRoute
    intent: Delete a dynamic route
    question: How do I delete a dynamic route so its name stops routing calls?
  phrasing_ops: 32
  slug: opper-management-api
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  conformant_ops: 2
  description: Model registry and capabilities
  name: Opper AI Models API
  phrasing_intents:
  - id: listAudioModels
    intent: List audio models
    question: Which speech and transcription models does Opper support for audio endpoints?
  - id: listImageModels
    intent: List image generation models
    question: Which models can generate images through the /v3/images endpoint?
  - id: listModels
    intent: List all models
    question: What models are available across all types and providers?
  - id: listUnavailableModels
    intent: List models not callable on this server
    question: Which models are in the catalog but not callable on my server right now?
  - id: listOCRModels
    intent: List OCR models
    question: Which models can I use for OCR with the /v3/ocr endpoint?
  - id: listProviders
    intent: List model providers
    question: Which companies provide the models served by Opper?
  - id: listVideoModels
    intent: List video models
    question: Which models can generate or edit video?
  phrasing_ops: 7
  slug: opper-models-api
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  description: The OCR API from Opper AI — 1 operation(s) for ocr.
  name: Opper AI OCR API
  phrasing_intents:
  - id: createOCR
    intent: Extract text from a document or image
    question: How do I turn a scanned PDF into searchable text?
  phrasing_ops: 1
  slug: opper-ocr-api
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  description: The Rerank API from Opper AI — 1 operation(s) for rerank.
  name: Opper AI Rerank API
  phrasing_intents:
  - id: createRerank
    intent: Rerank documents by relevance to a query
    question: How do I reorder a list of documents so the most relevant ones come first?
  phrasing_ops: 1
  slug: opper-rerank-api
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  description: Roundtable endpoint — fan out a query to multiple LLMs and combine results
  name: Opper AI Roundtable API
  phrasing_intents:
  - id: createRoundtable
    intent: Ask several models a question and combine answers
    question: How do I get an answer from multiple large models at once?
  phrasing_ops: 1
  slug: opper-roundtable-api
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  description: The Spans API from Opper AI — 3 operation(s) for spans.
  name: Opper AI Spans API
  phrasing_intents:
  - id: createSpan
    intent: Start a trace span
    question: How do I start a new trace span for a generation?
  - id: deleteSpan
    intent: Delete a trace span
    question: How do I delete a span I no longer need?
  - id: getSpan
    intent: Get a trace span
    question: How do I read the input, output and error of a span?
  - id: updateSpan
    intent: Update a trace span
    question: How do I record the error a span produced?
  - id: listSpanEvents
    intent: List events on a span
    question: What guardrail, feedback or evaluation events happened on a span?
  - id: createSpanEvent
    intent: Record an event on a span
    question: How do I record a guardrail violation on a span?
  phrasing_ops: 6
  slug: opper-spans-api
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  conformant_ops: 1
  description: System health and status
  name: Opper AI System API
  phrasing_intents:
  - id: healthCheck
    intent: Check the server health
    question: Is the Opper server up right now?
  - id: getOpenAPISpecJSON
    intent: Get the OpenAPI spec as JSON
    question: Where can I download the OpenAPI specification as JSON?
  - id: getOpenAPISpecYAML
    intent: Get the OpenAPI spec as YAML
    question: Can I get the OpenAPI spec as YAML instead of JSON?
  phrasing_ops: 3
  slug: opper-system-api
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  description: Web search, fetch, and other utility tools
  name: Opper AI Tools API
  phrasing_intents:
  - id: resolveModel
    intent: Choose the best model for a prompt
    question: Which model is best for a given prompt with my preferences?
  - id: webFetch
    intent: Fetch a webpage as markdown
    question: How do I scrape a webpage and get it back as markdown?
  - id: webSearch
    intent: Search the web and return snippets
    question: What does the web say about a given query?
  phrasing_ops: 3
  slug: opper-tools-api
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  description: The Traces API from Opper AI — 3 operation(s) for traces.
  name: Opper AI Traces API
  phrasing_intents:
  - id: listTraces
    intent: List generation traces
    question: Which generation traces have I run?
  - id: deleteTrace
    intent: Delete a generation trace
    question: Can I delete a generation trace?
  - id: getTrace
    intent: Get a generation trace
    question: What happened in a particular generation trace?
  - id: listTraceEvents
    intent: List events in a generation trace
    question: What guardrail, feedback or evaluation events happened in a trace?
  phrasing_ops: 4
  slug: opper-traces-api
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  conformant_ops: 0
  description: The User delegation API from Opper AI — 30 operation(s) for user delegation.
  name: Opper AI User delegation API
  phrasing_intents:
  - id: callUserMCP
    intent: Call the MCP server with a delegated user key
    question: How do I invoke an MCP method through the MCP server with my own user key?
  - id: userListOrganizationPersonalKeys
    intent: List my organization personal keys
    question: Which personal runtime keys do I have in my organization?
  - id: userCreateOrganizationPersonalKey
    intent: Create an organization personal key
    question: How do I create a personal runtime key for my organization?
  - id: userDeleteOrganizationPersonalKey
    intent: Revoke an organization personal key
    question: How do I revoke a personal runtime key in my organization?
  - id: userCallModelWithOrgKey
    intent: Chat with a model using my personal key
    question: How do I send a chat completion using my own organization personal key?
  - id: userGetTraceWithOrgKey
    intent: Read a trace with my personal key
    question: How do I read a retained trace using my own personal key?
  - id: userGetContext
    intent: Read the connected account context
    question: What user, organization and plan am I connected to?
  - id: userGetAllowedModels
    intent: Read the effective model allowlist
    question: Which models am I allowed to use, according to the policy?
  phrasing_ops: 40
  slug: opper-user-delegation-api
- baseURL: https://api.opper.ai/v3
  baseurl_source: declared
  description: Asynchronous video generation
  name: Opper AI Videos API
  phrasing_intents:
  - id: createVideo
    intent: Generate a video from a prompt
    question: How do I generate a video from a text prompt?
  phrasing_ops: 1
  slug: opper-videos-api
artifact_total: 67
common:
- group: commercial
  href: https://artifacts.apis.io/opper/finops/opper-finops.yml
  title: ''
  type: FinOps
  url: finops/opper-finops.yml
- group: build
  href: https://artifacts.apis.io/opper/integrations/opper-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/opper-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/opper/capabilities/opper-capability-edges.yml
  title: Opper AI Business Capability Map
  type: CapabilityMap
  url: capabilities/opper-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/opper/agentic-access/opper-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opper-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/opper/plans/opper-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opper-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/opper/rules/opper-rules.yml
  title: ''
  type: Spectral
  url: rules/opper-rules.yml
- group: design
  href: https://artifacts.apis.io/opper/json-ld/opper-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opper-context.jsonld
- group: design
  href: https://artifacts.apis.io/opper/vocabulary/opper-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opper-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opper/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opper/data-model/opper-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opper-data-model.yml
- group: build
  href: https://artifacts.apis.io/opper/cli/opper-cli.yml
  title: ''
  type: CLI
  url: cli/opper-cli.yml
- group: design
  href: https://artifacts.apis.io/opper/conventions/opper-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/opper-conventions.yml
- group: design
  href: https://artifacts.apis.io/opper/conventions/opper-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opper-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.opper.ai/
- group: auth
  title: ''
  type: Security
  url: https://opper.ai/security-overview
- group: auth
  href: https://artifacts.apis.io/opper/authentication/opper-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opper-authentication.yml
- group: design
  href: https://artifacts.apis.io/opper/errors/opper-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opper-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opper/conformance/opper-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opper-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opper/llms/opper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opper-llms.txt
- group: other
  href: https://artifacts.apis.io/opper/a2a/opper-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/opper-a2a.yml
- group: auth
  href: https://artifacts.apis.io/opper/well-known/opper-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opper-security.txt
- group: agent
  href: https://artifacts.apis.io/opper/well-known/opper-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opper-well-known.yml
- group: other
  href: https://artifacts.apis.io/opper/hosts/opper-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opper-hosts.yml
- group: other
  href: https://artifacts.apis.io/opper/vendors/opper-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opper-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opper.ai/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.opper.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opper.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://opper.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://platform.opper.ai/auth/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opper-ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://opper.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://opper.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.opper.ai/overview/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.opper.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.opper.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/opper/security/opper-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/opper-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/opper/security/opper-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opper-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opper/security/opper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opper.ai/
- group: commercial
  href: https://artifacts.apis.io/opper/terms/opper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opper/privacy/opper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opper-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/opper/compliance/opper-compliance.yml
  title: ''
  type: Attestations
  url: compliance/opper-compliance.yml
- group: other
  href: https://artifacts.apis.io/opper/eligibility/opper-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/opper-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/opper-ai/opper-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://opper.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.opper.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.opper.ai/.well-known/skills/index.json
created: '2026-10-15'
description: Opper AI provides a European AI gateway offering access to over 700 AI models via a GDPR‑compliant, ISO‑27001 certified API. It supports OpenAI‑compatible SDKs, pay‑as‑you‑go pricing, spend caps, model allowlists, and zero data retention, targeting developers building AI agents across Europe.
finops:
- has_sources: true
  method: derived
  name: Opper AI Finops
  primary_unit: platform fee on credit purchases
  service_category: ''
  slug: opper-finops
  template: false
image: https://opper.ai/images/opper-og.jpg
json_schemas:
- name: AudioGenerationRequest
  property_count: 11
  slug: opper-audio-generation-request
- name: AudioGenerationResponse
  property_count: 6
  slug: opper-audio-generation-response
- name: ChatRequest
  property_count: 20
  slug: opper-chat-request
- name: CreateManagementInviteResponse
  property_count: 9
  slug: opper-create-management-invite-response
- name: CreateSpanRequest
  property_count: 12
  slug: opper-create-span-request
- name: CreateSpanResponse
  property_count: 1
  slug: opper-create-span-response
- name: DynamicRouteCreateRequest
  property_count: 7
  slug: opper-dynamic-route-create-request
- name: DynamicRouteDetail
  property_count: 5
  slug: opper-dynamic-route-detail
- name: DynamicRouteDraftRequest
  property_count: 3
  slug: opper-dynamic-route-draft-request
- name: DynamicRouteSimulateRequest
  property_count: 5
  slug: opper-dynamic-route-simulate-request
- name: GetSpanResponse
  property_count: 1
  slug: opper-get-span-response
- name: GetTraceResponse
  property_count: 1
  slug: opper-get-trace-response
- name: ImageJobResponse
  property_count: 2
  slug: opper-image-job-response
- name: ImageRequest
  property_count: 14
  slug: opper-image-request
- name: ImageResponse
  property_count: 5
  slug: opper-image-response
- name: ManagementControlRule
  property_count: 15
  slug: opper-management-control-rule
- name: ModelResolveResponse
  property_count: 4
  slug: opper-model-resolve-response
- name: ModelsResponse
  property_count: 4
  slug: opper-models-response
- name: MusicRequest
  property_count: 11
  slug: opper-music-request
- name: OCRRequest
  property_count: 7
  slug: opper-ocrrequest
- name: OCRResponse
  property_count: 4
  slug: opper-ocrresponse
- name: response.completed
  property_count: 3
  slug: opper-orstream-event-completed
- name: response.in_progress
  property_count: 3
  slug: opper-orstream-event-response-in-progress
- name: RealtimeSessionRequest
  property_count: 3
  slug: opper-realtime-session-request
- name: RealtimeSessionResponse
  property_count: 3
  slug: opper-realtime-session-response
- name: RerankRequest
  property_count: 6
  slug: opper-rerank-request
- name: RerankResponse
  property_count: 4
  slug: opper-rerank-response
- name: RoundtableResponse
  property_count: 4
  slug: opper-roundtable-response
- name: SpeechRequest
  property_count: 8
  slug: opper-speech-request
- name: TranscriptionResponse
  property_count: 9
  slug: opper-transcription-response
- name: UpdateFileRequest
  property_count: 1
  slug: opper-update-file-request
- name: UpdateSpanRequest
  property_count: 6
  slug: opper-update-span-request
- name: VideoRequest
  property_count: 13
  slug: opper-video-request
- name: VideoResponse
  property_count: 2
  slug: opper-video-response
- name: VoiceObject
  property_count: 13
  slug: opper-voice-object
jsonld:
- class_count: 120
  name: Opper Context
  property_count: 348
  slug: opper-context
layout: provider
modified: '2026-10-15'
name: Opper AI
nav: Providers
network: true
overview: 'Opper AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account API, Artifacts API, Audio API, and 16 more. Tagged areas include Artificial Intelligence, Gateways, European, OpenAI-Compatible, and GDPR.


  The Opper AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Opper AI''s developer surface includes CLI, authentication, pricing, changelog, engineering blog, getting-started guide, documentation, and 40 more developer resources.'
plans:
- name: Opper AI Plans Pricing
  plan_count: 3
  slug: opper-plans-pricing
- name: Opper AI Price Estimates
  plan_count: 0
  slug: opper-price-estimates
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Opper AI API Rules
  rule_count: 60
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 14
  slug: opper-rules
score:
  band: exemplar
  composite: 68.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.73
  coverage:
    artifact_dirs: 39
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 35.6
    contract_quality: 74.5
    developer_ergonomics: 52.9
    discoverability: 83.9
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 68.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/opper/opper-2026-11-03T140711.png
security:
- kind: authentication
  name: Opper AI Authentication
  slug: opper-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Opper AI Domain Security
  slug: opper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Opper AI Vulnerability Disclosure
  slug: opper-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Opper AI Trust Center
  slug: opper-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: opper-create-and-deploy-dynamic-route
  slug: opper-create-and-deploy-dynamic-route
  url: https://artifacts.apis.io/opper/skills/opper-create-and-deploy-dynamic-route.md
- name: opper-realtime-session-connect
  slug: opper-realtime-session-connect
  url: https://artifacts.apis.io/opper/skills/opper-realtime-session-connect.md
- name: opper-upload-and-retrieve-file
  slug: opper-upload-and-retrieve-file
  url: https://artifacts.apis.io/opper/skills/opper-upload-and-retrieve-file.md
slug: opper
tags:
- Artificial Intelligence
- Gateways
- European
- OpenAI-Compatible
- GDPR
website: https://opper.ai/
---
