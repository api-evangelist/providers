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
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: full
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
  score: 34.9
  scored_at: '2026-12-26'
api_count: 12
apis:
- description: OpenAI-compatible chat completions for the Step model family (e.g. step-3.7-flash, step-3.5-flash, stepaudio-2.5-chat), with multimodal image/video/audio message parts, tool calling, JSON mode, stream
  name: StepFun Chat Completions API
  slug: chat-completions-api
- description: Anthropic Messages API-compatible endpoint (POST /v1/messages) that lets the Anthropic SDK and Claude-style JSON structures run against Step models by pointing base_url at https://api.stepfun.com.
  name: StepFun Messages API
  slug: messages-api
- description: OpenAI Responses API-style endpoint for generating model responses on the StepFun open platform.
  name: StepFun Responses API
  slug: responses-api
- description: List available Step models, retrieve a single model, and inspect the model object.
  name: StepFun Models API
  slug: models-api
- description: Speech synthesis (TTS), voice cloning with preview, official voice catalog, audio transcription, and file-based / streaming speech recognition (ASR) across the StepAudio 2.5 and step-tts model familie
  name: StepFun Audio API
  slug: audio-api
- baseURL: https://api.stepfun.com
  baseurl_source: declared
  description: Bidirectional realtime voice over WebSocket (wss://api.stepfun.com/v1/realtime) with OpenAI Realtime-style session, conversation, and response events, plus a streaming TTS channel at /v1/realtime/audi
  name: StepFun Realtime API
  slug: realtime-api
- description: Image generation, image editing, and image-to-image endpoints for the step-2x-large and step-image-edit-2 models.
  name: StepFun Images API
  slug: images-api
- description: Upload, list, retrieve, delete files and fetch file content for use with Step models and knowledge bases.
  name: StepFun Files API
  slug: files-api
- description: Knowledge-base (vector store) management — create/list/retrieve/delete stores and attach or remove files for retrieval-augmented generation.
  name: StepFun Vector Stores API
  slug: vector-stores-api
- description: Web search and text-to-image search endpoints (POST /v1/search) billed per call as value-added capabilities.
  name: StepFun Web Search API
  slug: web-search-api
- description: Pre-count prompt tokens for a model request (POST /v1/token/count) to estimate usage and cost.
  name: StepFun Token Count API
  slug: token-count-api
- description: Retrieve account information including balances (GET /v1/accounts).
  name: StepFun Accounts API
  slug: accounts-api
artifact_total: 19
asyncapis:
- description: 'StepFun''s realtime event surface: a bidirectional realtime voice channel at wss://api.stepfun.com/v1/realtime (OpenAI Realtime-style session / conversation / response events, models stepaudio-2.5-real'
  name: StepFun Realtime Voice & Streaming TTS WebSocket API
  slug: stepfun-realtime-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/stepfun/plans/stepfun-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stepfun-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.stepfun.com/blog/
- group: auth
  href: https://artifacts.apis.io/stepfun/security/stepfun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stepfun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stepfun.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.stepfun.com
- group: docs
  title: ''
  type: Documentation
  url: https://platform.stepfun.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://platform.stepfun.com/docs/zh/api-reference/chat/chat-completion-create
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.stepfun.com/docs/zh/quickstart/overview
- group: operate
  title: ''
  type: Support
  url: https://platform.stepfun.com/docs/zh/guides/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stepfun-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://platform.stepfun.com/docs/zh/guides/pricing/details
- group: start
  title: ''
  type: SignUp
  url: https://platform.stepfun.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://platform.stepfun.com/docs/zh/agreement/userservice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://platform.stepfun.com/docs/zh/agreement/userprivacy
- group: agent
  href: https://artifacts.apis.io/stepfun/llms/stepfun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stepfun-llms.txt
- group: agent
  href: https://artifacts.apis.io/stepfun/well-known/stepfun-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stepfun-well-known.yml
- group: agent
  href: https://artifacts.apis.io/stepfun/mcp/stepfun-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stepfun-mcp.yml
- group: design
  href: https://artifacts.apis.io/stepfun/errors/stepfun-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/stepfun-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/stepfun/rate-limits/stepfun-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stepfun-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/stepfun/conventions/stepfun-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stepfun-conventions.yml
- group: auth
  href: https://artifacts.apis.io/stepfun/authentication/stepfun-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stepfun-authentication.yml
- group: design
  href: https://artifacts.apis.io/stepfun/conformance/stepfun-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stepfun-conformance.yml
- group: design
  href: https://artifacts.apis.io/stepfun/lifecycle/stepfun-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stepfun-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://platform.stepfun.com/docs/zh/guides/model-migration
- group: build
  href: https://artifacts.apis.io/stepfun/packages/stepfun-packages.yml
  title: ''
  type: Packages
  url: packages/stepfun-packages.yml
- group: build
  href: https://artifacts.apis.io/stepfun/packages/stepfun-packages.yml
  title: ''
  type: SDKs
  url: packages/stepfun-packages.yml
- group: docs
  href: https://artifacts.apis.io/stepfun/asyncapi/stepfun-realtime-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/stepfun-realtime-asyncapi.yml
- group: commercial
  href: https://artifacts.apis.io/stepfun/terms/stepfun-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stepfun-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stepfun/privacy/stepfun-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stepfun-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stepfun/eligibility/stepfun-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stepfun-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stepfun/ai-preferences/stepfun-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stepfun-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stepfun/data-license/stepfun-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stepfun-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stepfun-ai/StepAudio-Skills
created: '2026-07-17'
description: StepFun (阶跃星辰) is a Shanghai-based AI foundation-model company whose open platform serves the Step model family — multimodal reasoning (step-3.7-flash), fast language reasoning (step-3.5-flash), vision, image generation and editing (step-2x-large, step-image-edit-2), and a deep audio stack spanning TTS, voice cloning, ASR, and end-to-end realtime voice (StepAudio 2.5) — via an OpenAI-compatible REST API at api.stepfun.com, an Anthropic-compatible Messages API, WebSocket realtime channels, and a hosted StepSearch MCP server for agent clients.
finops:
- has_sources: true
  method: derived
  name: StepFun Finops
  primary_unit: 1m tokens
  service_category: ''
  slug: stepfun-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stepfun.png
layout: provider
mcp_servers:
- description: StepFun operates an official hosted remote MCP server, StepSearch — a search service built on the Model Context Protocol that gives Claude Code, Cline, OpenCode, Goose, and other MCP-compatible client
  name: StepFun MCP Server
  slug: stepsearch
modified: '2026-10-06'
name: StepFun
nav: Providers
network: true
overview: 'StepFun is listed with 12 APIs on the [APIs.io](https://apis.io/) network, including Realtime API, and 11 more. Tagged areas include Artificial Intelligence, LLM, Multi-Modal, Chat Completions, and Audio.


  The StepFun catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  StepFun''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 26 more developer resources.'
plans:
- name: StepFun Plans Pricing
  plan_count: 29
  slug: stepfun-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 18
  name: StepFun Rate Limits
  slug: stepfun-rate-limits
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    base: 55.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.84
  coverage:
    artifact_dirs: 28
    catalog_earned: 67.0
    catalog_earned_first_party: 24.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 39.6
    developer_ergonomics: 69.1
    discoverability: 80.0
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 55.8
  provenance:
    conformance: first-party
    mcp: first-party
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stepfun/stepfun-2026-08-17T082149.png
security:
- kind: authentication
  name: StepFun Authentication
  slug: stepfun-authentication
  summary_line: http-bearer-api-key · 1 scheme
- kind: domain-security
  name: StepFun Domain Security
  slug: stepfun-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: stepfun
tags:
- Artificial Intelligence
- LLM
- Multi-Modal
- Chat Completions
- Audio
- Speech
- Text-to-Speech
- Speech Recognition
- Image
- Real-Time
- Vector Stores
- China
website: https://www.stepfun.com
---
