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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Ex-Human Agentic Access
  operation_count: 23
  slug: ex-human-agentic-access
  summary_line: 23 operations · 12 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.exh.ai
  baseurl_source: declared
  description: The animations API from Ex-Human — 6 operation(s) for animations.
  name: Ex-Human Animations API
  phrasing_intents:
  - id: create_bot_v3_animations_v3_create_bot_post
    intent: Create an idle animation from a photo
    question: How do I turn a still photo of a person into an idle animation?
  - id: generate_lipsync_v3_animations_v3_generate_lipsync_post
    intent: Generate a talking-head video from text
    question: How do I make my avatar speak a given text?
  - id: generate_lipsync_from_audio_v3_animations_v3_generate_lipsync_from_audio_post
    intent: Generate a talking-head video from an audio file
    question: How do I lip-sync an avatar to an existing audio recording?
  - id: create_animation_job_animations_v3_jobs_post
    intent: Animate a base64 image with a prompt
    question: How do I animate a still image into a short video?
  - id: create_prolong_animation_job_animations_v3_prolong_jobs_post
    intent: Prolong an existing video with a prompt
    question: How do I extend a video by adding more animation?
  - id: get_animation_job_animations_v3_jobs__task_id__get
    intent: Check an animation job's status
    question: Has my animation finished processing?
  phrasing_ops: 6
  slug: ex-human-animations-api
- baseURL: https://api.exh.ai
  baseurl_source: declared
  description: The chatbot API from Ex-Human — 3 operation(s) for chatbot.
  name: Ex-Human Chatbot API
  phrasing_intents:
  - id: get_smart_replies_chatbot_v2_get_smart_replies_post
    intent: Suggest smart replies for a chat
    question: What smart replies can I show a user to keep the conversation going?
  - id: get_response_chatbot_v3_response_post
    intent: Get a chat response with text and images
    question: Can my chatbot reply with both text and an image?
  - id: delete_memory_chatbot_v3_memory_delete
    intent: Clear a chat's long-term memory
    question: Can I wipe everything my chatbot remembers about a user?
  - id: get_memory_chatbot_v3_memory_get
    intent: Read a chat's long-term memory
    question: What has my chatbot remembered about a user over time?
  phrasing_ops: 4
  slug: ex-human-chatbot-api
- baseURL: https://api.exh.ai
  baseurl_source: declared
  description: The Image Generation API from Ex-Human — 2 operation(s) for image generation.
  name: Ex-Human Image Generation API
  phrasing_intents:
  - id: generate_gallery_image_image_v1_generate_gallery_image_post
    intent: Generate a gallery-style image from a person and a prompt
    question: Can I generate a full-body gallery image of a person in a specific scene?
  - id: generate_avatar_image_v1_generate_avatar_post
    intent: Generate a profile avatar from a text description
    question: Can I create a unique avatar from a character description?
  phrasing_ops: 2
  slug: ex-human-image-generation-api
- baseURL: https://api.exh.ai
  baseurl_source: declared
  description: The Text to Speech API from Ex-Human — 1 operation(s) for text to speech.
  name: Ex-Human Text to Speech API
  phrasing_intents:
  - id: generate_speech_tts_v1_generate_speech_post
    intent: Convert text to spoken audio
    question: How do I turn a chat message into spoken audio?
  phrasing_ops: 1
  slug: ex-human-text-to-speech-api
- baseURL: https://api.exh.ai
  baseurl_source: declared
  description: The admin API from Ex-Human — 6 operation(s) for admin.
  name: Ex-Human Admin API
  phrasing_intents:
  - id: get_api_key_for_username_user_admin_v2_api_key__username__get
    intent: Get a B2B client's API key
    question: How do I get the API key for a B2B client?
  - id: get_statistics_user_admin_v2_statistics__username__get
    intent: Get a B2B client's usage statistics
    question: How many requests has a B2B client made?
  - id: reset_statistics_user_admin_v2_statistics__username__delete
    intent: Reset a B2B client's statistics
    question: How do I reset a client's usage stats?
  - id: get_user_status_user_admin_v2_status__username__get
    intent: Check a B2B client's account status
    question: Is a B2B client's account active?
  - id: activate_username_user_admin_v2_activate__username__post
    intent: Activate a B2B client's account
    question: How do I activate a B2B client's account?
  - id: deactivate_username_user_admin_v2_deactivate__username__post
    intent: Deactivate a B2B client's account
    question: How do I deactivate a B2B client?
  - id: set_limits_user_admin_v2_limits__username__put
    intent: Set usage limits for a B2B client
    question: How do I cap a B2B client's chatbot requests?
  - id: get_limits_user_admin_v2_limits__username__get
    intent: Get a B2B client's usage limits
    question: What are the usage limits for a B2B client?
  phrasing_ops: 9
  slug: ex-human-admin-api
- baseURL: https://api.exh.ai
  baseurl_source: declared
  description: The Metrics API from Ex-Human — 1 operation(s) for metrics.
  name: Ex-Human Metrics API
  phrasing_intents:
  - id: metrics_metrics_get
    intent: Get Prometheus metrics
    question: Where can I scrape Prometheus metrics from?
  phrasing_ops: 1
  slug: ex-human-metrics-api
