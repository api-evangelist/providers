---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    cli: full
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 350
  human_in_the_loop: 1
  name: Modellix Agentic Access
  operation_count: 363
  slug: modellix-ai-agentic-access
  summary_line: 363 operations · 350 acting · 1 human-in-the-loop
api_count: 73
apis:
- description: WebSocket passthrough for real-time voice, vision, transcription and translation models (Gemini Live, GPT Realtime) at wss://api.modellix.ai/api/v1/live/{provider}/{model_id}, authenticated with a Bea
  name: Modellix Live API
  slug: live-api
- baseURL: https://llm.modellix.ai/v1
  baseurl_source: declared
  description: OpenAI-compatible Chat Completions
  name: Modellix Chat Completions API
  slug: modellix-ai-chat-completions-api
- baseURL: https://embedding.modellix.ai
  baseurl_source: declared
  description: Generate dense vector embeddings for text and multimodal inputs
  name: Modellix Embeddings API
  slug: modellix-ai-embeddings-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The GPT Image API from Modellix, for gpt image.
  name: Modellix GPT Image API
  slug: modellix-ai-gpt-image-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The GPT Image Edit API from Modellix, for gpt image edit.
  name: Modellix GPT Image Edit API
  slug: modellix-ai-gpt-image-edit-api
- baseURL: https://llm.modellix.ai/v1
  baseurl_source: declared
  description: Anthropic-compatible Messages
  name: Modellix Messages API
  slug: modellix-ai-messages-api
- baseURL: https://api.modellix.ai/
  baseurl_source: declared
  description: List available decision models, modalities, and pricing
  name: Modellix Models API
  slug: modellix-ai-models-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Openai API from Modellix, for openai.
  name: Modellix Openai API
  slug: modellix-ai-openai-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Qwen Image API from Modellix, for qwen image.
  name: Modellix Qwen Image API
  slug: modellix-ai-qwen-image-api
- baseURL: https://rerank.modellix.ai
  baseurl_source: declared
  description: Rerank candidate documents against a search query
  name: Modellix Rerank API
  slug: modellix-ai-rerank-api
- baseURL: https://llm.modellix.ai/v1
  baseurl_source: declared
  description: OpenAI-compatible Responses
  name: Modellix Responses API
  slug: modellix-ai-responses-api
- baseURL: https://decision.modellix.ai
  baseurl_source: declared
  description: Evaluate structured questions against a state
  name: Modellix System One API
  slug: modellix-ai-system-one-api
- baseURL: https://api.modellix.ai/
  baseurl_source: declared
  description: The Tasks API from Modellix, for tasks.
  name: Modellix Tasks API
  slug: modellix-ai-tasks-api
- baseURL: https://api.modellix.ai/
  baseurl_source: declared
  description: The Team API from Modellix, for team.
  name: Modellix Team API
  slug: modellix-ai-team-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Wan 2.2 API from Modellix, for wan 2.2.
  name: Modellix Wan 2.2 API
  slug: modellix-ai-wan-2-2-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Wan 2.5 API from Modellix, for wan 2.5.
  name: Modellix Wan 2.5 API
  slug: modellix-ai-wan-2-5-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Wan 2.6 API from Modellix, for wan 2.6.
  name: Modellix Wan 2.6 API
  slug: modellix-ai-wan-2-6-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Wanx 2.1 API from Modellix, for wanx 2.1.
  name: Modellix Wanx 2.1 API
  slug: modellix-ai-wanx-2-1-api
- baseURL: https://tool.modellix.ai
  baseurl_source: declared
  description: The Web Fetch API from Modellix, for web fetch.
  name: Modellix Web Fetch API
  slug: modellix-ai-web-fetch-api
- baseURL: https://tool.modellix.ai
  baseurl_source: declared
  description: The Web Search API from Modellix, for web search.
  name: Modellix Web Search API
  slug: modellix-ai-web-search-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Z-Image API from Modellix, for z-image.
  name: Modellix Z Image API
  slug: modellix-ai-z-image-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Alibaba API from Modellix, for alibaba.
  name: Modellix Alibaba API
  slug: modellix-ai-alibaba-api
