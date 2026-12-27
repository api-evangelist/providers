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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.chinaapi.ai
  baseurl_source: declared
  description: OpenAI-compatible gateway API (base https://api.chinaapi.ai/v1, Bearer key) for Chinese LLM, image, video and audio models (chat completions, audio speech/transcriptions, async video generations) plus
  name: ChinaAPI API
  slug: chinaapi-ai-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/chinaapi-ai/capabilities/chinaapi-ai-capability-edges.yml
  title: ChinaAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/chinaapi-ai-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/chinaapi-ai/rate-limits/chinaapi-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chinaapi-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chinaapi-ai/plans/chinaapi-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chinaapi-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chinaapi-ai/rules/chinaapi-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/chinaapi-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/chinaapi-ai/json-ld/chinaapi-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chinaapi-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/chinaapi-ai/vocabulary/chinaapi-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chinaapi-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chinaapi-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chinaapi-ai/data-model/chinaapi-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chinaapi-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/chinaapi-ai/conventions/chinaapi-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chinaapi-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/chinaapi-ai/conventions/chinaapi-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chinaapi-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chinaapi-ai/authentication/chinaapi-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chinaapi-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/chinaapi-ai/lifecycle/chinaapi-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chinaapi-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chinaapi-ai/errors/chinaapi-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/chinaapi-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/chinaapi-ai/conformance/chinaapi-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chinaapi-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/chinaapi-ai/overlays/chinaapi-ai-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chinaapi-ai-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chinaapi-ai/llms/chinaapi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chinaapi-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/chinaapi-ai/mcp/chinaapi-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/chinaapi-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chinaapi-ai/mcp/chinaapi-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chinaapi-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/chinaapi-ai/hosts/chinaapi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chinaapi-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/chinaapi-ai/integrations/chinaapi-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chinaapi-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chinaapi-ai/vendors/chinaapi-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chinaapi-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/chinaapi-ai/security/chinaapi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chinaapi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chinaapi.ai/
- group: start
  title: ''
  type: Portal
  url: https://dash.chinaapi.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://chinaapi.ai/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://chinaapi.ai/for-ai-agents/
- group: commercial
  title: ''
  type: Pricing
  url: https://chinaapi.ai/data/model-pricing/
- group: commercial
  title: ''
  type: Pricing
  url: https://dash.chinaapi.ai/pricing?lang=en
- group: start
  title: ''
  type: SignUp
  url: https://dash.chinaapi.ai/register?lang=en
- group: operate
  title: ''
  type: Support
  url: https://chinaapi.ai/request-access/
- group: operate
  title: ''
  type: FAQ
  url: https://chinaapi.ai/faq/
- group: company
  title: ''
  type: Blog
  url: https://chinaapi.ai/insights/
- group: operate
  title: ''
  type: ChangeLog
  url: https://chinaapi.ai/model-updates/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://chinaapi.ai/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chinaapi.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chinaapi.ai/privacy/
- group: other
  title: ''
  type: RefundPolicy
  url: https://chinaapi.ai/refund-policy/
- group: other
  title: ''
  type: Telegram
  url: https://t.me/chinaapiai
- group: commercial
  href: https://artifacts.apis.io/chinaapi-ai/terms/chinaapi-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chinaapi-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chinaapi-ai/privacy/chinaapi-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chinaapi-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chinaapi-ai/eligibility/chinaapi-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chinaapi-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chinaapi-ai/ai-preferences/chinaapi-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chinaapi-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chinaapi-ai/data-license/chinaapi-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chinaapi-ai-data-license.yml
created: '2026-11-03'
description: ChinaAPI (chinaapi.ai), operated by ApexNodes (Hong Kong) Limited, is an independent, self-serve API gateway for international developers and teams using Chinese LLM, image, video, and audio models. One OpenAI-compatible API key gives access to model families such as GLM, Qwen, DeepSeek, Kimi, MiniMax, Wan, Seedance, Hailuo and Kling, with USD billing, a $2 trial credit, and no mainland-China phone or entity required. It also publishes a model pricing dataset, integration guides, a beta Social Data API, and an anonymous read-only MCP catalog at https://api.chinaapi.ai/mcp.
image: https://chinaapi.ai/assets/og/home.png
json_schemas:
- name: GetV1SocialRedditCommentsResponse
  property_count: 3
  slug: chinaapi-ai-get-v1-social-reddit-comments-response
- name: GetV1SocialRedditPostResponse
  property_count: 3
  slug: chinaapi-ai-get-v1-social-reddit-post-response
- name: GetV1SocialRedditSearchResponse
  property_count: 3
  slug: chinaapi-ai-get-v1-social-reddit-search-response
- name: PostV1AudioSpeechRequest
  property_count: 4
  slug: chinaapi-ai-post-v1-audio-speech-request
- name: PostV1ChatCompletionsRequest
  property_count: 3
  slug: chinaapi-ai-post-v1-chat-completions-request
- name: PostV1VideoGenerationsRequest
  property_count: 4
  slug: chinaapi-ai-post-v1-video-generations-request
- name: ChinaAPI Workflow v1
  property_count: 19
  slug: chinaapi-ai-workflow-v1
jsonld:
- class_count: 32
  name: Chinaapi Ai Context
  property_count: 14
  slug: chinaapi-ai-context
layout: provider
mcp_servers:
- description: Read-only ChinaAPI model catalogue, price snapshot, cost estimates and request recipes.
  name: ChinaAPI MCP Server
  slug: chinaapi
modified: '2026-11-03'
name: ChinaAPI
nav: Providers
network: true
overview: 'ChinaAPI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LLM, API Gateway, and OpenAI-Compatible.


  The ChinaAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ChinaAPI''s developer surface includes authentication, developer portal, documentation, getting-started guide, pricing, signup flow, support, and 36 more developer resources.'
plans:
- name: ChinaAPI Plans Pricing
  plan_count: 3
  slug: chinaapi-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: ChinaAPI Rate Limits
  slug: chinaapi-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: ChinaAPI API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: chinaapi-ai-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 17.9
      score: 17.4
      weight: 0.15
    base: 47.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.36
  coverage:
    artifact_dirs: 35
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chinaapi-ai/chinaapi-ai-2026-12-08T195933.png
security:
- kind: authentication
  name: ChinaAPI Authentication
  slug: chinaapi-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ChinaAPI Domain Security
  slug: chinaapi-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: chinaapi-ai-chat-completion
  slug: chinaapi-ai-chat-completion
  url: https://artifacts.apis.io/chinaapi-ai/skills/chinaapi-ai-chat-completion.md
- name: chinaapi-ai-douyin-comment-research
  slug: chinaapi-ai-douyin-comment-research
  url: https://artifacts.apis.io/chinaapi-ai/skills/chinaapi-ai-douyin-comment-research.md
- name: chinaapi-ai-generate-video
  slug: chinaapi-ai-generate-video
  url: https://artifacts.apis.io/chinaapi-ai/skills/chinaapi-ai-generate-video.md
- name: chinaapi-ai-speech-audio
  slug: chinaapi-ai-speech-audio
  url: https://artifacts.apis.io/chinaapi-ai/skills/chinaapi-ai-speech-audio.md
slug: chinaapi-ai
tags:
- Company
- Artificial Intelligence
- LLM
- API Gateway
- OpenAI-Compatible
- Video Generation
- Image Generation
- Speech
- MCP
- China
website: https://chinaapi.ai/
---
