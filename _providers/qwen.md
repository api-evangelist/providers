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
    agent_skills: verified
    agentic_access: derived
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
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 23.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Qwen Agentic Access
  operation_count: 3
  slug: qwen-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 2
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
  description: The Compatible Mode API from Qwen, for compatible mode.
  name: Qwen Compatible Mode API
  slug: qwen-compatible-mode-api
- baseURL: https://dashscope-intl.aliyuncs.com/compatible-mode/v1
  baseurl_source: declared
  description: The Entitlement API from Qwen, for entitlement.
  name: Qwen Entitlement API
  slug: qwen-entitlement-api
- baseURL: https://dashscope-intl.aliyuncs.com/compatible-mode/v1
  baseurl_source: declared
  description: The Health API from Qwen, for health.
  name: Qwen Health API
  slug: qwen-health-api
- baseURL: https://dashscope-intl.aliyuncs.com/compatible-mode/v1
  baseurl_source: declared
  description: The Mcp API from Qwen, for mcp.
  name: Qwen MCP API
  slug: qwen-mcp-api
- baseURL: https://dashscope-intl.aliyuncs.com/compatible-mode/v1
  baseurl_source: declared
  description: The Oss API from Qwen, for oss.
  name: Qwen Oss API
  slug: qwen-oss-api
- baseURL: https://dashscope-intl.aliyuncs.com/compatible-mode/v1
  baseurl_source: declared
  description: The Plugin Auth API from Qwen, for plugin auth.
  name: Qwen Plugin Auth API
  slug: qwen-plugin-auth-api
- baseURL: https://dashscope-intl.aliyuncs.com/compatible-mode/v1
  baseurl_source: declared
  description: The Plugin Hub API from Qwen, for plugin hub.
  name: Qwen Plugin Hub API
  slug: qwen-plugin-hub-api
- baseURL: https://dashscope-intl.aliyuncs.com/compatible-mode/v1
  baseurl_source: declared
  description: The Plugin Mcp API from Qwen, for plugin mcp.
  name: Qwen Plugin Mcp API
  slug: qwen-plugin-mcp-api
- baseURL: https://dashscope-intl.aliyuncs.com/compatible-mode/v1
  baseurl_source: declared
  description: The Protocol API from Qwen, for protocol.
  name: Qwen Protocol API
  slug: qwen-protocol-api
- baseURL: https://dashscope-intl.aliyuncs.com/compatible-mode/v1
  baseurl_source: declared
  description: The Services API from Qwen, for services.
  name: Qwen Services API
  slug: qwen-services-api
- baseURL: https://dashscope-intl.aliyuncs.com/compatible-mode/v1
  baseurl_source: declared
  description: The Status.taobao API from Qwen, for status.taobao.
  name: Qwen Status.taobao API
  slug: qwen-status-taobao-api
- baseURL: https://dashscope-intl.aliyuncs.com/compatible-mode/v1
  baseurl_source: declared
  description: The Tasks API from Qwen, for tasks.
  name: Qwen Tasks API
  slug: qwen-tasks-api
- baseURL: https://dashscope-intl.aliyuncs.com/compatible-mode/v1
  baseurl_source: declared
  description: The Chat Completions API from Qwen, for chat completions.
  name: Qwen Chat Completions API
  phrasing_intents:
  - id: chat_completions_chat_completions_post
    intent: Get a chat completion from Qwen
    question: How do I send a chat message to Qwen and get a reply?
  phrasing_ops: 1
  slug: qwen-chat-completions-api
- baseURL: https://dashscope-intl.aliyuncs.com/compatible-mode/v1
  baseurl_source: declared
  description: The Models API from Qwen, for models.
  name: Qwen Models API
  phrasing_intents:
  - id: listModels
    intent: List available Qwen models
    question: Which Qwen models can I call through Model Studio?
  phrasing_ops: 1
  slug: qwen-models-api
artifact_total: 29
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
- group: design
  href: https://artifacts.apis.io/qwen/rules/qwen-rules.yml
  title: ''
  type: Spectral
  url: rules/qwen-rules.yml
- group: design
  href: https://artifacts.apis.io/qwen/json-ld/qwen-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qwen-context.jsonld
- group: design
  href: https://artifacts.apis.io/qwen/vocabulary/qwen-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qwen-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/qwen/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/qwen/data-model/qwen-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qwen-data-model.yml
- group: design
  href: https://artifacts.apis.io/qwen/errors/qwen-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qwen-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qwen/conformance/qwen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qwen-conformance.yml
- group: other
  href: https://artifacts.apis.io/qwen/overlays/qwen-chat-completions-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/qwen-chat-completions-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/qwen/hosts/qwen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qwen-hosts.yml
- group: build
  href: https://artifacts.apis.io/qwen/integrations/qwen-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/qwen-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/qwen/packages/qwen-packages.yml
  title: ''
  type: SDKs
  url: packages/qwen-packages.yml
- group: build
  href: https://artifacts.apis.io/qwen/packages/qwen-packages.yml
  title: ''
  type: Packages
  url: packages/qwen-packages.yml
- group: other
  href: https://artifacts.apis.io/qwen/capabilities/qwen-capability-edges.yml
  title: Qwen Business Capability Map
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
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/qwenlm/qwen-code
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/qwenlm/Qwen-MM-Plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/qwenlm/Qwen-Live-Delivery-Plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/qwenlm/open-computer-use
created: '2026-05-08'
description: Qwen is Alibaba's large language model family, offering a range of powerful AI models such as Qwen3-Max, Qwen3.5-Plus, Qwen3.5-Flash, Qwen3-VL for vision, Qwen-Coder for code generation, and Qwen-Audio for speech tasks. These models are available through Alibaba Cloud Model Studio (DashScope) with flexible per‑token pricing across global regions. The qwen.ai consumer portal provides an interactive chat experience, while developers can integrate the models via RESTful APIs for chat completions, multimodal vision, embeddings, audio synthesis, image and video generation, function calling, and tool use. Documentation, pricing details, and SDKs are hosted on Alibaba Cloud and the official Qwen website.
finops:
- has_sources: true
  method: generated
  name: Qwen Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: qwen-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qwen.png
jsonld:
- class_count: 2
  name: Qwen Context
  property_count: 4
  slug: qwen-context
layout: provider
modified: '2026-05-08'
name: Qwen
nav: Providers
network: true
overview: 'Qwen publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Embeddings API, Compatible Mode API, Entitlement API, and 13 more. Tagged areas include Artificial Intelligence, LLM, Inference, Open Source, and Alibaba.


  The Qwen catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Qwen''s developer surface includes authentication, documentation, GitHub presence, engineering blog, and 24 more developer resources.'
plans:
- name: Qwen Plans Pricing
  plan_count: 3
  slug: qwen-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: Qwen Rate Limits
  slug: qwen-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Qwen API Rules
  rule_count: 49
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 6
  slug: qwen-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 17.9
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.85
  coverage:
    artifact_dirs: 30
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 48.2
    developer_ergonomics: 32.0
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 32.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 6.7
      derived: 0
      marker_coverage: 86.7
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
skill_count: 1
skills:
- name: qwen-list-models-and-chat
  slug: qwen-list-models-and-chat
  url: https://artifacts.apis.io/qwen/skills/qwen-list-models-and-chat.md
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
