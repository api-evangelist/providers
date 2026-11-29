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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Groq Agentic Access
  operation_count: 23
  slug: groq-agentic-access
  summary_line: 23 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.groq.com/openai/v1
  baseurl_source: declared
  description: The Audio API from Groq — 3 operation(s) for audio.
  name: Groq Audio API
  phrasing_intents:
  - id: createSpeech
    intent: Generate speech from text
    question: Can I turn a text prompt into spoken audio?
  - id: createTranscription
    intent: Transcribe speech to text
    question: How do I turn an audio recording into text?
  - id: createTranslation
    intent: Translate speech into English
    question: Can I translate a non-English audio recording into English?
  phrasing_ops: 3
  slug: groq-audio-api
- baseURL: https://api.groq.com/openai/v1
  baseurl_source: declared
  description: The Batch API from Groq — 3 operation(s) for batch.
  name: Groq Batch API
  phrasing_intents:
  - id: createBatch
    intent: Submit a batch of requests
    question: How do I send a large number of requests as one batch?
  - id: listBatches
    intent: List my organization's batch jobs
    question: Which batch jobs has my organization submitted?
  - id: retrieveBatch
    intent: Get a batch job's status
    question: Has my batch finished processing?
  - id: cancelBatch
    intent: Cancel a batch job
    question: Can I stop a batch that is still processing?
  phrasing_ops: 4
  slug: groq-batch-api
- baseURL: https://api.groq.com/openai/v1
  baseurl_source: declared
  description: The Embeddings API from Groq — 1 operation(s) for embeddings.
  name: Groq Embeddings API
  phrasing_intents:
  - id: createEmbedding
    intent: Create an embedding vector for text
    question: How do I turn a piece of text into a vector for semantic search?
  phrasing_ops: 1
  slug: groq-embeddings-api
- baseURL: https://api.groq.com/openai/v1
  baseurl_source: declared
  description: The Files API from Groq — 3 operation(s) for files.
  name: Groq Files API
  phrasing_intents:
  - id: listFiles
    intent: List uploaded files
    question: Which files have I uploaded to Groq?
  - id: uploadFile
    intent: Upload a file for batch use
    question: How do I upload a file to use with the Batch API?
  - id: deleteFile
    intent: Delete an uploaded file
    question: How do I remove a file I uploaded?
  - id: retrieveFile
    intent: Get information about a file
    question: What purpose and status does a particular file have?
  - id: downloadFile
    intent: Download a file's contents
    question: How do I download the contents of an uploaded file?
  phrasing_ops: 5
  slug: groq-files-api
- baseURL: https://api.groq.com/openai/v1
  baseurl_source: declared
  description: The Fine Tuning API from Groq — 2 operation(s) for fine tuning.
  name: Groq Fine Tuning API
  phrasing_intents:
  - id: listFineTunings
    intent: List fine-tuned models
    question: Which fine-tuned models have I created?
  - id: createFineTuning
    intent: Fine-tune a model on my data
    question: How do I train a new model on my own labeled data?
  - id: deleteFineTuning
    intent: Delete a fine-tuning job
    question: Can I cancel a fine-tuning job I no longer need?
  - id: getFineTuning
    intent: Get a fine-tuning job
    question: Is my fine-tuning job done?
  phrasing_ops: 4
  slug: groq-fine-tuning-api
- baseURL: https://api.groq.com/openai/v1
  baseurl_source: declared
  description: The Models API from Groq — 2 operation(s) for models.
  name: Groq Models API
  phrasing_intents:
  - id: listModels
    intent: List available models
    question: Which models can I call through the Groq API?
  - id: retrieveModel
    intent: Get details about a model
    question: How do I see the details of one model?
  - id: deleteModel
    intent: Delete a model
    question: Can I delete a model I uploaded?
  phrasing_ops: 3
  slug: groq-models-api
- baseURL: https://api.groq.com/openai/v1
  baseurl_source: declared
  description: The Reranking API from Groq — 1 operation(s) for reranking.
  name: Groq Reranking API
  phrasing_intents:
  - id: createReranking
    intent: Rerank documents by relevance to a query
    question: How do I rank a batch of documents against a search query?
  phrasing_ops: 1
  slug: groq-reranking-api
