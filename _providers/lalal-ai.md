---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    idempotency: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: LALAL.AI Agentic Access
  operation_count: 15
  slug: lalal-ai-agentic-access
  summary_line: 15 operations · 14 acting
api_count: 1
apis:
- baseURL: https://www.lalal.ai
  baseurl_source: spec
  description: The Batch Stem Separation API from LALAL.AI — 3 operation(s) for batch stem separation.
  name: LALAL.AI Batch Stem Separation API
  phrasing_intents:
  - id: batch_split_split_batch_enhanced
    intent: Split many songs into stems
    question: How do I split a batch of songs into stems with a preset?
  - id: batch_split_split_batch_demuser
    intent: Remove vocals from a batch of songs
    question: How do I clean vocals out of background music for many songs at once?
  - id: batch_split_split_batch_voice_clean
    intent: Clean vocals from background noise in a batch
    question: How do I remove background noise from vocals in a batch of songs?
  phrasing_ops: 3
  slug: lalal-ai-batch-stem-separation-api
- baseURL: https://www.lalal.ai
  baseurl_source: spec
  description: The Common API from LALAL.AI — 6 operation(s) for common.
  name: LALAL.AI Common API
  phrasing_intents:
  - id: upload_upload
    intent: Upload an audio or video file for processing
    question: How do I upload a file so I can create split tasks from it?
  - id: check_check
    intent: Check the status of a processing task
    question: Has my processing task finished yet?
  - id: cancel_cancel
    intent: Cancel specific processing tasks
    question: Can I stop processing tasks that are still running?
  - id: cancel_cancel_all
    intent: Cancel all tasks in progress
    question: Is there a way to cancel every running task at once?
  - id: delete_delete
    intent: Delete a source file and its tracks
    question: What happens to running tasks when I delete a source file?
  - id: limits_get_minutes_left
    intent: Check how many processing minutes remain
    question: How many processing minutes do I have left?
  phrasing_ops: 6
  slug: lalal-ai-common-api
- baseURL: https://www.lalal.ai
  baseurl_source: spec
  description: The Stem Separation API from LALAL.AI — 4 operation(s) for stem separation.
  name: LALAL.AI Stem Separation API
  phrasing_intents:
  - id: split_split_enhanced
    intent: Separate vocals and instruments with stem presets
    question: How do I split a song into stems using the stem separator presets?
  - id: split_split_demuser
    intent: Separate voice from background music
    question: How do I isolate the voice from the background music in a recording?
  - id: split_split_voice_clean
    intent: Clean a voice recording by removing background noise
    question: How do I clean up a noisy voice recording?
  - id: split_split_multistem
    intent: Separate an audio file into several stems at once
    question: Can I extract vocals, drums and other stems from a song in one request?
  phrasing_ops: 4
  slug: lalal-ai-stem-separation-api
- baseURL: https://www.lalal.ai
  baseurl_source: spec
  description: The Voice Change API from LALAL.AI — 2 operation(s) for voice change.
  name: LALAL.AI Voice Change API
  phrasing_intents:
  - id: change_voice_change_voice
    intent: Change a voice in an audio file
    question: How do I change a singer's voice in a song?
  - id: voice_packs_list_packs
    intent: List available voice packs
    question: Which voice packs can I use to change a voice?
  phrasing_ops: 2
  slug: lalal-ai-voice-change-api
artifact_total: 54
collections:
- collection_type: postman
  name: LALAL.AI Batch Stem Separation API
  slug: postman-lalal-ai-batch-stem-separation-api
- collection_type: postman
  name: LALAL.AI Batch Stem Separation Common API
  slug: postman-lalal-ai-common-api
- collection_type: postman
  name: LALAL.AI Batch Stem Separation API
  slug: postman-lalal-ai-stem-separation-api
- collection_type: postman
  name: LALAL.AI Batch Stem Separation Voice Change API
  slug: postman-lalal-ai-voice-change-api
- collection_type: open
  name: LALAL.AI API
  slug: open-lalal-ai-api
- collection_type: open
  name: LALAL.AI Batch Stem Separation API
  slug: open-lalal-ai-batch-stem-separation-api
- collection_type: open
  name: LALAL.AI Batch Stem Separation Common API
  slug: open-lalal-ai-common-api
- collection_type: open
  name: LALAL.AI Batch Stem Separation API
  slug: open-lalal-ai-stem-separation-api
- collection_type: open
  name: LALAL.AI Batch Stem Separation Voice Change API
  slug: open-lalal-ai-voice-change-api
common:
- group: other
  href: https://artifacts.apis.io/lalal-ai/capabilities/lalal-ai-capability-edges.yml
  title: LALAL.AI Business Capability Map
  type: CapabilityMap
  url: capabilities/lalal-ai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.lalal.ai/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/OmniSaleGmbH/lalalai/issues
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/lalalai/overview
- group: agent
  href: https://artifacts.apis.io/lalal-ai/agentic-access/lalal-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lalal-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lalal-ai/security/lalal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lalal-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lalal-ai/authentication/lalal-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lalal-ai-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.lalal.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.lalal.ai/api/
