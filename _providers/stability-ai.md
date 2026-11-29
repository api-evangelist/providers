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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 18
  human_in_the_loop: 3
  name: Stability AI Agentic Access
  operation_count: 20
  slug: stability-ai-agentic-access
  summary_line: 20 operations · 18 acting · 3 human-in-the-loop
api_count: 6
apis:
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Generate textured 3D mesh assets from single input images using the Stable Fast 3D model.
  name: Stability AI 3D Generation API
  slug: stability-ai-3d-generation-api
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Increase image resolution while closely preserving the original image details and composition with minimal creative additions.
  name: Stability AI Conservative Upscale API
  slug: stability-ai-conservative-upscale-api
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Increase image resolution while enhancing details and adding creative improvements guided by an optional text prompt. This is an asynchronous endpoint that returns a generation ID for polling.
  name: Stability AI Creative Upscale API
  slug: stability-ai-creative-upscale-api
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Remove objects from an image by masking the area to erase and letting the AI fill in the background naturally.
  name: Stability AI Erase API
  slug: stability-ai-erase-api
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Quickly increase image resolution with minimal processing time while maintaining image quality.
  name: Stability AI Fast Upscale API
  slug: stability-ai-fast-upscale-api
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Generate images using Stable Image Core, a fast and affordable model for high-quality image generation.
  name: Stability AI Generate Core API
  slug: stability-ai-generate-core-api
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Generate images using Stable Diffusion 3 and 3.5 models with advanced text-to-image and image-to-image capabilities.
  name: Stability AI Generate SD3 API
  slug: stability-ai-generate-sd3-api
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Generate images using Stable Image Ultra, the highest quality model for state-of-the-art photorealistic and artistic image generation.
  name: Stability AI Generate Ultra API
  slug: stability-ai-generate-ultra-api
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Generate short video clips from a single input image using the Stable Video Diffusion model. The API uses an asynchronous start-and-poll pattern.
  name: Stability AI Image to Video API
  slug: stability-ai-image-to-video-api
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Fill in masked regions of an image using AI-guided inpainting with text prompts to control what appears in the filled area.
  name: Stability AI Inpaint API
  slug: stability-ai-inpaint-api
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Extend the boundaries of an image by generating new content that seamlessly continues the existing scene in any direction.
  name: Stability AI Outpaint API
  slug: stability-ai-outpaint-api
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Automatically detect and remove the background from an image, isolating the foreground subject.
  name: Stability AI Remove Background API
  slug: stability-ai-remove-background-api
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Replace the background of an image and adjust lighting conditions using AI-powered scene understanding.
  name: Stability AI Replace Background and Relight API
  slug: stability-ai-replace-background-and-relight-api
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Find specific objects within an image and recolor them using text descriptions of the target object and desired color.
  name: Stability AI Search and Recolor API
  slug: stability-ai-search-and-recolor-api
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Find and replace specific objects within an image using text descriptions of what to search for and what to replace it with.
  name: Stability AI Search and Replace API
  slug: stability-ai-search-and-replace-api
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Generate images from hand-drawn sketches or line drawings, guided by a text prompt to fill in details, colors, and textures.
  name: Stability AI Sketch API
  slug: stability-ai-sketch-api
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Generate images guided by the structural composition of a reference image, preserving edges and layout while applying new content from a text prompt.
  name: Stability AI Structure API
  slug: stability-ai-structure-api
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Generate images that adopt the visual style of a reference image while following a text prompt for content direction.
  name: Stability AI Style API
  slug: stability-ai-style-api
artifact_total: 115
collections:
- collection_type: postman
  name: Stability AI Stable Fast 3D 3D Generation API
  slug: postman-stability-ai-3d-generation-api
- collection_type: postman
  name: Stability AI Stable Fast 3D 3D Generation Conservative Upscale API
  slug: postman-stability-ai-conservative-upscale-api
- collection_type: postman
  name: Stability AI Stable Fast 3D 3D Generation Creative Upscale API
  slug: postman-stability-ai-creative-upscale-api
- collection_type: postman
  name: Stability AI Stable Fast 3D 3D Generation Erase API
  slug: postman-stability-ai-erase-api
- collection_type: postman
  name: Stability AI Stable Fast 3D 3D Generation Fast Upscale API
  slug: postman-stability-ai-fast-upscale-api
