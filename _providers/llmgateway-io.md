---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: LLM Gateway Agentic Access
  operation_count: 21
  slug: llmgateway-io-agentic-access
  summary_line: 21 operations · 14 acting
api_count: 1
apis:
- description: Model Context Protocol server (Streamable HTTP) at /mcp, as stated in the OpenAPI info.description; not probed further.
  name: LLM Gateway MCP Server
  slug: mcp
- baseURL: https://api.llmgateway.io
  baseurl_source: declared
  description: The Audio API from LLM Gateway — 2 operation(s) for audio.
  name: LLM Gateway Audio API
  phrasing_intents:
  - id: v1_audio_speech
    intent: Generate speech from text
    question: How do I turn a text prompt into spoken audio?
  - id: v1_audio_transcriptions
    intent: Transcribe speech to text with timestamps
    question: How do I get a word-by-word transcription of an audio file?
  phrasing_ops: 2
  slug: llmgateway-io-audio-api
- baseURL: https://api.llmgateway.io
  baseurl_source: declared
  description: The Decisions API from LLM Gateway — 1 operation(s) for decisions.
  name: LLM Gateway Decisions API
  phrasing_intents:
  - id: v1_decisions
    intent: Answer typed questions over text or images
    question: Can I ask a model a series of questions about an image and get calibrated answers back?
  phrasing_ops: 1
  slug: llmgateway-io-decisions-api
- baseURL: https://api.llmgateway.io
  baseurl_source: declared
  description: The Embeddings API from LLM Gateway — 1 operation(s) for embeddings.
  name: LLM Gateway Embeddings API
  phrasing_intents:
  - id: v1_embeddings
    intent: Generate vector embeddings for text
    question: How do I turn a search phrase into a vector embedding?
  phrasing_ops: 1
  slug: llmgateway-io-embeddings-api
- baseURL: https://api.llmgateway.io
  baseurl_source: declared
  description: The Images API from LLM Gateway — 2 operation(s) for images.
  name: LLM Gateway Images API
  phrasing_intents:
  - id: v1_images_generations
    intent: Generate images from a prompt
    question: How do I generate an image from a text prompt?
  - id: v1_images_edits
    intent: Edit an existing image with a prompt
    question: How do I edit an existing image using a text prompt?
  phrasing_ops: 2
  slug: llmgateway-io-images-api
- baseURL: https://api.llmgateway.io
  baseurl_source: declared
  description: The Key API from LLM Gateway — 1 operation(s) for key.
  name: LLM Gateway Key API
  phrasing_intents:
  - id: v1_key_retrieve
    intent: Check my API key's usage and allowance
    question: How much of my dev plan allowance is left on this API key?
  phrasing_ops: 1
  slug: llmgateway-io-key-api
- baseURL: https://api.llmgateway.io
  baseurl_source: declared
  conformant_ops: 1
  description: The LLM Gateway API API from LLM Gateway — 1 operation(s) for llm gateway api.
  name: LLM Gateway LLM Gateway API
  phrasing_intents:
  - id: health
    intent: Check the LLM gateway health
    question: Is the LLM gateway up?
  phrasing_ops: 1
  slug: llmgateway-io-llm-gateway-api-api
- baseURL: https://api.llmgateway.io
  baseurl_source: declared
  description: The Messages API from LLM Gateway — 1 operation(s) for messages.
  name: LLM Gateway Messages API
  phrasing_intents:
  - id: v1_messages
    intent: Send a message to Claude via Anthropic
    question: How do I send a prompt to Claude through the gateway?
  phrasing_ops: 1
  slug: llmgateway-io-messages-api
- baseURL: https://api.llmgateway.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Models API from LLM Gateway — 1 operation(s) for models.
  name: LLM Gateway Models API
  phrasing_intents:
  - id: v1_models
    intent: List available LLM and multimodal models
    question: Which LLM and multimodal models can I call through the gateway?
  phrasing_ops: 1
  slug: llmgateway-io-models-api
- baseURL: https://api.llmgateway.io
  baseurl_source: declared
  description: The Moderations API from LLM Gateway — 1 operation(s) for moderations.
  name: LLM Gateway Moderations API
  phrasing_intents:
  - id: v1_moderations
    intent: Moderate text or multimodal input
    question: Is my prompt or input flagged as harmful by moderation?
  phrasing_ops: 1
  slug: llmgateway-io-moderations-api