- group: docs
  title: ''
  type: Documentation
  url: https://www.lalal.ai/api/v1/docs/
- group: start
  title: API overview and integration guide
  type: GettingStarted
  url: https://www.lalal.ai/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lalal.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.lalal.ai/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.lalal.ai/changelog/
- group: operate
  title: ''
  type: Support
  url: https://www.lalal.ai/help/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lalal.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lalal.ai/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OmniSaleGmbH
- group: build
  title: Official LALAL.AI API Examples (Python)
  type: GitHubRepository
  url: https://github.com/OmniSaleGmbH/lalalai
- group: operate
  title: ''
  type: ContactUs
  url: mailto:support@lalal.ai
- group: build
  title: Python Example Client
  type: SDKs
  url: https://github.com/OmniSaleGmbH/lalalai/tree/main/api-v1/python
- group: commercial
  href: https://artifacts.apis.io/lalal-ai/plans/lalal-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lalal-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lalal-ai/rate-limits/lalal-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lalal-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lalal-ai/finops/lalal-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/lalal-ai-finops.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.lalal.ai/api/v1/docs/
- group: agent
  href: https://artifacts.apis.io/lalal-ai/llms/lalal-ai-llms.txt
  title: Provider-published llms.txt (verbatim, www.lalal.ai/llms.txt)
  type: LLMsTxt
  url: llms/lalal-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/lalal-ai/packages/lalal-ai-packages.yml
  title: ''
  type: Packages
  url: packages/lalal-ai-packages.yml
- group: agent
  href: https://artifacts.apis.io/lalal-ai/mcp/lalal-ai-mcp.yml
  title: API Evangelist candidate — LALAL.AI publishes no MCP server
  type: X-MCPServerCandidate
  url: mcp/lalal-ai-mcp.yml
- group: design
  href: https://artifacts.apis.io/lalal-ai/conventions/lalal-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lalal-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/lalal-ai/conventions/lalal-ai-conventions.yml
  title: uuid4 idempotency_key on every mutating split and voice-change operation
  type: Idempotency
  url: conventions/lalal-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/lalal-ai/errors/lalal-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lalal-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lalal-ai/lifecycle/lalal-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lalal-ai-lifecycle.yml
- group: operate
  title: API v0 deprecation notice
  type: Deprecation
  url: https://www.lalal.ai/api/help/
- group: operate
  href: https://artifacts.apis.io/lalal-ai/changelog/lalal-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lalal-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/lalal-ai/conformance/lalal-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lalal-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/lalal-ai/data-model/lalal-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lalal-ai-data-model.yml
- group: start
  href: https://artifacts.apis.io/lalal-ai/sandbox/lalal-ai-sandbox.yml
  title: Scalar interactive API reference at /api/v1/docs/ (live-fire, no test mode)
  type: Console
  url: sandbox/lalal-ai-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/lalal-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/lalal-ai/terms/lalal-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lalal-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lalal-ai/privacy/lalal-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lalal-ai-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/lalal-ai/deprecation/lalal-ai-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/lalal-ai-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/lalal-ai/eligibility/lalal-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lalal-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lalal-ai/data-license/lalal-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lalal-ai-data-license.yml
created: '2026-05-25T00:00:00.000Z'
description: LALAL.AI is an AI-powered audio separation and voice technology platform operated by OmniSale GmbH. It uses proprietary neural networks (Andromeda, Perseus, Orion, Phoenix, Lyra, Lynx) to isolate vocals, instruments, drums, bass, guitars, piano, synth, strings, and wind from mixed audio, clean voice recordings, and clone or convert voices with consent. The company ships a web app, native desktop, iOS and Android apps, a VST plug-in for DAWs, and a production REST API (v1) for embedding stem separation and voice cloning into third-party SaaS, media, and post-production pipelines.
examples:
- key_count: 2
  name: LALAL.AI Change Voice Example
  slug: lalal-ai-change-voice-example
- key_count: 2
  name: LALAL.AI Check Example
  slug: lalal-ai-check-example
- key_count: 2
  name: LALAL.AI Multistem Example
  slug: lalal-ai-multistem-example
- key_count: 2
  name: LALAL.AI Split Stem Separator Example
  slug: lalal-ai-split-stem-separator-example
- key_count: 2
  name: LALAL.AI Upload Example
  slug: lalal-ai-upload-example
