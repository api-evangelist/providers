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
  - rate-limits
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
    agentic_commerce: platform
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: xAI Agentic Access
  operation_count: 33
  slug: xai-agentic-access
  summary_line: 33 operations · 15 acting
api_count: 2
apis:
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Api Key API from xAI — 1 operation(s) for api key.
  name: xAI Api Key API
  phrasing_intents:
  - id: handle_get_api_key_info_request
    intent: Get information about an API key
    question: What permissions and status does my API key have?
  phrasing_ops: 1
  slug: xai-api-key-api
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Chat API from xAI — 2 operation(s) for chat.
  name: xAI Chat API
  phrasing_intents:
  - id: handle_generic_completion_request
    intent: Send a chat prompt and get a response
    question: How do I send a chat prompt and get a Grok chat response?
  - id: handle_get_deferred_completion_request
    intent: Get a deferred chat response
    question: How do I fetch the result of a chat completion I started earlier?
  phrasing_ops: 2
  slug: xai-chat-api
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Complete API from xAI — 1 operation(s) for complete.
  name: xAI Complete API
  phrasing_intents:
  - id: handle_generic_complete_request
    intent: Generate a text completion (legacy)
    question: Can I still use the legacy complete endpoint for text generation?
  phrasing_ops: 1
  slug: xai-complete-api
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Completions API from xAI — 1 operation(s) for completions.
  name: xAI Completions API
  phrasing_intents:
  - id: handle_sample_request
    intent: Generate a text completion
    question: How do I get a model to finish a piece of text I start?
  phrasing_ops: 1
  slug: xai-completions-api
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Documents API from xAI — 1 operation(s) for documents.
  name: xAI Documents API
  phrasing_intents:
  - id: handle_document_search_request_v2
    intent: Search documents in a collection
    question: How do I find content in my document collections that matches a query?
  phrasing_ops: 1
  slug: xai-documents-api
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Embedding Models API from xAI — 2 operation(s) for embedding models.
  name: xAI Embedding Models API
  phrasing_intents:
  - id: handle_embedding_models_list_request
    intent: List available embedding models
    question: Which embedding models can my API key access?
  - id: handle_embedding_model_get_request
    intent: Get an embedding model's details
    question: What does a specific embedding model support, like its dimensions and context length?
  phrasing_ops: 2
  slug: xai-embedding-models-api
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Embeddings API from xAI — 1 operation(s) for embeddings.
  name: xAI Embeddings API
  phrasing_intents:
  - id: handle_embedding_request
    intent: Create text embeddings
    question: How do I turn a piece of text into vector embeddings?
  phrasing_ops: 1
  slug: xai-embeddings-api
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Files API from xAI — 3 operation(s) for files.
  name: xAI Files API
  phrasing_intents:
  - id: handle_list_files_request
    intent: List files in my team's storage
    question: Which files have I uploaded to xAI storage?
  - id: handle_upload_file_request
    intent: Upload a file to storage
    question: How do I upload a file so it expires automatically?
  - id: handle_retrieve_file_request
    intent: Get metadata for a file
    question: What size and upload date does a stored file have?
  - id: handle_delete_file_request
    intent: Delete a stored file
    question: How do I permanently delete a file from storage?
  - id: handle_download_file_content_request
    intent: Download a stored file's content
    question: How do I download the raw bytes of a stored file?
  phrasing_ops: 5
  slug: xai-files-api
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Image Generation Models API from xAI — 2 operation(s) for image generation models.
  name: xAI Image Generation Models API
  phrasing_intents:
  - id: handle_image_generation_models_list_request
    intent: List image generation models
    question: Which image generation models can I use with my API key?
  - id: handle_image_generation_model_get_request
    intent: Get an image generation model
    question: What does a specific image generation model support, like its size limits?
  phrasing_ops: 2
  slug: xai-image-generation-models-api
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Images API from xAI — 2 operation(s) for images.
  name: xAI Images API
  phrasing_intents:
  - id: handle_edit_image_request
    intent: Edit an image with a prompt
    question: How do I edit an existing image with a text prompt?
  - id: handle_generate_image_request
    intent: Generate an image from a prompt
    question: How do I generate an image from a text prompt?
  phrasing_ops: 2
  slug: xai-images-api
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Language Models API from xAI — 2 operation(s) for language models.
  name: xAI Language Models API
  phrasing_intents:
  - id: handle_language_models_list_request
    intent: List available language models
    question: Which chat and image understanding models can I use?
  - id: handle_language_model_get_request
    intent: Get a language model's details
    question: What does a specific model support, like context length?
  phrasing_ops: 2
  slug: xai-language-models-api
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Messages API from xAI — 1 operation(s) for messages.
  name: xAI Messages API
  phrasing_intents:
  - id: handle_generic_messages_request
    intent: Send a chat message and get a response
    question: How do I send a chat message to the model and get a reply?
  phrasing_ops: 1
  slug: xai-messages-api
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Models API from xAI — 2 operation(s) for models.
  name: xAI Models API
  phrasing_intents:
  - id: handle_models_list_request
    intent: List models available to my key
    question: Which models can I call with my API key?
  - id: handle_model_get_request
    intent: Get a model's details
    question: What does a particular model's endpoint and pricing look like?
  phrasing_ops: 2
  slug: xai-models-api
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Responses API from xAI — 2 operation(s) for responses.
  name: xAI Responses API
  phrasing_intents:
  - id: handle_generic_model_request
    intent: Generate a response from a prompt
    question: How do I get a model to answer a question I give it?
  - id: handle_get_stored_completion_request
    intent: Retrieve a stored response
    question: Can I fetch a response I generated earlier?
  - id: handle_delete_stored_completion_request
    intent: Delete a stored response
    question: Can I delete a response I stored earlier?
  phrasing_ops: 3
  slug: xai-responses-api
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Tokenize Text API from xAI — 1 operation(s) for tokenize text.
  name: xAI Tokenize Text API
  phrasing_intents:
  - id: handle_tokenize_text_request
    intent: Tokenize text with a model
    question: How do I turn a piece of text into tokens with a model?
  phrasing_ops: 1
  slug: xai-tokenize-text-api
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Video Generation Models API from xAI — 2 operation(s) for video generation models.
  name: xAI Video Generation Models API
  phrasing_intents:
  - id: handle_video_generation_models_list_request
    intent: List video generation models
    question: Which video generation models can my API key access?
  - id: handle_video_generation_model_get_request
    intent: Get a video generation model
    question: What does a specific video generation model support?
  phrasing_ops: 2
  slug: xai-video-generation-models-api
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Videos API from xAI — 4 operation(s) for videos.
  name: xAI Videos API
  phrasing_intents:
  - id: handle_edit_video_request
    intent: Edit an existing video with a prompt
    question: How do I edit a video by describing what should change?
  - id: handle_extend_video_request
    intent: Extend a video with continuation content
    question: Can I generate a continuation for a video that's already been made?
  - id: handle_generate_video_request
    intent: Generate a video from text and an optional image
    question: How do I create a video from a text prompt?
  - id: handle_get_deferred_video_request
    intent: Check a deferred video generation job
    question: Did my video generation job finish successfully?
  phrasing_ops: 4
  slug: xai-videos-api
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Me API from xAI, for me.
  name: xAI Me API
  slug: xai-me-api
