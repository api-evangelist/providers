---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OpenAI- and Anthropic-compatible inference covering chat completions, messages, embeddings, reranking, image generation, video (Wan2.2), audio (speech, transcription, voice cloning, voice list), files
  name: SiliconFlow Cloud Platform API
  slug: platform
- baseURL: https://api.siliconflow.com/v1
  baseurl_source: declared
  description: The Audio API from SiliconFlow — 4 operation(s) for audio.
  name: SiliconFlow Audio API
  phrasing_intents:
  - id: createTranscription
    intent: Transcribe an audio file to text
    question: How do I turn a voice recording into text?
  - id: createSpeech
    intent: Generate speech from text
    question: How do I turn text into spoken audio?
  - id: listVoices
    intent: List my custom voice styles
    question: Which custom voice styles have I uploaded?
  - id: createVoice
    intent: Upload a custom voice style
    question: How do I upload a sample of my own voice to use as a style?
  - id: deleteVoice
    intent: Delete a custom voice style
    question: How do I remove a voice style I uploaded?
  phrasing_ops: 5
  slug: siliconflow-audio-api
- baseURL: https://api.siliconflow.com/v1
  baseurl_source: declared
  description: The Completions API from SiliconFlow — 1 operation(s) for completions.
  name: SiliconFlow Completions API
  phrasing_intents:
  - id: createCompletion
    intent: Generate a text, code or image completion
    question: How do I get a model to finish a prompt with more text?
  phrasing_ops: 1
  slug: siliconflow-completions-api
- baseURL: https://api.siliconflow.com/v1
  baseurl_source: declared
  description: The Embeddings API from SiliconFlow — 1 operation(s) for embeddings.
  name: SiliconFlow Embeddings API
  phrasing_intents:
  - id: createEmbeddings
    intent: Create an embedding vector for text
    question: How do I turn a piece of text into an embedding vector?
  phrasing_ops: 1
  slug: siliconflow-embeddings-api
- baseURL: https://api.siliconflow.com/v1
  baseurl_source: declared
  description: The Images API from SiliconFlow — 1 operation(s) for images.
  name: SiliconFlow Images API
  phrasing_intents:
  - id: createImage
    intent: Generate an image from a prompt
    question: How do I generate an image from a text prompt?
  phrasing_ops: 1
  slug: siliconflow-images-api
- baseURL: https://api.siliconflow.com/v1
  baseurl_source: declared
  description: The Messages API from SiliconFlow — 1 operation(s) for messages.
  name: SiliconFlow Messages API
  phrasing_intents:
  - id: createMessage
    intent: Send a message in a chat conversation
    question: How do I send a message to a chat model in a conversation?
  phrasing_ops: 1
  slug: siliconflow-messages-api
- baseURL: https://api.siliconflow.com/v1
  baseurl_source: declared
  description: The Models API from SiliconFlow — 1 operation(s) for models.
  name: SiliconFlow Models API
  phrasing_intents:
  - id: listModels
    intent: List available inference models
    question: Which models can I call for chat, completions or embeddings?
  phrasing_ops: 1
  slug: siliconflow-models-api
- baseURL: https://api.siliconflow.com/v1
  baseurl_source: declared
  description: The Rerank API from SiliconFlow — 1 operation(s) for rerank.
  name: SiliconFlow Rerank API
  phrasing_intents:
  - id: createRerank
    intent: Re-rank documents against a query
    question: How do I re-rank a list of documents for a search query?
  phrasing_ops: 1
  slug: siliconflow-rerank-api
- baseURL: https://api.siliconflow.com/v1
  baseurl_source: declared
  description: The User API from SiliconFlow — 1 operation(s) for user.
  name: SiliconFlow User API
  phrasing_intents:
  - id: getUser
    intent: Get my account balance and status
    question: How much credit do I have left on my account?
  phrasing_ops: 1
  slug: siliconflow-user-api
- baseURL: https://api.siliconflow.com/v1
  baseurl_source: declared
  description: The Videos API from SiliconFlow — 2 operation(s) for videos.
  name: SiliconFlow Videos API
  phrasing_intents:
  - id: submitVideo
    intent: Generate a video from a prompt
    question: How do I generate a video from a text prompt?
  - id: getVideoStatus
    intent: Check a submitted video job
    question: Has my submitted video job finished?
  phrasing_ops: 2
  slug: siliconflow-videos-api
