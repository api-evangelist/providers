---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 121
  human_in_the_loop: 1
  name: Krea Agentic Access
  operation_count: 132
  slug: krea-ai-agentic-access
  summary_line: 132 operations · 121 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.krea.ai
  baseurl_source: declared
  description: Asset management endpoints for uploading and managing images, videos, audio files, and 3D models
  name: Krea Assets API
  slug: krea-ai-assets-api
- baseURL: https://api.krea.ai
  baseurl_source: declared
  description: Core API operations including job management and billing information
  name: Krea General API
  slug: krea-ai-general-api
- baseURL: https://api.krea.ai
  baseurl_source: declared
  description: Image generation endpoints
  name: Krea Image API
  slug: krea-ai-image-api
- baseURL: https://api.krea.ai
  baseurl_source: declared
  description: Image enhance endpoints
  name: Krea Image Enhance API
  slug: krea-ai-image-enhance-api
- baseURL: https://api.krea.ai
  baseurl_source: declared
  description: Executing custom node apps built in our nodes tool
  name: Krea Node Apps API
  slug: krea-ai-node-apps-api
- baseURL: https://api.krea.ai
  baseurl_source: declared
  description: Style (LoRA) generation and management endpoints
  name: Krea Styles API
  slug: krea-ai-styles-api
- baseURL: https://api.krea.ai
  baseurl_source: declared
  description: Video generation endpoints
  name: Krea Video API
  slug: krea-ai-video-api
- baseURL: https://api.krea.ai
  baseurl_source: declared
  description: Speech and audio generation endpoints
  name: Krea Audio API
  slug: krea-ai-audio-api
- baseURL: https://api.krea.ai
  baseurl_source: declared
  description: Krea-owned generation models including Krea 2
  name: Krea Krea API
  slug: krea-ai-krea-api
- baseURL: https://api.krea.ai
  baseurl_source: declared
  description: Workspace usage reporting
  name: Krea Usage API
  slug: krea-ai-usage-api
- baseURL: https://api.krea.ai
  baseurl_source: declared
  description: Miscellaneous utility endpoints
  name: Krea Utilities API
  slug: krea-ai-utilities-api
- baseURL: https://api.krea.ai
  baseurl_source: declared
  description: Video enhance and upscale endpoints
  name: Krea Video Enhance API
  slug: krea-ai-video-enhance-api
- baseURL: https://api.krea.ai
  baseurl_source: declared
  description: 3D model generation endpoints
  name: Krea 3 D API
  slug: krea-ai-3-d-api
artifact_total: 44
collections:
- collection_type: open
  name: Krea Assets API
  slug: open-krea-ai-assets-api
- collection_type: open
  name: Krea Assets General API
  slug: open-krea-ai-general-api
- collection_type: open
  name: Krea Assets Image API
  slug: open-krea-ai-image-api
- collection_type: open
  name: Krea Assets Image Enhance API
  slug: open-krea-ai-image-enhance-api
- collection_type: open
  name: Krea Assets Node Apps API
  slug: open-krea-ai-node-apps-api
- collection_type: open
  name: Krea Assets Styles API
  slug: open-krea-ai-styles-api
- collection_type: open
  name: Krea Assets Video API
  slug: open-krea-ai-video-api
- collection_type: open
  name: Krea API
  slug: open-krea-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.krea.ai/
- group: other
  href: https://artifacts.apis.io/krea-ai/capabilities/krea-ai-capability-edges.yml
  title: Krea Business Capability Map
  type: CapabilityMap
  url: capabilities/krea-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/krea-ai/agentic-access/krea-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/krea-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/krea-ai/security/krea-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/krea-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/krea-ai/security/krea-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/krea-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/krea-ai/authentication/krea-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/krea-ai-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.krea.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.krea.ai/
- group: docs
  title: Krea API Reference
  type: Documentation
  url: https://docs.krea.ai/api-reference/introduction
- group: start
  title: Developers Introduction
  type: GettingStarted
  url: https://docs.krea.ai/developers/introduction
- group: docs
  title: LLMs Documentation Index
  type: Documentation
  url: https://docs.krea.ai/llms.txt
- group: docs
  title: CLAUDE.md
  type: Documentation
  url: https://docs.krea.ai/CLAUDE.md
- group: commercial
  title: ''
  type: Pricing
  url: https://www.krea.ai/pricing
