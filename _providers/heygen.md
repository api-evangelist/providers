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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 1
  name: HeyGen Agentic Access
  operation_count: 53
  slug: heygen-agentic-access
  summary_line: 53 operations · 30 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The HeyGen REST API exposes video generation, avatar management, text-to-speech (Starfish), video translation, and lipsync capabilities. It supports avatar videos generated from a single text prompt v
  name: HeyGen API
  slug: heygen-api
- baseURL: https://api.heygen.com/v3
  baseurl_source: declared
  description: Quota and account information endpoints.
  name: HeyGen Account API
  phrasing_intents:
  - id: get-remaining-quota-v2
    intent: Check my remaining video generation quota
    question: How many HeyGen video generations do I have left on my plan?
  - id: get-current-user-information
    intent: Get my HeyGen user account details
    question: Which HeyGen account am I signed in to?
  phrasing_ops: 2
  slug: heygen-account-api
- baseURL: https://api.heygen.com/v3
  baseurl_source: declared
  description: Asset upload endpoints.
  name: HeyGen Assets API
  phrasing_intents:
  - id: upload-asset
    intent: Upload a media file to my account
    question: How do I upload a video or image so I can reuse it in my videos?
  phrasing_ops: 1
  slug: heygen-assets-api
- baseURL: https://api.heygen.com/v3
  baseurl_source: declared
  description: Avatar and avatar group discovery endpoints.
  name: HeyGen Avatars API
  phrasing_intents:
  - id: list-avatars-v2
    intent: List my avatars and talking photos
    question: Which talking avatars and photo avatars do I have?
  - id: list-all-avatar-groups
    intent: List my avatar groups
    question: What avatar groups have I created?
  - id: list-all-avatars-in-one-avatar-group
    intent: List the avatars in one group
    question: Which avatars are in a particular avatar group?
  phrasing_ops: 3
  slug: heygen-avatars-api
- baseURL: https://api.heygen.com/v3
  baseurl_source: declared
  description: Digital Twin creation, status, and deletion endpoints.
  name: HeyGen Digital Twins API
  phrasing_intents:
  - id: check-video-avatar-generation-status
    intent: Check a digital twin's generation status
    question: Has my digital twin finished being generated yet?
  - id: delete-video-avatar
    intent: Delete a digital twin
    question: How do I delete a digital twin I no longer need?
  - id: submit-video-avatar-creation-request
    intent: Create a digital twin from training footage
    question: How do I create a digital twin from my training videos?
  phrasing_ops: 3
  slug: heygen-digital-twins-api
- baseURL: https://api.heygen.com/v3
  baseurl_source: declared
  description: Folder management endpoints.
  name: HeyGen Folders API
  phrasing_intents:
  - id: create-folder
    intent: Create a folder
    question: How do I create a folder to organize my HeyGen assets?
  - id: list-folders
    intent: List folders
    question: Which folders do I have in HeyGen?
  - id: update-folder
    intent: Rename a folder
    question: How do I rename an existing folder?
  - id: trash-folder
    intent: Move a folder to the trash
    question: How do I delete a folder I no longer need?
  - id: restore-folder
    intent: Restore a trashed folder
    question: How do I bring back a folder I moved to the trash?
  phrasing_ops: 5
  slug: heygen-folders-api
- baseURL: https://api.heygen.com/v3
  baseurl_source: declared
  description: Photo avatar generation, training, and enhancement endpoints.
  name: HeyGen Photo Avatars API
  phrasing_intents:
  - id: generate-photo-avatar-photos
    intent: Generate a photo avatar from a prompt
    question: How do I generate a realistic photo avatar from a description?
  - id: generate-photo-avatar-looks
    intent: Generate new looks for a trained avatar group
    question: Can I give an existing trained avatar a different pose or style?
  - id: check-photolook-generation-status
    intent: Check a photo or look generation
    question: Has my generated avatar photo finished processing?
  - id: create-photo-avatar-group
    intent: Create a photo avatar group from one image
    question: How do I start a photo avatar group from a single photo?
  - id: add-looks-to-photo-avatar-group
    intent: Add faces to an existing photo avatar group
    question: How do I add more faces to an existing photo avatar group?
  - id: train-photo-avatar-group
    intent: Train a photo avatar group
    question: How do I train an avatar group so it can be used in videos?
  - id: get-training-job-status
    intent: Check a photo avatar training job
    question: Is my photo avatar group still training?
  - id: add-motion
    intent: Add motion to a photo avatar
    question: Can I make a photo avatar move and lip-sync?
  phrasing_ops: 11
  slug: heygen-photo-avatars-api
