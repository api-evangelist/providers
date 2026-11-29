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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Qwen Agentic Access
  operation_count: 3
  slug: qwen-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: Native Alibaba Cloud Model Studio API serving the Qwen model family. Provides chat completions, multimodal vision, embeddings, audio (TTS/ASR), image generation, video generation, function calling, an
  name: DashScope (Alibaba Cloud Model Studio) API
  slug: dashscope
- baseURL: https://dashscope-intl.aliyuncs.com/compatible-mode/v1
  baseurl_source: declared
  description: The Embeddings API from Qwen — 1 operation(s) for embeddings.
  name: Qwen Embeddings API
  phrasing_intents:
  - id: createEmbeddings
    intent: Create text embeddings
    question: How do I turn a piece of text into vector embeddings?
  phrasing_ops: 1
  slug: qwen-embeddings-api
- baseURL: https://dashscope-intl.aliyuncs.com/compatible-mode/v1
  baseurl_source: declared
  description: The Models API from Qwen — 1 operation(s) for models.
  name: Qwen Models API
  phrasing_intents:
  - id: listModels
    intent: List available Qwen models
    question: Which Qwen models can I call through Model Studio?
  phrasing_ops: 1
  slug: qwen-models-api
- baseURL: https://dashscope-intl.aliyuncs.com/compatible-mode/v1
  baseurl_source: declared
  description: The Chat Completions API from Qwen — 1 operation(s) for chat completions.
  name: Qwen Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Get a chat completion from Qwen
    question: How do I send a chat message to Qwen and get a reply?
  phrasing_ops: 1
  slug: qwen-chat-completions-api
artifact_total: 15
collections:
- collection_type: open
  name: Qwen via Alibaba Cloud Model Studio (DashScope) Chat API
  slug: open-qwen-chat-api
- collection_type: open
  name: Qwen via Alibaba Cloud Model Studio (DashScope) Chat Embeddings API
  slug: open-qwen-embeddings-api
- collection_type: open
  name: Qwen via Alibaba Cloud Model Studio (DashScope) Chat Models API
  slug: open-qwen-models-api
- collection_type: open
  name: Qwen via Alibaba Cloud Model Studio (DashScope)
  slug: open-qwen
common:
- group: other
  href: https://artifacts.apis.io/qwen/capabilities/qwen-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/qwen-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/qwen/agentic-access/qwen-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qwen-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/qwen/security/qwen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qwen-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/qwen/authentication/qwen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qwen-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qwen
- group: company
  title: ''
  type: Website
  url: https://qwen.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.alibabacloud.com/help/en/model-studio
- group: build
  title: ''
  type: GitHub
  url: https://github.com/QwenLM
- group: commercial
  href: https://artifacts.apis.io/qwen/plans/qwen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qwen-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qwen/rate-limits/qwen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qwen-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qwen/finops/qwen-finops.yml
  title: ''
  type: FinOps
  url: finops/qwen-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://qwenlm.github.io/blog/index.xml
created: '2026-05-08'
description: Qwen is Alibaba's large language model family, including Qwen3-Max, Qwen3.5-Plus, Qwen3.5-Flash, Qwen3-VL (vision), Qwen-Coder, Qwen-Audio, and Qwen open-source weights. APIs are exposed via Alibaba Cloud Model Studio (DashScope) with per-token pricing across multiple regions. The qwen.ai consumer site fronts the chat product.
finops:
- has_sources: true
  method: generated
  name: Qwen Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: qwen-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qwen.png
layout: provider
modified: '2026-05-08'
name: Qwen
nav: Providers
network: true
overview: 'Qwen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Embeddings API, Models API, Chat Completions API, and 1 more. Tagged areas include Artificial Intelligence, LLM, Inference, Open Source, and Alibaba.


  The Qwen catalog on APIs.io includes 1 Spectral governance ruleset.


  Qwen''s developer surface includes authentication, documentation, GitHub presence, engineering blog, and 8 more developer resources.'
plans:
- name: Qwen Plans Pricing
  plan_count: 3
  slug: qwen-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Qwen Rate Limits
  slug: qwen-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Qwen API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: qwen-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 17.9
      score: 5.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.58
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 50.0
    developer_ergonomics: 23.8
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 29.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qwen/qwen-2026-06-20T192458.png
security:
- kind: authentication
  name: Qwen Authentication
  slug: qwen-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Qwen Domain Security
  slug: qwen-domain-security
  summary_line: TLSv1.3 · DMARC
slug: qwen
tags:
- Artificial Intelligence
- LLM
- Inference
- Open Source
- Alibaba
- Multi-Modal
- Foundation Models
website: https://qwen.ai/
---