- baseURL: https://api.x.ai/v1
  baseurl_source: declared
  description: The Skills API from xAI, for skills.
  name: xAI Skills API
  slug: xai-skills-api
artifact_total: 85
asyncapis:
- description: 'AsyncAPI 2.6 description of xAI''s documented WebSocket APIs: - Real-time Speech-to-Text (STT) streaming at wss://api.x.ai/v1/stt - Voice Agent (bidirectional speech-to-speech) at wss://api.x.ai/v1/rea'
  name: xAI Realtime WebSocket APIs
  slug: xai-asyncapi
- description: ''
  name: Xai Webhooks
  slug: xai-webhooks
collections:
- collection_type: open
  name: xAI's REST v1 API
  slug: open-xai-v1-api
- collection_type: open
  name: xAI's REST API
  slug: open-xai
common:
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://spacexsi.com/privacy-portal
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://spacexsi.com/legal/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://spacexsi.com/legal/subprocessor-list
- group: learn
  title: ''
  type: TrainingDataSummary
  url: https://media.x.ai/v1/website/public-summary-of-training-content-for-grok-4.7-ccaa1b02.pdf
- group: start
  title: ''
  type: Login
  url: https://console.x.ai/login
- group: operate
  href: https://artifacts.apis.io/xai/changelog/xai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/xai-changelog.yml
