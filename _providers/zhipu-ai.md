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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Zhipu AI Agentic Access
  operation_count: 14
  slug: zhipu-ai-agentic-access
  summary_line: 14 operations · 13 acting
api_count: 2
apis:
- baseURL: https://api.z.ai/api
  baseurl_source: declared
  description: The Agents API from Zhipu AI — 3 operation(s) for agents.
  name: Zhipu AI Agents API
  phrasing_intents:
  - id: postV1Agents
    intent: Create a chatbot agent
    question: How do I create a new chatbot agent?
  - id: postV1AgentsAsyncResult
    intent: Get an async agent task result
    question: How do I fetch the result of an asynchronous agent task?
  - id: postV1AgentsConversation
    intent: Get an agent conversation history
    question: How do I read the conversation history of an agent?
  phrasing_ops: 3
  slug: zhipu-ai-agents-api
- baseURL: https://api.z.ai/api
  baseurl_source: declared
  description: The Tools API API from Zhipu AI — 1 operation(s) for tools api.
  name: Zhipu AI Tools API
  phrasing_intents:
  - id: postPaasV4Reader
    intent: Read and parse a web page
    question: How do I turn a web page into clean text or markdown?
  phrasing_ops: 1
  slug: zhipu-ai-tools-api-api
- description: ''
  name: Z.AI
  slug: zai
- description: ''
  name: Animation
  slug: animation
- description: ''
  name: Send
  slug: send
- description: ''
  name: AI Slides
  slug: ai-slides
- description: ''
  name: Full Stack
  slug: full-stack
- description: ''
  name: Magic Design
  slug: magic-design
- description: ''
  name: Help Me Write
  slug: help-me-write
- description: ''
  name: ad
  slug: ad
- description: ''
  name: GLM-5-Turbo
  slug: glm-5-turbo
- description: ''
  name: GLM-5
  slug: glm-5
- description: ''
  name: GLM-4.6V
  slug: glm-46v
- description: ''
  name: AutoGLM
  slug: autoglm
- description: ''
  name: GLM-4.5V
  slug: glm-45v
- description: ''
  name: translate
  slug: translate
- description: ''
  name: 海报
  slug: api
- description: ''
  name: 模型微调
  slug: api-2
- description: ''
  name: AI 搜索工具
  slug: ai
- description: ''
  name: AutoClaw
  slug: autoclaw
- description: ''
  name: 智谱清言
  slug: api-3
- description: ''
  name: 智谱学习中心
  slug: api-4
- description: ''
  name: Zread.ai
  slug: zreadai
- description: ''
  name: AMiner
  slug: aminer
- description: ''
  name: 智谱AI输入法
  slug: ai-2
- description: ''
  name: business
  slug: business
- description: ''
  name: 智谱首份业绩报告发布，探索AGI智能上界
  slug: agi
- description: ''
  name: 智谱（02513.HK）公布2025年度业绩发布会安排
  slug: 02513-hk-2025
- description: ''
  name: 中关村自主大模型产业联盟第一次会员大会 结果公示
  slug: api-5
- description: ''
  name: GLM-PC 基座模型，CogAgent-9B 开源
  slug: glm-pc-cogagent-9b
- description: ''
  name: Agent 新进展：跨 app、跨设备、更多玩法｜智谱 Agent OpenDay
  slug: agent-app-agent-openday
- description: ''
  name: 智谱与英特尔深化智能生态合作，落地端侧智谱清言和CodeGeeX智能编程助手
  slug: codegeex
- description: ''
  name: wechat
  slug: wechat
- description: ''
  name: WeChat QR Code
  slug: wechat-qr-code
- description: ''
  name: github
  slug: github
- description: ''
  name: huggingface
  slug: huggingface
