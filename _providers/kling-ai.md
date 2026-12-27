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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Kling AI Agentic Access
  operation_count: 17
  slug: kling-ai-agentic-access
  summary_line: 17 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.klingai.com/v1
  baseurl_source: declared
  description: Resource-pack balance and consumption.
  name: Kling AI Account API
  slug: kling-ai-account-api
- baseURL: https://api.klingai.com/v1
  baseurl_source: declared
  description: Generate still images with the Kolors models.
  name: Kling AI Image Generation API
  slug: kling-ai-image-generation-api
- baseURL: https://api.klingai.com/v1
  baseurl_source: declared
  description: Animate images into video.
  name: Kling AI Image-to-Video API
  slug: kling-ai-image-to-video-api
- baseURL: https://api.klingai.com/v1
  baseurl_source: declared
  description: Sync a subject's lips to speech or audio.
  name: Kling AI Lip-Sync API
  slug: kling-ai-lip-sync-api
- baseURL: https://api.klingai.com/v1
  baseurl_source: declared
  description: Generate video from a text prompt.
  name: Kling AI Text-to-Video API
  slug: kling-ai-text-to-video-api
- baseURL: https://api.klingai.com/v1
  baseurl_source: declared
  description: Apply preset creative effects to images.
  name: Kling AI Video Effects API
  slug: kling-ai-video-effects-api
- baseURL: https://api.klingai.com/v1
  baseurl_source: declared
  description: Extend an existing generated video.
  name: Kling AI Video Extension API
  slug: kling-ai-video-extension-api
- baseURL: https://api.klingai.com/v1
  baseurl_source: declared
  description: Composite a garment onto a person image.
  name: Kling AI Virtual Try-On API
  slug: kling-ai-virtual-try-on-api
- description: Official hosted Streamable HTTP MCP endpoint for the Global region, https://kling.ai/mcp/plugin, as configured by the official plugin (@klingai/plugin-global). OAuth sign-in with a Global Kling accoun
  name: Kling AI MCP Server (Global)
  slug: kling-ai-mcp-plugin-global
- description: Official hosted Streamable HTTP MCP endpoint for the China region, https://klingai.com/mcp/plugin, as configured by the official China plugin (@klingai/plugin-cn). OAuth sign-in with a China-region Kl
  name: Kling AI MCP Server (China)
  slug: kling-ai-mcp-plugin-china
artifact_total: 46
collections:
- collection_type: open
  name: Kling AI Open Platform Account API
  slug: open-kling-ai-account-api
- collection_type: open
  name: Kling AI Open Platform Account Image Generation API
  slug: open-kling-ai-image-generation-api
- collection_type: open
  name: Kling AI Open Platform Account Image-to-Video API
  slug: open-kling-ai-image-to-video-api
- collection_type: open
  name: Kling AI Open Platform Account Lip-Sync API
  slug: open-kling-ai-lip-sync-api
- collection_type: open
  name: Kling AI Open Platform Account Text-to-Video API
  slug: open-kling-ai-text-to-video-api
- collection_type: open
  name: Kling AI Open Platform Account Video Effects API
  slug: open-kling-ai-video-effects-api
- collection_type: open
  name: Kling AI Open Platform Account Video Extension API
  slug: open-kling-ai-video-extension-api
- collection_type: open
  name: Kling AI Open Platform Account Virtual Try-On API
  slug: open-kling-ai-virtual-try-on-api
- collection_type: open
  name: Kling AI Open Platform API
  slug: open-kling-ai
common:
- group: build
  href: https://artifacts.apis.io/kling-ai/integrations/kling-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kling-ai-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/kling-ai/rules/kling-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/kling-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/kling-ai/json-ld/kling-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kling-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/kling-ai/vocabulary/kling-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kling-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kling-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kling-ai/data-model/kling-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kling-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/kling-ai/errors/kling-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kling-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kling-ai/conformance/kling-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kling-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kling-ai/llms/kling-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kling-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/kling-ai/well-known/kling-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kling-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/kling-ai/hosts/kling-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kling-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kling-ai/vendors/kling-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kling-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kling.ai/docs/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://kling.ai/app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://kling.ai/release-note/release-notes/z8zeqsxwol?type=dialog
- group: company
  title: ''
  type: Blog
  url: https://kling.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://kling.ai/quickstart/klingai-video-3-model-user-guide
- group: auth
  href: https://artifacts.apis.io/kling-ai/security/kling-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kling-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kling-ai/mcp/kling-ai-global-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kling-ai-global-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kling-ai/mcp/kling-ai-china-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kling-ai-china-mcp.yml
- group: other
  href: https://artifacts.apis.io/kling-ai/capabilities/kling-ai-capability-edges.yml
  title: Kling AI Business Capability Map
  type: CapabilityMap
  url: capabilities/kling-ai-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://kling.ai/dev/pricing
- group: agent
  href: https://artifacts.apis.io/kling-ai/agentic-access/kling-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kling-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kling-ai/authentication/kling-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kling-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://kling.ai