- group: auth
  title: API Tokens
  type: Authentication
  url: https://www.krea.ai/settings/api-tokens
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.krea.ai/developers/rate-limits
- group: design
  title: ''
  type: Webhooks
  url: https://docs.krea.ai/developers/webhooks
- group: docs
  title: Job Lifecycle
  type: Documentation
  url: https://docs.krea.ai/developers/job-lifecycle
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.krea.ai/developers/deprecations
- group: start
  title: Interactive Playground
  type: Sandbox
  url: https://docs.krea.ai/developers/interactiveexample
- group: docs
  title: Krea Realtime
  type: Documentation
  url: https://docs.krea.ai/realtime
- group: docs
  title: Image Generation
  type: Documentation
  url: https://docs.krea.ai/image-generation
- group: docs
  title: Video Generation
  type: Documentation
  url: https://docs.krea.ai/user-guide/features/video
- group: docs
  title: 3D
  type: Documentation
  url: https://docs.krea.ai/3-d
- group: docs
  title: Edit
  type: Documentation
  url: https://docs.krea.ai/user-guide/features/edit
- group: docs
  title: Enhancer
  type: Documentation
  url: https://docs.krea.ai/user-guide/features/enhancer
- group: docs
  title: Training (LoRA)
  type: Documentation
  url: https://docs.krea.ai/user-guide/features/training
- group: docs
  title: Nodes
  type: Documentation
  url: https://docs.krea.ai/user-guide/features/nodes
- group: docs
  title: Teams
  type: Documentation
  url: https://docs.krea.ai/user-guide/features/teams
- group: docs
  title: Audio
  type: Documentation
  url: https://docs.krea.ai/user-guide/features/audio
- group: docs
  title: Compute Units Guide
  type: Documentation
  url: https://docs.krea.ai/user-guide/help-and-support/compute-units
- group: docs
  title: SAML SSO Setup
  type: Documentation
  url: https://docs.krea.ai/user-guide/help-and-support/saml-sso-setup
- group: docs
  title: Domain Verification and Capture
  type: Documentation
  url: https://docs.krea.ai/user-guide/help-and-support/domain-verification
- group: docs
  title: Model Access Controls
  type: Documentation
  url: https://docs.krea.ai/user-guide/help-and-support/model-access-controls
- group: docs
  title: Manage Subscriptions
  type: Documentation
  url: https://docs.krea.ai/user-guide/help-and-support/manage-subscriptions
- group: docs
  title: Refunds and Billing
  type: Documentation
  url: https://docs.krea.ai/user-guide/help-and-support/refunds-and-billing
- group: build
  title: Krea AI GitHub
  type: GitHubOrganization
  url: https://github.com/krea-ai
- group: other
  title: Krea Realtime 14B (open source video model)
  type: OpenSource
  url: https://github.com/krea-ai/realtime-video
- group: other
  title: FLUX.1 Krea [dev]
  type: OpenSource
  url: https://github.com/krea-ai/flux-krea
- group: other
  title: Open Prompts
  type: OpenSource
  url: https://github.com/krea-ai/open-prompts
- group: other
  title: Prompt Search
  type: OpenSource
  url: https://github.com/krea-ai/prompt-search
- group: other
  title: Krea Skills
  type: OpenSource
  url: https://github.com/krea-ai/skills
- group: operate
  title: ''
  type: Forums
  url: https://krea.ai/discord
- group: company
  title: ''
  type: X-Twitter
  url: https://x.com/krea_ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/krea-ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@krea_ai
- group: commercial
  title: Plans
  type: Plans
  url: https://www.krea.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.krea.ai/blog
- group: operate
  href: https://artifacts.apis.io/krea-ai/deprecation/krea-ai-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/krea-ai-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/krea-ai/compliance/krea-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/krea-ai-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/krea-ai/hermes-plugin