- baseURL: https://api.groq.com/openai/v1
  baseurl_source: declared
  description: The Responses API from Groq — 1 operation(s) for responses.
  name: Groq Responses API
  phrasing_intents:
  - id: createResponse
    intent: Get a model response to input text
    question: How do I get a model to answer a question I give it?
  phrasing_ops: 1
  slug: groq-responses-api
- baseURL: https://api.groq.com/openai/v1
  baseurl_source: declared
  description: The Chat Completions API from Groq — 1 operation(s) for chat completions.
  name: Groq Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion
    question: How do I get a model response to a chat conversation?
  phrasing_ops: 1
  slug: groq-chat-completions-api
artifact_total: 29
asyncapis:
- description: AsyncAPI 2.6 description of Groq's **chat completion streaming** surface. Groq does not publish a WebSocket API. The only asynchronous / event-style transport documented at https://console.groq.com/do
  name: Groq Chat Completions Streaming (HTTP + SSE)
  slug: groq-asyncapi
collections:
- collection_type: open
  name: GroqCloud Audio API
  slug: open-groq-audio-api
- collection_type: open
  name: GroqCloud Audio Batch API
  slug: open-groq-batch-api
- collection_type: open
  name: GroqCloud Audio Chat API
  slug: open-groq-chat-api
- collection_type: open
  name: GroqCloud Audio Embeddings API
  slug: open-groq-embeddings-api
- collection_type: open
  name: GroqCloud Audio Files API
  slug: open-groq-files-api
- collection_type: open
  name: GroqCloud Audio Fine Tuning API
  slug: open-groq-fine-tuning-api
- collection_type: open
  name: GroqCloud Audio Models API
  slug: open-groq-models-api
- collection_type: open
  name: GroqCloud Audio Reranking API
  slug: open-groq-reranking-api
- collection_type: open
  name: GroqCloud Audio Responses API
  slug: open-groq-responses-api
- collection_type: open
  name: GroqCloud API
  slug: open-groq
common:
- group: other
  href: https://artifacts.apis.io/groq/capabilities/groq-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/groq-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/groq/agentic-access/groq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/groq-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/groq/security/groq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/groq-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/groq/security/groq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/groq-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/groq/security/groq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/groq/authentication/groq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/groq-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/groq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/groq
- group: company
  title: ''
  type: Website
  url: https://groq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://console.groq.com/docs
- group: commercial
  href: https://artifacts.apis.io/groq/plans/groq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/groq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/groq/rate-limits/groq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/groq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/groq/finops/groq-finops.yml
  title: ''
  type: FinOps
  url: finops/groq-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://groq.com/blog
created: '2026-05-08'
description: Groq builds custom Language Processing Unit (LPU) silicon optimized for low-latency LLM inference. The GroqCloud API serves popular open models (Llama, GPT OSS, Whisper, Orpheus) at industry-leading tokens-per-second with an OpenAI-compatible interface.
finops:
- has_sources: true
  method: generated
  name: Groq Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: groq-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/groq.png
layout: provider
modified: '2026-05-29'
name: Groq
nav: Providers
network: true
overview: 'Groq publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Audio API, Batch API, Embeddings API, and 6 more. Tagged areas include Artificial Intelligence, LLM, Inference, LPU, and Low Latency.


  The Groq catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Groq''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Groq Plans Pricing
  plan_count: 4
  slug: groq-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 6
  name: Groq Rate Limits
  slug: groq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Groq — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: groq-asyncapi-spectral-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.66
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 11.4
    contract_quality: 51.9
    developer_ergonomics: 31.0
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/groq/groq-2026-06-20T182414.png
security:
- kind: authentication
  name: Groq Authentication
  slug: groq-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Groq Domain Security
  slug: groq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Groq Vulnerability Disclosure
  slug: groq-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Groq Trust Center
  slug: groq-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: groq
tags:
- Artificial Intelligence
- LLM
- Inference
- LPU
- Low Latency
- Real-Time
website: https://groq.com/
---
