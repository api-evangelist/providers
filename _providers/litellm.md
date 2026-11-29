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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: LiteLLM Agentic Access
  operation_count: 20
  slug: litellm-agentic-access
  summary_line: 20 operations · 18 acting
api_count: 33
apis:
- description: Provides an OpenAI-compatible /completions endpoint for text completion requests routed through the LiteLLM proxy to supported LLM providers.
  name: LiteLLM Completions API
  slug: completions-api
- description: Provides an OpenAI-compatible /responses endpoint supporting the Responses API specification, including conversation history compression via /responses/compact.
  name: LiteLLM Responses API
  slug: responses-api
- description: Provides an OpenAI-compatible /embeddings endpoint for generating text embeddings across multiple providers including OpenAI, Cohere, HuggingFace, and Bedrock with unified formatting.
  name: LiteLLM Embeddings API
  slug: embeddings-api
- description: Provides OpenAI-compatible /images/generations, /images/edits, and /images/variations endpoints for image generation and manipulation routed through the LiteLLM proxy.
  name: LiteLLM Image Generation API
  slug: image-generation-api
- description: Provides OpenAI-compatible /audio/transcriptions and /audio/speech endpoints for audio transcription and text-to-speech conversion across supported providers.
  name: LiteLLM Audio API
  slug: audio-api
- description: Provides an OpenAI-compatible /moderations endpoint for content moderation across supported providers through the LiteLLM proxy.
  name: LiteLLM Moderations API
  slug: moderations-api
- description: Provides an OpenAI-compatible /batches endpoint for batch processing operations, enabling bulk request handling across LLM providers.
  name: LiteLLM Batches API
  slug: batches-api
- description: Provides an OpenAI-compatible /files endpoint for file management operations used in conjunction with fine-tuning and batch processing.
  name: LiteLLM Files API
  slug: files-api
- description: Provides an OpenAI-compatible /fine_tuning endpoint for model fine-tuning operations across supported providers through the LiteLLM proxy.
  name: LiteLLM Fine-Tuning API
  slug: fine-tuning-api
- description: Provides a /rerank endpoint for document reranking operations, supporting providers like Cohere through the LiteLLM proxy with a unified interface.
  name: LiteLLM Rerank API
  slug: rerank-api
- description: Provides /vector_stores endpoints for creating and managing vector stores, file operations within vector stores, and search functionality for retrieval-augmented generation (RAG) use cases.
  name: LiteLLM Vector Stores API
  slug: vector-stores-api
- description: Provides Anthropic-compatible /v1/messages and /v1/messages/count_tokens endpoints for native Anthropic API format support through the LiteLLM proxy.
  name: LiteLLM Anthropic Messages API
  slug: messages-api
- description: Provides /realtime WebSocket endpoints for real-time model interactions with load balancing and guardrails support across providers.
  name: LiteLLM Realtime API
  slug: realtime-api
- description: Provides /mcp endpoints for Model Context Protocol (MCP) integration, enabling LLMs to interact with external tools and APIs through OpenAPI specifications.
  name: LiteLLM MCP API
  slug: mcp-api
- description: Provides an /ocr endpoint for optical character recognition, enabling text extraction from images through supported providers via the LiteLLM proxy.
  name: LiteLLM OCR API
  slug: ocr-api
- description: Provides /guardrails/apply_guardrail endpoint for applying configured content filtering and safety guardrails to LLM requests and responses.
  name: LiteLLM Guardrails API
  slug: guardrails-api
- description: Provides /evals endpoints for the Evaluations API, enabling measurement and benchmarking of model performance through the LiteLLM proxy.
  name: LiteLLM Evals API
  slug: evals-api
- description: Provides /a2a endpoints for the Agent-to-Agent (A2A) gateway, enabling agent registration, publishing, and inter-agent communication.
  name: LiteLLM A2A Agent Gateway API
  slug: a2a-api
- description: Provides /videos endpoints for video generation and handling through supported providers like RunwayML via the LiteLLM proxy.
  name: LiteLLM Videos API
  slug: videos-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Assistants API from LiteLLM — 1 operation(s) for assistants.
  name: LiteLLM Assistants API
  slug: litellm-assistants-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Audio API from LiteLLM — 2 operation(s) for audio.
  name: LiteLLM Audio API
  slug: litellm-audio-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Batches API from LiteLLM — 1 operation(s) for batches.
  name: LiteLLM Batches API
  slug: litellm-batches-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Completions API from LiteLLM — 1 operation(s) for completions.
  name: LiteLLM Completions API
  slug: litellm-completions-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Embeddings API from LiteLLM — 1 operation(s) for embeddings.
  name: LiteLLM Embeddings API
  slug: litellm-embeddings-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Fine Tuning API from LiteLLM — 1 operation(s) for fine tuning.
  name: LiteLLM Fine Tuning API
  slug: litellm-fine-tuning-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Images API from LiteLLM — 3 operation(s) for images.
  name: LiteLLM Images API
  slug: litellm-images-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Messages API from LiteLLM — 2 operation(s) for messages.
  name: LiteLLM Messages API
  slug: litellm-messages-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Moderations API from LiteLLM — 1 operation(s) for moderations.
  name: LiteLLM Moderations API
  slug: litellm-moderations-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Ocr API from LiteLLM — 1 operation(s) for ocr.
  name: LiteLLM Ocr API
  slug: litellm-ocr-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Rag API from LiteLLM — 2 operation(s) for rag.
  name: LiteLLM Rag API
  slug: litellm-rag-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Rerank API from LiteLLM — 1 operation(s) for rerank.
  name: LiteLLM Rerank API
  slug: litellm-rerank-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Vector Stores API from LiteLLM — 2 operation(s) for vector stores.
  name: LiteLLM Vector Stores API
  slug: litellm-vector-stores-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Chat Completions API from LiteLLM — 1 operation(s) for chat completions.
  name: LiteLLM Chat Completions API
  slug: litellm-chat-completions-api
