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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 40.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 1
  name: MediaRuntime Agentic Access
  operation_count: 61
  slug: mediaruntime-agentic-access
  summary_line: 61 operations · 25 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: 'Submit asynchronous video, audio, and image jobs and receive canonical ZIP bundles through polling or signed terminal webhooks. One of the two products in the provider''s apis.json; its operations are '
  name: MediaRuntime Media API
  slug: media-api
- description: Configure sticker collections, discover enabled Hosted Packs, search stable sticker metadata, and resolve approved short-lived asset delivery URLs. One of the two products in the provider's apis.json;
  name: MediaRuntime Stickers API
  slug: stickers-api
- baseURL: https://mediaruntime.com
  baseurl_source: spec
  conformant_ops: 1
  description: Public capability and contract discovery.
  name: MediaRuntime Discovery API
  phrasing_intents:
  - id: getCapabilities
    intent: List supported job capabilities
    question: Which presets, aliases and input requirements does the media processing service support?
  phrasing_ops: 1
  slug: mediaruntime-discovery-api
- baseURL: https://mediaruntime.com
  baseurl_source: spec
  description: Redeem completed job output bundles.
  name: MediaRuntime Job Results API
  phrasing_intents:
  - id: downloadJobBundle
    intent: Download a completed job's output bundle
    question: How do I download the ZIP output bundle of a completed job?
  - id: listJobArtifacts
    intent: List the outputs of a completed job
    question: Which files did a completed job produce?
  - id: downloadJobArtifact
    intent: Download one artifact of a completed job
    question: How do I download a single file from a completed job's outputs?
  phrasing_ops: 3
  slug: mediaruntime-job-results-api
- baseURL: https://mediaruntime.com
  baseurl_source: spec
  description: Create, list, and inspect asynchronous media jobs.
  name: MediaRuntime Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List media processing jobs
    question: Which media processing jobs have I run, newest first?
  - id: createJob
    intent: Create a media processing job
    question: How do I start processing a video or image file asynchronously?
  - id: getJob
    intent: Get a media processing job
    question: What is the current status and billing of one of my media jobs?
  phrasing_ops: 3
  slug: mediaruntime-jobs-api
- baseURL: https://mediaruntime.com
  baseurl_source: spec
  description: Read analysis reports produced by requested presets.
  name: MediaRuntime Media Analysis API
  phrasing_intents:
  - id: getCodeDetections
    intent: Get QR and barcode detections for a job
    question: Where are the QR and barcode detections for my video analysis job?
  - id: getCompatibilityReport
    intent: Get browser and device compatibility for a job
    question: Which browsers and devices does my video work on according to the analysis?
  - id: getMediaReport
    intent: Get the forensic media report for a job
    question: What forensic media analysis was done on my video?
  - id: getClipCandidates
    intent: Get the reviewed-source clip plan for a job
    question: Which transcript ranges are candidates for a clip from my analysis?
  phrasing_ops: 4
  slug: mediaruntime-media-analysis-api
- baseURL: https://mediaruntime.com
  baseurl_source: spec
  description: The four signed terminal webhook events MediaRuntime posts to an account's endpoint (job.completed, job.failed, job.partial, job.rejected); this document has no paths.
  name: MediaRuntime API
  slug: mediaruntime-mediaruntime-api-api
- baseURL: https://mediaruntime.com
  baseurl_source: spec
  description: Read a job's requested moderation verdict.
  name: MediaRuntime Moderation API
  phrasing_intents:
  - id: getModerationResult
    intent: Get a moderation verdict for a job
    question: What did the moderation verdict say for a job?
  phrasing_ops: 1
  slug: mediaruntime-moderation-api
- baseURL: https://mediaruntime.com
  baseurl_source: spec
  description: Manage immutable, account-scoped processing recipes.
  name: MediaRuntime Recipes API
  phrasing_intents:
  - id: listRecipes
    intent: List hosted recipes
    question: Which built-in and account recipes can I use?
  - id: createRecipe
    intent: Create a hosted recipe
    question: How do I create a new recipe for my account?
  - id: archiveRecipe
    intent: Archive a hosted recipe
    question: How do I stop new jobs using a recipe?
  - id: getRecipe
    intent: Get a hosted recipe
    question: What does the latest version of a recipe contain?
  - id: createRecipeVersion
    intent: Add a version to a hosted recipe
    question: How do I add a new version to an existing recipe?
  - id: getRecipeVersion
    intent: Get one recipe version
    question: Can I fetch a specific version of a recipe?
  phrasing_ops: 6
  slug: mediaruntime-recipes-api
- baseURL: https://mediaruntime.com
  baseurl_source: spec
  description: Create a bounded public-sandbox session.
  name: MediaRuntime Sandbox API
  slug: mediaruntime-sandbox-api
