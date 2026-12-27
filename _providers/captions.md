---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 5
  name: Captions Agentic Access
  operation_count: 37
  slug: captions-agentic-access
  summary_line: 37 operations · 21 acting · 5 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.mirage.app
  baseurl_source: declared
  description: The Audio API from Captions — 1 operation(s) for audio.
  name: Captions Audio API
  phrasing_intents:
  - id: generate_text_to_speech_v1_audio_text_to_speech__voice_id__post
    intent: Generate speech from text synchronously
    question: How do I turn a script into spoken audio with a specific voice?
  phrasing_ops: 1
  slug: captions-audio-api
- baseURL: https://api.mirage.app
  baseurl_source: declared
  description: The health API from Captions — 1 operation(s) for health.
  name: Captions Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check the service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: captions-health-api
- baseURL: https://api.mirage.app
  baseurl_source: declared
  description: The internal API from Captions — 8 operation(s) for internal.
  name: Captions Internal API
  phrasing_intents:
  - id: purge_retention_internal_retention_purge_post
    intent: Purge retention records
    question: How do I run a retention purge pass for Mirage?
  - id: create_api_key_internal_api_keys_generate_post
    intent: Create an API key for a user
    question: How do I generate a new API key for a user?
  - id: revoke_api_key_internal_api_keys__key_id__post
    intent: Revoke an API key
    question: How do I revoke a user's API key?
  - id: list_user_api_keys_internal_api_keys_user__user_id__get
    intent: List a user's API keys
    question: Which API keys does a user have?
  - id: create_rate_limit_override_internal_rate_limits_overrides_post
    intent: Create a rate limit override
    question: How do I raise the rate limits for an org or user?
  - id: list_rate_limit_overrides_internal_rate_limits_overrides_get
    intent: List rate limit overrides
    question: What rate limit overrides are in place?
  - id: get_rate_limit_override_internal_rate_limits_overrides__identifier__get
    intent: Get a rate limit override
    question: What limits does a particular rate limit override set?
  - id: update_rate_limit_override_internal_rate_limits_overrides__identifier__put
    intent: Update a rate limit override
    question: How do I raise the token refill rate on an existing override?
  phrasing_ops: 10
  slug: captions-internal-api
- baseURL: https://api.mirage.app
  baseurl_source: declared
  description: The Meta Text Overlays API from Captions — 2 operation(s) for meta text overlays.
  name: Captions Meta Text Overlays API
  phrasing_intents:
  - id: create_meta_text_overlay_v1_meta_text_overlays_post
    intent: Overlay text on a video
    question: How do I put captions or text on a video with AI?
  - id: get_meta_text_overlay_v1_meta_text_overlays__text_overlay_id__get
    intent: Get a text overlay
    question: What text and font did a video overlay use?
  phrasing_ops: 2
  slug: captions-meta-text-overlays-api
- baseURL: https://api.mirage.app
  baseurl_source: declared
  description: The root API from Captions — 1 operation(s) for root.
  name: Captions Root API
  phrasing_intents:
  - id: root__get
    intent: Get the API root
    question: What does the API root return?
  phrasing_ops: 1
  slug: captions-root-api
- baseURL: https://api.mirage.app
  baseurl_source: declared
  description: The Video Captions API from Captions — 3 operation(s) for video captions.
  name: Captions Video Captions API
  phrasing_intents:
  - id: create_captioned_video_v1_videos_captions_post
    intent: Add captions to a video
    question: How do I generate a captioned video from my own footage?
  - id: list_caption_templates_v1_videos_captions_templates_get
    intent: List caption style templates
    question: What caption styles can I use when captioning a video?
  - id: get_caption_template_v1_videos_captions_templates__template_id__get
    intent: Get a caption style template
    question: What does a specific caption template look like?
  phrasing_ops: 3
  slug: captions-video-captions-api