- group: other
  href: https://artifacts.apis.io/xai/grpc/xai-video.proto
  title: ''
  type: Protobuf
  url: grpc/xai-video.proto
- group: other
  href: https://artifacts.apis.io/xai/grpc/xai-usage.proto
  title: ''
  type: Protobuf
  url: grpc/xai-usage.proto
- group: other
  href: https://artifacts.apis.io/xai/grpc/xai-tokenize.proto
  title: ''
  type: Protobuf
  url: grpc/xai-tokenize.proto
- group: other
  href: https://artifacts.apis.io/xai/grpc/xai-sample.proto
  title: ''
  type: Protobuf
  url: grpc/xai-sample.proto
- group: other
  href: https://artifacts.apis.io/xai/grpc/xai-models.proto
  title: ''
  type: Protobuf
  url: grpc/xai-models.proto
- group: other
  href: https://artifacts.apis.io/xai/grpc/xai-management-billing.proto
  title: ''
  type: Protobuf
  url: grpc/xai-management-billing.proto
- group: other
  href: https://artifacts.apis.io/xai/grpc/xai-image.proto
  title: ''
  type: Protobuf
  url: grpc/xai-image.proto
- group: other
  href: https://artifacts.apis.io/xai/grpc/xai-files.proto
  title: ''
  type: Protobuf
  url: grpc/xai-files.proto
- group: other
  href: https://artifacts.apis.io/xai/grpc/xai-embed.proto
  title: ''
  type: Protobuf
  url: grpc/xai-embed.proto
- group: other
  href: https://artifacts.apis.io/xai/grpc/xai-documents.proto
  title: ''
  type: Protobuf
  url: grpc/xai-documents.proto
- group: other
  href: https://artifacts.apis.io/xai/grpc/xai-deferred.proto
  title: ''
  type: Protobuf
  url: grpc/xai-deferred.proto
- group: other
  href: https://artifacts.apis.io/xai/grpc/xai-chat.proto
  title: ''
  type: Protobuf
  url: grpc/xai-chat.proto
- group: other
  href: https://artifacts.apis.io/xai/grpc/xai-batch.proto
  title: ''
  type: Protobuf
  url: grpc/xai-batch.proto
- group: other
  href: https://artifacts.apis.io/xai/grpc/xai-auth.proto
  title: ''
  type: Protobuf
  url: grpc/xai-auth.proto
- group: auth
  href: https://artifacts.apis.io/xai/well-known/xai-x-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xai-x-security.txt
- group: design
  href: https://artifacts.apis.io/xai/rules/xai-rules.yml
  title: ''
  type: Spectral
  url: rules/xai-rules.yml
- group: design
  href: https://artifacts.apis.io/xai/rules/xai-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/xai-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/xai/json-ld/xai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xai-context.jsonld
- group: design
  href: https://artifacts.apis.io/xai/vocabulary/xai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/xai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/xai/asyncapi/xai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/xai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/xai/data-model/xai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xai-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://spacexsi.com/security
- group: operate
  href: https://artifacts.apis.io/xai/lifecycle/xai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/xai-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.x.ai/
- group: design
  href: https://artifacts.apis.io/xai/lifecycle/xai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/xai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/xai/errors/xai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xai/conformance/xai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xai-conformance.yml
- group: other
  href: https://artifacts.apis.io/xai/overlays/xai-api-key-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/xai-api-key-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/xai/llms/xai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xai-llms.txt
- group: build
  href: https://artifacts.apis.io/xai/mcp/xai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/xai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/xai/mcp/xai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/xai/well-known/xai-spacexsi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xai-spacexsi-security.txt
- group: auth
  href: https://artifacts.apis.io/xai/well-known/xai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xai-security.txt
