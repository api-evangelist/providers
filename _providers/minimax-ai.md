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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: MiniMax Agentic Access
  operation_count: 18
  slug: minimax-ai-agentic-access
  summary_line: 18 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.minimax.io
  baseurl_source: declared
  description: The Files API from MiniMax — 5 operation(s) for files.
  name: MiniMax Files API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a file for processing
    question: How do I upload a file so I can process it later?
  - id: retrieveFile
    intent: Get a file's metadata
    question: What is the status of a file I uploaded?
  - id: listFiles
    intent: List files in a group
    question: Which files have I uploaded to a group?
  - id: retrieveFileContent
    intent: Download a file's content
    question: How do I download the actual content of an uploaded file?
  - id: deleteFile
    intent: Delete an uploaded file
    question: How do I remove a file I no longer need?
  phrasing_ops: 5
  slug: minimax-ai-files-api
- baseURL: https://api.minimax.io
  baseurl_source: declared
  description: The Image API from MiniMax — 1 operation(s) for image.
  name: MiniMax Image API
  phrasing_intents:
  - id: imageGeneration
    intent: Generate an image from a text prompt
    question: How do I generate a picture from a text prompt?
  phrasing_ops: 1
  slug: minimax-ai-image-api
- baseURL: https://api.minimax.io
  baseurl_source: declared
  description: The Music API from MiniMax — 1 operation(s) for music.
  name: MiniMax Music API
  phrasing_intents:
  - id: generateMusic
    intent: Generate music from a lyrics prompt
    question: How do I turn a set of lyrics into a song with MiniMax Music?
  phrasing_ops: 1
  slug: minimax-ai-music-api
- baseURL: https://api.minimax.io
  baseurl_source: declared
  description: The Text Generation API from MiniMax — 1 operation(s) for text generation.
  name: MiniMax Text Generation API
  phrasing_intents:
  - id: chatCompletionV2
    intent: Generate text with a chat model
    question: How do I send a multi-turn chat to a MiniMax model?
  phrasing_ops: 1
  slug: minimax-ai-text-generation-api
- baseURL: https://api.minimax.io
  baseurl_source: declared
  description: The Text to Audio API from MiniMax — 3 operation(s) for text to audio.
  name: MiniMax Text to Audio API
  phrasing_intents:
  - id: t2aV2
    intent: Convert text to audio (synchronous)
    question: How do I turn a script into a spoken audio file right away?
  - id: t2aAsyncV2
    intent: Convert text to audio asynchronously
    question: How do I convert a long script to audio without waiting?
  - id: t2aAsyncV2Query
    intent: Check an asynchronous audio task
    question: Has my long audio generation finished?
  phrasing_ops: 3
  slug: minimax-ai-text-to-audio-api
- baseURL: https://api.minimax.io
  baseurl_source: declared
  description: The Video API from MiniMax — 3 operation(s) for video.
  name: MiniMax Video API
  phrasing_intents:
  - id: videoGeneration
    intent: Generate a video from a text prompt
    question: How do I generate a video from a text prompt with MiniMax?
  - id: videoTemplateGeneration
    intent: Generate a video from a template
    question: How do I generate a video using a template?
  - id: queryVideoTemplateGenerationTask
    intent: Check a video template generation task
    question: Has my video template generation finished?
  phrasing_ops: 3
  slug: minimax-ai-video-api
- baseURL: https://api.minimax.io
  baseurl_source: declared
  description: The Voice API from MiniMax — 4 operation(s) for voice.
  name: MiniMax Voice API
  phrasing_intents:
  - id: voiceClone
    intent: Create a voice clone from an audio file
    question: How do I clone a voice from an audio file?
  - id: voiceDesign
    intent: Generate a custom voice from a text prompt
    question: Can I design a new voice from a text prompt?
  - id: getVoice
    intent: List available voices of a type
    question: Which voices are available for a given type?
  - id: deleteVoice
    intent: Delete a voice by ID
    question: How do I delete a voice I no longer need?
  phrasing_ops: 4
  slug: minimax-ai-voice-api