- baseURL: https://api.siliconflow.com/v1
  baseurl_source: declared
  description: The Chat Completions API from SiliconFlow — 1 operation(s) for chat completions.
  name: SiliconFlow Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion
    question: How do I get a model response for a chat conversation?
  phrasing_ops: 1
  slug: siliconflow-chat-completions-api
artifact_total: 26
collections:
- collection_type: open
  name: SiliconFlow Cloud Platform Audio API
  slug: open-siliconflow-audio-api
- collection_type: open
  name: SiliconFlow Cloud Platform Chat API
  slug: open-siliconflow-chat-api
- collection_type: open
  name: SiliconFlow Cloud Platform Completions API
  slug: open-siliconflow-completions-api
- collection_type: open
  name: SiliconFlow Cloud Platform Embeddings API
  slug: open-siliconflow-embeddings-api
- collection_type: open
  name: SiliconFlow Cloud Platform Images API
  slug: open-siliconflow-images-api
- collection_type: open
  name: SiliconFlow Cloud Platform Messages API
  slug: open-siliconflow-messages-api
- collection_type: open
  name: SiliconFlow Cloud Platform Models API
  slug: open-siliconflow-models-api
- collection_type: open
  name: SiliconFlow Cloud Platform Rerank API
  slug: open-siliconflow-rerank-api
- collection_type: open
  name: SiliconFlow Cloud Platform User API
  slug: open-siliconflow-user-api
- collection_type: open
  name: SiliconFlow Cloud Platform Videos API
  slug: open-siliconflow-videos-api
common:
- group: other
  href: https://artifacts.apis.io/siliconflow/capabilities/siliconflow-capability-edges.yml
  title: SiliconFlow Business Capability Map
  type: CapabilityMap
  url: capabilities/siliconflow-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/siliconflow/security/siliconflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siliconflow-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/siliconflow
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/siliconflow
- group: company
  title: ''
  type: Website
  url: https://siliconflow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.siliconflow.com/
- group: commercial
  href: https://artifacts.apis.io/siliconflow/plans/siliconflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/siliconflow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/siliconflow/rate-limits/siliconflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/siliconflow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/siliconflow/finops/siliconflow-finops.yml
  title: ''
  type: FinOps
  url: finops/siliconflow-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.siliconflow.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://siliconflow.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/siliconflow/bizyair-skill
created: '2026-05-08'
description: SiliconFlow is an AI inference cloud serving a broad catalog of open-source models with OpenAI- and Anthropic-compatible APIs. Hosts DeepSeek-R1/V3, Qwen3-Coder, GLM-4.6V, Kimi-K2, MiniMax-M1-80k, gpt-oss-120b, Llama 3.3 70B, FLUX 1.1 Pro, Wan2.2 (video), CosyVoice2 and Fish-Speech (audio). Surfaces include chat, completions, embeddings, reranking, image, video, audio (speech + transcription + voice cloning), files, fine-tuning, and batch.
finops:
- has_sources: true
  method: generated
  name: SiliconFlow Finops
  primary_unit: ''
  service_category: AI
  slug: siliconflow-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/siliconflow.png
layout: provider
modified: '2026-05-08'
name: SiliconFlow
nav: Providers
network: true
overview: 'SiliconFlow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Audio API, Completions API, Embeddings API, and 8 more. Tagged areas include Artificial Intelligence, LLM, Inference, Open Source, and OpenAI-Compatible.


  The SiliconFlow catalog on APIs.io includes 1 Spectral governance ruleset.


  SiliconFlow''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
plans:
- name: SiliconFlow Plans Pricing
  plan_count: 1
  slug: siliconflow-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: SiliconFlow Rate Limits
  slug: siliconflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: SiliconFlow API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: siliconflow-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.43
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 24.9
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 30.4
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/siliconflow/siliconflow-2026-06-20T193920.png
security:
- kind: domain-security
  name: SiliconFlow Domain Security
  slug: siliconflow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: siliconflow
tags:
- Artificial Intelligence
- LLM
- Inference
- Open Source
- OpenAI-Compatible
- Anthropic Compatible
- Image Generation
- Audio
- Video
website: https://siliconflow.com/
---
