---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 133
  human_in_the_loop: 5
  name: Ditto Audio Agentic Access
  operation_count: 248
  slug: ditto-audio-agentic-access
  summary_line: 248 operations · 133 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: Admin — generic DB browser
  name: Ditto Audio Admin/db API
  slug: ditto-audio-admin-db-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: Admin — inspect & manage inference jobs
  name: Ditto Audio Admin/inference API
  slug: ditto-audio-admin-inference-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: Admin — manage voice models & uploads
  name: Ditto Audio Admin/models API
  slug: ditto-audio-admin-models-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: Create, rename & revoke the bearer keys used on /v1/audio/*
  name: Ditto Audio API Keys API
  slug: ditto-audio-api-keys-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: THE public inference API — streaming text→speech, the voice catalogue & the supported languages. Authenticate with an API key.
  name: Ditto Audio Audio API
  slug: ditto-audio-audio-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: Sign up, sign in (email + Google), email verification & password reset
  name: Ditto Audio Auth API
  slug: ditto-audio-auth-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: Content-addressed rendered-audio chunk store (the reader backend’s S3 cache)
  name: Ditto Audio Chunks API
  slug: ditto-audio-chunks-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: The machine-readable OpenAPI documents these docs are generated from
  name: Ditto Audio Docs API
  slug: ditto-audio-docs-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: The favorites API from Ditto Audio — 2 operation(s) for favorites.
  name: Ditto Audio Favorites API
  slug: ditto-audio-favorites-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: Service liveness probe
  name: Ditto Audio Health API
  slug: ditto-audio-health-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: The pure text+model→audio inference service — stateless, no book/persistence awareness
  name: Ditto Audio Inference API
  slug: ditto-audio-inference-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: The license (native client) API from Ditto Audio — 3 operation(s) for license (native client).
  name: Ditto Audio license (native client) API
  slug: ditto-audio-license-native-client-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: ditto-native desktop app — license activation & heartbeat
  name: Ditto Audio Licenses API
  slug: ditto-audio-licenses-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: Voice-model catalog — browse, download & upload custom voices
  name: Ditto Audio Models API
  slug: ditto-audio-models-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: The oauth API from Ditto Audio — 10 operation(s) for oauth.
  name: Ditto Audio OAuth API
  slug: ditto-audio-oauth-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: Distributed render offload — nodes, jobs, assignments & live presence
  name: Ditto Audio Pre Render API
  slug: ditto-audio-pre-render-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: The pre-render-cloud API from Ditto Audio — 6 operation(s) for pre-render-cloud.
  name: Ditto Audio Pre Render Cloud API
  slug: ditto-audio-pre-render-cloud-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: Desktop products — the Ditto app & DAW plugins as one-time purchases; unlocked by any active plan too
  name: Ditto Audio Products API
  slug: ditto-audio-products-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: Audiobooks — persist a book, render its narration in the background, stream the result
  name: Ditto Audio Reader API
  slug: ditto-audio-reader-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: ditto-native desktop app — update channels & release manifests
  name: Ditto Audio Releases API
  slug: ditto-audio-releases-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: WebRTC signaling & TURN credentials (distributed render offload)
  name: Ditto Audio Rtc API
  slug: ditto-audio-rtc-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: The web studio’s private per-user library of finished renders & conversions
  name: Ditto Audio Studio API
  slug: ditto-audio-studio-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: Cloud plans, checkout & billing (Stripe)
  name: Ditto Audio Subscription API
  slug: ditto-audio-subscription-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: Reader cloud sync — settings, push/pull delta
  name: Ditto Audio Sync API
  slug: ditto-audio-sync-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: Reader cloud sync — bookmarks, annotations, models, audio
  name: Ditto Audio Sync/data API
  slug: ditto-audio-sync-data-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: Reader cloud sync — books, reading progress, file backup
  name: Ditto Audio Sync/library API
  slug: ditto-audio-sync-library-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: Voice-model training / cloning jobs
  name: Ditto Audio Training API
  slug: ditto-audio-training-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: The update (native client) API from Ditto Audio — 3 operation(s) for update (native client).
  name: Ditto Audio update (native client) API
  slug: ditto-audio-update-native-client-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: Your own API usage & analytics — totals, time series and recent requests
  name: Ditto Audio Usage API
  slug: ditto-audio-usage-api
- baseURL: https://ditto.audio/v1
  baseurl_source: declared
  description: Account profile & management
  name: Ditto Audio Users API
  slug: ditto-audio-users-api
artifact_total: 103
common:
- group: other
  href: https://artifacts.apis.io/ditto-audio/capabilities/ditto-audio-capability-edges.yml
  title: Ditto Audio Business Capability Map
  type: CapabilityMap
  url: capabilities/ditto-audio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ditto-audio/agentic-access/ditto-audio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ditto-audio-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ditto-audio/plans/ditto-audio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ditto-audio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ditto-audio/rules/ditto-audio-rules.yml
  title: ''
  type: Spectral
  url: rules/ditto-audio-rules.yml
- group: design
  href: https://artifacts.apis.io/ditto-audio/json-ld/ditto-audio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ditto-audio-context.jsonld
- group: design
  href: https://artifacts.apis.io/ditto-audio/vocabulary/ditto-audio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ditto-audio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ditto-audio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ditto-audio/data-model/ditto-audio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ditto-audio-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ditto-audio/authentication/ditto-audio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ditto-audio-authentication.yml
- group: design
  href: https://artifacts.apis.io/ditto-audio/errors/ditto-audio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ditto-audio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ditto-audio/conformance/ditto-audio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ditto-audio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ditto-audio/well-known/ditto-audio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ditto-audio-well-known.yml
- group: other
  href: https://artifacts.apis.io/ditto-audio/hosts/ditto-audio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ditto-audio-hosts.yml
- group: other
  href: https://artifacts.apis.io/ditto-audio/vendors/ditto-audio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ditto-audio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ditto.audio/terms
- group: operate
  title: ''
  type: Support
  url: https://ditto.audio/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ditto.audio/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ditto.audio/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://ditto.audio/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ditto.audio/docs/reference
- group: auth
  href: https://artifacts.apis.io/ditto-audio/security/ditto-audio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ditto-audio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ditto.audio/
created: '2026-11-05'
description: 'ditto-audio is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
finops:
- has_sources: true
  method: derived
  name: Ditto Audio Finops
  primary_unit: subscription
  service_category: ''
  slug: ditto-audio-finops
  template: false
image: https://ditto.audio/share/ditto.png?v=8622417a52
json_schemas:
- name: ActivateLicenseDto
  property_count: 6
  slug: ditto-audio-activate-license-dto
- name: CheckInDto
  property_count: 0
  slug: ditto-audio-check-in-dto
- name: CheckoutDto
  property_count: 0
  slug: ditto-audio-checkout-dto
- name: ChunkConfirmDto
  property_count: 0
  slug: ditto-audio-chunk-confirm-dto
- name: ChunkLookupDto
  property_count: 0
  slug: ditto-audio-chunk-lookup-dto
- name: ChunkUploadUrlDto
  property_count: 0
  slug: ditto-audio-chunk-upload-url-dto
- name: ClaimAssignmentDto
  property_count: 0
  slug: ditto-audio-claim-assignment-dto
- name: CloudChunkConfirmDto
  property_count: 0
  slug: ditto-audio-cloud-chunk-confirm-dto
- name: CloudChunkUploadUrlDto
  property_count: 0
  slug: ditto-audio-cloud-chunk-upload-url-dto
- name: CloudConfirmAssignmentDto
  property_count: 0
  slug: ditto-audio-cloud-confirm-assignment-dto
- name: CloudFailAssignmentDto
  property_count: 0
  slug: ditto-audio-cloud-fail-assignment-dto
- name: CompleteCallbackDto
  property_count: 0
  slug: ditto-audio-complete-callback-dto
- name: ConfirmAssignmentDto
  property_count: 0
  slug: ditto-audio-confirm-assignment-dto
- name: ConfirmBlobDto
  property_count: 2
  slug: ditto-audio-confirm-blob-dto
- name: ConfirmSourceDto
  property_count: 2
  slug: ditto-audio-confirm-source-dto
- name: ConfirmStudioRenderDto
  property_count: 0
  slug: ditto-audio-confirm-studio-render-dto
- name: CreateApiKeyDto
  property_count: 3
  slug: ditto-audio-create-api-key-dto
- name: CreateAudioBatchDto
  property_count: 11
  slug: ditto-audio-create-audio-batch-dto
- name: CreateCustomVoiceDto
  property_count: 13
  slug: ditto-audio-create-custom-voice-dto
- name: CreateJobDto
  property_count: 0
  slug: ditto-audio-create-job-dto
- name: CreateLicenseDto
  property_count: 5
  slug: ditto-audio-create-license-dto
- name: CreateReleaseAssetDto
  property_count: 8
  slug: ditto-audio-create-release-asset-dto
- name: CreateReleaseDto
  property_count: 6
  slug: ditto-audio-create-release-dto
- name: CreateRenderDto
  property_count: 3
  slug: ditto-audio-create-render-dto
- name: CreateStudioRenderDto
  property_count: 0
  slug: ditto-audio-create-studio-render-dto
- name: CreateTrainingJobDto
  property_count: 0
  slug: ditto-audio-create-training-job-dto
- name: CreateVoiceModelDto
  property_count: 24
  slug: ditto-audio-create-voice-model-dto
- name: DeactivateLicenseDto
  property_count: 2
  slug: ditto-audio-deactivate-license-dto
- name: EndDto
  property_count: 0
  slug: ditto-audio-end-dto
- name: EntitlementDto
  property_count: 0
  slug: ditto-audio-entitlement-dto
- name: GoogleAuthDto
  property_count: 1
  slug: ditto-audio-google-auth-dto
- name: GoogleCodeAuthDto
  property_count: 4
  slug: ditto-audio-google-code-auth-dto
- name: HeartbeatDto
  property_count: 3
  slug: ditto-audio-heartbeat-dto
- name: HeartbeatNodeDto
  property_count: 0
  slug: ditto-audio-heartbeat-node-dto
- name: InferenceHeartbeatDto
  property_count: 0
  slug: ditto-audio-inference-heartbeat-dto
- name: LoginDto
  property_count: 2
  slug: ditto-audio-login-dto
- name: PresignBlobDto
  property_count: 3
  slug: ditto-audio-presign-blob-dto
- name: PresignSourceDto
  property_count: 3
  slug: ditto-audio-presign-source-dto
- name: ProductCheckoutDto
  property_count: 0
  slug: ditto-audio-product-checkout-dto
- name: ProgressCallbackDto
  property_count: 0
  slug: ditto-audio-progress-callback-dto
- name: RegisterDto
  property_count: 3
  slug: ditto-audio-register-dto
- name: RenameApiKeyDto
  property_count: 1
  slug: ditto-audio-rename-api-key-dto
- name: RenameStudioRenderDto
  property_count: 0
  slug: ditto-audio-rename-studio-render-dto
- name: ResetPasswordDto
  property_count: 2
  slug: ditto-audio-reset-password-dto
- name: SpeechBatchDto
  property_count: 9
  slug: ditto-audio-speech-batch-dto
- name: SpeechDto
  property_count: 9
  slug: ditto-audio-speech-dto
- name: StartDto
  property_count: 0
  slug: ditto-audio-start-dto
- name: SyncInventoryDto
  property_count: 3
  slug: ditto-audio-sync-inventory-dto
- name: SyncPushDto
  property_count: 7
  slug: ditto-audio-sync-push-dto
- name: UpdateBookDto
  property_count: 9
  slug: ditto-audio-update-book-dto
- name: UpdateProfileDto
  property_count: 1
  slug: ditto-audio-update-profile-dto
- name: UpdateProgressDto
  property_count: 6
  slug: ditto-audio-update-progress-dto
- name: UpdateSettingsDto
  property_count: 2
  slug: ditto-audio-update-settings-dto
- name: UpdateVoiceModelDto
  property_count: 24
  slug: ditto-audio-update-voice-model-dto
- name: UpsertAnnotationDto
  property_count: 12
  slug: ditto-audio-upsert-annotation-dto
- name: UpsertAudioChunkDto
  property_count: 9
  slug: ditto-audio-upsert-audio-chunk-dto
- name: UpsertAudiobookDto
  property_count: 7
  slug: ditto-audio-upsert-audiobook-dto
- name: UpsertBookmarkDto
  property_count: 9
  slug: ditto-audio-upsert-bookmark-dto
- name: UpsertModelRefDto
  property_count: 5
  slug: ditto-audio-upsert-model-ref-dto
- name: UpsertProgressDto
  property_count: 7
  slug: ditto-audio-upsert-progress-dto
- name: VerifyEmailDto
  property_count: 1
  slug: ditto-audio-verify-email-dto
jsonld:
- class_count: 54
  name: Ditto Audio Context
  property_count: 124
  slug: ditto-audio-context
layout: provider
modified: '2026-11-05'
name: Ditto Audio
nav: Providers
network: true
overview: 'Ditto Audio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Admin/db API, Admin/inference API, Admin/models API, and 27 more. Tagged areas include Text-to-Speech, Voice Plugins, Audiobooks, Neural Voice, and On-Device AI.


  The Ditto Audio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ditto Audio''s developer surface includes authentication, support, pricing, documentation, API reference, and 17 more developer resources.'
plans:
- name: Ditto Audio Plans Pricing
  plan_count: 4
  slug: ditto-audio-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Ditto Audio API Rules
  rule_count: 49
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 10
  slug: ditto-audio-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 40.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.75
  coverage:
    artifact_dirs: 26
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 56.6
    developer_ergonomics: 34.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 43.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Ditto Audio Authentication
  slug: ditto-audio-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ditto Audio Domain Security
  slug: ditto-audio-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: ditto-audio-create-custom-voice
  slug: ditto-audio-create-custom-voice
  url: https://artifacts.apis.io/ditto-audio/skills/ditto-audio-create-custom-voice.md
- name: ditto-audio-create-model-with-files
  slug: ditto-audio-create-model-with-files
  url: https://artifacts.apis.io/ditto-audio/skills/ditto-audio-create-model-with-files.md
- name: ditto-audio-products-download
  slug: ditto-audio-products-download
  url: https://artifacts.apis.io/ditto-audio/skills/ditto-audio-products-download.md
- name: ditto-audio-subscribe-to-tier
  slug: ditto-audio-subscribe-to-tier
  url: https://artifacts.apis.io/ditto-audio/skills/ditto-audio-subscribe-to-tier.md
- name: ditto-audio-upload-and-render-audiobook
  slug: ditto-audio-upload-and-render-audiobook
  url: https://artifacts.apis.io/ditto-audio/skills/ditto-audio-upload-and-render-audiobook.md
slug: ditto-audio
tags:
- Text-to-Speech
- Voice Plugins
- Audiobooks
- Neural Voice
- On-Device AI
website: https://ditto.audio/
---