- baseURL: https://mediaruntime.com
  baseurl_source: spec
  description: Optional upload targets for local media bytes.
  name: MediaRuntime Uploads API
  phrasing_intents:
  - id: createUploadUrl
    intent: Create a short-lived upload target for media
    question: How do I get a temporary upload target for a local video file?
  phrasing_ops: 1
  slug: mediaruntime-uploads-api
- baseURL: https://mediaruntime.com
  baseurl_source: spec
  description: Configure the account watermark logo.
  name: MediaRuntime Watermarks API
  phrasing_intents:
  - id: confirmWatermarkLogo
    intent: Confirm a watermark logo
    question: How do I save my watermark logo after uploading it?
  - id: createWatermarkLogoUploadUrl
    intent: Create a watermark logo upload target
    question: How do I get a place to upload my watermark logo?
  phrasing_ops: 2
  slug: mediaruntime-watermarks-api
- baseURL: https://mediaruntime.com
  baseurl_source: spec
  description: Retry delivery of signed terminal events.
  name: MediaRuntime Webhooks API
  phrasing_intents:
  - id: retryJobWebhook
    intent: Retry a terminal webhook
    question: How do I resend the signed terminal webhook for a job that already finished?
  phrasing_ops: 1
  slug: mediaruntime-webhooks-api
- baseURL: https://mediaruntime.com
  baseurl_source: spec
  conformant_ops: 2
  description: Browse MediaRuntime character packs and their public previews.
  name: MediaRuntime Marketplace API
  phrasing_intents:
  - id: listMarketplacePacks
    intent: Browse published character packs
    question: Which character packs are published on the marketplace?
  - id: getMarketplacePack
    intent: Get a character pack's details
    question: What are the preview and hosted-runtime allowance for a character pack?
  phrasing_ops: 2
  slug: mediaruntime-marketplace-api
- baseURL: https://mediaruntime.com
  baseurl_source: spec
  description: Configure which activated character packs each application exposes.
  name: MediaRuntime Sticker Collections API
  phrasing_intents:
  - id: listStickerCollections
    intent: List sticker collections
    question: Which sticker collections does my workspace own?
  - id: createStickerCollection
    intent: Create a sticker collection
    question: How do I create a new sticker collection for my workspace?
  - id: archiveStickerCollection
    intent: Archive a sticker collection
    question: How do I stop new use of a sticker collection?
  - id: getStickerCollection
    intent: Get a sticker collection
    question: What packs are enabled in a sticker collection?
  - id: updateStickerCollection
    intent: Rename or restore a sticker collection
    question: Can I rename a sticker collection?
  - id: listStickerCollectionPackBindings
    intent: List pack bindings on a collection
    question: Which packs are bound to a sticker collection?
  - id: enableStickerCollectionActivation
    intent: Enable an existing pack activation in a collection
    question: How do I activate an existing pack in a sticker collection?
  - id: disableStickerCollectionPack
    intent: Disable a pack in a sticker collection
    question: How do I stop a pack from being discovered in a collection?
  phrasing_ops: 9
  slug: mediaruntime-sticker-collections-api
- baseURL: https://mediaruntime.com
  baseurl_source: spec
  description: Search, inspect, and resolve collection-scoped hosted stickers.
  name: MediaRuntime Sticker Runtime API
  phrasing_intents:
  - id: createStickerRuntimeClientToken
    intent: Get a client token for sticker runtime
    question: How do I get a short-lived token to run sticker operations in a collection?
  - id: getCurrentStickerRuntimeUsage
    intent: Check sticker runtime usage
    question: How many sticker operations and bytes have I used this month?
  - id: listRuntimeStickerPacks
    intent: List sticker packs enabled for a collection
    question: Which sticker packs are enabled for new use in a collection?
  - id: searchRuntimeStickers
    intent: Search stickers in a collection
    question: How do I find stickers by keyword in a collection?
  - id: typeaheadRuntimeStickers
    intent: Suggest sticker terms
    question: What sticker terms start with a given prefix in a collection?
  - id: getRuntimeSticker
    intent: Get sticker metadata
    question: What metadata is available for a hosted sticker?
  - id: resolveRuntimeStickerVariant
    intent: Get a URL for a sticker variant
    question: How do I get a short-lived URL for a sticker image?
  phrasing_ops: 7
  slug: mediaruntime-sticker-runtime-api
artifact_total: 46
asyncapis:
- description: ''
  name: Mediaruntime Webhooks
  slug: mediaruntime-webhooks
common:
- group: start
  title: ''
  type: Sandbox
  url: https://mediaruntime.com/sandbox
- group: agent
  href: https://artifacts.apis.io/mediaruntime/agentic-access/mediaruntime-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mediaruntime-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mediaruntime/rules/mediaruntime-rules.yml
  title: ''
  type: Spectral
  url: rules/mediaruntime-rules.yml
