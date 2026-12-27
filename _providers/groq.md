---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Groq Agentic Access
  operation_count: 23
  slug: groq-agentic-access
  summary_line: 23 operations · 14 acting
api_count: 2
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
  - id: listBatches
    intent: List my organization's batch jobs
    question: Which batch jobs has my organization submitted?
  - id: createBatch
    intent: Submit a batch of requests
    question: How do I send a large number of requests as one batch?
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
  - id: deleteModel
    intent: Delete a model
    question: Can I delete a model I uploaded?
  - id: retrieveModel
    intent: Get details about a model
    question: How do I see the details of one model?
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
- baseURL: https://api.groq.com
  baseurl_source: declared
  description: The Chat Completions API from Groq, for chat completions.
  name: Groq Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion
    question: How do I get a model response to a chat conversation?
  phrasing_ops: 1
  slug: groq-chat-completions-api
artifact_total: 59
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
  title: ''
  type: DataSubjectRequest
  url: https://groq.com/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://groq.com/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://console.groq.com/docs/your-data
- group: design
  href: https://artifacts.apis.io/groq/conventions/groq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/groq-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://console.groq.com/docs/deprecations
- group: operate
  title: ''
  type: StatusPage
  url: https://groqstatus.com/
- group: design
  href: https://artifacts.apis.io/groq/lifecycle/groq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/groq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/groq/errors/groq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/groq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/groq/rules/groq-rules.yml
  title: ''
  type: Spectral
  url: rules/groq-rules.yml
- group: design
  href: https://artifacts.apis.io/groq/rules/groq-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/groq-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/groq/json-ld/groq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/groq-context.jsonld
- group: design
  href: https://artifacts.apis.io/groq/vocabulary/groq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/groq-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/groq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/groq/data-model/groq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/groq-data-model.yml
- group: operate
  href: https://artifacts.apis.io/groq/changelog/groq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/groq-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://groq.com/security
- group: design
  href: https://artifacts.apis.io/groq/conformance/groq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groq-conformance.yml
- group: other
  href: https://artifacts.apis.io/groq/overlays/groq-audio-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/groq-audio-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/groq/llms/groq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groq-llms.txt
- group: auth
  href: https://artifacts.apis.io/groq/well-known/groq-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/groq-security.txt
- group: agent
  href: https://artifacts.apis.io/groq/well-known/groq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/groq-well-known.yml
- group: other
  href: https://artifacts.apis.io/groq/hosts/groq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/groq-hosts.yml
- group: build
  href: https://artifacts.apis.io/groq/integrations/groq-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/groq-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/groq/vendors/groq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/groq-vendors.yml
- group: build
  href: https://artifacts.apis.io/groq/packages/groq-packages.yml
  title: ''
  type: SDKs
  url: packages/groq-packages.yml
- group: build
  href: https://artifacts.apis.io/groq/packages/groq-packages.yml
  title: ''
  type: Packages
  url: packages/groq-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://groq.com/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://groq.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://console.groq.com/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://groq.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://groq.com/newsroom/groq-raises-usd650m-to-scale-its-ai-inference-cloud-business
- group: start
  title: ''
  type: Login
  url: https://console.groq.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://console.groq.com/docs/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://console.groq.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://console.groq.com/docs/production-readiness/security-onboarding
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.groq.com\
- group: other
  href: https://artifacts.apis.io/groq/capabilities/groq-capability-edges.yml
  title: Groq Business Capability Map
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
description: Groq builds custom Language Processing Unit (LPU) silicon optimized for low‑latency large‑language‑model inference, offering a fast, secure, and reliable AI inference cloud. The GroqCloud API provides OpenAI‑compatible endpoints for popular open models such as Llama, GPT‑OSS, Whisper, and Orpheus, delivering industry‑leading token‑per‑second throughput. Designed for production workloads, Groq’s platform emphasizes security (SOC 2 Type II compliance), high availability across multiple data centers, and flexible consumption options from bare‑metal to model‑as‑a‑service, enabling developers to integrate high‑performance AI capabilities into their applications.
finops:
- has_sources: true
  method: generated
  name: Groq Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: groq-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/groq.png
