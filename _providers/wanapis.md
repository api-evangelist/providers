---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 24.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OpenAI-compatible REST API gateway aggregating GPT, Claude, Gemini, DeepSeek, plus image, video, and audio model providers behind a single key and routing/failover layer. Model marketplace, usage logs
  name: WanAPIs Unified AI API
  slug: wanapis-unified-ai-api
- baseURL: https://api.wanapis.com/v1
  baseurl_source: declared
  description: Text-to-speech, transcription, and translation.
  name: WanAPIs Audio API
  slug: wanapis-audio-api
- baseURL: https://api.wanapis.com/v1
  baseurl_source: declared
  description: Legacy text completions (OpenAI compatible).
  name: WanAPIs Completions API
  slug: wanapis-completions-api
- baseURL: https://api.wanapis.com/v1
  baseurl_source: declared
  description: Vector embeddings (OpenAI compatible).
  name: WanAPIs Embeddings API
  slug: wanapis-embeddings-api
- baseURL: https://api.wanapis.com/v1
  baseurl_source: declared
  description: Image generation and editing.
  name: WanAPIs Images API
  slug: wanapis-images-api
- baseURL: https://api.wanapis.com/v1
  baseurl_source: declared
  description: Discover the models available in the marketplace.
  name: WanAPIs Models API
  slug: wanapis-models-api
- baseURL: https://api.wanapis.com/v1
  baseurl_source: declared
  description: WanAPIs Responses API for structured, multi-step model workflows.
  name: WanAPIs Responses API
  slug: wanapis-responses-api
- baseURL: https://api.wanapis.com/v1
  baseurl_source: declared
  description: Async task polling for long-running image/video/audio jobs.
  name: WanAPIs Tasks API
  slug: wanapis-tasks-api
- baseURL: https://api.wanapis.com/v1
  baseurl_source: declared
  description: Chat completion endpoints (OpenAI Chat Completions compatible).
  name: WanAPIs Chat Completions API
  slug: wanapis-chat-completions-api
artifact_total: 32
collections:
- collection_type: open
  name: WanAPIs Unified AI Audio API
  slug: open-wanapis-audio-api
- collection_type: open
  name: WanAPIs Unified AI Chat API
  slug: open-wanapis-chat-api
- collection_type: open
  name: WanAPIs Unified AI Completions API
  slug: open-wanapis-completions-api
- collection_type: open
  name: WanAPIs Unified AI Embeddings API
  slug: open-wanapis-embeddings-api
- collection_type: open
  name: WanAPIs Unified AI Images API
  slug: open-wanapis-images-api
- collection_type: open
  name: WanAPIs Unified AI Models API
  slug: open-wanapis-models-api
- collection_type: open
  name: WanAPIs Unified AI Responses API
  slug: open-wanapis-responses-api
- collection_type: open
  name: WanAPIs Unified AI Tasks API
  slug: open-wanapis-tasks-api
common:
- group: other
  href: https://artifacts.apis.io/wanapis/capabilities/wanapis-capability-edges.yml
  title: WanAPIs Business Capability Map
  type: CapabilityMap
  url: capabilities/wanapis-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/wanapis/plans/wanapis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wanapis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wanapis/rate-limits/wanapis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wanapis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wanapis/finops/wanapis-finops.yml
  title: ''
  type: FinOps
  url: finops/wanapis-finops.yml
- group: auth
  href: https://artifacts.apis.io/wanapis/security/wanapis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wanapis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wanapis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://wanapis.com/docs
- group: other
  title: ''
  type: ModelMarketplace
  url: https://wanapis.com/model
- group: commercial
  title: ''
  type: Pricing
  url: https://wanapis.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://wanapis.com/auth
created: '2026-05-27'
description: Developer-focused AI API gateway with an OpenAI-compatible endpoint. One API key gives access to GPT, Claude, Gemini, DeepSeek, image, video, and audio models behind a single unified surface. Platform includes a model marketplace, usage logs, quota management, transparent metering, multi-channel routing, and failover.
examples:
- key_count: 2
  name: WanAPIs Chat Completion Example
  slug: wanapis-chat-completion-example
- key_count: 2
  name: WanAPIs Embedding Example
  slug: wanapis-embedding-example
- key_count: 2
  name: WanAPIs Image Generation Example
  slug: wanapis-image-generation-example
finops:
- has_sources: true
  method: generated
  name: WanAPIs Finops
  primary_unit: Token
  service_category: AI Model Aggregation
  slug: wanapis-finops
  template: false
image: https://wanapis.com/logo.png
json_schemas:
- name: ChatCompletionRequest
  property_count: 15
  slug: wanapis-chatcompletionrequest
- name: ChatCompletionResponse
  property_count: 6
  slug: wanapis-chatcompletionresponse
- name: ChatMessage
  property_count: 5
  slug: wanapis-chatmessage
- name: EmbeddingRequest
  property_count: 5
  slug: wanapis-embeddingrequest
- name: ImageGenerationRequest
  property_count: 8
  slug: wanapis-imagerequest
jsonld:
- class_count: 31
  name: Wanapis Context
  property_count: 5
  slug: wanapis-context
layout: provider
modified: '2026-05-27'
name: WanAPIs
nav: Providers
network: true
overview: 'WanAPIs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Audio API, Completions API, Embeddings API, and 6 more. Tagged areas include LLM Gateway, AI API Gateway, OpenAI-Compatible, Model Marketplace, and LLM.


  The WanAPIs catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  WanAPIs'' developer surface includes documentation, pricing, signup flow, and 7 more developer resources.'
plans:
- name: WanAPIs Plans Pricing
  plan_count: 2
  slug: wanapis-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 4
  name: WanAPIs Rate Limits
  slug: wanapis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WanAPIs — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: wanapis-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: WanAPIs API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: wanapis-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.72
      facet: regulatory
      mean: 17.9
      score: 6.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.46
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.5
    catalog_earned_first_party: 0.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 64.8
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 31.5
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wanapis/wanapis-2026-06-20T201218.png
security:
- kind: domain-security
  name: WanAPIs Domain Security
  slug: wanapis-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wanapis
tags:
- LLM Gateway
- AI API Gateway
- OpenAI-Compatible
- Model Marketplace
- LLM
- GPT
- Claude
- Gemini
- DeepSeek
- Image Generation
- Video Generation
- Audio
- Multi-Modal
- Routing
- Failover
website: https://wanapis.com/
---