- group: design
  href: https://artifacts.apis.io/mediaruntime/json-ld/mediaruntime-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mediaruntime-context.jsonld
- group: design
  href: https://artifacts.apis.io/mediaruntime/vocabulary/mediaruntime-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mediaruntime-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mediaruntime/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mediaruntime/asyncapi/mediaruntime-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mediaruntime-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mediaruntime/data-model/mediaruntime-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mediaruntime-data-model.yml
- group: build
  href: https://artifacts.apis.io/mediaruntime/cli/mediaruntime-cli.yml
  title: ''
  type: CLI
  url: cli/mediaruntime-cli.yml
- group: design
  href: https://artifacts.apis.io/mediaruntime/conventions/mediaruntime-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mediaruntime-conventions.yml
- group: design
  href: https://artifacts.apis.io/mediaruntime/conventions/mediaruntime-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mediaruntime-conventions.yml
- group: design
  href: https://artifacts.apis.io/mediaruntime/errors/mediaruntime-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mediaruntime-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mediaruntime/conformance/mediaruntime-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mediaruntime-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mediaruntime/llms/mediaruntime-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mediaruntime-llms.txt
- group: other
  href: https://artifacts.apis.io/mediaruntime/hosts/mediaruntime-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mediaruntime-hosts.yml
- group: other
  href: https://artifacts.apis.io/mediaruntime/vendors/mediaruntime-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mediaruntime-vendors.yml
- group: build
  href: https://artifacts.apis.io/mediaruntime/packages/mediaruntime-packages.yml
  title: ''
  type: SDKs
  url: packages/mediaruntime-packages.yml
- group: build
  href: https://artifacts.apis.io/mediaruntime/packages/mediaruntime-packages.yml
  title: ''
  type: Packages
  url: packages/mediaruntime-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ericel
- group: docs
  title: ''
  type: Documentation
  url: https://mediaruntime.com/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mediaruntime.com/en/docs/
- group: auth
  href: https://artifacts.apis.io/mediaruntime/authentication/mediaruntime-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mediaruntime-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mediaruntime/security/mediaruntime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mediaruntime-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://mediaruntime.com/en/pricing/
- group: commercial
  href: https://artifacts.apis.io/mediaruntime/plans/mediaruntime-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mediaruntime-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/mediaruntime/capabilities/mediaruntime-capability-edges.yml
  title: MediaRuntime Business Capability Map
  type: CapabilityMap
  url: capabilities/mediaruntime-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://mediaruntime.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mediaruntime.com/docs
- group: agent
  title: ''
  type: LLMsTxt
  url: https://mediaruntime.com/llms.txt
- group: other
  title: ''
  type: APIsJSON
  url: https://mediaruntime.com/apis.json
- group: docs
  title: ''
  type: OpenAPI
  url: https://mediaruntime.com/openapi.json
- group: start
  title: ''
  type: SignUp
  url: https://mediaruntime.com/account?signup=1
- group: start
  title: ''
  type: GettingStarted
  url: https://mediaruntime.com/docs#quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://mediaruntime.com/docs/operations.md
- group: operate
  title: ''
  type: RateLimits
  url: https://mediaruntime.com/docs/operations.md#rate-limits-and-retries
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@mediaruntime/node
- group: build
  title: ''
  type: SDKs
  url: https://pypi.org/project/mediaruntime/
- group: build
  title: ''
  type: CLI
  url: https://www.npmjs.com/package/@mediaruntime/cli
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/ericel/mediaruntime-quickstarts
- group: docs
  title: ''
  type: Docs
  url: https://mediaruntime.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://mediaruntime.com/en/pricing/
- group: company
  title: ''
  type: Blog
  url: https://mediaruntime.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://mediaruntime.com/contact
- group: operate
  title: ''
  type: Support
  url: https://mediaruntime.com/contact
- group: commercial
  title: ''
  type: Legal
  url: https://mediaruntime.com/legal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mediaruntime.com/legal#terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mediaruntime.com/legal#privacy
- group: commercial
  href: https://artifacts.apis.io/mediaruntime/terms/mediaruntime-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mediaruntime-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mediaruntime/privacy/mediaruntime-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mediaruntime-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mediaruntime/eligibility/mediaruntime-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mediaruntime-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mediaruntime/ai-preferences/mediaruntime-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mediaruntime-ai-preferences.yml
