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
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
  score: 25.3
  scored_at: '2026-12-26'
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
artifact_total: 21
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
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.vidu.com/docs/overview/introduction
- group: design
  href: https://artifacts.apis.io/vidu-ai/rules/vidu-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/vidu-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/vidu-ai/json-ld/vidu-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vidu-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/vidu-ai/vocabulary/vidu-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vidu-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vidu-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vidu-ai/data-model/vidu-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vidu-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/vidu-ai/conformance/vidu-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vidu-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/vidu-ai/hosts/vidu-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vidu-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/vidu-ai/vendors/vidu-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vidu-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vidu.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.vidu.com/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vidu.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vidu.com/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://www.vidu.com/home/reference
- group: auth
  href: https://artifacts.apis.io/vidu-ai/security/vidu-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vidu-ai-domain-security.yml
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
coverage:
  detail: Documentation pages return soft‑404 HTML shells and require JavaScript rendering, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://platform.vidu.com/docs
  reason: js-rendered-docs
  state: unreadable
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
json_schemas:
- name: Img2VideoRequest
  property_count: 12
  slug: vidu-ai-img2-video-request
- name: Reference2VideoRequest
  property_count: 11
  slug: vidu-ai-reference2-video-request
- name: StartEnd2VideoRequest
  property_count: 11
  slug: vidu-ai-start-end2-video-request
- name: TaskCreated
  property_count: 5
  slug: vidu-ai-task-created
- name: TaskStatus
  property_count: 5
  slug: vidu-ai-task-status
- name: Text2VideoRequest
  property_count: 12
  slug: vidu-ai-text2-video-request
- name: UpscaleRequest
  property_count: 5
  slug: vidu-ai-upscale-request
jsonld:
- class_count: 4
  name: Vidu Ai Context
  property_count: 19
  slug: vidu-ai-context
layout: provider
modified: '2026-10-06'
name: Vidu
nav: Providers
network: true
overview: 'Vidu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Generation API and Tasks API. Tagged areas include Video Generation, AI Video, Generative AI, Image-to-Video, and Reference-to-Video.


  The Vidu catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vidu''s developer surface includes getting-started guide, support, pricing, API reference, engineering blog, authentication, documentation, and 17 more developer resources.'
plans:
- name: Vidu Plans Pricing
  plan_count: 2
  slug: vidu-ai-plans-pricing
random_paper: 7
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
  band: thin
  composite: 35.2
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
    base: 35.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.24
  coverage:
    artifact_dirs: 28
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 39.8
    developer_ergonomics: 45.8
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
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
screenshot: https://apis.io/screenshots/vidu-ai/vidu-ai-2026-09-02T165856.png
security:
- kind: authentication
  name: Vidu Authentication
  slug: vidu-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Vidu Domain Security
  slug: vidu-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: create-text2video
  slug: vidu-ai-create-text2video
  url: https://artifacts.apis.io/vidu-ai/skills/vidu-ai-create-text2video.md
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
