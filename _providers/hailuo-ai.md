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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: MiniMax AI Agentic Access
  operation_count: 6
  slug: hailuo-ai-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.minimax.io/v1
  baseurl_source: declared
  description: OpenAI-compatible LLM chat completions.
  name: Hailuo AI / MiniMax Chat Completions API
  slug: hailuo-ai-chat-completions-api
- baseURL: https://api.minimax.io/v1
  baseurl_source: declared
  description: Retrieve generated assets by file_id.
  name: Hailuo AI / MiniMax Files API
  slug: hailuo-ai-files-api
- baseURL: https://api.minimax.io/v1
  baseurl_source: declared
  description: Vocal music generation from prompt and lyrics.
  name: Hailuo AI / MiniMax Music Generation API
  slug: hailuo-ai-music-generation-api
- baseURL: https://api.minimax.io/v1
  baseurl_source: declared
  description: Speech synthesis (T2A v2).
  name: Hailuo AI / MiniMax Text to Speech API
  slug: hailuo-ai-text-to-speech-api
- baseURL: https://api.minimax.io/v1
  baseurl_source: declared
  description: Asynchronous AI video generation with the Hailuo models.
  name: Hailuo AI / MiniMax Video Generation API
  slug: hailuo-ai-video-generation-api
artifact_total: 33
asyncapis:
- description: 'MiniMax publishes a documented real-time text-to-speech WebSocket API. A client opens a WebSocket connection to wss://api.minimax.io/ws/v1/t2a_v2 (US West: wss://api-uw.minimax.io/ws/v1/t2a_v2), authe'
  name: MiniMax Text-to-Speech (T2A) WebSocket API
  slug: hailuo-ai-asyncapi
collections:
- collection_type: open
  name: Hailuo AI / MiniMax Chat Completions API
  slug: open-hailuo-ai-chat-completions-api
- collection_type: open
  name: Hailuo AI / MiniMax Chat Completions Files API
  slug: open-hailuo-ai-files-api
- collection_type: open
  name: Hailuo AI / MiniMax Chat Completions Music Generation API
  slug: open-hailuo-ai-music-generation-api
- collection_type: open
  name: Hailuo AI / MiniMax Chat Completions Text to Speech API
  slug: open-hailuo-ai-text-to-speech-api
- collection_type: open
  name: Hailuo AI / MiniMax Chat Completions Video Generation API
  slug: open-hailuo-ai-video-generation-api
- collection_type: open
  name: Hailuo AI / MiniMax API
  slug: open-hailuo-ai
common:
- group: design
  href: https://artifacts.apis.io/hailuo-ai/rules/hailuo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/hailuo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/hailuo-ai/rules/hailuo-ai-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/hailuo-ai-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/hailuo-ai/json-ld/hailuo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hailuo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/hailuo-ai/vocabulary/hailuo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hailuo-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hailuo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hailuo-ai/data-model/hailuo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hailuo-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hailuo-ai/changelog/hailuo-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hailuo-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/hailuo-ai/errors/hailuo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hailuo-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hailuo-ai/conformance/hailuo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hailuo-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/hailuo-ai/hosts/hailuo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hailuo-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/hailuo-ai/integrations/hailuo-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hailuo-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hailuo-ai/vendors/hailuo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hailuo-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://platform.minimax.io/protocol/terms-of-service
- group: start
  title: ''
  type: Sandbox
  url: https://platform.minimax.io/console/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://platform.minimax.io/protocol/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.minimax.io/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MiniMax-AI
- group: operate
  title: ''
  type: ChangeLog
  url: https://code.minimax.io/docs/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://platform.minimax.io/docs/api-reference/errorcode
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.minimax.io/docs/guides/quickstart-sdk
- group: auth
  href: https://artifacts.apis.io/hailuo-ai/security/hailuo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hailuo-ai-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://platform.minimax.io/docs/pricing/overview
- group: agent
  href: https://artifacts.apis.io/hailuo-ai/agentic-access/hailuo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hailuo-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hailuo-ai/authentication/hailuo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hailuo-ai-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/minimax-ai
- group: company
  title: ''
  type: Website
  url: https://www.minimax.io/
- group: docs
  title: ''
  type: Documentation
  url: https://platform.minimax.io/docs