- baseURL: https://api.z.ai/api
  baseurl_source: declared
  description: The Paa S API from Zhipu AI, for paa s.
  name: Zhipu AI Paa S API
  phrasing_intents:
  - id: postPaasV4ChatCompletions
    intent: Get AI replies for a conversation
    question: How do I send a chat message to a Z.AI PaaS model and get an AI reply?
  - id: postPaasV4VideosGenerations
    intent: Generate a video from text or image
    question: Can I create a video from a text prompt with Z.AI's video model?
  - id: getPaasV4AsyncResultById
    intent: Get the result of an asynchronous request
    question: How do I fetch the result of a long-running async request?
  - id: postPaasV4ImagesGenerations
    intent: Generate an image from a text prompt
    question: How do I generate a high-quality image from a text description?
  - id: postPaasV4AsyncImagesGenerations
    intent: Generate an image asynchronously
    question: Can I generate an image and get the result later through a callback?
  - id: postPaasV4AudioTranscriptions
    intent: Transcribe an audio file to text
    question: How do I turn a spoken audio recording into text?
  - id: postPaasV4Tokenizer
    intent: Count tokens in a text prompt
    question: How many tokens does a given text prompt take up in a model?
  - id: postPaasV4LayoutParsing
    intent: Extract text and layout from a document or image
    question: How do I read the text out of a scanned document or PDF?
  phrasing_ops: 10
  slug: zhipu-ai-paa-s-api
artifact_total: 68
collections:
- collection_type: open
  name: Z.AI Agents API
  slug: open-zhipu-ai-agents-api
- collection_type: open
  name: Z.AI Agents Paas API
  slug: open-zhipu-ai-paas-api
- collection_type: open
  name: Z.AI Agents Tools API API
  slug: open-zhipu-ai-tools-api-api
- collection_type: open
  name: Z.AI API
  slug: open-zhipu-ai
common:
- group: design
  href: https://artifacts.apis.io/zhipu-ai/rules/zhipu-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/zhipu-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/zhipu-ai/json-ld/zhipu-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zhipu-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/zhipu-ai/vocabulary/zhipu-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zhipu-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zhipu-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zhipu-ai/data-model/zhipu-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zhipu-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/zhipu-ai/changelog/zhipu-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zhipu-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/zhipu-ai/security/zhipu-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/zhipu-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/zhipu-ai/errors/zhipu-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zhipu-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zhipu-ai/conformance/zhipu-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zhipu-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/zhipu-ai/overlays/zhipu-ai-agents-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zhipu-ai-agents-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zhipu-ai/llms/zhipu-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zhipu-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/zhipu-ai/a2a/zhipu-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zhipu-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/zhipu-ai/mcp/zhipu-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zhipu-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zhipu-ai/well-known/zhipu-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zhipu-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/zhipu-ai/hosts/zhipu-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zhipu-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/zhipu-ai/integrations/zhipu-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zhipu-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zhipu-ai/vendors/zhipu-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zhipu-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://zhipuai.cn/zh/news
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.z.ai/guides/overview/quick-start
- group: other
  href: https://artifacts.apis.io/zhipu-ai/capabilities/zhipu-ai-capability-edges.yml
  title: Zhipu AI Business Capability Map
  type: CapabilityMap
  url: capabilities/zhipu-ai-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.z.ai/guides/overview/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.zhipuai.cn/blog
- group: agent
  href: https://artifacts.apis.io/zhipu-ai/agentic-access/zhipu-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zhipu-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zhipu-ai/security/zhipu-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zhipu-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zhipu-ai/security/zhipu-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zhipu-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zhipu-ai/authentication/zhipu-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zhipu-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zai-org
- group: company
  title: ''
  type: Website
  url: https://www.zhipuai.cn/
- group: company
  title: ''
  type: AlternateWebsite
  url: https://z.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.z.ai
- group: commercial
  href: https://artifacts.apis.io/zhipu-ai/plans/zhipu-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zhipu-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zhipu-ai/rate-limits/zhipu-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zhipu-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zhipu-ai/finops/zhipu-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/zhipu-ai-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.zhipuai.cn/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.z.ai/llms.txt