- baseURL: https://api.mirage.app
  baseurl_source: declared
  description: The Videos API from Captions — 3 operation(s) for videos.
  name: Captions Videos API
  phrasing_intents:
  - id: create_video_generation_v1_videos_post
    intent: Generate a video from audio
    question: How do I generate a video from a driving audio file?
  - id: list_videos_v1_videos_get
    intent: List my generated videos
    question: Which videos have I generated with Mirage?
  - id: get_video_status_v1_videos__video_id__get
    intent: Check a video's status
    question: Has my generated video finished processing?
  - id: get_video_content_v1_videos__video_id__content_get
    intent: Download a generated video
    question: How do I download the finished video?
  phrasing_ops: 4
  slug: captions-videos-api
- baseURL: https://api.mirage.app
  baseurl_source: declared
  description: Generate UGC-style AI advertising videos using AI creators
  name: Captions AI Ads API
  phrasing_intents:
  - id: submitAdsJob
    intent: Generate a UGC-style AI ad video
    question: How do I create a UGC-style AI ad video with a script and media?
  - id: pollAdsJob
    intent: Check an AI ad video job
    question: Has my AI ad video finished generating?
  phrasing_ops: 2
  slug: captions-ai-ads-api
- baseURL: https://api.mirage.app
  baseurl_source: declared
  description: Generate talking-head videos using community AI avatars or AI Twins
  name: Captions AI Creator API
  phrasing_intents:
  - id: listCreators
    intent: List AI Creators (avatars)
    question: Which community avatars can I use for talking-head videos?
  - id: submitCreatorJob
    intent: Generate a talking-head video with an avatar
    question: How do I generate a talking-head video with an AI Creator avatar?
  - id: pollCreatorJob
    intent: Check an avatar video job
    question: Has my talking-head video finished generating?
  phrasing_ops: 3
  slug: captions-ai-creator-api
- baseURL: https://api.mirage.app
  baseurl_source: declared
  description: The Catalog API from Captions — 2 operation(s) for catalog.
  name: Captions Catalog API
  phrasing_intents:
  - id: list_avatars_v1_avatars_get
    intent: List AI avatar characters
    question: Which AI avatar characters can I use in Mirage?
  - id: list_voices_v1_voices_get
    intent: List AI voice characters
    question: Which AI voices are available for my video?
  phrasing_ops: 2
  slug: captions-catalog-api
- baseURL: https://api.mirage.app
  baseurl_source: declared
  description: The internal-fal API from Captions — 5 operation(s) for internal-fal.
  name: Captions Internal Fal API
  phrasing_intents:
  - id: submit_fal_reference_to_video_internal_fal_videos_reference_to_video_post
    intent: Generate a video from an audio reference
    question: How do I generate a video from an audio file and an actor?
  - id: submit_fal_text_to_video_internal_fal_videos_text_to_video_post
    intent: Generate a video from a script
    question: How do I turn a script into a video with a specific actor?
  - id: get_fal_video_status_internal_fal_videos__video_id__get
    intent: Check a generated video's status
    question: Has my generated video finished yet?
  - id: cancel_fal_video_internal_fal_videos__video_id__cancel_post
    intent: Cancel a video generation
    question: How do I stop a video generation that is still running?
  - id: acknowledge_fal_video_delivered_internal_fal_videos__video_id__delivered_post
    intent: Mark a generated video as delivered
    question: How do I confirm a generated video was received?
  phrasing_ops: 5
  slug: captions-internal-fal-api
- baseURL: https://api.mirage.app
  baseurl_source: declared
  description: The Videos v2 API from Captions — 2 operation(s) for videos v2.
  name: Captions Videos v2 API
  phrasing_intents:
  - id: create_video_v2_videos_post
    intent: Generate a video from a script or audio
    question: How do I generate a video from a script and an avatar?
  - id: list_videos_v2_videos_get
    intent: List my generated videos
    question: Which videos have I generated with Mirage?
  - id: get_video_v2_videos__video_id__get
    intent: Check a video's status or download it
    question: Has my generated video finished processing?
  phrasing_ops: 3
  slug: captions-videos-v2-api