- collection_type: postman
  name: Stability AI Stable Fast 3D 3D Generation Generate Core API
  slug: postman-stability-ai-generate-core-api
- collection_type: postman
  name: Stability AI Stable Fast 3D 3D Generation Generate SD3 API
  slug: postman-stability-ai-generate-sd3-api
- collection_type: postman
  name: Stability AI Stable Fast 3D 3D Generation Generate Ultra API
  slug: postman-stability-ai-generate-ultra-api
- collection_type: postman
  name: Stability AI Stable Fast 3D 3D Generation Image to Video API
  slug: postman-stability-ai-image-to-video-api
- collection_type: postman
  name: Stability AI Stable Fast 3D 3D Generation Inpaint API
  slug: postman-stability-ai-inpaint-api
- collection_type: postman
  name: Stability AI Stable Fast 3D 3D Generation Outpaint API
  slug: postman-stability-ai-outpaint-api
- collection_type: postman
  name: Stability AI Stable Fast 3D 3D Generation Remove Background API
  slug: postman-stability-ai-remove-background-api
- collection_type: postman
  name: Stability AI Stable Fast 3D 3D Generation Replace Background and Relight API
  slug: postman-stability-ai-replace-background-and-relight-api
- collection_type: postman
  name: Stability AI Stable Fast 3D 3D Generation Search and Recolor API
  slug: postman-stability-ai-search-and-recolor-api
- collection_type: postman
  name: Stability AI Stable Fast 3D 3D Generation Search and Replace API
  slug: postman-stability-ai-search-and-replace-api
- collection_type: postman
  name: Stability AI Stable Fast 3D 3D Generation Sketch API
  slug: postman-stability-ai-sketch-api
- collection_type: postman
  name: Stability AI Stable Fast 3D 3D Generation Structure API
  slug: postman-stability-ai-structure-api
- collection_type: postman
  name: Stability AI Stable Fast 3D 3D Generation Style API
  slug: postman-stability-ai-style-api
- collection_type: open
  name: Stability AI Stable Fast 3D 3D Generation API
  slug: open-stability-ai-3d-generation-api
- collection_type: open
  name: Stability AI Stable Fast 3D 3D Generation Conservative Upscale API
  slug: open-stability-ai-conservative-upscale-api
- collection_type: open
  name: Stability AI Stable Fast 3D 3D Generation Creative Upscale API
  slug: open-stability-ai-creative-upscale-api
- collection_type: open
  name: Stability AI Stable Fast 3D 3D Generation Erase API
  slug: open-stability-ai-erase-api
- collection_type: open
  name: Stability AI Stable Fast 3D 3D Generation Fast Upscale API
  slug: open-stability-ai-fast-upscale-api
- collection_type: open
  name: Stability AI Stable Fast 3D 3D Generation Generate Core API
  slug: open-stability-ai-generate-core-api
- collection_type: open
  name: Stability AI Stable Fast 3D 3D Generation Generate SD3 API
  slug: open-stability-ai-generate-sd3-api
- collection_type: open
  name: Stability AI Stable Fast 3D 3D Generation Generate Ultra API
  slug: open-stability-ai-generate-ultra-api
- collection_type: open
  name: Stability AI Stable Fast 3D 3D Generation Image to Video API
  slug: open-stability-ai-image-to-video-api
- collection_type: open
  name: Stability AI Stable Fast 3D 3D Generation Inpaint API
  slug: open-stability-ai-inpaint-api
- collection_type: open
  name: Stability AI Stable Fast 3D 3D Generation Outpaint API
  slug: open-stability-ai-outpaint-api
- collection_type: open
  name: Stability AI Stable Fast 3D 3D Generation Remove Background API
  slug: open-stability-ai-remove-background-api
- collection_type: open
  name: Stability AI Stable Fast 3D 3D Generation Replace Background and Relight API
  slug: open-stability-ai-replace-background-and-relight-api
- collection_type: open
  name: Stability AI Stable Fast 3D 3D Generation Search and Recolor API
  slug: open-stability-ai-search-and-recolor-api
- collection_type: open
  name: Stability AI Stable Fast 3D 3D Generation Search and Replace API
  slug: open-stability-ai-search-and-replace-api
- collection_type: open
  name: Stability AI Stable Fast 3D 3D Generation Sketch API
  slug: open-stability-ai-sketch-api