created: '2026-05-08'
description: Zhipu AI (Z.ai / BigModel) is a Chinese AI research lab and the developer of the GLM (General Language Model) family. The Z.ai open platform exposes chat completions, vision, image generation, video generation, web search, audio transcription, embeddings, fine-tuning, and agent APIs across the GLM-5, GLM-4.7, GLM-4.6, and GLM-4.5 model series.
finops:
- has_sources: true
  method: derived
  name: Zhipu AI Finops
  primary_unit: 1m tokens input
  service_category: ''
  slug: zhipu-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zhipu-ai.png
json_schemas:
- name: AudioTranscriptionRequest
  property_count: 8
  slug: zhipu-ai-audio-transcription-request
- name: ChatCompletionLanguageRequest
  property_count: 16
  slug: zhipu-ai-chat-completion-language-request
- name: ChatCompletionTextRequest
  property_count: 15
  slug: zhipu-ai-chat-completion-text-request
- name: ChatCompletionVisionRequest
  property_count: 13
  slug: zhipu-ai-chat-completion-vision-request
- name: CogVideoX3Request
  property_count: 10
  slug: zhipu-ai-cog-video-x3-request
- name: GlmSlideAgentConversationResponse
  property_count: 4
  slug: zhipu-ai-glm-slide-agent-conversation-response
- name: GlmSlideAgentRequest
  property_count: 5
  slug: zhipu-ai-glm-slide-agent-request
- name: GlmSlideAgentResponse
  property_count: 5
  slug: zhipu-ai-glm-slide-agent-response
- name: ReaderRequest
  property_count: 9
  slug: zhipu-ai-reader-request
- name: ReaderResponse
  property_count: 5
  slug: zhipu-ai-reader-response
- name: SpecialEffectsVideosAgentRequest
  property_count: 4
  slug: zhipu-ai-special-effects-videos-agent-request
- name: TokenizerRequest
  property_count: 5
  slug: zhipu-ai-tokenizer-request
- name: TranslationAgentRequest
  property_count: 4
  slug: zhipu-ai-translation-agent-request
- name: TranslationAgentResponse
  property_count: 5
  slug: zhipu-ai-translation-agent-response
- name: ViduFrames2VideoRequest
  property_count: 9
  slug: zhipu-ai-vidu-frames2-video-request
- name: ViduImage2VideoRequest
  property_count: 9
  slug: zhipu-ai-vidu-image2-video-request
jsonld:
- class_count: 47
  name: Zhipu Ai Context
  property_count: 96
  slug: zhipu-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.z.ai over HTTP.
  name: Zhipu AI MCP Server
  slug: zhipu-ai
modified: '2026-10-06'
name: Zhipu AI
nav: Providers
network: true
overview: 'Zhipu AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Agents API, Tools API, Paa S API, and 34 more. Tagged areas include Artificial Intelligence, LLM, Inference, GLM, and ChatGLM.


  The Zhipu AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zhipu AI''s developer surface includes changelog, getting-started guide, pricing, engineering blog, authentication, documentation, and 29 more developer resources.'
plans:
- name: Zhipu AI Plans Pricing
  plan_count: 29
  slug: zhipu-ai-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 3
  name: Zhipu AI Rate Limits
  slug: zhipu-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Zhipu AI API Rules
  rule_count: 56
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 3
  slug: zhipu-ai-rules
score:
  band: developing
  composite: 49.8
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
    base: 50.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.79
  coverage:
    artifact_dirs: 40
    catalog_earned: 70.8
    catalog_earned_first_party: 12.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 76.9
    developer_ergonomics: 36.6
    discoverability: 60.0
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zhipu-ai/zhipu-ai-2026-06-20T201901.png
security:
- kind: authentication
  name: Zhipu AI Authentication
  slug: zhipu-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zhipu AI Domain Security
  slug: zhipu-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zhipu AI Vulnerability Disclosure
  slug: zhipu-ai-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: zhipu-ai-create-agent-and-converse
  slug: zhipu-ai-create-agent-and-converse
  url: https://artifacts.apis.io/zhipu-ai/skills/zhipu-ai-create-agent-and-converse.md
slug: zhipu-ai
tags:
- Artificial Intelligence
- LLM
- Inference
- GLM
- ChatGLM
- Multi-Modal
- Foundation Models
website: https://www.zhipuai.cn/
---