created: '2026-05-25T00:00:00.000Z'
description: Krea is a real-time AI creative suite that lets designers, filmmakers, brand teams, and everyday creators generate, edit, enhance, and animate images and videos with professional controls from a single workspace. The Krea API at https://api.krea.ai exposes 50+ third-party and proprietary image and video models — Flux, Imagen, Veo, Nano Banana, gpt-image, Runway, Kling, Seedream, Seedance, Hailuo, Wan, Ray, Grok Imagine, Ideogram, Qwen, Z Image, Topaz, and more — through one Bearer-token-authenticated REST surface with a unified async job lifecycle, compute-unit billing, asset management, LoRA style training, Nodes workflow execution, and webhook delivery. Krea also publishes open-source models including FLUX.1 Krea [dev] (in collaboration with Black Forest Labs) and Krea Realtime 14B, a Self-Forcing distillation of Wan 2.1 that produces 11 fps text-to-video on an NVIDIA B200.
features:
- One Bearer-token Krea API at https://api.krea.ai exposing 67 endpoints across image, video, enhance, assets, styles, jobs, and node-apps
- 22 image generation models across Black Forest Labs Flux (1 dev, 1 Kontext, 1.1 Pro, 1.1 Pro Ultra), Google Imagen 3/4 family and Nano Banana / Nano Banana 2 / Nano Banana Pro, OpenAI gpt-image and gpt-image-2, ByteDance Seedream 4 / Seedream 5 Lite / SeedEdit, Ideogram 2 Turbo and Ideogram 3, Runway Gen-4 Image, Luma UNI-1, Qwen 2512, and Z Image
- 31 video generation models across Google Veo 2 / Veo 3 / Veo 3 Fast / Veo 3.1 / Veo 3.1 Fast / Veo 3.1 Lite, Runway Gen-3, Gen-4 Video, Gen-4.5, and Aleph, Kling 1.0 through 3.0 plus Kling o1, MiniMax Hailuo and Hailuo 02 / 2.3 / 2.3 Fast, Alibaba Wan 2.1 / 2.2 / 2.5, ByteDance Seedance Pro and Seedance Pro Fast, Luma Ray 2, Lightricks LTX-2.3 22B, and xAI Grok Imagine
- Topaz-powered image enhancement at /generate/enhance/topaz with standard, generative, and bloom variants delivering up to 22K upscales
- Krea Realtime experience with sub-50ms image generation and an open-source Realtime 14B autoregressive video model distilled from Wan 2.1 (CC BY-NC-SA 4.0)
- Open-source FLUX.1 Krea [dev] 12B rectified-flow image model from a research collaboration with Black Forest Labs, with weights on Hugging Face
- Custom LoRA style training, search, sharing, and workspace controls via the Styles API
- Krea Nodes visual workflow tool exposed programmatically via /node-apps/{id}/execute
- Asset management API for uploading and reusing images, videos, audio, and 3D models across generation jobs
- Unified asynchronous job lifecycle (queued, processing, completed, failed, cancelled) with GET /jobs/{id} polling at 2-5s intervals and DELETE /jobs/{id} cancellation
- Webhook delivery via X-Webhook-URL header — full job payload POSTed on terminal state with no separate webhook subscription registration
- Compute-unit billing model — only completed jobs consume units; failed and cancelled jobs are free
- Plan-tiered rate limits with job-backlog queueing instead of hard rejection
- Public OpenAPI 3.1.0 spec at https://docs.krea.ai/api-reference/openapi.json plus Postman import and an interactive in-browser playground
- Code samples in cURL, Python, JavaScript, and Go on every endpoint
- Workspace, teams, SAML SSO, domain verification, model access controls, per-member spend limits, audit logs, and a separate Business / Enterprise tier
- Used by Lego, Samsung, Nike, Microsoft, and Shopify
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/krea-ai.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.krea.ai over HTTP.
  name: Krea MCP Server
  slug: krea-ai
modified: '2026-05-25'
name: Krea
nav: Providers
network: true
overview: 'Krea publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Assets API, General API, Image API, and 10 more. Tagged areas include Artificial Intelligence, Image Generation, Video Generation, Generative AI, and Real-Time.


  The Krea catalog on APIs.io includes 1 Spectral governance ruleset.


  Krea''s developer surface includes authentication, developer portal, documentation, getting-started guide, pricing, sandbox, YouTube channel, and 43 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Krea API Rules
  rule_count: 58
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 11
  slug: krea-ai-rules
score:
  band: developing
  composite: 42.9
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
    base: 44.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.89
  coverage:
    artifact_dirs: 21
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 60.0
    developer_ergonomics: 66.7
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 42.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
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
screenshot: https://apis.io/screenshots/krea-ai/krea-ai-2026-06-20T184155.png
security:
- kind: authentication
  name: Krea Authentication
  slug: krea-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Krea Domain Security
  slug: krea-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Krea Trust Center
  slug: krea-ai-trust-center
  summary_line: SOC 2
slug: krea-ai
tags:
- Artificial Intelligence
- Image Generation
- Video Generation
- Generative AI
- Real-Time
- Multi-Modal
- Creative Tools
- 3D
- Upscaling
website: https://www.krea.ai/
---
