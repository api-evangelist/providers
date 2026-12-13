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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: three_quarters
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.4
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: xAI Agentic Access
  operation_count: 33
  slug: xai-agentic-access
  summary_line: 33 operations · 15 acting
api_count: 1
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
artifact_total: 30
asyncapis:
- description: 'AsyncAPI 2.6 description of xAI''s documented WebSocket APIs: - Real-time Speech-to-Text (STT) streaming at wss://api.x.ai/v1/stt - Voice Agent (bidirectional speech-to-speech) at wss://api.x.ai/v1/rea'
  name: xAI Realtime WebSocket APIs
  slug: xai-asyncapi
collections:
- collection_type: open
  name: xAI's REST v1 API
  slug: open-xai-v1-api
- collection_type: open
  name: xAI's REST API
  slug: open-xai
common:
- group: other
  href: https://artifacts.apis.io/xai/capabilities/xai-capability-edges.yml
  title: ''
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
layout: provider
mcp_servers:
- description: Remote MCP server at docs.x.ai over HTTP; 4 tools listed.
  name: xAI MCP Server
  slug: xai
modified: '2026-10-06'
name: xAI
nav: Providers
network: true
overview: 'xAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Api Key API, Chat API, Complete API, and 14 more. Tagged areas include Artificial Intelligence, LLM, Foundation Models, Grok, and Generative AI.


  The xAI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  xAI''s developer surface includes engineering blog, authentication, documentation, and 11 more developer resources.'
plans:
- name: xAI Plans Pricing
  plan_count: 3
  slug: xai-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 3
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
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 17.9
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.6
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 12.8
    contract_governance: 11.4
    contract_quality: 53.1
    developer_ergonomics: 30.2
    discoverability: 68.3
    operational_transparency: 21.4
  previous_composite: 32.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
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
  summary_line: HIPAA, GDPR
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