artifact_total: 68
collections:
- collection_type: open
  name: Captions AI Creator & AI Ads API
  slug: open-captions-ai-ads-api
- collection_type: open
  name: Captions & AI Ads AI Creator API
  slug: open-captions-ai-creator-api
- collection_type: open
  name: Mirage Video Audio API
  slug: open-captions-audio-api
- collection_type: open
  name: Mirage Video Audio health API
  slug: open-captions-health-api
- collection_type: open
  name: Mirage Video Audio internal API
  slug: open-captions-internal-api
- collection_type: open
  name: Mirage Video Audio Meta Text Overlays API
  slug: open-captions-meta-text-overlays-api
- collection_type: open
  name: Mirage Video Audio root API
  slug: open-captions-root-api
- collection_type: open
  name: Mirage Video Audio Video Captions API
  slug: open-captions-video-captions-api
- collection_type: open
  name: Mirage Video Audio Videos API
  slug: open-captions-videos-api
common:
- group: commercial
  href: https://artifacts.apis.io/captions/plans/captions-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/captions-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/captions/rules/captions-rules.yml
  title: ''
  type: Spectral
  url: rules/captions-rules.yml
- group: design
  href: https://artifacts.apis.io/captions/rules/captions-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/captions-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/captions/json-ld/captions-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/captions-context.jsonld
- group: operate
  href: https://artifacts.apis.io/captions/changelog/captions-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/captions-changelog.yml
- group: design
  href: https://artifacts.apis.io/captions/conventions/captions-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/captions-conventions.yml
- group: agent
  href: https://artifacts.apis.io/captions/well-known/captions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/captions-well-known.yml
- group: other
  href: https://artifacts.apis.io/captions/hosts/captions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/captions-hosts.yml
- group: build
  href: https://artifacts.apis.io/captions/integrations/captions-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/captions-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/captions/vendors/captions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/captions-vendors.yml
- group: other
  href: https://artifacts.apis.io/captions/capabilities/captions-capability-edges.yml
  title: Captions Business Capability Map
  type: CapabilityMap
  url: capabilities/captions-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/captions/overlays/captions-mirage-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/captions-mirage-overlay.yaml
- group: start
  title: ''
  type: Portal
  url: https://platform.mirage.app/
- group: docs
  title: ''
  type: Documentation
  url: https://captions.ai/help/docs/api/overview
- group: docs
  title: ''
  type: APIReference
  url: https://captions.ai/help/api-reference
- group: company
  title: ''
  type: Website
  url: https://captions.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://captions.ai/help
- group: operate
  title: ''
  type: Support
  url: https://captions.ai/help
- group: company
  title: ''
  type: Blog
  url: https://captions.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://captions.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://captions.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mirage.app/legal/captions-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mirage.app/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/captions-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://mirage.statuspage.io
- group: auth
  title: ''
  type: Compliance
  url: https://captions.ai/solutions/enterprise
- group: agent
  href: https://artifacts.apis.io/captions/llms/captions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/captions-llms.txt
- group: auth
  href: https://artifacts.apis.io/captions/authentication/captions-authentication.yml
  title: ''
  type: Authentication
  url: authentication/captions-authentication.yml
- group: design
  href: https://artifacts.apis.io/captions/conventions/captions-conventions.yml
  title: ''
  type: Conventions
  url: conventions/captions-conventions.yml
- group: design
  href: https://artifacts.apis.io/captions/errors/captions-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/captions-problem-types.yml
- group: design
  href: https://artifacts.apis.io/captions/lifecycle/captions-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/captions-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/captions/data-model/captions-data-model.yml
  title: ''
  type: DataModel
  url: data-model/captions-data-model.yml
- group: design
  href: https://artifacts.apis.io/captions/conformance/captions-conformance.yml
  title: ''
  type: Conformance
  url: conformance/captions-conformance.yml
