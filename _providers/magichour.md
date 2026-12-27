---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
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
  score: 54.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.magichour.ai
  baseurl_source: declared
  description: API related to audio projects
  name: Magic Hour Audio Projects API
  phrasing_intents:
  - id: audioProjects.getDetails
    intent: Check an audio project's progress
    question: Has my audio project finished rendering?
  - id: audioProjects.delete
    intent: Delete an audio project
    question: Can I permanently delete a rendered audio file?
  - id: aiVoiceGenerator.createAudio
    intent: Generate speech from text
    question: How much does it cost to generate speech from text?
  - id: aiVoiceCloner.createAudio
    intent: Clone a voice and generate speech
    question: Can I clone a voice from an audio sample and speak text?
  phrasing_ops: 4
  slug: magichour-audio-projects-api
- baseURL: https://api.magichour.ai
  baseurl_source: declared
  description: API related to uploading assets used for video generation
  name: Magic Hour Files API
  phrasing_intents:
  - id: videoAssets.generatePresignedUrl
    intent: Get upload URLs for video assets
    question: How do I upload video files to Magic Hour for face swapping?
  - id: faceDetection.getDetails
    intent: Get detected faces from a face detection task
    question: Which faces were detected in my image or video?
  - id: faceDetection.detectFaces
    intent: Detect faces in an image or video
    question: How do I find the faces in a photo or video?
  phrasing_ops: 3
  slug: magichour-files-api
- baseURL: https://api.magichour.ai
  baseurl_source: declared
  description: API related to image projects
  name: Magic Hour Image Projects API
  phrasing_intents:
  - id: imageProjects.getDetails
    intent: Check an image project's progress
    question: Has my image project finished rendering yet?
  - id: imageProjects.delete
    intent: Delete an image project
    question: Can I permanently delete a rendered image?
  - id: aiClothesChanger.createImage
    intent: Change outfits in a photo
    question: How do I swap the clothes on a person in a photo?
  - id: aiFaceEditor.editImage
    intent: Edit facial features in a photo
    question: Can I change facial features in a photo with AI?
  - id: aiGifGenerator.createImage
    intent: Create an AI animated GIF
    question: How do I turn a still image into a GIF with AI?
  - id: aiImageEditor.createImage
    intent: Edit an existing image with AI
    question: Can I edit a photo I already have with AI?
  - id: aiHeadshotGenerator.createImage
    intent: Generate an AI headshot
    question: How do I create a professional headshot with AI?
  - id: aiImageGenerator.createImage
    intent: Generate an AI image
    question: How do I generate an AI image with a specific style?
  phrasing_ops: 16
  slug: magichour-image-projects-api
- baseURL: https://api.magichour.ai
  baseurl_source: declared
  description: API related to video projects
  name: Magic Hour Video Projects API
  phrasing_intents:
  - id: videoProjects.getDetails
    intent: Check a video project's progress
    question: Has my rendered video finished?
  - id: videoProjects.delete
    intent: Permanently delete a rendered video
    question: How do I permanently delete a rendered video?
  - id: aiTalkingPhoto.createTalkingPhoto
    intent: Create a talking photo from an image and audio
    question: Can I make a talking photo from a still image and an audio clip?
  - id: aiVideoEditor.createVideo
    intent: Create a video editor project programmatically
    question: Can I create a video editor project from my own inputs without using the browser?
  - id: animation.createVideo
    intent: Create an animated video from assets
    question: How do I generate an animated video from a still image?
  - id: audioToVideo.createVideo
    intent: Generate a video from an audio track
    question: Can I turn an audio file into a video with a reference image?
  - id: autoSubtitleGenerator.createVideo
    intent: Generate subtitles for a video in multiple languages
    question: Can I automatically generate subtitles for a video clip?
  - id: characterReplace.createVideo
    intent: Replace a character in a video with another image
    question: Can I swap one person's face into a video clip?
  phrasing_ops: 13
  slug: magichour-video-projects-api
artifact_total: 16
asyncapis:
- description: ''
  name: Magichour Webhooks
  slug: magichour-webhooks
common:
- group: other
  href: https://artifacts.apis.io/magichour/capabilities/magichour-capability-edges.yml
  title: Magic Hour Business Capability Map
  type: CapabilityMap
  url: capabilities/magichour-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/magichour/security/magichour-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magichour-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/magichour/authentication/magichour-authentication.yml
  title: ''
  type: Authentication
  url: authentication/magichour-authentication.yml
- group: agent
  href: https://artifacts.apis.io/magichour/llms/magichour-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magichour-llms.txt
- group: company
  title: ''
  type: Website
  url: https://magichour.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.magichour.ai
- group: build
  href: https://artifacts.apis.io/magichour/packages/magichour-packages.yml
  title: ''
  type: Packages
  url: packages/magichour-packages.yml
- group: build
  href: https://artifacts.apis.io/magichour/packages/magichour-packages.yml
  title: ''
  type: SDKs
  url: packages/magichour-packages.yml
- group: agent
  href: https://artifacts.apis.io/magichour/well-known/magichour-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/magichour-well-known.yml