- baseURL: https://api.heygen.com/v3
  baseurl_source: declared
  description: Streaming avatar session lifecycle and task endpoints.
  name: HeyGen Streaming API
  phrasing_intents:
  - id: send-task
    intent: Make an avatar speak text over streaming
    question: How do I get an interactive avatar to speak a script over streaming?
  - id: close-session
    intent: End an active streaming session
    question: How do I stop an avatar streaming session?
  - id: start-session
    intent: Start an existing streaming session
    question: How do I resume an existing streaming session?
  - id: list-sessions
    intent: List active streaming sessions
    question: Which streaming sessions are currently active?
  - id: new-session
    intent: Start a new streaming session with an avatar
    question: How do I start a new avatar streaming session?
  - id: create-session-token
    intent: Generate a token for a streaming session
    question: How do I get a token to access a streaming session?
  - id: interrupt-task
    intent: Stop an avatar from speaking mid-sentence
    question: How do I make an avatar stop speaking immediately?
  - id: streaming-avatar-list
    intent: List interactive avatars for streaming
    question: Which interactive avatars can I use for streaming?
  phrasing_ops: 8
  slug: heygen-streaming-api
- baseURL: https://api.heygen.com/v3
  baseurl_source: declared
  description: Template listing, retrieval, and template-based video generation.
  name: HeyGen Templates API
  phrasing_intents:
  - id: generate-from-template-v2
    intent: Generate a video from a template
    question: How do I generate a video from a HeyGen template?
  - id: get-template-v2
    intent: Get a template's details (v2)
    question: What variables and scenes does a template have, using the v2 endpoint?
  - id: list-templates-v2
    intent: List templates (v2)
    question: Which templates are available in HeyGen?
  - id: get-template-v3
    intent: Get a template's details (v3)
    question: What variables and scene mappings does a template have, with the v3 endpoint?
  phrasing_ops: 4
  slug: heygen-templates-api
- baseURL: https://api.heygen.com/v3
  baseurl_source: declared
  description: Video translation and supported-language endpoints.
  name: HeyGen Video Translation API
  phrasing_intents:
  - id: list-supported-languages
    intent: List languages a video can be translated into
    question: Which languages can I translate a video into?
  - id: video-translate-status
    intent: Check a video translation job
    question: Has my video translation finished?
  - id: video-translate
    intent: Translate a video into another language
    question: How do I translate a video into a different language?
  phrasing_ops: 3
  slug: heygen-video-translation-api
- baseURL: https://api.heygen.com/v3
  baseurl_source: declared
  description: Video generation, retrieval, and management endpoints.
  name: HeyGen Videos API
  phrasing_intents:
  - id: video-status
    intent: Get a video's status and details
    question: Has my generated video finished processing?
  - id: delete-a-video
    intent: Delete a video
    question: How do I delete a video I no longer need?
  - id: create-an-avatar-video-v2
    intent: Generate an avatar video with AI Studio
    question: Can I generate an avatar video with the New AI Studio backend?
  - id: video-list
    intent: List my videos
    question: Which videos have I generated?
  - id: create-a-webm-video
    intent: Generate a transparent WebM avatar video
    question: How do I make a WebM video with a transparent background?
  phrasing_ops: 5
  slug: heygen-videos-api
- baseURL: https://api.heygen.com/v3
  baseurl_source: declared
  description: Voice listing and voice-management endpoints.
  name: HeyGen Voices API
  phrasing_intents:
  - id: list-voices-v2
    intent: List all voices (v2)
    question: Which voices are available in the v2 voices list?
  - id: list-brand-voices
    intent: List brand voices
    question: What brand voices have I created?
  - id: update-brand-voice
    intent: Update a brand voice
    question: How do I change the tone keywords of a brand voice?
  phrasing_ops: 3
  slug: heygen-voices-api