- collection_type: open
  name: Stability AI Stable Fast 3D API
  slug: open-stability-ai-stable-fast-3d
- collection_type: open
  name: Stability AI Stable Image Control API
  slug: open-stability-ai-stable-image-control
- collection_type: open
  name: Stability AI Stable Image Edit API
  slug: open-stability-ai-stable-image-edit
- collection_type: open
  name: Stability AI Stable Image Generate API
  slug: open-stability-ai-stable-image-generate
- collection_type: open
  name: Stability AI Stable Image Upscale API
  slug: open-stability-ai-stable-image-upscale
- collection_type: open
  name: Stability AI Stable Video Diffusion API
  slug: open-stability-ai-stable-video-diffusion
- collection_type: open
  name: Stability AI Stable Fast 3D 3D Generation Structure API
  slug: open-stability-ai-structure-api
- collection_type: open
  name: Stability AI Stable Fast 3D 3D Generation Style API
  slug: open-stability-ai-style-api
common:
- group: operate
  href: https://artifacts.apis.io/stability-ai/rate-limits/stability-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stability-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stability-ai/finops/stability-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/stability-ai-finops.yml
- group: commercial
  href: https://artifacts.apis.io/stability-ai/plans/stability-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stability-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/stability-ai/capabilities/stability-ai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/stability-ai-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/stability-ai/overview
- group: agent
  href: https://artifacts.apis.io/stability-ai/agentic-access/stability-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stability-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stability-ai/security/stability-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stability-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stability-ai/authentication/stability-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stability-ai-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stability-ai
- group: company
  title: ''
  type: Website
  url: https://stability.ai
- group: docs
  title: ''
  type: Documentation
  url: https://platform.stability.ai/docs/getting-started
- group: start
  title: ''
  type: Portal
  url: https://platform.stability.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://stability.ai/api-pricing-update-25
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stability.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stability.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://stability.ai/news-updates
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/stability-ai
- group: design
  href: https://artifacts.apis.io/stability-ai/json-ld/stability-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stability-ai-context.jsonld
- group: docs
  href: https://artifacts.apis.io/stability-ai/json-schema/stability-ai-image-generation-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/stability-ai-image-generation-schema.json
- group: design
  href: https://artifacts.apis.io/stability-ai/json-structure/stability-ai-image-generation-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/stability-ai-image-generation-structure.json
- group: design
  href: https://artifacts.apis.io/stability-ai/vocabulary/stability-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stability-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stability-ai/rules/stability-ai-rules.yml
  title: ''
  type: SpectralRules
  url: rules/stability-ai-rules.yml
- group: commercial
  href: https://artifacts.apis.io/stability-ai/terms/stability-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stability-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stability-ai/privacy/stability-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stability-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stability-ai/eligibility/stability-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stability-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stability-ai/ai-preferences/stability-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stability-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stability-ai/data-license/stability-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stability-ai-data-license.yml
created: '2026-03-20'
description: Stability AI is an AI company that develops open-source generative AI models for image, audio, video, and language, including the Stable Diffusion family of image generation models. The Stability AI developer platform provides REST APIs for text-to-image generation, image editing, image upscaling, image structure control, video generation, and 3D asset creation. All APIs are accessible at api.stability.ai using bearer token authentication.
examples:
- key_count: 3
  name: Stability AI Generate Image Core Example
  slug: stability-ai-generate-image-core-example
features:
- 'API Membership $20/mo: 6,000 credits ($60 worth) included'
- 1 credit = $0.01
- 'SD3 (Stable Diffusion 3): ~$0.035 per image (3.5 credits)'
- 'Stable Image Ultra: $0.08 per image (8 credits, SD3.5 Large)'
- 'Stable Image Core: lower-cost mid-quality option'
- Stable Diffusion XL (SDXL)
- Stable Video Diffusion
- Stable 3D for 3D model generation
- Stable Audio for music generation
- 'Enterprise: volume discounts, self-hosted/private models'
- REST API at api.stability.ai
- Default 150 req/10s per key
- 'Image generation: 10 concurrent jobs'
- 'Video generation: 5 concurrent jobs'
- Bearer token (API key) auth
- Open-weights models (research / community use)
finops:
- has_sources: true
  method: derived
  name: Stability AI Finops
  primary_unit: credits
  service_category: ''
  slug: stability-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stability-ai.png