json_schemas:
- name: Batch
  property_count: 20
  slug: groq-batch
- name: CreateChatCompletionRequest
  property_count: 35
  slug: groq-create-chat-completion-request
- name: CreateChatCompletionResponse
  property_count: 11
  slug: groq-create-chat-completion-response
- name: CreateEmbeddingRequest
  property_count: 4
  slug: groq-create-embedding-request
- name: CreateEmbeddingResponse
  property_count: 4
  slug: groq-create-embedding-response
- name: CreateFileRequest
  property_count: 2
  slug: groq-create-file-request
- name: CreateFineTuningRequest
  property_count: 4
  slug: groq-create-fine-tuning-request
- name: CreateResponseRequest
  property_count: 17
  slug: groq-create-response-request
- name: CreateResponseResponse
  property_count: 27
  slug: groq-create-response-response
- name: CreateSpeechRequest
  property_count: 6
  slug: groq-create-speech-request
- name: CreateTranscriptionRequest
  property_count: 8
  slug: groq-create-transcription-request
- name: CreateTranscriptionResponseJson
  property_count: 1
  slug: groq-create-transcription-response-json
- name: CreateTranslationRequest
  property_count: 6
  slug: groq-create-translation-request
- name: CreateTranslationResponseJson
  property_count: 1
  slug: groq-create-translation-response-json
- name: DeleteFileResponse
  property_count: 3
  slug: groq-delete-file-response
- name: DeleteFineTuningResponse
  property_count: 3
  slug: groq-delete-fine-tuning-response
- name: DeleteModelResponse
  property_count: 3
  slug: groq-delete-model-response
- name: File
  property_count: 6
  slug: groq-file
- name: ListBatchesResponse
  property_count: 2
  slug: groq-list-batches-response
- name: ListFilesResponse
  property_count: 2
  slug: groq-list-files-response
- name: ListFineTuningsResponse
  property_count: 2
  slug: groq-list-fine-tunings-response
- name: ListModelsResponse
  property_count: 2
  slug: groq-list-models-response
- name: Model
  property_count: 4
  slug: groq-model
- name: ReadFineTuningResponse
  property_count: 3
  slug: groq-read-fine-tuning-response
- name: RerankingRequest
  property_count: 4
  slug: groq-reranking-request
- name: RerankingResponse
  property_count: 1
  slug: groq-reranking-response
jsonld:
- class_count: 91
  name: Groq Context
  property_count: 199
  slug: groq-context
layout: provider
modified: '2026-05-29'
name: Groq
nav: Providers
network: true
overview: 'Groq publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Audio API, Batch API, Embeddings API, and 6 more. Tagged areas include Artificial Intelligence, LLM, Inference, LPU, and Low Latency.


  The Groq catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Groq''s developer surface includes changelog, sandbox, API reference, getting-started guide, authentication, documentation, engineering blog, and 43 more developer resources.'
plans:
- name: Groq Plans Pricing
  plan_count: 2
  slug: groq-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 40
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
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Groq API Rules
  rule_count: 60
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 7
  slug: groq-rules
score:
  band: exemplar
  composite: 66.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.41
      facet: regulatory
      mean: 15.1
      score: 44.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.83
  coverage:
    artifact_dirs: 36
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 70.2
    developer_ergonomics: 66.9
    discoverability: 78.6
    operational_transparency: 78.6
  previous_composite: 66.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
skill_count: 2
skills:
- name: groq-audio-transcribe-translate
  slug: groq-audio-transcribe-translate
  url: https://artifacts.apis.io/groq/skills/groq-audio-transcribe-translate.md
- name: groq-fine-tuning-create-and-retrieve
  slug: groq-fine-tuning-create-and-retrieve
  url: https://artifacts.apis.io/groq/skills/groq-fine-tuning-create-and-retrieve.md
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