- baseURL: https://api.llmgateway.io
  baseurl_source: declared
  description: The Ocr API from LLM Gateway — 1 operation(s) for ocr.
  name: LLM Gateway Ocr API
  phrasing_intents:
  - id: v1_ocr
    intent: Extract text and structure from a document image
    question: How do I turn a scanned document image into searchable text?
  phrasing_ops: 1
  slug: llmgateway-io-ocr-api
- baseURL: https://api.llmgateway.io
  baseurl_source: declared
  description: The Realtime API from LLM Gateway — 1 operation(s) for realtime.
  name: LLM Gateway Realtime API
  phrasing_intents:
  - id: v1_realtime_client_secrets
    intent: Create a realtime client secret
    question: How do I issue a client secret for a realtime session?
  phrasing_ops: 1
  slug: llmgateway-io-realtime-api
- baseURL: https://api.llmgateway.io
  baseurl_source: declared
  description: The Rerank API from LLM Gateway — 1 operation(s) for rerank.
  name: LLM Gateway Rerank API
  phrasing_intents:
  - id: v1_rerank
    intent: Rerank documents against a query
    question: How do I rank a batch of documents against a search query?
  phrasing_ops: 1
  slug: llmgateway-io-rerank-api
- baseURL: https://api.llmgateway.io
  baseurl_source: declared
  description: The Search API from LLM Gateway — 1 operation(s) for search.
  name: LLM Gateway Search API
  phrasing_intents:
  - id: v1_search
    intent: Search the web and extract results
    question: How do I search the web and get ranked results with page content?
  phrasing_ops: 1
  slug: llmgateway-io-search-api
- baseURL: https://api.llmgateway.io
  baseurl_source: declared
  description: The Systemone API from LLM Gateway — 1 operation(s) for systemone.
  name: LLM Gateway Systemone API
  phrasing_intents:
  - id: v1_systemone
    intent: Answer typed questions against a state
    question: Can I get calibrated yes/no answers to typed questions over a state?
  phrasing_ops: 1
  slug: llmgateway-io-systemone-api
- baseURL: https://api.llmgateway.io
  baseurl_source: declared
  description: The Videos API from LLM Gateway — 4 operation(s) for videos.
  name: LLM Gateway Videos API
  phrasing_intents:
  - id: v1_videos_create
    intent: Generate a video from a prompt
    question: How do I generate a video from a text prompt?
  - id: v1_videos_retrieve
    intent: Check a video generation job
    question: Has my video generation finished?
  - id: v1_videos_log_content
    intent: Stream video generation logs
    question: Can I stream the video generation logs?
  - id: v1_videos_content
    intent: Download a completed video
    question: Where do I download the finished video?
  phrasing_ops: 4
  slug: llmgateway-io-videos-api
- baseURL: https://api.llmgateway.io/mcp
  baseurl_source: declared
  description: The Chat Completions API from LLM Gateway — 1 operation(s) for chat completions.
  name: LLM Gateway Chat Completions API
  phrasing_intents:
  - id: v1_chat_completions
    intent: Send a chat completion request
    question: How do I send a chat message and get a completion back?
  phrasing_ops: 1
  slug: llmgateway-io-chat-completions-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/llmgateway-io/mcp/llmgateway-io-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/llmgateway-io-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/llmgateway-io/plans/llmgateway-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/llmgateway-io-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/llmgateway-io/capabilities/llmgateway-io-capability-edges.yml
  title: LLM Gateway Business Capability Map
  type: CapabilityMap
  url: capabilities/llmgateway-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/llmgateway-io/agentic-access/llmgateway-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/llmgateway-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/llmgateway-io/rules/llmgateway-io-rules.yml
  title: ''
  type: Spectral
  url: rules/llmgateway-io-rules.yml
- group: design
  href: https://artifacts.apis.io/llmgateway-io/json-ld/llmgateway-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/llmgateway-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/llmgateway-io/vocabulary/llmgateway-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/llmgateway-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/llmgateway-io/data-model/llmgateway-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/llmgateway-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.llmgateway.io/