- group: commercial
  href: https://artifacts.apis.io/hailuo-ai/plans/hailuo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hailuo-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hailuo-ai/rate-limits/hailuo-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hailuo-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hailuo-ai/finops/hailuo-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/hailuo-ai-finops.yml
- group: start
  title: ''
  type: SignUp
  url: https://platform.minimax.io/login
- group: company
  title: ''
  type: Blog
  url: https://www.minimax.io/news
created: '2026-07-11'
description: Hailuo AI is MiniMax's generative video and audio platform. MiniMax is a Singapore- and China-based foundation-model company whose developer platform (platform.minimax.io / api.minimax.io, and intl.minimaxi.com for international users) exposes documented HTTP APIs for AI video generation (the Hailuo text-to-video and image-to-video models - MiniMax-Hailuo-2.3, MiniMax-Hailuo-02, Video-01, T2V-01, I2V-01, S2V-01), large language model chat completions (the MiniMax / abab family), text-to-speech (T2A) over both HTTP and a real-time WebSocket, music generation, and voice cloning. Video generation follows an asynchronous create-task-then-poll pattern; all APIs authenticate with a Bearer API key.
finops:
- has_sources: true
  method: generated
  name: MiniMax AI Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: hailuo-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hailuo-ai.png
json_schemas:
- name: ChatCompletionRequest
  property_count: 6
  slug: hailuo-ai-chat-completion-request
- name: ChatCompletionResponse
  property_count: 7
  slug: hailuo-ai-chat-completion-response
- name: FileRetrieveResponse
  property_count: 2
  slug: hailuo-ai-file-retrieve-response
- name: MusicGenerationRequest
  property_count: 4
  slug: hailuo-ai-music-generation-request
- name: MusicGenerationResponse
  property_count: 2
  slug: hailuo-ai-music-generation-response
- name: T2ARequest
  property_count: 5
  slug: hailuo-ai-t2-arequest
- name: T2AResponse
  property_count: 3
  slug: hailuo-ai-t2-aresponse
- name: VideoGenerationCreateResponse
  property_count: 2
  slug: hailuo-ai-video-generation-create-response
- name: VideoGenerationQueryResponse
  property_count: 4
  slug: hailuo-ai-video-generation-query-response
- name: VideoGenerationRequest
  property_count: 8
  slug: hailuo-ai-video-generation-request
jsonld:
- class_count: 11
  name: Hailuo Ai Context
  property_count: 31
  slug: hailuo-ai-context
layout: provider
modified: '2026-07-11'
name: MiniMax AI
nav: Providers
network: true
overview: 'MiniMax AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Hailuo AI / MiniMax Chat Completions API, Hailuo AI / MiniMax Files API, Hailuo AI / MiniMax Music Generation API, and 2 more. Tagged areas include Video Generation, AI Video, Generative AI, Image-to-Video, and Text-to-Speech.


  The MiniMax AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  MiniMax AI''s developer surface includes changelog, sandbox, API reference, getting-started guide, pricing, authentication, documentation, and 25 more developer resources.'
plans:
- name: MiniMax AI Plans Pricing
  plan_count: 25
  slug: hailuo-ai-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: MiniMax AI Rate Limits
  slug: hailuo-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: MiniMax AI — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: hailuo-ai-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: MiniMax AI API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: hailuo-ai-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.16
  coverage:
    artifact_dirs: 30
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 56.3
    discoverability: 67.9
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hailuo-ai/hailuo-ai-2026-07-25T220530.png
security:
- kind: authentication
  name: MiniMax AI Authentication
  slug: hailuo-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MiniMax AI Domain Security
  slug: hailuo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 2
skills:
- name: chat-completion
  slug: hailuo-ai-chat-completion
  url: https://artifacts.apis.io/hailuo-ai/skills/hailuo-ai-chat-completion.md
- name: hailuo-ai-video-generation
  slug: hailuo-ai-video-generation
  url: https://artifacts.apis.io/hailuo-ai/skills/hailuo-ai-video-generation.md
slug: hailuo-ai
tags:
- Video Generation
- AI Video
- Generative AI
- Image-to-Video
- Text-to-Speech
- LLM
- Foundation Models
- Real-Time
website: https://www.minimax.io/
---