- group: agent
  href: https://artifacts.apis.io/magichour/mcp/magichour-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/magichour-mcp.yml
- group: build
  href: https://artifacts.apis.io/magichour/mcp/magichour-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/magichour-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/magichour/a2a/magichour-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/magichour-a2a.yml
- group: agent
  href: https://artifacts.apis.io/magichour/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/magichour/conformance/magichour-conformance.yml
  title: ''
  type: Conformance
  url: conformance/magichour-conformance.yml
- group: design
  href: https://artifacts.apis.io/magichour/errors/magichour-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/magichour-problem-types.yml
- group: design
  href: https://artifacts.apis.io/magichour/lifecycle/magichour-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/magichour-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/magichour/lifecycle/magichour-lifecycle.yml
  title: ''
  type: StatusPage
  url: lifecycle/magichour-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/magichour/conventions/magichour-conventions.yml
  title: ''
  type: Conventions
  url: conventions/magichour-conventions.yml
- group: operate
  href: https://artifacts.apis.io/magichour/changelog/magichour-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/magichour-changelog.yml
- group: start
  href: https://artifacts.apis.io/magichour/sandbox/magichour-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/magichour-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/magichour/plans/magichour-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magichour-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/magichour/rate-limits/magichour-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/magichour-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/magichour/data-model/magichour-data-model.yml
  title: ''
  type: DataModel
  url: data-model/magichour-data-model.yml
- group: design
  href: https://artifacts.apis.io/magichour/asyncapi/magichour-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/magichour-webhooks.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://magichour.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/magichourhq
- group: company
  title: ''
  type: Blog
  url: https://magichour.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://magichour.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://magichour.ai/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://magichour.ai/developer
- group: operate
  title: ''
  type: Support
  url: mailto:support@magichour.ai
- group: commercial
  href: https://artifacts.apis.io/magichour/terms/magichour-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/magichour-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/magichour/privacy/magichour-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/magichour-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/magichour/eligibility/magichour-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/magichour-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/magichour/ai-preferences/magichour-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/magichour-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/magichour/data-license/magichour-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/magichour-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/magichourhq/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/magichourhq/magic-hour-grok-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://magichour.ai/.well-known/agent-skills/index.json
created: '2026-08-22'
description: Magic Hour is an AI media generation platform for video, image and audio, exposed as a public REST API. The contract is an OpenAPI 3.0 document of 33 paths and 36 operations served from api.magichour.ai with bearer authentication, covering generators for headshots, clothes changing, face editing, GIFs, image editing and upscaling, plus video and audio synthesis. Operations are priced in credits and the documentation states the credit cost per call. Magic Hour publishes two llms.txt files — one on the marketing site and a different one on the docs host — plus a 653KB llms-full.txt, and documents an HMAC-SHA256 signed webhook surface with a full event-type reference.
finops:
- has_sources: true
  method: derived
  name: Magic Hour Finops
  primary_unit: ''
  service_category: ''
  slug: magichour-finops
  template: true
image: https://magichour.ai/logo-social.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.magichour.ai requiring an API key.
  name: Magic Hour MCP servers
  slug: magic-hour-mcp-servers
modified: '2026-09-03'
name: Magic Hour
nav: Providers
network: true
overview: 'Magic Hour publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Audio Projects API, Files API, Image Projects API, and 1 more. Tagged areas include AI Video, Image Generation, Audio, Generative AI, and Voice Cloning.


  The Magic Hour catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Magic Hour''s developer surface includes authentication, changelog, sandbox, pricing, engineering blog, support, and 33 more developer resources.'
plans:
- name: Magic Hour Plans Pricing
  plan_count: 7
  slug: magichour-plans-pricing
- name: Magic Hour Price Estimates
  plan_count: 0
  slug: magichour-price-estimates
random_paper: 39
rate_limits:
- limit_count: 3
  name: Magic Hour Rate Limits
  slug: magichour-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Magic Hour API Rules
  rule_count: 54
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 4
  slug: magichour-rules
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 17.9
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.99
  coverage:
    artifact_dirs: 41
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 57.6
    developer_ergonomics: 76.7
    discoverability: 75.0
    operational_transparency: 69.0
  previous_composite: 63.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/magichour/magichour-2026-09-02T150355.png
security:
- kind: authentication
  name: Magic Hour Authentication
  slug: magichour-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Magic Hour Domain Security
  slug: magichour-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Magichour
  slug: magichour-agent-skill
  url: https://artifacts.apis.io/magichour/skills/magichour-agent-skill.md
- name: magichour-generate-image
  slug: magichour-generate-image
  url: https://artifacts.apis.io/magichour/skills/magichour-generate-image.md
- name: magichour-generate-video
  slug: magichour-generate-video
  url: https://artifacts.apis.io/magichour/skills/magichour-generate-video.md
slug: magichour
tags:
- AI Video
- Image Generation
- Audio
- Generative AI
- Voice Cloning
- Video Generation
- A2A
website: https://magichour.ai
---
