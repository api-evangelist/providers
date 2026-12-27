---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 2
  name: spicyapi-com Agentic Access
  operation_count: 100
  slug: spicyapi-com-agentic-access
  summary_line: 100 operations · 57 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.spicyapi.com
  baseurl_source: declared
  conformant_ops: 0
  description: 'REST mirror of the MCP server at https://www.spicyapi.com/api/mcp: same key, same handlers, same guardrails.'
  name: spicyapi-com Agent tools API
  phrasing_intents:
  - id: listTools
    intent: List every agent tool
    question: Which agent tools does the API offer?
  - id: tool_list_models
    intent: List models by kind
    question: What models are available for video generation?
  - id: tool_estimate_cost
    intent: Estimate the cost of a request
    question: How much will a video generation cost before I make it?
  - id: tool_get_account
    intent: Get account balance and limits
    question: How much money is left on my account?
  - id: tool_list_images
    intent: List generated images
    question: Which images has my account generated?
  - id: tool_list_characters
    intent: List saved characters
    question: What characters have I saved for reuse?
  - id: tool_create_character
    intent: Save a reusable character from images
    question: How do I save a reusable identity from my generated images?
  - id: tool_add_character_view
    intent: Add a view of a character from another angle
    question: Can I add a close-up of a character from behind?
  phrasing_ops: 34
  slug: spicyapi-com-agent-tools-api
- baseURL: https://api.spicyapi.com
  baseurl_source: declared
  description: The Audio API from spicyapi-com — 6 operation(s) for audio.
  name: spicyapi-com Audio API
  phrasing_intents:
  - id: createSpeech
    intent: Turn text into speech
    question: How do I turn a script into a spoken voice clip?
  - id: createTranscription
    intent: Transcribe speech to text
    question: How do I turn a voice note into text?
  - id: createVoice
    intent: Design or clone a custom voice
    question: How do I clone someone's voice for speech generation?
  - id: listVoices
    intent: List preset and custom voices
    question: Which preset voices can I use for speech?
  - id: deleteVoice
    intent: Delete a custom voice
    question: How do I stop a custom voice from being used?
  - id: uploadAudio
    intent: Upload an audio clip for lip-sync
    question: How do I upload a voice clip for lip-syncing in video generation?
  - id: listAudio
    intent: List audio clips
    question: Which audio clips have I uploaded or generated?
  - id: deleteAudio
    intent: Delete an audio clip
    question: How do I remove an audio clip from my library?
  phrasing_ops: 8
  slug: spicyapi-com-audio-api
- baseURL: https://api.spicyapi.com
  baseurl_source: declared
  description: The Characters API from spicyapi-com — 5 operation(s) for characters.
  name: spicyapi-com Characters API
  phrasing_intents:
  - id: createCharacter
    intent: Save a reusable character from my images
    question: How do I save a character from my own generated images so I get the same person again?
  - id: listCharacters
    intent: List my saved characters
    question: Which characters have I saved for reuse across images and video?
  - id: importCharacter
    intent: Import a character from my platform
    question: Can I bring an existing character from my own platform into SpicyAPI?
  - id: deleteCharacter
    intent: Delete a saved character
    question: How do I delete a character I no longer need?
  - id: addCharacterView
    intent: Add a new view of a character
    question: How do I add a close-up of a character from behind so the body stays consistent?
  - id: deleteCharacterView
    intent: Remove a character view
    question: How do I remove a body view from a character?
  phrasing_ops: 6
  slug: spicyapi-com-characters-api
- baseURL: https://api.spicyapi.com
  baseurl_source: declared
  description: The Core API from spicyapi-com — 3 operation(s) for core.
  name: spicyapi-com Core API
  phrasing_intents:
  - id: listModels
    intent: List models available to my account
    question: Which models can I call with my account?
  - id: getAccount
    intent: Check my balance and account status
    question: How much money is left on my account?
  - id: eraseEndUser
    intent: Erase a user's generated content
    question: How do I delete everything a user generated for privacy?
  phrasing_ops: 3
  slug: spicyapi-com-core-api