- group: docs
  title: ''
  type: Documentation
  url: https://app.klingai.com/global/dev/document-api/quickStart/productIntroduction/overview
- group: commercial
  href: https://artifacts.apis.io/kling-ai/plans/kling-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kling-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kling-ai/rate-limits/kling-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kling-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kling-ai/finops/kling-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/kling-ai-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/klingai-tech/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/klingai-tech/workbuddy-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/klingai-tech/cursor-plugin
created: '2026-07-11'
description: Kling AI, part of Kuaishou, provides a cloud‑based generative video and image platform. Its developer API lets developers submit text, images or multi‑image inputs to create AI‑generated videos, image‑to‑video, video extensions, lip‑sync, visual effects, and Kolors image generation including virtual try‑on. The service operates via an asynchronous task model (create then poll) and uses JWT authentication with access‑key credentials, billed through prepaid resource packs. The platform targets professional creators, marketers and enterprises seeking scalable AI‑driven media production.
finops:
- has_sources: true
  method: generated
  name: Kling AI Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: kling-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kling-ai.png
json_schemas:
- name: AccountCostsResponse
  property_count: 3
  slug: kling-ai-account-costs-response
- name: ImageGenerationRequest
  property_count: 8
  slug: kling-ai-image-generation-request
- name: ImageTaskResponse
  property_count: 4
  slug: kling-ai-image-task-response
- name: ImageToVideoRequest
  property_count: 9
  slug: kling-ai-image-to-video-request
- name: LipSyncRequest
  property_count: 7
  slug: kling-ai-lip-sync-request
- name: MultiImageToVideoRequest
  property_count: 6
  slug: kling-ai-multi-image-to-video-request
- name: TaskCreatedResponse
  property_count: 4
  slug: kling-ai-task-created-response
- name: TextToVideoRequest
  property_count: 8
  slug: kling-ai-text-to-video-request
- name: VideoEffectsRequest
  property_count: 6
  slug: kling-ai-video-effects-request
- name: VideoExtendRequest
  property_count: 3
  slug: kling-ai-video-extend-request
- name: VideoTaskResponse
  property_count: 4
  slug: kling-ai-video-task-response
- name: VirtualTryOnRequest
  property_count: 4
  slug: kling-ai-virtual-try-on-request
jsonld:
- class_count: 13
  name: Kling Ai Context
  property_count: 26
  slug: kling-ai-context
layout: provider
mcp_servers:
- description: Official Kling AI hosted MCP service, Global region (kling.ai). OAuth sign-in with a Global Kling account; generation consumes that account's credits. Accounts, authorizations, credits and task IDs ar
  name: Kling AI MCP Server
  slug: kling-ai-global
- description: Official Kling AI hosted MCP service, China region (klingai.com). OAuth sign-in with a China-region Kling account; accounts, authorizations, credits and task IDs are separate from the Global region.
  name: Kling AI MCP Server
  slug: kling-ai-china
modified: '2026-12-06'
name: Kling AI
nav: Providers
network: true
overview: 'Kling AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Image Generation API, Image-to-Video API, and 7 more. Tagged areas include Video Generation, AI Video, Generative AI, Image-to-Video, and Artificial Intelligence.


  The Kling AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kling AI''s developer surface includes changelog, engineering blog, getting-started guide, pricing, authentication, documentation, and 26 more developer resources.'
plans:
- name: Kling AI Plans Pricing
  plan_count: 9
  slug: kling-ai-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 4
  name: Kling AI Rate Limits
  slug: kling-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Kling AI API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: kling-ai-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.58
      facet: regulatory
      mean: 17.9
      score: 14.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.03
  coverage:
    artifact_dirs: 30
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 64.7
    developer_ergonomics: 44.8
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 48.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kling-ai/kling-ai-2026-07-25T223947.png
security:
- kind: authentication
  name: Kling AI Authentication
  slug: kling-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kling AI Domain Security
  slug: kling-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: kling-ai-image-generation
  slug: kling-ai-image-generation
  url: https://artifacts.apis.io/kling-ai/skills/kling-ai-image-generation.md
- name: kling-ai-image-to-video
  slug: kling-ai-image-to-video
  url: https://artifacts.apis.io/kling-ai/skills/kling-ai-image-to-video.md
- name: kling-ai-text-to-video
  slug: kling-ai-text-to-video
  url: https://artifacts.apis.io/kling-ai/skills/kling-ai-text-to-video.md
- name: kling-ai-video-effects-task
  slug: kling-ai-video-effects-task
  url: https://artifacts.apis.io/kling-ai/skills/kling-ai-video-effects-task.md
- name: kling-ai-virtual-try-on
  slug: kling-ai-virtual-try-on
  url: https://artifacts.apis.io/kling-ai/skills/kling-ai-virtual-try-on.md
slug: kling-ai
tags:
- Video Generation
- AI Video
- Generative AI
- Image-to-Video
- Artificial Intelligence
- Generative Video
- Lip Sync
- Virtual Try-On
- Image Generation
website: https://kling.ai
---