- baseURL: https://api.heygen.com/v3
  baseurl_source: declared
  description: Webhook event and endpoint management.
  name: HeyGen Webhooks API
  phrasing_intents:
  - id: list-webhook-endpoints
    intent: List webhook endpoints
    question: Which webhook URLs am I currently registered to receive events on?
  - id: add-a-webhook-endpoint
    intent: Register a webhook endpoint
    question: How do I start receiving webhook events when a video is ready?
  - id: update-a-webhook-endpoint
    intent: Change a webhook endpoint's URL or events
    question: Can I point an existing webhook at a new URL?
  - id: delete-a-webhook-endpoint
    intent: Delete a webhook endpoint
    question: How do I stop receiving webhooks for a video project?
  - id: list-available-webhook-events
    intent: List supported webhook events
    question: What webhook events can I subscribe to?
  phrasing_ops: 5
  slug: heygen-webhooks-api
artifact_total: 42
asyncapis:
- description: ''
  name: Heygen Webhooks
  slug: heygen-webhooks
collections:
- collection_type: open
  name: HeyGen Account API
  slug: open-heygen-account-api
- collection_type: open
  name: HeyGen Account Assets API
  slug: open-heygen-assets-api
- collection_type: open
  name: HeyGen Account Avatars API
  slug: open-heygen-avatars-api
- collection_type: open
  name: HeyGen Account Digital Twins API
  slug: open-heygen-digital-twins-api
- collection_type: open
  name: HeyGen Account Folders API
  slug: open-heygen-folders-api
- collection_type: open
  name: HeyGen Account Photo Avatars API
  slug: open-heygen-photo-avatars-api
- collection_type: open
  name: HeyGen Account Streaming API
  slug: open-heygen-streaming-api
- collection_type: open
  name: HeyGen Account Templates API
  slug: open-heygen-templates-api
- collection_type: open
  name: HeyGen Account Video Translation API
  slug: open-heygen-video-translation-api
- collection_type: open
  name: HeyGen Account Videos API
  slug: open-heygen-videos-api
- collection_type: open
  name: HeyGen Account Voices API
  slug: open-heygen-voices-api
- collection_type: open
  name: HeyGen Account Webhooks API
  slug: open-heygen-webhooks-api
- collection_type: open
  name: HeyGen API
  slug: open-heygen
common:
- group: design
  href: https://artifacts.apis.io/heygen/rules/heygen-rules.yml
  title: ''
  type: Spectral
  url: rules/heygen-rules.yml
- group: design
  href: https://artifacts.apis.io/heygen/vocabulary/heygen-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/heygen-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/heygen/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/heygen/asyncapi/heygen-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/heygen-webhooks.yml
- group: build
  href: https://artifacts.apis.io/heygen/cli/heygen-cli.yml
  title: ''
  type: CLI
  url: cli/heygen-cli.yml
- group: operate
  href: https://artifacts.apis.io/heygen/changelog/heygen-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/heygen-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.heygen.com/
- group: design
  href: https://artifacts.apis.io/heygen/errors/heygen-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/heygen-problem-types.yml
- group: design
  href: https://artifacts.apis.io/heygen/conformance/heygen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heygen-conformance.yml
- group: other
  href: https://artifacts.apis.io/heygen/overlays/heygen-account-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/heygen-account-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/heygen/llms/heygen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heygen-llms.txt
- group: other
  href: https://artifacts.apis.io/heygen/a2a/heygen-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/heygen-a2a.yml
- group: agent
  href: https://artifacts.apis.io/heygen/mcp/heygen-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/heygen-mcp.yml
- group: agent
  href: https://artifacts.apis.io/heygen/well-known/heygen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heygen-well-known.yml
- group: other
  href: https://artifacts.apis.io/heygen/hosts/heygen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heygen-hosts.yml
- group: build
  href: https://artifacts.apis.io/heygen/integrations/heygen-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/heygen-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/heygen/vendors/heygen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heygen-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.heygen.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.heygen.com/
- group: auth
  title: ''
  type: Security
  url: https://www.heygen.com/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.heygen.com`
- group: docs
  title: ''
  type: APIReference
  url: https://developers.heygen.com/docs/reference/list-videos