- group: auth
  href: https://artifacts.apis.io/xai/well-known/xai-grok-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xai-grok-security.txt
- group: agent
  href: https://artifacts.apis.io/xai/well-known/xai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xai-well-known.yml
- group: other
  href: https://artifacts.apis.io/xai/hosts/xai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xai-hosts.yml
- group: build
  href: https://artifacts.apis.io/xai/integrations/xai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/xai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/xai/vendors/xai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xai-vendors.yml
- group: build
  href: https://artifacts.apis.io/xai/packages/xai-packages.yml
  title: ''
  type: SDKs
  url: packages/xai-packages.yml
- group: build
  href: https://artifacts.apis.io/xai/packages/xai-packages.yml
  title: ''
  type: Packages
  url: packages/xai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://x.ai/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://spacexsi.com/legal/help-center/non-consensual-intimate-content
- group: auth
  title: ''
  type: Security
  url: https://spacexsi.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spacexsi.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://x.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://spacexsi.com/news
- group: other
  title: ''
  type: Leadership
  url: https://spacexsi.com/memphis/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.grok.com/developers/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.grok.com/overview
- group: other
  href: https://artifacts.apis.io/xai/capabilities/xai-capability-edges.yml
  title: xAI Business Capability Map
  type: CapabilityMap
  url: capabilities/xai-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://x.ai/news
- group: agent
  href: https://artifacts.apis.io/xai/agentic-access/xai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/xai/security/xai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/xai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/xai/security/xai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xai/security/xai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/xai/authentication/xai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xai-org
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/x-ai
- group: company
  title: ''
  type: Website
  url: https://x.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.x.ai/
- group: commercial
  href: https://artifacts.apis.io/xai/plans/xai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/xai/rate-limits/xai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xai/finops/xai-finops.yml
  title: ''
  type: FinOps
  url: finops/xai-finops.yml
created: '2026-05-08'
description: xAI is an AI research lab founded by Elon Musk. The xAI API exposes Grok foundation models for chat, function calling, vision, voice, image generation, and video generation, alongside research outputs from the Colossus training supercluster.
finops:
- has_sources: true
  method: generated
  name: xAI Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: xai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xai.png
json_schemas:
- name: ApiKey
  property_count: 12
  slug: xai-api-key
- name: ChatRequest
  property_count: 25
  slug: xai-chat-request
- name: ChatResponse
  property_count: 9
  slug: xai-chat-response
- name: CompleteRequest
  property_count: 9
  slug: xai-complete-request
- name: CompleteResponse
  property_count: 5
  slug: xai-complete-response
- name: DeleteFileResponse
  property_count: 3
  slug: xai-delete-file-response
- name: DeleteStoredCompletionResponse
  property_count: 3
  slug: xai-delete-stored-completion-response
- name: DeletedSkill
  property_count: 3
  slug: xai-deleted-skill
- name: EditImageRequest
  property_count: 9
  slug: xai-edit-image-request
- name: EditVideoRequest
  property_count: 5
  slug: xai-edit-video-request
- name: EmbeddingModel
  property_count: 11
  slug: xai-embedding-model
- name: EmbeddingRequest
  property_count: 6
  slug: xai-embedding-request
- name: EmbeddingResponse
  property_count: 4
  slug: xai-embedding-response
- name: ExtendVideoRequest
  property_count: 5
  slug: xai-extend-video-request
- name: File
  property_count: 7
  slug: xai-file
- name: GenerateImageRequest
  property_count: 7
  slug: xai-generate-image-request
- name: GenerateVideoRequest
  property_count: 9
  slug: xai-generate-video-request
- name: GeneratedImageResponse
  property_count: 2
  slug: xai-generated-image-response
- name: GetMeResponse
  property_count: 6
  slug: xai-get-me-response
- name: ImageGenerationModel
  property_count: 11
  slug: xai-image-generation-model
- name: LanguageModel
  property_count: 14
  slug: xai-language-model
- name: ListEmbeddingModelsResponse
  property_count: 1
  slug: xai-list-embedding-models-response
- name: ListFilesResponse
  property_count: 2
  slug: xai-list-files-response