- group: design
  href: https://artifacts.apis.io/llmgateway-io/errors/llmgateway-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/llmgateway-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/llmgateway-io/conformance/llmgateway-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/llmgateway-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/llmgateway-io/llms/llmgateway-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/llmgateway-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/llmgateway-io/well-known/llmgateway-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/llmgateway-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/llmgateway-io/hosts/llmgateway-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/llmgateway-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://llmgateway.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://llmgateway.io/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://llmgateway.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/theopenco
- group: company
  title: ''
  type: Blog
  url: https://llmgateway.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://llmgateway.io/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.llmgateway.io/quick-start
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.llmgateway.io
- group: auth
  href: https://artifacts.apis.io/llmgateway-io/authentication/llmgateway-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/llmgateway-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/llmgateway-io/security/llmgateway-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/llmgateway-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/llmgateway-io/security/llmgateway-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llmgateway-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://llmgateway.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.llmgateway.io
- group: operate
  title: ''
  type: ChangeLog
  url: https://llmgateway.io/changelog
- group: design
  title: ''
  type: Versioning
  url: https://docs.llmgateway.io/resources/api-versioning
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.llmgateway.io/llms.txt
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/theopenco/llmgateway
- group: commercial
  href: https://artifacts.apis.io/llmgateway-io/terms/llmgateway-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/llmgateway-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/llmgateway-io/privacy/llmgateway-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/llmgateway-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/llmgateway-io/compliance/llmgateway-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/llmgateway-io-compliance.yml
- group: other
  href: https://artifacts.apis.io/llmgateway-io/eligibility/llmgateway-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/llmgateway-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/llmgateway-io/ai-preferences/llmgateway-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/llmgateway-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/llmgateway-io/data-license/llmgateway-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/llmgateway-io-data-license.yml
created: '2026-10-12'
description: 'LLM Gateway is an OpenAI-compatible LLM gateway: one API key routes chat completions, embeddings, images, audio, video, moderation, OCR, rerank, web search and typed decisions across model providers. It publishes an OpenAPI 3.0 contract at https://api.llmgateway.io/openapi.json, which includes POST /v1/decisions (OpenAI-compatible typed, probabilistic decisions) and POST /v1/systemone (the TypeSafe System One-compatible endpoint, documented as legacy and to be deprecated in favor of /v1/decisions). An MCP server (Streamable HTTP) is served at /mcp with OAuth metadata at /.well-known/oauth-authorization-server and /.well-known/oauth-protected-resource.'
finops:
- has_sources: true
  method: derived
  name: LLM Gateway Finops
  primary_unit: ''
  service_category: ''
  slug: llmgateway-io-finops
  template: true
image: https://llmgateway.io/opengraph-image?6e44604ced30de3d
jsonld:
- class_count: 2
  name: Llmgateway Io Context
  property_count: 2
  slug: llmgateway-io-context
layout: provider
mcp_servers:
- description: ''
  name: LLM Gateway MCP Server
  slug: mcp
modified: '2026-10-12'
name: LLM Gateway
nav: Providers
network: true
overview: 'LLM Gateway publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Audio API, Decisions API, Embeddings API, and 14 more. Tagged areas include Artificial Intelligence, LLM Gateway, Decision Support, Structured Outputs, and Inference.


  The LLM Gateway catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LLM Gateway''s developer surface includes engineering blog, pricing, getting-started guide, authentication, documentation, changelog, and 31 more developer resources.'
plans:
- name: LLM Gateway Plans Pricing
  plan_count: 2
  slug: llmgateway-io-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: LLM Gateway API Rules
  rule_count: 17
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 6
  slug: llmgateway-io-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.87
  coverage:
    artifact_dirs: 34
    catalog_earned: 55.8
    catalog_earned_first_party: 8.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 55.2
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/llmgateway-io/llmgateway-io-2026-11-03T134952.png
security:
- kind: authentication
  name: LLM Gateway Authentication
  slug: llmgateway-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LLM Gateway Domain Security
  slug: llmgateway-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: LLM Gateway Trust Center
  slug: llmgateway-io-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA
slug: llmgateway-io
tags:
- Artificial Intelligence
- LLM Gateway
- Decision Support
- Structured Outputs
- Inference
- MCP
website: https://llmgateway.io
---