json_schemas:
- name: AsyncGenerationResponse
  property_count: 2
  slug: stability-ai-asyncgenerationresponse
- name: ConservativeUpscaleRequest
  property_count: 5
  slug: stability-ai-conservativeupscalerequest
- name: ControlImageResponse
  property_count: 3
  slug: stability-ai-controlimageresponse
- name: CreativeUpscaleRequest
  property_count: 5
  slug: stability-ai-creativeupscalerequest
- name: EditImageResponse
  property_count: 3
  slug: stability-ai-editimageresponse
- name: EraseRequest
  property_count: 4
  slug: stability-ai-eraserequest
- name: ErrorResponse
  property_count: 3
  slug: stability-ai-errorresponse
- name: FastUpscaleRequest
  property_count: 2
  slug: stability-ai-fastupscalerequest
- name: Generate3DResponse
  property_count: 2
  slug: stability-ai-generate3dresponse
- name: GenerateCoreRequest
  property_count: 6
  slug: stability-ai-generatecorerequest
- name: GenerateImageResponse
  property_count: 3
  slug: stability-ai-generateimageresponse
- name: GenerateSD3Request
  property_count: 9
  slug: stability-ai-generatesd3request
- name: GenerateUltraRequest
  property_count: 5
  slug: stability-ai-generateultrarequest
- name: Stability AI Image Generation
  property_count: 9
  slug: stability-ai-image-generation
- name: ImageToVideoRequest
  property_count: 4
  slug: stability-ai-imagetovideorequest
- name: InpaintRequest
  property_count: 6
  slug: stability-ai-inpaintrequest
- name: OutpaintRequest
  property_count: 8
  slug: stability-ai-outpaintrequest
- name: RemoveBackgroundRequest
  property_count: 2
  slug: stability-ai-removebackgroundrequest
- name: ReplaceBackgroundAndRelightRequest
  property_count: 6
  slug: stability-ai-replacebackgroundandrelightrequest
- name: SearchAndRecolorRequest
  property_count: 6
  slug: stability-ai-searchandrecolorrequest
- name: SearchAndReplaceRequest
  property_count: 6
  slug: stability-ai-searchandreplacerequest
- name: SketchControlRequest
  property_count: 6
  slug: stability-ai-sketchcontrolrequest
- name: StableFast3DRequest
  property_count: 4
  slug: stability-ai-stablefast3drequest
- name: StructureControlRequest
  property_count: 6
  slug: stability-ai-structurecontrolrequest
- name: StyleControlRequest
  property_count: 6
  slug: stability-ai-stylecontrolrequest
- name: UpscaleImageResponse
  property_count: 3
  slug: stability-ai-upscaleimageresponse
- name: VideoGenerationResponse
  property_count: 3
  slug: stability-ai-videogenerationresponse
json_structures:
- name: Stability AI Image Generation Structure
  property_count: 2
  slug: stability-ai-image-generation-structure
- name: Stability AI Structure
  property_count: 0
  slug: stability-ai-structure
jsonld:
- class_count: 0
  name: Stability Ai Context
  property_count: 8
  slug: stability-ai-context
layout: provider
modified: '2026-05-19'
name: Stability AI
nav: Providers
network: true
overview: 'Stability AI publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including 3D Generation API, Conservative Upscale API, Creative Upscale API, and 15 more. Tagged areas include 3D Generation, Artificial Intelligence, Generative AI, Image Generation, and Image Editing.


  The Stability AI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Stability AI''s developer surface includes authentication, documentation, developer portal, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: Stability AI Plans Pricing
  plan_count: 13
  slug: stability-ai-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Stability AI Rate Limits
  slug: stability-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Stability AI — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: stability-ai-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Stability AI API Rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 7
  slug: stability-ai-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 17.9
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.42
  coverage:
    artifact_dirs: 31
    catalog_earned: 69.0
    catalog_earned_first_party: 12.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 27.3
    contract_quality: 61.7
    developer_ergonomics: 34.5
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stability-ai/stability-ai-2026-06-20T194438.png
security:
- kind: authentication
  name: Stability AI Authentication
  slug: stability-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Stability AI Domain Security
  slug: stability-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: stability-ai
tags:
- 3D Generation
- Artificial Intelligence
- Generative AI
- Image Generation
- Image Editing
- Machine Learning
- Stable Diffusion
- Video Generation
website: https://stability.ai
---