- baseURL: https://api.spicyapi.com
  baseurl_source: declared
  description: Always available with a valid key.
  name: spicyapi-com Default API
  phrasing_intents:
  - id: tool_list_models
    intent: List models and their prices
    question: Which models can I use to generate images, video or chat, and how much do they cost per generation?
  - id: tool_estimate_cost
    intent: Estimate the cost of a generation
    question: How much will a video generation cost before I spend my balance?
  - id: tool_get_account
    intent: Check my account balance and limits
    question: How much money is left on my account?
  - id: tool_list_images
    intent: List my generated images
    question: Where can I find the images my account has generated?
  - id: tool_list_characters
    intent: List my saved characters
    question: Which reusable characters have I saved from my generated images?
  - id: tool_add_character_view
    intent: Add a view of a character from another angle
    question: How do I add a close-up of a character's face or body from a different angle?
  - id: tool_list_motions
    intent: List the motion library for video editing
    question: What motion clips are available for motion transfer on spicy-animate-1?
  - id: tool_list_actions
    intent: List the sex action library for video
    question: What sex acts can I generate video of with spicy-motion-3?
  phrasing_ops: 17
  slug: spicyapi-com-default-api
- baseURL: https://api.spicyapi.com
  baseurl_source: declared
  description: The Embeddings API from spicyapi-com — 1 operation(s) for embeddings.
  name: spicyapi-com Embeddings API
  phrasing_intents:
  - id: createEmbeddings
    intent: Create text or image embeddings
    question: How do I turn a search phrase into a vector for my own memory?
  phrasing_ops: 1
  slug: spicyapi-com-embeddings-api
- baseURL: https://api.spicyapi.com
  baseurl_source: declared
  description: 'Spending and credential tools: need approval_token unless the account turned approvals off.'
  name: spicyapi-com Guarded API
  phrasing_intents:
  - id: tool_create_character
    intent: Save a reusable character from images
    question: How do I save a character from my own generated images so I can reuse it?
  - id: tool_delete_character
    intent: Delete a saved character
    question: How do I remove a character I saved?
  - id: tool_generate_image
    intent: Generate an image from a prompt or action
    question: How do I generate a photo of a woman in a ready-made sex action scene?
  - id: tool_edit_image
    intent: Edit an image I already generated
    question: How do I change the outfit or pose of an image I generated?
  - id: tool_generate_video
    intent: Generate a video from a prompt or reference
    question: How do I make a video of a character performing an action?
  - id: tool_edit_video
    intent: Edit a finished video
    question: How do I change what a finished video shows?
  - id: tool_upload_audio
    intent: Upload an audio clip for lip-sync
    question: How do I upload a WAV or MP3 for lip-syncing in a video?
  - id: tool_delete_audio
    intent: Delete an uploaded audio clip
    question: How do I remove an audio clip I uploaded?
  phrasing_ops: 16
  slug: spicyapi-com-guarded-api
- baseURL: https://api.spicyapi.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Images API from spicyapi-com — 5 operation(s) for images.
  name: spicyapi-com Images API
  phrasing_intents:
  - id: createImage
    intent: Generate uncensored images from a prompt
    question: How do I generate an explicit image of a woman from a text prompt?
  - id: editImage
    intent: Edit an image you generated
    question: Can I change part of an image I already generated?
  - id: listImages
    intent: List images generated by my account
    question: Which images has my account generated?
  - id: listStyles
    intent: List art styles for generation
    question: What art styles can I apply to generated images?
  - id: listImageActions
    intent: List ready-made explicit stills for generation
    question: What explicit stills can I use as the action in a generation?
  phrasing_ops: 5
  slug: spicyapi-com-images-api