created: '2026-08-26'
description: MediaRuntime is an asynchronous media-processing API and hosted sticker runtime for server-side applications, served at https://mediaruntime.com/v1. It publishes two products in its apis.json. The Media API takes video, audio and image jobs (POST /v1/jobs) and returns canonical ZIP bundles through polling or signed terminal webhooks, with presets and account-scoped recipes, moderation verdicts, analysis reports, upload targets and watermarks. The Stickers API configures sticker collections, discovers enabled Hosted Packs, searches stable sticker metadata and resolves short-lived approved asset URLs. The OpenAPI 3.1 contract at https://mediaruntime.com/openapi.json describes 33 paths and 41 operations. Server requests authenticate with an X-API-Key workspace key, and a public sandbox session is available. Official tools are the @mediaruntime/node SDK and @mediaruntime/cli on npm, the mediaruntime Python SDK on PyPI, and a GitHub quickstarts repository.
finops:
- has_sources: true
  method: derived
  name: MediaRuntime Finops
  primary_unit: standard processing job/unit
  service_category: ''
  slug: mediaruntime-finops
  template: false
image: https://mediaruntime.com/og-image.png
json_schemas:
- name: ArchivedRecipeResponse
  property_count: 3
  slug: mediaruntime-archived-recipe-response
- name: CapabilitiesResponse
  property_count: 9
  slug: mediaruntime-capabilities-response
- name: CreateJobRequest
  property_count: 8
  slug: mediaruntime-create-job-request
- name: HostedRecipeListResponse
  property_count: 1
  slug: mediaruntime-hosted-recipe-list-response
- name: HostedRecipeResponse
  property_count: 8
  slug: mediaruntime-hosted-recipe-response
- name: JobListResponse
  property_count: 2
  slug: mediaruntime-job-list-response
- name: JobModerationInfo
  property_count: 10
  slug: mediaruntime-job-moderation-info
- name: JobReportResponse
  property_count: 4
  slug: mediaruntime-job-report-response
- name: JobResponse
  property_count: 7
  slug: mediaruntime-job-response
- name: JobStatusResponse
  property_count: 14
  slug: mediaruntime-job-status-response
- name: RecipeCreateRequest
  property_count: 3
  slug: mediaruntime-recipe-create-request
- name: RecipeVersionCreateRequest
  property_count: 3
  slug: mediaruntime-recipe-version-create-request
- name: SandboxSessionResponse
  property_count: 5
  slug: mediaruntime-sandbox-session-response
- name: UploadUrlRequest
  property_count: 2
  slug: mediaruntime-upload-url-request
- name: UploadUrlResponse
  property_count: 3
  slug: mediaruntime-upload-url-response
- name: WatermarkLogoConfirmRequest
  property_count: 4
  slug: mediaruntime-watermark-logo-confirm-request
- name: WatermarkLogoResponse
  property_count: 4
  slug: mediaruntime-watermark-logo-response
- name: WatermarkLogoUploadUrlRequest
  property_count: 1
  slug: mediaruntime-watermark-logo-upload-url-request
- name: WebhookRetryResponse
  property_count: 4
  slug: mediaruntime-webhook-retry-response
jsonld:
- class_count: 105
  name: Mediaruntime Context
  property_count: 302
  slug: mediaruntime-context
layout: provider
modified: '2026-09-16'
name: MediaRuntime
nav: Providers
network: true
overview: 'MediaRuntime publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Media API, Stickers API, Discovery API, and 13 more. Tagged areas include Media Processing, Video, Audio, Runtime, and Video Encoding.


  The MediaRuntime catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MediaRuntime''s developer surface includes sandbox, CLI, documentation, API reference, authentication, pricing, signup flow, and 44 more developer resources.'
plans:
- name: MediaRuntime Plans Pricing
  plan_count: 3
  slug: mediaruntime-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: MediaRuntime API Rules
  rule_count: 15
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 3
  slug: mediaruntime-rules
score:
  band: exemplar
  composite: 66.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.93
  coverage:
    artifact_dirs: 40
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 85.6
    developer_ergonomics: 90.1
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 66.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 92.9
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mediaruntime/mediaruntime-2026-09-02T150453.png
security:
- kind: authentication
  name: MediaRuntime Authentication
  slug: mediaruntime-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: MediaRuntime Domain Security
  slug: mediaruntime-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: mediaruntime-create-and-enable-sticker-collection
  slug: mediaruntime-create-and-enable-sticker-collection
  url: https://artifacts.apis.io/mediaruntime/skills/mediaruntime-create-and-enable-sticker-collection.md
- name: mediaruntime-create-and-retrieve-job
  slug: mediaruntime-create-and-retrieve-job
  url: https://artifacts.apis.io/mediaruntime/skills/mediaruntime-create-and-retrieve-job.md
- name: mediaruntime-fetch-sticker
  slug: mediaruntime-fetch-sticker
  url: https://artifacts.apis.io/mediaruntime/skills/mediaruntime-fetch-sticker.md
slug: mediaruntime
tags:
- Media Processing
- Video
- Audio
- Runtime
- Video Encoding
- Audio Processing
- Image Processing
- Content Moderation
- Media API
- Asynchronous Processing
website: https://mediaruntime.com
---