artifact_total: 19
collections:
- collection_type: open
  name: Ex-Human animations API
  slug: open-ex-human-animations-api
- collection_type: open
  name: Ex-Human animations chatbot API
  slug: open-ex-human-chatbot-api
- collection_type: open
  name: Ex-Human animations Image Generation API
  slug: open-ex-human-image-generation-api
- collection_type: open
  name: Ex-Human animations Text to Speech API
  slug: open-ex-human-text-to-speech-api
common:
- group: commercial
  href: https://artifacts.apis.io/ex-human/plans/ex-human-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ex-human-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.exh.ai/
- group: other
  href: https://artifacts.apis.io/ex-human/overlays/ex-human-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ex-human-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/ex-human/security/ex-human-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ex-human-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ex-human/agentic-access/ex-human-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ex-human-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ex-human/authentication/ex-human-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ex-human-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.exh.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.exh.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.exh.ai/reference/get_response_chatbot_v3_response_post
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.exh.ai/reference/getting-started-with-your-api
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.exh.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://exh.ai/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://admin.exh.ai/
- group: operate
  title: ''
  type: Support
  url: mailto:support@exh.ai
- group: company
  title: ''
  type: Blog
  url: https://exh.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.privacypolicies.com/live/6e088827-d8ce-4369-bb65-6b0bd4a23146
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.privacypolicies.com/live/a9dd0844-8a81-48dc-bdef-f022e0ef4d4e
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ex-human/
- group: design
  href: https://artifacts.apis.io/ex-human/errors/ex-human-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ex-human-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ex-human/conventions/ex-human-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ex-human-conventions.yml
- group: design
  href: https://artifacts.apis.io/ex-human/lifecycle/ex-human-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ex-human-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ex-human/conformance/ex-human-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ex-human-conformance.yml
- group: design
  href: https://artifacts.apis.io/ex-human/data-model/ex-human-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ex-human-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ex-human/mcp/ex-human-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ex-human-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ex-human/llms/ex-human-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ex-human-llms.txt
- group: operate
  href: https://artifacts.apis.io/ex-human/changelog/ex-human-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ex-human-changelog.yml
- group: agent
  href: https://artifacts.apis.io/ex-human/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/ex-human/terms/ex-human-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ex-human-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ex-human/privacy/ex-human-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ex-human-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ex-human/eligibility/ex-human-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ex-human-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ex-human/data-license/ex-human-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ex-human-data-license.yml
created: '2026-07-17'
description: Ex-Human is a "Digital Human as a Service" platform that provides a single, unified API for building fully immersive, emotionally intelligent AI companions that communicate through text, voice, images, and video. Backed by a16z, the company lets developers design unique character personalities and generate multimodal responses at production scale. The Ex-Human API spans a multimodal chatbot (roleplay and realistic-chat models with long-term memory and smart replies), image generation (personalized gallery images and avatars via the persona-2 and supreme models), talking-head avatar animation (lip-sync from text or audio), image-to-video animation jobs, and text-to-speech. It is trusted by large consumer-technology companies to power AI companions, entertainment and gaming NPCs, dating experiences, AI twins, education tutors, and healthcare and therapy support at scale.
finops:
- has_sources: true
  method: derived
  name: Ex-Human Finops
  primary_unit: subscription
  service_category: ''
  slug: ex-human-finops
  template: false
image: https://exh.ai/Union512.png?v=2
layout: provider
modified: '2026-07-19'
name: Ex-Human
nav: Providers
network: true
overview: 'Ex-Human publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Animations API, Chatbot API, Image Generation API, and 3 more. Tagged areas include Company, Artificial Intelligence, Conversational AI, AI Companion, and Generative AI.


  The Ex-Human catalog on APIs.io includes 1 Spectral governance ruleset.


  Ex-Human''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, pricing, signup flow, and 24 more developer resources.'
plans:
- name: Ex-Human Plans Pricing
  plan_count: 3
  slug: ex-human-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Ex-Human API Rules
  rule_count: 51
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 5
  slug: ex-human-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 17.9
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.23
  coverage:
    artifact_dirs: 31
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 60.5
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 47.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ex-human/ex-human-2026-07-25T213827.png
security:
- kind: authentication
  name: Ex-Human Authentication
  slug: ex-human-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ex-Human Domain Security
  slug: ex-human-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Build a multimodal AI companion chat
  slug: ex-human-companion-chat
  url: https://artifacts.apis.io/ex-human/skills/ex-human-companion-chat.md
- name: Animate an image into video (create-then-poll)
  slug: ex-human-image-to-video
  url: https://artifacts.apis.io/ex-human/skills/ex-human-image-to-video.md
- name: Generate a talking-head avatar video
  slug: ex-human-talking-head-avatar
  url: https://artifacts.apis.io/ex-human/skills/ex-human-talking-head-avatar.md
slug: ex-human
tags:
- Company
- Artificial Intelligence
- Conversational AI
- AI Companion
- Generative AI
- Text-to-Speech
- Image Generation
- Video Generation
- Avatars
- Multi-Modal
website: https://www.exh.ai/
---