features:
- 'Six proprietary neural networks: Andromeda (6th-gen, 2025), Perseus (transformer), Orion, Phoenix, Lyra (dereverb / demuser), and Lynx'
- Stem separation for vocals, drum, bass, piano, electric guitar, acoustic guitar, synthesizer, strings, and wind instruments
- Single-task and batch (multi-file) variants for stem_separator, demuser, and voice_clean endpoints
- Multistem endpoint extracts up to six stems in a single request
- Demuser endpoint isolates music from non-music components
- Voice Clean endpoint removes background music and ambient noise from spoken-word audio with 3-level noise cancelling
- Change Voice endpoint applies legal artist Voice Packs (ALEX_KAYE, STASIA_FAYE, NICOLAAS_HAAS, NIK_ZEL, OLIA_CHEBO, YVAR_DE_GROOT, VETRANA) or user-trained custom Voice Packs from the Voice Cloner
- Voice Packs list endpoint returns user-trained packs with previews, language metadata, and ready-to-use state
- Dereverb option for vocals/voice stems plus accent intensity, pitch shifting, and tonality reference controls for voice conversion
- Lead/back vocal splitter via the multivocal parameter on stem separation
- Asynchronous job model — POST returns task_id, poll /check/ for progress (success, progress, error, cancelled) and signed download URLs for stem_track and back_track
- Cancel individual tasks or all running tasks; delete uploaded source files
- Limits endpoint returns remaining processing minutes and the plan tier
- Output formats MP3, WAV, FLAC, AAC, OGG (defaults to source format)
- Extraction levels Clear Cut and Deep Extraction on Perseus
- File upload via single-PUT or multipart for large files (up to 10 GB with valid license)
- 24-hour retention on uploaded source files
- Official OpenAPI 3.1 spec served at /api/v1/openapi.json with Swagger-style explorer at /api/v1/docs/
- Official Python example client maintained at github.com/OmniSaleGmbH/lalalai
- API access included on Pro and higher plans, with custom enterprise pricing available
finops:
- has_sources: true
  method: derived
  name: LALAL.AI Finops
  primary_unit: ''
  service_category: ''
  slug: lalal-ai-finops
  template: true
image: https://www.lalal.ai/static/images/og/preview.png
json_schemas:
- name: LALAL.AI Split Task Result
  property_count: 12
  slug: lalal-ai-split-task
- name: LALAL.AI Upload Response
  property_count: 7
  slug: lalal-ai-upload
- name: LALAL.AI Voice Pack
  property_count: 6
  slug: lalal-ai-voice-pack
jsonld:
- class_count: 35
  name: Lalal Ai Context
  property_count: 5
  slug: lalal-ai-context
layout: provider
modified: '2026-08-13'
name: LALAL.AI
nav: Providers
network: true
overview: 'LALAL.AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Batch Stem Separation API, Common API, Stem Separation API, and 1 more. Tagged areas include Artificial Intelligence, Audio, Audio Processing, Stem Separation, and Vocal Removal.


  The LALAL.AI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  LALAL.AI''s developer surface includes authentication, developer portal, documentation, getting-started guide, pricing, engineering blog, changelog, and 36 more developer resources.'
plans:
- name: LALAL.AI Plans Pricing
  plan_count: 9
  slug: lalal-ai-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: LALAL.AI Rate Limits
  slug: lalal-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: LALAL.AI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: lalal-ai-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: LALAL.AI API Rules
  rule_count: 5
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 2
  slug: lalal-ai-rules
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 17.9
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.28
  coverage:
    artifact_dirs: 42
    catalog_earned: 70.0
    catalog_earned_first_party: 12.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 81.1
    developer_ergonomics: 72.7
    discoverability: 64.3
    operational_transparency: 31.0
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lalal-ai/lalal-ai-2026-06-20T184249.png
security:
- kind: authentication
  name: LALAL.AI Authentication
  slug: lalal-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LALAL.AI Domain Security
  slug: lalal-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: Batch-separate many tracks with LALAL.AI
  slug: lalal-ai-batch-separate
  url: https://artifacts.apis.io/lalal-ai/skills/lalal-ai-batch-separate.md
- name: Apply a voice pack with LALAL.AI Voice Changer
  slug: lalal-ai-change-voice
  url: https://artifacts.apis.io/lalal-ai/skills/lalal-ai-change-voice.md
- name: Clean a voice recording with LALAL.AI
  slug: lalal-ai-clean-voice-recording
  url: https://artifacts.apis.io/lalal-ai/skills/lalal-ai-clean-voice-recording.md
- name: Separate a track into stems with LALAL.AI
  slug: lalal-ai-separate-stems
  url: https://artifacts.apis.io/lalal-ai/skills/lalal-ai-separate-stems.md
slug: lalal-ai
tags:
- Artificial Intelligence
- Audio
- Audio Processing
- Stem Separation
- Vocal Removal
- Voice Cleaning
- Voice Cloning
- Voice Changer
- Music
- Machine Learning
- Digital Signal Processing
website: https://www.lalal.ai/
---