- baseURL: https://api.modellix.ai/
  baseurl_source: declared
  description: The API Key API from Modellix, for api key.
  name: Modellix API Key API
  slug: modellix-ai-api-key-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Bytedance API from Modellix, for bytedance.
  name: Modellix Bytedance API
  slug: modellix-ai-bytedance-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Google API from Modellix, for google.
  name: Modellix Google API
  slug: modellix-ai-google-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Kling API from Modellix, for kling.
  name: Modellix Kling API
  slug: modellix-ai-kling-api
- baseURL: https://api.modellix.ai/
  baseurl_source: declared
  description: List team request logs
  name: Modellix Logs API
  slug: modellix-ai-logs-api
- baseURL: https://api.modellix.ai/
  baseurl_source: declared
  description: The Media API from Modellix, for media.
  name: Modellix Media API
  slug: modellix-ai-media-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Microsoft API from Modellix, for microsoft.
  name: Modellix Microsoft API
  slug: modellix-ai-microsoft-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Minimax API from Modellix, for minimax.
  name: Modellix Minimax API
  slug: modellix-ai-minimax-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Pixverse API from Modellix, for pixverse.
  name: Modellix Pixverse API
  slug: modellix-ai-pixverse-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Reve API from Modellix, for reve.
  name: Modellix Reve API
  slug: modellix-ai-reve-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Sand Ai API from Modellix, for sand ai.
  name: Modellix Sand Ai API
  slug: modellix-ai-sand-ai-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Skywork API from Modellix, for skywork.
  name: Modellix Skywork API
  slug: modellix-ai-skywork-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Vidu API from Modellix, for vidu.
  name: Modellix Vidu API
  slug: modellix-ai-vidu-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Wan 2.7 API from Modellix, for wan 2.7.
  name: Modellix Wan 2.7 API
  slug: modellix-ai-wan-2-7-api
- baseURL: https://api.modellix.ai/api/v1
  baseurl_source: declared
  description: The Xai API from Modellix, for xai.
  name: Modellix Xai API
  slug: modellix-ai-xai-api
artifact_total: 84
common:
- group: agent
  href: https://artifacts.apis.io/modellix-ai/agentic-access/modellix-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/modellix-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/modellix-ai/rate-limits/modellix-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/modellix-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/modellix-ai/plans/modellix-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/modellix-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/modellix-ai/rules/modellix-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/modellix-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/modellix-ai/json-ld/modellix-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/modellix-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/modellix-ai/vocabulary/modellix-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/modellix-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/modellix-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/modellix-ai/data-model/modellix-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modellix-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/modellix-ai/cli/modellix-ai-cli.yml
  title: ''
  type: CLI
  url: cli/modellix-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/modellix-ai/changelog/modellix-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/modellix-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/modellix-ai/conventions/modellix-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/modellix-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/modellix-ai/lifecycle/modellix-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/modellix-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/modellix-ai/errors/modellix-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/modellix-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/modellix-ai/conformance/modellix-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modellix-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/modellix-ai/overlays/modellix-ai-alibaba-i2i-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/modellix-ai-alibaba-i2i-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/modellix-ai/llms/modellix-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modellix-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/modellix-ai/a2a/modellix-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/modellix-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/modellix-ai/mcp/modellix-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/modellix-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/modellix-ai/well-known/modellix-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modellix-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/modellix-ai/hosts/modellix-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/modellix-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/modellix-ai/integrations/modellix-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/modellix-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/modellix-ai/vendors/modellix-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/modellix-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/modellix-ai/packages/modellix-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/modellix-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/modellix-ai/packages/modellix-ai-packages.yml
  title: ''
  type: Packages
  url: packages/modellix-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/modellix-ai/authentication/modellix-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modellix-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/modellix-ai/security/modellix-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modellix-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.modellix.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.modellix.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.modellix.ai/get-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.modellix.ai/media-model-api/overview
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.modellix.ai/changelog/new-models
- group: commercial
  title: ''
  type: Pricing
  url: https://www.modellix.ai/pricing
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.modellix.ai/get-started/entitlements
- group: company
  title: ''
  type: Blog
  url: https://www.modellix.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Modellix
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.modellix.ai/service-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.modellix.ai/privacy
- group: company
  title: ''
  type: About
  url: https://www.modellix.ai/about
