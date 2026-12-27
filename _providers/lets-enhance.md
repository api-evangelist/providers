---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Let's Enhance Agentic Access
  operation_count: 20
  slug: lets-enhance-agentic-access
  summary_line: 20 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.claid.ai/v1/
  baseurl_source: declared
  description: Encompasses operations with images.
  name: Let's Enhance Image API
  phrasing_intents:
  - id: create_scene_api_v1_scene_create_post
    intent: Place an object on a scene
    question: How do I put a product on a background scene?
  - id: async_try_on_generation_api_v1_image_ai_fashion_models_post
    intent: Generate an AI try-on image
    question: Can I generate a model wearing a piece of clothing?
  - id: async_try_on_generation_async_status_v1_image_ai_fashion_models__processing_request_id__get
    intent: Check an AI fashion try-on result
    question: Is my AI fashion try-on finished?
  - id: async_ai_edit_generation_api_v1_image_ai_edit_post
    intent: Edit an image with AI
    question: Can AI fix a photo I took?
  - id: async_ai_edit_generation_api_status_v1_image_ai_edit__ai_edit_id__get
    intent: Check an AI edit result
    question: Is my AI image edit done?
  - id: image_edit_v1_image_edit_post
    intent: Edit an image with a workflow
    question: Can I edit a photo with a series of operations?
  - id: async_image_edit_v1_image_edit_async_post
    intent: Start an async image edit
    question: Can I queue an image edit and get it later?
  - id: async_image_edit_result_v1_image_edit_async__task_id__get
    intent: Get an async image edit result
    question: Is my queued image edit ready?
  phrasing_ops: 12
  slug: lets-enhance-image-api
- baseURL: https://api.claid.ai/v1/
  baseurl_source: declared
  description: 'Perform operations with storage: check supported storage types, safely connect your cloud buckets and more.'
  name: Let's Enhance Storage API
  phrasing_intents:
  - id: list_storage_types_v1_storage_storage_types_get
    intent: List supported storage types
    question: Which storage types can I connect to Claid?
  - id: list_storages_v1_storage_storages_get
    intent: List connected storages
    question: Which storage accounts are connected to my Claid account?
  - id: create_storage_v1_storage_storages_post
    intent: Connect a storage account
    question: How do I connect my AWS S3 bucket to Claid?
  - id: get_storage_v1_storage_storages__storage_id__get
    intent: Get a storage account
    question: What type and parameters does a particular storage have?
  - id: delete_storage_v1_storage_storages__storage_id__delete
    intent: Disconnect a storage account
    question: How do I disconnect a storage account from Claid?
  - id: patch_storage_v1_storage_storages__storage_id__patch
    intent: Rename or change storage settings
    question: Can I rename a storage account I already connected?
  phrasing_ops: 6
  slug: lets-enhance-storage-api
- baseURL: https://api.claid.ai/v1/
  baseurl_source: declared
  description: Encompasses operations with videos.
  name: Let's Enhance Video API
  phrasing_intents:
  - id: video_generate_api_v1_video_generate_post
    intent: Generate an animation from an image
    question: How do I turn a still image into an animated video?
  - id: video_generate_api_status_v1_video_generate__animation_id__get
    intent: Check an animation generation task
    question: Has my animation finished generating?
  phrasing_ops: 2
  slug: lets-enhance-video-api
artifact_total: 18
asyncapis:
- description: ''
  name: Lets Enhance Claid Webhooks
  slug: lets-enhance-claid-webhooks
collections:
- collection_type: open
  name: Claid REST Image API
  slug: open-lets-enhance-image-api
- collection_type: open
  name: Claid REST Image Storage API
  slug: open-lets-enhance-storage-api
- collection_type: open
  name: Claid REST Image Video API
  slug: open-lets-enhance-video-api
common:
- group: other
  href: https://artifacts.apis.io/lets-enhance/capabilities/lets-enhance-capability-edges.yml
  title: Let's Enhance Business Capability Map
  type: CapabilityMap
  url: capabilities/lets-enhance-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://letsenhance.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://letsenhance.io/blog/rss/
- group: auth
  href: https://artifacts.apis.io/lets-enhance/security/lets-enhance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lets-enhance-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lets-enhance/agentic-access/lets-enhance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lets-enhance-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lets-enhance/scopes/lets-enhance-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lets-enhance-scopes.yml
- group: auth
  href: https://artifacts.apis.io/lets-enhance/authentication/lets-enhance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lets-enhance-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://letsenhance.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://claid.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.claid.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.claid.ai/image-editing-api/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.claid.ai/quick-start
- group: operate
  title: ''
  type: Support
  url: https://help.letsenhance.io/
- group: company
  title: ''
  type: Blog
  url: https://claid.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/letsenhance
- group: commercial
  title: ''
  type: Pricing
  url: https://letsenhance.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://letsenhance.io/signup
- group: start
  title: ''
  type: Login
  url: https://letsenhance.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://letsenhance.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://letsenhance.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.letsenhance.io/