artifact_total: 22
collections:
- collection_type: open
  name: MiniMax Files API
  slug: open-minimax-ai-files-api
- collection_type: open
  name: MiniMax Files Image API
  slug: open-minimax-ai-image-api
- collection_type: open
  name: MiniMax Files Music API
  slug: open-minimax-ai-music-api
- collection_type: open
  name: MiniMax Files Text Generation API
  slug: open-minimax-ai-text-generation-api
- collection_type: open
  name: MiniMax Files Text to Audio API
  slug: open-minimax-ai-text-to-audio-api
- collection_type: open
  name: MiniMax Files Video API
  slug: open-minimax-ai-video-api
- collection_type: open
  name: MiniMax Files Voice API
  slug: open-minimax-ai-voice-api
- collection_type: open
  name: MiniMax API
  slug: open-minimax-ai
common:
- group: agent
  href: https://artifacts.apis.io/minimax-ai/agentic-access/minimax-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/minimax-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/minimax-ai/security/minimax-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minimax-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/minimax-ai/authentication/minimax-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/minimax-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MiniMax-AI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/minimax-ai
- group: company
  title: ''
  type: Website
  url: https://www.minimax.io/
- group: docs
  title: ''
  type: Documentation
  url: https://platform.minimax.io/docs
- group: commercial
  href: https://artifacts.apis.io/minimax-ai/plans/minimax-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/minimax-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/minimax-ai/rate-limits/minimax-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/minimax-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/minimax-ai/finops/minimax-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/minimax-ai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.minimax.io/blog
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/MiniMax-AI/minimax-desgin-plugin/blob/bef9de2101e9d873619c83553b8f03ebb0c10663/comfyui-plugin/backend/.spectral.yaml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/minimax-ai/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/minimax-ai/mcode-stack
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/minimax-ai/MiniMax-H3-Image
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/minimax-ai/Mini-Agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/minimax-ai/minimax-code
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/minimax-ai/MiniMax-Code-MiniApps
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/minimax-ai/MiniMax-Code-Plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/minimax-ai/cli
created: '2026-05-08'
description: 'MiniMax is a Chinese foundation model company offering full-stack multimodal APIs: text generation (M2.7, M2.5, M2.1, M2, M1, Text-01), speech synthesis (Speech 2.8/2.6/2.5), voice cloning, voice design, image generation (Image-01), video generation (Hailuo 2.3), and music generation (Music-2.6).'
finops:
- has_sources: true
  method: generated
  name: MiniMax Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: minimax-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/minimax-ai.png
layout: provider
modified: '2026-05-19'
name: MiniMax
nav: Providers
network: true
overview: 'MiniMax publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Files API, Image API, Music API, and 4 more. Tagged areas include Artificial Intelligence, LLM, Inference, Multi-Modal, and Voice.


  The MiniMax catalog on APIs.io includes 1 Spectral governance ruleset.


  MiniMax''s developer surface includes authentication, documentation, engineering blog, and 17 more developer resources.'
plans:
- name: MiniMax Plans Pricing
  plan_count: 4
  slug: minimax-ai-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 8
  name: MiniMax Rate Limits
  slug: minimax-ai-rate-limits
rules:
- authorship: provider
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: MiniMax — minimax desgin plugin rules
  rule_count: 6
  severity_counts:
    error: 4
    hint: 2
    info: 0
    warn: 6
  slug: minimax-ai-minimax-desgin-plugin-spectral-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 17.9
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.17
  coverage:
    artifact_dirs: 16
    catalog_earned: 58.0
    catalog_earned_first_party: 15.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 45.5
    contract_quality: 57.3
    developer_ergonomics: 27.2
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/minimax-ai/minimax-ai-2026-06-20T185605.png
security:
- kind: authentication
  name: MiniMax Authentication
  slug: minimax-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MiniMax Domain Security
  slug: minimax-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: minimax-ai
tags:
- Artificial Intelligence
- LLM
- Inference
- Multi-Modal
- Voice
- Video
- Music
- Image
website: https://www.minimax.io/
---