- name: ListImageGenerationModelsResponse
  property_count: 1
  slug: xai-list-image-generation-models-response
- name: ListLanguageModelsResponse
  property_count: 1
  slug: xai-list-language-models-response
- name: ListModelsResponse
  property_count: 2
  slug: xai-list-models-response
- name: ListVideoGenerationModelsResponse
  property_count: 1
  slug: xai-list-video-generation-models-response
- name: MessageRequest
  property_count: 12
  slug: xai-message-request
- name: MessageResponse
  property_count: 8
  slug: xai-message-response
- name: ModelRequest
  property_count: 26
  slug: xai-model-request
- name: ModelResponse
  property_count: 32
  slug: xai-model-response
- name: Model
  property_count: 4
  slug: xai-model
- name: SampleRequest
  property_count: 18
  slug: xai-sample-request
- name: SampleResponse
  property_count: 7
  slug: xai-sample-response
- name: SearchRequest
  property_count: 8
  slug: xai-search-request
- name: SearchResponse
  property_count: 1
  slug: xai-search-response
- name: SkillList
  property_count: 5
  slug: xai-skill-list
- name: Skill
  property_count: 7
  slug: xai-skill
- name: StartDeferredResponse
  property_count: 1
  slug: xai-start-deferred-response
- name: TokenizeRequest
  property_count: 3
  slug: xai-tokenize-request
- name: TokenizeResponse
  property_count: 1
  slug: xai-tokenize-response
- name: UploadFileMultipartRequest
  property_count: 3
  slug: xai-upload-file-multipart-request
- name: UploadSkillMultipartRequest
  property_count: 1
  slug: xai-upload-skill-multipart-request
- name: VideoGenerationModel
  property_count: 9
  slug: xai-video-generation-model
- name: VideoResponse
  property_count: 6
  slug: xai-video-response
jsonld:
- class_count: 120
  name: Xai Context
  property_count: 217
  slug: xai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.x.ai over HTTP; 4 tools listed.
  name: xAI MCP Server
  slug: xai
modified: '2026-10-06'
name: xAI
nav: Providers
network: true
overview: 'xAI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Api Key API, Chat API, Complete API, and 16 more. Tagged areas include Artificial Intelligence, LLM, Foundation Models, Grok, and Generative AI.


  The xAI catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  xAI''s developer surface includes changelog, support, pricing, getting-started guide, API reference, engineering blog, authentication, and 63 more developer resources.'
plans:
- name: xAI Plans Pricing
  plan_count: 3
  slug: xai-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 4
  name: xAI Rate Limits
  slug: xai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: xAI — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: xai-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: xAI API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 6
  slug: xai-rules
score:
  band: exemplar
  composite: 67.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 17.9
      score: 47.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.94
  coverage:
    artifact_dirs: 38
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 71.2
    developer_ergonomics: 55.2
    discoverability: 88.3
    operational_transparency: 85.7
  previous_composite: 67.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 47.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xai/xai-2026-06-20T201651.png
security:
- kind: authentication
  name: xAI Authentication
  slug: xai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: xAI Domain Security
  slug: xai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: xAI Vulnerability Disclosure
  slug: xai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: xAI Trust Center
  slug: xai-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 5
skills:
- name: xai-chat-completion-flow
  slug: xai-chat-completion-flow
  url: https://artifacts.apis.io/xai/skills/xai-chat-completion-flow.md
- name: xai-files-workflow
  slug: xai-files-workflow
  url: https://artifacts.apis.io/xai/skills/xai-files-workflow.md
- name: xai-images-create-and-edit
  slug: xai-images-create-and-edit
  url: https://artifacts.apis.io/xai/skills/xai-images-create-and-edit.md
- name: xai-manage-files
  slug: xai-manage-files
  url: https://artifacts.apis.io/xai/skills/xai-manage-files.md
- name: xai-manage-response
  slug: xai-manage-response
  url: https://artifacts.apis.io/xai/skills/xai-manage-response.md
slug: xai
tags:
- Artificial Intelligence
- LLM
- Foundation Models
- Grok
- Generative AI
- Real-Time
- Image Generation
- Video Generation
website: https://x.ai/
---