- baseURL: https://api.spicyapi.com
  baseurl_source: declared
  description: The Live calls API from spicyapi-com — 2 operation(s) for live calls.
  name: spicyapi-com Live calls API
  phrasing_intents:
  - id: createRealtimeSession
    intent: Start a live voice call with a companion
    question: How do I start a live call with a role-play companion over WebSocket?
  - id: realtimeWebsocket
    intent: Connect to a live call WebSocket
    question: How do I connect my browser to a live call once the session is created?
  phrasing_ops: 2
  slug: spicyapi-com-live-calls-api
- baseURL: https://api.spicyapi.com
  baseurl_source: declared
  description: The Moderation API from spicyapi-com — 2 operation(s) for moderation.
  name: spicyapi-com Moderation API
  phrasing_intents:
  - id: moderations
    intent: Screen a prompt before generation
    question: How do I check a user's prompt for blocked content before spending credits?
  - id: moderationAppeals
    intent: Appeal a wrong content decline
    question: A user's prompt was blocked by mistake, can I report it?
  phrasing_ops: 2
  slug: spicyapi-com-moderation-api
- baseURL: https://api.spicyapi.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Video API from spicyapi-com — 5 operation(s) for video.
  name: spicyapi-com Video API
  phrasing_intents:
  - id: createVideo
    intent: Generate a video from a prompt
    question: How do I start a video generation from a text prompt?
  - id: getVideoTask
    intent: Check a video generation task
    question: Has my video generation finished?
  - id: createVideoEdit
    intent: Edit a generated video
    question: Can I change the outfit or lighting of a generated video?
  - id: listMotions
    intent: List motion clips for transfer
    question: What full-body motion clips are available for motion transfer?
  - id: listActions
    intent: List ready-made sex acts for video
    question: What ready-made sex acts can I use in a video?
  phrasing_ops: 5
  slug: spicyapi-com-video-api
- baseURL: https://api.spicyapi.com
  baseurl_source: declared
  description: The Chat Completions API from spicyapi-com — 1 operation(s) for chat completions.
  name: spicyapi-com Chat Completions API
  phrasing_intents:
  - id: chatCompletions
    intent: Generate uncensored chat or role-play replies
    question: How do I get an uncensored chat reply with spicy-chat-1?
  phrasing_ops: 1
  slug: spicyapi-com-chat-completions-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/spicyapi-com/capabilities/spicyapi-com-capability-edges.yml
  title: spicyapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/spicyapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spicyapi-com/agentic-access/spicyapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spicyapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/spicyapi-com/rate-limits/spicyapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spicyapi-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/spicyapi-com/rules/spicyapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/spicyapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/spicyapi-com/vocabulary/spicyapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spicyapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/spicyapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/spicyapi-com/authentication/spicyapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spicyapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/spicyapi-com/errors/spicyapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spicyapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spicyapi-com/conformance/spicyapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spicyapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spicyapi-com/well-known/spicyapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spicyapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/spicyapi-com/hosts/spicyapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spicyapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/spicyapi-com/vendors/spicyapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spicyapi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spicyapi.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.spicyapi.com/dashboard/help
- group: operate
  title: ''
  type: StatusPage
  url: https://www.spicyapi.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spicyapi.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.spicyapi.com/docs/integrations
- group: auth
  href: https://artifacts.apis.io/spicyapi-com/security/spicyapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spicyapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spicyapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.spicyapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.spicyapi.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spicyapi.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spicyapi
