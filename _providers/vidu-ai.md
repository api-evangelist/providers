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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Vidu Agentic Access
  operation_count: 6
  slug: vidu-ai-agentic-access
  summary_line: 6 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.vidu.com/ent/v2
  baseurl_source: declared
  description: Create asynchronous video-generation tasks.
  name: Vidu Generation API
  slug: vidu-ai-generation-api
- baseURL: https://api.vidu.com/ent/v2
  baseurl_source: declared
  description: Poll, list, and cancel generation tasks.
  name: Vidu Tasks API
  slug: vidu-ai-tasks-api
artifact_total: 11
collections:
- collection_type: open
  name: Vidu Generation API
  slug: open-vidu-ai-generation-api
- collection_type: open
  name: Vidu Generation Tasks API
  slug: open-vidu-ai-tasks-api
- collection_type: open
  name: Vidu API
  slug: open-vidu-ai
common:
- group: company
  title: ''
  type: Blog
  url: https://www.vidu.com/blog
- group: agent
  href: https://artifacts.apis.io/vidu-ai/agentic-access/vidu-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vidu-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vidu-ai/authentication/vidu-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vidu-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shengshu-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shengshu-technology
- group: company
  title: ''
  type: Website
  url: https://www.vidu.com
- group: docs
  title: ''
  type: Documentation
  url: https://platform.vidu.com/docs
- group: commercial
  href: https://artifacts.apis.io/vidu-ai/plans/vidu-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vidu-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vidu-ai/rate-limits/vidu-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vidu-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vidu-ai/finops/vidu-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/vidu-ai-finops.yml
created: '2026-07-11'
description: Vidu is a generative video AI platform from Shengshu Technology (ShengShu / 生数科技), built on the company's U-ViT diffusion-transformer architecture. The Vidu API turns text prompts, still images, and reference subjects into short video clips with features like text-to-video, image-to-video, reference-to-video (multi-entity / character consistency), start-and-end frame interpolation, and video upscaling. The API is a REST create-then-poll service - callers submit an asynchronous generation task, then poll the task status endpoint (or receive a callback) for the finished video URL. Access is open to individual developers and businesses on a prepaid, credit-based model with no application required.
finops:
- has_sources: true
  method: generated
  name: Vidu Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: vidu-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vidu-ai.png
layout: provider
modified: '2026-10-06'
name: Vidu
nav: Providers
network: true
overview: 'Vidu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Generation API and Tasks API. Tagged areas include Video Generation, AI Video, Generative AI, Image-to-Video, and Reference-to-Video.


  The Vidu catalog on APIs.io includes 1 Spectral governance ruleset.


  Vidu''s developer surface includes engineering blog, authentication, documentation, and 7 more developer resources.'
plans:
- name: Vidu Plans Pricing
  plan_count: 2
  slug: vidu-ai-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Vidu Rate Limits
  slug: vidu-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Vidu API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: vidu-ai-rules
score:
  band: emerging
  composite: 19.2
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
    base: 21.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.19
  coverage:
    artifact_dirs: 14
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 25.8
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 19.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vidu-ai/vidu-ai-2026-09-02T165856.png
security:
- kind: authentication
  name: Vidu Authentication
  slug: vidu-ai-authentication
  summary_line: apiKey · 1 scheme
slug: vidu-ai
tags:
- Video Generation
- AI Video
- Generative AI
- Image-to-Video
- Reference-to-Video
- U-ViT
- Diffusion Models
website: https://www.vidu.com
---