- group: auth
  href: https://artifacts.apis.io/captions/security/captions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/captions-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/captions/mcp/captions-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/captions-mcp.yml
- group: agent
  href: https://artifacts.apis.io/captions/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/captions/agentic-access/captions-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/captions-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/captions/plans/captions-plans.yml
  title: ''
  type: Plans
  url: plans/captions-plans.yml
- group: other
  title: ''
  type: X
  url: https://x.com/getcaptionsapp
- group: operate
  title: ''
  type: ChangeLog
  url: https://captions.ai/help/whats-new
- group: operate
  href: https://artifacts.apis.io/captions/rate-limits/captions-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/captions-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/captions/finops/captions-finops.yml
  title: ''
  type: FinOps
  url: finops/captions-finops.yml
- group: design
  href: https://artifacts.apis.io/captions/vocabulary/captions-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/captions-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/captions/json-ld/captions-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/captions-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/captions/terms/captions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/captions-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/captions/privacy/captions-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/captions-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/captions/compliance/captions-compliance.yml
  title: ''
  type: Attestations
  url: compliance/captions-compliance.yml
- group: other
  href: https://artifacts.apis.io/captions/eligibility/captions-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/captions-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/captions/ai-preferences/captions-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/captions-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/captions/data-license/captions-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/captions-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://captions.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://captions.ai/.well-known/skills/index.json
created: '2026-07-17'
description: 'Captions is an AI video editor and generator built by Mirage, an AI research company headquartered in New York City. The consumer and enterprise apps automate the most time-consuming parts of video production — cutting scenes, adding B-roll, inserting music and sound effects, generating and styling captions, dubbing into 30+ languages, correcting eye contact, and generating entirely new videos from a text prompt or a selfie via AI Avatars, AI Actors, and AI Twins. The Mirage Video API (api.mirage.app) exposes this pipeline to developers: asynchronous AI video generation, adding stylized captions to videos, caption-template discovery, text-to-speech audio, and meta text overlays. Authentication is a simple x-api-key header, keys are minted in the Mirage platform dashboard, and long-running jobs are polled for status.'
examples:
- key_count: 5
  name: Captions Add Captions Example
  slug: captions-add-captions-example
- key_count: 6
  name: Captions Creator Submit Example
  slug: captions-creator-submit-example
- key_count: 6
  name: Captions Generate Video Example
  slug: captions-generate-video-example
finops:
- has_sources: false
  method: generated
  name: Captions Finops
  primary_unit: ''
  service_category: ''
  slug: captions-finops
  template: true
image: https://captions.ai/logo256.png
json_schemas:
- name: AdsSubmitRequest
  property_count: 5
  slug: captions-ads-submit-request
- name: ApiKeyInfo
  property_count: 6
  slug: captions-api-key-info
- name: Body_create_captioned_video_v1_videos_captions_post
  property_count: 3
  slug: captions-body-create-captioned-video-v1-videos-captions-post
- name: Body_create_meta_text_overlay_v1_meta_text_overlays_post
  property_count: 8
  slug: captions-body-create-meta-text-overlay-v1-meta-text-overlays-post
- name: Body_create_video_generation_v1_videos_post
  property_count: 4
  slug: captions-body-create-video-generation-v1-videos-post
- name: MACaptionTemplate
  property_count: 5
  slug: captions-caption-template
- name: CatalogPage[PublicAvatar]
  property_count: 3
  slug: captions-catalog-page-public-avatar
- name: CatalogPage[PublicVoice]
  property_count: 3
  slug: captions-catalog-page-public-voice
- name: CreateApiKeyResponse
  property_count: 2
  slug: captions-create-api-key-response
- name: CreatorJobPollResponse
  property_count: 4
  slug: captions-creator-job
- name: CreatorListResponse
  property_count: 2
  slug: captions-creator-list-response
- name: CreatorSubmitRequest
  property_count: 4
  slug: captions-creator-submit-request