- group: agent
  href: https://artifacts.apis.io/lets-enhance/llms/lets-enhance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lets-enhance-llms.txt
- group: design
  href: https://artifacts.apis.io/lets-enhance/conventions/lets-enhance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lets-enhance-conventions.yml
- group: design
  href: https://artifacts.apis.io/lets-enhance/errors/lets-enhance-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lets-enhance-error-codes.yml
- group: design
  href: https://artifacts.apis.io/lets-enhance/errors/lets-enhance-problem-types.yml
  title: ''
  type: ErrorCodes
  url: errors/lets-enhance-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/lets-enhance/rate-limits/lets-enhance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lets-enhance-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lets-enhance/asyncapi/lets-enhance-claid-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lets-enhance-claid-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lets-enhance/lifecycle/lets-enhance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lets-enhance-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lets-enhance/conformance/lets-enhance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lets-enhance-conformance.yml
- group: design
  href: https://artifacts.apis.io/lets-enhance/data-model/lets-enhance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lets-enhance-data-model.yml
- group: agent
  href: https://artifacts.apis.io/lets-enhance/mcp/lets-enhance-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/lets-enhance-mcp.yml
- group: other
  href: https://artifacts.apis.io/lets-enhance/overlays/lets-enhance-claid-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lets-enhance-claid-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/lets-enhance/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/lets-enhance/terms/lets-enhance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lets-enhance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lets-enhance/privacy/lets-enhance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lets-enhance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lets-enhance/eligibility/lets-enhance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lets-enhance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lets-enhance/ai-preferences/lets-enhance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lets-enhance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lets-enhance/data-license/lets-enhance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lets-enhance-data-license.yml
created: '2026-07-17'
description: Let's Enhance is an AI image enhancement company whose consumer product at letsenhance.io upscales, sharpens, denoises and restores photographs up to 512MP, and whose developer platform is shipped as Claid.ai — a REST API for AI image editing, generation and image-to-video. The Claid API exposes synchronous and asynchronous image editing pipelines, batch processing, direct upload, natural-language AI edit, AI fashion models, AI background scene generation, image generation, image-to-video, and cloud storage connectors for AWS S3, Google Cloud Storage and web folders. It is used by ecommerce, marketplace, real-estate and print-on-demand teams to automate product and listing imagery at scale. Authentication is a bearer API key with per-key permission scopes; long-running jobs are polled or delivered by HMAC-signed webhooks. Let's Enhance is a Techstars-backed company.
image: https://letsenhance.io/favicon.ico
layout: provider
modified: '2026-10-06'
name: Let's Enhance
nav: Providers
network: true
overview: 'Let''s Enhance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Image API, Storage API, and Video API. Tagged areas include Company, Artificial Intelligence, Image Processing, Image Enhancement, and Image Generation.


  The Let''s Enhance catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Let''s Enhance''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, support, pricing, and 31 more developer resources.'
random_paper: 7
rate_limits:
- limit_count: 2
  name: Let's Enhance Rate Limits
  slug: lets-enhance-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Let's Enhance API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 3
  slug: lets-enhance-rules
scopes:
- name: Let's Enhance Scopes
  scope_count: 4
  slug: lets-enhance-scopes
  summary_line: 4 scopes · password
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 17.9
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.21
  coverage:
    artifact_dirs: 36
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 56.2
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 49.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lets-enhance/lets-enhance-2026-07-25T224934.png
security:
- kind: authentication
  name: Let's Enhance Authentication
  slug: lets-enhance-authentication
  summary_line: oauth2/http · 1 scheme
- kind: domain-security
  name: Let's Enhance Domain Security
  slug: lets-enhance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Process images in bulk with the Claid async and batch APIs
  slug: lets-enhance-bulk-image-processing
  url: https://artifacts.apis.io/lets-enhance/skills/lets-enhance-bulk-image-processing.md
- name: Enhance a product image with the Claid API
  slug: lets-enhance-enhance-product-image
  url: https://artifacts.apis.io/lets-enhance/skills/lets-enhance-enhance-product-image.md
- name: Generate product scenes, backgrounds and AI edits with the Claid API
  slug: lets-enhance-generate-product-scenes
  url: https://artifacts.apis.io/lets-enhance/skills/lets-enhance-generate-product-scenes.md
- name: Turn a still image into video with the Claid API
  slug: lets-enhance-image-to-video
  url: https://artifacts.apis.io/lets-enhance/skills/lets-enhance-image-to-video.md
- name: Manage Claid storage connectors
  slug: lets-enhance-storage-connectors
  url: https://artifacts.apis.io/lets-enhance/skills/lets-enhance-storage-connectors.md
slug: lets-enhance
tags:
- Company
- Artificial Intelligence
- Image Processing
- Image Enhancement
- Image Generation
- Computer Vision
- E-Commerce
- Media
- Photography
- Video Generation
website: https://letsenhance.io/
---