- group: operate
  title: ''
  type: Contact
  url: https://www.modellix.ai/contact
- group: start
  title: ''
  type: Console
  url: https://www.modellix.ai/console/
- group: build
  title: ''
  type: CLI
  url: https://docs.modellix.ai/ways-to-use/cli
- group: agent
  title: ''
  type: MCPServer
  url: https://docs.modellix.ai/ways-to-use/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.modellix.ai/llms.txt
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/N2FbcB2cZT
- group: other
  title: ''
  type: X
  url: https://x.com/ModellixAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/modellix-ai/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ModellixAI
created: '2026-12-24'
description: Modellix is an AI media generation platform offering one API and one API key for image, video, speech and audio generation, plus LLM, embedding, rerank and web tools, routing to upstream models such as Kling, Veo, Seedance, Nano Banana, Qwen, Hailuo and Grok Imagine. Developers authenticate with a Bearer API key, submit asynchronous generation tasks to api.modellix.ai, poll task results and manage media files, or use the Modellix CLI, agent skill, agent plugin and hosted MCP servers (Media Generation and Docs Search). Billing is pay-as-you-go. The site is operated by METAVERSE CLOUD PTE. LTD., and Modellix describes itself as a NASDAQ-listed AI company.
image: https://img.srcgptbots.com/modellix/official/common/logo/20260324/logo-site-modellix-full-big-colored@2x.png
json_schemas:
- name: ActiveModelsResponse
  property_count: 1
  slug: modellix-ai-active-models-response
- name: AsyncTaskResponse
  property_count: 3
  slug: modellix-ai-async-task-response
- name: ChatCompletionRequest
  property_count: 9
  slug: modellix-ai-chat-completion-request
- name: ChatCompletionResponse
  property_count: 6
  slug: modellix-ai-chat-completion-response
- name: CreateEmbeddingRequest
  property_count: 6
  slug: modellix-ai-create-embedding-request
- name: CreateEmbeddingResponse
  property_count: 4
  slug: modellix-ai-create-embedding-response
- name: DecisionModelListResponse
  property_count: 2
  slug: modellix-ai-decision-model-list-response
- name: DeleteMediaFileResponse
  property_count: 3
  slug: modellix-ai-delete-media-file-response
- name: EmbeddingModelListResponse
  property_count: 2
  slug: modellix-ai-embedding-model-list-response
- name: JinaRerankResponse
  property_count: 3
  slug: modellix-ai-jina-rerank-response
- name: ListMediaFilesResponse
  property_count: 3
  slug: modellix-ai-list-media-files-response
- name: MediaModelApiSchema
  property_count: 2
  slug: modellix-ai-media-model-api-schema
- name: MediaRequestLogsResponse
  property_count: 4
  slug: modellix-ai-media-request-logs-response
- name: MessagesRequest
  property_count: 7
  slug: modellix-ai-messages-request
- name: MessagesResponse
  property_count: 7
  slug: modellix-ai-messages-response
- name: QwenImageEditPlusRequest
  property_count: 7
  slug: modellix-ai-qwen-image-edit-plus-request
- name: QwenImage30ProEditRequest
  property_count: 8
  slug: modellix-ai-qwen-image30-pro-edit-request
- name: RegisterProviderAssetRequest
  property_count: 3
  slug: modellix-ai-register-provider-asset-request
