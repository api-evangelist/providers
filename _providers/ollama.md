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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Ollama Agentic Access
  operation_count: 21
  slug: ollama-agentic-access
  summary_line: 21 operations · 15 acting
api_count: 2
apis:
- baseURL: http://localhost:11434
  baseurl_source: declared
  description: Ollama's /v1/systemone endpoint (v0.35.0+) for decision models such as Nimble, Tev1, Clef and Clef Flash, returning choices, probabilities and scores instead of text.
  name: Ollama System One Decision API
  slug: ollama-systemone-decision-api
- description: Ollama provides compatibility with parts of the OpenAI API, allowing existing applications built for OpenAI to connect to locally-running models through Ollama. Supported endpoints include chat comple
  name: Ollama OpenAI Compatibility API
  slug: ollama-openai-compatibility-api
- description: Ollama provides compatibility with the Anthropic Messages API, enabling tools like Claude Code to work with locally-running open-source models. Supports messages, streaming, system prompts, tool calli
  name: Ollama Anthropic Compatibility API
  slug: ollama-anthropic-compatibility-api
- description: Ollama Cloud provides cloud-hosted inference for large language models, giving access to larger models and faster responses without requiring a powerful local GPU. Cloud models are accessed through th
  name: Ollama Cloud API
  slug: ollama-cloud-api
- baseURL: http://localhost:11434/api
  baseurl_source: declared
  description: Manage binary large objects used by models.
  name: Ollama Blobs API
  phrasing_intents:
  - id: checkBlob
    intent: Check whether a blob exists
    question: Has a blob with this digest already been uploaded?
  - id: createBlob
    intent: Upload a model layer blob
    question: How do I upload a model layer file so it can be referenced by its digest?
  phrasing_ops: 2
  slug: ollama-blobs-api
- baseURL: http://localhost:11434/api
  baseurl_source: declared
  description: Generate chat completions using the OpenAI-compatible chat endpoint with multi-turn conversation support.
  name: Ollama Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Chat with a model over the OpenAI-style endpoint
    question: How do I send a chat conversation to an Ollama model through the OpenAI-style chat completions endpoint?
  - id: generateChatCompletion
    intent: Chat with a model over the native Ollama API
    question: How do I chat with a model using the native Ollama API that returns JSON objects?
  phrasing_ops: 2
  slug: ollama-chat-completions-api
- baseURL: http://localhost:11434/api
  baseurl_source: declared
  description: Generate text completions using the OpenAI-compatible completions endpoint.
  name: Ollama Completions API
  phrasing_intents:
  - id: createCompletion
    intent: Generate a text completion for a prompt
    question: How do I get a model to finish a prompt I give it?
  phrasing_ops: 1
  slug: ollama-completions-api
- baseURL: http://localhost:11434/api
  baseurl_source: declared
  description: Generate vector embeddings from text input.
  name: Ollama Embeddings API
  phrasing_intents:
  - id: generateEmbeddings
    intent: Generate vector embeddings for text
    question: How do I turn a piece of text into vector embeddings with Ollama?
  - id: createEmbedding
    intent: Create OpenAI-style embeddings
    question: Can I create embeddings that follow the OpenAI embeddings API format?
  phrasing_ops: 2
  slug: ollama-embeddings-api
- baseURL: http://localhost:11434/api
  baseurl_source: declared
  description: Generate text completions from a prompt using a specified model.
  name: Ollama Generate API
  phrasing_intents:
  - id: generateCompletion
    intent: Generate a text completion from a prompt
    question: How do I get a model to finish a sentence I start?
  phrasing_ops: 1
  slug: ollama-generate-api
- baseURL: http://localhost:11434/api
  baseurl_source: declared
  description: Generate images from text descriptions using the OpenAI-compatible images endpoint. Experimental feature.
  name: Ollama Images API
  phrasing_intents:
  - id: createImage
    intent: Generate an image from a text prompt
    question: How do I generate an image from a text prompt with Ollama?
  phrasing_ops: 1
  slug: ollama-images-api