artifact_total: 54
collections:
- collection_type: open
  name: LiteLLM Proxy Assistants API
  slug: open-litellm-assistants-api
- collection_type: open
  name: LiteLLM Proxy Assistants Audio API
  slug: open-litellm-audio-api
- collection_type: open
  name: LiteLLM Proxy Assistants Batches API
  slug: open-litellm-batches-api
- collection_type: open
  name: LiteLLM Proxy Assistants Chat API
  slug: open-litellm-chat-api
- collection_type: open
  name: LiteLLM Proxy Assistants Completions API
  slug: open-litellm-completions-api
- collection_type: open
  name: LiteLLM Proxy Assistants Embeddings API
  slug: open-litellm-embeddings-api
- collection_type: open
  name: LiteLLM Proxy Assistants Fine Tuning API
  slug: open-litellm-fine-tuning-api
- collection_type: open
  name: LiteLLM Proxy Assistants Images API
  slug: open-litellm-images-api
- collection_type: open
  name: LiteLLM Proxy Assistants Messages API
  slug: open-litellm-messages-api
- collection_type: open
  name: LiteLLM Proxy Assistants Moderations API
  slug: open-litellm-moderations-api
- collection_type: open
  name: LiteLLM Proxy Assistants Ocr API
  slug: open-litellm-ocr-api
- collection_type: open
  name: LiteLLM Proxy Assistants Rag API
  slug: open-litellm-rag-api
- collection_type: open
  name: LiteLLM Proxy Assistants Rerank API
  slug: open-litellm-rerank-api
- collection_type: open
  name: LiteLLM Proxy Assistants Vector Stores API
  slug: open-litellm-vector-stores-api
- collection_type: open
  name: LiteLLM Proxy API
  slug: open-litellm
common:
- group: operate
  href: https://artifacts.apis.io/litellm/rate-limits/litellm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/litellm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/litellm/finops/litellm-finops.yml
  title: ''
  type: FinOps
  url: finops/litellm-finops.yml
- group: commercial
  href: https://artifacts.apis.io/litellm/plans/litellm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/litellm-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.litellm.ai/
- group: other
  href: https://artifacts.apis.io/litellm/capabilities/litellm-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/litellm-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/litellm/agentic-access/litellm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/litellm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/litellm/security/litellm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/litellm-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/litellm
- group: start
  title: ''
  type: Portal
  url: https://www.litellm.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.litellm.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.litellm.ai/docs/proxy/quick_start
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/BerriAI/litellm
- group: company
  title: ''
  type: Blog
  url: https://docs.litellm.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.litellm.ai/changelog
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.litellm.ai/release_notes
- group: operate
  title: ''
  type: StatusPage
  url: https://status.litellm.ai/
- group: operate
  title: ''
  type: Support
  url: https://www.litellm.ai/support
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.litellm.ai/docs/enterprise
- group: other
  title: ''
  type: Dashboard
  url: https://admin.litellm.ai/
- group: other
  title: ''
  type: Providers
  url: https://docs.litellm.ai/docs/providers
- group: other
  title: ''
  type: Models
  url: https://models.litellm.ai/
- group: other
  title: ''
  type: Configuration
  url: https://docs.litellm.ai/docs/proxy/configs
- group: auth
  title: ''
  type: Authentication
  url: https://docs.litellm.ai/docs/set_keys
- group: other
  title: ''
  type: Guardrails
  url: https://docs.litellm.ai/docs/apply_guardrail
- group: other
  title: ''
  type: Enterprise
  url: https://docs.litellm.ai/docs/proxy/enterprise
- group: operate
  title: ''
  type: ReleaseCycle
  url: https://docs.litellm.ai/docs/proxy/release_cycle
- group: other
  title: ''
  type: SSO
  url: https://docs.litellm.ai/docs/proxy/admin_ui_sso
- group: other
  title: ''
  type: Docker
  url: https://docs.litellm.ai/docs/proxy/docker_quick_start
- group: other
  title: ''
  type: PyPI
  url: https://pypi.org/project/litellm/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.litellm.ai/llms.txt
created: '2026-03-03'
description: LiteLLM is an open-source Python SDK and proxy server providing a unified OpenAI-compatible interface to 100+ LLM providers.
finops:
- has_sources: false
  method: generated
  name: LiteLLM Finops
  primary_unit: request
  service_category: API
  slug: litellm-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/litellm.png
layout: provider
modified: '2026-05-19'
name: LiteLLM
nav: Providers
network: true
overview: 'LiteLLM is listed with 33 APIs on the [APIs.io](https://apis.io/) network, including Assistants API, Audio API, Batches API, and 30 more. Tagged areas include Gateways and AI Gateway.


  The LiteLLM catalog on APIs.io includes 1 Spectral governance ruleset.


  LiteLLM''s developer surface includes developer portal, documentation, getting-started guide, engineering blog, changelog, release notes, support, and 23 more developer resources.'
plans:
- name: LiteLLM Plans Pricing
  plan_count: 2
  slug: litellm-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: LiteLLM Rate Limits
  slug: litellm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: LiteLLM API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: litellm-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.73
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.5
    catalog_earned_first_party: 8.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 42.0
    developer_ergonomics: 50.0
    discoverability: 51.8
    operational_transparency: 26.2
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 15
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/litellm/litellm-2026-06-20T184603.png
security:
- kind: domain-security
  name: LiteLLM Domain Security
  slug: litellm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: litellm
tags:
- Gateways
- AI Gateway
website: https://www.litellm.ai/
---