- name: RegisterProviderAssetResponse
  property_count: 3
  slug: modellix-ai-register-provider-asset-response
- name: RerankModelListResponse
  property_count: 2
  slug: modellix-ai-rerank-model-list-response
- name: RerankRequest
  property_count: 8
  slug: modellix-ai-rerank-request
- name: RerankResponse
  property_count: 3
  slug: modellix-ai-rerank-response
- name: ResponsesRequest
  property_count: 7
  slug: modellix-ai-responses-request
- name: ResponsesResponse
  property_count: 6
  slug: modellix-ai-responses-response
- name: SystemOneRequest
  property_count: 4
  slug: modellix-ai-system-one-request
- name: SystemOneResponse
  property_count: 4
  slug: modellix-ai-system-one-response
- name: TaskQueryResponse
  property_count: 3
  slug: modellix-ai-task-query-response
- name: TeamBalanceResponse
  property_count: 3
  slug: modellix-ai-team-balance-response
- name: UploadMediaResponse
  property_count: 3
  slug: modellix-ai-upload-media-response
- name: Wan27ImageEditRequest
  property_count: 6
  slug: modellix-ai-wan27-image-edit-request
- name: WebFetchRequest
  property_count: 1
  slug: modellix-ai-web-fetch-request
- name: WebFetchResponse
  property_count: 4
  slug: modellix-ai-web-fetch-response
- name: WebSearchRequest
  property_count: 11
  slug: modellix-ai-web-search-request
- name: WebSearchResponse
  property_count: 7
  slug: modellix-ai-web-search-response
jsonld:
- class_count: 120
  name: Modellix Ai Context
  property_count: 142
  slug: modellix-ai-context
layout: provider
mcp_servers:
- description: ''
  name: Modellix MCP Server
  slug: mcp
modified: '2026-12-24'
name: Modellix
nav: Providers
network: true
overview: 'Modellix publishes 73 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Chat Completions API, Embeddings API, GPT Image API, and 34 more. Tagged areas include Company, Artificial Intelligence, Generative AI, Image Generation, and Video Generation.


  The Modellix catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Modellix''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, pricing, and 40 more developer resources.'
plans:
- name: Modellix Plans Pricing
  plan_count: 5
  slug: modellix-ai-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 12
  name: Modellix Rate Limits
  slug: modellix-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Modellix API Rules
  rule_count: 69
  severity_counts:
    error: 42
    hint: 0
    info: 6
    warn: 21
  slug: modellix-ai-rules
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 17.9
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.41
  coverage:
    artifact_dirs: 30
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 75.6
    developer_ergonomics: 71.5
    discoverability: 80.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 36
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Modellix Authentication
  slug: modellix-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Modellix Domain Security
  slug: modellix-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: modellix-ai-generate-media
  slug: modellix-ai-generate-media
  url: https://artifacts.apis.io/modellix-ai/skills/modellix-ai-generate-media.md
- name: modellix-ai-manage-media-files
  slug: modellix-ai-manage-media-files
  url: https://artifacts.apis.io/modellix-ai/skills/modellix-ai-manage-media-files.md
- name: modellix-ai-semantic-retrieval
  slug: modellix-ai-semantic-retrieval
  url: https://artifacts.apis.io/modellix-ai/skills/modellix-ai-semantic-retrieval.md
- name: modellix-ai-structured-decision
  slug: modellix-ai-structured-decision
  url: https://artifacts.apis.io/modellix-ai/skills/modellix-ai-structured-decision.md
- name: modellix-ai-web-research
  slug: modellix-ai-web-research
  url: https://artifacts.apis.io/modellix-ai/skills/modellix-ai-web-research.md
slug: modellix-ai
tags:
- Company
- Artificial Intelligence
- Generative AI
- Image Generation
- Video Generation
- Speech
- Text-to-Speech
- Media
- LLM
- MCP
website: https://www.modellix.ai/
---