- baseURL: http://localhost:11434/api
  baseurl_source: declared
  description: List, show, create, copy, pull, push, and delete models.
  name: Ollama Models API
  phrasing_intents:
  - id: listModels
    intent: List models available on the local Ollama server
    question: Which models are installed on my local Ollama server?
  - id: showModelInfo
    intent: Show detailed information about a model
    question: What parameters, template and license does a model have?
  - id: createModel
    intent: Create a custom model from an existing one
    question: How do I create a new model from an existing model with my own system prompt?
  - id: copyModel
    intent: Copy an existing model under a new name
    question: Can I duplicate a model so I can modify the copy without touching the original?
  - id: pullModel
    intent: Download a model from the Ollama registry
    question: How do I download a model from the Ollama model registry?
  - id: pushModel
    intent: Upload a model to the Ollama registry
    question: How do I share my model by uploading it to the Ollama registry?
  - id: deleteModel
    intent: Delete a model from the local server
    question: How do I permanently remove a model and its data from my Ollama server?
  - id: getModels
    intent: List models via the OpenAI-style models endpoint
    question: Which models are available through the OpenAI-style models list?
  phrasing_ops: 9
  slug: ollama-models-api
- baseURL: http://localhost:11434/api
  baseurl_source: declared
  description: Generate structured responses with optional reasoning using the OpenAI-compatible Responses API.
  name: Ollama Responses API
  phrasing_intents:
  - id: createResponse
    intent: Create a structured reasoning response
    question: How do I get a model to give me reasoning along with its answer?
  phrasing_ops: 1
  slug: ollama-responses-api
- baseURL: http://localhost:11434/api
  baseurl_source: declared
  description: View models currently loaded in memory and their resource usage.
  name: Ollama Running Models API
  phrasing_intents:
  - id: listRunningModels
    intent: List loaded models and their VRAM usage
    question: Which models are currently loaded into memory on my Ollama server?
  phrasing_ops: 1
  slug: ollama-running-models-api
- baseURL: http://localhost:11434/api
  baseurl_source: declared
  description: Retrieve the Ollama server version.
  name: Ollama Version API
  phrasing_intents:
  - id: getVersion
    intent: Get the Ollama server version
    question: Which version of the Ollama server am I running?
  phrasing_ops: 1
  slug: ollama-version-api
artifact_total: 34
collections:
- collection_type: open
  name: Ollama API
  slug: open-ollama-api
- collection_type: open
  name: Ollama Blobs API
  slug: open-ollama-blobs-api
- collection_type: open
  name: Ollama Blobs Chat API
  slug: open-ollama-chat-api
- collection_type: open
  name: Ollama Blobs Chat Completions API
  slug: open-ollama-chat-completions-api
- collection_type: open
  name: Ollama Blobs Completions API
  slug: open-ollama-completions-api
- collection_type: open
  name: Ollama Blobs Embeddings API
  slug: open-ollama-embeddings-api
- collection_type: open
  name: Ollama Blobs Generate API
  slug: open-ollama-generate-api
- collection_type: open
  name: Ollama Blobs Images API
  slug: open-ollama-images-api
- collection_type: open
  name: Ollama Blobs Models API
  slug: open-ollama-models-api
- collection_type: open
  name: Ollama OpenAI Compatibility API
  slug: open-ollama-openai-compatibility-api
- collection_type: open
  name: Ollama Blobs Responses API
  slug: open-ollama-responses-api
- collection_type: open
  name: Ollama Blobs Running Models API
  slug: open-ollama-running-models-api
- collection_type: open
  name: Ollama Blobs Version API
  slug: open-ollama-version-api
common:
- group: commercial
  href: https://artifacts.apis.io/ollama/plans/ollama-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ollama-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ollama/rate-limits/ollama-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ollama-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ollama/finops/ollama-finops.yml
  title: ''
  type: FinOps
  url: finops/ollama-finops.yml
- group: other
  href: https://artifacts.apis.io/ollama/capabilities/ollama-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/ollama-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ollama/agentic-access/ollama-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ollama-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ollama/security/ollama-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ollama-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ollama/authentication/ollama-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ollama-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://ollama.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ollama.com/
- group: operate
  title: ''
  type: FAQ
  url: https://docs.ollama.com/faq
- group: start
  title: ''
  type: Login
  url: https://signin.ollama.com/?client_id=client_01JX0QMHD43PFFCCNXH82A6K8B&redirect_uri=https%3A%2F%2Follama.com%2Fauth%2Fcallback
- group: start
  title: ''
  type: Signup
  url: https://signin.ollama.com/sign-up?redirect_uri=https%3A%2F%2Follama.com%2Fauth%2Fcallback