- group: commercial
  href: https://artifacts.apis.io/spicyapi-com/terms/spicyapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spicyapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spicyapi-com/privacy/spicyapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spicyapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spicyapi-com/eligibility/spicyapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spicyapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spicyapi-com/ai-preferences/spicyapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spicyapi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spicyapi-com/data-license/spicyapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spicyapi-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://spicyapi.com/openapi.json
  - status: null
    url: https://www.spicyapi.com/openapi.json
  - status: null
    url: https://api.spicyapi.com/openapi.json
  - status: 401
    url: https://www.spicyapi.com/api/mcp
  - status: 401
    url: https://api.spicyapi.com/api/mcp
  - status: 200
    url: https://spicyapi.com/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: Spicy API provides an uncensored adult‑focused AI generation platform offering chat, image, video, voice and live voice call capabilities through a single OpenAI‑compatible endpoint. Developers can integrate role‑play chat, photorealistic image creation, video with sound, and expressive voice synthesis in minutes, paying per unit with prices starting at $0.06 per image. Operated by Wayfinity Ltd, a Cyprus‑registered company, the service enforces 18+ age gating, prohibits real people, and logs all requests for compliance. The API is hosted at api.spicyapi.com and accessed via a dashboard at spicyapi.com.
image: https://www.spicyapi.com/favicon.ico
layout: provider
modified: '2026-10-31'
name: spicyapi-com
nav: Providers
network: true
overview: 'spicyapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Agent tools API, Audio API, Characters API, and 9 more. Tagged areas include Company, Artificial Intelligence, Adult, Image Generation, and Video Generation.


  The spicyapi-com catalog on APIs.io includes 1 Spectral governance ruleset.


  spicyapi-com''s developer surface includes authentication, support, getting-started guide, documentation, API reference, pricing, and 22 more developer resources.'
random_paper: 30
rate_limits:
- limit_count: 1
  name: spicyapi-com Rate Limits
  slug: spicyapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: spicyapi-com API Rules
  rule_count: 16
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 6
  slug: spicyapi-com-rules
score:
  band: developing
  composite: 45.7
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
    base: 46.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.73
  coverage:
    artifact_dirs: 33
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 59.6
    developer_ergonomics: 45.9
    discoverability: 66.1
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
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
screenshot: https://apis.io/screenshots/spicyapi-com/spicyapi-com-2026-11-03T143631.png
security:
- kind: authentication
  name: spicyapi-com Authentication
  slug: spicyapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: spicyapi-com Domain Security
  slug: spicyapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 11
skills:
- name: creat-e-lcharacter
  slug: creat-e-lcharacter
  url: https://artifacts.apis.io/spicyapi-com/skills/creat-e-lcharacter.md
- name: creat-e-limage
  slug: creat-e-limage
  url: https://artifacts.apis.io/spicyapi-com/skills/creat-e-limage.md
- name: edi-t-limage
  slug: edi-t-limage
  url: https://artifacts.apis.io/spicyapi-com/skills/edi-t-limage.md
- name: eras-e-len-d-luser
  slug: eras-e-len-d-luser
  url: https://artifacts.apis.io/spicyapi-com/skills/eras-e-len-d-luser.md
- name: ge-t-laccount
  slug: ge-t-laccount
  url: https://artifacts.apis.io/spicyapi-com/skills/ge-t-laccount.md
- name: impor-t-lcharacter
  slug: impor-t-lcharacter
  url: https://artifacts.apis.io/spicyapi-com/skills/impor-t-lcharacter.md
- name: lis-t-limages
  slug: lis-t-limages
  url: https://artifacts.apis.io/spicyapi-com/skills/lis-t-limages.md
- name: lis-t-lmodels
  slug: lis-t-lmodels
  url: https://artifacts.apis.io/spicyapi-com/skills/lis-t-lmodels.md
- name: lis-t-lstyles
  slug: lis-t-lstyles
  url: https://artifacts.apis.io/spicyapi-com/skills/lis-t-lstyles.md
- name: moderatio-n-lappeals
  slug: moderatio-n-lappeals
  url: https://artifacts.apis.io/spicyapi-com/skills/moderatio-n-lappeals.md
- name: moderations
  slug: moderations
  url: https://artifacts.apis.io/spicyapi-com/skills/moderations.md
slug: spicyapi-com
tags:
- Company
- Artificial Intelligence
- Adult
- Image Generation
- Video Generation
- Voice
website: https://spicyapi.com/
---