- group: commercial
  href: https://artifacts.apis.io/heygen/plans/heygen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heygen-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/heygen/rate-limits/heygen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/heygen-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/heygen/finops/heygen-finops.yml
  title: ''
  type: FinOps
  url: finops/heygen-finops.yml
- group: other
  href: https://artifacts.apis.io/heygen/capabilities/heygen-capability-edges.yml
  title: HeyGen Business Capability Map
  type: CapabilityMap
  url: capabilities/heygen-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/heygen/agentic-access/heygen-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/heygen-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/heygen/security/heygen-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/heygen-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/heygen/security/heygen-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/heygen-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/heygen/security/heygen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heygen-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/heygen/authentication/heygen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heygen-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.heygen.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.heygen.com
- group: company
  title: ''
  type: Blog
  url: https://www.heygen.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.heygen.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heygen.com/policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heygen.com/privacy-policy
- group: other
  title: ''
  type: X
  url: https://x.com/HeyGen_Official
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/heygen
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.heygen.com/changelog
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.heygen.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/heygen/terms/heygen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/heygen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/heygen/privacy/heygen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/heygen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/heygen/eligibility/heygen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/heygen-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/heygen/ai-preferences/heygen-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/heygen-ai-preferences.yml
created: '2026-05-23'
description: HeyGen is an AI video generation platform that creates studio-quality avatar videos, voice clones, and translated video content from simple text prompts. The product line includes Avatar V (digital twins), Photo Avatar, Avatar IV, the Starfish text-to-speech engine, the Video Agent API, Video Translation, and Lipsync. HeyGen serves sales, marketing, e-learning, and localization teams with both self-serve pay-as-you-go API access (starting at a $5 minimum) and enterprise contracts. The company is SOC 2 Type II and GDPR compliant and has powered 50M+ generated videos.
finops:
- has_sources: true
  method: derived
  name: HeyGen Finops
  primary_unit: subscription
  service_category: ''
  slug: heygen-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/heygen.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.heygen.com over HTTP.
  name: HeyGen MCP Server
  slug: heygen
modified: '2026-05-23'
name: HeyGen
nav: Providers
network: true
overview: 'HeyGen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Assets API, Avatars API, and 10 more. Tagged areas include Artificial Intelligence, Generative AI, Video, Avatars, and Voice Cloning.


  The HeyGen catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  HeyGen''s developer surface includes CLI, changelog, support, API reference, authentication, documentation, engineering blog, and 38 more developer resources.'
plans:
- name: HeyGen Plans Pricing
  plan_count: 5
  slug: heygen-plans-pricing
- name: HeyGen Price Estimates
  plan_count: 0
  slug: heygen-price-estimates
random_paper: 0
rate_limits:
- limit_count: 2
  name: HeyGen Rate Limits
  slug: heygen-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: HeyGen API Rules
  rule_count: 52
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 11
  slug: heygen-rules
score:
  band: strong
  composite: 65.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.27
      facet: regulatory
      mean: 17.9
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.77
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 64.7
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 65.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/heygen/heygen-2026-06-20T182718.png
security:
- kind: authentication
  name: HeyGen Authentication
  slug: heygen-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: HeyGen Domain Security
  slug: heygen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HeyGen Vulnerability Disclosure
  slug: heygen-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: HeyGen Trust Center
  slug: heygen-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 4
skills:
- name: heygen-create-and-manage-video
  slug: heygen-create-and-manage-video
  url: https://artifacts.apis.io/heygen/skills/heygen-create-and-manage-video.md
- name: heygen-generate-video-from-template
  slug: heygen-generate-video-from-template
  url: https://artifacts.apis.io/heygen/skills/heygen-generate-video-from-template.md
- name: heygen-manage-folders
  slug: heygen-manage-folders
  url: https://artifacts.apis.io/heygen/skills/heygen-manage-folders.md
- name: heygen-update-brand-voice
  slug: heygen-update-brand-voice
  url: https://artifacts.apis.io/heygen/skills/heygen-update-brand-voice.md
slug: heygen
tags:
- Artificial Intelligence
- Generative AI
- Video
- Avatars
- Voice Cloning
- Text-to-Speech
- Lip Sync
- Translation
- Streaming
- MCP
website: https://www.heygen.com
---