- group: commercial
  title: ''
  type: Pricing
  url: https://ollama.com/cloud
- group: build
  title: ''
  type: GitHub
  url: https://github.com/ollama/ollama
- group: company
  title: ''
  type: Blog
  url: https://ollama.ai/blog
- group: other
  title: ''
  type: Models
  url: https://ollama.ai/library
- group: docs
  title: ''
  type: OpenAPI
  url: https://docs.ollama.com/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ollama.com/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://docs.ollama.com/api/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://ollama.com/pricing
- group: other
  title: ''
  type: Downloads
  url: https://ollama.com/download
- group: other
  title: ''
  type: Models
  url: https://ollama.com/search
- group: company
  title: ''
  type: Blog
  url: https://ollama.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/ollama/ollama/releases
- group: auth
  title: ''
  type: Security
  url: https://github.com/ollama/ollama/security
- group: build
  title: ''
  type: PythonSDK
  url: https://github.com/ollama/ollama-python
- group: build
  title: ''
  type: JavaScriptSDK
  url: https://github.com/ollama/ollama-js
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/ollama
- group: other
  title: ''
  type: Reddit
  url: https://reddit.com/r/ollama
- group: other
  title: ''
  type: X
  url: https://twitter.com/ollama
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ollama
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ollama.com/capabilities/tool-calling
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ollama.com/capabilities/structured-outputs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ollama.com/capabilities/vision
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ollama.com/capabilities/embeddings
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ollama.com/capabilities/thinking
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ollama.com/capabilities/web-search
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ollama.com/capabilities/streaming
- group: other
  title: ''
  type: Docker
  url: https://docs.ollama.com/docker
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ollama.com/modelfile
- group: build
  title: ''
  type: CLI
  url: https://docs.ollama.com/cli
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ollama.com/gpu
- group: other
  title: ''
  type: Troubleshooting
  url: https://docs.ollama.com/troubleshooting
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ollama.com/import
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ollama.com/context-length
- group: build
  title: ''
  type: Dart SDK
  url: https://github.com/ollama/ollama-dart
- group: build
  title: ''
  type: Swift SDK
  url: https://github.com/ollama/ollama-swift
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/ollama
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Ollama-AI
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ollama
- group: operate
  title: ''
  type: Issue Tracker
  url: https://github.com/ollama/ollama/issues
- group: other
  title: ''
  type: Events
  url: https://ollama.com/events
- group: build
  title: ''
  type: Go SDK
  url: https://pkg.go.dev/github.com/ollama/ollama/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ollama.com/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ollama.com/linux
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ollama.com/macos
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ollama.com/windows
created: '2025-11-19'
description: API for running large language models locally.
finops:
- has_sources: true
  method: generated
  name: Ollama Finops
  primary_unit: month
  service_category: AI Infrastructure
  slug: ollama-finops
  template: false
image: https://ollama.ai/public/ollama.png
layout: provider
modified: '2026-05-19'
name: Ollama
nav: Providers
network: true
overview: 'Ollama publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including System One Decision API, Blobs API, Chat Completions API, and 11 more. Tagged areas include LLM, Ollama, Artificial Intelligence, and Models.


  The Ollama catalog on APIs.io includes 1 Spectral governance ruleset.


  Ollama''s developer surface includes authentication, documentation, FAQ, signup flow, pricing, GitHub presence, engineering blog, and 50 more developer resources.'
plans:
- name: Ollama Plans Pricing
  plan_count: 4
  slug: ollama-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Ollama Rate Limits
  slug: ollama-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Ollama API Rules
  rule_count: 66
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 2
  slug: ollama-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 15.1
      score: 10.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.14
  coverage:
    artifact_dirs: 19
    catalog_earned: 35.5
    catalog_earned_first_party: 0.0
    catalog_gap: 79.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 48.9
    developer_ergonomics: 54.8
    discoverability: 46.4
    operational_transparency: 35.7
  previous_composite: 39.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 45.5
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ollama/ollama-2026-06-20T190657.png
security:
- kind: authentication
  name: Ollama Authentication
  slug: ollama-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ollama Domain Security
  slug: ollama-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ollama
tags:
- LLM
- Ollama
- Artificial Intelligence
- Models
website: https://ollama.com/
---