- name: FalBridgeLifecycleResponse
  property_count: 1
  slug: captions-fal-bridge-lifecycle-response
- name: FalBridgeReferenceToVideoRequest
  property_count: 4
  slug: captions-fal-bridge-reference-to-video-request
- name: FalBridgeStatusResponse
  property_count: 7
  slug: captions-fal-bridge-status-response
- name: FalBridgeSubmitResponse
  property_count: 3
  slug: captions-fal-bridge-submit-response
- name: FalBridgeTextToVideoRequest
  property_count: 4
  slug: captions-fal-bridge-text-to-video-request
- name: MACaptionTemplateList
  property_count: 3
  slug: captions-macaption-template-list
- name: MACaptionTemplate
  property_count: 5
  slug: captions-macaption-template
- name: MAVideo
  property_count: 14
  slug: captions-mavideo
- name: MetaTextOverlay
  property_count: 7
  slug: captions-meta-text-overlay
- name: MirageVideoAPIV2Video
  property_count: 9
  slug: captions-mirage-video-apiv2-video
- name: PollRequest
  property_count: 1
  slug: captions-poll-request
- name: PollResponse
  property_count: 3
  slug: captions-poll-response
- name: RateLimitOverrideCreateRequest
  property_count: 3
  slug: captions-rate-limit-override-create-request
- name: RateLimitOverrideResponse
  property_count: 7
  slug: captions-rate-limit-override-response
- name: RateLimitOverrideUpdateRequest
  property_count: 2
  slug: captions-rate-limit-override-update-request
- name: RetentionPurgeResponse
  property_count: 4
  slug: captions-retention-purge-response
- name: SubmitResponse
  property_count: 1
  slug: captions-submit-response
- name: TTSRequest
  property_count: 2
  slug: captions-ttsrequest
- name: MAVideo
  property_count: 12
  slug: captions-video
jsonld:
- class_count: 3
  name: Captions Context
  property_count: 31
  slug: captions-context
layout: provider
modified: '2026-08-08'
name: Captions
nav: Providers
network: true
overview: 'Captions publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Audio API, Health API, Internal API, and 9 more. Tagged areas include Company, Video, Artificial Intelligence, Video Editing, and Video Generation.


  The Captions catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Captions'' developer surface includes changelog, developer portal, documentation, API reference, getting-started guide, support, engineering blog, and 45 more developer resources.'
plans:
- name: Captions Plans Pricing
  plan_count: 6
  slug: captions-plans-pricing
- name: Captions Plans
  plan_count: 5
  slug: captions-plans
random_paper: 25
rate_limits:
- limit_count: 6
  name: Captions Rate Limits
  slug: captions-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Captions — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: captions-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Captions API Rules
  rule_count: 56
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 9
  slug: captions-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 17.9
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.62
  coverage:
    artifact_dirs: 46
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 45.5
    contract_quality: 65.6
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 16.7
      derived: 0
      marker_coverage: 83.3
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/captions/captions-2026-07-25T204454.png
security:
- kind: authentication
  name: Captions Authentication
  slug: captions-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Captions Domain Security
  slug: captions-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: add-stylized-captions-to-a-video
  slug: captions-add-captions
  url: https://artifacts.apis.io/captions/skills/captions-add-captions.md
- name: generate-an-ai-avatar-video-and-retrieve-the-result
  slug: captions-generate-avatar-video
  url: https://artifacts.apis.io/captions/skills/captions-generate-avatar-video.md
- name: synthesize-speech-audio-from-text
  slug: captions-text-to-speech
  url: https://artifacts.apis.io/captions/skills/captions-text-to-speech.md
slug: captions
tags:
- Company
- Video
- Artificial Intelligence
- Video Editing
- Video Generation
- Captions
- Subtitles
- Text-to-Speech
- AI Avatars
- Content Creation
- Media
- Machine Learning
website: https://captions.ai
---
